#!/usr/bin/env python3
"""NONO storyboard + visual-element generator (local, code-driven, $0 API).

Draws 47 storyboard panels from projects/NONO/storyboard.json plus visual-element
sheets in the locked NONO art direction (gouache/colored-pencil/risograph grain,
warm São Paulo bairro, cobalt/yellow shirt, chalk-white motif). No paid image
provider or model is used; SVGs are rendered to PNG with local Playwright Chromium.

Usage:
  python3 gen_storyboard.py panels          # 47 panels + annotated + contact sheets
  python3 gen_storyboard.py elements        # cast/model/props/sets/palette/motifs/route
  python3 gen_storyboard.py all
  python3 gen_storyboard.py test s01 s04
"""

from __future__ import annotations
import json, math, random, sys, shutil
from pathlib import Path
from html import escape as hesc

ROOT = Path(__file__).resolve().parents[4]  # repo root
PROJ = ROOT / "projects" / "NONO"
SB = PROJ / "storyboard"
PANEL_DIR = SB / "panels"
SVG_DIR = SB / "svg"
ANN_DIR = SB / "annotated"
ELEM_DIR = PROJ / "art" / "visual_elements"
SF_DIR = PROJ / "art" / "styleframes"
TMP = Path("/tmp/opencode/nono_storyboard_render")

W, H = 1280, 720

# ---------------------------------------------------------------------------
# Palette (from art/style_bible.md, with derived tints)
# ---------------------------------------------------------------------------
P = dict(
    ink="#2A211A",
    ink_soft="#4A3A2E",
    terracotta="#B85C38",
    terracotta_d="#8E452B",
    terracotta_l="#D27A55",
    ochre="#D89A4A",
    ochre_l="#EAC27A",
    ochre_d="#B47A34",
    concrete="#9B978C",
    concrete_d="#747168",
    concrete_l="#BDB6A6",
    cream="#E8DCC0",
    paper="#F2E6CE",
    paper_l="#F7EFDC",
    chalk="#F5F0E4",
    chalk_dim="#DFD7C2",
    cobalt="#2F5D8A",
    cobalt_d="#234666",
    cobalt_l="#497BA8",
    yellow="#E3B23C",
    yellow_l="#F0C968",
    green="#3F6B4F",
    green_d="#2C4F3A",
    green_l="#5E8F6F",
    silver="#B9BDBA",
    silver_d="#8A8F8C",
    silver_l="#D8DAD5",
    leather="#6B4630",
    leather_d="#4D3022",
    leather_l="#9A6B47",
    shadow="#3E4C6B",
    shadow_d="#2B3650",
    violet="#5A4C6A",
    amber="#C87A3A",
    amber_l="#F2C477",
    amber_hi="#FFE4AC",
    skin="#9C5B3C",
    skin_l="#B8714E",
    skin_d="#7E452C",
    hair="#231B15",
    white="#FBF7EC",
)

SKY = {
    "golden": ["#E8D3AC", "#F2C888", "#EEAB6C", "#D98A5A"],
    "day": ["#D9E3E0", "#E8DDC8", "#F1D5AD", "#E7B783"],
    "morning": ["#DCE4DE", "#EBE1CD", "#F1D8B5", "#DDBB92"],
    "late": ["#C8D4D8", "#E3D5BF", "#EFC69A", "#D79E72"],
    "dusk": ["#46506F", "#776B87", "#B27D7C", "#C88F70"],
    "cleanup": ["#74627F", "#BB7C76", "#EE9F6F", "#F4C07F"],
    "night": ["#1E1F2B", "#2A2A3A", "#3A3445", "#4A3A42"],
    "overcast": ["#C6CFD0", "#D9D6C8", "#E5CEB0", "#D7B18B"],
}


# ---------------------------------------------------------------------------
# SVG primitives
# ---------------------------------------------------------------------------
def f(v):
    if isinstance(v, float):
        return f"{v:.2f}".rstrip("0").rstrip(".")
    return str(v)


def R(x, y, w, h, fill, stroke="none", sw=0, rx=0, op=1, extra=""):
    s = f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(rx)}" fill="{fill}"'
    if stroke != "none":
        s += f' stroke="{stroke}" stroke-width="{f(sw)}"'
    if op != 1:
        s += f' opacity="{f(op)}"'
    return s + f" {extra}/>"


def C(cx, cy, r, fill, stroke="none", sw=0, op=1, extra=""):
    s = f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{fill}"'
    if stroke != "none":
        s += f' stroke="{stroke}" stroke-width="{f(sw)}"'
    if op != 1:
        s += f' opacity="{f(op)}"'
    return s + f" {extra}/>"


def E(cx, cy, rx, ry, fill, stroke="none", sw=0, op=1, extra=""):
    s = f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"'
    if stroke != "none":
        s += f' stroke="{stroke}" stroke-width="{f(sw)}"'
    if op != 1:
        s += f' opacity="{f(op)}"'
    return s + f" {extra}/>"


def PA(d, fill="none", stroke="none", sw=2.4, op=1, extra=""):
    s = f'<path d="{d}" fill="{fill}"'
    if stroke != "none":
        s += f' stroke="{stroke}" stroke-width="{f(sw)}" stroke-linecap="round" stroke-linejoin="round"'
    if op != 1:
        s += f' opacity="{f(op)}"'
    return s + f" {extra}/>"


def L(x1, y1, x2, y2, stroke, sw=2.2, op=1, extra=""):
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{stroke}" stroke-width="{f(sw)}" stroke-linecap="round" opacity="{f(op)}" {extra}/>'


def P_(pts, fill, stroke="none", sw=2.2, op=1, extra=""):
    d = "M " + " L ".join(f"{f(x)},{f(y)}" for x, y in pts) + " Z"
    return PA(d, fill, stroke, sw, op, extra)


def G(content, transform="", extra=""):
    tr = f' transform="{transform}"' if transform else ""
    return f"<g{tr} {extra}>{content}</g>"


def wob(content, kind="w"):
    return f'<g filter="url(#{kind})">{content}</g>'


def limb(points, color, w, ow=1.6, op=1):
    d = "M " + " L ".join(f"{f(x)},{f(y)}" for x, y in points)
    out = PA(d, "none", P["ink"], w + 2 * ow, op)
    return out + PA(d, "none", color, w, op)


def base_defs(seed=7):
    return f"""
    <filter id="wobble" x="-3%" y="-3%" width="106%" height="106%">
      <feTurbulence type="fractalNoise" baseFrequency="0.014" numOctaves="1" seed="{seed}" result="n"/>
      <feDisplacementMap in="SourceGraphic" in2="n" scale="2.6" xChannelSelector="R" yChannelSelector="G"/>
    </filter>
    <filter id="wobbleLite" x="-3%" y="-3%" width="106%" height="106%">
      <feTurbulence type="fractalNoise" baseFrequency="0.028" numOctaves="1" seed="{seed + 3}" result="n"/>
      <feDisplacementMap in="SourceGraphic" in2="n" scale="1.6" xChannelSelector="R" yChannelSelector="G"/>
    </filter>
    <filter id="grain" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.82" numOctaves="2" seed="{seed + 11}" result="n"/>
      <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.23  0 0 0 0 0.18  0 0 0 0 0.12  0.62 0.62 0.62 0 0"/>
    </filter>
    <filter id="blur4" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>
    <filter id="blur10" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="10"/></filter>
    <filter id="blur22" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="22"/></filter>
    """


def wrap_svg(content, defs="", seed=7, overlay=True, w=W, h=H):
    grain = ""
    if overlay:
        grain = f'<rect x="0" y="0" width="{w}" height="{h}" filter="url(#grain)" opacity="0.17" style="mix-blend-mode:multiply"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
