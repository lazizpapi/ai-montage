"""Full-resolution stills, side by side, for reading type, borders and crops.

python still.py N NAME t1 t2 ... [--scale S] [--crop x0,y0,x1,y1]
  t     seconds (exact frame = round(t*30))
  crop  in source pixels (720x1280); the crop is scaled by S
  -> stills/N_NAME.jpg
"""
import os
import subprocess
import sys

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = "/Users/smartbook/Documents/ai-montage"
SRC = os.path.join(ROOT, "sources", "REELS", "Guidline-source")
HERE = os.path.dirname(os.path.abspath(__file__))
FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H, FPS = 720, 1280, 30


def frame(n, t):
    i = int(round(t * FPS))
    cmd = [FF, "-loglevel", "error", "-i", os.path.join(SRC, f"{n}.mp4"),
           "-vf", f"select=eq(n\\,{i})", "-vsync", "0", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw[:W * H * 3], np.uint8).reshape(H, W, 3)


def main():
    args = sys.argv[1:]
    scale, crop = 0.75, None
    if "--scale" in args:
        k = args.index("--scale")
        scale = float(args[k + 1])
        del args[k:k + 2]
    if "--crop" in args:
        k = args.index("--crop")
        crop = [int(v) for v in args[k + 1].split(",")]
        del args[k:k + 2]
    n, name, times = int(args[0]), args[1], [float(v) for v in args[2:]]
    font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 20)
    ims = []
    for t in times:
        fr = frame(n, t)
        if crop:
            fr = fr[crop[1]:crop[3], crop[0]:crop[2]]
        im = Image.fromarray(fr)
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 120, 26], fill="black")
        d.text((4, 3), f"{int(t // 60)}:{t % 60:05.2f}", fill="yellow", font=font)
        ims.append(im)
    sheet = Image.new("RGB", (sum(i.width for i in ims) + 6 * (len(ims) - 1), max(i.height for i in ims)), (40, 40, 40))
    x = 0
    for im in ims:
        sheet.paste(im, (x, 0))
        x += im.width + 6
    os.makedirs(os.path.join(HERE, "stills"), exist_ok=True)
    out = os.path.join(HERE, "stills", f"{n}_{name}.jpg")
    sheet.save(out, quality=92)
    print(out, sheet.size)


if __name__ == "__main__":
    main()
