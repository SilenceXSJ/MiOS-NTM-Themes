# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""A small declarative subset shared by the two independent output backends.

A scene never executes telemetry in the compiler. The same declarative scene is
lowered to Kit calls for review and NTM instructions for the instrument. Only
the selected layout and palette are emitted to the binary.
"""

import math
from contextlib import contextmanager
from dataclasses import dataclass

# r48..r53 are shared by successive passes. r54..r56 carry camera X/Y and
# zoom across them. Scratch allocation starts after the last named local.
LOCAL_COUNT = 9


@dataclass(frozen=True)
class Expr:
    op: str
    args: tuple

    def __add__(self, b):
        if b == 0:
            return self
        if self.op == "+" and isinstance(self.args[1], (int, float)) and isinstance(b, (int, float)):
            return self.args[0] + (b + self.args[1])
        return node("+", self, b)

    __radd__ = __add__

    def __sub__(self, b):
        if isinstance(b, (int, float)):
            return self + (-b)
        return node("-", self, b)

    def __rsub__(self, b):
        return node("-", b, self)

    def __mul__(self, b):
        if b == 1:
            return self
        if b == 0:
            return 0
        if self.op == "*" and isinstance(self.args[1], (int, float)) and isinstance(b, (int, float)):
            return self.args[0] * (self.args[1] * b)
        return node("*", self, b)

    __rmul__ = __mul__

    def __neg__(self):
        return self * (-1)

    def __truediv__(self, b):
        if isinstance(b, (float, int)):
            return self * (1 / b)
        return node("/", self, b)

    def __mod__(self, b):
        return node("%", self, b)

    def __abs__(self):
        return node("abs", self)

    def __bool__(self):
        raise TypeError("Use scene.when() for runtime branches")


def node(op, *args):
    return Expr(op, args)


def reg(name):
    return node("reg", name)


def ext(name, index=None):
    return node("ext", name, index)


def state(name):
    return node("state", name)


def local(index):
    if not 0 <= index < LOCAL_COUNT:
        raise ValueError(index)
    return node("temp", index)


def clamp(x, lo=0.0, hi=1.0):
    return node("clamp", x, lo, hi) if isinstance(x, Expr) else max(lo, min(hi, x))


def smooth(x):
    if not isinstance(x, Expr):
        t = clamp(x)
        return t * t * (3 - 2 * t)
    return node("smooth", x)


def ease(x):
    return node("ease", x) if isinstance(x, Expr) else 1 - (1 - clamp(x)) ** 4


def floor(x):
    return node("floor", x) if isinstance(x, Expr) else math.floor(x)


def sqrt(x):
    return node("sqrt", x) if isinstance(x, Expr) else math.sqrt(max(0, x))


def sin(x, freq=1.0, phase=0.0):
    return node("sin", x, freq, phase) if isinstance(x, Expr) else math.sin(x * freq + phase)


def cos(x, freq=1.0, phase=0.0):
    return sin(x, freq, phase + math.pi / 2)


def mix(a, b, t):
    return a + (b - a) * t


def ramp(x, start, end):
    return smooth((x - start) / (end - start))


def pulse(t, center, half):
    return smooth(1 - abs(t - center) / half)


def wave(t, freq=1.0, phase=0.0):
    return 0.5 + 0.5 * sin(t, freq * math.tau, phase)


class Scene:
    def __init__(self):
        self.ops = []
        self.depth = 0
        self.origin = (0, 0)

    @contextmanager
    def translated(self, x, y):
        """Compose a parent translation with view switches and local sprite transforms."""
        previous = self.origin
        self.origin = (previous[0] + x, previous[1] + y)
        self.reset()
        try:
            yield
        finally:
            self.origin = previous
            self.reset()

    @contextmanager
    def repeat(self, count, start=0):
        """A bounded, unit-step loop with a private index in both renderers."""
        if (
            not isinstance(count, int)
            or not isinstance(start, int)
            or not 0 <= start < start + count <= 256
            or self.depth >= 3
        ):
            raise ValueError((count, self.depth))
        idx = node("index", self.depth)
        inner = []
        self.op("repeat", start, count, inner)
        outer = self.ops
        self.ops = inner
        self.depth += 1
        try:
            yield idx
        finally:
            self.depth -= 1
            self.ops = outer

    def trace(self, steps, point, strokes, *, first=0, last=None, fill_to=None):
        """Sample one curve. Split long paths on a shared vertex, never between samples."""
        end = steps if last is None else last
        if not 0 <= first < end <= steps:
            raise ValueError((first, end, steps))
        for start in range(first, end, 40):
            length = min(40, end - start)
            path = Scene()
            path.op("move", *point(start))
            path.depth = self.depth
            with path.repeat(length, start + 1) as i:
                path.op("vertex", *point(i))
            for ink, width, alpha in strokes:
                path.op("stroke", ink, width, alpha)
            if fill_to is not None:
                # Strokes leave the VM path intact. Extend it downwards only
                # after drawing the open foam, avoiding vertical seam strokes.
                y, ink, alpha = fill_to
                path.op("vertex", point(start + length)[0], y)
                path.op("vertex", point(start)[0], y)
                path.op("fill", ink, alpha)
            self.op("trace", path.ops)

    def op(self, kind, *args):
        self.ops.append((kind, args))

    @contextmanager
    def when(self, left, cmp, right):
        inner = []
        self.op("when", left, cmp, right, inner)
        outer = self.ops
        self.ops = inner
        try:
            yield
        finally:
            self.ops = outer

    def save(self, name, val):
        self.op("save", name, val)

    def let(self, index, val):
        t = local(index)
        self.op("let", index, val)
        return t

    def view(self, key="normal"):
        # Horizontal placement is the one variant-specific part of the web prototype.
        self.op("view", key)
        if self.origin != (0, 0):
            self.reset()

    def xform(self, x=0, y=0, a=1):
        self.op("xform", self.origin[0] + x, self.origin[1] + y, a)

    def reset(self):
        self.xform()

    def clip(self, x, y, w, h):
        self.op("clip", x, y, w, h)

    def unclip(self):
        self.op("unclip")

    def rect(self, x, y, w, h, c, a=1):
        self.op("rect", x, y, w, h, c, a)

    def line(self, x0, y0, x1, y1, c, w=1, a=1, *, butt=False):
        self.op("line_butt" if butt else "line", x0, y0, x1, y1, c, w, a)

    def arc(self, x, y, r, start, end, c, w=1, a=1, *, butt=False):
        self.op("arc_butt" if butt else "arc", x, y, r, start, end, c, w, a)

    def dot(self, x, y, r, c, a=1):
        self.op("dot", x, y, r, c, a)

    def glow(self, x, y, r, c, a):
        self.op("glow", x, y, r, c, a)

    def grad(self, x, y, w, h, c0, c1, a=1, vertical=True):
        self.op("grad", x, y, w, h, c0, c1, a, vertical)

    def text(self, f, x, y, text, c="INK", align=0):
        self.op("text", f, x, y, text, c, align)

    def fmt(self, f, x, y, kind, val, c="INK", align=0):
        self.op("fmt", f, x, y, kind, val, c, align)

    def dyn(self, src, x, y, size, c, maxw, align=0, idx=None, sub=None):
        self.op("dyn", src, x, y, size, c, maxw, align, idx, sub)

    def navi(self, x, y, size, c):
        self.op("navi", x, y, size, c)

    def icon(self, idx, x, y, c):
        self.op("icon", idx, x, y, c)

    def sprite(self, key, x, y, c):
        self.op("sprite", key, x, y, c)

    def rotate(self, key, x, y, c, angle, pivotx, pivoty, sx=1, sy=1):
        self.op("rotate", key, x, y, c, angle, pivotx, pivoty, sx, sy)

    def curve(self, x, y, w, h, c, fill, grid):
        self.op("curve", x, y, w, h, c, fill, grid)

    def seg(self, x, y, w, h, n, ratio, c, slant=0, off=0.18):
        self.op("seg", x, y, w, h, n, ratio, c, slant, off)

    def diag(self, x, y, w, h, step, c, phase=0):
        self.op("diag", x, y, w, h, step, c, phase)

    def grid(self, mode, c, alt, phase, intensity, split=0):
        self.op("grid", mode, c, alt, phase, intensity, split)

    def scope(self, x, y, w, h, phase, amp, c, d):
        self.op("scope", x, y, w, h, phase, amp, c, d)

    def poly(self, pts, x, y, c, sx=1, sy=1, angle=0, mode=0, w=1, a=1):
        pts = tuple((round(px * 16) / 16, round(py * 16) / 16) for px, py in pts)
        self.op("poly", pts, x, y, c, sx, sy, angle, mode, w, a)

    def path(self, pts, c, w=1, a=1, fill=False):
        if not 2 <= len(pts) <= 48:
            raise ValueError(len(pts))
        self.op("path", tuple(pts), c, w, a, fill)

    def polyline(self, pts, c, w=1, a=1):
        if len(pts) >= 3 and all(not isinstance(t, Expr) for pt in pts for t in pt):
            self.poly(pts, 0, 0, c, mode=2, w=w, a=a)
        else:
            for (x, y), (u, v) in zip(pts, pts[1:]):
                self.line(x, y, u, v, c, w, a)

    def ring(self, x, y, r, c, w=1, a=1, sides=8, phase=math.pi / 8):
        pts = [
            (64 * math.cos(phase + i * math.tau / sides), 64 * math.sin(phase + i * math.tau / sides))
            for i in range(sides)
        ]
        self.poly(pts, x, y, c, r / 64, r / 64, mode=1, w=w, a=a)

    def annotate(self, name):
        self.op("mark", name)
