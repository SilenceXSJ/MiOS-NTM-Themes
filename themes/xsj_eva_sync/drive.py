# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""The drive deck, battery pocket and footer from EVATheme.swift (lines 2622–3522)."""

import math

from design import GEARS, colors
from eco import battery_reservoir
from original import CENTRE, DECK, PALETTES, POCKET, SPEED_Y, WX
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


def header_track(k, g, sync):
    """evaHeader + evaHeaderTrack. Plate outlines come straight from evaOutlines."""
    c, d, r, core, _ = colors(g)
    x = round(DECK.x)
    y = DECK.y + 10
    w = DECK.w * 0.0535 * 18
    step = w / 18
    if g == 1:
        k.line(x, y + 16, x + w, y + 16, c, 1.5, 0.83)
        for i in range(25):
            px = x + i * w / 24
            k.line(px, y + 16, px, y + (3 if i % 6 == 0 else 10), c, 1.5, 0.83)
        k.poly(DIAMOND, x + 6 + sync * (w - 12), y + 16, d, 6, 6)
        k.poly(DIAMOND, x + 19, 88, d, 4, 4)
    elif g == 2:
        k.poly(
            [(6, 0), (w - 6, 0), (w, 6), (w, 10), (w - 6, 16), (6, 16), (0, 10), (0, 6)],
            x,
            y,
            c,
            mode=1,
            w=1.5,
        )
        k.grad(x + 5, y + 4, (w - 10) * sync, 8, c, core, 0.92, False)
        for j in (0, 1):
            k.poly(
                [(0, 0), (6, -3), (13, -2), (19, 3), (25, 3), (29, 1)],
                x + 6,
                85 + j * 6,
                c,
                mode=2,
                w=1.7,
            )
    else:
        for i in range(18):
            ink = c
            if g == 3:
                tile = [(0.26, 0), (0.94, 0), (0.68, 1), (0, 1)]
                ink = d if i < 8 else c if i < 15 else r
            if g == 4:
                tile = [(0, 0), (0.55, 0), (0.95, 0.48), (0.54, 1), (0, 1), (0.39, 0.48)]
                ink = c if i < 9 else d if i < 15 else r
            if g == 5:
                rise = 0.16 + 0.12 * (i - 14) if i >= 14 else 0
                tile = [(0, 1), (0.45, -rise), (0.97, -rise), (0.54, 1)]
                ink = c if i < 10 else r if i < 14 else d
            if g == 6:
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
        for i in range(25):
            a = math.radians(138 + i * 84 / 24)
            q = radius * (0.87 if i % 6 == 0 else 0.925)
            k.line(
                cx + q * math.cos(a),
                cy + q * math.sin(a),
                cx + radius * math.cos(a),
                cy + radius * math.sin(a),
                c,
                1.55,
                0.72,
            )
        a = k.let(5, math.pi + math.radians(42) * (E("demand") - clamp(-R("POWER_W") / 1200)))
        k.poly(DIAMOND, cx + radius * cos(a), cy + radius * sin(a), d, radius * 0.044, radius * 0.044)
        return
    if g == 3:
        k.arc(cx, cy, 158 * scale, 134.5, 225.5, c, 1.5, 0.42)
        arc = []
        lit = k.let(5, floor(24 * E("demand") + 0.5))
        for i in range(24):
            a = 2.35 + 1.58 * i / 24 + 0.008
            b = a + 1.58 / 24 - 0.016
            pts = [
                (rad * math.cos(u) * scale, rad * math.sin(u) * scale)
                for rad, u in [(152, a), (152, b), (129, b), (129, a)]
            ]
            ink = d if i < 11 else c if i < 19 else r
            k.poly(pts, cx, cy, c, a=0.18)
            with k.when(lit, ">", i):
                k.poly(pts, cx, cy, ink, a=0.96)
            arc.append(pts)
        with k.when(BRAKE, ">", 0.001):
            k.xform(0, 0, BRAKE)
            lit = k.let(5, floor(24 * load + 0.5))
            for i, pts in enumerate(reversed(arc)):
                with k.when(lit, ">", i):
                    k.poly(pts, cx, cy, "REGEN", a=0.96)
            k.reset()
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
        for j in range(1, 10):
            yy = ty + j * hh / 10
            k.line(
                x if j == 5 else tx + tw, yy, x + w if j == 5 else tx + tw + w * 0.14, yy, d, 1.6, 0.87
            )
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
        return
    steps = 14 if g == 4 else 17
    pitch = height / steps
    segments = []
    lit = k.let(5, floor(steps * E("demand") + 0.5))
    for i in range(steps):
        u = i / (steps - 1)
        y = bottom - (i + 1) * pitch
        ink = c if u < 0.64 else r if g == 6 else d
        alpha = 0.26 + 0.72 * clamp(lit - i)
        if g == 4:
            ww = w * (0.67 if i % 3 == 0 else 0.42)
            pts = [(0, pitch * 0.18), (ww, pitch * 0.18), (ww, pitch * 0.70), (0, pitch * 0.70)]
            xx = x
        elif g == 5:
            xx = x + w * (0.12 + 0.41 * abs(2 * u - 1))
            pts = [(0, pitch * 0.75), (w * 0.09, 0), (w * 0.6, 0), (w * 0.48, pitch * 0.75)]
        else:
            xx = x + w * (0.04 + 0.09 * ((i * 5) % 4))
            reach = w * (0.60 + 0.13 * ((i * 7) % 3))
            pts = [
                (0, pitch * 0.86),
                (0.18 * reach, pitch * 0.26),
                (reach, -pitch * 0.22),
                (0.71 * reach, pitch * 0.47),
                (0.32 * reach, pitch * 0.69),
            ]
        k.poly(pts, xx, y, ink, a=alpha)
        segments.append((pts, xx, y))
    with k.when(BRAKE, ">", 0.001):
        k.xform(0, 0, BRAKE)
        lit = k.let(5, floor(load * steps + 0.5))
        for i, (pts, xx, y) in enumerate(reversed(segments)):
            with k.when(lit, ">", i):
                k.poly(pts, xx, y, "REGEN", a=0.98)
        k.reset()
    if g == 4:
        yy = bottom - (height - pitch) * (load + (1 - 2 * load) * BRAKE) - pitch * 0.5
        pts = [(0, -pitch * 0.48), (w * 0.24, 0), (0, pitch * 0.48)]
        k.poly(pts, x + w * 0.70, yy, d)
        k.poly(pts, x + w * 0.70, yy, "REGEN", a=BRAKE)
        for j in range(1, 6):
            k.line(287, 126 + j * 159 / 6, 292, 126 + j * 159 / 6, d, 1.5)
        for edge, sign in ((77, 1), (292, -1)):
            k.poly([(11 * sign, 0), (0, 12), (0, 147), (11 * sign, 159)], edge, 126, c, mode=2, w=2)
    if g == 5:
        k.polyline([(51, 120), (34, 205), (51, 291)], d, 1.5, 0.86)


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


