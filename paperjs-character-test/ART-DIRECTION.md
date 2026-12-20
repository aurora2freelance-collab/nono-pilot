# ART-DIRECTION.md — Paper.js Character Test: "Jot" the field-note wren

**Project:** tool-capability test (Paper.js vector paths → Three.js 2.5D inspection stage) · not a production episode  
**Owner:** Artistic Director (`artistic-director`) · **Date:** 20 Dec 2026 · **Status:** LOCKED for this test  
**Enforced by:** `project_description/art_standards.md` §1 rubric (G3 bar: ≥8/10, no dimension ≤5)

---

## 1. Locked style system

**`illustration-outlined-cartoon`** (canonical system, `art_standards.md` §2).

Why: it is the studio's default for character work, and it is the best match for Paper.js — a
three-weight ink hierarchy that maps directly onto per-group `strokeWidth`, flat fills that need no
raster textures, and same-colour joins that boolean `unite()` can merge into one clean contour.
It keeps the test "at home" in the studio look without touching NONO's STYLE-LOCK-v2 (D019): this is
a new original character, not a NONO asset, and no file under `projects/NONO/` is edited.

---

## 2. Character brief

**Name:** Jot · **Species:** a small wren (original design, not based on any existing IP)  
**Archetype:** the pocket archivist — a field-notes keeper who is always mid-thought  
**Personality:** brisk, curious, bookish, a little self-important, fundamentally warm

**Silhouette language: round + pointed.** A big round head and egg body broken by sharp points:
high cocked tail (wedge), needle beak, three quiff quills, notched wing tip. As a black shape it
should read as one teardrop with a raised tail flag and a tuft.

**Proportions (of total standing height H):**

| Part | Proportion |
|---|---|
| Head (cranium + cheeks) | 0.38H diameter — big-headed, per system |
| Body (egg) | 0.42H tall × 0.36H wide |
| Legs + feet | 0.20H |
| Tail | 0.45H long, cocked 35–40° above horizontal |
| Beak | 0.16 of head width, short and needle-sharp |
| Eye white | 0.42 of head width; pupil 0.45 of the eye; highlight 0.12 |
| Near wing | 0.5 of body height |

**Key features:** three quiff quills; oversized white eye with ink pupil and one paper-white
highlight up-right; one thick raised brow; two ink bands on the tail; three notches in the near
wing; five breast speckles (breast only — detail economy); a stub pencil held under the near wing.

---

## 3. Palette (7 swatches, locked)

| Role | Name | Hex | Where |
|---|---|---|---|
| Line | Ink | `#1E1B1B` | every outline, pupil, brow, fold sliver, decor stroke — never `#000` |
| Light | Paper | `#F7F2E8` | eye white, breast patch, highlight dashes, sheet background |
| Base | Ochre | `#C08A3E` | head and body fill |
| Warm dark | Rust | `#8C321B` | back, wing coverts, tail bands, lower-left shade slivers |
| Secondary | Moss | `#23584A` | wing panel, eye ring |
| Accent | Dossier Blue | `#1A5A9B` | pencil prop, one or two decor dots only |
| Soft | Blush | `#E8A79B` | cheek ellipses, no outline |

Rules: flat fills only; one saturated colour per feature; no gradients, filters, patterns or
textures. Teal is deliberately excluded this round so the sheet keeps a single cool accent (blue)
plus moss. If the style lint rejects a swatch, drop Blush first, then the blue decor dot.

---

## 4. Line-weight hierarchy & fill rules

Weights are the system's 2.5 / 2.0 / 1.5 ratio, measured at the **1200-wide master artboard**
(×2.5 of the 480-card calibration):

| Token | Master px | Use |
|---|---|---|
| `WO` | **6.25** | outer silhouette: head, body, tail, wing mass, feet, pencil body |
| `W` | **5.0** | parts: wing tip, beak, legs, eye white, breast patch border, small prop parts |
| `WI` | **3.75** | details: pupil, feather splits, tail bands, toe splits |

- Ink is always a **stroke**, `strokeJoin: round`, `strokeCap: round`, on every filled shape.
- **Union outlines:** same-colour shapes that join (head + body, tail + body, wing + body) get ONE
  contour — merge with `unite()` first, ink-underlay once, then draw the fills on top. No seam lines.
