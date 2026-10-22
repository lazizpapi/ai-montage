"""python strip.py NAME T0 T1 [cols] [step] [width] -> ref_strips/NAME.jpg : every `step`-th frame (25 fps) in [T0,T1], labelled."""
import os
import subprocess
import sys

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "..", "..", "22_daqiqada_ChatGPT'ni_PRO_darajada_oʻrganasiz_online_video_cutter.mp4")
name, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 6
step = int(sys.argv[5]) if len(sys.argv) > 5 else 1
W = int(sys.argv[6]) if len(sys.argv) > 6 else 400
H, FPS = W * 9 // 16, 25
cmd = [imageio_ffmpeg.get_ffmpeg_exe(), "-loglevel", "error", "-ss", f"{t0:.3f}", "-i", SRC, "-t", f"{t1 - t0:.3f}",
       "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
raw = subprocess.run(cmd, capture_output=True, check=True).stdout
n = len(raw) // (W * H * 3)
frames = np.frombuffer(raw[:n * W * H * 3], np.uint8).reshape(n, H, W, 3)[::step]
n = len(frames)
rows = (n + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * H), "black")
font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", max(12, W // 25))
for i, fr in enumerate(frames):
    im = Image.fromarray(fr)
    d = ImageDraw.Draw(im)
    t = t0 + i * step / FPS
    d.rectangle([0, 0, W * 0.3, W // 20], fill="black")
    d.text((3, 1), f"{int(t // 60)}:{t % 60:05.2f}", fill="yellow", font=font)
    sheet.paste(im, ((i % cols) * W, (i // cols) * H))
os.makedirs(os.path.join(ROOT, "ref_strips"), exist_ok=True)
sheet.save(os.path.join(ROOT, "ref_strips", name + ".jpg"), quality=82)
print(name, n, "frames")
