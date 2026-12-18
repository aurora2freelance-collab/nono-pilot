#!/usr/bin/env python3
"""NONO visual-element sheets (cast, model, props, palette, motifs, route, color script, sets)."""

from __future__ import annotations
import math, random, time
from pathlib import Path
from html import escape as hesc
from stylekit import *
from panels import big_foot, hand_shape
from scenes import stall_parts, home_parts, bg_alley, bg_snack

SW, SH = 1920, 1080
OUT = ELEM_DIR
FONT = "DejaVu Sans, Liberation Sans, Arial, sans-serif"
SERIF = "DejaVu Serif, Liberation Serif, Georgia, serif"


def T(
    x,
    y,
    text,
    size=18,
    fill=None,
    weight=400,
    anchor="start",
    family=FONT,
    ls=0,
    op=1,
    style="",
):
    fill = fill or P["ink"]
    return (
        f'<text x="{f(x)}" y="{f(y)}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}" opacity="{op}" {style}>{hesc(str(text))}</text>'
    )


def paper_base(title, kicker, subtitle, seed=5):
    defs = """
    <linearGradient id="paperG" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#F7EFDD"/><stop offset="100%" stop-color="#EADCC0"/>
    </linearGradient>"""
    body = [R(0, 0, SW, SH, "url(#paperG)")]
    # soft decorative blotches
    for cx, cy, rx, ry, col, op in [
        (1720, 120, 420, 260, "#E8C89A", 0.35),
        (140, 980, 380, 260, "#D8B68A", 0.28),
        (1600, 960, 430, 280, "#B9C4B2", 0.18),
        (300, 130, 300, 200, "#F2D9B2", 0.3),
    ]:
        body.append(E(cx, cy, rx, ry, col, op=op, extra='filter="url(#blur22)"'))
    # border rules + corner ticks
    body.append(R(48, 40, SW - 96, SH - 80, "none", P["ink"], 2.0, rx=6, op=0.55))
    for cx, cy, sx, sy in [
        (64, 56, 1, 1),
        (SW - 64, 56, -1, 1),
        (64, SH - 56, 1, -1),
        (SW - 64, SH - 56, -1, -1),
    ]:
        body.append(
            PA(
                f"M {cx} {cy + sy * 22} L {cx} {cy} L {cx + sx * 22} {cy}",
                "none",
                P["ink"],
                3.0,
                0.8,
            )
        )
    # header
    body.append(T(92, 94, kicker, 17, P["terracotta"], 700, ls=3))
    body.append(T(90, 156, title, 48, P["ink"], 700, family=SERIF))
    body.append(T(92, 196, subtitle, 19, P["ink_soft"]))
    body.append(L(92, 216, SW - 92, 216, P["ink"], 1.8, 0.4))
    return defs, "".join(body)


def wrap_sheet(body, defs="", seed=5):
    content = (
        body
        + f'<rect x="0" y="0" width="{SW}" height="{SH}" filter="url(#grain)" opacity="0.15" style="mix-blend-mode:multiply"/>'
    )
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SW} {SH}" width="{SW}" height="{SH}"><defs>{base_defs(seed)}{defs}</defs>{content}</svg>'


def chip(x, y, col, r=11):
    return C(x, y, r, col, P["ink"], 1.5)


def head_badge(cx, cy, r, kind, mood, pose_label=None):
    cfg = CFG[kind]
    g = []
    g.append(C(cx, cy, r + 16, "#FBF3E1", P["ink_soft"], 2.0, 0.9))
    # hair behind + face, scaled local
    s = r / 11.4
    g.append(
        G(
            hair_shape(cfg["hair_style"], 11.4, cfg["hair"], cfg.get("cap"))
            + face(0, 0, 11.4, mood, 0, cfg["skin"], cfg["skin_l"], cfg),
            f"translate({f(cx)},{f(cy)}) scale({f(s)})",
        )
    )
    if cfg.get("glasses"):
        g.append(
            G(
                C(-3.6 * s, -1.2 * s, 3 * s, "none", P["ink"], 1.8)
                + C(3.6 * s, -1.2 * s, 3 * s, "none", P["ink"], 1.8)
                + L(-0.6 * s, -1.2 * s, 0.6 * s, -1.2 * s, P["ink"], 1.6),
                f"translate({f(cx)},{f(cy)})",
            )
        )
    return "".join(g)


def card(cx, cy, w, h, label, note, illust, accent=P["terracotta"]):
    g = []
    g.append(R(cx, cy, w, h, "#FBF4E3", P["ink_soft"], 2.4, rx=14))
    g.append(R(cx, cy, w, 44, accent, P["ink_soft"], 2.0, rx=14, op=0.96))
    g.append(R(cx + 2, cy + 28, w - 4, 16, accent, op=1))
    g.append(T(cx + 16, cy + 29, label, 14.5, P["white"], 700, ls=0.8))
    cid = f"cc_{int(cx)}_{int(cy)}"
    g.append(f'<defs><clipPath id="{cid}"><rect x="6" y="46" width="{w - 12}" height="{h - 94}" rx="8"/></clipPath></defs>')
    g.append(G(illust, f"translate({f(cx)},{f(cy)})", extra=f'clip-path="url(#{cid})"'))
    words = note.split(); lines = []; cur = ""
    for wd in words:
        test = (cur + " " + wd).strip()
        if len(test) > 41 and cur:
            lines.append(cur); cur = wd
        else:
            cur = test
    if cur: lines.append(cur)
    for i, ln in enumerate(lines[:2]):
        g.append(T(cx + 16, cy + h - 26 + i * 16, ln, 11.5, P["ink_soft"], 500))
    return "".join(g)

