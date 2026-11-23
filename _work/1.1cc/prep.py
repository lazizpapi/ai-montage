"""1.1 (claude-course) prep: fonts, logos and Lucide icons into this folder.
python prep.py
- Premiere Pro: the user's file (logos/premiere-pro.webp, 2000x1950, real alpha), cropped to its alpha box, 1024 px.
- Meta: cldinst1's cut-out infinity mark. YouTube: logos/youtube.png (real alpha) cropped.
- The Computer Use settings screenshot (creatives/computer-use-settings.png) is a layout reference only: rebuilt in render.py."""
import glob
import os
import shutil

import numpy as np
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
ROOT = os.path.dirname(WORK)
for d in ("fonts", "assets", "src/lucide", "prev"):
    os.makedirs(f"{SP}/{d}", exist_ok=True)

for f in glob.glob(f"{WORK}/clusag5/fonts/*.ttf"):
    shutil.copy(f, f"{SP}/fonts/")
shutil.copy(f"{WORK}/clusag5/assets/claude.png", f"{SP}/assets/claude.png")


def crop_alpha(src, dst, size=1024, pad=6):
    im = Image.open(src).convert("RGBA")
    a = np.asarray(im)[..., 3]
    ys, xs = np.where(a > 8)
    im = im.crop((max(0, xs.min() - pad), max(0, ys.min() - pad), min(im.width, xs.max() + pad + 1), min(im.height, ys.max() + pad + 1)))
    k = size / max(im.size)
    if k < 1:
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    im.save(dst)
    print(os.path.basename(dst), im.size)


crop_alpha(f"{ROOT}/logos/premiere-pro.webp", f"{SP}/assets/premiere.png")
crop_alpha(f"{WORK}/cldinst1/assets/meta_logo.png", f"{SP}/assets/meta.png")
crop_alpha(f"{ROOT}/logos/youtube.png", f"{SP}/assets/youtube.png")

NEED = ["user", "monitor", "folder", "file-text", "camera", "bot", "wrench", "scissors", "target", "palette", "table",
        "square-terminal", "mouse-pointer-2", "layout-template", "check", "x", "search", "send", "plus", "pencil",
        "message-square-text", "sparkles", "calendar", "image", "settings-2", "book-open"]
for n in NEED:
    hits = glob.glob(f"{WORK}/*/src/lucide/{n}.svg")
    if not hits:
        print("missing icon", n)
        continue
    shutil.copy(hits[0], f"{SP}/src/lucide/{n}.svg")
print(len(os.listdir(f"{SP}/src/lucide")), "icons")
