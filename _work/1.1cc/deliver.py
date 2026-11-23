"""1.1 (claude-course) delivery: join the chunks, both muxes into output/claude-course/, then the checks
(frame counts, specs, voice peak, untouched frames vs the source, a sheet across every chunk seam and jump cut).
python deliver.py   (after render.py full chunk0..3 and sfx.py)"""
import json
import os
import subprocess

import numpy as np
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sourses/claude-course/1.1.mp4"
OUT = f"{ROOT}/output/claude-course"
VID = f"{SP}/video_noaudio.mp4"
W, H, FPS = 3840, 2160, 30000 / 1001
NFRAMES = 2555
os.makedirs(OUT, exist_ok=True)
A = f"{OUT}/1.1_montage.mp4"
B = f"{OUT}/1.1_montage_no-sfx.mp4"


def run(cmd):
    print(">", " ".join(cmd[:6]), "...", flush=True)
    subprocess.run(cmd, check=True)


with open(f"{SP}/concat.txt", "w") as f:
    # the window moves are the slow frames, so chunks 0 and 3 were stopped part-way (keeping what they had) and re-split:
    # 0-22 | 23-212 | 213-425 | 426-456 | 457-464 | 465-639 | 640-1279 | 1280-1919 | 1920-2106 | 2107-2329 | 2330-2349 | 2350-2554
    for name in ("chunk00", "chunk0a", "chunk0b", "chunk0c1", "chunk0c2", "chunk0c3", "chunk1", "chunk2",
                 "chunk3a", "chunk3b", "chunk3c", "chunk3d"):
        f.write(f"file '{name}.mp4'\n")
run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{SP}/concat.txt", "-c", "copy",
     "-movflags", "+faststart", VID])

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


# untouched frames (his face with nothing on it): 0.10 s (before the first window), 7.04 s (after the cut, before the lesson
# card), 70.67 s (after the cut, before the switch card)
for i in (3, 211, 2118):
    s0, s1, o = frame(SRC, i), frame(SRC, i + 1), frame(A, i)
    print(f"frame {i} ({i / FPS:.2f} s): |out-src[i]| {np.abs(o - s0).mean():.2f}   |out-src[i+1]| {np.abs(o - s1).mean():.2f}", flush=True)

# the sheet: both sides of each chunk seam and jump cut, and the last frame
idx = [22, 23, 208, 209, 212, 213, 366, 367, 425, 426, 456, 457, 464, 465, 639, 640, 1279, 1280, 1919, 1920,
       2106, 2107, 2114, 2115, 2329, 2330, 2349, 2350, 2554]
tw_, th_ = 960, 540
sheet = Image.new("RGB", (4 * tw_, 8 * th_), "white")
for k, i in enumerate(idx):
    im = frame(A, i, "rgb24")
    sheet.paste(im.resize((tw_, th_), Image.LANCZOS), (k % 4 * tw_, k // 4 * th_))
    a = np.asarray(im)
    print(f"frame {i}: left-edge mean {a[:, :40].mean():.0f}", flush=True)
sheet.save(f"{SP}/prev/final_sheet.jpg", quality=88)
print("done", flush=True)
