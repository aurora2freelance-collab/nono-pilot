# STAGE.md — 2.5D inspection stage (Three.js)

No-build Three.js page for inspecting the layered Paper.js character **Jot**.
`three@0.187.0` resolves through a native import map to
`./node_modules/three/build/three.module.js` — no bundler, no CDN.

Files: `stage.html` (shell, HUD, import map) · `src/stage.js` (scene, layers, fallback).

## Run it

Serve the folder over HTTP (the manifest is loaded with `fetch`) and open
`/stage.html`:

```bash
cd Animation-studio/paperjs-character-test
python3 -m http.server 8080
# http://localhost:8080/stage.html
```

`file://` will not load `layers/manifest.json`; the page will keep showing the
placeholder stack instead.

## Controls

| Input | Action |
|---|---|
| Move pointer | Damped orbit, clamped to ±8° yaw / ±4° pitch (`MathUtils.damp`, λ = 4) |
| Scroll wheel | Zoom, camera radius 6.8 → 11.5 (damped, λ = 6) |
| `E` or **Exploded view** button | Multiplies layer z offsets ×6 and opens the layer legend |
| `prefers-reduced-motion: reduce` | Idle bob/breathing off, explode snaps instead of easing; orbit/zoom stay user-driven |

Idle: 0.03-unit bob and 1.000 → 1.006 breathing scale, both on a 4 s cycle.

## How the manifest becomes the stack

`layers/manifest.json` (asset contract):

```json
{"character":"Jot","master":{"width":1200,"height":1600},"scale":2,
 "anchor":{"x":0.5,"y":1.0},
 "layers":[{"name":"head","file":"head.png","z":0.5}]}
```

- **One plane per layer** with a shared `PlaneGeometry`: `MeshBasicMaterial`
  (unlit by design), `transparent`, `depthWrite: false`, `alphaTest: 0.01`,
  `SRGBColorSpace` texture, anisotropy 8. The locked palette never shifts
  under the stage lighting.
- **Aspect**: plane width/height = `master.width / master.height`.
- **Anchor**: the anchor point is placed at world origin (ground, y = 0).
  `{x, y}` is read as normalized, `[x, y]` as pixels (ART-DIRECTION §7 uses
  `[600, 1360]`); both are accepted. x/y values > 1 are treated as pixels.
- **Plane size**: the character is framed at ~4 world units tall. Artboard
  exports (anchor above the bottom edge) assume the brief's ~70 % content fill
  → plane ≈ 5.71 units; bottom-anchored tight exports (anchor y > 0.98) use
  plane = 4 units.
- **Depth**: manifest `z` (0 = back, 1 = front) → world `z = z × 0.05` (0.05
  units total spread). `renderOrder` is 10 + index after sorting by z, so
  transparency order is deterministic. Exploded view multiplies the offsets ×6.

## Placeholder fallback

If `layers/manifest.json` is missing or invalid, the stage draws 15 labeled
placeholder panels (tail → decor) at the contract's z order on the same
full-artboard plane geometry, and the HUD says so. It re-fetches every 2 s and
swaps to the real layers automatically as soon as the manifest appears and
parses. `layers/manifest.json` is also re-checked with `cache: no-store`, so no
hard reload is needed.

## Stage setup

- Paper backdrop (`#F7F2E8`) with 6 % ink vignette, 3 % ink world-space dot grid,
  soft floor band (`#EFE7D8`) — no horizon line.
- Ground plane lit by a warm key `#FFE3C2` (0.9) from the upper-right + ambient
  `#F7F2E8` (0.35). The character receives none of it.
- SDF contact shadow under the feet, 12 % ink, soft, offset lower-left to agree
  with the key light.

## What to check during manual inspection

1. **Registration** — no seam/offset between parts at rest; the eye sits in the
   skull, the wing overlaps the body cleanly.
2. **Depth order** — tail behind body, eye above head, brow above eye, pencil in
   front of wing; toggle exploded view to read the whole stack.
3. **No z-fighting** at the ±8° / ±4° extremes; no parallax gaps between layers.
4. **Contact** — the shadow stays attached at the feet and on the lower-left
   side at every orbit angle.
5. **Palette** — character colors identical to the source PNGs (unlit); only
   the stage is lit.
6. **Edges** — no dark halos or hard alpha cut-outs on the outlines.
7. **Idle loop** — the 4 s bob/breath has no seam; reduced motion is fully static.
8. **Performance** — 60 fps at DPR ≤ 2, one `requestAnimationFrame`, loop paused
   when the tab is hidden.

## What the 2D track must respect

- Write the manifest to `layers/manifest.json`; layer PNGs live next to it
  (`layers/<file>`), bare filenames preferred.
- Every PNG: transparent, registered to the same 1200 × 1600 master grid, at 2×.
- `z` is a number 0..1, strictly back-to-front; `decor` should be the highest.
- Keep the feet on the anchor point; no baked background, ground line or
  cast shadow (the stage owns those).
