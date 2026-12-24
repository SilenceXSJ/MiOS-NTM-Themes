# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-24 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Lower a shared scene into SDK ops. No runtime libraries on the TFT."""

import sys
from collections import Counter, defaultdict
from pathlib import Path

from .fold import factor, render_bound
from .scene import LOCAL_COUNT, Expr

TOOLS = Path(__file__).resolve().parents[1] / "sdk/tools"
if not (TOOLS / "ntm_sdk.py").is_file():
    raise SystemExit("Missing SDK. Run git submodule update --init sdk")
sys.path.insert(0, str(TOOLS))
import ntm_sdk as sdk  # noqa: E402

CMP = {"<": 0, ">": 1, "==": 2, "!=": 3, "<=": 4, ">=": 5}
NO = 64
ZERO, ONE = 62, 63
FIRST_SCRATCH = 48 + LOCAL_COUNT


def code(prefix, name):
    return name if isinstance(name, int) else getattr(sdk, prefix + name)


class Operands:
    """Allocate scratch registers between named locals and loop counters."""

    def __init__(self, b, slots, depth=0):
        self.b = b
        self.slots = slots
        self.last = 61 - depth
        self.free = list(range(self.last, FIRST_SCRATCH - 1, -1))

    def acquire(self):
        if not self.free:
            raise OverflowError("Expression needs a scene.let before this statement")
        return self.free.pop()

    def release(self, r):
        if FIRST_SCRATCH <= r <= self.last:
            self.free.append(r)

    def value(self, x):
        b = self.b
        if not isinstance(x, Expr):
            if x in (0, 1):
                return ZERO if x == 0 else ONE
            dst = self.acquire()
            b.set_imm(dst, x)
            return dst
        op, p = x.op, x.args
        if op == "reg":
            return code("NR_", p[0])
        if op == "index":
            if 61 - p[0] <= self.last:
                raise ValueError("Loop index used outside its scope")
            return 61 - p[0]
        if op == "temp":
            return 48 + p[0]
        if op == "state":
            r = self.acquire()
            b.state_load(r, self.slots[p[0]])
            return r
        if op == "ext":
            src = self.value(p[1]) if p[1] is not None else None
            dst = self.acquire()
            b.ext_reg(dst, code("EXT_", p[0]), src)
            if src is not None:
                self.release(src)
            return dst
        # MUL supports a scale as part of the same instruction. In the sampled
        # curves each vertex multiplies an envelope by a constant and a carrier.
        factor = 1
        if (
            op == "*"
            and isinstance(p[1], Expr)
            and isinstance(p[0], Expr)
            and p[0].op == "*"
            and not isinstance(p[0].args[1], Expr)
        ):
            left, factor = p[0].args
        else:
            left = p[0]
        a = self.value(left)
        # Evaluate both operands before reusing their registers.
        other = None
        if op in ("+", "-", "*", "/") and (isinstance(p[1], Expr) or op in ("-", "/")):
            other = self.value(p[1])
        if other is not None:
            self.release(other)
        self.release(a)
        d = self.acquire()
        if op == "+":
            b.add(d, a, ZERO, p[1]) if other is None else b.add(d, a, other)
        elif op == "-":
            b.sub(d, a, other)
        elif op == "*":
            b.mul(d, a, ONE, p[1]) if other is None else b.mul(d, a, other, factor)
        elif op == "/":
            b.div_safe(d, a, other, 0.0)
        elif op == "%":
            b.mod(d, a, float(p[1]))
        elif op == "abs":
            b.abs_(d, a)
        elif op == "clamp":
            b.clamp(d, a, *p[1:])
        elif op == "smooth":
            b.smoothstep(d, a)
        elif op == "ease":
            b.eo4(d, a)
        elif op == "floor":
            b.floor(d, a)
        elif op == "sqrt":
            b.sqrt(d, a)
        elif op == "sin":
            b.sin(d, a, *p[1:])
        else:
            raise KeyError(op)
        return d

    def arg(self, x):
        return ("reg", self.value(x)) if isinstance(x, Expr) else x

    def alpha(self, x):
        return {"alpha_reg": self.value(x)} if isinstance(x, Expr) else {"alpha": x}


