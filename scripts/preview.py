# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Render real NTM frames. Only the comparison sheet reads Swift screenshots."""

import argparse
from pathlib import Path

from dashboard import BINARY, DASHBOARD, REPORT, ROOT, SLOTS, THEME, Meter, NtmPackage
from design import GEARS
from ntm_preview import render_9_scene_sheet, render_checks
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


def cover():
    """One title tile; the other five tiles are full-size, unedited SDK frames."""
    image = Image.new("RGB", (854, 480), "#070d13")
    draw = ImageDraw.Draw(image)

    def label(x, y, text, size, col, heavy=False):
        face = "SyncSansHeavy.ttf" if heavy else "SyncSansBold.ttf"
        draw.text(
            (x, y),
            text,
            font=ImageFont.truetype(str(THEME / "fonts" / face), size),
            fill=col,
            anchor="ls",
        )

    mint = "#6CF2C5"
    for i in range(12):
        x = 53 + 19 * i
        draw.polygon([(x, 58), (x + 7, 44), (x + 19, 44), (x + 12, 58)], mint)
    label(615, 58, "MiOS   /   TFT", 23, mint)
    draw.line((54, 85, 801, 85), "#2B474C", 2)
    label(47, 250, "EVA", 165, "#F2F8FA", True)
    label(420, 250, "SYNC", 115, mint, True)
    label(54, 318, "E     /     D     /     S     /     X1     /     X2", 34, "#BBCDD6")
    draw.line((54, 375, 801, 375), "#2B474C", 2)
    label(54, 432, "5 INCH      854 x 480", 24, "#90A6B0")
    label(612, 432, "NTM1   /   SDK", 23, "#90A6B0")
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--swift-dir", type=Path, help="Folder of E-cruise.png through X2-cruise.png from the Swift host"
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
    sheet.paste(cover(), (0, 0))
    if args.swift_dir:
        with Image.open(args.swift_dir / "E-cruise.png") as first:
            refwidth = first.width
        assert refwidth in (848, 854)
        compare = Image.new("RGB", (refwidth + 20 + 854, len(GEARS) * (480 + 42)), (10, 15, 24))
        draw = ImageDraw.Draw(compare)
        font = ImageFont.truetype(str(THEME / "fonts/SyncSansBold.ttf"), 19)
    for i, (gear, code) in enumerate(GEARS.items()):
        frame = render(package, gear)
        frame.save(tmp / (code + ".png"))
        if code == "D":
            frame.save(PREVIEWS / "eva.png")
        sheet.paste(frame, (((i + 1) % 2) * 866, ((i + 1) // 2) * 492))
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
    sheet.save(PREVIEWS / "eva-five-gears.png")
    if args.swift_dir:
        compare.save(REPORT / "compare_swift_ntm.png")


if __name__ == "__main__":
    main()
