# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Record the SDK-rendered package with synthetic telemetry in chronological order."""

import math
import subprocess

from dashboard import BINARY, DASHBOARD, ROOT, Meter

FPS = 30
SECONDS = 24


def telemetry(t):
    gear = 1 + sum(t >= s for s in (2.6, 5.4, 8.3, 12.0, 17.5))
    if t >= 21.5:
        gear = 3
    speed = 12 + min(t, 14) * 3.2
    if 6.65 <= t < 8.3:
        speed -= 5 * math.sin((t - 6.65) * math.pi / 1.65)
    if t > 18:
        speed -= 5.5 * (t - 18)
    load = 0.50 + 0.22 * math.sin(t * 2.2) + 0.12 * math.cos(t * 4.4)
    power = (1300, 1800, 2600, 3400, 4200, 5000)[gear - 1] * load
    if 6.65 < t < 7.48:
        power = -980 * math.sin((t - 6.65) * math.pi / 0.83)
    boost = 9.75 < t < 10.5 or 10.8 < t < 11.25 or 19.08 < t < 20.20
    if boost:
        power = 5150 + 250 * math.sin(t * 8)
    return dict(
        DASHBOARD,
        gear_id=gear,
        time_s=t,
        speed=speed,
        power_w=power,
        peak_pwr_w=5400,
        turn_l=int(3.72 < t < 5.08),
        turn_r=int(22.18 < t < 23.8),
        nitro_act=int(boost),
        trip_km=4.4 + t * 0.008,
        bat_volt_v=79.7 - power * 0.00019,
    )


def main():
    out = ROOT / "build" / "eva-six-gears.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    vm = Meter()
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-loglevel",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-s:v",
        "854x480",
        "-r",
        str(FPS),
        "-i",
        "-",
        "-an",
        "-c:v",
        "libx264",
        "-preset",
        "fast",
        "-crf",
        "14",
        "-threads",
        "4",
        "-pix_fmt",
        "yuv420p",
        "-movflags",
        "+faststart",
        "-metadata",
        "title=EVA / MiOS · NTM1 SDK playback · synthetic telemetry",
        "-metadata",
        f"comment=Source: {BINARY.name} · Unofficial preview · 2026-12-23",
        str(out),
    ]
    seen = set()
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as encoder:
        for i in range(FPS * SECONDS):
            frame = vm.render_frame(telemetry(i / FPS), dt_s=1 / FPS)
            encoder.stdin.write(frame.tobytes())
            seen.add(int(vm.value("stage")))
            if i % (FPS * 4) == 0:
                print(f"Frame {i}/{FPS * SECONDS}", flush=True)
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("ffmpeg failed")
    assert seen == set(range(1, 7))
    print(out.name, out.stat().st_size, "B")


if __name__ == "__main__":
    main()
