#!/usr/bin/env python3
"""47 NONO storyboard panel builders (code-driven SVG)."""

from __future__ import annotations
import math, random
from stylekit import *
from scenes import *


# ---------------------------------------------------------------------------
# Small custom pose helpers
# ---------------------------------------------------------------------------
EXTRA_POSES = {
    "reach_shoes": mkpose(
        lean=14,
        head_tilt=7,
        armL=[(-11, -74), (-16, -62), (-14, -50)],
        armR=[(11, -74), (29, -63), (48, -54)],
        legL=[(-5, -40), (-7, -21), (-9, -4)],
        legR=[(5, -40), (7, -21), (9, -4)],
    ),
    "walk_sad": mkpose(
        lean=4,
        head_tilt=13,
        armL=[(-11, -74), (-14, -62), (-12, -50)],
        armR=[(11, -74), (13, -62), (12, -50)],
        legL=[(-5, -40), (-8, -21), (-12, -4)],
        legR=[(5, -40), (8, -22), (11, -4)],
    ),
    "stumble": mkpose(
        lean=17,
        head_tilt=-5,
        armL=[(-11, -74), (-23, -68), (-29, -58)],
        armR=[(11, -74), (23, -66), (29, -55)],
        legL=[(-5, -40), (-10, -25), (-14, -11)],
        legR=[(5, -40), (14, -28), (22, -18)],
    ),
    "kneel_chalk": mkpose(
        lean=15,
        head_tilt=10,
        dy=14,
        armL=[(-11, -64), (-4, -43), (7, -29)],
        armR=[(11, -64), (18, -44), (22, -23)],
        legL=[(-5, -26), (-15, -17), (-25, -4)],
        legR=[(5, -26), (16, -14), (14, -3)],
    ),
    "hand_on_hip": mkpose(
        armL=[(-11, -74), (-20, -65), (-10, -55)],
        armR=[(11, -74), (16, -62), (15, -50)],
    ),
    "wave_back": mkpose(
        lean=2,
        head_tilt=-6,
        armL=[(-11, -74), (-20, -86), (-18, -102)],
        armR=[(11, -74), (16, -62), (15, -49)],
    ),
}
for k, v in EXTRA_POSES.items():
    POSES[k] = v


def big_foot(
    cx,
    cy,
    w=150,
    h=240,
    flip=1,
    stripes=2,
    skin=None,
    skin_l=None,
    rot=0,
    chalk_op=0.95,
    leg_ext=1.38,
):
    """Top/3-4 view large bare foot; origin at foot center-top-ish (cx, cy=top)."""
    skin = skin or P["skin"]
    skin_l = skin_l or P["skin_l"]
    parts = []
    # leg / ankle rising out of top
    parts.append(
        PA(
            f"M {-w * 0.24} {-h * leg_ext} Q {-w * 0.24} {-h * 0.5} {-w * 0.28} {-h * 0.02} L {w * 0.28} {-h * 0.02} Q {w * 0.24} {-h * 0.5} {w * 0.26} {-h * leg_ext} Z",
            skin,
            P["ink"],
            5.0,
        )
    )
    # foot body (narrower heel to wide ball, rounded toes)
    parts.append(
        PA(
            f"M {-w * 0.28} {-h * 0.04} Q {-w * 0.44} {h * 0.34} {-w * 0.38} {h * 0.7} Q {-w * 0.32} {h * 0.94} {0} {h * 0.96} Q {w * 0.34} {h * 0.95} {w * 0.4} {h * 0.7} Q {w * 0.44} {h * 0.34} {w * 0.28} {-h * 0.04} Z",
            skin,
            P["ink"],
            5.4,
        )
    )
    # light shading on instep
    parts.append(
        PA(
            f"M {-w * 0.2} {h * 0.14} Q {-w * 0.28} {h * 0.45} {-w * 0.12} {h * 0.7} Q {w * 0.1} {h * 0.78} {w * 0.2} {h * 0.54} Q {w * 0.22} {h * 0.24} {w * 0.12} {h * 0.1} Z",
            skin_l,
            "none",
            0,
            0.42,
        )
    )
    # toes: 5 rounded bumps at bottom
    for i, (dx, rr) in enumerate(
        [(-0.29, 0.105), (-0.14, 0.095), (0.0, 0.09), (0.13, 0.082), (0.25, 0.072)]
    ):
        tx = dx * w
        ty = h * (0.9 + (0.045 if i in (0, 4) else 0.0))
        parts.append(E(tx, ty, rr * w, rr * w * 1.02, skin, P["ink"], 4.2))
        parts.append(
            E(tx, ty - rr * w * 0.26, rr * w * 0.55, rr * w * 0.38, skin_l, op=0.42)
        )
    # ankle crease
    parts.append(
        PA(
            f"M {-w * 0.22} {h * 0.06} Q 0 {h * 0.12} {w * 0.22} {h * 0.05}",
            "none",
            P["ink"],
            3.4,
            0.6,
        )
    )
    parts.append(
        PA(
            f"M {-w * 0.1} {h * 0.18} Q 0 {h * 0.22} {w * 0.12} {h * 0.17}",
            "none",
            P["skin_d"],
            2.8,
            0.4,
        )
    )
    # chalk stripes across instep (two rough hand-drawn bars)
    if stripes >= 1:
        d1 = f"M {-w * 0.34} {h * 0.38} Q {-w * 0.05} {h * 0.34} {w * 0.33} {h * 0.39} Q {w * 0.38} {h * 0.42} {w * 0.31} {h * 0.45} Q {-w * 0.05} {h * 0.41} {-w * 0.32} {h * 0.46} Z"
        parts.append(PA(d1, P["chalk"], P["ink_soft"], 1.6, chalk_op))
        parts.append(
            L(
                -w * 0.23,
                h * 0.39,
                w * 0.21,
                h * 0.4,
                P["chalk_dim"],
                2.4,
                chalk_op * 0.5,
            )
        )
    if stripes >= 2:
        d2 = f"M {-w * 0.36} {h * 0.54} Q {-w * 0.02} {h * 0.5} {w * 0.35} {h * 0.55} Q {w * 0.4} {h * 0.58} {w * 0.33} {h * 0.61} Q {-w * 0.02} {h * 0.57} {-w * 0.34} {h * 0.62} Z"
        parts.append(PA(d2, P["chalk"], P["ink_soft"], 1.6, chalk_op))
        parts.append(
            L(
                -w * 0.2,
                h * 0.56,
                w * 0.22,
                h * 0.56,
                P["chalk_dim"],
                2.4,
                chalk_op * 0.5,
            )
        )
    return G(
        "".join(parts),
        f"translate({f(cx)},{f(cy)}) rotate({f(rot)}) scale({f(flip)},1)",
        extra="",
    )


def hand_shape(x, y, s=1.0, rot=0, flip=1, mode="palm", skin=None, skin_l=None):
    """Simple stylized child hand; origin wrist. fingers point +x by default."""
    skin = skin or P["skin"]
    skin_l = skin_l or P["skin_l"]
    g = []
    # forearm stub
    g.append(PA("M -26 -11 L 0 -10 L 0 11 L -26 12 Z", skin, P["ink"], 3.4 * 0 + 2.4))
    if mode in ("palm", "open"):
        # palm
        g.append(
            PA(
                "M 0 -13 Q 25 -17 36 -6 Q 42 2 34 12 Q 20 17 0 12 Z",
                skin,
                P["ink"],
                2.6,
            )
        )
        g.append(E(20, 0, 13, 8, skin_l, op=0.4))
        # fingers
        for i, (dy, ln, ang) in enumerate(
            [(-11, 26, -8), (-3, 31, -3), (5, 30, 3), (12, 24, 9)]
        ):
            fx = 32 + math.cos(math.radians(ang)) * ln * 0.5
            fy = dy + math.sin(math.radians(ang)) * ln * 0.5
            g.append(
                G(
                    PA(f"M -13 0 L 13 0", "none", P["ink"], 7.4)
                    + PA("M -13 0 L 13 0", "none", skin, 4.2),
                    f"translate({f(fx)},{f(fy + (i - 1.5) * 1.2)}) rotate({ang})",
                )
            )
            g.append(
                C(
                    fx + math.cos(math.radians(ang)) * 14,
                    fy + math.sin(math.radians(ang)) * 14,
                    3.6,
                    skin,
                    P["ink"],
                    1.6,
                )
            )
        # thumb
        g.append(
            G(
                PA("M -11 0 L 11 0", "none", P["ink"], 8.0)
                + PA("M -11 0 L 11 0", "none", skin, 4.8),
                "translate(8,-13) rotate(-58)",
            )
        )
    else:  # pinch / pinch_chalk
        # palm curled
        g.append(
            PA(
                "M 0 -14 Q 24 -15 34 -5 Q 38 4 31 12 Q 18 16 0 11 Z",
                skin,
                P["ink"],
                2.8,
            )
        )
        g.append(E(19, -1, 11, 7, skin_l, op=0.38))
        # curled fingers
        for i, dy in enumerate([-9, -2, 5, 11]):
            g.append(
                G(
                    PA("M -8 0 L 8 0", "none", P["ink"], 7.2)
                    + PA("M -8 0 L 8 0", "none", skin, 4.0),
                    f"translate(31,{dy}) rotate({12 + i * 4})",
                )
            )
        # extended index and thumb pinching
        g.append(
            G(
                PA("M -16 0 L 16 0", "none", P["ink"], 7.8)
                + PA("M -16 0 L 16 0", "none", skin, 4.6),
                "translate(42,-6) rotate(-20)",
            )
        )
        g.append(C(59, -12, 4.2, skin, P["ink"], 1.8))
        g.append(
            G(
                PA("M -13 0 L 13 0", "none", P["ink"], 8.2)
                + PA("M -13 0 L 13 0", "none", skin, 4.8),
                "translate(36,10) rotate(44)",
            )
        )
        g.append(C(45, 20, 4.2, skin, P["ink"], 1.8))
    return G(
        "".join(g),
        f"translate({f(x)},{f(y)}) rotate({f(rot)}) scale({f(s * flip)},{f(s)})",
    )


def finish_panel(defs, body, seed=7, vig="warm", vig_op=0.30, extra_defs=""):
    full_defs = defs + extra_defs
    if vig:
        sv = vignette(vig, vig_op)
        sv_def = sv.rsplit("<rect", 1)[0]
        sv_rect = sv[len(sv_def) :]
        full_defs += sv_def
        body += sv_rect
    return wrap_svg(wob(body), full_defs, seed=seed)


# ===========================================================================
# GROUP A — ritual & game (s01–s06)
# ===========================================================================
def s01():
    defs, body = full_court(
        "golden",
        (965, 175),
        horizon=418,
        seed=3,
        uid="p1",
        goal_x=760,
        goal_w=250,
        tree=True,
        tree_x=1125,
        lit=False,
    )
    # distant tiny kids playing on court
    body += ball(640, 552, 8, shadow=False)
    body += draw_person(590, 566, 0.62, "nono", "run_a", 1, "smile", shadow_op=0.18)
    body += draw_person(668, 558, 0.66, "friendB", "ready", -1, "laugh", shadow_op=0.16)
    body += draw_person(716, 552, 0.68, "friendC", "run_b", -1, "smile", shadow_op=0.15)
    body += draw_person(552, 554, 0.6, "friendD", "run_a", 1, "smile", shadow_op=0.15)
    # birds
    for bx, by in [(420, 150), (458, 132), (500, 148), (888, 120)]:
        body += PA(
            f"M {bx} {by} q 8 -7 16 0 q 8 -7 16 0", "none", P["ink_soft"], 2.0, 0.45
        )
    body += dust_specks(26, 2, (180, 80, 1000, 430), P["paper_l"], 0.5)
    return finish_panel(defs, body, 3, "warm", 0.28)


