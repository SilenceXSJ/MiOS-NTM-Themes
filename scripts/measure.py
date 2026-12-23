# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Measure the unmodified Kit animation callback, not device performance."""

import hashlib
import json
import os
import platform
import statistics
from pathlib import Path

from dashboard import BINARY, REPORT, THEME
from playwright.sync_api import sync_playwright

OBSERVER = """() => {
  const request=window.requestAnimationFrame.bind(window);
  window.samples=[];
  window.requestAnimationFrame=function(callback){
    return request(function(t){
      const a=performance.now();
      callback(t);
      const b=performance.now();
      const timeBar=document.querySelector("#ntm-time");
      if(timeBar && callback.name==="loop") window.samples.push([t,b-a,+timeBar.value/100]);
    });
  };
}"""


def eco_window(samples):
    # In demo.py the vehicle switches to E at 76.5 s and D at 79 s.
    # Both portraits switch 40% of the way through a 1.18 s transition.
    values = [cost for _, cost, t in samples if 76.98 <= t < 79.47]
    return (
        f"E window [76.98, 79.47) s   Frames {len(values)}   "
        f"P95 {statistics.quantiles(values, n=100)[94]:.3f} ms   Max {max(values):.3f} ms   "
        f"At or above 8 ms {sum(v >= 8 for v in values)}/{len(values)}"
    )


def main():
    chrome = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            executable_path=chrome if Path(chrome).is_file() else None,
            headless=True,
            args=["--allow-file-access-from-files"],
        )
        ctx = browser.new_context(offline=True, viewport={"width": 1450, "height": 930})
        page = ctx.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type in ("error", "warning") else None)
        page.add_init_script("(" + OBSERVER + ")()")
        page.goto((THEME / "index.html").as_uri())
        page.wait_for_selector("body[data-ntm-ready='1']")
        page.wait_for_function("samples.length>20 && samples[samples.length-1][2] >=111", timeout=180000)
        samples = page.evaluate("window.samples")
        assert not page.locator("body").get_attribute("data-ntm-error")
        version = browser.version
        browser.close()
    assert not errors, errors
    costs = [s[1] for s in samples]
    fps = 1000 * (len(samples) - 1) / (samples[-1][0] - samples[0][0])
    lines = [
        "Offline headless Chrome " + version + " / " + platform.system() + " " + platform.machine(),
        "SHA256 " + hashlib.sha256(BINARY.read_bytes()).hexdigest(),
        "Kit V1/C1 requestAnimationFrame callback, 0-111s, including cold draws.",
        "Wall times measure JS and Canvas submission. They exclude async compositing, firmware and TFT.",
        f"Frames {len(samples)}   Mean cadence {fps:.2f} fps   JS warnings/errors 0",
        f"Mean {statistics.mean(costs):.3f} ms   P50 {statistics.median(costs):.3f} ms   P95 {float(statistics.quantiles(costs, n=100)[94]):.3f} ms   P99 {float(statistics.quantiles(costs, n=100)[98]):.3f} ms",
        f"Max {max(costs):.3f} ms   At or above 8 ms {sum(c >= 8 for c in costs)}/{len(samples)}",
        eco_window(samples),
    ]
    worst = sorted(samples, key=lambda item: item[1], reverse=True)[:10]
    lines.extend(["", "10 longest callbacks on the Kit timeline (s, ms)"])
    lines.extend(f"{t:8.2f}   {cost:7.3f}" for _, cost, t in worst)
    out = THEME.parents[1] / "build"
    out.mkdir(exist_ok=True)
    (out / "callback-times.json").write_text(json.dumps(samples), encoding="utf-8")
    print("\n".join(lines))
    (REPORT / "browser.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
