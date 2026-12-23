# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Mechanical layers from evaStageHardware, evaImpactField and evaReticle."""

import math
import re

from design import GEARS, colors
from original import DECK, FOOT, MARGIN, POCKET, RECTS, SWIFT, TOP, WX, H, W, field, section

from shared.scene import clamp, local, sin, wave
from shared.scene import reg as R
from shared.scene import state as E

T, PHASE, BOOST, BRAKE, IRIS, ENTER = [local(i) for i in range(6)]
HW = (DECK.x + DECK.w + POCKET.x) / 2
OY = (
    TOP
    + MARGIN
    + FOOT
    - 360 * min((POCKET.x - DECK.x - DECK.w - 2 * MARGIN) / 320, (FOOT - TOP - MARGIN) / 360)
) / 2
UNIT = (FOOT - TOP - MARGIN) / 360


def contour(key):
    data = field(SWIFT, rf"private let eva{key} = evaContour\(\[([^\]]+)\]")
    values = [float(t) for t in data.split(",")]
    return list(zip(values[::2], values[1::2]))


def field_paths(g):
    """Run the original moveTo, lineTo, quadTo and evaStreak coordinates through Q4."""
    fx = section("private func eva" + ("Lance" if g == 5 else "Blade") + "Field()", "return EVAImpact(")
    pts = []
    for cmd, vals in re.findall(r"field\.(moveTo|lineTo|quadTo|close)\(([^)]*)\)", fx):
        if cmd == "close":
            yield "field", pts
            pts = []
        elif cmd == "quadTo":
            ax, ay = pts[-1]
            bx, by, cx, cy = map(float, vals.split(","))
            for j in range(1, 8):
                v = j / 7
                u = 1 - v
                pts.append(
                    (u * u * ax + 2 * u * v * bx + v * v * cx, u * u * ay + 2 * u * v * by + v * v * cy)
                )
        else:
            pts.append(tuple(map(float, vals.split(","))))
    for key, values in re.findall(r"evaStreak\((field|cores|cuts), ([^)]*)\)", fx):
        x, y, dx, dy, half = map(float, values.split(","))
        k = half / max(1, math.hypot(dx, dy))
        nx, ny = -dy * k, dx * k
        yield (
            key,
            [
                (x, y),
                (x + 0.28 * dx + nx, y + 0.28 * dy + ny),
                (x + dx, y + dy),
                (x + 0.40 * dx - 0.57 * nx, y + 0.40 * dy - 0.57 * ny),
            ],
        )


def field_art(k, g):
    c, d, r, _, _ = colors(g)
    rect = RECTS[GEARS[g]]
    x = rect.x + rect.w / 2
    y = rect.y + rect.h / 2
    scale = rect.h / 400
    for i, (key, pts) in enumerate(field_paths(g)):
        ink = c if key == "field" else "DEEP" if key == "cuts" else "NITRO_FX" if g == 6 else d
        if key == "field" and i >= 2:
            ink = (r if g == 6 else d) if pts[0][0] > 0 or g == 6 else c
        opacity = (0.57 if i < 2 else 0.34) + 0.14 * BOOST if key == "field" else 0.8
        k.poly(pts, x, y, ink, scale, scale, a=opacity)
    if g == 5:
        for side in (-1, 1):
            a, b = (196, 362) if side < 0 else (396, 291)
            reach, lift = (285, 244) if side < 0 else (358, 212)
            wing = [(0, 0), (76, -126), (reach, -lift), (reach - 48, -lift + 58), (133, -42), (67, -45)]
            u = rect.h / 900
            for mode, ink in ((0, c), (1, d)):
                k.poly(
                    wing,
                    rect.x + a * u,
                    rect.y + b * u,
                    ink,
                    side * u,
                    u,
                    mode=mode,
                    w=1.6,
                    a=0.38 + mode * 0.39,
                )
        k.line(rect.x + 16, 365, rect.x + 84, 0, d, 2.4, 0.98)
        k.line(rect.x + 19, 365, rect.x + 87, 0, core_ink(g), 1, 0.73)
        k.glow(rect.x + 86, 62, 19, r, 0.55 + 0.23 * wave(T, 2))
    else:
        k.glow(383, 255, 106, "EMBER", 0.4 + 0.45 * E("demand"))
        k.line(0, 306, 373, 215, r, 2, 0.52 + 0.29 * BOOST)
    for s in (-1, 1):
        for j in range(4):
            xx = 427 + s * (302 + 11 * j)
            k.line(xx, 36, xx - 42 * s, 125, "BG", 5, 0.79)


