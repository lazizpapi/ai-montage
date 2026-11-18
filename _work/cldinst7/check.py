"""python check.py OUT.mp4 -- PSNR of untouched frames against the source on the raw Y plane, the seam between the two chunks,
and a sheet of the final file."""
import subprocess
import sys

import numpy as np
from PIL import Image

W, H = 3840, 2160
SRC = "../../sources/cld+inst/cld+inst7.mp4"
SEAM = 599


def y_plane(path, n):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"select=eq(n\\,{n})", "-frames:v", "1", "-f", "rawvideo",
                          "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8)[:W * H].reshape(H, W).astype(np.float64)


for n in (0, 20):
    a, b = y_plane(SRC, n), y_plane(sys.argv[1], n)
    mse = ((a - b) ** 2).mean()
    print(f"frame {n}: PSNR {10 * np.log10(255 ** 2 / mse):.1f} dB, mean diff {(b - a).mean():+.2f}")
o = [y_plane(sys.argv[1], n) for n in (SEAM - 2, SEAM - 1, SEAM, SEAM + 1)]
print("seam: frame-to-frame mean abs diff", " ".join(f"{np.abs(o[i + 1] - o[i]).mean():.2f}" for i in range(3)), f"(the middle one is {SEAM - 1}->{SEAM})")

times = [1.0, 3.0, 5.6, 7.0, 10.6, 12.8, 14.2, 17.0, 18.9, 21.5, 24.5, 27.95, 29.6, 32.8, 34.5, 37.3, 38.7, 39.4, 39.7, 39.9]
tiles = []
for t in times:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t}", "-i", sys.argv[1], "-frames:v", "1", "-vf", "scale=960:540",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, check=True).stdout
    tiles.append(Image.frombuffer("RGB", (960, 540), raw))
sheet = Image.new("RGB", (4 * 960, 5 * 540))
for i, im in enumerate(tiles):
    sheet.paste(im, (i % 4 * 960, i // 4 * 540))
sheet.save("prev/final_sheet.jpg", quality=86)

