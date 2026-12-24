# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Distinguish contour continuity from intentional negative space in the NTM itself."""

import math
from collections import Counter

import numpy as np
import pytest
from check_lines import LineProbe, check_frame
from dashboard import SLOTS
from design import GEARS
from preview import SOURCE_TIME


def probe(gear, *, face=4.0, **fields):
    vm = LineProbe()
    vm.state[SLOTS["secs"]] = SOURCE_TIME - 1 / 60
    vm.state[SLOTS["face"]] = face - 1 / 60
    vm.frame(gear, **fields)
    return vm


@pytest.mark.parametrize("gear", range(1, 7))
def test_wave_paths_and_independent_spikes(gear):
    vm = probe(gear)
    rows = check_frame(vm, GEARS[max(2, gear)], SOURCE_TIME)
    assert all(single_columns == 0 for _, single_columns, _, _ in rows)


@pytest.mark.parametrize("gear", range(1, 7))
@pytest.mark.parametrize(
    "speed, watts, soc, boost, load, offset",
    [(0, 0, 100, 0, 0, 0.35), (26, -950, 9, 0, 950 / 1200, 2.01), (108, 5200, 55, 1, 1, 5.33)],
)
def test_lines_at_rest_regen_and_peak_power(gear, speed, watts, soc, boost, load, offset):
    vm = LineProbe()
    t = SOURCE_TIME + offset
    vm.state[SLOTS["secs"]] = t - 1 / 60
    vm.state[SLOTS["face"]] = 4 - 1 / 60
    vm.frame(gear, speed=speed, power_w=watts, bat_pct=soc, nitro_act=boost)
    rows = check_frame(vm, GEARS[max(2, gear)], t, load=load)
    assert all(single_columns == 0 for _, single_columns, _, _ in rows)


@pytest.mark.parametrize("power", [1850, -950])
def test_chamber_has_two_flanges_and_open_pipes(power):
    vm = probe(2, power_w=power)
    bolts = Counter(y for x, y, u, v, _ in vm.rects if u - x == 5 and v - y == 4 and 330 < x < 600)
    assert sorted(bolts.values()) == [7, 7]
    assert (
        len(
            [
                p
                for p, w, closed, col in vm.outlines
                if closed and len(p) == 4 and math.isclose(w, 1.7, abs_tol=0.01)
            ]
        )
        == 2
    )
    pipes = [p for p, w, closed, col in vm.outlines if not closed and len(p) == 5 and 6 < w < 7]
    assert len(pipes) == 2
    for pipe in pipes:
        assert any(p == pipe and 2 < w < 2.5 and col[-1] > 0 for p, w, _, col in vm.outlines)
    marks = {
        tuple(pts) for pts, w, _, col in vm.outlines if len(pts) == 2 and 1.43 < w < 1.47 and col[-1] > 0
    }
    assert len(marks) == 40
    # The two short LCL nameplate curves also use 25 vertices. Only count
    # full-width chamber surfaces. The green regen pass shares their geometry.
    surfaces = {
        tuple(p)
        for p, w, closed, col in vm.outlines
        if len(p) == 25 and not closed and col[-1] > 0 and 300 < p[0][0] < 350 and p[-1][0] > 575
    }
    assert len(surfaces) == 2


def test_d_reticle_preserves_angular_gaps():
    vm = probe(3)
    arcs = [(a, b) for x, y, r, a, b, w in vm.arcs if r == 196 and 4 < w < 5]
    assert len(arcs) == 4
    assert np.allclose([b - a for a, b in arcs], 52)
    assert np.allclose(np.diff([a for a, b in arcs]), 90)
    octagons = {tuple(p) for p, _, closed, _ in vm.outlines if closed and len(p) == 8}
    assert len(octagons) == 2
    ticks = [p for p, w, _, _ in vm.outlines if len(p) == 2 and 1.59 < w < 1.61 and math.dist(*p) < 14]
    assert len(ticks) == 72