# The font baker is given only the characters a format can emit.
FORMAT_CHARS = {
    0: "-",
    1: ".",
    2: "%",
    3: ".%",
    4: ":",
    5: ":",
    7: "-.",
    8: "",
    9: " km",
    10: "-. kW",
    11: ". bar",
    12: "-°C",
    13: ". km",
    14: " km/h",
    15: "峰值 . kW",
    18: "-.",
    20: ".",
    21: ".-",
}


class Native:
    def __init__(self, slug, title, colors, masks, slots):
        self.builder = b = sdk.NtmBuilder(slug, title, sdk.NTM_FLAGS_ALL | sdk.NTM_FLAG_HAS_POPUP)
        self.pal = {k: b.pal(*bytes.fromhex(v.lstrip("#"))) for k, v in colors.items()}
        self.sprites = {
            k: b.add_alpha_sprite(mask, auto_rle=not rigid) for k, (mask, rigid) in masks.items()
        }
        self.slots = slots
        self.marks = []
        self.loops = {}
        self.guards = {}
        self.polys = {}
        self.fuel = {}

    def program(self, pid, *sections):
        b = self.builder
        b.begin_prog(pid)
        b.set_imm(ZERO, 0)
        b.set_imm(ONE, 1)
        self.fuel[pid] = 3  # zero, one and RET
        for section in sections:
            start = len(b.ops)
            prefix = self.fuel[pid]
            self.fuel[pid] += self.emit(section.ops)
        b.end_prog()
        if pid == sdk.PROG_COCKPIT:
            raw = list(b.ops)
            calls = factor(b, start, sdk)
            self.fuel[pid] = (
                prefix
                + render_bound(
                    raw,
                    start,
                    self.loops,
                    self.guards,
                    calls,
                    sdk,
                    # These immutable slots are read in multiple branches
                    # (notably the camera, portrait and wave overlay).
                    [
                        self.slots[name]
                        for name in ("paint", "target", "stage", "base")
                        if name in self.slots
                    ],
                )
                - 1
            )

    @staticmethod
    def reuse_args(b, start, cache):
        # arg0..7 persist between draws. Reuse only proven constant pairs in a
        # straight-line block. SEG_BAR, HAZARD and SPRITE_ROT consume the upper
        # slots. POLY clears arg4. Handle these operations explicitly below.
        seq = b.ops[start:]
        del b.ops[start:]
        for inst in seq:
            op, i, _, _, x, y, _ = inst
            if op == sdk.NOP_ARG_F:
                if cache.get(i) == x and cache.get(i + 1) == y:
                    continue
                cache[i], cache[i + 1] = x, y
            elif op == sdk.NOP_ARG_R:
                cache.pop(i, None)
                cache.pop(i + 1, None)
            b.ops.append(inst)

    def emit(self, ops, depth=0):
        # Upper bound includes all branches except mutually exclusive equalities on
        # an immutable state slot. Charge loop setup, arithmetic and backward jumps.
        b = self.builder
        pal = self.pal
        known = {}
        cases = defaultdict(Counter)
        first_op = len(b.ops)
        fuel = 0
        for op, args in ops:
            before = len(b.ops)
            r = Operands(b, self.slots, depth)
            v = r.value
            a = r.arg
            if op == "mark":
                self.marks.append((len(b.ops), args[0]))
            elif op == "when":
                lhs, cmp, rhs, inner = args
                left, right = v(lhs), a(rhs)
                fuel += len(b.ops) - before + 1

                def branch():
                    nonlocal fuel
                    cost = self.emit(inner, depth)
                    fuel += cost
                    if (
                        cmp == "=="
                        and isinstance(rhs, int)
                        and isinstance(lhs, Expr)
                        and lhs.op == "state"
                    ):
                        cases[self.slots[lhs.args[0]]][rhs] += cost

                if cmp == "==" and isinstance(rhs, int) and isinstance(lhs, Expr) and lhs.op == "state":
                    self.guards[len(b.ops)] = (self.slots[lhs.args[0]], rhs)
                b.if_block(left, CMP[cmp], right, branch)
                known.clear()
                continue
            elif op == "repeat":
                first, count, inner = args
                counter = 61 - depth
                b.set_imm(counter, first)
                target = len(b.ops) - b._cur_prog_start
                body = self.emit(inner, depth + 1)
                b.add(counter, counter, ZERO, 1)
                b.if_block(counter, CMP["<"], first + count, lambda: b.emit(sdk.NOP_JMP, u0=target))
                # One initial SET and one untaken JMP cancel.
                self.loops[before] = (len(b.ops), count)
                fuel += count * (body + 3)
                known.clear()
                continue
            elif op == "trace":
                fuel += self.emit(args[0], depth)
                known.clear()
                continue
            elif op == "move":
                b.path_begin(*map(a, args))
            elif op == "vertex":
                b.path_line(*map(a, args))
            elif op == "fill":
                ink, alpha = args
                b.path_fill(pal[ink], **r.alpha(alpha))
            elif op == "stroke":
                ink, width, alpha = args
                b.path_stroke(pal[ink], lw=width, **r.alpha(alpha))
            elif op in ("save", "seed"):
                b.state_store(self.slots[args[0]], v(args[1]))
            elif op == "let":
                # Every computed Expr finishes with an SDK math/load op writing
                # its first operand. Direct its result to the named local.
                start = len(b.ops)
                dst = 48 + args[0]
                src = v(args[1])
                if len(b.ops) > start:
                    last = b.ops[-1]
                    assert FIRST_SCRATCH <= src <= 61 and last[1] == src
                    b.ops[-1] = (last[0], dst, *last[2:])
                elif dst != src:
                    b.mov(dst, src)
            elif op == "view":
                b.reset_transform()
            elif op == "xform":
                x, y, opacity = args
                b.transform(a(x), a(y), NO if opacity == 1 else v(opacity))
            elif op == "clip":
                b.clip_rect(*map(a, args))
            elif op == "unclip":
                b.unclip_rect()
            elif op == "rect":
                x, y, w, h, c, alpha = args
                b._load_args([a(x), a(y), a(w), a(h)])
                if isinstance(alpha, Expr):
                    b.emit(sdk.NOP_RECT_FILL, pal[c], v(alpha), 0, -1)
                else:
                    b.emit(sdk.NOP_RECT_FILL, pal[c], 0, 0, alpha)
            elif op in ("line", "line_butt"):
                x, y, u, j, c, w, alpha = args
                cap = sdk.CAP_BUTT if op == "line_butt" else sdk.CAP_ROUND
                # Share the coordinate register for horizontal / vertical edges.
                left, top = a(x), a(y)
                b.line(
                    left,
                    top,
                    left if u == x else a(u),
                    top if j == y else a(j),
                    pal[c],
                    lw=a(w),
                    cap=cap,
                    **r.alpha(alpha),
                )
            elif op in ("arc", "arc_butt"):
                x, y, radius, start, end, c, w, alpha = args
                cap = sdk.CAP_BUTT if op == "arc_butt" else sdk.CAP_ROUND
                b.arc(
                    a(x), a(y), a(radius), a(start), a(end), pal[c], lw=a(w), cap=cap, **r.alpha(alpha)
                )
            elif op in ("glow", "dot"):
                x, y, radius, c, alpha = args
                fn = b.radial_glow if op == "glow" else b.fill_circle
                fn(a(x), a(y), a(radius), pal[c], **r.alpha(alpha))
            elif op == "grad":
                x, y, w, h, c0, c1, alpha, vertical = args
                b.linear_grad(a(x), a(y), a(w), a(h), pal[c0], pal[c1], vertical, **r.alpha(alpha))
            elif op == "text":
                f, x, y, txt, c, align = args
                b.text(f, pal[c], align, x, y, txt)
            elif op == "fmt":
                f, x, y, kind, val, c, align = args
                fmt = code("FMT_", kind)
                b.fmt_text(f, pal[c], fmt, align, x, y, v(val), "0123456789" + FORMAT_CHARS[fmt])
            elif op == "dyn":
                name, x, y, sz, c, maxw, align, i, j = args
                b.host_dyn_text(
                    code("DYN_", name), pal[c], align, x, y, maxw, sz, a(i), a(j), heavy=True
                )
            elif op == "navi":
                x, y, size, c = args
                b.navi_icon(x, y, size, pal[c])
            elif op == "icon":
                i, x, y, c = args
                b.tb_icon(a(i), a(x), a(y), pal[c])
            elif op == "sprite":
                key, x, y, c = args
                b.sprite(self.sprites[key], pal[c], x, y)
            elif op == "rotate":
                key, x, y, c, ang, px, py, sx, sy = args
                b.sprite_rot(
                    self.sprites[key],
                    a(x),
                    a(y),
                    pal[c],
                    ang_rad=a(ang),
                    sx=a(sx),
                    sy=a(sy),
                    piv_x=px,
                    piv_y=py,
                )
            elif op == "curve":
                x, y, w, h, c, fill, grid = args
                b.pwr_curve(x, y, w, h, pal[c], pal[fill], pal[grid])
            elif op == "seg":
                x, y, w, h, n, t, c, slant, off = args
                b.seg_bar(x, y, w, h, v(t), pal[c], nsegs=n, slant=slant, off_alpha=off)
            elif op == "grid":
                mode, c, alt, t, k, split = args
                b.hex_grid(mode, pal[c], pal[alt], v(t), k, split)
            elif op == "diag":
                x, y, w, h, step, c, t = args
                b.diag_bar(y, h, pal[c], step, v(t), (x, x + w))
            elif op == "scope":
                x, y, w, h, t, m, c, d = args
                b.sine_scope(x, y, w, h, v(t), v(m), pal[c], pal[d])
            elif op == "path":
                pts, c, w, alpha, fill = args
                for j, (x, y) in enumerate(pts):
                    rr = Operands(b, self.slots, depth)
                    (b.path_begin if j == 0 else b.path_line)(rr.arg(x), rr.arg(y))
                if fill:
                    b.path_fill(pal[c], **r.alpha(alpha))
                else:
                    b.path_stroke(pal[c], lw=w, **r.alpha(alpha))
            elif op == "poly":
                pts, x, y, c, sx, sy, angle, mode, w, alpha = args
                if pts not in self.polys:
                    self.polys[pts] = b.add_poly(pts)
                vx = a(sx)
                b.poly(
                    self.polys[pts],
                    a(x),
                    a(y),
                    pal[c],
                    vx,
                    vx if sx == sy else a(sy),
                    a(angle),
                    mode,
                    w,
                    **r.alpha(alpha),
                )
            else:
                raise KeyError(op)
            self.reuse_args(b, before, known)
            fuel += len(b.ops) - before
            if op == "poly":
                known[4] = 0.0
            if op in ("seg", "rotate", "scope"):
                for j in range(4, 8):
                    known.pop(j, None)
        if cases:
            changed = {
                row[1] for row in b.ops[first_op:] if row[0] in (sdk.NOP_STATE_STORE, sdk.NOP_APPROACH)
            }
            for slot, costs in cases.items():
                if slot not in changed:
                    fuel -= sum(costs.values()) - max(costs.values())
        return fuel