def s02():
    defs, body = full_court(
        "golden",
        (980, 190),
        horizon=435,
        seed=4,
        uid="p2",
        goal_x=790,
        goal_w=240,
        tree=True,
        tree_x=1145,
        lit=False,
    )
    body += draw_person(1010, 575, 1.42, "friendA", "ready", -1, "smile", shadow_op=0.2)
    body += draw_person(302, 608, 1.15, "friendD", "run_a", 1, "laugh", shadow_op=0.2)
    body += draw_person(876, 598, 1.25, "friendC", "run_b", -1, "smile", shadow_op=0.2)
    body += draw_person(752, 626, 1.48, "friendB", "ready", -1, "laugh", shadow_op=0.24)
    body += ball(600, 646, 21)
    body += ball_trail(
        [(520, 660), (555, 652), (582, 648)], col=P["chalk"], sw=2.4, op=0.4
    )
    body += draw_person(456, 660, 1.85, "nono", "dribble", 1, "smile", shadow_op=0.25)
    body += can_dust_cloud(505, 680, 0.9, 0.22, 4)
    body += dust_specks(22, 5, (140, 420, 1020, 260), P["paper_l"], 0.45)
    return finish_panel(defs, body, 4, "warm", 0.28)


def s03():
    defs, body = full_court(
        "golden",
        (940, 170),
        horizon=375,
        seed=5,
        uid="p3",
        goal_x=740,
        goal_w=250,
        tree=True,
        tree_x=1110,
        lit=False,
    )
    body += draw_person(838, 612, 2.05, "friendB", "ready", -1, "focus", shadow_op=0.25)
    body += ball(724, 654, 29)
    body += ball_trail(
        [(640, 680), (680, 668), (710, 660)], col=P["chalk"], sw=3, op=0.45
    )
    body += draw_person(520, 668, 2.45, "nono", "dribble", 1, "smile", shadow_op=0.28)
    body += can_dust_cloud(590, 700, 1.3, 0.25, 8)
    body += PA(
        "M 300 640 l 46 -10 M 320 664 l 54 -12", "none", P["amber_hi"], 3.0, 0.45
    )
    body += dust_specks(24, 6, (170, 380, 980, 300), P["paper_l"], 0.45)
    return finish_panel(defs, body, 5, "warm", 0.3)


def s04():
    uid = "p4"
    defs = f"""
    <linearGradient id="conc_{uid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#C7B496"/><stop offset="55%" stop-color="#AFA089"/><stop offset="100%" stop-color="#8E8474"/>
    </linearGradient>
    <radialGradient id="sunp_{uid}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFE9B9" stop-opacity="0.85"/><stop offset="100%" stop-color="#E3B23C" stop-opacity="0"/>
    </radialGradient>"""
    body = [R(0, 0, W, H, f"url(#conc_{uid})")]
    # concrete cracks & grain flecks
    rnd = random.Random(44)
    for _ in range(14):
        x = rnd.randint(40, W - 120)
        y = rnd.randint(60, H - 80)
        body.append(
            PA(
                f"M {x} {y} l {rnd.randint(18, 56)} {rnd.randint(-14, 16)} l {rnd.randint(10, 38)} {rnd.randint(-10, 12)}",
                "none",
                P["ink_soft"],
                rnd.uniform(1.2, 2.2),
                0.32,
            )
        )
    for _ in range(18):
        x = rnd.randint(20, W - 20)
        y = rnd.randint(20, H - 20)
        body.append(
            E(
                x,
                y,
                rnd.uniform(4, 16),
                rnd.uniform(2, 6),
                rnd.choice(["#9A8D79", "#D4C4A8", "#8B8173"]),
                op=0.35,
            )
        )
    # warm side light
    body.append(E(1010, 90, 380, 260, f"url(#sunp_{uid})", op=0.8))
    # shorts cuffs / knees at top
    body.append(
        P_([(340, -20), (520, -20), (560, 120), (382, 148)], "#6E6353", P["ink"], 4.2)
    )
    body.append(
        P_([(742, -20), (910, -20), (884, 138), (700, 104)], "#6E6353", P["ink"], 4.2)
    )
    for lx in (430, 840):
        body.append(
            PA(f"M {lx - 36} 34 Q {lx} 60 {lx + 40} 44", "none", "#4E463B", 3.0, 0.6)
        )
    # big feet (left stripes complete, right being drawn)
    body += big_foot(492, 388, 168, 252, rot=-5, stripes=2, chalk_op=0.95)
    body += big_foot(742, 406, 172, 256, rot=6, stripes=1, chalk_op=0.9)
    # hand + chalk drawing second stripe on right foot
    body += G(
        PA("M 846 250 Q 760 296 730 380", "none", P["ink"], 38)
        + PA("M 846 250 Q 760 296 730 380", "none", P["skin"], 32),
        "",
    )
    body += hand_shape(
        742, 398, 1.9, rot=160, flip=1, mode="pinch", skin=P["skin"], skin_l=P["skin_l"]
    )
    body += G(
        chalk_piece(0, 0, 1.9, rot=32, dust=False), "translate(694,432) rotate(18)"
    )
    # fresh chalk texture & dust
    rnd = random.Random(17)
    for _ in range(34):
        x = rnd.uniform(560, 850)
        y = rnd.uniform(330, 530)
        body.append(
            C(
                x,
                y,
                rnd.uniform(1.5, 5.0),
                rnd.choice([P["chalk"], P["chalk_dim"]]),
                op=rnd.uniform(0.3, 0.85),
            )
        )
    for _ in range(14):
        x = rnd.uniform(600, 840)
        y = rnd.uniform(400, 560)
        body.append(
            E(x, y, rnd.uniform(10, 28), rnd.uniform(5, 14), P["chalk"], op=0.12)
        )
    # little motion scrape arcs near chalk
    body.append(PA("M 600 474 q 42 -18 88 -8", "none", P["chalk"], 5, 0.55))
    body.append(PA("M 596 492 q 50 -15 98 -4", "none", P["chalk"], 3.5, 0.35))
    return finish_panel(defs, "".join(body), 4, "warm", 0.32)


def s05():
    defs, body = full_court(
        "golden",
        (980, 190),
        horizon=420,
        seed=6,
        uid="p5",
        goal_x=800,
        goal_w=230,
        tree=True,
        tree_x=1150,
        lit=False,
    )
    body += draw_person(180, 590, 1.45, "friendD", "laugh", 1, "laugh", shadow_op=0.18)
    body += draw_person(1036, 606, 1.66, "friendC", "laugh", -1, "laugh", shadow_op=0.2)
    body += draw_person(884, 648, 1.94, "friendA", "point", -1, "laugh", shadow_op=0.25)
    body += draw_person(356, 648, 1.86, "friendB", "laugh", 1, "laugh", shadow_op=0.24)
    body += draw_person(640, 668, 2.12, "nono", "relaxed", 1, "grin", shadow_op=0.26)
    # gesture lines around Nono's striped feet / finger points
    for a in range(5):
        ang = -2.4 + a * 0.55
        x1 = 640 + math.cos(ang) * 100
        y1 = 672 + math.sin(ang) * 40
        x2 = 640 + math.cos(ang) * 130
        y2 = 672 + math.sin(ang) * 55
        body += L(x1, y1, x2, y2, P["yellow_l"], 3.4, 0.6)
    body += ball(790, 654, 20)
    body += dust_specks(18, 7, (160, 400, 1020, 240), P["paper_l"], 0.4)
    return finish_panel(defs, body, 6, "warm", 0.26)


def s06():
    defs, body = full_court(
        "golden",
        (960, 185),
        horizon=412,
        seed=7,
        uid="p6",
        goal_x=790,
        goal_w=240,
        tree=True,
        tree_x=1142,
        lit=False,
    )
    body += draw_person(1030, 582, 1.36, "friendA", "ready", -1, "smile", shadow_op=0.2)
    body += draw_person(332, 612, 1.28, "friendD", "run_b", 1, "laugh", shadow_op=0.2)
    body += ball(652, 486, 20)
    body += ball_trail(
        [(566, 600), (590, 544), (628, 504)], col=P["chalk"], sw=2.8, op=0.5
    )
    body += ball_trail(
        [(676, 510), (740, 560), (810, 596)], col=P["chalk"], sw=2.4, op=0.38
    )
    body += draw_person(
        886, 622, 1.7, "friendB", "take_ball", -1, "smile", shadow_op=0.23
    )
    body += draw_person(
        472, 654, 1.98, "nono", "pass", 1, "quick_smile", shadow_op=0.25
    )
    body += draw_person(1100, 598, 1.2, "friendC", "run_a", -1, "smile", shadow_op=0.17)
    body += can_dust_cloud(505, 678, 1.0, 0.2, 9)
    body += dust_specks(20, 8, (130, 380, 1040, 280), P["paper_l"], 0.42)
    return finish_panel(defs, body, 7, "warm", 0.28)


# ===========================================================================
# GROUP B — the shoes & the plan (s07–s12)
# ===========================================================================
def s07():
    defs, back, front = stall_parts("wide", "day", "p7", 8)
    seller = draw_person(1002, 556, 1.86, "seller", "stand", -1, "smile", shoes="plain")
    shoes = stall_shoes_row(820, 502, 0.78, 4)
    body = back + seller + front + shoes
    body += dust_specks(16, 9, (100, 160, 1080, 360), P["amber_hi"], 0.35)
    return finish_panel(defs, body, 8, "light", 0.26)


def s08():
    defs, back, front = stall_parts("counter", "day", "p8", 9)
    seller = draw_person(
        1036, 566, 1.92, "seller", "stand", -1, "smile", shoes="plain", shadow=False
    )
    shoes = shoe_pair(720, 588, 1.85, new=False, cracked=True) + ball_trail(
        [(700, 566), (690, 560)], col=P["amber_hi"], sw=2, op=0.5
    )
    nono = draw_person(
        345, 704, 2.32, "nono", "reach_shoes", 1, "look_down", shadow_op=0.28
    )
    body = back + seller + front + shoes + nono
    # soft focus vignette warm bulb light
    body += E(930, 310, 160, 150, P["amber_hi"], op=0.18, extra='filter="url(#blur22)"')
    return finish_panel(defs, body, 9, "light", 0.3)


