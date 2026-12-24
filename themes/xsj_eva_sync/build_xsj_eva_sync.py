# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Build one installable NTM plus its offline Kit review page."""

import argparse
import hashlib
import sys
from pathlib import Path

from PIL import Image, ImageFont

ROOT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT.parents[1]), str(ROOT)]
import pages  # noqa: E402
from bake import bake  # noqa: E402
from cockpit import cockpit, left_menu  # noqa: E402
from design import FONTS, LAYOUT, SLOTS, SLUG, TITLE, VERSION, boot_state, engine, tokens  # noqa: E402
from original import CODES, PART_CODE  # noqa: E402

from shared.native import Native, sdk  # noqa: E402
from shared.scene import Scene, reg  # noqa: E402
from shared.web import write_page  # noqa: E402

PROGRAMS = (
    "boot",
    "cockpit",
    "leftMenu",
    "pwr",
    "music",
    "trip",
    "msg",
    "navi",
    "charge",
    "set",
    "popup",
)
MIN_FREE = 8192


def scenes_for(art, compact):
    return {
        "engine": engine(),
        "boot": boot_state(),
        "cockpit": cockpit(art, compact),
        "leftMenu": left_menu(),
        "pwr": pages.pwr(),
        "music": pages.music(),
        "trip": pages.trip(),
        "msg": pages.msg(),
        "navi": pages.navi(),
        "charge": pages.charge(),
        "set": pages.settings(),
        "popup": pages.popup(),
    }


def add_face(builder, fid, px, width, chars, latin, cjk, ascent):
    """Rasterize once at TFT height; keep FreeType antialiasing and bearings.

    The Kit's normal mixed font helper uses 2x supersampling. Direct rasterization
    avoids the ringing of a second vertical filter and fits more of the artwork.
    Only the horizontal metric is condensed as specified in the theme tokens.
    """
    asc = ImageFont.truetype(str(latin), px)
    han = ImageFont.truetype(str(cjk), px)
    glyphs = []
    for ch in chars:
        cp = ord(ch)
        font = han if cp >= 0x2E80 or ch in "→—·" else asc
        adv = max(1, round(font.getlength(ch) * width))
        mask, (left, top) = font.getmask2(ch, mode="L", anchor="ls")
        if not mask.size[0] or not mask.size[1]:
            glyphs.append((cp, adv, 0, 0, 0, 0, b""))
            continue
        alpha = Image.frombytes("L", mask.size, bytes(mask))
        w = max(1, round(alpha.width * width))
        if w != alpha.width:
            alpha = alpha.resize((w, alpha.height), Image.Resampling.BILINEAR)
        glyphs.append((cp, adv, round(left * width), top, w, alpha.height, alpha.tobytes()))
    builder._commit_font_glyphs(fid, px + 2, ascent, glyphs, rle=True)


def compile_ntm(art, spec, scenes):
    fonts = ROOT / "fonts"
    colors = {k: v for k, v in spec["palettes"]["C1"].items() if k != "name"}
    native = Native(SLUG, TITLE, colors, art[3], SLOTS)
    b = native.builder
    # Both entry points use one complete instruction range. BOOT_ACTIVE
    # selects the input path. No jumps or calls leave the program range.
    inputs = Scene()
    with inputs.when(reg("BOOT_ACTIVE"), ">", 0.5):
        inputs.ops.extend(scenes["boot"].ops)
    with inputs.when(reg("BOOT_ACTIVE"), "<", 0.5):
        inputs.ops.extend(scenes["engine"].ops)
    native.program(sdk.PROG_COCKPIT, inputs, scenes["cockpit"])
    _, start, count = b.progs[-1]
    b.progs.insert(0, (sdk.PROG_BOOT, start, count))
    native.fuel[sdk.PROG_BOOT] = native.fuel[sdk.PROG_COCKPIT]
    for pid, name in enumerate(PROGRAMS[2:], 2):
        native.program(pid, scenes[name])
    native.font_start = len(b.alpha_pool)
    for i, (family, px, width, weight) in enumerate(FONTS):
        chars = "".join(sorted(b.used_font_chars[i]))
        numeric = family == "EvaNumber"
        font = "SyncSansHeavy.ttf" if numeric else "SyncSansBold.ttf"
        add_face(
            b, i, px, width, chars, fonts / font, fonts / "SyncHan.ttf", spec["fonts"][f"F{i}"]["ascent"]
        )
    return native


