# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Exercise Kit, save browser frames and capture every engine input at 60 Hz."""

import argparse
import base64
import hashlib
import json
import os
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
THEME = ROOT / "themes/xsj_eva_sync"
OUT = ROOT / "build" / "review"
sys.path[:0] = [str(ROOT / "sdk/tools"), str(THEME)]
from demo import timeline  # noqa: E402
from ntm_handoff import load_handoff  # noqa: E402
from x1 import CAMERA_DURATION, TRIGGER, WAVE_START  # noqa: E402


def schedule():
    times = {round(t * 100): name for t, name in timeline()["sheet"]}
    transitions = [
        (6.5, "解锁"),
        (10.5, "D-S"),
        (15.2, "回收"),
        (17.6, "结束回收"),
        (19, "氮气"),
        (21.6, "氮气关"),
        (21.95, "再次加速"),
        (23.6, "氮气退出"),
        (24.5, "S-X1"),
        (26, "左转"),
        (28, "左转关闭"),
        (28.5, "X1-D"),
        (29, "右转"),
        (30.6, "右转关闭"),
        (31.5, "功率"),
        (34, "功率关"),
        (35.1, "音乐"),
        (37.6, "音乐关"),
        (38.7, "行程"),
        (41.2, "行程关"),
        (42.3, "双闪"),
        (45.2, "双闪关"),
        (45.5, "驻车"),
        (46.6, "坡驻"),
        (48.2, "开机充电"),
        (49.9, "充电菜单"),
        (50.5, "关闭菜单"),
        (50.8, "开机满电"),
        (51.6, "待机充电"),
        (54.4, "待机满电"),
        (56.6, "拔枪"),
        (57, "讯息"),
        (59.2, "讯息关"),
        (59.6, "导航"),
        (61.8, "导航关"),
        (62.2, "设置"),
        (66.4, "设置关"),
        (67, "倒车"),
        (70.9, "倒车关"),
        (90, "警告"),
        (91.5, "确认"),
        (92, "故障"),
        (93.5, "确认"),
        (94, "来电"),
        (95.3, "来电关"),
        (95.8, "提示"),
        (97.2, "提示关"),
    ]
    for t, n in transitions:
        for dt, kind in ((0.09, "过渡"), (0.36, "后段")):
            times.setdefault(round((t + dt) * 100), n + kind)
    for t in (0.04, 0.4, 0.8, 1.2, 1.6, 2.0, 2.4, 2.78, 2.86):
        times[round(100 * t)] = "上电"
    for t in (74, 76.5, 79, 81, 83, 87.7):
        for delta in (0.14, 0.88, 1.21):
            times[round(100 * (t + delta))] = "E 稳态" if t == 76.5 else "换挡"
    # Centisecond labels can coincide on a single 60 Hz frame.
    unique = {}
    for t, n in sorted(times.items()):
        unique.setdefault(int(t * 0.60 + 0.5), (t, n))
    return dict(unique.values())


def load(page, url):
    page.goto(url)
    page.wait_for_selector("body[data-ntm-ready='1']", timeout=20000)
    page.evaluate("document.fonts.ready")
    assert not page.locator("body").get_attribute("data-ntm-error"), page.locator(
        "#ntm-err"
    ).inner_text()


