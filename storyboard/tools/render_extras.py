#!/usr/bin/env python3
"""Render NONO styleframes, clean SET plates + 05 sets sheet, and annotated panels (local, $0)."""

from __future__ import annotations
import json, math, random, time
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
from stylekit import *
from scenes import *
from panels import PANELS, PROJ, SB, PANEL_DIR, SVG_DIR, ELEM_DIR, SF_DIR

SETS_DIR = ELEM_DIR / "sets"
ANN_DIR = SB / "annotated"


def font(size, bold=False, serif=False):
    if serif:
        names = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
            if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
        ]
    else:
        names = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
            if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
        ]
    for f in names:
        if Path(f).exists():
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def shot(browser, svg, out, w=1920, h=1080, quality=92):
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    pg = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
    pg.set_content(
        f"<!doctype html><html><head><style>html,body{{margin:0;background:#F2E6CE}}svg{{display:block;width:{w}px;height:{h}px}}</style></head><body>{svg}</body></html>"
    )
    pg.screenshot(path=str(out), type="jpeg", quality=quality, clip={"x": 0, "y": 0, "width": w, "height": h})
    pg.close()


# ---------------------------------------------------------------------------
# 1. Styleframes (8 approved art-direction keyframes = hero storyboard frames)
# ---------------------------------------------------------------------------
STYLEFRAMES = [
    ("sf01_court_golden", "s01"),
    ("sf02_barefoot_quick_feet", "s03"),
    ("sf03_chalk_stripes_macro", "s04"),
    ("sf04_secondhand_stall_shoes", "s09"),
    ("sf05_route_collect", "s13"),
    ("sf06_coins_bulb", "s19"),
    ("sf07_empty_court_dusk", "s27"),
    ("sf08_cleanup_line", "s40"),
]


def render_styleframes(browser):
    SF_DIR.mkdir(parents=True, exist_ok=True)
    for name, sid in STYLEFRAMES:
        svg = (SVG_DIR / f"{sid}.svg").read_text()
        shot(browser, svg, SF_DIR / f"{name}.jpg", 1920, 1080, quality=93)
        print("styleframe", name)


# ---------------------------------------------------------------------------
# 2. Clean SET plates
# ---------------------------------------------------------------------------
def set_svgs():
    out = {}
    # SET-01 court golden
    defs, body = full_court(
        "golden",
        (960, 185),
        horizon=420,
        seed=101,
        uid="set1",
        goal_x=790,
        goal_w=250,
        tree=True,
        tree_x=1135,
        lit=False,
    )
    body += dust_specks(22, 101, (160, 100, 1000, 460), P["paper_l"], 0.45)
    out["set_01_court_golden"] = finish(defs, body, "warm", 0.28)
    # SET-02 court dusk
    defs, body = full_court(
        "dusk",
        (900, 280),
        horizon=420,
        seed=102,
        uid="set2",
        goal_x=790,
        goal_w=250,
        tree=True,
        tree_x=1135,
        lit=True,
    )
    out["set_02_court_dusk"] = finish(defs, body, "dusk", 0.42)
    # SET-03 stall
    defs, back, front = stall_parts("counter", "day", "set3", 103)
    body = back + front
    body += stall_shoes_row(520, 560, 1.1, 3) + shoe_pair(
        860, 566, 1.45, new=False, cracked=True
    )
    body += E(700, 310, 180, 160, P["amber_hi"], op=0.15, extra='filter="url(#blur22)"')
    out["set_03_stall"] = finish(defs, body, "light", 0.3)
    # SET-04 snack
    defs, body = bg_snack("set4", 104)
    out["set_04_snack_stand"] = finish(defs, body, "warm", 0.28)
    # SET-05 home
    defs, back, front = home_parts("wide", "set5", 105)
    body = back + front
    body += R(760, 666, 80, 52, "#EFE3C9", P["ink"], 2.0, rx=2) + PA(
        "M 776 682 l 48 0 M 776 694 l 32 0", "none", P["ink_soft"], 2, 0.45
    )
    out["set_05_home"] = finish(defs, body, "warm", 0.36)
    # SET-06 alley
    defs, body = bg_alley("late", "set6", 106)
    out["set_06_alley_route"] = finish(defs, body, "warm", 0.34)
    return out


