# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Compare the Swift and SDK waveforms at the same input time."""

import argparse
import base64
import os
import tempfile
from pathlib import Path

from dashboard import BINARY, REPORT, ROOT, NtmPackage
from design import GEARS
from PIL import Image
from playwright.sync_api import sync_playwright
from preview import render

BUILD = ROOT / "build"
SWIFT = BUILD / "reference"
ROI = (24, 302, 292, 380)


def headings(target):
    chrome = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    labels = Path(__file__).with_name("wave_labels.js").read_text(encoding="utf-8")
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=chrome if Path(chrome).is_file() else None)
        page = browser.new_page(offline=True)
        target.write_bytes(base64.b64decode(page.evaluate(labels)))
        browser.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--swift-dir", type=Path, default=SWIFT)
    args = parser.parse_args()
    package = NtmPackage(BINARY.read_bytes())
    with tempfile.TemporaryDirectory() as tmp:
        plate = Path(tmp) / "plate.png"
        headings(plate)
        with Image.open(plate) as base:
            sheet = base.convert("RGB")
    for i, (gear, code) in enumerate(GEARS.items()):
        with Image.open(args.swift_dir / f"{code}-cruise.png") as original:
            assert original.size == (854, 480)
            for x, frame in [(140, original), (698, render(package, gear))]:
                crop = frame.crop(ROI).convert("RGB").resize((536, 156), Image.Resampling.NEAREST)
                sheet.paste(crop, (x, 110 + i * 174))
    REPORT.mkdir(exist_ok=True)
    sheet.save(REPORT / "compare_waves.png")


if __name__ == "__main__":
    main()
