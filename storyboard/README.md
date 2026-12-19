# NONO — Storyboard Panels & Visual Elements (code-built draft)

**Status:** draft for G2/G3 review · 18 Dec 2026 · **$0** local build (no paid image/video/voice provider; no Gemini/ElevenLabs/FAL)  
**Order of work:** NONO-native art direction (`art/style_bible.md`) — the **Saba style blueprint is NOT applied yet**. Review this storyboard + visual-element baseline first, then apply the blueprint in a deliberate next pass.

## Rev 19 Dec — panels_v2 (53 shots)

**Rev 19 Dec (D018/D019) 53-shot storyboard regeneration** — new outputs only; the old Rev 18 Dec 47-shot files (`panels/`, `annotated/`, `svg/`, `contact_sheet_1…4.jpg`, `storyboard.html`) are left untouched for reference.

- Clean panels (1280×720 JPEG): [`panels_v2/s01.jpg` … `s53.jpg`](./panels_v2/)
- Annotated panels (CAM / ACTION / PROP / SFX + cut marks): [`annotated_v2/s01_annot.jpg` … `s53_annot.jpg`](./annotated_v2/)
- Editable SVGs: [`svg_v2/s01.svg` … `s53.svg`](./svg_v2/)
- Contact sheets (12 per sheet, 5 sheets): [`contact_sheet_v2_1.jpg` … `contact_sheet_v2_5.jpg`](./)
- Browsable 53-shot viewer: [`storyboard_v2.html`](./storyboard_v2.html)
- New/split shots drawn fresh: s02 (kids' 'final do mundo', yellow flag + radio), s04 (barefoot sting), s07 (dream stadium flash #1), s27 (two friends wait; Nono crosses far BG), s34–s35 (cheaper pair offered / gently declined), s50 (father watches laces tied); s13 retconned to Sr. Paulo at the table with bills/saucer, low radio and toolbox.
- Regenerate:
  ```bash
  cd projects/NONO/storyboard/tools
  python3 gen_storyboard.py panels_v2   # 53 panels + SVGs + 5 contact_sheet_v2 sheets
  python3 render_extras.py --v2          # 53 annotated_v2 panels
  python3 build_docs_v2.py               # storyboard_v2.html + this note
  ```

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
| s01 | 0:00 | 7s | A | wide · still_parallax | Wide São Paulo bairro at golden hour: concrete court, faded lines, low-rise houses, power lines, mango tree; kids small in distance. | [panel](panels/s01.jpg) · [annot](annotated/s01_annot.jpg) |
| s02 | 0:07 | 6s | A | low wide · cutout_anim | Friends playing on the concrete court; Nono barefoot in faded cobalt/yellow shirt, quick feet. | [panel](panels/s02.jpg) · [annot](annotated/s02_annot.jpg) |
| s03 | 0:13 | 5s | A | low close · cutout_anim | Nono barefoot dribbling past a friend; dust kicked; confident half-smile. | [panel](panels/s03.jpg) · [annot](annotated/s03_annot.jpg) |
| s04 | 0:18 | 6s | A | macro close · ai_hero | Nono's hands draw two rough chalk white stripes on each foot; chalk dust; concrete beneath. | [panel](panels/s04.jpg) · [annot](annotated/s04_annot.jpg) |
| s05 | 0:24 | 5s | A | medium group · cutout_anim | Friends point/laugh warmly at Nono's striped feet; natural Portuguese chatter feel ('fastest shoes in the neighborhood'). | [panel](panels/s05.jpg) · [annot](annotated/s05_annot.jpg) |
| s06 | 0:29 | 6s | A | medium wide · cutout_anim | Game action: quick pass, Nono receives and returns ball; group rhythm; joy. | [panel](panels/s06.jpg) · [annot](annotated/s06_annot.jpg) |
| s07 | 0:35 | 5s | A | medium · still_parallax | Secondhand stall under worn blue tarp; boxes, plastic stool, shoes lined on wooden board; seller behind. | [panel](panels/s07.jpg) · [annot](annotated/s07_annot.jpg) |
| s08 | 0:40 | 5s | A | medium close · cutout_anim | Nono stops; eyes land on used soccer shoes. Hand hovers near them. | [panel](panels/s08.jpg) · [annot](annotated/s08_annot.jpg) |
| s09 | 0:45 | 5s | A | macro close · ai_hero | Used brown leather soccer shoes on board; worn sole profile suited to concrete; cracks and laces. | [panel](panels/s09.jpg) · [annot](annotated/s09_annot.jpg) |
| s10 | 0:50 | 5s | A | medium two-shot · cutout_anim | Seller gestures kindly: will hold them until Saturday. Nono listens closely. | [panel](panels/s10.jpg) · [annot](annotated/s10_annot.jpg) |
| s11 | 0:55 | 6s | A | medium interior · cutout_anim | At home: adult shows collector contact/coins/crate agreement to Nono; practical warm exchange. | [panel](panels/s11.jpg) · [annot](annotated/s11_annot.jpg) |
| s12 | 1:01 | 4s | A | close · cutout_anim | Nono nods, half-smile; plan set. | [panel](panels/s12.jpg) · [annot](annotated/s12_annot.jpg) |
| s13 | 1:05 | 5s | A | medium wide · cutout_anim | Nono leaves home barefoot with sack over shoulder and borrowed crate; route begins. | [panel](panels/s13.jpg) · [annot](annotated/s13_annot.jpg) |
| s14 | 1:10 | 6s | A | medium wide · still_parallax | Snack stand after lunch; cans/returnable bottles collected; vendor hands over items. | [panel](panels/s14.jpg) · [annot](annotated/s14_annot.jpg) |
| s15 | 1:16 | 6s | A | medium close · cutout_anim | Neighbor at window/door saves bottles; hands pass upright bottles into borrowed crate. | [panel](panels/s15.jpg) · [annot](annotated/s15_annot.jpg) |
| s16 | 1:22 | 5s | A | insert · still_parallax | Bottles upright in borrowed crate, green glass catching warm light as Nono carries it. | [panel](panels/s16.jpg) · [annot](annotated/s16_annot.jpg) |
| s17 | 1:27 | 5s | A | low tracking · cutout_anim | Cans rattling in sack as Nono walks alley; bare feet pass uneven ground/puddles? dry concrete; shadows lengthening. | [panel](panels/s17.jpg) · [annot](annotated/s17_annot.jpg) |
| s18 | 1:32 | 7s | A | wide · still_parallax | Court after everyone left; Nono collecting cans around empty concrete; size of court vs small boy. | [panel](panels/s18.jpg) · [annot](annotated/s18_annot.jpg) |
| s19 | 1:39 | 7s | A | tabletop close · cutout_anim | Evening: coins counted one by one under single tungsten bulb; stacks; shadows. | [panel](panels/s19.jpg) · [annot](annotated/s19_annot.jpg) |
| s20 | 1:46 | 6s | A | medium wide · cutout_anim | Friends at gate/court call Nono into the game; he waves from gate with sack, promise 'one more stop' by gesture. | [panel](panels/s20.jpg) · [annot](annotated/s20_annot.jpg) |
| s21 | 1:52 | 5s | A | medium · cutout_anim | Walking route, Nono glances back toward court; warm light fading. | [panel](panels/s21.jpg) · [annot](annotated/s21_annot.jpg) |
| s22 | 1:57 | 5s | A | medium group · cutout_anim | Friends wait at court; ball bounces once; they look at gate/street. | [panel](panels/s22.jpg) · [annot](annotated/s22_annot.jpg) |
| s23 | 2:02 | 5s | A | close/medium · cutout_anim | Nono collecting bottles quickly; checking crate; warm light lower. | [panel](panels/s23.jpg) · [annot](annotated/s23_annot.jpg) |
| s24 | 2:07 | 6s | A | wide/medium · still_parallax | Friends playing without him; an empty spot on the court; game continues. | [panel](panels/s24.jpg) · [annot](annotated/s24_annot.jpg) |
| s25 | 2:13 | 6s | A | wide · cutout_anim | Nono returns to empty court; sets down sack; dusk cool creeping in. | [panel](panels/s25.jpg) · [annot](annotated/s25_annot.jpg) |
| s26 | 2:19 | 6s | A | medium wide · cutout_anim | He picks up loose ball, shoots into empty goal; easy goal. | [panel](panels/s26.jpg) · [annot](annotated/s26_annot.jpg) |
| s27 | 2:25 | 6s | A | wide · still_parallax | Ball rolls slowly to a stop on empty court; Nono small near goal; hold longer than comfortable. | [panel](panels/s27.jpg) · [annot](annotated/s27_annot.jpg) |
| s28 | 2:31 | 6s | A | medium close · cutout_anim | Saturday morning stall; Nono holds out coins on palm toward seller. | [panel](panels/s28.jpg) · [annot](annotated/s28_annot.jpg) |
| s29 | 2:37 | 6s | A | close/insert · cutout_anim | Coins vs modest price tag/gesture; seller kindly shakes head; short. | [panel](panels/s29.jpg) · [annot](annotated/s29_annot.jpg) |
| s30 | 2:43 | 5s | A | medium two-shot · cutout_anim | Nono tries to bargain with small hopeful gesture; seller weary-kind gesture cannot lower it. | [panel](panels/s30.jpg) · [annot](annotated/s30_annot.jpg) |
| s31 | 2:48 | 5s | A | close · cutout_anim | Nono carefully puts coins away into small pouch/pocket; deliberate. | [panel](panels/s31.jpg) · [annot](annotated/s31_annot.jpg) |
| s32 | 2:53 | 6s | A | medium wide · cutout_anim | Nono leaves stall without shoes; shoulders slightly drop, bare feet on pavement. | [panel](panels/s32.jpg) · [annot](annotated/s32_annot.jpg) |
| s33 | 2:59 | 5s | A | medium · cutout_anim | Passing court, Nono hears friends playing offscreen; pauses. | [panel](panels/s33.jpg) · [annot](annotated/s33_annot.jpg) |
| s34 | 3:04 | 5s | A | low close · ai_hero | Ball rolls across concrete and stops at Nono's bare feet; chalk stripes faint; he looks down. | [panel](panels/s34.jpg) · [annot](annotated/s34_annot.jpg) |
| s35 | 3:09 | 5s | A | medium · cutout_anim | Nono starts to send it back and turn away — then stops; small internal decision visible in posture. | [panel](panels/s35.jpg) · [annot](annotated/s35_annot.jpg) |
| s36 | 3:14 | 4s | A | medium close · cutout_anim | He asks them to wait — small hand gesture/voice optional; friends pause offscreen. | [panel](panels/s36.jpg) · [annot](annotated/s36_annot.jpg) |
| s37 | 3:18 | 7s | A | close · cutout_anim | Nono sets sack down, kneels, draws fresh chalk stripes on his feet; chalk dust catches sun. | [panel](panels/s37.jpg) · [annot](annotated/s37_annot.jpg) |
| s38 | 3:25 | 7s | A | medium wide · cutout_anim | Nono joins the game; pass, quick run, half-smile; rhythm returns. | [panel](panels/s38.jpg) · [annot](annotated/s38_annot.jpg) |
| s39 | 3:32 | 6s | A | medium wide · cutout_anim | After match: Nono starts picking cans around court; first friend joins, then another. | [panel](panels/s39.jpg) · [annot](annotated/s39_annot.jpg) |
| s40 | 3:38 | 7s | A | medium wide · cutout_anim | Friends form loose line passing cans hand-to-hand like teammates moving the ball; laughing. | [panel](panels/s40.jpg) · [annot](annotated/s40_annot.jpg) |
| s41 | 3:45 | 6s | A | wide · still_parallax | Warm dusk wide of court cleanup game; long shadows; alive again. | [panel](panels/s41.jpg) · [annot](annotated/s41_annot.jpg) |
| s42 | 3:51 | 7s | A | montage single frame · motion_graphic | Following days: Nono keeps collecting yet makes time to play — visual beat with crate/ball/feet in warm daytime. | [panel](panels/s42.jpg) · [annot](annotated/s42_annot.jpg) |
| s43 | 3:58 | 6s | A | medium close · cutout_anim | At stall, Nono buys a different pair of used shoes; cleans them with cloth. | [panel](panels/s43.jpg) · [annot](annotated/s43_annot.jpg) |
| s44 | 4:04 | 5s | A | macro/close · cutout_anim | Nono draws two chalk stripes on the sides of the used shoes. | [panel](panels/s44.jpg) · [annot](annotated/s44_annot.jpg) |
| s45 | 4:09 | 6s | A | low medium · cutout_anim | First game wearing new shoes: he mistimes a touch, ball bobbles; surprised by their feel. | [panel](panels/s45.jpg) · [annot](annotated/s45_annot.jpg) |
| s46 | 4:15 | 5s | A | medium group · cutout_anim | Everyone laughs, including Nono; tension releases; warm daylight. | [panel](panels/s46.jpg) · [annot](annotated/s46_annot.jpg) |
| s47 | 4:20 | 7s | A | low medium-wide · ai_hero | Next pass: Nono finds his rhythm, receives and moves with ball; cut mid-play on playful percussion accent; no final pose. | [panel](panels/s47.jpg) · [annot](annotated/s47_annot.jpg) |

## Known limits of this draft (honest notes)

- These are **code-drawn storyboard/design panels**, not finished film frames: characters are simplified vector cutout shapes, action poses are schematic, and textures are procedural approximations. They are meant to lock story beats, staging, palette, props, continuity and shot flow before higher-fidelity production or the Saba blueprint pass.
- Hero close-ups (s04 feet/chalk, s09 shoes, s34 ball/feet, s44 shoe stripes) are illustrated as macro storyboard frames; they are not photoreal/painterly final renders.
- Approximate or simplified: human hands in some close-ups (s16, s29, s31, s44), kneeling pose in s37, and small background figures in wide shots.
- No audio/animatic yet — timings come from `storyboard.json`; temp audio/animatic is the next previs step (gap N10).
- White-clay 3D blocking (`previs/blocking/`) is not built; these 2D panels serve as the visual staging reference until then.
- G2 script/shot-list and G3 styleframes remain **pending Human Creative Director approval**; this draft does not self-approve gates.
