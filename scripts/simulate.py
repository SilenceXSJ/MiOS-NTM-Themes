# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Local interactive live preview of a validated NTM, using the author's SDK."""

import argparse
import hashlib
import io
import json
import time
import webbrowser
from collections import OrderedDict
from copy import deepcopy
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock

from dashboard import BINARY, DASHBOARD, MODALS, SLOTS, Meter, NtmPackage, sdk
from design import GEARS
from preview import SOURCE_TIME
from x1 import CAMERA_DURATION, HOLD_SEC, REARM, RESET_SEC, TRIGGER, WAVE_START

try:
    from vector_meter import VectorMeter
except ModuleNotFoundError as exc:
    if exc.name != "skia":
        raise
    VectorMeter = Meter

PAGE = Path(__file__).with_name("simulator.html")
HAS_SKIA = VectorMeter is not Meter


class Simulation:
    def __init__(self, data):
        sdk.validate_ntm(data)
        self.package = NtmPackage(data)
        self.sha = hashlib.sha256(data).hexdigest()
        self.lock = Lock()
        self.vm = VectorMeter(self.package)
        self.t = 0
        self.last = None
        self.held = False
        self.previous = None

    def render(self, opts):
        def number(name, low, high):
            value = opts[name]
            if type(value) is not int or not low <= value <= high:
                raise ValueError(name)
            return value

        smooth = HAS_SKIA and opts.get("antialias") is True
        if opts.get("redraw") and self.previous is not None:
            # Comparing renderers while paused must not tick the VM, alter
            # a transition, or accumulate a second frame on the live display.
            vm, args = self.previous
            self.held = True
            return self.draw(deepcopy(vm, {id(vm.pkg): vm.pkg}), args, smooth)
        gear = number("gear", 1, 6)
        speed = number("speed", 0, 120)
        power = number("power", -1800, 150000)
        peak = number("peak", 0, 150000) if "peak" in opts else 0
        battery = number("battery", 0, 100)
        scene = number("scene", 0, 10)
        reset = opts.get("reset")
        now = time.monotonic()
        replay = reset in ("replay", "seek")
        source = number("source", 1, 6) if replay else None
        frame = number("frame", 0, 71) if replay else None
        parked = 1 <= scene <= 4
        if reset or self.last is None:
            self.vm = VectorMeter(self.package)
            if parked:
                # A new session has no previous telemetry. Reconstruct the
                # selected driving gear through the package's own engine
                # before parking, even when replaying boot from P.
                self.vm.step(dict(DASHBOARD, gear_id=gear, speed=0, power_w=0), dt=0)
            self.vm.boot_active = int(reset == "boot")
            self.last = None
            self.t = 0
        # Always present the leading edge before accounting for time spent
        # rendering. A paused single-step is exactly one telemetry tick.
        one_tick = (
            self.last is None or self.held or opts.get("step") or self.vm.value("target") != max(2, gear)
        )
        dt = 1 / 60 if one_tick else min(max(now - self.last, 1 / 60), 0.40)
        self.held = bool(opts.get("step"))
        self.last = now
        self.t += dt
        telem = dict(
            DASHBOARD,
            time_s=self.t,
            gear_id=0 if parked else gear,
            speed=0 if parked else speed,
            power_w=0 if parked else power,
            # Explicit zero avoids the SDK's fallback to the current watts.
            peak_pwr_w=peak,
            bat_pct=battery,
            ready=int(not parked),
            hill_hold=int(scene == 2),
            charging=int(scene in (3, 4)),
            standby_charging=int(scene == 4),
            bat1_pct=battery,
            charge_rem_min=0 if battery == 100 else 75,
            has_hw_nos=1,
            nitro_act=int(bool(opts.get("boost")) and not parked),
            hazard=int(bool(opts.get("hazard"))),
            ind_reverse=int(bool(opts.get("reverse"))),
        )
        modal = MODALS[scene - 5] if scene >= 5 else None
        if reset == "reference":
            # Use the same clock and entry state as the native-width Swift
            # inspection sheet, then execute the actual package as usual.
            self.t = telem["time_s"] = SOURCE_TIME
            self.vm.state[SLOTS["secs"]] = SOURCE_TIME - dt
        elif replay:
            # Recreate the original gear event through the actual state
            # program. Seeking changes the clock, never the rendered pixels.
            prior = dict(telem, gear_id=source)
            self.vm.state[SLOTS["secs"]] = SOURCE_TIME - 5 / 60
            for _ in range(4):
                self.vm.step(prior)
            for _ in range(frame):
                self.vm.step(telem)
            self.t = telem["time_s"] = (frame + 1) / 60
        elif not self.vm.boot_active and not parked and modal is None:
            # The theme caps a single DT at 100ms. Advance the same binary
            # in substeps on slower machines so the 1.18 s phase stays in time.
            while dt > 0.10:
                interval = min(0.08, dt - 1 / 60)
                self.vm.step(telem, dt=interval)
                dt -= interval
        self.vm.runs.clear()
        args = dict(dt_s=dt, modal_prog=modal, dock_cursor=scene - 5 if modal else 2)
        command = (telem, args)
        self.previous = (deepcopy(self.vm, {id(self.vm.pkg): self.vm.pkg}), command)
        return self.draw(self.vm, command, smooth)

    def draw(self, vm, command, smooth):
        vm.smooth = smooth
        telem, kwargs = command
        fb = vm.render_frame(telem.copy(), **kwargs)
        img = io.BytesIO()
        fb.save(img, format="PNG", compress_level=1)
        stage = int(vm.value("stage"))
        current = GEARS.get(stage, "-")
        return (
            img.getvalue(),
            f"{self.t:.3f},{current},{vm.value('shift'):.4f},{'-'.join(map(str, vm.runs))}",
        )


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send_body(self, data, mime, status=None, face=None):
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        if status:
            self.send_header("X-Frame", status)
        if face is not None:
            self.send_header("X-X1-Clock", str(face))
        self.end_headers()
        try:
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_GET(self):
        if self.path == "/compare" and self.server.comparison:
            self.send_body(self.server.comparison, "text/html; charset=utf-8")
            return
        if self.path != "/":
            self.send_error(404)
            return
        self.send_body(self.server.html, "text/html; charset=utf-8")

    def do_POST(self):
        if self.path != "/frame" or self.headers.get("Content-Type") != "application/json":
            self.send_error(400)
            return
        if (
            self.headers.get("Host") != self.server.address
            or self.headers.get("Origin", self.server.url) != self.server.url
        ):
            self.send_error(403)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 1024:
                raise ValueError("payload")
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict):
                raise ValueError("input")
            # A second tab must not feed its gear changes into the first VM.
            key = data.get("display", "")
            if not isinstance(key, str) or len(key) > 48:
                raise ValueError("display")
            with self.server.preview.lock:
                sims = self.server.sims
                vm = sims.pop(key, None)
                if vm is None:
                    vm = Simulation(self.server.data)
                sims[key] = vm
                if len(sims) > 6:
                    sims.popitem(last=False)
                pixels, status = vm.render(data)
                clock = vm.vm.value("face")
        except (ValueError, KeyError, TypeError):
            self.send_error(400)
            return
        self.send_body(pixels, "image/png", status, clock)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", type=Path, default=BINARY)
    parser.add_argument("--comparison", type=Path, help="Same-time Swift and NTM frame comparison")
    parser.add_argument("--port", type=int, default=0)
    parser.add_argument("--open", action="store_true")
    args = parser.parse_args()
    data = args.package.read_bytes()
    preview = Simulation(data)
    comparison = args.comparison.read_bytes() if args.comparison else None
    if comparison and f'<meta name="ntm-sha256" content="{preview.sha}">'.encode() not in comparison:
        parser.error("Comparison and package hashes differ")
    with ThreadingHTTPServer(("127.0.0.1", args.port), Handler) as server:
        server.address = "127.0.0.1:" + str(server.server_port)
        server.url = "http://" + server.address
        server.preview = preview
        server.comparison = comparison
        server.data = data
        server.sims = OrderedDict()
        server.html = (
            PAGE.read_text(encoding="utf-8")
            .replace("@GEARS@", json.dumps(GEARS))
            .replace("@PEAK@", str(DASHBOARD["peak_pwr_w"]))
            .replace(
                "@X1@",
                json.dumps(
                    dict(
                        trigger=TRIGGER,
                        hold=HOLD_SEC,
                        launch=WAVE_START,
                        camera=CAMERA_DURATION,
                        rearm=REARM,
                        reset=RESET_SEC,
                    )
                ),
            )
            .replace("@SHA@", preview.sha)
            .replace("@SIZE@", f"{len(data):,}")
            .replace("@SMOOTH@", "checked" if HAS_SKIA else "disabled")
            .replace(
                "@COMPARE@",
                '<a href="/compare" target="_blank" rel="noopener">Swift 同帧对照 ↗</a>'
                if comparison
                else "",
            )
            .encode()
        )
        print(server.url, flush=True)
        if args.open:
            webbrowser.open(server.url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
