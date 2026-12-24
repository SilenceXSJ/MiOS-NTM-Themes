# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Real package execution. No vehicle, Bluetooth or persistent setting writes."""

import hashlib
import math
import shutil
import struct
import subprocess
import sys

import pytest
from build_xsj_eva_sync import MIN_FREE, bake, compile_ntm, report, scenes_for
from check_art import check
from dashboard import BINARY, DASHBOARD, MODALS, ROOT, SLOTS, THEME, Meter, NtmPackage, sdk
from design import GEARS, TIMINGS, tokens
from original import CODES, DECK, FOOT, POCKET, PREFERRED, RECTS, SWIFT, WX
from PIL import ImageChops
from preview import render


@pytest.fixture(scope="session")
def package():
    return NtmPackage(BINARY.read_bytes())


def test_metadata_and_budget(package):
    assert list((ROOT / "themes").rglob("*.ntm")) == [BINARY]
    assert len(package.blob) <= sdk.NTM_MAX_FILE_BYTES - MIN_FREE
    assert (package.canvas_w, package.canvas_h) == (854, 480)
    assert set(package.progs) == set(range(11))
    assert max(n for pc, n in package.progs.values()) <= 12000
    # Straight-line leaves are forward-only and cannot call another leaf.
    assert any(op[0] == sdk.NOP_CALL for op in package.code)
    # The theme permits only bounded counter loops. The counter is private, the last
    # iteration skips the back edge, and targets are relative to their program.
    for start, count in package.progs.values():
        ops = package.code[start : start + count]
        for pc, (op, *_, target) in enumerate(ops):
            if op == sdk.NOP_CALL:
                assert pc < target < count
                end = next(i for i in range(target, count) if ops[i][0] == sdk.NOP_RET)
                assert end > target
                assert not any(
                    row[0]
                    in (
                        sdk.NOP_CALL,
                        sdk.NOP_JMP,
                        sdk.NOP_CMP_SKIP,
                        sdk.NOP_STATE_STORE,
                        sdk.NOP_APPROACH,
                    )
                    for row in ops[target:end]
                )
            if op != sdk.NOP_JMP:
                continue
            assert 1 <= target <= pc - 2
            _, counter, _, _, _, _, _ = ops[target - 1]
            assert counter in range(59, 62)
            assert ops[target - 1][:4] == (sdk.NOP_SET_IMM, counter, 0, 0)
            first = ops[target - 1][4]
            assert first >= 0 and int(first) == first
            assert ops[pc - 2][:5] == (sdk.NOP_ADD, counter, counter, 62, 1)
            check = ops[pc - 1]
            assert check[:4] == (sdk.NOP_CMP_SKIP, counter, 64, 0)
            assert check[-1] == 1 and first < check[4] <= 256 and int(check[4]) == check[4]
            assert all(
                q[1] != counter
                for q in ops[target : pc - 2]
                if q[0]
                in (
                    sdk.NOP_SET_IMM,
                    sdk.NOP_MOV,
                    sdk.NOP_ADD,
                    sdk.NOP_SUB,
                    sdk.NOP_MUL,
                    sdk.NOP_DIV_SAFE,
                    sdk.NOP_CLAMP,
                    sdk.NOP_SIN,
                    sdk.NOP_STATE_LOAD,
                    sdk.NOP_LERP,
                    sdk.NOP_MATH_EX,
                )
            )
    assert len(package.sprites) <= 64 and len(package.fonts) <= 8
    assert len(SLOTS) <= 32 and len(package.palette) <= 128
    assert package.flags == sdk.NTM_FLAGS_ALL | sdk.NTM_FLAG_HAS_POPUP
    assert len(list((THEME / "assets/src").glob("*.png"))) == 18
    assert len(list((THEME / "assets/artwork").glob("*.svg"))) == 5


