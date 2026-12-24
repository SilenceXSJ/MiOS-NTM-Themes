# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Compare whole SDK frames and persistent state with a reference NTM."""

import argparse
import hashlib
import itertools
import math
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from check_shifts import HZ, STEPS
from dashboard import BINARY, DASHBOARD, SLOTS, Meter, NtmPackage
from design import GEARS
from PIL import ImageChops

DT = 1 / HZ


def compare(vms, data, label, x1_backdrop=False):
    first, second = (vm.render_frame(data, dt_s=DT) for vm in vms)
    assert first.size == second.size == (854, 480) and first.mode == second.mode == "RGB"
    if vms[0].state != vms[1].state:
        raise AssertionError(f"{label}: different state slots")
    diff = ImageChops.difference(first, second).getbbox()
    if not diff:
        return 0
    # The displayed art and the base can differ during a wipe. Never exempt a
    # frame merely because X1 is the requested or the previous gear.
    if x1_backdrop and 5 in (vms[0].value("base"), vms[0].value("stage")):
        return 1
    raise AssertionError(f"{label}: different RGB pixels in {diff}")


def shift(job):
    reference, candidate, source, target, x1_backdrop = job
    vms = [Meter(NtmPackage(data)) for data in (reference, candidate)]
    for vm in vms:
        for _ in range(HZ * 4):
            vm.step(dict(DASHBOARD, gear_id=source))
    data = dict(DASHBOARD, gear_id=target)
    return sum(
        compare(vms, data, f"shift {source}->{target}, frame {i + 1}", x1_backdrop) for i in range(STEPS)
    )


def poses(packages, x1_backdrop):
    # Hit the topmost E and S positions as well as full load, regen and X1 jaw motion.
    top_e = 1.5 * math.pi / 1.05
    times = (0.0, 0.43, 0.95, 1.9, 2.6, 3.8, top_e, 5.1, 7.6, 9.12)
    power = (0, 4000, 2600, 0, -1800, 0, 0, 4000, -1100, 900)
    count = changed = 0
    for gear in (1, *GEARS):
        for i, seconds in enumerate(times):
            vms = [Meter(p) for p in packages]
            for vm in vms:
                vm.state[SLOTS["secs"]] = seconds - DT
                vm.state[SLOTS["face"]] = seconds
            data = dict(DASHBOARD, gear_id=gear, power_w=power[i], bat_pct=round(i * 100 / 9))
            changed += compare(vms, data, f"gear {gear}, time {seconds}", x1_backdrop)
            count += 1
    return count, changed


def boot(packages):
    times = (0.2, 1.3, 1.85, 1.9, 2.3, 2.75)
    for seconds in times:
        vms = [Meter(p) for p in packages]
        for vm in vms:
            vm.boot_active = 1
            vm.boot_time = seconds - DT
        compare(vms, dict(DASHBOARD, gear_id=3), f"boot {seconds}")
    return len(times)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("--candidate", type=Path, default=BINARY)
    parser.add_argument(
        "--x1-backdrop",
        action="store_true",
        help="For P5 vs P6, require identical sprites and allow pixel changes only while X1 is visible.",
    )
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    old, new = args.reference.read_bytes(), args.candidate.read_bytes()
    if old == new:
        parser.error("Choose a different reference package")
    packages = [NtmPackage(data) for data in (old, new)]
    if args.x1_backdrop:
        assert packages[0].palette == packages[1].palette
        for a, b in zip(packages[0].sprites, packages[1].sprites, strict=True):
            assert a["fmt"] == b["fmt"] and a["img"].size == b["img"].size
            assert a["img"].tobytes() == b["img"].tobytes()
    pose_count, changed = poses(packages, args.x1_backdrop)
    boot_count = boot(packages)
    pairs = [*itertools.permutations(GEARS, 2), (1, 2), (2, 1)]
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        changed += sum(pool.map(shift, ((old, new, a, b, args.x1_backdrop) for a, b in pairs)))
    assert args.candidate.read_bytes() == new
    shift_count = len(pairs) * STEPS
    total = shift_count + pose_count + boot_count
    lines = [
        f"Reference SHA256  {hashlib.sha256(old).hexdigest()}  {len(old)} B",
        f"Candidate SHA256  {hashlib.sha256(new).hexdigest()}  {len(new)} B",
        f"Saved {len(old) - len(new)} B. SDK simulation, 854x480 RGB, {HZ} Hz input.",
        f"{len(pairs) - 2} directed shifts plus A/E in both directions, {STEPS} frames per pair.",
        f"Compared {shift_count} shift frames, {pose_count} poses and {boot_count} boot frames.",
    ]
    if args.x1_backdrop:
        assert changed > 0, "Expected the X1 background to change"
        lines += [
            f"Total {total} frames. Different state slots 0.",
            f"Pixel-identical frames {total - changed}. Changed frames {changed}, all with X1 base or stage.",
            f"All {len(packages[0].sprites)} decoded sprites and all palette entries match.",
        ]
    else:
        lines.append(f"Total {total} frames. Different pixels 0. Different state slots 0.")
    result = "\n".join(lines) + "\n"
    print(result, end="")
    if args.report:
        args.report.write_text(result, encoding="utf-8")


if __name__ == "__main__":
    main()
