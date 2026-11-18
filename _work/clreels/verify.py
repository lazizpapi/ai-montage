"""check a pre-cut reel: frame count, and that each run starts on the planned source frame (Y MAD vs N-1/N/N+1)"""
import json, subprocess, sys
import numpy as np
import cut
FF = cut.FFMPEG
r = int(sys.argv[1])
info = json.load(open(f"{cut.OUT}/r{r}_cuts.json", encoding="utf-8"))
w, h = 210, 240
def frames(path, f, n, crop=None):
    vf = (f"crop={cut.CROP_W}:2160:{cut.CROP_X}:0," if crop else "") + f"scale={w}:{h},format=gray"
    raw = subprocess.run([FF, "-v", "error", "-ss", f"{max(0, (f - 0.3) / cut.FPS):.4f}", "-i", path, "-frames:v", str(n),
                          "-vf", vf, "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
cnt = subprocess.run([FF.replace("ffmpeg", "ffprobe") if False else "ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0",
                      "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", f"{cut.OUT}/r{r}.mp4"],
                     capture_output=True, text=True).stdout.strip()
print("frames", cnt, "planned", info["frames"])
for rn in info["runs"]:
    o = frames(f"{cut.OUT}/r{r}.mp4", rn["out_f0"], 2)
    s = frames(cut.SRC, rn["src_f0"] - 1, 3, crop=True)
    d = [float(np.abs(o[0] - s[k]).mean()) for k in range(3)]
    d2 = [float(np.abs(o[1] - s[k]).mean()) for k in range(3)]
    print(f"run out {rn['out_f0']:5d} <- src {rn['src_f0']:5d}: out[0] vs src N-1/N/N+1 {d[0]:.2f} {d[1]:.2f} {d[2]:.2f};"
          f" out[1] {d2[0]:.2f} {d2[1]:.2f} {d2[2]:.2f}  ({rn['first']} .. {rn['last']})")
