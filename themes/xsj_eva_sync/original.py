# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Adapt EVATheme.swift and render_assets.py from the original six-gear release.

Read the source's palette, engraved title paths, plate sizing, poses and SVG
group names directly. Never rasterize from the gallery or a previous bitmap.
"""

import math
import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from io import BytesIO
from pathlib import Path

import resvg_py
from PIL import Image

ASSETS = Path(__file__).resolve().parent / "assets"
SWIFT = (ASSETS / "EVATheme.swift").read_text(encoding="utf-8")
SVG = "{http://www.w3.org/2000/svg}"
ET.register_namespace("", SVG[1:-1])
CODES = ("E", "D", "S", "X1", "X2")


def section(begin, end):
    i = SWIFT.index(begin)
    return SWIFT[i : SWIFT.index(end, i + len(begin))]


def field(text, pattern):
    found = re.search(pattern, text)
    if not found:
        raise ValueError(f"EVA source changed at {pattern}")
    return found[1]


def palette(code):
    text = section(f"private let eva{code} = AsukaStagePalette(", "\n)")
    result = {}
    result["bgKanji"] = re.findall(r'"([^"]+)"', field(text, r"bgKanji: \[([^\]]+)\]"))
    for key in ("kanjiTitle", "engTag", "powerBadge", "footerStatus", "bgNum"):
        result[key] = field(text, key + ': "([^"]+)"')
    for key in ("primary", "secondary", "danger", "bgGlow", "coreWhite"):
        rgb = field(text, key + r": rgba\(([^)]+)\)")
        result[key] = bytes(int(float(q)) for q in rgb.split(",")).hex().upper()
    for key in ("syncBase", "portraitH", "portraitOffset"):
        result[key] = float(field(text, key + r": ([-\d.]+)"))
    return result


PALETTES = {code: palette(code) for code in CODES}


@dataclass(frozen=True)
class Rect:
    x: float
    y: float
    w: float
    h: float


# evaLayout / mWx / mHy, unoccluded native 5-inch cockpit.
W, H = 854, 480
TOP = 44
WX = W / 848
LAYOUT = section("private func evaLayout(", "private func evaGroundPressure(")


def geometry(pattern):
    return float(field(LAYOUT, pattern))


FOOT = H - geometry(r"footerY = work.maxY - mHy\(m, ([\d.]+)")
PAD = WX * geometry(r"let pad = mWx\(m, ([\d.]+)")
DECK = Rect(PAD, TOP, W * geometry(r"deckW = work.width \* ([\d.]+)"), FOOT - TOP)
PW = W * geometry(r"pocketW = work.width \* ([\d.]+)")
POCKET = Rect(
    W - PAD - PW,
    TOP + DECK.h * geometry(r"pocketTop = work.minY \+ panelH \* ([\d.]+)"),
    PW,
    geometry(r"let pocket = DashRect\(.*?height: dMin\(mHy\(m, ([\d.]+)"),
)
PREFERRED = W / 2 + WX * geometry(r"preferredX = work.midX .+?mWx\(m, ([\d.]+)")
MARGIN = geometry(r"let margin = mPx\(m, ([\d.]+)")
CENTRE = round(DECK.x + DECK.w * 158 / 270)
SPEED_Y = round(TOP + DECK.h * 0.438 - 16)


def battery_track(box):
    """Evaluate the non-D track rectangle in evaPocket for the current panel."""
    src = section("private func evaPocket(", "private func evaWheel(")
    rect = field(src, r"let track = DashRect\(([^)]+)\)")
    return Rect(
        box.x + box.w * float(field(rect, r"x: box.x \+ box.width \* ([\d.]+)")),
        box.y + box.h * float(field(rect, r"y: box.y \+ h \* ([\d.]+)")),
        box.w * float(field(rect, r"width: box.width \* ([\d.]+)")),
        box.h * float(field(rect, r"height: h \* ([\d.]+)")),
    )


ECO_TRACK = battery_track(POCKET)
ECO_STYLE = section("private func evaBatteryTrack(", "private func evaScope(")
ECO_TICKS = int(field(ECO_STYLE, r"eco \? (\d+) : \d+, eco \? 0\.0"))
ECO_DEPTH = float(field(ECO_STYLE, r"1\.0, eco \? ([\d.]+) :"))
RESERVOIR = section("private func evaReservoir(", "private func evaDiamond(")
ECO_LINE = max(1.4, min(WX, H / 480) * float(field(RESERVOIR, r"let line = mLine\(m, ([\d.]+)")))
ECO_INSET = ECO_LINE * float(field(RESERVOIR, r"fluid = box.insetBy\(dx: line \* ([\d.]+)"))
ECO_STOP = float(field(RESERVOIR, r"locations: \[0\.0, ([\d.]+), 1\.0\]"))
ECO_GLASS = float(field(RESERVOIR, r"fillPath\(path: tube, color: withAlpha\(ink, ([\d.]+)"))
ECO_RIM = float(field(RESERVOIR, r"strokePath\(path: tube, color: withAlpha\(ink, ([\d.]+)"))
ECO_MARK = float(field(RESERVOIR, r"strokePath\(path: scale, color: withAlpha\(surface, ([\d.]+)"))
ECO_ALPHAS = tuple(
    float(n)
    for n in re.findall(
        r"withAlpha\(ink, ([\d.]+) \* alpha\)", field(RESERVOIR, r"colors: \[([^\]]+)\]")
    )
)
EVA_GREEN = (
    bytes(int(float(n)) for n in field(SWIFT, r"let evaGreen = rgba\(([^)]+)\)").split(","))
    .hex()
    .upper()
)


def portrait_rect(code):
    # evaPortraitRect, with no external navigation inset.
    p = PALETTES[code]
    aspect = {
        "E": 438 / 740,
        "S": 550 / 880,
        "D": 583 / 592,
        "X1": 646 / 900,
        "X2": 670 / 900,
    }[code]
    travel = 2.6 if code == "D" else 1.2 if code == "E" else 0.0
    bottom = FOOT + (p["portraitOffset"] or -travel)
    lane_left = DECK.x + DECK.w + MARGIN
    lane_right = POCKET.x - MARGIN
    h = min((lane_right - lane_left) / aspect, bottom - travel - TOP - MARGIN, p["portraitH"])
    w = aspect * h
    x = PREFERRED - w / 2
    y = bottom - h
    if code == "X1":
        x += (122 - 228) * w / 646
        y = min(y + (854 - 821.5) * h / 900, FOOT - h)
    x = max(lane_left, min(x, lane_right - w))
    return Rect(round(x), round(y), round(w), round(h))


RECTS = {c: portrait_rect(c) for c in CODES}
LAYER_ORDER = {
    "ae": ("body", "instruments", "back_hair", "face", "eyes", "eye_ink", "fringe"),
    "d": ("left-lock", "upper-lock", "lower-lock", "body", "complexion", "open-eyes"),
    "s": ("right_arm", "hips", "left_arm", "torso", "head", "hair"),
    "x1": ("chassis",),
    "skull": ("head",),
    "jaw": ("jaw",),
    "x2": ("*",),
}
PART_CODE = {"ae": "E", "d": "D", "s": "S", "x1": "X1", "skull": "X1", "jaw": "X1", "x2": "X2"}
E_BOB = 1.2


def shinji_offset(height, effort):
    # The shoulder at y=780 follows the jaw pivot at y=249 in the 880-unit SVG.
    return height / 880 * ((780 - 249) * (0.035 * effort - 0.008) + 4 * effort)


def visible_height(part, height):
    """Retain every row that can enter the exclusive FOOT clip at any pose."""
    if part == "ae":
        lowest_dy = -E_BOB
    elif part == "s":
        # Both brace and demand are clamped to [0, 1]. Offset increases with effort.
        lowest_dy = shinji_offset(height, 0)
    else:
        return height
    top = RECTS[PART_CODE[part]].y + math.floor(lowest_dy + 0.5)
    return min(height, math.ceil(FOOT - top))


def collect_parts(node, inherited, parts):
    part = node.get("data-runtime-part", inherited)
    if node.tag == SVG + "path" and part:
        parts.setdefault(part, []).append(node)
    elif node.tag in (SVG + "g", SVG + "svg"):
        for child in node:
            collect_parts(child, part, parts)


def render(svg):
    raw = resvg_py.svg_to_bytes(svg_string=svg, skip_system_fonts=True)
    with Image.open(BytesIO(raw)) as im:
        return im.convert("RGBA")


def source(part):
    master = part if part not in ("skull", "jaw") else "x1"
    root = ET.parse(ASSETS / f"artwork/eva_stage_{master}.svg").getroot()
    box = RECTS[PART_CODE[part]]
    parts = {}
    collect_parts(root, None, parts)
    viewport = root.get("data-runtime-viewbox", root.attrib["viewBox"])
    sprite = ET.Element(SVG + "svg", {"viewBox": viewport, "width": str(box.w), "height": str(box.h)})
    sprite.extend(root.findall(SVG + "defs"))
    for layer in LAYER_ORDER[part]:
        if layer == "*":
            sprite.extend(root.iter(SVG + "path"))
        elif layer in parts:
            sprite.extend(parts[layer])
        else:
            g = root.find(f".//{SVG}g[@id='{layer}']")
            if g is None:
                raise ValueError(layer)
            sprite.extend(g.iter(SVG + "path"))
    if part == "d":
        sprite.extend(root.findall(SVG + "path"))  # evaSmile
    return render(ET.tostring(sprite, encoding="unicode"))


def nameplate(code):
    # evaOutlines decodes quarter units. evaHeader scales the 96-unit em to 19 px.
    fn = section(f"private func evaNameplate{code}()", "\n}")
    data = "".join(f"M{p}Z" for p in re.findall(r'"([0-9, ]+)"', fn))
    if not data:
        raise ValueError(code)
    return render(
        f'<svg xmlns="{SVG[1:-1]}" width="95" height="19" viewBox="0 0 1920 384">'
        f'<path d="{data}" fill="white"/></svg>'
    ).getchannel("A")
