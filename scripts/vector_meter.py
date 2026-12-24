# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Optional subpixel vector rasterization for the local NTM simulator.

The SDK owns VM execution, clipping, telemetry, layers, fonts and bitmaps.
Its Pillow preview rounds pen widths and tessellates arcs. This adapter uses
Skia to turn only the VM's emitted vector geometry into 8-bit coverage masks.
The canvas stays 854 x 480. It is a preview, not firmware capture.
"""

import math
from copy import copy

import numpy as np
import skia
from dashboard import CountedCode, Meter, sdk
from PIL import Image

CAPS = (skia.Paint.kButt_Cap, skia.Paint.kRound_Cap, skia.Paint.kSquare_Cap, skia.Paint.kRound_Cap)


class DrawingCode(CountedCode):
    """Observe caps the SDK reads but omits from its polyline callback."""

    last = None

    def __getitem__(self, index):
        instruction = super().__getitem__(index)
        if isinstance(index, int):
            self.last = instruction
        return instruction

    def cap(self):
        if self.last and self.last[0] == sdk.NOP_LINE:
            return CAPS[self.last[2] & 3]
        if self.last and self.last[0] == sdk.NOP_PATH:
            return CAPS[(self.last[6] >> 1) & 3]
        if self.last and self.last[0] == sdk.NOP_POLY and self.last[2] & 3 == 3:
            return skia.Paint.kButt_Cap
        return skia.Paint.kRound_Cap


def paint_shape(fb, shape, color, width=0, cap=skia.Paint.kRound_Cap):
    """Blend coverage in a tight box in the same z-order as the SDK."""
    if not color or color[3] <= 2:
        return
    box = shape.getBounds()
    pad = (width / 2) + 1
    x0, y0 = max(0, math.floor(box.left() - pad)), max(0, math.floor(box.top() - pad))
    x1, y1 = min(fb.width, math.ceil(box.right() + pad)), min(fb.height, math.ceil(box.bottom() + pad))
    if x1 <= x0 or y1 <= y0:
        return
    w, h = x1 - x0, y1 - y0
    pixels = np.zeros((h, w), dtype=np.uint8)
    surface = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(w, h), pixels, w)
    canvas = surface.getCanvas()
    canvas.translate(-x0, -y0)
    pen = skia.Paint(AntiAlias=True, Color=skia.ColorWHITE)
    pen.setAlpha(color[3])
    if width > 0:
        pen.setStyle(skia.Paint.kStroke_Style)
        pen.setStrokeWidth(width)
        pen.setStrokeJoin(skia.Paint.kRound_Join)
        pen.setStrokeCap(cap)
    canvas.drawPath(shape, pen)
    fb.paste(color[:3], (x0, y0, x1, y1), Image.fromarray(pixels))


class VectorMeter(Meter):
    """Leave the author's renderer available for a same-package comparison."""

    smooth = True

    def __init__(self, pkg=None):
        super().__init__(pkg)
        # Keep the package supplied by the caller unmodified, even if the
        # same validated bytecode is being inspected by two renderers.
        self.pkg = copy(self.pkg)
        self.count_fetches()

    def count_fetches(self):
        self.pkg.code = DrawingCode(self.pkg.code)

    def _draw_polyline_rgba(self, fb, pts, col, lw, closed=False):
        if not self.smooth:
            return super()._draw_polyline_rgba(fb, pts, col, lw, closed)
        if len(pts) >= 2 and col[3] > 2:
            path = skia.Path()
            path.addPoly(pts, closed)
            paint_shape(fb, path, col, lw, self.pkg.code.cap())

    def _draw_poly_rgba(self, fb, pts, fill=None, stroke=None, lw=1.5):
        if not self.smooth:
            return super()._draw_poly_rgba(fb, pts, fill, stroke, lw)
        if len(pts) < 3:
            return
        path = skia.Path()
        path.addPoly(pts, True)
        paint_shape(fb, path, fill)
        if stroke and lw > 0.1:
            paint_shape(fb, path, stroke, lw)

    def _draw_arc_rgba(self, fb, cx, cy, rad, a0, a1, col, lw, mode):
        if not self.smooth:
            return super()._draw_arc_rgba(fb, cx, cy, rad, a0, a1, col, lw, mode)
        if rad <= 0.5 or col[3] <= 2:
            return
        path = skia.Path()
        sweep = a1 - a0
        if mode == 3 or abs(sweep) >= 360 - 1e-5:
            path.addCircle(cx, cy, rad)
        elif abs(sweep) < 0.05:
            return
        else:
            path.addArc(skia.Rect.MakeLTRB(cx - rad, cy - rad, cx + rad, cy + rad), a0, sweep)
        paint_shape(fb, path, col, 0 if mode == 3 else lw, CAPS[mode])
