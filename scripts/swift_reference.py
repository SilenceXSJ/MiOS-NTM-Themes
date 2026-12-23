# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Render the Swift reference in a private copy of a compatible preview host.

This optional macOS check is entirely separate from the NTM builder. The host
needs the six-gear --dump-asuka-hud preview command. No original file is edited.
"""

import argparse
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "themes/xsj_eva_sync/assets"
CODES = ("E", "D", "S", "X1", "X2")


def patch(file, changes, marker=""):
    original = file.read_text(encoding="utf-8")
    start = original.index(marker)
    edited = original[start:]
    for before, after in changes:
        if before not in edited:
            raise ValueError(f"Incompatible Swift preview host: {file.name} is missing {before!r}")
        edited = edited.replace(before, after, 1)
    file.write_text(original[:start] + edited, encoding="utf-8")


def match_canvas(preview):
    """Keep the original EVA code and change only the host viewport and inputs."""
    marker = 'if let reviewDir = parseArg("--dump-asuka-hud")'
    patch(
        preview,
        [
            (
                'let screen = DashScreenProfile.fromKey(parseArg("--screen")) ?? .fiveInch',
                """let base = DashScreenProfile.fiveInch
    let screen = DashScreenProfile(id: base.id, displayName: base.displayName,
        width: 854, height: base.height, physicalInches: base.physicalInches,
        topInset: base.topInset, floatingAnchor: base.floatingAnchor,
        floatingKeepout: base.floatingKeepout, brand: base.brand, screenSize: base.screenSize)""",
            ),
        ],
        marker,
    )


def battery_sweep(preview):
    marker = 'if let reviewDir = parseArg("--dump-asuka-hud")'
    patch(
        preview,
        [
            ('for mode in ["cruise"] {', 'for percent in 0...100 {\n        let mode = "cruise"'),
            ("for gear in gears {", "for gear in gears where gear.raw == 1 {"),
            ("vehicleBatteryPercent: 86", "vehicleBatteryPercent: percent"),
            (r'"\(snap.vehicleGear.label)-\(mode).png"', r'"E-\(percent).png"'),
        ],
        marker,
    )
    # The stock contact sheet expects a full set of gears.
    text = preview.read_text(encoding="utf-8")
    start = text.index("        guard let sheet = composeReviewContactSheet", text.index(marker))
    end = text.index("    exit(0)", start)
    preview.write_text(text[:start] + "    }\n" + text[end:], encoding="utf-8")


SHIFT_FRAMES = (1, 5, 9, 12, 14, 16, 20, 24, 28, 30, 36, 42, 50, 56, 64, 70)


def shift_refs(preview):
    """Exercise the actual host gear-change detector, keeping the EVA renderer intact."""
    marker = 'if let reviewDir = parseArg("--dump-asuka-hud")'
    steps = ",".join(map(str, SHIFT_FRAMES))
    start = "            snap.timestamp = time.addingTimeInterval(-4)"
    stop = "            snap.timestamp = time\n            guard let pixels"
    text = preview.read_text()
    i = text.index(start, text.index(marker))
    j = text.index(stop, i)
    loop = """            let target = snap.vehicleGear
            let source = [1:6,2:1,3:2,5:3,6:5][gear.raw]!
            for tick in -4...71 {
                snap.vehicleGear = tick < 0 ? .fromNinebotRaw(source) : target
                snap.timestamp = time.addingTimeInterval(Double(tick)/60)
                guard let buffer = renderer.renderPixelBuffer(snapshot: snap, theme: .asukaSync, screenProfile: screen)
                    else { throw CocoaError(.fileWriteUnknown) }
                if [STEPS].contains(tick) {
                    guard let image = renderer.makeCGImage(from: buffer) else { throw CocoaError(.fileWriteUnknown) }
                    let file = String(format: "%@-%02d.png", target.label, tick)
                    try writePreviewPNG(image, to: dir.appendingPathComponent(file))
                }
            }
