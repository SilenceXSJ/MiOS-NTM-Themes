# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Palette, font and state definitions for the single bundled dashboard."""

from demo import timeline
from original import CODES, ECO_ALPHAS, EVA_GREEN, PALETTES, SWIFT, field
from x1 import power_edge

from shared.scene import Scene, clamp, ease, mix, smooth
from shared.scene import ext as X
from shared.scene import reg as R
from shared.scene import state as E

SLUG = "xsj_eva_sync"
TITLE = "EVA 五档座舱 · P8"
VERSION = "0.1.0-preview.8"
TIMINGS = {
    "UNLOCK": 0.86,
    "SHIFT": float(field(SWIFT, r"let duration = ([0-9.]+) // Match")),
    "PARK": 0.24,
    "CHG_IN": 0.24,
    "CHG_OUT": 0.21,
    "REGEN_IN": 0.13,
    "REGEN_OUT": 0.18,
    "NITRO_IN": 0.15,
    "NITRO_OUT": 0.50,
    "CURSOR": 0.30,
    "MENU": 0.32,
    "BLINK": 0.84,
    "BOOT": 2.8,
}
LAYOUT = {"normal": [0, 0, 0], "drive": [0, 548, 307], "art": [0, -63, -302], "power": [0, -619, 0]}
# MiOS IDs stay fixed. Normalize input 1 to 2 in the VM before any event.
GEARS = dict(enumerate(CODES, 2))
GEAR_LABELS = {0: "P", **GEARS, 7: "C", 8: "ES", 9: "F", 10: "H", 11: "R"}
COLOR_NAMES = {
    "primary": ("MINT", "ACCENT", "BLUE", "PURPLE", "RED"),
    "secondary": ("PALE", "ACCENT_2", "AMBER", "LIME", "REGEN"),
    "danger": tuple(f"risk{i}" for i in GEARS),
    "coreWhite": tuple(f"white{i}" for i in GEARS),
    "bgGlow": tuple(f"back{i}" for i in GEARS),
}


def colors(g):
    return tuple(COLOR_NAMES[key][g - 2] for key in COLOR_NAMES)


BASIC = {
    "SKIN": "FCD7C5",
    "BG": "040507",
    "SURFACE": "141723",
    "LINE": "344152",
    "INK": "F7FAFF",
    "INK_DIM": "A1B1C2",
    "HOT": "FF2C3A",
    "NITRO_BG": "480816",
    "NITRO_FX": "FFD15B",
    "MUTED": "5E7288",
    "DEEP": "040508",
    "RUST": "3E1606",
    "DARK": "201215",
    "EYE": "372731",
    "STONE": "403749",
    "SHADE": "191425",
    "ROCK": "786A83",
    "VIOLET": "7449A9",
    "MAGENTA": "FF508E",
    "EMBER": "FF9A24",
    "PEACH": "FFCB7E",
    "BLACK": "000000",
    "ICE": "90D6FA",  # Shared by charging, messages and the X1 impact.
    "COMBAT": "050C1A",
    "FLASH": "E6FFF5",
    "GLASS": "04050700",
    "HORIZON": "40374900",
}
for i, code in GEARS.items():
    for key, names in COLOR_NAMES.items():
        BASIC[names[i - 2]] = PALETTES[code][key]
ALTERNATE = dict(
    BASIC,
    BG="030916",
    SURFACE="101D33",
    INK="E5F6FF",
    LINE="2F4A68",
    ACCENT="65E3FF",
    ACCENT_2="C1BAFF",
    HOT="FF636E",
    REGEN="54FFBC",
    NITRO_BG="241451",
    NITRO_FX="95EFFB",
    ICE="74CCFF",
    BLUE="7C9CFF",
    RED="FF7397",
    MINT="51E4D2",
    LIME="8CF7DC",
    back3="146392",
    back5="252D76",
    back6="8E184B",
)
# evaReservoir uses two opacity stops of the same ink, then evaGreen.
# REGEN is already evaGreen in the original palette.
assert BASIC["REGEN"] == EVA_GREEN