def test_original_canvas():
    assert DECK.w == pytest.approx(854 * 0.318)
    assert POCKET.w == pytest.approx(854 * 0.229)
    assert FOOT == 418 and PREFERRED == pytest.approx(427 + 60 * WX)
    assert CODES == tuple(GEARS.values()) == ("E", "D", "S", "X1", "X2")
    assert list(GEARS) == [2, 3, 4, 5, 6]
    assert TIMINGS["SHIFT"] == 1.18 and "evaPortraitRect" in SWIFT
    for r in RECTS.values():
        assert DECK.x + DECK.w < r.x < r.x + r.w < POCKET.x


def test_e_track_matches_swift_parameters():
    from original import ECO_ALPHAS, ECO_DEPTH, ECO_INSET, ECO_LINE, ECO_STOP, ECO_TICKS, ECO_TRACK

    box = ECO_TRACK
    assert box.x == pytest.approx(POCKET.x + POCKET.w * 0.03)
    assert box.y == pytest.approx(POCKET.y + POCKET.h * 0.885)
    assert box.x + box.w == pytest.approx(POCKET.x + POCKET.w)
    assert box.h == pytest.approx(POCKET.h * 0.105)
    assert (ECO_TICKS, ECO_DEPTH, ECO_LINE) == (5, 0.86, 1.5)
    assert ECO_INSET == pytest.approx(2.4)
    assert (ECO_ALPHAS, ECO_STOP) == ((0.42, 0.90), 0.84)


def test_e_empty_has_square_glass_and_five_fixed_marks(package):
    from original import ECO_TRACK

    image = render(package, 2, bat_pct=0)
    for x in (640, 829):
        for y in (391, 398, 404):
            assert image.getpixel((x, y))[1] > 140
    # A 1.5 px stroke can straddle two columns. Check centres, not leftmost pixels.
    expected = [ECO_TRACK.x + ECO_TRACK.w * i / 6 for i in range(1, 6)]
    for y in (393, 398, 401):
        marks = [x for x in range(642, 828) if image.getpixel((x, y))[1] > 100]
        starts = [x for x in marks if x - 1 not in marks]
        ends = [x + 1 for x in marks if x + 1 not in marks]
        centres = [(a + b) / 2 for a, b in zip(starts, ends, strict=True)]
        assert centres == pytest.approx(expected, abs=0.5)


@pytest.mark.parametrize("level", [1, 17, 25, 50, 86, 99, 100])
def test_e_fill_tracks_percent_without_reaching_frame(package, level):
    from original import ECO_INSET, ECO_TRACK

    def bar(percent):
        return render(package, 2, bat_pct=percent).crop((639, 390, 831, 406))

    empty, filled = bar(0), bar(level)
    bounds = ImageChops.difference(empty, filled).getbbox()
    assert bounds and bounds[0] == 3 and bounds[1:4:2] == (3, 12)
    end = ECO_TRACK.x + ECO_INSET + (ECO_TRACK.w - 2 * ECO_INSET) * level / 100
    assert abs((639 + bounds[2]) - end) <= 1
    if level >= 17:
        # Fully covered pixels just short of the trailing edge turn green, never white.
        r, g, b = filled.getpixel((math.floor(end) - 640, 8))
        assert g > 220 and g - b > 65 and r < 60


def test_e_gradient_is_tied_to_the_filled_width(package):
    full = render(package, 2, bat_pct=100)
    half = render(package, 2, bat_pct=50)
    assert full.getpixel((643, 398))[1] < full.getpixel((720, 398))[1] < full.getpixel((796, 398))[1]
    assert full.getpixel((796, 398))[2] > full.getpixel((826, 398))[2]
    assert half.getpixel((730, 398))[1] > full.getpixel((730, 398))[1] + 40
    assert half.getpixel((760, 398))[1] < 80


