# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""The drive deck, battery pocket and footer from EVATheme.swift (lines 2622–3522)."""

import math

from design import GEARS, colors
from eco import battery_reservoir
from hardware import quadratic
from original import (
    CENTRE,
    DECK,
    ECO_INSET,
    ECO_LINE,
    ECO_MARK,
    ECO_RIM,
    ECO_STOP,
    ECO_TRACK,
    PALETTES,
    POCKET,
    SPEED_Y,
    WX,
)
from stage import BRAKE, ENTER, IRIS, T

from shared.scene import clamp, cos, floor, sin
from shared.scene import ext as X
from shared.scene import reg as R
from shared.scene import state as E

DIAMOND = ((-1, 0), (0, -1), (1, 0), (0, 1))
BOLT = ((5.25, -10.15), (-7, 0.84), (-0.42, 0.84), (-2.94, 10.15), (7, -1.4), (0.98, -1.4))
BAT_X = round(POCKET.x + POCKET.w)
BAT_Y = round(POCKET.y + POCKET.h * 0.41)
LOAD_Y = round(SPEED_Y + 124 * 0.62)


def nameplate(k, g, x, y, c):
    k.clip(x, y, 95, 19)
    k.sprite("plates", x, y - (g - 1) * 19, c)
    k.unclip()


def beveled_track(k, x, y, w, h, bevel, ratio, primary, edge, ticks):
    # evaReservoir. The bevel is explicit only for A's battery and E's header.
    corners = [
        (bevel, 0),
        (w - bevel, 0),
        (w, bevel),
        (w, h - bevel),
        (w - bevel, h),
        (bevel, h),
        (0, h - bevel),
        (0, bevel),
    ]
    k.poly(corners, x, y, primary, a=0.10)
    left = x + ECO_INSET
    height = h - 2 * ECO_INSET
    first, second = ("A_START", "A_MID") if ticks else ("ECO_START", "ECO_MID")
    with k.when(ratio, ">", 0):
        width = k.let(5, (w - 2 * ECO_INSET) * ratio)
        cut = floor(left + ECO_STOP * width + 0.5)
        k.grad(left, y + ECO_INSET, cut - left, height, first, second, 1, False)
        k.grad(cut, y + ECO_INSET, left + width - cut, height, second, edge, 1, False)
    if ticks:
        with k.repeat(ticks) as i:
            px = x + w * (i + 1) / (ticks + 1)
            k.line(px, y + ECO_LINE, px, y + h * 0.48, edge, ECO_LINE, ECO_MARK)
    k.poly(corners, x, y, primary, mode=1, w=ECO_LINE, a=ECO_RIM)


