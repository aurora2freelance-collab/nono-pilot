# Full shot s27 — styleframe report (2d-artist)

**Shot:** `s27` · Seq D · ~5 s · wide · cutout_anim. *Next afternoon only two friends wait; the ball just sits by the gate; Nono passes at a distance with the sack and doesn't stop.* Recurring waiting motif (fewer every day), following s26 where the friends lost a pickup game without him.
**Light:** Seq D per the W2 table (`previs/world_sets.md`) — late afternoon, sinking sun upper-right, long raking shadows down-left, warm fading light, cool creeping shadows (`LIGHT.sinking`).
**Output:** `fam_D_s27.svg` + `fam_D_s27.png` (1920×1080), builder `_build/fam_D_s27.mjs`, renderer `_build/render_s27.cjs`.
**System:** illustration-outlined-cartoon (locked, STYLE-LOCK-v2) through the D021 kit (`nono_kit_v4.mjs`); court env, defs, `LIGHT.sinking`, ball, sack, cap and `pose()` copied from `tools/build_family.mjs` (nothing in `tools/` edited).

---

## 1. Read first (stage 0) — the shot in sentences

- **What should the viewer notice first?** The two friends standing at the gate, and that only two are left. Everything else is ranked under that.
- **Big shape:** a wide horizontal band of warm sky over a big empty court, with one small cluster of dark figures right and one small walker left-centre.
- **Line of action of the frame:** the court's receding horizontals carry left → right into the waiting pair; Nono's walk crosses them, left to right, at the far edge.
- **What this subject is not:** not a game (nobody plays, the ball lies still), not sad-crying (dejected but upright), not empty (three people in it).
- **Light source, decided once:** one sun, upper-right, low (the env's disc at 1600,350). Every shade crescent on the left of every form, every cast shadow down-left.
- **Two value groups:** warm lit court/sky vs the dark figure-and-shadow group; the figures are the darkest notes and the ball-shadow the coolest.
- **Leaving out (chosen):** no extra bystanders, no ball trail (the ball is *still*), no wind streaks across the court.

## 2. Stage log

| Stage | What was done | Evidence |
|---|---|---|
| 0 Read | Sentences above; inventory of what must exist: Zé (cap, green kit), Kiko (striped shirt), Nono (blue/yellow, barefoot, mended sack over shoulder, not stopping), ball still by the gate, gate, wall+hedge, rooftops+haze, one sun vector, pose-shaped shadows. | this file §1 |
| 1 Gesture | One force curve per figure (support foot → pelvis → head) written as its own layer, never in the final render. | `_qa/fam_D_s27_construction.png` (magenta) |
| 2 Envelope / block-in | Six-point envelope per figure around measured extremities; figures placed on a measured ground line (feet y = 952 / 936 / 706). | same (cyan dashed) |
| 3–4 Construction | Kit joint points unchanged (hip/knee/ankle, shoulder/elbow/wrist), bones drawn, and **three volumes per figure**: ribcage (tilted ellipse), pelvis (tilted box), head (circle + wrapped centre line). Stated angles: Zé ribcage −7°, pelvis +5°; Kiko −4°, +2°; Nono −4°, +2°. Nono is a **true back view** from the kit's back branch (plain back, heels, no face), not a front view pasted in. | same (orange/purple/blue) |
| 5 Masses | Squint test at 480 px and a grayscale value test: figures read as the dark accents, wall/sky/court as the three value bands, the ball still reads as a round light note with dark patches. Two fixes came from it: the gate's street opening darkened (#3E2A20 @ .82) so the gate separates from the wall, and the ball raised to r 19 then re-placed at the gate (see below). | `_qa/squint_s27_480.png`, `_qa/value_s27_gray.png` |
| 6 Contour / ink | Kit contour + ink tiers 2.5 / 2 / 1.5 px @300 px (outer form > plane break > detail), unbroken rule kept; only the copied gate is at the env's line weight, as the goal frame is in the family. | `fam_D_s27.png` |
| 7–9 Fill / shade | Per figure: 2-tone crescent shade on the shadow side of each visible skin volume + core line, shirt shade + core clipped to the torso's own outline, head crescent clipped to the skull, warm rim on sun-facing shoulder/hip edges. Kiko's stripes are clipped to his torso path. | `_qa/fullshot_s27_friends_faces.png` |
| 10 Correct | Fix rounds listed in §6, each re-rendered and re-cropped; the blind describer's "ball in the air" fixed by strengthening the contact shadow. | `_qa/fullshot_s27_*.png` |

### Cast shadows (the shot's light logic)
Each figure's shadow is the **projected joint skeleton**, not a rotated ellipse: every joint is projected onto the ground along one sun vector (`kx 1.15` left, `ky 0.18` down per unit height), and each body volume is a capsule between its projected joints (legs, arms, spine, shoulder bar, head ellipse, feet). All figure shadows are drawn in **one group per depth cluster** so overlaps do not double-darken, with a 2 px blur and a separate, darker contact occlusion under each foot. Direction is down-left for every figure and the ball, matching the env's sun.

## 3. Checklist

| Item | Verdict | Note |
|---|---|---|
| Figures on-model (kit joints, same cast) | PASS | Zé / Kiko / Nono from `KIDS` tokens + the sheet's proportions; no new hues |
| Keeper cap present (§22b critical #2) | PASS | `capOn` green dome + brim + button, rotated with the head's tilt; re-seated above the brow after round 1 covered his eyes |
| Shadows directional (down-left, pose-shaped, attached) | PASS | see above; `_qa/fullshot_s27_shadows.png` |
| Ball still | PASS | no trail, no motion marks; contact + cast shadow only |
| Nono not stopping | PASS | back view, mid-stride, no interaction, no glance, sack on the shoulder |
| Scale tags | PASS | Nono **104 px**, Zé **232 px**, Kiko **214 px**, ball r 19 (printed on the construction render) |
| Bare feet, no shoes (Seq D continuity) | PASS | no shoe/boot function is called anywhere in the builder |
| Text-collision lint | N/A | no `<text>` in the final frame (0 elements). The construction render's 4 labels were linted: 0 collisions, no edge overflow |
| Canvas | PASS | 1920×1080, nothing clipped at the edges |

## 4. Scale tags

- Nono: h **104 px** at (690, 706) — far background.
- Zé: h **232 px** at (1440, 952) — hero pair, left.
- Kiko: h **214 px** at (1556, 936) — hero pair, right.
- Ball: r 19 → moved to r 14 at (1690, 700) by the gate (see §6).

## 5. Blind describer check

Protocol: an independent judge is given **only the render** and fixed questions (what is this / what is each figure doing / what touches what / biggest thing / mood), run **twice**, and only clauses both runs share are kept.

Questions asked: *1) What is this a picture of? 2) How many figures, and what is each doing? 3) What touches what? 4) What is the biggest thing? 5) What mood does it carry?*

