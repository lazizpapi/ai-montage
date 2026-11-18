"""Read the reference video without watching it: cuts, activity and contact sheets.

python analyze.py
  -> activity.txt     every frame: mean abs luma diff vs the previous frame + colour-histogram distance
  -> cuts.txt         frames where the picture jumps (hard cuts, punch-ins, inserts)
  -> sheets/XX.jpg    1 fps contact sheets, 6x5 per sheet (30 s each), labelled with time and diff
"""
import os
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "education", "1edu.mp4")
FPS = 30
FONT = "C:/Windows/Fonts/arialbd.ttf"


def stream(w, h, vf_extra=""):
    vf = (vf_extra + "," if vf_extra else "") + f"scale={w}:{h}:flags=area"
    cmd = ["ffmpeg", "-loglevel", "error", "-i", SRC, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = w * h * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(h, w, 3)
    p.wait()


def hist(fr):
    q = (fr // 32).astype(np.int32)
    idx = q[..., 0] * 64 + q[..., 1] * 8 + q[..., 2]
    h = np.bincount(idx.ravel(), minlength=512).astype(np.float32)
    return h / h.sum()


def ts(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


def main():
    d, hd = [0.0], [0.0]
    pg = ph = None
    for fr in stream(160, 90):
        g = fr.astype(np.float32).mean(-1)
        h = hist(fr)
        if pg is not None:
            d.append(float(np.abs(g - pg).mean()))
            hd.append(float(np.abs(h - ph).sum()))
        pg, ph = g, h
    d, hd = np.array(d, np.float32), np.array(hd, np.float32)
    np.save(os.path.join(HERE, "activity.npy"), np.stack([d, hd]))

    with open(os.path.join(HERE, "activity.txt"), "w") as f:
        f.write("frame  time      luma_diff  hist_dist\n")
        for i in range(len(d)):
            f.write(f"{i:5d}  {ts(i / FPS)}  {d[i]:7.2f}  {hd[i]:6.3f}  {'#' * int(min(d[i], 60))}\n")

    cuts = []
    for i in range(1, len(d)):
        lo, hi = max(1, i - 6), min(len(d), i + 7)
        nb = np.concatenate([d[lo:i], d[i + 1:hi]])
        base = float(np.median(nb)) if len(nb) else 0.0
        if d[i] > max(6.0, 3.0 * base + 2.0) or hd[i] > 0.35:
            cuts.append((i, d[i], hd[i], base))
    with open(os.path.join(HERE, "cuts.txt"), "w") as f:
        f.write(f"{len(d)} frames, {len(d) / FPS:.2f} s\nframe  time      luma  hist   nbr_median\n")
        for i, dv, hv, b in cuts:
            f.write(f"{i:5d}  {ts(i / FPS)}  {dv:6.2f}  {hv:5.3f}  {b:6.2f}\n")

    tw, th = 320, 180
    os.makedirs(os.path.join(HERE, "sheets"), exist_ok=True)
    font = ImageFont.truetype(FONT, 15)
    cols, rows = 6, 5
    per = cols * rows
    buf, s = [], 0

    def flush():
        sheet = Image.new("RGB", (cols * tw + (cols - 1) * 3, rows * th + (rows - 1) * 3), (40, 40, 40))
        for k, im in enumerate(buf):
            sheet.paste(im, ((k % cols) * (tw + 3), (k // cols) * (th + 3)))
        sheet.save(os.path.join(HERE, "sheets", f"{s // per:02d}.jpg"), quality=82)

    k = 0
    for fr in stream(tw, th, "fps=1"):
        im = Image.fromarray(fr)
        dr = ImageDraw.Draw(im)
        fi = min(len(d) - 1, k * FPS)
        win = d[max(0, fi - 15):fi + 15].max()
        dr.rectangle([0, 0, 92, 18], fill="black")
        dr.text((3, 1), f"{ts(k)[:-3]} d{win:.0f}", fill="yellow", font=font)
        buf.append(im)
        k += 1
        if len(buf) == per:
            flush()
            buf, s = [], s + per
    if buf:
        flush()
    print(f"{len(d)} frames ({len(d) / FPS:.2f} s), {len(cuts)} jumps, {k} thumbs")


if __name__ == "__main__":
    main()