def header_track(k, g, sync):
    """evaHeader + evaHeaderTrack. Plate outlines come straight from evaOutlines."""
    c, d, r, core, _ = colors(g)
    x = round(DECK.x)
    y = DECK.y + 10
    w = DECK.w * 0.0535 * 18
    step = w / 18
    if g == 1:
        k.line(x, y + 16, x + w, y + 16, c, 1.5, 0.83)
        with k.repeat(25) as i:
            px = x + i * w / 24
            for cmp, top in (("==", 3), ("!=", 10)):
                with k.when(i % 6, cmp, 0):
                    k.line(px, y + 16, px, y + top, c, 1.5, 0.83)
        k.poly(DIAMOND, x + 6 + sync * (w - 12), y + 16, d, 6, 6)
        k.poly(DIAMOND, x + 19, 88, d, 4, 4)
    elif g == 2:
        beveled_track(k, DECK.x, y, w, 16, 5.6, sync, c, core, 0)
        span = DECK.w * 0.142
        left = quadratic((0.19 * span, 0), (span * 0.50, -16 * 0.42), (span * 0.50, 0))
        right = quadratic((span * 0.50, 0), (span * 0.63, 16 * 0.26), (span * 0.9, 0))
        for i in (-0.5, 0.5):
            k.poly(left + right[1:], DECK.x, 88 + 16 * i * 0.36, c, mode=2, w=1.9)
    else:
        if g == 3:
            tile = [(0.26, 0), (0.94, 0), (0.68, 1), (0, 1)]
            spans = ((0, 8, d), (8, 15, c), (15, 18, r))
        elif g == 4:
            tile = [(0, 0), (0.55, 0), (0.95, 0.48), (0.54, 1), (0, 1), (0.39, 0.48)]
            spans = ((0, 9, c), (9, 15, d), (15, 18, r))
        elif g == 5:
            tile = [(0, 1), (0.45, 0), (0.97, 0), (0.54, 1)]
            spans = ((0, 10, c), (10, 14, r))
        else:
            spans = ()
        for begin, end, color in spans:
            with k.repeat(end - begin, begin) as j:
                pts = [(u * step, v * 16) for u, v in tile]
                k.poly(pts, x + j * step, y, color, a=0.18 + 0.78 * clamp(sync * 18 - j))
        for i in range(14 if g == 5 else 0, 18 if g >= 5 else 0):
            if g == 5:
                rise = 0.16 + 0.12 * (i - 14)
                tile = [(0, 1), (0.45, -rise), (0.97, -rise), (0.54, 1)]
                ink = d
            else:
                rise = 0.60 + 0.19 * ((i * 5) % 4)
                tile = [
                    (0, 1),
                    (0.54, 1 - rise),
                    (0.98, 1 - rise),
                    (0.66, 0.74),
                    (0.43, 0.67),
                    (0.37, 1),
                ]
                ink = c if i < 9 else r if i < 15 else d
            pts = [(u * step, v * 16) for u, v in tile]
            k.poly(pts, x + i * step, y, ink, a=0.18 + 0.78 * clamp(sync * 18 - i))
        k.diag(x, 80, 39, 16, 9, c, T * 24)
    nameplate(k, g, round(x + DECK.w * 0.175), 79, c)
    k.text(1, round(x + DECK.w * 0.56), 88, "// " + PALETTES[GEARS[g]]["engTag"], d)


