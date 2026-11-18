"""copy the shared kit into assets/ and fonts/, crop sprites to their alpha box. Run from _work/3clvid/."""
import os
import shutil

from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
ROOT = os.path.dirname(WORK)
os.makedirs(f"{SP}/assets", exist_ok=True)
os.makedirs(f"{SP}/fonts", exist_ok=True)

SPRITES = {
    "claude": f"{WORK}/1.2/assets/claude.png",
    "detective": f"{ROOT}/emojis/claude-mascot1.png",
    "laptop": f"{ROOT}/emojis/claude-mascot2.png",
    "wizard": f"{ROOT}/emojis/claude-mascot3.png",
}
for name, src in SPRITES.items():
    im = Image.open(src).convert("RGBA")
    im = im.crop(im.getchannel("A").getbbox())
    if max(im.size) > 1000:
        im.thumbnail((1000, 1000), Image.LANCZOS)
    im.save(f"{SP}/assets/{name}.png")
    print(name, im.size)

shutil.copy(f"{WORK}/1clvid/assets/bg_dark.png", f"{SP}/assets/bg_dark.png")
for f in ("Inter-Regular", "Inter-SemiBold", "InterDisplay-Bold", "InterDisplay-ExtraBold", "SourceSerif4-Display"):
    shutil.copy(f"{WORK}/reel3/fonts/{f}.ttf", f"{SP}/fonts/{f}.ttf")

# ---------------------------------------------------------------- the real reel (sources/clvid/shorts/mid.mp4, 1clvid's middle card)
import subprocess

import imageio_ffmpeg
import numpy as np
from PIL import ImageDraw, ImageFilter

FF = imageio_ffmpeg.get_ffmpeg_exe()
FPS = 30000 / 1001
RW, RH = 720, 1280
THUMB_T = [1.5, 4.0, 5.5, 9.7]      # the first four grabs in the strip
BAD_T = 11.6                        # the frame Claude stops on: the critter close-up
PILL = (207, 134, 512, 250)         # its caption pill


def reel_frame(tau):
    cmd = [FF, "-v", "error", "-ss", f"{int(tau * FPS) / FPS:.4f}", "-i", f"{ROOT}/sources/clvid/shorts/mid.mp4", "-an", "-frames:v", "1",
           "-vf", f"fps=30000/1001,scale={RW}:{RH}:flags=lanczos,format=rgb24", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(RH, RW, 3).copy()


for i, tau in enumerate(THUMB_T):
    Image.fromarray(reel_frame(tau)).save(f"{SP}/assets/thumb_{i}.png")

src = reel_frame(BAD_T)
x0, y0, x1, y1 = PILL
# the caption, cut out with its rounded corners
mask = Image.new("L", ((x1 - x0) * 4, (y1 - y0) * 4), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, mask.width - 1, mask.height - 1), 14 * 4, fill=255)
cap = Image.fromarray(src[y0:y1, x0:x1]).convert("RGBA")
cap.putalpha(mask.resize((x1 - x0, y1 - y0), Image.LANCZOS))
cap.save(f"{SP}/assets/bad_caption.png")
# the plate under it: the wall, window frame and hair are vertical, so fill each column from above and below
plate = src.astype(np.float32)
top, bot = plate[y0 - 3], plate[y1 + 2]
for y in range(y0 - 2, y1 + 2):
    k = (y - (y0 - 3)) / ((y1 + 2) - (y0 - 3))
    plate[y] = top * (1 - k) + bot * k
Image.fromarray(plate.astype(np.uint8)).save(f"{SP}/assets/bad_plate.png")
# the same plate with the critter gone grey (only inside its box, so the skin and jacket behind it keep their colour)
r, g, b = plate[..., 0], plate[..., 1], plate[..., 2]
mx, mn = plate.max(2), plate.min(2)
sat = (mx - mn) / np.maximum(mx, 1)
hue = np.where(mx == r, ((g - b) / np.maximum(mx - mn, 1)) * 60, 999.0)
orange = (hue > -14) & (hue < 34) & (sat > 0.42) & (mx > 70)
box = np.zeros_like(orange)
box[622:1112, 128:592] = True
m = Image.fromarray(((orange & box) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
m = np.array(m, np.float32)[..., None] / 255
lum = (0.3 * r + 0.59 * g + 0.11 * b)[..., None]
grey = lum * np.array([0.86, 0.90, 0.96], np.float32)
out = plate * (1 - m) + grey * m
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(f"{SP}/assets/bad_grey.png")
# the strip's last grab: the whole bad frame
bad = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
bad.alpha_composite(cap, (530, y0))
bad.convert("RGB").save(f"{SP}/assets/thumb_4.png")
print("reel stills done")
