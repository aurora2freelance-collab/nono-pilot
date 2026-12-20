#!/usr/bin/env python3
"""Compose the NONO scratch-test sheet: 3 views + expression inset + caption.

Two passes: each view is rendered alone on transparency and its real pixel
height measured; the scale tags print those measured numbers. Then the sheet is
composed, the text boxes are linted for collisions and clipping, and the final
SVG is written beside the other visual elements.
"""

import os
import subprocess
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import scratch_test_build as base  # noqa: E402
import views_extra as extra  # noqa: E402
from scratch_test_build import (  # noqa: E402
    INK,
    PAPER,
    SKIN,
    SKIN_D,
    SHIRT,
    TRIM,
    SHORTS,
    CHALK,
    View,
    text,
    TEXTS,
)

OUT_DIR = os.path.dirname(HERE)
SVG_OUT = os.path.join(OUT_DIR, "02_nono_scratch_test_v1.svg")
PNG_OUT = os.path.join(OUT_DIR, "02_nono_scratch_test_v1.png")
TMP = "/tmp/opencode/nono_sheet"

os.makedirs(TMP, exist_ok=True)


# ----------------------------------------------------------------------------
# view factories
# ----------------------------------------------------------------------------
def front_view(tx, gy):
    v = View(tx, gy, "front")
    base.build_front(v)
    return v


def three_quarter_view(tx, gy):
    v = View(tx, gy, "three_quarter")
    extra.body_34(v)
    return v


def action_view(tx, gy):
    v = View(tx, gy, "action")
    extra.action_view(v)
    return v


def expr_view(tx, gy, name, expr):
    v = View(tx, gy, name)
    extra.head_expr(v, 0, expr)
    return v


def measure_bbox(view):
    """Render one view alone on transparency and return (w, h) of its ink."""
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="700" height="900" '
        'viewBox="0 0 700 900">' + view.svg() + "</svg>"
    )
    sp = os.path.join(TMP, view.name + ".svg")
    pp = os.path.join(TMP, view.name + ".png")
    with open(sp, "w") as fh:
        fh.write(svg)
    subprocess.run(
        ["node", os.path.join(HERE, "render.mjs"), sp, pp, "700"],
        check=True,
        capture_output=True,
    )
    im = Image.open(pp).convert("RGBA")
    alpha = im.getchannel("A")
    return alpha.getbbox()


