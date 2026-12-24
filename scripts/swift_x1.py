# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Run the bundled original Swift joints and camera at 854 x 480, without a display."""

import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from dashboard import THEME
from original import RECTS, section

# Only the small DashCanvas environment is stubbed. mPx = 1 x at 854 x 480.
# The neutral pose is the sprite root: a zero-spin sole joint is an identity.
HEADER = """
import Foundation
struct DashPoint { let x, y: Double }
struct DashRect {
    let x, y, width, height: Double
    var midX: Double { x + width * 0.5 }
    var midY: Double { y + height * 0.5 }
}
let DASH_PI = Double.pi
struct Context { let metrics = 1.0 }
struct EVAFrame {
    let screen = DashRect(x: 0, y: 0, width: 854, height: 480)
    let ctx = Context()
}
func dMin(_ a: Double, _ b: Double) -> Double { min(a,b) }
func dMax(_ a: Double, _ b: Double) -> Double { max(a,b) }
func dAbs(_ x: Double) -> Double { abs(x) }
func dSin(_ a: Double) -> Double { sin(a) }
func dCos(_ a: Double) -> Double { cos(a) }
func mPx(_ factor: Double, _ x: Double) -> Double { factor * x }
func smoothstep(_ t: Double) -> Double {
    let x = min(1.0,max(0.0,t))
    return x*x*(3-2*x)
}
func lerpPoint(_ a: DashPoint, _ b: DashPoint, _ t: Double) -> DashPoint {
    DashPoint(x:a.x+(b.x-a.x)*t,y:a.y+(b.y-a.y)*t)
}
"""

MAIN = """
let frame = EVAFrame()
private let body = asukaSpriteRoot(portrait, 646, 900, 0)
let mouth = asukaX1MouthCenter(asukaX1FacePose(body,asukaX1ReleaseAt))
while let line = readLine() {
    let values = line.split(separator: " ").map { Double($0)! }
    let phase = values[0]
    let release = phase - asukaX1ReleaseAt
    let face = asukaX1FacePose(body,phase)
    let camera = release >= 0 ? asukaX1Camera(frame,mouth,release,values[1]) : nil
    let x = camera == nil ? 0.0 : camera!.at.x - camera!.origin.x
    let y = camera == nil ? 0.0 : camera!.at.y - camera!.origin.y
    let zoom = (camera?.scale ?? 1.0) - 1.0
    let p = asukaX1MouthCenter(face)
    print(x,y,zoom,face.opening,p.x+x+(p.x-427)*zoom,p.y+y+(p.y-240)*zoom)
}
"""


def swift_camera(samples):
    """Each input pair is (source face phase, normalized camera energy)."""
    assert (THEME / "assets/EVATheme.swift").is_file()
    chunks = [
        section("private func evaDistance(", "private struct EVAFrame"),
        section("private struct AsukaX1Projection", "private func asukaX1Project("),
        section("private struct AsukaSpritePose", "private func asukaSpriteDraw("),
        section("private let asukaX1MouthRim", "// The sockets"),
        section("private let asukaX1ReleaseAt", "private func asukaX1MouthBurst("),
        section("private func asukaX1Camera(", "private func asukaX1Wave("),
    ]
    p = RECTS["X1"]
    portrait = f"let portrait = DashRect(x: {p.x},y: {p.y},width: {p.w},height: {p.h})"
    with TemporaryDirectory() as directory:
        src = Path(directory) / "main.swift"
        src.write_text("\n".join([HEADER, *chunks, portrait, MAIN]), encoding="utf-8")
        text = "".join(f"{phase} {energy}\n" for phase, energy in samples)
        result = subprocess.run(
            ["swift", str(src)], input=text, text=True, stdout=subprocess.PIPE, check=True
        )
    rows = [tuple(map(float, line.split())) for line in result.stdout.splitlines()]
    assert len(rows) == len(samples)
    return rows
