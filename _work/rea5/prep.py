"""REA 5 prep: cut the channel avatar (circle) from the user's own YouTube page -> assets/avatar.png.
The YouTube icons (like, like_filled, dislike, bell, chevron) and Roboto are copied from _work/1.4 (4.1's vector UI)."""
import os

import numpy as np
from PIL import Image, ImageDraw

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"

page = np.asarray(Image.open(f"{ROOT}/creatives/youtube-home.png").convert("RGB")).astype(int)
# the avatar circle sits left of the channel name, around (800, 826) px; find its bounds against the white page
reg = page[600:1050, 560:980]
dark = reg.min(2) < 235
ys, xs = np.where(dark)
x0, x1, y0, y1 = xs.min() + 560, xs.max() + 560, ys.min() + 600, ys.max() + 600
d = min(x1 - x0, y1 - y0) + 1
cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
print("avatar bbox", x0, x1, y0, y1, "d", d)
S = 4  # supersampled circular mask
im = Image.fromarray(page.astype(np.uint8)).crop((round(cx - d / 2), round(cy - d / 2), round(cx + d / 2), round(cy + d / 2)))
mask = Image.new("L", (d * S, d * S), 0)
ImageDraw.Draw(mask).ellipse((S, S, d * S - S, d * S - S), fill=255)
im = im.convert("RGBA")
im.putalpha(mask.resize((d, d), Image.LANCZOS))
im.resize((320, 320), Image.LANCZOS).save(f"{SP}/assets/avatar.png")
print("assets/avatar.png")
