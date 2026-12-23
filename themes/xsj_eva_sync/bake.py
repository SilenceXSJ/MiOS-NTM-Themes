# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Compile the existing RGBA layers to the NTM1 tinted A8 and A8-RLE resources.

The on-device palette is shared by fonts, primitives and all stages. Allocate
per-part colours before the HUD. Crop sparse colours, then combine the least
expensive pairs of masks. Movable X1 parts retain their own uncompressed A8.
"""

from collections import defaultdict
from dataclasses import dataclass

import numpy as np
from original import ASSETS, CODES, PART_CODE, nameplate, source
from PIL import Image

ROOT = ASSETS.parent

# Frequently recurring flat *exact* colors in the original artwork. They get a
# separate binary stencil. An off-by-one match remains in the RGB synthesis path.
SOLIDS = {
    "ae": "f4f3ef dae1e9 b3bfd0 242431 ffe1cd fffdf7 9ab9e5",
    "d": "de201b 711418 fcd7c5 1e202c c85d24 f64818 050712 329c4e b53112",
    "s": "3e60a0 222c40 273144 fee0c7",
    "x1": "0e0c0d 302f37 302e37 9b64db 542f7b 351f49 3a8b0c",
    "x2": "ee1e1c 8a0a0e 8b0a0f fb1f1b bc181a 090505 0b0505 3f3c43",
}


@dataclass
class Patch:
    part: str
    ink: str
    x: int
    y: int
    a8: Image.Image
    dx: int = 0
    dy: int = 0
    sprite: str = ""

    @property
    def w(self):
        return self.a8.width

    @property
    def h(self):
        return self.a8.height

    @property
    def rigid(self):
        return self.part in ("skull", "jaw")


def channels(im, part, colors):
    """Conserve per-pixel color and coverage before the A8 rounding step.

    One RGB point has barycentric weights on four cube vertices: black, white,
    its strongest primary, and the complementary secondary of its weakest
    primary. Convert weights into ordered source-over alpha. There is no
    nearest-neighbour palette selection or tolerance. Opacity is divided by
    remaining coverage, which is known exactly in units of 1/65025.
    """
    rgba = np.array(im, dtype=np.int32)
    rgb = rgba[:, :, :3]
    alpha = rgba[:, :, 3]
    inks = {"000000": 255 - rgb.max(axis=2), "ffffff": rgb.min(axis=2)}
    for i in range(3):
        p, q, r = (rgb[:, :, (i + j) % 3] for j in range(3))
        col = ["00"] * 3
        col[i] = "ff"
        inks["".join(col)] = np.maximum(p - np.maximum(q, r), 0)
        col = ["ff"] * 3
        col[i] = "00"
        inks["".join(col)] = np.maximum(np.minimum(q, r) - p, 0)
    planes = {k: v * alpha for k, v in inks.items()}
    # Evaluation order only changes the placement of 8-bit rounding.
    order = (1, 7, 6, 5, 4, 3, 2, 0) if part in ("ae", "s", "x1", "x2") else (0, 2, 7, 6, 5, 4, 3, 1)
    flat = {}
    replaced = np.zeros_like(alpha, dtype=bool)
    for color in SOLIDS.get(part, "").split():
        exact = (alpha == 255) & (rgb == list(bytes.fromhex(color))).all(axis=2)
        flat[color] = exact.astype(np.uint8) * 255
        replaced |= exact

    def patch(col, mask):
        img = Image.fromarray(mask)
        if bounds := img.getbbox():
            name = "rgb_" + col
            colors[name] = "#" + col
            yield Patch(part, name, bounds[0], bounds[1], img.crop(bounds))

    total = (255 - alpha) * 255
    for i, index in enumerate(order):
        col = list(planes)[index]
        weight = planes[col]
        total = total + weight
        a = np.rint(255 * weight / np.maximum(1, total)).astype(np.uint8)
        a[replaced] = 0 if i else 255
        yield from patch(col, a)
    for col, values in flat.items():
        yield from patch(col, values)


def atlas(patches, limit=63):
    """Greedy pairs, minimising total tinted pixel area for a displayed stage."""
    sizes = {i: (p.w, p.h) for i, p in enumerate(patches)}
    groups = {i: [p] for i, p in enumerate(patches)}
    while len(groups) > limit:
        choices = []
        for i, (w, h) in sizes.items():
            p = patches[i]
            if p.rigid or len(groups[i]) > 1:
                continue
            for j, (u, v) in sizes.items():
                if i >= j or p.part != patches[j].part or len(groups[j]) > 1:
                    continue
                for vertical, m, n in ((0, w + u, max(h, v)), (1, max(w, u), h + v)):
                    if m > 854 or n > 480:
                        continue
                    choices.append((2 * m * n - w * h - u * v, i, j, vertical, m, n))
        if not choices:
            raise ValueError("Cannot fit colour planes into the sprite budget")
        _, i, j, vertical, w, h = min(choices)
        p = patches[j]
        if vertical:
            p.dy = sizes[i][1]
        else:
            p.dx = sizes[i][0]
        groups[i].extend(groups.pop(j))
        sizes[i] = (w, h)
        del sizes[j]
    out = {}
    for k, (i, parts) in enumerate(groups.items()):
        name = f"mask{k:02d}"
        im = Image.new("L", sizes[i])
        for p in parts:
            im.paste(p.a8, (p.dx, p.dy))
            p.sprite = name
        out[name] = (im, parts[0].rigid)
    return out


def bake():
    sizes, colors, layers = {}, {}, defaultdict(list)
    for part in PART_CODE:
        im = source(part)
        sizes[part] = im.size
        layers[part].extend(channels(im, part, colors))
    masks = atlas([p for group in layers.values() for p in group])
    labels = Image.new("L", (95, len(CODES) * 19))
    for j, code in enumerate(CODES):
        labels.paste(nameplate(code), (0, 19 * j))
    masks["plates"] = (labels, False)
    return sizes, colors, layers, masks


if __name__ == "__main__":
    import sys

    sys.path.insert(0, str(ROOT.parents[1] / "sdk/tools"))
    import ntm_sdk as sdk

    s, c, layers, m = bake()
    print("planes", len(c), "atlas slots", len(m))
    print(
        "A8 bytes",
        sum(
            im.width * im.height if raw else len(sdk.encode_a8_rle(im.tobytes()))
            for im, raw in m.values()
        ),
    )
    for key, parts in layers.items():
        area = sum(m[p.sprite][0].width * m[p.sprite][0].height for p in parts)
        print(
            key,
            s[key],
            len(parts),
            round(area / (854 * 480), 2),
            "screens",
            " ".join(c[p.ink] for p in parts),
        )
