# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Host-facing programs for the single EVA theme. All readings come from MiOS."""

from cockpit import background, dock, header, instruments
from stage import stage

from shared.scene import Scene, clamp, ramp, wave
from shared.scene import ext as X
from shared.scene import reg as R
from shared.scene import state as E


def boot(art):
    k = Scene()
    t = R("BOOT_TIME")
    k.let(0, t)
    k.let(1, t * 0.22)
    for i in (2, 3, 4):
        k.let(i, 0)
    k.let(5, 1)
    with k.when(t, "<", 1.86):
        background(k)
        rise = ramp(t, 0, 0.53)
        p = ramp(t, 0.38, 1.7)
        k.glow(427, 237, 200, "ACCENT", 0.28 * rise)
        k.line(427 - rise * 379, 242, 427 + rise * 379, 242, "ACCENT", 3, 1 - p)
        k.arc(427, 242, 138, -90, -90 + 359.5 * rise, "ACCENT", 2, rise)
        k.arc(427, 242, 154, -90, -90 + 359.5 * p, "ACCENT_2", 6, p)
        k.xform(0, 18 * (1 - rise), rise)
        k.text(4, 427, 209, "EVA", "INK", 1)
        k.text(1, 427, 269, "NERV   /   SYNCHRONIZATION", "ACCENT", 1)
        k.fmt(2, 427, 313, "PCT_INT", p * 100, "ACCENT_2", 1)
        k.reset()
        k.rect(95, 102 + 268 * p, 664, 2, "ACCENT_2", p * (1 - p) * 4)
        with k.when(R("SPEED"), ">", 0.1):
            k.fmt(3, 30, 420, "KMH_INT", R("SPEED"))
    with k.when(t, ">=", 1.86):
        k.let(0, 0)
        k.let(1, 0)
        stage(k, art, 3, True, boot=True)
        instruments(k, 3, boot=True)
        header(k, boot=True)
        with k.when(R("READY"), "<", 0.5):
            dock(k, static=True)
        with k.when(t, "<", 2.32):
            k.rect(0, 0, 854, 480, "DEEP", 1 - ramp(t, 1.86, 2.32))
    with k.when(t, "<", 1.86):
        k.rect(0, 40, 854, 366, "DEEP", ramp(t, 1.64, 1.86))
    return k


def charge():
    k = Scene()
    background(k)
    pace = k.let(0, (R("CHARGE_TIME") * 0.39) % 1)
    pct = k.let(1, clamp(R("BAT_PCT") * 0.01))
    k.text(2, 39, 53, "NERV    /    EXTERNAL POWER", "MINT")
    k.fmt(2, 815, 53, "TIME_HM", R("HOUR"), "INK", 2)
    k.rect(38, 80, 778, 1, "LINE")
    k.glow(240, 257, 192, "MINT", 0.15)
    k.arc(240, 250, 148, 132, 408, "LINE", 9)
    k.arc(240, 250, 148, 132, 132 + 276 * pct, "MINT", 9)
    k.arc(240, 250, 135, 132, 408, "MINT", 1, 0.45)
    with k.when(R("CHARGE_FULL"), "<", 0.5):
        k.arc(240, 250, 161, 132 + 254 * pace, 154 + 254 * pace, "ICE", 2, 4 * pace * (1 - pace))
        k.text(2, 240, 318, "充电中", "MINT", 1)
    with k.when(R("CHARGE_FULL"), ">", 0.5):
        k.text(2, 240, 318, "已充满", "MINT", 1)
    k.text(1, 240, 173, "ENERGY", "INK_DIM", 1)
    k.fmt(5, 240, 240, "PCT_INT", R("BAT_PCT"), "INK", 1)
    k.text(1, 466, 127, "预计剩余   /   HH:MM", "INK_DIM")
    with k.when(R("CHARGE_FULL"), ">", 0.5):
        k.text(4, 466, 177, "00:00", "MINT")
    with k.when(R("CHARGE_FULL"), "<", 0.5):
        with k.when(R("CHARGE_REM_MIN"), ">=", 0):
            k.fmt(4, 466, 177, "TIME_MS", R("CHARGE_REM_MIN"))
        with k.when(R("CHARGE_REM_MIN"), "<", 0):
            k.text(4, 466, 177, "--:--", "INK_DIM")
    for i, r in enumerate(("BAT1_PCT", "BAT2_PCT")):
        y = 246 + 80 * i
        with k.when(R(r), ">=", 0):
            k.text(1, 466, y, "BAT 0" + str(i + 1), "ICE")
            k.fmt(2, 798, y, "PCT_INT", R(r), "INK", 2)
            k.seg(466, y + 22, 332, 10, 24, R(r) * 0.01, "MINT" if i == 0 else "ICE")
    k.rect(38, 400, 778, 1, "LINE")
    k.text(1, 39, 436, "EVA    //    STANDBY", "MINT")
    k.fmt(2, 815, 436, "KM", R("RANGE_KM"), "INK", 2)
    return k


