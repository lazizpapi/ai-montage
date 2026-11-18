"""Join a clusag reel's render chunks, check the seams, mux the voice (+ sfx) and make a final contact sheet.

usage (from _work/): python clreels/deliver.py reel13 6
  reelN/chunks/c0..c3.mp4 -> reelN/video_noaudio.mp4
  seams = the chunk boundaries (from the chunk logs) + the CTA cut (NSRC-1 / NSRC): each delivered frame must match a
  fresh render of the same index better than its neighbours'
  -> output/REELS/reelN_montage.mp4 (voice + sfx.wav) and reelN_montage_no-sfx.mp4 (voice only), the voice padded with
  silence under the silent CTA
"""
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(HERE)
ROOT = os.path.dirname(WORK)
reel, n = sys.argv[1], sys.argv[2]
RD = os.path.join(WORK, reel)
os.chdir(RD)
sys.path.insert(0, RD)
import render as R  # noqa: E402

FF = R.FFMPEG
OUT = os.path.join(ROOT, "output", "REELS")
VOICE = os.path.join(ROOT, "sources", "REELS", "clusag", f"r{n}_voice.wav")
D = R.NFRAMES * 1001 / 30000

# ---- join
chunks = sorted(f for f in os.listdir("chunks") if re.match(r"c\d+[a-z]?\.mp4$", f))   # c0a/c0b: a re-rendered chunk split in two
with open("chunks/list.txt", "w") as fh:
    fh.writelines(f"file '{c}'\n" for c in chunks)
subprocess.run([FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "chunks/list.txt", "-c", "copy",
                "video_noaudio.mp4"], check=True)
bounds = []
for c in chunks:
    m = re.search(r"frames (\d+) \.\. (\d+)", open(f"chunks/{c[:-4]}.log", encoding="utf-8", errors="ignore").read())
    bounds.append((int(m.group(1)), int(m.group(2))))
assert bounds[0][0] == 0 and bounds[-1][1] == R.NFRAMES and all(a[1] == b[0] for a, b in zip(bounds, bounds[1:])), bounds


def count_frames(path):
    r = subprocess.run([FF, "-i", path, "-map", "0:v", "-c", "copy", "-f", "null", "-"], capture_output=True, text=True)
    return int(re.findall(r"frame=\s*(\d+)", r.stderr)[-1])


nf = count_frames("video_noaudio.mp4")
print("joined:", chunks, "frames", nf, "expected", R.NFRAMES)
assert nf == R.NFRAMES


# ---- seams
def out_frame(fi):
    raw = subprocess.run([FF, "-v", "error", "-i", "video_noaudio.mp4", "-vf",
                          f"select=eq(n\\,{fi}),scale=in_color_matrix=bt709:in_range=tv,format=rgb24", "-frames:v", "1",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(R.H, R.W, 3).astype(np.float32)


def fresh(fi):
    out = np.zeros((R.H, R.W, 4), np.uint8)
    R.render_frame(R.grab(fi), fi / R.FPS, out, fi)
    return out[..., :3].astype(np.float32)


seams = sorted(set([b for _, b in bounds[:-1]] + [R.NSRC]))
cache = {}
ok = True
for s in seams:
    for fi in (s - 1, s):
        o = out_frame(fi)
        errs = {}
        for g in (fi - 1, fi, fi + 1):
            if 0 <= g < R.NFRAMES:
                if g not in cache:
                    cache[g] = fresh(g)
                errs[g] = float(np.abs(o - cache[g]).mean())
        best = min(errs, key=errs.get)
        flag = "ok" if best == fi else "MISMATCH"
        ok &= best == fi
        print(f"seam {s}: out {fi} vs fresh", {k: round(v, 2) for k, v in errs.items()}, flag)
assert ok, "seam check failed"

# ---- mux
BSF = "h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1"
main = os.path.join(OUT, f"{reel}_montage.mp4")
dry = os.path.join(OUT, f"{reel}_montage_no-sfx.mp4")
vpad = f"[1:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,apad=whole_dur={D:.5f}"
subprocess.run([FF, "-v", "error", "-y", "-i", "video_noaudio.mp4", "-i", VOICE, "-i", "sfx.wav", "-filter_complex",
                f"{vpad}[v];[2:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[s];"
                "[v][s]amix=inputs=2:duration=first:normalize=0[a]",
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-bsf:v", BSF, "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
                "-t", f"{D:.5f}", "-movflags", "+faststart", main], check=True)
subprocess.run([FF, "-v", "error", "-y", "-i", "video_noaudio.mp4", "-i", VOICE, "-filter_complex", f"{vpad}[a]",
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-bsf:v", BSF, "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
                "-t", f"{D:.5f}", "-movflags", "+faststart", dry], check=True)

for p in (main, dry):
    r = subprocess.run([FF, "-i", p, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    mv = re.search(r"max_volume: ([-\d.]+) dB", r).group(1)
    dur = re.search(r"Duration: ([\d:.]+)", r).group(1)
    info = re.findall(r"Stream #0:\d.*?: (Video|Audio): (.*)", r)
    print(os.path.basename(p), "frames", count_frames(p), "dur", dur, "max_volume", mv, "dB")
    for kind, s in info:
        print("   ", kind, s[:110])

# ---- final contact sheet from the delivered file
times = [float(x) for x in sys.argv[3:]] or [R.END * k / 12 + 0.3 for k in range(12)]
tiles = []
for t in times:
    raw = subprocess.run([FF, "-v", "error", "-ss", f"{t:.3f}", "-i", main, "-frames:v", "1", "-vf",
                          "scale=324:576,format=rgb24", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    tiles.append(Image.frombytes("RGB", (324, 576), raw))
cols = 6
rows = (len(tiles) + cols - 1) // cols
sheet = Image.new("RGB", (cols * 324, rows * 576), (255, 255, 255))
for i, im in enumerate(tiles):
    sheet.paste(im, ((i % cols) * 324, (i // cols) * 576))
sheet.save("prev/final_sheet.jpg", quality=88)
print("sheet", os.path.join(RD, "prev", "final_sheet.jpg"))
