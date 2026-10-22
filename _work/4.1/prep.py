"""Extract YouTube UI icons + avatar from the reference screenshots as hi-res masks.

Reference px ("u") = 2x retina CSS px. Masks are saved at UP x that resolution so they
stay crisp when drawn at up to ~1.8 frame px per u.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = "/Users/smartbook/Documents/ai-montage"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)
UP = 4

subs = np.array(Image.open(f"{ROOT}/yt-subs-section.png").convert("RGB")).astype(np.float32)
main = np.array(Image.open(f"{ROOT}/yt-main-section.png").convert("RGB")).astype(np.float32)

INK = 15.0  # #0f0f0f


def icon_mask(src, box, pad=5):
    """box = ink bbox (x0, y0, x1, y1) inclusive, in reference px."""
    x0, y0, x1, y1 = box
    x0 -= pad; y0 -= pad; x1 += pad + 1; y1 += pad + 1
    crop = src[y0:y1, x0:x1].mean(-1)
    border = np.concatenate([crop[0], crop[-1], crop[:, 0], crop[:, -1]])
    bg = float(np.median(border))
    a = np.clip((bg - crop) / (bg - INK), 0, 1)
    # upsample smoothly, then re-sharpen the edge around the 0.5 iso-line
    im = Image.fromarray((a * 255).astype(np.uint8), "L")
    im = im.resize((im.width * UP, im.height * UP), Image.LANCZOS)
    im = im.filter(ImageFilter.GaussianBlur(UP * 0.35))
    a = np.asarray(im).astype(np.float32) / 255
    a = np.clip((a - 0.5) * 2.6 + 0.5, 0, 1)
    return a


def save_mask(name, a, rgb=(15, 15, 15)):
    h, w = a.shape
    rgba = np.zeros((h, w, 4), np.uint8)
    rgba[..., 0], rgba[..., 1], rgba[..., 2] = rgb
    rgba[..., 3] = (a * 255).round().astype(np.uint8)
    Image.fromarray(rgba, "RGBA").save(f"{OUT}/{name}.png")
    return rgba


def fill_interior(a):
    """Fill the enclosed area of an outline icon (for the 'liked' thumb)."""
    solid = (a > 0.45).astype(np.uint8) * 255
    im = Image.fromarray(solid).copy()
    ImageDraw.floodfill(im, (0, 0), 128)
    m = np.asarray(im)
    interior = (m == 0).astype(np.uint8) * 255
    # grow the interior slightly under the stroke so no seam shows, soften edge
    it = Image.fromarray(interior, "L").filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.0))
    it = np.asarray(it).astype(np.float32) / 255
    return np.maximum(a, it)


icons = {
    # name: (source, ink bbox)
    "like":    (subs, (1016, 45, 1054, 86)),
    "dislike": (subs, (1173, 47, 1211, 88)),
    "bell":    (main, (529, 1287, 564, 1330)),
    "chevron": (main, (605, 1302, 632, 1317)),
    "share":   (main, (1308, 1294, 1350, 1332)),
    "more":    (main, (2000, 1309, 2031, 1316)),
}
meta = {}
for name, (src, box) in icons.items():
    a = icon_mask(src, box)
    save_mask(name, a)
    meta[name] = dict(box=box, pad=5, size=a.shape[::-1])
    if name == "like":
        save_mask("like_filled", fill_interior(a))

# avatar: circle at x 10..89, y 21..100 in the subs image
av = Image.open(f"{ROOT}/yt-subs-section.png").convert("RGB").crop((10, 21, 90, 101))
big = av.resize((80 * UP, 80 * UP), Image.LANCZOS)
mask = Image.new("L", (80 * UP * 4, 80 * UP * 4), 0)
r = 39.3 * UP * 4
c = 40 * UP * 4
ImageDraw.Draw(mask).ellipse((c - r, c - r, c + r, c + r), fill=255)
mask = mask.resize(big.size, Image.LANCZOS)
big.putalpha(mask)
big.save(f"{OUT}/avatar.png")

import json
with open(f"{OUT}/meta.json", "w") as f:
    json.dump(meta, f, indent=1)

# contact sheet of the masks on light grey
names = list(icons) + ["like_filled", "avatar"]
tiles = [Image.open(f"{OUT}/{n}.png") for n in names]
H = max(t.height for t in tiles) + 20
W = sum(t.width + 20 for t in tiles) + 20
sheet = Image.new("RGBA", (W, H), (242, 242, 242, 255))
x = 20
for t in tiles:
    sheet.alpha_composite(t, (x, 10))
    x += t.width + 20
sheet.convert("RGB").save(f"{OUT}/_sheet.png")
print("ok", {n: Image.open(f"{OUT}/{n}.png").size for n in names})
