# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""EVA portrait, fixed impact geometry and articulated 01 release."""

import math
import re

from design import GEARS, colors
from hardware import gantry
from original import DECK, E_BOB, FOOT, PALETTES, RECTS, TOP, WX, field, section, shinji_offset
from portrait_atlas import draw_groups
from x1 import END_SEC, RELEASE_AT, WAVE_START, face_phase, launch_point

from shared.scene import clamp, cos, ease, floor, local, ramp, sin, smooth
from shared.scene import state as E

T, PHASE, BOOST, BRAKE, IRIS, ENTER = [local(i) for i in range(6)]
CX, CY = 466, 234


def paint(k, art, part, x, y, rotation=None):
    planes = art[2][part]
    if rotation:
        px, py, ang, sx, sy = rotation
        for p in planes:
            k.rotate(
                p.sprite, x + px, y + py, p.ink, ang, px - p.x - p.w / 2, py - p.y - p.h / 2, sx, sy
            )
        return
    for group, clip in draw_groups(planes):
        if clip:
            left, top, right, bottom = clip
            k.clip(x + left, y + top, right - left, bottom - top)
        for p in group:
            k.sprite(p.sprite, x + p.x - p.dx, y + p.y - p.dy, p.ink)
        if clip:
            k.unclip()


def contacts():
    plates = section("private let asukaGroundPlates", "struct AsukaGroundPaths")
    faces = re.findall(r"corners: \[([^\]]+)\], heave: ([-.\d]+), tone: (\d)", plates)
    for key in ("Near", "Far"):
        block = section(f"private let asukaGround{key} = AsukaGroundSite(", "\n)")
        coords = [
            (float(x), float(y))
            for x, y in re.findall(r"DashPoint\(x: ([-.\d]+), y: ([-.\d]+)\)", block)
        ]
        cx, cy = coords.pop(0)
        scale = float(field(block, r"scale: ([.\d]+)"))
        raw = section(f"private let asukaGround{key}Rifts = [", "\n]")
        paths = [
            [tuple(map(float, m.split(","))) for m in re.findall(r"asukaGroundKnot\(([^)]+)\)", r)]
            for r in re.findall(r"stops: \[([^\]]+)\]", raw)
        ]
        assert len(paths) > 2 and len(faces) == 12
        yield (cx, cy, scale, paths, coords, faces)


def cracks(k, x, y, compact):
    """Both original sole contacts. For the installable build show the settled state."""
    k.annotate("x1_impact")
    unit = RECTS["X1"].h / 900
    k.grad(0, 286, 854, 132, "HORIZON", "STONE", 0.43)
    # The original names the first 82% of the 1.18 s portal the entrance delay.
    with k.when(E("shift"), ">=", 0.82):
        if not compact:
            f = ease(E("face") / 0.92)
            k.clip(407 - 407 * f, 229, 854 * f, 190)
        for cx, cy, scale, paths, verts, plates in contacts():
            xx, yy = x + unit * cx, y + unit * cy
            sx = 854 / 890 * scale
            sy = min(RECTS["X1"].h / 400 * scale, (FOOT - yy) / 43)
            k.glow(xx, yy, 60 * scale, "VIOLET", 0.29 * scale)
            for stops in paths:
                # asukaGroundFault lip, bank and toe with the propagation time removed.
                a = [(u, v - 0.16 * w) for u, v, w in stops]
                b = [(u, v + 1.08 * w) for u, v, w in reversed(stops)]
                k.poly(a + b, xx, yy, "DEEP", sx, sy, a=0.94 * scale)
                k.poly(a, xx, yy - 0.8, "ROCK", sx, sy, mode=2, w=1.55, a=0.46 * scale)
                k.poly(b, xx, yy + 1.3, "SHADE", sx, sy, mode=2, w=2.5, a=0.94)
            for ids, lift, tone in plates:
                p = [verts[int(index)] for index in ids.split(",")]
                top = [(u * 1.8, v - float(lift) * 0.53) for u, v in p]
                k.poly(top, xx, yy, ("SHADE", "STONE", "ROCK")[int(tone)], sx, sy, a=0.9 * scale)
                k.poly(top, xx, yy, "DEEP", sx, sy, mode=1, w=1.55, a=0.53)
        k.polyline(
            [(411, 380), (429, 365), (423, 355), (444, 350), (448, 339), (464, 325), (461, 314)],
            "DEEP",
            7,
        )
        k.polyline(
            [(409, 379), (427, 364), (421, 354), (443, 349), (446, 338), (462, 324), (460, 314)],
            "ROCK",
            2,
        )
        if not compact:
            k.unclip()
            # Measurement-only progressive impact. Share both terms so the
            # four line coordinates fit alongside the three camera registers.
            q = k.let(4, clamp(E("face") / 0.56))
            arc = k.let(5, 4 * q * (1 - q))
            with k.when(q, "<", 1):
                for i in range(10):
                    dx = (-1) ** i * (22 + i * 11)
                    h = 9 + (i * 13) % 31
                    k.line(
                        407 + dx * q,
                        386 - h * arc,
                        412 + dx * q,
                        384 - h * arc,
                        "LIME" if i % 3 == 0 else "PURPLE",
                        1 + (i % 3),
                        1 - q,
                    )


