# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Check the 5-inch portrait packing independently of the clip planner."""

import math

import pytest
from bake import DETAILS, Patch, bake
from dashboard import BINARY, NtmPackage
from original import E_BOB, FOOT, PART_CODE, RECTS, shinji_offset, visible_height
from PIL import Image
from portrait_atlas import SHARED, draw_groups, pack


@pytest.fixture(scope="module")
def art():
    return bake()


@pytest.mark.parametrize("part,rows", [("ae", 368), ("s", 370)])
def test_bottom_crop_keeps_last_reachable_row(art, part, rows):
    w, h = art[0][part]
    assert visible_height(part, h) == rows
    y = RECTS[PART_CODE[part]].y
    offsets = []
    for step in range(601):
        phase = step / 600
        dy = E_BOB * math.sin(phase * math.tau) if part == "ae" else shinji_offset(h, phase)
        offsets.append(math.floor(dy + 0.5))
    assert min(y + rows + dy for dy in offsets) == FOOT
    assert max(p.y + p.h for p in art[2][part]) == rows
    assert all(p.x + p.w <= w for p in art[2][part])


def test_physical_atlases_draw_only_the_intended_mask(art):
    sizes, _, layers, masks = art
    pkg = NtmPackage(BINARY.read_bytes())
    decoded = {k: row["img"] for k, row in zip(masks, pkg.sprites, strict=True)}
    assert sum(len(p) for p in DETAILS.values()) == 17
    for part, planes in layers.items():
        if planes[0].rigid:
            for p in planes:
                assert decoded[p.sprite].size == p.a8.size
                assert decoded[p.sprite].tobytes() == p.a8.tobytes()
            continue
        seen = []
        for run, bounds in draw_groups(planes):
            for p in run:
                seen.append(p.ink)
                expected = Image.new("L", sizes[part])
                expected.paste(p.a8, (p.x, p.y))
                actual = Image.new("L", sizes[part])
                atlas = decoded[p.sprite]
                if bounds:
                    left, top, right, bottom = bounds
                    dx = p.dx - p.x
                    dy = p.dy - p.y
                    actual.paste(atlas.crop((left + dx, top + dy, right + dx, bottom + dy)), (left, top))
                else:
                    assert atlas.size == p.a8.size
                    actual.paste(atlas, (p.x, p.y))
                assert actual.tobytes() == expected.tobytes(), (part, p.ink)
        assert seen == [p.ink for p in planes]


def test_overlapping_atlas_placements_are_rejected(monkeypatch):
    patches = [
        Patch("ae", "rgb_" + rgb, 0, 0, Image.new("L", (3, 3), 255)) for rgb in ("ffffff", "0000ff")
    ]
    monkeypatch.setitem(SHARED, "ae", ((("ffffff", 0, 0), ("0000ff", 2, 2)),))
    with pytest.raises(ValueError, match="Overlapping"):
        pack({"ae": patches})


def test_worst_portrait_area_stays_within_pre_optimisation_peak(art):
    # Include the full sprite on every use, even for a tiny clipped subregion.
    by_scene = {}
    for part, planes in art[2].items():
        code = PART_CODE[part]
        for p in planes:
            atlas = art[3][p.sprite][0]
            by_scene[code] = by_scene.get(code, 0) + atlas.width * atlas.height
    assert max(by_scene.values()) <= 1_465_668