def gauge(k, g, load):
    c, d, r, core, _ = colors(g)
    cx = DECK.x + DECK.w * 0.60
    cy = DECK.y + DECK.h * 0.438
    scale = min(DECK.w / 270, DECK.h / 370)
    radius = 152 * scale
    if g == 1:
        for rad, a in [(radius, 0.88), (radius * 0.925, 0.48)]:
            k.arc(cx, cy, rad, 138, 222, c, 1.55, a)
        with k.repeat(25) as i:
            a = math.radians(138) + i * math.radians(84 / 24)
            for cmp, inner in (("==", 0.87), ("!=", 0.925)):
                with k.when(i % 6, cmp, 0):
                    k.poly(
                        [(radius * inner, 0), (radius, 0)], cx, cy, c, angle=a, mode=2, w=1.55, a=0.72
                    )
        a = k.let(5, math.pi + math.radians(42) * (E("demand") - clamp(-R("POWER_W") / 1200)))
        k.poly(DIAMOND, cx + radius * cos(a), cy + radius * sin(a), d, radius * 0.044, radius * 0.044)
        return
    if g == 3:
        k.arc(cx, cy, 158 * scale, 134.5, 225.5, c, 1.5, 0.42)
        lit = k.let(5, floor(24 * load + 0.5))
        # Rotate a single wedge. Keep the real angular gap and reverse the count on regen.
        gap = 1.58 / 24 - 0.016
        pts = [
            (r0 * math.cos(a) * scale, r0 * math.sin(a) * scale)
            for r0, a in ((152, 0), (152, gap), (129, gap), (129, 0))
        ]
        with k.repeat(24) as i:
            angle = 2.358 + (1.58 / 24) * i
            k.poly(pts, cx, cy, c, angle=angle, a=0.18)
            with k.when(R("POWER_W"), ">=", 0):
                with k.when(lit, ">", i):
                    for lo, hi, ink in ((0, 11, d), (11, 19, c), (19, 24, r)):
                        with k.when(i, ">=", lo):
                            with k.when(i, "<", hi):
                                k.poly(pts, cx, cy, ink, angle=angle, a=0.96)
            with k.when(R("POWER_W"), "<", 0):
                with k.when(lit, ">", 23 - i):
                    k.poly(pts, cx, cy, "REGEN", angle=angle, a=0.96)
        return
    x = DECK.x + DECK.w * 0.035
    w = DECK.w * 0.145
    height = 176 * scale
    bottom = cy + height / 2
    if g == 2:
        hh = height * 0.83
        tw = w * 0.54
        tx = x + w * 0.23
        ty = cy - hh / 2
        k.text(0, x + w / 2, ty - 10, "OUT", c, 1)
        k.text(0, x + w / 2, cy + hh / 2 + 10, "RGN", "REGEN", 1)
        k.rect(tx, ty, tw, hh, c, 0.10)
        k.poly([(0, 0), (tw, 0), (tw, hh), (0, hh)], tx, ty, c, mode=1, w=1.6, a=0.82)
        for side, ink in [(-1, c), (1, "REGEN")]:
            lev = k.let(5, (hh / 2 - 1.6) * (E("demand") if side < 0 else clamp(-R("POWER_W") / 1200)))
            with k.when(lev, ">", 0):
                k.grad(
                    tx + 2.24,
                    cy - lev if side < 0 else cy,
                    tw - 4.48,
                    lev,
                    ink if side < 0 else "BG",
                    "BG" if side < 0 else ink,
                    0.92,
                )
                k.rect(tx + 2.24, cy + lev * side - 1, tw - 4.48, 2, core)
                with k.when(lev, ">", 1):
                    k.clip(tx + 2.24, cy - lev if side < 0 else cy, tw - 4.48, lev)
                    with k.repeat(3) as i:
                        bubble = cy + side * lev * ((T * 0.43 + i * 0.38) % 1)
                        k.dot(
                            tx + 2.24 + (tw - 4.48) * (0.27 + 0.22 * i),
                            bubble,
                            (tw - 4.48) * 0.09,
                            core,
                            0.84,
                        )
                    k.unclip()
            k.rect(x + 1.6, cy + side * hh / 2 - 1.6, w - 3.2, 3.2, ink)
        for j in range(1, 10):
            yy = ty + j * hh / 10
            k.line(
                x if j == 5 else tx + tw, yy, x + w if j == 5 else tx + tw + w * 0.14, yy, d, 1.6, 0.87
            )
        return
    steps = 14 if g == 4 else 17
    pitch = height / steps
    lit = k.let(5, floor(steps * load + 0.5))
    with k.repeat(steps) as i:
        y = bottom - (i + 1) * pitch
        u = i / (steps - 1)
        sx = 1
        if g == 4:
            xx = x
            pts = [(0, 0.18 * pitch), (w, 0.18 * pitch), (w, 0.70 * pitch), (0, 0.70 * pitch)]
            sx = k.let(2, 0.42)
            with k.when(i % 3, "==", 0):
                k.let(2, 0.67)
        elif g == 5:
            xx = x + w * (0.12 + 0.41 * abs(2 * u - 1))
            pts = [(0, 0.75 * pitch), (w * 0.09, 0), (w * 0.60, 0), (w * 0.48, 0.75 * pitch)]
        else:
            xx = x + w * (0.04 + 0.09 * ((i * 5) % 4))
            sx = k.let(2, 0.60 + 0.13 * ((i * 7) % 3))
            pts = [
                (w * px, pitch * py)
                for px, py in ((0, 0.86), (0.18, 0.26), (1, -0.22), (0.71, 0.47), (0.32, 0.69))
            ]
        with k.when(R("POWER_W"), ">=", 0):
            for cmp, ink in (("<", c), (">=", r if g == 6 else d)):
                with k.when(u, cmp, 0.64):
                    k.poly(pts, xx, y, ink, sx, 1, a=0.26 + 0.72 * clamp(lit - i))
        with k.when(R("POWER_W"), "<", 0):
            k.poly(pts, xx, y, "REGEN", sx, 1, a=0.26 + 0.72 * clamp(lit - (steps - 1 - i)))
    if g == 4:
        yy = bottom - (height - pitch) * (load + (1 - 2 * load) * BRAKE) - pitch * 0.5
        pts = [(0, -pitch * 0.48), (w * 0.24, 0), (0, pitch * 0.48)]
        k.poly(pts, x + w * 0.70, yy, d)
        k.poly(pts, x + w * 0.70, yy, "REGEN", a=BRAKE)
        # evaJetBrackets. Preserve the opening at the top and bottom of each side.
        left, right = x + w + 2.4, DECK.x + DECK.w - 2.4
        speed_x = DECK.x + DECK.w * 158 / 270
        room = 2 * (min(speed_x - left, right - speed_x) - 7.2)
        size = k.let(5, min(124, room / (0.68 * 1.08 * 2)))
        with k.when(R("SPEED"), ">=", 99.5):
            k.let(5, min(104, room / (0.68 * 0.96 * 3)))
        with k.when(R("SPEED"), "<", 9.5):
            k.let(5, 124)
        top = cy - 16 - size * 0.52
        end = cy - 16 + size * 0.62 + 15
        for edge, sign in ((left, 1), (right, -1)):
            k.path(
                [(edge + sign * 9, top), (edge, top + 9), (edge, end - 9), (edge + sign * 9, end)],
                c,
                2.2,
                0.89,
            )
        with k.repeat(5) as j:
            yy = top + (end - top) * (j + 1) / 6
            k.line(right - 9 * 0.52, yy, right, yy, d, 1.5)
    elif g == 5:
        ridge = [
            (x + w * 0.41 * abs(2 * i / (steps - 1) - 1), bottom - (i + 1) * pitch) for i in range(steps)
        ]
        k.polyline(ridge, d, 1.6, 0.84)


