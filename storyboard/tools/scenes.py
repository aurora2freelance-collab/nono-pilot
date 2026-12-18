#!/usr/bin/env python3
"""Background/scene builders for NONO storyboard (local SVG/code-driven)."""

from __future__ import annotations
import math, random
from stylekit import *


# ---------------------------------------------------------------------------
# Secondhand stall (tarp) — layered: back / front(board) / props
# ---------------------------------------------------------------------------
def stall_parts(variant="counter", mode="morning", uid="st", seed=8):
    cols = SKY.get(mode, SKY["morning"])
    defs = f"""
    <linearGradient id="sky_{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{cols[0]}"/><stop offset="55%" stop-color="{cols[1]}"/><stop offset="100%" stop-color="{cols[2]}"/>
    </linearGradient>
    <linearGradient id="tarp_{uid}" x1="0" y1="0" x2="0.2" y2="1">
      <stop offset="0%" stop-color="#6E8DA2"/><stop offset="45%" stop-color="#54758B"/><stop offset="100%" stop-color="#3F5D73"/>
    </linearGradient>
    <linearGradient id="wood_{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#B88A58"/><stop offset="60%" stop-color="#946B45"/><stop offset="100%" stop-color="#745034"/>
    </linearGradient>
    <linearGradient id="pave_{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#BDB29A"/><stop offset="100%" stop-color="#8D8473"/>
    </linearGradient>
    <radialGradient id="bulb_{uid}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFE9B5" stop-opacity="0.95"/><stop offset="38%" stop-color="#F2C477" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="#C87A3A" stop-opacity="0"/>
    </radialGradient>"""

    back = []
    # street behind
    back.append(R(0, 0, W, H, f"url(#sky_{uid})"))
    # distant wall / houses
    back.append(houses_row(370, -30, W + 30, seed + 2, 0.8, 0.55, False))
    back.append(R(0, 300, W, 120, "#C8A079"))
    # side street wall details (edges)
    back.append(R(0, 300, 180, 330, "#B36A4C", P["ink_soft"], 1.4))
    back.append(R(1100, 300, 180, 330, "#C69562", P["ink_soft"], 1.4))
    back.append(L(0, 380, 180, 386, P["ink_soft"], 1.2, 0.3))
    # pavement / ground
    back.append(R(0, 500, W, 220, f"url(#pave_{uid})"))
    for i in range(4):
        back.append(
            PA(
                f"M {80 + i * 230} 640 l 70 -12 l 58 9 M {140 + i * 210} 690 l 48 -9",
                "none",
                P["ink_soft"],
                1.3,
                0.25,
            )
        )
    # stall back interior
    top_y = 155 if variant == "counter" else 135
    back.append(
        P_(
            [(70, top_y + 55), (W - 70, top_y + 55), (W - 130, 540), (130, 540)],
            "#4D3C35",
            P["ink"],
            2.0,
            0.98,
        )
    )
    # subtle back shelves
    for sy in (260, 340, 420):
        back.append(R(140, sy, 1000, 11, "#7A5B42", P["ink_soft"], 1.2, op=0.9))
    # boxes / clutter on back shelves
    rnd = random.Random(seed)
    for i in range(11):
        bx = 170 + i * 88 + rnd.randint(-14, 14)
        by = rnd.choice([238, 318, 398])
        bw = rnd.randint(34, 62)
        bh = rnd.randint(20, 34)
        col = rnd.choice(["#8B6A4C", "#A57B54", "#75604E", "#987456", "#6E5B4B"])
        back.append(R(bx, by - bh, bw, bh, col, P["ink_soft"], 1.3, op=0.92))
        back.append(
            L(
                bx + 4,
                by - bh * 0.45,
                bx + bw - 4,
                by - bh * 0.45,
                P["ink_soft"],
                1.0,
                0.35,
            )
        )
    # hanging cloth/goods
    for hx, hc in [(240, "#9C7A5A"), (520, "#8C5A4A"), (980, "#6B7A78")]:
        back.append(
            PA(
                f"M {hx} {top_y + 70} l 26 6 l -4 54 l -24 -4 Z",
                hc,
                P["ink_soft"],
                1.3,
                0.85,
            )
        )
    # support poles
    for px in (86, W - 86):
        back.append(L(px, 110, px, 610, P["ink"], 6, 0.88))
        back.append(L(px, 110, px, 610, "#7A5A3E", 3.4, 0.85))
    # blue tarp canopy with folds
    tarp_bottom = 190 if variant == "counter" else 150
    tarp = f"M -20 -20 L {W + 20} -20 L {W + 20} {tarp_bottom - 20} Q 1120 {tarp_bottom + 42} 980 {tarp_bottom + 6} Q 820 {tarp_bottom + 52} 650 {tarp_bottom + 8} Q 480 {tarp_bottom + 50} 310 {tarp_bottom + 6} Q 150 {tarp_bottom + 42} -20 {tarp_bottom - 8} Z"
    back.append(PA(tarp, f"url(#tarp_{uid})", P["ink"], 2.6))
    # tarp folds and patches
    for fx, fw, fop in [
        (170, 26, 0.22),
        (440, 18, 0.18),
        (700, 28, 0.2),
        (960, 20, 0.18),
        (1140, 24, 0.2),
    ]:
        back.append(
            PA(
                f"M {fx} 0 Q {fx + 18} {tarp_bottom * 0.55} {fx - 8} {tarp_bottom + 6}",
                "none",
                "#2F4A5F",
                fw * 0.35,
                fop + 0.25,
            )
        )
        back.append(
            PA(
                f"M {fx + 22} 0 Q {fx + 34} {tarp_bottom * 0.55} {fx + 10} {tarp_bottom + 4}",
                "none",
                "#9CB6C6",
                fw * 0.24,
                fop,
            )
        )
    for px, py, prx, pry, pc in [
        (310, 70, 38, 24, "#8A6E5E"),
        (905, 52, 44, 20, "#8B735E"),
        (600, 118, 26, 14, "#7A6A60"),
    ]:
        back.append(E(px, py, prx, pry, pc, op=0.35))
    back.append(
        PA(
            f"M -20 {tarp_bottom - 26} Q 150 {tarp_bottom + 22} 310 {tarp_bottom - 2} Q 480 {tarp_bottom + 38} 650 {tarp_bottom} Q 820 {tarp_bottom + 38} 980 {tarp_bottom - 2} Q 1120 {tarp_bottom + 30} {W + 20} {tarp_bottom - 20}",
            "none",
            "#AAC3D2",
            3.0,
            0.35,
        )
    )
    # hanging cord + bulb (warmer at stall)
    bx, by = (930, 310) if variant == "counter" else (1010, 295)
    back.append(
        PA(
            f"M {bx} {tarp_bottom - 6} Q {bx - 8} {by - 70} {bx} {by - 12}",
            "none",
            P["ink"],
            2.2,
        )
    )
    back.append(C(bx, by, 56, f"url(#bulb_{uid})", op=0.9))
    back.append(C(bx, by, 11, P["amber_hi"], P["ink"], 1.8))
    back.append(R(bx - 5, by - 16, 10, 8, P["ink_soft"], rx=1.5))
    # little radio & stool on left/back
    if variant == "counter":
        back.append(R(150, 462, 74, 38, "#5F6A6B", P["ink"], 1.8, rx=3))
        back.append(C(170, 481, 11, "#3F4A4B", P["ink"], 1.3))
        back.append(R(191, 471, 25, 9, "#C4B89C", P["ink_soft"], 1.0, rx=1))
        back.append(L(160, 462, 152, 438, P["ink"], 1.8))
    else:
        back.append(
            P_(
                [(980, 505), (1014, 482), (1052, 505), (1046, 520), (986, 520)],
                "#7C8E90",
                P["ink"],
                1.7,
            )
        )
        back.append(
            L(1000, 520, 994, 568, P["ink"], 2.0)
            + L(1034, 520, 1040, 568, P["ink"], 2.0)
        )

    # front = wooden display board/counter
    front = []
    if variant == "counter":
        # counter front panel
        front.append(
            P_(
                [(238, 626), (1210, 626), (1245, 720), (200, 720)],
                "#6F4F36",
                P["ink"],
                2.2,
            )
        )
        for i in range(4):
            yy = 646 + i * 18
            front.append(L(228, yy, 1232, yy + 2, "#4E3727", 2.0, 0.5))
        # board top with perspective
        board = [(236, 510), (1180, 492), (1236, 626), (210, 640)]
        front.append(P_(board, f"url(#wood_{uid})", P["ink"], 2.4))
        for i in range(1, 6):
            t = i / 6
            front.append(
                L(
                    236 + (1180 - 236) * t * 0.4,
                    505,
                    210 + (1236 - 210) * t * 0.4,
                    636,
                    "#6F4C31",
                    1.4,
                    0.5,
                )
            )
        for i in range(4):
            t = (i + 1) / 5
            front.append(
                L(
                    236 - (26 * t),
                    510 + 130 * t,
                    1180 + 56 * t,
                    492 + 134 * t,
                    "#7B5739",
                    1.5,
                    0.55,
                )
            )
        # cloth edge draped on left
        front.append(
            PA(
                "M 236 510 Q 300 500 360 500 L 346 552 Q 280 550 228 575 Z",
                "#B85C38",
                P["ink"],
                1.8,
                0.92,
            )
        )
        front.append(PA("M 250 524 Q 290 518 336 518", "none", "#E3B23C", 3, 0.7))
        # foreground crate & shoes stacked (generic clutter at right edge)
        front.append(R(1136, 560, 80, 62, "#8D6A4C", P["ink"], 2.0, rx=3))
        front.append(L(1176, 560, 1176, 622, P["ink_soft"], 1.6, 0.6))
        front.append(L(1136, 590, 1216, 590, P["ink_soft"], 1.6, 0.6))
    else:
        # low table at right for wide stall
        board = [(742, 476), (1150, 468), (1182, 520), (718, 532)]
        front.append(
            P_(
                [(748, 530), (714, 532), (700, 650), (734, 650)],
                "#6B4A32",
                P["ink"],
                2.0,
            )
        )
        front.append(
            P_(
                [(1178, 520), (1206, 518), (1218, 642), (1186, 642)],
                "#6B4A32",
                P["ink"],
                2.0,
            )
        )
        front.append(P_(board, f"url(#wood_{uid})", P["ink"], 2.2))
        for i in range(1, 5):
            t = i / 5
            front.append(
                L(742 + 408 * t, 474, 718 + 464 * t, 532, "#7B5739", 1.3, 0.55)
            )
        front.append(L(730, 502, 1166, 495, "#6F4C31", 1.4, 0.45))
        # crate stack at left
        front.append(R(110, 460, 92, 82, "#8B684A", P["ink"], 2.0, rx=3))
        front.append(L(110, 498, 202, 498, P["ink_soft"], 1.5, 0.5))
        front.append(L(156, 460, 156, 542, P["ink_soft"], 1.5, 0.5))
        front.append(R(130, 410, 68, 50, "#9C7956", P["ink"], 1.8, rx=2))
        front.append(PA("M 144 410 Q 164 390 186 410", "none", P["leather_l"], 4, 0.8))
    return defs, "".join(back), "".join(front)