def test_determinism():
    art = bake()
    scene = scenes_for(art, True)
    native = compile_ntm(art, tokens(art[1]), scene)
    data = native.builder.pack()
    assert max(native.fuel.values()) <= 12000
    assert native.fuel[sdk.PROG_COCKPIT] > 0
    assert data == BINARY.read_bytes()
    assert (THEME / "report/budget.txt").read_text(encoding="utf-8") == report(native, data, art)
    assert hashlib.sha256(data).hexdigest() in report(native, data, art)


def test_size_report_reconciles_packed_sections_and_portraits(package):
    # Check the bytes in the SDK's actual sprite directory, independent of
    # the packer's cost estimates for the unmerged source layers.
    raw = package.blob
    header = struct.unpack_from("<IHHIIIHHI20s32sIHHIIIIIIHHIII", raw)
    count, offset = header[13:15]
    entries = [struct.unpack_from("<HHBBHII", raw, offset + i * 16) for i in range(count)]
    budget = (THEME / "report/budget.txt").read_text()
    packed = budget.split("Packed section", 1)[1].split("Portraits by scene", 1)[0]
    values = {
        row.rsplit(None, 2)[0]: int(row.rsplit(None, 2)[1])
        for row in packed.splitlines()[1:]
        if row.strip()
    }
    assert values.pop("Total") == sum(values.values()) == len(raw)
    assert values["Instructions"] == len(package.code) * 16
    assert entries[-1][:2] == (95, 19 * len(GEARS))
    assert entries[-1][-1] == values["Nameplates"]
    assert sum(entry[-1] for entry in entries[:-1]) == values["Portraits"]
    lines = budget.split("Portraits by scene", 1)[1].splitlines()[1 : 1 + len(GEARS)]
    assert [line.split()[0] for line in lines] == list(GEARS.values())
    assert sum(int(line.split()[1]) for line in lines) == count - 1
    assert sum(int(line.split()[2]) for line in lines) == values["Portraits"]


def test_crc_rejects_damaged_copy():
    blob = bytearray(BINARY.read_bytes())
    blob[-16] ^= 1
    with pytest.raises(ValueError, match="CRC"):
        sdk.validate_ntm(bytes(blob))


def test_decoded_art():
    check()


@pytest.mark.parametrize("gear", range(1, 7))
def test_first_frame_no_spurious_shift(package, gear):
    vm = Meter(package)
    vm.step(dict(DASHBOARD, gear_id=gear))
    assert vm.value("stage") == vm.value("target") == vm.value("gearLabel") == (2 if gear == 1 else gear)
    assert vm.value("shift") == 1 and vm.value("paint") == 0
    assert vm.value("speedFrac") == pytest.approx(0.6)
    assert vm.value("demand") == pytest.approx(1850 / 4000)


@pytest.mark.parametrize(
    "gear,raw,label",
    [(3, 1, 7), (3, 6, 8), (4, 2, 9), (4, 9, 9), (4, 0, 4), (3, 0, 3), (6, 1, 6), (0, 0, -1)],
)
def test_optional_oem_names_without_extra_themes(package, gear, raw, label):
    vm = Meter(package)
    vm.raw = raw
    vm.step(dict(DASHBOARD, gear_id=gear))
    assert vm.value("gearLabel") == label
    assert vm.value("stage") == (gear or 2)


def test_park_hill_and_persistent_reverse(package):
    vm = Meter(package)
    vm.step({})
    assert vm.reg[32] == 232 and vm.value("gearLabel") == 0 and vm.value("menu") == 1
    vm.step(dict(hill_hold=1))
    assert vm.reg[32] == 1 and vm.value("gearLabel") == 10 and vm.value("stage") == 2
    for _ in range(220):
        vm.step(dict(ready=1, gear_id=4, ind_reverse=1, nitro_act=1))
    assert vm.value("gearLabel") == 11 and vm.value("burst") == 0
    vm.step(dict(ready=1, gear_id=4, ind_reverse=0, popup_src=2, popup_id=200))
    assert vm.value("gearLabel") == 4 and vm.value("stage") == 4