def readout_shade(k, x, y, rx, ry):
    # evaReadoutShade uses a radial black ramp in elliptical coordinates.
    # GLOW is additive, so approximate that ramp by translucent filled rings.
    circle = [(64 * math.cos(j * math.tau / 32), 64 * math.sin(j * math.tau / 32)) for j in range(32)]
    for scale, a in ((0.85, 0.037), (0.62, 0.06), (0.45, 0.073), (0.28, 0.088), (0.13, 0.056)):
        k.poly(circle, x, y, "BG", rx / 64 * scale, ry / 64 * scale, a=a)


def load_text(k, g):
    c, d, r, core, _ = colors(g)
    x = round(
        CENTRE if g == 3 else min(CENTRE, DECK.x + DECK.w - (16 if g == 4 else 4) - 12 - 23 * 0.68 * 6)
    )
    y = LOAD_Y
    if g >= 5:
        readout_shade(k, x + 26 * WX, y, min(DECK.w * 0.54, 139 * WX), 26)
    offset = k.let(2, 0)
    with k.when(R("POWER_W"), "<", -9999.49):
        k.let(2, -15)
    with k.when(R("POWER_W"), ">", 99999.49):
        k.let(2, -15)
    k.xform(offset, 0)
    k.text(2, x - 12, y, "km/h", core, 2)
    ink = d if g in (4, 5) else "PEACH" if g == 6 else c
    with k.when(R("POWER_W"), ">=", -30):
        k.poly(BOLT, x, y, ink)
        k.fmt(2, x + 12, y, "INT", R("POWER_W"), ink)
    with k.when(R("POWER_W"), "<", -30):
        k.arc(x, y, 7, -60, 246, "REGEN", 2.2)
        k.line(x - 3, y - 7, x - 6, y - 3, "REGEN", 2)
        k.fmt(2, x + 12, y, "INT", R("POWER_W"), "REGEN")
    # Units follow the sign and number of digits; the value stays live through shifts.
    k.let(5, 1)
    for t in (9.49, 99.49, 999.49, 9999.49, 99999.49):
        with k.when(abs(R("POWER_W")), ">", t):
            k.let(5, ENTER + 1)
    with k.when(R("POWER_W"), "<", -0.49):
        k.let(5, ENTER + 0.69)
    k.xform(14 * ENTER + offset, 0)
    with k.when(R("POWER_W"), ">=", -30):
        k.text(2, x + 13, y, "W", ink)
    with k.when(R("POWER_W"), "<", -30):
        k.text(2, x + 13, y, "W", "REGEN")
    k.reset()