"""
    preview.write_text(
        text[:i]
        + loop.replace("STEPS", steps)
        + text[j:].replace("snap.timestamp = time", "snap.timestamp = time.addingTimeInterval(1.2)", 1)
    )


def render(host, path, jobs, sweep=False, native_width=False, shifts=False):
    with tempfile.TemporaryDirectory(prefix="eva-reference-") as tmp:
        copy = Path(tmp)
        shutil.copyfile(host / "Package.swift", copy / "Package.swift")
        for folder in ("Sources", "Tests"):
            shutil.copytree(host / folder, copy / folder)
        core = copy / "Sources/NinebotDashCore"
        shutil.copyfile(ART / "EVATheme.swift", core / "Themes/Community/AsukaSyncTheme.swift")
        for png in (ART / "src").glob("eva_stage_*.png"):
            shutil.copyfile(png, core / "Resources" / png.name)
        patch(
            core / "GeneratedThemeRegistry.swift",
            [
                ('case asukaSync = "asukasync"', 'case asukaSync = "eva"'),
                ("case .asukaSync: drawAsukaSyncTheme(", "case .asukaSync: drawEVATheme("),
            ],
        )
        patch(
            copy / "Sources/NinebotDashPreview/main.swift",
            [
                (
                    'for mode in ["cruise", "nav", "keepouts", "nav-keepouts", "map-enter", "nav-108-g", "load"]',
                    'for mode in ["cruise"]',
                ),
                (
                    "let speed = extreme ? 108.0 : (load && gear.raw >= 3 ? 86.0 : 54.0)",
                    "let speed = 48.0",
                ),
                (
                    "let watts = load ? (gear.raw == 1 ? -1100.0 : 4000.0) : gear.watts",
                    "let watts = 1850.0",
                ),
                ("peakPowerWatts: load ? 4000 : 3400", "peakPowerWatts: 4000"),
            ],
            'if let reviewDir = parseArg("--dump-asuka-hud")',
        )
        if not sweep:
            # Keep raw Swift IDs. The five-stage cycle wraps X2 -> E.
            patch(
                copy / "Sources/NinebotDashPreview/main.swift",
                [("for gear in gears {", "for gear in gears where gear.raw != 0 {")],
                'if let reviewDir = parseArg("--dump-asuka-hud")',
            )
        if sweep or native_width or shifts:
            match_canvas(copy / "Sources/NinebotDashPreview/main.swift")
        if shifts:
            shift_refs(copy / "Sources/NinebotDashPreview/main.swift")
        if sweep:
            battery_sweep(copy / "Sources/NinebotDashPreview/main.swift")
        subprocess.run(
            ["swift", "build", "--product", "NinebotDashPreview", "-c", "debug", "-j", str(jobs)],
            cwd=copy,
            check=True,
        )
        out = copy / "renders"
        subprocess.run(
            [str(copy / ".build/debug/NinebotDashPreview"), "--dump-asuka-hud", str(out)],
            cwd=copy,
            check=True,
            env={**os.environ, "TZ": "Asia/Shanghai"},
        )
        path.mkdir(parents=True, exist_ok=True)
        names = [f"E-{i}.png" for i in range(101)] if sweep else [f"{code}-cruise.png" for code in CODES]
        if shifts:
            names = [f"{code}-{step:02}.png" for code in CODES for step in SHIFT_FRAMES]
        for name in names:
            shutil.copyfile(out / name, path / name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", type=Path, help="Local trusted NinebotDash source tree")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--native-width", action="store_true", help="Match the 854-pixel NTM canvas")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--shifts", action="store_true", help="Full-screen transition samples at 854x480")
    mode.add_argument("--e-battery", action="store_true", help="E at 854x480 for each whole percent")
    parser.add_argument("--jobs", type=int, default=6)
    args = parser.parse_args()
    folder = "reference-shifts" if args.shifts else "reference-e" if args.e_battery else "reference"
    out = args.out or ROOT / "build" / folder
    render(args.host.resolve(), out.resolve(), args.jobs, args.e_battery, args.native_width, args.shifts)
