# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
"""Title echo contours from the same installed, unmodified heavy font."""

import math
from functools import lru_cache
from pathlib import Path

from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont


class Outline(BasePen):
    def __init__(self, glyphs):
        super().__init__(glyphs)
        self.loops = []

    def _moveTo(self, p):
        self.loops.append([p])

    def _lineTo(self, p):
        self.loops[-1].append(p)

    def _qCurveToOne(self, c, b):
        a = self.loops[-1][-1]
        # Quadratic sagitta measured in font units, flatten to within 0.4 px.
        steps = max(
            1, math.ceil(math.sqrt(math.hypot(a[0] - 2 * c[0] + b[0], a[1] - 2 * c[1] + b[1]) / 32))
        )
        for j in range(1, steps + 1):
            t = j / steps
            self._lineTo(
                tuple(
                    (1 - t) ** 2 * x + 2 * t * (1 - t) * y + t * t * z
                    for x, y, z in zip(a, c, b, strict=True)
                )
            )


@lru_cache(maxsize=6)
def contours(code):
    paths = []
    with TTFont(Path(__file__).parent / "fonts" / "SyncSansHeavy.ttf") as font:
        glyphs = font.getGlyphSet()
        ids = [font.getBestCmap()[ord(c)] for c in code]
        pen = Outline(glyphs)
        x = -sum(glyphs[i].width for i in ids) * 0.5
        for idx in ids:
            pen.loops.clear()
            glyphs[idx].draw(pen)
            for loop in pen.loops:
                coords = [((x + a) * 99 * 0.974 / 2048, (745 - b) * 99 / 2048) for a, b in loop]
                if coords[-1] != coords[0]:
                    coords.append(coords[0])
                paths.extend(coords[j : j + 48] for j in range(0, len(coords) - 1, 47))
            x += glyphs[idx].width
    return paths