def speed(k, g):
    c, d, r, core, _ = colors(g)
    with k.when(E("paint"), "==", 0):
        k.glow(CENTRE - 34, SPEED_Y, 85, c, 0.19)
        k.glow(CENTRE + 36, SPEED_Y, 78, c, 0.23)
    k.xform(0, 0, 0.08)
    with k.when(R("SPEED"), ">=", 9.5):
        k.text(6, CENTRE, SPEED_Y, "88", c, 1)
    k.reset()
    for cmp, f in [("<", 6), (">=", 7)]:
        with k.when(R("SPEED"), cmp, 99.5):
            if g >= 4:
                k.xform(0, 0, 0.6)
                k.fmt(f, CENTRE - 3, SPEED_Y, "INT", R("SPEED"), r, 1)
                k.fmt(f, CENTRE + 3, SPEED_Y, "INT", R("SPEED"), d, 1)
                k.reset()
            k.fmt(f, CENTRE, SPEED_Y, "INT", R("SPEED"), core, 1)


def oscilloscope(k, g, x, y, w, h, load, dim=False):
    """evaOscilloscope and evaScope, including the envelope at every Swift sample."""
    c, d, r, _, _ = colors(g)
    if g == 4:
        for i in range(1, 6):
            k.line(x + i * w / 6, y - h / 2, x + i * w / 6, y + h / 2, c, 1.4, 0.30)
        k.line(x, y, x + w, y, c, 1.4, 0.30)
    if g == 3:
        k.line(x, y, x + w, y, c, 1.4, 0.24)
    if g == 6:
        # The two limiter rails alone use Swift's [8,4] dash pattern.
        k.clip(x, y - h / 2, w, h)
        for sign in (-1, 1):
            yy = y + sign * 0.34 * h
            with k.repeat(math.ceil(w / 12)) as i:
                k.rect(x + i * 12, yy - 0.75, 8, 1.5, c, 0.70)
        k.unclip()

    steps = (48 if g == 6 else 40) if dim else (80 if g == 3 else 96)
    for echo in (True, False):
        if g == 3:
            ink = r if echo else d
            # Store rational phase rates as integers so a large Swift reference
            # timestamp does not amplify a float32 rounding error in 5.2 or 0.91.
            if echo:
                divisor = k.let(2, 5)
                phase = k.let(2, (T * 26) / divisor)
            else:
                phase = k.let(2, T * -6.5)
        elif g == 6:
            ink = c if echo else d
            phase = k.let(2, (T * 7) % 2)
        else:
            ink = d if echo else c
            offset = (0.75 if g == 4 else 1.9) if echo else 0
            if g == 4:
                phase = k.let(2, offset - T * 3)
            else:
                divisor = k.let(2, 100)
                phase = k.let(2, offset - (T * 91) / divisor)

        if g != 6:
            frequency = (6 * (0.76 if echo else 1) if g == 3 else 5 if g == 4 else 3.1) * math.pi / steps
            # Pack the same frequency in the divisor and the SIN opcode.
            # This saves a multiply per vertex without scaling up the phase error.
            scale = k.let(4, frequency)
            phase = k.let(2, phase / scale)

        def point(index, dy):
            env = sin(index, math.pi / steps)
            if g == 3:
                carrier = (cos if echo else sin)(phase + index, frequency)
                value = env * (0.48 * h * (0.72 if echo else 1)) * carrier
            elif g == 6:
                tri = 2 * abs((index * (26 / steps) + phase) % 2 - 1) - 1
                value = env * h * (-0.34 if echo else 0.40 + 0.12 * load) * tri
            else:
                value = (
                    env
                    * (h * (0.42 if g == 4 else 0.23) * (0.88 if echo else 1))
                    * sin(phase + index, frequency)
                )
            return x + index * (w / steps), y + dy + value

        # Cover both sides of a subpixel centreline. Two closely spaced narrow
        # strokes plus a translucent shoulder avoid the integer 2px stair-steps.
        # Keep X2's sharp transitions at their actual vertices.
        if g == 6 or dim:
            k.trace(
                steps,
                lambda i: point(i, 0),
                [(ink, 3, 0.52 if echo else 0.73), (ink, 1.4, 0.90 if echo else 1)],
            )
        else:
            for dy in (-0.25, 0.25):
                layers = [(ink, 3, 0.245 if echo else 0.32), (ink, 1.35, 0.74 if echo else 0.89)]
                if g == 3:
                    layers.insert(0, (ink, 4.4 if echo else 4.6, 0.15))
                k.trace(steps, lambda i: point(i, dy), layers)


