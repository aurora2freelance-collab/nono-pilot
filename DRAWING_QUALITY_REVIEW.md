# NONO Drawing Quality Review — vs Reference (*Saba*, Liron Topaz)

**Date:** 18 Dec 2026 · **Reviewer:** ORCH (agent visual + measured audit)  
**Subject:** `projects/NONO/storyboard/` (47 panels + 47 annotated), `projects/NONO/art/visual_elements/` (9 sheets), `projects/NONO/art/styleframes/` (8 × 1920×1080)  
**Reference:** *Saba* (BANG BANG, 2026-12-17) — analyzed via `rea-video` (28 shots, 2D animation 91.3%) + local frame extraction + audio/beat measurement  
**Method:** matched-beat side-by-side comparison (5 pairs), pixel-level line/texture/tone metrics, and 100%-zoom defect inspection of all macro/close-up shots.

---

## 1. Verdict

**Our boards are serviceable as story/continuity documents, and they are not competitive as drawings.** Against *Saba* they read as clean vector diagrams next to painted animation. This is expected — they were built as code-driven SVG for $0 and for layout/staging decisions — but the gap is large enough that the boards must not be presented as look-dev, styleframes, or reference material for the film.

| Dimension | NONO boards | Saba (reference) | Verdict |
|---|---:|---:|---|
| Story / beat coverage | 9/10 | 10/10 | **Parity** — beats, props, motifs, timing all land |
| Staging / composition | 7/10 | 9/10 | Close on framing; weaker on depth staging |
| Color-script discipline | 8/10 | 9/10 | Structure matches; execution drifts |
| Line quality | 3/10 | 9/10 | **Weak** — uniform vector strokes, no hand wobble |
| Surface / material rendering | 3/10 | 9/10 | **Weak** — flat fills, no painted texture |
| Character construction | 4/10 | 10/10 | **Weak** — silhouettes read, anatomy does not |
| Macro / hero-shot believability | 2/10 | 9/10 | **Failed** — hands/feet/props break |
| Overall drawing quality | **4/10** | 9.5/10 | Boards only; not a look-dev reference |