def core_ink(g):
    return colors(g)[3]


def truss(k, x, y, end_x, end_y, width, bays, ink):
    x, y = HW + x * UNIT, OY + y * UNIT
    ex, ey = HW + end_x * UNIT, OY + end_y * UNIT
    pts = [(x, y), (x + width, y), (ex + width, ey), (ex, ey)]
    k.poly(pts, 0, 0, "BG", a=0.77)
    k.poly(pts, 0, 0, ink, mode=1, w=1.6, a=0.62)
    web = [(x, y)]
    for i in range(bays):
        u = i / bays
        v = (i + 1) / bays
        web.extend(((x + (ex - x) * u + width, y + (ey - y) * u), (x + (ex - x) * v, y + (ey - y) * v)))
    k.polyline(web, ink, 1.3, 0.48)


def jaw_at(k, x, y, s, move, c, d):
    k.poly([(-12, -5), (6, -5), (6, 5), (-12, 5)], x, y, c, s, 1, a=0.58)
    k.xform(s * move, 0)
    for mode, ink in ((0, "SURFACE"), (1, c)):
        k.poly(
            contour("Jaw"), x, y, ink, s * UNIT, UNIT, mode=mode, w=1.5, a=0.91 if mode == 0 else 0.83
        )
    k.dot(x + 12 * s, y, 3, d)
    k.reset()


def reticle(k, x, y, c, d, t):
    # evaReticle. The angular clock changes continuously even when stopped.
    rot = k.let(4, (t * 0.5) % math.tau)
    sweep = k.let(5, (t * 1.65) % math.tau)
    for i in range(18):
        k.poly(
            [(0, 0), (176, 0), (176 * math.cos(0.049), -176 * math.sin(0.049))],
            x,
            y,
            d,
            angle=sweep - i * 0.048,
            a=0.14 * (1 - i / 18),
        )
    k.poly([(0, 0), (180, 0)], x, y, d, angle=sweep, mode=2, w=1.6, a=0.59)
    for j in range(4):
        a = 90 * j - rot * 180 * 0.65 / math.pi
        k.arc(x, y, 196, a, a + 52, c, 10, 0.22)
        k.arc(x, y, 196, a, a + 52, c, 4.4, 0.86)
    # Each quarter has the same calibrated tick pattern.
    for j in range(72):
        a = j * math.pi / 36
        r = 173 if j % 6 == 0 else 181
        k.poly([(r, 0), (186, 0)], x, y, c, angle=rot + a, mode=2, w=1.6, a=0.64)
    for rad, ink, angle, width, alpha in [
        (168, c, rot + math.pi / 8, 10, 0.45),
        (168, c, rot + math.pi / 8, 4, 1),
        (168, "white3", rot + math.pi / 8, 1.7, 0.91),
        (150, d, -rot * 0.73, 6, 0.22),
        (150, d, -rot * 0.73, 2.3, 0.86),
    ]:
        k.poly(
            [(rad * math.cos(i * math.pi / 4), rad * math.sin(i * math.pi / 4)) for i in range(8)],
            x,
            y,
            ink,
            angle=angle,
            mode=1,
            w=width,
            a=alpha,
        )