def s09():
    uid = "p9"
    defs = f"""
    <linearGradient id="tarpbg_{uid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#5E7C90"/><stop offset="50%" stop-color="#456176"/><stop offset="100%" stop-color="#324A5D"/>
    </linearGradient>
    <linearGradient id="wood_{uid}" x1="0" y1="0" x2="1" y2="0.3">
      <stop offset="0%" stop-color="#B1855A"/><stop offset="55%" stop-color="#966B45"/><stop offset="100%" stop-color="#765237"/>
    </linearGradient>
    <radialGradient id="bulbp_{uid}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFE8B0" stop-opacity="0.95"/><stop offset="45%" stop-color="#F2C477" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="#C87A3A" stop-opacity="0"/>
    </radialGradient>"""
    body = [R(0, 0, W, H, f"url(#tarpbg_{uid})")]
    # blurred tarp folds
    for i in range(5):
        body.append(
            PA(
                f"M {120 + i * 240} -20 Q {180 + i * 240} 220 {100 + i * 240} 440",
                "none",
                "#2C4052",
                26,
                0.35,
                extra='filter="url(#blur10)"',
            )
        )
        body.append(
            PA(
                f"M {160 + i * 240} -20 Q {220 + i * 240} 200 {150 + i * 240} 420",
                "none",
                "#8EAABA",
                14,
                0.22,
                extra='filter="url(#blur10)"',
            )
        )
    body.append(C(190, 110, 250, f"url(#bulbp_{uid})", op=0.95))
    body.append(C(190, 110, 26, P["amber_hi"], op=0.8, extra='filter="url(#blur10)"'))
    # hanging bulb top-left
    body.append(PA("M 190 -10 Q 196 50 190 96", "none", P["ink"], 3.0, 0.8))
    body.append(C(190, 112, 14, P["amber_hi"], P["ink"], 2.0))
    # wooden board surface
    body.append(
        P_(
            [(0, 360), (1280, 300), (1280, 720), (0, 720)],
            f"url(#wood_{uid})",
            P["ink"],
            3.0,
        )
    )
    body.append(L(0, 360, 1280, 300, "#D0A473", 5, 0.35))
    # wood grain lines
    rnd = random.Random(19)
    for i in range(9):
        yy = 388 + i * 36
        body.append(
            PA(
                f"M -20 {yy} Q 320 {yy - rnd.randint(6, 22)} 660 {yy + 6} T 1300 {yy - 14}",
                "none",
                "#6B4A31",
                2.0,
                0.36,
            )
        )
    for i in range(4):
        xx = 240 + i * 250
        body.append(PA(f"M {xx} 350 q 32 130 -18 290", "none", "#6B4A31", 1.8, 0.24))
    # soft shadow under shoes
    body.append(E(640, 594, 320, 62, "#3A2416", op=0.32, extra='filter="url(#blur10)"'))
    # worn pair large
    body.append(shoe_pair(628, 474, 4.7, new=False, cracked=True))
    # details: loose lace, scuffs, cracked sole highlights
    body.append(
        PA("M 410 438 q -36 28 -60 22 q -14 -4 -6 18", "none", P["ink"], 3.2, 0.85)
    )
    body.append(
        PA(
            "M 410 438 q -36 28 -60 22 q -14 -4 -6 18",
            "none",
            P["chalk_dim"],
            1.8,
            0.75,
        )
    )
    for dx, dy in [(500, 520), (560, 548), (740, 532), (850, 508)]:
        body.append(PA(f"M {dx} {dy} l 20 6 l 7 -4", "none", P["leather_d"], 2.2, 0.7))
    # small price/tag card (no readable text) beside shoes
    body.append(
        G(
            R(-30, -22, 60, 44, "#E7D6B6", P["ink"], 2.0, rx=2)
            + PA(
                "M -18 -8 l 34 0 M -18 2 l 24 0 M -18 11 l 28 0",
                "none",
                P["ink_soft"],
                2.0,
                0.55,
            ),
            "translate(1016,548) rotate(8)",
        )
    )
    # dust motes
    body += dust_specks(30, 21, (120, 60, 1000, 520), P["amber_hi"], 0.6)
    return finish_panel(defs, "".join(body), 9, "light", 0.38)


def s10():
    defs, back, front = stall_parts("counter", "day", "p10", 10)
    seller = draw_person(
        900, 590, 1.9, "seller", "palms", -1, "smile", shoes="plain", shadow=False
    )
    shoes = shoe_pair(640, 576, 1.5, new=False, cracked=True)
    nono = draw_person(330, 704, 2.1, "nono", "stand", 1, "focus", shadow_op=0.27)
    body = back + seller + front + shoes + nono
    # seller's reassuring nod arcs
    body += PA(
        "M 1010 372 q 16 10 30 -2 M 1004 390 q 20 12 38 -4", "none", P["chalk"], 3, 0.45
    )
    body += dust_specks(14, 11, (120, 180, 1040, 300), P["amber_hi"], 0.32)
    return finish_panel(defs, body, 10, "light", 0.28)


def s11():
    defs, back, front = home_parts("wide", "p11", 11)
    guardian = draw_person(
        800, 620, 1.62, "guardian", "palms", -1, "smile", shadow=False
    )
    nono = draw_person(350, 700, 1.94, "nono", "hold_out", 1, "focus", shadow_op=0.25)
    body = back + guardian + front + nono
    # paper note + coins + tiny crate sketch on table
    body += G(
        R(-62, -42, 124, 84, "#EFE3C9", P["ink"], 2.2, rx=2)
        + PA(
            "M -44 -22 l 88 0 M -44 -6 l 64 0 M -44 10 l 72 0",
            "none",
            P["ink_soft"],
            2.2,
            0.45,
        )
        + E(22, 24, 12, 7, "none", P["terracotta"], 2.2)
        + PA("M -30 20 l 10 -8 l 12 8 l 8 -8", "none", P["cobalt"], 2.2, 0.7),
        "translate(606,642) rotate(-7)",
    )
    for i, (cx, st, r) in enumerate(
        [(470, 1, 15), (500, 2, 15), (530, 3, 15), (566, 1, 15), (546, 1, 15)]
    ):
        body += coin(cx, 672, r, stack=st)
    body += crate(960, 686, 0.92, bottles=3, handle=True)
    body += E(700, 430, 190, 160, P["amber_hi"], op=0.16, extra='filter="url(#blur22)"')
    return finish_panel(defs, body, 11, "warm", 0.36)


def s12():
    defs, back, _front = home_parts("close", "p12", 12)
    body = back
    # blurred warm bokeh shapes (pots / window)
    body += C(300, 260, 90, P["amber_hi"], op=0.12, extra='filter="url(#blur22)"')
    body += C(980, 240, 130, P["amber_l"], op=0.12, extra='filter="url(#blur22)"')
    body += draw_person(
        635, 710, 4.15, "nono", "stand", 1, "quick_smile", shadow=False, shadow_op=0.0
    )
    # tiny nod motion arcs near head
    body += PA(
        "M 470 260 q -18 12 -12 34 M 474 288 q -12 12 -2 26",
        "none",
        P["chalk"],
        4.5,
        0.38,
    )
    body += E(650, 440, 230, 230, P["amber_hi"], op=0.1, extra='filter="url(#blur22)"')
    return finish_panel(defs, body, 12, "warm", 0.34)


# ===========================================================================
# GROUP C — route & coins (s13–s19)
# ===========================================================================
def s13():
    defs, body = bg_alley("late", "p13", 13)
    body += (
        draw_person(250, 640, 1.25, "nono", "walk_sad", 1, "smile", shadow_op=0.0)
        if False
        else ""
    )
    # sack over shoulder behind, then Nono, then crate in front
    body += sack(508, 602, 1.12, cans=True)
    body += draw_person(570, 652, 1.9, "nono", "carry_both", 1, "smile", shadow_op=0.28)
    body += crate(624, 642, 0.96, bottles=4, handle=True)
    body += can_dust_cloud(660, 674, 0.8, 0.16, 13)
    body += dust_specks(18, 14, (180, 220, 900, 420), P["amber_hi"], 0.4)
    return finish_panel(defs, body, 13, "warm", 0.32)


def s14():
    defs, body = bg_snack("p14", 14)
    vendor = draw_person(
        650, 640, 1.55, "guardian", "hold_out", 1, "smile", shadow=False
    )
    body += vendor
    # items on counter and handover cans/bottle
    body += can(600, 512, 1.05, rot=-4, shadow=True) + can(
        628, 518, 1.05, rot=6, shadow=True
    )
    body += crate(742, 528, 0.78, bottles=3, handle=False)
    # Nono on near right, facing left, with sack + crate
    body += sack(1090, 690, 1.08, cans=True)
    body += draw_person(
        982, 676, 1.86, "nono", "carry_crate", -1, "smile", shadow_op=0.26
    )
    body += crate(922, 666, 0.92, bottles=4, handle=True)
    # steam + warm glow
    body += C(660, 300, 150, P["amber_hi"], op=0.14, extra='filter="url(#blur22)"')
    return finish_panel(defs, body, 14, "warm", 0.28)


def s15():
    defs, body = bg_neighbor_window("p15", 19)
    clip = '<clipPath id="winclip"><rect x="614" y="154" width="352" height="352" rx="2"/></clipPath>'
    # neighbor inside window (clipped at open window)
    neighbor = draw_person(812, 566, 2.2, "neighbor", "stand", -1, "smile", shadow=False, shadow_op=0.0)
    body += G(neighbor, extra='clip-path="url(#winclip)"')
    # neighbor's arm reaching out over the sill with an upright bottle toward the crate
    body += PA("M 704 404 Q 610 436 548 486", "none", P["ink"], 34)
    body += PA("M 704 404 Q 610 436 548 486", "none", "#A67555", 27)
    body += hand_shape(548, 488, 1.55, rot=150, flip=1, mode="pinch", skin="#A67555", skin_l="#BC8B69")
    body += G(PA("M -10 0 l 0 -34 q 0 -11 8 -15 l 0 -22 l 9 0 l 0 22 q 8 4 8 15 l 0 34 Z", P["green"], P["ink"], 2.4) +
              PA("M -3 -26 l 0 22", "none", P["green_l"], 2.4, 0.85) +
              R(-11, -77, 18, 9, P["leather_l"], P["ink"], 1.8, rx=2),
              "translate(512,574) rotate(-10)")
    # NONO holds crate up, receiving
    body += draw_person(318, 708, 2.4, "nono", "carry_crate", 1, "smile", shadow_op=0.28)
    body += crate(404, 648, 1.5, bottles=3, handle=True)
    # dotted handoff path + glass glints
    body += PA("M 482 556 Q 444 574 418 596", "none", P["chalk"], 3.0, 0.55, extra='stroke-dasharray="5 7"')
    body += PA("M 508 494 l 12 -10 M 538 512 l 14 -10", "none", P["amber_hi"], 3.4, 0.65)
    body += dust_specks(14, 15, (150, 160, 900, 400), P["amber_hi"], 0.4)
    return finish_panel(defs, body + clip, 15, "warm", 0.32)


def s16():
    uid = "p16"
    defs = f"""
    <linearGradient id="bg_{uid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#D9B78A"/><stop offset="50%" stop-color="#C38B62"/><stop offset="100%" stop-color="#8E6549"/>
    </linearGradient>
    <radialGradient id="glow_{uid}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFE9B8" stop-opacity="0.95"/><stop offset="100%" stop-color="#E3B23C" stop-opacity="0"/>
    </radialGradient>"""
    body = [R(0, 0, W, H, f"url(#bg_{uid})")]
    body.append(E(1010, 120, 360, 260, f"url(#glow_{uid})", op=0.85))
    for i in range(5):
        body.append(R(60 + i * 220, 80, 150, 340, ["#B36A4C", "#C79562", "#A85A3E", "#D8B68A", "#B57755"][i],
                      rx=6, op=0.45, extra='filter="url(#blur10)"'))
    body.append(R(0, 540, W, 180, "#9A7B62", op=0.75, extra='filter="url(#blur4)"'))
    # forearm entering from right edge, hand gripping crate rim
    body.append(PA("M 1320 260 Q 1080 330 842 452", "none", P["ink"], 58))
    body.append(PA("M 1320 260 Q 1080 330 842 452", "none", P["skin"], 49))
    body.append(PA("M 1300 282 Q 1080 348 870 452", "none", P["cobalt"], 22, 0.85))  # sleeve edge
    # crate with 5 upright green bottles, held slightly tilted
    body.append(G(crate(0, 0, 5.6, bottles=5, handle=True), "translate(602,654) rotate(-2)"))
    body.append(hand_shape(834, 456, 1.95, rot=164, flip=1, mode="pinch", skin=P["skin"], skin_l=P["skin_l"]))
    # bottle glints & warm highlights
    for gx in (476, 538, 600, 662, 724):
        body.append(PA(f"M {gx - 14} 412 l 12 -26 M {gx + 2} 416 l 10 -22", "none", P["amber_hi"], 4.2, 0.78))
        body.append(C(gx - 6, 482, 12, P["chalk"], op=0.2))
        body.append(R(gx - 17, 486, 34, 44, P["cream"], P["ink_soft"], 1.2, rx=2, op=0.28))
    body += dust_specks(25, 16, (180, 80, 900, 520), P["amber_hi"], 0.55)
    return finish_panel(defs, "".join(body), 16, "warm", 0.36)


