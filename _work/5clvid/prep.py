"""copy the shared kit into assets/ and fonts/, crop sprites to their alpha box. Run from _work/5clvid/."""
import os
import shutil
import urllib.request

from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
os.makedirs(f"{SP}/assets", exist_ok=True)
os.makedirs(f"{SP}/fonts", exist_ok=True)

# 👋 Microsoft Fluent Emoji (MIT), 3D
WAVE = "https://raw.githubusercontent.com/microsoft/fluentui-emoji/main/assets/Waving%20hand/Default/3D/waving_hand_3d_default.png"
if not os.path.exists(f"{SP}/assets/wave_raw.png"):
    urllib.request.urlretrieve(WAVE, f"{SP}/assets/wave_raw.png")

SPRITES = {"claude": f"{WORK}/1.2/assets/claude.png", "wave": f"{SP}/assets/wave_raw.png"}
for name, src in SPRITES.items():
    im = Image.open(src).convert("RGBA")
    im = im.crop(im.getchannel("A").getbbox())
    if max(im.size) > 1000:
        im.thumbnail((1000, 1000), Image.LANCZOS)
    im.save(f"{SP}/assets/{name}.png")
    print(name, im.size)

shutil.copy(f"{WORK}/1clvid/assets/bg_dark.png", f"{SP}/assets/bg_dark.png")
for f in ("avatar", "bell", "chevron", "dislike", "like", "like_filled"):    # rea5's channel card, your real channel
    shutil.copy(f"{WORK}/rea5/assets/{f}.png", f"{SP}/assets/{f}.png")
for f in ("Inter-Regular", "Inter-SemiBold", "InterDisplay-Bold", "InterDisplay-ExtraBold", "SourceSerif4-Display"):
    shutil.copy(f"{WORK}/reel3/fonts/{f}.ttf", f"{SP}/fonts/{f}.ttf")
for f in ("Roboto-Bold", "Roboto-Medium", "Roboto-Regular"):
    shutil.copy(f"{WORK}/rea5/fonts/{f}.ttf", f"{SP}/fonts/{f}.ttf")