def stall_shoes_row(x=790, y=500, s=0.85, count=4, new=False):
    """Small shoes lined on a board for wide/counter backgrounds."""
    out = []
    for i in range(count):
        out.append(
            shoe_pair(
                x + i * 78 * s,
                y + (i % 2) * 4,
                s * (0.9 if i % 3 else 1.0),
                new=new,
                cracked=True,
            )
        )
    return "".join(out)


# ---------------------------------------------------------------------------
# Home interior (warm kitchen/living)
# ---------------------------------------------------------------------------
def home_parts(variant="wide", uid="hm", mode="late", seed=11):
    defs = f"""
    <linearGradient id="wall_{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#B67A52"/><stop offset="55%" stop-color="#CF9564"/><stop offset="100%" stop-color="#9C6648"/>
    </linearGradient>
    <linearGradient id="win_{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#3F4A6A"/><stop offset="60%" stop-color="#756487"/><stop offset="100%" stop-color="#C98D6C"/>
    </linearGradient>
    <linearGradient id="table_{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#9C6B45"/><stop offset="55%" stop-color="#7A4F34"/><stop offset="100%" stop-color="#553523"/>
    </linearGradient>
    <radialGradient id="lamp_{uid}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFE7AE" stop-opacity="1"/><stop offset="28%" stop-color="#F2C477" stop-opacity="0.62"/>
      <stop offset="65%" stop-color="#C87A3A" stop-opacity="0.18"/><stop offset="100%" stop-color="#C87A3A" stop-opacity="0"/>
    </radialGradient>"""
    back = [R(0, 0, W, H, f"url(#wall_{uid})")]
    # plaster blotches / wainscot
    rnd = random.Random(seed)
    for i in range(7):
        back.append(
            E(
                rnd.randint(60, 1220),
                rnd.randint(40, 520),
                rnd.randint(50, 150),
                rnd.randint(25, 70),
                rnd.choice(["#B7754F", "#D8A273", "#C18558"]),
                op=0.16,
            )
        )
    back.append(R(0, 480, W, 240, "#7E5541", op=0.55))
    back.append(L(0, 482, W, 482, P["ink_soft"], 2.0, 0.45))
    # window with fading dusk outside (left or center)
    wx, wy, ww, wh = (95, 110, 300, 265) if variant == "wide" else (60, 80, 250, 240)
    back.append(R(wx - 14, wy - 14, ww + 28, wh + 28, "#6B4632", P["ink"], 2.4, rx=4))
    back.append(R(wx, wy, ww, wh, f"url(#win_{uid})", P["ink"], 2.0))
    # roofs outside window
    back.append(
        P_(
            [
                (wx, wy + wh * 0.7),
                (wx + ww * 0.3, wy + wh * 0.48),
                (wx + ww * 0.55, wy + wh * 0.66),
                (wx + ww * 0.8, wy + wh * 0.42),
                (wx + ww, wy + wh * 0.65),
                (wx + ww, wy + wh),
                (wx, wy + wh),
            ],
            "#3F3A4C",
            P["ink_soft"],
            1.2,
            0.85,
        )
    )
    for k in range(3):
        gx = wx + 26 + k * 86
        back.append(R(gx, wy + wh * 0.74, 12, 13, P["amber_l"], op=0.8))
        back.append(
            E(
                gx + 6,
                wy + wh * 0.74 + 6,
                26,
                20,
                P["amber_l"],
                op=0.15,
                extra='filter="url(#blur10)"',
            )
        )
    back.append(L(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#6B4632", 7, 0.95))
    back.append(L(wx, wy + wh / 2, wx + ww, wy + wh / 2, "#6B4632", 6, 0.95))
    # curtain
    back.append(
        PA(
            f"M {wx - 12} {wy - 18} q 20 120 4 265 l 44 0 q -10 -130 8 -265 Z",
            "#C88B58",
            P["ink_soft"],
            1.4,
            0.75,
        )
    )
    # door (right)
    dx = 980 if variant == "wide" else 1020
    back.append(R(dx, 180, 175, 390, "#6A4736", P["ink"], 2.2, rx=3))
    back.append(R(dx + 16, 204, 143, 330, "#7C5440", P["ink_soft"], 1.6))
    back.append(C(dx + 30, 390, 5, P["ochre_l"], P["ink"], 1.0))
    # wall shelf with pots/cans
    if variant == "wide":
        sx = 500
        sy = 185
        back.append(R(sx, sy, 250, 10, "#6B4632", P["ink"], 1.8))
        for i, (pw, ph, col) in enumerate(
            [
                (28, 32, "#9C7B5B"),
                (24, 22, P["green"]),
                (20, 30, P["cream"]),
                (26, 18, P["terracotta"]),
            ]
        ):
            back.append(
                R(sx + 20 + i * 54, sy - ph, pw, ph, col, P["ink_soft"], 1.2, rx=2)
            )
    # hanging bulb (warm pool)
    lx, ly = (640, 195) if variant == "wide" else (820, 150)
    back.append(
        PA(f"M {lx} 0 Q {lx + 4} {ly - 80} {lx} {ly - 12}", "none", P["ink"], 2.2)
    )
    back.append(C(lx, ly, 165, f"url(#lamp_{uid})", op=1.0))
    back.append(C(lx, ly, 12, P["amber_hi"], P["ink"], 1.8))
    back.append(R(lx - 6, ly - 16, 12, 8, P["ink_soft"], rx=1.5))
    # warm/cool split gradient overlay
    front = []
    if variant == "wide":
        # foreground tabletop
        front.append(
            P_(
                [(115, 590), (1000, 566), (1280, 610), (1280, 720), (40, 720)],
                f"url(#table_{uid})",
                P["ink"],
                2.6,
            )
        )
        front.append(L(115, 590, 1000, 566, "#C08B5B", 2.6, 0.5))
        for xx in (260, 720):
            front.append(
                PA(f"M {xx} 655 l 110 -5 l -22 14 l -100 5 Z", "#4B3324", op=0.35)
            )
        # plate / bowl on table
        front.append(E(860, 636, 46, 13, "#D8C8A8", P["ink"], 1.8))
        front.append(E(860, 631, 30, 8, "#B85C38", op=0.55))
    return defs, "".join(back), "".join(front)


# ---------------------------------------------------------------------------
# Narrow bairro street / alley route
# ---------------------------------------------------------------------------
def bg_alley(mode="late", uid="al", seed=13, lookback=False):
    defs, sky = sky_layer(mode, (650, 170), uid, 0.75, 80)
    defs += f"""
    <linearGradient id="lane_{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#A99078"/><stop offset="55%" stop-color="#8D7764"/><stop offset="100%" stop-color="#66564B"/>
    </linearGradient>
    <linearGradient id="wallL_{uid}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#9C583F"/><stop offset="100%" stop-color="#C37455"/>
    </linearGradient>
    <linearGradient id="wallR_{uid}" x1="1" y1="0" x2="0" y2="0">
      <stop offset="0%" stop-color="#B67B4F"/><stop offset="100%" stop-color="#D59A64"/>
    </linearGradient>"""
    body = [sky]
    # distant end of street: houses + tree/haze
    body.append(R(0, 350, W, 170, "#CDAE86", op=0.55))
    body.append(houses_row(440, 380, 920, seed + 2, 0.8, 0.9, False))
    body.append(mango_tree(870, 455, 0.85, flip=1))
    # back to ground base
    body.append(R(0, 440, W, 280, f"url(#lane_{uid})"))
    # left wall (perspective)
    left_wall = [(0, -10), (470, 250), (470, 470), (0, 720)]
    body.append(P_(left_wall, f"url(#wallL_{uid})", P["ink"], 2.8))
    # right wall
    right_wall = [(1280, -10), (800, 260), (800, 470), (1280, 720)]
    body.append(P_(right_wall, f"url(#wallR_{uid})", P["ink"], 2.8))
    # wall texture / azulejo fragments / cracks
    for i in range(6):
        yy = 60 + i * 96
        body.append(
            PA(
                f"M 0 {yy} l {300 - i * 24} {100 + i * 6}",
                "none",
                P["ink_soft"],
                1.3,
                0.24,
            )
        )
        body.append(
            PA(
                f"M 1280 {yy + 20} l {-290 + i * 18} {94 + i * 4}",
                "none",
                P["ink_soft"],
                1.3,
                0.24,
            )
        )
    # azulejo tile patch on left wall
    for r in range(3):
        for c in range(4):
            tx = 44 + c * 26 + r * 20
            ty = 188 + r * 26 + c * 10
            body.append(
                P_(
                    [(tx, ty), (tx + 20, ty + 9), (tx + 20, ty + 26), (tx, ty + 17)],
                    "#7FA4B2" if (r + c) % 2 else "#D8DED6",
                    P["ink_soft"],
                    0.8,
                    0.62,
                )
            )
    # windows / doors on walls
    body.append(
        P_([(60, 330), (190, 394), (190, 650), (60, 720)], "#5D4337", P["ink"], 2.0)
    )
    body.append(
        P_(
            [(78, 350), (172, 400), (172, 625), (78, 684)],
            "#6F5140",
            P["ink_soft"],
            1.4,
        )
    )
    body.append(C(160, 542, 4.5, P["ochre_l"], P["ink"], 0.9))
    body.append(
        P_([(232, 226), (322, 270), (322, 402), (232, 372)], "#7A9CB0", P["ink"], 2.0)
    )
    body.append(
        P_(
            [(244, 242), (310, 276), (310, 386), (244, 362)],
            "#E3D6BA",
            P["ink_soft"],
            1.2,
            0.55,
        )
    )
    body.append(L(272, 254, 272, 372, P["ink_soft"], 1.8, 0.7))
    body.append(
        P_(
            [(1048, 270), (1138, 224), (1138, 372), (1048, 404)],
            "#6E95AA",
            P["ink"],
            2.0,
        )
    )
    body.append(
        P_(
            [(1060, 278), (1126, 244), (1126, 380), (1060, 398)],
            "#E9D8B8",
            P["ink_soft"],
            1.2,
            0.55,
        )
    )
    body.append(L(1094, 260, 1094, 390, P["ink_soft"], 1.8, 0.7))
    body.append(
        P_(
            [(1010, 416), (1150, 386), (1150, 694), (1010, 720)],
            "#5F4D42",
            P["ink"],
            2.0,
        )
    )
    # ground perspective cracks / puddles
    for i in range(6):
        body.append(
            PA(
                f"M {560 - i * 44} {520 + i * 28} l {130 + i * 24} {8 - i * 2} l {80 - i * 6} {-8 + i * 2}",
                "none",
                P["ink_soft"],
                1.4,
                0.2,
            )
        )
    body.append(E(640, 640, 140, 23, "#58728A", op=0.18))
    # overhead laundry lines and cables
    body.append(
        PA(
            "M 0 92 Q 310 170 640 150 Q 980 126 1280 70",
            "none",
            P["ink_soft"],
            2.0,
            0.58,
        )
    )
    body.append(
        PA(
            "M 0 132 Q 360 195 640 178 Q 960 160 1280 120",
            "none",
            P["ink_soft"],
            1.5,
            0.45,
        )
    )
    for i, (cx, cy, col) in enumerate(
        [
            (330, 172, P["cream"]),
            (410, 178, P["cobalt_l"]),
            (790, 165, P["terracotta_l"]),
            (880, 156, P["yellow"]),
            (960, 148, P["cream"]),
        ]
    ):
        if i % 2 == 0:
            body.append(
                P_(
                    [
                        (cx, cy),
                        (cx + 32, cy + 2),
                        (cx + 34, cy + 36),
                        (cx + 20, cy + 32),
                        (cx + 18, cy + 52),
                        (cx - 4, cy + 49),
                        (cx + 1, cy + 28),
                    ],
                    col,
                    P["ink_soft"],
                    1.1,
                    0.85,
                )
            )
        else:
            body.append(R(cx, cy, 28, 38, col, P["ink_soft"], 1.1, rx=2, op=0.85))
    # potted plants / stoop
    body.append(
        P_(
            [(206, 520), (252, 520), (246, 566), (212, 566)],
            P["terracotta"],
            P["ink"],
            1.8,
        )
    )
    body.append(E(230, 505, 26, 22, P["green"], P["ink_soft"], 1.2, 0.9))
    body.append(E(250, 498, 18, 15, P["green_l"], op=0.8))
    # awning small on right wall
    body.append(
        P_(
            [(980, 420), (1180, 392), (1176, 430), (976, 458)],
            "#B85C38",
            P["ink"],
            1.8,
            0.86,
        )
    )
    # light shaft / warm glow from upper right
    body.append(
        P_(
            [(1280, 0), (720, 360), (860, 520), (1280, 240)],
            P["amber_hi"],
            op=0.12,
            extra='filter="url(#blur10)"',
        )
    )
    return defs, "".join(body)


# ---------------------------------------------------------------------------
# Snack stand (lanchonete)
# ---------------------------------------------------------------------------
def bg_snack(uid="sn", seed=17):
    defs = f"""
    <linearGradient id="sky_{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#D7D1C2"/><stop offset="55%" stop-color="#EAD3AF"/><stop offset="100%" stop-color="#EFC28D"/>
    </linearGradient>
    <linearGradient id="counter_{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#C59460"/><stop offset="60%" stop-color="#9B6E46"/><stop offset="100%" stop-color="#704D34"/>
    </linearGradient>
    <linearGradient id="awning_{uid}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#C86444"/><stop offset="50%" stop-color="#D97F56"/><stop offset="100%" stop-color="#B8553B"/>
    </linearGradient>"""
    body = [R(0, 0, W, H, f"url(#sky_{uid})")]
    body.append(houses_row(380, -30, W + 30, seed, 0.95, 0.75, False))
    body.append(R(0, 390, W, 110, "#BC8866"))
    body.append(R(0, 500, W, 220, "#B9A48A"))
    # lanchonete structure back wall
    body.append(R(60, 140, 860, 470, "#E3C99E", P["ink"], 2.4))
    body.append(R(60, 140, 860, 470, "#B87B55", P["ink"], 2.4, op=0.22))
    # painted wall stripe
    body.append(R(60, 440, 860, 28, "#B85C38", op=0.72))
    # shelves with bottles and cans
    for sy in (285, 360):
        body.append(R(140, sy, 520, 10, "#7A5438", P["ink"], 1.8))
    rnd = random.Random(seed)
    for i in range(7):
        bx = 168 + i * 66
        bh = rnd.randint(32, 44)
        body.append(
            PA(
                f"M {bx - 8} {279} l 0 {-bh * 0.55} q 0 -8 5 -10 l 0 {-bh * 0.28} l 6 0 l 0 {bh * 0.28} q 5 2 5 10 l 0 {bh * 0.55} Z",
                P["green"],
                P["ink"],
                1.5,
            )
        )
        body.append(PA(f"M {bx - 4} {262} l 0 {12}", "none", P["green_l"], 1.2, 0.8))
    for i in range(8):
        body.append(can(176 + i * 61, 350, 0.7))
    # fryer/steam station
    body.append(R(150, 455, 150, 95, "#7B8586", P["ink"], 2.0, rx=3))
    body.append(E(225, 455, 68, 15, "#525B5C", P["ink"], 1.6))
    body.append(E(225, 470, 38, 10, P["amber"], op=0.65))
    # steam wisps
    for sx, sw, sop in [(198, 16, 0.4), (238, 20, 0.32), (260, 12, 0.28)]:
        body.append(
            PA(
                f"M {sx} 440 C {sx - 28} 385 {sx + 30} 350 {sx + 2} 290 S {sx + 22} 220 {sx + 8} 170",
                "none",
                "#F6EEDC",
                sw,
                sop,
                extra='filter="url(#blur4)"',
            )
        )
    # awning canopy
    body.append(
        P_(
            [(36, 110), (940, 100), (908, 205), (70, 210)],
            f"url(#awning_{uid})",
            P["ink"],
            2.6,
        )
    )
    for i in range(1, 8):
        x0 = 36 + (904 * i / 8)
        body.append(L(x0, 112, 70 + (838 * i / 8), 208, "#F1DDBB", 5, 0.3))
    # scalloped awning edge
    body.append(
        PA(
            "M 60 206 q 42 34 84 0 q 42 34 84 0 q 42 34 84 0 q 42 34 84 0 q 42 34 84 0 q 42 34 84 0 q 42 34 84 0 q 42 34 84 0 q 42 34 84 0 q 42 34 84 0 L 920 204 Z",
            "#C86444",
            P["ink"],
            2.2,
            0.94,
        )
    )
    # support posts
    for px in (72, 914):
        body.append(L(px, 204, px, 600, P["ink"], 5.5, 0.9))
    # vendor hatch / dark kitchen interior
    body.append(R(520, 230, 300, 230, "#4B3A31", P["ink"], 2.2))
    body.append(R(540, 250, 260, 190, "#5C473A", op=0.8))
    # hanging lamp
    body.append(L(640, 140, 640, 220, P["ink"], 2.2))
    body.append(C(640, 242, 80, P["amber_l"], op=0.35, extra='filter="url(#blur10)"'))
    body.append(C(640, 232, 11, P["amber_hi"], P["ink"], 1.8))
    # counter
    body.append(
        P_(
            [(320, 505), (940, 500), (980, 620), (280, 626)],
            f"url(#counter_{uid})",
            P["ink"],
            2.4,
        )
    )
    body.append(
        P_([(300, 618), (958, 610), (980, 720), (270, 720)], "#7A5539", P["ink"], 2.2)
    )
    for i in range(4):
        yy = 646 + i * 18
        body.append(L(288, yy, 966, yy - 4, "#543925", 2.0, 0.5))
    # plastic stools / table at right foreground
    body.append(
        P_(
            [(1010, 590), (1090, 580), (1110, 610), (1022, 622)],
            "#6C8D98",
            P["ink"],
            1.8,
        )
    )
    body.append(
        L(1034, 610, 1020, 690, P["ink"], 2.2) + L(1090, 610, 1102, 684, P["ink"], 2.2)
    )
    # hand-painted sign (no readable text, just strokes)
    body.append(
        P_(
            [(560, 130), (770, 126), (774, 168), (562, 172)],
            "#E7D4AF",
            P["ink"],
            1.8,
            0.9,
        )
    )
    for i in range(4):
        body.append(
            PA(
                f"M {580 + i * 42} 158 q 12 -18 24 0",
                "none",
                P["terracotta"],
                2.4,
                0.65,
            )
        )
    return defs, "".join(body)


# ---------------------------------------------------------------------------
# Neighbor window facade
# ---------------------------------------------------------------------------
def bg_neighbor_window(uid="nb", seed=19):
    defs = f"""
    <linearGradient id="wall_{uid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#C87A54"/><stop offset="60%" stop-color="#B66748"/><stop offset="100%" stop-color="#96523C"/>
    </linearGradient>
    <linearGradient id="glass_{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#384154"/><stop offset="100%" stop-color="#5F5A68"/>
    </linearGradient>"""
    body = [R(0, 0, W, H, f"url(#wall_{uid})")]
    rnd = random.Random(seed)
    for i in range(8):
        body.append(
            E(
                rnd.randint(0, W),
                rnd.randint(0, H),
                rnd.randint(60, 180),
                rnd.randint(30, 80),
                rnd.choice(["#D28A64", "#A55D45", "#C77D58", "#B36B4D"]),
                op=0.16,
            )
        )
    # wall weather streaks
    for x in (70, 310, 1010, 1180):
        body.append(
            PA(
                f"M {x} 0 q 24 160 -8 330 q -18 130 8 260",
                "none",
                P["ink_soft"],
                2.0,
                0.14,
            )
        )
    # lower wall / sidewalk
    body.append(R(0, 610, W, 110, "#9A8B78"))
    body.append(L(0, 610, W, 610, P["ink_soft"], 2.2, 0.4))
    body.append(R(0, 590, W, 24, "#8A6E5C", P["ink_soft"], 1.6, op=0.85))
    # window frame center-right
    wx, wy, ww, wh = 610, 150, 360, 360
    body.append(R(wx - 22, wy - 22, ww + 44, wh + 44, "#E3D2B3", P["ink"], 2.6, rx=4))
    body.append(R(wx, wy, ww, wh, f"url(#glass_{uid})", P["ink"], 2.2))
    # warm interior behind glass
    body.append(R(wx, wy, ww, wh, P["amber"], op=0.22))
    body.append(
        E(
            wx + ww * 0.3,
            wy + wh * 0.35,
            90,
            70,
            P["amber_l"],
            op=0.25,
            extra='filter="url(#blur10)"',
        )
    )
    # window mullions
    body.append(L(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#E3D2B3", 9, 0.96))
    body.append(L(wx, wy + wh / 2, wx + ww, wy + wh / 2, "#E3D2B3", 9, 0.96))
    # blue shutters
    body.append(
        P_(
            [
                (wx - 94, wy - 10),
                (wx - 26, wy - 18),
                (wx - 26, wy + wh + 18),
                (wx - 94, wy + wh + 10),
            ],
            "#4F7A93",
            P["ink"],
            2.2,
        )
    )
    body.append(
        P_(
            [
                (wx + ww + 26, wy - 18),
                (wx + ww + 94, wy - 10),
                (wx + ww + 94, wy + wh + 10),
                (wx + ww + 26, wy + wh + 18),
            ],
            "#4F7A93",
            P["ink"],
            2.2,
        )
    )
    for i in range(1, 5):
        yy = wy + i * wh / 5
        body.append(L(wx - 88, yy, wx - 34, yy + 2, "#35596E", 2.0, 0.6))
        body.append(L(wx + ww + 34, yy + 2, wx + ww + 88, yy, "#35596E", 2.0, 0.6))
    # sill + potted plant
    body.append(R(wx - 44, wy + wh + 14, ww + 88, 24, "#D8C4A2", P["ink"], 2.2, rx=3))
    body.append(
        P_(
            [
                (wx + 14, wy + wh + 14),
                (wx + 62, wy + wh + 14),
                (wx + 54, wy + wh - 32),
                (wx + 22, wy + wh - 32),
            ],
            P["terracotta"],
            P["ink"],
            2.0,
        )
    )
    for dx, dy, r in [(-22, -48, 20), (16, -62, 24), (46, -44, 18), (-2, -78, 18)]:
        body.append(
            E(
                wx + 38 + dx,
                wy + wh + dy,
                r,
                r * 0.8,
                P["green"],
                P["ink_soft"],
                1.3,
                0.92,
            )
        )
    # wall number/letter looks like painted strokes (no readable text)
    body.append(
        E(wx - 150, 250, 28, 22, None if False else "#E3D2B3", P["ink"], 0.0, 0.0)
    )
    # little shelf under window
    body.append(R(wx + 20, 552, 240, 10, "#6B4632", P["ink"], 1.8))
    body.append(R(wx + 36, 528, 36, 24, "#8B684A", P["ink"], 1.5, rx=2))
    body.append(PA(f"M {wx + 78} 542 q 18 -20 36 0", "none", P["ink_soft"], 2, 0.7))
    return defs, "".join(body)


# ---------------------------------------------------------------------------
# Morning pavement outside stall / simple street for s32
# ---------------------------------------------------------------------------
def bg_pavement(uid="pv", seed=21):
    defs, sky = sky_layer("morning", (980, 150), uid, 0.55, 80)
    body = [sky]
    body.append(houses_row(390, -30, W + 30, seed, 0.9, 0.78, False))
    body.append(R(0, 390, W, 110, "#C5947A", op=0.9))
    body.append(R(0, 500, W, 220, "#BEB29C"))
    body.append(L(0, 500, W, 500, P["ink_soft"], 2.0, 0.35))
    # paving joints
    for i in range(7):
        body.append(
            PA(f"M {i * 210 - 40} 520 l 90 200", "none", P["ink_soft"], 1.5, 0.2)
        )
    for i in range(3):
        body.append(
            PA(
                f"M 0 {560 + i * 44} l {W} {-6 + i * 2}",
                "none",
                P["ink_soft"],
                1.3,
                0.18,
            )
        )
    # blurred tarp stall frame on far left/background
    body.append(
        P_(
            [(40, 120), (470, 104), (450, 480), (20, 490)],
            "#58788E",
            P["ink"],
            2.2,
            0.8,
        )
    )
    body.append(
        P_(
            [(50, 470), (470, 460), (500, 600), (20, 616)],
            "#8D6545",
            P["ink"],
            2.0,
            0.78,
        )
    )
    body.append(L(470, 110, 470, 600, P["ink"], 5, 0.7))
    # boxes
    body.append(R(330, 420, 76, 56, "#8B684A", P["ink"], 1.8, rx=2))
    # warm morning light wash
    body.append(
        E(1040, 240, 330, 240, P["amber_hi"], op=0.16, extra='filter="url(#blur22)"')
    )
    return defs, "".join(body)
