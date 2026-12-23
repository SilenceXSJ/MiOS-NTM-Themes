# Copyright (c) 2026 SilenceXSJ
# SPDX-License-Identifier: GPL-3.0-only
# Modified 2026-12-23 for the unofficial MiOS TFT port. See LICENSE and NOTICE.
"""Generate plain Kit functions. The page contains neither a firmware VM nor a mock screenshot."""

import base64
import io
import json

from PIL import Image

from .native import code
from .scene import Expr


def quote(x):
    return json.dumps(x, ensure_ascii=False, separators=(",", ":"))


def js(x):
    if not isinstance(x, Expr):
        if isinstance(x, float):
            x = round(x, 7)
        return quote(x)
    op, q = x.op, x.args
    if op == "reg":
        return "R." + q[0]
    if op == "state":
        return "E." + q[0]
    if op == "temp":
        return "r" + str(q[0])
    if op == "ext":
        if q[1] is None and isinstance(q[0], int):
            return f"(R.EXT_{q[0]}??0)"
        if q[1] is None and isinstance(q[0], str):
            return "(R." + q[0] + "??0)"
        return (
            f"K.extReg({code('EXT_', q[0])},{js(q[1] or 0)})"
            if q[1] is None
            else f"K.extReg({code('EXT_', q[0])},{js(q[1])})"
        )
    a = js(q[0])
    if op in ("+", "-", "*"):
        return f"({a} {op} {js(q[1])})"
    if op == "%":
        return f"mod({a},{js(q[1])})"
    if op == "/":
        return f"divide({a},{js(q[1])})"
    if op == "sin":
        return f"Math.sin({a}*{js(q[1])} + {js(q[2])})"
    if op == "clamp":
        return f"Math.min({js(q[2])},Math.max({a},{js(q[1])}))"
    return {"ease": "NTM.eo4", "smooth": "NTM.smooth", "floor": "Math.floor", "abs": "Math.abs"}[
        op
    ] + f"({a})"


def statements(ops, level=1):
    def call(name, *args):
        return f"K.{name}(" + ",".join(map(js, args)) + ");"

    for op, p in ops:
        indent = "  " * level
        if op == "when":
            x, cmp, y, inner = p
            test = (
                f"Math.abs({js(x)} - {js(y)}) {'<' if cmp == '==' else '>='} .01"
                if cmp in ("==", "!=")
                else f"{js(x)} {cmp} {js(y)}"
            )
            yield indent + "if (" + test + ") {"
            yield from statements(inner, level + 1)
            yield indent + "}"
            continue
        if op == "save":
            s = f"E.{p[0]}={js(p[1])}; S.set('{p[0]}',E.{p[0]}); S._calls++;"
        elif op == "let":
            s = f"r{p[0]}={js(p[1])};"
        elif op == "mark":
            s = "// " + p[0]
        elif op == "view":
            s = f"dx=layout.{p[0]}[V]; K.xform(dx,0,1);"
        elif op == "xform":
            s = f"K.xform(dx + {js(p[0])},{js(p[1])},{js(p[2])});"
        elif op == "text":
            s = call("text", "F" + str(p[0]), *p[1:])
        elif op == "fmt":
            s = call("fmt", "F" + str(p[0]), p[1], p[2], code("FMT_", p[3]), *p[4:])
        elif op == "seg":
            x, y, w, h, n, t, c, slant, off = p
            s = f"K.seg({x},{y},{w},{h},{n},{js(t)},{{on:{js(c)},slant:{slant},offA:{off}}});"
        elif op == "path":
            pts, c, w, alpha, fill = p
            path = ",".join(
                "{op:" + js("L" if j else "M") + ",x:" + js(x) + ",y:" + js(y) + "}"
                for j, (x, y) in enumerate(pts)
            )
            s = (
                "K.path(["
                + path
                + "],"
                + js(c)
                + ",{lw:"
                + js(w)
                + ",alpha:"
                + js(alpha)
                + ",fill:"
                + js(fill)
                + "});"
            )
        elif op == "poly":
            pts, x, y, c, sx, sy, angle, mode, w, alpha = p
            s = f"K.poly({js(pts)},{js(x)},{js(y)},{js(c)},{{sx:{js(sx)},sy:{js(sy)},ang:{js(angle)},mode:{mode},lw:{w},alpha:{js(alpha)}}});"
        elif op == "diag":
            x, y, w, h, step, c, t = p
            s = f"K.diag({y},{h},{step},{js(c)},{js(t)},{{x0:{x},x1:{x + w}}});"
        elif op == "grid":
            s = call("hexGrid", *p)
        elif op == "scope":
            x, y, w, h, t, m, c, d = p
            s = f"K.xreset(); K.scope({x}+dx,{y},{w},{h},{js(t)},{js(m)},{js(c)},{js(d)}); K.xform(dx,0,1);"
        elif op == "grad":
            s = (
                "K.linearGrad("
                + ",".join(map(js, p[:6]))
                + ",{dir:'"
                + ("v" if p[-1] else "h")
                + "',alpha:"
                + js(p[6])
                + "});"
            )
        elif op == "dyn":
            src, x, y, size, c, mw, align, i, j = p
            desc = f"maxW:{mw},heavy:true"
            if i is not None:
                desc += ",idx:" + js(i)
            if j is not None:
                desc += ",subIdx:" + js(j)
            s = f"K.dyn({code('DYN_', src)},{x},{y},{size},{js(c)},{align},{{{desc}}});"
        elif op == "rotate":
            key, x, y, c, ang, px, py, sx, sy = p
            s = f"K.spriteRot({js(key)},{js(x)},{js(y)},{js(c)},{{ang:{js(ang)},pivX:{px},pivY:{py},sx:{js(sx)},sy:{js(sy)}}});"
        else:
            s = call(
                {
                    "dot": "circle",
                    "clip": "clipRect",
                    "unclip": "unclipRect",
                    "navi": "naviIcon",
                    "icon": "tbIcon",
                }.get(op, op),
                *p,
            )
        yield indent + s


