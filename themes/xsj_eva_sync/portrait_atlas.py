# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Compile colour masks into shared A8 sprites and safe, consecutive draw groups."""

from collections import defaultdict

from PIL import Image

# Offline packing for the 854 x 480 artwork. Each row is a shared sprite of
# (RGB ink, atlas x, atlas y) entries. Other planes get a sprite of their own.
# Gaps keep neighbouring planes outside a common screen clip. This layout was
# selected for encoded size with a bound on the largest scene's sprite area.
SHARED = {
    "ae": (
        (("ffff00", 0, 0), ("171823", 0, 347)),
        (("ff00ff", 0, 0), ("000000", 185, 0)),
        (("242431", 0, 0), ("00ff00", 180, 0)),
        (("00ffff", 0, 0), ("ff0000", 183, 0)),
        (("b3bfd0", 0, 0), ("f4f3ef", 176, 0)),
        (("dae1e9", 0, 0), ("fffdf7", 179, 0)),
        (("ffe1cd", 0, 0), ("3a805f", 128, 0), ("9ab9e5", 257, 0)),
    ),
    "d": (
        (("0000ff", 0, 0), ("711418", 0, 248)),
        (("fcd7c5", 0, 0), ("c45f23", 173, 0)),
        (("c85d24", 0, 0), ("1e202c", 167, 0), ("050712", 420, 0)),
        (("00ff00", 0, 0), ("329c4e", 203, 0), ("f64818", 373, 0), ("b53112", 564, 0)),
    ),
    "s": (
        (("ffffff", 0, 0), ("000000", 204, 0)),
        (("ff00ff", 0, 0), ("ffff00", 151, 0)),
        (("0000ff", 0, 0), ("00ffff", 204, 0)),
        (("ff0000", 0, 0), ("00ff00", 153, 0)),
        (("3e60a0", 0, 0), ("222c40", 114, 0), ("edf2f1", 300, 0), ("273144", 446, 0)),
        (
            ("c9dae1", 0, 0),
            ("fee0c7", 122, 0),
            ("40332f", 277, 0),
            ("fedfc6", 365, 0),
            ("375896", 479, 0),
        ),
    ),
    "x1": (
        (("ffffff", 0, 0), ("302e37", 258, 0)),
        (("100e0e", 0, 0), ("0e0c0d", 98, 0)),
        (("b179f9", 0, 0), ("302f37", 83, 0), ("3a8b0c", 166, 0), ("532f77", 276, 0)),
        (
            ("261536", 0, 0),
            ("351f49", 42, 0),
            ("9b64db", 173, 0),
            ("542f7b", 253, 0),
            ("3a8d0c", 383, 0),
        ),
    ),
    "x2": (
        (("00ffff", 0, 0), ("0000ff", 239, 0)),
        (("0b0505", 0, 0), ("00ff00", 202, 0)),
        (("ee1e1c", 0, 0), ("bc181a", 0, 246), ("8a0a0e", 0, 345)),
        (("f81e1a", 0, 0), ("8b0a0f", 0, 21), ("090505", 0, 77), ("64040a", 0, 189)),
        (("3f3c43", 0, 0), ("fb1f1b", 25, 0), ("62040a", 174, 0), ("0b0506", 211, 0)),
    ),
}


def intersects(a, b):
    """Half-open rectangles, as used by the firmware clip instruction."""
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def pack(layers):
    sprites = {}
    for part, planes in layers.items():
        by_ink = {p.ink: p for p in planes}
        groups = {}
        for row in SHARED.get(part, ()):
            group = []
            for rgb, x, y in row:
                ink = "rgb_" + rgb
                if ink not in by_ink or ink in groups or min(x, y) < 0:
                    raise ValueError(f"Invalid atlas entry for {part} {ink}")
                groups[ink] = group
                group.append((by_ink[ink], x, y))

        # The first occurrence in source order assigns the sprite ID, independent
        # of the physical order in the atlas. Rotating masks always stay separate.
        packed = set()
        for plane in planes:
            if plane.ink in packed:
                continue
            row = groups.get(plane.ink, [(plane, 0, 0)])
            width = max(x + p.w for p, x, y in row)
            height = max(y + p.h for p, x, y in row)
            if width > 854 or height > 480 or (plane.rigid and plane.ink in groups):
                raise ValueError(f"Invalid sprite layout for {part} {plane.ink}")
            sprite = Image.new("L", (width, height))
            name = f"mask{len(sprites):02d}"
            used = []
            for p, x, y in row:
                box = (x, y, x + p.w, y + p.h)
                if any(intersects(box, other) for other in used):
                    raise ValueError(f"Overlapping masks for {part} {p.ink}")
                used.append(box)
                sprite.paste(p.a8, (x, y))
                p.sprite, p.dx, p.dy = name, x, y
                packed.add(p.ink)
            sprites[name] = (sprite, plane.rigid)
    return sprites


def draw_groups(planes):
    """Minimise clip pairs without changing source-over order or exposing neighbours."""
    siblings = defaultdict(list)
    for p in planes:
        siblings[p.sprite].append(p)
    outside = []
    for p in planes:
        hidden = []
        for q in siblings[p.sprite]:
            if q is p:
                continue
            x, y = p.x - p.dx + q.dx, p.y - p.dy + q.dy
            hidden.append((x, y, x + q.w, y + q.h))
        outside.append(hidden)

    # A run can share one clip exactly when its combined bounds exclude every
    # other patch that would be drawn by each sprite in the run. Once a run
    # leaks, extending it can only make its bounds larger.
    n = len(planes)
    cost = [0] * (n + 1)
    steps = [None] * n
    for i in reversed(range(n)):
        if not outside[i]:
            steps[i] = (i + 1, None)
            cost[i] = cost[i + 1]
            continue
        cost[i] = n + 1
        left, top, right, bottom = planes[i].x, planes[i].y, 0, 0
        exclude = []
        for j in range(i, n):
            p = planes[j]
            left, top = min(left, p.x), min(top, p.y)
            right, bottom = max(right, p.x + p.w), max(bottom, p.y + p.h)
            box = (left, top, right, bottom)
            exclude.extend(outside[j])
            if any(intersects(box, rect) for rect in exclude):
                break
            if 1 + cost[j + 1] < cost[i]:
                steps[i] = (j + 1, box)
                cost[i] = 1 + cost[j + 1]
        if steps[i] is None:
            raise ValueError(f"No safe clip for {planes[i].sprite}")

    i = 0
    while i < n:
        end, clip = steps[i]
        yield planes[i:end], clip
        i = end
