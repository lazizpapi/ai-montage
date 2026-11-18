"""python check.py OUT.mp4 -- PSNR of untouched pixels against the source on the raw Y plane, and a sheet of the final file.
cldinst6 has no fully untouched frame (caption, pages and the address bar cover the whole clip), so this compares the top half of
the face-only frames around 19.0 s, where only the lower part is dimmed under the address bar."""
import subprocess
import sys

import numpy as np
from PIL import Image

W, H = 3840, 2160
SRC = "../../sources/cld+inst/cld+inst6.mp4"


def y_plane(path, n):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"select=eq(n\\,{n})", "-frames:v", "1", "-f", "rawvideo",
                          "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8)[:W * H].reshape(H, W).astype(np.float64)


for n in (566, 572):
    a, b = y_plane(SRC, n)[:1100], y_plane(sys.argv[1], n)[:1100]
    mse = ((a - b) ** 2).mean()
    print(f"frame {n} (top half): PSNR {10 * np.log10(255 ** 2 / mse):.1f} dB, mean diff {(b - a).mean():+.2f}")

times = [0.7, 2.75, 3.6, 6.6, 7.6, 9.2, 10.1, 11.9, 13.4, 14.4, 16.9, 17.8, 18.9, 19.4, 20.8, 21.9, 22.4, 22.8, 23.3, 23.8]
tiles = []
for t in times:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t}", "-i", sys.argv[1], "-frames:v", "1", "-vf", "scale=960:540",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, check=True).stdout
    tiles.append(Image.frombuffer("RGB", (960, 540), raw))
sheet = Image.new("RGB", (4 * 960, 5 * 540))
for i, im in enumerate(tiles):
    sheet.paste(im, (i % 4 * 960, i // 4 * 540))
sheet.save("prev/final_sheet.jpg", quality=88)
print("sheet: prev/final_sheet.jpg")
