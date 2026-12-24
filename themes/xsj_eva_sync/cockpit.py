# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Instrument, indicators, boot sequence and six-slot dock."""

from design import GEAR_LABELS, GEARS, scene_values
from drive import footer, instruments
from hardware import E_RAIL, backdrop
from shifts import mask_old_deck, portal_clip, projection, restore_deck, shift
from stage import BOOST, PHASE, T, foreground, roar_overlay
from x1 import panel, setup_camera

from shared.scene import (
    Scene,
    ease,
    ramp,
    smooth,
    wave,
)
from shared.scene import ext as X
from shared.scene import reg as R
from shared.scene import state as E


def background(k):
    k.rect(0, 0, 854, 480, "BG")
    for i in range(15):
        k.rect(12 + i * 59, 43, 1, 372, "LINE", 0.16)
    for i in range(9):
        k.rect(12, 57 + i * 43, 830, 1, "LINE", 0.14)


def wake(k):
    """First two startup phases. The final reveal uses the actual dashboard."""
    t = R("BOOT_TIME")
    background(k)
    rise = ramp(t, 0, 0.53)
    p = ramp(t, 0.38, 1.7)
    k.glow(427, 237, 200, "ACCENT", 0.28 * rise)
    k.line(427 - rise * 379, 242, 427 + rise * 379, 242, "ACCENT", 3, 1 - p)
    k.arc(427, 242, 138, -90, -90 + 360 * rise, "ACCENT", 2, rise)
    k.arc(427, 242, 154, -90, -90 + 360 * p, "ACCENT_2", 6, p)
    k.xform(0, 18 * (1 - rise), rise)
    k.text(4, 427, 209, "EVA", "INK", 1)
    k.text(1, 427, 269, "NERV   /   SYNCHRONIZATION", "ACCENT", 1)
    k.fmt(2, 427, 313, "PCT_INT", p * 100, "ACCENT_2", 1)
    k.reset()
    k.rect(95, 102 + 268 * p, 664, 2, "ACCENT_2", p * (1 - p) * 4)
    with k.when(R("SPEED"), ">", 0.1):
        k.fmt(3, 30, 420, "KMH_INT", R("SPEED"))
    k.rect(0, 40, 854, 366, "DEEP", ramp(t, 1.64, 1.86))


def header(k):
    # Only the free end of the status inset is used. Host lamps use the inner strips.
    for i, label in GEAR_LABELS.items():
        with k.when(E("gearLabel"), "==", i):
            k.text(2, 24, 26, label, "HOT" if i == 11 else "AMBER" if i in (10, 0) else "INK")
    with k.when(E("gearLabel"), "<", 0):
        k.text(2, 24, 26, "--", "INK_DIM")
    with k.when(E("reverse"), ">", 0.5):
        k.text(1, 64, 26, "倒车", "HOT")
    with k.when(E("reverse"), "<", 0.5):
        with k.when(R("CHARGING"), ">", 0.5):
            with k.when(R("CHARGE_FULL"), ">", 0.5):
                k.text(1, 64, 26, "已充满", "MINT")
            with k.when(R("CHARGE_FULL"), "<", 0.5):
                k.text(1, 64, 26, "充电中", "MINT")
        with k.when(R("CHARGING"), "<", 0.5):
            with k.when(R("READY"), ">", 0.5):
                k.text(0, 64, 26, "READY", "ACCENT_2")
            with k.when(R("READY"), "<", 0.5):
                with k.when(R("HILL_HOLD_TAG"), "==", 1):
                    k.text(1, 64, 26, "坡驻", "AMBER")
                with k.when(R("HILL_HOLD_TAG"), "!=", 1):
                    k.text(1, 64, 26, "驻车", "INK_DIM")


