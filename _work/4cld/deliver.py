"""4cld delivery: both muxes into output/cld/, then the checks (frame counts, specs, levels, untouched frames vs the source).
python deliver.py          (after the queue wrote RENDERED and sfx.py wrote sfx.wav)"""
import json
import os
import re
import subprocess
import sys

import numpy as np

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/Claude-Course/4cld.mp4"
OUT = f"{ROOT}/output/cld"
VID = f"{SP}/video_noaudio.mp4"
M1, M2 = f"{OUT}/4cld_montage.mp4", f"{OUT}/4cld_montage_no-sfx.mp4"
W, H = 3840, 2160
NF = 530


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"failed: {' '.join(cmd)}\n{r.stderr[-2000:]}")
    return r


def probe(path):
    r = run(["ffprobe", "-v", "error", "-count_frames", "-show_entries",
             "stream=codec_type,codec_name,width,height,r_frame_rate,nb_read_frames,sample_rate,channels,duration:format=duration",
             "-of", "json", path])
    return json.loads(r.stdout)


def peak(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-vn", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.search(r"max_volume: (-?[\d.]+) dB", r.stderr).group(1))


def luma(path, idx):
    """Y planes of frames idx (decoded in order, frame-accurate)"""
    sel = "+".join(f"eq(n\\,{i})" for i in idx)
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"select='{sel}',format=gray", "-fps_mode", "passthrough",
                        "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True)
    a = np.frombuffer(r.stdout, np.uint8)
    return a.reshape(-1, H, W).astype(np.int16)


os.makedirs(OUT, exist_ok=True)
run(["ffmpeg", "-v", "error", "-y", "-i", VID, "-i", SRC, "-i", f"{SP}/sfx.wav", "-filter_complex",
     "[2:a]aformat=channel_layouts=stereo[s];[1:a][s]amix=inputs=2:duration=first:normalize=0[a]",
     "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", M1])
run(["ffmpeg", "-v", "error", "-y", "-i", VID, "-i", SRC, "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart", M2])

for path in (SRC, M1, M2):
    p = probe(path)
    v = [s for s in p["streams"] if s["codec_type"] == "video"][0]
    a = [s for s in p["streams"] if s["codec_type"] == "audio"][0]
    print(f"{os.path.basename(path)}: {v['width']}x{v['height']} {v['r_frame_rate']} {v['nb_read_frames']} frames, "
          f"{float(p['format']['duration']):.3f} s, audio {a['codec_name']} {a['sample_rate']} Hz {a['channels']} ch, "
          f"peak {peak(path):.1f} dB")
    if path != SRC:
        assert int(v["nb_read_frames"]) == NF, "frame count"

# untouched frames: 0 and 1 (before the card at 0.04 s) whole; 10, 30, 50 (the card is up) right of x 1500, where nothing is drawn
idx = [0, 1, 10, 30, 50]
a, b = luma(SRC, idx), luma(M1, idx)
for k, i in enumerate(idx):
    x0 = 0 if i < 2 else 1500
    same = np.abs(a[k, :, x0:] - b[k, :, x0:]).mean()
    nxt = np.abs(a[min(k + 1, len(idx) - 1), :, x0:] - b[k, :, x0:]).mean() if i == 0 else None
    print(f"frame {i}: Y diff vs source frame {i} = {same:.2f}" + (f", vs frame 1 = {nxt:.2f}" if nxt is not None else "")
          + ("" if i < 2 else "  (x >= 1500)"))
print("ok")
