# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
"""Observe the SDK VM's actual drawing calls against the Swift equations."""

import io
import math

import numpy as np
import pytest
from check_lines import LineProbe
from dashboard import BINARY, DASHBOARD, SLOTS
from PIL import Image
from preview import SOURCE_TIME
from simulate import Simulation


def sample(target, tick):
    vm = LineProbe()
    vm.state[SLOTS["secs"]] = SOURCE_TIME - 5 / 60
    for gear in [target - 1 or 6] * 4 + [target] * tick:
        vm.step(dict(DASHBOARD, gear_id=gear))
    fb = vm.frame(target)
    assert vm.value("shift") == pytest.approx((tick + 1) / 70.8)
    return vm, fb


def paths(vm, n, width):
    return [points for points, w, _, _ in vm.outlines if len(points) == n and abs(w - width) < 1e-4]


def test_a_two_moving_full_width_doors():
    for tick in (5, 9, 24, 36, 50):
        vm, _ = sample(1, tick)
        p = (tick + 1) / 70.8
        q = min(1, p / 0.36) if p < 0.44 else (p - 0.44) / 0.56
        h = 246 * ((1 - (1 - q) ** 4) if p < 0.44 else (1 - q) ** 4)
        seams = paths(vm, 2, 2.6)
        assert np.allclose(seams, [[(0, h), (854, h)], [(0, 480 - h), (854, 480 - h)]], atol=0.001)


def test_e_continuous_liquid_foam_and_bubbles():
    vm, _ = sample(2, 28)
    segments = paths(vm, 41, 7.5) + paths(vm, 25, 7.5)
    assert len(segments) == 2
    y = np.array([v for _, v in segments[0] + segments[1][1:]])
    u = 29 / 70.8 / 0.84
    base = 480 * (1.08 - 1.18 * 4 * u**3)
    now = SOURCE_TIME + 28 / 60
    x = np.arange(65) / 64
    expected = base + 18 * np.sin(4.5 * np.pi * x + 10 * now) + 7 * np.cos(8 * np.pi * x - 14 * now)
    assert np.max(abs(y - expected)) < 0.01
    assert (
        len(
            [
                1
                for _, _, r, a, b, w in vm.arcs
                if abs(w - 1.6) < 0.001 and 3.5 <= r <= 12 and a == 0 and b == 360
            ]
        )
        == 36
    )


def test_d_honeycomb_follows_slanted_front():
    for tick in (9, 28, 42):
        vm, _ = sample(3, tick)
        cells = paths(vm, 6, 2.2)
        wave = -120 + 1214 * (tick + 1) / 70.8 / 0.82
        assert len(cells) >= 20
        for vertices in cells:
            cx, cy = np.mean(vertices, axis=0)
            progress = (wave - cx - (cy - 240) * 0.16) / 135
            assert 0.01 - 1e-4 <= progress <= 0.96 + 1e-4
            assert np.allclose(np.linalg.norm(np.array(vertices) - (cx, cy), axis=1), 34, atol=0.04)


def test_s_eight_strips_alternating_directions():
    vm, _ = sample(4, 24)
    edges = paths(vm, 2, 4)
    assert len(edges) == 8
    for i, edge in enumerate(edges):
        v = (25 / 70.8 - ((3 * i) % 7) * 0.045) / 0.5
        x = 854 * ((1 - v) ** 4 if i % 2 else 1 - (1 - v) ** 4)
        assert np.allclose(edge, [(x, i * 60), (x, i * 60 + 60.5)], atol=0.001)


def test_x1_five_rotating_concentric_octagons():
    for tick in (5, 9, 16):
        vm, _ = sample(5, tick)
        rings = paths(vm, 8, 8)
        assert len(rings) == 5
        v = 1 - (1 - (tick + 1) / 70.8 / 0.8) ** 4
        for j, pts in enumerate(rings):
            a = (1 - v) * 1.15 + math.pi / 8 + 0.12 * j
            r = math.hypot(854, 480) * 0.62 * v * (1 - j * 0.14)
            assert np.allclose(np.mean(pts, axis=0), (427, 240), atol=0.001)
            assert np.allclose(pts[0], (427 + r * math.cos(a), 240 + r * math.sin(a)), atol=0.001)


def test_x2_two_slashes_twelve_shards_eight_bolts():
    before, _ = sample(6, 12)
    after, _ = sample(6, 20)
    assert before.value("stage") == 5 and after.value("stage") == 6
    assert len(paths(before, 2, 14)) == 2
    assert not paths(before, 3, 2.2)
    assert len(paths(after, 3, 2.2)) == 12
    assert len(paths(after, 5, 3.2)) == len(paths(after, 5, 1.4)) == 8


def test_interactive_seek_reexecutes_the_binary():
    sim = Simulation(BINARY.read_bytes())
    for tick in (28, 9, 28):
        data = dict(
            gear=2,
            source=1,
            scene=0,
            speed=48,
            power=1850,
            battery=86,
            reset="seek",
            step=True,
            frame=tick,
        )
        payload, status = sim.render(data)
        _, expected = sample(2, tick)
        with Image.open(io.BytesIO(payload)) as frame:
            assert frame.tobytes() == expected.tobytes()
        assert float(status.split(",")[2]) == pytest.approx((tick + 1) / 70.8, abs=0.0001)