**Shared by both final runs (kept):**
- It is a flat, illustrated outdoor football court at sunset/golden hour, with a goal, a terracotta wall and rooftops, laundry on a line, a tree, and a metal gate on the right.
- **Three children:** one small boy in a blue top carrying a pale/white bag, mid-left near the goal, walking; two children standing side by side bottom-right, one in a **green shirt and cap**, one in a **pale striped top**.
- Each child's feet are on the court and **each casts a shadow that touches them**.
- The ball is at the right edge, **touching nothing**.
- Mood: warm, quiet, nostalgic, a little lonely.

**Clauses only one run stated (kept neither way):** "the football sits in the air" (run A) vs "on the ground" (run B); "walking toward the left" (earlier run).

**Reading against the shot's intent:** no contradiction on the cast, the cap, the stripes, the sack, or the waiting pair. The emotion is not named as sadness by either judge (mood read as wistful/lonely instead) — consistent, but weak. The one real fault the describer found ("in the air") was fixed by strengthening the ball's contact shadow; the earlier "walking left" was fixed by lifting the trailing foot instead of the leading one.

## 6. Fix log (round by round, 1:1 with the defects found)

| # | Defect found (by looking / by judge) | Fix | Re-checked |
|---|---|---|---|
| 1 | Cap brim sat at eye level and covered Zé's eyes | Cap re-seated 4.8 u above the head centre, dome shortened, brim 1.2 rx | `_qa/crop_friends_faces_r4.png` → `_qa/fullshot_s27_friends_faces.png` |
| 2 | Limb shading read as a tramline (a dark stripe down each shin) | Replaced with a tapered **crescent** computed from the limb radii, outer edge at 0.94 r, tapering to nothing at both ends | same |
| 3 | Rim light crossed the hair and cap as a pale scratch | Head rim removed; rim kept only on the shoulder/hip edges | same |
| 4 | Nono's sack sat beside his head and merged with it | Sack re-based on the shoulder (top 54 u below head centre + tied neck), patch + stitches, grip mitt drawn over the neck | `_qa/fullshot_s27_nono.png` |
| 5 | Gate read as a fence panel leaning on the wall | Street opening behind the bars, concrete threshold, darker opening, brighter top rail, shorter ground shadow | `_qa/fullshot_s27_gate_ball.png` |
| 6 | Figure shadows were faint blurred blobs; overlapping shadows double-darkened | Pose-shaped capsule projection, slimmer widths, tighter blur (`blur2`), one opacity group per depth cluster | `_qa/fullshot_s27_shadows.png` |
| 7 | Ball read as the friends' ball at their feet (and before that floated beside Kiko) | Moved to the gate's column at (1690, 700), r 14, then contact shadow strengthened after the describer said "in the air" | `_qa/fullshot_s27_gate_ball.png` |
| 8 | Stray leaf read as a green speck on the wall | Leaves moved onto the court in front of the tree | `fam_D_s27.png` |
| 9 | Construction labels collided (Zé / Kiko) | Zé's tag dropped to its own row; lint 0 collisions | `_qa/fam_D_s27_construction.png` |

