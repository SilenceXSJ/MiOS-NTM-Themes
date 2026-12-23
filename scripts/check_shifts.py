# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Exercise both directions of every gear pair on the shipped SDK bytecode."""

import hashlib
import itertools
from concurrent.futures import ProcessPoolExecutor

from dashboard import BINARY, DASHBOARD, REPORT, Meter, sdk
from design import GEARS

HZ = 60
STEPS = 72
# Index of the first 1-based frame with the incoming centre artwork.
# The gauges have independent, progressively clipped reveal windows.
PORTRAIT_AT = (29, 30, 31, 16, 4, 15)
PARTIAL = {2: (17, 42), 3: (3, 53), 4: (1, 32), 5: (1, 14)}


def check(pair):
    start, end = pair
    vm = Meter()
    vm.count_fetches()
    for _ in range(HZ * 4):
        vm.step(dict(DASHBOARD, gear_id=start))
    assert vm.value("stage") == start and vm.value("paint") == 0
    data = dict(DASHBOARD, gear_id=end)
    first, last = PARTIAL.get(end, (0, 0))
    for n in range(1, STEPS + 1):
        im = vm.render_frame(data, dt_s=1 / HZ)
        assert vm.value("direction") == (1 if end > start else -1)
        assert vm.value("source") == start
        assert vm.value("target") == vm.value("gearLabel") == end
        expected = start if n < PORTRAIT_AT[end - 1] else end
        assert vm.value("stage") == expected, (pair, n, "portrait")
        assert abs(vm.value("shift") - min(n / (HZ * 1.18), 1)) < 0.00001
        assert vm.value("paint") == int(first <= n <= last), (pair, n, "projection")
        assert vm.value("base") == (start if first <= n <= last else expected), (pair, n, "deck")
        assert im.size == (854, 480) and im.getbbox(), (pair, n)
    assert vm.value("shift") == 1 and vm.value("paint") == 0
    return (GEARS[start], GEARS[end], vm.peak[sdk.PROG_COCKPIT])


def main():
    pairs = list(itertools.permutations(GEARS, 2))
    with ProcessPoolExecutor(max_workers=3) as pool:
        rows = list(pool.map(check, pairs))
    assert len(rows) == 30
    peak = max(row[-1] for row in rows)
    lines = [
        "Package SHA256 " + hashlib.sha256(BINARY.read_bytes()).hexdigest(),
        f"SDK rendered {len(rows)} directed shifts x {STEPS} frames = {len(rows) * STEPS} full frames at {HZ} Hz input.",
        "Precondition 4 s of state updates. 48 km/h, 1850 W, SOC 86%. No real-time FPS inferred.",
        "First incoming portrait by target (1-based): A 29, E 30, D 31, S 16, X1 4, X2 15.",
        "Dual instrument windows: E 17..42, D 3..53, S 1..32, X1 1..14. Complete at 71.",
        f"Peak measured cockpit instruction count {peak}.",
        "",
        "From     To     Peak cockpit ops",
    ]
    lines.extend(f"{a:<8} {b:<6} {count:>5}" for a, b, count in rows)
    REPORT.mkdir(exist_ok=True)
    (REPORT / "shifts.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
