"""python check.py OUT.mp4 -- PSNR of the untouched frames against the source on the raw Y plane, the seam between the two render
chunks, and a sheet of the final file (prev/final_sheet.jpg). Adapted from _work/cldinst2/check.py."""
import subprocess
import sys

import numpy as np
from PIL import Image

W, H = 3840, 2160
SRC = "../../sources/cld+inst/cld+inst3.mp4"
SEAM = 707


def y_plane(path, n):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"select=eq(n\\,{n})", "-frames:v", "1", "-f", "rawvideo",
                          "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8)[:W * H].reshape(H, W).astype(np.float64)


for n in (0, 5):                                  # only the first 0.3 s pass through untouched in this clip
    a, b = y_plane(SRC, n), y_plane(sys.argv[1], n)
    mse = ((a - b) ** 2).mean()
    print(f"frame {n}: PSNR {10 * np.log10(255 ** 2 / mse):.1f} dB, mean diff {(b - a).mean():+.2f}")
for n in (SEAM - 2, SEAM - 1):
    a, b = y_plane(sys.argv[1], n), y_plane(sys.argv[1], n + 1)
    print(f"frames {n}->{n + 1}: mean abs diff {np.abs(a - b).mean():.2f}")

times = [0.2, 1.4, 4.5, 7.0, 9.9, 12.9, 16.8, 18.6, 20.4, 22.8, 26.0, 29.95, 30.7, 34.0, 36.5, 39.0, 41.0, 42.8, 44.3, 46.9]
tiles = []
for t in times:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t}", "-i", sys.argv[1], "-frames:v", "1", "-vf", "scale=960:540",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, check=True).stdout
    tiles.append(Image.frombuffer("RGB", (960, 540), raw))
sheet = Image.new("RGB", (4 * 960, 5 * 540))
for i, im in enumerate(tiles):
    sheet.paste(im, (i % 4 * 960, i // 4 * 540))
sheet.save("prev/final_sheet.jpg", quality=88)
print("sheet -> prev/final_sheet.jpg")
