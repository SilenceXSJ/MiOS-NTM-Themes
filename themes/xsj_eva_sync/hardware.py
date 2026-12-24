# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Mechanical layers from evaStageHardware, evaImpactField and evaReticle."""

import math
import re

from design import GEARS, colors
from original import DECK, FOOT, MARGIN, POCKET, RECTS, SWIFT, TOP, WX, H, W, field, section
from patterns import underlay

from shared.scene import clamp, cos, local, ramp, sin, smooth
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
# Match the integer bounds used by both the fill and gradient rasterizers.
E_RAIL = round(2.6)


def contour(key):
    data = field(SWIFT, rf"private let eva{key} = evaContour\(\[([^\]]+)\]")
    values = [float(t) for t in data.split(",")]
    return list(zip(values[::2], values[1::2]))


def straight(k, pts, x, y, ink, sx=1, sy=1, *, closed=False, w, a, butt=False):
    """Use the firmware's SDF LINE on straight mechanical edges.

    Retain the same Q4 path vertices as the adjacent filled POLY, including
    mirrored parts. Emit each vertex once in Python so neighbouring edges
    always meet at identical coordinates.
    """
    points = [(x + sx * (round(u * 16) / 16), y + sy * (round(v * 16) / 16)) for u, v in pts]
    if closed:
        points.append(points[0])
    for start, end in zip(points, points[1:]):
        k.line(*start, *end, ink, w, a, butt=butt)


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
        # evaLanceWings uses the exact portrait transform, including the second blade.
        k.clip(HW - 160 * UNIT, OY, 320 * UNIT, UNIT * 360)
        u = rect.h / 900
        light = k.let(
            4,
            (0.62 + 0.38 * clamp(0.35 * E("speedFrac") + 0.65 * clamp(E("demand") + BRAKE)))
            * (0.76 + 0.19 * sin(T, 2.4)),
        )
        for side in (-1, 1):
            a, b = (196, 362) if side < 0 else (396, 291)
            reach, lift = (285, 244) if side < 0 else (358, 212)
            wing = [(0, 0), (76, -126), (reach, -lift), (reach - 48, -lift + 58), (133, -42), (67, -45)]
            blade = [(14, 21), (113, -36), (reach - 12, -lift + 89), (164, -19), (99, -14)]
            for path, fill, edge, width, alpha in ((wing, c, d, 4.3, 0.38), (blade, d, c, 3.5, 0.45)):
                px, py = rect.x + a * u, rect.y + b * u
                k.poly(path, px, py, fill, side * u, u, a=alpha * light)
                # Compensate the blade hairline for the extra coverage. The
                # wider wing outline already clears the SDK rounding threshold.
                pen = max(1.55, width * u)
                edge_light = light if pen == width * u else light * (width * u / pen)
                straight(k, path, px, py, edge, side * u, u, closed=True, w=pen, a=edge_light)
        with k.repeat(22) as i:
            px = rect.x + (211 - 161 * i / 21) * u
            py = rect.y + (20 + 742 * i / 21) * u
            for cmp, tick in (("==", 18), ("!=", 8)):
                with k.when(i % 5, cmp, 0):
                    k.poly([(0, 0), (-tick * u, -tick * 0.217 * u)], px, py, r, mode=2, w=1.5, a=0.69)
        k.unclip()
    else:
        k.glow(383, 255, 106, "EMBER", 0.4 + 0.45 * E("demand"))
        k.line(0, 306, 373, 215, r, 2, 0.52 + 0.29 * BOOST)
    for s in (-1, 1):
        for j in range(4):
            xx = 427 + s * (302 + 11 * j)
            k.line(xx, 36, xx - 42 * s, 125, "BG", 5, 0.79)