<defs>{base_defs(seed)}{defs}</defs>
{content}
{grain}
</svg>'''


# ---------------------------------------------------------------------------
# Scene helpers — sky, bairro, court, stall, home, alley
# ---------------------------------------------------------------------------
def sky_layer(mode="golden", sun=(960, 190), uid="s", glow=1.0, sun_r=120):
    cols = SKY.get(mode, SKY["golden"])
    gid = f"sky_{uid}"
    sid = f"sun_{uid}"
    defs = f"""
    <linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{cols[0]}"/>
      <stop offset="38%" stop-color="{cols[1]}"/>
      <stop offset="74%" stop-color="{cols[2]}"/>
      <stop offset="100%" stop-color="{cols[3]}"/>
    </linearGradient>
    <radialGradient id="{sid}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{P["amber_hi"]}" stop-opacity="0.95"/>
      <stop offset="42%" stop-color="{P["amber_l"]}" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="{P["ochre"]}" stop-opacity="0"/>
    </radialGradient>"""
    body = R(0, 0, W, H, f"url(#{gid})")
    if mode in ("golden", "day", "morning", "late", "cleanup"):
        body += C(sun[0], sun[1], sun_r * 2.6, f"url(#{sid})", op=min(1, 0.85 * glow))
        body += C(sun[0], sun[1], sun_r * 0.62, P["amber_hi"], op=0.72 * glow)
    elif mode == "dusk":
        body += C(
            sun[0],
            sun[1] + 80,
            240,
            P["terracotta_l"],
            op=0.22,
            extra='filter="url(#blur22)"',
        )
    # soft gouache cloud bands
    rnd = random.Random(hash((mode, sun[0], sun[1])) & 0xFFFF)
    cloud_col = P["paper_l"] if mode not in ("night", "dusk") else "#D9A890"
    for i in range(4):
        cy = 70 + i * 42 + rnd.randint(-10, 12)
        cw = 260 + rnd.randint(0, 260)
        cx = rnd.randint(-80, W - 100)
        d = f"M {cx} {cy} q {cw * 0.24} -{18 + i * 3} {cw * 0.5} -4 q {cw * 0.25} -{10 + i * 2} {cw * 0.5} 3 q {cw * 0.16} {8 + i} {cw * 0.32} 2"
        body += PA(
            d,
            "none",
            cloud_col,
            20 + i * 5,
            0.16 if mode != "dusk" else 0.12,
            extra='filter="url(#blur10)"',
        )
    return defs, body


def houses_row(
    y_base, x0=-40, x1=W + 40, seed=3, scale=1.0, op=1.0, lit=False, palette=None
):
    rnd = random.Random(seed)
    if palette is None:
        palette = [
            P["terracotta"],
            P["terracotta_l"],
            "#C9794F",
            "#B0684A",
            P["ochre"],
            "#C58B5A",
            "#D9B48A",
            "#A85A3E",
        ]
    body = []
    x = x0
    i = 0
    while x < x1:
        bw = rnd.randint(46, 96) * scale
        bh = rnd.randint(40, 84) * scale
        col = palette[rnd.randrange(len(palette))]
        top = y_base - bh
        body.append(R(x, top, bw, bh + 12, col, P["ink_soft"], 1.2, op=op * 0.97))
        roof_h = rnd.randint(10, 22) * scale
        if rnd.random() < 0.72:
            body.append(
                P_(
                    [
                        (x - 5, top + 3),
                        (x + bw * 0.5, top - roof_h),
                        (x + bw + 5, top + 3),
                    ],
                    P["terracotta_d"] if rnd.random() < 0.6 else "#7C4A3A",
                    P["ink_soft"],
                    1.1,
                    op * 0.95,
                )
            )
        else:
            body.append(
                R(
                    x - 4,
                    top - 3,
                    bw + 8,
                    6,
                    "#8C5A44",
                    P["ink_soft"],
                    1.0,
                    op=op * 0.95,
                )
            )
        # windows
        nwin = max(1, int(bw // (24 * scale)))
        for w_i in range(nwin):
            wx = x + (w_i + 0.5) * (bw / nwin) - 5 * scale
            wy = top + 14 * scale + rnd.uniform(0, 10)
            wcol = P["amber_l"] if (lit and rnd.random() < 0.72) else P["cream"]
            body.append(
                R(wx, wy, 9 * scale, 13 * scale, wcol, P["ink_soft"], 0.8, op=op * 0.9)
            )
            if lit and rnd.random() < 0.55:
                body.append(
                    R(
                        wx - 2,
                        wy - 2,
                        13 * scale,
                        17 * scale,
                        P["amber_l"],
                        op=0.14,
                        extra='filter="url(#blur4)"',
                    )
                )
        # occasional detail: water tank, antenna, laundry
        if rnd.random() < 0.28:
            body.append(
                R(
                    x + bw * 0.55,
                    top - roof_h - 11 * scale,
                    12 * scale,
                    11 * scale,
                    "#7A8E97",
                    P["ink_soft"],
                    0.9,
                    op=op * 0.85,
                )
            )
        if rnd.random() < 0.35:
            ax = x + bw * 0.2
            body.append(L(ax, top, ax, top - 30 * scale, P["ink_soft"], 1.1, op * 0.7))
            body.append(
                L(
                    ax - 9 * scale,
                    top - 20 * scale,
                    ax + 9 * scale,
                    top - 20 * scale,
                    P["ink_soft"],
                    1.0,
                    op * 0.7,
                )
            )
        x += bw + rnd.randint(2, 8) * scale
        i += 1
    return "".join(body)


def power_poles(y_ground=440, seed=5, poles=None, laundry=False, op=0.65):
    rnd = random.Random(seed)
    if poles is None:
        poles = [(150, 260), (900, 310)]
    body = []
    for px, ph in poles:
        top = y_ground - ph
        body.append(L(px, y_ground, px, top, P["ink"], 4.2, op))
        body.append(L(px - 22, top + 26, px + 24, top + 24, P["ink"], 3.0, op * 0.9))
        body.append(L(px - 14, top + 46, px + 16, top + 44, P["ink"], 2.4, op * 0.75))
    # sagging cables across frame
    anchors = [(0, 170), (poles[0][0], y_ground - poles[0][1] + 24), (W, 140)]
    for dy, sag, sw in [(0, 40, 2.0), (20, 52, 1.6), (44, 62, 1.2)]:
        d = f"M {anchors[0][0]} {anchors[0][1] + dy} Q {anchors[1][0]} {anchors[1][1] + dy + sag} {anchors[2][0]} {anchors[2][1] + dy}"
        body.append(PA(d, "none", P["ink_soft"], sw, op * 0.72))
    if laundry:
        lx1, lx2, ly = 330, 700, 250
        body.append(
            PA(
                f"M {lx1} {ly} Q {(lx1 + lx2) / 2} {ly + 26} {lx2} {ly - 4}",
                "none",
                P["ink_soft"],
                1.4,
                0.55,
            )
        )
        for i, col in enumerate(
            ["#E8DCC0", P["cobalt_l"], P["terracotta_l"], P["yellow"], "#D8C8B0"]
        ):
            cxp = lx1 + 30 + i * 68
            if cxp > lx2 - 20:
                break
            if i % 2 == 0:
                body.append(
                    P_(
                        [
                            (cxp, ly + 8),
                            (cxp + 30, ly + 9),
                            (cxp + 32, ly + 38),
                            (cxp + 20, ly + 34),
                            (cxp + 18, ly + 52),
                            (cxp - 2, ly + 49),
                            (cxp + 1, ly + 30),
                        ],
                        col,
                        P["ink_soft"],
                        1.0,
                        0.78,
                    )
                )
            else:
                body.append(
                    R(cxp, ly + 8, 26, 38, col, P["ink_soft"], 1.0, rx=2, op=0.76)
                )
    return "".join(body)


def mango_tree(x, y, s=1.0, flip=1):
    body = []
    trunk = (
        f"M {x} {y} Q {x - 8 * s * flip} {y - 55 * s} {x + 4 * s * flip} {y - 110 * s}"
    )
    body.append(PA(trunk, "none", P["ink"], 15 * s, 0.9))
    body.append(PA(trunk, "none", P["leather"], 11 * s, 0.96))
    rnd = random.Random(int(x + y))
    clusters = [
        (-46, -118, 46, 34),
        (18, -140, 52, 38),
        (62, -110, 42, 32),
        (-6, -96, 58, 34),
        (42, -88, 34, 26),
        (-68, -92, 30, 24),
    ]
    for dx, dy, rx, ry in clusters:
        col = rnd.choice([P["green"], P["green_d"], P["green_l"], "#4F7B5B"])
        body.append(
            E(
                x + dx * s * flip,
                y + dy * s,
                rx * s,
                ry * s,
                col,
                P["ink_soft"],
                1.4 * s,
                0.92,
            )
        )
    for dx, dy, rx, ry in clusters[:3]:
        body.append(
            E(
                x + (dx - 10) * s * flip,
                y + (dy - 8) * s,
                rx * 0.55 * s,
                ry * 0.45 * s,
                P["green_l"],
                op=0.55,
            )
        )
    # leaf ticks
    for i in range(10):
        lx = x + rnd.uniform(-80, 90) * s * flip
        ly = y + rnd.uniform(-160, -74) * s
        body.append(
            PA(
                f"M {lx} {ly} q {6 * s} {3 * s} {11 * s} {-2 * s}",
                "none",
                P["green_d"],
                1.3 * s,
                0.6,
            )
        )
    return "".join(body)


def bairro_core(
    mode="golden",
    sun=(940, 185),
    horizon=430,
    seed=3,
    uid="b",
    lit=False,
    tree=True,
    tree_x=1150,
    laundry=True,
    wall=True,
    poles=None,
    glow=1.0,
    sun_r=105,
    extra_houses=True,
):
    defs, body = sky_layer(mode, sun, uid, glow, sun_r)
    # very distant haze ridge / roofs
    body += houses_row(
        horizon + 8,
        -60,
        W + 60,
        seed + 11,
        0.72,
        0.42,
        lit,
        palette=["#C58D6A", "#D2A27C", "#B87B60", "#C99A74"],
    )
    if extra_houses:
        body += houses_row(horizon + 18, -40, W + 40, seed + 3, 1.0, 0.93, lit)
    if wall:
        # low wall along back of court
        wall_col = {
            "golden": "#B87858",
            "day": "#B98568",
            "morning": "#B98B72",
            "late": "#B37A5E",
            "dusk": "#6E5D72",
            "cleanup": "#8F5E68",
            "overcast": "#9B8376",
        }.get(mode, "#B87858")
        body += R(0, horizon - 26, W, 32, wall_col, P["ink_soft"], 1.4, op=0.92)
        body += R(0, horizon - 30, W, 6, P["cream"], P["ink_soft"], 1.0, op=0.55)
        for i in range(9):
            xx = 40 + i * 155
            body += PA(
                f"M {xx} {horizon - 18} l 30 -5 M {xx + 70} {horizon - 6} l 42 4",
                "none",
                P["ink_soft"],
                1.0,
                0.3,
            )
        # faded painted band on wall
        body += PA(
            f"M 0 {horizon - 12} Q 320 {horizon - 22} 640 {horizon - 10} T 1280 {horizon - 16}",
            "none",
            P["green_l"],
            5,
            0.24,
        )
    body += (
        mango_tree(tree_x, horizon + 8, 1.06 if tree else 1, flip=-1) if tree else ""
    )
    body += power_poles(horizon + 4, seed, poles, laundry)
    return defs, body


def court_ground(
    mode="golden",
    horizon=430,
    goal_x=770,
    goal_w=250,
    uid="s",
    lines=True,
    goal=True,
    wall=True,
):
    # pavement / court surface gradient
    pal = {
        "golden": ("#B3A48C", "#969181", "#77746B"),
        "day": ("#BBB3A0", "#9D9788", "#7E7A70"),
        "morning": ("#BEB8AA", "#A39E92", "#858178"),
        "late": ("#B8A48E", "#989080", "#7A7168"),
        "dusk": ("#5C5869", "#4A4B5C", "#36384A"),
        "cleanup": ("#A57E77", "#7D6668", "#5D5360"),
        "overcast": ("#B3B2A8", "#95948B", "#7A7871"),
    }[mode]
    defs = f"""
    <linearGradient id="courtGrad_{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{pal[0]}"/>
      <stop offset="45%" stop-color="{pal[1]}"/>
      <stop offset="100%" stop-color="{pal[2]}"/>
    </linearGradient>"""
    # split the sky backdrop: cover below horizon with ground
    body = R(0, horizon, W, H - horizon, f"url(#courtGrad_{uid})")
    # dust/warm wash near horizon
    body += R(0, horizon, W, 28, P["cream"], op=0.16)
    # perspective court boundary and lines
    if lines:
        line_col = P["chalk"] if mode not in ("dusk",) else "#D8C7BE"
        lop = 0.62 if mode != "dusk" else 0.38
        # outer touchline trapezoid
        body += PA(
            "M 250 720 L 455 452 L 1090 452 L 1240 720", "none", line_col, 6, lop * 0.72
        )
        body += PA(
            f"M {goal_x - 30} 720 L {goal_x + 40} 500 L {goal_x + goal_w - 40} 500 L {goal_x + goal_w + 35} 720",
            "none",
            line_col,
            5,
            lop * 0.52,
        )
        body += E(860, 598, 135, 38, "none", line_col, 5.5, lop * 0.62)
        body += E(860, 598, 8, 3.5, line_col, "none", 0, lop * 0.7)
        # faded blue/green patches and cracks
        rnd = random.Random(42)
        for i in range(7):
            bx = rnd.randint(150, 1100)
            by = rnd.randint(horizon + 45, H - 30)
            bw = rnd.randint(45, 150)
            bh = rnd.randint(5, 13)
            body += E(
                bx,
                by,
                bw,
                bh,
                rnd.choice([P["green_l"], P["cobalt_l"], P["chalk"]]),
                op=0.11,
            )
        cracks = [
            "M 380 690 l 55 -22 l 40 6 l 36 -18",
            "M 910 545 l 35 16 l 28 -6 l 41 20",
            "M 690 630 l 42 -9 l 30 11",
            "M 148 620 l 61 -14 l 30 10",
            "M 1130 668 l 46 -16",
        ]
        for c in cracks:
            body += PA(c, "none", P["ink_soft"], 1.5, 0.34)
    if goal:
        gy0 = horizon - 38 if horizon < 440 else horizon - 20
        gy1 = horizon + 32
        gx0, gx1 = goal_x, goal_x + goal_w
        post = P["chalk_dim"] if mode != "dusk" else "#B8A9A4"
        body += L(gx0, gy0, gx0, gy1, P["ink"], 8, 0.65) + L(
            gx0, gy0, gx0, gy1, post, 5.5, 0.94
        )
        body += L(gx1, gy0, gx1, gy1, P["ink"], 8, 0.65) + L(
            gx1, gy0, gx1, gy1, post, 5.5, 0.94
        )
        body += L(gx0 - 4, gy0, gx1 + 4, gy0, P["ink"], 8, 0.65) + L(
            gx0 - 4, gy0, gx1 + 4, gy0, post, 5.5, 0.94
        )
        # depth of goal frame
        body += L(gx0 + 16, gy0 + 12, gx0 + 16, gy1 - 8, post, 2.2, 0.6)
        body += L(gx1 - 16, gy0 + 12, gx1 - 16, gy1 - 8, post, 2.2, 0.6)
        # faint side support and shadow
        body += PA(
            f"M {gx0} {gy1} l 24 16 M {gx1} {gy1} l -24 16",
            "none",
            P["ink_soft"],
            2.4,
            0.45,
        )
    return defs, body


def full_court(
    mode="golden",
    sun=(940, 180),
    horizon=430,
    seed=3,
    uid="c",
    goal_x=790,
    goal_w=250,
    tree=True,
    tree_x=1148,
    lit=False,
    laundry=True,
    lines=True,
    goal=True,
    extra_houses=True,
):
    d1, b1 = bairro_core(
        mode,
        sun,
        horizon,
        seed,
        uid,
        lit,
        tree,
        tree_x,
        laundry,
        True,
        None,
        1.0,
        105,
        extra_houses,
    )
    d2, b2 = court_ground(mode, horizon, goal_x, goal_w, uid, lines, goal)
    body = b1 + b2
    # atmospheric radial light / vignette
    body += E(
        sun[0],
        sun[1] + 60,
        360,
        260,
        P["amber_hi"],
        op=0.12 if mode in ("golden", "cleanup", "day") else 0.05,
        extra='filter="url(#blur22)"',
    )
    return d1 + d2, body


def dust_specks(n=28, seed=4, area=(160, 80, 1000, 480), col=P["chalk"], op=0.55):
    rnd = random.Random(seed)
    out = []
    for _ in range(n):
        x = rnd.uniform(area[0], area[0] + area[2])
        y = rnd.uniform(area[1], area[1] + area[3])
        r = rnd.uniform(1.0, 3.2)
        out.append(
            C(
                x,
                y,
                r,
                rnd.choice([col, P["amber_hi"], P["paper_l"]]),
                op=rnd.uniform(0.2, op),
            )
        )
    return "".join(out)


def vignette(mode="warm", strength=0.34):
    col = {
        "warm": "#6B3B22",
        "cool": "#1E2233",
        "dusk": "#171A2C",
        "light": "#5B4433",
    }.get(mode, "#3A2A20")
    return f'''<radialGradient id="vig_{mode}" cx="52%" cy="48%" r="68%">
      <stop offset="55%" stop-color="{col}" stop-opacity="0"/>
      <stop offset="100%" stop-color="{col}" stop-opacity="{strength}"/>
    </radialGradient>''' + R(0, 0, W, H, f"url(#vig_{mode})")


# ---------------------------------------------------------------------------
# Character construction
# ---------------------------------------------------------------------------
CFG = {
    "nono": dict(
        skin="#9C5B3C",
        skin_l="#B8714E",
        skin_d="#7E452C",
        hair="#231B15",
        top=P["cobalt"],
        detail="nono",
        shorts="#6E6353",
        shorts_d="#544B40",
        height=1.0,
        hair_style="curly",
        foot="bare",
        top2=P["yellow"],
    ),
    "friendA": dict(
        skin="#5A3627",
        skin_l="#744936",
        skin_d="#46281C",
        hair="#1D1714",
        top="#3F8A5B",
        detail="keeper",
        shorts="#3E4A55",
        shorts_d="#2B343D",
        height=1.23,
        hair_style="short",
        foot="bare",
        top2="#E8DCC0",
    ),
    "friendB": dict(
        skin="#8B5A3C",
        skin_l="#A9704D",
        skin_d="#6F452D",
        hair="#231B15",
        top="#C85A3A",
        detail="tee",
        shorts="#4A4F5A",
        shorts_d="#363A43",
        height=1.04,
        hair_style="curly",
        foot="bare",
        top2="#E8DCC0",
    ),
    "friendC": dict(
        skin="#C89A72",
        skin_l="#DDB28B",
        skin_d="#A77B56",
        hair="#1E1A18",
        top="#87A9BC",
        detail="stripes",
        shorts="#374B66",
        shorts_d="#26364C",
        height=1.09,
        hair_style="straight",
        foot="bare",
        top2="#F1E9D8",
    ),
    "friendD": dict(
        skin="#B9825C",
        skin_l="#CF9C75",
        skin_d="#946343",
        hair="#2A1F18",
        top="#8AAE9D",
        detail="tee",
        shorts="#7A5C42",
        shorts_d="#5C4532",
        height=0.86,
        hair_style="cap",
        foot="bare",
        top2="#E3B23C",
        cap="#E3B23C",
    ),
    "guardian": dict(
        skin="#8C5B42",
        skin_l="#A87356",
        skin_d="#6E4632",
        hair="#2B1D17",
        top=P["terracotta"],
        detail="blouse",
        shorts="#6D5A4E",
        shorts_d="#55463D",
        height=1.55,
        hair_style="bun",
        foot="sandal",
        top2=P["cream"],
    ),
    "seller": dict(
        skin="#B58664",
        skin_l="#CDA07D",
        skin_d="#906849",
        hair="#5A554E",
        top="#7B776D",
        detail="vest",
        shorts="#5A5248",
        shorts_d="#423C35",
        height=1.62,
        hair_style="cap",
        foot="shoe_plain",
        top2="#5E8A9B",
        cap="#6A675E",
        glasses=True,
    ),
    "collector": dict(
        skin="#5B3B2C",
        skin_l="#744D3A",
        skin_d="#432A1E",
        hair="#1F1815",
        top="#5D7285",
        detail="work",
        shorts="#4E514D",
        shorts_d="#383A37",
        height=1.66,
        hair_style="cap",
        foot="shoe_plain",
        top2="#8C6C4A",
        cap="#7C6A52",
        paint=True,
    ),
    "neighbor": dict(
        skin="#A67555",
        skin_l="#BC8B69",
        skin_d="#835941",
        hair="#3A2A20",
        top="#C79A58",
        detail="cardigan",
        shorts="#6A5A52",
        shorts_d="#51453F",
        height=1.5,
        hair_style="bun",
        foot="sandal",
        top2=P["cream"],
    ),
}

POSE_BASE = dict(
    lean=0,
    head_tilt=0,
    dy=0,
    armL=[(-11, -74), (-16, -62), (-15, -48)],
    armR=[(11, -74), (16, -62), (15, -48)],
    legL=[(-5, -40), (-6, -21), (-6, -4)],
    legR=[(5, -40), (6, -21), (6, -4)],
)


def mkpose(**kw):
    p = {k: (list(v) if isinstance(v, list) else v) for k, v in POSE_BASE.items()}
    p.update(kw)
    return p


POSES = {
    "stand": mkpose(),
    "relaxed": mkpose(
        armL=[(-11, -74), (-18, -64), (-14, -50)],
        armR=[(11, -74), (17, -64), (15, -52)],
        legL=[(-5, -40), (-8, -21), (-9, -4)],
        legR=[(5, -40), (7, -21), (8, -4)],
    ),
    "ready": mkpose(
        lean=5,
        armL=[(-11, -74), (-21, -63), (-24, -52)],
        armR=[(11, -74), (22, -65), (25, -54)],
        legL=[(-5, -38), (-13, -22), (-12, -4)],
        legR=[(5, -38), (11, -23), (14, -4)],
    ),
    "run_a": mkpose(
        lean=14,
        armL=[(-11, -74), (-19, -66), (-11, -58)],
        armR=[(11, -74), (20, -66), (25, -56)],
        legL=[(-5, -40), (-12, -25), (-21, -12)],
        legR=[(5, -40), (14, -28), (15, -11)],
    ),
    "run_b": mkpose(
        lean=14,
        armL=[(-11, -74), (-22, -68), (-28, -58)],
        armR=[(11, -74), (18, -63), (10, -56)],
        legL=[(-5, -40), (-10, -26), (-14, -10)],
        legR=[(5, -40), (13, -26), (22, -12)],
    ),
    "dribble": mkpose(
        lean=11,
        armL=[(-11, -74), (-21, -63), (-25, -53)],
        armR=[(11, -74), (21, -65), (27, -55)],
        legL=[(-5, -40), (-9, -22), (-13, -5)],
        legR=[(5, -40), (14, -27), (22, -17)],
    ),
    "kick": mkpose(
        lean=8,
        armL=[(-11, -74), (-22, -64), (-27, -55)],
        armR=[(11, -74), (22, -68), (30, -62)],
        legL=[(-5, -40), (-8, -22), (-9, -5)],
        legR=[(5, -40), (17, -28), (29, -18)],
    ),
    "pass": mkpose(
        lean=6,
        armL=[(-11, -74), (-19, -66), (-23, -57)],
        armR=[(11, -74), (17, -66), (21, -57)],
        legL=[(-5, -40), (-8, -22), (-10, -5)],
        legR=[(5, -40), (12, -26), (19, -14)],
    ),
    "wave": mkpose(
        armL=[(-11, -74), (-16, -62), (-15, -48)],
        armR=[(11, -74), (20, -86), (18, -102)],
        head_tilt=-3,
    ),
    "wave2": mkpose(
        armL=[(-11, -74), (-20, -86), (-18, -102)],
        armR=[(11, -74), (16, -62), (15, -48)],
        head_tilt=3,
    ),
    "call": mkpose(
        lean=5,
        armL=[(-11, -74), (-15, -62), (-14, -50)],
        armR=[(11, -74), (28, -76), (44, -74)],
        head_tilt=-2,
    ),
    "point": mkpose(
        lean=4,
        armL=[(-11, -74), (-16, -62), (-15, -50)],
        armR=[(11, -74), (30, -72), (48, -74)],
    ),
    "shrug": mkpose(
        lean=2,
        armL=[(-11, -74), (-21, -62), (-26, -52)],
        armR=[(11, -74), (21, -62), (26, -52)],
        head_tilt=-4,
    ),
    "palms": mkpose(
        lean=4,
        armL=[(-9, -73), (0, -63), (16, -59)],
        armR=[(10, -73), (20, -65), (31, -62)],
        head_tilt=-2,
    ),
    "hold_out": mkpose(
        lean=5,
        armL=[(-9, -73), (1, -64), (18, -61)],
        armR=[(10, -73), (17, -62), (26, -58)],
    ),
    "carry_sack": mkpose(
        lean=4,
        armL=[(-11, -74), (-14, -61), (-12, -49)],
        armR=[(11, -74), (17, -82), (8, -83)],
        legL=[(-5, -40), (-8, -21), (-10, -4)],
        legR=[(5, -40), (8, -21), (10, -4)],
    ),
    "carry_crate": mkpose(
        lean=1,
        armL=[(-11, -74), (-18, -56), (-19, -37)],
        armR=[(11, -74), (18, -56), (19, -37)],
        legL=[(-5, -40), (-7, -21), (-8, -4)],
        legR=[(5, -40), (7, -21), (8, -4)],
    ),
    "carry_both": mkpose(
        lean=3,
        armL=[(-11, -74), (-18, -58), (-19, -38)],
        armR=[(11, -74), (17, -82), (8, -84)],
        legL=[(-5, -40), (-8, -21), (-10, -4)],
        legR=[(5, -40), (8, -21), (10, -4)],
    ),
    "collect": mkpose(
        lean=28,
        head_tilt=6,
        armL=[(-11, -70), (-8, -50), (-2, -31)],
        armR=[(11, -70), (14, -50), (9, -28)],
        legL=[(-5, -38), (-9, -20), (-10, -4)],
        legR=[(5, -38), (10, -20), (12, -4)],
    ),
    "collect_deep": mkpose(
        lean=42,
        head_tilt=8,
        dy=4,
        armL=[(-11, -68), (-5, -40), (1, -15)],
        armR=[(11, -68), (16, -40), (12, -14)],
        legL=[(-5, -35), (-11, -19), (-12, -4)],
        legR=[(5, -35), (11, -19), (14, -4)],
    ),
    "run_lookback": mkpose(
        lean=9,
        head_tilt=8,
        armL=[(-11, -74), (-18, -64), (-13, -53)],
        armR=[(11, -74), (21, -82), (9, -85)],
        legL=[(-5, -40), (-11, -25), (-18, -10)],
        legR=[(5, -40), (12, -24), (13, -5)],
    ),
    "kneel": mkpose(
        lean=16,
        head_tilt=10,
        dy=13,
        armL=[(-11, -64), (-5, -44), (4, -28)],
        armR=[(11, -64), (17, -44), (13, -24)],
        legL=[(-5, -27), (-15, -18), (-24, -4)],
        legR=[(5, -27), (15, -15), (14, -3)],
    ),
    "sit_ground": mkpose(
        lean=8,
        dy=18,
        armL=[(-11, -58), (-18, -46), (-10, -34)],
        armR=[(11, -58), (17, -44), (10, -32)],
        legL=[(-5, -22), (-18, -22), (-27, -8)],
        legR=[(5, -22), (19, -22), (24, -8)],
    ),
    "look_down": mkpose(
        lean=4,
        head_tilt=13,
        armL=[(-11, -74), (-14, -62), (-13, -50)],
        armR=[(11, -74), (13, -62), (12, -50)],
    ),
    "laugh": mkpose(
        lean=-4,
        head_tilt=-9,
        armL=[(-11, -74), (-18, -64), (-10, -56)],
        armR=[(11, -74), (16, -60), (4, -56)],
    ),
    "take_ball": mkpose(
        lean=10,
        armL=[(-11, -74), (-20, -64), (-24, -54)],
        armR=[(11, -74), (21, -65), (26, -55)],
        legL=[(-5, -40), (-11, -25), (-17, -11)],
        legR=[(5, -40), (12, -27), (14, -9)],
    ),
    "reach_up": mkpose(
        lean=-2,
        armL=[(-11, -74), (-13, -80), (-9, -86)],
        armR=[(11, -74), (14, -80), (10, -86)],
        head_tilt=4,
    ),
    "hands_pouch": mkpose(
        lean=6,
        head_tilt=8,
        armL=[(-9, -73), (0, -60), (5, -50)],
        armR=[(10, -73), (14, -60), (9, -51)],
    ),
    "clean_shoe": mkpose(
        lean=12,
        head_tilt=8,
        armL=[(-11, -72), (-2, -58), (12, -48)],
        armR=[(11, -72), (18, -58), (22, -42)],
        legL=[(-5, -40), (-7, -21), (-8, -4)],
        legR=[(5, -40), (7, -21), (8, -4)],
    ),
}
# fix carry_sack arm right typo quickly if present
POSES["carry_sack"] = mkpose(
    lean=4,
    armL=[(-11, -74), (-14, -61), (-12, -49)],
    armR=[(11, -74), (17, -82), (8, -83)],
    legL=[(-5, -40), (-8, -21), (-10, -4)],
    legR=[(5, -40), (8, -21), (10, -4)],
)


def face(x, y, r, mood="smile", tilt=0, skin=None, skin_l=None, cfg=None):
    skin = skin or P["skin"]
    skin_l = skin_l or P["skin_l"]
    g = []
    # face shape (slightly wider at cheeks)
    g.append(E(0, 0, r * 0.92, r * 1.04, skin, P["ink"], 2.0))
    # warm cheek / forehead light
    g.append(
        E(
            -r * 0.26,
            -r * 0.2,
            r * 0.55,
            r * 0.58,
            skin_l,
            op=0.45,
            extra=f'transform="rotate(-15)"',
        )
    )
    # ears
    g.append(E(-r * 0.92, 0, r * 0.2, r * 0.3, skin, P["ink"], 1.6))
    g.append(E(r * 0.92, 0, r * 0.2, r * 0.3, skin, P["ink"], 1.6))
    # features: eyes
    eye_y = -r * 0.12
    if mood in ("laugh", "laugh_closed"):
        g.append(
            PA(
                f"M {-r * 0.45} {eye_y} q {r * 0.16} {-r * 0.18} {r * 0.32} 0",
                "none",
                P["ink"],
                1.8,
            )
        )
        g.append(
            PA(
                f"M {r * 0.13} {eye_y} q {r * 0.16} {-r * 0.18} {r * 0.32} 0",
                "none",
                P["ink"],
                1.8,
            )
        )
    elif mood == "surprised":
        g.append(E(-r * 0.32, eye_y, r * 0.13, r * 0.16, P["ink"]))
        g.append(E(r * 0.32, eye_y, r * 0.13, r * 0.16, P["ink"]))
        g.append(C(-r * 0.28, eye_y - r * 0.04, r * 0.045, P["white"]))
        g.append(C(r * 0.36, eye_y - r * 0.04, r * 0.045, P["white"]))
    elif mood == "tired":
        g.append(
            PA(
                f"M {-r * 0.46} {eye_y} q {r * 0.15} {r * 0.08} {r * 0.3} 0",
                "none",
                P["ink"],
                1.8,
            )
        )
        g.append(
            PA(
                f"M {r * 0.15} {eye_y} q {r * 0.15} {r * 0.08} {r * 0.3} 0",
                "none",
                P["ink"],
                1.8,
            )
        )
    else:
        dx = -r * 0.32 if mood in ("focus", "look_down") else 0
        g.append(E(-r * 0.32, eye_y, r * 0.085, r * 0.11, P["ink"]))
        g.append(E(r * 0.32, eye_y, r * 0.085, r * 0.11, P["ink"]))
        g.append(C(-r * 0.30 + dx * 0.15, eye_y - r * 0.035, r * 0.025, P["white"]))
        g.append(C(r * 0.34 + dx * 0.15, eye_y - r * 0.035, r * 0.025, P["white"]))
    # brows
    if mood in ("focus", "determined"):
        g.append(
            PA(
                f"M {-r * 0.48} {-r * 0.3} L {-r * 0.16} {-r * 0.22}",
                "none",
                P["ink"],
                1.8,
            )
        )
        g.append(
            PA(
                f"M {r * 0.48} {-r * 0.3} L {r * 0.16} {-r * 0.22}",
                "none",
                P["ink"],
                1.8,
            )
        )
    elif mood in ("surprised", "laugh"):
        g.append(
            PA(
                f"M {-r * 0.5} {-r * 0.32} q {r * 0.18} {-r * 0.12} {r * 0.34} {-r * 0.02}",
                "none",
                P["ink"],
                1.7,
            )
        )
        g.append(
            PA(
                f"M {r * 0.16} {-r * 0.34} q {r * 0.18} {-r * 0.1} {r * 0.34} {r * 0.02}",
                "none",
                P["ink"],
                1.7,
            )
        )
    elif mood == "tired":
        g.append(
            PA(
                f"M {-r * 0.5} {-r * 0.28} q {r * 0.17} {r * 0.06} {r * 0.32} {r * 0.02}",
                "none",
                P["ink"],
                1.6,
            )
        )
        g.append(
            PA(
                f"M {r * 0.18} {-r * 0.26} q {r * 0.17} {-r * 0.03} {r * 0.32} {-r * 0.02}",
                "none",
                P["ink"],
                1.6,
            )
        )
    else:
        g.append(
            PA(
                f"M {-r * 0.48} {-r * 0.3} q {r * 0.16} {-r * 0.09} {r * 0.32} {-r * 0.03}",
                "none",
                P["ink"],
                1.7,
            )
        )
        g.append(
            PA(
                f"M {r * 0.16} {-r * 0.33} q {r * 0.16} {-r * 0.06} {r * 0.32} {r * 0.02}",
                "none",
                P["ink"],
                1.7,
            )
        )
    # nose
    g.append(
        PA(
            f"M {-r * 0.02} {r * 0.08} q {r * 0.12} {r * 0.13} {-r * 0.05} {r * 0.18}",
            "none",
            P["ink_soft"],
            1.5,
        )
    )
    # mouth
    if mood in ("smile", "quick_smile", "grin"):
        g.append(
            PA(
                f"M {-r * 0.26} {r * 0.4} q {r * 0.27} {r * 0.22} {r * 0.54} {-r * 0.02}",
                "none",
                P["ink"],
                2.0,
            )
        )
    elif mood in ("laugh", "surprised"):
        g.append(
            PA(
                f"M {-r * 0.25} {r * 0.34} q {r * 0.25} {r * 0.34} {r * 0.5} {r * 0.02} q {-r * 0.22} {r * 0.16} {-r * 0.5} {-r * 0.02}",
                P["ink"],
                P["ink"],
                1.2,
            )
        )
        g.append(
            PA(
                f"M {-r * 0.16} {r * 0.4} q {r * 0.16} {r * 0.1} {r * 0.32} {r * 0.0}",
                "none",
                P["terracotta_l"],
                1.2,
            )
        )
    elif mood in ("focus", "look_down", "determined"):
        g.append(
            PA(
                f"M {-r * 0.22} {r * 0.43} q {r * 0.2} {r * 0.05} {r * 0.44} {-r * 0.02}",
                "none",
                P["ink"],
                1.8,
            )
        )
    elif mood == "tired":
        g.append(
            PA(
                f"M {-r * 0.2} {r * 0.44} q {r * 0.2} {-r * 0.06} {r * 0.4} {r * 0.02}",
                "none",
                P["ink"],
                1.8,
            )
        )
    else:
        g.append(
            PA(
                f"M {-r * 0.2} {r * 0.42} q {r * 0.2} {r * 0.08} {r * 0.4} {0}",
                "none",
                P["ink"],
                1.8,
            )
        )
    # subtle chin shadow
    g.append(
        PA(
            f"M {-r * 0.35} {r * 0.78} q {r * 0.35} {r * 0.15} {r * 0.7} 0",
            "none",
            P["ink_soft"],
            1.2,
            0.28,
        )
    )
    return f'<g transform="translate({f(x)},{f(y)}) rotate({f(tilt)})">{"".join(g)}</g>'


def hair_shape(style, r, color, cap=None):
    g = []
    if style == "curly":
        # big rounded curl mass
        g.append(
            PA(
                f"M {-r * 1.05} {-r * 0.15} Q {-r * 1.1} {-r * 1.05} {-r * 0.2} {-r * 1.13} Q {r * 0.8} {-r * 1.25} {r * 1.06} {-r * 0.45} Q {r * 1.15} {-r * 0.05} {r * 0.94} {r * 0.12} Q {r * 0.8} {-r * 0.45} {r * 0.25} {-r * 0.55} Q {-r * 0.35} {-r * 0.72} {-r * 0.82} {-r * 0.12} Z",
                color,
                P["ink"],
                1.8,
            )
        )
        for dx, dy, rr in [
            (-0.72, -0.6, 0.34),
            (-0.25, -0.94, 0.36),
            (0.3, -0.98, 0.36),
            (0.76, -0.66, 0.34),
            (0.0, -0.62, 0.34),
            (-0.55, -0.25, 0.25),
        ]:
            g.append(C(dx * r, dy * r, rr * r, color, P["ink"], 1.4))
        g.append(
            PA(
                f"M {-r * 0.45} {-r * 0.72} q {r * 0.2} {-r * 0.18} {r * 0.42} {-r * 0.06}",
                "none",
                "#5B4538",
                1.3,
                0.6,
            )
        )
    elif style == "short":
        g.append(
            PA(
                f"M {-r * 0.96} {-r * 0.12} Q {-r * 1.02} {-r * 0.95} {-r * 0.1} {-r * 1.06} Q {r * 0.84} {-r * 1.02} {r * 0.98} {-r * 0.26} Q {r * 0.76} {-r * 0.52} {r * 0.1} {-r * 0.58} Q {-r * 0.45} {-r * 0.58} {-r * 0.82} {-r * 0.06} Z",
                color,
                P["ink"],
                1.7,
            )
        )
    elif style == "straight":
        g.append(
            PA(
                f"M {-r * 0.98} {-r * 0.05} Q {-r * 1.0} {-r * 1.02} {0} {-r * 1.08} Q {r * 1.0} {-r * 1.02} {r * 0.98} {-r * 0.02} L {r * 0.72} {r * 0.48} L {r * 0.5} {-r * 0.2} Q {0} {-r * 0.62} {-r * 0.5} {-r * 0.2} L {-r * 0.72} {r * 0.36} Z",
                color,
                P["ink"],
                1.7,
            )
        )
        g.append(
            PA(
                f"M {-r * 0.15} {-r * 1.0} L {-r * 0.32} {-r * 0.25}",
                "none",
                "#5E534C",
                1.2,
                0.6,
            )
        )
        g.append(
            PA(
                f"M {r * 0.28} {-r * 0.98} L {r * 0.36} {-r * 0.28}",
                "none",
                "#5E534C",
                1.2,
                0.5,
            )
        )
    elif style == "bun":
        g.append(C(0, -r * 1.04, r * 0.44, color, P["ink"], 1.7))
        g.append(
            PA(
                f"M {-r * 0.96} {-r * 0.02} Q {-r * 0.98} {-r * 0.86} {0} {-r * 0.96} Q {r * 0.98} {-r * 0.86} {r * 0.96} {-r * 0.02} Q {r * 0.55} {-r * 0.42} {0} {-r * 0.44} Q {-r * 0.6} {-r * 0.42} {-r * 0.96} {-r * 0.02} Z",
                color,
                P["ink"],
                1.7,
            )
        )
    elif style == "cap":
        cap = cap or "#6A675E"
        g.append(
            PA(
                f"M {-r * 0.96} {-r * 0.26} Q {-r * 0.92} {-r * 0.95} {0} {-r * 1.02} Q {r * 0.92} {-r * 0.95} {r * 0.96} {-r * 0.26} Z",
                cap,
                P["ink"],
                1.8,
            )
        )
        g.append(
            PA(
                f"M {r * 0.2} {-r * 0.3} Q {r * 1.1} {-r * 0.34} {r * 1.42} {-r * 0.12} Q {r * 0.94} {-r * 0.08} {r * 0.2} {-r * 0.16} Z",
                cap,
                P["ink"],
                1.8,
            )
        )
        g.append(
            PA(
                f"M {-r * 0.55} {-r * 0.88} q {r * 0.4} {-r * 0.1} {r * 0.8} {-r * 0.02}",
                "none",
                P["cream"],
                1.2,
                0.3,
            )
        )
        # sideburn/hair
        g.append(
            PA(
                f"M {-r * 0.9} {-r * 0.22} q {-r * 0.1} {r * 0.28} {r * 0.07} {r * 0.38}",
                "none",
                color,
                2.2,
                0.75,
            )
        )
    return "".join(g)


def feet_shape(
    kind, x, y, facing=1, skin=None, shoe_col=None, stripes=True, scale_foot=1.0
):
    """Draw a foot at ankle (x,y). facing=1 toe points +x."""
    skin = skin or P["skin"]
    shoe_col = shoe_col or P["leather"]
    g = []
    if kind == "bare":
        d = f"M {x - 5} {y - 2} q {4 * facing} {-2} {9 * facing} {0} q {8 * facing} {1} {12 * facing} {4} q {1 * facing} {3.6} {-7 * facing} {3.6} l {-14 * facing} 0 Z"
        g.append(PA(d, skin, P["ink"], 1.8))
        if stripes:
            g.append(
                PA(
                    f"M {x + 1} {y + 0.4} l {5.5 * facing} {-1.8}",
                    "none",
                    P["chalk"],
                    1.35,
                    0.95,
                )
            )
            g.append(
                PA(
                    f"M {x + 2.5} {y + 2.9} l {5.5 * facing} {-1.6}",
                    "none",
                    P["chalk"],
                    1.35,
                    0.9,
                )
            )
        # toe hint
        g.append(
            PA(
                f"M {x + 12 * facing} {y + 2.5} l {2 * facing} {1.2}",
                "none",
                P["ink_soft"],
                0.9,
                0.55,
            )
        )
    elif kind == "shoe":
        d = f"M {x - 6} {y - 2} l {11 * facing} 0 q {6 * facing} {0} {11 * facing} {4} l {1 * facing} {3} l {-23 * facing} 1 Z"
        g.append(PA(d, shoe_col, P["ink"], 1.8))
        g.append(
            PA(f"M {x - 5} {y + 4} l {22 * facing} {-1}", "none", P["ink"], 1.6, 0.75)
        )
        if stripes:
            g.append(
                PA(
                    f"M {x + 1} {y + 0.6} l {4 * facing} {2.6}",
                    "none",
                    P["chalk"],
                    1.8,
                    0.95,
                )
            )
            g.append(
                PA(
                    f"M {x + 5} {y + 0.4} l {4 * facing} {2.4}",
                    "none",
                    P["chalk"],
                    1.8,
                    0.95,
                )
            )
    else:  # sandal/plain shoe adult
        col = P["leather_l"] if kind == "sandal" else P["leather_d"]
        g.append(
            PA(
                f"M {x - 6} {y - 2} q {6 * facing} {-2} {12 * facing} {0} q {7 * facing} {2} {8 * facing} {4} q {-2 * facing} {3} {-20 * facing} {2} Z",
                col,
                P["ink"],
                1.8,
            )
        )
        if kind == "sandal":
            g.append(
                PA(
                    f"M {x - 2} {y + 0.5} l {6 * facing} 2 M {x + 5} {y + 0.2} l {5 * facing} 2",
                    "none",
                    P["leather"],
                    1.4,
                )
            )
    return "".join(g)


def draw_person(
    x,
    y,
    s=1.0,
    kind="nono",
    pose="stand",
    facing=1,
    mood="smile",
    feet=None,
    shoes="none",
    chalk_feet=True,
    chalk_shoes=False,
    shadow=True,
    shadow_op=0.22,
    hair_override=None,
    cloth=False,
    clean=None,
    extra="",
):
    cfg = dict(CFG[kind])
    s = s * cfg.get("height", 1.0)  # cast height lock
    if hair_override:
        cfg["hair"] = hair_override
    p = POSES[pose] if isinstance(pose, str) else pose
    if feet is None:
        feet = (
            "shoes" if shoes == "new" else ("shoe" if shoes == "plain" else cfg["foot"])
        )
    r = 11.4
    dy = p["dy"]
    g = []
    # shadow (in world coords)
    if shadow:
        g.append(
            E(
                x + 5 * s * facing,
                y + 3 * s,
                22 * s,
                5.2 * s,
                P["shadow_d"] if feet != "bare" else P["shadow"],
                op=shadow_op,
            )
        )
    inner = []
    # back arm first
    arm_back = p["armL"] if facing == 1 else p["armR"]
    arm_front = p["armR"] if facing == 1 else p["armL"]
    # back leg
    legL = [(px, py + dy) for px, py in p["legL"]]
    legR = [(px, py + dy) for px, py in p["legR"]]
    # if facing -1 we mirror via outer transform, so use unflipped coords
    # legs (back first)
    inner.append(limb(legL, cfg["skin_d"] if kind != "nono" else cfg["skin"], 5.6, 1.5))
    inner.append(limb(legR, cfg["skin"], 5.8, 1.5))
    # shorts
    sy = -42 + dy
    shorts_col = cfg["shorts"]
    d_shorts = f"M -11 {sy} L 11 {sy} L 12 {sy + 15} L 3 {sy + 16} L 1 {sy + 9} L -1 {sy + 9} L -3 {sy + 16} L -12 {sy + 15} Z"
    inner.append(PA(d_shorts, shorts_col, P["ink"], 2.0))
    # patch / crease
    inner.append(
        PA(
            f"M 3 {sy + 4} l 5 0 l 0 5 l -5 0 Z",
            cfg["shorts_d"],
            P["ink_soft"],
            0.8,
            0.55,
        )
    )
    inner.append(PA(f"M -8 {sy + 9} l 4 4", "none", cfg["shorts_d"], 1.0, 0.7))
    # upper body group rotates around hip
    upper = []
    sh_y = -76 + dy
    # torso
    torso_d = f"M -12 {sh_y} Q 0 {sh_y - 4} 12 {sh_y} L 10 {sy + 1} Q 0 {sy + 3} -10 {sy + 1} Z"
    top_col, detail = cfg["top"], cfg["detail"]
    upper.append(PA(torso_d, top_col, P["ink"], 2.2))
    # yellow detail / top details
    if detail == "nono":
        upper.append(
            PA(
                f"M -12 {sh_y + 4} Q 0 {sh_y + 11} 12 {sh_y + 4}",
                "none",
                cfg["top2"],
                2.2,
                0.95,
            )
        )
        upper.append(
            PA(
                f"M -10 {sy - 10} Q 0 {sy - 6} 10 {sy - 10}",
                "none",
                cfg["top2"],
                3.4,
                0.9,
            )
        )
        upper.append(PA(f"M -4 {sh_y + 10} q 3 4 8 0", "none", P["yellow_l"], 1.4, 0.6))
        # worn patch / stitch
        upper.append(
            PA(
                f"M 4 {sh_y + 17} l 4 1 M -6 {sh_y + 24} l 3 1",
                "none",
                P["cream"],
                1.0,
                0.35,
            )
        )
    elif detail == "stripes":
        for i in range(3):
            yy = sh_y + 8 + i * 9
            upper.append(
                PA(f"M -11 {yy} Q 0 {yy + 2} 11 {yy}", "none", cfg["top2"], 2.4, 0.78)
            )
    elif detail == "keeper":
        upper.append(
            PA(f"M -11 {sh_y + 9} L 11 {sh_y + 9}", "none", cfg["top2"], 1.8, 0.45)
        )
        upper.append(PA(f"M 0 {sh_y + 1} L 0 {sy}", "none", cfg["shorts_d"], 1.0, 0.35))
    elif detail in ("blouse", "cardigan"):
        upper.append(
            PA(
                f"M -12 {sh_y + 3} Q -6 {sh_y + 22} -2 {sy} L 0 {sy} L 0 {sh_y + 4}",
                "none",
                cfg["top2"],
                3.0 if detail == "cardigan" else 1.6,
                0.8,
            )
        )
        upper.append(
            PA(
                f"M 12 {sh_y + 3} Q 6 {sh_y + 22} 2 {sy} L 0 {sy} L 0 {sh_y + 4}",
                "none",
                cfg["top2"],
                3.0 if detail == "cardigan" else 1.6,
                0.8,
            )
        )
    elif detail == "vest":
        upper.append(
            PA(
                f"M -12 {sh_y + 1} Q -7 {sh_y + 18} -5 {sy} M 12 {sh_y + 1} Q 7 {sh_y + 18} 5 {sy}",
                "none",
                P["ink_soft"],
                1.3,
                0.55,
            )
        )
        upper.append(PA(f"M 0 {sh_y + 2} L 0 {sy}", "none", P["ink_soft"], 1.1, 0.35))
    elif detail == "work":
        upper.append(
            PA(
                f"M 3 {sh_y + 15} l 4 0 l 0 4 l -4 0 Z",
                cfg["top2"],
                P["ink_soft"],
                0.8,
                0.55,
            )
        )
        if cfg.get("paint"):
            upper.append(E(-4, sh_y + 24, 3.5, 2.2, P["ochre_l"], op=0.7))
            upper.append(E(5, sy - 4, 2.8, 4, P["cream"], op=0.5))
    elif detail == "tee":
        upper.append(
            PA(
                f"M -5 {sh_y + 3} Q 0 {sh_y + 8} 5 {sh_y + 3}",
                "none",
                P["ink_soft"],
                1.3,
                0.4,
            )
        )
    # neck
    upper.append(limb([(0, sh_y - 1), (0, sh_y - 9)], cfg["skin_d"], 5.2, 1.4))
    # head group with tilt
    hx = 0
    hy = -94 + dy
    head_parts = []
    head_parts.append(hair_shape(cfg["hair_style"], r, cfg["hair"], cfg.get("cap")))
    head_parts.append(face(0, 0, r, mood, 0, cfg["skin"], cfg["skin_l"], cfg))
    # glasses
    if cfg.get("glasses"):
        head_parts.append(C(-r * 0.32, -r * 0.1, r * 0.26, "none", P["ink"], 1.6))
        head_parts.append(C(r * 0.32, -r * 0.1, r * 0.26, "none", P["ink"], 1.6))
        head_parts.append(L(-r * 0.06, -r * 0.1, r * 0.06, -r * 0.1, P["ink"], 1.4))
    upper.append(
        G("".join(head_parts), f"translate({hx},{hy}) rotate({p['head_tilt']})")
    )
    # arms over torso (front arm last)
    upper.append(limb(arm_back, cfg["skin"], 5.2, 1.5))
    upper.append(limb(arm_front, cfg["skin"], 5.4, 1.5))
    # hands as small circles at last point
    for arm in (arm_back, arm_front):
        hx_, hy_ = arm[-1]
        upper.append(C(hx_, hy_, 3.5, cfg["skin"], P["ink"], 1.4))
    # apply lean rotation around hip (0, -40+dy)
    inner.append(G("".join(upper), f"rotate({p['lean']} 0 {-40 + dy})"))
    # feet at ends of legs (draw after body, using leg final points)
    for leg, footkind in ((legL, feet), (legR, feet)):
        ax, ay = leg[-1]
        fx = ax + 2
        fy = ay + (2 if feet == "bare" else 2)
        # blend back foot slightly darker
        fc = cfg["skin_d"] if leg is legL else cfg["skin"]
        if footkind == "bare":
            inner.append(feet_shape("bare", fx, fy, 1, fc, stripes=chalk_feet))
        elif footkind == "shoe":
            inner.append(
                feet_shape(
                    "shoe", fx, fy, 1, fc, shoe_col=P["leather"], stripes=chalk_shoes
                )
            )
        elif footkind == "new":
            inner.append(
                feet_shape(
                    "shoe", fx, fy, 1, fc, shoe_col=P["leather_l"], stripes=chalk_shoes
                )
            )
        else:
            inner.append(feet_shape(footkind, fx, fy, 1, fc))
    # transform to world
    sx = s * facing
    # local hair/body outlines scale with outer transform
    g.append(
        G(
            "".join(inner),
            f"translate({f(x)},{f(y)}) scale({f(sx)},{f(s)})",
            extra=extra,
        )
    )
    return "".join(g)


# ---------------------------------------------------------------------------
# Props
# ---------------------------------------------------------------------------
def ball(x, y, r=16, shadow=True, rot=0, op=1):
    g = []
    if shadow:
        g.append(
            E(x + r * 0.25, y + r * 0.92, r * 1.05, r * 0.34, P["shadow_d"], op=0.28)
        )
    g.append(C(x, y, r, "#E5D5B4", P["ink"], max(1.6, r * 0.11), op))
    # patches
    for a, rr, col in [
        (0.2, 0.34, P["leather"]),
        (2.2, 0.28, P["leather_d"]),
        (4.2, 0.3, P["leather"]),
    ]:
        px = x + math.cos(a + rot) * r * 0.55
        py = y + math.sin(a + rot) * r * 0.5
        g.append(
            P_(
                [
                    (
                        px + math.cos(a + rot + k * 1.4) * r * rr,
                        py + math.sin(a + rot + k * 1.4) * r * rr * 0.9,
                    )
                    for k in range(5)
                ],
                col,
                P["ink"],
                r * 0.04,
                0.82 * op,
            )
        )
    g.append(
        PA(
            f"M {x - r * 0.72} {y - r * 0.12} Q {x} {y - r * 0.38} {x + r * 0.68} {y - r * 0.16}",
            "none",
            P["ink"],
            r * 0.05,
            0.55,
        )
    )
    g.append(
        PA(
            f"M {x - r * 0.55} {y + r * 0.25} Q {x} {y + r * 0.55} {x + r * 0.55} {y + r * 0.2}",
            "none",
            P["ink"],
            r * 0.045,
            0.45,
        )
    )
    # highlight
    g.append(
        E(
            x - r * 0.32,
            y - r * 0.36,
            r * 0.28,
            r * 0.14,
            P["white"],
            op=0.25 * op,
            extra=f'transform="rotate(-25 {x} {y})"',
        )
    )
    return "".join(g)


def sack(x, y, s=1.0, cans=False, lying=False, facing=1):
    """Burlap sack; origin bottom center on ground."""
    g = []
    if lying:
        g.append(E(x, y - 8 * s, 30 * s, 12 * s, P["shadow_d"], op=0.22))
        g.append(
            PA(
                f"M {x - 34 * s} {y - 2 * s} Q {x - 40 * s} {y - 22 * s} {x - 14 * s} {y - 26 * s} Q {x + 14 * s} {y - 34 * s} {x + 36 * s} {y - 18 * s} Q {x + 40 * s} {y - 4 * s} {x + 20 * s} {y} Z",
                "#B79C75",
                P["ink"],
                2.0 * s,
            )
        )
        g.append(
            PA(
                f"M {x - 28 * s} {y - 12 * s} Q {x - 10 * s} {y - 18 * s} {x + 8 * s} {y - 14 * s}",
                "none",
                P["leather"],
                1.2 * s,
                0.5,
            )
        )
        if cans:
            g.append(
                PA(
                    f"M {x + 20 * s} {y - 20 * s} l {8 * s} {-7 * s} l {7 * s} {4 * s} l {-8 * s} {6 * s} Z",
                    P["silver"],
                    P["ink"],
                    1.2 * s,
                )
            )
        return "".join(g)
    g.append(E(x, y - 1 * s, 22 * s, 5 * s, P["shadow_d"], op=0.22))
    body = f"M {x - 18 * s} {y} Q {x - 25 * s} {y - 32 * s} {x - 13 * s} {y - 46 * s} L {x - 8 * s} {y - 57 * s} Q {x} {y - 62 * s} {x + 8 * s} {y - 56 * s} L {x + 13 * s} {y - 46 * s} Q {x + 25 * s} {y - 32 * s} {x + 18 * s} {y} Z"
    g.append(PA(body, "#B79C75", P["ink"], 2.0 * s))
    # weave / folds
    g.append(
        PA(
            f"M {x - 14 * s} {y - 12 * s} Q {x} {y - 18 * s} {x + 15 * s} {y - 11 * s}",
            "none",
            P["leather"],
            1.3 * s,
            0.5,
        )
    )
    g.append(
        PA(
            f"M {x - 9 * s} {y - 38 * s} Q {x + 1 * s} {y - 33 * s} {x + 12 * s} {y - 37 * s}",
            "none",
            P["leather_l"],
            1.4 * s,
            0.55,
        )
    )
    g.append(
        PA(
            f"M {x - 5 * s} {y - 49 * s} l {9 * s} {-1 * s}",
            "none",
            P["leather_d"],
            1.8 * s,
            0.65,
        )
    )
    # tie
    g.append(
        PA(
            f"M {x - 8 * s} {y - 55 * s} q {8 * s} {4 * s} {16 * s} 0",
            "none",
            P["leather_d"],
            2.4 * s,
        )
    )
    if cans:
        g.append(
            PA(
                f"M {x + 10 * s} {y - 56 * s} l {10 * s} {-8 * s} l {7 * s} {5 * s} l {-10 * s} {7 * s} Z",
                P["silver"],
                P["ink"],
                1.4 * s,
            )
        )
        g.append(
            PA(
                f"M {x - 16 * s} {y - 54 * s} l {-7 * s} {-9 * s} l {7 * s} {-4 * s} l {5 * s} {6 * s} Z",
                P["silver_l"],
                P["ink"],
                1.2 * s,
            )
        )
    return "".join(g)


def crate(x, y, s=1.0, bottles=4, carried=False, handle=True):
    """Borrowed plastic crate; origin bottom center."""
    w, h = 62 * s, 32 * s
    g = []
    g.append(E(x, y + 1 * s, w * 0.55, 6 * s, P["shadow_d"], op=0.22))
    # bottles first (behind crate front)
    for i in range(bottles):
        bx = x - w * 0.36 + i * (w * 0.72 / max(1, bottles - 1)) if bottles > 1 else x
        bh = 42 * s
        by = y - h * 0.25
        g.append(
            PA(
                f"M {bx - 6 * s} {by} L {bx - 6 * s} {by - bh * 0.58} Q {bx - 6 * s} {by - bh * 0.72} {bx - 3 * s} {by - bh * 0.78} L {bx - 3 * s} {by - bh} L {bx + 3 * s} {by - bh} L {bx + 3 * s} {by - bh * 0.78} Q {bx + 6 * s} {by - bh * 0.72} {bx + 6 * s} {by - bh * 0.58} L {bx + 6 * s} {by} Z",
                P["green"],
                P["ink"],
                1.7 * s,
                0.95,
            )
        )
        g.append(
            PA(
                f"M {bx - 3.5 * s} {by - bh * 0.5} L {bx - 3.5 * s} {by - bh * 0.15}",
                "none",
                P["green_l"],
                1.5 * s,
                0.75,
            )
        )
        g.append(
            PA(f"M {bx - 3 * s} {by - bh} l {6 * s} 0", "none", P["leather_l"], 2.3 * s)
        )
        g.append(
            R(
                bx - 4 * s,
                by - bh * 0.44,
                8 * s,
                10 * s,
                P["cream"],
                P["ink_soft"],
                0.7 * s,
                op=0.55,
            )
        )
    # crate body (plastic slotted)
    g.append(
        PA(
            f"M {x - w / 2} {y - h} L {x + w / 2} {y - h} L {x + w / 2 - 5 * s} {y} L {x - w / 2 + 5 * s} {y} Z",
            "#7D8D8C",
            P["ink"],
            2.0 * s,
        )
    )
    for i in range(3):
        yy = y - h + 6 * s + i * 8 * s
        g.append(
            PA(
                f"M {x - w / 2 + 5 * s} {yy} L {x + w / 2 - 5 * s} {yy}",
                "none",
                P["ink_soft"],
                1.2 * s,
                0.5,
            )
        )
    for i in range(4):
        xx = x - w * 0.32 + i * w * 0.21
        g.append(
            R(
                xx,
                y - h + 4 * s,
                4 * s,
                h - 8 * s,
                P["cream"],
                P["ink_soft"],
                0.7 * s,
                rx=1 * s,
                op=0.22,
            )
        )
    # rim
    g.append(
        PA(
            f"M {x - w / 2 - 2 * s} {y - h} L {x + w / 2 + 2 * s} {y - h}",
            "none",
            P["ink"],
            3.2 * s,
        )
    )
    if handle:
        g.append(
            PA(
                f"M {x - w * 0.28} {y - h - 2 * s} q {w * 0.28} {-10 * s} {w * 0.56} 0",
                "none",
                P["ink"],
                2.4 * s,
            )
        )
    return "".join(g)


def can(x, y, s=1.0, col=None, rot=0, shadow=False):
    col = col or P["silver"]
    g = []
    if shadow:
        g.append(E(x, y + 10 * s, 7 * s, 2.2 * s, P["shadow_d"], op=0.25))
    g.append(
        G(
            R(-6 * s, -12 * s, 12 * s, 24 * s, col, P["ink"], 1.6 * s, rx=2.4 * s)
            + E(0, -12 * s, 5.4 * s, 1.8 * s, P["silver_l"], P["ink"], 1.2 * s)
            + E(0, 12 * s, 5.4 * s, 1.8 * s, P["silver_d"], P["ink"], 1.2 * s)
            + R(-6 * s, -4 * s, 12 * s, 7 * s, P["terracotta"], op=0.45)
            + PA(
                f"M {-2.6 * s} {-8 * s} L {-2.6 * s} {8 * s}",
                "none",
                P["white"],
                1.4 * s,
                0.45,
            ),
            f"translate({f(x)},{f(y)}) rotate({f(rot)})",
        )
    )
    return "".join(g)


def coin(x, y, r=5.0, stack=0, col=P["yellow_l"]):
    g = []
    for i in range(max(1, stack)):
        yy = y - i * r * 0.55
        g.append(
            E(x, yy, r, r * 0.34, col if i % 2 == 0 else P["ochre"], P["ink"], 0.9)
        )
        g.append(
            E(x - r * 0.25, yy - r * 0.08, r * 0.35, r * 0.1, P["amber_hi"], op=0.7)
        )
    return "".join(g)


def shoe_pair(
    x, y, s=1.0, new=False, chalk=False, cracked=True, side=True, single=False
):
    """Used football shoes on board / held. Origin center bottom. Toe points +x."""
    col = P["leather_l"] if new else P["leather"]
    dark = P["leather"] if new else P["leather_d"]
    hi = "#C19464" if new else "#8A5E42"
    g = []
    placements = (
        [(0, 0, 0)]
        if single
        else ([(-8, -13, -4), (12, 0, 1)] if side else [(-18, 0, 0), (18, 2, 0)])
    )
    for i, (dx, dy, rot) in enumerate(placements):
        shade = 1.0 if i == len(placements) - 1 else 0.82
        parts = []
        # upper shoe silhouette: heel counter, collar dip, tongue, instep, toe box
        parts.append(
            PA(
                "M -27 4 Q -29 -4 -25 -12 Q -21 -13 -17 -12 L -14 -8 Q -8 -7 -3 -9 Q 0 -20 9 -19 Q 15 -17 18 -9 Q 27 -8 34 1 Q 38 5 36 8 L -26 8 Z",
                col,
                P["ink"],
                1.9,
            )
        )
        # heel counter
        parts.append(
            PA(
                "M -27 3 Q -26 -7 -20 -11 L -14 -7 Q -17 0 -17 6 Z",
                dark,
                P["ink"],
                1.2,
                0.85,
            )
        )
        # toe cap seam
        parts.append(PA("M 21 -7 Q 26 -2 31 5 Q 25 2 18 4", "none", dark, 1.3, 0.8))
        # side panel stitch curve
        parts.append(PA("M -10 3 Q 2 -3 17 1", "none", dark, 1.1, 0.65))
        # tongue
        parts.append(
            PA(
                "M 2 -11 Q 7 -19 12 -16 Q 15 -11 13 -6 Q 7 -4 2 -6 Z",
                hi if not new else "#B88656",
                P["ink"],
                1.2,
            )
        )
        # laces across tongue/instep
        for k, lx in enumerate((-8, -3, 2, 7)):
            ly = -8 - k * 1.0 + (k * 0.6)
            parts.append(PA(f"M {lx} {ly} l 8 -5", "none", P["cream"], 1.5, 0.92))
        # sole plate + lugs
        parts.append(
            PA("M -28 7 Q 0 4 36 8 L 37 13 Q 2 10 -27 13 Z", "#3B2A22", P["ink"], 1.7)
        )
        for sx in (-21, -9, 4, 17, 28):
            parts.append(R(sx, 12.5, 6, 3.2, "#2E2019", rx=0.9))
        parts.append(PA("M -23 9.5 Q 2 7 31 10.5", "none", "#6A5242", 0.9, 0.7))
        # wear / cracks
        if cracked:
            parts.append(
                PA(
                    "M -13 4 l 6 -5 l 3 3 l 7 -5 M 16 2 l 5 3 l 2 -2",
                    "none",
                    dark,
                    1.1,
                    0.75,
                )
            )
            parts.append(PA("M -22 5 l 4 1 l 2 -2 M 9 6 l 5 1", "none", dark, 1.0, 0.6))
        else:
            parts.append(PA("M -16 4 Q 2 0 18 3", "none", P["chalk_dim"], 1.1, 0.35))
        # chalk stripes on sides of shoes (ending only)
        if chalk:
            parts.append(
                PA("M -3 -3 l 20 4 M 0 -8 l 19 4", "none", P["chalk"], 3.4, 0.96)
            )
            parts.append(PA("M 2 -1 l 15 3", "none", P["chalk_dim"], 1.4, 0.5))
        # subtle sheen
        parts.append(PA("M -15 -9 Q -2 -15 8 -14", "none", hi, 1.6, 0.45))
        g.append(
            G(
                "".join(parts),
                f"translate({f(x + dx * s)},{f(y + dy * s)}) rotate({rot}) scale({f(s)})",
                extra=f'opacity="{shade}"' if shade != 1 else "",
            )
        )
    return "".join(g)


def chalk_piece(x, y, s=1.0, rot=0, dust=True):
    g = G(
        R(-9 * s, -2.6 * s, 18 * s, 5.2 * s, P["chalk"], P["ink"], 1.2 * s, rx=2 * s)
        + R(-9 * s, -2.6 * s, 4 * s, 5.2 * s, P["chalk_dim"], rx=2 * s),
        f"translate({f(x)},{f(y)}) rotate({rot})",
    )
    if dust:
        rnd = random.Random(int(x + y) % 997)
        for _ in range(9):
            g += C(
                x + rnd.uniform(-22, 22),
                y + rnd.uniform(-12, 16),
                rnd.uniform(1.2, 2.8),
                P["chalk"],
                op=rnd.uniform(0.35, 0.8),
            )
    return g


def pouch(x, y, s=1.0, open_=True):
    g = [E(x, y + 1 * s, 22 * s, 5 * s, P["shadow_d"], op=0.22)]
    g.append(
        PA(
            f"M {x - 18 * s} {y} Q {x - 21 * s} {y - 25 * s} {x - 8 * s} {y - 32 * s} L {x - 5 * s} {y - 24 * s} L {x + 5 * s} {y - 24 * s} L {x + 8 * s} {y - 32 * s} Q {x + 21 * s} {y - 25 * s} {x + 18 * s} {y} Z",
            "#7B6A5B",
            P["ink"],
            1.9 * s,
        )
    )
    if open_:
        g.append(E(x, y - 25 * s, 9 * s, 3.5 * s, P["amber"], P["ink"], 1.2 * s))
    g.append(
        PA(
            f"M {x - 5 * s} {y - 28 * s} q {5 * s} {5 * s} {10 * s} 0",
            "none",
            P["leather_l"],
            1.8 * s,
        )
    )
    g.append(
        PA(
            f"M {x - 12 * s} {y - 10 * s} q {12 * s} {5 * s} {24 * s} {-2 * s}",
            "none",
            P["leather_d"],
            1.2 * s,
            0.55,
        )
    )
    return "".join(g)


def ball_trail(points, col=None, sw=2.4, op=0.42, dash="6 9"):
    d = "M " + " L ".join(f"{f(x)},{f(y)}" for x, y in points)
    return PA(d, "none", col or P["chalk"], sw, op, extra=f'stroke-dasharray="{dash}"')


def can_dust_cloud(x, y, s=1.0, op=0.25, seed=2):
    rnd = random.Random(seed)
    out = []
    for _ in range(8):
        out.append(
            C(
                x + rnd.uniform(-26, 26) * s,
                y + rnd.uniform(-12, 10) * s,
                rnd.uniform(6, 18) * s,
                P["cream"],
                op=rnd.uniform(op * 0.4, op),
            )
        )
    return G("".join(out), extra='filter="url(#blur4)"')


# ---------------------------------------------------------------------------
# Panels: held ground / ceiling helpers
# ---------------------------------------------------------------------------
def ground_shadow_court(body, mode="golden"):
    # subtle warm light/dust near ground
    body += E(900, 480, 380, 120, P["amber_hi"], op=0.10, extra='filter="url(#blur22)"')
    return body


def label_tag(text, x=24, y=24, size=14, color=P["ink"], bg=None, op=0.8):
    return ""
