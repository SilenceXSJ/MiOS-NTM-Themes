# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Check all six tracks at every integer SOC and compare E with Swift.

Generate build/reference-e/ with swift_reference.py --e-battery first.
The release binary uses none of these files.
"""

import hashlib
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from dashboard import BINARY, REPORT, ROOT, THEME, NtmPackage
from original import CODES
from PIL import Image, ImageDraw, ImageFont
from preview import render

# Fixed review window. Include every antialiased border pixel, no text.
AREA = (639, 390, 831, 406)
DISPLAY = (0, 1, 25, 50, 86, 100)


def mae(ref, test):
    return float(np.abs(np.asarray(ref, dtype=np.int16) - np.asarray(test, dtype=np.int16)).mean())


def green(bar):
    return np.asarray(bar, dtype=np.int16)[8, :, 1]


def save_sheet(rows):
    # Exact 2x integer magnification makes the partial-coverage pixels visible.
    sheet = Image.new("RGB", (953, 516), "#080e16")
    draw = ImageDraw.Draw(sheet)
    face = str(THEME / "fonts/SyncSansBold.ttf")
    title = ImageFont.truetype(face, 24)
    label = ImageFont.truetype(face, 19)
    draw.text((30, 22), "E   /   ECO       BATTERY", fill="#76f3ce", font=title)
    draw.text((921, 26), "854 x 480     /     2x", fill="#99acbc", font=label, anchor="rt")
    for j, text in enumerate(("Swift", "NTM   /   SDK")):
        draw.text((110 + 423 * j, 82), text, fill="#75ffcd" if j == 1 else "#d8e8f7", font=label)
    for i, (level, screens) in enumerate(rows):
        y = 132 + i * 62
        draw.line((30, y - 14, 921, y - 14), fill="#172436")
        draw.text((86, y + 16), f"{level}%", fill="#d8e8f7", anchor="rm", font=label)
        for j, screen in enumerate(screens):
            sheet.paste(screen.resize((384, 32), Image.Resampling.NEAREST), (110 + 423 * j, y))
    sheet.save(REPORT / "compare_e_battery.png")


def check_track(gear):
    pkg = NtmPackage(BINARY.read_bytes())
    count = (0, 0, 20, 12, 14, 10)[gear - 1]

    def track(pct):
        return np.asarray(render(pkg, gear, bat_pct=pct).crop(AREA), dtype=np.int16)

    empty = prev = track(0)
    endpoints = []
    for pct in range(1, 101):
        curr = track(pct)
        if count:
            lit = (pct * count + 50) // 100
            before = ((pct - 1) * count + 50) // 100
            changed = np.any(curr != prev)
            assert changed == (lit > before), (gear, pct, lit, before)
            # Compare every lit tile, not just transition times.
            row = np.max(curr[8] - empty[8], axis=1) > 35
            assert np.count_nonzero(row & ~np.r_[False, row[:-1]]) == lit, (gear, pct, lit)
        else:
            fill = np.flatnonzero(np.max(curr[8] - empty[8], axis=1) > 3)
            assert len(fill) and (not endpoints or fill[-1] > endpoints[-1]), (gear, pct)
            endpoints.append(fill[-1])
        prev = curr
    if count:
        # The tips must not touch on the widest row of X1's diamond cells.
        on = np.max(curr[2:13] - empty[2:13], axis=2) > 35
        runs = (on & ~np.pad(on[:, :-1], ((0, 0), (1, 0)))).sum(axis=1)
        assert np.all(runs == count), (gear, runs)
        summary = f"{count} separated tiles, exact rounded count and transition points"
    else:
        summary = "100 strictly increasing fill endpoints"
    return f"{CODES[gear - 1]:2}   101/101   " + summary


def compare_e(tracks):
    current = NtmPackage(BINARY.read_bytes())
    rows, samples = [], []
    last = None
    errors = []
    for level in range(101):
        filename = ROOT / "build/reference-e" / f"E-{level}.png"
        with Image.open(filename) as shot:
            assert shot.size == (854, 480)
            reference = shot.convert("RGB").crop(AREA)
        new_bar = render(current, 2, bat_pct=level).crop(AREA)
        current_error = mae(reference, new_bar)

        if level == 0:
            blank = (green(reference), green(new_bar))
        ends = []
        for bar, base in zip((reference, new_bar), blank, strict=True):
            hits = np.flatnonzero(green(bar) > base + 3)
            ends.append(int(hits[-1]) + AREA[0] if hits.size else -1)
        assert abs(ends[0] - ends[1]) <= 1, (level, ends)
        assert last is None or ends[1] > last, (level, ends, last)
        last = ends[1]
        errors.append((current_error, abs(ends[0] - ends[1])))
        rows.append(f"{level:3}   {current_error:8.4f}   {ends[0]:4}   {ends[1]:4}")
        if level in DISPLAY:
            samples.append((level, (reference, new_bar)))
    average, _ = np.mean(errors, axis=0)
    lines = [
        f"Package SHA256  {hashlib.sha256(current.blob).hexdigest()}",
        "Swift EVATheme.swift v1.0.4 and current NTM1 SDK at 854x480. Every integer SOC from 0 to 100%.",
        *tracks,
        "E-only comparison below. New background can affect the edge pixels.",
        "Mean absolute RGB channel error over the 192x16 window including background, scale 0..255.",
        f"NTM {average:.4f}   End matches Swift on {sum(e[1] == 0 for e in errors)} of 101 levels.",
        "End is the last pixel on y=398 that gained >3 green levels vs empty. -1 means empty.",
        f"Strictly increasing NTM end. Max end difference vs Swift {max(e[1] for e in errors)} px.",
        "",
        "pct    NTM MAE    Swift    NTM",
    ]
    print("\n".join(lines))
    (REPORT / "e_battery.txt").write_text("\n".join(lines + rows) + "\n", encoding="utf-8")
    save_sheet(samples)


if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=3) as pool:
        compare_e(list(pool.map(check_track, range(1, 7))))
