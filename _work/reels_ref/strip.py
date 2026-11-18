"""python strip.py N NAME T0 T1 [cols] [step] [width] [--crop x0,y0,x1,y1]
Every `step`-th frame (30 fps) of reel N in [T0, T1], labelled with time and frame number -> strips/N_NAME.jpg.
With --crop (source pixels, 720x1280) the crop is shown instead of the whole frame, `width` px wide."""
import os
import subprocess
import sys

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = "/Users/smartbook/Documents/ai-montage"
SRC = os.path.join(ROOT, "sources", "REELS", "Guidline-source")
HERE = os.path.dirname(os.path.abspath(__file__))
FPS, SW, SH = 30, 720, 1280

args = sys.argv[1:]
crop = None
if "--crop" in args:
    k = args.index("--crop")
    crop = [int(v) for v in args[k + 1].split(",")]
    del args[k:k + 2]
n, name, t0, t1 = int(args[0]), args[1], float(args[2]), float(args[3])
cols = int(args[4]) if len(args) > 4 else 8
step = int(args[5]) if len(args) > 5 else 1
W = int(args[6]) if len(args) > 6 else 200
f0, f1 = int(round(t0 * FPS)), int(round(t1 * FPS))
vf = f"select=between(n\\,{f0}\\,{f1})"
if crop:
    cw, ch = crop[2] - crop[0], crop[3] - crop[1]
    vf += f",crop={cw}:{ch}:{crop[0]}:{crop[1]}"
else:
    cw, ch = SW, SH
H = int(round(W * ch / cw))
vf += f",scale={W}:{H}:flags=lanczos"
cmd = [FF := imageio_ffmpeg.get_ffmpeg_exe(), "-loglevel", "error", "-i", os.path.join(SRC, f"{n}.mp4"),
       "-vf", vf, "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
raw = subprocess.run(cmd, capture_output=True, check=True).stdout
k = len(raw) // (W * H * 3)
frames = np.frombuffer(raw[:k * W * H * 3], np.uint8).reshape(k, H, W, 3)[::step]
rows = (len(frames) + cols - 1) // cols
sheet = Image.new("RGB", (cols * (W + 3), rows * (H + 3)), (40, 40, 40))
font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", max(11, W // 15))
for i, fr in enumerate(frames):
    im = Image.fromarray(fr)
    d = ImageDraw.Draw(im)
    fi = f0 + i * step
    d.rectangle([0, 0, W * 0.62, W // 12 + 2], fill="black")
    d.text((3, 1), f"{fi / FPS:.2f}s f{fi}", fill="yellow", font=font)
    sheet.paste(im, ((i % cols) * (W + 3), (i // cols) * (H + 3)))
os.makedirs(os.path.join(HERE, "strips"), exist_ok=True)
out = os.path.join(HERE, "strips", f"{n}_{name}.jpg")
sheet.save(out, quality=85)
print(out, len(frames), "frames", sheet.size)
