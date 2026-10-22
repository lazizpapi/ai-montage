"""REA 4 assets: the four site screenshots (creatives/*.png, iPad screenshots) cropped to clean page images, the
Duolingo welcome screen for the phone, and the Claude tile (copied from rea1, starburst hole already filled).

Crops: YouTube loses its browser bar (top 142 px); all lose the iPad home pill (bottom 90 px) and the left edge
(40 px, a stage-manager handle). Each is then cut to PAGE_ASPECT from the top (taller ones) or from the left (wider
ones) and saved 1000 px wide = 2x its size in the browser window.
"""
import os
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
PAGE_ASPECT = 1.85
OUT_W = 1000
TOPS = {"youtube-home": 142}

for name in ["youtube-home", "airbnb", "spotify", "netflix"]:
    im = Image.open(f"{ROOT}/creatives/{name}.png").convert("RGB")
    w, h = im.size
    im = im.crop((40, TOPS.get(name, 0), w, h - 90))
    w, h = im.size
    if w / h < PAGE_ASPECT:
        im = im.crop((0, 0, w, round(w / PAGE_ASPECT)))
    else:
        nw = round(h * PAGE_ASPECT)
        im = im.crop((0, 0, nw, h))         # keep the left edge (logos live there)
    im = im.resize((OUT_W, round(OUT_W / PAGE_ASPECT)), Image.LANCZOS)
    im.save(f"{SP}/assets/page_{name.split('-')[0]}.png")
    print(name, "->", im.size)

Image.open(f"{ROOT}/creatives/duolingo-screen.png").convert("RGB").save(f"{SP}/assets/duo_screen.png")
print("duo_screen", Image.open(f"{SP}/assets/duo_screen.png").size)
