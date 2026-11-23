"""2.5 (claude-course) delivery: both muxes into output/claude-course/, then the checks (frame counts, specs, voice peak, untouched
frames vs the source, a sheet across every chunk seam of the queue's render).
python deliver.py   (after render_chunks.sh + the concat join into video_noaudio.mp4, and sfx.py)"""
import json
import os
import subprocess

import numpy as np
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sourses/claude-course/2.5.mp4"
OUT = f"{ROOT}/output/claude-course"
VID = f"{SP}/video_noaudio.mp4"
W, H, FPS = 3840, 2160, 30000 / 1001
NFRAMES = 1225
os.makedirs(OUT, exist_ok=True)
A = f"{OUT}/2.5_montage.mp4"
B = f"{OUT}/2.5_montage_no-sfx.mp4"


def run(cmd):
    print(">", " ".join(cmd[:6]), "...", flush=True)
    subprocess.run(cmd, check=True)


# voice + sfx (no -shortest: it dropped end frames on clusag) and voice only
run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", VID, "-i", SRC, "-i", f"{SP}/sfx.wav", "-filter_complex",
     "[2:a]aformat=sample_rates=48000:channel_layouts=stereo[s];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[v];"
     "[v][s]amix=inputs=2:duration=first:normalize=0[a]",
     "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", A])
run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", VID, "-i", SRC, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
     "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", B])


def probe(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries",
                          "stream=codec_type,codec_name,width,height,r_frame_rate,nb_read_frames,sample_rate,channels,color_primaries,color_transfer,color_space",
                          "-show_entries", "format=duration", "-of", "json", p], capture_output=True, text=True).stdout
    return json.loads(out)


def peak(p):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-vn", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    return [ln.split("max_volume:")[1].strip() for ln in r.splitlines() if "max_volume" in ln][0]


for p in (SRC, VID, A, B):
    j = probe(p)
    st = [{k: v for k, v in s.items() if k != "disposition"} for s in j["streams"]]
    print(os.path.basename(p), j["format"]["duration"], st, "peak", peak(p) if p != VID else "-", flush=True)


def frame(p, i, fmt="gray"):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{i / FPS:.5f}", "-i", p, "-frames:v", "1",
                          "-f", "rawvideo", "-pix_fmt", fmt, "-"], capture_output=True).stdout
    if fmt == "gray":
        return np.frombuffer(raw, np.uint8).reshape(H, W).astype(np.int16)
    return Image.frombytes("RGB", (W, H), raw)


# untouched frames (his face with nothing on it): 0.10 s (before the first card), 23.0 s (after the window-out, before the card)
for i in (3, 690):
    s0, s1, o = frame(SRC, i), frame(SRC, i + 1), frame(A, i)
    print(f"frame {i} ({i / FPS:.2f} s): |out-src[i]| {np.abs(o - s0).mean():.2f}   |out-src[i+1]| {np.abs(o - s1).mean():.2f}", flush=True)

# the sheet: both sides of the chunk seams, the window moves, the last frame
SEAMS = [99, 123, 420, 560, 672, 757, 781, 1000]
idx = [0, 98, 99, 122, 123, 419, 420, 559, 560, 671, 672, 756, 757, 780, 781, 999, 1000, 1224]
tw_, th_ = 960, 540
sheet = Image.new("RGB", (4 * tw_, 5 * th_), "white")
for k, i in enumerate(idx):
    im = frame(A, i, "rgb24")
    sheet.paste(im.resize((tw_, th_), Image.LANCZOS), (k % 4 * tw_, k // 4 * th_))
    a = np.asarray(im)
    print(f"frame {i}: left-edge mean {a[:, :40].mean():.0f}", flush=True)
sheet.save(f"{SP}/prev/final_sheet.jpg", quality=88)
for i0, i1 in [(j - 1, j) for j in SEAMS]:
    d = np.abs(frame(A, i1) - frame(A, i0)).mean()
    n = np.abs(frame(A, i0) - frame(A, i0 - 1)).mean()
    print(f"seam {i0}|{i1}: diff {d:.2f}  (the frame pair before it: {n:.2f})", flush=True)
print("done", flush=True)