def test_a_input_during_e_reveal_never_restarts_it(package):
    actual, reference = Meter(package), Meter(package)
    for tick in range(76):
        gear = 6 if tick < 4 else 1 + tick % 2
        data = dict(DASHBOARD, gear_id=gear)
        normal = dict(data, gear_id=6 if tick < 4 else 2)
        if tick in (0, 4, 20, 32, 33, 40, 74, 75):
            got = actual.render_frame(data, dt_s=1 / 60)
            expected = reference.render_frame(normal, dt_s=1 / 60)
            assert got.tobytes() == expected.tobytes(), tick
        else:
            actual.step(data)
            reference.step(normal)
        assert list(actual.state) == list(reference.state), tick
        if tick >= 4:
            assert actual.value("shift") == pytest.approx(min(1, (tick - 3) / 70.8))
            assert actual.value("gearLabel") == 2


@pytest.mark.parametrize("modal", [None, *MODALS])
def test_a_equals_e_in_cockpit_and_menus(package, modal):
    a, e = Meter(package), Meter(package)
    for gear in (1, 2, 1):
        raw = dict(DASHBOARD, gear_id=gear)
        fb = a.render_frame(raw, modal_prog=modal)
        ref = e.render_frame(dict(raw, gear_id=2), modal_prog=modal)
        assert fb.tobytes() == ref.tobytes()
        assert a.value("stage") == a.value("gearLabel") == 2
        assert a.value("shift") == 1 and a.value("paint") == 0


def test_interrupted_direction_and_mask_switch(package):
    vm = Meter(package)
    vm.step(dict(DASHBOARD, gear_id=1))
    for _ in range(11):
        vm.step(dict(DASHBOARD, gear_id=5))
    assert vm.value("source") == 2 and vm.value("stage") == 5
    assert vm.value("paint") == 1 and vm.value("base") == 2
    vm.step(dict(DASHBOARD, gear_id=2))
    assert vm.value("direction") == -1 and vm.value("source") == 5
    assert vm.value("shift") == pytest.approx(1 / (60 * 1.18))
    assert vm.value("paint") == 0 and vm.value("base") == 5
    seen = set()
    for _ in range(90):
        vm.step(dict(DASHBOARD, gear_id=2))
        seen.add(vm.value("stage"))
    assert seen == {5, 2}
    assert vm.value("stage") == 2 and vm.value("shift") == 1 and vm.value("paint") == 0


def test_accel_retrigger_and_regen_hysteresis(package):
    vm = Meter(package)
    full = dict(DASHBOARD, gear_id=5, nitro_act=1)
    for _ in range(10):
        vm.step(full)
    assert vm.value("burst") > 0.99
    for _ in range(12):
        vm.step(dict(full, nitro_act=0))
    prev = vm.value("burst")
    vm.step(full)
    assert 0.5 < prev < vm.value("burst") < 0.9
    for watts, flag in [(-64, 1), (-43, 1), (-26, 0), (-55, 0), (-200, 1)]:
        vm.step(dict(full, power_w=watts))
        assert vm.value("regen") == flag
    for _ in range(36):
        vm.step(dict(full, nitro_act=0, power_w=0))
    assert vm.value("returnMix") == vm.value("burst") == 0


def test_steady_turn_switch_starts_immediately(package):
    vm = Meter(package)
    vm.step({})
    for key, state in [("turn_l", "left"), ("turn_r", "right"), ("hazard", "hazard")]:
        vm.step({key: 1}, 0.01)
        assert vm.value("flash") == 0 and vm.value(state) == pytest.approx(1)
        for _ in range(85):
            vm.step({key: 1}, 0.01)
        assert vm.value("flash") == pytest.approx(0.01, abs=1e-6)
    for _ in range(28):
        vm.step({}, 0.01)
    assert vm.value("left") == vm.value("right") == vm.value("hazard") == 0