def face01(k, art, x, y):
    # Direct adaptation of asukaX1FacePose: nape → chin, slight elastic recoil.
    unit = RECTS["X1"].h / 900
    p = k.let(0, face_phase())
    rel = p - RELEASE_AT
    recoil = k.let(1, ramp(rel, 0, 0.08) * (1 - ramp(rel, 0.1, 0.40)))
    voice = k.let(2, sin(clamp(rel, 0, 0.38), math.tau * 17) * (1 - ramp(rel, 0, 0.38)))
    lift = k.let(3, ramp(p, 0.18, 1.66) * (1 - ramp(rel, 0.29, 1.36)) - 0.17 * recoil)
    opening = k.let(4, ramp(p, 0.52, 2.07) * (1 - ramp(rel, 0.30, 1.06)))
    angle = k.let(5, math.pi / 180 * (0.65 * lift - 0.30 * recoil + 0.12 * voice))
    ux = unit * 232.5
    uy = unit * 248
    stretch = 1 - 0.044 * lift
    head_dx = -0.35 * unit * lift
    head_dy = unit * (-3.7 * lift + 0.65 * recoil)
    with k.when(opening, ">", 0.01):
        k.xform(head_dx, head_dy)
        k.poly([(-17, -1), (2, -4), (13, 2), (5, 11), (-9, 13)], x + 99, y + 130, "DARK", 1, opening)
        k.line(x + 92, y + 131, x + 104, y + 132, "PEACH", 1.6, opening)
        k.glow(x + 96, y + 133, 12, "HOT", 0.55 * opening)
    k.xform(head_dx, head_dy)
    paint(k, art, "skull", x, y, (ux, uy, angle, 1, stretch))
    for u, v, r in ((221.6, 307.5, 11), (264.6, 302.8, 9)):
        k.glow(
            x + u * unit,
            y + v * unit - 1.4 * lift,
            r * (0.7 + 0.35 * lift),
            "AMBER",
            0.30 + 0.45 * lift + 0.25 * E("burst"),
        )
    # A child joint follows its parent's transformed pivot.
    dx = unit * (269.5 - 232.5 + 1.1 * opening)
    dy = unit * (324.2 - 248 + 20 * opening + 0.55 * recoil + 1.25 * voice) * stretch
    k.xform(
        head_dx + dx * cos(angle) - dy * sin(angle) - unit * 37,
        head_dy + dx * sin(angle) + dy * cos(angle) - unit * 76.2,
    )
    angle = k.let(5, angle - math.pi / 180 * (1.25 * opening + 0.24 * voice))
    sx = k.let(1, 1 - 0.035 * opening)
    sy = k.let(2, sx * stretch * (1 - 0.07 * opening))
    paint(k, art, "jaw", x, y, (unit * 269.5, unit * 324.2, angle, sx, sy))
    k.reset()
    with k.when(rel, ">", 0):
        with k.when(rel, "<", 1.45):
            k.glow(x + 95, y + 131, 24, "MINT", 1 - clamp(rel / 0.38))


