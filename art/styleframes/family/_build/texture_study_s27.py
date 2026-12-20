#!/usr/bin/env python3
"""texture_study_s27.py -- ONE cloveric medium module (grainbook) applied as a texture
study over the s27 focal crop. It never replaces the SVG source: the output is a
comparison image in _qa/ only.

Method: quantize the rendered crop to 7 flat shapes (the way the frame is read as
masses), then repaint each shape in GrainBook with its dry, chalky brush, using the
module's nearest paint colour and a brush direction taken from each shape's own
principal axis. Compare beside the untouched render.
"""

import os, sys
import numpy as np
from PIL import Image

ROOT = "/home/wizz/youtube-monetize"
sys.path.insert(0, os.path.join(ROOT, "external_tools/claude-drawing-skill/lib"))
from grainbook import GrainBook, Region

FAM = os.path.join(ROOT, "projects/NONO/pilot/art/styleframes/family")
src = Image.open(os.path.join(FAM, "fam_D_s27.png")).convert("RGB")
CROP = (1240, 600, 1840, 1060)  # friends + gate + ball, the focal area
im = src.crop(CROP)
W, H = im.size

# --- read the crop as 7 flat masses (median cut) ---
q = im.quantize(colors=7, method=Image.MEDIANCUT, dither=Image.NONE)
pal = np.array(q.getpalette()[: 7 * 3], dtype=np.uint8).reshape(7, 3)
idx = np.array(q, dtype=np.uint8)


# keep the frame's own colours so the study isolates the TEXTURE, not a palette swap
cluster_paint = {i: '#%02x%02x%02x' % tuple(int(v) for v in pal[i]) for i in range(7)}

# --- paint order: big masses first, details last ---
areas = [(int((idx == i).sum()), i) for i in range(7)]
areas.sort(reverse=True)

g = GrainBook(W, H, seed=27, keep_stages=False)
for area, i in areas:
    if area < 60:
        continue
    ys, xs = np.where(idx == i)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    mask = np.zeros((y1 - y0, x1 - x0), np.float32)
    mask[ys - y0, xs - x0] = 1.0
    # brush direction from the shape's principal axis
    if len(xs) > 2:
        cov = np.cov(np.vstack([xs, ys]).astype(float))
        evals, evecs = np.linalg.eigh(cov)
        vx, vy = evecs[:, int(np.argmax(evals))]
        ang = float(np.degrees(np.arctan2(vy, vx)))
    else:
        ang = 0.0
    g.fill(
        g.region(y0, x0, mask)
        if hasattr(g, "region")
        else __import__("grainbook").Region(y0, x0, mask),
        cluster_paint[i],
        angle=ang,
        streak=0.32,
        grain=1.0,
        dry=0.32,
        edge=1.4,
        dry_px=10 * g.k,
    )

tmp = "/tmp/opencode/s27/grainbook_study.jpg"
os.makedirs(os.path.dirname(tmp), exist_ok=True)
g.save(tmp, quality=95)
rep = Image.open(tmp).convert("RGB")

# --- comparison sheet: original crop above, grainbook repaint below ---
sheet = Image.new("RGB", (W, H * 2 + 12), (42, 33, 26))
sheet.paste(im, (0, 0))
sheet.paste(rep, (0, H + 12))
out = os.path.join(FAM, "_qa/s27_texture_study_grainbook.png")
sheet.save(out)
print("wrote", out)
