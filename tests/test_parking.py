# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Use the real package and the actual zero gear telemetry of P and H."""

import pytest
from check_parking import (
    DT,
    PARK,
    Capture,
    check_boot,
    check_interrupted,
    check_park,
    check_x2,
    layer_ids,
)
from dashboard import BINARY, DASHBOARD, Meter, sdk
from design import GEARS
from simulate import Simulation


@pytest.mark.parametrize("gear", GEARS)
def test_park_remembers_previous_gear(gear):
    check_park(gear)


@pytest.mark.parametrize("gear", GEARS)
@pytest.mark.parametrize("parked", [False, True])
def test_boot_portrait_and_handoff(gear, parked):
    check_boot(gear, parked)


@pytest.mark.parametrize("gear", GEARS)
@pytest.mark.parametrize("scene", [0, 1])
def test_simulator_reboot_keeps_current_selection(gear, scene):
    sim = Simulation(BINARY.read_bytes())
    args = dict(
        gear=gear, speed=48, battery=86, power=1850, peak=DASHBOARD["peak_pwr_w"], scene=scene, step=True
    )
    sim.render(dict(args, scene=0, reset="initial"))
    sim.render(args)
    sim.render(dict(args, reset="boot"))
    vm = sim.vm
    for at, program in [(2.10, "0"), (2.75, "0"), (2.80, "1-2")]:
        vm.boot_time = at - DT / 2
        _, status = sim.render(args)
        assert vm.reg[sdk.NR_GEAR_ID] == (0 if scene else gear)
        assert vm.value("gearLabel") == (0 if scene else gear)
        assert status.split(",")[1:] == [GEARS[gear], "1.0000", program]


def test_boot_cold_park_and_live_override():
    vm = Capture()
    vm.boot_active = 1
    vm.boot_time = 2.21
    vm.frame(PARK, 2, 0, boot=True)
    vm.frame(dict(DASHBOARD, gear_id=6), 6, 6, boot=True)
    vm.frame(PARK, 6, 0, boot=True)
    vm.frame(dict(DASHBOARD, gear_id=1), 2, 2, boot=True)
    vm.boot_time = 2.80
    vm.frame(PARK, 2, 0)


def test_park_mid_shift():
    check_interrupted()


def test_x2_steady_anchors():
    check_x2(9)


def test_x2_impact_does_not_loop_or_play_on_exit():
    vm = Capture()
    live = dict(DASHBOARD, gear_id=6)
    vm.frame(live, 6, 6)
    ref = vm.planes[0]
    assert ref[0] == layer_ids()[6][0]
    vm = Capture()
    vm.step(dict(DASHBOARD, gear_id=2))
    moved = 0
    for dest in (6, 3):
        for _ in range(72):
            vm.planes.clear()
            vm.render_frame(dict(DASHBOARD, gear_id=dest), dt_s=DT)
            if vm.value("stage") != 6:
                continue
            pos = vm.planes[0]
            assert pos[0] == ref[0]
            if pos != ref:
                assert dest == 6 and 0.16 < vm.value("shift") < 0.72
                assert max(abs(pos[1] - ref[1]), abs(pos[2] - ref[2])) <= 7
                moved += 1
    assert moved > 0


def test_zero_gear_is_not_a_new_gear_when_ready():
    vm = Meter()
    vm.step(dict(DASHBOARD, gear_id=5))
    vm.step(dict(DASHBOARD, gear_id=0))
    assert vm.value("target") == vm.value("stage") == 5
    assert vm.value("gearLabel") == -1
