# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Compare two SDK packages with stroke-only differences allowed.

Skip the line primitives in both renders, but compare their geometry and RGB
separately. Compare each SDF segment to its former path edge. Compare
every remaining RGB pixel and state slot, including during the wipes.
For P7 only, isolate the former free-running jaw clock from the geometry check.
"""

import argparse
import hashlib
import itertools
import math
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from check_shifts import HZ, STEPS
from dashboard import BINARY, DASHBOARD, MODALS, SLOTS, Meter, NtmPackage
from design import GEARS
from original import DECK, FOOT, TOP
from PIL import ImageChops

DT = 1 / HZ
PITCHES = [
    DECK.w * frac / count for frac, count in ((0.93, 96), (0.93, 40), (0.93, 48), (0.94, 80), (0.94, 40))
]
EPS = 0.001


class ScopeMeter(Meter):
    def __init__(self, pkg, *, p7=False):
        super().__init__(pkg)
        self.p7 = p7
        self.changed_poses = 0

    def render_frame(self, *args, **kwargs):
        self.paths = []
        self.waves = {}
        self.octagon = None
        return super().render_frame(*args, **kwargs)

    def _draw_polyline_rgba(self, fb, pts, col, lw, closed=False):
        # SDK skips invisible POLY before this callback and invisible LINE inside it.
        if col[3] <= 2:
            return
        # Only the scope signals can have these regular x increments. The old
        # two traces at y +/- 0.25 are compared to the new, single centreline.
        if not closed and len(pts) in (9, 17, 41):
            dx = pts[1][0] - pts[0][0]
            if any(abs(dx - pitch) < EPS for pitch in PITCHES):
                key = (col[:3], tuple(x for x, _ in pts))
                self.waves.setdefault(key, set()).add(tuple(y for _, y in pts))
                return
        octagon = (tuple(pts), col[:3]) if closed and len(pts) == 8 else None
        if octagon and octagon == self.octagon:
            return  # Multiple strokes on one D octagon are one geometry.
        self.octagon = octagon
        for a, b in zip(pts, pts[1:]):
            self.paths.append((col[:3], (*a, *b)))
        if closed:
            self.paths.append((col[:3], (*pts[-1], *pts[0])))

    def _draw_arc_rgba(self, fb, cx, cy, rad, a0, a1, col, lw, mode):
        if mode == 3:  # Filled discs are artwork.
            return super()._draw_arc_rgba(fb, cx, cy, rad, a0, a1, col, lw, mode)
        if rad == 196 and lw == 10:
            mode = 0  # Only the four moving D glints changed cap type.
        self.paths.append((col[:3], (cx, cy, rad, a0, a1, mode)))

    def signals(self):
        for key, traces in self.waves.items():
            assert len(traces) in (1, 2)
            if len(traces) == 2:
                low, high = sorted(traces)
                assert all(abs(b - a - 0.5) < EPS for a, b in zip(low, high, strict=True))
            yield key, tuple(sum(ys) / len(ys) for ys in zip(*traces, strict=True))


def match(left, right, label):
    for i, (p, q) in enumerate(itertools.zip_longest(left, right)):
        if p == q:
            continue
        if p and q and p[0] == q[0] and len(p[1]) == len(q[1]):
            if all(math.isclose(a, b, rel_tol=0, abs_tol=EPS) for a, b in zip(p[1], q[1])):
                continue
        raise AssertionError((label, i, str(p)[:150], str(q)[:150]))


def compare(vms, data, label, **kwargs):
    a, b = vms
    if a.p7 and label[0] != "boot":
        # Only align the reference. These samples never hold 75% through
        # the delay. The candidate must always render the idle X1 pose.
        a.state[SLOTS["face"]] = 4 - DT
    left, right = (vm.render_frame(data, dt_s=DT, **kwargs) for vm in vms)
    assert a.runs == b.runs, (label, "programs")
    if not (a.p7 and label[0] == "boot"):
        if a.p7:
            assert 0 <= b.value("face") <= DT + 1e-6, (label, "unexpected X1 motion")
            assert all(a.value(k) == b.value(k) for k in SLOTS if k != "face"), (label, "state")
        else:
            assert a.state == b.state, (label, "state")
    assert left.size == right.size == (854, 480)
    diff = ImageChops.difference(left, right).getbbox()
    if diff and a.p7 and label[0] != "boot" and a.value("stage") == 6:
        # The old port translated the entire unit. It is now stationary
        # except during the entry impact. Require exact equality outside
        # the X2 portrait clip. check_parking verifies the planes inside.
        x0, y0, x1, y1 = diff
        assert 289 <= x0 < x1 <= 643 and TOP <= y0 < y1 <= FOOT, (label, diff)
        a.changed_poses += 1
    else:
        assert not diff, (label, "non-stroke RGB", diff)
    match(a.paths, b.paths, (label, "path"))
    match(a.signals(), b.signals(), (label, "wave"))
    return len(a.paths) + len(a.waves)


def transition(job):
    reference, candidate, start, end, p7 = job
    vms = [ScopeMeter(NtmPackage(data), p7=p7) for data in (reference, candidate)]
    for vm in vms:
        for _ in range(4 * HZ):
            vm.step(dict(DASHBOARD, gear_id=start))
    data = dict(DASHBOARD, gear_id=end)
    paths = sum(compare(vms, data, (start, end, n)) for n in range(STEPS))
    return paths, vms[0].changed_poses


def samples(packages, p7=False):
    count = paths = changed = 0
    for gear in (1, *GEARS):
        for i, time in enumerate((0.0, 0.38, 0.94, 1.9, 2.36, 2.54, 2.86, 3.1, 4.49, 5.9, 7.25, 9.12)):
            vms = [ScopeMeter(p, p7=p7) for p in packages]
            for vm in vms:
                # Initialise before setting the sampling clock. A negative
                # time on first entry is reserved for the P8 boot handoff.
                vm.step(dict(DASHBOARD, gear_id=gear), dt=0)
                vm.state[SLOTS["secs"]] = time - DT
            data = dict(
                DASHBOARD,
                gear_id=gear,
                bat_pct=round(i * 100 / 11),
                speed=(0, 48, 110)[i % 3],
                power_w=(0, -1100, 4100)[i % 3],
                nitro_act=int(i in (6, 8)),
                turn_l=i % 2,
            )
            paths += compare(vms, data, ("drive", gear, time))
            changed += vms[0].changed_poses
            count += 1
    for time in (0.2, 0.53, 1.3, 1.85, 1.9, 2.3, 2.75):
        if p7 and time >= 1.86:
            continue  # Replaced the fixed D ending. Verify with check_parking.
        vms = [ScopeMeter(p, p7=p7) for p in packages]
        for vm in vms:
            vm.boot_active = 1
            vm.boot_time = time - DT
        paths += compare(vms, dict(DASHBOARD, gear_id=3), ("boot", time))
        count += 1
    for soc in (0, 1, 35, 86, 100):
        vms = [ScopeMeter(p, p7=p7) for p in packages]
        data = dict(charging=1, standby_charging=1, bat_pct=soc, charge_full=int(soc == 100))
        paths += compare(vms, data, ("charge", soc))
        count += 1
    for modal in MODALS:
        for progress in (0.5, 1.0):
            vms = [ScopeMeter(p, p7=p7) for p in packages]
            if p7:
                for vm in vms:
                    vm.step(dict(DASHBOARD, gear_id=3))
            data = dict(DASHBOARD, speed=0, gear_id=0 if p7 else 2, ready=0)
            paths += compare(vms, data, ("menu", modal, progress), modal_prog=modal, card_anim=progress)
            assert modal in vms[0].runs
            count += 1
    for gear in GEARS:
        vms = [ScopeMeter(p, p7=p7) for p in packages]
        data = dict(DASHBOARD, gear_id=gear, popup_src=2, popup_id=200, hazard=1, nitro_act=1)
        paths += compare(vms, data, ("popup", gear))
        changed += vms[0].changed_poses
        count += 1
    return count, paths, changed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument(
        "--p7", action="store_true", help="Account for P8 boot, X1 power gate and X2 stance changes"
    )
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    old, new = args.reference.read_bytes(), BINARY.read_bytes()
    assert old != new
    a, b = NtmPackage(old), NtmPackage(new)
    for attr in ("slug", "abi_ver", "canvas_w", "canvas_h", "palette", "fonts", "sprites"):
        assert getattr(a, attr) == getattr(b, attr), attr
    if args.p7:
        # The old D-only intro interned D's labels before E's. Check each
        # null-delimited string and its multiplicity independently of order.
        assert sorted(a.str_pool.split(b"\0")) == sorted(b.str_pool.split(b"\0"))
    else:
        assert a.str_pool == b.str_pool
    count, paths, changed = samples((a, b), args.p7)
    print(f"Passed {count} drive, boot, charge, menu and popup frames.", flush=True)
    pairs = [*itertools.permutations(GEARS, 2), (1, 2), (2, 1)]
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        for n, poses in pool.map(transition, ((old, new, i, j, args.p7) for i, j in pairs)):
            paths += n
            changed += poses
    assert BINARY.read_bytes() == new
    lines = [
        f"Reference SHA256  {hashlib.sha256(old).hexdigest()}  {len(old)} B",
        f"Candidate SHA256  {hashlib.sha256(new).hexdigest()}  {len(new)} B",
        f"Identical {len(a.sprites)} sprites, {len(a.fonts)} fonts, {len(a.palette)} colors and string contents.",
        f"SDK 854x480, {len(pairs)} directed pairs including A/E x {STEPS} steps plus {count} samples.",
        f"Compared {len(pairs) * STEPS + count} frames. Unexpected non-stroke or state differences 0.",
        f"Matched {paths} ordered segments, arcs, scope chunks and RGB values independently of stroke width and alpha.",
        "Tolerance 0.001 px. Compare segments in order, collapse identical D octagon passes and compare wave centres.",
        "Arc cap type ignored for the four rotating D highlights only.",
    ]
    if args.p7:
        lines += [
            f"Non-stroke RGB differed in {changed} frames, all confined to the X2 portrait clip.",
            "Menus start in D then park. Four boot intro samples compared by pixel and path, no boot state comparison.",
            "Only P7's cyclic face clock aligned to closed jaw. P8 must be idle or within one tick of qualification.",
            "All 31 other state slots compared outside boot. X1 motion checked separately in x1_power.txt.",
            "The new boot ending and stationary X2 planes are independently checked in parking.txt.",
        ]
    else:
        lines.append("No non-stroke pixels or state slots excluded.")
    report = "\n".join(lines) + "\n"
    print(report, end="")
    if args.report:
        args.report.write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()
