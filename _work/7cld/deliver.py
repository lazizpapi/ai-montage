"""7cld delivery: mux video_noaudio.mp4 (from the queue) with the source voice (+ sfx.wav) into output/cld/, then check both files.
python deliver.py           -> output/cld/7cld_montage.mp4, output/cld/7cld_montage_no-sfx.mp4, prev/final_sheet.jpg"""
import json
import os
import subprocess

import numpy as np
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/Claude-Course/7cld.mp4"
VID = f"{SP}/video_noaudio.mp4"
OUT = f"{ROOT}/output/cld"
MAIN, NOSFX = f"{OUT}/7cld_montage.mp4", f"{OUT}/7cld_montage_no-sfx.mp4"
W, H, NFRAMES = 3840, 2160, 554


def run(cmd):
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")


os.makedirs(OUT, exist_ok=True)
r = run(["ffmpeg", "-v", "error", "-y", "-i", VID, "-i", SRC, "-i", f"{SP}/sfx.wav", "-filter_complex",
         "[2:a]aformat=sample_rates=48000:channel_layouts=stereo[s];[1:a][s]amix=inputs=2:duration=first:normalize=0[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", MAIN])
print("mux main", r.returncode, r.stderr[-400:])
r = run(["ffmpeg", "-v", "error", "-y", "-i", VID, "-i", SRC, "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart", NOSFX])
print("mux no-sfx", r.returncode, r.stderr[-400:])


def probe(p):
    r = run(["ffprobe", "-v", "error", "-count_frames", "-show_entries",
             "stream=codec_type,codec_name,width,height,r_frame_rate,nb_read_frames,sample_rate,channels,color_primaries,color_transfer,color_space",
             "-show_entries", "format=duration", "-of", "json", p])
    return json.loads(r.stdout)


def peak(p):
    r = run(["ffmpeg", "-hide_banner", "-i", p, "-vn", "-af", "volumedetect", "-f", "null", "-"])
    return [ln.split("] ")[-1] for ln in r.stderr.splitlines() if "max_volume" in ln or "mean_volume" in ln]


def gray(p, n):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", f"select=eq(n\\,{n}),format=gray", "-fps_mode", "passthrough",
                        "-frames:v", "1", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    return np.frombuffer(r.stdout, np.uint8).reshape(H, W).astype(np.int16)


for p in (MAIN, NOSFX, SRC):
    j = probe(p)
    print(os.path.basename(p), j["format"]["duration"])
    for s in j["streams"]:
        print("   ", {k: v for k, v in s.items() if k != "disposition"})
    print("   ", peak(p))
for n in (5, 20):
    a = gray(MAIN, n)
    print(f"untouched frame {n}: |out-src| same frame {np.abs(a - gray(SRC, n)).mean():.2f}, next frame {np.abs(a - gray(SRC, n + 1)).mean():.2f}")

# a sheet from the delivered file
times = [0.5, 1.9, 2.9, 3.6, 6.0, 9.9, 12.7, 14.4, 15.0, 15.55, 17.6, 18.45]
sheet = Image.new("RGB", (4 * 960, 3 * 540))
for i, t in enumerate(times):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t}", "-i", MAIN, "-frames:v", "1", "-vf", "scale=960:540", "-f", "rawvideo",
                        "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    sheet.paste(Image.frombytes("RGB", (960, 540), r.stdout), (i % 4 * 960, i // 4 * 540))
sheet.save(f"{SP}/prev/final_sheet.jpg", quality=88)
print("sheet -> prev/final_sheet.jpg")