def s17():
    defs, body = bg_alley("late", "p17", 17)
    # low tracking feel: big lower legs / feet at foreground? draw Nono larger low in frame with sack, cans
    body += sack(420, 690, 1.35, cans=True)
    body += draw_person(560, 700, 2.42, "nono", "run_a", 1, "focus", shadow_op=0.3)
    # cans peeking / rattling from sack with motion ticks
    for cx, cy, rot in [(470, 600, -22), (504, 588, 18), (438, 578, -35)]:
        body += can(cx, cy, 0.95, rot=rot)
    body += PA(
        "M 500 560 l 12 -10 M 530 570 l 14 -8 M 474 548 l 8 -12",
        "none",
        P["amber_hi"],
        3.6,
        0.6,
    )
    body += can_dust_cloud(620, 700, 1.1, 0.22, 17)
    body += PA("M 628 640 l 60 -12 M 640 664 l 70 -12", "none", P["paper_l"], 3.0, 0.32)
    body += dust_specks(16, 17, (180, 260, 920, 400), P["amber_hi"], 0.38)
    return finish_panel(defs, body, 17, "warm", 0.34)


def s18():
    defs, body = full_court(
        "late",
        (940, 185),
        horizon=418,
        seed=18,
        uid="p18",
        goal_x=770,
        goal_w=250,
        tree=True,
        tree_x=1130,
        lit=True,
    )
    # Nono small collecting around big empty court
    body += sack(330, 622, 1.06, cans=True)
    body += draw_person(446, 628, 1.48, "nono", "collect", 1, "focus", shadow_op=0.22)
    body += can(528, 646, 0.75, rot=82, shadow=True) + can(
        564, 630, 0.7, rot=24, shadow=True
    )
    body += can(386, 648, 0.7, rot=-30, shadow=True)
    # long late shadow
    body += P_([(446, 630), (300, 662), (280, 668), (440, 642)], P["shadow_d"], op=0.18)
    body += dust_specks(20, 18, (120, 120, 1040, 420), P["amber_hi"], 0.45)
    return finish_panel(defs, body, 18, "warm", 0.3)


def s19():
    uid = "p19"
    defs = f"""
    <linearGradient id="room_{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#221E27"/><stop offset="50%" stop-color="#3B2E2C"/><stop offset="100%" stop-color="#1A1720"/>
    </linearGradient>
    <linearGradient id="table_{uid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#8E5F3D"/><stop offset="45%" stop-color="#6E452D"/><stop offset="100%" stop-color="#3F2A20"/>
    </linearGradient>
    <radialGradient id="bulb_{uid}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFE7AE" stop-opacity="1"/><stop offset="22%" stop-color="#F2C477" stop-opacity="0.72"/>
      <stop offset="55%" stop-color="#C87A3A" stop-opacity="0.22"/><stop offset="100%" stop-color="#C87A3A" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="lightpool_{uid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFD28C" stop-opacity="0.46"/><stop offset="60%" stop-color="#E3A15A" stop-opacity="0.14"/><stop offset="100%" stop-color="#3E4C6B" stop-opacity="0"/>
    </linearGradient>"""
    body = [R(0, 0, W, H, f"url(#room_{uid})")]
    # dark kitchen edges: shelf, window night, hanging bulb
    body.append(R(0, 0, 210, 420, "#2B2329", op=0.8))
    body.append(R(1010, 0, 270, 450, "#2A2229", op=0.8))
    body.append(R(70, 120, 130, 220, "#1B2233", P["ink"], 3.0))  # night window
    body.append(E(134, 230, 40, 70, "#3E4C6B", op=0.5))
    body.append(
        P_([(1080, 90), (1240, 80), (1240, 120), (1090, 130)], "#40332F", op=0.9)
    )
    # hanging cord + bulb top center
    body.append(PA("M 610 -10 Q 606 70 610 128", "none", P["ink"], 4.5))
    body.append(R(598, 124, 24, 18, "#2A211A", rx=3))
    body.append(C(610, 168, 310, f"url(#bulb_{uid})", op=0.98))
    body.append(C(610, 168, 26, P["amber_hi"], P["ink"], 2.6))
    # table surface perspective
    body.append(
        P_(
            [(30, 470), (1250, 420), (1280, 720), (0, 720)],
            f"url(#table_{uid})",
            P["ink"],
            3.4,
        )
    )
    body.append(
        P_([(30, 470), (1250, 420), (1280, 720), (0, 720)], f"url(#lightpool_{uid})")
    )
    # painted wood grain
    rnd = random.Random(27)
    for i in range(8):
        yy = 486 + i * 30
        body.append(
            PA(
                f"M -10 {yy} Q 280 {yy - rnd.randint(10, 26)} 640 {yy + 4} T 1290 {yy - 12}",
                "none",
                "#3E271A",
                2.2,
                0.4,
            )
        )
    for i in range(4):
        body.append(
            PA(f"M {180 + i * 270} 440 q 20 120 -30 280", "none", "#3E271A", 2.0, 0.3)
        )
    # blue-violet shadow at right lower edge
    body.append(
        P_(
            [(980, 600), (1280, 540), (1280, 720), (880, 720)],
            "#3E4C6B",
            op=0.28,
            extra='filter="url(#blur10)"',
        )
    )
    # child's hands sorting coins: left forearm from bottom-left, right from right
    body.append(PA("M 0 700 Q 190 640 330 600", "none", P["ink"], 76))
    body.append(PA("M 0 700 Q 190 640 330 600", "none", P["skin"], 68))
    body.append(
        hand_shape(
            322,
            596,
            2.7,
            rot=-18,
            flip=1,
            mode="palm",
            skin=P["skin"],
            skin_l=P["skin_l"],
        )
    )
    body.append(PA("M 900 720 Q 830 650 760 606", "none", P["ink"], 72))
    body.append(PA("M 900 720 Q 830 650 760 606", "none", P["skin"], 64))
    body.append(
        hand_shape(
            760,
            604,
            2.55,
            rot=196,
            flip=1,
            mode="pinch",
            skin=P["skin"],
            skin_l=P["skin_l"],
        )
    )
    # coin stacks & loose coins
    for cx, cy, st, r in [
        (500, 658, 5, 20),
        (558, 674, 3, 20),
        (620, 646, 1, 20),
        (676, 676, 2, 20),
        (436, 684, 2, 19),
        (736, 652, 1, 19),
        (812, 690, 4, 20),
        (864, 662, 1, 19),
        (920, 686, 2, 20),
    ]:
        body.append(coin(cx, cy, r, stack=st))
    for cx, cy, r in [(398, 650, 17), (670, 702, 17), (766, 712, 18), (880, 626, 16)]:
        body.append(coin(cx, cy, r))
    # small tin / pouch and folded paper (no readable text)
    body.append(
        G(
            R(-52, -28, 104, 56, "#7C6A55", P["ink"], 2.8, rx=4)
            + E(0, -28, 52, 12, "#B79E72", P["ink"], 2.4)
            + PA("M -36 6 l 70 0", "none", P["ink_soft"], 2.2, 0.5),
            "translate(1052,552) rotate(-4)",
        )
    )
    body.append(
        G(
            R(-46, -30, 92, 60, "#E7D7B8", P["ink"], 2.2, rx=2)
            + PA("M -28 -10 l 54 0 M -28 2 l 38 0", "none", P["ink_soft"], 2.2, 0.45),
            "translate(196,560) rotate(10)",
        )
    )
    # single coin held between fingers catching glint
    body.append(coin(690, 566, 23))
    body.append(
        PA("M 660 548 l 16 -14 M 694 542 l 12 -14", "none", P["amber_hi"], 4.5, 0.75)
    )
    body += dust_specks(18, 19, (300, 220, 700, 300), P["amber_hi"], 0.45)
    return finish_panel(defs, "".join(body), 19, "dusk", 0.44)


# ===========================================================================
# GROUP D — the cost / empty court (s20–s27)
# ===========================================================================
def s20():
    defs, body = full_court(
        "late",
        (920, 195),
        horizon=420,
        seed=20,
        uid="p20",
        goal_x=760,
        goal_w=240,
        tree=True,
        tree_x=1118,
        lit=True,
    )
    # friends at court calling / waving
    body += draw_person(400, 638, 1.58, "friendB", "wave", 1, "smile", shadow_op=0.22)
    body += draw_person(560, 624, 1.62, "friendC", "wave2", 1, "smile", shadow_op=0.22)
    body += draw_person(720, 602, 1.55, "friendA", "wave", 1, "smile", shadow_op=0.2)
    body += draw_person(300, 606, 1.25, "friendD", "wave", 1, "laugh", shadow_op=0.18)
    body += ball(634, 654, 17)
    # gate post right foreground
    body += R(1110, 330, 46, 390, "#8F5A40", P["ink"], 3.0)
    body += R(1094, 310, 78, 26, "#A66D4E", P["ink"], 2.2, rx=3)
    body += PA(
        "M 1156 372 q 60 -10 124 -2 M 1156 418 q 70 -8 124 4",
        "none",
        P["ink_soft"],
        2.0,
        0.4,
    )
    # Nono at gate with sack, waving back (facing left toward friends), points/leaves right
    body += sack(1130, 692, 1.15, cans=True)
    body += draw_person(
        1010, 668, 1.96, "nono", "wave", -1, "quick_smile", shadow_op=0.27
    )
    body += PA(
        "M 948 470 q -22 -8 -34 -4 M 950 448 q -16 -10 -28 -8",
        "none",
        P["chalk"],
        3.6,
        0.42,
    )
    body += dust_specks(18, 20, (120, 200, 1040, 400), P["amber_hi"], 0.4)
    return finish_panel(defs, body, 20, "warm", 0.31)


def s21():
    defs, body = bg_alley("late", "p21", 21)
    # dusk overlay at top
    body += R(0, 0, W, 320, "#5A4E73", op=0.14)
    body += sack(500, 590, 1.05, cans=True)
    body += draw_person(
        580, 662, 2.0, "nono", "run_lookback", 1, "focus", shadow_op=0.28
    )
    # backward glance motion arc near head
    body += PA(
        "M 648 444 q -30 2 -40 18 M 654 466 q -22 2 -30 12",
        "none",
        P["chalk"],
        3.2,
        0.4,
    )
    body += dust_specks(16, 21, (150, 250, 940, 380), P["amber_hi"], 0.36)
    return finish_panel(defs, body, 21, "warm", 0.36)


def s22():
    defs, body = full_court(
        "late",
        (920, 200),
        horizon=420,
        seed=22,
        uid="p22",
        goal_x=790,
        goal_w=240,
        tree=True,
        tree_x=1128,
        lit=True,
    )
    # friends waiting / looking toward gate (right), ball bouncing slows
    body += draw_person(470, 640, 1.6, "friendC", "stand", 1, "neutral", shadow_op=0.22)
    body += draw_person(
        1040, 596, 1.34, "friendD", "stand", 1, "neutral", shadow_op=0.18
    )
    body += draw_person(
        640, 632, 1.62, "friendA", "look_down", 1, "neutral", shadow_op=0.22
    )
    body += draw_person(
        790, 642, 1.66, "friendB", "ready", 1, "neutral", shadow_op=0.23
    )
    # ball bounce ghosts + dotted arc
    body += ball_trail(
        [(760, 592), (790, 500), (820, 560), (850, 626)],
        col=P["chalk"],
        sw=2.8,
        op=0.46,
    )
    body += ball(692, 476, 17, shadow=False, op=0.35)
    body += ball(738, 586, 18, op=0.55)
    body += ball(806, 646, 19)
    body += E(806, 662, 24, 6, P["shadow_d"], op=0.2)
    # empty foreground left, long shadows
    body += P_(
        [(806, 656), (1000, 700), (1280, 700), (980, 670)], P["shadow_d"], op=0.16
    )
    body += dust_specks(18, 22, (110, 180, 1080, 400), P["amber_hi"], 0.34)
    return finish_panel(defs, body, 22, "warm", 0.32)