def spectrum(k, g, x, w, load):
    """D's 18 columns and X1's 18 individual sheared spikes are discrete."""
    c, d, r, _, _ = colors(g)
    pitch = w / 18
    intensity = k.let(2, 0.50 + 0.24 * E("speedFrac") + 0.26 * load if g == 3 else 0.65 + 0.35 * load)
    with k.repeat(18) as i:
        z = k.let(0, 0.5 + 0.5 * sin(E("secs") * 6.5 + i * 0.72))
        xx = x + pitch * i
        if g == 3:
            h = k.let(4, DECK.h * 0.098 * (0.24 + 0.76 * z) * intensity)
            for ink, cmp in ((r, ">"), (c, "<=")):
                with k.when(z, cmp, 0.62):
                    if ink == r:
                        k.rect(xx, DECK.y + DECK.h * 0.785 - h, pitch * 0.76, h, r, 0.95)
                    else:
                        for cmp4, col in (("==", d), ("!=", c)):
                            with k.when(i % 4, cmp4, 0):
                                k.rect(xx, DECK.y + DECK.h * 0.785 - h, pitch * 0.76, h, col, 0.95)
        else:
            h = k.let(4, DECK.h * 0.166 * (0.22 + 0.65 * z) * intensity)
            base = DECK.y + DECK.h * 0.882
            top = xx + h * 0.24
            pts = [
                (xx, base),
                (top, base - h),
                (top + pitch * 0.47, base - h * 0.91),
                (xx + pitch * 0.68, base),
            ]
            bright = k.let(0, z)
            with k.when(i % 4, "==", 0):
                k.let(0, 1)
            for cmp, col in ((">", d), ("<=", c)):
                with k.when(bright, cmp, 0.85):
                    k.path(pts, col, a=0.96, fill=True)
    k.let(0, E("secs"))


def auxiliary(k, g, sync, load, dim=False):
    c, d, r, core, _ = colors(g)
    x = DECK.x + DECK.w * 0.025
    w = DECK.w * 0.93
    mid = DECK.y + DECK.h * 0.799
    h = DECK.h * 0.166
    if g == 1:
        pulse = ((T * 0.16) % 1) * 1.32 - 0.16
        xx = x + w * pulse
        u = w * 0.13
        trace = [
            (-350, 0),
            (-u, 0),
            (-0.45 * u, 0),
            (-0.15 * u, -1),
            (0.11 * u, 0.84),
            (0.39 * u, -0.39),
            (0.70 * u, 0),
            (350, 0),
        ]
        k.clip(x, mid - h / 2, w, h)
        # Scale the normalized vertical coordinates before Q4 quantization.
        height = k.let(2, h * (0.30 + 0.12 * E("demand")) / 64)
        pulse_shape = [(u0, v0 * 64) for u0, v0 in trace]
        for width, alpha in ((3, 0.36), (1.3, 0.92)):
            k.poly(pulse_shape, xx, mid, d, 1, height, mode=2, w=width, a=alpha)
        k.dot(xx + u * 0.70, mid, 2.9, core)
        k.unclip()
    if g in (2, 4, 6):
        oscilloscope(k, g, x, mid, w, h, load, dim)
    if g == 3:
        x = DECK.x + DECK.w * 0.02
        w = DECK.w * 0.94
    if g in (3, 5):
        spectrum(k, g, x, w, load)
        if g == 3:
            oscilloscope(k, g, x, DECK.y + DECK.h * 0.851, w, DECK.h * 0.094, load, dim)
    y = round(DECK.y + DECK.h * 0.935)
    if g in (1, 3, 5):
        ink = d if g == 5 else c
        start = {1: 48, 3: 62, 5: 64}[g]
        k.text(0, start, y, "SYNC", ink)
        k.fmt(0, start + 40, y, "PCT_1DEC", sync * 100, ink)
        k.text(
            0, start + 91, y, {1: "// SILENT STANDBY", 3: "// PLUG ACTIVE", 5: "// AWAKENING"}[g], ink
        )
    elif g == 2:
        with k.when(BRAKE, "<", 0.5):
            k.text(0, 157, y, "LCL // ECO FLOW", c, 1)
        with k.when(BRAKE, ">=", 0.5):
            k.text(0, 157, y, "LCL // REGEN FLOW", "REGEN", 1)
    elif g == 4:
        k.text(0, 69, y, "A10 HARMONIC SYNC", c)
        k.fmt(0, 207, y, "PCT_1DEC", sync * 100, c)
    else:
        k.text(0, 157, y, "LIMITER OFF // BEAST OVERDRIVE", d, 1)


