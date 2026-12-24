# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Regression checks for the local vector preview and unchanged SDK path."""

import math
from collections import Counter
from io import BytesIO

import numpy as np
import pytest
from dashboard import BINARY, DASHBOARD, SLOTS, Meter, NtmPackage, sdk
from design import GEARS
from PIL import Image
from preview import SOURCE_TIME, render
from simulate import Simulation
from vector_meter import VectorMeter


class LineCommands(VectorMeter):
    def __init__(self, package):
        super().__init__(package)
        self.pens = Counter()

    def _draw_polyline_rgba(self, fb, pts, col, lw, closed=False):
        command = self.pkg.code.last
        if col[3] > 2 and command and command[0] == sdk.NOP_LINE:
            self.pens[(command[2] & 3, round(lw, 3))] += 1
        super()._draw_polyline_rgba(fb, pts, col, lw, closed)


@pytest.mark.parametrize("gear", list(GEARS))
def test_vector_rasterization_preserves_vm_state_and_stock_option(gear):
    package = NtmPackage(BINARY.read_bytes())
    plain, raw, vector = Meter(package), VectorMeter(package), LineCommands(package)
    raw.smooth = False
    frames = []
    for vm in (plain, raw, vector):
        vm.state[SLOTS["secs"]] = SOURCE_TIME - 1 / 60
        frames.append(vm.render_frame(dict(DASHBOARD, gear_id=gear), dt_s=1 / 60).tobytes())
    assert frames[0] == frames[1] != frames[2]
    assert plain.state == raw.state == vector.state
    assert plain.runs == raw.runs == vector.runs
    assert plain.pkg.code == raw.pkg.code == vector.pkg.code
    # Count the native LINE opcodes in the executed .ntm independently of
    # how those commands get rasterized. Widths are in 854 x 480 pixels.
    butt, rounded = sdk.CAP_BUTT, sdk.CAP_ROUND
    required = {
        2: {(rounded, 2.249): 8},  # two duct highlights
        3: {(butt, 1.6): 72},  # radial ticks
        4: {(rounded, 2.1): 16, (rounded, 2.0): 20},  # shoulders and guide arrows
        5: {(butt, 1.55): 54, (rounded, 1.734): 12},  # truss braces and wings
        6: {(butt, 1.55): 26, (rounded, 2.249): 24},  # braces and four bolts
    }
    for pen, expected in required[gear].items():
        assert vector.pens[pen] == expected


@pytest.mark.parametrize("gear", list(GEARS))
def test_reference_link_matches_exported_frame(gear):
    data = BINARY.read_bytes()
    sim = Simulation(data)
    image, status = sim.render(
        dict(
            gear=gear,
            speed=48,
            power=1850,
            peak=DASHBOARD["peak_pwr_w"],
            battery=86,
            scene=0,
            step=True,
            reset="reference",
            antialias=True,
        )
    )
    assert float(status.split(",")[0]) == SOURCE_TIME
    reference = render(NtmPackage(data), gear, meter=VectorMeter)
    with Image.open(BytesIO(image)) as frame:
        assert frame.tobytes() == reference.tobytes()


@pytest.mark.parametrize("scene", [0, 4, 7])
def test_renderer_switch_freezes_same_package_frame(scene):
    sim = Simulation(BINARY.read_bytes())
    controls = dict(
        gear=2,
        speed=48,
        power=1850,
        peak=DASHBOARD["peak_pwr_w"],
        battery=86,
        scene=scene,
        step=True,
        antialias=True,
    )
    if scene == 0:
        controls.update(reset="seek", frame=28, source=6)
    pixels, status = sim.render(controls)
    slots = sim.vm.state.copy()
    _, raw_status = sim.render(dict(redraw=True, antialias=False))
    assert raw_status == status
    assert sim.render(dict(redraw=True, antialias=True)) == (pixels, status)
    assert sim.vm.state == slots


def slope_error(vm, points):
    fb = Image.new("RGB", (230, 205))
    vm._draw_polyline_rgba(fb, points, (255, 255, 255, 255), 1.6)
    (x0, y0), (x1, y1) = points
    gray = np.asarray(fb, dtype=float)[:, :, 0]
    if abs(x1 - x0) > abs(y1 - y0):
        gray = gray.T
        x0, x1, y0, y1 = y0, y1, x0, x1
    rows = np.arange(math.ceil(y0) + 2, math.floor(y1) - 2)
    coords = gray[rows]
    assert coords.sum(axis=1).min() > 0
    centre = coords @ (np.arange(coords.shape[1]) + 0.5) / coords.sum(axis=1)
    expected = x0 + (rows + 0.5 - y0) * (x1 - x0) / (y1 - y0)
    return np.sqrt(np.mean((centre - expected) ** 2))


@pytest.mark.parametrize(
    "points",
    [
        [(11.25, 10.25), (29.75, 189.2)],
        [(10.25, 158.875), (212.0, 102.5)],
        [(15.75, 16.5), (145.5, 168.625)],
    ],
)
def test_straight_line_keeps_fractional_center(points):
    assert slope_error(VectorMeter(), points) < min(0.1, slope_error(Meter(), points))


def circle_error(vm):
    # Compare actual coverage to a 1 px analytical ramp about the two radii.
    x, y, r = 219.37, 210.2, 196
    fb = Image.new("RGB", (443, 422))
    vm._draw_arc_rgba(fb, x, y, r, 0, 360, (255, 255, 255, 255), 4.4, 1)
    grey = np.asarray(fb, dtype=float)[:, :, 0] / 255
    yy, xx = np.indices(grey.shape)
    d = np.abs(np.hypot(xx + 0.5 - x, yy + 0.5 - y) - r)
    ref = np.clip(2.7 - d, 0, 1)
    return np.abs(grey - ref).sum() / ref.sum()


def test_full_radar_rim_coverage():
    assert circle_error(VectorMeter()) < min(0.06, circle_error(Meter()))
