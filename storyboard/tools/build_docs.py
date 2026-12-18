#!/usr/bin/env python3
"""Update storyboard.json panel links + generate storyboard.html and README docs."""

from __future__ import annotations
import json
from pathlib import Path
from html import escape as hesc
from stylekit import PROJ, SB, ELEM_DIR, SF_DIR
from render_extras import ANN

SEQ_RANGES = [
    ("A", "The ritual & the game", 0, 35),
    ("B", "The shoes & the plan", 35, 65),
    ("C", "The route & the coins", 65, 106),
    ("D", "The cost", 106, 151),
    ("E", "Saturday — the choice", 151, 212),
    ("F", "The cleanup game", 212, 231),
    ("G", "Later — the different shoes", 231, 267),
]


def add_links():
    p = PROJ / "storyboard.json"
    data = json.loads(p.read_text())
    changed = False
    for i, s in enumerate(data["shots"], 1):
        s["seq"] = next(
            q[0]
            for q in SEQ_RANGES
            if q[2] <= s["start_s"] < q[3] or (s["seq"] if "seq" in s else False)
        )
        links = {
            "panel": f"storyboard/panels/{s['id']}.jpg",
            "annotated": f"storyboard/annotated/{s['id']}_annot.jpg",
            "svg": f"storyboard/svg/{s['id']}.svg",
        }
        for k, v in links.items():
            if s.get(k) != v:
                s[k] = v
                changed = True
    meta = data.setdefault("meta", {})
    vm = {
        "status": "code_built_draft_for_G2_review",
        "generated_at": "2026-12-18",
        "method": "Local code-driven SVG + Playwright Chromium screenshots; no paid image provider, no Gemini/ElevenLabs/FAL; nono_style_bible palette",
        "style_blueprint_applied": False,
        "note": "NONO-native art direction; Saba style blueprint NOT applied yet — review storyboard + visual elements first.",
        "panels_dir": "storyboard/panels/",
        "annotated_dir": "storyboard/annotated/",
        "contact_sheets": [f"storyboard/contact_sheet_{i}.jpg" for i in range(1, 5)],
        "viewer": "storyboard/storyboard.html",
        "visual_elements": {
            "cast_lineup": "art/visual_elements/01_cast_lineup.jpg",
            "nono_model_sheet": "art/visual_elements/02_nono_model_sheet.jpg",
            "friends_adults": "art/visual_elements/03_friends_adults.jpg",
            "props_sheet": "art/visual_elements/04_props_sheet.jpg",
            "sets_sheet": "art/visual_elements/05_sets_sheet.jpg",
            "palette_lighting": "art/visual_elements/06_palette_lighting.jpg",
            "motif_flow": "art/visual_elements/07_motif_flow.jpg",
            "route_map": "art/visual_elements/08_route_map.jpg",
            "color_script": "art/visual_elements/09_color_script.jpg",
        },
        "styleframes": [
            f"art/styleframes/{n}.jpg"
            for n in [
                "sf01_court_golden",
                "sf02_barefoot_quick_feet",
                "sf03_chalk_stripes_macro",
                "sf04_secondhand_stall_shoes",
                "sf05_route_collect",
                "sf06_coins_bulb",
                "sf07_empty_court_dusk",
                "sf08_cleanup_line",
            ]
        ],
        "cost_usd": 0,
    }
    meta["storyboard_visuals"] = vm
    p.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    return data


