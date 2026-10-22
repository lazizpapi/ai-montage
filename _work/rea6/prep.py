"""REA 6 prep -> assets/.
- ustoz_logo.png (full logo, splash screen) and ustoz_mark.png (the U only, app icon): cropped from logos/ustoz-ai.jpg;
  the file is a transparent PNG despite its name.
- ai_claude.png / ai_gemini.png / ai_chatgpt.png: the three "AI" cards (Claude = the fixed app icon from _work/1.2;
  Gemini keeps its white background, it sits on a white card; ChatGPT is black on transparent).
- camera.png, video_edit.png, photoshop.png: the user's icons, cropped to alpha and scaled to <= 512 px.
- scr_ustoz.npy: creatives/ustozai-vid.MP4 (1320x2868 HEVC, 60 fps, full range) 0-7.6 s (home feed, then Mini Apps;
  Control Center comes down at ~17 s), at 29.97 fps, cover-scaled to SCR_W x SCR_H.
"""
import os
import subprocess

import numpy as np
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
SCR_W, SCR_H = 420, 912                     # 1320x2868 at 0.318


def ink_box(rgb, thr=240):
    a = np.asarray(rgb.convert("RGB")).min(2) < thr
    ys, xs = np.where(a)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def fit(im, m=512):
    im.thumbnail((m, m), Image.LANCZOS)
    return im


logo = Image.open(f"{ROOT}/logos/ustoz-ai.jpg").convert("RGBA")   # really a transparent PNG
bb = logo.getbbox()
logo.crop(bb).save(f"{SP}/assets/ustoz_logo.png")
# the U mark ends at the first empty row band above the wordmark
rows = np.asarray(logo)[..., 3].max(1) > 8
gap = next(y for y in range(bb[1] + 100, bb[3]) if not rows[y])
mk = logo.crop((0, 0, logo.width, gap))
mk.crop(mk.getbbox()).save(f"{SP}/assets/ustoz_mark.png")
print("logo", bb, "mark rows to", gap)

Image.open(f"{ROOT}/_work/1.2/assets/claude.png").convert("RGBA").save(f"{SP}/assets/ai_claude.png")
g = Image.open(f"{ROOT}/logos/gemini.png").convert("RGB")
gx0, gy0, gx1, gy1 = ink_box(g, 245)
g.crop((gx0, gy0, gx1, gy1)).save(f"{SP}/assets/ai_gemini.png")
for src, dst in (("logos/chatgpt-logo-removebg-preview.png", "ai_chatgpt"), ("emojis/camera.png", "camera"),
                 ("emojis/video-edit.png", "video_edit"), ("logos/photoshop.png", "photoshop")):
    im = Image.open(f"{ROOT}/{src}").convert("RGBA")
    fit(im.crop(im.getbbox())).save(f"{SP}/assets/{dst}.png")
    print(dst, im.getbbox())

geo = f"scale={SCR_W}:{SCR_H}:force_original_aspect_ratio=increase:flags=lanczos,crop={SCR_W}:{SCR_H}"
cmd = [FFMPEG, "-v", "error", "-ss", "0", "-t", "7.6", "-i", f"{ROOT}/creatives/ustozai-vid.MP4",
       "-vf", f"fps=30000/1001,scale=in_color_matrix=bt709:in_range=pc,format=rgb24,{geo}",
       "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
raw = subprocess.run(cmd, capture_output=True, check=True).stdout
arr = np.frombuffer(raw, np.uint8).reshape(-1, SCR_H, SCR_W, 3)
np.save(f"{SP}/assets/scr_ustoz.npy", arr)
print("scr_ustoz", arr.shape)
