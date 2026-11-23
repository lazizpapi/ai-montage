"""2cld prep: fonts, Claude's tile + its spark alone, the Google G rasterized, Lucide icons into this folder.
python prep.py"""
import glob
import os
import shutil

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
ROOT = os.path.dirname(WORK)

# fonts: the clusag set (Inter, Inter Display, Source Serif 4, Roboto)
for f in glob.glob(f"{WORK}/clusag5/fonts/*.ttf"):
    shutil.copy(f, f"{SP}/fonts/")

# Claude's fixed tile (clusag) and the squircle
shutil.copy(f"{WORK}/clusag5/assets/claude.png", f"{SP}/assets/claude.png")
shutil.copy(f"{WORK}/cl1/assets/ic_claude.png", f"{SP}/assets/ic_claude.png")

# the spark alone, in Claude orange (the "You're incognito" heading in the user's screenshot, src/claude_incognito.png):
# the white starburst of the tile -> x4 bicubic -> a narrow threshold -> 2x box down = a sharp alpha mask
im = np.asarray(Image.open(f"{SP}/assets/claude.png").convert("RGBA")).astype(np.float32)
white = np.clip((im[..., :3].min(-1) - 150) / 90, 0, 1) * (im[..., 3] / 255)
h, w = white.shape
big = np.asarray(Image.fromarray((white * 255).astype(np.uint8)).resize((w * 4, h * 4), Image.BICUBIC)).astype(np.float32) / 255
m = np.clip((big - 0.5) / 0.1 + 0.5, 0, 1)
m = m[: (h * 4) // 2 * 2, : (w * 4) // 2 * 2]
m = m.reshape(m.shape[0] // 2, 2, m.shape[1] // 2, 2).mean((1, 3))
ys, xs = np.where(m > 0.01)
pad = 8
m = m[ys.min() - pad:ys.max() + pad, xs.min() - pad:xs.max() + pad]
rgba = np.zeros(m.shape + (4,), np.uint8)
rgba[..., :3] = (217, 119, 87)
rgba[..., 3] = (m * 255 + 0.5).astype(np.uint8)
Image.fromarray(rgba).save(f"{SP}/assets/spark.png")
print("spark", rgba.shape)

# the Google G (logos/google-g.svg) rasterized at 1024 px
svg = open(f"{ROOT}/logos/google-g.svg", encoding="utf-8").read()
data = skia.Data.MakeWithCopy(svg.encode())
stream = skia.MemoryStream(data)
dom = skia.SVGDOM.MakeFromStream(stream)
S = 1024
arr = np.zeros((S, S, 4), np.uint8)
surf = skia.Surface(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
cv = surf.getCanvas()
cv.scale(S / 48, S / 48)
dom.setContainerSize(skia.Size(48, 48))
dom.render(cv)
surf.flushAndSubmit()
img = surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
Image.fromarray(img).save(f"{SP}/assets/google.png")
print("google", img.shape, img[..., 3].max())

# Lucide icons used here, copied from whichever pipeline already has them
NEED = ["search", "globe", "pencil", "lock", "plus", "chevron-down", "check", "x", "user", "message-circle", "layout-template"]
for n in NEED:
    hits = glob.glob(f"{WORK}/*/src/lucide/{n}.svg")
    if not hits:
        print("missing icon", n)
        continue
    shutil.copy(hits[0], f"{SP}/src/lucide/{n}.svg")
print(len(os.listdir(f"{SP}/src/lucide")), "icons")
