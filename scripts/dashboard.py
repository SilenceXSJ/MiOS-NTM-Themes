# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Shared SDK helpers for regression tests, comparisons and the package preview."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THEME = ROOT / "themes/xsj_eva_sync"
sys.path[:0] = [str(ROOT), str(THEME), str(ROOT / "sdk/tools")]
import ntm_sdk as sdk  # noqa: E402
from design import SLOTS, SLUG  # noqa: E402
from ntm_preview import NtmPackage, NtmSimulator  # noqa: E402

REVIEW = ROOT / "build" / "review"
REPORT = THEME / "report"
BINARY = THEME / (SLUG + ".ntm")
sdk.FONT_NOTO_SANS = str(THEME / "fonts" / "SyncHan.ttf")
DASHBOARD = dict(
    speed=48,
    power_w=1850,
    peak_pwr_w=4000,
    bat_pct=86,
    bat_volt_v=79.4,
    range_km=55,
    ready=1,
    hour=19,
    minute=30,
    f_tp_temp=25,
    r_tp_temp=30,
    f_tp_bar=2.4,
    r_tp_bar=2.6,
    weather_sign=2,
    ind_weather_valid=1,
    trip_km=4.4,
    amb_temp=18,
)
MODALS = (
    sdk.PROG_MODAL_MSG,
    sdk.PROG_MODAL_NAVI,
    sdk.PROG_MODAL_PWR,
    sdk.PROG_MODAL_MUSIC,
    sdk.PROG_MODAL_TRIP,
    sdk.PROG_MODAL_SET,
)
EXTERNAL_NAMES = {v: k[4:] for k, v in vars(sdk).items() if k.startswith("EXT_") and isinstance(v, int)}
INPUTS = {
    k[3:]: v for k, v in vars(sdk).items() if k.startswith("NR_") and isinstance(v, int) and v < 48
}


class CountedCode(list):
    """Count VM instruction fetches without changing the program or its fuel."""

    reads = 0

    def __getitem__(self, item):
        if isinstance(item, int):
            self.reads += 1
        return super().__getitem__(item)


class Meter(NtmSimulator):
    def __init__(self, pkg=None):
        super().__init__(pkg or NtmPackage(BINARY.read_bytes()))
        self.ext = {}
        self.runs = []
        self.peak = {}
        self.raw = 0
        pc, length = self.pkg.progs[sdk.PROG_COCKPIT]
        # The final unconditional init store is the last update, before rendering.
        self.prefix = 1 + max(
            i for i, op in enumerate(self.pkg.code[pc : pc + length]) if op[0] == sdk.NOP_STATE_STORE
        )
        assert self.pkg.code[pc + self.prefix - 1][1] == SLOTS["init"]

    def value(self, key):
        return self.state[SLOTS[key]]

    def _read_ext_reg(self, ext_id):
        if ext_id == 199:
            return self.raw
        if ext_id in self.ext:
            return self.ext[ext_id]
        return super()._read_ext_reg(ext_id)

    def count_fetches(self):
        self.pkg.code = CountedCode(self.pkg.code)

    def exec_prog(self, fb, prog_id):
        measured = isinstance(self.pkg.code, CountedCode)
        if measured:
            self.pkg.code.reads = 0
        ok = super().exec_prog(fb, prog_id)
        if measured:
            count = self.pkg.code.reads
            self.peak[prog_id] = max(self.peak.get(prog_id, 0), count)
            assert 0 < count <= 12000, (prog_id, count)
        if not ok:
            raise AssertionError(f"Program {prog_id} missing or out of fuel")
        self.runs.append(prog_id)
        return ok

    def advance(self):
        # The SDK has no headless step. Execute the actual cockpit code up to
        # the last state write for non-sampled frames and restore its bounds.
        idx = sdk.PROG_COCKPIT
        old = self.pkg.progs[idx]
        self.pkg.progs[idx] = (old[0], self.prefix)
        try:
            self.exec_prog(None, idx)
        finally:
            self.pkg.progs[idx] = old

    def step(self, data, dt=1 / 60, **kw):
        self.populate_regs(data, dt, **kw)
        self.advance()


class Replay(Meter):
    """Supply the Kit's telemetry, dynamic text and power history to the SDK."""

    def __init__(self):
        super().__init__()
        self.dyn = {}
        self.inputs = {}

    def _resolve_dyn_text(self, src_id, idx, sub_idx):
        key = f"{src_id},{idx},{sub_idx}"
        if key in self.dyn:
            return self.dyn[key]
        return super()._resolve_dyn_text(src_id, idx, sub_idx)

    def populate_regs(self, *args, **kwargs):
        super().populate_regs(*args, **kwargs)
        for key, reg in INPUTS.items():
            if key in self.inputs:
                self.reg[reg] = self.inputs[key]

    def draw(self, row):
        r = self.inputs = row["R"]
        self.ext = {i: r[key] for i, key in EXTERNAL_NAMES.items() if key in r}
        self.dyn = row["dyn"]
        data = {k.lower(): v for k, v in r.items()}
        data.update(
            minute=r["MIN"],
            hill_hold=r["HILL_HOLD_TAG"] == 1,
            music_vol=r["MUSIC_VOLUME"],
            music_vol_dir=r["MUSIC_VOLUME_DIR"],
            music_vol_rem=r["MUSIC_VOLUME_REM"],
            music_vol_seq=r["MUSIC_VOLUME_SEQ"],
        )
        dt = r["DT"]
        self.boot_active = r["BOOT_ACTIVE"]
        self.boot_time = r["BOOT_TIME"] - dt
        self.pwr_curve = row["hist"]
        self.pwr_curve_head = row["head"]
        self.msg_visible = r["MSG_VISIBLE_MASK"]
        self.msg_sel = r["MSG_SEL"]
        for k in (
            "NAVI_ACTIVE",
            "NAVI_ICON",
            "NAVI_GROUP",
            "NAVI_VIDEO_BG",
            "SET_CAT",
            "SET_ROW",
            "SET_FOCUS",
            "SET_EDIT",
        ):
            setattr(self, k.lower(), r[k])
        self.runs = []
        modal = row["modal"]
        img = self.render_frame(
            data,
            dt_s=dt,
            dock_cursor=int(r["DOCK_CURSOR"]),
            menu_pop_t=r["MENU_POP_T"],
            modal_prog=MODALS[modal] if modal >= 0 and r["CARD_ANIM"] > 0 else None,
            card_anim=r["CARD_ANIM"],
            standby_charging=bool(row["standby"]),
        )
        return img
