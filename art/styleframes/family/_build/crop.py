#!/usr/bin/env python3
"""crop.py IN OUT x y w h [scale]  -- region crop for QA evidence (never resamples the source)."""

import sys
from PIL import Image

src, out, x, y, w, h = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7])
scale = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
im = Image.open(src).convert("RGB").crop((x, y, x + w, y + h))
if scale != 1.0:
    im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
im.save(out)
print(out, im.size)