def test_menu_interrupt_and_phase(package):
    vm = Meter(package)
    vm.step({}, dock_cursor=0)
    vm.step({}, dock_cursor=5)
    first = vm.value("pos")
    vm.step({}, dock_cursor=2)
    assert vm.value("start") == first
    for _ in range(25):
        vm.step({}, dock_cursor=2)
    assert vm.value("pos") == 2
    vm.state[SLOTS["secs"]] = 86399.99
    vm.step(dict(DASHBOARD, gear_id=6))
    assert 0 <= vm.value("secs") < 0.02 and all(math.isfinite(a) for a in vm.state)


@pytest.mark.parametrize("pid", MODALS)
def test_powered_charge_keeps_all_menu_actions(package, pid):
    vm = Meter(package)
    vm.render_frame(
        dict(charging=1, charge_rem_min=116, bat1_pct=78, bat2_pct=75),
        modal_prog=pid,
        standby_charging=False,
    )
    assert vm.runs == [sdk.PROG_COCKPIT, pid]
    assert vm.value("gearLabel") == 0 and vm.value("plug") == 1


def test_charge_isolation_and_unplug(package):
    vm = Meter(package)
    vm.step(dict(DASHBOARD, gear_id=3))
    saved = vm.state.copy()
    sim = dict(charging=1, standby_charging=1, charge_rem_min=77, bat1_pct=77, bat2_pct=-1)
    first = vm.render_frame(sim)
    full = vm.render_frame(dict(sim, bat_pct=100, charge_full=1))
    assert vm.runs[-2:] == [8, 8] and vm.state == saved
    assert ImageChops.difference(first, full).getbbox()
    vm.render_frame({})
    assert vm.runs[-2:] == [1, 2] and vm.value("gearLabel") == 0


def test_bt_volume_and_navigation_modes(package):
    vm = Meter(package)
    vm.step(dict(music_conn=1, music_vol_dir=1, music_vol_seq=1))
    assert vm.music_vol_rem > 0
    vm.step(dict(music_conn=0, music_vol_dir=-1, music_vol_seq=2))
    assert vm.music_vol_rem == 0
    vm.step(dict(music_conn=1, music_vol_dir=-1, music_vol_seq=3))
    assert vm.music_vol_rem > 0 and vm.music_vol_dir == -1
    for _ in range(190):
        vm.step(dict(music_conn=1, music_vol_seq=3))
    assert vm.music_vol_rem == 0
    vm.ext = {sdk.EXT_NAVI_VIDEO_BG: 1, sdk.EXT_NAVI_ACTIVE: 1}
    bg = vm.render_frame(dict(DASHBOARD, gear_id=2), dock_cursor=1, modal_prog=7)
    assert bg.crop((20, 70, 830, 380)).getextrema()[0][1] < 20
    assert bg.crop((0, 422, 854, 480)).getextrema()[1][1] > 160


def test_weather_and_popup(package):
    vm = Meter(package)
    images = []
    for valid, sign, night, warn in [(1, 1, 0, 0), (1, 1, 1, 0), (1, 8, 0, 1), (0, 0, 0, 0)]:
        pic = vm.render_frame(
            dict(
                DASHBOARD,
                gear_id=3,
                ind_weather_valid=valid,
                weather_sign=sign,
                weather_night=night,
                weather_warn=warn,
            )
        )
        images.append(pic.crop((496, 428, 600, 467)).tobytes())
    assert len(set(images)) == 4
    for level, src in [(0, 7), (0, 6), (1, 4), (2, 2)]:
        pic = vm.render_frame(
            dict(
                DASHBOARD,
                gear_id=3,
                popup_active=1,
                popup_mix=1,
                popup_level=level,
                popup_src=src,
                popup_title="系统提示",
                popup_text="检查车辆状态",
            )
        )
        assert vm.runs[-1] == sdk.PROG_POPUP
        assert pic.crop((82, 142, 275, 239)).getextrema()[0][1] > 230