def roar_overlay(k):
    # Projected crests are in screen space after the full cockpit, clear of
    # the portrait clip and independent of the short camera impulse.
    with k.when(E("stage"), "==", 5):
        with k.when(E("face"), ">", WAVE_START):
            with k.when(E("face"), "<", END_SEC):
                wavefronts(k, k.let(0, E("face") - WAVE_START))


def wavefronts(k, release):
    """asukaX1Wavefront. Four independent closed crests, each with a continuous inner highlight."""
    src = section("private let asukaX1Pulses = [", "\n]")
    pulses = re.findall(r"AsukaX1Pulse\(([^)]+)\)", src)
    count = int(
        field(section("private let asukaX1WaveSamples", "private struct AsukaX1Wave"), r"= (\d+)")
    )
    assert len(pulses) == 4 and count == 48
    for index, raw in enumerate(pulses):
        delay, duration, weight, span, reach, initial, final, strength = map(
            float, re.findall(r": ([.0-9]+)", raw)
        )
        x, y = launch_point(delay)
        extent = math.hypot(max(x, 854 - x), max(y, 480 - y))
        # One Q4 contour per pulse. The radius evolves at runtime, while the
        # small angular ripple is sampled once near the visible leading edge.
        wobble = 1.7 * 0.16 + 1.13 * index
        contour = []
        for i in range(count):
            a = math.tau * i / count
            scale = 64 * (1 + 0.011 * math.sin(5 * a + wobble) + 0.007 * math.cos(8 * a - wobble * 1.3))
            contour.append((math.cos(a) * scale, math.sin(a) * scale))
        q = k.let(1, (release - delay) / duration)
        with k.when(q, ">", 0):
            with k.when(q, "<", 1):
                fade = k.let(2, strength * smooth(q / 0.045) * (1 - smooth((q - 0.60) / 0.40)))
                travel = k.let(3, weight * ease(q * span) + (1 - weight) * q)
                width = k.let(4, initial + (final - initial) * q)
                crest = k.let(5, extent * reach * travel + 0.33 * width)
                for radius, ink, lw, alpha in (
                    (crest - 0.57 * width, "ICE", min(42, initial * 0.82), 0.15),
                    (crest - 5, "PURPLE", 2.2, 0.42),
                    (crest + 4, "LIME", 1.55, 0.32),
                    (crest, "white5", 2.65, 0.78),
                ):
                    sx = radius / 64 * (1.04 - 0.04 * travel)
                    sy = radius / 64 * (0.94 + 0.06 * travel)
                    k.poly(contour, x, y, ink, sx, sy, mode=1, w=lw, a=fade * alpha)
                # Follow the same 48-vertex wave, reusing the middle of the
                # three offset radii. Keep the original expansion and falloff.
                scale = (crest - width * 0.32) / 64
                k.poly(contour, x, y, "white5", scale, scale, mode=1, w=1.9, a=fade * 0.22)


def weapon_light(k, rect, beast):
    """evaWeaponLight follows the blade using its parent portrait transform."""
    unit = rect.h / 900
    x = rect.x + rect.w / 2 + ((10 - 335) if beast else (230 - 323)) * unit
    y = rect.y + (544 if beast else 8) * unit
    energy = k.let(
        4, 0.62 + 0.38 * clamp(0.35 * E("speedFrac") + 0.65 * clamp(E("demand") + E("regen")))
    )
    pulse = energy * (0.73 + 0.15 * sin(T, 6.2 if beast else 4.2))
    size = k.let(
        5, rect.h * (0.134 if beast else 0.088) * (0.65 + 0.55 * (pulse * (1 - BOOST) + BOOST)) * unit
    )
    k.glow(x, y, size * 0.68, "EMBER" if beast else "HOT", 0.86)
    vx, vy = (-0.978, 0.209) if beast else (0.39, -0.92)
    for dx, dy, tail, span, half in (
        (vx, vy, 0.36 if beast else 0.72, 1.45, 0.085),
        (-vy, vx, 0.18, 0.56, 0.055),
    ):
        # Scale the template up before Q4 quantization to retain very fine tips.
        pts = [
            ((t * span - tail) * dx - q * half * dy, (t * span - tail) * dy + q * half * dx)
            for t, q in ((0, 0), (0.28, 1), (1, 0), (0.4, -0.57))
        ]
        k.poly([(px * 64, py * 64) for px, py in pts], x, y, "PEACH", size / 64, size / 64)
    k.dot(x, y, size * 0.041, "white6")


