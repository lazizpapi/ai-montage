"""python prep.py -> assets/claude.png, assets/telegram.png (cropped to alpha bbox, holes fixed)."""
import os
from collections import deque

import numpy as np
from PIL import Image

ROOT = "/Users/smartbook/Documents/ai-montage"
OUT = os.path.join(ROOT, "_work/1.2/assets")
os.makedirs(OUT, exist_ok=True)


def crop(im):
    a = np.array(im)[..., 3]
    ys, xs = np.nonzero(a > 8)
    return im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))


def fill_holes(im):
    """Background removal made the white starburst transparent: flood-fill transparency from the border,
    and make every transparent pixel the fill can't reach opaque white."""
    px = np.array(im)
    a = px[..., 3]
    h, w = a.shape
    clear = a < 128
    seen = np.zeros_like(clear)
    q = deque((y, x) for y in range(h) for x in (0, w - 1) if clear[y, x])
    q.extend((y, x) for x in range(w) for y in (0, h - 1) if clear[y, x])
    for y, x in q:
        seen[y, x] = True
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w and clear[ny, nx] and not seen[ny, nx]:
                seen[ny, nx] = True
                q.append((ny, nx))
    hole = ~seen & (a < 255)
    # blend semi-transparent edge pixels onto white so the starburst edge stays anti-aliased
    al = a[hole].astype(np.float32)[:, None] / 255
    px[hole, :3] = (px[hole, :3] * al + 255 * (1 - al)).astype(np.uint8)
    px[hole, 3] = 255
    print("filled", int(hole.sum()), "px")
    return Image.fromarray(px)


claude = crop(fill_holes(Image.open(os.path.join(ROOT, "cladue-logo-removebg-preview.png")).convert("RGBA")))
claude.save(os.path.join(OUT, "claude.png"))
tg = crop(Image.open(os.path.join(ROOT, "telegram.png")).convert("RGBA"))
tg.save(os.path.join(OUT, "telegram.png"))
print("claude", claude.size, "telegram", tg.size)
