"""copy the shared kit into assets/ and fonts/, crop sprites to their alpha box. Run from _work/4clvid/."""
import os
import shutil

from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
os.makedirs(f"{SP}/assets", exist_ok=True)
os.makedirs(f"{SP}/fonts", exist_ok=True)

im = Image.open(f"{WORK}/1.2/assets/claude.png").convert("RGBA")
im = im.crop(im.getchannel("A").getbbox())
if max(im.size) > 1000:
    im.thumbnail((1000, 1000), Image.LANCZOS)
im.save(f"{SP}/assets/claude.png")
print("claude", im.size)

shutil.copy(f"{WORK}/1clvid/assets/bg_dark.png", f"{SP}/assets/bg_dark.png")
for f in ("Inter-Regular", "Inter-SemiBold", "InterDisplay-Bold", "InterDisplay-ExtraBold", "SourceSerif4-Display"):
    shutil.copy(f"{WORK}/reel3/fonts/{f}.ttf", f"{SP}/fonts/{f}.ttf")
