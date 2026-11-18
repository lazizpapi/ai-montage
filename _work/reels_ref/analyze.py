"""Read a reference reel without watching it: cuts, activity and contact sheets.

python analyze.py N   (N = 1..5, the files in sources/REELS/Guidline-source/)
  -> N_activity.txt   every frame: mean abs luma diff vs the previous frame + colour-histogram distance
  -> N_cuts.txt       frames where the picture jumps (hard cuts, punch-ins, inserts)
  -> sheets/N_XX.jpg  2 fps contact sheets, 6x3 per sheet, labelled with time and diff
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
FPS = 30


def decode(path, w, h, vf_extra=""):
    vf = (vf_extra + "," if vf_extra else "") + f"scale={w}:{h}:flags=area"
    cmd = [FF, "-loglevel", "error", "-i", path, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    n = len(raw) // (w * h * 3)
    return np.frombuffer(raw[:n * w * h * 3], np.uint8).reshape(n, h, w, 3)


def hist(fr):
    q = (fr // 32).astype(np.int32)
    idx = q[..., 0] * 64 + q[..., 1] * 8 + q[..., 2]
    h = np.bincount(idx.ravel(), minlength=512).astype(np.float32)
    return h / h.sum()


def ts(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


def main(n):
    path = os.path.join(SRC, f"{n}.mp4")
    small = decode(path, 90, 160)
    g = small.astype(np.float32).mean(-1)
    d = np.zeros(len(g), np.float32)
    d[1:] = np.abs(g[1:] - g[:-1]).mean((1, 2))
    hs = np.stack([hist(f) for f in small])
    hd = np.zeros(len(g), np.float32)
    hd[1:] = np.abs(hs[1:] - hs[:-1]).sum(1)

    with open(os.path.join(HERE, f"{n}_activity.txt"), "w") as f:
        f.write("frame  time      luma_diff  hist_dist\n")
        for i in range(len(d)):
            f.write(f"{i:5d}  {ts(i / FPS)}  {d[i]:7.2f}  {hd[i]:6.3f}  {'#' * int(min(d[i], 60))}\n")

    # A cut: the frame differs far more than its neighbours do.
    cuts = []
    for i in range(1, len(d)):
        lo, hi = max(1, i - 6), min(len(d), i + 7)
        nb = np.concatenate([d[lo:i], d[i + 1:hi]])
        base = float(np.median(nb)) if len(nb) else 0.0
        if d[i] > max(6.0, 3.0 * base + 2.0) or hd[i] > 0.35:
            cuts.append((i, d[i], hd[i], base))
    with open(os.path.join(HERE, f"{n}_cuts.txt"), "w") as f:
        f.write(f"{len(g)} frames, {len(g) / FPS:.2f} s\nframe  time      luma  hist   nbr_median\n")
        for i, dv, hv, b in cuts:
            f.write(f"{i:5d}  {ts(i / FPS)}  {dv:6.2f}  {hv:5.3f}  {b:6.2f}\n")

    # 2 fps contact sheets
    tw, th = 216, 384
    thumbs = decode(path, tw, th, "fps=2")
    os.makedirs(os.path.join(HERE, "sheets"), exist_ok=True)
    font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 17)
    cols, rows = 6, 3
    per = cols * rows
    for s in range(0, len(thumbs), per):
        sheet = Image.new("RGB", (cols * tw + (cols - 1) * 4, rows * th + (rows - 1) * 4), (40, 40, 40))
        for k, fr in enumerate(thumbs[s:s + per]):
            im = Image.fromarray(fr)
            dr = ImageDraw.Draw(im)
            t = (s + k) / 2
            fi = min(len(d) - 1, int(round(t * FPS)))
            win = d[max(0, fi - 7):fi + 8].max()
            dr.rectangle([0, 0, 150, 22], fill="black")
            dr.text((4, 2), f"{ts(t)} d{win:.0f}", fill="yellow", font=font)
            sheet.paste(im, ((k % cols) * (tw + 4), (k // cols) * (th + 4)))
        sheet.save(os.path.join(HERE, "sheets", f"{n}_{s // per:02d}.jpg"), quality=85)
    print(f"reel {n}: {len(g)} frames ({len(g) / FPS:.2f} s), {len(cuts)} jumps, {len(thumbs)} thumbs")


if __name__ == "__main__":
    for a in sys.argv[1:]:
        main(int(a))