def popup():
    k = Scene()
    a = k.let(0, clamp(X("POPUP_MIX")))
    k.xform(0, -9 * (1 - a), a)
    k.rect(285, 49, 448, 115, "DEEP", 0.98)
    k.rect(285, 49, 448, 1, "LINE")
    with k.when(X("POPUP_SRC"), "==", 6):
        k.rect(285, 49, 5, 115, "MINT")
        k.text(1, 716, 73, "CALL", "MINT", 2)
    with k.when(X("POPUP_SRC"), "!=", 6):
        for idx, c, tag in [(0, "ICE", "INFO"), (1, "AMBER", "WARN"), (2, "HOT", "ALERT")]:
            with k.when(X("POPUP_LEVEL"), "==", idx):
                k.rect(285, 49, 5, 115, c)
                k.text(1, 716, 73, tag, c, 2)
    k.dyn("POPUP_TITLE", 304, 73, 22, "INK", 331)
    for i in range(2):
        k.dyn("POPUP_LINE" + str(i + 1), 304, 109 + 28 * i, 20, "INK", 412)
    k.reset()
    return k


def frame(k, idx, title, tag, c):
    a = k.let(5, clamp(R("CARD_ANIM")))
    k.xform(0, 0, a)
    k.rect(0, 38, 854, 442, "BG")
    k.grad(8, 42, 210, 425, "SURFACE", "BG")
    k.rect(212, 62, 1, 380, "LINE")
    k.text(0, 26, 79, "EVA   /   SYNC", c)
    k.fmt(4, 108, 160, "INT", R("SPEED"), "INK", 1)
    k.text(1, 108, 214, "km/h", "INK_DIM", 1)
    k.rect(26, 244, 158, 1, "LINE")
    for i, s in enumerate(("P", "A", "E", "D", "S", "X1", "X2", "C", "ES", "F", "H", "R")):
        with k.when(E("gearLabel"), "==", i):
            k.text(2, 105, 293, s, "HOT" if i == 11 else c, 1)
    k.fmt(3, 105, 367, "PCT_INT", R("BAT_PCT"), "INK", 1)
    k.seg(39, 403, 133, 8, 14, R("BAT_PCT") * 0.01, c)
    k.xform(0, (1 - a) * 32, a)
    k.text(2, 242, 80, "0" + str(idx), c)
    k.text(2, 296, 80, title)
    k.text(1, 813, 80, tag, c, 2)
    k.rect(241, 108, 573, 1, "LINE")
    k.rect(241, 108, 28, 3, c)


def finish(k):
    # The host already drew and dimmed the cockpit. Retain full-contrast turn
    # indicators above the modal without evaluating the full cockpit twice.
    k.reset()
    a = k.let(0, 0.20 + 0.80 * (1 - ramp(E("flash"), 0.295, 0.445)))
    for side, name in [(-1, "left"), (1, "right")]:
        points = [(-13, -8), (0, 0), (-13, 8)]
        for flag, ink in ((name, "ACCENT_2"), ("hazard", "AMBER")):
            with k.when(E(flag), ">", 0.001):
                k.poly(points, 427 + side * 95, 18, ink, side, 1, mode=2, w=4, a=a)
    return k


