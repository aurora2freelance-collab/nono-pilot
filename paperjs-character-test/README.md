# Jot - the field-note wren

A Paper.js character test for the AI Animation Shorts Studio. Jot is an original
wren archivist - brisk, bookish, mid-thought - drawn entirely in code: no raster
textures, no AI images, no external assets.

Style system: `illustration-outlined-cartoon` (locked in `ART-DIRECTION.md`),
seven flat swatches, a three-weight ink hierarchy, one warm ink line.

Master artboard **1200 x 1600**, feet on the baseline **y = 1360**.
Every part is a named Paper.js group in one root group `jot`.

---

## Construction

```
jot
├── tail          sabre wedge, cocked ~38°, 2 rust bands
├── wing-far      rust wing peeking past the back
├── body          body egg + far leg/foot + near leg/foot
├── breast        paper bib, 5 ink speckles
├── head          skull + quiff quills + mouth + mandibles + tongue
├── eye           moss eye ring, eye white, pupil, 2 highlights, lid, blush
├── brow          one thick raised brow
├── pencil        blue stub pencil, wood cone, graphite point
├── wing-near     four primaries + notches + moss covert band
└── decor         8 marks, top-right, never touching a contour
```

**One silhouette outline.** Head, body, tail, far wing, both legs and both feet
share a single union contour. Each part's ink underlay is clipped by the *outside*
of the other parts (a clip group whose mask is the artboard minus that part), so
together the clipped pieces are exactly the union outline - and each piece stays
with its own part when the layers are offset in the 2.5D stage. Fills are drawn
over the ink, so no seam line survives between head, body and tail.

**Volumes first.** Head cranium + cheek, body egg leaning back, sabre tail, a
forearm wedge fanning into four primaries, tapered legs and four-toed feet. The
beak is a hooked cone; the eye ring, eye white, pupil and lid are separate
concentric shapes.

**Line hierarchy** at the 1200 master: outer `6.25`, parts `5.0`, details `3.75`.
The ink underlay is a `2w` stroke under a flat fill, so exactly `w` of ink shows.
Fold, brow, quill and feather marks are tapered slivers, not strokes.

**Light logic:** key from the upper-right. Shade crescents sit lower-left, the eye
highlight is up-right. No cast shadow or ground line is drawn - the Three.js
stage owns both.

---

## Run

### Viewer - `canvas.html`

```bash
# from this folder (any static server; ES modules need http, not file://)
python3 -m http.server 8080     # or: npm run serve
# open http://localhost:8080/canvas.html
```

Controls: **All / Ink / Fill** view modes, per-layer visibility, the baseline
guide, and a dark/paper inspection backdrop. Paper.js is vendored at
`vendor/paper-full.min.js` (copied from `node_modules/paper/dist`, 1.0.0-rc.5) so
the viewer runs without `node_modules`. The viewer loads the same
`src/character.mjs` as the export.

### Export - `build.mjs`

```bash
node build.mjs
```

Writes:

| Output | What |
|---|---|
| `jot-master.svg` | full vector master, named groups + clip paths preserved |
| `layers/<part>.png` | 10 transparent registered layers, **2400 x 3200** (2x) |
| `layers/ink.png` | combined ink layer (QA only, not a display layer) |
| `layers/manifest.json` | the layer contract (below) |
| `_qa/` | composite previews, silhouette proofs, layer contact sheet, palette audit, registration report, character bounds |

`manifest.json`:

```json
{"character":"Jot","master":{"width":1200,"height":1600},"scale":2,
 "anchor":{"x":0.5,"y":1.0},
 "layers":[{"name":"tail","file":"tail.png","z":0}, ...]}
```

`z` runs 0 (back) to 0.9 (front). `anchor` is the normalised bottom-centre of the
master (the feet baseline is y = 1360, i.e. 0.85 of the height).

---

## QA evidence (`_qa/`)

- `registration.json` - the ten layer PNGs stacked in z order reproduce the 2x
  composite: **0.0076 % of channels differ by more than 8**, mean channel diff
  `0.0024`. The residual is antialiasing where layers overlap (stacked alpha
  compositing vs one pass), not misregistration.
- `palette.json` - **7 swatches used, 0 off-palette, no `#000`**.
- `character-bounds.json` - 843 x 1104 px inside the 1200 x 1600 board, margins
  L292 R65 T257 B239, nothing cropped, character = **69 %** of board height.
- `silhouette-100px.png` / `silhouette-24px.png` - ink silhouette proofs.
- `layers-contact.png` - every layer on a checkerboard (transparency proof).
- `composite-1x.png` / `composite-2x.png` - flat renders.

---

## Self-score against the 10-point rubric (self, not blind)

| # | Dimension | Score | Note |
|---:|---|---:|---|
| 1 | Staging | 8 | head upper-left, tail into the right third, decor opposite, hero 69 % of frame height |
| 2 | Silhouette | 7 | reads at 100 px; at 24 px it is a bird blob - the quiff and pencil vanish |
| 3 | Construction | 6 | volumes are built and consistent, but the wing primaries are thin and the legs are simple tapered tubes |
| 4 | Line discipline | 8 | one ink family, three weights, union outline, slivers for interior marks |
| 5 | Palette discipline | 9 | exactly the 7 locked swatches, no off-palette colour, no pure black |
| 6 | Depth | 5 | a single flat character sheet: no fg/mid/bg value layers (the layered PNGs are the depth for the 2.5D stage) |
| 7 | Light logic | 6 | one key direction, shade crescents lower-left, eye highlight up-right; no cast shadow by design |
| 8 | Detail economy | 8 | detail concentrated at the face; tail and feet clean |
| 9 | Appeal | 6 | the eye/brow/blush carry charm; the wing and the stilts-like legs hold it back, and it reads a little "chick" |
| 10 | Continuity | 7 | on-brief features (quills, notched wing, 2 tail bands, 5 speckles, pencil) but the beak is rust, not ochre |

**Overall 7.0 / 10 (self).** Two weakest dimensions: **Depth (5)** and
**Construction (6)** - both essentially "this is a flat character sheet with a
thin-feathered wing", and both would be fixed by thicker primary feathers and a
3-value separation on the body.

---

## Inferred / open choices (logged for the artistic director)

- **Pencil behind the near wing.** `ART-DIRECTION` §8 lists the pencil in front of
  the wing. It is layered behind it here (z 0.62 vs 0.68) so the wing actually
  grips the pencil instead of floating over it; the wing is the "hand".
- **Rust beak.** The palette assigns rust to the back/wing/tail, but an ochre beak
  disappeared into the ochre head. Rust keeps one ink family and reads at a glance.
- **Sliver widths.** Brow 14 and upper lid 18 at the master, above the brief's
  sliver table (10 / 5): at those widths the brow read as a hairline next to the
  6.25 outer contour.
- **Head-body overlap** is 40-60 px, more than a strict 0.38H + 0.42H + 0.20H stack,
  so the union neck stays solid.
- The pencil is the only prop and the decor is the only non-character layer, so the
  eye line (y ≈ 516) sits a little above the brief's 530.
