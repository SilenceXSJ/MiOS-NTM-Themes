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
    from bake import bake
    from original import source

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
        "Source SVG at display size vs decoded source-over planes, no motion or FX.",
        "RGB absolute errors are measured over covered pixels on black and white.",
        "Component  size       covered  RGB MAE / 255   p99  max",
    ]
    for key, planes in layers.items():
        src = source(key)
        coverage = np.asarray(src)[:, :, 3] > 0
        errors = []
        for bg in (0, 255):
            result = Image.new("RGB", sizes[key], (bg, bg, bg))
            ref = result.copy()
            ref.paste(src, mask=src.getchannel("A"))
            for part in planes:
                left, top = part.dx, part.dy
                mask = decoded[part.sprite].crop((left, top, left + part.w, top + part.h))
                assert mask.tobytes() == part.a8.tobytes(), (key, part.sprite)
                rgb = tuple(bytes.fromhex(inks[part.ink].lstrip("#")))
                assert (*rgb, 255) in package.palette
                result.paste(rgb, (part.x, part.y), mask)
            err = np.abs(np.asarray(ref, dtype=np.int16) - np.asarray(result, dtype=np.int16))
            assert not err[~coverage].any()
            errors.append(err[coverage])
        data = np.vstack(errors)
        lines.append(
            f"{key:9}  {src.width:3}x{src.height:3}   {coverage.sum():7}   {data.mean():.6f}         {np.quantile(data, 0.99):3.0f}  {data.max():3d}"
        )
        assert data.mean() < 0.5 and data.max() <= 4, key
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    result = check()
    print(result)
    (REPORT / "artwork.txt").write_text(result, encoding="utf-8")