def s23():
    defs, body = bg_alley("late", "p23", 23)
    # warm light lower on wall
    body += E(950, 300, 300, 260, P["amber_l"], op=0.22, extra='filter="url(#blur22)"')
    body += draw_person(488, 668, 2.05, "nono", "collect", 1, "focus", shadow_op=0.26)
    body += crate(720, 700, 1.35, bottles=4, handle=True)
    # extra standing bottle next to crate and one held
    body += G(
        PA(
            "M -9 0 l 0 -30 q 0 -10 7 -13 l 0 -20 l 8 0 l 0 20 q 7 3 7 13 l 0 30 Z",
            P["green"],
            P["ink"],
            2.2,
        )
        + PA("M -3 -22 l 0 18", "none", P["green_l"], 2.2, 0.8),
        "translate(838,686) rotate(8)",
    )
    body += G(
        PA(
            "M -8 0 l 0 -26 q 0 -8 6 -11 l 0 -16 l 7 0 l 0 16 q 6 3 6 11 l 0 26 Z",
            P["green"],
            P["ink"],
            2.0,
        ),
        "translate(606,594) rotate(-16)",
    )
    body += PA(
        "M 640 600 q 16 -12 32 -8 M 648 616 q 14 -10 28 -6",
        "none",
        P["chalk"],
        3.0,
        0.4,
    )
    body += dust_specks(14, 23, (120, 200, 1000, 360), P["amber_hi"], 0.34)
    return finish_panel(defs, body, 23, "warm", 0.35)


def s24():
    defs, body = full_court(
        "late",
        (900, 200),
        horizon=415,
        seed=24,
        uid="p24",
        goal_x=790,
        goal_w=240,
        tree=True,
        tree_x=1135,
        lit=True,
    )
    # friends playing small in background right; empty foreground spot left/center
    body += draw_person(806, 566, 1.06, "friendA", "run_a", 1, "smile", shadow_op=0.16)
    body += draw_person(922, 558, 1.04, "friendC", "run_b", -1, "smile", shadow_op=0.15)
    body += draw_person(
        1024, 562, 1.06, "friendD", "run_a", -1, "smile", shadow_op=0.15
    )
    body += draw_person(712, 574, 1.1, "friendB", "kick", 1, "laugh", shadow_op=0.16)
    body += ball(602, 516, 15)
    body += ball_trail(
        [(676, 540), (640, 530), (616, 520)], col=P["chalk"], sw=2.2, op=0.42
    )
    # empty spot: small worn chalk X / absent feet mark in foreground center-left, long shadows
    body += E(470, 662, 180, 46, P["chalk"], op=0.07)
    body += PA(
        "M 432 656 l 54 -12 M 440 648 l 44 18", "none", P["chalk_dim"], 4.0, 0.42
    )
    # friends' long shadows stretching left, leaving gap at empty spot
    for sx, sy, w in [
        (806, 578, 190),
        (922, 570, 190),
        (1024, 574, 180),
        (712, 586, 200),
    ]:
        body += P_(
            [(sx, sy), (sx - w, sy + 36), (sx - w + 20, sy + 44), (sx + 14, sy + 8)],
            P["shadow_d"],
            op=0.15,
        )
    body += dust_specks(18, 24, (100, 180, 1100, 400), P["amber_hi"], 0.3)
    return finish_panel(defs, body, 24, "warm", 0.33)


def s25():
    defs, body = full_court(
        "dusk",
        (900, 260),
        horizon=420,
        seed=25,
        uid="p25",
        goal_x=800,
        goal_w=240,
        tree=True,
        tree_x=1125,
        lit=True,
    )
    body += E(970, 470, 240, 100, P["amber_l"], op=0.14, extra='filter="url(#blur22)"')
    body += crate(284, 648, 1.06, bottles=3, handle=True)
    body += sack(548, 648, 1.14, cans=True, lying=True)
    body += draw_person(438, 646, 1.85, "nono", "stand", 1, "tired", shadow_op=0.3)
    # long cool shadow left
    body += P_([(438, 650), (240, 690), (200, 700), (420, 666)], P["shadow_d"], op=0.26)
    body += dust_specks(14, 25, (120, 200, 1040, 340), "#BFB0C0", 0.32)
    return finish_panel(defs, body, 25, "dusk", 0.42)


def s26():
    defs, body = full_court(
        "dusk",
        (900, 280),
        horizon=420,
        seed=26,
        uid="p26",
        goal_x=790,
        goal_w=255,
        tree=True,
        tree_x=1130,
        lit=True,
    )
    body += E(940, 480, 220, 110, P["amber_l"], op=0.12, extra='filter="url(#blur22)"')
    body += draw_person(482, 656, 1.95, "nono", "kick", 1, "focus", shadow_op=0.3)
    body += ball_trail(
        [(610, 620), (680, 560), (760, 500), (838, 462)],
        col=P["chalk_dim"],
        sw=3.2,
        op=0.55,
    )
    body += ball(706, 540, 23, shadow=False)
    body += ball(828, 470, 18, shadow=False, op=0.72)
    body += can_dust_cloud(566, 682, 1.0, 0.2, 26)
    body += P_([(482, 660), (300, 698), (260, 708), (462, 676)], P["shadow_d"], op=0.24)
    return finish_panel(defs, body, 26, "dusk", 0.43)


def s27():
    defs, body = full_court(
        "dusk",
        (880, 300),
        horizon=410,
        seed=27,
        uid="p27",
        goal_x=790,
        goal_w=250,
        tree=True,
        tree_x=1138,
        lit=True,
    )
    body += E(1040, 500, 200, 90, P["amber_l"], op=0.12, extra='filter="url(#blur22)"')
    # tiny Nono near goal
    body += draw_person(702, 552, 1.16, "nono", "look_down", 1, "tired", shadow_op=0.26)
    # ball rolled to stop center foreground with faint trail and settling dust
    body += ball_trail(
        [(940, 640), (830, 648), (730, 654), (652, 652)],
        col=P["chalk_dim"],
        sw=3.0,
        op=0.36,
    )
    body += ball(610, 640, 24)
    body += E(634, 668, 32, 7, P["shadow_d"], op=0.24)
    body += can_dust_cloud(588, 668, 0.7, 0.16, 27)
    # long dusk shadows
    body += P_([(702, 556), (520, 600), (480, 610), (690, 568)], P["shadow_d"], op=0.22)
    body += P_(
        [(610, 656), (900, 706), (1010, 706), (676, 668)], P["shadow_d"], op=0.16
    )
    return finish_panel(defs, body, 27, "dusk", 0.46)


# ===========================================================================
# GROUP E — Saturday, the choice (s28–s38)
# ===========================================================================
def s28():
    defs, back, front = stall_parts("counter", "morning", "p28", 28)
    seller = draw_person(
        912, 590, 1.86, "seller", "stand", -1, "tired", shoes="plain", shadow=False
    )
    shoes = shoe_pair(676, 574, 1.42, new=False, cracked=True)
    nono = draw_person(336, 706, 2.14, "nono", "hold_out", 1, "focus", shadow_op=0.27)
    body = back + seller + front + shoes + nono
    # coins in Nono's palm
    hx = 336 + 26 * 2.14
    hy = 706 - 59 * 2.14
    body += (
        coin(hx + 2, hy + 2, 9, stack=2)
        + coin(hx + 20, hy + 4, 8)
        + coin(hx + 9, hy - 8, 8)
    )
    body += E(hx + 8, hy, 22, 12, P["amber_hi"], op=0.2, extra='filter="url(#blur4)"')
    body += dust_specks(12, 28, (160, 200, 900, 280), P["amber_hi"], 0.28)
    return finish_panel(defs, body, 28, "light", 0.28)


def s29():
    defs, back, front = stall_parts("counter", "morning", "p29", 29)
    seller = draw_person(
        880, 668, 2.42, "seller", "shrug", -1, "tired", shoes="plain", shadow=False
    )
    body = back + seller + front
    # seller head shake motion arcs
    body += PA(
        "M 700 330 q -18 12 -12 32 M 704 358 q -12 12 -2 24 M 1046 336 q 18 12 12 32",
        "none",
        P["chalk"],
        4.0,
        0.42,
    )
    # big foreground hand with coins left, price tag held in seller hand right
    body += PA("M -40 730 Q 150 660 320 612", "none", P["ink"], 72) + PA(
        "M -40 730 Q 150 660 320 612", "none", P["skin"], 64
    )
    body += hand_shape(
        322, 606, 2.55, rot=-14, flip=1, mode="palm", skin=P["skin"], skin_l=P["skin_l"]
    )
    for cx, cy, st in [(470, 598, 2), (520, 612, 1), (560, 590, 1), (440, 622, 1)]:
        body += coin(cx, cy, 17, stack=st)
    body += hand_shape(
        726,
        512,
        2.15,
        rot=176,
        flip=1,
        mode="pinch",
        skin=P["seller_skin"] if "seller_skin" in P else "#B58664",
        skin_l="#CDA07D",
    )
    body += G(
        R(-54, -34, 108, 68, "#E9D8B8", P["ink"], 2.4, rx=2)
        + PA(
            "M -38 -18 l 76 0 M -38 -2 l 58 0 M -38 14 l 68 0",
            "none",
            P["ink_soft"],
            2.6,
            0.55,
        )
        + C(26, 10, 9, P["terracotta"], op=0.75),
        "translate(708,408) rotate(-8)",
    )
    # small still coins on table
    body += coin(760, 660, 16, stack=1) + coin(806, 646, 16)
    return finish_panel(defs, body, 29, "light", 0.34)


def s30():
    defs, back, front = stall_parts("counter", "morning", "p30", 30)
    seller = draw_person(
        906, 590, 1.88, "seller", "palms", -1, "tired", shoes="plain", shadow=False
    )
    shoes = shoe_pair(660, 574, 1.46, new=False, cracked=True)
    nono = draw_person(332, 704, 2.1, "nono", "shrug", 1, "focus", shadow_op=0.27)
    body = back + seller + front + shoes + nono
    body += dust_specks(12, 30, (160, 180, 900, 280), P["amber_hi"], 0.28)
    return finish_panel(defs, body, 30, "light", 0.28)


def s31():
    defs, back, front = stall_parts("counter", "morning", "p31", 31)
    # softened background: blur whole bg group? wrap back in blur filter lightly? keep tarp + board
    body = back + front
    # character medium-close focus
    body += draw_person(
        410, 742, 3.35, "nono", "hands_pouch", 1, "look_down", shadow=False
    )
    # pouch in front of hands
    body += pouch(505, 576, 1.55, open_=True)
    # coin being dropped
    body += coin(472, 512, 16) + coin(498, 498, 14)
    body += PA("M 488 486 q 8 18 2 34", "none", P["chalk"], 3.4, 0.45)
    # sparkle glint on coin
    body += PA("M 448 488 l 14 -12 M 470 480 l 10 -12", "none", P["amber_hi"], 4.0, 0.6)
    body += E(520, 480, 150, 110, P["amber_hi"], op=0.12, extra='filter="url(#blur22)"')
    return finish_panel(defs, body, 31, "light", 0.36)