# ===========================================================================
# 01 CAST LINEUP
# ===========================================================================
def sheet_cast():
    defs, bg = paper_base(
        "CAST LINEUP & HEIGHT LOCK",
        "NONO · VISUAL ELEMENTS · 01",
        "Bairro crew + adults · grounded proportions, color identity, wardrobe continuity",
        seed=3,
    )
    body = [bg]
    # ground band
    body.append(R(60, 856, SW - 120, 128, "#C7B79B", P["ink_soft"], 1.8, op=0.66))
    body.append(L(80, 856, SW - 80, 856, P["ink"], 2.6, 0.6))
    # subtle height guide lines behind characters
    for yy, lab in [
        (540, "ADULT ~1.7 m"),
        (600, "OLDER KID ~1.55 m"),
        (660, "NONO ~1.36 m"),
    ]:
        body.append(
            L(
                80,
                yy,
                1820,
                yy,
                P["ink_soft"],
                1.2,
                0.14,
                extra='stroke-dasharray="5 12"',
            )
        )
        body.append(
            T(1818, yy - 8, lab, 11, P["ink_soft"], 400, anchor="end", op=0.55, ls=1)
        )
    y0 = 856
    chars = [
        (
            "nono",
            168,
            3.0,
            "stand",
            1,
            "quick_smile",
            "NONO",
            "lead · barefoot + chalk",
            [P["cobalt"], P["yellow"], P["chalk"], P["skin"]],
        ),
        (
            "friendD",
            352,
            3.5,
            "wave",
            1,
            "smile",
            "FRIEND D",
            "younger · yellow cap",
            ["#8AAE9D", P["yellow"], "#B9825C"],
        ),
        (
            "friendC",
            548,
            3.3,
            "stand",
            1,
            "neutral",
            "FRIEND C",
            "steady defender",
            ["#87A9BC", "#F1E9D8", "#C89A72"],
        ),
        (
            "friendB",
            766,
            3.45,
            "laugh",
            1,
            "laugh",
            "FRIEND B",
            "joker · ball always near",
            ["#C85A3A", "#8B5A3C", P["ink"]],
        ),
        (
            "friendA",
            995,
            3.05,
            "wave",
            1,
            "smile",
            "FRIEND A",
            "tall keeper · green top",
            ["#3F8A5B", "#5A3627", "#3E4A55"],
        ),
        (
            "guardian",
            1210,
            2.62,
            "palms",
            -1,
            "smile",
            "GUARDIAN",
            "warm, practical hands",
            [P["terracotta"], P["cream"], "#8C5B42"],
        ),
        (
            "seller",
            1455,
            2.55,
            "shrug",
            -1,
            "smile",
            "SELLER",
            "fair, steady · tarp stall",
            ["#7B776D", "#6A675E", "#B58664"],
        ),
        (
            "collector",
            1698,
            2.45,
            "stand",
            -1,
            "neutral",
            "COLLECTOR",
            "work clothes · pays fairly",
            ["#5D7285", "#8C6C4A", "#5B3B2C"],
        ),
    ]
    illust = []
    # ground shadows and characters
    for kind, x, s, pose, face_dir, mood, name, sub, chips in chars:
        illust.append(
            draw_person(
                x, y0, s, kind, pose, face_dir, mood, shadow=True, shadow_op=0.2
            )
        )
    # props grounding
    illust.append(ball(468, 866, 24))
    illust.append(sack(1858, 866, 1.15, cans=True) if False else "")
    body.append(G("".join(illust), extra='filter="url(#wobble)"'))
    # labels under ground line
    for kind, x, s, pose, face_dir, mood, name, sub, chips in chars:
        body.append(T(x, 900, name, 17, P["ink"], 700, anchor="middle", ls=1.2))
        body.append(T(x, 922, sub, 12.5, P["ink_soft"], 400, anchor="middle"))
        for i, c in enumerate(chips):
            body.append(chip(x - (len(chips) - 1) * 10 + i * 20, 943, c, 7))
    body.append(
        T(
            960,
            994,
            "WARDROBE LOCKS · Nono: faded cobalt + yellow shirt, patched shorts, barefoot with chalk stripes until ending · Friends keep same clothes all day · Adults: earth/neutral work clothes, no villain coding",
            14,
            P["ink_soft"],
            400,
            anchor="middle",
        )
    )
    body.append(
        T(
            960,
            1020,
            "Relative height hierarchy only; grounded naturalistic proportions (never chibi). Skin tones vary warm brown → tan → light olive under golden light.",
            13,
            P["ink_soft"],
            400,
            anchor="middle",
            op=0.85,
        )
    )
    return wrap_sheet("".join(body), defs, 3)


# ===========================================================================
# 02 NONO MODEL SHEET
# ===========================================================================
def sheet_nono():
    defs, bg = paper_base("NONO — MODEL SHEET & EXPRESSIONS", "NONO · VISUAL ELEMENTS · 02",
                          "Identity lock nono_v1 · poses, feet/shoe states, face range, palette", seed=4)
    body = [bg]
    y0 = 588
    body.append(R(70, 572, 1780, 74, "#CDBD9F", op=0.36))
    body.append(L(82, 590, 1838, 590, P["ink"], 2.2, 0.45))
    illus = []
    illus.append(draw_person(195, y0, 3.0, "nono", "stand", 1, "quick_smile", shadow_op=0.2))
    illus.append(draw_person(495, y0, 3.0, "nono", "dribble", 1, "smile", shadow_op=0.2))
    illus.append(ball(598, y0 - 4, 32))
    illus.append(draw_person(810, y0 - 28, 2.85, "nono", "kneel_chalk", 1, "focus", shadow_op=0.2))
    illus.append(G(chalk_piece(0, 0, 2.0, rot=24, dust=False), "translate(888,504)"))
    illus.append(draw_person(1140, y0, 3.0, "nono", "pass", 1, "quick_smile", shoes="new", chalk_shoes=True, shadow_op=0.2))
    illus.append(ball(1270, y0 - 4, 30))
    body.append(G("".join(illus), extra='filter="url(#wobble)"'))
    for x, lab, sub in [(195, "01 NEUTRAL", "barefoot · chalk on each foot"),
                        (495, "02 QUICK FEET", "lighter on bare feet · dust flick"),
                        (820, "03 CHALK RITUAL", "kneels · careful two stripes"),
                        (1140, "04 NEW SHOES", "tan used pair · 2 chalk side stripes")]:
        body.append(T(x, 624, lab, 14.5, P["ink"], 700, anchor="middle", ls=0.8))
        body.append(T(x, 644, sub, 11.8, P["ink_soft"], 400, anchor="middle"))
    # right detail panel
    dx, dy, dw, dh = 1340, 240, 470, 398
    body.append(R(dx, dy, dw, dh, "#FBF3E2", P["ink_soft"], 2.2, rx=12))
    body.append(T(dx + 20, dy + 34, "DETAIL LOCKS", 15.5, P["terracotta"], 700, ls=1.4))
    defs += f'<clipPath id="detFoot"><rect x="{dx+10}" y="{dy+46}" width="225" height="252" rx="8"/></clipPath>'
    det = []
    det.append(G(big_foot(dx + 120, dy + 150, 92, 152, rot=-4, stripes=2, chalk_op=0.95, leg_ext=0.55), extra='clip-path="url(#detFoot)"'))
    det.append(shoe_pair(dx + 338, dy + 276, 2.15, new=True, cracked=False, chalk=True, single=True))
    body.append(G("".join(det), extra='filter="url(#wobble)"'))
    body.append(T(dx + 122, dy + 330, "BARE · 2 stripes each foot", 12.2, P["ink_soft"], 600, anchor="middle"))
    body.append(T(dx + 338, dy + 330, "ENDING · chalk on sides", 12.2, P["ink_soft"], 600, anchor="middle"))
    body.append(T(dx + 20, dy + 360, "Hands: small, capable, chapped · no logos or brands", 12, P["ink_soft"], 400))
    # expressions row
    body.append(T(90, 694, "EXPRESSION RANGE", 15.5, P["terracotta"], 700, ls=1.4))
    moods = [("neutral", "NEUTRAL"), ("quick_smile", "QUICK SMILE"), ("focus", "CONCENTRATING"),
             ("look_down", "COUNTING COINS"), ("tired", "TIRED DUSK"), ("determined", "DETERMINED"),
             ("surprised", "STARTLED · NEW SHOES"), ("laugh", "LAUGHING AT HIMSELF")]
    for i, (m, lab) in enumerate(moods):
        cx = 150 + i * 228
        body.append(head_badge(cx, 774, 42, "nono", m))
        body.append(T(cx, 852, lab, 12.3, P["ink"], 600, anchor="middle", ls=0.6))
    # palette chips strip
    colors = [("skin", P["skin"]), ("skin light", P["skin_l"]), ("hair", P["hair"]), ("shirt cobalt", P["cobalt"]),
              ("shirt yellow", P["yellow"]), ("shorts", "#6E6353"), ("chalk", P["chalk"])]
    for i, (name, col) in enumerate(colors):
        x = 150 + i * 232
        body.append(R(x - 24, 892, 54, 36, col, P["ink"], 1.8, rx=7))
        body.append(T(x + 38, 906, name, 12, P["ink"], 600))
        body.append(T(x + 38, 922, col.upper(), 11, P["ink_soft"], 400))
    body.append(T(960, 996, "Never: mascot/chibi proportions · oversized cute head · sad-orphan cliché · brand marks · shoes before sequence G · magical glowing chalk", 13.5, P["terracotta"], 600, anchor="middle"))
    return wrap_sheet("".join(body), defs, 4)