def finish(defs, body, vig="warm", op=0.3, seed=7):
    sv = vignette(vig, op)
    sv_def = sv.rsplit("<rect", 1)[0]
    sv_rect = sv[len(sv_def) :]
    return wrap_svg(wob(body + sv_rect), defs + sv_def, seed=seed)


SET_CAPTIONS = {
    "set_01_court_golden": (
        "SET-01 · COURT — GOLDEN HOUR",
        "Play / ritual / ending · low warm sun, dust, open concrete for footwork",
    ),
    "set_02_court_dusk": (
        "SET-02 · COURT — EMPTY DUSK",
        "The cost / absence · same geography, blue-violet shadows, far warm windows",
    ),
    "set_03_stall": (
        "SET-03 · SECONDHAND STALL",
        "The shoes & Saturday choice · worn blue tarp, wooden board, bulb, clutter",
    ),
    "set_04_snack_stand": (
        "SET-04 · SNACK STAND",
        "Route stop 2 · awning, steam, shelf of green bottles + cans, counter handoff",
    ),
    "set_05_home": (
        "SET-05 · HOME INTERIOR",
        "Plan + evening coins · single tungsten bulb, table, window to dusk street",
    ),
    "set_06_alley_route": (
        "SET-06 · ROUTE / ALLEY",
        "Collecting loop · terracotta/ochre walls, laundry, gates, walking lane",
    ),
}


def render_sets(browser):
    SETS_DIR.mkdir(parents=True, exist_ok=True)
    jobs = []
    for name, svg in set_svgs().items():
        (SETS_DIR / f"{name}.svg").write_text(svg)
        shot(browser, svg, SETS_DIR / f"{name}.jpg", 1280, 720, quality=91)
        print("set", name)
    # compose 05_sets_sheet.png 1920x1080 via PIL
    SW, SH = 1920, 1080
    img = Image.new("RGB", (SW, SH), "#F2E6CE")
    d = ImageDraw.Draw(img)
    # subtle warm blobs
    d.ellipse([1500, -120, 2150, 380], fill="#EFDBB4")
    d.ellipse([-180, 820, 420, 1280], fill="#E7CFA9")
    d.rounded_rectangle(
        [48, 40, SW - 48, SH - 40], radius=8, outline="#2A211A", width=2
    )
    for cx, cy, sx, sy in [
        (64, 56, 1, 1),
        (SW - 64, 56, -1, 1),
        (64, SH - 56, 1, -1),
        (SW - 64, SH - 56, -1, -1),
    ]:
        d.line(
            [(cx, cy + sy * 22), (cx, cy), (cx + sx * 22, cy)], fill="#2A211A", width=3
        )
    d.text((92, 82), "NONO · VISUAL ELEMENTS · 05", font=font(17, True), fill="#B85C38")
    d.text(
        (90, 108),
        "WORLD SETS — 6 RECURRING ENVIRONMENTS",
        font=font(46, True, serif=True),
        fill="#2A211A",
    )
    d.text(
        (92, 178),
        "Shared geography + light progression · clean layout plates for shot staging (no characters)",
        font=font(18),
        fill="#4A3A2E",
    )
    d.line([(92, 214), (SW - 92, 214)], fill="#2A211A", width=2)
    names = list(SET_CAPTIONS.keys())
    cols = 3
    tw, th = 560, 315
    gx, gy = 28, 14
    x0, y0 = 92, 232
    for i, name in enumerate(names):
        r, c = divmod(i, cols)
        x = x0 + c * (tw + gx)
        y = y0 + r * (th + 92 + gy)
        im = (
            Image.open(SETS_DIR / f"{name}.jpg")
            .convert("RGB")
            .resize((tw, th), Image.LANCZOS)
        )
        img.paste(im, (x, y))
        d.rectangle([x, y, x + tw, y + th], outline="#2A211A", width=3)
        title, sub = SET_CAPTIONS[name]
        d.text((x + 2, y + th + 10), title, font=font(16, True), fill="#2A211A")
        d.text((x + 2, y + th + 34), sub[:78], font=font(12), fill="#4A3A2E")
    d.text(
        (960, 1038),
        "Consistent court geometry between SET-01 / SET-02 · tarp stall = threshold (shoes 01, coins short, shoes 02) · route = emotional map, not real addresses",
        font=font(13),
        fill="#B85C38",
        anchor="ms",
    )
    out = ELEM_DIR / "05_sets_sheet.jpg"
    img.save(out, quality=92)
    print("wrote", out)