def battery(k, g):
    c, d, r, core, _ = colors(g)
    x = BAT_X
    y = BAT_Y
    if g >= 5:
        # evaReadoutShade, below the telemetry and above the light field.
        readout_shade(
            k, POCKET.x + POCKET.w / 2, POCKET.y + POCKET.h / 2, POCKET.w * 0.73, POCKET.h * 0.77
        )
    with k.when(E("paint"), "==", 0):
        k.glow(x - 70, y, 93, c, 0.19)
    k.text(1, x, 288, PALETTES[GEARS[g]]["powerBadge"], c, 2)
    k.fmt(5, x, y, "PCT_INT", clamp(R("BAT_PCT"), 0, 100), core, 2)
    with k.when(X("BAT_VOLT_V"), ">", 0):
        with k.when(R("RANGE_KM"), ">=", 0):
            k.fmt(2, x - 86, 374, "KM", R("RANGE_KM"), c, 2)
        k.fmt(2, x - 16, 374, "1DEC", X("BAT_VOLT_V"), d, 2)
        k.text(2, x, 374, "V", d, 2)
    with k.when(X("BAT_VOLT_V"), "<=", 0):
        with k.when(R("RANGE_KM"), ">=", 0):
            k.fmt(2, x, 374, "KM", R("RANGE_KM"), c, 2)
    if g in (1, 2):
        pct = k.let(0, clamp(R("BAT_PCT") * 0.01))
    if g == 2:
        battery_reservoir(k, pct, c, "REGEN")
    elif g == 1:
        box = ECO_TRACK
        h = box.h * 0.76
        beveled_track(k, box.x, box.y + 0.12 * box.h, box.w, h, h * 0.16, pct, c, d, 8)
    else:
        box = ECO_TRACK
        n = {3: 20, 4: 12, 5: 14, 6: 10}[g]
        cut = {3: 0, 4: box.h, 5: 0, 6: min(box.h, box.w / n * 0.46)}[g]
        step = (box.w - cut) / n
        stops = {3: (4, 13), 4: (3, 9), 5: (3, 9), 6: (5, 8)}[g]
        inks = (c, r, d) if g == 6 else (r, c, d)
        # Keep half-tile boundaries exact (e.g. X2 at 5% and X1 at 25%).
        # A packed 0.01 multiplier rounds slightly down. DIV_SAFE by an exact
        # integer gives the same result as Swift roundInt at those boundaries.
        hundred = k.let(0, 100)
        lit = k.let(1, floor((clamp(R("BAT_PCT"), 0, 100) * n + 50) / hundred))
        if g == 5:
            # POLY fills both endpoints. Keep one unlit pixel between tips
            # after Q4 rounding, including the widest row of the diamond.
            rx = min(step * 0.46, (step - 2.0625) / 2)
            pts = [(px * rx, py * min(step * 0.46, box.h * 0.5)) for px, py in DIAMOND]
        else:
            width = step * 0.78
            pts = [(0, box.h), (cut, 0), (cut + width, 0), (width, box.h)]
        a, b = stops
        for lo, hi, ink in ((0, a, inks[0]), (a, b, inks[1]), (b, n, inks[2])):
            with k.repeat(hi - lo) as i:
                xx = box.x + step * (i + lo)
                on = clamp(lit - (i + lo))
                if g == 3:
                    with k.when(lit, ">", i + lo):
                        k.rect(xx, box.y, step * 0.76, box.h, ink, 0.96)
                    with k.when(lit, "<=", i + lo):
                        k.rect(xx, box.y, step * 0.76, box.h, c, 0.16)
                elif g == 5:
                    k.poly(pts, xx + step / 2, box.y + box.h / 2, ink, a=0.20 + 0.76 * on)
                else:
                    k.poly(pts, xx, box.y, ink, a=0.20 + 0.76 * on)