def blend(rgb, left, right, amount):
    channels = zip(bytes.fromhex(rgb[left]), bytes.fromhex(rgb[right]), strict=True)
    return bytes(round(a + (b - a) * amount) for a, b in channels).hex().upper()


for scheme in (BASIC, ALTERNATE):
    for pulse in range(1, 11):
        f = 0.058 * pulse
        scheme[f"FLASH_{pulse}"] = blend(scheme, "BG", "FLASH", f / (0.68 + 0.32 * f))
    scheme["LCL_MID"] = scheme["PALE"] + "2E"
    scheme["LCL_END"] = scheme["MINT"] + "00"
    scheme["DUCT"] = blend(scheme, "BG", "MINT", 0.29)
    scheme["FLANGE"] = blend(scheme, "BG", "MINT", 0.20)
    for name, opacity in zip(("ECO_START", "ECO_MID"), ECO_ALPHAS, strict=True):
        scheme[name] = scheme["MINT"] + f"{round(opacity * 255):02X}"

VARIANTS = ["V1 原版座舱", "V2 反向座舱", "V3 中央仪表"]
FONTS = [
    ("EvaTech", 13, 0.93, 700),
    ("EvaTech", 16, 0.97, 700),
    ("EvaTech", 21, 0.99, 700),
    ("EvaTech", 26, 0.95, 700),
    ("EvaNumber", 37, 0.92, 900),
    ("EvaNumber", 74, 0.875, 900),
    ("EvaNumber", 123, 1.075, 900),
    ("EvaNumber", 99, 0.974, 900),
]


def tokens(ink):
    def colors(rgb):
        return {**{k: "#" + v for k, v in rgb.items()}, **ink}

    assert len(ink) + len(BASIC) <= 128
    return {
        **timeline(),
        "slug": SLUG,
        "title": TITLE,
        "variants": VARIANTS,
        "timings": TIMINGS,
        "palettes": {
            "C1": dict(name="同步原色", **colors(BASIC)),
            "C2": dict(name="夜航", **colors(ALTERNATE)),
        },
        "fonts": {
            f"F{i}": {
                "family": family,
                "px": px,
                "weight": weight,
                "condense": width,
                "lineH": px + 2,
                "ascent": (px + 2) // 2 + round(px * (0.36 if family == "EvaTech" else 0.37)),
            }
            for i, (family, px, width, weight) in enumerate(FONTS)
        },
        "customTopbar": False,
        "customVolume": False,
    }


SLOT_NAMES = "init last target stage base direction run secs demand regen returnMix burst menu cursor start pos move turn flash left right hazard plug reverse ready launch face gearLabel shift speedFrac source paint".split()
SLOTS = {name: i for i, name in enumerate(SLOT_NAMES)}


def boot_state():
    """Prefer a live gear, then a retained NTM selection, finally E on cold P/H.

    The Kit's boot callback has no engine object or previous state. Its
    temporary slots always start at zero. Never retain state in JS globals.
    """
    k = Scene()
    gear = k.let(0, clamp(E("target"), 2, 6))
    with k.when(R("GEAR_ID"), ">=", 1):
        with k.when(R("GEAR_ID"), "<=", 6):
            k.let(0, clamp(R("GEAR_ID"), 2, 6))
    # Advance the visible part of boot up to t=0, the first cockpit pose.
    # Both the stateless Kit boot callback and the package use this clock.
    secs = R("BOOT_TIME") - TIMINGS["BOOT"]
    demand = clamp(R("POWER_W") / clamp(R("PEAK_PWR_W"), 1800, 150000))
    speed = clamp(R("SPEED") / 80)
    values = dict(
        secs=secs,
        run=(secs * (0.17 + speed * 0.75 + demand * 0.35)) % 1,
        last=gear,
        source=gear,
        target=gear,
        stage=gear,
        base=gear,
        gearLabel=gear,
        shift=1,
        direction=1,
        launch=1,
        ready=R("READY"),
        plug=R("CHARGING"),
        demand=demand,
        speedFrac=speed,
        menu=1 - R("READY"),
        pos=R("DOCK_CURSOR"),
        cursor=R("DOCK_CURSOR"),
        start=R("DOCK_CURSOR"),
        move=1,
    )
    # Kept local in the Kit. On NTM leave init at zero for the first engine step.
    for name in SLOT_NAMES:
        k.op("seed", name, values.get(name, 0))
    with k.when(R("READY"), "<", 0.5):
        k.op("seed", "gearLabel", 0)
        with k.when(R("HILL_HOLD_TAG"), "==", 1):
            k.op("seed", "gearLabel", 10)
    return k