# ===========================================================================
# 03 FRIENDS & ADULTS
# ===========================================================================
def sheet_friends_adults():
    defs, bg = paper_base(
        "FRIENDS & ADULTS — CAST RANGE",
        "NONO · VISUAL ELEMENTS · 03",
        "Distinct silhouettes + color accents · gestures and adult warmth (no villains, no saviours)",
        seed=6,
    )
    body = [bg]
    body.append(R(64, 540, SW - 128, 40, "#CDBD9F", op=0.42))
    body.append(L(80, 540, SW - 80, 540, P["ink"], 2.0, 0.45))
    y0 = 540
    cast = [
        (
            "friendA",
            180,
            2.55,
            "wave",
            1,
            "smile",
            "FRIEND A",
            "keeper · tall lean line",
            "#3F8A5B",
        ),
        (
            "friendB",
            420,
            2.95,
            "laugh",
            1,
            "laugh",
            "FRIEND B",
            "joker · red tee, ball",
            "#C85A3A",
        ),
        (
            "friendC",
            660,
            2.75,
            "stand",
            1,
            "neutral",
            "FRIEND C",
            "defender · striped shirt",
            "#87A9BC",
        ),
        (
            "friendD",
            900,
            3.25,
            "wave",
            1,
            "smile",
            "FRIEND D",
            "younger · yellow cap",
            "#E3B23C",
        ),
        (
            "guardian",
            1180,
            2.28,
            "palms",
            -1,
            "smile",
            "GUARDIAN",
            "home · warm busy hands",
            "#B85C38",
        ),
        (
            "seller",
            1445,
            2.22,
            "shrug",
            -1,
            "smile",
            "SELLER",
            "stall · fair, steady",
            "#7B776D",
        ),
        (
            "collector",
            1720,
            2.15,
            "hold_out",
            -1,
            "neutral",
            "COLLECTOR",
            "work shirt · pays fairly",
            "#5D7285",
        ),
    ]
    illus = []
    for kind, x, s, pose, fdir, mood, name, sub, col in cast:
        illus.append(draw_person(x, y0, s, kind, pose, fdir, mood, shadow_op=0.2))
    body.append(G("".join(illus), extra='filter="url(#wobble)"'))
    for kind, x, s, pose, fdir, mood, name, sub, col in cast:
        body.append(T(x, 575, name, 15.5, P["ink"], 700, anchor="middle", ls=1.1))
        body.append(T(x, 595, sub, 12, P["ink_soft"], 400, anchor="middle"))
        body.append(chip(x - 44, 612, col, 7))
    # gestures / expression row
    body.append(T(88, 672, "EXPRESSIONS & GESTURES", 16, P["terracotta"], 700, ls=1.4))
    badges = [
        ("friendA", "smile", "CALLING / READY"),
        ("friendB", "laugh", "LAUGHING"),
        ("friendC", "neutral", "WAITING / CALM"),
        ("friendD", "surprised", "SURPRISED"),
        ("seller", "smile", "KIND NOD"),
        ("seller", "tired", "FIRM, GENTLE NO"),
        ("guardian", "quick_smile", "PRACTICAL WARMTH"),
        ("neighbor", "smile", "NEIGHBORLY"),
    ]
    for i, (kind, mood, lab) in enumerate(badges):
        cx = 160 + i * 228
        body.append(head_badge(cx, 758, 39, kind, mood))
        body.append(T(cx, 836, lab, 12.5, P["ink"], 600, anchor="middle", ls=0.6))
    # bottom strip: gesture notes + mini figures
    body.append(
        R(86, 884, SW - 172, 126, "#FBF3E1", P["ink_soft"], 2.0, rx=12, op=0.85)
    )
    body.append(T(110, 916, "GESTURE DOCTRINE", 14, P["terracotta"], 700, ls=1.2))
    body.append(
        T(
            110,
            946,
            "• Seller holds shoes / palm-out cannot-go-lower — kind eyes, no sneer; shoulders drop slowly, never shrugged off.",
            15,
            P["ink"],
            400,
        )
    )
    body.append(
        T(
            110,
            974,
            "• Guardian shows paper + gesture to collector — practical hands, never speechifies or takes over.",
            15,
            P["ink"],
            400,
        )
    )
    body.append(
        T(
            110,
            1000,
            "• Neighbor appears at window with saved bottles — quick everyday exchange; Collector pays in coins, practical nod.",
            15,
            P["ink"],
            400,
        )
    )
    return wrap_sheet("".join(body), defs, 6)


# ===========================================================================
# 04 PROPS SHEET
# ===========================================================================
def sheet_props():
    defs, bg = paper_base(
        "PROPS & STATE LOCKS",
        "NONO · VISUAL ELEMENTS · 04",
        "Continuity objects · every prop earns its close-up; no readable brands or text",
        seed=7,
    )
    body = [bg]
    cols, cw, ch, gx, gy = 5, 344, 372, 12, 10
    x0, y0 = 76, 224
    items = []

    # 0 chalk
    ill = []
    ill.append(G(chalk_piece(0, 0, 2.2, rot=-12, dust=False), "translate(160,132)"))
    for i, yy in enumerate([80, 108]):
        ill.append(
            PA(
                f"M 54 {yy} Q 150 {yy - 18} 248 {yy + 4} Q 262 {yy + 14} 246 {yy + 20} Q 150 {yy + 2} 56 {yy + 24} Z",
                P["chalk"],
                P["ink_soft"],
                1.6,
                0.96,
            )
        )
    rnd = random.Random(1)
    for _ in range(14):
        ill.append(
            C(
                160 + rnd.uniform(-90, 90),
                150 + rnd.uniform(-28, 38),
                rnd.uniform(2, 5),
                P["chalk"],
                op=0.7,
            )
        )
    items.append(
        ("CHALK · MOTIF 01", "2 rough stripes · feet first, shoe sides at ending", ill)
    )

    # 1 bare foot
    ill = [big_foot(150, 78, 108, 190, rot=-4, stripes=2, chalk_op=0.94, leg_ext=0.55)]
    ill.append(
        PA("M 236 68 l 24 -8 M 244 86 l 24 -6", "none", P["terracotta"], 3, 0.55)
    )
    items.append(
        (
            "BARE FOOT · PRE-ENDING",
            "warm skin, 2 chalk stripes each foot; dust and cracks",
            ill,
        )
    )

    # 2 stall shoes
    ill = [
        E(170, 262, 118, 22, "#3A2416", op=0.25, extra='filter="url(#blur4)"'),
        shoe_pair(160, 220, 2.15, new=False, cracked=True),
    ]
    items.append(
        (
            "SHOES 01 · STALL",
            "worn brown leather · cracked soles · Seller holds until Sat.",
            ill,
        )
    )

    # 3 ending shoes
    ill = [
        E(170, 262, 118, 22, "#3A2416", op=0.25, extra='filter="url(#blur4)"'),
        shoe_pair(160, 220, 2.15, new=True, cracked=False, chalk=True),
    ]
    items.append(
        ("SHOES 02 · ENDING", "different, cleaner pair · 2 chalk stripes on sides", ill)
    )

    # 4 sack
    ill = [sack(112, 266, 2.05, cans=True), sack(238, 262, 1.55, cans=True)]
    items.append(
        ("BURLAP SACK", "shoulder strap · cans rattle · set down, never lost", ill)
    )

    # 5 crate bottles
    ill = [
        E(172, 270, 110, 19, P["shadow_d"], op=0.2),
        crate(160, 264, 2.55, bottles=4, handle=True),
    ]
    items.append(
        ("BORROWED CRATE", "slotted plastic · upright green glass · returned", ill)
    )

    # 6 cans + coins
    ill = []
    for i, (cx, cy, rot) in enumerate(
        [(90, 250, 74), (135, 228, 28), (188, 254, -16), (232, 230, 84)]
    ):
        ill.append(can(cx, cy, 2.2, rot=rot, shadow=False))
    for cx, cy, st in [(90, 152, 4), (132, 160, 2), (172, 146, 1), (212, 158, 3)]:
        ill.append(coin(cx, cy, 17, stack=st))
    items.append(
        ("CANS + COINS", "aluminium dents + glints · coins counted one by one", ill)
    )

    # 7 ball
    ill = [
        ball(170, 196, 76),
        ball_trail([(30, 190), (64, 180), (88, 174)], col=P["chalk"], sw=4, op=0.5),
    ]
    items.append(
        ("WORN FOOTBALL", "same ball all film · passes, bobbles, rolls to rest", ill)
    )

    # 8 pouch + tag + note
    ill = [pouch(118, 238, 2.2, open_=True), coin(140, 176, 11, stack=2)]
    ill.append(
        G(
            R(-40, -30, 80, 60, "#EAD8B7", P["ink"], 2.2, rx=2)
            + PA("M -26 -12 l 52 0 M -26 2 l 36 0", "none", P["ink_soft"], 2, 0.5),
            "translate(232,196) rotate(8)",
        )
    )
    items.append(
        (
            "POUCH + PAPER",
            "soft coin pouch · paper note/tag with marks only, no readable text",
            ill,
        )
    )

    # 9 court chalk
    ill = [R(30, 54, 278, 196, "#9B978C", P["ink"], 2.0, rx=6)]
    ill.append(
        PA("M 58 222 L 102 92 L 236 92 L 264 222", "none", P["chalk"], 5.5, 0.62)
    )
    ill.append(E(170, 164, 42, 16, "none", P["chalk"], 4, 0.55))
    ill.append(
        PA(
            "M 150 78 l 36 12 M 74 130 l 22 8 M 210 206 l 34 -6",
            "none",
            P["ink_soft"],
            2.2,
            0.45,
        )
    )
    ill.append(PA("M 104 98 L 136 112", "none", P["chalk_dim"], 3.5, 0.3))
    items.append(
        ("COURT LINES", "faded chalk/paint · worn and cracked, never crisp vector", ill)
    )

    for idx, (label, note, ill) in enumerate(items):
        r, c = divmod(idx, cols)
        cx = x0 + c * (cw + gx)
        cy = y0 + r * (ch + gy)
        body.append(
            card(
                cx,
                cy,
                cw,
                ch,
                label,
                note,
                "".join(ill),
                accent=[
                    P["terracotta"],
                    P["cobalt"],
                    P["leather"],
                    P["green"],
                    P["ochre"],
                ][idx % 5],
            )
        )
    body.append(
        T(
            960,
            1034,
            "STATE RULE · Barefoot + chalk on feet until s43. New tan shoes only from s43+. Stall shoes remain at the stall (never purchased).",
            14,
            P["terracotta"],
            600,
            anchor="middle",
        )
    )
    return wrap_sheet("".join(body), defs, 7)


