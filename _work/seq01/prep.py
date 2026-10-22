"""seq01 asset prep. Copies (never imports) from earlier jobs, so this folder stands alone.

- fonts/: Urbanist 700/800/900 and Roboto 400/500/700, from 1.1b.
- assets/bg_paper.png: the user's blue crumpled paper (same photo as 1.1b), rotated to landscape, 2400x1350, fine grain.
- assets/brain.png, assets/robot.png: the user's art, cropped to the alpha box (no outline, no tile).
- assets/telegram.png: 1.2's prepared Telegram logo.
- assets/p_<name>.png: 1.1b's character art for the B05 senders (dasturchi, smm, biznes), already cropped there.
"""
import os
import shutil

import numpy as np
from PIL import Image, ImageFilter

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
ROOT = os.path.dirname(WORK)
A, SRC, FONTS = f"{SP}/assets", f"{SP}/src", f"{SP}/fonts"
os.makedirs(A, exist_ok=True)
os.makedirs(FONTS, exist_ok=True)
rng = np.random.default_rng(5)

for f in ("Urbanist-700.ttf", "Urbanist-800.ttf", "Urbanist-900.ttf", "Roboto-Regular.ttf", "Roboto-Medium.ttf", "Roboto-Bold.ttf"):
    shutil.copy(f"{WORK}/1.1b/fonts/{f}", f"{FONTS}/{f}")

# ---------------------------------------------------------------- background (as 1.1b's prep_broll.py)
bg = Image.open(f"{SRC}/bg_paper_portrait.png").convert("RGB").transpose(Image.ROTATE_90)
bg = bg.resize((2400, 1350), Image.LANCZOS)
arr = np.asarray(bg).astype(np.float32)
g = rng.normal(0, 1, arr.shape[:2]).astype(np.float32)
g = np.asarray(Image.fromarray(((g * 40) + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) - 128
arr += (g / 40 * 3.0)[..., None]
Image.fromarray(arr.clip(0, 255).astype(np.uint8)).save(f"{A}/bg_paper.png")


# ---------------------------------------------------------------- sprites
def crop(src, out):
    img = Image.open(src).convert("RGBA")
    img = img.crop(img.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox())
    img.save(out)
    return img.size


print("brain", crop(f"{SRC}/brain.png", f"{A}/brain.png"))
print("robot", crop(f"{SRC}/robot.png", f"{A}/robot.png"))
print("telegram", crop(f"{WORK}/1.2/assets/telegram.png", f"{A}/telegram.png"))
for name in ("dasturchi", "smm", "biznes"):
    print(name, crop(f"{WORK}/1.1b/assets/st_{name}.png", f"{A}/p_{name}.png"))