def engine():
    k = Scene()
    dt = clamp(R("DT"), 0, 0.1)
    t = TIMINGS
    first = E("init")
    k.annotate("telemetry")
    k.save("reverse", X("IND_REVERSE"))
    # A and E have exactly one stage, label and timeline, including on first
    # load. Switching between these two inputs must not reset an ongoing shift.
    k.save("gearLabel", -1)
    with k.when(R("GEAR_ID"), ">=", 1):
        with k.when(R("GEAR_ID"), "<=", 6):
            k.save("gearLabel", clamp(R("GEAR_ID"), 2, 6))
    # P/H reports GEAR_ID=0. Keep the selected driving scene independently
    # of the status label, including across the end of the startup program.
    with k.when(E("target"), "<", 2):
        k.save("target", 2)
    with k.when(E("gearLabel"), ">", 0):
        with k.when(R("READY") + (1 - first), ">", 0.5):
            k.save("target", E("gearLabel"))
    with k.when(first, "==", 0):
        with k.when(E("secs"), "<", 0):
            k.save("secs", 0)
            k.save("run", 0)
        for name, val in dict(
            last=E("target"),
            source=E("target"),
            stage=E("target"),
            direction=1,
            shift=1,
            cursor=R("DOCK_CURSOR"),
            pos=R("DOCK_CURSOR"),
            start=R("DOCK_CURSOR"),
            move=1,
            menu=1 - R("READY"),
            plug=R("CHARGING"),
            ready=R("READY"),
            launch=1,
        ).items():
            k.save(name, val)
    k.annotate("edge")
    # A new event starts at elapsed=0 with the previous requested gear as its source.
    with k.when(E("last"), "!=", E("target")):
        k.save("direction", 1)
        with k.when(E("target"), "<", E("last")):
            k.save("direction", -1)
        k.save("source", E("last"))
        k.save("last", E("target"))
        k.save("stage", E("source"))
        k.save("shift", 0)
    with k.when(E("ready"), "!=", R("READY")):
        k.save("ready", R("READY"))
        k.save("launch", 0)
        k.save("shift", 1)
    k.save("launch", clamp(E("launch") + dt / t["UNLOCK"]))
    k.save("shift", clamp(E("shift") + dt / t["SHIFT"]))
    p = k.let(0, E("shift"))
    k.save("paint", 0)
    with k.when(p, "<", 1):
        for g, at in enumerate((0.412, 0.428, 0.215, 0.055, 0.20), 2):
            with k.when(E("target"), "==", g):
                with k.when(p, ">" if g == 6 else ">=", at):
                    with k.when(E("stage"), "!=", g):
                        k.save("stage", g)
                        k.save("face", 0)
                if g in (2, 3, 4, 5):
                    lo, hi = {2: (0.23, 0.6), 3: (0.035, 0.75), 4: (0.001, 0.46), 5: (0.001, 0.21)}[g]
                    with k.when(p, ">", lo):
                        with k.when(p, "<", hi):
                            k.save("paint", 1)
    with k.when(p, ">=", 1):
        k.save("stage", E("target"))
    k.save("base", E("stage"))
    with k.when(E("paint"), "==", 1):
        k.save("base", E("source"))
    k.annotate("gear_label")
    # Preserve OEM overrides without changing the normalized scene.
    with k.when(R("GEAR_ID"), "==", 3):
        with k.when(X(199), "==", 1):
            k.save("gearLabel", 7)  # C
        with k.when(X(199), "==", 6):
            k.save("gearLabel", 8)  # ES
    with k.when(R("GEAR_ID"), "==", 4):
        for raw in (2, 9):
            with k.when(X(199), "==", raw):
                k.save("gearLabel", 9)  # F
    with k.when(R("READY"), "<", 0.5):
        k.save("gearLabel", 0)
        with k.when(R("HILL_HOLD_TAG"), "==", 1):
            k.save("gearLabel", 10)
        with k.when(R("CHARGING"), ">", 0.5):
            k.save("gearLabel", 0)
    with k.when(E("reverse"), ">", 0.5):
        k.save("gearLabel", 11)
    k.annotate("intensity")
    # Only phases integrate dt. The phase itself never multiplies instantaneous speed.
    peak = clamp(R("PEAK_PWR_W"), 1800, 150000)
    k.save("demand", clamp(R("POWER_W") / peak))
    k.save("speedFrac", clamp(R("SPEED") / 80))
    k.save("run", (E("run") + dt * (0.17 + E("speedFrac") * 0.75 + E("demand") * 0.35)) % 1.0)
    k.save("secs", (E("secs") + dt) % 86400.0)
    power_edge(k, dt)
    with k.when(R("POWER_W"), "<", -60):
        k.save("regen", 1)
    with k.when(R("POWER_W"), ">", -30):
        k.save("regen", 0)
    boost = k.let(0, clamp(R("NITRO_ACT")) * R("READY") * (1 - E("reverse")) * (1 - R("CHARGING")))
    menu = k.let(1, 1 - R("READY"))
    with k.when(R("MENU_POP_T"), ">", 0.001):
        k.let(1, 1)

    def follow(key, on, attack, release):
        k.save(key, clamp(E(key) + dt * (on * (1 / attack + 1 / release) - 1 / release)))

    follow("returnMix", E("regen"), t["REGEN_IN"], t["REGEN_OUT"])
    follow("burst", boost, t["NITRO_IN"], t["NITRO_OUT"])
    follow("plug", R("CHARGING"), t["CHG_IN"], t["CHG_OUT"])
    follow("menu", menu, t["MENU"], t["MENU"])
    with k.when(E("cursor"), "!=", R("DOCK_CURSOR")):
        k.save("cursor", R("DOCK_CURSOR"))
        k.save("start", E("pos"))
        k.save("move", 0)
    k.save("move", clamp(E("move") + dt / t["CURSOR"]))
    k.save("pos", mix(E("start"), E("cursor"), ease(E("move"))))
    k.annotate("indicators")
    kind = k.let(2, R("TURN_L") + R("TURN_R") * 2 + R("HAZARD") * 4)
    k.save("flash", (E("flash") + dt) % t["BLINK"])
    with k.when(E("turn"), "!=", kind):
        k.save("turn", kind)
        k.save("flash", 0)
        for name, signal in (("left", "TURN_L"), ("right", "TURN_R"), ("hazard", "HAZARD")):
            with k.when(R(signal), ">", 0.5):
                if name == "hazard":
                    k.save(name, 1)
                else:
                    with k.when(R("HAZARD"), "<", 0.5):
                        k.save(name, 1)
    follow("left", R("TURN_L") * (1 - R("HAZARD")), 0.12, 0.26)
    follow("right", R("TURN_R") * (1 - R("HAZARD")), 0.12, 0.26)
    follow("hazard", R("HAZARD"), 0.12, 0.26)
    k.save("init", 1)
    return k


def scene_values(k):
    # r0..r5 only last until the next program. Slots survive resets of these locals.
    k.let(0, E("secs"))
    k.let(1, E("run"))
    k.let(2, smooth(E("burst")))
    k.let(3, smooth(E("returnMix")))
    # The remaining two locals are scratch space for the stage and meters.
