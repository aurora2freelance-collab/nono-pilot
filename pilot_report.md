# NONO — Local Pipeline Pilot Report (P7)

**Date:** 18 Dec 2026  
**Scope:** minimal local end-to-end pilot: Portuguese scratch text → local Piper TTS → ffmpeg loudness normalization → Remotion TSX animation → QA frame → MP4 render with embedded audio.  
**Decision:** D010 — local TTS + Remotion/Three.js; no ElevenLabs/Gemini/fal, no paid API spend.

## 1. Input & pipeline

| Step | Detail | Result |
|---|---|---|
| Scratch line | Portuguese TTS test line (not final film narration; NONO final is visual-led/minimal dialogue) | `"No campinho do bairro, Nono desenha duas listras de giz em cada pé. São as chuteiras mais rápidas do bairro."` |
| Local TTS | `faceless-shorts/tools/local_tts.py --voice pt_BR-faber-medium` (Piper `piper-tts 1.9.2`, `models/piper/pt_BR-faber-medium.onnx`) | `vo_pt_scratch.mp3` generated locally; raw ≈6.5s, 22.05 kHz mono |
| Loudness prep | `ffmpeg -af loudnorm=I=-14:TP=-1:LRA=7 -ar 48000` (local ffmpeg) | normalized source ≈ -14.5 LUFS |
| Visuals | `faceless-shorts/remotion/src/shots/nono-pilot/NonoPilotChalk.tsx` — code-drawn SVG/TSX 1920×1080 @30 fps, 6.7 s (201 frames): bairro rooftops, court lines, Nono (warm brown skin, dark curls, faded cobalt/yellow shirt, patched shorts, barefoot), ball roll, animated chalk white stripe pairs on each foot, chalk dust, paper grain | valid TSX; registered via `npm run gen` (`15 shots -> registry.gen.tsx`) |
| Audio | Remotion `<Audio src={staticFile('projects/nono-pilot/vo_pt.mp3')} />` embedded | AAC stereo 48 kHz in final MP4 |
| Render | `node scripts/render-all.mjs NonoPilotChalk --scale=1` (single shot render; Remotion bundler + Chromium headless) | **24.3 s wall time** at scale 1 |
| QA still | `node scripts/render-all.mjs NonoPilotChalk --still --scale=1` inspected via image read; frame 4.5s extracted & inspected | Pass after 1 layout fix (below) |

## 2. Outputs

| Artifact | Path | Details |
|---|---|---|
| Final pilot MP4 | `projects/NONO/pilot/NonoPilotChalk.mp4` | 1920×1080, 30 fps, H.264 + AAC 48 kHz stereo, 6.72 s (201 frames), 6.4 MB |
| Still (QA) | `projects/NONO/pilot/NonoPilotChalk_still.png` | 1920×1080 PNG |
| Chalk motif frame (4.5s) | `projects/NONO/pilot/frame_4s5_chalk.png` | Feet with two chalk stripes visible above subtitle safe band |
| Scratch TTS audio | `projects/NONO/pilot/vo_pt_scratch.mp3` | normalized scratch Portuguese TTS |
| PT captions (SRT/VTT/JSON) | `projects/NONO/pilot/captions.pt.srt`, `.vtt`, `.json` | 3 timed cues; estimated from silencedetect + syllable counts; first caption verified at 0.8s frame |
| First caption frame | `projects/NONO/pilot/first_caption_0.8s.png` | shows `No campinho do bairro,` in timed caption band |
| Source copy | `projects/NONO/pilot/source/NonoPilotChalk.tsx` | canonical source also in `faceless-shorts/remotion/src/shots/nono-pilot/NonoPilotChalk.tsx` |

**Measured checks:**
- `ffprobe`: video `h264` 1920×1080 30 fps, 201 frames / 6.72 s; audio `aac` 48000 Hz stereo; size 6,447,116 bytes.
- `ffmpeg ebur128`: integrated loudness **-14.5 LUFS**, sample peak **-3.9 dBFS** (within project -14 LUFS / -1 dBTP target).
- API/paid cost: **$0.00** (local TTS + local Remotion render; no provider keys used).
- `budget_guard.py status`: $0.00 spent against local caps ($150/mo, $4/short, $150 fal/mo).

