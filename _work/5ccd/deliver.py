"""5 (Claude Code course) delivery into output/claude-code/:
  5_montage.mp4          video + his voice (from the source) + sfx
  5_montage_no-sfx.mp4   video + his voice
  5_sfx_only.wav         the sfx alone, at the montage's level, the video's length
then the checks (frame counts, specs, voice peaks, untouched frames vs the source, the chunk seams, a sheet).
python deliver.py   (after render_chunks.py and sfx.py)"""
import json
import os
import subprocess
import wave

import numpy as np
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sourses/caludec/5.mp4"
OUT = f"{ROOT}/output/claude-code"
VID = f"{SP}/video_noaudio.mp4"
W, H, FPS = 3840, 2160, 30000 / 1001
NFRAMES = 712
SR = 48000
os.makedirs(OUT, exist_ok=True)
A = f"{OUT}/5_montage.mp4"
B = f"{OUT}/5_montage_no-sfx.mp4"
D = f"{OUT}/5_sfx_only.wav"


def run(cmd):
    print(">", " ".join(cmd[:6]), "...", flush=True)
    subprocess.run(cmd, check=True)


# ---- the two videos (no -shortest: it dropped end frames on clusag)
run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", VID, "-i", SRC, "-i", f"{SP}/sfx.wav", "-filter_complex",
     "[2:a]aformat=sample_rates=48000:channel_layouts=stereo[s];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[v];"
     "[v][s]amix=inputs=2:duration=first:normalize=0[a]",
     "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", A])
run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", VID, "-i", SRC, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
     "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", B])

# ---- the sfx alone, as long as the source's audio
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", SRC, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                     capture_output=True, check=True).stdout
n = len(raw) // 8
w = wave.open(f"{SP}/sfx.wav")
sfx = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2)
sfx = np.vstack([sfx, np.zeros((max(0, n - len(sfx)), 2), np.int16)])[:n]
wv = wave.open(D, "wb")
wv.setnchannels(2)
wv.setsampwidth(2)
wv.setframerate(SR)
wv.writeframes(sfx.tobytes())
wv.close()
print(f"{os.path.basename(D)}: {n / SR:.4f} s, peak {20 * np.log10(np.abs(sfx).max() / 32767):.1f} dB", flush=True)


# ---- checks
def probe(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries",
                          "stream=codec_type,codec_name,width,height,r_frame_rate,nb_read_frames,sample_rate,channels,color_primaries,color_transfer,color_space",
                          "-show_entries", "format=duration", "-of", "json", p], capture_output=True, text=True).stdout
    return json.loads(out)


def peak(p):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-vn", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    return [ln.split(":")[1].strip() for ln in r.splitlines() if "max_volume" in ln or "mean_volume" in ln]


for p in (SRC, VID, A, B):
    j = probe(p)
    st = [{k: v for k, v in s.items() if k != "disposition"} for s in j["streams"]]
    print(os.path.basename(p), j["format"]["duration"], st, "mean/peak", peak(p) if p != VID else "-", flush=True)


def frame(p, i, fmt="gray"):
    raw_ = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{i / FPS:.5f}", "-i", p, "-frames:v", "1",
                           "-f", "rawvideo", "-pix_fmt", fmt, "-"], capture_output=True).stdout
    if fmt == "gray":
        return np.frombuffer(raw_, np.uint8).reshape(H, W).astype(np.int16)
    return Image.frombytes("RGB", (W, H), raw_)


# untouched: frames 2 and 10 (before the card) whole; frame 60 (2.0 s, the card on the right) on the left 2300 px
for i, x1 in ((2, W), (10, W), (60, 2300)):
    s0, s1, o = frame(SRC, i)[:, :x1], frame(SRC, i + 1)[:, :x1], frame(A, i)[:, :x1]
    print(f"frame {i} ({i / FPS:.2f} s, x < {x1}): |out-src[i]| {np.abs(o - s0).mean():.2f}   |out-src[i+1]| {np.abs(o - s1).mean():.2f}", flush=True)

# the chunk seams and a sheet across them
chunks = json.load(open(f"{SP}/chunks.json"))
seams = [a for _, a, _ in chunks[1:]]
for j in seams:
    d = np.abs(frame(A, j) - frame(A, j - 1)).mean()
    nb = np.abs(frame(A, j - 1) - frame(A, j - 2)).mean()
    print(f"seam {j - 1}|{j}: diff {d:.2f}  (the pair before it: {nb:.2f})", flush=True)
idx = sorted({0} | {s for j in seams for s in (j - 1, j)} | {NFRAMES - 1})
tw_, th_ = 960, 540
rows = (len(idx) + 3) // 4
sheet = Image.new("RGB", (4 * tw_, rows * th_), "white")
for k, i in enumerate(idx):
    sheet.paste(frame(A, i, "rgb24").resize((tw_, th_), Image.LANCZOS), (k % 4 * tw_, k // 4 * th_))
sheet.save(f"{SP}/prev/final_sheet.jpg", quality=88)
print("frames on the sheet:", idx, flush=True)
print("done", flush=True)