def storage(native, blob, art):
    """Account for each sprite once, even when two colour planes share an atlas."""
    b = native.builder
    counts = {key: [0, 0] for key in (*CODES, "Nameplates")}
    owners = {"plates": "Nameplates"}

    for key, parts in art[2].items():
        for p in parts:
            if owners.setdefault(p.sprite, PART_CODE[key]) != PART_CODE[key]:
                raise ValueError(f"Ambiguous atlas owner: {p.sprite}")
    for key, row in zip(art[3], b.sprites, strict=True):
        pair = counts[owners[key]]
        pair[0] += 1
        pair[1] += row[-1]
    portraits = sum(n for code, (_, n) in counts.items() if code != "Nameplates")
    sprites = portraits + counts["Nameplates"][1]
    groups = {
        "Portraits": portraits,
        "Instructions": len(b.ops) * 16,
        "Glyphs incl. padding": len(b.alpha_pool) - native.font_start,
        "Polygons incl. padding": native.font_start - sprites,
        "Nameplates": counts["Nameplates"][1],
        "Strings": len(b.str_pool),
        "Palette": len(b.palette) * 4,
    }
    groups["Header and tables"] = len(blob) - sum(groups.values())
    if groups["Header and tables"] <= 0 or set(owners) != set(art[3]):
        raise ValueError("Storage inventory disagrees with packaged resources")
    return [
        f"File usage {100 * len(blob) / sdk.NTM_MAX_FILE_BYTES:.2f}%   Reserve {MIN_FREE} B   Usable {sdk.NTM_MAX_FILE_BYTES - len(blob) - MIN_FREE} B",
        "Packed section                 bytes    % of file",
        *(f"{label:25} {n:10}    {n / len(blob):7.2%}" for label, n in groups.items()),
        f"{'Total':25} {len(blob):10}    100.00%",
        "",
        "Portraits by scene           atlases   bytes    % of file",
        *(
            f"{code:29} {slots:6} {n:8}    {n / len(blob):7.2%}"
            for code, (slots, n) in counts.items()
            if code != "Nameplates"
        ),
        "X1 includes the body, head and jaw. All five nameplates share one sprite.",
    ]


def report(native, blob, art):
    b = native.builder
    sprites = sum(row[-1] for row in b.sprites)
    return (
        "\n".join(
            [
                f"{TITLE}  v{VERSION}  {SLUG}  V1/C1",
                f"SHA256 {hashlib.sha256(blob).hexdigest()}",
                f"File {len(blob)} / {sdk.NTM_MAX_FILE_BYTES} bytes   Free {sdk.NTM_MAX_FILE_BYTES - len(blob)} bytes",
                f"Sprites {len(b.sprites)}/64 ({sprites} B)   Polygons & alignment {native.font_start - sprites} B",
                f"Glyphs {sum(len(entry[3]) for entry in b.fonts)}    Font masks incl. padding {len(b.alpha_pool) - native.font_start} B",
                f"Fonts {len(b.fonts)}/8   Palette {len(b.palette)}/128   Programs {len(b.progs)}/16",
                f"State {len(SLOTS)}/32   Code {len(b.ops)} words ({16 * len(b.ops)} B)",
                f"Strings {len(b.str_pool)} B   Palette {len(b.palette) * 4} B   Header and tables {len(blob) - len(b.alpha_pool) - 16 * len(b.ops) - len(b.str_pool) - len(b.palette) * 4} B",
                "",
                *storage(native, blob, art),
                "",
                "Program            words   bytes  worst-case ops (upper bound)",
                *[f"{PROGRAMS[i]:17} {n:6} {16 * n:7}  {native.fuel[i]:8}" for i, _, n in b.progs],
                "Boot and cockpit share the same complete instruction range. File size counts it once.",
                "",
                "Source planes   width x height    layers     A8 bytes (standalone)",
                *[
                    f"{name:15} {art[0][name][0]:4} x {art[0][name][1]:4}      {len(layers):2}        "
                    + str(
                        sum(
                            p.w * p.h if p.rigid else len(sdk.encode_a8_rle(p.a8.tobytes()))
                            for p in layers
                        )
                    )
                    for name, layers in art[2].items()
                ],
            ]
        )
        + "\n"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--measure", action="store_true", help="print sizes without writing a package")
    parser.add_argument("--full-impact", action="store_true", help="measure the progressive X1 impact")
    args = parser.parse_args()
    art = bake()
    spec = tokens(art[1])
    scenes = scenes_for(art, not args.full_impact)
    native = compile_ntm(art, spec, scenes)
    blob = native.builder.pack()
    budget = report(native, blob, art)
    print(budget, end="")
    if args.measure or args.full_impact:
        return
    sdk.validate_ntm(blob)
    if len(blob) > sdk.NTM_MAX_FILE_BYTES - MIN_FREE:
        raise SystemExit("Must reserve at least 8 KiB")
    if max(native.fuel.values()) > 12000:
        raise SystemExit("Check executed instruction budget")
    write_page(ROOT, spec, scenes, SLOTS, LAYOUT, art[3])
    (ROOT / "report").mkdir(exist_ok=True)
    (ROOT / "report/budget.txt").write_text(budget, encoding="utf-8")
    (ROOT / (SLUG + ".ntm")).write_bytes(blob)


if __name__ == "__main__":
    main()
