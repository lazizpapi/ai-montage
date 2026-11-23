"""8cld delivery: both muxes into output/cld/, then the checks (frame counts, specs, voice peak, untouched frames vs the source).
python deliver.py   (after the queue wrote RENDERED and sfx.py wrote sfx.wav)"""
import json
import os
import subprocess

import numpy as np

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/Claude-Course/8cld.mp4"
OUT = f"{ROOT}/output/cld"
VID = f"{SP}/video_noaudio.mp4"
W, H, FPS = 3840, 2160, 30000 / 1001
os.makedirs(OUT, exist_ok=True)
A = f"{OUT}/8cld_montage.mp4"
B = f"{OUT}/8cld_montage_no-sfx.mp4"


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


for p in (SRC, A, B):
    j = probe(p)
    print(os.path.basename(p), j["format"]["duration"], [{k: v for k, v in s.items() if k != "disposition"} for s in j["streams"]],
          "peak", peak(p), flush=True)


def gray(p, i):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", f"select=eq(n\\,{i})", "-fps_mode", "passthrough", "-frames:v", "1",
                          "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W).astype(np.int16)


# untouched frames (his face with nothing on it): 6.17 s (before the question card), 24.15-24.35 s (before the Limit card)
for i in (185, 724, 729):
    s0, s1, o = gray(SRC, i), gray(SRC, i + 1), gray(A, i)
    print(f"frame {i} ({i / FPS:.2f} s): |out-src[i]| {np.abs(o - s0).mean():.2f}   |out-src[i+1]| {np.abs(o - s1).mean():.2f}", flush=True)
