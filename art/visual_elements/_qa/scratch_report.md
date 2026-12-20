# NONO scratch test v1 — QA report

**Artifact:** `02_nono_scratch_test_v1.svg` + `.png` (1920×1080, resvg-js render)
**Built by:** `_build/scratch_test_build.py` (front view + helpers), `_build/views_extra.py`
(3/4, action, expressions), `_build/make_sheet.py` (layout, scale tags, palette, text lint).
**Date:** 20 Dec 2026 · **System:** STYLE-LOCK-v2 (illustration-outlined-cartoon + riso-grain)
**Scale:** head unit 116 px, figure measured at 505 / 505 / 503 px (front / 3-4 / action)
= ~4.3 heads.

---

## 1. Stage log (what was drawn at each stage)

**0 · Read.** Identity facts only: 10, São Paulo bairro, wiry, faded cobalt shirt with mustard trim
and patch, patched knee-length shorts, bare feet with two hand-drawn chalk stripes each, short dark
curly hair, warm-brown skin, quick eyes with catchlights, thick brows, warm smile. Light fixed once:
top-right key. Inventory ranked: head (cranium / facial wedge / mandible, brows, 2 eyes, nose, mouth,
2 ears, hair cap) · torso (shirt, collar, cuffs, patch) · pelvis (shorts, 2 leg openings, 2 patches) ·
2 arms (upper, elbow, forearm, hand: palm, thumb, finger band) · 2 legs (thigh, knee, calf, ankle) ·
2 feet (wedge, arch, 5 toes, 2 chalk stripes) · 3 expressions. Canon: 4.3 heads, u = 116.3 px.

**1 · Gesture.** One force per view: a vertical with a slight sway (front); an S with the weight on the
near leg (3/4); a forward curve from the planted foot over the ball (action).

**2–3 · Envelope / block-in.** Extremity points (hair top 500, soles 0, fingertips) plotted first; then
the landmarks placed relative to the head unit: chin 384, eye line 437, shoulder 352–362, crotch ~240,
knee ~132, ankle ~30. All in straights before any curve.

**4 · Construction.** Head: cranium ball (top 487) + facial wedge (cheek plane ±40 at 431) + mandible
hinged at the jaw corner; eye line 46% of head height (child). Torso: ribcage box and pelvis box as
two masses with the waist between; shoulder girdle set outside and above the ribcage. Limbs: tapered
segments between measured joints, widest at the root, a width break at every joint. Feet: wedge with
arch, tripod contact, toes as short prisms.

**5 · Masses.** The shirt as one boxy mass hanging past the hips; the shorts a second block with two
leg openings; the hair a cap plus curl lobes; the feet as wedges. Read at 1:1 as a boy before any line.

**6–7 · Contour / ink.** 3-tier hierarchy at this scale: 4.4 px silhouette, 3.0 px parts, 1.8 px
details (span 2.4×). Same-colour adjoining forms unioned (hair dome + lobes; face is one flat).
Interior marks (folds, brows, eyelids, hair splits, finger/toe splits) are tapered slivers, not
uniform strokes. Small forms (hands, feet) dropped to the fine tier after line.md's rule that a mark
bounding a small pale shape eats into it.

**8–9 · Fill.** Flats from the style bible (worn cobalt `#2F5D8A`, sun yellow `#E3B23C`, shorts
`#6E6353`, skin `#9C5B3C`, chalk `#F5F0E4`, ink `#2A211A`). Shade slivers only, no big shadow
shapes; chalk is the one bright accent. Riso tooth = one feTurbulence overlay.

**10 · Correct.** Rounds after viewing the crops: head unit corrected (hair top had drifted past
500), hairline raised off the brows, jaw widened, neck widened, sleeves widened, feet rebuilt
(toes + arch + thin arched chalk), hands rebuilt twice (individual fingers → palm + finger band at
the fine tier), 3/4 head given its neck, 3/4 feet translated to their real ankles, chalk stripes added
to the 3/4 and action feet, ball rebuilt (pentagon + radiating seams + crescent shade).

---

## 2. Checklist