def blink(k, g, rect):
    # Eye sockets share the source timing and signed spans, including Asuka's double cycle.
    if g == 3:
        t = T % 10
        p = ramp(t, 1, 1.105) * (1 - ramp(t, 1.3, 1.46)) + ramp(t, 4.9, 5.005) * (
            1 - ramp(t, 5.14, 5.30)
        )
        eyes = ((214.8, 179.6, 40, -1), (342.7, 160.3, -44, 8))
        unit = rect.h / 592
    else:
        t = T % 5.8
        p = ramp(t, 1, 1.14) * (1 - ramp(t, 1.26, 1.46))
        eyes = ((169, 162, 45, -1), (298.7, 157.5, -44.3, 2))
        unit = rect.h / 740
    b = k.let(4, p)
    with k.when(b, ">", 0.001):
        for x, y, w, s in eyes:
            px = rect.x + x * unit
            py = rect.y + y * unit
            # Q4 closed eyelid with the quadratic midpoint from evaLids.
            k.poly(
                [
                    (-1, -3),
                    (3, -10),
                    (15, -15),
                    (30, -14),
                    (40, -5),
                    (41, 8),
                    (27, 17),
                    (13, 18),
                    (4, 12),
                ],
                px,
                py,
                "SKIN",
                w * unit / 40,
                unit,
                a=b,
            )
            pts = [
                (
                    w * j / 8,
                    7.4 * (1 - j / 8) ** 2
                    + 2 * (j / 8) * (1 - j / 8) * (s * 0.46 + 16)
                    + (s + 4.2) * (j / 8) ** 2,
                )
                for j in range(9)
            ]
            k.poly(pts, px, py, "DARK" if g == 3 else "EYE", unit, unit, mode=2, w=2.2, a=b)