def build_html(data):
    shots = data["shots"]
    cards = []
    for s in shots:
        cam, act, prop, sfx, cut = ANN.get(s["id"], (s["motion"], "", "", s["sfx"], ""))
        seq = s.get("seq", "")
        cards.append(f'''<article class="card" data-seq="{seq}">
  <div class="frame" data-id="{s["id"]}">
    <img src="panels/{s["id"]}.jpg" data-clean="panels/{s["id"]}.jpg" data-annot="annotated/{s["id"]}_annot.jpg" alt="{s["id"]} storyboard panel" loading="lazy">
    <button class="tog" onclick="toggleCard('{s["id"]}')">annotated ▾</button>
    <span class="badge">{s["id"].upper()} · {seq}</span>
  </div>
  <div class="meta">
    <div class="line1"><b>{int(s["start_s"] // 60)}:{int(s["start_s"] % 60):02d}–{int((s["start_s"] + s["dur"]) // 60)}:{int((s["start_s"] + s["dur"]) % 60):02d}</b> · {s["dur"]:.0f}s · {hesc(s["framing"])} · {hesc(s["type"])}</div>
    <p class="visual">{hesc(s["visual"])}</p>
    <p class="tech"><span style="color:#2F7D52">CAM</span> {hesc(cam)}{(' · <span style="color:#6B4A9A">ACTION</span> ' + hesc(act)) if act else ""}{(' · <span style="color:#B8611E">PROP</span> ' + hesc(prop)) if prop else ""}</p>
    <p class="tech"><span style="color:#2E6DA3">SFX</span> {hesc(s["sfx"])}{(" · " + hesc(s["motion"])) if s["motion"] and s["motion"] != cam else ""}</p>
  </div>
</article>''')
    ve = [
        (
            "01",
            "Cast Lineup & Height Lock",
            "../art/visual_elements/01_cast_lineup.jpg",
        ),
        (
            "02",
            "Nono Model Sheet & Expressions",
            "../art/visual_elements/02_nono_model_sheet.jpg",
        ),
        ("03", "Friends & Adults", "../art/visual_elements/03_friends_adults.jpg"),
        ("04", "Props & State Locks", "../art/visual_elements/04_props_sheet.jpg"),
        (
            "05",
            "World Sets — 6 Environments",
            "../art/visual_elements/05_sets_sheet.jpg",
        ),
        (
            "06",
            "Palette, Light Keys & Texture",
            "../art/visual_elements/06_palette_lighting.jpg",
        ),
        (
            "07",
            "Motif Flow & Visual Rhymes",
            "../art/visual_elements/07_motif_flow.jpg",
        ),
        ("08", "Neighborhood Route Map", "../art/visual_elements/08_route_map.jpg"),
        (
            "09",
            "Color Script — 7 Sequences",
            "../art/visual_elements/09_color_script.jpg",
        ),
    ]
    ve_cards = "".join(
        f'''<figure class="vecard"><a href="{src}" target="_blank"><img src="{src}" alt="{title}" loading="lazy"></a><figcaption><b>{num}</b> {title}</figcaption></figure>'''
        for num, title, src in ve
    )
    sfs = [
        "sf01_court_golden",
        "sf02_barefoot_quick_feet",
        "sf03_chalk_stripes_macro",
        "sf04_secondhand_stall_shoes",
        "sf05_route_collect",
        "sf06_coins_bulb",
        "sf07_empty_court_dusk",
        "sf08_cleanup_line",
    ]
    sf_cards = "".join(
        f'''<figure class="sfcard"><a href="../art/styleframes/{n}.jpg" target="_blank"><img src="../art/styleframes/{n}.jpg" alt="{n}" loading="lazy"></a><figcaption>{n.replace("_", " ")}</figcaption></figure>'''
        for n in sfs
    )
    sheets = "".join(
        f'<a class="btn" href="contact_sheet_{i}.jpg" target="_blank">Contact sheet {i}</a>'
        for i in range(1, 5)
    )
    seq_btns = (
        '<button class="fbtn active" onclick="filterSeq(\'ALL\', this)">All 47</button>'
        + "".join(
            f'<button class="fbtn" onclick="filterSeq(\'{k}\', this)">{k} · {hesc(name)}</button>'
            for k, name, _, _ in SEQ_RANGES
        )
    )
    html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>NONO — Storyboard & Visual Elements</title>
