#!/usr/bin/env python3
"""QA crops for the scratch test sheet."""

import os
import sys
from PIL import Image

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.join(BASE, "02_nono_scratch_test_v1.png")
out = os.path.join(BASE, "_qa") + os.sep
os.makedirs(out, exist_ok=True)
crops = {
    "scratch_front_head": (150, 250, 420, 330),
    "scratch_front_feet": (180, 700, 340, 180),
}
if len(sys.argv) > 1 and sys.argv[1] == "all":
    crops["scratch_front_full"] = (60, 180, 460, 680)
im = Image.open(src)
for name, (x, y, w, h) in crops.items():
    im.crop((x, y, x + w, y + h)).save(out + name + ".png")
    print(out + name + ".png")
