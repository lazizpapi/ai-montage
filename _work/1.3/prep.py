"""python prep.py -> assets/ for 1.3 (all sprites cropped to their alpha bbox).

- paper.png: the blue crumpled paper made by _work/1.1b/prep.py (copied, so the series shares one paper)
- claude.png, telegram.png: made by _work/1.2/prep.py (Claude starburst hole filled), copied
- chatgpt.png: chatgpt-logo-removebg-preview.png cropped to its alpha bbox
- key.png, card.png: the user's Flaticon icons (key-flaticon.png, card-flaticon.png in the project root), cropped
"""
import os
import shutil

import numpy as np
from PIL import Image

ROOT = "/Users/smartbook/Documents/ai-montage"
OUT = os.path.join(ROOT, "_work/1.3/assets")
os.makedirs(OUT, exist_ok=True)


def crop(im):
    a = np.array(im)[..., 3]
    ys, xs = np.nonzero(a > 8)
    return im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))


shutil.copy(os.path.join(ROOT, "_work/1.1b/assets/paper.png"), os.path.join(OUT, "paper.png"))
for n in ("claude.png", "telegram.png"):
    shutil.copy(os.path.join(ROOT, "_work/1.2/assets", n), os.path.join(OUT, n))
gpt = crop(Image.open(os.path.join(ROOT, "chatgpt-logo-removebg-preview.png")).convert("RGBA"))
gpt.save(os.path.join(OUT, "chatgpt.png"))
for src, dst in (("key-flaticon.png", "key.png"), ("card-flaticon.png", "card.png")):
    crop(Image.open(os.path.join(ROOT, src)).convert("RGBA")).save(os.path.join(OUT, dst))
for n in sorted(os.listdir(OUT)):
    print(n, Image.open(os.path.join(OUT, n)).size)