def s32():
    defs, body = bg_pavement("p32", 32)
    # soften background stall slightly via overlay haze
    body += R(0, 0, W, H, "#E8DCC0", op=0.1)
    body += P_(
        [(640, 660), (900, 700), (1020, 704), (700, 672)], P["shadow_d"], op=0.18
    )
    body += draw_person(640, 664, 2.08, "nono", "walk_sad", 1, "tired", shadow_op=0.28)
    # dropped shoulders cue + bare feet emphasized
    body += PA("M 626 440 q 14 10 30 6", "none", P["ink_soft"], 2.6, 0.33)
    # small pouch hanging at side
    body += G(
        PA(
            "M 0 0 q 14 0 18 14 l -4 14 q -14 4 -26 -2 l -4 -12 q 4 -12 16 -14 Z",
            "#7B6A5B",
            P["ink"],
            2.0,
        )
        + PA("M 4 2 q 8 -16 16 -2", "none", P["leather_l"], 2.4),
        "translate(716,586) rotate(8)",
    )
    body += dust_specks(12, 32, (160, 160, 900, 340), P["paper_l"], 0.34)
    return finish_panel(defs, body, 32, "light", 0.26)


def s33():
    defs, body = full_court(
        "day",
        (960, 180),
        horizon=418,
        seed=33,
        uid="p33",
        goal_x=790,
        goal_w=240,
        tree=True,
        tree_x=1135,
        lit=False,
    )
    # friends playing softly in background right
    body += draw_person(890, 572, 0.98, "friendA", "run_a", 1, "smile", shadow_op=0.16)
    body += draw_person(
        1004, 566, 0.95, "friendC", "ready", -1, "smile", shadow_op=0.15
    )
    body += draw_person(1072, 578, 0.9, "friendD", "run_b", -1, "smile", shadow_op=0.14)
    body += ball(824, 540, 13)
    body += PA(
        "M 1140 500 q 40 -18 84 -8 M 1136 530 q 46 -14 92 -2",
        "none",
        P["amber_hi"],
        4.0,
        0.45,
    )
    # Nono passing court left foreground, pauses / head turns toward sound
    body += draw_person(356, 664, 2.02, "nono", "stand", 1, "focus", shadow_op=0.26)
    body += sack(496, 664, 1.06, cans=True)
    body += PA(
        "M 470 468 q 30 -8 60 -4 M 474 488 q 32 -6 62 0", "none", P["chalk"], 3.4, 0.42
    )
    body += dust_specks(16, 33, (120, 180, 1040, 380), P["paper_l"], 0.4)
    return finish_panel(defs, body, 33, "light", 0.26)


def s34():
    uid = "p34"
    defs = f"""
    <linearGradient id="conc_{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#BDB29C"/><stop offset="55%" stop-color="#A69D8B"/><stop offset="100%" stop-color="#8A8376"/>
    </linearGradient>
    <radialGradient id="sun_{uid}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFF0C8" stop-opacity="0.65"/><stop offset="100%" stop-color="#E3B23C" stop-opacity="0"/>
    </radialGradient>"""
    body = [R(0, 0, W, H, f"url(#conc_{uid})")]
    # court line diagonal
    body.append(P_([(0, 130), (1280, 52), (1280, 84), (0, 168)], P["chalk"], op=0.3))
    # concrete cracks / dust
    rnd = random.Random(34)
    for _ in range(10):
        x = rnd.randint(40, W - 80)
        y = rnd.randint(120, H - 60)
        body.append(
            PA(
                f"M {x} {y} l {rnd.randint(22, 60)} {rnd.randint(-12, 14)} l {rnd.randint(12, 40)} {rnd.randint(-8, 10)}",
                "none",
                P["ink_soft"],
                rnd.uniform(1.2, 2.2),
                0.3,
            )
        )
    body.append(E(1010, 120, 340, 220, f"url(#sun_{uid})", op=0.8))
    # Nono lower body: shorts hems top, legs, big bare feet with faint chalk stripes
    body.append(
        P_([(330, -30), (560, -30), (592, 112), (386, 126)], "#6E6353", P["ink"], 4.5)
    )
    body.append(
        P_([(678, -30), (910, -30), (882, 118), (660, 100)], "#6E6353", P["ink"], 4.5)
    )
    body += big_foot(
        500,
        396,
        176,
        258,
        rot=-5,
        stripes=2,
        chalk_op=0.42,
        skin=P["skin"],
        skin_l=P["skin_l"],
    )
    body += big_foot(
        604,
        408,
        180,
        262,
        rot=5,
        stripes=2,
        chalk_op=0.4,
        skin=P["skin"],
        skin_l=P["skin_l"],
    )
    # rolling ball coming to rest near his foot
    body.append(
        ball_trail(
            [(1260, 480), (1110, 520), (960, 550), (840, 566)],
            col=P["chalk"],
            sw=4.0,
            op=0.48,
            dash="10 12",
        )
    )
    body.append(ball(770, 554, 64))
    body.append(E(790, 622, 76, 16, P["shadow_d"], op=0.24))
    body.append(can_dust_cloud(704, 606, 1.4, 0.2, 34))
    body += dust_specks(22, 34, (300, 260, 700, 340), P["paper_l"], 0.42)
    return finish_panel(defs, "".join(body), 34, "light", 0.28)


def s35():
    defs, body = full_court(
        "day",
        (960, 180),
        horizon=412,
        seed=35,
        uid="p35",
        goal_x=790,
        goal_w=240,
        tree=True,
        tree_x=1140,
        lit=False,
    )
    # friends paused in background right
    body += draw_person(
        1028, 592, 1.2, "friendA", "stand", -1, "neutral", shadow_op=0.18
    )
    body += draw_person(
        1120, 602, 1.08, "friendC", "stand", -1, "neutral", shadow_op=0.16
    )
    body += ball(714, 666, 25)
    body += ball_trail(
        [(600, 662), (648, 668), (690, 668)], col=P["chalk"], sw=2.8, op=0.4
    )
    # Nono starts to lift foot / send it back then pauses, small internal choice
    body += draw_person(476, 664, 2.22, "nono", "pass", 1, "determined", shadow_op=0.27)
    # pause beat around head / foot: tiny hesitation arcs
    body += PA(
        "M 622 432 q 14 12 10 28 M 630 470 q 12 8 6 20", "none", P["chalk"], 3.6, 0.42
    )
    body += P_([(476, 668), (330, 700), (300, 708), (458, 680)], P["shadow_d"], op=0.17)
    body += dust_specks(14, 35, (130, 180, 1000, 360), P["paper_l"], 0.36)
    return finish_panel(defs, body, 35, "light", 0.26)


def s36():
    defs, body = full_court(
        "day",
        (960, 176),
        horizon=408,
        seed=36,
        uid="p36",
        goal_x=790,
        goal_w=240,
        tree=True,
        tree_x=1140,
        lit=False,
    )
    # friends pause in background right, softly small
    body += draw_person(
        966, 586, 1.15, "friendA", "stand", -1, "surprised", shadow_op=0.16
    )
    body += draw_person(
        1064, 590, 1.05, "friendC", "stand", -1, "surprised", shadow_op=0.15
    )
    body += draw_person(
        1158, 584, 0.95, "friendD", "stand", -1, "surprised", shadow_op=0.14
    )
    body += ball(724, 668, 27)
    body += draw_person(
        442, 668, 2.42, "nono", "call", 1, "quick_smile", shadow_op=0.28
    )
    # call/sound arcs near raised hand
    body += PA(
        "M 652 486 q 34 -16 66 -8 M 650 512 q 40 -12 78 0 M 648 538 q 32 -8 60 2",
        "none",
        P["chalk"],
        4.0,
        0.52,
    )
    body += dust_specks(18, 36, (160, 240, 980, 340), P["paper_l"], 0.38)
    return finish_panel(defs, body, 36, "light", 0.26)


def s37():
    defs, body = full_court(
        "day",
        (980, 160),
        horizon=392,
        seed=37,
        uid="p37",
        goal_x=800,
        goal_w=230,
        tree=True,
        tree_x=1140,
        lit=False,
    )
    # warm shaft through the day
    body += P_(
        [(1280, -20), (560, 360), (690, 560), (1280, 310)],
        P["amber_hi"],
        op=0.16,
        extra='filter="url(#blur10)"',
    )
    # sack dropped behind, crate nearby
    body += sack(292, 648, 1.35, lying=True, cans=True)
    body += crate(216, 668, 1.0, bottles=3, handle=True)
    # Nono kneeling, drawing fresh chalk stripes
    body += draw_person(
        600, 654, 3.02, "nono", "kneel_chalk", 1, "focus", shadow_op=0.28
    )
    body += G(
        chalk_piece(0, 0, 2.0, rot=28, dust=False), "translate(660,566) rotate(10)"
    )
    # big emphasis on fresh chalk stripes at his feet / dust catches sun
    body += E(660, 628, 95, 28, P["chalk"], op=0.18)
    rnd = random.Random(37)
    for _ in range(28):
        x = rnd.uniform(540, 780)
        y = rnd.uniform(540, 680)
        body += C(
            x,
            y,
            rnd.uniform(1.8, 5.5),
            rnd.choice([P["chalk"], P["amber_hi"]]),
            op=rnd.uniform(0.35, 0.85),
        )
    for _ in range(8):
        x = rnd.uniform(560, 770)
        y = rnd.uniform(560, 660)
        body += E(x, y, rnd.uniform(12, 26), rnd.uniform(5, 14), P["chalk"], op=0.14)
    body += PA("M 556 634 q 36 -18 80 -8", "none", P["chalk"], 4.2, 0.5)
    return finish_panel(defs, body, 37, "warm", 0.26)


def s38():
    defs, body = full_court(
        "golden",
        (960, 185),
        horizon=418,
        seed=38,
        uid="p38",
        goal_x=790,
        goal_w=245,
        tree=True,
        tree_x=1145,
        lit=False,
    )
    body += draw_person(
        1040, 590, 1.26, "friendD", "run_a", -1, "laugh", shadow_op=0.18
    )
    body += draw_person(332, 610, 1.34, "friendA", "ready", 1, "smile", shadow_op=0.2)
    body += draw_person(
        872, 628, 1.72, "friendB", "take_ball", -1, "laugh", shadow_op=0.23
    )
    body += draw_person(744, 566, 1.2, "friendC", "run_b", -1, "smile", shadow_op=0.17)
    body += ball(660, 604, 20)
    body += ball_trail(
        [(566, 632), (612, 614), (640, 606)], col=P["chalk"], sw=2.6, op=0.46
    )
    body += draw_person(
        486, 662, 2.02, "nono", "run_a", 1, "quick_smile", shadow_op=0.26
    )
    body += can_dust_cloud(524, 688, 1.05, 0.22, 38)
    body += PA(
        "M 300 640 l 52 -14 M 322 666 l 58 -12", "none", P["amber_hi"], 3.2, 0.45
    )
    body += dust_specks(20, 38, (140, 340, 1040, 300), P["paper_l"], 0.44)
    return finish_panel(defs, body, 38, "warm", 0.28)