def msg():
    k = Scene()
    frame(k, 0, "讯息", "INBOX", "AMBER")
    n = k.let(0, X("MSG_COUNT"))
    i = k.let(1, X("MSG_SEL"))
    with k.when(n, "==", 0):
        k.text(2, 528, 270, "暂无讯息", "INK_DIM", 1)
    with k.when(n, ">", 0):
        for j in range(5):
            y = 140 + 37 * j
            with k.when(n, ">", j):
                with k.when(i, "==", j):
                    k.rect(242, y - 17, 570, 34, "SURFACE")
                    k.rect(242, y - 17, 4, 34, "AMBER")
                level = k.let(2, X("MSG_LEVEL_BASE", j))
                for severity, ink in enumerate(("ICE", "AMBER", "HOT")):
                    with k.when(level, "==", severity):
                        k.dot(266, y, 4.8, ink)
                k.dyn("MSG_TITLE", 286, y, 18, "INK", 509, idx=j)
        k.rect(243, 321, 568, 1, "LINE")
        k.dyn("MSG_TITLE", 244, 354, 21, "INK", 440, idx=i)
        k.dyn("MSG_BODY", 244, 403, 19, "INK", 562, idx=i)
        k.fmt(2, 746, 354, "INT", i + 1, "AMBER", 2)
        k.text(2, 762, 354, "/", "INK_DIM")
        k.fmt(2, 810, 354, "INT", n, "INK", 2)
    return finish(k)


def navi():
    k = Scene()
    with k.when(X("NAVI_VIDEO_BG"), "<", 0.5):
        frame(k, 1, "导航", "GUIDANCE", "MINT")
        with k.when(X("NAVI_ACTIVE"), "<", 0.5):
            k.text(2, 528, 270, "等待导航", "INK_DIM", 1)
        with k.when(X("NAVI_ACTIVE"), ">", 0.5):
            k.navi(331, 224, 112, "MINT")
            k.dyn("NAVI_STEP_DIST", 428, 182, 36, "INK", 376)
            k.dyn("NAVI_ACTION", 428, 231, 24, "MINT", 376)
            k.dyn("NAVI_ROAD", 428, 279, 22, "INK", 376)
            k.rect(243, 341, 568, 1, "LINE")
            k.dyn("NAVI_REM_DIST", 244, 390, 24, "INK", 268)
            k.dyn("NAVI_REM_TIME", 810, 390, 24, "INK", 272, 2)
        finish(k)
    with k.when(X("NAVI_VIDEO_BG"), ">", 0.5):
        k.rect(0, 422, 854, 58, "DEEP", 0.76)
        k.fmt(3, 22, 450, "KMH_INT", R("SPEED"))
        k.dyn("NAVI_STEP_DIST", 207, 450, 22, "MINT", 168)
        k.dyn("NAVI_ACTION", 392, 450, 22, "INK", 426)
        header(k)
        finish(k)
    return k


def pwr():
    k = Scene()
    frame(k, 2, "功率", "POWER MONITOR", "ACCENT")
    k.fmt(3, 373, 159, "INT", R("POWER_W"), "INK", 2)
    k.text(2, 389, 159, "W", "ACCENT")
    k.text(1, 552, 159, "PEAK", "INK_DIM")
    k.fmt(3, 776, 159, "INT", R("PEAK_PWR_W"), "INK", 2)
    k.text(2, 792, 159, "W", "ACCENT")
    for x, key, label in ((243, "BAT_VOLT_V", "主电"), (531, "AUX_VOLT_V", "辅电")):
        k.text(1, x, 418, label, "INK_DIM")
        valid = k.let(1, 0)
        with k.when(X(key), ">", 0):
            k.let(1, 1)
        with k.when(valid, ">", 0.5):
            k.fmt(2, x + 158, 418, "1DEC", X(key), "INK", 2)
        with k.when(valid, "<", 0.5):
            k.text(2, x + 158, 418, "--", "INK_DIM", 2)
        k.text(1, x + 170, 418, "V", "ACCENT")
    k.reset()
    with k.when(R("CARD_ANIM"), ">", 0.65):
        k.curve(243, 209, 567, 155, "ACCENT", "RUST", "LINE")
    return finish(k)


