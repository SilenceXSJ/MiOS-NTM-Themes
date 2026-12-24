# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Check a real X1 release in the author's simulator against the original Swift camera."""

import hashlib
import math
from collections import Counter

from check_parking import layer_ids
from dashboard import BINARY, DASHBOARD, REPORT, Meter, sdk
from swift_x1 import swift_camera

DT = 1 / 60
DELAYS = (0, 0.12, 0.26, 0.42)
# The display has no framebuffer scale. The push-in is projected at each anchor.
ANCHORS = {
    "background": (427, 240),
    "body": (487, 224),
    "48": (157, 214),
    "SYNC": (150, 348),
    "86%": (741, 340),
    "TRIP": (427, 447),
    "X1": (55, 26),
}


class MotionProbe(Meter):
    """Observe SDK transforms, jaw scales, raw A8 body positions and crests."""

    def __init__(self):
        super().__init__()
        self.count_fetches()
        self.ids = {id(self.pkg.sprites[i]["img"]) for i in layer_ids()[5]}
        self.frames = 0

    def exec_prog(self, fb, prog_id):
        ok = super().exec_prog(fb, prog_id)
        if prog_id == sdk.PROG_COCKPIT and fb is not None:
            self.camera = tuple(self.reg[54:57])
        return ok

    def _draw_sprite_rot(self, fb, a, b, c, f0, f1, u0):
        self.scales.append(self.arg[3])
        super()._draw_sprite_rot(fb, a, b, c, f0, f1, u0)

    def _paste_a8(self, fb, mask, x, y, col, *args, **kwargs):
        if id(mask) in self.ids:
            self.offsets["body"] = (self.ofs_x, self.ofs_y)
            self.body.append((x, y))
        return super()._paste_a8(fb, mask, x, y, col, *args, **kwargs)

    def _draw_radial_glow(self, fb, x, y, rad, col):
        if rad > 400:
            self.offsets["background"] = (self.ofs_x, self.ofs_y)
        super()._draw_radial_glow(fb, x, y, rad, col)

    def _draw_a8_text(self, fb, font, x, y, col, align, text):
        if text in ANCHORS:
            self.offsets[text] = (self.ofs_x, self.ofs_y)
        super()._draw_a8_text(fb, font, x, y, col, align, text)

    def _draw_polyline_rgba(self, fb, pts, col, lw, closed=False):
        if closed and len(pts) == 48 and 2.6 < lw < 2.7:
            assert self.ofs_x == self.ofs_y == 0, "wave inherited the moving camera"
            assert "TRIP" in self.offsets, "wave hidden behind the dashboard"
            self.centers.append((pts[12][0], pts[0][1]))
        super()._draw_polyline_rgba(fb, pts, col, lw, closed)

    def frame(self, watts, peak, **extra):
        self.scales, self.centers, self.body, self.offsets = [], [], [], {}
        data = dict(DASHBOARD, gear_id=5, power_w=watts, peak_pwr_w=peak, ind_reverse=0)
        data.update(extra)
        self.frames += 1
        fb = self.render_frame(data, dt_s=DT)
        assert self.value("stage") == 5 and len(self.scales) == 16
        assert self.body and self.offsets.keys() == ANCHORS.keys(), self.offsets
        self.opening = (1 - min(self.scales)) / 0.035
        return fb

    def quiet(self):
        assert self.opening == 0 and not self.centers
        assert self.camera == (0, 0, 0) and not any(x or y for x, y in self.offsets.values())

    def wait(self, n, power, peak):
        for _ in range(n):
            self.step(dict(DASHBOARD, gear_id=5, power_w=power, peak_pwr_w=peak, ind_reverse=0))


