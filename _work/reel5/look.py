"""Look at the clips without watching them (Windows port of _work/reels_ref/analyze.py).

python look.py ref     -> ref7/cuts.txt, ref7/activity.txt, ref7/sheet_XX.jpg (2 fps, 6x3)
python look.py src     -> prev/src_XX.jpg (1 fps, 6x3), prev/firstlast.jpg
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

PROJECT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(PROJECT, "sources", "REELS", "Guidline-source", "7.mp4")
SRC = os.path.join(PROJECT, "sources", "REELS", "03.11", "2.mp4")
FF = "ffmpeg"
FONT = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 17)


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


def sheets(path, rate, prefix, outdir, d=None, fps=30):
    tw, th = 216, 384
    thumbs = decode(path, tw, th, f"fps={rate}")
    cols, rows = 6, 3
    per = cols * rows
    for s in range(0, len(thumbs), per):
        sheet = Image.new("RGB", (cols * tw + (cols - 1) * 4, rows * th + (rows - 1) * 4), (40, 40, 40))
        for k, fr in enumerate(thumbs[s:s + per]):
            im = Image.fromarray(fr)
            dr = ImageDraw.Draw(im)
            t = (s + k) / rate
            label = ts(t)
            if d is not None:
                fi = min(len(d) - 1, int(round(t * fps)))
                label += f" d{d[max(0, fi - 7):fi + 8].max():.0f}"
            dr.rectangle([0, 0, 150, 22], fill="black")
            dr.text((4, 2), label, fill="yellow", font=FONT)
            sheet.paste(im, ((k % cols) * (tw + 4), (k // cols) * (th + 4)))
        sheet.save(os.path.join(outdir, f"{prefix}_{s // per:02d}.jpg"), quality=85)
    return len(thumbs)


def ref():
    out = os.path.join(HERE, "ref7")
    small = decode(REF, 90, 160)
    g = small.astype(np.float32).mean(-1)
    d = np.zeros(len(g), np.float32)
    d[1:] = np.abs(g[1:] - g[:-1]).mean((1, 2))
    hs = np.stack([hist(f) for f in small])
    hd = np.zeros(len(g), np.float32)
    hd[1:] = np.abs(hs[1:] - hs[:-1]).sum(1)
    with open(os.path.join(out, "activity.txt"), "w") as f:
        f.write("frame  time      luma_diff  hist_dist\n")
        for i in range(len(d)):
            f.write(f"{i:5d}  {ts(i / 30)}  {d[i]:7.2f}  {hd[i]:6.3f}  {'#' * int(min(d[i], 60))}\n")
    cuts = []
    for i in range(1, len(d)):
        lo, hi = max(1, i - 6), min(len(d), i + 7)
        nb = np.concatenate([d[lo:i], d[i + 1:hi]])
        base = float(np.median(nb)) if len(nb) else 0.0
        if d[i] > max(6.0, 3.0 * base + 2.0) or hd[i] > 0.35:
            cuts.append((i, d[i], hd[i], base))
    with open(os.path.join(out, "cuts.txt"), "w") as f:
        f.write(f"{len(g)} frames, {len(g) / 30:.2f} s\nframe  time      luma  hist   nbr_median\n")
        for i, dv, hv, b in cuts:
            f.write(f"{i:5d}  {ts(i / 30)}  {dv:6.2f}  {hv:5.3f}  {b:6.2f}\n")
    n = sheets(REF, 2, "sheet", out, d)
    print(f"ref7: {len(g)} frames, {len(cuts)} jumps, {n} thumbs")


def src():
    out = os.path.join(HERE, "prev")
    n = sheets(SRC, 1, "src", out)
    # first and last frame, side by side
    fl = decode(SRC, 540, 960, "select='eq(n\\,0)+eq(n\\,1075)'")
    if len(fl) < 2:
        fl = decode(SRC, 540, 960)[[0, -1]]
    im = Image.new("RGB", (1084, 960), (40, 40, 40))
    im.paste(Image.fromarray(fl[0]), (0, 0))
    im.paste(Image.fromarray(fl[-1]), (544, 0))
    im.save(os.path.join(out, "firstlast.jpg"), quality=88)
    print(f"src: {n} thumbs")


if __name__ == "__main__":
    {"ref": ref, "src": src}[sys.argv[1]]()