# ===========================================================================
# 06 PALETTE + LIGHTING
# ===========================================================================
def sheet_palette():
    defs, bg = paper_base(
        "PALETTE, LIGHT KEYS & TEXTURE",
        "NONO · VISUAL ELEMENTS · 06",
        "Warm earth dominant (~70%) · chalk white punctuation · cobalt/yellow only on Nono · cool dusk for absence",
        seed=9,
    )
    body = [bg]
    swatches = [
        ("TERRACOTTA", "#B85C38"),
        ("OCHRE", "#D89A4A"),
        ("CONCRETE", "#9B978C"),
        ("DUST CREAM", "#E8DCC0"),
        ("CHALK WHITE", "#F5F0E4"),
        ("WORN COBALT", "#2F5D8A"),
        ("SUN YELLOW", "#E3B23C"),
        ("BOTTLE GREEN", "#3F6B4F"),
        ("TARNISHED SILVER", "#B9BDBA"),
        ("WORN LEATHER", "#6B4630"),
        ("BLUE-VIOLET SHADOW", "#3E4C6B"),
        ("TUNGSTEN AMBER", "#C87A3A"),
        ("SKIN · WARM BROWN", "#9C5B3C"),
        ("SKIN · LIGHT OLIVE", "#C89A72"),
        ("WARM INK", "#2A211A"),
    ]
    for i, (name, hexv) in enumerate(swatches):
        r, c = divmod(i, 8)
        x = 92 + c * 222
        y = 258 + r * 152
        if r == 1 and c >= 7:
            continue
        body.append(R(x, y, 196, 88, hexv, P["ink"], 2.0, rx=10))
        body.append(T(x + 4, y + 110, name, 12.5, P["ink"], 700, ls=0.8))
        body.append(T(x + 4, y + 127, hexv, 12, P["ink_soft"], 400))
    # texture / line swatches at right of row 2
    tx, ty = 1400, 410
    body.append(R(tx, ty, 428, 236, "#EADCC0", P["ink_soft"], 2.0, rx=12))
    body.append(
        T(
            tx + 20,
            ty + 32,
            "LINE, GRAIN & LIGHT RULES",
            14,
            P["terracotta"],
            700,
            ls=1.2,
        )
    )
    body.append(
        PA(
            f"M {tx + 28} {ty + 66} Q {tx + 110} {ty + 48} {tx + 200} {ty + 68} T {tx + 390} {ty + 58}",
            "none",
            P["ink"],
            4.2,
            0.95,
        )
    )
    body.append(
        PA(
            f"M {tx + 28} {ty + 86} Q {tx + 130} {ty + 74} {tx + 240} {ty + 88} T {tx + 392} {ty + 82}",
            "none",
            P["ink"],
            2.4,
            0.72,
        )
    )
    body.append(
        PA(
            f"M {tx + 28} {ty + 102} Q {tx + 90} {ty + 94} {tx + 160} {ty + 104}",
            "none",
            P["ink_soft"],
            1.4,
            0.55,
        )
    )
    body.append(
        T(
            tx + 20,
            ty + 132,
            "imperfect warm ink contours · 3 weights · broken interior lines",
            12.5,
            P["ink_soft"],
            400,
        )
    )
    body.append(
        T(
            tx + 20,
            ty + 156,
            "paper tooth + dry gouache + risograph grain (5–12%)",
            12.5,
            P["ink_soft"],
            400,
        )
    )
    body.append(
        T(
            tx + 20,
            ty + 180,
            "flat matte fills + 2 soft tones · no glossy plastic/PBR",
            12.5,
            P["ink_soft"],
            400,
        )
    )
    body.append(
        T(
            tx + 20,
            ty + 204,
            "lighting by weather/time — never a teal-orange grade",
            12.5,
            P["ink_soft"],
            400,
        )
    )
    # light keys
    body.append(
        T(
            92,
            596,
            "LIGHT KEYS · ONE EMOTIONAL TEMPERATURE PER BEAT",
            16,
            P["terracotta"],
            700,
            ls=1.4,
        )
    )
    keys = [
        (
            "GOLDEN HOUR · PLAY & RITUAL",
            ["#F4DCA8", "#F2C888", "#EEAB6C", "#D98A5A"],
            "#C87A3A",
            "low sun from frame-right/back · long soft shadows · warm dust",
        ),
        (
            "MORNING NEUTRAL · STALL / SATURDAY",
            ["#DCE4DE", "#EBE1CD", "#F1D8B5", "#DDBB92"],
            "#D89A4A",
            "cooler flat neutral daylight · practical, unsentimental",
        ),
        (
            "DUSK BLUE-VIOLET · EMPTY COURT",
            ["#46506F", "#776B87", "#B27D7C", "#C88F70"],
            "#3E4C6B",
            "cool shadows overtake warm · warm windows become far dots",
        ),
        (
            "TUNGSTEN NIGHT · COINS / HOME",
            ["#1E1F2B", "#2A2A3A", "#4A3A42", "#8E5F3D"],
            "#C87A3A",
            "single bulb pool · amber table · blue-violet room edges",
        ),
        (
            "CLEANUP DUSK · RETURN OF JOY",
            ["#74627F", "#BB7C76", "#EE9F6F", "#F4C07F"],
            "#F2C477",
            "warm peach-amber horizontal light · ordinary, not heroic",
        ),
    ]
    for i, (label, cols, accent, note) in enumerate(keys):
        x = 82 + i * 352
        y = 626
        w = 328
        h = 238
        gid = f"lk{i}"
        defs += f'''<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="{cols[0]}"/><stop offset="38%" stop-color="{cols[1]}"/><stop offset="72%" stop-color="{cols[2]}"/><stop offset="100%" stop-color="{cols[3]}"/></linearGradient>'''
        body.append(R(x, y, w, h, "#FBF3E2", P["ink_soft"], 2.0, rx=12))
        body.append(
            R(x + 10, y + 10, w - 20, 106, f"url(#{gid})", P["ink_soft"], 1.6, rx=8)
        )
        # simple light source glyph
        body.append(C(x + (w - 84 if i < 3 else 92), y + 62, 20, accent, op=0.85))
        body.append(C(x + (w - 84 if i < 3 else 92), y + 62, 38, accent, op=0.25))
        body.append(T(x + 16, y + 146, label, 12.5, P["ink"], 700, ls=0.5))
        # wrap note into two lines manually
        words = note.split()
        lines = []
        cur = ""
        for wd in words:
            if len(cur + " " + wd) > 36:
                lines.append(cur)
                cur = wd
            else:
                cur = (cur + " " + wd).strip()
        if cur:
            lines.append(cur)
        for k, ln in enumerate(lines[:2]):
            body.append(T(x + 16, y + 170 + k * 18, ln, 11.5, P["ink_soft"], 400))
        for k, cc in enumerate(cols):
            body.append(
                R(x + 16 + k * 28, y + 210, 24, 12, cc, P["ink_soft"], 0.8, rx=2)
            )
    body.append(
        T(
            960,
            1038,
            "MOTIF COLOR RULE · Chalk white = play/ritual · cobalt + yellow = Nono only · bottle green = route/returnables · blue-violet = time/cost",
            14,
            P["terracotta"],
            600,
            anchor="middle",
        )
    )
    return wrap_sheet("".join(body), defs, 9)


