# Untouched frames of the output against the source: Y plane, frame i vs frame i (and i+1 as the yardstick).
import subprocess, sys, numpy as np
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H = 3840, 2160
def y(path, n):
    cmd = [FF, "-v", "error", "-i", path, "-vf", "select=eq(n\,%d),format=gray" % n, "-fps_mode", "passthrough", "-frames:v", "1", "-f", "rawvideo", "-"]
    return np.frombuffer(subprocess.run(cmd, stdout=subprocess.PIPE, check=True).stdout, np.uint8).reshape(H, W).astype(np.int16)
out, src = sys.argv[1], sys.argv[2]
for n in map(int, sys.argv[3:]):
    o = y(out, n)
    print(n, "same", round(float(np.abs(o - y(src, n)).mean()), 2), "next", round(float(np.abs(o - y(src, n + 1)).mean()), 2), flush=True)