def gantry(k, g, c, d):
    r = colors(g)[2]
    coord = RECTS[GEARS[g]]
    focus = max(-26, min(27, (coord.x + coord.w * 0.5 - HW) / UNIT + 5))
    x = HW + focus * UNIT
    if g == 1:
        cy = OY + 140 * UNIT
        k.dot(x, cy, 130, c, 0.18)
        k.arc(x, cy, 130, 0, 359.9, c, 2, 0.76)
        k.arc(x, cy, 102, 0, 359.9, c, 1.3, 0.28)
        phase = E("speedFrac") * 9 - BRAKE * 4
        a = k.let(4, (T * 4.5 + phase) % 360)
        iris = k.let(5, (T * 1.08 + phase * 0.24) * (math.pi / 180) + PHASE * (math.pi / 3))
        for step in range(6):
            k.poly(
                [
                    (119, 0),
                    (91 * math.cos(0.31), 91 * math.sin(0.31)),
                    (57 * math.cos(0.52), 57 * math.sin(0.52)),
                ],
                x,
                cy,
                c,
                angle=iris + step * math.pi / 3,
                mode=2,
                w=1.4,
                a=0.28,
            )
        for j in range(2):
            k.arc(x, cy, 139, a + 180 * j, a + 180 * j + 63, d, 2, 0.74)
            k.arc(x, cy, 123, (-a - 180 * j + 14) % 360, (-a - 180 * j + 14) % 360 + 51, c, 1.5, 0.65)
        for s in (-1, 1):
            u = s * 146
            truss(k, u - 9, 6, u - 9, 352, 18, 18, c)
            jaw_at(
                k,
                HW + u * UNIT,
                OY + (106 if s < 0 else 169) * UNIT,
                -s,
                3 * wave(T, 0.132) + 2 * E("demand"),
                c,
                d,
            )
    if g == 2:
        top = OY + 14 * UNIT
        for side in (-1, 1):
            u = HW + side * 123 * UNIT
            k.line(u, top, u, top + 331 * UNIT, c, 2, 0.85)
            k.poly(contour("TankDuct"), HW, OY, c, side * UNIT, UNIT, mode=2, w=1.6, a=0.76)
            k.poly(contour("TankShoulder"), HW, OY, c, side * UNIT, UNIT, mode=1, w=1, a=0.41)
            for j in range(3):
                k.rect(HW + side * (135 if side > 0 else 145), OY + 85 + j * 22, 10, 5.5, c, 0.86)
        k.clip(HW - 123 * UNIT, top, 246 * UNIT, 331 * UNIT)
        k.grad(HW - 123 * UNIT, top, 123 * UNIT, 331 * UNIT, c, "GLASS", 0.23, False)
        k.grad(HW, top, 123 * UNIT, 331 * UNIT, "GLASS", c, 0.23, False)
        drift = k.let(4, (6 + 3 * E("speedFrac")) * sin(T * 0.44 + 0.25 * E("demand")))
        for j in range(4):
            k.poly(
                [(0, 13), (20, 13), (120, 347), (83, 347)],
                HW - 197 + j * 86 + drift,
                OY,
                d,
                UNIT,
                UNIT,
                a=0.075 + 0.025 * sin(T, 0.63, j),
            )
        for j in range(2):
            pts = []
            for u in range(17):
                a = (u % 8) / 8 if u < 16 else 1
                x0, y0, x1, y1, x2, y2 = (-124, 0, -46, 11, 1, 3) if u < 8 else (1, 3, 75, -9, 124, 2)
                pts.append(
                    (
                        (1 - a) ** 2 * x0 + 2 * (1 - a) * a * x1 + a * a * x2,
                        (1 - a) ** 2 * y0 + 2 * (1 - a) * a * y1 + a * a * y2,
                    )
                )
            k.poly(pts, HW, OY + 45 + j * 8 + 3 * sin(T, 0.70), c, mode=2, w=1.5, a=0.32 - 0.14 * j)
        for j in range(6):
            rise = k.let(4, (T * 0.082 + PHASE + j * 0.618) % 1)
            xx = (-95 if j % 2 == 0 else 97) + 7 * sin(rise, math.tau, j)
            k.arc(
                HW + xx * UNIT,
                top + 331 * UNIT * (1 - rise),
                4 + (j * 3) % 7,
                0,
                359.9,
                d,
                1.5,
                (0.45 + 0.22 * BRAKE) * sin(rise, math.pi),
            )
        k.unclip()
    if g == 3:
        reticle(k, coord.x + coord.w * 0.5, TOP + DECK.h * 0.508, c, d, T)
    if g == 4:
        strength = k.let(4, 0.47 + E("demand") * (0.36 + 0.17 * sin(T, 6.4)))
        k.poly(contour("Horn"), x, OY, c, UNIT, UNIT, a=0.13)
        k.poly(contour("Horn"), x, OY, c, UNIT, UNIT, mode=1, w=1.6, a=0.79)
        k.poly(contour("Crown"), x, OY, c, UNIT, UNIT, mode=2, w=2, a=0.72)
        for side in (-1, 1):
            sx = side * UNIT
            k.poly(contour("JetPauldron"), HW, OY, c, sx, UNIT, a=0.11)
            k.poly(contour("JetPauldron"), HW, OY, c, sx, UNIT, mode=1, w=2.1, a=0.85)
            k.poly(contour("JetSeams"), HW, OY, c, sx, UNIT, mode=2, w=1.35, a=0.66)
            for j in range(3):
                px = HW + sx * (129 - 2 * j)
                y = OY + (207 + j * 13) * UNIT
                k.line(px, y, px - sx * 26, y + 12 * UNIT, c, 1.6, 0.44)
            k.poly(contour("JetIntake"), HW, OY, d, sx, UNIT, a=strength * 0.20)
            k.poly(contour("JetIntake"), HW, OY, d, sx, UNIT, mode=1, w=1.7, a=strength)
            k.glow(x + 94 * sx, OY + 134 * UNIT, 13, d, strength * 0.34)
            k.poly(contour("JetEye"), x, OY, d, sx, UNIT, a=strength)
            k.line(x + 92 * sx, OY + 134 * UNIT, x + 145 * sx, OY + 100 * UNIT, d, 1.5, strength * 0.70)
            for j in range(5):
                y = 199 + (j + 1 - PHASE) * 23
                u = 163 - (y - 192) * 0.32
                k.poly(
                    [(-6, 3), (0, -4), (3, 6)],
                    HW + sx * u,
                    OY + UNIT * y,
                    c,
                    sx,
                    UNIT,
                    mode=2,
                    w=2,
                    a=0.52 + 0.24 * E("speedFrac"),
                )
            jaw_at(k, HW + 150 * sx, OY + 190 * UNIT, -side, 9 - 7 * E("demand"), c, d)
    if g in (5, 6):
        energy = k.let(4, 0.62 + 0.38 * clamp(0.35 * E("speedFrac") + 0.65 * clamp(E("demand") + BRAKE)))
    if g == 5:
        sway = k.let(5, 1.7 * sin(T, 2.7) * energy)
        truss(k, -153, 43, -113, 336, 16, 14, c)
        truss(k, 138, 53, 100, 342, 16, 13, c)
        for u, v, s, m in [(-143, 151, 1, 9), (139, 181, -1, 6)]:
            jaw_at(k, HW + u * UNIT, OY + v * UNIT - s * sway, s, m, c, r)
        k.poly(
            [(-96, 143), (-86, 137), (-81, 139), (-87, 146), (-84, 149), (-91, 152)],
            HW,
            OY,
            d,
            UNIT,
            UNIT,
            a=0.75,
        )
    if g == 6:
        truss(k, -152, 21, -130, 106, 12, 6, c)
        truss(k, 141, 220, 104, 348, 15, 7, c)
        pins = section("private let evaPins =", "private func evaBeastRestraints(")
        for i, coords in enumerate(re.findall(r"evaPin\(([^)]+)\)", pins)):
            u, v, angle = map(float, coords.split(","))
            px, py = HW + u * UNIT, OY + v * UNIT
            drift = k.let(5, (3.8 * sin(T, 3.8, i * 2.1) + 0.65 * sin(T, 29, i)) * energy)
            k.xform(drift * math.cos(angle), drift * math.sin(angle))
            shell = [(-12, -6), (15, -6), (19, -2), (19, 5.5), (-10, 5.5), (-14, 1)]
            k.poly([(-30, -2.8), (-9, -2.8), (-9, 2.8), (-30, 2.8)], px, py, r, angle=angle, a=0.65)
            for mode, ink in ((0, "DEEP"), (1, r)):
                k.poly(shell, px, py, ink, angle=angle, mode=mode, w=2, a=0.97)
            k.poly([(-8, -2), (0, -2), (0, 3), (-8, 3)], px, py, d, angle=angle)
            for j in range(3):
                k.poly([(4 + j * 4, 3), (6 + j * 4, -3)], px, py, r, angle=angle, mode=2, w=1.5)
            k.reset()
        for i in range(4):
            side = -1 if i % 2 == 0 else 1
            y = 96 + 56 * i
            pts = []
            for j in range(7):
                zig = (-1 if j % 2 == 0 else 1) * (7 + 3.6 * sin(T, 25, j + i))
                pts.append((HW + side * (151 - 13 * j) * UNIT, OY + (y + j * 2.6 + zig) * UNIT))
            k.path(pts, d, 2.2, energy * (0.68 + 0.29 * sin(T, 29, 2.3 * i)))