def truss(k, x, y, end_x, end_y, width, bays, ink):
    x, y = HW + x * UNIT, OY + y * UNIT
    ex, ey = HW + end_x * UNIT, OY + end_y * UNIT
    pts = [(x, y), (x + width, y), (ex + width, ey), (ex, ey)]
    k.poly(pts, 0, 0, "BG", a=0.77)
    straight(k, pts, 0, 0, ink, closed=True, w=1.6, a=0.60)
    web = [(x, y)]
    for i in range(bays):
        u = i / bays
        v = (i + 1) / bays
        web.extend(((x + (ex - x) * u + width, y + (ey - y) * u), (x + (ex - x) * v, y + (ey - y) * v)))
    # Each brace ends on a rail. Flat ends avoid bright dots at its joints.
    straight(k, web, 0, 0, ink, w=1.55, a=0.40, butt=True)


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
    with k.repeat(18) as i:
        k.poly(
            [(0, 0), (176, 0), (176 * math.cos(0.049), -176 * math.sin(0.049))],
            x,
            y,
            d,
            angle=sweep - i * 0.048,
            a=0.14 * (1 - i / 18),
        )
    k.line(x, y, x + 180 * cos(sweep), y + 180 * sin(sweep), d, 1.6, 0.59)
    # Keep the four rotating highlights, but give the 196 px rim a single
    # continuous stroke underneath them. This preserves the scanner and dial.
    for j in range(4):
        a = 90 * j - rot * 180 * 0.65 / math.pi
        k.arc(x, y, 196, a, a + 52, c, 10, 0.22, butt=True)
    k.arc(x, y, 196, 0, 360, c, 4.4, 0.86)
    # The 72 marks rotate as one dial. Long marks are six steps apart.
    with k.repeat(12) as group:
        base = k.let(5, rot + group * math.pi / 6)
        for j in range(6):
            offset = j * math.pi / 36
            radius = 173 if j == 0 else 181
            ux, uy = cos(base, phase=offset), sin(base, phase=offset)
            k.line(x + radius * ux, y + radius * uy, x + 186 * ux, y + 186 * uy, c, 1.6, 0.64, butt=True)
    for rad, ink, angle, width, alpha in [
        (168, c, rot + math.pi / 8, 11.5, 0.30),
        (168, c, rot + math.pi / 8, 3.8, 0.98),
        (168, "white3", rot + math.pi / 8, 1.65, 0.92),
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


def quadratic(a, b, c, steps=12):
    return [
        tuple((1 - t) ** 2 * s + 2 * (1 - t) * t * u + t**2 * v for s, u, v in zip(a, b, c, strict=True))
        for t in (j / steps for j in range(steps + 1))
    ]


def chamber(k, c, d):
    """evaLCLChamber, in the same 320 x 360 hardware coordinate space as the source."""
    top = OY + 14 * UNIT
    regen = k.let(5, smooth((clamp(-R("POWER_W") / 1200) - 0.05) / 0.80))
    k.clip(HW - 123 * UNIT, top, 246 * UNIT, 331 * UNIT)
    k.grad(HW - 123 * UNIT, top, 123 * UNIT, 331 * UNIT, c, "GLASS", 0.23, False)
    k.grad(HW, top, 123 * UNIT, 331 * UNIT, "GLASS", c, 0.23, False)
    drift = k.let(4, (6 + 3 * E("speedFrac")) * sin(T * 0.44 + 0.25 * E("demand")))
    for j in range(4):
        k.poly(
            [(0, 13), (20, 13), (120, 347), (83, 347)],
            HW + (-197 + j * 86 + drift) * UNIT,
            OY,
            d,
            UNIT,
            UNIT,
            a=0.075 + 0.025 * sin(T, 0.63, j),
        )
    surface = quadratic((-124, 0), (-46, 11), (1, 3)) + quadratic((1, 3), (75, -9), (124, 2))[1:]
    for j in range(2):
        py = OY + UNIT * (45 + j * 8 + 3 * sin(T, 0.70))
        k.poly(surface, HW, py, c, UNIT, UNIT, mode=2, w=1.5, a=0.32 - 0.14 * j)
        k.poly(surface, HW, py, "REGEN", UNIT, UNIT, mode=2, w=1.5, a=regen * (0.32 - 0.14 * j))
    for j in range(6):
        rise = k.let(4, (T * 0.082 + j * 0.618) % 1)
        xx = (-95 if j % 2 == 0 else 97) + 7 * sin(rise, math.tau, j)
        k.arc(
            HW + xx * UNIT,
            top + 331 * UNIT * (1 - rise),
            (4 + (j * 3) % 7) * UNIT,
            0,
            360,
            d,
            1.5,
            (0.45 + 0.22 * regen) * sin(rise, math.pi),
        )
    k.unclip()
    for side in (-1, 1):
        sx = side * UNIT
        straight(k, contour("TankShoulder"), HW, OY, c, sx, UNIT, w=1.6, a=0.26)
        k.rect(HW + 122 * sx - 1.5 * UNIT, OY + 15 * UNIT, 3 * UNIT, 329 * UNIT, c, 0.71)
        # A single bent pipe with a broad base and a narrower lit centre.
        duct = contour("TankDuct")
        k.poly(duct, HW, OY, "DUCT", sx, UNIT, mode=2, w=6.5 * UNIT)
        for ink, opacity in ((c, 0.59), ("REGEN", 0.98 * regen)):
            straight(k, duct, HW, OY, ink, sx, UNIT, w=2.2 * UNIT, a=opacity)
        for j in range(3):
            x, y = HW + sx * 140 - UNIT * 5, OY + UNIT * (85 + j * 22)
            k.rect(x, y, 10 * UNIT, 5.5 * UNIT, c, 0.86)
            k.rect(x, y, 10 * UNIT, 5.5 * UNIT, "REGEN", 0.86 * regen)
        with k.repeat(5) as group:
            for j in range(4):
                y = k.let(4, OY + UNIT * (42 + j * 14.8) + group * (UNIT * 59.2))
                stop = 109 if j == 0 else 114
                k.line(HW + 119 * sx, y, HW + stop * sx, y, c, 1.45, 0.34)
                k.line(HW + 119 * sx, y, HW + stop * sx, y, "REGEN", 1.45, regen * 0.99)
        y = OY + UNIT * (53 + 111 * ((T * 0.55 + (0.5 if side > 0 else 0)) % 1))
        k.rect(HW + 140 * sx - 2 * UNIT, y, 4 * UNIT, 12 * UNIT, "REGEN", regen)
    for y in (OY + 5 * UNIT, OY + 344 * UNIT):
        k.rect(HW - 133 * UNIT, y, 266 * UNIT, 10 * UNIT, "FLANGE")
        k.poly([(-133, 0), (133, 0), (133, 10), (-133, 10)], HW, y, c, UNIT, UNIT, mode=1, w=1.7, a=0.83)
        with k.repeat(7) as j:
            k.rect(HW + UNIT * (-125 + 41 * j), y + 3 * UNIT, 5 * UNIT, 4 * UNIT, d)


def gantry(k, g, c, d):
    r = colors(g)[2]
    coord = RECTS[GEARS[g]]
    focus = max(-26, min(27, (coord.x + coord.w * 0.5 - HW) / UNIT + 5))
    x = HW + focus * UNIT
    if g == 2:
        chamber(k, c, d)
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
            straight(k, contour("JetPauldron"), HW, OY, c, sx, UNIT, closed=True, w=2.1, a=0.85)
            straight(k, contour("JetSeams"), HW, OY, c, sx, UNIT, w=1.55, a=0.57)
            for j in range(3):
                px = HW + sx * (129 - 2 * j)
                y = OY + (207 + j * 13) * UNIT
                k.line(px, y, px - sx * 26, y + 12 * UNIT, c, 1.6, 0.44)
            k.poly(contour("JetIntake"), HW, OY, d, sx, UNIT, a=strength * 0.20)
            straight(k, contour("JetIntake"), HW, OY, d, sx, UNIT, closed=True, w=1.7, a=strength)
            k.glow(x + 94 * sx, OY + 134 * UNIT, 13, d, strength * 0.34)
            k.poly(contour("JetEye"), x, OY, d, sx, UNIT, a=strength)
            k.line(x + 92 * sx, OY + 134 * UNIT, x + 145 * sx, OY + 100 * UNIT, d, 1.5, strength * 0.70)
            for j in range(5):
                y = 199 + (j + 1 - PHASE) * 23
                u = 163 - (y - 192) * 0.32
                straight(
                    k,
                    [(-6, 3), (0, -4), (3, 6)],
                    HW + sx * u,
                    OY + UNIT * y,
                    c,
                    sx,
                    UNIT,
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
            flash = k.let(5, energy * (0.68 + 0.29 * sin(T, 29, 2.3 * i)))
            k.path(pts, d, 5.3 * UNIT, flash * 0.31)
            for start, end in zip(pts, pts[1:]):
                k.line(*start, *end, d, 2.2 * UNIT, flash)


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
    bleed = 7 if g == 5 else 0
    k.rect(-bleed, -bleed, W + 2 * bleed, H + 2 * bleed, "BG")
    # During card entry and exit draw the instruments on the base coat only.
    with k.when(R("CARD_ANIM"), "<", 0.001):
        # Keep the boot veil and the halo within the Kit's draw budget.
        # Restore the full halo before handing off to the cockpit program.
        reveal = 1 - 0.24 * R("BOOT_ACTIVE") * (1 - ramp(R("BOOT_TIME"), 2.32, 2.59))
        k.glow(
            p.x + p.w / 2,
            TOP + DECK.h * 0.508,
            (455 if g == 4 else 470) * (0.32 + 0.68 * clamp((E("shift") - 0.83) / 0.17)) * reveal,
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
            if g != 5:  # X1 keeps the original background from before the P3 underlay.
                underlay(k, g)
            k.unclip()
        with k.when(E("paint"), "==", 0):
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
    if g == 2:
        # The two 2.6 px rails extend to both edges. Retain the original
        # opposing flow as a shallow, continuous sheen at the same speed.
        pitch = 34 * WX
        drift = (T * (8 * WX)) % pitch
        for y, offset in ((0, drift - pitch), (H - E_RAIL, -drift)):
            k.rect(0, y, W, E_RAIL, c, 0.82)
            with k.repeat(26) as i:
                x = offset + i * pitch
                k.grad(x, y, pitch / 2, E_RAIL, "ECO_START", "ECO_MID", 0.47, False)
                k.grad(x + pitch / 2, y, pitch / 2, E_RAIL, "ECO_MID", "ECO_START", 0.47, False)
    else:
        rail = 9 if g >= 5 else 7 if g == 4 else 5
        scroll = T * WX * (76 if g == 6 else 48 if g == 4 else 22) + PHASE * (18 * WX)
        stripe(k, 0, 0, W, rail, c, scroll, 0.88)
        stripe(k, 0, H - rail, W, rail, c, -scroll, 0.90)
        if g >= 5:
            accent = r if g == 6 else d
            stripe(k, 0, 0, W * 0.24, rail, accent, scroll)
            stripe(k, W * 0.76, H - rail, W * 0.24, rail, accent, -scroll)
