"""2 (Claude Code course, sourses/caludec/2.mp4) prep: fonts, logos and Lucide icons into this folder, then clip 1's held last page
cut into two sprites with clip 1's own render.py (c1_sprites.py, run in its own process so the kit keeps 1ccd's folder there).
python prep.py
Claude's tile and the fonts are 1ccd's copies; the Anthropic mark is 1cld's cut-out (844x600). Lucide icons are collected from the
other clips' src/ folders (no download)."""
import glob
import os
import shutil
import subprocess
import sys

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
for d in ("fonts", "assets", "src/lucide", "prev"):
    os.makedirs(f"{SP}/{d}", exist_ok=True)

for f in glob.glob(f"{WORK}/1ccd/fonts/*.ttf"):
    shutil.copy(f, f"{SP}/fonts/")
shutil.copy(f"{WORK}/1ccd/assets/claude.png", f"{SP}/assets/claude.png")
shutil.copy(f"{WORK}/1cld/assets/anthropic.png", f"{SP}/assets/anthropic.png")

ICONS = ["user", "laptop", "server", "bot", "map-pin", "pencil", "plus", "x", "check", "folder", "message-circle", "book-open",
         "layout-template", "chevron-down"]
for name in ICONS:
    hits = sorted(glob.glob(f"{WORK}/*/src/lucide/{name}.svg"))
    hits = [h for h in hits if os.path.normpath(h).split(os.sep)[-4] != "2ccd"]
    if not hits:
        print("missing icon", name)
        continue
    shutil.copy(hits[0], f"{SP}/src/lucide/{name}.svg")
print(sorted(os.listdir(f"{SP}/assets")), len(os.listdir(f"{SP}/src/lucide")), "icons")

env = dict(os.environ, PYTHONUTF8="1")
subprocess.run([sys.executable, f"{SP}/c1_sprites.py"], check=True, env=env)