def functions(scenes, slots, layout):
    lines = [
        "// Generated Kit functions. Edit the scene source, then rebuild.",
        "const mod=(v,d)=>v-d*Math.floor(v/d), divide=(v,d)=>Math.abs(d)<1e-4?0:v/d;",
        "const layout=" + quote(layout) + ";",
    ]
    for name, scene in scenes.items():
        if name == "engine":
            lines.extend(
                [
                    "function engine(S,R,V) {",
                    "  const E={" + ",".join(f"{k}:S.var('{k}')" for k in slots) + "};",
                ]
            )
        elif name == "boot":
            lines.append(
                "function boot(K,R,V) {\n  const E={face:0,demand:0,speedFrac:0,stage:3,shift:1,gearLabel:0,plug:0};"
            )
        else:
            lines.append(f"function {name}(K,R,E,V) {{")
        lines.append("  let dx=0, r0=0, r1=0, r2=0, r3=0, r4=0, r5=0;")
        lines.extend(statements(scene.ops))
        if name == "engine":
            lines.append("  return E;")
        lines.append("}")
    return "\n".join(lines)


def sprite_sources(masks):
    result = {}
    for key, (mask, _) in masks.items():
        # Data URLs keep the prototype usable on file:// without a web server.
        stream = io.BytesIO()
        img = Image.new("LA", mask.size, (255, 255))
        img.putalpha(mask)
        img.save(stream, "PNG", compress_level=9)
        result[key] = {
            "mode": "alpha",
            "src": "data:image/png;base64," + base64.b64encode(stream.getvalue()).decode("ascii"),
        }
    return result


def write_page(root, spec, scenes, slots, layout, masks):
    spec = dict(spec, sprites=sprite_sources(masks))
    (root / "prototype.js").write_text(functions(scenes, slots, layout) + "\n", encoding="utf-8")
    (root / "tokens.js").write_text(
        "// Generated for offline review. No network access required.\nconst THEME_SPEC="
        + quote(spec)
        + ";\n",
        encoding="utf-8",
    )
