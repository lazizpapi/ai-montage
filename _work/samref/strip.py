"""python strip.py NAME T0 T1 [cols] [step] [width] [--crop x0,y0,x1,y1]
Every `step`-th frame (30 fps) in [T0, T1], labelled with time and frame number -> strips/NAME.jpg.
With --crop (source pixels, 1920x1080) the crop is shown instead of the whole frame, `width` px wide.

python strip.py NAME --at t1 t2 t3 ... [cols] [width]   -> the listed times only (stills grid)"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "education", "1edu.mp4")
FPS, SW, SH = 30, 1920, 1080
FONT = "C:/Windows/Fonts/arialbd.ttf"


def grab(t0, t1, W, H, crop):
    """Frames f0..f1 (fast seek to ~t0-1 s, then exact select)."""
    f0, f1 = int(round(t0 * FPS)), int(round(t1 * FPS))
    ss = max(0.0, f0 / FPS - 1.0)
    off = int(round(ss * FPS))
    vf = f"select=between(n\\,{f0 - off}\\,{f1 - off})"
    if crop:
        vf += f",crop={crop[2] - crop[0]}:{crop[3] - crop[1]}:{crop[0]}:{crop[1]}"
    vf += f",scale={W}:{H}:flags=lanczos"
    cmd = ["ffmpeg", "-loglevel", "error", "-ss", f"{ss:.4f}", "-i", SRC, "-vf", vf, "-fps_mode", "passthrough",
           "-frames:v", str(f1 - f0 + 1), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    k = len(raw) // (W * H * 3)
    return np.frombuffer(raw[:k * W * H * 3], np.uint8).reshape(k, H, W, 3), f0


def main():
    args = sys.argv[1:]
    crop = None
    if "--crop" in args:
        k = args.index("--crop")
        crop = [int(v) for v in args[k + 1].split(",")]
        del args[k:k + 2]
    name = args[0]
    cw, ch = (crop[2] - crop[0], crop[3] - crop[1]) if crop else (SW, SH)
    items = []
    if args[1] == "--at":
        rest = args[2:]
        times = [float(v) for v in rest if "." in v]      # times always carry a decimal point
        ints = [int(v) for v in rest if "." not in v]
        cols = ints[0] if ints else 4
        W = ints[1] if len(ints) > 1 else 480
        H = int(round(W * ch / cw))
        for t in times:
            fr, f0 = grab(t, t, W, H, crop)
            if len(fr):
                items.append((f0, fr[0]))
    else:
        t0, t1 = float(args[1]), float(args[2])
        cols = int(args[3]) if len(args) > 3 else 8
        step = int(args[4]) if len(args) > 4 else 1
        W = int(args[5]) if len(args) > 5 else 240
        H = int(round(W * ch / cw))
        frames, f0 = grab(t0, t1, W, H, crop)
        items = [(f0 + i, fr) for i, fr in enumerate(frames)][::step]
    rows = (len(items) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (W + 3), rows * (H + 3)), (40, 40, 40))
    font = ImageFont.truetype(FONT, max(11, W // 18))
    for i, (fi, fr) in enumerate(items):
        im = Image.fromarray(fr)
        d = ImageDraw.Draw(im)
        t = fi / FPS
        d.rectangle([0, 0, W * 0.44, W // 15 + 3], fill="black")
        d.text((3, 1), f"{int(t // 60)}:{t % 60:05.2f} f{fi}", fill="yellow", font=font)
        sheet.paste(im, ((i % cols) * (W + 3), (i // cols) * (H + 3)))
    os.makedirs(os.path.join(HERE, "strips"), exist_ok=True)
    out = os.path.join(HERE, "strips", f"{name}.jpg")
    sheet.save(out, quality=86)
    print(out, len(items), "frames", sheet.size)


if __name__ == "__main__":
    main()