# ---------------------------------------------------------------------------
# 3. Annotated panels (colour-coded motion notation)
# ---------------------------------------------------------------------------
ANN = {
    "s01": ("push-in", "dust + laundry drift", "", "warm wind, distant play", ""),
    "s02": (
        "handheld drift",
        "Nono dribbles →",
        "ball rolls",
        "ball thuds, bare feet",
        "",
    ),
    "s03": (
        "track feet",
        "Nono → past Friend B",
        "ball flick",
        "scuffs, playful shout",
        "",
    ),
    "s04": (
        "gentle hand move",
        "chalk scrape",
        "2 stripes each foot",
        "chalk on skin, distant play",
        "",
    ),
    "s05": (
        "small gestures",
        "friends point / laugh",
        "striped feet",
        "kids' laughter",
        "",
    ),
    "s06": (
        "pan with play",
        "pass Nono ↔ Friend B",
        "ball arc",
        "kick, feet, guitar enters",
        "",
    ),
    "s07": (
        "slow drift",
        "tarp flaps softly",
        "shoes line on board",
        "tarp, faint radio",
        "",
    ),
    "s08": (
        "small push-in",
        "Nono still → leans in",
        "shoes on board",
        "market hum, fabric rustle",
        "",
    ),
    "s09": (
        "slow rack focus",
        "light shifts on leather",
        "laces → cracked sole",
        "leather creak, radio low",
        "",
    ),
    "s10": (
        "seller nods →",
        "Nono small nod",
        "shoes held until Sat.",
        "low speech tone, tarp",
        "",
    ),
    "s11": (
        "adult hands gesture",
        "Nono leans in",
        "paper + coins + crate",
        "paper rustle, motorbike",
        "",
    ),
    "s12": ("quick nod", "eyes brighten", "", "suppressed breath, street", ""),
    "s13": (
        "walking",
        "sack sways",
        "sack + borrowed crate",
        "footsteps, gate clink",
        "",
    ),
    "s14": (
        "lazy drift",
        "vendor hands over",
        "cans + returnable bottles",
        "fryer sizzle, chatter",
        "",
    ),
    "s15": (
        "careful placement",
        "neighbor → Nono",
        "bottle → crate",
        "glass clink",
        "",
    ),
    "s16": ("slow tilt", "carried step", "green glass glints", "glass chime", ""),
    "s17": (
        "foot-level track",
        "Nono walks →",
        "cans rattle in sack",
        "can rattle, steps, dog",
        "",
    ),
    "s18": (
        "slow pan across court",
        "boy small, collecting",
        "cans + sack",
        "wind, single can clink",
        "",
    ),
    "s19": (
        "small fingers move",
        "coin stacks grow",
        "coins + tin",
        "coin clinks, room tone, no music",
        "",
    ),
    "s20": (
        "friends wave",
        "Nono points down street → leaves",
        "ball bounce",
        "friendly shouts, footsteps",
        "",
    ),
    "s21": ("walk", "Nono glances back", "sack", "steps, distant play", ""),
    "s22": (
        "ball bounce slows",
        "friends shift feet, look to gate",
        "ball bounce",
        "ball bounce, quiet chatter",
        "",
    ),
    "s23": (
        "fast hands",
        "Nono checks crate",
        "bottles + crate",
        "glass clink, quick steps",
        "",
    ),
    "s24": (
        "play continues",
        "camera holds empty spot",
        "ball",
        "feet, laughter — farther",
        "",
    ),
    "s25": (
        "slow steps",
        "sack set down; stillness",
        "sack + crate",
        "wind, distant traffic",
        "",
    ),
    "s26": (
        "slow setup, soft shot",
        "ball rolls into empty goal",
        "ball rolls out",
        "kick, netless roll, no cheers",
        "",
    ),
    "s27": ("long hold", "ball settles; shadows lengthen", "ball", "wind, silence", ""),
    "s28": (
        "coins presented",
        "seller looks down",
        "coins in palm",
        "coin clink, market hum",
        "",
    ),
    "s29": (
        "coins count",
        "seller shakes head",
        "coins vs price tag",
        "small coin tap, quiet stall",
        "",
    ),
    "s30": (
        "hopeful hands",
        "seller palm-out, steady",
        "shoes between",
        "low murmur, tarp flutter",
        "",
    ),
    "s31": (
        "careful fingers",
        "coins into pouch",
        "coins + pouch",
        "coins settling, cloth",
        "",
    ),
    "s32": ("walk away", "shoulders drop", "", "steps, city waking, no music", ""),
    "s33": (
        "pause",
        "head turns toward play",
        "sack",
        "ball thuds, laughter brighten",
        "",
    ),
    "s34": (
        "ball rolls into frame",
        "slows, stops; dust settles",
        "ball at bare feet",
        "rolling, slowing, play hushes",
        "",
    ),
    "s35": (
        "foot lifts",
        "pauses; turns back",
        "ball",
        "foot scuff, breath, distant play",
        "",
    ),
    "s36": (
        "hand raise",
        "quick call",
        "ball stops",
        "optional 'espera' / ball stops",
        "",
    ),
    "s37": (
        "sack drops",
        "kneels; draws fresh stripes",
        "chalk + feet",
        "sack thud, chalk scrape",
        "",
    ),
    "s38": (
        "dynamic pass",
        "Nono runs into rhythm",
        "ball",
        "feet, laughter, music returns",
        "",
    ),
    "s39": (
        "cans picked",
        "first friend joins, then another",
        "cans + sack",
        "cans clink, tired happy chatter",
        "",
    ),
    "s40": (
        "rhythmic hand passes",
        "cans arc hand-to-hand",
        "cans",
        "can clinks, laughter, hand percussion",
        "",
    ),
    "s41": (
        "slow wide drift",
        "warm windows glow",
        "cans + court",
        "wind, laughter, fading clinks",
        "",
    ),
    "s42": (
        "time-skip montage frame",
        "collecting + game glimpse",
        "crate / ball / feet",
        "ambience joins, soft rhythm",
        "",
    ),
    "s43": (
        "shoes placed",
        "cloth wipes dust",
        "shoes 02 + cloth",
        "cloth rub, leather, coins",
        "",
    ),
    "s44": (
        "chalk strokes",
        "careful hand · fresh stripes",
        "chalk on shoe sides",
        "chalk on leather, quiet breath",
        "",
    ),
    "s45": (
        "step / stumble",
        "ball bobbles; surprised eyes",
        "ball + new shoes",
        "leather creak, awkward touch",
        "",
    ),
    "s46": (
        "friends laugh",
        "Nono laughs at himself",
        "ball",
        "kids' laughter, warm music light",
        "",
    ),
    "s47": (
        "mid-stride",
        "receive → touch → pass",
        "ball",
        "clean touch, final percussion accent",
        "✂ CUT mid-play",
    ),
}