def check():
    digest = hashlib.sha256(BINARY.read_bytes()).hexdigest()
    # Known test load 75%, speed 48 km/h; evaluate the original Swift
    # camera at that energy. Reference origins are sampled at full impulse.
    energy = 0.4 + 0.65 * (0.62 + 0.38 * (0.35 * 48 / 80 + 0.65 * 0.75))
    ref = swift_camera(
        [(2.36 + t, 1) for t in DELAYS] + [(max(0, i * DT - 0.25), energy) for i in range(1, 245)]
    )
    centers = [p[4:] for p in ref[:4]]
    vm = MotionProbe()
    vm.wait(420, 2996, 4000)
    vm.frame(2996, 4000, nitro_act=1)
    vm.quiet()
    rest = vm.body
    vm.wait(13, 3000, 4000)
    vm.frame(3000, 4000)
    vm.quiet()
    vm.frame(2999, 4000)
    vm.quiet()
    assert vm.value("face") == 0
    vm.wait(108, 3000, 4000)
    vm.frame(3000, 4000)
    assert vm.opening > 0.5 and not vm.centers
    vm.frame(3000, 4001)
    vm.quiet()
    moving = Counter()
    peak_error = jaw_error = origin_error = 0
    first = None
    max_crests = 0
    for i, (dx, dy, zoom, opening, _, _) in enumerate(ref[4:], 1):
        # Changing watts and peak simultaneously must neither restart the
        # wind-up nor let the display gauge's minimum scale affect the event.
        peak = (1200, 4000, 8000)[(i // 37) % 3]
        vm.frame(peak * 0.75, peak)
        peak_error = max(
            peak_error, *(abs(a - b) for a, b in zip(vm.camera, (dx, dy, zoom), strict=True))
        )
        jaw_error = max(jaw_error, abs(vm.opening - opening))
        assert peak_error < 0.001 and jaw_error < 0.0001, (
            i,
            vm.camera,
            (dx, dy, zoom),
            vm.opening,
            opening,
        )
        for key, (x, y) in ANCHORS.items():
            expected = (math.floor(dx + (x - 427) * zoom + 0.5), math.floor(dy + (y - 240) * zoom + 0.5))
            assert vm.offsets[key] == expected, (i, key, vm.offsets[key], expected)
            moving[key] += int(any(expected))
        bx, by = vm.offsets["body"]
        assert vm.body == [(x + bx, y + by) for x, y in rest], (i, vm.body)
        if vm.centers:
            first = first or i
            max_crests = max(max_crests, len(vm.centers))
            for point in vm.centers:
                origin_error = max(origin_error, min(math.dist(point, center) for center in centers))
            if len(vm.centers) == 4:
                assert all(math.dist(p, q) < 0.001 for p, q in zip(vm.centers, centers, strict=True))
        if i * DT < 2.61 or i * DT >= 4.06:
            assert not vm.centers
        if i * DT < 0.77:
            assert vm.opening == 0
    assert min(moving.values()) >= 10 and first == 157 and max_crests == 4 and origin_error < 0.001
    vm.wait(480, 8000, 8000)
    vm.frame(8000, 8000)
    vm.quiet()
    assert vm.value("face") < 0
    vm.wait(29, 4000, 8000)
    vm.frame(4001, 8000)
    assert vm.value("face") == -0.5
    vm.wait(30, 4000, 8000)
    assert vm.value("face") == 0
    vm.wait(160, 3000, 4000)
    vm.frame(3000, 4000)
    assert vm.centers and vm.opening > 0.99 and any(vm.camera)
    vm.frame(3000, 6000)
    vm.quiet()
    assert vm.value("face") < 0
    assert hashlib.sha256(BINARY.read_bytes()).hexdigest() == digest
    lines = [
        f"NTM SHA256  {digest}",
        f"SDK 854x480, {vm.frames} complete frames including every tick of a 244-frame event at 60 Hz input.",
        "Additional unsampled intervals use the package's actual input program. No forced face clock.",
        "74.9% for 7 s, nitro, 14-tick spike: no opening, crests or camera.",
        "3000 W, peak 4000 -> 4001 during wind-up: closed on the next sample.",
        "Exactly 75% with live peaks 1200/4000/8000 W: one event, 4 independent 48-point crests.",
        f"First visible crest sample {first} ({first * DT:.6f} s). Threshold hold 0.25 s + Swift wind-up 2.36 s.",
        f"Swift vs VM max absolute error: camera components {peak_error:.8f}, jaw fraction {jaw_error:.8f}.",
        f"Max launch origin error at full impulse {origin_error:.8f} px. Independent of subsequent camera motion.",
        "Motion sampled at 7 anchors; camera translation + group displacement, no framebuffer rescaling.",
        "Frames displaced by at least one physical pixel in the SDK output:",
        "  " + "  ".join(f"{k}={n}" for k, n in moving.items()),
        "Held high for another 8 s: no repeat. 29 low ticks + rebound: still locked. 30 low ticks: ready.",
        "3000 W, peak 4000 -> 6000 after firing: jaw, crests and camera stopped next tick.",
        f"Peak executed cockpit instructions {vm.peak[sdk.PROG_COCKPIT]}. No on-device timing measured.",
    ]
    result = "\n".join(lines) + "\n"
    print(result, end="")
    (REPORT / "x1_power.txt").write_text(result, encoding="utf-8")


if __name__ == "__main__":
    check()
