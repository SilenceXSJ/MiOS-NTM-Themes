# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Run an independent VM timeline from the Kit's 60 Hz input sequence."""

import argparse
import hashlib
import json
import math
from collections import Counter

import numpy as np
from dashboard import BINARY, REPORT, REVIEW, SLOTS, THEME, Replay, sdk
from PIL import Image, ImageDraw, ImageFont

# Comparison thresholds are local review triggers, not firmware pass criteria.
# Compare RGB at native size and after 4x box filtering to separate line
# rasterization from changes in shape, position and luminance.
MAE_LIMIT = 9
COARSE_LIMIT = 5.5


def differences(before, after):
    def err(a, b):
        return float(np.mean(np.abs(np.asarray(a, dtype=np.int16) - np.asarray(b, dtype=np.int16))))

    def block(a):
        return a.resize((214, 120), Image.Resampling.BOX)

    return err(before, after), err(block(before), block(after))


def save_pair(path, frames):
    font = ImageFont.truetype(str(THEME / "fonts/SyncHan.ttf"), 15)
    width, height = 427, 240
    canvas = Image.new(
        "RGB", ((2 * width + 12) * 2, math.ceil(len(frames) / 2) * (height + 32)), (8, 13, 22)
    )
    draw = ImageDraw.Draw(canvas)
    for j, (label, web, vm, bad) in enumerate(frames):
        x = (j % 2) * (2 * width + 12) + 4
        y = (j // 2) * (height + 32)
        draw.text((x, y + 5), label, font=font, fill="#ff6868" if bad else "#c7daf2")
        for i, im in enumerate((web, vm)):
            canvas.paste(
                im.resize((width, height), Image.Resampling.LANCZOS), (x + i * (width + 2), y + 28)
            )
        if bad:
            draw.rectangle((x - 2, y, x + 2 * width + 2, y + height + 29), outline="#ff4545", width=2)
    canvas.save(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--vectors", action="store_true", help="Run the same Kit inputs with Skia vector coverage"
    )
    vectors = parser.parse_args().vectors
    if vectors:
        from vector_meter import VectorMeter

        class VectorReplay(Replay, VectorMeter):
            """Keep Replay telemetry and Kit inputs, replacing only vector rasterization."""

        vm = VectorReplay()
    else:
        vm = Replay()
    vm.count_fetches()
    frames = json.loads((REVIEW / "frames.json").read_text(encoding="utf-8"))
    trace = json.loads((REVIEW / "trace.json").read_text(encoding="utf-8"))
    keyframes = {round(row["R"]["TIME_S"] * 60): (int(at), row) for at, row in frames.items()}
    assert len(keyframes) == len(frames)
    maximum = {k: 0 for k in SLOTS}
    rows = []
    group = []
    seen = Counter()
    wrong = []
    for step in range(1, 1 + max(map(int, trace))):
        tick = trace.get(str(step))
        if step in keyframes:
            at, row = keyframes[step]
            native = vm.draw(row)
            names = row["names"]
            assert len(vm.runs) == len(names), (at, names, vm.runs)
            seen.update(names)
            if not vectors:
                native.save(REVIEW / f"native-{at:05}.png")
            ref = Image.open(REVIEW / f"kit-{at:05}.png").convert("RGB")
            raw, coarse = differences(ref, native)
            bad = raw > MAE_LIMIT or coarse > COARSE_LIMIT
            label = f"{at / 100:06.2f}s   {row['caption']}    Kit   /   NTM    RGB {raw:.2f}   4x {coarse:.2f}"
            rows.append((at, row, raw, coarse, bad))
            if not vectors:
                group.append((label, ref, native, bad))
                if len(group) == 12 or len(rows) == len(frames):
                    save_pair(REPORT / f"compare_kit_{(len(rows) - 1) // 12 + 1:02}.png", group)
                    group = []
            if not tick:
                continue
        elif tick:
            vm.reg[:48] = tick[0]
            vm.ext = {sdk.EXT_IND_REVERSE: tick[1]}
            vm.advance()
        else:
            continue
        assert len(tick[2]) == len(SLOTS)
        for name, i in SLOTS.items():
            err = abs(vm.state[i] - tick[2][i])
            if name in ("run", "secs", "flash"):
                period = {"run": 1, "secs": 86400, "flash": 0.84}[name]
                err = min(err, abs(period - err))
            if err > 0.0001 and len(wrong) < 12:
                wrong.append((step, name, vm.state[i], tick[2][i]))
            maximum[name] = max(maximum[name], err)
    assert len(rows) == len(frames)
    print("VM", len(rows), "samples", len(trace), "updates", dict(seen))
    print("drift", sorted(maximum.items(), key=lambda p: -p[1])[:6], wrong[:5])
    print(
        "peak",
        sorted([(round(a, 2), round(b, 2), at) for at, r, a, b, flag in rows], reverse=True)[:10],
        flush=True,
    )
    flagged = [t / 100 for t, r, a, b, flag in rows if flag]
    print("check", len(flagged), flagged[:25])
    report = [
        f"Package SHA256  {hashlib.sha256(BINARY.read_bytes()).hexdigest()}",
        f"Timeline {max(map(int, trace)) / 60:.0f} s @ 60 Hz   Engine {len(trace)} steps   Samples {len(rows)}",
        f"Peak slot difference (cyclic phases wrapped)  {max(maximum.values()):.8g}",
        f"Review if RGB MAE > {MAE_LIMIT} or 4x MAE > {COARSE_LIMIT}   Flagged {len(flagged)}",
        f"Peak Kit estimate  {max(r['screens'] for r in frames.values()):.3f} screens   {max(r['fuel'] for r in frames.values())} instructions",
        "",
        "Peak executed NTM instructions over sampled frames, per program",
        "   ".join(f"{pid}={value}" for pid, value in sorted(vm.peak.items())),
        "",
        "Time(s)  RGB MAE  4x MAE   screens   Kit estimate   stage   pass   program(s)",
    ]
    for at, r, a, b, flag in rows:
        report.append(
            f"{at / 100:7.2f}  {a:7.3f} {b:7.3f}   {r['screens']:7.3f}   {r['fuel']:12d}   {int(r['E'].get('stage', 0)):5d}   {'look' if flag else 'ok':4}   {' '.join(r['names'])}"
        )
    if vectors:
        report.insert(1, "SDK VM with Skia coverage for vector edges. Not a device capture.")
    name = "comparison_vectors.txt" if vectors else "comparison.txt"
    (REPORT / name).write_text("\n".join(report) + "\n", encoding="utf-8")
    assert not wrong, wrong
    assert max(r["screens"] for r in frames.values()) <= 8
    assert max(r["fuel"] for r in frames.values()) <= 12000


if __name__ == "__main__":
    main()