def check_load(page, url):
    """Include brief peaks between the screenshots without storing frame images."""
    load(page, url + "?loadTest&nodebug")
    count = int(timeline()["loop"] * 60)
    rows = []
    while len(rows) < count:
        rows.extend(page.evaluate("n => audit.load(n)", min(120, count - len(rows))))
    assert [row[0] for row in rows] == list(range(1, count + 1))
    assert {row[1] for row in rows} == {"boot", 2, 3, 4, 5, 6, "charge"}
    assert all(row[2] > 0 for row in rows)
    peak = max(row[2] for row in rows) / (854 * 480)
    failed = sum(row[2] > 8 * 854 * 480 for row in rows)
    print("Kit load", count, "frames, peak", round(peak, 4), "above 8", failed, flush=True)
    assert failed == 0
    package = THEME / "xsj_eva_sync.ntm"
    lines = [
        f"Package SHA256  {hashlib.sha256(package.read_bytes()).hexdigest()}",
        f"Kit V1/C1, {count} frames at 60 Hz input, {count / 60:g} s. Not a device FPS test.",
        f"Peak {peak:.6f} screens. Frames above 8 screens: {failed}.",
        "Program or stage      frames   peak screens   peak time (s)",
    ]
    for key, label in [
        ("boot", "Boot"),
        (2, "E"),
        (3, "D"),
        (4, "S"),
        (5, "X1"),
        (6, "X2"),
        ("charge", "Charge"),
    ]:
        samples = [(pixels, tick) for tick, stage, pixels in rows if stage == key]
        pixels, tick = max(samples)
        lines.append(f"{label:20}  {len(samples):6}   {pixels / (854 * 480):12.6f}   {tick / 60:13.3f}")
    (THEME / "report/kit_load.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def run(browser, html, fast):
    context = browser.new_context(viewport=dict(width=1450, height=940), offline=True)
    page = context.new_page()
    errors = []
    page.on("console", lambda m: errors.append(m.text[:500]) if m.type in ("error", "warning") else None)
    page.on("pageerror", lambda m: errors.append(str(m)))
    url = (THEME / "index.html").as_uri()
    load(page, url + "?sheet")
    (OUT / "kit-sheet.png").write_bytes(
        base64.b64decode(page.locator("canvas").first.evaluate('e=>e.toDataURL().split(",")[1]'))
    )
    warnings = page.locator("pre").all_text_contents()
    print("Kit sheet warnings", warnings, flush=True)
    for v, c in ((2, 1), (3, 2), (1, 2)):
        load(page, url + f"?t=89.5&v={v}&c={c}")
        (OUT / f"v{v}c{c}.png").write_bytes(
            base64.b64decode(page.locator("canvas").first.evaluate('e=>e.toDataURL().split(",")[1]'))
        )
    load(page, html.as_uri() + "?t=0.1")
    buttons = page.locator("button.ntm-btn").all_text_contents()
    assert "A" not in buttons and all(g in buttons for g in ("E", "D", "S", "X1", "X2"))
    trace = page.evaluate(
        "() => {audit.run=true; audit.seek(111); audit.run=false; return JSON.stringify(audit.trace)}"
    )
    (OUT / "trace.json").write_text(trace, encoding="utf-8")
    print("Engine steps", len(json.loads(trace)), flush=True)
    names = set()
    rows = {}
    times = {round(t * 100): n for t, n in timeline()["sheet"]} if fast else schedule()
    for at, name in times.items():
        row = page.evaluate("t => audit.snapshot(t)", at / 100)
        (OUT / f"kit-{at:05}.png").write_bytes(base64.b64decode(row.pop("png")))
        row["caption"] = name
        row["screens"] = row["stats"]["pixels"] / (854 * 480)
        row["fuel"] = max(
            [
                n + (10 * row["engine"] if k == "cockpit" and n else 0)
                for k, n in row["stats"]["fuel"].items()
            ]
        )
        names.update(row["names"])
        rows[at] = row
    # A high throttle position can still settle below 75% while cruising.
    # Require genuinely sustained Kit power in the release samples.
    for at in (8683, 8696, 8749):
        row = rows[at]
        regs, state = row["R"], row["E"]
        assert regs["POWER_W"] >= TRIGGER * regs["PEAK_PWR_W"] > 0
        assert state["stage"] == 5 and state["face"] > WAVE_START
        assert (state["face"] < WAVE_START + CAMERA_DURATION) == (at < 8749)
    print(
        "Kit X1 release", [(t, round(rows[t]["E"]["face"], 3)) for t in (8683, 8696, 8749)], flush=True
    )
    (OUT / "frames.json").write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
    print(
        "Samples",
        len(rows),
        sorted(names),
        "peak",
        max((round(r["screens"], 3), i) for i, r in rows.items()),
        max((r["fuel"], i) for i, r in rows.items()),
        flush=True,
    )
    with page.expect_download(timeout=6000) as data:
        page.get_by_text("导出交接包", exact=True).click()
    handoff = OUT / "handoff.json"
    data.value.save_as(handoff)
    hand = load_handoff(handoff)
    print(
        "Handoff",
        hand["variant"],
        hand["scheme"],
        len(hand["slots"]),
        "slots",
        hand["warnings"][:6],
        "errors",
        errors[:4],
        flush=True,
    )
    if not fast:
        check_load(page, html.as_uri())
    assert not (warnings or errors or hand["warnings"] or hand["ext"])
    assert len(names) == 11, names
    context.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True, parents=True)
    chrome = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            executable_path=chrome if Path(chrome).is_file() else None,
            headless=True,
            args=["--allow-file-access-from-files"],
        )
        source = (THEME / "index.html").read_text(encoding="utf-8")
        bridge = Path(__file__).with_name("observe_kit.js").read_text(encoding="utf-8")
        with tempfile.NamedTemporaryFile(mode="w", suffix=".html", dir=THEME, encoding="utf-8") as f:
            f.write(source.replace("NTM.run(theme)", bridge + "\nNTM.run(theme)"))
            f.flush()
            run(browser, Path(f.name), args.quick)
        browser.close()


if __name__ == "__main__":
    main()