- **Folds, brows, quills and splits are tapered slivers, not strokes** (they swell mid-way and end in
  two points): clothing/feather folds 3.25–4.75, brows 10 / 9, upper lid 5.0, hair/quill splits
  3.5–3.75, white highlight dashes 4.5–6.0.
- If a group is scaled, divide its stroke widths by the scale factor or set
  `item.strokeScaling = false`.
- No shadow shapes, no ground line and no background in the character art — the Three.js stage owns
  the contact shadow and the backdrop.

**Light logic (locked for both tracks): key from the upper-right.** Shade slivers and wing
undersides sit lower-left; the eye highlight sits up-right (system convention); the stage contact
shadow falls lower-left.

---

## 5. Pose & composition

- **One hero pose, front 3/4, full body.** Body turned ~25–30° to the viewer's left, head turned
  back toward camera, head tilt 8°. Weight on the near leg, far foot half a step forward.
- Near wing lifted like a conductor's baton, holding the pencil stub; tail cocked high; one brow
  raised. Asymmetry carries the appeal; no A-pose, no bolt-upright symmetry.
- **Artboard 1200 × 1600.** Character ~66 % of board height (≈1060 px), feet on an implicit
  baseline at y≈1360, centred at x≈600. Eye line around y≈530.
- Rule-of-thirds staging: head mass upper-left of centre, tail crossing the right third; decor
  cluster in the top-right corner opposite the heaviest mass.
- Decor: 7–9 marks total (one sparkle cluster, 2 outline rings, 3 filled dots, 1 outline square),
  exported as its own `fx/decor` layer and never touching a contour.

---

## 6. Do / Don't

**Do**
- Flat fills inside one warm ink line; three visible outline weights.
- Tapered slivers for every interior mark.
- Big readable eye, thick brow, blush, open beak with a tongue.
- Test the silhouette at 100 px and 24 px before handing off.
- Keep detail at the face; leave the tail and feet clean.

**Don't**
- Don't use gradients, raster textures, filters, opacity tricks or drop shadows.
- Don't draw a ground line, cast shadow, clouds or background panel.
- Don't mix line systems or add a second ink colour.
- Don't copy NONO, reuse its model sheet, or alter STYLE-LOCK-v2 (D019).
- Don't add extra accent hues, feather-by-feather rendering, or baked-in text.
- Don't crop the figure; full body must be visible.

---

## 7. Notes for the 2d-artist (Paper.js)

**Setup**
- Node + `paper` + `canvas` (node-canvas), one script `build-character.js`; artboard
  `viewSize = Size(1200, 1600)`. Everything is resolution-independent paths, exported at 2×.
- One root group `jot`, one named child group per part. Build back-to-front:
  `tail → wing-far → leg-far → foot-far → body → breast → head → beak → mouth → eye → brow → wing-near → leg-near → foot-near → pencil → decor`.

**Named path groups (minimum set)**
`jot/tail` · `jot/wing-far` · `jot/leg-far` · `jot/foot-far` · `jot/body` · `jot/breast` ·
`jot/head` · `jot/quills` · `jot/beak-upper` · `jot/beak-lower` · `jot/mouth` · `jot/eye-white` ·
`jot/eye-pupil` · `jot/eye-highlight` · `jot/eye-lid` · `jot/brow` · `jot/blush` · `jot/wing-near` ·
`jot/leg-near` · `jot/foot-near` · `jot/pencil` · `fx/decor` · `sheet/baseline` (hidden by default).

**Boolean ops where they earn their keep**
- `silhouette = head.unite(body).unite(tail).unite(wingFar)` → one ink-underlay contour.
- `wingNear.subtract(notchA, notchB, notchC)` → three feather notches.
- `blush.intersect(cheek)` → blush can never spill past the face.
- `eyeWhite.intersect(head)` → the eye stays inside the skull.
- `breast.intersect(body)` → the paper patch follows the body edge exactly.

