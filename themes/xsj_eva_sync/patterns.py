# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Five original underlays. D retains evaBackdrop's honeycomb and calibrated radar."""

import math

from design import colors

from shared.scene import state as E


def calibration(k, ink):
    x, y = 492, 193
    for j in range(6):
        radius = 158 + 46 * j
        k.arc(x, y, radius, 0, 360, ink, 1.25, 0.18 if j % 3 == 0 else 0.115)
        if j % 3 == 0:
            k.arc(x, y, radius + 5, 0, 360, ink, 1, 0.08)
        with k.repeat(8) as block:
            angle = k.let(4, block * math.pi / 4)
            for tick in range(6):
                major = tick == 0
                length = 8 if major else 3
                k.poly(
                    [(radius - length, 0), (radius, 0)],
                    x,
                    y,
                    ink,
                    angle=angle + tick * math.pi / 24,
                    mode=2,
                    w=1.35 if major else 1.25,
                    a=0.23 if major else 0.13,
                )
    with k.repeat(16) as i:
        k.poly([(140, 0), (540, 0)], x, y, ink, angle=i * math.pi / 8, mode=2, a=0.085)
    with k.repeat(13) as i:
        cx = k.let(4, 24 + 64 * i)
        with k.repeat(6) as j:
            cy = k.let(5, 64 + 64 * j)
            k.poly([(-3.5, 0), (3.5, 0)], cx, cy, ink, mode=2, w=1.35, a=0.22)
            k.poly([(0, -3.5), (0, 3.5)], cx, cy, ink, mode=2, w=1.35, a=0.22)


def liquid(k, ink, secondary):
    # Adjacent Q4 paths share the exact point at x=424. No screen-sized sprite.
    for j in range(16):
        pts = []
        for x in range(-8, 865, 12):
            v = (
                12 * math.sin(0.020 * x - 0.20 * j)
                + 8 * math.sin(0.010 * x + 0.33 * j)
                + 3 * math.sin(0.033 * x + 0.12 * j)
            )
            pts.append((x, 18 + j * 27 + v))
        major = j % 4 == 0
        for part in (pts[:37], pts[36:]):
            k.polyline(part, ink, 1.7 if major else 1.25, 0.145 if major else 0.095)
    for x, y, r in (
        (53, 75, 4),
        (81, 308, 5),
        (233, 120, 6),
        (240, 101, 2),
        (268, 286, 4),
        (311, 170, 6),
        (329, 307, 3),
        (604, 184, 5),
        (659, 216, 8),
        (668, 196, 3),
        (699, 78, 5),
        (692, 97, 2),
        (765, 144, 10),
        (779, 119, 4),
        (798, 251, 5),
        (812, 239, 2),
    ):
        k.arc(x, y, r, 0, 360, secondary, 1.3, 0.20)
        if r >= 5:
            k.arc(x, y, r - 2, 204, 254, secondary, 1.2, 0.27)


def thrust(k, ink):
    guide = [(3, 18), (131, 219), (6, 417)]
    with k.repeat(12) as i:
        x = (i - 1) * 82 + 12
        k.poly(guide, x, 0, ink, mode=2, w=1.55, a=0.115)
        k.poly(guide, x + 13, 0, ink, mode=2, a=0.07)
        with k.when(i % 3, "==", 1):
            k.poly(guide, x, 0, ink, mode=2, w=1.55, a=0.09)
        for j in range(5):
            y = 69 + j * 74
            dx = 124 - abs(y - 219) * 0.63
            k.poly([(dx - 7, y - 8), (dx, y), (dx - 7, y + 8)], x, 0, ink, mode=2, w=2.3, a=0.23)
    for y in (74, 147, 219, 293, 365):
        k.line(0, y, 854, y, ink, 1, 0.075)


def at_field(k, ink, secondary):
    with k.repeat(10) as i:
        radius = 89 + 39 * i
        with k.when(i % 3, "==", 1):
            k.ring(416, 195, radius, ink, 2.6, 0.40)
        with k.when(i % 3, "!=", 1):
            k.ring(416, 195, radius, ink, 1.7, 0.28)
        k.ring(416, 195, radius + 6, ink, 1.1, 0.155)
        with k.when(i % 3, "==", 2):
            k.ring(416, 195, radius + 14, secondary, 1, 0.11)
    with k.repeat(8) as i:
        k.poly(
            [(102, 0), (552, 0)],
            416,
            195,
            ink,
            angle=math.pi / 8 + i * math.pi / 4,
            mode=2,
            w=1.5,
            a=0.18,
        )


def restraints(k, ink, hot):
    ridge = [
        (-102, -204),
        (-35, -79),
        (6, -51),
        (-8, -51),
        (35, 0),
        (-2, 35),
        (9, 35),
        (-32, 71),
        (-116, 206),
    ]
    for side in (-1, 1):
        with k.repeat(4) as i:
            x = k.let(4, 450 + side * (72 + 111 * i))
            k.poly(ridge, x, 215, ink, side, 1, mode=2, w=2.3, a=0.33)
            for j in range(3):
                k.poly(
                    [(35, 0), (6, -38), (16, -17), (18, -17)],
                    x + side * 7 * j,
                    215,
                    hot,
                    side,
                    1,
                    a=0.23,
                )
            for j in (1, 2):
                k.poly(ridge, x + side * 37 * j, 215, ink, side, 1, mode=2, w=1.6, a=0.21)
    marks = [(600, 402), (689, 234), (678, 245), (806, 33), (720, 215), (732, 203)]
    with k.repeat(3) as i:
        k.poly(marks, i * 16, 0, ink, a=0.14)
        k.poly(marks, i * 16, 0, hot, mode=1, w=1.1, a=0.14)


def underlay(k, g):
    ink, secondary, hot, _, _ = colors(g)
    if g == 1:
        calibration(k, ink)
    elif g == 2:
        liquid(k, ink, secondary)
    elif g == 4:
        thrust(k, ink)
    elif g == 5:
        at_field(k, ink, secondary)
    elif g == 6:
        restraints(k, ink, hot)
    # Only attenuate behind telemetry. All instruments and art are drawn later.
    # During the wipe the common HUD fade already darkens these two strips.
    with k.when(E("paint"), "==", 0):
        k.grad(0, 25, 854, 40, "BG", "GLASS", 0.80)
        k.grad(0, 368, 854, 49, "GLASS", "BG", 0.88)
    for x, y, rx, ry in (
        (174, 196, 170, 106),
        (739, 350, 154, 118),
        (151, 358, 179, 69),
        (143, 77, 159, 45),
    ):
        oval = [(rx * math.cos(i * math.pi / 16), ry * math.sin(i * math.pi / 16)) for i in range(32)]
        for scale in (1, 0.83, 0.68):
            k.poly(oval, x, y, "BG", scale, scale, a=0.17)
