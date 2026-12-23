# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""E gear battery only. Port of evaPocket → evaBatteryTrack → evaReservoir."""

import math

from original import (
    ECO_ALPHAS,
    ECO_DEPTH,
    ECO_GLASS,
    ECO_INSET,
    ECO_LINE,
    ECO_MARK,
    ECO_RIM,
    ECO_STOP,
    ECO_TICKS,
    ECO_TRACK,
)

from shared.scene import clamp, floor


def spans(start, end, radius=0):
    """Split a straight edge into whole-pixel spans with identical coverage.

    NTM RECT_FILL truncates both dimensions. Compute the subpixel coverage of
    the stationary glass and the five fine divisions once at build time.
    """
    edges = (start - radius, start, start + radius, end - radius, end, end + radius)
    cuts = sorted({edge for v in edges for edge in (math.floor(v), math.ceil(v))})
    for x, stop in zip(cuts, cuts[1:]):

        def coverage(pad):
            return clamp(min(end + pad, x + 1) - max(start - pad, x))

        yield x, stop - x, coverage(0), coverage(radius), coverage(-radius)


def battery_reservoir(k, pct, ink, edge):
    # The E variant has no bevel. Fill and centred miter stroke are the same
    # colour, so their coverage can be combined before emitting any commands.
    box = ECO_TRACK
    half = ECO_LINE / 2
    for x, w, fx, ox, ix in spans(box.x, box.x + box.w, half):
        for y, h, fy, oy, iy in spans(box.y, box.y + box.h, half):
            glass = ECO_GLASS * fx * fy
            outline = ECO_RIM * (ox * oy - ix * iy)
            k.rect(x, y, w, h, ink, glass + (1 - glass) * outline)

    # Stops are relative to the *filled* width. Both gradients share a single
    # integer boundary to avoid seams between the two native LINEAR_GRAD calls.
    left = box.x + ECO_INSET
    first = math.ceil(left)
    rows = list(spans(box.y + ECO_INSET, box.y + box.h - ECO_INSET))
    with k.when(pct, ">", 0):
        width = k.let(1, pct * (box.w - 2 * ECO_INSET))
        end = k.let(2, floor(left + width))
        leading = k.let(3, ECO_ALPHAS[0] * clamp(width, 0, first - left))
        for y, h, area, _, _ in rows:
            k.rect(first - 1, y, 1, h, ink, area * leading)
        with k.when(end, ">=", first):
            middle = k.let(3, floor(left + width * ECO_STOP + 0.5))
            with k.when(middle, ">", end):
                k.let(3, end)
            partial = k.let(4, left + width - end)
            for y, h, area, _, _ in rows:
                k.grad(first, y, middle - first, h, "ECO_START", "ECO_MID", area, False)
                k.grad(middle, y, end - middle, h, "ECO_MID", edge, area, False)
                k.rect(end, y, 1, h, edge, area * partial)

    # Draw on top of the liquid. These marks remain in place even at 0%.
    for i in range(1, ECO_TICKS + 1):
        centre = box.x + box.w * i / (ECO_TICKS + 1)
        for x, w, fx, _, _ in spans(centre - half, centre + half):
            for y, h, fy, _, _ in spans(box.y + ECO_LINE, box.y + box.h * ECO_DEPTH):
                k.rect(x, y, w, h, edge, ECO_MARK * fx * fy)