def test_boot_transfers_to_cockpit(package):
    vm = Meter(package)
    vm.boot_active = 1
    vm.boot_time = 2.65
    late = vm.render_frame({}, dt_s=0.05)
    assert vm.runs == [0] and late.crop((300, 90, 600, 414)).getextrema()[0][1] > 225
    vm.render_frame({}, dt_s=0.12)
    assert vm.runs[-2:] == [1, 2]


def test_all_static_strings_have_glyphs(package):
    from fontTools.ttLib import TTFont

    han = TTFont(THEME / "fonts/SyncHan.ttf").getBestCmap()
    latin = TTFont(THEME / "fonts/SyncSansBold.ttf").getBestCmap()
    for face in package.fonts:
        for cp in face["glyphs"]:
            assert cp in (han if cp >= 0x2E80 or chr(cp) in "→—·" else latin), chr(cp)
    for op, f, _, _, _, _, offset in package.code:
        if op == sdk.NOP_A8_TEXT:
            text = package.get_str(offset)
            assert all(ord(c) in package.fonts[f]["glyphs"] for c in text), text


def test_kit_and_package_polygon_vertices_agree_in_draw_order(package):
    import json
    import re
    import struct

    tokens = (THEME / "tokens.js").read_text(encoding="utf-8")
    polygons = json.loads(tokens.split("const THEME_SPEC=", 1)[1].rstrip(";\n"))["polys"]
    script = (THEME / "prototype.js").read_text(encoding="utf-8")
    names = re.findall(r'K\.poly\("(p\d+)"', script)
    assert len(names) == script.count("K.poly(")
    assert set(names) == set(polygons)
    # Compare in source order after inline expansion, including every
    # reference to each shared instruction sequence.
    packed = []
    # The startup and cockpit entries reference the same scene definition.
    assert package.progs[sdk.PROG_BOOT] == package.progs[sdk.PROG_COCKPIT]
    for start, count in dict.fromkeys(package.progs.values()):
        ops = package.code[start : start + count]
        for op, *_, n in ops:
            if op == sdk.NOP_RET:
                break
            if op == sdk.NOP_CALL:
                for tag, *_, value in ops[n:]:
                    if tag == sdk.NOP_RET:
                        break
                    if tag == sdk.NOP_POLY:
                        packed.append(value)
            elif op == sdk.NOP_POLY:
                packed.append(n)
    for name, value in zip(names, packed, strict=True):
        offset, length = value & 0xFFFFFF, value >> 24
        points = [
            [v / 16 for v in struct.unpack_from("<hh", package.alpha_pool, offset + i * 4)]
            for i in range(length)
        ]
        assert polygons[name] == points


def test_sdk_preview_has_host_chinese_font():
    import ast

    import ntm_preview
    from fontTools.ttLib import TTFont

    source = (ROOT / "sdk/tools/ntm_preview.py").read_text(encoding="utf-8")
    with TTFont(ntm_preview.sdk.FONT_NOTO_SANS) as font:
        chars = font.getBestCmap()
        missing = {
            c
            for tok in ast.walk(ast.parse(source))
            if isinstance(tok, ast.Constant) and isinstance(tok.value, str)
            for c in tok.value
            if 0x4E00 <= ord(c) <= 0x9FFF and ord(c) not in chars
        }
        assert not missing, sorted(missing)


