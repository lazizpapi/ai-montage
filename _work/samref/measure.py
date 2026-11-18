"""Colours at named points and the face / B-roll share. python measure.py"""
import os, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(os.path.dirname(HERE)), "education", "1edu.mp4")

def frame(t, w=1920, h=1080):
    cmd = ["ffmpeg", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", SRC, "-frames:v", "1", "-vf", f"scale={w}:{h}",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.uint8).reshape(h, w, 3)

def hx(px):
    return "#%02x%02x%02x" % tuple(int(v) for v in px)

def patch(fr, x, y, r=4):
    return hx(fr[y - r:y + r, x - r:x + r].reshape(-1, 3).mean(0))

pts = {
 20.2: {"desk top-left": (60, 60), "desk centre-top": (960, 120), "desk bottom between slats": (300, 1040), "desk bottom": (960, 1060),
        "prompt box fill": (700, 700), "send button": (1513, 713), "chip fill": (460, 590)},
 45.0: {"desk mid": (200, 500), "accent text": (1010, 1680 // 2), "white text": (500, 1570 // 2)},
 16.5: {"cube desk bottom glow": (960, 1050), "cube desk top": (960, 60)},
 115.0: {"gold": (300, 760), "orange": (760, 760), "warm white": (1140, 760), "warm black": (1500, 760), "lamp": (1000, 200)},
 440.5: {"light bg": (1500, 900), "light bg 2": (300, 1000)},
 469.0: {"light glow centre": (960, 800), "claude tile": (960, 540)},
 1317.0: {"price card fill": (1100, 400), "blue price": (1180, 440), "button": (1200, 575), "strike red": (1160, 330)},
 1307.5: {"big blue number": (700, 800)},
 1195.0: {"result ambient left": (300, 400), "result ambient right": (1600, 300)},
}
for t, d in pts.items():
    fr = frame(t)
    print(f"t={t}: " + "; ".join(f"{k} {patch(fr, *xy)}" for k, xy in d.items()))

# brightest saturated blue in caption accent frames
for t, box in ((434.5, (400, 860, 1100, 960)), (45.0, (760, 800, 1380, 880)), (422.5, (1180, 360, 1900, 460)), (1264.0, (380, 960, 1560, 1040))):
    fr = frame(t)[box[1]:box[3], box[0]:box[2]].reshape(-1, 3).astype(int)
    blue = fr[(fr[:, 2] > 200) & (fr[:, 0] < 170)]
    white = fr[(fr.min(1) > 225)]
    print(t, "accent blue median", hx(np.median(blue, 0)) if len(blue) else None, len(blue), "| white px", len(white))

# face / B-roll share at 2 fps: distance to reference face frames (several framings)
w, h = 64, 36
cmd = ["ffmpeg", "-loglevel", "error", "-i", SRC, "-vf", f"fps=2,scale={w}:{h}:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
raw = subprocess.run(cmd, capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).astype(np.float32)
refs = [47.0, 12.5, 434.5, 510.0, 922.5, 1264.0, 380.0, 8.0, 31.0, 1010.0, 1155.0, 1322.0, 70.0, 390.0]
R = np.stack([fr[int(t * 2)] for t in refs])
dist = np.stack([np.abs(fr - r).mean((1, 2, 3)) for r in R]).min(0)
np.save(os.path.join(HERE, "facedist.npy"), dist)
face = dist < 14
print("face share %.1f%%  (threshold 14)" % (100 * face.mean()), " thr12 %.1f thr18 %.1f" % (100 * (dist < 12).mean(), 100 * (dist < 18).mean()))
# runs
runs = []; s = 0
for i in range(1, len(face) + 1):
    if i == len(face) or face[i] != face[s]:
        runs.append((s / 2, i / 2, bool(face[s]))); s = i
fl = [b - a for a, b, f in runs if f and b - a >= 1]; bl = [b - a for a, b, f in runs if not f and b - a >= 1]
print("face runs", len(fl), "median %.1f mean %.1f max %.1f" % (np.median(fl), np.mean(fl), max(fl)))
print("broll runs", len(bl), "median %.1f mean %.1f max %.1f" % (np.median(bl), np.mean(bl), max(bl)))
with open(os.path.join(HERE, "segments.txt"), "w") as f:
    for a, b, k in runs:
        if b - a >= 1: f.write(f"{int(a//60)}:{a%60:04.1f}-{int(b//60)}:{b%60:04.1f}  {'FACE ' if k else 'BROLL'} {b-a:.1f}s\n")
