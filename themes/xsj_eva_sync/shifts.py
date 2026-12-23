# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Native overlays for the six targets of renderAsukaGearTransition."""

import math
import re

from design import GEARS, colors
from drive import nameplate
from original import SWIFT, field, section

from shared.scene import clamp, ease, sin, smooth
from shared.scene import state as E

STEPS = ("BlastDoors", "LCLWave", "HexCascade", "CombatGlitch", "OctWarpPortal", "XSlashShatter")
TITLE_END = float(field(SWIFT, r"let asukaX1PortalTitleEnd = ([.\d]+)"))


def caption(g):
    text = section("private func eva" + STEPS[g - 1] + "(", "\n}")
    label, start, end = re.search(r'evaShiftTitle\(c, s, "([^"]+)", ([.\d]+), ([\w.]+)\)', text).groups()
    return label, float(start), TITLE_END if end == "asukaX1PortalTitleEnd" else float(end)


def shift(k):
    k.annotate("shift")
    with k.when(E("shift"), "<", 1):
        t = k.let(0, E("shift"))
        a = k.let(1, smooth(E("iris")))
        # Keep actual speed, alarms, the status inset and the footer in place.
        k.view("art")
        k.clip(296, 40, 339, 377)
        k.rect(296, 40, 339, 377, "DEEP", a)
        gate = k.let(5, 228 + E("direction") * (0.5 - t) * 378)
        k.line(296, gate, 635, gate, "INK", 2, 4 * t * (1 - t))
        for g, code in GEARS.items():
            c, d, r, core, bg = colors(g)
            with k.when(E("target"), "==", g):
                k.annotate("shift_" + code)
                if g == 1:
                    closure = k.let(2, ease(t / 0.36) * (1 - ease((t - 0.44) / 0.56)))
                    for side in (-1, 1):
                        x = 465 + side * 171 * (1 - closure)
                        k.xform(x, 0, closure)
                        k.poly(
                            [
                                (0, 54),
                                (53, 54),
                                (177, 124),
                                (177, 412),
                                (12, 412),
                                (0, 296),
                                (25, 245),
                                (0, 194),
                            ],
                            0,
                            0,
                            bg,
                            side,
                            1,
                        )
                        k.line(0, 53, 0, 411, d, 3)
                        k.line(13 * side, 73, 13 * side, 393, c, 1.5)
                    k.reset()
                elif g == 2:
                    h = k.let(2, 420 - clamp(t / 0.8) * 420)
                    k.grad(296, h, 339, 135, c, "GLASS", a * 0.61)
                    for j in range(3):
                        pts = [(i * 12, math.sin(i * 0.37 + j) * 9) for i in range(30)]
                        k.poly(pts, 296, h + j * 8, c if j else d, mode=2, w=2, a=a)
                    for j in range(8):
                        k.dot(307 + 44 * j, h - 26 - 21 * sin(t, 12, j), j % 3 + 2, c, a)
                elif g == 3:
                    k.view()
                    k.grid(2, c, d, t, 0.97)
                    k.view("art")
                    k.line(289 + 345 * t, 49, 324 + 345 * t, 417, c, 4, a)
                    k.glow(310 + 345 * t, 233, 79, c, 0.56 * a)
                elif g == 4:
                    for j in range(9):
                        x = 310 + 55 * sin(t, 52, j * 1.91)
                        k.rect(x, 58 + j * 41, 306, 7 + j % 4 * 3, c if j % 2 else d, 0.38 * a)
                    for s in (-1, 1):
                        k.line(464 + s * 158, 57, 464 + s * 83, 233, c, 4, a)
                        k.line(464 + s * 83, 233, 464 + s * 158, 399, r, 4, a)
                elif g == 5:
                    for j in range(3):
                        q = (t * 1.6 + j / 3) % 1
                        k.ring(465, 232, 39 + 179 * q, c if j != 1 else d, 4 - j, 4 * q * (1 - q) * a)
                    k.glow(465, 232, 137, c, a * 0.43)
                else:
                    for s in (-1, 1):
                        for j in range(3):
                            q = ease((t - j * 0.06) / 0.26)
                            x = 465 - s * 189
                            k.line(
                                x,
                                59 + j * 9,
                                x + s * 378 * q,
                                59 + j * 9 + 312 * q,
                                r if j == 0 else c,
                                7 - j * 2,
                                a,
                            )
                    k.glow(465, 230, 94, "PEACH", a * 0.52)
                label, start, end = caption(g)
                al = k.let(3, smooth((t - start) / 0.16) * (1 - smooth((t - end + 0.20) / 0.20)))
                k.xform(0, 0, al)
                k.rect(297, 149, 338, 176, "DEEP", 0.76)
                k.text(1, 465, 176, label, c, 1)
                k.text(5, 465, 234, code, core, 1)
                nameplate(k, g, 419, 292, c)
                k.reset()
        k.unclip()
        k.view()
