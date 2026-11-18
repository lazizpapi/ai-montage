"""stills from the three shorts for the wall behind them: small, soft and dark, so the three in front stay the picture"""
import os
import subprocess

import imageio_ffmpeg
from PIL import Image, ImageEnhance, ImageFilter

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
FF = imageio_ffmpeg.get_ffmpeg_exe()
n = 0
for name in ("mid", "left", "right"):
    for t in (1, 6, 12, 18, 25, 33, 41):
        tmp = f"{SP}/assets/_t.png"
        subprocess.run([FF, "-v", "error", "-y", "-ss", str(t), "-i", f"{ROOT}/sources/clvid/shorts/{name}.mp4", "-frames:v", "1", "-vf", "scale=340:604", tmp], check=True)
        im = Image.open(tmp).convert("RGB").filter(ImageFilter.GaussianBlur(2.2))
        ImageEnhance.Brightness(im).enhance(0.36).save(f"{SP}/assets/wall_{n:02d}.png")
        n += 1
os.remove(tmp)
print(n, "stills")
