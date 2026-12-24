# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Use the SDK's own review sequence, followed by five driving stages."""

import re
from ast import literal_eval
from pathlib import Path

EVENTS = [
    [74, "ready", 1],
    [74, "gear", 2],
    [74, "weather", {"sign": 1}],
    [74.15, "throttle", 0.46],
    [79, "gear", 3],
    [81, "gear", 4],
    [83, "gear", 5],
    # Hold real simulated output through the X1 wind-up. The cockpit
    # reads power/peak only, never this button as a trigger.
    [83, "nitro", 1],
    [87.7, "gear", 6],
    [87.7, "nitro", 0],
    [90, "popup", "warn"],
    [91.5, "wheel", "ok"],
    [92, "popup", "crit"],
    [93.5, "wheel", "ok"],
    [94, "popup", "call"],
    [95.3, "popup", 0],
    [95.8, "popup", "info"],
    [97.2, "popup", 0],
    [97.6, "modal", 1],
    [97.6, "naviMode", "idle"],
    [98.8, "naviMode", "cast"],
    [100.2, "naviMode", "turn"],
    [100.6, "modal", -1],
    [101, "gear", 2],
    [101.24, "gear", 5],
    [101.62, "gear", 4],
    [103, "gear", 5],
    [104.4, "nitro", 1],
    [104.72, "hazard", 1],
    [105, "popup", "crit"],
    [106, "popup", 0],
    [106, "hazard", 0],
    [106, "nitro", 0],
    [106.9, "throttle", 0],
    [107.2, "brake", 1],
    [109, "brake", 0],
    [109.5, "ready", 0],
]
EXTRA = [
    [74.45, "E / 液面"],
    [75.9, "E / 双向液柱"],
    [76.9, "E / 双波"],
    [78, "E / 待机"],
    [79.42, "D / 链接"],
    [80.6, "D / 同步"],
    [81.43, "S / 连接"],
    [82.55, "S / 战斗"],
    [83.46, "X1 / 封印"],
    [84.12, "X1 / 落地"],
    [86.31, "X1 / 抬头"],
    [86.83, "X1 / 震屏"],
    [86.96, "X1 / 波前"],
    [87.49, "X1 / 四波"],
    [88.15, "X2 / 斩线"],
    [89.5, "X2 / 释放"],
    [91, "胎压警告"],
    [92.6, "系统故障"],
    [94.6, "蓝牙来电"],
    [96.4, "轻提示"],
    [98.3, "未导航"],
    [99.6, "导航视频层"],
    [102.1, "连续换挡"],
    [104.7, "X1 / 爆发"],
    [105.5, "双闪 + 告警"],
    [110.9, "停驻"],
]


def timeline():
    # Parse only literal PLAN and SHEET data in the pinned kit. No JS evaluation.
    js = (Path(__file__).resolve().parents[2] / "sdk/tools/ntm-kit.js").read_text(encoding="utf-8")

    def rows(pattern):
        data = re.search(pattern, js, re.S)[1]
        return literal_eval(re.sub(r"([{,])(\w+):", r"\1'\2':", data))

    plan = rows(r"const DEFAULT_PLAN = (\[.*?\]);")
    sheet = rows(r"function defaultSheet\(\)\s*\{\s*return (\[.*?\]);")
    assert len(sheet) == 36 and plan[-1][0] < EVENTS[0][0]
    return {"plan": plan + EVENTS, "sheet": sheet + EXTRA, "loop": 112}
