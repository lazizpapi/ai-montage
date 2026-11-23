"""6 (Claude Code course) delivery into output/claude-code/:
  6_montage.mp4          video + his voice (from the source) + sfx
  6_montage_no-sfx.mp4   video + his voice
  6_sfx_only.wav         the sfx alone, at the montage's level, on the video's clock (to lay under an enhanced voice)
  6_enhanced+sfx.wav     only if the user's enhanced voice for clip 6 is in sourses/caludec/ (ENH below): it + the same sfx,
                         shifted onto the video's clock by cross-correlation (1ccd's method)
then the checks (frame counts, specs, voice peaks, untouched frames vs the source, the chunk seams, a sheet).
python deliver.py   (after the queue's RENDERED and sfx.py)"""
import glob
import json
import os
import subprocess
import wave

import numpy as np
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sourses/caludec/6.mp4"
ENH = (glob.glob(f"{ROOT}/sourses/caludec/*_6-enhanced*") + [None])[0]
OUT = f"{ROOT}/output/claude-code"
VID = f"{SP}/video_noaudio.mp4"
W, H, FPS = 3840, 2160, 30000 / 1001
NFRAMES = 898
SR = 48000
os.makedirs(OUT, exist_ok=True)
A = f"{OUT}/6_montage.mp4"
B = f"{OUT}/6_montage_no-sfx.mp4"
C = f"{OUT}/6_enhanced+sfx.wav"
D = f"{OUT}/6_sfx_only.wav"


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


def pcm(path, ch=2):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ch).astype(np.float64)


def write_wav(path, x):
    wv = wave.open(path, "wb")
    wv.setnchannels(2)
    wv.setsampwidth(2)
    wv.setframerate(SR)
    wv.writeframes((np.clip(x, -1, 1) * 32767).round().astype(np.int16).tobytes())
    wv.close()


# ---- the sfx alone, on the video's clock (the source audio's length)
src = pcm(SRC)
n = len(src)
w = wave.open(f"{SP}/sfx.wav")
sfx = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float64) / 32767
sfx = np.vstack([sfx, np.zeros((max(0, n - len(sfx)), 2))])[:n]
write_wav(D, sfx)
print(f"{os.path.basename(D)}: {n / SR:.4f} s, sfx peak {20 * np.log10(np.abs(sfx).max()):.1f} dB", flush=True)

# ---- the enhanced voice + sfx, only when the user has sent one for this clip
if ENH:
    m = src.mean(1)
    enh = pcm(ENH)
    e0 = enh.mean(1)
    best = max(range(-4800, 4801, 4), key=lambda d: float(np.dot(m[5 * SR:15 * SR], e0[5 * SR + d:15 * SR + d])))
    print(f"enhanced voice lag: {best} samples ({best / SR * 1000:.1f} ms)", flush=True)
    enh = enh[best:best + n] if best >= 0 else np.vstack([np.zeros((-best, 2)), enh])[:n]
    enh = np.vstack([enh, np.zeros((n - len(enh), 2))])
    e = enh.mean(1)
    voiced = np.abs(m) > 0.01
    gain = float(np.sqrt((e[voiced] ** 2).mean() / (m[voiced] ** 2).mean()))
    write_wav(C, enh + sfx * gain)
    print(f"{os.path.basename(C)} from {os.path.basename(ENH)}, sfx x{gain:.2f}", flush=True)
else:
    print("no enhanced voice for clip 6 in sourses/caludec/: 6_enhanced+sfx.wav not made", flush=True)


# ---- checks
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


# untouched: his face during F1 (12.78-17.70), right of the card (x > 1450): frames 400 (13.35 s) and 500 (16.68 s)
for i, x0 in ((400, 1450), (500, 1450)):
    s0, s1, o = frame(SRC, i)[:, x0:], frame(SRC, i + 1)[:, x0:], frame(A, i)[:, x0:]
    print(f"frame {i} ({i / FPS:.2f} s, x > {x0}): |out-src[i]| {np.abs(o - s0).mean():.2f}   |out-src[i+1]| {np.abs(o - s1).mean():.2f}", flush=True)

# the chunk seams (the queue's three chunks) and a sheet across them
seams = [300, 600]
for j in seams:
    d = np.abs(frame(A, j) - frame(A, j - 1)).mean()
    nb = np.abs(frame(A, j - 1) - frame(A, j - 2)).mean()
    print(f"seam {j - 1}|{j}: diff {d:.2f}  (the pair before it: {nb:.2f})", flush=True)
idx = sorted({0, 382, 383, 530, 531} | {s for j in seams for s in (j - 1, j)} | {NFRAMES - 1})
tw_, th_ = 960, 540
rows = (len(idx) + 3) // 4
sheet = Image.new("RGB", (4 * tw_, rows * th_), "white")
for k, i in enumerate(idx):
    sheet.paste(frame(A, i, "rgb24").resize((tw_, th_), Image.LANCZOS), (k % 4 * tw_, k // 4 * th_))
sheet.save(f"{SP}/prev/final_sheet.jpg", quality=88)
print("frames on the sheet:", idx, flush=True)
print("done", flush=True)
