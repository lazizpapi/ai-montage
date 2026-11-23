"""6cld prep: fonts, Claude's tile and Lucide icons into this folder; the user's Miro / Figma / Excalidraw logos made 4K-sharp.
python prep.py

The user's files (2026-11-18, saved as logos/miro.png, logos/figma.png, logos/excalidraw.png, creatives/claude-whiteboard-tile.png):
  miro.png        148 px RGB, the yellow app icon on white          -> ink/yellow masks x6 bicubic, narrow threshold, 2x box -> 444 px
  figma.png       148 px RGB, the mark cropped top and bottom       -> redrawn from Figma's 38x57 geometry in the file's own colours
  excalidraw.png  554 px RGB, the purple mark on white              -> purple coverage as alpha (its white strokes and hole see through)
  claude-whiteboard-tile.png  171x140 screenshot (dark UI)          -> rebuilt as vectors in render.py (wb_tile)
"""
import glob
import os
import shutil

import numpy as np
import skia
from PIL import Image, ImageFilter

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
ROOT = os.path.dirname(WORK)
for d in ("fonts", "assets", "src/lucide"):
    os.makedirs(f"{SP}/{d}", exist_ok=True)

# fonts: the clusag set (Inter, Inter Display, Source Serif 4, Roboto)
for f in glob.glob(f"{WORK}/clusag5/fonts/*.ttf"):
    shutil.copy(f, f"{SP}/fonts/")

# Claude: the fixed orange tile (clusag) and cl1's squircle
shutil.copy(f"{WORK}/clusag5/assets/claude.png", f"{SP}/assets/claude.png")
shutil.copy(f"{WORK}/cl1/assets/ic_claude.png", f"{SP}/assets/ic_claude.png")


def sharpen(mask, up=6, blur=0.0):
    """a soft 0..1 mask -> upscaled (+ a blur in source px, to iron out a small file's stair-steps), thresholded narrowly,
    boxed down 2x: straight anti-aliased edges at up/2 x the size"""
    h, w = mask.shape
    big = Image.fromarray((mask * 255).astype(np.uint8)).resize((w * up, h * up), Image.BICUBIC)
    if blur:
        big = big.filter(ImageFilter.GaussianBlur(blur * up))
    big = np.asarray(big).astype(np.float32) / 255
    m = np.clip((big - 0.5) / 0.08 + 0.5, 0, 1)
    return m.reshape(h * up // 2, 2, w * up // 2, 2).mean((1, 3))


def crop(rgba, pad=10):
    ys, xs = np.where(rgba[..., 3] > 2)
    return rgba[max(0, ys.min() - pad):ys.max() + pad + 1, max(0, xs.min() - pad):xs.max() + pad + 1]


# Miro: white -> yellow (255,221,51) -> ink (28,28,30). Blue channel = inside the icon; green channel = yellow vs ink.
M = np.asarray(Image.open(f"{ROOT}/logos/miro.png").convert("RGB")).astype(np.float32)
inside = sharpen(np.clip((255 - M[..., 2]) / (255 - 51), 0, 1), blur=0.9)
yel = sharpen(np.clip((M[..., 1] - 28) / (221 - 28), 0, 1), blur=0.9)
YEL, INKM = np.array([255, 221, 51], np.float32), np.array([28, 28, 30], np.float32)
rgb = INKM + (YEL - INKM) * yel[..., None]
rgba = np.dstack([rgb, inside * 255]).round().clip(0, 255).astype(np.uint8)
Image.fromarray(crop(rgba, 4)).save(f"{SP}/assets/miro.png")
print("miro", rgba.shape)

# Figma: the 38x57 mark at 1200 px tall (19 units = 400 px exactly, so the seams fall on whole pixels)
U = 1200 / 57
buf = np.zeros((1200, int(round(38 * U)), 4), np.uint8)
surf = skia.Surface(buf, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
c = surf.getCanvas()
SHAPES = [((242, 78, 30), [("c", 9.5, 9.5), ("r", 9.5, 0, 19, 19)]),       # the file's colours
          ((255, 114, 98), [("c", 28.5, 9.5), ("r", 19, 0, 28.5, 19)]),
          ((162, 89, 255), [("c", 9.5, 28.5), ("r", 9.5, 19, 19, 38)]),
          ((26, 188, 254), [("c", 28.5, 28.5)]),
          ((10, 207, 131), [("c", 9.5, 47.5), ("r", 9.5, 38, 19, 47.5)])]
for rgb_, parts in SHAPES:
    p = skia.Path()
    for part in parts:
        if part[0] == "c":
            p.addCircle(part[1] * U, part[2] * U, 9.5 * U)
        else:
            p.addRect(skia.Rect.MakeLTRB(part[1] * U, part[2] * U, part[3] * U, part[4] * U))
    p.setFillType(skia.PathFillType.kWinding)
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(*rgb_)))
del c, surf
al = buf[..., 3:4].astype(np.float32)
arr = buf.copy()
arr[..., :3] = np.where(al > 0, buf[..., :3] * 255.0 / np.maximum(al, 1), 0).round().clip(0, 255).astype(np.uint8)   # unpremultiply
Image.fromarray(crop(arr, 8)).save(f"{SP}/assets/figma.png")
print("figma", arr.shape)

# Excalidraw: purple (105,101,219) coverage on white -> alpha
E = np.asarray(Image.open(f"{ROOT}/logos/excalidraw.png").convert("RGB")).astype(np.float32)
a = np.clip((255 - E[..., 1]) / (255 - 101), 0, 1)
rgba = np.zeros(E.shape[:2] + (4,), np.uint8)
rgba[..., :3] = (105, 101, 219)
rgba[..., 3] = (a * 255 + 0.5).astype(np.uint8)
Image.fromarray(crop(rgba, 6)).save(f"{SP}/assets/excalidraw.png")
print("excalidraw", rgba.shape)

# Lucide icons used here, copied from whichever pipeline already has them
NEED = ["mouse-pointer-2", "pencil", "text", "arrow-right", "message-circle", "layout-template", "check", "sparkles", "image"]
for n in NEED:
    if os.path.exists(f"{SP}/src/lucide/{n}.svg"):
        continue
    hits = [h for h in glob.glob(f"{WORK}/*/src/lucide/{n}.svg") if os.path.dirname(os.path.dirname(os.path.dirname(h))) != SP]
    if not hits:
        print("missing icon", n)
        continue
    shutil.copy(hits[0], f"{SP}/src/lucide/{n}.svg")
print(len(os.listdir(f"{SP}/src/lucide")), "icons")