@pytest.mark.parametrize("speed", [0, 48, 108])
def test_s_two_open_brackets(speed):
    vm = probe(4, speed=speed)
    sides = [
        p
        for p, w, closed, _ in vm.outlines
        if not closed and len(p) == 4 and 2.1 < w < 2.3 and p[0][0] < 300
    ]
    assert len(sides) == 2
    for p in sides:
        assert p[0][0] == p[-1][0] and p[1][0] == p[2][0]
        assert p[3][1] - p[0][1] > 100
    assert sides[0][0][0] > sides[0][1][0] and sides[1][0][0] < sides[1][1][0]


@pytest.mark.parametrize("seconds, power", [(0.63, 0), (2.15, 4000), (SOURCE_TIME, -1800)])
def test_x1_cruise_background_is_a_smooth_violet_glow(seconds, power):
    vm = LineProbe()
    vm.state[SLOTS["secs"]] = seconds - 1 / 60
    vm.state[SLOTS["face"]] = 4 - 1 / 60  # Between the transient roar pulses.
    rgb = np.asarray(vm.frame(5, power_w=power), dtype=np.int16)
    assert not any(closed and len(pts) == 8 for pts, _, closed, _ in vm.outlines)
    # Above the left shoulder, next to the speed, behind the former rack and
    # above the battery. Adjacent channels can round in the gradient passes.
    for x, y, x2, y2 in [
        (290, 35, 359, 98),
        (279, 105, 300, 242),
        (574, 211, 638, 254),
        (632, 34, 832, 242),
    ]:
        region = rgb[y:y2, x:x2]
        for axis in (0, 1):
            assert np.abs(np.diff(region, axis=axis)).max() <= 3
    assert rgb[220, 590, 2] > rgb[220, 590, 0] > rgb[220, 590, 1]
    assert rgb[220, 590, 2] > rgb[220, 814, 2]


def test_x1_ridge_scale_and_roar():
    vm = probe(5, face=2.86)
    assert len([p for p, w, closed, _ in vm.outlines if len(p) == 17 and not closed]) == 1
    assert (
        len(
            [
                p
                for p, w, closed, _ in vm.outlines
                if len(p) == 2
                and w == 1.5
                and 330 < p[0][0] < 404
                and p[0][1] < 368
                and 3 < math.dist(*p) < 8
            ]
        )
        == 22
    )
    # At +0.50s all four pulses are active. Only the leading contours close.
    crests = [p for p, w, closed, _ in vm.outlines if len(p) == 48 and closed and 2.6 < w < 2.7]
    assert len(crests) == 4
    slips = [p for p, w, closed, _ in vm.outlines if 3 <= len(p) <= 5 and not closed and 1.89 < w < 1.91]
    assert len(slips) == 28


def test_x2_glow_and_core_follow_the_same_four_separate_arcs():
    vm = probe(6)
    cores = [pts for pts, w, closed, _ in vm.outlines if len(pts) == 7 and not closed and 2 < w < 2.5]
    halo = [pts for pts, w, closed, _ in vm.outlines if len(pts) == 7 and not closed and 5 < w < 6]
    assert len(cores) == 4 and cores == halo
    assert all(math.dist(a[-1], b[0]) > 50 for a, b in zip(cores, cores[1:]))


def test_e_shift_foam_is_one_continuous_wave_with_glow():
    vm = probe(6)
    vm.step(dict(ready=1, gear_id=2), dt=0.1)
    vm.frame(2)
    assert vm.value("shift") < 1
    foam = [p for p, w, _, _ in vm.outlines if len(p) in (41, 25) and 7 < w < 8]
    assert [len(p) for p in foam] == [41, 25]
    assert foam[0][-1] == pytest.approx(foam[1][0])
    points = foam[0] + foam[1][1:]
    assert len(points) == 65
    assert points[0][0] == 0 and points[-1][0] == pytest.approx(854)
    assert np.allclose(np.diff([x for x, y in points]), 854 / 64)
    for path in foam:
        assert any(p == path and 3 < w < 4 for p, w, _, _ in vm.outlines)