<style>
:root{{--paper:#F3E8D2;--card:#FBF4E3;--ink:#2A211A;--soft:#5E4C3C;--terra:#B85C38;--cobalt:#2F5D8A;--line:#CDB99A;--green:#3F6B4F}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--paper);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;line-height:1.45}}
.wrap{{max-width:1500px;margin:0 auto;padding:0 28px 80px}}
header.hero{{background:linear-gradient(160deg,#F8EEDB 0%,#EFDDBC 55%,#E7C9A0 100%);border-bottom:3px solid var(--ink);position:relative;overflow:hidden}}
header.hero:after{{content:"";position:absolute;right:-120px;top:-160px;width:520px;height:520px;border-radius:50%;background:radial-gradient(circle,#E9B07D 0%,rgba(233,176,125,0) 68%)}}
.hero-in{{max-width:1500px;margin:0 auto;padding:38px 28px 30px;position:relative;z-index:1}}
.kicker{{font-size:13px;letter-spacing:2.4px;font-weight:700;color:var(--terra);text-transform:uppercase}}
h1{{font-family:Georgia,"Times New Roman",serif;font-size:clamp(34px,4.6vw,58px);margin:10px 0 8px;letter-spacing:-.5px}}
.lead{{font-size:18px;max-width:980px;color:var(--soft)}}
.stats{{display:flex;gap:14px;flex-wrap:wrap;margin:22px 0 16px}}
.stat{{background:rgba(251,244,227,.82);border:1.5px solid var(--line);border-radius:12px;padding:10px 16px;min-width:120px}}
.stat b{{display:block;font-size:22px;font-family:Georgia,serif}} .stat span{{font-size:12px;color:var(--soft);text-transform:uppercase;letter-spacing:.8px}}
.note{{background:#FBEFD7;border-left:5px solid var(--terra);padding:12px 16px;border-radius:0 10px 10px 0;max-width:1100px;font-size:14.5px;color:#4B3A2C}}
.toolbar{{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:22px 0 16px}}
.btn,.fbtn,.tog{{font:inherit;cursor:pointer;border:1.5px solid var(--ink);border-radius:999px;padding:8px 14px;background:var(--card);color:var(--ink);text-decoration:none;font-size:13.5px}}
.btn:hover,.fbtn:hover{{background:#F1DFC0}} .fbtn.active{{background:var(--ink);color:#F8F0E0}}
.section-title{{font-family:Georgia,serif;font-size:28px;margin:46px 0 6px}}
.section-sub{{color:var(--soft);margin:0 0 18px;font-size:15px}}
.filters{{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 20px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(390px,1fr));gap:22px}}
.card{{background:var(--card);border:1.5px solid var(--line);border-radius:12px;overflow:hidden;box-shadow:0 2px 0 rgba(42,33,26,.12)}}
.frame{{position:relative;background:#E5D5B8;cursor:pointer;aspect-ratio:16/9;overflow:hidden}}
.frame img{{width:100%;height:100%;object-fit:cover;display:block}}
.badge{{position:absolute;top:10px;left:10px;background:rgba(42,33,26,.84);color:#F8F0E0;font-size:11px;letter-spacing:1px;padding:4px 8px;border-radius:5px;font-weight:700}}
.tog{{position:absolute;right:10px;bottom:10px;background:rgba(251,244,227,.93);padding:5px 10px;font-size:11.5px}}
.meta{{padding:12px 15px 14px}}
.line1{{font-size:13px;color:var(--soft);margin-bottom:6px}} .line1 b{{color:var(--ink)}}
.visual{{font-size:14.5px;margin:4px 0 8px}} .tech{{font-size:12px;color:var(--soft);margin:2px 0}}
.vegrid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(420px,1fr));gap:18px}}
.vecard,.sfcard{{margin:0;background:var(--card);border:1.5px solid var(--line);border-radius:12px;overflow:hidden}}
.vecard img,.sfcard img{{width:100%;display:block}} .vecard figcaption,.sfcard figcaption{{padding:10px 14px;font-size:13.5px;color:var(--soft)}}
.sfgrid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px}}
footer{{margin-top:50px;border-top:2px solid var(--ink);padding-top:18px;color:var(--soft);font-size:13px}}
@media(max-width:900px){{.vegrid,.grid{{grid-template-columns:1fr}}}}
</style></head><body>
<header class="hero"><div class="hero-in">
  <div class="kicker">NONO · Lead Production · Storyboard + Visual Elements</div>
  <h1>NONO — Storyboard & Visual Elements</h1>
  <p class="lead">A ten-year-old boy in São Paulo who loves playing barefoot football collects cans and glass bottles to buy shoes — and learns he does not have to give up the game he loves to reach his goal. Visual-led, grounded, tactile gouache/colored-pencil animation.</p>
  <div class="stats">
    <div class="stat"><b>47</b><span>storyboard panels</span></div>
    <div class="stat"><b>4:27</b><span>267 seconds · 16:9</span></div>
    <div class="stat"><b>7</b><span>sequences A–G</span></div>
    <div class="stat"><b>4</b><span>hero close-ups</span></div>
    <div class="stat"><b>9</b><span>visual-element sheets</span></div>
    <div class="stat"><b>$0</b><span>local code-driven build</span></div>
  </div>
  <div class="note"><b>Order of work:</b> these are NONO-native boards and visual elements in the locked <code>art/style_bible.md</code> direction (warm terracotta/ochre, cobalt/yellow shirt, chalk-white motif). The <b>Saba style blueprint is NOT applied yet</b> — review this storyboard and visual-element set first. Click any panel to toggle its color-coded annotated version (CAM / ACTION / PROP / SFX / cut).</div>
</div></header>
<div class="wrap">
  <div class="toolbar">{sheets}<a class="btn" href="../art/visual_elements/01_cast_lineup.jpg" target="_blank">Cast sheet</a><a class="btn" href="../art/visual_elements/08_route_map.jpg" target="_blank">Route map</a><a class="btn" href="../art/visual_elements/09_color_script.jpg" target="_blank">Color script</a><button class="btn" onclick="toggleAll()">Toggle all annotated</button></div>

  <h2 class="section-title">47-Shot Storyboard</h2>
  <p class="section-sub">All 47 shots timed to 267s from <code>storyboard.json</code>. Each frame toggles clean ↔ motion-annotated. Regenerate with <code>python3 storyboard/tools/gen_storyboard.py panels</code>.</p>
  <div class="filters">{seq_btns}</div>
  <div class="grid" id="grid">{"".join(cards)}</div>

  <h2 class="section-title">Visual Elements</h2>
  <p class="section-sub">Cast, Nono model sheet, friends/adults, props &amp; state locks, 6 world sets, palette/light keys, motif flow, route map, and 7-sequence color script.</p>
  <div class="vegrid">{ve_cards}</div>

  <h2 class="section-title">Look-Dev Styleframes · 1920×1080</h2>
  <p class="section-sub">Eight key art-direction frames from the storyboard (draft for G3 approval). Stored in <code>art/styleframes/</code>.</p>
  <div class="sfgrid">{sf_cards}</div>

  <footer>
    <b>Method:</b> local Python/SVG scene library + Playwright Chromium screenshots; no paid image/video/voice API, no Gemini/ElevenLabs/FAL. All files live under <code>projects/NONO/storyboard/</code> and <code>projects/NONO/art/</code>.<br>
    <b>Next:</b> Human review of panels + visual elements (G2/G3 draft), fixes, then apply the Saba style blueprint only after this NONO-native baseline is approved.
  </footer>
</div>
<script>
let allAnnot=false;
function toggleCard(id){{
  const img=document.querySelector(`.frame[data-id="${{id}}"] img`);
  const isAnnot=img.dataset.state==='annot';
  img.src=isAnnot?img.dataset.clean:img.dataset.annot;
  img.dataset.state=isAnnot?'':'annot';
  const btn=document.querySelector(`.frame[data-id="${{id}}"] .tog`);
  if(btn) btn.textContent=isAnnot?'annotated ▾':'clean ▾';
}}
function toggleAll(){{
  allAnnot=!allAnnot;
  document.querySelectorAll('.frame').forEach(fr=>{{
    const img=fr.querySelector('img'); const btn=fr.querySelector('.tog');
    img.src=allAnnot?img.dataset.annot:img.dataset.clean;
    img.dataset.state=allAnnot?'annot':'';
    if(btn) btn.textContent=allAnnot?'clean ▾':'annotated ▾';
  }});
}}
function filterSeq(seq,btn){{
  document.querySelectorAll('.fbtn').forEach(b=>b.classList.remove('active'));
  btn.classList.add('active');
  document.querySelectorAll('.card').forEach(c=>{{c.style.display=(seq==='ALL'||c.dataset.seq===seq)?'':'none';}});
}}
document.querySelectorAll('.frame').forEach(fr=>fr.addEventListener('click',()=>toggleCard(fr.dataset.id)));
</script></body></html>"""
    (SB / "storyboard.html").write_text(html)
    print("wrote", SB / "storyboard.html")


def build_readme(data):
    shots = data["shots"]
    rows = []
    for s in shots:
        cam, act, prop, sfx, cut = ANN.get(s["id"], (s["motion"], "", "", s["sfx"], ""))
        rows.append(
            f"| {s['id']} | {int(s['start_s'] // 60)}:{int(s['start_s'] % 60):02d} | {s['dur']:.0f}s | {s.get('seq', '')} | {s['framing']} · {s['type']} | {s['visual']} | [panel](panels/{s['id']}.jpg) · [annot](annotated/{s['id']}_annot.jpg) |"
        )
    md = f"""# NONO — Storyboard Panels & Visual Elements (code-built draft)

**Status:** draft for G2/G3 review · 18 Dec 2026 · **$0** local build (no paid image/video/voice provider; no Gemini/ElevenLabs/FAL)  
**Order of work:** NONO-native art direction (`art/style_bible.md`) — the **Saba style blueprint is NOT applied yet**. Review this storyboard + visual-element baseline first, then apply the blueprint in a deliberate next pass.

## What is here

| Artifact | Location | Notes |
|---|---|---|
| Browsable storyboard | [`storyboard.html`](./storyboard.html) | 47 cards, clean ↔ annotated toggle, sequence filter, visual-element + styleframe galleries |
| 47 clean storyboard panels | [`panels/s01.jpg`…`s47.jpg`](./panels/) | 1280×720 16:9 PNG · 24fps storyboard timing from `storyboard.json` (267s total) |
| 47 annotated panels | [`annotated/s01_annot.jpg`…](./annotated/) | Color-coded CAM (green) / ACTION (purple) / PROP (orange) / SFX (blue) + cut mark on s47 |
| Editable SVGs | [`svg/s01.svg`…](./svg/) | Generated from `tools/stylekit.py`, `scenes.py`, `panels.py` |
| Contact sheets | [`contact_sheet_1.jpg`…`contact_sheet_4.jpg`](./) | 12 panels per sheet with time/framing/camera/SFX captions |
| Visual elements | [`../art/visual_elements/`](../art/visual_elements/) | 9 sheets: cast lineup, Nono model, friends/adults, props & state locks, 6 world sets, palette/light keys, motif flow, route map, color script |
| Clean SET plates | [`../art/visual_elements/sets/`](../art/visual_elements/sets/) | SET-01 court golden, SET-02 court dusk, SET-03 stall, SET-04 snack stand, SET-05 home, SET-06 alley |
| Look-dev styleframes | [`../art/styleframes/`](../art/styleframes/) | 8 key frames at 1920×1080 (`sf01_court_golden.jpg` … `sf08_cleanup_line.jpg`) |
| Storyboard data | [`../storyboard.json`](../storyboard.json) | 47 shots with timing, visual, motion, SFX, refs + `panel` / `annotated` / `svg` paths |

## Visual direction applied (NONO-native, pre-Saba)

- Warm hand-made gouache / colored pencil / paper grain; terracotta, ochre, concrete, dust cream; chalk-white motif punctuation.
- Cobalt + yellow worn football shirt belongs only to Nono; friends have distinct silhouette/color identities; adults are practical and decent (no villains).
- Motifs locked: two chalk stripes on each bare foot → same two stripes on the sides of the secondhand shoes at the ending; ball pass rhythm ↔ can-pass cleanup line; worn court as stage; route as neighborhood map.
- State locks: barefoot + chalk on feet until s37/s38; no shoes until the ending sequence G (s43+); stall shoes (s01) are never purchased; different, cleaner used pair (shoes 02) gets chalk stripes (s44) and the mistimed first touch (s45), laugh (s46), then rhythm (s47).
- Coordinate note: character height factors now apply to cast (`NONO 1.0`, Friend A tallest kid, adults ~1.5–1.7× base) for consistent scale across panels and sheets.

## How to regenerate

```bash
cd projects/NONO/storyboard/tools
python3 gen_storyboard.py panels     # 47 panels + SVGs + 4 contact sheets
python3 visual_elements.py           # 9 visual-element sheets (PNG + SVG)
python3 render_extras.py             # 8 styleframes + 6 SET plates + sets sheet + 47 annotated panels
python3 build_docs.py                # update storyboard.json links + storyboard.html + this README
```

Fonts: DejaVu Sans / DejaVu Serif (only used on sheets/annotations, never inside storyboard artwork). Rendering: local Playwright Chromium.

## Shot index

| Shot | Start | Dur | Seq | Framing · type | Visual | Links |
|---|---|---|---|---|---|---|
{chr(10).join(rows)}

## Known limits of this draft (honest notes)

- These are **code-drawn storyboard/design panels**, not finished film frames: characters are simplified vector cutout shapes, action poses are schematic, and textures are procedural approximations. They are meant to lock story beats, staging, palette, props, continuity and shot flow before higher-fidelity production or the Saba blueprint pass.
- Hero close-ups (s04 feet/chalk, s09 shoes, s34 ball/feet, s44 shoe stripes) are illustrated as macro storyboard frames; they are not photoreal/painterly final renders.
- Approximate or simplified: human hands in some close-ups (s16, s29, s31, s44), kneeling pose in s37, and small background figures in wide shots.
- No audio/animatic yet — timings come from `storyboard.json`; temp audio/animatic is the next previs step (gap N10).
- White-clay 3D blocking (`previs/blocking/`) is not built; these 2D panels serve as the visual staging reference until then.
- G2 script/shot-list and G3 styleframes remain **pending Human Creative Director approval**; this draft does not self-approve gates.
"""
    (SB / "README.md").write_text(md)
    print("wrote", SB / "README.md")


if __name__ == "__main__":
    data = add_links()
    build_html(data)
    build_readme(data)
