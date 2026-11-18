"""90sec prep: icons upscaled for 4K, stage backgrounds baked with grain.

python prep.py           # icons + stages
python prep.py icons     # just the icons
python prep.py stages    # just the stages
"""
import glob
import os
import sys

import numpy as np
from PIL import Image, ImageFilter

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
W, H = 3840, 2160

# stage colours: the light base and one per letter (the same colours the letters use everywhere)
STAGES = {
    "light": ((244, 243, 239), (250, 249, 246)),
    "R": ((240, 94, 64), (247, 112, 82)),
    "K": ((244, 172, 36), (249, 188, 64)),
    "I": ((24, 164, 138), (36, 180, 154)),
    "F": ((58, 104, 230), (78, 124, 240)),
}


def icons():
    """Fluent 3D emoji are 256 px: crop to their alpha box and upscale x2 (Lanczos + a light unsharp) so they hold at 400-600 px.
    The user's own Apple-style icons (coffee, camera) are big already and are only cropped."""
    os.makedirs(f"{SP}/assets/ic", exist_ok=True)
    for f in sorted(glob.glob(f"{SP}/src/fluent/*.png")):
        name = os.path.basename(f).replace("_3d_default", "").replace("_3d", "")
        im = Image.open(f).convert("RGBA")
        im = im.crop(im.getbbox())
        big = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
        rgb = big.convert("RGB").filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
        big = Image.merge("RGBA", (*rgb.split(), big.split()[3]))
        big.save(f"{SP}/assets/ic/{name}")
    for f in ("emojis/coffee.png", "emojis/camera.png"):
        im = Image.open(f"{ROOT}/{f}").convert("RGBA")
        im.crop(im.getbbox()).save(f"{SP}/assets/ic/{os.path.basename(f)}")
    print("icons:", len(os.listdir(f"{SP}/assets/ic")))


def stages():
    """flat colour, a soft radial lift top-left of centre, fine static grain"""
    os.makedirs(f"{SP}/assets/stage", exist_ok=True)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - 1500) ** 2 + (yy - 700) ** 2) / 2600
    k = np.clip(1 - d, 0, 1) ** 1.6
    rng = np.random.default_rng(7)
    for name, (base, lift) in STAGES.items():
        base, lift = np.array(base, np.float32), np.array(lift, np.float32)
        img = base[None, None] + (lift - base)[None, None] * k[:, :, None]
        g = rng.normal(0, 1, (H, W)).astype(np.float32) * (2.2 if name == "light" else 2.6)
        img = np.clip(img + g[:, :, None], 0, 255).astype(np.uint8)
        Image.fromarray(img).save(f"{SP}/assets/stage/{name}.png")
        print("stage", name)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("all", "icons"):
        icons()
    if what in ("all", "stages"):
        stages()