## 3. QA issues found & fixed

1. **Chalk stripes hidden under subtitle / below safe frame (original geometry):** first render put Nono's feet at y≈1026; bottom subtitle band covered the feet/chalk motif. **Fix:** moved Nono/feet up 110px into court safe area and moved chalk dust/circle marks up; gave subtitle a dark rounded backing plate. Re-rendered still/video; chalk stripes clearly visible on both feet above subtitle.
2. **Raw TTS loudness -16.4 LUFS / true peak -3.0 dBFS:** normalized via local ffmpeg loudnorm to -14.5 LUFS / -3.9 dBFS embedded peak.
3. **No word timestamps from Piper:** Piper supports phoneme alignments only when model exposes phoneme-id samples; `pt_BR-faber-medium` returned none. **Caption pipeline added (18 Dec 2026):** sentence boundaries detected with ffmpeg `silencedetect` (speech 0.26–3.62s, 4.39–6.16s) + syllable-proportional phrase/word estimate.
   - First caption: `00:00:00,260 --> 00:00:01,330` — **"No campinho do bairro,"**
   - Captions files: `captions.pt.srt`, `captions.pt.vtt`, `captions.pt.json` (cues + estimated word times)
   - Remotion TSX updated to render timed PT-BR caption cues (was single static block); re-rendered MP4; frame at 0.8s verified showing first caption; source copy includes `captions.pt.ts`.
   - Method caveat: estimated timing only — replace with forced alignment/local aligner for final film mix.

### Step-1 audit fixes (19 Dec 2026, zero-cost, `faceless-shorts` commit `392bacf`)

Following the QA/agent audit of the pilot master, the TSX was reworked and re-rendered (phone-scale QA + full master):

1. **Pilot chrome gated:** "LOCAL TTS · REMOTION TSX · PILOT" pill, "NONO / CENA PILOTO" title/sublabel and the dashed annotation circle + corner brackets are now behind `watermark` / `previsGuides` props (default **off**) — no internal furniture ships in the master.
2. **Captions via studio kit:** the bespoke caption block was replaced by `src/lib/shorts.tsx` `Captions` (word pops in accent, dark plate, safe margins) — burned text is now uppercase and chunked ≤4 words, so it no longer matches the SRT casing verbatim (SRT stays the caption-source-of-truth timing; casing differs by design).
3. **Motion fixes:** walk amp decays into a planted idle (no scissored feet at rest), intended landing squash restored (dead `settle * 0` removed), ball spin now stops with the roll (no spinning-in-place).
4. **Grain/paper:** turbulence noise desaturated + opacities halved (0.55→0.30 paper wash, 0.32→0.16 grain) — removes chroma speckle and lets the sun glow read.
5. **Fonts deterministic:** title/subtitle/captions now use `@remotion/google-fonts` (Spectral/Inter) instead of system `Georgia`.
6. **Duration 8 s → 6.7 s (201 frames):** removes the 1.84 s dead tail (remaining silences: 0.31 s lead-in, 0.80 s inter-cue pause — ambience/beat to fill in the audio pass).

### Step-2 art-direction pass (19 Dec 2026, zero-cost)

Porting the signed art (`storyboard/tools/stylekit.py`, `art/style_bible.md`) into the TSX per the `artistic-director` measured audit:

