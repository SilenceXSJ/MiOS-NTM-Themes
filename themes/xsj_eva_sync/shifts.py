# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Native overlays for the six targets of renderAsukaGearTransition."""

import math
import re

from design import GEARS, colors
from drive import (
    BAT_X,
    BAT_Y,
    LOAD_Y,
    auxiliary,
    battery,
    gauge,
    header_track,
    load_text,
    nameplate,
    speed,
)
from lettering import contours
from original import CENTRE, PALETTES, SPEED_Y, SWIFT, field, section

from shared.scene import clamp, cos, ease, floor, local, sin, smooth
from shared.scene import reg as R
from shared.scene import state as E

STEPS = ("BlastDoors", "LCLWave", "HexCascade", "CombatGlitch", "OctWarpPortal", "XSlashShatter")
TITLE_END = float(field(SWIFT, r"let asukaX1PortalTitleEnd = ([.\d]+)"))


def caption(g):
    text = section("private func eva" + STEPS[g - 1] + "(", "\n}")
    label, start, end = re.search(r'evaShiftTitle\(c, s, "([^"]+)", ([.\d]+), ([\w.]+)\)', text).groups()
    return label, float(start), TITLE_END if end == "asukaX1PortalTitleEnd" else float(end)


def hash_unit(i, salt):
    # NinebotDash DashCanvas.hashUnit. Match the original 36 bubble positions.
    x = (i * 374761393 + salt * 668265263) & 0xFFFFFFFF
    x = ((x ^ (x >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((x ^ (x >> 16)) & 65535) / 65536


def cubic(k, x, index):
    u = k.let(index, clamp(x))
    # Both branches are evaluated with the same input (do not overwrite it midway).
    v = k.let(index + 1, 4 * u * u * u)
    with k.when(u, ">=", 0.5):
        k.let(index + 1, 1 - 4 * (1 - u) * (1 - u) * (1 - u))
    return v


def liquid_edge(k, p):
    return k.let(2, 480 * (1.08 - 1.18 * cubic(k, p / 0.84, 2)))


def wave_x(p):
    return -120 + 1214 * clamp(p / 0.82)


def aperture(p):
    return ease(p / 0.80) * (math.hypot(854, 480) * 0.62)


def tape(k, y, h, pitch, ink, scroll, a=1):
    # evaStripe: phase is local to the moving plate, not the screen y.
    slats = []
    for i in range(12):
        x = i * pitch
        slats.extend(((x, h), (x + h, 0), (x + h + 0.49 * pitch, 0), (x + 0.49 * pitch, h)))
    k.xform(scroll % pitch, y, a)
    for i in range(math.ceil((854 + h + pitch) / (12 * pitch))):
        k.poly(slats, i * 12 * pitch - h - pitch, 0, ink)
    k.reset()


def blast_doors(k, p, now, ink, secondary, core):
    h = k.let(2, 246 * ease(p / 0.36) * (1 - ease((p - 0.44) / 0.56)))
    with k.when(h, ">", 0.1):
        for top in (True, False):
            y = 0 if top else 480 - h
            edge = h if top else y
            k.grad(0, y, 854, h, "DOOR_TOP", "DOOR_BASE")
            tape(k, edge - 12 if top else edge, 12, 22, ink, now * (60 if top else -60))
            k.line(0, edge, 854, edge, core, 2.6)
    flash = k.let(3, clamp(1 - abs(p - 0.41) / 0.11))
    with k.when(flash, ">", 0):
        k.line(0, 240, 854, 240, core, 8 * flash, flash)


def lcl_wave(k, t, ink, secondary, core):
    """evaLCLWave. Both 40-segment VM paths meet on the same surface vertex."""
    base = liquid_edge(k, t)
    fade = k.let(3, clamp((1 - t) / 0.22))
    now = k.let(4, E("secs"))
    k.grad(0, base + 25, 854, 70, "LCL_MID", "LCL_END")

    def surface(i):
        x = i / 64
        y = base + 18 * sin(4.5 * math.pi * x + 10 * now) + 7 * cos(8 * math.pi * x - 14 * now)
        return 854 * x, y

    k.trace(
        64, surface, [(ink, 7.5, 0.32 * fade), (core, 3.2, fade)], fill_to=(base + 25, ink, 0.24 * fade)
    )
    # Keep Swift's actual hashUnit values. Compute each moving centre once.
    k.xform(0, 0, fade)
    for i in range(36):
        radius = 3.5 + 8.5 * hash_unit(i, 43)
        x = k.let(1, 854 * hash_unit(i, 71) + 3 * sin(now, 4, i))
        y = k.let(5, base + 100 * hash_unit(i, 17) - (t * 130 + hash_unit(i, 29) * 60) % 120)
        k.arc(x, y, radius, 0, 360, secondary, 1.6, 0.74)
        k.dot(x - radius * 0.32, y - radius * 0.36, radius * 0.15, core)
    k.reset()


def polygon(n, radius, phase=0):
    return [
        (radius * math.cos(phase + i * math.tau / n), radius * math.sin(phase + i * math.tau / n))
        for i in range(n)
    ]


def hex_cascade(k, p, now, ink, secondary, core):
    # Cells beyond the 135 px frontier have no luminous rim. For each row
    # only the last three columns can be between 0.01 and 0.96.
    dy = 34 * math.sqrt(3)
    hexagon = polygon(6, 34)
    wave = k.let(1, wave_x(p))
    with k.repeat(10) as row:
        col = k.let(2, floor((wave - (row * dy - 240) * 0.16) / 51))
        with k.repeat(3) as j:
            x = k.let(3, (col - j) * 51)
            y = k.let(4, (row + 0.5 * ((col - j + 8) % 2)) * dy)
            u = k.let(5, (wave - x - (y - 240) * 0.16) / 135)
            with k.when(u, ">", 0.01):
                with k.when(u, "<", 0.96):
                    glow = k.let(5, sin(u, math.pi))
                    k.poly(hexagon, x, y, ink, a=0.34 * glow)
                    k.poly(hexagon, x, y, core, mode=1, w=2.2, a=glow)


def strip(p, i):
    return ease((p - (i * 3 % 7) * 0.045) / 0.5)


def combat_glitch(k, p, now, ink, secondary, core):
    with k.repeat(8) as i:
        u = k.let(2, strip(p, i))
        with k.when(u, ">", 0.005):
            with k.when(u, "<", 1):
                edge = k.let(3, 854 * (u + i % 2 * (1 - 2 * u)))
                # Continue the strip in front of the portrait. After the
                # central handover only the unexposed half remains shaded.
                a = k.let(4, clamp((edge - 300) / 332))
                f = k.let(5, i % 2)
                with k.when(E("stage"), "==", 4):
                    k.let(5, 1 - i % 2)
                k.rect(300 + 332 * a * f, 60 * i, 332 * (a + f * (1 - 2 * a)), 60.5, "BG", 0.72)
                k.line(edge, i * 60, edge, i * 60 + 60.5, core, 4)
    fade = k.let(2, clamp((1 - p) / 0.35))
    flash = k.let(3, fade * (0.76 + 0.24 * sin(now, 28)))
    for y, sign in ((56, 1), (380, -1)):
        k.rect(0, y, 854, 32, "COMBAT", 0.92 * fade)
        tape(k, y, 7, 18, ink, now * (sign * 90), flash)
        tape(k, y + 25, 7, 18, ink, now * (-sign * 90), flash)
        k.xform(0, 0, flash)
        k.text(1, 427, y + 16, "EVA-01 // 加速 // PILOT IKARI", ink, 1)
        k.reset()


def portal(k, p, now, ink, secondary, core):
    v = k.let(2, ease(p / 0.8))
    angle = k.let(3, (1 - v) * 1.15 + math.pi / 8)
    fade = k.let(4, clamp((1 - p) / 0.28))
    octagon = polygon(8, 128)
    for j in range(5):
        color = secondary if j % 2 else ink
        size = k.let(5, v * (math.hypot(854, 480) * 0.62 * (1 - 0.14 * j) / 128))
        a = fade * (1 - 0.16 * j)
        k.poly(octagon, 427, 240, color, size, size, angle + 0.12 * j, 1, 8, 0.30 * a)
        k.poly(
            octagon,
            427,
            240,
            core if j == 0 else color,
            size,
            size,
            angle + 0.12 * j,
            1,
            4 if j == 0 else 2.2,
            a,
        )


def shake(k, p, now):
    amplitude = k.let(3, 0)
    with k.when(p, ">", 0.16):
        k.let(3, 7 * clamp((0.72 - p) / 0.56))
    k.xform(amplitude * sin(now, 110), amplitude * cos(now, 128))


def shatter(k, p, now, ink, secondary, core):
    explode = k.let(2, ease((p - 0.20) / 0.68))
    shake(k, p, now)
    with k.when(p, ">", 0.20):
        with k.when(p, "<", 0.86):
            radius = math.hypot(854, 480)
            triangle = [(0, 0), (radius, 0), (radius * math.cos(math.pi / 6), radius * 0.5)]
            with k.repeat(12) as i:
                angle = i * math.pi / 6 - 0.20
                dist = k.let(3, explode * (360 + 140 * (i % 3)))
                x = k.let(4, 427 + dist * cos(angle + math.pi / 12))
                y = k.let(5, 240 + dist * sin(angle + math.pi / 12))
                spin = k.let(3, angle + explode * (1 - 2 * (i % 2)) * (0.28 + 0.10 * (i % 4)))
                fade = clamp((0.86 - p) / 0.41)
                k.poly(triangle, x, y, "BG", angle=spin, a=fade * 0.76 * clamp((p - 0.23) / 0.05))
                for parity, color in enumerate((secondary, ink)):
                    with k.when(i % 2, "==", parity):
                        k.poly(triangle, x, y, color, angle=spin, mode=1, w=2.2, a=fade * 0.9)
    with k.when(p, "<", 0.45):
        alpha = k.let(3, clamp((0.45 - p) / 0.23))
        for i, color in enumerate((secondary, ink)):
            u = k.let(4, 1 - clamp((p - i * 0.06) / (0.22 if i else 0.26)))
            length = k.let(4, 1 - u * u * u)
            x = 854 * i
            ex = k.let(5, x + (854 - 1708 * i) * length)
            k.line(x, 0, ex, 480 * length, color, 14 * alpha, alpha)
            k.line(x, 0, ex, 480 * length, core, 4.5 * alpha, alpha)
    with k.when(p, ">", 0.16):
        with k.when(p, "<", 0.88):
            a = k.let(3, sin((p - 0.16) / 0.72, math.pi))
            with k.repeat(8) as i:

                def bolt(j):
                    angle = i * math.pi / 4 + 0.18 + 0.22 * sin(now * 55 + i * 9 + j * 5)
                    r = j * 105 * explode
                    return 427 + cos(angle) * r, 240 + sin(angle) * r * 0.72

                k.trace(4, bolt, [(secondary, 3.2, a), (core, 1.4, a)])
    k.reset()


def shade(k, p):
    u = k.let(1, clamp(1 - p / 0.22))
    fade = cubic(k, (p - 0.68) / 0.32, 2)
    a = k.let(4, 0.68 * (1 - u * u * u - fade))
    # Draw only the part of the dimmed deck visible between the moving doors.
    gap = k.let(2, 0)
    with k.when(E("target"), "==", 1):
        k.let(2, 246 * ease(p / 0.36) * (1 - ease((p - 0.44) / 0.56)))
    # Composite X2's white flash and HUD attenuation into one pass. The SDK
    # palette has no runtime RGB expression, so sample its tint in 10 levels.
    pulse = k.let(3, 0)
    with k.when(E("target"), "==", 6):
        k.let(3, floor(10 * clamp(1 - abs(p - 0.23) / 0.05) + 0.5))
    with k.when(pulse, "<", 0.5):
        with k.when(a, ">", 0.002):
            k.rect(0, gap, 854, clamp(480 - 2 * gap, 0, 480), "BG", a)
    for n in range(1, 11):
        with k.when(pulse, "==", n):
            k.rect(0, 0, 854, 480, f"FLASH_{n}", a * (1 - 0.058 * n) + 0.058 * n)


def title(k, g, p):
    c, _, _, core, _ = colors(g)
    label, start, end = caption(g)
    a = k.let(1, clamp((p - start) / 0.16) * clamp((end - p) / 0.20))
    with k.when(a, ">", 0.01):
        phase = k.let(2, clamp((p - start) / (end - start)))
        echo = k.let(3, 0.68 * a * (1 - smooth(phase)))
        offset = k.let(4, (1.02 if g > 4 else 0.78) * 96 * phase * (2 - phase))
        with k.repeat(3) as i:
            k.dot(427, 240, 100 - i * 26, "BLACK", 0.265 * a)
        k.xform(0, 0, a)
        k.text(1, 427, 178, label, c, 1)
        nameplate(k, g, 380, 293, core)
        with k.when(echo, ">", 0.01):
            k.xform(-offset, 0, echo)
            for j in GEARS:
                if j != g:
                    with k.when(E("source"), "==", j):
                        for loop in contours(GEARS[g]):
                            k.poly(loop, 427, 240, colors(j)[0], mode=2, w=2.4)
            k.xform(offset, 0, echo)
            for loop in contours(GEARS[g]):
                k.poly(loop, 427, 240, c, mode=2, w=2.4)
        k.xform(0, 0, a)
        k.text(7, 427, 240, GEARS[g], core, 1)
        k.reset()


def mask_old_deck(k):
    """Bound the source telemetry to the unrevealed side of E and D."""
    with k.when(E("paint"), "==", 1):
        with k.when(E("target"), "==", 2):
            k.clip(0, 0, 854, clamp(liquid_edge(k, E("shift")), 0, 480))
        with k.when(E("target"), "==", 3):
            w = k.let(3, clamp(wave_x(E("shift")) - 38, 0, 854))
            k.clip(w, 0, 854 - w, 480)


def restore_deck(k):
    with k.when(E("paint"), "==", 1):
        with k.when(E("target"), "==", 2):
            k.unclip()
        with k.when(E("target"), "==", 3):
            k.unclip()


def cut_layer(k, g):
    k.view("drive")
    k.let(0, E("secs"))
    sync = k.let(
        4, clamp(PALETTES[GEARS[g]]["syncBase"] * 0.78 + 0.18 * E("speedFrac") + 0.19 * E("demand"))
    )
    header_track(k, g, sync)
    gauge(k, g, k.let(1, clamp(E("demand") + clamp(-R("POWER_W") / 1200))))
    speed(k, g)
    load_text(k, g)
    k.let(5, sync)
    auxiliary(k, g, local(5), local(1), dim=True)
    k.view("power")
    battery(k, g)
    k.view()


def sliced(k, g, dx):
    """Masked speed and power move within each incoming band."""
    c, d, _, core, _ = colors(g)
    k.xform(dx, 0)
    with k.when(R("SPEED"), "<", 99.5):
        k.fmt(6, CENTRE, SPEED_Y, "INT", R("SPEED"), core, 1)
    with k.when(R("SPEED"), ">=", 99.5):
        k.fmt(7, CENTRE, SPEED_Y, "INT", R("SPEED"), core, 1)
    k.text(2, CENTRE - 12, LOAD_Y, "km/h", core, 2)
    k.fmt(2, CENTRE + 12, LOAD_Y, "INT", R("POWER_W"), d)
    k.text(1, 177, 88, "// " + PALETTES[GEARS[g]]["engTag"], d)
    if g == 5:
        k.fmt(5, BAT_X, BAT_Y, "PCT_INT", clamp(R("BAT_PCT"), 0, 100), core, 2)
        k.text(1, BAT_X, 288, PALETTES[GEARS[g]]["powerBadge"], c, 2)
    k.reset()


def projection(k):
    k.annotate("transition_layers")
    for g in (2, 3, 4, 5):
        with k.when(E("target"), "==", g):
            p = k.let(0, E("shift"))
            if g == 2:
                base = liquid_edge(k, p)
                k.clip(0, base, 854, 480 - base)
                cut_layer(k, g)
                k.unclip()
            elif g == 3:
                w = k.let(3, clamp(wave_x(p) - 38, 0, 854))
                k.clip(0, 0, w, 480)
                cut_layer(k, g)
                k.unclip()
            elif g == 4:
                with k.repeat(8) as i:
                    u = k.let(1, strip(p, i))
                    with k.when(u, ">", 0.005):
                        left = k.let(2, i % 2 * 854 * (1 - u))
                        right = k.let(3, left + 854 * u)
                        k.rect(left, i * 60, clamp(right, 0, 300) - clamp(left, 0, 300), 60.5, "COMBAT")
                        x = k.let(4, clamp(left, 632, 854))
                        k.rect(x, i * 60, clamp(right - 632, 0, 222) - x + 632, 60.5, "COMBAT")
                        k.clip(left, i * 60, 854 * u, 60.5)
                        sliced(k, g, (2 * (i % 2) - 1) * 28 * (1 - u))
                        k.unclip()
            else:
                radius = k.let(2, aperture(p))
                # Bound each band inside the rotating octagon. The outer ring
                # itself remains a true 8-gon, including its changing rotation.
                with k.repeat(8) as i:
                    half = k.let(4, radius * 0.96 * cos(i, math.pi / 8, -3.5 * math.pi / 8))
                    y = k.let(5, 240 + radius * (i * 0.24 - 0.96))
                    k.rect(427 - half, y, clamp(half - 127, 0, 428), radius * 0.24 + 0.5, "SHADE")
                    k.rect(632, y, clamp(half - 205, 0, 428), radius * 0.24 + 0.5, "SHADE")
                    k.clip(427 - half, y, 2 * half, radius * 0.24 + 0.5)
                    sliced(k, 5, 0)
                    k.unclip()


def portal_clip(k, opening):
    with k.when(E("paint"), "==", 1):
        with k.when(E("target"), "==", 5):
            with k.when(E("stage"), "==", 5):
                if opening:
                    radius = k.let(2, aperture(E("shift")))
                    size = radius / 128
                    angle = (1 - ease(E("shift") / 0.80)) * 1.15 + math.pi / 8
                    k.poly(polygon(8, 128), 427, 240, "SHADE", size, size, angle)
                    half = k.let(4, radius * 0.94)
                    k.clip(427 - half, 240 - half, 2 * half, 2 * half)
                else:
                    k.unclip()


def shift(k):
    k.annotate("shift")
    with k.when(E("shift"), "<", 1):
        p = k.let(0, E("shift"))
        k.view()
        shade(k, p)
        now = k.let(1, E("secs"))
        for g, code in GEARS.items():
            c, d, _, core, _ = colors(g)
            with k.when(E("target"), "==", g):
                k.annotate("shift_" + code)
                if g == 2:
                    lcl_wave(k, p, c, d, core)
                else:
                    (blast_doors, None, hex_cascade, combat_glitch, portal, shatter)[g - 1](
                        k, p, now, c, d, core
                    )
                title(k, g, p)
