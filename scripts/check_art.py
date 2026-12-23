# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Validate all embedded A8 planes, including atlas crops and RLE round trips."""

import hashlib

import numpy as np
from dashboard import BINARY, REPORT, NtmPackage, sdk
from PIL import Image


def check():
    # dashboard puts the selected theme and its SDK on sys.path.
    from bake import bake, channels
    from original import source, visible_height

    blob = BINARY.read_bytes()
    package = NtmPackage(blob)
    sizes, inks, layers, masks = bake()
    decoded = {}
    assert len(package.sprites) == len(masks)
    for (key, (mask, rigid)), sp in zip(masks.items(), package.sprites, strict=True):
        decoded[key] = sp["img"]
        assert sp["img"].size == mask.size and sp["img"].tobytes() == mask.tobytes(), key
        if rigid:
            assert sp["fmt"] == sdk.NTM_SPR_FMT_A8_RAW
    lines = [
        f"Package SHA256  {hashlib.sha256(blob).hexdigest()}",
        "64 decoded A8 atlases compared with encoder inputs. Raw and RLE masks match.",
        "The visible rows match the uncropped, pre-optimisation layers exactly on black and white.",
        "Source SVG at display size vs decoded source-over planes, visible rows only, no motion or FX.",
        "RGB absolute errors are measured over covered pixels on black and white.",
        "Component  SVG size    kept rows  covered  RGB MAE / 255   p99  max",
    ]
    for key, planes in layers.items():
        src = source(key)
        assert src.size == sizes[key]
        height = visible_height(key, src.height)
        visible = (0, 0, src.width, height)
        coverage = np.asarray(src)[:height, :, 3] > 0
        # Evaluate the original full-height channel synthesis as a separate
        # reference, before introducing any of the additional opaque inks.
        original = list(channels(src, key, {}))
        errors = []
        for bg in (0, 255):
            result = Image.new("RGB", sizes[key], (bg, bg, bg))
            ref = result.copy()
            ref.paste(src, mask=src.getchannel("A"))
            before = result.copy()
            for p in original:
                before.paste(tuple(bytes.fromhex(p.ink[4:])), (p.x, p.y), p.a8)
            for part in planes:
                assert 0 <= part.y < part.y + part.h <= height
                left, top = part.dx, part.dy
                mask = decoded[part.sprite].crop((left, top, left + part.w, top + part.h))
                assert mask.tobytes() == part.a8.tobytes(), (key, part.sprite)
                rgb = tuple(bytes.fromhex(inks[part.ink].lstrip("#")))
                assert (*rgb, 255) in package.palette
                result.paste(rgb, (part.x, part.y), mask)
            assert before.crop(visible).tobytes() == result.crop(visible).tobytes(), (key, bg)
            err = np.abs(np.asarray(ref, dtype=np.int16) - np.asarray(result, dtype=np.int16))[:height]
            assert not err[~coverage].any()
            errors.append(err[coverage])
        data = np.vstack(errors)
        lines.append(
            f"{key:9}  {src.width:3}x{src.height:3}    {height:5}    {coverage.sum():7}   "
            f"{data.mean():.6f}         {np.quantile(data, 0.99):3.0f}  {data.max():3d}"
        )
        assert data.mean() < 0.5 and data.max() <= 4, key
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    result = check()
    print(result)
    (REPORT / "artwork.txt").write_text(result, encoding="utf-8")
