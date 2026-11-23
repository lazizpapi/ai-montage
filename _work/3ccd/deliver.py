"""3 (Claude Code course) delivery into output/claude-code/ (5ccd's deliver.py, adapted):
  3_montage.mp4          video + his voice (from the source) + sfx
  3_montage_no-sfx.mp4   video + his voice
  3_sfx_only.wav         the sfx alone, at the montage's level, the source audio's length
  (3_enhanced+sfx.wav    only if an enhanced voice for clip 3 appears in sourses/caludec/: not the case on 2026-11-23)
then the checks (frame counts, specs, voice peaks, frame 0 against clip 2's last frame, the queue's chunk seams, a sheet).
python deliver.py   (after the queue wrote RENDERED and sfx.py ran)"""
import glob
import json
import os
import subprocess
import wave

import numpy as np
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sourses/caludec/3.mp4"
OUT = f"{ROOT}/output/claude-code"
VID = f"{SP}/video_noaudio.mp4"
W, H, FPS = 3840, 2160, 30000 / 1001
NFRAMES = 300
SR = 48000
os.makedirs(OUT, exist_ok=True)
A = f"{OUT}/3_montage.mp4"
B = f"{OUT}/3_montage_no-sfx.mp4"
D = f"{OUT}/3_sfx_only.wav"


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
enh = [p for p in glob.glob(f"{ROOT}/sourses/caludec/*3*enhanced*")]
print("enhanced voice for clip 3:", enh or "none", flush=True)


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


# frame 0: clip 2's last frame (when the clip opens on it) or his untouched face
c2 = f"{SP}/assets/c2_last.png"
if os.path.exists(c2):
    ref = np.asarray(Image.open(c2).convert("L"), np.int16)
    print(f"frame 0 vs clip 2's last frame (assets/c2_last.png): |diff| {np.abs(frame(A, 0) - ref).mean():.2f}", flush=True)
else:
    print(f"frame 0 vs the source: |diff| {np.abs(frame(A, 0) - frame(SRC, 0)).mean():.2f}", flush=True)

# the queue's chunk seams (cq0.mp4, cq1.mp4 ... in order) and a sheet across them
counts = []
for p in sorted(glob.glob(f"{SP}/cq[0-9].mp4")):
    counts.append(int(probe(p)["streams"][0]["nb_read_frames"]))
seams = list(np.cumsum(counts)[:-1]) if counts else []
print("chunks", counts, "seams", seams, flush=True)
for j in seams:
    d = np.abs(frame(A, j) - frame(A, j - 1)).mean()
    nb = np.abs(frame(A, j - 1) - frame(A, j - 2)).mean()
    print(f"seam {j - 1}|{j}: diff {d:.2f}  (the pair before it: {nb:.2f})", flush=True)
idx = sorted({0, 15, 60, 100, 140, 200, 240, 285} | {s for j in seams for s in (j - 1, j)} | {NFRAMES - 1})
tw_, th_ = 960, 540
rows = (len(idx) + 3) // 4
sheet = Image.new("RGB", (4 * tw_, rows * th_), "white")
for k, i in enumerate(idx):
    sheet.paste(frame(A, i, "rgb24").resize((tw_, th_), Image.LANCZOS), (k % 4 * tw_, k // 4 * th_))
sheet.save(f"{SP}/prev/final_sheet.jpg", quality=88)
print("frames on the sheet:", idx, flush=True)
print("done", flush=True)
