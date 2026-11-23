"""1 (Claude Code course) delivery into output/claude-code/:
  1_montage.mp4          video + his voice (from the source) + sfx
  1_montage_no-sfx.mp4   video + his voice
  1_enhanced+sfx.wav     the user's enhanced voice (sourses/caludec/C8971_1-enhanced-v2.mp3) + the same sfx, on the video's clock
  1_sfx_only.wav         the sfx alone, at the montage's level
then the checks (frame counts, specs, voice peaks, untouched frames vs the source, the chunk seams, a sheet).
python deliver.py   (after render_chunks.py and sfx.py)

The enhanced mp3 runs 1235 samples (25.7 ms) late against the video, the same at 5, 40, 80 and 120 s (cross-correlation with
the source's own audio, 2026-11-23); its first 1235 samples are dropped and the end padded to the video's length, so voice and
sfx both sit on the video's clock. It is ~6.8 dB quieter than the source voice, so the sfx in the mix are lowered by the measured
RMS ratio to keep the montage's balance; 1_sfx_only.wav keeps the montage's own level."""
import json
import os
import subprocess
import wave

import numpy as np
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sourses/caludec/1.mp4"
ENH = f"{ROOT}/sourses/caludec/C8971_1-enhanced-v2.mp3"
OUT = f"{ROOT}/output/claude-code"
VID = f"{SP}/video_noaudio.mp4"
W, H, FPS = 3840, 2160, 30000 / 1001
NFRAMES = 3817
SR = 48000
LAG = 1235                      # the enhanced mp3's delay in samples
os.makedirs(OUT, exist_ok=True)
A = f"{OUT}/1_montage.mp4"
B = f"{OUT}/1_montage_no-sfx.mp4"
C = f"{OUT}/1_enhanced+sfx.wav"
D = f"{OUT}/1_sfx_only.wav"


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


# ---- the enhanced voice + sfx
def pcm(path, ch=2):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ch).astype(np.float64)


src = pcm(SRC)
enh = pcm(ENH)
n = len(src)                                        # the video's audio length (6 113 307 samples)
enh = enh[LAG:LAG + n]
enh = np.vstack([enh, np.zeros((n - len(enh), 2))])
# check the alignment after the shift: correlation at lag 0 vs +-5 ms
m = src.mean(1)
e = enh.mean(1)
for t0 in (10, 60, 110):
    s0 = int(t0 * SR)
    x = m[s0:s0 + 3 * SR]
    cc = {d: float(np.corrcoef(x, e[s0 + d:s0 + d + 3 * SR])[0, 1]) for d in (-240, 0, 240)}
    print(f"aligned at {t0} s: corr lag -5 ms {cc[-240]:.3f}, 0 {cc[0]:.3f}, +5 ms {cc[240]:.3f}", flush=True)
voiced = np.abs(m) > 0.01
gain = float(np.sqrt((e[voiced] ** 2).mean() / (m[voiced] ** 2).mean()))
print(f"enhanced voice / source voice RMS: {20 * np.log10(gain):.1f} dB", flush=True)
w = wave.open(f"{SP}/sfx.wav")
sfx = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float64) / 32767
sfx = np.vstack([sfx, np.zeros((max(0, n - len(sfx)), 2))])[:n]
mixed = enh + sfx * gain
print(f"mix peak {20 * np.log10(np.abs(mixed).max()):.1f} dB (voice {20 * np.log10(np.abs(enh).max()):.1f}, "
      f"sfx {20 * np.log10(np.abs(sfx * gain).max()):.1f})", flush=True)


def write_wav(path, x):
    wv = wave.open(path, "wb")
    wv.setnchannels(2)
    wv.setsampwidth(2)
    wv.setframerate(SR)
    wv.writeframes((np.clip(x, -1, 1) * 32767).round().astype(np.int16).tobytes())
    wv.close()


write_wav(C, mixed)
write_wav(D, sfx)
print(f"{os.path.basename(C)}: {n / SR:.4f} s, {os.path.basename(D)}: {n / SR:.4f} s", flush=True)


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


# untouched: frame 1 (before the first card) whole; frame 840 (28.03 s, F1's card on the right) on the left 1400 px
for i, x1 in ((1, W), (840, 1400)):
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
