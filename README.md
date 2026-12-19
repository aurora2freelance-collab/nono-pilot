# NONO — Cena Piloto · Listras de Giz

Pilot scene for **NONO**, an original animated short film about a ten-year-old boy in a São Paulo bairro who plays barefoot football with chalk stripes drawn on his feet and collects cans/bottles to buy used shoes.

This repository contains **only the pilot package** — video, stills, captions, source and report.

## Watch / download

Open the deployed GitHub Pages site:
**https://aurora2freelance-collab.github.io/nono-pilot/**

## Files

| File | What it is |
|---|---|
| `NonoPilotChalk.mp4` | Film master: 1920×1080, 30fps, 6.72s, H.264 + AAC stereo, ~-14.5 LUFS, $0 API spend (step-2 art pass: signed golden sky/key, chalk macro insert, seated goal, directional shadows) |
| `NonoPilotChalk916.mp4` | **9:16 cut-down**: 1080×1920, 30fps, 6.72s, same audio (re-blocked vertical staging, kit captions at Shorts-safe position) |
| `NonoPilotChalk_still.png` | Poster / cover still |
| `first_caption_0.8s.png` | QA frame showing first caption at 0.8s |
| `frame_4s5_chalk.png` | QA frame showing chalk stripes on feet |
| `captions.pt.srt` / `.vtt` / `.json` | PT-BR captions (3 cues) + estimated word timing |
| `vo_pt_scratch.mp3` | Scratch Portuguese TTS audio (local Piper `pt_BR-faber-medium`) |
| `source/NonoPilotChalk.tsx` | Remotion TSX composition source (film master) |
| `source/NonoPilotChalk916.tsx` | Remotion TSX source for the 9:16 cut |
| `source/shared.tsx` | Shared palette/easings/captions + chalk-macro insert module |
| `source/captions.pt.ts` | Timed caption data used by the TSX |
| `pilot_report.md` | Full pilot QA/pipeline report |
| `index.html` | Static landing page (video player + captions + downloads + storyboard/art section) |
| `storyboard/` | **Storyboard visual NONO**: 47 clean panels, 47 annotated panels, `storyboard.html` viewer, 4 contact sheets, SVGs, generators and notes |
| `art/` | **Arte NONO**: `visual_elements/` (9 sheets + 6 clean SET plates in `sets/`), `styleframes/` (8 draft 1920×1080 frames), character/style notes |

## Pipeline

Text (pt-BR) → local **Piper TTS** (`pt_BR-faber-medium`) → `ffmpeg` loudnorm → **Remotion TSX** animation (SVG/React, 1920×1080@30) → timed PT-BR captions → MP4 render with audio → QA frame checks.

- No ElevenLabs / Gemini / paid API generation. Local only.
- Render time: 24.3s at scale 1 for 8s 1080p.
- Caption timing is estimated from ffmpeg silence boundaries + syllable proportion (Piper has no word timestamps); replace with forced alignment for the final film mix.

## First caption

```srt
1
00:00:00,260 --> 00:00:01,330
No campinho do bairro,
```

## Deploy

Static site served from `main` branch root via GitHub Pages (`index.html`). No build step required (`.nojekyll`).

- Pilot: **https://aurora2freelance-collab.github.io/nono-pilot/**
- Storyboard viewer: **https://aurora2freelance-collab.github.io/nono-pilot/storyboard/storyboard.html**
- Visual elements: **https://aurora2freelance-collab.github.io/nono-pilot/art/visual_elements/**
- Styleframes: **https://aurora2freelance-collab.github.io/nono-pilot/art/styleframes/**

Deployed 18 Dec 2026: `storyboard/` and `art/` copied from `projects/NONO/` into this repo root so relative links in `storyboard.html` (`panels/…`, `../art/…`) resolve.

## License / content

Original pilot content for **NONO**. Do not reuse character/art/script without permission. Third-party references (film/art inspiration) are not included as assets.
