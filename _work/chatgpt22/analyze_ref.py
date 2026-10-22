"""Frame-difference activity + 4x4 contact sheets from the 2 fps thumbnails in ref/.
Frame n (1-based) is at t = (n-1)/2 s."""
import glob
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
files = sorted(glob.glob(os.path.join(ROOT, "ref", "f_*.jpg")))
imgs = [np.asarray(Image.open(f).convert("L"), dtype=np.float32) for f in files]

diff = [0.0] + [float(np.abs(imgs[i] - imgs[i - 1]).mean()) for i in range(1, len(imgs))]


def ts(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


with open(os.path.join(ROOT, "ref_activity.txt"), "w") as f:
    for i, d in enumerate(diff):
        t = i / 2
        f.write(f"{ts(t)}  {d:6.2f}  {'#' * int(min(d, 60))}\n")

sheets = os.path.join(ROOT, "ref_sheets")
os.makedirs(sheets, exist_ok=True)
try:
    font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 22)
except OSError:
    font = ImageFont.load_default()
tw, th = Image.open(files[0]).size
for s in range(0, len(files), 16):
    sheet = Image.new("RGB", (tw * 4, th * 4), "black")
    for k, f in enumerate(files[s:s + 16]):
        im = Image.open(f).convert("RGB")
        d = ImageDraw.Draw(im)
        t = (s + k) / 2
        label = f"{ts(t)}  d={diff[s + k]:.1f}"
        d.rectangle([0, 0, 190, 28], fill="black")
        d.text((5, 3), label, fill="yellow", font=font)
        sheet.paste(im, ((k % 4) * tw, (k // 4) * th))
    sheet.save(os.path.join(sheets, f"sheet_{s // 16:02d}_{ts(s / 2).replace(':', 'm')}.jpg"), quality=85)
print(len(files), "frames;", "sheets in", sheets)
