# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Render real NTM frames. Only the comparison sheet reads Swift screenshots."""

import argparse
from pathlib import Path

from dashboard import BINARY, DASHBOARD, REPORT, ROOT, SLOTS, THEME, Meter, NtmPackage
from ntm_preview import render_9_scene_sheet, render_checks
from original import CODES
from PIL import Image, ImageDraw, ImageFont

# Same Date(timeIntervalSinceReferenceDate:) as the original Swift preview.
SOURCE_TIME = 41404.76
PREVIEWS = ROOT / "previews"


def render(package, gear, **telemetry):
    vm = Meter(package)
    dt = 1 / 60
    vm.state[SLOTS["secs"]] = SOURCE_TIME - dt
    vm.state[SLOTS["face"]] = 4 - dt
    return vm.render_frame(dict(DASHBOARD, gear_id=gear, **telemetry), dt_s=dt)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--swift-dir", type=Path, help="Folder of A-cruise.png through X2-cruise.png from the Swift host"
    )
    parser.add_argument("--sdk-sheets", action="store_true", help="Also run all four author SDK sheets")
    args = parser.parse_args()
    PREVIEWS.mkdir(exist_ok=True)
    REPORT.mkdir(exist_ok=True)
    if args.sdk_sheets:
        # dashboard already selects the bundled Noto subset for the host's
        # dynamic strings. The SDK default is a Windows-specific font path.
        blob = BINARY.read_bytes()
        render_checks(blob).save(REPORT / "sdk_charging.png")
        render_checks(blob, signals=True).save(REPORT / "sdk_signals.png")
        render_9_scene_sheet(BINARY, REPORT / "sdk_preview.png", REPORT / "sdk_modals.png")
    tmp = ROOT / "build" / "gallery"
    tmp.mkdir(parents=True, exist_ok=True)
    package = NtmPackage(BINARY.read_bytes())
    sheet = Image.new("RGB", (2 * 854 + 12, 3 * 480 + 24), (17, 23, 35))
    if args.swift_dir:
        with Image.open(args.swift_dir / "A-cruise.png") as first:
            refwidth = first.width
        assert refwidth in (848, 854)
        compare = Image.new("RGB", (refwidth + 20 + 854, 6 * (480 + 42)), (10, 15, 24))
        draw = ImageDraw.Draw(compare)
        font = ImageFont.truetype(str(THEME / "fonts/SyncSansBold.ttf"), 19)
    for i, code in enumerate(CODES):
        frame = render(package, i + 1)
        frame.save(tmp / (code + ".png"))
        if code == "D":
            frame.save(PREVIEWS / "eva.png")
        sheet.paste(frame, ((i % 2) * 866, (i // 2) * 492))
        if args.swift_dir:
            swift = Image.open(args.swift_dir / (code + "-cruise.png")).convert("RGB")
            assert swift.size == (refwidth, 480)
            y = i * 522
            for x, tag, image in (
                (0, "NinebotDash   /   Swift", swift),
                (refwidth + 20, "MiOS   /   NTM1 SDK", frame),
            ):
                draw.text((x + 16, y + 9), code, font=font, fill="#52f9bf")
                draw.text((x + 78, y + 9), tag, font=font, fill="#dfebfc")
                draw.text((x + 705, y + 9), f"{image.width} x {image.height}", font=font, fill="#97a9c0")
                compare.paste(image, (x, y + 42))
    sheet.save(PREVIEWS / "eva-six-gears.png")
    if args.swift_dir:
        compare.save(REPORT / "compare_swift_ntm.png")


if __name__ == "__main__":
    main()