ANN_HTML = """<!doctype html><html><head><style>
html,body{{margin:0;width:1280px;height:720px;overflow:hidden;font-family:Arial,sans-serif}}
#stage{{position:relative;width:1280px;height:720px;background:#000}}
#stage img{{position:absolute;inset:0;width:1280px;height:720px;display:block}}
#bar{{position:absolute;left:0;right:0;bottom:0;background:rgba(31,24,18,0.88);color:#F5F0E4;padding:8px 18px 9px;box-sizing:border-box;border-top:2px solid rgba(245,240,228,0.45)}}
.row{{display:flex;gap:16px;align-items:center;white-space:nowrap;font-size:14px;line-height:1.35}}
.tag{{font-weight:700;font-size:12px;letter-spacing:.6px;padding:2px 7px;border-radius:4px;margin-right:5px}}
.title{{position:absolute;top:14px;left:14px;background:rgba(31,24,18,.82);color:#F5F0E4;font-size:12px;font-weight:700;letter-spacing:1.2px;padding:5px 10px;border-radius:5px}}
svg.ov{{position:absolute;inset:0;width:1280px;height:720px}}
</style></head><body><div id="stage">
<img src="{img}">
<div class="title">{title}</div>
<svg class="ov" viewBox="0 0 1280 720">
  <g opacity="0.92">
    <path d="M 42 92 Q 72 76 102 92" fill="none" stroke="#4CB27C" stroke-width="5" stroke-linecap="round"/>
    <path d="M 98 84 L 110 94 L 94 98" fill="none" stroke="#4CB27C" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  {extra_marks}
</svg>
<div id="bar">
  <div class="row">
    <span><span class="tag" style="background:#2F7D52">CAM</span>{cam}</span>
    <span><span class="tag" style="background:#6B4A9A">ACTION</span>{action}</span>
    {prop_html}
    <span><span class="tag" style="background:#2E6DA3">SFX</span>{sfx}</span>
    {cut_html}
  </div>
</div>
</div></body></html>"""