# ===========================================================================
# 07 MOTIF FLOW
# ===========================================================================
def sheet_motifs():
    defs, bg = paper_base(
        "MOTIF FLOW & VISUAL RHYMES",
        "NONO · VISUAL ELEMENTS · 07",
        "How the film speaks without dialogue · chalk transfer · ball ↔ cans · court as stage · route as map",
        seed=10,
    )
    body = [bg]
    panels = [
        (90, 244, 850, 350),
        (980, 244, 850, 350),
        (90, 630, 850, 350),
        (980, 630, 850, 350),
    ]
    for x, y, w, h in panels:
        body.append(R(x, y, w, h, "#FBF4E3", P["ink_soft"], 2.4, rx=14))

    # panel 1 chalk transfer
    g = []
    g.append(T(116, 284, "01 · CHALK TRANSFER", 16, P["terracotta"], 700, ls=1.2))
    g.append(big_foot(276, 376, 85, 148, rot=-4, stripes=2, chalk_op=0.95, leg_ext=0.38))
    g.append(shoe_pair(606, 462, 2.2, new=True, cracked=False, chalk=True, single=True))
    g.append(PA("M 382 424 Q 500 360 596 410", "none", P["ink"], 4, 0.75))
    g.append(P_([(596, 410), (574, 406), (582, 426)], P["ink"], op=0.8))
    g.append(
        T(276, 572, "2 stripes on each foot", 13, P["ink_soft"], 500, anchor="middle")
    )
    g.append(
        T(
            706,
            572,
            "same 2 stripes on shoe sides",
            13,
            P["ink_soft"],
            500,
            anchor="middle",
        )
    )
    g.append(
        T(
            490,
            348,
            "ritual carries forward",
            12.5,
            P["terracotta"],
            600,
            anchor="middle",
        )
    )
    body.append(G("".join(g), extra='filter="url(#wobble)"'))

    # panel 2 ball ↔ cans
    g = []
    g.append(T(1006, 284, "02 · PASSING RHYTHM", 16, P["terracotta"], 700, ls=1.2))
    g.append(draw_person(1260, 466, 1.45, "nono", "pass", 1, "smile", shadow_op=0.16))
    g.append(draw_person(1530, 466, 1.45, "friendB", "take_ball", -1, "smile", shadow_op=0.16))
    g.append(ball_trail([(1340, 388), (1400, 336), (1460, 388)], col=P["terracotta"], sw=3.2, op=0.55))
    g.append(ball(1400, 352, 14))
    g.append(T(1400, 494, "ball passes between feet", 12.5, P["ink_soft"], 500, anchor="middle"))
    g.append(PA("M 1050 520 L 1760 520", "none", P["ink_soft"], 1.5, 0.28, extra='stroke-dasharray="6 8"'))
    for i, cx in enumerate([1110, 1290, 1470, 1650]):
        g.append(can(cx, 556, 1.2, rot=[64, 18, -20, 78][i], shadow=False))
    for x1, x2 in [(1140, 1260), (1320, 1440), (1500, 1620)]:
        g.append(PA(f"M {x1} 530 Q {(x1+x2)/2} 508 {x2} 530", "none", P["ochre"], 3.0, 0.7, extra='stroke-dasharray="5 6"'))
    g.append(T(1375, 582, "cans pass hand-to-hand: cleaning up becomes a game", 12.5, P["terracotta"], 600, anchor="middle"))
    body.append(G("".join(g), extra='filter="url(#wobble)"'))

    # panel 3 court as stage
    g = []
    g.append(T(116, 670, "03 · COURT AS STAGE", 16, P["terracotta"], 700, ls=1.2))
    # dusk box
    defs += '<linearGradient id="motDusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#46506F"/><stop offset="60%" stop-color="#776B87"/><stop offset="100%" stop-color="#B27D7C"/></linearGradient>'
    defs += '<linearGradient id="motWarm" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#74627F"/><stop offset="55%" stop-color="#EE9F6F"/><stop offset="100%" stop-color="#F4C07F"/></linearGradient>'
    g.append(R(130, 710, 320, 200, "url(#motDusk)", P["ink"], 2.0, rx=8))
    g.append(R(510, 710, 320, 200, "url(#motWarm)", P["ink"], 2.0, rx=8))
    for bx in (130, 510):
        g.append(
            P_(
                [(bx, 892), (bx + 28, 826), (bx + 298, 826), (bx + 320, 892)],
                P["chalk"] if bx == 130 else "#F4C386",
                op=0.22,
            )
        )
        g.append(
            PA(
                f"M {bx + 30} 892 L {bx + 66} 848 L {bx + 256} 848 L {bx + 290} 892",
                "none",
                P["chalk"],
                3.4,
                0.6,
            )
        )
        g.append(
            PA(
                f"M {bx + 118} 848 L {bx + 118} 812 L {bx + 204} 812 L {bx + 204} 848",
                "none",
                P["chalk_dim"],
                3.4,
                0.7,
            )
        )
    # dusk tiny lonely figure
    g.append(draw_person(238, 874, 0.95, "nono", "look_down", 1, "tired", shadow=False))
    g.append(ball(520 + 160, 872, 11))
    # warm cleanup tiny figures
    for i, k in enumerate(["nono", "friendB", "friendC", "friendA"]):
        g.append(
            draw_person(
                560 + i * 62,
                870,
                0.9,
                k,
                ["pass", "take_ball", "pass", "pass"][i],
                1 if i % 2 == 0 else -1,
                "laugh",
                shadow=False,
            )
        )
    g.append(
        T(
            290,
            942,
            "EMPTY · COOL · SCORES MEAN NOTHING",
            11.5,
            P["ink_soft"],
            700,
            anchor="middle",
            ls=0.4,
        )
    )
    g.append(
        T(
            670,
            942,
            "SHARED · WARM · PLAY BECOMES COMMUNITY",
            11.5,
            P["ink_soft"],
            700,
            anchor="middle",
            ls=0.4,
        )
    )
    g.append(T(475, 900, "↔", 28, P["terracotta"], 700, anchor="middle"))
    body.append(G("".join(g), extra='filter="url(#wobble)"'))

    # panel 4 route map mini
    g = []
    g.append(
        T(1006, 670, "04 · ROUTE = NEIGHBORHOOD MAP", 16, P["terracotta"], 700, ls=1.2)
    )
    g.append(R(1010, 706, 790, 244, "#E6D4B4", P["ink"], 2.0, rx=8))
    stops = [("1", "HOME", 1080, 852, P["cobalt"]), ("2", "SNACK", 1220, 752, P["ochre"]),
             ("3", "BOTTLES", 1360, 852, P["green"]), ("4", "ALLEY", 1500, 760, P["terracotta"]),
             ("5", "COURT", 1640, 858, P["cobalt"]), ("6", "STALL", 1748, 752, P["ochre"])]
    # dotted route
    d = "M 1080 852 Q 1130 792 1220 752 Q 1310 778 1360 852 Q 1440 830 1500 760 Q 1580 782 1640 858 Q 1710 828 1748 752"
    g.append(PA(d, "none", P["cobalt"], 4.2, 0.65, extra='stroke-dasharray="8 9"'))
    for n, lab, cx, cy, col in stops:
        g.append(C(cx, cy, 22, col, P["ink"], 2.2))
        g.append(T(cx, cy + 6, n, 16, P["white"], 700, anchor="middle"))
        g.append(
            T(
                cx,
                cy + (42 if cy > 830 else -30),
                lab,
                11.5,
                P["ink"],
                700,
                anchor="middle",
                ls=0.6,
            )
        )
    for tx, ty in [(1160, 730), (1440, 740), (1580, 912), (1790, 880), (1330, 900)]:
        g.append(C(tx, ty, 17, P["green_l"], P["ink_soft"], 1.2, 0.7))
    g.append(
        T(
            1405,
            934,
            "daily collecting loop → court; Saturday choice at stall",
            12.5,
            P["terracotta"],
            600,
            anchor="middle",
        )
    )
    body.append(G("".join(g), extra='filter="url(#wobble)"'))

    body.append(
        T(
            960,
            1034,
            "NO MAGICAL REALISM · no glowing shoes/chalk, no talking objects, no dream sequence, no slow-mo hero shot · ordinary world, precise gestures",
            14,
            P["terracotta"],
            600,
            anchor="middle",
        )
    )
    return wrap_sheet("".join(body), defs, 10)


