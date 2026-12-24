# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Export a local, synchronized Swift/NTM inspection sheet. No image resampling."""

import argparse
import base64
import hashlib
import io
import json
from pathlib import Path

import numpy as np
from dashboard import BINARY, DASHBOARD, REPORT, NtmPackage
from design import GEARS
from PIL import Image
from preview import SOURCE_TIME, render
from vector_meter import VectorMeter

TEMPLATE = Path(__file__).with_suffix(".html")


def encode(data):
    return "data:image/png;base64," + base64.b64encode(data).decode("ascii")


def spikes(frame):
    # Segment the saturated violet and green bars independently of the darker
    # ground and lance. This checks the silhouette, not whole-screen fidelity.
    red, green, blue = np.asarray(frame.convert("RGB"), dtype=float)[319:375, 30:284].transpose(2, 0, 1)
    violet = (blue > 165) & (red > 102) & (red > 1.19 * green)
    lime = (green > 159) & (green > 1.19 * red) & (blue < 118)
    return violet | lime


def overlap(a, b):
    return int((a & b).sum()) / int((a | b).sum())


def export(path, swift, output, report=None):
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    package = NtmPackage(data)
    frames = {}
    lines = [
        f"NTM SHA256  {digest}",
        f"Swift 854x480 and NTM 854x480. Time {SOURCE_TIME} s, speed {DASHBOARD['speed']} km/h, "
        f"power {DASHBOARD['power_w']} W, SOC {DASHBOARD['bat_pct']}%.",
        "X1 violet/lime silhouette IoU, x 30..283, y 319..374, identical thresholds for all three images.",
        "This is a single-frame measurement in the simulator, not a hardware result.",
    ]
    for gear, name in GEARS.items():
        source = (swift / f"{name}-cruise.png").read_bytes()
        frame = render(package, gear, meter=VectorMeter)
        with Image.open(io.BytesIO(source)) as swift_frame:
            if swift_frame.size != frame.size or frame.size != (854, 480):
                raise ValueError(f"{name} requires native-size Swift and package frames")
            if name == "X1":
                ref = spikes(swift_frame)
                raw = spikes(render(package, gear))
                vector = spikes(frame)
                lines += [
                    f"Swift mask {ref.sum()} px",
                    f"SDK Pillow mask {raw.sum()} px, IoU {overlap(ref, raw):.6f}",
                    f"SDK with Skia vectors mask {vector.sum()} px, IoU {overlap(ref, vector):.6f}",
                ]
        png = io.BytesIO()
        frame.save(png, format="PNG")
        frames[name] = [encode(source), encode(png.getvalue())]
    html = TEMPLATE.read_text(encoding="utf-8").replace("@SHA@", digest)
    output.write_text(
        html.replace("@FRAMES@", json.dumps(frames, separators=(",", ":"))), encoding="utf-8"
    )
    if report:
        report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", type=Path, default=BINARY)
    parser.add_argument("--swift-dir", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--report", type=Path, nargs="?", const=REPORT / "vector.txt")
    args = parser.parse_args()
    export(args.package, args.swift_dir, args.out, args.report)


if __name__ == "__main__":
    main()