def render_annotations(browser):
    ANN_DIR.mkdir(parents=True, exist_ok=True)
    story = {
        s["id"]: s for s in json.loads((PROJ / "storyboard.json").read_text())["shots"]
    }
    for sid, (cam, action, prop, sfx, cut) in ANN.items():
        s = story[sid]
        prop_html = (
            f'<span><span class="tag" style="background:#B8611E">PROP</span>{prop}</span>'
            if prop
            else ""
        )
        cut_html = (
            f'<span><span class="tag" style="background:#111">{cut}</span></span>'
            if cut
            else ""
        )
        extra = ""
        if cut:
            extra += '<g opacity="0.85"><line x1="1210" y1="46" x2="1250" y2="46" stroke="#111" stroke-width="6"/><line x1="1215" y1="64" x2="1245" y2="64" stroke="#111" stroke-width="6"/><line x1="1230" y1="36" x2="1230" y2="74" stroke="#111" stroke-width="5"/></g>'
        # prop arc hint for ball/pass/chalk/cans shots
        if sid in ("s04", "s06", "s34", "s40", "s44", "s47", "s03", "s26"):
            extra += '<path d="M 800 520 Q 930 420 1060 520" fill="none" stroke="#D9822B" stroke-width="4" stroke-dasharray="10 9" opacity="0.8" stroke-linecap="round"/><circle cx="1060" cy="520" r="7" fill="#D9822B" opacity="0.85"/>'
        if sid in ("s13", "s17", "s21", "s25", "s32"):
            extra += '<path d="M 180 590 Q 380 560 560 590" fill="none" stroke="#8E6BBF" stroke-width="4" stroke-dasharray="10 8" opacity="0.75" stroke-linecap="round"/><path d="M 552 578 L 568 590 L 552 602" fill="none" stroke="#8E6BBF" stroke-width="4" opacity="0.75" stroke-linecap="round" stroke-linejoin="round"/>'
        html = ANN_HTML.format(
            img=f"file://{PANEL_DIR / (sid + '.jpg')}",
            title=f"{sid.upper()} · {int(s['start_s'] // 60)}:{int(s['start_s'] % 60):02d}–{int((s['start_s'] + s['dur']) // 60)}:{int((s['start_s'] + s['dur']) % 60):02d} · {s['dur']:.0f}s · {s['framing']} · {s['type']}",
            cam=cam,
            action=action,
            prop_html=prop_html,
            sfx=sfx,
            cut_html=cut_html,
            extra_marks=extra,
        )
        tmp = Path("/tmp/opencode/nono_ann_tmp.html")
        tmp.write_text(html)
        pg = browser.new_page(
            viewport={"width": 1280, "height": 720}, device_scale_factor=1
        )
        pg.goto(f"file://{tmp}")
        pg.wait_for_timeout(60)
        pg.screenshot(
            path=str(ANN_DIR / f"{sid}_annot.jpg"),
            type="jpeg",
            quality=88,
            clip={"x": 0, "y": 0, "width": 1280, "height": 720},
        )
        pg.close()
    print("annotated", len(ANN), "panels")


def main():
    t0 = time.time()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True, args=["--no-sandbox"])
        render_styleframes(browser)
        render_sets(browser)
        render_annotations(browser)
        browser.close()
    print(f"extras done in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
