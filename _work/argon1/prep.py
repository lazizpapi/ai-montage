"""argon1 assets -> assets/
- claude.png (the fixed copy from _work/1.2), chatgpt.png (the knot, cropped), drink.png (🥤 cup with straw) /
  popcorn.png (Fluent 3D, MIT). The first pick, ☕ hot_beverage, was a lavender cup seen from above: it read as
  neither coffee nor the white/blue look, so 🥤 + 🍿 (a cinema pair) replaced it.
- game1..3.npy: the user's three screen recordings (2940x1912 Mac captures, 58-60 fps), the window title bar cropped
  off (y 170-1824 = exactly 16:9, which also drops the "Controls" hint line), scaled to the 1280x720 carousel card (2: 1792x1008),
  RGB, 29.97 fps. 1 = Wizard Chess 3D, 2 = Comet Pop arcade, 3 = 3D GPU fur creature. If a source is missing,
  render.py draws a placeholder card in its place.
usage: python prep.py            (all)   |   python prep.py games   (only the recordings)"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image

ROOT = "/Users/smartbook/Documents/ai-montage"
SP = os.path.dirname(os.path.abspath(__file__))
A = f"{SP}/assets"
CARD_W, CARD_H = 1280, 720
GAME_SECONDS = 8.0
GAME_SRC = {1: "Screen Recording 2026-10-21 at 16.43.18 (online-video-cutter.com).mp4",
            2: "Screen Recording 2026-10-21 at 16.44.41 (online-video-cutter.com).mp4",
            3: "Screen Recording 2026-10-21 at 16.45.16 (online-video-cutter.com).mp4"}
GAME_CROP = "crop=2940:1654:0:170"   # below the window title bar; 2940/1654 = 16:9
GAME_RES = {1: (1280, 720), 2: (1792, 1008), 3: (1280, 720)}   # 2 is stored at 1.4x: render zooms into its cabinet screen
try:
    import imageio_ffmpeg
    FF = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FF = "ffmpeg"


def crop_alpha(im):
    return im.crop(im.split()[3].getbbox())


def stills():
    Image.open(f"{ROOT}/_work/1.2/assets/claude.png").convert("RGBA").save(f"{A}/claude.png")
    crop_alpha(Image.open(f"{ROOT}/logos/chatgpt-logo-removebg-preview.png").convert("RGBA")).save(f"{A}/chatgpt.png")
    for src, dst in (("cup_with_straw", "drink"), ("popcorn", "popcorn")):
        crop_alpha(Image.open(f"{A}/{src}.png").convert("RGBA")).save(f"{A}/{dst}.png")
    print("stills ok")


def games():
    for i in (1, 2, 3):
        src = f"{ROOT}/sources/argon/{GAME_SRC[i]}"
        if not os.path.exists(src):
            print(f"game{i}: no recording yet -> placeholder")
            continue
        gw, gh = GAME_RES[i]
        vf = (f"fps=30000/1001,{GAME_CROP},scale={gw}:{gh}:flags=lanczos:in_color_matrix=bt709:in_range=tv,"
              "format=rgb24")   # the captures are tagged bt709 / tv range
        raw = subprocess.run([FF, "-v", "error", "-i", src, "-t", f"{GAME_SECONDS}", "-vf", vf,
                              "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
        arr = np.frombuffer(raw, np.uint8).reshape(-1, gh, gw, 3)
        np.save(f"{A}/game{i}.npy", arr)
        print(f"game{i}: {len(arr)} frames from {os.path.basename(src)}")


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] != "games":
        stills()
    games()
