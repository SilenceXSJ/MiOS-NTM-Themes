# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Verify the selected portrait, boot handoff and X2 stance in the author's NTM VM."""

import hashlib
from functools import cache
from itertools import permutations

from dashboard import BINARY, DASHBOARD, REPORT, Meter, sdk
from design import GEARS
from original import RECTS

DT = 1 / 60
PARK = dict(DASHBOARD, ready=0, gear_id=0, speed=0, power_w=0)
PARTS = ("ae", "d", "s", "x1", "x2")


@cache
def layer_ids():
    from bake import bake

    _, _, layers, atlases = bake()
    index = {name: i for i, name in enumerate(atlases)}
    return {g: tuple(index[p.sprite] for p in layers[PARTS[g - 2]]) for g in GEARS}


class Capture(Meter):
    """Observe decoded masks and actual screen coordinates without changing any draw."""

    def __init__(self):
        super().__init__()
        self.ids = {id(s["img"]): i for i, s in enumerate(self.pkg.sprites)}
        self.planes = []
        self.glows = []

    def _paste_a8(self, fb, mask, x, y, col, *args, **kwargs):
        index = self.ids.get(id(mask))
        if index is not None:
            self.planes.append((index, x, y))
        return super()._paste_a8(fb, mask, x, y, col, *args, **kwargs)

    def _draw_radial_glow(self, fb, x, y, radius, col):
        self.glows.append((x, y, radius))
        return super()._draw_radial_glow(fb, x, y, radius, col)

    def frame(self, data, gear, label, boot=False):
        self.planes.clear()
        self.glows.clear()
        self.runs.clear()
        fb = self.render_frame(data, dt_s=DT)
        assert self.runs == ([sdk.PROG_BOOT] if boot else [sdk.PROG_COCKPIT, sdk.PROG_LEFT_MENU])
        assert self.reg[sdk.NR_GEAR_ID] == data["gear_id"]
        assert all(self.value(name) == gear for name in ("last", "target", "base", "stage"))
        assert self.value("gearLabel") == label and self.value("paint") == 0
        assert self.value("shift") == 1
        # Check the rendered portrait too. A correct gear label cannot hide a
        # wrong character behind it. Nameplates have a separate atlas.
        ids = layer_ids()[gear]
        assert tuple(idx for idx, _, _ in self.planes[: len(ids)]) == ids
        return fb


def check_park(gear):
    vm = Capture()
    live = dict(DASHBOARD, gear_id=gear)
    vm.frame(live, gear, gear)
    vm.frame(PARK, gear, 0)
    before = vm.value("secs")
    for _ in range(60):
        vm.step(PARK)
        assert vm.value("target") == vm.value("stage") == gear
        assert vm.value("shift") == 1 and vm.value("gearLabel") == 0
    vm.frame(PARK, gear, 0)
    assert vm.value("menu") == 1 and vm.value("secs") > before + 1
    vm.frame(dict(PARK, hill_hold=1), gear, 10)
    vm.frame(dict(PARK, charging=1, standby_charging=0), gear, 0)
    vm.frame(live, gear, gear)


def check_boot(gear, parked):
    vm = Capture()
    vm.count_fetches()
    live = dict(DASHBOARD, gear_id=gear)
    data, label = (PARK, 0) if parked else (live, gear)
    if parked:
        vm.step(live)
        vm.step(PARK)
    vm.boot_active = 1
    clocks = []
    for t in (0.02, 1.8, 1.90, 2.13, 2.31, 2.45, 2.64, 2.78):
        vm.boot_time = t - DT
        if t < 1.86:
            vm.render_frame(data, dt_s=DT)
            assert vm.value("target") == gear and not vm.planes
        else:
            vm.frame(data, gear, label, boot=True)
            clocks.append(vm.value("secs"))
    assert all(a < b for a, b in zip(clocks, clocks[1:]))
    vm.boot_time = sdk.NTM_BOOT_MAX_SEC - DT / 2
    vm.frame(data, gear, label)
    assert 0 < vm.value("secs") < 0.02
    vm.frame(data, gear, label)
    return vm.peak[sdk.PROG_BOOT]


def check_interrupted():
    for src, dst in permutations(GEARS, 2):
        vm = Meter()
        vm.step(dict(DASHBOARD, gear_id=src))
        vm.step(dict(DASHBOARD, gear_id=dst))
        assert vm.value("target") == dst and vm.value("stage") == src
        vm.step(PARK)
        assert vm.value("stage") == vm.value("base") == vm.value("target") == dst
        assert vm.value("gearLabel") == 0 and vm.value("shift") == 1


def check_x2(n=420):
    """Cover two 3.40 s cycles each in drive and in P. Keep the entry impact separate."""
    vm = Capture()
    live = dict(DASHBOARD, gear_id=6)
    rect = RECTS["X2"]
    centers = [
        (rect.x + u * rect.w, rect.y + v * rect.h)
        for u, v in [(0.237, 0.337), (0.254, 0.355), (0.309, 0.318), (0.331, 0.333)]
    ]
    centers.append((rect.x + rect.w / 2 - 325 * rect.h / 900, rect.y + 544 * rect.h / 900))
    count = len(layer_ids()[6])
    assert count == 20
    reference = None
    for data, label in [(live, 6), (PARK, 0)]:
        radii = []
        for i in range(n):
            vm.frame(data, 6, label)
            planes = vm.planes[:count]
            if reference is None:
                reference = planes
            assert planes == reference, (label, i, planes)
            for x, y in centers:
                match = [r for u, v, r in vm.glows if abs(u - x) < 0.001 and abs(v - y) < 0.001]
                assert len(match) == 1, (i, x, y, vm.glows)
            radii.append(match[0])
        assert max(radii) - min(radii) > 0.01, "Blade light must still pulse"


def main():
    blob = BINARY.read_bytes()
    sdk.validate_ntm(blob)
    rows = [
        f"Package SHA256  {hashlib.sha256(blob).hexdigest()}",
        "SDK render_frame, 854 x 480. Park, H and parked boot all receive GEAR_ID=0.",
        "Actual A8 sprite IDs checked in draw order, in addition to the engine state.",
        "Gear   P / H / charge / ready   boot / P reboot -> cockpit   peak sampled BOOT fetches",
    ]
    for g, code in GEARS.items():
        check_park(g)
        peak = max(check_boot(g, False), check_boot(g, True))
        rows.append(f"{code:4}   OK                       OK                           {peak:5}")
    check_interrupted()
    rows.append("20 directed shifts interrupted on their first tick by P retained their destination.")
    check_x2()
    rows += [
        "X2: 420 drive + 420 parked frames at 1/60 s steps. Excludes the deliberate entry impact.",
        "20 A8 planes: 16800 placements, maximum steady translation 0 px.",
        "Four eye lights and blade flare: 4200 anchors matched within 0.001 px. Blade pulse varied.",
    ]
    assert blob == BINARY.read_bytes()
    result = "\n".join(rows) + "\n"
    (REPORT / "parking.txt").write_text(result, encoding="utf-8")
    print(result, end="")


if __name__ == "__main__":
    main()