## 7. Texture pass (cloveric module, one study)

**Module:** `grainbook` (`external_tools/claude-drawing-skill/lib/grainbook.py`), one module only, run as a study over the focal crop (friends + gate + ball), at 1× and 2×. Method: the crop is read as flat masses (median-cut, 7–9 shapes), each shape repainted with GrainBook's dry chalky brush, brush direction taken from the shape's own principal axis, colours kept from the frame so the study isolates texture. Script: `_build/texture_study_s27.py`.
**Comparison:** `_qa/s27_texture_study_grainbook.png` (1×), `_qa/s27_texture_study_grainbook_2x.png` (2×).

**Verdict: it helps the riso-grain feel only where it does not have to carry line.** On the court and wall it reads exactly like the hand-made riso paper the style bible asks for. On the figures and the gate it eats the line hierarchy (the faces survive at 2×, the stripes and the gate do not), because the module is a picture-book painter, not a texture filter for a 1080p frame. Recommendation if it is adopted: apply it to the **background plate only**, at 2×, and keep the SVG grain overlay (`feTurbulence`, 0.26) on the composite. The SVG source is not replaced by the raster.

## 8. Self-score vs the 10-point rubric (SELF estimate, not a gate)

| # | Dimension | Self | Why |
|---|---|---|---|
| 1 | Staging | 8 | one focal cluster (friends + gate), hero pair 21 % of frame height, Nono as the background beat |
| 2 | Silhouette | 8 | poses read: slumped pair, hanging arms, mid-stride walker |
| 3 | Construction | 8 | kit joints, three volumes each, true back view |
| 4 | Line discipline | 8 | one system, three tiers on figures; env at the family's env weight |
| 5 | Palette | 8.5 | style-bible tokens + in-family shade tints only |
| 6 | Depth | 8 | three value layers, haze, overlap; flat wall by lineage |
| 7 | Light logic | 8 | one sun vector, pose-shaped shadows, 2-tone + core, rims on sun-facing edges |
| 8 | Detail economy | 8 | detail on the cast, quiet court |
| 9 | Appeal | 7.5 | faces read; Zé's cap is clunky at 3× |
| 10 | Continuity | 8.5 | same cast, court, W2 dusk light, barefoot, cap present |
| | **Overall (self)** | **~8.0** | estimate only — no blind pair judge was run in this task |