# ===========================================================================
# 08 ROUTE MAP
# ===========================================================================
def sheet_route_map():
    defs, bg = paper_base(
        "NEIGHBORHOOD ROUTE MAP — WORK → PLAY",
        "NONO · VISUAL ELEMENTS · 08",
        "One São Paulo bairro · collecting route becomes a family map · schematic, no real addresses",
        seed=12,
    )
    body = [bg]
    # map area
    mx, my, mw, mh = 86, 248, 1300, 742
    body.append(R(mx, my, mw, mh, "#E7D6B6", P["ink"], 2.4, rx=14))
    # clipping for map
    defs += f'<clipPath id="mapclip"><rect x="{mx + 4}" y="{my + 4}" width="{mw - 8}" height="{mh - 8}" rx="11"/></clipPath>'
    map_el = []
    # blocks / ground texture
    rnd = random.Random(24)
    for _ in range(38):
        bx = rnd.randint(mx + 10, mx + mw - 120)
        by = rnd.randint(my + 10, my + mh - 80)
        map_el.append(
            E(
                bx,
                by,
                rnd.randint(20, 70),
                rnd.randint(12, 40),
                rnd.choice(["#D8C29E", "#DECBA9", "#CEB894"]),
                op=0.6,
            )
        )
    # streets: grid + curved main road
    road = "#C7B08D"
    # horizontal streets
    for yy in [370, 560, 770, 926]:
        map_el.append(
            PA(
                f"M {mx} {yy} Q {mx + mw * 0.5} {yy - 18} {mx + mw} {yy + 6}",
                "none",
                road,
                46,
                0.95,
            )
        )
        map_el.append(
            PA(
                f"M {mx} {yy} Q {mx + mw * 0.5} {yy - 18} {mx + mw} {yy + 6}",
                "none",
                "#F1E5CC",
                2.4,
                0.65,
                extra='stroke-dasharray="16 18"',
            )
        )
    for xx in [320, 640, 960, 1220]:
        map_el.append(
            PA(
                f"M {xx} {my} Q {xx + 20} {my + mh * 0.5} {xx - 6} {my + mh}",
                "none",
                road,
                42,
                0.95,
            )
        )
    # neighborhood blocks (roof clusters)
    blocks = [
        (120, 280, 170, 74, "#B85C38", "CASA"),
        (520, 270, 200, 70, "#C98350", "ROOFTOPS"),
        (760, 290, 170, 80, "#B36A4C", ""),
        (1010, 270, 160, 84, "#C79562", ""),
        (130, 430, 170, 100, "#C58B5A", "ALLEY WALLS"),
        (380, 420, 200, 88, "#B85C38", ""),
        (690, 410, 180, 100, "#D0A06B", "SNACK STAND"),
        (890, 430, 160, 86, "#B36A4C", ""),
        (1180, 410, 160, 100, "#C88D5C", "STALL"),
        (110, 640, 180, 100, "#C58B5A", "NEIGHBOR"),
        (390, 620, 190, 110, "#B85C38", ""),
        (850, 620, 220, 110, "#B97755", "COURT"),
        (1140, 640, 200, 96, "#C98350", ""),
        (260, 820, 190, 90, "#B36A4C", ""),
        (960, 850, 190, 90, "#C79562", ""),
    ]
    for bx, by, bw, bh, col, lab in blocks:
        map_el.append(
            P_(
                [
                    (bx, by + 16),
                    (bx + 14, by),
                    (bx + bw - 8, by + 4),
                    (bx + bw, by + 22),
                    (bx + bw - 6, by + bh),
                    (bx + 10, by + bh - 4),
                ],
                col,
                P["ink_soft"],
                1.8,
                0.88,
            )
        )
        map_el.append(
            PA(
                f"M {bx + 14} {by + 18} L {bx + bw - 8} {by + 20}",
                "none",
                "#F3DFBC",
                3.0,
                0.35,
            )
        )
        # tiny windows
        for k in range(max(1, int(bw // 48))):
            wx = bx + 22 + k * 44
            map_el.append(
                R(
                    wx,
                    by + 34,
                    12,
                    14,
                    P["amber_l"]
                    if lab in ("SNACK STAND", "CASA", "NEIGHBOR")
                    else P["cream"],
                    P["ink_soft"],
                    0.8,
                    op=0.8,
                )
            )
    # court featured at right-center (replace its box with a court)
    cx0, cy0, cw_, ch_ = 836, 610, 240, 138
    map_el.append(
        R(cx0 - 6, cy0 - 6, cw_ + 12, ch_ + 12, "#4F7A5F", P["ink"], 2.2, rx=8)
    )
    map_el.append(R(cx0, cy0, cw_, ch_, "#9B978C", P["ink"], 2.0, rx=4))
    map_el.append(
        PA(
            f"M {cx0 + 18} {cy0 + ch_ - 12} L {cx0 + 52} {cy0 + 20} L {cx0 + cw_ - 52} {cy0 + 20} L {cx0 + cw_ - 18} {cy0 + ch_ - 12}",
            "none",
            P["chalk"],
            3.2,
            0.75,
        )
    )
    map_el.append(
        E(cx0 + cw_ / 2, cy0 + ch_ * 0.6, 30, 12, "none", P["chalk"], 2.6, 0.7)
    )
    map_el.append(
        PA(
            f"M {cx0 + 76} {cy0 + 20} L {cx0 + 76} {cy0 - 8} L {cx0 + cw_ - 76} {cy0 - 8} L {cx0 + cw_ - 76} {cy0 + 20}",
            "none",
            P["chalk_dim"],
            3.2,
            0.8,
        )
    )
    # trees
    for tx, ty, ts in [
        (490, 340, 1.0),
        (700, 560, 0.8),
        (1120, 560, 0.9),
        (1460, 300, 0.8),
        (60, 900, 0.9),
        (720, 930, 0.7),
    ]:
        map_el.append(C(tx, ty, 28 * ts, P["green"], P["ink_soft"], 1.5, 0.85))
        map_el.append(C(tx - 16 * ts, ty + 8 * ts, 18 * ts, P["green_l"], op=0.7))
        map_el.append(L(tx, ty + 18 * ts, tx, ty + 42 * ts, P["leather"], 4 * ts))
    # stop icons & route
    # 1 home bottom-left/mid
    stops = [
        ("1", "HOME", 250, 850, P["cobalt"], "adult + Nono plan · warm bulb"),
        ("2", "SNACK STAND", 770, 478, P["ochre"], "after lunch · cans/bottles"),
        ("3", "NEIGHBOR", 190, 690, P["green"], "saved bottles at window"),
        ("4", "ALLEY", 490, 560, P["terracotta"], "cans rattle · bare feet"),
        ("5", "COURT", 956, 678, P["cobalt"], "collect → empty → play → cleanup"),
        (
            "6",
            "STALL",
            1240,
            472,
            P["leather"],
            "shoes 01 seen → coins short → shoes 02 later",
        ),
    ]
    # collecting route (cobalt dashed) home -> snack -> neighbor -> alley -> court
    route1 = "M 262 820 Q 360 720 440 700 Q 520 620 552 556 Q 640 500 746 490 Q 770 580 700 620 Q 560 660 330 690 Q 250 720 208 668"
    # simpler clear polyline path ordered 1 -> 2 -> 3 -> 4 -> 5
    route1 = "M 250 838 Q 330 750 480 700 Q 700 620 760 500 Q 660 544 540 570 Q 360 610 210 676 Q 300 640 480 590 Q 660 600 930 660"
    map_el.append(
        PA(route1, "none", P["cobalt"], 5.0, 0.78, extra='stroke-dasharray="12 10"')
    )
    # Saturday route to stall (terracotta dotted) home -> stall
    route2 = "M 270 836 Q 560 740 880 680 Q 1080 600 1220 490"
    map_el.append(
        PA(route2, "none", P["terracotta"], 4.6, 0.8, extra='stroke-dasharray="4 10"')
    )
    for n, lab, cx, cy, col, note in stops:
        map_el.append(C(cx, cy, 24, col, P["ink"], 2.6))
        map_el.append(C(cx, cy, 24, "none", P["white"], 1.6, 0.8))
        map_el.append(T(cx, cy + 7, n, 17, P["white"], 700, anchor="middle"))
        # label pill
        tw = max(56, len(lab) * 8.5 + 20)
        ly = cy + (36 if cy < 840 else -48)
        map_el.append(
            R(cx - tw / 2, ly - 17, tw, 24, "#FBF4E3", P["ink"], 1.6, rx=12, op=0.95)
        )
        map_el.append(T(cx, ly, lab, 11.5, P["ink"], 700, anchor="middle", ls=0.5))
    body.append(G("".join(map_el), extra=f'clip-path="url(#mapclip)"'))
    # frame border on top
    body.append(R(mx, my, mw, mh, "none", P["ink"], 2.8, rx=14))
    # legend / right panel
    px = 1424
    py = 248
    pw = 420
    body.append(R(px, py, pw, 742, "#FBF4E3", P["ink_soft"], 2.4, rx=14))
    body.append(T(px + 24, py + 40, "ROUTE NOTES", 17, P["terracotta"], 700, ls=1.4))
    lines = [
        ("01", "HOME — plan with adult", "warm bulb · sack + borrowed crate layout"),
        ("02", "SNACK STAND — after lunch", "cans, upright bottles · steam exchange"),
        ("03", "NEIGHBOR — saved bottles", "window handoff · careful glass"),
        ("04", "ALLEY — cans rattle", "bare feet · shadows lengthen"),
        ("05", "COURT — work meets play", "empty goal → joins game → cleanup line"),
        ("06", "STALL — Saturday choice", "short of price → leaves shoes → plays"),
        ("02", "STALL — later purchase", "different used pair → cleans → chalk sides"),
    ]
    yy = py + 78
    for n, lab, note in lines:
        body.append(
            C(
                px + 36,
                yy - 5,
                15,
                P["terracotta"] if n == "06" else P["cobalt"],
                P["ink"],
                1.8,
            )
        )
        body.append(T(px + 36, yy, n, 11.5, P["white"], 700, anchor="middle"))
        body.append(T(px + 62, yy - 2, lab, 14, P["ink"], 700))
        body.append(T(px + 62, yy + 17, note, 11.5, P["ink_soft"], 400))
        yy += 54
    # route key
    ky = py + 566
    body.append(L(px + 24, ky - 16, px + pw - 24, ky - 16, P["ink_soft"], 1.4, 0.35))
    body.append(T(px + 24, ky + 12, "ROUTE KEY", 13, P["terracotta"], 700, ls=1.1))
    body.append(
        PA(
            f"M {px + 26} {ky + 38} L {px + 96} {ky + 38}",
            "none",
            P["cobalt"],
            4.6,
            0.8,
            extra='stroke-dasharray="10 8"',
        )
    )
    body.append(
        T(px + 112, ky + 43, "Collecting route (afternoon → dusk)", 12.5, P["ink"], 500)
    )
    body.append(
        PA(
            f"M {px + 26} {ky + 68} L {px + 96} {ky + 68}",
            "none",
            P["terracotta"],
            4.4,
            0.85,
            extra='stroke-dasharray="3 8"',
        )
    )
    body.append(T(px + 112, ky + 73, "Saturday walk to the stall", 12.5, P["ink"], 500))
    body.append(
        T(px + 24, ky + 110, "LIGHT PROGRESSION", 13, P["terracotta"], 700, ls=1.1)
    )
    for k, (c1, c2, lab) in enumerate(
        [
            ("#EFC98A", "#E8A56A", "afternoon"),
            ("#C88F70", "#6B5B79", "dusk"),
            ("#DCE4DE", "#EBD8B6", "Saturday AM"),
            ("#F0AD72", "#F4C386", "cleanup dusk"),
        ]
    ):
        gx = px + 24 + (k % 2) * 190
        gy = ky + 128 + (k // 2) * 30
        gid = f"leg{k}"
        defs += f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/></linearGradient>'
        body.append(R(gx, gy, 44, 16, f"url(#{gid})", P["ink_soft"], 1.0, rx=4))
        body.append(T(gx + 52, gy + 13, lab, 11.5, P["ink_soft"], 500))
    body.append(
        T(
            960,
            1032,
            "Do not reproduce real São Paulo addresses or tourist landmarks · map is emotional geography: work loop, play place, threshold (stall).",
            13.5,
            P["terracotta"],
            600,
            anchor="middle",
        )
    )
    return wrap_sheet("".join(body), defs, 12)


# ===========================================================================
# 09 COLOR SCRIPT
# ===========================================================================
def sheet_color_script():
    defs, bg = paper_base(
        "COLOR SCRIPT — 7 SEQUENCES / 267s",
        "NONO · VISUAL ELEMENTS · 09",
        "Each sequence gets its own light temperature · warm earth stays the base; cool enters when Nono loses play",
        seed=14,
    )
    body = [bg]
    # timeline
    x0, x1 = 520, 1790
    total = 267.0

    def X(t):
        return x0 + (t / total) * (x1 - x0)

    # time axis ticks
    for t, lab in [
        (0, "0:00"),
        (35, "0:35"),
        (65, "1:05"),
        (106, "1:46"),
        (151, "2:31"),
        (212, "3:32"),
        (231, "3:51"),
        (267, "4:27"),
    ]:
        tx = X(t)
        body.append(
            L(
                tx,
                234,
                tx,
                990,
                P["ink_soft"],
                1.2,
                0.16,
                extra='stroke-dasharray="3 7"',
            )
        )
        body.append(T(tx, 224, lab, 12, P["ink_soft"], 500, anchor="middle"))
    seqs = [
        (
            "A",
            0,
            35,
            "THE RITUAL & THE GAME",
            "warm golden joy · low sun · dust",
            ["#F4DCA8", "#F2C888", "#EEAB6C", "#D98A5A", P["cobalt"], P["yellow"]],
            "bare feet · chalk stripes · ball",
        ),
        (
            "B",
            35,
            65,
            "THE SHOES & THE PLAN",
            "shaded stall day → tungsten home",
            ["#DCE4DE", "#C8BFA8", "#B88A58", "#6A5240", P["leather"], P["amber"]],
            "worn shoes macro · paper + coins",
        ),
        (
            "C",
            65,
            106,
            "THE ROUTE & THE COINS",
            "late afternoon → single bulb night",
            ["#C8D4D8", "#E3D5BF", "#D79E72", "#7A5C48", P["green"], P["amber_l"]],
            "crate bottles · coin stacks",
        ),
        (
            "D",
            106,
            151,
            "THE COST",
            "dusk blue-violet overtakes warm · empty court",
            ["#C8D4D8", "#B07C74", "#6F6279", "#46506F", P["shadow"], "#3A3F58"],
            "friends wait · empty goal · ball settles",
        ),
        (
            "E",
            151,
            212,
            "SATURDAY — THE CHOICE",
            "neutral morning → daylight returns with play",
            ["#DCE4DE", "#EBE1CD", "#D9C3A0", "#C79A6B", P["cobalt"], P["yellow"]],
            "coins short · ball at feet · chalk again",
        ),
        (
            "F",
            212,
            231,
            "THE CLEANUP GAME",
            "warm cleanup dusk · peach-amber long shadows",
            ["#E8A280", "#EE9F6F", "#F4C07F", "#BB7C76", "#74627F", P["green"]],
            "line of kids · cans arc",
        ),
        (
            "G",
            231,
            267,
            "LATER — DIFFERENT SHOES",
            "plain warm daylight · no heroic sunset",
            ["#F0E2C8", "#DCE4DE", "#E7B783", "#B88A58", P["leather_l"], P["chalk"]],
            "clean shoes · chalk sides · laugh · pass",
        ),
    ]
    row_y = 270
    row_h = 102
    for i, (letter, t0, t1, title, note, cols, beats) in enumerate(seqs):
        y = row_y + i * 104
        # left label
        body.append(
            C(
                112,
                y + 34,
                26,
                P["terracotta"] if letter in "ACF" else P["cobalt"],
                P["ink"],
                2.2,
            )
        )
        body.append(T(112, y + 41, letter, 20, P["white"], 700, anchor="middle"))
        body.append(T(152, y + 30, title, 16, P["ink"], 700, ls=0.4))
        body.append(
            T(
                152,
                y + 52,
                f"{int(t0 // 60)}:{t0 % 60:02d} – {int(t1 // 60)}:{t1 % 60:02d}  ·  {t1 - t0}s",
                12.5,
                P["ink_soft"],
                600,
            )
        )
        body.append(T(152, y + 72, note[:56], 11.5, P["terracotta"], 500))
        # bar gradient composite across its segment
        bx0, bx1 = X(t0), X(t1)
        w = bx1 - bx0
        n = len(cols)
        for k, c in enumerate(cols):
            seg_w = w / n
            body.append(
                R(bx0 + k * seg_w, y + 10, seg_w + 0.5, 56, c, P["ink_soft"], 1.2)
            )
        # overlay mood tint / label
        body.append(
            G(R(bx0, y + 10, w, 56, "none", P["ink"], 2.0) if False else "", "")
        )
        body.append(T(bx0 + 10, y + 56, beats[:46], 11.5, P["ink"], 600, op=0.85))
        # thin highlight line under bar showing time
        body.append(L(bx0, y + 74, bx1, y + 74, P["ink_soft"], 1.5, 0.35))
        # small note palette chips row
        for k, c in enumerate(cols):
            body.append(R(x1 + 2 + k * 0, y + 0, 0, 0, "none"))
    # side legend right of bars? bars end 1790; keep margin 1840
    # footnotes
    body.append(R(90, 1000, SW - 180, 38, "#FBF3E1", P["ink_soft"], 1.6, rx=10, op=0.6))
    body.append(
        T(
            110,
            1025,
            "SOUND MIRROR · ambience/foley first · guitar enters with play (A) · counting = room tone + coin clinks (C) · empty court = wind + distant play (D) · percussion returns with cleanup (F) · cut on percussion accent (G).",
            12.5,
            P["ink_soft"],
            400,
        )
    )
    return wrap_sheet("".join(body), defs, 14)


SHEETS = {
    "01_cast_lineup": sheet_cast,
    "02_nono_model_sheet": sheet_nono,
    "03_friends_adults": sheet_friends_adults,
    "04_props_sheet": sheet_props,
    "06_palette_lighting": sheet_palette,
    "07_motif_flow": sheet_motifs,
    "08_route_map": sheet_route_map,
    "09_color_script": sheet_color_script,
}


def cmd_sheets(ids=None, browser=None):
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = []
    for name, fn in SHEETS.items():
        if ids and name not in ids:
            continue
        svg = fn()
        (OUT / f"{name}.svg").write_text(svg)
        jobs.append((svg, OUT / f"{name}.jpg", SW, SH))
    own = browser is None
    if own:
        from playwright.sync_api import sync_playwright

        pw = sync_playwright().start()
        browser = pw.chromium.launch(headless=True, args=["--no-sandbox"])
    for svg, out, w, h in jobs:
        page = browser.new_page(
            viewport={"width": w, "height": h}, device_scale_factor=1
        )
        page.set_content(
            f'<!doctype html><html><body style="margin:0">{svg}</body></html>'
        )
        page.screenshot(path=str(out), type="jpeg", quality=91, clip={"x": 0, "y": 0, "width": w, "height": h})
        page.close()
        print("wrote", out)
    if own:
        browser.close()
        pw.stop()


if __name__ == "__main__":
    import sys

    cmd_sheets(sys.argv[1:] or None)
