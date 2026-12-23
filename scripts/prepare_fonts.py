# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Derive Sync Sans and Sync Han from pinned OFL upstream masters."""

import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parents[1]
THEME = ROOT / "themes/xsj_eva_sync"
DEST = THEME / "fonts"


def save(font, name, weight, chars):
    options = subset.Options()
    options.layout_features = []
    options.recalc_timestamp = False
    sub = subset.Subsetter(options)
    sub.populate(text="".join(sorted(chars)))
    sub.subset(font)
    for i in [1, 2, 3, 4, 6, 16, 17, 25]:
        font["name"].removeNames(nameID=i)
    for num, value in [
        (1, name),
        (2, weight),
        (3, name + " " + weight + " 1.0"),
        (4, name + " " + weight),
        (6, name.replace(" ", "") + "-" + weight),
    ]:
        font["name"].setName(value, num, 3, 1, 0x409)
    font.save(DEST / (name.replace(" ", "") + ("" if name == "Sync Han" else weight) + ".ttf"))


def main(inter, noto):
    latin = set(chr(n) for n in range(32, 127)) | set("°±")
    for weight, role in [(735, "Bold"), (860, "Heavy")]:
        font = TTFont(inter, recalcTimestamp=False)
        tnum = next(
            f.Feature for f in font["GSUB"].table.FeatureList.FeatureRecord if f.FeatureTag == "tnum"
        )
        alt = font["GSUB"].table.LookupList.Lookup[tnum.LookupListIndex[0]].SubTable[0].mapping
        for table in font["cmap"].tables:
            if table.isUnicode():
                for n in range(48, 58):
                    table.cmap[n] = alt.get(table.cmap[n], table.cmap[n])
        instantiateVariableFont(
            font, {"wght": weight, "opsz": 23 if role == "Bold" else 32}, inplace=True
        )
        save(font, "Sync Sans", role, latin)
    if not noto:
        return
    font = TTFont(noto, recalcTimestamp=False)
    instantiateVariableFont(font, {"wght": 700}, inplace=True)
    chars = latin | set(
        "℃°→—·｜▲▼●◉✓◀▶％信息车辆提示错失效障警温度系统来电实时消息流蓝牙请检查电压轮胎故障！"
    )
    for path in [
        *THEME.glob("*.py"),
        *ROOT.glob("shared/*.py"),
        ROOT / "sdk/tools/ntm_preview.py",
        ROOT / "sdk/tools/ntm-kit.js",
        THEME / "assets/EVATheme.swift",
    ]:
        chars.update(ch for ch in path.read_text(encoding="utf-8") if ord(ch) > 126)
    save(font, "Sync Han", "Bold", chars)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
