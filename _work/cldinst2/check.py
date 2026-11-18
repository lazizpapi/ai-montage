"""python check.py OUT.mp4 -- PSNR of the untouched frames against the source on the raw Y plane, and a sheet of the final file."""
import subprocess
import sys

import numpy as np
from PIL import Image

W, H = 3840, 2160
SRC = "../../sources/cld+inst/cld+inst2.mp4"


def y_plane(path, n):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"select=eq(n\\,{n})", "-frames:v", "1", "-f", "rawvideo",
                          "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8)[:W * H].reshape(H, W).astype(np.float64)


for n in (0, 2):
    a, b = y_plane(SRC, n), y_plane(sys.argv[1], n)
    mse = ((a - b) ** 2).mean()
    print(f"frame {n}: PSNR {10 * np.log10(255 ** 2 / mse):.1f} dB, mean diff {(b - a).mean():+.2f}")

times = [0.3, 0.9, 2.3, 3.4, 4.4, 5.1, 5.6, 6.5, 7.3, 7.8, 8.9, 10.1]
tiles = []
for t in times:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t}", "-i", sys.argv[1], "-frames:v", "1", "-vf", "scale=960:540",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, check=True).stdout
    tiles.append(Image.frombuffer("RGB", (960, 540), raw))
sheet = Image.new("RGB", (4 * 960, 3 * 540))
for i, im in enumerate(tiles):
    sheet.paste(im, (i % 4 * 960, i // 4 * 540))
sheet.save("prev/final_sheet.jpg", quality=88)