| Check | Result | Evidence |
|---|---|---|
| Silhouette reads at 1× | **pass** | blind judges A/B: "a young person standing", "cartoon figure … blue short-sleeved shirt … curly dark hair" |
| Identity facts present | **pass** | cobalt shirt + mustard collar/cuff/patch; patched shorts; bare feet; 2 chalk stripes per foot; short dark curly hair; warm-brown skin; big eyes with catchlights; thick brows; warm smile |
| Stripes on BOTH feet | **pass (front, 3/4)** · **partial (action)** | `_qa/scratch_feet.png`, `scratch_34_feet.png`, `scratch_act_feet.png`; the action's ball foot has chalk dashes, not two clean stripes |
| Bare feet read as bare | **pass** | pass 1: "sandals" (both judges) → fixed → pass 2: "the feet are bare … marks painted on the skin" (both judges); toes still too small to count |
| Line hierarchy consistent | **partial** | 3 tiers present; some interior marks (shorts seams, shirt shade) are uniform-width strokes |
| Scale tags | **pass** | printed under all three views from the measured ink bbox: 505 / 505 / 503 px, head unit 116 |
| Text collisions | **pass** | `_build/make_sheet.py` lint: 42 text boxes, 0 collisions, 0 clipping |
| Canvas clipping | **pass** | every figure and every text box inside 1920×1080 with margins; checked by the same lint |
| No dead space | **partial** | three figures + expression column + caption fill the sheet; the top-left band and the right margin still carry more air than a production sheet needs |
| On-model across views | **pass** | same head unit, same shirt/shorts/skin tokens, same hair; the 3/4 head is a true turn (far eye compressed, nose toward the far edge, far cranium bulging) |

---

## 3. Blind describer (protocol: fresh judge, only the render, neutral file name)

**Pass 1, full front figure (two independent runs, shared clauses kept):**
- *shared:* a single standing young person, front-facing, arms hanging, feet flat, plain background;
  big curly hair mass, blue short-sleeved shirt with yellow collar/sleeve trim and a small chest
  patch, grey-brown shorts, long thin legs; slight closed-mouth smile, big round open eyes, calm and
  friendly; reads as a child or young teenager (~10–14 and ~8–12 → shared 10–12).
- *shared failure:* **"striped sandals" / "feet in sandals"** → the chalk stripes read as footwear.
  Fixed by rebuilding the toes, thinning and arching the stripes, and adding the arch/toe marks.

**Pass 2, feet crop after the fix (two independent runs, shared clauses kept):** both runs say the
feet are **bare** ("no sole, no strap, no heel, no opening", "no shoe outline … anywhere"), that the
white marks sit on the skin and read as **painted/drawn on**, not as footwear, and that the toes are
only small bumps ("cannot count reliably"). The sandal reading is fixed; the shared remaining fault
is that the toes are too small to count.

---

## 4. Self-score (estimate, labelled "self" — not a gate)

Rubric `art_standards.md` §1, scored on the front view + sheet:
Staging 8 · Silhouette 7 · Construction 7 · Line discipline 7 · Palette 8 · Depth 7 · Light 7 ·
Detail economy 7 · Appeal 7 · Continuity 8 → **~7.3/10 self-estimate** (bar is 8). Not signed off;
the hands, feet and the 3/4 arm are what keep it under the bar.

---

## 5. Honest open weaknesses

1. **Hands** read as mittens with a fringe at 1×; the thumbs are weak and the finger separations are
   too fine to survive the render.
2. **Feet** still read boot-like at a glance; the toes are small and the chalk can still read as
   straps (this was the blind judges' one shared failure).
3. **The 3/4 view is the weakest figure:** the far hand is a blob, the near arm is a straight tube
   with no visible elbow, and the far hem of the shorts is hidden.
4. **The action pose** reads as a ball touch, not a real dribble: the lifted leg is too straight and
   the head does not look down at the ball enough.
5. **The shirt** is a flat mass with sparse folds; the sleeves are simple; the shorts patches read as
   stickers at 1× (the stitch marks are sub-pixel).
6. **Age** reads 10–12 rather than exactly 10 (both blind runs agreed on that band).
7. **Ink:** closed silhouettes are uniform-width strokes, so the line lacks the tapered "blobby"
   quality the style asks for at the ends.
8. **Grain** is one global overlay, not per-layer tooth as STYLE-LOCK-v2 specifies.
9. The expression busts are heads with a collar stub, not full heads on shoulders.

---

## 6. Optional texture test (cloveric medium modules)

`gouache.py` / `grainbook.py` are generative painting engines (they paint their own page), not
filters, so they cannot be run over an existing drawing. Cheapest honest test: I extracted
`GrainBook`'s paper-tooth field and multiplied it, gently, over the front-figure crop
(`/tmp/opencode/grainbook_test.png`, left = original, right = with its tooth). It reads about the
same as the feTurbulence overlay already in the sheet: a fine even tooth, no new character. Not
worth adding to the pipeline for this artifact.
