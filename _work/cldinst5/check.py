"""python check.py OUT.mp4 -- PSNR of the untouched frames against the source on the raw Y plane, and a sheet of the final file.
cldinst5 has untouched frames only between page A and the card (about 7.9-8.2 s, frames 237-245)."""
import subprocess
import sys

import numpy as np
from PIL import Image

W, H = 3840, 2160
SRC = "../../sources/cld+inst/cld+inst5.mp4"


def y_plane(path, n):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"select=eq(n\\,{n})", "-frames:v", "1", "-f", "rawvideo",
                          "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8)[:W * H].reshape(H, W).astype(np.float64)


for n in (240, 243):
    a, b = y_plane(SRC, n), y_plane(sys.argv[1], n)
    mse = ((a - b) ** 2).mean()
    print(f"frame {n}: PSNR {10 * np.log10(255 ** 2 / mse):.1f} dB, mean diff {(b - a).mean():+.2f}")

times = [0.5, 1.8, 3.0, 4.4, 6.9, 9.0, 12.2, 13.9, 15.9, 17.4, 19.2, 21.0]
tiles = []
for t in times:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t}", "-i", sys.argv[1], "-frames:v", "1", "-vf", "scale=960:540",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, check=True).stdout
    tiles.append(Image.frombuffer("RGB", (960, 540), raw))
sheet = Image.new("RGB", (4 * 960, 3 * 540))
for i, im in enumerate(tiles):
    sheet.paste(im, (i % 4 * 960, i // 4 * 540))
sheet.save("prev/final_sheet.jpg", quality=88)