1. **Signed golden sky + real key:** `SKY['golden']` stops (`#E8D3AC/#F2C888/#EEAB6C/#D98A5A`), stylekit sun core (`#FFE4AC` bloom + `#FFFDF2` disc), and a right→left key-falloff gradient on the court — the sun now measurably keys the frame instead of sitting Δ−2 luma off the sky.
2. **Wash removed, per-material texture:** full-screen `softPaper` rect deleted (grain kept at 0.16); added 4 blurred gouache cloud bands (stylekit recipe), `ink_soft` wall brush arcs, concrete speckle, crack polylines raised to 0.45.
3. **Directional cast shadows:** symmetric ellipses on Nono/ball replaced with skewed quads pointing down-left; goal + tree shadows added (length ≈1.5× object height).
4. **Goal re-seated on the floor plane:** base y≈836/822 with posts converging toward the far touchline (was pasted onto the horizon); Nono occludes the left post.
5. **Chalk motif at sf03 scale:** wide-scene stripes moved to the instep (6 px, 0.86 op, roughened) and a **macro insert added (3.2–5.27 s, 2.07 s hold)** — two bare feet from above (geometry ported from `anatomy.py foot_top`, ~26% frame height, big toes inward, slight splay) with two 24 px stripes per foot drawn sequentially by an on-screen chalk stick + dust, so the motif reads at phone scale.
6. **Composed frame 0 (brand §6):** Nono holds centre from frame 0 (entrance removed; breathing micro-motion only); multiplane drift added on the rooftop/power-line/tree bands.
7. **Palette tokens aligned:** chalk `#F8F3E7 → #F5F0E4`, concrete `#9B978C → #8C887E` (style bible §2).

**New master:** 1920×1080, 30 fps, 201 frames / 6.72 s, **4.57 MB**, I = −14.5 LUFS, sample peak −3.9 dBFS; 3 silence zones (0.31 s lead-in, 0.80 s inter-cue, 0.54 s tail).

### Step-3 9:16 re-block (19 Dec 2026, zero-cost)

A true vertical re-staging (not a crop — the AD measured that a naive 9:16 crop keeps x 0.34–0.66 while Nono's feet span x 0.27–0.48, cutting half the motif):

- **Scene split:** palette/easings/caption lines and the chalk-macro insert moved to `source/shared.tsx`; the film file (`NonoPilotChalk.tsx`, 1920×1080) now imports them, and a new **`NonoPilotChalk916.tsx` (1080×1920 @30, 6.7 s)** re-blocks the same scene vertically: sky band on top (~30%), terracotta bairro band, court filling the lower two-thirds with a vertical trapezoid + centre ellipse, goal seated at floor depth, Nono re-staged at scale 1.35 with feet at y≈990 (above the caption zone), ball re-entered at y≈900, macro insert re-centred (`feet [415, 665]`, y 620, s 1.5).
- **Captions** use the studio kit's Shorts position (`y=1280, size=58`, word pops + plate) — inside the `SAFE` zone, clear of both the Shorts UI overlay and the character.
- **Same audio, same gates:** composed frame 0, prop-gated chrome, deterministic fonts, local Piper VO.

**Masters:** film 4.57 MB / cut **5.36 MB**, both 201 frames / 6.72 s, −14.5 LUFS, −3.9 dB sample peak. Both render from one command: `npm run gen && node scripts/render-all.mjs NonoPilotChalk NonoPilotChalk916 --scale=1`.

## 4. What this proves

- Local TTS → Remotion TSX → MP4 pipeline works end-to-end on this machine with **zero paid provider dependency**.
- Remotion registry/render/still flow works after adding a new shot; render time ~24s for an 8s 1080p code-rendered scene at scale 1.
- Palette/motif direction is implementable in code: warm paper/terracotta/ochre/concrete palette, cobalt-yellow Nono, court geometry, chalk stripe animation on bare feet, dust/grain.
- QA loop catches layout/safe-frame issue before final render; file/audio specs verified.

## 5. Limits & next steps

- Pilot is a **simplified 2D vector test** (not final NONO painterly 2.5D look; character is schematic; no final sound design/score/foley; scratch narration not final dialogue policy).
- Next: expand code-built look-dev (styleframes/SET layouts/character model & interaction assets — N6/N4/N9), test local TTS on NONO sample lines vs recorded Portuguese talent (N2), build white-clay blocking renders + animatic (N8/N10), then shots and full film.
- Keep every future paid call gated by `budget_guard.py`; current path requires no paid keys.
