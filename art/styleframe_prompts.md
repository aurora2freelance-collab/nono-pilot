# NONO — Look-Dev / Styleframe Prompt Sheet

> **Update 18 Dec 2026 (D010):** These prompt cards are retained as the **art-direction reference** for code-built look-dev in Remotion TSX / SVG / Three.js (no paid image-provider workflow required). Use them to guide palette, composition, texture, lighting and figures; build final styleframes/layouts as code assets and keep prompt/cost logs for any tool used.

**Status:** ready to generate once a **non-Gemini** image workflow is configured. No paid calls without `faceless-shorts/tools/budget_guard.py check`. Store approved stills in `art/styleframes/`.
Reference: [`style_bible.md`](style_bible.md), [`character_bible.md`](characters/nono/character_bible.md).

**Global style suffix (append to every prompt):**
> hand-painted gouache and colored-pencil animation still, tactile paper grain, imperfect warm ink contours, São Paulo bairro, sun-bleached terracotta ochre and concrete palette with chalk white accents, worn cobalt and yellow football shirt, grounded naturalistic proportions, cinematic 16:9 composition, warm golden-hour light, soft dust in air, no text, no logos, no watermark

**Global negative prompt:**
> Pixar, glossy plastic 3D, Unreal Engine, smooth vector art, anime, chibi, cute mascot proportions, teal-orange cinematic grade, neon, hyper-saturated, favela pity cliché, Christ the Redeemer, Copacabana postcard, carnival, distorted hands, extra fingers, deformed feet, brand logos, text, watermark

---

## Card 1 — Neighborhood/court establishing (golden hour)
- **Purpose:** world/light reference; poster palette anchor.
- **Framing:** wide 16:9, slightly low child-height view across concrete court; goal without net, faded painted lines, low-rise bairro, cables, mango tree, golden haze.
- **Prompt:** `wide establishing view of a neighborhood concrete football court in a São Paulo bairro at late golden hour, hand-painted gouache and colored-pencil animation still, faded green-and-blue painted lines, simple goal frame with no net, low-rise terracotta and ochre houses, tangled power lines and laundry, mango tree, dust in warm sunlight, distant kids silhouettes playing barefoot, tactile paper grain, imperfect warm ink contours, grounded naturalistic proportions, cinematic 16:9, no text, no logos`

## Card 2 — Nono barefoot quick feet / game rhythm
- **Purpose:** character movement/look anchor.
- **Framing:** low tracking frame, Nono running with ball on concrete, dust kicked, friends blurred behind.
- **Prompt:** `ten-year-old Brazilian boy with warm brown skin, short dark curly hair, faded worn cobalt and yellow football shirt, patched knee-length shorts, barefoot with two hand-drawn chalk white stripes on each foot, quick footwork dribbling a worn football past a defender on a concrete neighborhood court, low child-height camera, warm golden-hour backlight, dust kicked up, gouache and colored pencil animation still, tactile paper grain, warm terracotta ochre concrete palette, no text, no logos`

## Card 3 — Chalk stripes macro (hero styleframe)
- **Purpose:** title/motif anchor; hero shot keyframe.
- **Framing:** macro close-up of Nono's bare feet on concrete; hand drawing two rough chalk stripes on one foot; dust/chalk powder.
- **Prompt:** `macro close-up of a Brazilian ten-year-old boy's bare feet on sun-warmed cracked concrete, his hand carefully drawing two rough chalk white stripes on the top of each foot with a piece of chalk, chalk dust, faded cobalt football shorts hem, hand-painted gouache colored-pencil animation still, tactile paper grain, warm terracotta ochre palette, soft golden-hour side light, shallow composition, no text, no logos`