def test_unmodified_source_assets():
    assets = THEME / "assets"
    records = (assets / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
    original = {record.split("  ", 1)[1]: record[:64] for record in records}
    assert len(original) == 25
    for path, checksum in original.items():
        assert hashlib.sha256((assets / path).read_bytes()).hexdigest() == checksum, path


def test_build_without_gallery_or_reference_bitmaps(tmp_path):
    # Compile in a clean process with no PNG, JPEG, gallery, report or previous package.
    work = tmp_path / "themes" / THEME.name
    work.mkdir(parents=True)
    for folder in (
        "shared",
        "sdk/tools",
        f"themes/{THEME.name}/fonts",
        f"themes/{THEME.name}/assets/artwork",
    ):
        shutil.copytree(ROOT / folder, tmp_path / folder, ignore=shutil.ignore_patterns("__pycache__"))
    for file in THEME.glob("*.py"):
        shutil.copyfile(file, work / file.name)
    shutil.copyfile(THEME / "assets/EVATheme.swift", work / "assets/EVATheme.swift")
    assert not any(file.suffix.lower() in {".jpg", ".png", ".ntm"} for file in tmp_path.rglob("*"))
    proc = subprocess.run(
        [sys.executable, "-I", str(work / "build_xsj_eva_sync.py")],
        check=True,
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )
    assert (work / BINARY.name).read_bytes() == BINARY.read_bytes(), proc.stdout
    for name in ("prototype.js", "tokens.js"):
        assert (work / name).read_bytes() == (THEME / name).read_bytes(), name


def test_full_impact_only_changes_code_budget():
    art = bake()
    option = compile_ntm(art, tokens(art[1]), scenes_for(art, False))
    blob = option.builder.pack()
    expected = NtmPackage(BINARY.read_bytes())
    candidate = NtmPackage(blob)
    # The optional reveal can add instructions only. Asset pools are shared.
    extra = len(candidate.code) - len(expected.code)
    assert extra > 0 and len(blob) - len(expected.blob) == 16 * extra
    assert candidate.alpha_pool == expected.alpha_pool
    assert len(expected.blob) <= sdk.NTM_MAX_FILE_BYTES - MIN_FREE
    # Only the installed, settled cracks must pass the author's reserve.
    # The full-impact measurement must stay under the VM's hard limits.
    assert len(blob) <= sdk.NTM_MAX_FILE_BYTES
    assert max(option.fuel.values()) < sdk.NTM_VM_FUEL
    for a, b in zip(candidate.sprites, expected.sprites, strict=True):
        assert a["img"].tobytes() == b["img"].tobytes()


def test_expanding_shared_code_restores_full_instruction_stream(package, monkeypatch):
    # Inline each CALL from the shipped bytes, rebase both kinds of branch,
    # and compare the entire stream to an unfactored build. Never install it.
    from shared import native as backend

    monkeypatch.setattr(backend, "factor", lambda *_: set())
    art = bake()
    raw = compile_ntm(art, tokens(art[1]), scenes_for(art, True))
    pid = sdk.PROG_COCKPIT
    offset, size = package.progs[pid]
    body = package.code[offset : offset + size]
    expanded = []
    positions = {}
    for pc, ins in enumerate(body):
        positions[pc] = len(expanded)
        if ins[0] == sdk.NOP_CALL:
            for j in range(ins[-1], size):
                if body[j][0] == sdk.NOP_RET:
                    break
                expanded.append(body[j])
        else:
            expanded.append(ins)
            if ins[0] == sdk.NOP_RET:
                break
    for pc, pos in positions.items():
        ins = body[pc]
        if ins[0] == sdk.NOP_JMP:
            expanded[pos] = (*ins[:-1], positions[ins[-1]])
        if ins[0] == sdk.NOP_CMP_SKIP:
            expanded[pos] = (*ins[:-1], positions[pc + 1 + ins[-1]] - pos - 1)
    # Inspect the raw program in memory. It would exceed the file size limit
    # before shared instructions are extracted. Round operands as NTM1 does.
    at, count = next((at, n) for program, at, n in raw.builder.progs if program == pid)
    word = struct.Struct("<BBBBffI")
    assert len(expanded) == count > size
    for pc, (got, expected) in enumerate(zip(expanded, raw.builder.ops[at : at + count], strict=True)):
        assert word.pack(*got) == word.pack(*expected), pc
