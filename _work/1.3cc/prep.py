"""1.3 (claude-course) prep: fonts, logos and Lucide icons into this folder.
python prep.py
- Claude's tile (clusag5's fixed copy); the dock apps on the monitor from 1.1cc (meta, youtube, premiere).
- The hub's app tiles: cldinst1's matched 512 px squircles (Notion, Instagram, YouTube) + the Google G (cldinst8) put on a white
  squircle cut from the Notion tile's own alpha, so all four match.
- The Computer Use settings screenshot (creatives/computer-use-settings.png) is a layout reference only: rebuilt in render.py."""
import glob
import os
import shutil

import numpy as np
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
ROOT = os.path.dirname(WORK)
for d in ("fonts", "assets", "src/lucide", "prev"):
    os.makedirs(f"{SP}/{d}", exist_ok=True)

for f in glob.glob(f"{WORK}/clusag5/fonts/*.ttf"):
    shutil.copy(f, f"{SP}/fonts/")
shutil.copy(f"{WORK}/clusag5/assets/claude.png", f"{SP}/assets/claude.png")
for n in ("meta", "youtube", "premiere"):
    shutil.copy(f"{WORK}/1.1cc/assets/{n}.png", f"{SP}/assets/{n}.png")
for n in ("notion", "instagram", "youtube"):
    shutil.copy(f"{WORK}/cldinst1/assets/{n}.png", f"{SP}/assets/app_{n}.png")

# the Google tile: a white squircle with the Notion tile's exact outline, the G at 56 % of it
tile = np.asarray(Image.open(f"{WORK}/cldinst1/assets/notion.png").convert("RGBA")).copy()
tile[..., :3] = 255
tile = Image.fromarray(tile)
g = Image.open(f"{WORK}/cldinst8/assets/google_g.png").convert("RGBA")
a = np.asarray(g)[..., 3]
ys, xs = np.where(a > 8)
g = g.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
k = 0.56 * tile.width / max(g.size)
g = g.resize((round(g.width * k), round(g.height * k)), Image.LANCZOS)
tile.alpha_composite(g, ((tile.width - g.width) // 2, (tile.height - g.height) // 2))
tile.save(f"{SP}/assets/app_google.png")
print("app_google", tile.size)

NEED = ["user", "monitor", "folder", "check", "x", "book-open", "link", "settings-2", "mouse-pointer-2"]
for n in NEED:
    hits = glob.glob(f"{WORK}/*/src/lucide/{n}.svg")
    if not hits:
        print("missing icon", n)
        continue
    shutil.copy(hits[0], f"{SP}/src/lucide/{n}.svg")
print(len(os.listdir(f"{SP}/src/lucide")), "icons")