def indicators(k, mini=False):
    k.annotate("direction")
    # The turn clock starts on the edge, rather than free-running with TIME_S.
    phase = E("flash")
    for side, name in [(-1, "left"), (1, "right")]:
        for flag, c in [(name, "ACCENT_2"), ("hazard", "AMBER")]:
            with k.when(E(flag), ">", 0.001):
                a = k.let(0, smooth(E(flag)) * (0.19 + 0.81 * (1 - ramp(phase, 0.295, 0.445))))
                for i in range(3):
                    u = 427 + side * (69 + i * 14)
                    q = k.let(1, a * (0.55 + 0.45 * ramp(phase, i * 0.055, i * 0.055 + 0.09)))
                    k.line(u, 10, u + side * 7, 18, c, 3.7, q)
                    k.line(u, 26, u + side * 7, 18, c, 3.7, q)
                left = 0 if side < 0 else 850
                k.rect(left, 43, 4, 368, c, a)
                if not mini:
                    k.glow(left + 2, 213, 92, c, 0.64 * a)
                    k.rect(6 if side < 0 else 841, 165, 7, 100, c, a)
                    k.rect(10 if side < 0 else 739, 37, 105, 2, c, a)
    with k.when(E("reverse"), ">", 0.5):
        k.rect(14, 39, 826, 3, "HOT", 0.75)
        k.rect(14, 416, 826, 3, "HOT", 0.75)


def power_on_charge(k):
    with k.when(E("plug"), ">", 0.001):
        k.view("power")
        k.xform(0, 9 * (1 - smooth(E("plug"))), smooth(E("plug")))
        k.rect(641, 198, 193, 77, "BG", 0.96)
        k.text(1, 649, 219, "充电", "MINT")
        with k.when(R("CHARGE_FULL"), ">", 0.5):
            k.text(2, 829, 219, "已充满", "MINT", 2)
        with k.when(R("CHARGE_FULL"), "<", 0.5):
            with k.when(R("CHARGE_REM_MIN"), ">=", 0):
                k.fmt(2, 829, 219, "TIME_MS", R("CHARGE_REM_MIN"), "MINT", 2)
            with k.when(R("CHARGE_REM_MIN"), "<", 0):
                k.text(1, 829, 219, "充电中", "MINT", 2)
        for i in (1, 2):
            val = R("BAT" + str(i) + "_PCT")
            x = 650 + (i - 1) * 97
            with k.when(val, ">=", 0):
                k.text(0, x, 252, "B" + str(i), "ICE")
                k.fmt(1, x + 22, 252, "PCT_INT", val)
        k.rect(649, 270, 179, 2, "LINE")
        k.rect(649 + 110 * ((R("CHARGE_TIME") * 0.64) % 1), 270, 69, 2, "MINT")
        k.view()


def dock(k, static=False):
    t = 1 if static else smooth(E("menu"))
    k.xform(0, 36 * (1 - t), t)
    k.rect(0, 418, 854, 62, "DEEP")
    k.rect(17, 419, 820, 1, "LINE")
    pos = R("DOCK_CURSOR") if static else E("pos")
    k.rect(18 + 137 * pos, 426, 131, 45, "ACCENT", 0.15)
    k.rect(18 + 137 * pos, 468, 131, 3, "ACCENT")
    for j, label in enumerate(("讯息", "导航", "功率", "音乐", "行程", "设置")):
        x = 30 + 137 * j
        k.text(0, x, 447, "0" + str(j), "ACCENT")
        k.text(2, x + 40, 447, label, "INK")
        if j < 5:
            k.rect(x + 121, 438, 1, 18, "LINE")
    k.reset()


def left_menu():
    k = Scene()
    with k.when(E("menu"), ">", 0.001):
        dock(k)
    return k


