# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Compile the existing RGBA layers to the NTM1 tinted A8 and A8-RLE resources.

The on-device palette is shared by fonts, primitives and all stages. Allocate
per-part colours before the HUD. Keep the full SVG rendering geometry, then
remove unreachable rows. Movable X1 parts retain their own uncompressed A8.
"""

from collections import defaultdict
from dataclasses import dataclass

import numpy as np
from original import ASSETS, CODES, PART_CODE, nameplate, source, visible_height
from PIL import Image
from portrait_atlas import pack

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

# These additional colours match both the unmodified art and the exact 8-bit
# source-over result of the existing planes. No edge pixels are approximated.
DETAILS = {
    "ae": ("171823", "3a805f"),
    "d": ("c45f23",),
    "s": ("fedfc6", "40332f", "375896", "c9dae1", "edf2f1"),
    "x1": ("b179f9", "261536", "3a8d0c", "100e0e", "532f77"),
    "x2": ("64040a", "0b0506", "62040a", "f81e1a"),
}


# Restrict only the *extra stencil* to the dense region of a colour. Stray
# pixels outside these half-open SVG-local boxes stay in the RGB planes.
# All selected colours round-trip exactly there (checked by check_art.py).
STENCIL_BOXES = {
    "ae": {
        "171823": (47, 246, 190, 368),
    },
    "d": {
        "de201b": (45, 137, 249, 324),
        "c85d24": (101, 18, 267, 155),
        "050712": (13, 166, 216, 327),
        "c45f23": (109, 6, 194, 80),
    },
    "s": {
        "222c40": (44, 276, 214, 370),
        "273144": (89, 305, 106, 370),
        "c9dae1": (174, 248, 220, 300),
    },
    "x1": {
        "0e0c0d": (4, 81, 231, 234),
        "302e37": (56, 109, 127, 311),
        "9b64db": (115, 181, 187, 218),
        "542f7b": (64, 179, 194, 229),
        "351f49": (63, 88, 126, 125),
        "100e0e": (57, 86, 130, 186),
    },
    "x2": {
        "ee1e1c": (158, 116, 218, 360),
        "fb1f1b": (62, 268, 145, 338),
        "bc181a": (123, 239, 189, 319),
        "090505": (133, 144, 233, 241),
        "0b0505": (52, 220, 251, 361),
    },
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


def channels(im, part, colors, *, optimized=False):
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
    details = DETAILS.get(part, ()) if optimized else ()
    boxes = STENCIL_BOXES.get(part, {}) if optimized else {}
    for color in (*SOLIDS.get(part, "").split(), *details):
        exact = (alpha == 255) & (rgb == list(bytes.fromhex(color))).all(axis=2)
        if color in boxes:
            x0, y0, x1, y1 = boxes[color]
            exact[:y0] = False
            exact[y1:] = False
            exact[:, :x0] = False
            exact[:, x1:] = False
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


def bake():
    sizes, colors, layers = {}, {}, defaultdict(list)
    for part in PART_CODE:
        im = source(part)
        sizes[part] = im.size
        # Crop after SVG rasterisation so the source scale and pivots never move.
        bottom = visible_height(part, im.height)
        visible = im.crop((0, 0, im.width, bottom))
        layers[part].extend(channels(visible, part, colors, optimized=True))
    # Append new entries so all existing palette indices remain stable.
    for inks in DETAILS.values():
        for rgb in inks:
            key = "rgb_" + rgb
            colors[key] = colors.pop(key)
    masks = pack(layers)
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
    print("planes", sum(map(len, layers.values())), "inks", len(c), "atlas slots", len(m))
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