**Ink-underlay helper** (the system's union outline, no `offset()` dependency):
`inkUnderlay(path, w)` = clone the united path, set `fillColor` and `strokeColor` to Ink with
`strokeWidth = 2w`, then draw the colour fill copy on top with no stroke.

**Fold helper:** `sliver(spinePoints, maxWidth)` builds a closed path that tapers to points at both
ends; use it for brows, quills, feather splits and highlight dashes.

**Export (layered, registered)**
- `master.svg` via `project.exportSVG()` (named groups preserved).
- `layers/NN-<name>.png` at 2400 × 3200, transparent, one per named group, identical registration
  (rasterize each group at resolution 2 and write `raster.toDataURL()`).
- `composite.png` and `manifest.json` (`name`, `file`, `z`, `anchor: [600, 1360]`).
- `_qa/silhouette-100px.png` and `_qa/silhouette-24px.png` (ink-only renders) as the silhouette proof.

---

## 8. Notes for the threejs-artist (2.5D inspection stage)

**World & camera**
- Character height = 4 world units. `PerspectiveCamera(fov 30)` at `(0, 2.2, 9)`, look-at
  `(0, 2.0, 0)` — near eye level with a 6° downward tilt. No orthographic flattening.
- Idle motion: 0.03-unit bob (4 s) and 1.000 → 1.006 breathing scale. Pointer orbit capped at
  **±8° yaw / ±4° pitch**, damped (`MathUtils.damp`, ~4/s). Never a 360° turntable: it exposes the
  flatness of the layers.

**Stage**
- Backdrop plane at z = −3 in Paper `#F7F2E8`; `ShaderMaterial` adds a radial vignette to 6 % Ink at
  the edges and an optional 24-unit dot grid at 3 % Ink (procedural, no texture files).
- Floor band slightly darker (`#EFE7D8`) below the feet; no horizon line.

**Contact shadow (required)**
- One plane on the ground under the feet, SDF-ellipse shader, Ink at ~12 %, softness 0.35,
  width 1.9 × depth 0.6 of the character width, **offset lower-left** to agree with the upper-right
  key. No shadow maps, no blob PNG.

**Lighting**
- The character is **unlit by design** (`MeshBasicMaterial`) so the locked palette never shifts;
  the 2D art carries its own light (key upper-right).
- Light the stage only: warm directional `#FFE3C2` (0.9) from `(5, 7, 4)` (upper-right) and ambient
  `#F7F2E8` (0.35). Do not add rim light, bloom or grading to the character.

**Displaying the 2D layers**
- One `PlaneGeometry` per PNG, `MeshBasicMaterial({ map, transparent: true, depthWrite: false,
  alphaTest: 0.01 })`, `texture.colorSpace = SRGBColorSpace`, anisotropy 8, mipmaps on.
- Rest z offsets (× character height): tail −0.02, wing-far −0.01, body 0, breast 0.005, head 0.015,
  wing-near 0.02, eye 0.03, brow 0.035, pencil 0.04, decor 0.05. Set `renderOrder` from the manifest
  so transparency sorting is deterministic.
- Optional "exploded view" toggle: multiply z offsets ×6 and label each layer in the HTML overlay
  with a 1 px rule. Default off; this is the inspection money-shot.

**Chrome**
- HTML overlay in brand type: mono eyebrow `PAPERJS · CHARACTER TEST`, Spectral headline
  “Jot — the field-note wren”, 1 px `#D7CCB9` rules, small Inter caption. Paper surfaces only: no
  glassmorphism, no neon, no gradient text.

**QA**
- Cap DPR at 2, one `requestAnimationFrame`, pause when hidden; `prefers-reduced-motion` → static.
- Screenshot at 1080 × 1350 and phone width; verify no z-fighting at the ±8° extremes, shadow stays
  attached to the feet, and the stage background colour picks as `#F7F2E8`.

---

## 9. Acceptance

- [ ] `art_standards.md` §1 rubric ≥8/10 with no dimension ≤5 (2 blind judges, `workflow-score-to-target`).
- [ ] Silhouette reads at 100 px and 24 px.
- [ ] ≤7 palette swatches, all named; no `#000`.
- [ ] Every part is a named group; `manifest.json` complete; layers register perfectly.
- [ ] Stage runs 60 fps at DPR 2; character palette unchanged by the 3D lighting.
- [ ] No edits under `projects/NONO/`.

## 10. Inferred / open risks (logged)

- **Inferred:** Paper.js 0.12.x; `PathItem#offset()` availability varies by version, so the brief
  does not depend on it (ink-underlay union is the primary outline method).
- **Inferred:** species stylisation and all proportions are original; real-wren anatomy is a
  starting point only.
- **Risk:** 2.5D parallax can expose gaps between layers at extreme angles → orbit is capped at ±8°
  and rest offsets stay ≤0.05 units.
- **Risk:** 7 swatches is at the top of the rubric band → drop Blush first if the palette check flags.