def oscilloscope(k, g, x, y, w, h):
    # evaOscilloscope and evaScope. Both traces use the Swift sinusoidal
    # aperture. PATH vertices are evaluated at runtime, including the echo.
    c, d, r, _, _ = colors(g)
    n = {2: 24, 3: 32, 4: 32}[g]
    if g == 4:
        for i in range(1, 6):
            k.line(x + i * w / 6, y - h / 2, x + i * w / 6, y + h / 2, c, 1.4, 0.30)
        k.line(x, y, x + w, y, c, 1.4, 0.30)
    if g == 3:
        k.line(x, y, x + w, y, c, 1.4, 0.24)
    for echo in (True, False):
        pts = []
        for i in range(n + 1):
            u = i / n
            env = h * math.sin(math.pi * u) if i not in (0, n) else 0.0
            if g == 3:
                a = u * math.pi * 6.0
                value = 0.48 * env * (0.72 * cos(T, 5.20, 0.76 * a) if echo else sin(T, -6.50, a))
                ink = r if echo else d
            else:
                a = math.pi * u * (5.0 if g == 4 else 3.1)
                value = (
                    env
                    * (0.42 if g == 4 else 0.23)
                    * (0.88 if echo else 1)
                    * sin(T, -3.0 if g == 4 else -0.91, a + ((0.75 if g == 4 else 1.9) if echo else 0))
                )
                ink = d if echo else c
            pts.append((x + w * u, y + value))
        k.path(pts, ink, 2 if echo else 2.2, 0.90 if echo else 1)