## Card 4 — Secondhand stall / the shoes
- **Purpose:** prop/bench lighting reference; tactile realism.
- **Framing:** medium close, blue tarp stall with used soccer shoes lined on a wooden board; Nono's hand hovering near one pair with worn soles; seller blurred behind.
- **Prompt:** `secondhand street stall under a worn blue tarp, used leather football shoes lined up on a wooden bench, one pair of worn brown soccer shoes with cracked soles in sharp focus, boy's hand and faded yellow shirt sleeve reaching toward them, cluttered boxes and plastic stool, warm afternoon shade and tungsten bulb glow, hand-painted gouache colored-pencil animation still, tactile paper grain, earth terracotta leather palette, no text, no logos`

## Card 5 — Collecting route / bottles + cans
- **Purpose:** route composition + prop continuity.
- **Framing:** medium wide, Nono walking along narrow bairro street carrying a sack over shoulder and a plastic crate of upright green glass bottles; snack stand/laundry/neighbors in background.
- **Prompt:** `ten-year-old Brazilian boy in faded cobalt-yellow football shirt and patched shorts walking barefoot along a narrow São Paulo bairro street carrying a bulging burlap/canvas sack over one shoulder and a plastic crate of upright green glass bottles, low warm late-afternoon sun, terracotta ochre walls, laundry lines and power cables, hand-painted gouache colored-pencil animation still, tactile paper grain, earth palette with bottle green accent, no text, no logos`

## Card 6 — Evening coins under bulb
- **Purpose:** interior lighting anchor; quiet rhythm.
- **Framing:** close tabletop composition, child hands sorting small coins into stacks under single tungsten bulb; dark warm room edge; blue-violet shadows.
- **Prompt:** `close tabletop view of small brown hands carefully sorting coins into little stacks on a worn wooden kitchen table under a single warm tungsten bulb, dark warm room with blue-violet shadows, a small tin and folded paper nearby, hand-painted gouache colored-pencil animation still, tactile paper grain, amber tungsten pool, tender quiet atmosphere, no text, no logos, no faces needed`

## Card 7 — Empty court dusk
- **Purpose:** emotional low point lighting/negative space.
- **Framing:** wide static, empty concrete court at fading blue dusk; lone Nono small at edge setting down a sack, goal empty, one ball motionless.
- **Prompt:** `wide static view of an empty neighborhood concrete football court at fading blue dusk, lone small ten-year-old boy in faded cobalt-yellow football shirt standing at the edge with a sack and crate, simple goal frame empty, long blue-violet shadows, first warm window lights in low-rise bairro behind, quiet melancholy without melodrama, hand-painted gouache colored-pencil animation still, tactile paper grain, terracotta and blue-violet palette, chalk white worn lines, no text, no logos`

## Card 8 — Cleanup line / passing cans
- **Purpose:** community warmth/ending palette.
- **Framing:** medium-wide warm dusk, Nono and three friends passing cans hand-to-hand along a loose line around the court, laughing, sack and crate nearby; long amber light.
- **Prompt:** `warm dusk medium-wide view of four Brazilian bairro kids in faded everyday clothes passing empty aluminium cans hand-to-hand along a loose line on a concrete neighborhood court, laughing, a ten-year-old boy in worn cobalt-yellow football shirt at the center, sack and crate of bottles nearby, long warm amber light and soft blue-violet shadows, hand-painted gouache colored-pencil animation still, tactile paper grain, terracotta ochre and chalk white palette, grounded naturalistic proportions, no text, no logos`

## Generation checklist

- [ ] Confirm image workflow (no Gemini) and pricing; run `budget_guard.py check --amount <usd> --episode NONO --provider <provider>`
- [ ] Generate 4 variants per card from locked Nono refs (no fresh text-only character)
- [ ] Record prompt/model/seed/cost in `prompts.md` + `budget_guard.py record` + `operations/cost_ledger.csv`
- [ ] Human approval at G3 → copy approved stills into `art/styleframes/` with names `sf01_court.png` … `sf08_cleanup_line.png`
- [ ] If any card costs/needs external refs not yet available, mark pending; do not spend beyond per-short cap without explicit owner approval