def stripe(k, x, y, w, h, ink, scroll, alpha=1):
    # evaStripe. A closed polygon per 12 slats, joined on the lower clip edge.
    pitch = 18 * WX
    tile = []
    for n in range(12):
        u = n * pitch
        tile.extend(((u, h), (u + h, 0), (u + h + pitch * 0.49, 0), (u + pitch * 0.49, h)))
    k.clip(x, y, w, h)
    k.xform(scroll % pitch, 0)
    for n in range(math.ceil((w + h + 2 * pitch) / (12 * pitch))):
        k.poly(tile, x - h - pitch + n * pitch * 12, y, ink, a=alpha)
    k.reset()
    k.unclip()


def backdrop(k, g):
    c, d, r, core, bg = colors(g)
    p = RECTS[GEARS[g]]
    k.rect(0, 0, W, H, "BG")
    # During card entry and exit draw the instruments on the base coat only.
    with k.when(R("CARD_ANIM"), "<", 0.001):
        k.glow(
            p.x + p.w / 2,
            TOP + DECK.h * 0.508,
            455 if g == 4 else 470,
            bg,
            (0.60 if g == 4 else 0.72) + 0.08 * sin(T, 2.8),
        )
        if g == 3:
            k.grid(0, c, c, T, 0.31)
        else:
            # The grid shares one template per axis, ported as connected strokes
            # clipped at the edges of the active area.
            k.clip(0, 25, 854, 392)
            for j in (0, 13):
                pts = []
                for i in range(13):
                    ends = (22, 420) if i % 2 == 0 else (420, 22)
                    pts.extend((((i + j + 1) * 32, yy) for yy in ends))
                k.polyline(pts, d, 0.85, 0.35 * (0.048 + 0.020 * sin(T, 1.3)))
            pts = []
            for i in range(13):
                pts.extend([(xx, (i + 1) * 32) for xx in ((-2, 856) if i % 2 == 0 else (856, -2))])
            k.polyline(pts, d, 0.85, 0.35 * (0.048 + 0.020 * sin(T, 1.3)))
            k.unclip()
        if g in (4, 6):
            a = 0.14 + 0.04 * sin(T, 6.5) if g == 4 else 0.20 + 0.08 * sin(T, 4)
            k.grad(0, 0, 145 * WX, H, r, "GLASS", a, False)
            k.grad(W - 145 * WX, 0, 145 * WX, H, "GLASS", r, a, False)
        if g == 4:
            for j in range(3):
                x = (T * 14 + (PHASE + j) * (W + H) / 3) % (W + H) - H * 0.55
                k.line(x, H, x + H * 0.62, 0, c, 38, 0.085)
        if g >= 5:
            k.view("art")
            field_art(k, g)
            k.view()
            left = DECK.x + DECK.w + 27 * WX
            right = POCKET.x - 27 * WX
            k.grad(0, 0, left, H, "BG", "GLASS", 0.70, False)
            k.grad(right, 0, W - right, H, "GLASS", "BG", 0.70, False)
    if g in (1, 2):
        for y in (0, 478):
            if g == 1:
                k.rect(0, y, 854, 2, c, 0.64 + 0.1 * sin(T, 0.8))
            else:
                k.seg(0, y, 854, 2, 25, 1, c)
    else:
        rail = 9 if g >= 5 else 7 if g == 4 else 5
        scroll = T * WX * (76 if g == 6 else 48 if g == 4 else 22) + PHASE * (18 * WX)
        stripe(k, 0, 0, W, rail, c, scroll, 0.88)
        stripe(k, 0, H - rail, W, rail, c, -scroll, 0.90)
        if g >= 5:
            accent = r if g == 6 else d
            stripe(k, 0, 0, W * 0.24, rail, accent, scroll)
            stripe(k, W * 0.76, H - rail, W * 0.24, rail, accent, -scroll)