**Recommendation:** keep the boards as the *previs layer*, relabel the 8 styleframes as **layout/staging plates** (not styleframes), and rebuild the drawing layer with a real painted pipeline before any shot production. Do **not** apply the Saba blueprint to these vector drawings — it would amplify the same flaw (the blueprint's rules are painterly: wash, ink boil, paper tooth).

---

## 2. What the comparison actually shows (measured)

### 2.1 Tone and color — the biggest silent drift

Averaged over 5 matched-beat pairs (Saba cold-mist / warm-bond / storm / pale-isolation / rose-dawn ↔ NONO s01 / s05 / s25 / s11 / s34):

| Metric | Saba | NONO | Delta |
|---|---:|---:|---|
| Mean saturation | 0.125 | 0.331 | **+165%** |
| Flat-region fraction | 0.850 | 0.860 | +1% (parity) |
| Contrast (luma σ) | 0.143 | 0.120 | −16% |
| Mean luminance | 0.625 | 0.492 | **−21%** (darker overall) |

- **We are over-saturated by roughly 2.6×.** The NONO style bible says "warm earth dominant (~70%)", but the rendered boards read as saturated ochre/terracotta poster art, not sun-bleached São Paulo. Worst offender: **s11 (0.51 sat vs Saba's 0.03 in the equivalent isolation beat)** — the sheet's interior is a uniform orange field where the reference's isolation beat is near-monochrome.
- **Flat-fill parity is good** (86% vs 85%): our shapes read as painted planes, which is the one structural thing the boards get right.

### 2.2 Line work

| Sample | Fine-line energy | Edge density | Edge kurtosis |
|---|---:|---:|---:|
| Saba char close-up | 0.0243 | 0.0282 | 2.7 |
| Saba bond wide | 0.0321 | 0.0623 | 1.9 |
| **NONO s12 char close** | 0.0193 | 0.0183 | 3.5 |
| NONO s05 group | 0.0359 | 0.0409 | 1.6 |
| NONO s01 wide | 0.0213 | 0.0266 | 3.6 |

- Our strokes are **uniform in width and value** (kurtosis 3.5–3.6 on character close-ups = rigid, single-weight outlines). Saba's line is a **variable-width brush/pen contour** with tapering and pressure change.
- Our "wobble" filter is a global `feTurbulence` displacement of the whole scene — it wobbles *geometry*, not *line weight*, so it reads as slightly soft vector art, not as drawn line.
- Consequence: any close-up of ours looks like clip-art; Saba's close-ups look drawn.

### 2.3 Surface and material

- **Saba:** every surface carries information — scuffed painted wood with visible brush direction, cardboard-and-plaster walls, glass with specular breakup, paper with tooth, fabric with fold logic. Paper-tooth p90 = 0.012–0.013.
- **NONO:** surfaces are **uniform gradients + one overlay grain**. Our grain value matches numerically (0.0093–0.0144 vs Saba 0.0121–0.0130) but it is a *global multiply noise*, so it adds no *material* information — it does not tell you the wall is plaster or the board is wood.
- This is the single biggest driver of the "diagram" read: **flatness, not color, is what separates a diagram from a painting.**

### 2.4 Character construction (the decisive comparison)

Zoomed, same scale, same intent — a character gesture close-up:

- **Saba:** continuous contour from hair mass through cheek, nose, lip, jaw, neck, shoulder, upper arm, forearm, into individually drawn fingers. Silhouette is asymmetric and specific (a big ear, a tilted shoulder, a curved wrist); weight distribution reads; the hand gesture is legible as a gesture.
- **NONO (s12):** head is a circle with a separate hair blob, features are stamped symbols (two dot eyes, arc brows, arc mouth), limbs are **uniform-width capsules with round joint caps**, hands are **spheres on sticks**. It reads as a stick-figure puppet in a filled vector style, not as a designed character.

Our own `art/style_bible.md` demands "no exaggerated cartoon proportions", "grounded naturalistic proportions" — and s12/s05/s37/s44 currently violate that, because the character generator only supports a symmetric rig, not anatomy.

### 2.5 Hard geometry defects (must fix — these are bugs, not taste)

Confirmed at 100% zoom in the macro shots:

| Shot | Defect |
|---|---|
| **s04** (chalk macro, hero) | Legs render as **two straight rectangular columns** with a hard seam into the foot; toes are **separate floating circles**; the chalk-holding hand is a **bundle of sticks with two ball-ends**; the second foot's chalk stripe is missing |
| **s34** (ball at feet, hero) | Same rectangular-leg defect; stripes read as painted-on bands, not chalk on skin |
| **s16** (bottle insert) | The hand/forearm is a **single tapering tube** ending in a stick-finger cluster; the "sleeve" is a blue stripe painted on the arm |
| **s15** (neighbor handoff) | The neighbor's **arm is a long straight plank** reaching through the window; no elbow, no hand articulation |
| **s19** (coins, hero) | Hands read as paddles; coin stacks float with no contact shadow |
| **s09 / s44** (shoes, hero) | Shoe silhouette is now readable, but surface is a **uniform brown fill** — no leather grain, no stitch variation, no sole wear beyond 5 lug rectangles; the chalk stripes are **pasted white capsules**, not chalk |
| **s37** (kneeling chalk) | Kneeling pose reads as standing-and-hunched; the key hero action is not legible |
| **s44** | Chalk strokes overlay the shoe as opaque white bars with hard ends |

These eight shots are the film's **hero close-ups** — exactly the frames a viewer will see at 100%.

---

## 3. What we got right (keep it)

1. **Beat architecture.** 47 shots / 267s / 7 sequences with measured cut density and hold logic is faithful to the script and to the Saba pacing lessons (long holds, one emotional temperature per beat).
2. **Color script.** `09_color_script.jpg` encodes the same discipline the blueprint demands: one temperature per beat, cool entering when play is lost, warm returning with community. Structure is right; execution is over-saturated.
3. **Set geography.** The court/stall/home/alley sets are consistent across shots, and SET-01/SET-02 keep identical court geometry — a real continuity win the reference also earns.
4. **Motif system.** Chalk → shoes, ball → cans, court-as-stage, route-as-map are all legible in `07_motif_flow.jpg` and all traceable in the panels.
5. **Props and state locks.** Barefoot + chalk until s37/s38, no shoes until s43, stall shoes never purchased, different ending pair — correct and consistently applied.
6. **Cast scale hierarchy.** Friend A tallest kid, adults ~1.5–1.7× base, Nono 1.0 — readable silhouettes at thumbnail size, which is the one thing the reference's cast sheet also achieves.

---

## 4. Fix plan (ranked, cost-aware)

**Tier 1 — correctness bugs — ✅ COMPLETED 18 Dec 2026**

Rebuilt as a shared anatomy module (`projects/NONO/storyboard/tools/anatomy.py`), applied to every affected shot.

1. ✅ **Feet/legs** — new `foot_top()` builds one continuous silhouette (shin → ankle → heel → arch → ball → spread toe fan) with verified anatomical landmarks instead of stacked circles; `foot()` for side views. Fixed **s04, s34** (and the foot used in sheet 02/04).
2. ✅ **Hands** — new `hand()` follows the illustration craft rules: cuff → tapered forearm → **wrist narrower than the palm** → palm → fingers → thumb; fingers taper and differ in length (middle longest, little shortest and lower), are **grouped rather than raked**, and the palm mass is stroked last so it closes over the finger bases. Modes: palm / pinch / cup / point.
3. ✅ **Arms** — new `arm()` renders shoulder → elbow → wrist as one **filled tapering contour** with rounded joints (the old plank arms self-intersected at the elbow). Fixes **s15, s16, s19, s29, s44**.
4. ✅ **Handedness** — the thumb side is now computed from hand side (left/right) and visible face (palm/back) per the craft table, so thumbs are on the correct side.
5. ✅ **s37 kneel** — replaced the standing-hunch with a true kneel: hips back on the heel, shin folded, torso leaning forward, weight over the feet, forward foot carrying two fresh chalk stripes.
6. ✅ **Contact audit** — added `tools/zoom_audit.py`, which re-renders every contact-critical region at 3× from vector (not upscaled) and checks hands, feet and contact points, following the illustration craft loop. All audited regions now show touching props (chalk on foot, ball at toes, hand on crate rim, hand on shoe, coins under fingers).
7. ✅ **Hand scale** — hands reduced to the craft proportion (a hand ≈ face chin-to-brow), so they no longer read as gloves.

Verification: all 47 panels re-rendered, 4 contact sheets, 9 visual-element sheets, 8 styleframes, 47 annotated panels regenerated.

**Tier 2 — painterly surface (the Saba gap)**
5. Replace the global grain overlay with **per-material texture**: paper tooth on sky/wall, brush-direction on plaster and wood, speckle on concrete, weave on fabric, glass breakup on bottles. This is where most of the "painting vs diagram" gap lives.
6. Variable-width ink contours: 2–3 weights, tapered ends, occasional broken interior lines; drop the scene-wide displacement wobble in favor of **line-level** boil.
7. Desaturate ~35–45% and lift blacks; keep chalk white and cobalt/yellow as the only high-chroma notes. Target mean sat ≈ 0.16–0.20, mean lum ≈ 0.58–0.62.

**Tier 3 — character design**
8. Redraw the cast with continuous contour logic and asymmetric silhouettes (ears, shoulder tilt, hand shapes, hair mass that connects to the neck), following the character bible rather than the current symmetric rig.
9. Add face construction that survives a close-up: brow/cheek/jaw structure, not dot-and-arc.

**Tier 4 — pipeline**
10. Relabel `art/styleframes/` → **layout plates**, and mark the boards "PREVIS — not look-dev" in the viewer and README so no downstream agent treats them as painting reference.
11. Only after Tier 1–3, re-evaluate the Saba blueprint pass (its rules assume paint, not vector).

**Cost:** Tiers 1–3 are all local SVG/code work — no API spend, no new tools. The honest constraint: **a painted look cannot be reached by vector primitives alone.** If NONO's final frames must match *Saba*'s quality, the drawing layer needs a real paint/texture pipeline (layered raster texture authoring, hand-authored texture maps, or a painterly render pass), not only better SVG geometry. That is a scope decision for the Director, not something to quietly absorb into the storyboard task.

---

## 5. Artifacts

- Matched-beat comparisons (SABA left ↔ NONO right): [`review_cmp_1_mist.jpg`](./review_cmp_1_mist.jpg) · [`review_cmp_2_bond.jpg`](./review_cmp_2_bond.jpg) · [`review_cmp_3_storm.jpg`](./review_cmp_3_storm.jpg) · [`review_cmp_4_isolation.jpg`](./review_cmp_4_isolation.jpg) · [`review_cmp_5_rose.jpg`](./review_cmp_5_rose.jpg)
- Character zoom comparison: [`review_char_zoom.jpg`](./review_char_zoom.jpg)
- Macro/hero-shot defect audit: [`review_macro_defects.jpg`](./review_macro_defects.jpg)
- Measured metrics: recomputable from `projects/NONO/storyboard/panels/*.jpg` vs `/tmp/opencode/saba-keys/*.jpg` using the scripts in this review