def instruments(k, g, boot=False):
    # Locals 0/2/4/5 are scratch below. Stage and nitro run before this block.
    k.view("drive")
    k.let(4, clamp(PALETTES[GEARS[g]]["syncBase"] * 0.78 + 0.18 * E("speedFrac") + 0.19 * E("demand")))
    header_track(k, g, IRIS)
    load = k.let(1, clamp(E("demand") + clamp(-R("POWER_W") / 1200)))
    gauge(k, g, load)
    speed(k, g)
    load_text(k, g)
    k.let(5, IRIS)
    if boot or g in (1, 5):
        auxiliary(k, g, ENTER, load)
    else:
        with k.when(E("paint"), "==", 0):
            auxiliary(k, g, ENTER, load)
        with k.when(E("paint"), "==", 1):
            auxiliary(k, g, ENTER, load, dim=True)
    k.view("power")
    battery(k, g)
    k.view()


def footer(k):
    k.rect(0, 418, 854, 56, "DEEP", 0.95)
    for g, code in GEARS.items():
        c, d, r, core, _ = colors(g)
        with k.when(E("stage"), "==", g):
            k.rect(0, 416, 854, 5, c, 0.3)
            k.rect(0, 417, 854, 2, c)
            k.text(1, 108, 447, "TRIP", c)
            k.text(1, 828, 447, PALETTES[code]["footerStatus"], d, 2)
            if g >= 3:
                for x in [0, 838]:
                    k.diag(x, 420, 16, 54, 11, c, E("secs") * 18)
            if g >= 5:
                p = (E("secs") * (0.31 if g == 5 else 0.43)) % 1
                k.rect(930 * p - 76 if g == 5 else 854 - 930 * p, 416, 76, 3, d if g == 5 else r)
    k.fmt(2, 26, 447, "TIME_HM", R("HOUR"))
    k.fmt(1, 152, 447, "1DEC_KM", R("TRIP_KM"))
    for x in (97, 240, 364, 489):
        k.rect(x, 436, 1, 22, "MUTED", 0.78)
    for x, b in ((251, "F"), (375, "R")):
        pressure = R(b + "_TP_BAR")
        temp = R(b + "_TP_TEMP")
        k.text(1, x + 10, 447, b, "INK")
        with k.when(pressure, ">", 0):
            # Same severity mapping as evaTireLevel in the source theme.
            severity = k.let(0, 0)
            for level, low, high, heat in ((1, 1.85, 3.10, 52), (2, 1.55, 3.35, 62)):
                with k.when(pressure, "<", low):
                    k.let(0, level)
                with k.when(pressure, ">", high):
                    k.let(0, level)
                with k.when(temp, ">=", heat):
                    k.let(0, level)
            for i, ink in enumerate(("ACCENT_2", "AMBER", "HOT")):
                with k.when(severity, "==", i):
                    k.dot(x, 447, 3.7, ink)
                    k.fmt(1, x + 26, 447, "1DEC", pressure, "INK" if i == 0 else ink)
                    k.fmt(1, x + 106, 447, "DEGC", temp, "INK_DIM" if i == 0 else ink, 2)
        with k.when(pressure, "<=", 0):
            k.dot(x, 447, 3.7, "MUTED")
            k.text(1, x + 25, 447, "--", "INK_DIM")
    with k.when(X("IND_WEATHER_VALID"), ">", 0.5):
        with k.when(X("WEATHER_ICON"), ">=", 20):
            k.icon(X("WEATHER_ICON"), 498, 430, "INK")
            k.fmt(2, 538, 447, "DEGC", R("AMB_TEMP"))
            with k.when(X("WEATHER_WARN"), ">", 0.5):
                k.rect(501, 466, 89, 2, "HOT")
