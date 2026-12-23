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
CODES = ("A", "E", "D", "S", "X1", "X2")


def patch(file, changes, marker=""):
    original = file.read_text(encoding="utf-8")
    start = original.index(marker)
    edited = original[start:]
    for before, after in changes:
        if before not in edited:
            raise ValueError(f"Incompatible Swift preview host: {file.name} is missing {before!r}")
        edited = edited.replace(before, after, 1)
    file.write_text(original[:start] + edited, encoding="utf-8")


def render(host, path, jobs):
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
        for code in CODES:
            name = code + "-cruise.png"
            shutil.copyfile(out / name, path / name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", type=Path, help="Local trusted NinebotDash source tree")
    parser.add_argument("--out", type=Path, default=ROOT / "build/reference")
    parser.add_argument("--jobs", type=int, default=6)
    args = parser.parse_args()
    render(args.host.resolve(), args.out.resolve(), args.jobs)