def portrait(k, art, g, compact=True):
    c, d = colors(g)[:2]
    rect = RECTS[GEARS[g]]
    x, y, w, h = rect.x, rect.y, rect.w, rect.h
    part = ("ae", "d", "s", "x1", "x2")[g - 2]
    k.annotate("portrait_" + str(g))
    radius = h * (0.38 if g == 5 else 0.52)
    radius = radius * (0.3 + 0.7 * clamp((E("shift") - 0.78) / 0.22))
    k.glow(x + w * 0.5, y + h * 0.44, radius, c, 0.24)
    dx = dy = 0
    if g == 5:
        cracks(k, x, y, compact)
    elif g == 6:
        # evaUnit02 scales about its foot. Translating an RLE atlas
        # instead makes the entire mech float. Keep the stance fixed.
        # Only evaXSlashShatter has vertical shake, on entry to X2.
        shake = k.let(4, 0)
        with k.when(E("target"), "==", 6):
            with k.when(E("shift"), ">", 0.16):
                k.let(4, 7 * clamp((0.72 - E("shift")) / 0.56))
        dx = floor(shake * sin(T, 110) + 0.5)
        dy = shake * cos(T, 128)
    elif g == 4:
        brace = k.let(4, smooth(0.5 - 0.5 * cos(T, math.tau / 3.8)))
        effort = k.let(5, 0.62 * brace + 0.38 * E("demand"))
        dy = shinji_offset(h, effort)
    elif g == 3:
        dy = 2.6 * sin(T, 2.4)
    else:
        dy = E_BOB * sin(T, 1.05)
    # Whole-pixel translation is required for every plane of a tinted atlas.
    dy = floor(dy + 0.5)
    k.xform(dx, dy)
    paint(k, art, part, x, y)
    if g in (2, 3):
        blink(k, g, rect)
    if g == 2:
        light = k.let(4, 0.25 + 0.13 * sin(T, 1.16))
        unit = h / 740
        for u, v in ((151, 70), (306, 57)):
            k.glow(
                x + u * unit, y + v * unit, (19 + 17 * BOOST) * unit, c, light + (0.92 - light) * BOOST
            )
        light2 = light + 0.24 * BRAKE
        k.glow(
            x + 209 * unit, y + 472 * unit, (23 + 35 * BOOST) * unit, c, light2 + (0.94 - light2) * BOOST
        )
    elif g == 3:
        with k.when(BOOST, ">", 0.001):
            for u, v, r, ink in (
                (297, 316, 66, "REGEN"),
                (153, 274, 53, "EMBER"),
                (430, 291, 46, "EMBER"),
            ):
                k.glow(x + u * h / 592, y + v * h / 592, r * h / 592, ink, 0.80 * BOOST)
    elif g == 4:
        unit = h / 880
        sync = k.let(5, clamp(smooth((E("demand") - 0.55) / 0.45) + BOOST))
        pulse = k.let(4, (0.14 + 0.14 * brace) * (0.48 + 0.52 * E("demand")))
        for u, v, radius in [(288.2, 187.7, 3.7), (386.4, 194.2, 3.3)]:
            k.dot(x + u * unit, y + v * unit, radius * unit, "white4", 0.8 * sync)
        k.glow(x + 345 * unit, y + 567 * unit, (36 + 33 * BOOST) * unit, c, pulse + 0.68 * BOOST)
        k.glow(
            x + 345 * unit,
            y + 564 * unit,
            (19 + 6 * BOOST) * unit,
            d,
            pulse + 0.22 * sync + 0.45 * BOOST,
        )
        k.glow(x + 261 * unit, y + 106 * unit, 17 * unit, c, pulse + 0.30 * sync)
        k.glow(x + 451 * unit, y + 117 * unit, 17 * unit, d, pulse + 0.26 * sync)
    elif g == 6:
        for u, v, r in (
            (0.237, 0.337, 0.011),
            (0.254, 0.355, 0.011),
            (0.309, 0.318, 0.016),
            (0.331, 0.333, 0.014),
        ):
            k.glow(
                x + w * u,
                y + h * v,
                r * h * (1.32 + 1.1 * BOOST),
                d,
                0.40 + 0.36 * E("demand") + 0.28 * BOOST,
            )
        weapon_light(k, rect, True)
    k.reset()
    if g == 5:
        weapon_light(k, rect, False)
        face01(k, art, x, y)
    else:
        length = 46 if g in (2, 4) else 22
        k.grad(295, 418 - length, 343, length, "GLASS", "BG", 0.94)


def watermark(k, g):
    # evaWatermark. Preserve the original offsets and adapt to two existing fonts.
    c, d = colors(g)[:2]
    rect = RECTS[GEARS[g]]
    p = PALETTES[GEARS[g]]
    x = rect.x + rect.w / 2
    y = TOP + DECK.h * 0.508
    k.xform(0, 0, 0.15 if g == 3 else 0.065)
    for i, name in enumerate(p["bgKanji"]):
        k.text(5, x - 132 * WX, y - 110 + i * 81, name, c, 1)
    if g == 3:
        k.xform(0, 0, 0.12)
    k.text(7, x + 129 * WX, y + 34, p["bgNum"], d, 1)
    k.reset()


def foreground(k, art, g, compact):
    k.view("art")
    if g != 3:
        k.clip(300, TOP, 331, 374)
    gantry(k, g, *colors(g)[:2])
    if g != 3:
        k.unclip()
    watermark(k, g)
    k.clip(0 if g == 5 else 289, TOP, 854 if g == 5 else 354, FOOT - TOP)
    portrait(k, art, g, compact)
    k.unclip()
    k.view()