def music():
    k = Scene()
    frame(k, 3, "音乐", "AUDIO", "PURPLE")
    with k.when(R("MUSIC_CONN"), "<", 0.5):
        k.text(2, 528, 270, "蓝牙未连接", "INK_DIM", 1)
    with k.when(R("MUSIC_CONN"), ">", 0.5):
        k.dyn("MUSIC_TITLE", 244, 168, 27, "INK", 493)
        k.dyn("MUSIC_ARTIST", 244, 212, 19, "PURPLE", 493)
        with k.when(R("MUSIC_PLAY"), ">", 0.5):
            for j in range(6):
                h = 8 + 29 * wave(E("secs"), 1.4 + j * 0.1, j * 1.3)
                k.rect(756 + j * 9, 203 - h, 5, h, "PURPLE")
        with k.when(R("MUSIC_PLAY"), "<", 0.5):
            for j in range(2):
                k.rect(765 + j * 16, 168, 7, 30, "PURPLE")
        with k.when(X("MUSIC_HAS_LYRIC"), ">", 0.5):
            k.dyn("MUSIC_LYRIC_PREV", 525, 272, 18, "INK_DIM", 556, 1)
            k.dyn("MUSIC_LYRIC_CUR", 525, 313, 22, "INK", 556, 1)
        k.rect(243, 377, 567, 5, "LINE")
        k.rect(243, 377, 567 * clamp(R("MUSIC_RATIO")), 5, "PURPLE")
        k.fmt(1, 243, 410, "TIME_MS", R("MUSIC_PROG"))
        k.fmt(1, 810, 410, "TIME_MS", R("MUSIC_DUR"), "INK_DIM", 2)
    return finish(k)


def trip():
    k = Scene()
    frame(k, 4, "行程", "TRIP DATA", "ICE")
    for i, (label, kind, r) in enumerate(
        [
            ("本次里程", "1DEC_KM", "TRIP_KM"),
            ("本次时长", "TIME_MS", "TRIP_SEC"),
            ("平均速度", "KMH_INT", "AVG_KMH"),
            ("最高速度", "KMH_INT", "MAX_KMH"),
            ("总里程", "1DEC_KM", "ODO_KM"),
            ("续航", "KM", "RANGE_KM"),
        ]
    ):
        x, y = 246 + 290 * (i % 2), 146 + 108 * (i // 2)
        k.text(1, x, y, label, "ICE")
        k.fmt(3, x, y + 43, kind, R(r))
        k.rect(x, y + 73, 261, 1, "LINE")
    return finish(k)


def settings():
    k = Scene()
    frame(k, 5, "设置", "CONFIGURATION", "ACCENT")
    cat = k.let(0, X("SET_CAT"))
    for j in range(4):
        x = 243 + 143 * j
        with k.when(cat, "==", j):
            k.rect(x, 125, 137, 38, "ACCENT", 0.21)
            with k.when(X("SET_FOCUS"), "<", 0.5):
                k.rect(x, 162, 137, 3, "ACCENT")
        k.dyn("SET_CAT_TITLE", x + 68, 143, 18, "INK", 129, 1, idx=j)
    with k.when(cat, "!=", 2):
        count = k.let(1, X("SET_CAT_COUNT"))
        start = k.let(2, clamp(X("SET_ROW_IN_CAT") - 2, 0, 19))
        with k.when(start, ">", count - 5):
            k.let(2, clamp(count - 5, 0, 19))
        for j in range(5):
            y = 195 + j * 45
            row = k.let(3, start + j + X("SET_CAT_FIRST"))
            with k.when(start + j, "<", count):
                with k.when(row, "==", X("SET_ROW")):
                    k.rect(243, y - 20, 564, 41, "SURFACE")
                    with k.when(X("SET_FOCUS"), ">", 0.5):
                        k.rect(243, y - 20, 4, 41, "ACCENT")
                    with k.when(X("SET_EDIT"), ">", 0.5):
                        k.rect(550, y - 20, 257, 41, "MINT", 0.22)
                        k.rect(550, y + 18, 257, 3, "MINT")
                k.dyn("SET_ROW_TITLE", 257, y, 19, "INK", 273, idx=row)
                k.dyn("SET_ROW_VAL", 795, y, 18, "ACCENT", 244, 2, idx=row)
        k.dyn("SET_ROW_DESC", 246, 430, 16, "INK_DIM", 560, idx=X("SET_ROW"))
    with k.when(cat, "==", 2):
        for j, (label, src) in enumerate(
            [("SN", "SYS_SN"), ("FW", "SYS_FW_VER"), ("LINK", "CAST_STATUS"), ("SYS", "SYS_SUMMARY")]
        ):
            y = 206 + j * 66
            k.text(1, 248, y, label, "ACCENT")
            k.dyn(src, 325, y, 18, "INK", 477)
    return finish(k)