# ===========================================================================
# GROUP F — cleanup game (s39–s42)
# ===========================================================================
def s39():
    defs, body = full_court(
        "cleanup",
        (900, 200),
        horizon=415,
        seed=39,
        uid="p39",
        goal_x=790,
        goal_w=240,
        tree=True,
        tree_x=1140,
        lit=True,
    )
    body += E(1040, 480, 260, 130, P["amber_l"], op=0.2, extra='filter="url(#blur22)"')
    body += sack(304, 654, 1.15, cans=True)
    body += draw_person(454, 654, 1.88, "nono", "collect", 1, "smile", shadow_op=0.25)
    # scattered cans
    for cx, cy, rot in [
        (540, 668, 72),
        (588, 648, 20),
        (632, 676, -30),
        (500, 684, 10),
        (690, 660, 88),
    ]:
        body += can(cx, cy, 0.85, rot=rot, shadow=True)
    body += draw_person(
        766, 648, 1.72, "friendB", "collect", -1, "smile", shadow_op=0.22
    )
    body += draw_person(936, 618, 1.42, "friendD", "run_a", -1, "smile", shadow_op=0.19)
    # first friend joining motion / can handoff
    body += PA(
        "M 712 528 q 16 -16 34 -12 M 846 552 q 20 -14 38 -8",
        "none",
        P["amber_hi"],
        3.2,
        0.45,
    )
    # long warm shadows to left
    for sx, sy, s in [(454, 658, 1.0), (766, 652, 0.8), (936, 622, 0.7)]:
        body += P_(
            [
                (sx, sy),
                (sx - 150 * s, sy + 30 * s),
                (sx - 130 * s, sy + 40 * s),
                (sx + 8, sy + 10),
            ],
            P["shadow_d"],
            op=0.18,
        )
    body += dust_specks(16, 39, (120, 180, 1080, 380), P["amber_hi"], 0.42)
    return finish_panel(defs, body, 39, "warm", 0.32)


def s40():
    defs, body = full_court(
        "cleanup",
        (900, 205),
        horizon=412,
        seed=40,
        uid="p40",
        goal_x=790,
        goal_w=240,
        tree=True,
        tree_x=1145,
        lit=True,
    )
    body += E(1000, 460, 280, 140, P["amber_l"], op=0.22, extra='filter="url(#blur22)"')
    # line of four kids passing cans hand-to-hand (diagonal into depth)
    body += sack(250, 658, 1.06, cans=True) + crate(
        1040, 610, 0.84, bottles=3, handle=True
    )
    body += draw_person(1018, 614, 1.52, "friendD", "pass", -1, "laugh", shadow_op=0.2)
    body += draw_person(832, 628, 1.72, "friendC", "pass", -1, "laugh", shadow_op=0.22)
    body += draw_person(
        646, 642, 1.78, "friendB", "take_ball", -1, "laugh", shadow_op=0.23
    )
    body += draw_person(452, 658, 1.86, "nono", "pass", 1, "laugh", shadow_op=0.25)
    # cans arcing hand to hand (orange paths + little cans at apex)
    for x1, x2, y1, y2, apex in [
        (566, 606, 610, 600, 30),
        (744, 790, 598, 588, 26),
        (932, 978, 584, 576, 22),
    ]:
        body += PA(
            f"M {x1} {y1} Q {(x1 + x2) / 2} {y1 - apex} {x2} {y2}",
            "none",
            P["ochre_l"],
            3.4,
            0.65,
            extra='stroke-dasharray="5 6"',
        )
        body += can((x1 + x2) / 2, (y1 + y2) / 2 - apex * 0.72, 0.85, rot=28)
    body += can(560, 620, 0.95, rot=18, shadow=False)
    body += PA(
        "M 330 520 q 18 -14 36 -10 M 720 500 q 18 -14 34 -8",
        "none",
        P["amber_hi"],
        3.4,
        0.5,
    )
    # long shadows
    for sx, sy, sc in [
        (452, 662, 1.0),
        (646, 646, 0.85),
        (832, 632, 0.75),
        (1018, 618, 0.65),
    ]:
        body += P_(
            [
                (sx, sy),
                (sx - 150 * sc, sy + 26 * sc),
                (sx - 130 * sc, sy + 36 * sc),
                (sx + 8, sy + 10),
            ],
            P["shadow_d"],
            op=0.18,
        )
    body += dust_specks(18, 40, (140, 200, 1040, 380), P["amber_hi"], 0.46)
    return finish_panel(defs, body, 40, "warm", 0.31)


def s41():
    defs, body = full_court(
        "cleanup",
        (880, 220),
        horizon=410,
        seed=41,
        uid="p41",
        goal_x=790,
        goal_w=250,
        tree=True,
        tree_x=1145,
        lit=True,
    )
    body += E(980, 460, 300, 140, P["amber_l"], op=0.24, extra='filter="url(#blur22)"')
    # warm lit windows in bairro (extra glow dots)
    for wx in (86, 260, 470, 690, 930, 1130):
        body += C(wx, 386, 34, P["amber_l"], op=0.26, extra='filter="url(#blur10)"')
        body += R(wx - 5, 376, 10, 14, P["amber_hi"], op=0.9)
    # kids small-mid in distance cleanup game
    body += draw_person(520, 592, 1.12, "nono", "pass", 1, "laugh", shadow_op=0.18)
    body += draw_person(
        604, 588, 1.1, "friendB", "take_ball", -1, "laugh", shadow_op=0.17
    )
    body += draw_person(686, 582, 1.08, "friendC", "pass", -1, "laugh", shadow_op=0.16)
    body += draw_person(758, 578, 1.02, "friendD", "pass", -1, "laugh", shadow_op=0.15)
    # cans arcing line
    for x1, x2, y1 in [(578, 604, 540), (650, 680, 536), (720, 748, 530)]:
        body += PA(
            f"M {x1} {y1} q {(x2 - x1) / 2} -22 {x2 - x1} 0",
            "none",
            P["ochre_l"],
            2.8,
            0.6,
            extra='stroke-dasharray="4 5"',
        )
    # long dusk shadows
    for sx, sy, sc in [
        (520, 596, 0.9),
        (604, 592, 0.8),
        (686, 586, 0.7),
        (758, 582, 0.65),
    ]:
        body += P_(
            [
                (sx, sy),
                (sx - 170 * sc, sy + 34 * sc),
                (sx - 140 * sc, sy + 44 * sc),
                (sx + 8, sy + 10),
            ],
            P["shadow_d"],
            op=0.2,
        )
    body += sack(420, 624, 1.0, cans=True)
    body += dust_specks(24, 41, (100, 120, 1080, 460), P["amber_hi"], 0.5)
    return finish_panel(defs, body, 41, "warm", 0.34)


def s42():
    uid = "p42"
    defs = f"""
    <linearGradient id="paper_{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#EFE1C4"/><stop offset="100%" stop-color="#D8C3A0"/>
    </linearGradient>
    <clipPath id="clipA_{uid}"><rect x="54" y="86" width="430" height="548" rx="10"/></clipPath>
    <clipPath id="clipB_{uid}"><path d="M 518 86 L 1226 86 L 1226 382 L 518 418 Z"/></clipPath>
    <clipPath id="clipC_{uid}"><path d="M 518 458 L 1226 422 L 1226 634 L 518 634 Z"/></clipPath>"""
    # full-day court reused inside clips; build raw (defs+body) from full_court
    court_defs, court_body = full_court(
        "day",
        (940, 170),
        horizon=400,
        seed=42,
        uid="mc",
        goal_x=780,
        goal_w=240,
        tree=True,
        tree_x=1130,
        lit=False,
    )
    body = [R(0, 0, W, H, f"url(#paper_{uid})")]
    # torn-paper panel A: collecting crate & sack (left)
    a_parts = []
    a_parts.append(P_([(40, 40), (500, 40), (500, 680), (40, 680)], "#C99A6B"))
    a_parts.append(P_([(40, 420), (500, 390), (500, 700), (40, 700)], "#9C7E64"))
    a_parts.append(P_([(40, 420), (500, 390), (500, 432), (40, 462)], "#8A6E5B"))
    for i in range(3):
        a_parts.append(
            R(
                300 + i * 40,
                300,
                38,
                80,
                ["#B36A4C", "#C79562", "#A85A3E"][i],
                P["ink_soft"],
                1.5,
                op=0.75,
            )
        )
    a_parts.append(sack(150, 598, 1.65, cans=True))
    a_parts.append(crate(332, 620, 1.9, bottles=4, handle=True))
    for cx, cy, rot in [(140, 650, 76), (214, 668, 14), (458, 654, -20)]:
        a_parts.append(can(cx, cy, 1.2, rot=rot, shadow=True))
    a_parts.append(dust_specks(20, 42, (60, 100, 420, 500), P["amber_hi"], 0.5))
    body.append(
        G(
            G("".join(a_parts), 'filter="url(#wobble)"'),
            extra=f'clip-path="url(#clipA_{uid})"',
        )
    )
    body.append(R(54, 86, 430, 548, "none", P["ink"], 3.2, rx=10))
    # torn-paper panel B: playing on court (upper right)
    # reuse court scene scaled/cropped: build mini scene with court elements
    b_parts = []
    b_parts.append(R(500, 70, 760, 380, "#EAD3AA"))
    b_parts.append(houses_row(310, 500, 1250, 44, 0.72, 0.9, False))
    b_parts.append(R(500, 300, 780, 160, "#BDB29A"))
    b_parts.append(
        PA("M 540 458 L 690 320 L 1160 320 L 1250 458", "none", P["chalk"], 4.5, 0.55)
    )
    b_parts.append(
        PA("M 650 320 L 650 240 L 1100 240 L 1100 320", "none", P["chalk_dim"], 4, 0.85)
    )
    b_parts.append(C(830, 140, 60, P["amber_hi"], op=0.7))
    b_parts.append(
        draw_person(760, 430, 1.9, "nono", "dribble", 1, "quick_smile", shadow_op=0.22)
    )
    b_parts.append(ball(886, 430, 20))
    b_parts.append(
        draw_person(1010, 410, 1.72, "friendB", "ready", -1, "laugh", shadow_op=0.2)
    )
    b_parts.append(
        draw_person(616, 420, 1.4, "friendD", "run_a", 1, "laugh", shadow_op=0.16)
    )
    b_parts.append(can_dust_cloud(796, 446, 0.9, 0.22, 42))
    body.append(
        G(
            G("".join(b_parts), 'filter="url(#wobble)"'),
            extra=f'clip-path="url(#clipB_{uid})"',
        )
    )
    body.append(PA("M 518 86 L 1226 86 L 1226 382 L 518 418 Z", "none", P["ink"], 3.2))
    # torn-paper panel C: feet & ball / play glimpse (lower right)
    c_parts = []
    c_parts.append(R(500, 400, 780, 260, "#B9AD96"))
    c_parts.append(
        PA("M 520 660 L 640 470 L 1120 470 L 1240 660", "none", P["chalk"], 4.5, 0.5)
    )
    c_parts.append(
        draw_person(660, 650, 2.15, "nono", "run_b", 1, "smile", shadow_op=0.22)
    )
    c_parts.append(ball(818, 606, 25))
    c_parts.append(
        ball_trail(
            [(700, 640), (752, 624), (790, 612)], col=P["chalk"], sw=2.6, op=0.45
        )
    )
    c_parts.append(
        draw_person(1040, 644, 1.95, "friendC", "run_a", -1, "smile", shadow_op=0.2)
    )
    c_parts.append(can_dust_cloud(700, 670, 1.0, 0.22, 43))
    c_parts.append(dust_specks(18, 43, (540, 440, 660, 220), P["amber_hi"], 0.55))
    body.append(
        G(
            G("".join(c_parts), 'filter="url(#wobble)"'),
            extra=f'clip-path="url(#clipC_{uid})"',
        )
    )
    body.append(
        PA("M 518 458 L 1226 422 L 1226 634 L 518 634 Z", "none", P["ink"], 3.2)
    )
    # torn paper / tape / pencil marks binding the montage
    body.append(PA("M 490 70 L 522 88 L 512 410 L 482 398 Z", "#EAD3AA", P["ink"], 2.4))
    body.append(
        P_(
            [(76, 58), (154, 52), (160, 92), (82, 98)],
            "#D9BE8E",
            P["ink_soft"],
            1.4,
            0.85,
        )
    )
    body.append(
        P_(
            [(1090, 600), (1170, 592), (1176, 630), (1096, 640)],
            "#D9BE8E",
            P["ink_soft"],
            1.4,
            0.85,
        )
    )
    body += dust_specks(20, 42, (50, 50, 1180, 600), P["paper_l"], 0.4)
    return finish_panel(defs, "".join(body), 42, "warm", 0.32)