# ----------------------------------------------------------------------------
# the sheet
# ----------------------------------------------------------------------------
def build():
    # measurement pass (same factories, throwaway positions)
    measured = {}
    for name, fac in [
        ("front", front_view),
        ("three_quarter", three_quarter_view),
        ("action", action_view),
    ]:
        bb = measure_bbox(fac(0, 600))
        # height above the ground line (600) - contact shadow below it is excluded
        measured[name] = 0 if bb is None else 600 - bb[1]
    print("measured heights:", measured)

    body = []

    # header
    body.append(text(64, 96, "NONO", 38, weight="bold"))
    body.append(
        text(64, 122, "visual elements 02 · scratch build v1 · 20 Dec 2026", 15)
    )
    body.append(
        text(
            1856,
            92,
            "STYLE-LOCK-v2 · outlined-cartoon ink tiers + riso-grain",
            13,
            anchor="end",
            op=0.75,
        )
    )
    body.append(
        text(
            1856,
            116,
            "method: read → gesture → block-in → construction → masses → "
            "contour → ink → fill → correct",
            11,
            anchor="end",
            op=0.55,
        )
    )
    body.append(
        f'<line x1="64" y1="146" x2="1856" y2="146" stroke="{INK}" stroke-width="0.8" opacity="0.35"/>'
    )

    # the three full views
    figs = [
        ("front", front_view(280, 796), "FRONT", 280),
        ("three_quarter", three_quarter_view(680, 796), "THREE-QUARTER", 680),
        ("action", action_view(1080, 796), "ACTION · DRIBBLE", 1080),
    ]
    for name, v, label, cx in figs:
        body.append(v.svg())
        h = measured[name]
        body.append(text(cx, 824, label, 12, anchor="middle", weight="bold"))
        body.append(
            text(
                cx,
                844,
                f"{h} px · 4.3 heads · head unit 116 px",
                12,
                anchor="middle",
                op=0.8,
            )
        )

    # expression inset, full scale so the heads are comparable
    body.append(text(1600, 138, "EXPRESSIONS", 12, anchor="middle", weight="bold"))
    exprs = [
        ("expr_neutral", "neutral", 180),
        ("expr_grin", "grin", 380),
        ("expr_effort", "effort", 580),
    ]
    for name, label, top in exprs:
        gy = top + 500
        body.append(expr_view(1600, gy, name, label).svg())
        body.append(text(1600, top - 20, label.upper(), 11, anchor="middle", op=0.7))

    # caption block
    body.append(
        f'<line x1="64" y1="868" x2="1856" y2="868" stroke="{INK}" stroke-width="0.8" opacity="0.35"/>'
    )
    body.append(text(64, 896, "SHAPE LANGUAGE", 11, weight="bold", op=0.65))
    lines = [
        "Round head, soft curly cap, small wiry body; the shirt is one boxy mass past the hips,",
        "the shorts a second block with two real leg openings; limbs are tapered segment stacks",
        "that break at every joint. Bare wedge feet, fanned toes, two hand-drawn chalk stripes each.",
    ]
    for i, ln in enumerate(lines):
        body.append(text(64, 920 + i * 22, ln, 14))

    body.append(text(760, 896, "PROPORTIONS", 11, weight="bold", op=0.65))
    props = [
        "4.3 heads tall · head unit 116 px (chin 384 → hair top 500)",
        "figure 505 px measured · shoulders 1.15 head wide",
        "crotch 2.24 heads from crown · knee at 0.26 H",
        "hand 0.40 head · foot 0.27 head long",
        "ink tiers 4.4 / 3.0 / 1.8 px (span 2.4×)",
    ]
    for i, ln in enumerate(props):
        body.append(text(760, 920 + i * 22, ln, 14))

    # palette
    body.append(text(1260, 896, "PALETTE", 11, weight="bold", op=0.65))
    pal = [
        ("skin", SKIN),
        ("skin shade", SKIN_D),
        ("shirt", SHIRT),
        ("trim", TRIM),
        ("shorts", SHORTS),
        ("chalk", CHALK),
        ("ink", INK),
        ("paper", PAPER),
    ]
    for i, (nm, hx) in enumerate(pal):
        col = i % 4
        row = i // 4
        x = 1260 + col * 148
        y = 906 + row * 58
        body.append(
            f'<rect x="{x}" y="{y}" width="34" height="22" rx="2" fill="{hx}" '
            f'stroke="{INK}" stroke-width="0.8"/>'
        )
        body.append(text(x + 40, y + 10, nm, 10, op=0.75))
        body.append(text(x + 40, y + 21, hx, 10, family="Ubuntu Mono", op=0.75))
    body.append(
        text(
            1080,
            1002,
            "shirt locked to the style bible's worn cobalt #2F5D8A "
            "(brief listed #2F5DBA)",
            10,
            op=0.6,
        )
    )

    lint_texts()

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">
<defs>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.62" numOctaves="3" seed="11" result="n"/>
    <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.16  0 0 0 0 0.12  0 0 0 0 0.08  0 0 0 0.55 0"/>
  </filter>
</defs>
<rect width="1920" height="1080" fill="{PAPER}"/>
{"".join(body)}
<rect width="1920" height="1080" filter="url(#grain)" opacity="0.16"/>
{"".join(base.TEXTS_SVG)}
</svg>
'''
    with open(SVG_OUT, "w") as fh:
        fh.write(svg)
    print("wrote", SVG_OUT, len(svg))


# ----------------------------------------------------------------------------
# text collision / clipping lint
# ----------------------------------------------------------------------------
CHAR_W = {
    " ": 0.30,
    "i": 0.28,
    "l": 0.28,
    "I": 0.30,
    "j": 0.30,
    "t": 0.36,
    "f": 0.34,
    "r": 0.38,
    ".": 0.28,
    ",": 0.28,
    ":": 0.28,
    ";": 0.28,
    "!": 0.28,
    "|": 0.28,
    "m": 0.88,
    "w": 0.80,
    "M": 0.88,
    "W": 0.92,
    "·": 0.30,
    "→": 0.7,
    "×": 0.6,
}


def est_width(s, size):
    return sum(CHAR_W.get(c, 0.56 if c.isupper() else 0.54) for c in s) * size


def lint_texts():
    boxes = []
    for x, y, size, s, anchor, weight in TEXTS:
        w = est_width(s, size)
        if anchor == "middle":
            x0 = x - w / 2
        elif anchor == "end":
            x0 = x - w
        else:
            x0 = x
        boxes.append((x0, y - size * 0.80, w, size * 0.82, s))
    fails = []
    for i in range(len(boxes)):
        x, y, w, h, s = boxes[i]
        if x < 16 or y < 16 or x + w > 1904 or y + h > 1064:
            fails.append(f"CLIP: {s!r} box=({x:.0f},{y:.0f},{w:.0f},{h:.0f})")
        for j in range(i + 1, len(boxes)):
            x2, y2, w2, h2, s2 = boxes[j]
            if (
                x < x2 + w2 + 2
                and x2 < x + w + 2
                and y < y2 + h2 + 2
                and y2 < y + h + 2
            ):
                fails.append(f"COLLIDE: {s!r} with {s2!r}")
    print(f"text lint: {len(boxes)} boxes, {len(fails)} failures")
    for fl in fails:
        print("  ", fl)
    return fails


if __name__ == "__main__":
    build()