def high_energy(k):
    k.annotate("breakthrough")
    with k.when(BOOST, ">", 0.001):
        k.view("art")
        k.clip(265, 40, 385, 376)
        k.xform(0, 0, BOOST)
        beat = wave(T, 4)
        for i in range(2):
            q = (T * 1.5 + i * 0.5) % 1.0
            k.ring(456, 228, 98 + q * 128, "NITRO_FX", 3, 1 - q)
        for s in (-1, 1):
            x = 456 + s * 161
            k.glow(x, 250, 80, "RED", 0.32 + 0.5 * beat)
            for j in range(4):
                q = (PHASE * 3 + j * 0.25) % 1.0
                k.line(
                    x + 9 * s * j,
                    393 - q * 274,
                    x + (j * 9 + 3) * s,
                    375 - q * 274,
                    "NITRO_FX",
                    2 + j,
                    0.89,
                )
            k.polyline([(x - 34 * s, 71), (x, 71), (x + s * 12, 85), (x + s * 12, 136)], "NITRO_FX", 4)
            k.polyline(
                [(x - 34 * s, 389), (x, 389), (x + s * 12, 375), (x + s * 12, 324)], "NITRO_FX", 4
            )
        k.reset()
        k.unclip()
        k.view("power")
        k.xform(0, 14 * (1 - BOOST), BOOST)
        k.rect(652, 201, 181, 28, "NITRO_BG")
        k.text(1, 742, 215, "同步突破   /   OVER", "NITRO_FX", 1)
        k.rect(652, 227, 181, 2, "NITRO_FX", 0.5 + 0.5 * beat)
        k.view()
        k.rect(16, 40, 822, 2, "NITRO_FX", BOOST)
        k.rect(16, 415, 822, 2, "RED", BOOST)
    with k.when(E("launch"), "<", 1):
        q = ease(E("launch"))
        k.line(427 - 405 * q, 38, 427 + 405 * q, 38, "ACCENT_2", 3, 1 - E("launch"))
        for s in (-1, 1):
            k.line(
                427 + s * (68 + 102 * q), 397, 427 + s * (53 + 102 * q), 412, "MINT", 3, 1 - E("launch")
            )


def cockpit(art, compact):
    k = Scene()
    k.annotate("render")
    full = k.let(5, 1)
    boot, time = R("BOOT_ACTIVE"), R("BOOT_TIME")
    with k.when(boot, ">", 0.5):
        with k.when(time, "<", 1.86):
            wake(k)
            k.let(5, 0)
    # A settled card completely occludes the cockpit. Advance the engine only.
    with k.when(R("CARD_ANIM"), ">=", 0.999):
        k.let(5, 0)
    with k.when(X("NAVI_VIDEO_BG"), ">", 0.5):
        with k.when(R("CARD_ANIM"), ">", 0.001):
            with k.when(R("CUR_DOCK_BTN"), "==", 1):
                k.let(5, 0)
    with k.when(full, ">", 0.5):
        setup_camera(k)
        scene_values(k)
        for g in GEARS:
            with k.when(E("base"), "==", g):
                with panel(k, g, 427, 240):
                    backdrop(k, g)
        portal_clip(k, True)
        scene_values(k)
        for g in GEARS:
            with k.when(E("stage"), "==", g):
                with panel(k, g, 487, 224):
                    foreground(k, art, g, compact)
        portal_clip(k, False)
        mask_old_deck(k)
        scene_values(k)
        for g in GEARS:
            with k.when(E("base"), "==", g):
                k.annotate("instrument_" + str(g))
                instruments(k, g)
        restore_deck(k)
        with k.when(E("paint"), "==", 1):
            projection(k)
        k.annotate("common_hud")
        with k.when(R("CARD_ANIM"), "<", 0.001):
            scene_values(k)
            high_energy(k)
        power_on_charge(k)
        # The two shared layers receive zero offset outside X1.
        with panel(k, 5, 427, 447):
            footer(k)
        with panel(k, 5, 55, 26):
            header(k)
        with k.when(R("CARD_ANIM"), "<", 0.001):
            roar_overlay(k)
            shift(k)
        # Keep lamp shading below the E rail so it cannot break the stroke.
        top = k.let(0, 0)
        with k.when(E("base"), "==", 2):
            k.let(0, E_RAIL)
        k.rect(148, top, 165, 10 - top, "BG", 0.67)
        k.rect(558, top, 215, 10 - top, "BG", 0.67)
        with k.when(boot, ">", 0.5):
            with k.when(R("READY"), "<", 0.5):
                dock(k, static=True)
            with k.when(time, "<", 2.32):
                k.rect(0, 0, 854, 480, "DEEP", 1 - ramp(time, 1.86, 2.32))
    with k.when(boot, "<", 0.5):
        indicators(k)
    return k