# ===========================================================================
# GROUP G — later, the different shoes (s43–s47)
# ===========================================================================
def s43():
    defs, back, front = stall_parts("counter", "day", "p43", 43)
    seller = draw_person(
        1012, 582, 1.85, "seller", "stand", -1, "smile", shoes="plain", shadow=False
    )
    shoes = shoe_pair(704, 584, 1.56, new=True, cracked=False)
    body = back + seller + front + shoes
    # foreground wooden bench/board with new shoes being cleaned
    body += P_(
        [(280, 612), (760, 592), (820, 682), (250, 704)], "#966B45", P["ink"], 2.6
    )
    body += PA(
        "M 320 640 Q 520 612 760 620 M 300 672 Q 520 646 792 656",
        "none",
        "#6B4A31",
        2.0,
        0.45,
    )
    body += draw_person(
        352, 742, 3.15, "nono", "clean_shoe", 1, "quick_smile", shadow=False
    )
    body += shoe_pair(470, 606, 1.55, new=True, cracked=False)
    # cloth in hand
    body += G(
        PA(
            "M -34 -20 Q 0 -32 38 -18 Q 24 8 4 26 Q -22 16 -34 -20 Z",
            "#E7DDC4",
            P["ink"],
            2.2,
        )
        + PA(
            "M -16 -12 Q 4 4 20 6 M -6 -20 Q 10 -8 24 -8",
            "none",
            P["chalk_dim"],
            1.8,
            0.6,
        ),
        "translate(432,556) rotate(-18)",
    )
    body += E(430, 520, 120, 80, P["amber_hi"], op=0.14, extra='filter="url(#blur22)"')
    body += dust_specks(20, 43, (250, 360, 520, 260), P["amber_hi"], 0.45)
    return finish_panel(defs, body, 43, "light", 0.3)


def s44():
    uid = "p44"
    defs = f"""
    <linearGradient id="tarp_{uid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#68859A"/><stop offset="55%" stop-color="#4A667B"/><stop offset="100%" stop-color="#344C5F"/>
    </linearGradient>
    <linearGradient id="wood_{uid}" x1="0" y1="0" x2="1" y2="0.2">
      <stop offset="0%" stop-color="#B0885C"/><stop offset="55%" stop-color="#946A45"/><stop offset="100%" stop-color="#745137"/>
    </linearGradient>
    <radialGradient id="warm_{uid}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFE8B0" stop-opacity="0.85"/><stop offset="100%" stop-color="#E3B23C" stop-opacity="0"/>
    </radialGradient>"""
    body = [R(0, 0, W, H, f"url(#tarp_{uid})")]
    for i in range(4):
        body.append(
            PA(
                f"M {100 + i * 330} -10 Q {150 + i * 330} 220 {80 + i * 330} 430",
                "none",
                "#2C4052",
                26,
                0.36,
                extra='filter="url(#blur10)"',
            )
        )
    body.append(C(1020, 120, 300, f"url(#warm_{uid})", op=0.9))
    # wooden table/bench
    body.append(
        P_(
            [(0, 380), (1280, 320), (1280, 720), (0, 720)],
            f"url(#wood_{uid})",
            P["ink"],
            3.0,
        )
    )
    body.append(L(0, 380, 1280, 320, "#D0A473", 5, 0.35))
    rnd = random.Random(44)
    for i in range(8):
        yy = 410 + i * 38
        body.append(
            PA(
                f"M -20 {yy} Q 310 {yy - rnd.randint(6, 22)} 660 {yy + 4} T 1300 {yy - 14}",
                "none",
                "#6B4A31",
                2.0,
                0.34,
            )
        )
    body.append(E(560, 608, 360, 56, "#3A2416", op=0.3, extra='filter="url(#blur10)"'))
    # one used tan leather shoe side view, large (new pair) with two fresh chalk stripes
    body.append(shoe_pair(566, 512, 5.7, new=True, cracked=False, chalk=True, single=True))
    # hand + forearm entering from upper right, chalk touching shoe side
    body.append(PA("M 1300 130 Q 1020 250 806 430", "none", P["ink"], 44))
    body.append(PA("M 1300 130 Q 1020 250 806 430", "none", P["skin"], 36))
    body.append(hand_shape(806, 432, 1.8, rot=162, flip=1, mode="pinch", skin=P["skin"], skin_l=P["skin_l"]))
    body.append(G(chalk_piece(0, 0, 2.1, rot=34, dust=False), "translate(742,468) rotate(22)"))
    # chalk dust
    # chalk dust
    rnd = random.Random(46)
    for _ in range(30):
        x = rnd.uniform(500, 860)
        y = rnd.uniform(380, 590)
        body.append(
            C(
                x,
                y,
                rnd.uniform(1.6, 5.2),
                rnd.choice([P["chalk"], P["chalk_dim"]]),
                op=rnd.uniform(0.3, 0.85),
            )
        )
    for _ in range(8):
        x = rnd.uniform(600, 880)
        y = rnd.uniform(430, 590)
        body.append(
            E(x, y, rnd.uniform(12, 26), rnd.uniform(5, 13), P["chalk"], op=0.13)
        )
    body += dust_specks(22, 44, (180, 80, 900, 420), P["amber_hi"], 0.5)
    return finish_panel(defs, "".join(body), 44, "warm", 0.34)


def s45():
    defs, body = full_court(
        "day",
        (960, 180),
        horizon=418,
        seed=45,
        uid="p45",
        goal_x=790,
        goal_w=240,
        tree=True,
        tree_x=1140,
        lit=False,
    )
    # friends nearby reacting / running
    body += draw_person(
        886, 624, 1.68, "friendB", "ready", -1, "surprised", shadow_op=0.22
    )
    body += draw_person(
        1034, 602, 1.42, "friendC", "stand", -1, "smile", shadow_op=0.19
    )
    body += draw_person(300, 612, 1.35, "friendD", "run_a", 1, "laugh", shadow_op=0.18)
    # bobbling ball with ghost positions
    body += ball_trail(
        [(650, 648), (678, 606), (716, 640), (748, 618)],
        col=P["chalk"],
        sw=2.8,
        op=0.48,
    )
    body += ball(668, 606, 19, shadow=False, op=0.36)
    body += ball(746, 648, 23)
    body += E(760, 668, 30, 7, P["shadow_d"], op=0.24)
    # Nono in new shoes (tan + chalk stripes) mistimed touch, surprised
    body += draw_person(
        512,
        664,
        2.06,
        "nono",
        "stumble",
        1,
        "surprised",
        shoes="new",
        chalk_shoes=True,
        shadow_op=0.27,
    )
    body += can_dust_cloud(566, 688, 1.05, 0.24, 45)
    # surprise ticks near head
    body += PA(
        "M 532 392 l -12 -16 M 560 382 l 2 -20 M 588 392 l 14 -14",
        "none",
        P["ink"],
        3.4,
        0.6,
    )
    body += dust_specks(18, 45, (130, 200, 1040, 360), P["paper_l"], 0.42)
    return finish_panel(defs, body, 45, "warm", 0.25)


def s46():
    defs, body = full_court(
        "day",
        (965, 180),
        horizon=418,
        seed=46,
        uid="p46",
        goal_x=790,
        goal_w=240,
        tree=True,
        tree_x=1140,
        lit=False,
    )
    body += draw_person(298, 612, 1.42, "friendD", "laugh", 1, "laugh", shadow_op=0.19)
    body += draw_person(1034, 610, 1.56, "friendC", "laugh", -1, "laugh", shadow_op=0.2)
    body += draw_person(854, 648, 1.86, "friendB", "laugh", -1, "laugh", shadow_op=0.24)
    body += draw_person(424, 646, 1.82, "friendA", "laugh", 1, "laugh", shadow_op=0.23)
    body += ball(704, 666, 23)
    body += draw_person(
        636,
        664,
        2.08,
        "nono",
        "laugh",
        1,
        "laugh",
        shoes="new",
        chalk_shoes=True,
        shadow_op=0.26,
    )
    # laugh accents
    for lx, ly in [(520, 470), (690, 460), (880, 486), (350, 500)]:
        body += PA(
            f"M {lx} {ly} q 10 -12 22 -6 M {lx + 8} {ly + 12} q 10 -10 20 -4",
            "none",
            P["amber_hi"],
            3.2,
            0.5,
        )
    body += dust_specks(20, 46, (120, 180, 1060, 380), P["paper_l"], 0.45)
    return finish_panel(defs, body, 46, "warm", 0.25)


def s47():
    defs, body = full_court(
        "day",
        (970, 180),
        horizon=418,
        seed=47,
        uid="p47",
        goal_x=790,
        goal_w=240,
        tree=True,
        tree_x=1140,
        lit=False,
    )
    body += E(
        1000, 520, 280, 130, P["amber_hi"], op=0.14, extra='filter="url(#blur22)"'
    )
    body += draw_person(
        1046, 600, 1.32, "friendD", "run_a", -1, "laugh", shadow_op=0.18
    )
    body += draw_person(336, 610, 1.32, "friendA", "ready", 1, "smile", shadow_op=0.19)
    body += draw_person(
        902, 626, 1.74, "friendB", "take_ball", -1, "laugh", shadow_op=0.23
    )
    body += ball_trail(
        [(590, 648), (692, 620), (800, 606)], col=P["chalk"], sw=3.0, op=0.55
    )
    body += ball(706, 608, 21)
    # Nono mid-stride in new shoes, finds rhythm, receives/passes; no final pose
    body += draw_person(
        512,
        664,
        2.08,
        "nono",
        "run_b",
        1,
        "quick_smile",
        shoes="new",
        chalk_shoes=True,
        shadow_op=0.27,
    )
    body += can_dust_cloud(560, 690, 1.0, 0.22, 47)
    # dynamic speed lines / percussion accent visual (short rays at edge)
    body += PA(
        "M 196 430 l 80 -22 M 190 474 l 96 -22 M 210 518 l 76 -16",
        "none",
        P["amber_hi"],
        4.0,
        0.55,
    )
    body += dust_specks(22, 47, (120, 220, 1060, 340), P["paper_l"], 0.46)
    return finish_panel(defs, body, 47, "warm", 0.25)


PANELS = {
    "s01": s01,
    "s02": s02,
    "s03": s03,
    "s04": s04,
    "s05": s05,
    "s06": s06,
    "s07": s07,
    "s08": s08,
    "s09": s09,
    "s10": s10,
    "s11": s11,
    "s12": s12,
    "s13": s13,
    "s14": s14,
    "s15": s15,
    "s16": s16,
    "s17": s17,
    "s18": s18,
    "s19": s19,
    "s20": s20,
    "s21": s21,
    "s22": s22,
    "s23": s23,
    "s24": s24,
    "s25": s25,
    "s26": s26,
    "s27": s27,
    "s28": s28,
    "s29": s29,
    "s30": s30,
    "s31": s31,
    "s32": s32,
    "s33": s33,
    "s34": s34,
    "s35": s35,
    "s36": s36,
    "s37": s37,
    "s38": s38,
    "s39": s39,
    "s40": s40,
    "s41": s41,
    "s42": s42,
    "s43": s43,
    "s44": s44,
    "s45": s45,
    "s46": s46,
    "s47": s47,
}
