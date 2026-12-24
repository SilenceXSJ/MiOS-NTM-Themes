# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Drive the actual .ntm in the unmodified author's simulator and inspect its live draw calls.

The RGB crops come from the final framebuffer. The coverage test replays each
individual trace at white on black so the other trace cannot conceal a gap.
"""

import argparse
import hashlib
import math
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from contextlib import nullcontext

import numpy as np
from dashboard import BINARY, DASHBOARD, REPORT, ROOT, SLOTS, Meter, sdk
from design import GEARS
from original import DECK
from PIL import Image
from preview import SOURCE_TIME


class LineProbe(Meter):
    def __init__(self, package=None):
        super().__init__(package)
        self.count_fetches()
        self.clear_log()

    def clear_log(self):
        self.lines = defaultdict(list)
        self.rects = []
        self.spikes = []
        self.outlines = []
        self.arcs = []

    def _draw_polyline_rgba(self, fb, pts, col, lw, closed=False):
        x, y = pts[0]
        if (
            not closed
            and 300 < y < 380
            and (
                len(pts) in (17, 41)
                and 29 < x < 285
                and pts[-1][0] < 286
                or len(pts) == 8
                and x < 0
                and pts[-1][0] > 283
            )
        ):
            self.lines[col[:3]].append((pts, lw, col[3]))
        self.outlines.append((list(pts), lw, closed, col))
        super()._draw_polyline_rgba(fb, pts, col, lw, closed)

    def _draw_arc_rgba(self, fb, cx, cy, rad, a0, a1, col, lw, mode):
        self.arcs.append((cx, cy, rad, a0, a1, lw))
        super()._draw_arc_rgba(fb, cx, cy, rad, a0, a1, col, lw, mode)

    def _draw_poly_rgba(self, fb, pts, fill=None, stroke=None, lw=1.5):
        if fill and len(pts) == 4 and 29 < pts[0][0] < 285 and abs(pts[0][1] - 373.868) < 0.01:
            self.spikes.append(pts)
        super()._draw_poly_rgba(fb, pts, fill, stroke, lw)

    def _fill_rect_alpha(self, fb, x0, y0, x1, y1, col):
        self.rects.append((x0, y0, x1, y1, col))
        super()._fill_rect_alpha(fb, x0, y0, x1, y1, col)

    def frame(self, gear, **data):
        self.clear_log()
        return self.render_frame(dict(DASHBOARD, gear_id=gear, **data), dt_s=1 / 60)


def expected(code, echo, t, load):
    # Evaluate the Swift formulas independently of the scene compiler.
    d = code == "D"
    u = np.linspace(0, 1, 81 if d else 97)
    xx = DECK.x + DECK.w * ((0.02 if d else 0.025) + (0.94 if d else 0.93) * u)
    if d:
        wave = (
            0.72 * np.cos(6 * math.pi * u * 0.76 + 5.2 * t)
            if echo
            else np.sin(6 * math.pi * u - 6.5 * t)
        ) * 0.48
    elif code == "X2":
        wave = (2 * np.abs((26 * u + t * 7) % 2 - 1) - 1) * (-0.34 if echo else 0.40 + 0.12 * load)
    else:
        jet = code == "S"
        phase = (5 if jet else 3.1) * math.pi * u - (3 if jet else 0.91) * t
        if echo:
            phase += 0.75 if jet else 1.9
        wave = np.sin(phase) * (0.42 if jet else 0.23) * (0.88 if echo else 1)
    yy = DECK.y + DECK.h * (
        (0.851 if d else 0.799) + (0.094 if d else 0.166) * np.sin(math.pi * u) * wave
    )
    return np.column_stack((xx, yy))


def expected_spikes(t, load):
    """Evaluate all four corners from the original evaAuxiliary on the 5-inch deck."""
    pitch = DECK.w * 0.93 / 18
    base = DECK.y + DECK.h * (0.716 + 0.166)
    corners = []
    for i in range(18):
        wave = 0.5 + 0.5 * math.sin(t * 6.5 + i * 0.72)
        height = DECK.h * 0.166 * (0.22 + 0.65 * wave) * (0.65 + 0.35 * load)
        start = DECK.x + DECK.w * 0.025 + pitch * i
        top = start + height * 0.24
        corners.append(
            [
                (start, base),
                (top, base - height),
                (top + 0.47 * pitch, base - 0.91 * height),
                (start + 0.68 * pitch, base),
            ]
        )
    return np.asarray(corners)


def check_frame(vm, code, t, load=DASHBOARD["power_w"] / DASHBOARD["peak_pwr_w"]):
    if code == "X1":
        assert len(vm.spikes) == 18
        assert all(a[-1][0] < b[0][0] for a, b in zip(vm.spikes, vm.spikes[1:]))
        error = float(np.max(np.abs(vm.spikes - expected_spikes(t, load))))
        assert error < 0.001, (code, t, load, error)
        vm.spike_error = error
        return []
    if code == "X2":
        for y in (320, 363):
            rails = [
                (x0, x1) for x0, y0, x1, y1, _ in vm.rects if 29 <= x0 < 285 and y0 == y and y1 - y0 == 1
            ]
            assert rails == [(30, 283)], rails
    if code == "D":
        rim = [(a, b) for _, _, r, a, b, w in vm.arcs if r == 196 and 4 < w < 5]
        assert rim == [(0, 360)], rim
        bars = [
            x0 for x0, y0, x1, y1, _ in vm.rects if 28 <= x0 < 285 and y1 in (336, 337) and x1 - x0 == 10
        ]
        assert len(bars) == 18, bars
    assert len(vm.lines) == 2, (code, len(vm.lines))
    results = []
    for layer, passes in enumerate(vm.lines.values()):
        image = Image.new("RGB", (310, 100))
        echo = layer == 0
        core = (2.0 if code == "D" else 1.9) if echo else (2.5 if code == "X2" else 2.2)
        margin = (4.4 if echo else 4.6) if code == "D" else 2.55
        path = []
        gap = 0
        assert len(passes) == (4 if code == "D" else 6)
        for i, (pts, width, alpha) in enumerate(passes):
            # Isolate one color and include all coverage passes with actual alpha.
            Meter._draw_polyline_rgba(
                vm, image, [(x, y - 294) for x, y in pts], (255, 255, 255, alpha), width
            )
            if i % 2 == 0:
                assert math.isclose(width, margin, abs_tol=0.0001)
                continue
            assert math.isclose(width, core, abs_tol=0.0001)
            assert abs(alpha - (0.9 if echo else 1) * 255) < 1
            assert pts == passes[i - 1][0]
            if path:
                gap = max(gap, math.dist(path[-1], pts[0]))
            path.extend(pts[1:] if path else pts)
        assert gap < 0.001, (code, "join", gap)
        original = expected(code, layer == 0, t, load)
        assert len(path) == len(original)
        max_error = float(np.max(np.abs(np.asarray(path) - original)))
        assert max_error < 0.10, (code, layer, t, max_error)
        pixels = np.asarray(image)[:, 32:282, 0] > 0
        coverage = pixels.sum(axis=0)
        # Require an edge in common. Corner-only contacts are too fragile.
        touching = pixels[:, :-1] & pixels[:, 1:]
        assert coverage.min() > 0 and touching.any(axis=0).all(), (code, layer, t)
        results.append((len(path), int((coverage == 1).sum()), gap, max_error))
    return results


def check_e_borders(image):
    # Check the composited image too. Shading beneath the lamps used to make
    # two gaps even after the original broken line had been joined.
    rgb = np.asarray(image, dtype=np.int16)[[0, 1, 2, 477, 478, 479], :, :3]
    assert rgb.shape == (6, 854, 3)
    assert rgb[:, :, 1].min() >= 180
    assert np.abs(np.diff(rgb, axis=1)).max() <= 12


def playback(args):
    gear, frames, directory = args
    vm = LineProbe()
    vm.state[SLOTS["secs"]] = SOURCE_TIME - 1 / 60
    code = GEARS[gear]
    rows = []
    spike_error = 0
    sink = (directory / (code + ".rgb")).open("wb") if directory else nullcontext(None)
    with sink as raw:
        for frame in range(frames):
            image = vm.frame(gear)
            if code == "E":
                check_e_borders(image)
            t = SOURCE_TIME + frame / 60
            assert abs(vm.value("secs") - t) < 0.0001
            rows.append(check_frame(vm, code, t))
            if code == "X1":
                spike_error = max(spike_error, vm.spike_error)
            if raw is not None:
                raw.write(image.crop((24, 302, 292, 380)).tobytes())
    result = [f"{code:2}  {frames:4} frames   peak cockpit {vm.peak[sdk.PROG_COCKPIT]:5} ops"]
    if code == "X1":
        result.append(
            f"    18 independent spikes, {frames * 72} Swift vertices, max coordinate error {spike_error:.7f} px"
        )
    else:
        for j, data in enumerate(np.asarray(rows).transpose(1, 0, 2)):
            name = "main" if j else "echo"
            result.append(
                f"    {name:4} {data[0, 0]:2.0f} vertices, one-pixel columns {data[:, 1].mean():.3f}/250, "
                f"max joint delta {data[:, 2].max():.7f} px, max sample error {data[:, 3].max():.6f} px"
            )
    if code == "X2":
        result.append("    Two solid limit rails at x=30..282 in every frame")
    if code == "E":
        result.append("    Both 854 px borders continuous after lamp shading in every frame")
    if code == "D":
        result.append("    One 360 degree rim at radius 196 in every frame")
    return "\n".join(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frames", type=int, default=420)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument(
        "--raw", action="store_true", help="save 268x78 RGB24 wave crops under build/waves"
    )
    args = parser.parse_args()
    directory = ROOT / "build/waves" if args.raw else None
    if directory:
        directory.mkdir(exist_ok=True, parents=True)
    digest = hashlib.sha256(BINARY.read_bytes()).hexdigest()
    tasks = [(g, args.frames, directory) for g in reversed(GEARS)]
    entries = {}
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        for (g, _, _), row in zip(tasks, pool.map(playback, tasks), strict=True):
            entries[g] = row
            print(row, flush=True)
    assert hashlib.sha256(BINARY.read_bytes()).hexdigest() == digest
    if args.frames == 420:
        details = [
            f"NTM SHA256  {digest}",
            "854 x 480   48 km/h   1850 W   SOC 86%   60 Hz input / 7 s per gear",
            "Every SDK frame rendered. Single-layer coverage at x=32..281, adjacent columns share pixels.",
            "Samples evaluated against Swift phase/envelope for E, D, S and X2.",
            "X1 checks individual spike geometry. No real firmware timing inferred.",
            "",
        ]
        (REPORT / "lines.txt").write_text(
            "\n".join(details + [entries[i] for i in sorted(entries)]) + "\n"
        )


if __name__ == "__main__":
    main()
