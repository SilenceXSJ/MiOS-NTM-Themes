# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
"""Compare the original Swift host with matching events in the package VM."""

import hashlib

from dashboard import BINARY, DASHBOARD, REPORT, ROOT, SLOTS, THEME, Meter
from design import GEARS
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageStat
from preview import SOURCE_TIME
from swift_reference import SHIFT_FRAMES

SELECT = {2: 28, 3: 28, 4: 16, 5: 9, 6: 20}
REFERENCE = ROOT / "build/reference-shifts"


def main():
    data = BINARY.read_bytes()
    result = [
        "Package SHA256  " + hashlib.sha256(data).hexdigest(),
        "NinebotDash Swift 1.0.4 and MiOS SDK, 854x480, 48 km/h, 1850 W, SOC 86%.",
        "Four input ticks on the source gear. Tick 0 changes the gear. Each tick is 1/60 s.",
        "RGB mean absolute error (0..255) over the full frame, including layout and host differences.",
        "This is descriptive. A similar mean brightness cannot prove transition fidelity.",
        "",
        "From  To   Tick    Phase    RGB MAE",
    ]
    sheet = Image.new("RGB", (1728, len(GEARS) * 522), "#080E16")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.truetype(str(THEME / "fonts/SyncSansBold.ttf"), 19)
    for row, (gear, code) in enumerate(GEARS.items()):
        vm = Meter()
        prior = gear - 1 if gear > 2 else 6
        vm.state[SLOTS["secs"]] = SOURCE_TIME - 5 / 60
        for _ in range(4):
            vm.step(dict(DASHBOARD, gear_id=prior))
        controls = dict(DASHBOARD, gear_id=gear)
        for tick in range(max(SHIFT_FRAMES) + 1):
            if tick not in SHIFT_FRAMES:
                vm.step(controls)
                continue
            current = vm.render_frame(controls, dt_s=1 / 60).convert("RGB")
            with Image.open(REFERENCE / f"{code}-{tick:02}.png") as reference:
                swift = reference.convert("RGB")
            assert swift.size == current.size == (854, 480)
            assert vm.value("source") == prior and vm.value("target") == gear
            assert abs(vm.value("shift") - min(1, (tick + 1) / (60 * 1.18))) < 1e-5
            delta = ImageStat.Stat(ImageChops.difference(current, swift))
            mae = sum(delta.mean) / 3
            result.append(f"{GEARS[prior]:<6}{code:<5}{tick:4}  {vm.value('shift'):7.4f}    {mae:7.3f}")
            if tick != SELECT[gear]:
                continue
            y = row * 522
            for x, label, image in (
                (0, "NinebotDash   /   Swift", swift),
                (874, "MiOS   /   NTM1 SDK", current),
            ):
                draw.text((x + 14, y + 9), f"{GEARS[prior]}  >  {code}", font=font, fill="#71F9CB")
                draw.text((x + 135, y + 9), label, font=font, fill="#E1EAF8")
                draw.text((x + 645, y + 9), f"T + {tick / 60:.3f} s", font=font, fill="#A4B8CD")
                sheet.paste(image, (x, y + 42))
    assert data == BINARY.read_bytes()
    REPORT.mkdir(exist_ok=True)
    (REPORT / "swift_shifts.txt").write_text("\n".join(result) + "\n")
    sheet.save(REPORT / "compare_shifts.png")
    print(len(GEARS) * len(SHIFT_FRAMES), "matched Swift/NTM samples")


if __name__ == "__main__":
    main()