## 9. How the staged method changed the result vs my habit

- **Habit:** start with the figures and let the props find a place. **Method:** write the shot as sentences and rank first. That ranking is what moved the ball twice: at the friends' feet it read as *their* ball (a blind judge confirmed), so it went to the gate's column where it reads as *left there*.
- **Habit:** an ellipse under the feet as a "shadow". **Method:** project the joint skeleton along the sun vector. The leg gap and the head blob now survive in the shadow, which is what makes the light feel raking instead of stamped.
- **Habit:** shade a limb with an offset line. **Method:** build the crescent from the limb's radii and taper it to nothing at both ends. The tramline that a line-offset produces is exactly the "third pale limb" failure the reference names.
- **Habit:** check the numbers and call it done. **Method:** the blind describer found the floating ball and the walk direction, both invisible to me because I knew what I meant.
- **Habit:** a rim as a pretty highlight. **Method:** checking *where* the rim sits (it must be on the silhouette) removed a rim that was cutting across hair and cap like tape.

## 10. Honest weaknesses / open list

1. **Ball depth:** the gate is in the boundary wall (far plane) and the ball is 200 px in front of it. In this flat court perspective that is the compromise that keeps the ball readable (r 14 is ≈1.4× scale-correct for that depth). It reads as "by the gate", not literally at its threshold.
2. **Zé's cap** is readable at 1:1 but clunky at 3×: the brim reads as a green flap over the temple, and the dome sits like a beret.
3. **Nono's scale:** h 104 is ~15 % smaller than his ground position implies against the goal's scale (the brief's 90–110 px won). His sack reads as "a bag carried", more than "over the shoulder".
4. **Emotion:** the friends read as *standing still*, and only as *dejected* on a second look (mouth + brow + tilt). A blind judge named the mood wistful, not sad.
5. **Kiko's stripes** stop at ±11 u of a ±15–18 u torso so they cannot overdraw his arms; the shirt's edges stay plain.
6. **The friends' shadows merge** into one mass (they stand close) and mix with the env's softer shadow ellipses, so the frame carries two shadow softnesses.
7. **Bare feet at 1080p** read as brown lumps on Zé/Kiko at 1:1; their chalk-stripe motif is Nono-only by design (style bible §5) so nothing marks them as feet beyond shape.
8. **Only one texture module** was studied, on one crop, at 1× and 2×.

## 11. Files

```
styleframes/family/fam_D_s27.svg, fam_D_s27.png            the shot
styleframes/family/_build/fam_D_s27.mjs                     builder (+ .v1/.v2/.v3.bak history)
styleframes/family/_build/render_s27.cjs                    renderer (resvg-js, /tmp/opencode/famrender)
styleframes/family/_build/crop.py                           QA crop tool
styleframes/family/_build/texture_study_s27.py              grainbook texture study
styleframes/family/_qa/fam_D_s27_construction.svg/.png      staged construction render + scale tags
styleframes/family/_qa/fullshot_s27_friends_faces.png       QA crops (viewed)
styleframes/family/_qa/fullshot_s27_gate_ball.png
styleframes/family/_qa/fullshot_s27_nono.png
styleframes/family/_qa/fullshot_s27_shadows.png
styleframes/family/_qa/squint_s27_480.png, value_s27_gray.png
styleframes/family/_qa/s27_texture_study_grainbook.png, _2x.png
styleframes/family/_qa/crop_friends_r1/r2..., crop_nono_r1/r2, crop_shadows_r3/r4, crop_ball_test.png   round history
```

Reproduce: `cd projects/NONO/pilot/art/styleframes/family/_build && node fam_D_s27.mjs && node render_s27.cjs`

**Constraints honoured:** `external_tools/`, `storyboard/tools/*`, the baseline jpg, the other family frames and §1–§22b of `art_review.md` untouched; only new files under `styleframes/family/_build`, `_qa` and the two `fam_D_s27` outputs. Local tooling only, no paid model calls.
