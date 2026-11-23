"""5cld delivery, after the queue wrote RENDERED: sfx.wav, both muxes into output/cld/, and the checks.
python deliver.py"""
import json
import os
import subprocess
import sys

import numpy as np

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/Claude-Course/5cld.mp4"
VID = f"{SP}/video_noaudio.mp4"
OUT = f"{ROOT}/output/cld"
FULL, NOSFX = f"{OUT}/5cld_montage.mp4", f"{OUT}/5cld_montage_no-sfx.mp4"
W, H, NF = 3840, 2160, 505
PY = sys.executable


def run(cmd, **kw):
    print(">", " ".join(cmd[:6]), "...", flush=True)
    return subprocess.run(cmd, check=True, **kw)


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries",
                          "stream=codec_type,codec_name,width,height,r_frame_rate,nb_read_frames,sample_rate,channels,color_primaries,color_transfer,color_space",
                          "-show_entries", "format=duration", "-of", "json", path], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def peak(path, extra=()):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, *extra, "-vn", "-af", "volumedetect", "-f", "null", "-"],
                       capture_output=True, text=True)
    return [ln.split("] ")[1] for ln in r.stderr.splitlines() if "max_volume" in ln or "mean_volume" in ln]


def y_frames(path, idx):
    """decoded Y planes of frames idx, picked by frame number (select on n is exact; only those frames are kept)"""
    sel = "+".join(f"eq(n\\,{i})" for i in idx)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"select='{sel}'", "-fps_mode", "passthrough",
                          "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout
    n = len(raw) // (W * H)
    a = np.frombuffer(raw, np.uint8)[:n * W * H].reshape(n, H, W)
    cnt = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames",
                          "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip()
    return {i: a[k].astype(np.int16) for k, i in enumerate(sorted(idx)) if k < n}, cnt


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    env = dict(os.environ, PYTHONUTF8="1")
    run([PY, "sfx.py"], cwd=SP, env=env)
    run(["ffmpeg", "-v", "error", "-y", "-i", VID, "-i", SRC, "-i", f"{SP}/sfx.wav", "-filter_complex",
         "[2:a]aformat=channel_layouts=stereo,aresample=48000[s];[1:a]aresample=48000[v];[v][s]amix=inputs=2:duration=first:normalize=0[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", FULL])
    run(["ffmpeg", "-v", "error", "-y", "-i", VID, "-i", SRC, "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart", NOSFX])
    rep = {}
    for p in (SRC, VID, FULL, NOSFX):
        d = probe(p)
        rep[os.path.basename(p)] = {"duration": d["format"]["duration"], "streams": d["streams"]}
        print(os.path.basename(p), d["format"]["duration"], [(s["codec_type"], s.get("codec_name"), s.get("width"), s.get("height"),
              s.get("r_frame_rate"), s.get("nb_read_frames"), s.get("sample_rate"), s.get("channels"), s.get("color_primaries"))
              for s in d["streams"]])
    for p in (SRC, FULL, NOSFX):
        print("levels", os.path.basename(p), peak(p))
    print("levels sfx.wav", peak(f"{SP}/sfx.wav"))
    # untouched frames (no overlay): 411-412 (after the cut, before the face card), 503-504 (after the card has left)
    idx = [411, 412, 503, 504]
    want = sorted(set(idx + [i + 1 for i in idx] + [i - 1 for i in idx]))
    src_y, ns = y_frames(SRC, want)
    out_y, no = y_frames(FULL, want)
    print("decoded frames: source", ns, "montage", no)
    for i in idx:
        same = np.abs(out_y[i] - src_y[i]).mean()
        nxt = np.abs(out_y[i] - src_y[i + 1]).mean() if i + 1 in src_y else float("nan")
        prv = np.abs(out_y[i] - src_y[i - 1]).mean()
        print(f"frame {i} ({i / (30000 / 1001):.2f} s): Y diff same {same:.2f}  next {nxt:.2f}  prev {prv:.2f}")
    # the queue's chunk seams (4 chunks of ceil(505 / 4) = 127): frames on both sides of each, from the delivered file
    from PIL import Image
    seam = [0, 126, 127, 253, 254, 380, 381, 504]
    sel = "+".join(f"eq(n\\,{i})" for i in seam)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", FULL, "-vf", f"select='{sel}',scale=960:540", "-fps_mode", "passthrough",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 540, 960, 3)
    sheet = Image.new("RGB", (4 * 960, 2 * 540))
    for k, f in enumerate(fr):
        sheet.paste(Image.fromarray(f), (k % 4 * 960, k // 4 * 540))
    sheet.save(f"{SP}/prev/final_seams.jpg", quality=88)
    print("seam sheet: frames", seam[:len(fr)], "-> prev/final_seams.jpg")
