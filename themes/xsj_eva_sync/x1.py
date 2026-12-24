# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""X1 power edge and the asukaX1RoarScene camera shared by Kit and NTM."""

import math
from contextlib import nullcontext

from original import RECTS, SWIFT, field

from shared.scene import clamp, floor, local, ramp, sin, smooth, sqrt
from shared.scene import reg as R
from shared.scene import state as E

TRIGGER = 0.75
REARM = 0.50
HOLD_SEC = 0.25
RESET_SEC = 0.50
RELEASE_AT = float(field(SWIFT, r"private let asukaX1ReleaseAt = ([0-9.]+)"))
WAVE_START = HOLD_SEC + RELEASE_AT
WAVE_DURATION = 1.45
CAMERA_DURATION = 0.42
END_SEC = WAVE_START + WAVE_DURATION
# Reject sustained power as a second edge. The negative interval is the
# remaining time below the low threshold. Zero is ready for a fresh edge.
EPS = 0.00001


def power_edge(k, dt):
    """One slot for qualification, closed/open jaw, release and re-arming.

    The raw measured peak can change on every input. Never substitute the
    display gauge's lower bound or treat regeneration as positive power.
    """
    k.annotate("x1_power")
    before = k.let(2, E("face"))
    power, peak = R("POWER_W"), R("PEAK_PWR_W")
    k.save("face", 0)
    with k.when(E("stage"), "==", 5):
        # Lock a fired shot even across missing telemetry or a stop. Neither
        # can qualify as a fresh edge or count towards the low-power interval.
        with k.when(before, "<", 0):
            k.save("face", -RESET_SEC)
        with k.when(before, ">", WAVE_START):
            k.save("face", -RESET_SEC)
        with k.when(R("GEAR_ID"), "==", 5):
            with k.when(E("shift"), ">=", 1):
                # H sets READY and GEAR_ID to zero. HILL_HOLD_TAG doubles as
                # SHUTTER_CY and is 232 in normal driving, not a boolean.
                with k.when(R("READY") - E("reverse") - R("CHARGING"), ">", 0.5):
                    with k.when(peak, ">", 0):
                        with k.when(before, ">=", 0):
                            with k.when(power, ">=", TRIGGER * peak):
                                k.save("face", before + dt)
                                with k.when(E("face"), ">=", END_SEC - EPS):
                                    k.save("face", -RESET_SEC)
                        # A dip before launch cancels the wind-up. A dip after
                        # firing starts the lockout and extinguishes the wave.
                        with k.when(before, ">", WAVE_START):
                            with k.when(power, "<", TRIGGER * peak):
                                k.let(2, -RESET_SEC)
                        with k.when(before, "<", 0):
                            with k.when(power, "<=", REARM * peak):
                                k.save("face", before + dt)
                                with k.when(E("face"), ">=", -EPS):
                                    k.save("face", 0)


def face_phase():
    return clamp(E("face") - HOLD_SEC, 0, RELEASE_AT + WAVE_DURATION)


def mouth(t):
    """asukaX1MouthCenter in the original joint space, sampled at each pulse."""
    rect = RECTS["X1"]
    u = rect.h / 900
    recoil = smooth(t / 0.08) * (1 - ramp(t, 0.10, 0.40))
    voice = sin(t, math.tau * 17) * (1 - smooth(t / 0.38))
    lift = 1 - ramp(t, 0.29, 1.36) - 0.17 * recoil
    opening = 1 - ramp(t, 0.30, 1.06)
    angle = math.radians(0.65 * lift - 0.30 * recoil + 0.12 * voice)
    stretch = 1 - 0.044 * lift
    nx = rect.x + rect.w / 2 + u * (232.5 - 323 - 0.35 * lift)
    ny = rect.y + u * (248 - 3.7 * lift + 0.65 * recoil)

    def rotate(x, y, a):
        return x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)

    def head(x, y):
        dx, dy = rotate(u * (x - 232.5), u * stretch * (y - 248), angle)
        return nx + dx, ny + dy

    tx, ty = head(246, 335)
    jx, jy = head(269.5 + 1.1 * opening, 324.2 + 20 * opening + 0.55 * recoil + 1.25 * voice)
    unit = u * (1 - 0.035 * opening)
    dx, dy = rotate(
        unit * (246 - 269.5),
        unit * stretch * (1 - 0.07 * opening) * (335 - 324.2),
        angle - math.radians(1.25 * opening + 0.24 * voice),
    )
    return (tx + jx + dx) / 2, (ty + jy + dy) / 2


def projection(t, energy, bind=lambda _, x: x):
    """asukaX1Camera, shared between the runtime and the launch-point sampler."""
    mx, my = mouth(0)
    dx, dy = 427 - mx, 240 - my
    distance = max(1, math.hypot(dx, dy))
    kick = bind(1, smooth(t / 0.028) * (1 - ramp(t, 0.045, 0.215)))
    decay = bind(2, 1 - smooth(t / CAMERA_DURATION))
    x = bind(3, decay * 0.88 * sin(t, math.tau * 13) + kick * (0.43 * dx / distance))
    y = bind(4, decay * 0.61 * sin(t, math.tau * 17) + kick * (0.43 * dy / distance))
    strength = bind(5, clamp(energy) * 6.5 / clamp(sqrt(x * x + y * y), 1, 3))
    zoom = smooth(t / 0.025) * (1 - ramp(t, 0.035, 0.22)) * 0.018
    return x * strength, y * strength, zoom


def launch_point(delay):
    # Bake each origin once at full impulse. Later power changes or recoil
    # cannot drag an expanding ring across the display.
    x, y = mouth(delay)
    dx, dy, zoom = projection(delay, 1)
    return x + dx + (x - 427) * zoom, y + dy + (y - 240) * zoom


def setup_camera(k):
    k.annotate("x1_camera")
    for i in (6, 7, 8):
        k.let(i, 0)
    with k.when(E("stage"), "==", 5):
        with k.when(E("face"), ">=", WAVE_START):
            with k.when(E("face"), "<", WAVE_START + CAMERA_DURATION):
                with k.when(R("CARD_ANIM"), "<", 0.001):
                    t = k.let(0, E("face") - WAVE_START)
                    load = clamp(R("POWER_W") / R("PEAK_PWR_W"))
                    energy = 0.803 + 0.247 * (E("speedFrac") * 0.35 + load * 0.65)
                    for i, value in enumerate(projection(t, energy, k.let), 6):
                        k.let(i, value)


def panel(k, g, x, y):
    """Move all X1 layers together. Approximate the short push-in at each
    layer's anchor because TRANSFORM has no framebuffer scale. Preserve A8 pixels.
    """
    if g != 5:
        return nullcontext()
    return k.translated(
        floor(local(6) + local(8) * (x - 427) + 0.5),
        floor(local(7) + local(8) * (y - 240) + 0.5),
    )
