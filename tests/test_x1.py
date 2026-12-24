# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Power and debounce regression tests. Run the installed program, never seed a pose."""

import pytest
from dashboard import BINARY, DASHBOARD, Meter, sdk
from simulate import Simulation
from x1 import END_SEC, HOLD_SEC, RESET_SEC, WAVE_START


def advance(vm, watts, peak, duration, dt=0.05, **extra):
    # The SDK retains IND_REVERSE when a subsequent sample omits the field.
    data = dict(DASHBOARD, gear_id=5, power_w=watts, peak_pwr_w=peak, ind_reverse=0)
    data.update(extra)
    for _ in range(round(duration / dt)):
        vm.step(data, dt=dt)
    return vm.value("face")


@pytest.mark.parametrize("peak", [400, 1200, 2399, 4000, 8000, 12501, 24000])
def test_exact_peak_fraction(peak):
    vm = Meter()
    assert advance(vm, 0.749 * peak, peak, 7) == 0
    assert advance(vm, 0.75 * peak - 0.01, peak, 3) == 0
    assert advance(vm, 0.75 * peak, peak, 2.6) == pytest.approx(2.6)
    assert advance(vm, 0.75 * peak, peak, 0.05) > WAVE_START
    assert advance(vm, 0.75 * peak - 0.01, peak, 0.05) < 0


def test_same_watts_live_peak_change_at_windup_and_after_release():
    vm = Meter()
    assert advance(vm, 3000, 6000, 5) == 0
    assert advance(vm, 3000, 4000, 2.6) < WAVE_START
    assert advance(vm, 3000, 4001, 0.05) == 0
    assert advance(vm, 3000, 4000, 2.65) > WAVE_START
    assert advance(vm, 3000, 6000, 0.05) < 0
    assert advance(vm, 3000, 4000, 5) < 0
    assert advance(vm, 3000, 6000, 0.5) == 0
    assert advance(vm, 3000, 4000, 2.65) > WAVE_START


def test_power_and_peak_can_change_together_without_restarting_qualification():
    vm = Meter()
    for i in range(1, 66):
        peak = 1000 + i * 88
        assert advance(vm, 0.75 * peak, peak, 0.05) == pytest.approx(i * 0.05)


@pytest.mark.parametrize(
    "power,peak", [(-7000, 4000), (0, 4000), (4000, 0), (4000, -1), (0, 0), (2999, 4000)]
)
def test_no_speed_or_boost_override(power, peak):
    vm = Meter()
    assert advance(vm, power, peak, 8, nitro_act=1, speed=120) == 0
    assert advance(vm, 3000, 4000, 1.5) > HOLD_SEC
    assert advance(vm, power, peak, 0.05, nitro_act=1, speed=120) == 0


@pytest.mark.parametrize(
    "blocked",
    [
        dict(ready=0),
        dict(gear_id=0),
        dict(hill_hold=1),
        dict(ind_reverse=1),
        dict(charging=1),
        dict(gear_id=6),
        dict(gear_id=2),
    ],
)
def test_blocked_outputs_and_interrupted_gear(blocked):
    vm = Meter()
    assert advance(vm, 3200, 4000, 2.4) > HOLD_SEC
    assert advance(vm, 3200, 4000, 0.05, **blocked) == 0
    assert advance(vm, 3200, 4000, 5, **blocked) == 0


def test_high_on_entry_waits_for_shift_then_qualifies():
    vm = Meter()
    advance(vm, 3100, 4000, 0.1, gear_id=3)
    assert advance(vm, 3100, 4000, 1.15) == 0
    assert vm.value("shift") < 1
    assert advance(vm, 3100, 4000, 0.05) == pytest.approx(0.05)
    assert vm.value("shift") == 1


@pytest.mark.parametrize("dt", [0.1, 0.05, 1 / 24, 1 / 30, 1 / 60, 1 / 90])
def test_debounce_held_power_and_rearm(dt):
    vm = Meter()
    for _ in range(7):
        for _ in range(int((HOLD_SEC - 1e-6) / dt)):
            assert 0 < advance(vm, 3200, 4000, dt, dt) < HOLD_SEC
        assert advance(vm, 2999, 4000, dt, dt) == 0
    trace = [advance(vm, 3200, 4000, dt, dt) for _ in range(round(12 / dt))]
    shots = [
        (i + 1) * dt
        for i, x in enumerate(trace)
        if x > WAVE_START and (i == 0 or trace[i - 1] <= WAVE_START)
    ]
    assert len(shots) == 1
    assert WAVE_START - 1e-5 <= shots[0] <= WAVE_START + dt + 1e-5
    assert (next(i for i, x in enumerate(trace) if x < 0) + 1) * dt == pytest.approx(
        END_SEC, abs=dt + 1e-5
    )
    assert trace[-1] == -RESET_SEC
    assert advance(vm, 2000, 4000, 0.45) < 0
    assert advance(vm, 2001, 4000, 0.05) == -RESET_SEC
    assert advance(vm, 2000, 4000, 0.45) < 0
    assert advance(vm, 0, 0, 0.05) == -RESET_SEC
    assert advance(vm, 2000, 4000, 0.5) == 0
    assert advance(vm, 3000, 4000, 2.65) > WAVE_START


def test_invalid_samples_after_release_do_not_rearm():
    vm = Meter()
    assert advance(vm, 3500, 4000, 3) > WAVE_START
    for blocked in (dict(ready=0), dict(ind_reverse=1), dict(charging=1)):
        assert advance(vm, 0, 4000, 0.6, **blocked) == -RESET_SEC
        assert advance(vm, 3500, 4000, 3) == -RESET_SEC
    assert advance(vm, 0, 0, 0.6) == -RESET_SEC
    assert advance(vm, -1500, 4000, 0.5) == 0


def test_simulator_forwards_actual_peak_and_does_not_invent_missing_peak():
    sim = Simulation(BINARY.read_bytes())
    args = dict(gear=5, speed=48, battery=86, power=3000, scene=0, step=True)
    for patch, expected in [
        ({}, 0),
        ({"peak": 0}, 0),
        ({"peak": 6000}, 0),
        ({"peak": 4000}, 1 / 60),
        ({"peak": 4001}, 0),
    ]:
        sim.render(dict(args, **patch))
        assert sim.vm.reg[sdk.NR_PEAK_PWR_W] == patch.get("peak", 0)
        assert sim.vm.value("face") == pytest.approx(expected)
    for invalid in (-1, False, 150001):
        with pytest.raises(ValueError):
            sim.render(dict(args, peak=invalid))