def auxiliary(k, g, sync, load):
    c, d, r, core, _ = colors(g)
    x = DECK.x + DECK.w * 0.025
    w = DECK.w * 0.93
    mid = DECK.y + DECK.h * 0.799
    bottom = DECK.y + DECK.h * 0.882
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
        k.poly(trace, xx, mid, d, 1, h * (0.30 + 0.12 * E("demand")), mode=2, w=1.7, a=0.92)
        k.dot(xx + u * 0.70, mid, 2.9, core)
        k.unclip()
    if g in (2, 4):
        oscilloscope(k, g, x, mid, w, h)
    if g == 3:
        x = DECK.x + DECK.w * 0.02
        w = DECK.w * 0.94
    if g in (3, 5):
        intensity = k.let(
            2, 0.50 + 0.24 * E("speedFrac") + 0.26 * load if g == 3 else 0.65 + 0.35 * load
        )
        for i in range(18):
            z = k.let(0, 0.5 + 0.5 * sin(E("secs"), 6.5, i * 0.72))
            xx = x + i * w / 18
            if g == 3:
                h = k.let(4, 36.65 * (0.24 + 0.76 * z) * intensity)
                with k.when(z, ">", 0.62):
                    k.rect(xx, 338 - h, 10.6, h, r)
                with k.when(z, "<=", 0.62):
                    k.rect(xx, 338 - h, 10.6, h, d if i % 4 == 0 else c)
            else:
                h = k.let(4, 62.08 * (0.22 + 0.65 * z) * intensity)
                k.line(xx + 3, bottom, xx + 0.24 * h + 3, bottom - h, d if i % 4 == 0 else c, 7)
                if i % 4:
                    with k.when(z, ">", 0.85):
                        k.line(xx + 3, bottom, xx + 0.24 * h + 3, bottom - h, d, 7)
        k.let(0, E("secs"))
        if g == 3:
            oscilloscope(k, g, x, DECK.y + DECK.h * 0.851, w, DECK.h * 0.094)
    if g == 6:
        k.clip(x, mid - h / 2, w, h)
        for j in range(2):
            y = mid + (-0.34 if not j else 0.34) * h
            for b in range(22):
                k.line(x + b * 12, y, x + b * 12 + 8, y, c, 1.5, 0.70)
        # The 26 triangle extrema advance with phase. Evaluate the aperture
        # at the nearest original extremum and clip both ends to the deck.
        for echo in (True, False):
            pts = [
                (i * w / 26, (-1) ** i * h * math.sin(math.pi * min(1, max(0, (i - 1) / 26))))
                for i in range(29)
            ]
            k.poly(
                pts,
                x - ((T * 7) % 2) * w / 26,
                mid,
                c if echo else d,
                1,
                -0.34 if echo else (0.40 + 0.12 * load),
                mode=2,
                w=1.9 if echo else 2.5,
                a=0.90 if echo else 1,
            )
        k.unclip()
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
    pct = k.let(0, clamp(R("BAT_PCT") * 0.01))
    if g == 2:
        battery_reservoir(k, pct, c, "REGEN")
    elif g == 1:
        k.poly(
            [(0, 5), (5, 0), (184, 0), (189, 5), (189, 9), (184, 13), (5, 13), (0, 9)],
            x - 189,
            391,
            c,
            mode=1,
            w=1.4,
        )
        k.grad(x - 185, 395, 181 * pct, 6, c, core, 0.86, False)
    elif g == 3:
        for a, n, ink in [(0, 4, r), (4, 9, c), (13, 7, d)]:
            k.seg(x - 190 + 9.5 * a, 391, 9.5 * n, 13, n, clamp((pct * 20 - a) / n), ink)
    else:
        n = {4: 12, 5: 14, 6: 10}[g]
        s = (190 - (0 if g == 5 else 13)) / n
        for i in range(n):
            if g == 5:
                ink = r if i < 3 else c if i < 9 else d
                pts = [(0, 6.5), (6, 0), (12, 6.5), (6, 13)]
            else:
                ink = (
                    (c if i < 5 else r if i < 8 else d)
                    if g == 6
                    else (r if i < 3 else c if i < 9 else d)
                )
                pts = [(0, 13), (10, 0), (10 + s * 0.78, 0), (s * 0.78, 13)]
            k.poly(pts, x - 190 + i * s, 391, ink, a=0.18 + 0.8 * clamp(pct * n - i))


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
    auxiliary(k, g, ENTER, load)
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
