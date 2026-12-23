# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Check E at all integer charge levels against Swift and the first release.

Generate build/reference-e/ with swift_reference.py --e-battery first.
The release binary uses none of these files.
"""

import hashlib
import subprocess

import numpy as np
from dashboard import BINARY, REPORT, ROOT, THEME, NtmPackage
from PIL import Image, ImageChops, ImageDraw, ImageFont
from preview import render

BASELINE = "v0.1.0-preview.1"
BASE_SHA = "c7ba388285fdcd0cb3cdc84d8a15d5036cdb1b0cca724857d8e9744e179c5797"
# Fixed review window. Include every antialiased border pixel, no text.
AREA = (639, 390, 831, 406)
DISPLAY = (0, 1, 25, 50, 86, 100)


def mae(ref, test):
    return float(np.abs(np.asarray(ref, dtype=np.int16) - np.asarray(test, dtype=np.int16)).mean())


def green(bar):
    return np.asarray(bar, dtype=np.int16)[8, :, 1]


def save_sheet(rows):
    # Exact 2x integer magnification makes the partial-coverage pixels visible.
    sheet = Image.new("RGB", (1376, 516), "#080e16")
    draw = ImageDraw.Draw(sheet)
    face = str(THEME / "fonts/SyncSansBold.ttf")
    title = ImageFont.truetype(face, 24)
    label = ImageFont.truetype(face, 19)
    draw.text((30, 22), "E   /   ECO       BATTERY", fill="#76f3ce", font=title)
    draw.text((1344, 26), "854 x 480     /     2x", fill="#99acbc", font=label, anchor="rt")
    for j, text in enumerate(("Swift", "NTM   /   preview.1", "NTM   /   preview.2")):
        draw.text((110 + 423 * j, 82), text, fill="#75ffcd" if j == 2 else "#d8e8f7", font=label)
    for i, (level, screens) in enumerate(rows):
        y = 132 + i * 62
        draw.line((30, y - 14, 1344, y - 14), fill="#172436")
        draw.text((86, y + 16), f"{level}%", fill="#d8e8f7", anchor="rm", font=label)
        for j, screen in enumerate(screens):
            sheet.paste(screen.resize((384, 32), Image.Resampling.NEAREST), (110 + 423 * j, y))
    sheet.save(REPORT / "compare_e_battery.png")


def main():
    previous = subprocess.check_output(
        ["git", "show", f"{BASELINE}:{BINARY.relative_to(ROOT).as_posix()}"], cwd=ROOT
    )
    assert hashlib.sha256(previous).hexdigest() == BASE_SHA
    old = NtmPackage(previous)
    current = NtmPackage(BINARY.read_bytes())
    assert all(
        a["img"].tobytes() == b["img"].tobytes()
        for a, b in zip(old.sprites, current.sprites, strict=True)
    )
    for gear in (1, 3, 4, 5, 6):
        for level in (0, 25, 50, 86, 100):
            a, b = (render(pkg, gear, bat_pct=level) for pkg in (old, current))
            assert ImageChops.difference(a, b).getbbox() is None, (gear, level)
    rows, samples = [], []
    last = None
    errors = []
    for level in range(101):
        filename = ROOT / "build/reference-e" / f"E-{level}.png"
        with Image.open(filename) as shot:
            assert shot.size == (854, 480)
            reference = shot.convert("RGB").crop(AREA)
        before, after = (render(pkg, 2, bat_pct=level) for pkg in (old, current))
        bounds = ImageChops.difference(before, after).getbbox()
        assert (
            bounds
            and bounds[0] >= AREA[0]
            and bounds[1] >= AREA[1]
            and bounds[2] <= AREA[2]
            and bounds[3] <= AREA[3]
        ), (level, bounds)
        old_bar, new_bar = before.crop(AREA), after.crop(AREA)
        baseline_error = mae(reference, old_bar)
        current_error = mae(reference, new_bar)
        assert current_error < baseline_error, (level, baseline_error, current_error)

        if level == 0:
            blank = (green(reference), green(new_bar))
        ends = []
        for bar, base in zip((reference, new_bar), blank, strict=True):
            hits = np.flatnonzero(green(bar) > base + 3)
            ends.append(int(hits[-1]) + AREA[0] if hits.size else -1)
        assert abs(ends[0] - ends[1]) <= 1, (level, ends)
        assert last is None or ends[1] > last, (level, ends, last)
        last = ends[1]
        errors.append((baseline_error, current_error, abs(ends[0] - ends[1])))
        rows.append(
            f"{level:3}   {baseline_error:8.4f}   {current_error:8.4f}   {ends[0]:4}   {ends[1]:4}"
        )
        if level in DISPLAY:
            samples.append((level, (reference, old_bar, new_bar)))
    avg1, avg2, _ = np.mean(errors, axis=0)
    lines = [
        f"Package SHA256  {hashlib.sha256(current.blob).hexdigest()}",
        f"Baseline {BASELINE}  {BASE_SHA}",
        "Swift EVATheme.swift v1.0.4 at 854x480 vs two NTM1 SDK renders at 854x480.",
        "101 levels, 0 to 100. E changes confined to x=639..830 y=390..405.",
        "A/E/D/S/X1/X2 sprite masks unchanged. 25 non-E frame pairs identical (0/25/50/86/100).",
        "Mean absolute RGB channel error over the 192x16 window including background, scale 0..255.",
        f"Previous {avg1:.4f}   Current {avg2:.4f}   Reduction {(1 - avg2 / avg1) * 100:.2f}%",
        "End is the last pixel on y=398 that gained >3 green levels vs empty. -1 means empty.",
        f"Strictly increasing NTM end. Max end difference vs Swift {max(e[2] for e in errors)} px.",
        "",
        "pct  prev MAE   curr MAE   Swift   NTM",
    ]
    print("\n".join(lines))
    (REPORT / "e_battery.txt").write_text("\n".join(lines + rows) + "\n", encoding="utf-8")
    save_sheet(samples)


if __name__ == "__main__":
    main()
