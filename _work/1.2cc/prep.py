r"""1.2 (claude-course) prep: fonts, the Claude tile, the Anthropic mark and Lucide icons into this folder.
python prep.py
- Claude: clusag5's fixed tile. Anthropic: 1cld's cut-out A\ mark (from the user's logos/anthropic.png), copied as it is.
- The Computer Use settings screenshot (creatives/computer-use-settings.png) is a layout reference only: rebuilt in render.py
  (1.1cc's en_page row).
- eye, bank card, shield and upload tray are drawn in render.py (no Lucide file for them in the workspace)."""
import glob
import os
import shutil

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
ROOT = os.path.dirname(WORK)
for d in ("fonts", "assets", "src/lucide", "prev"):
    os.makedirs(f"{SP}/{d}", exist_ok=True)

for f in glob.glob(f"{WORK}/clusag5/fonts/*.ttf"):
    shutil.copy(f, f"{SP}/fonts/")
shutil.copy(f"{WORK}/clusag5/assets/claude.png", f"{SP}/assets/claude.png")
shutil.copy(f"{WORK}/1cld/assets/anthropic.png", f"{SP}/assets/anthropic.png")

NEED = ["stethoscope", "key-round", "file-text", "folder", "image", "lock", "message-square-text", "x", "check", "user",
        "badge-check", "monitor", "settings-2"]
for n in NEED:
    hits = glob.glob(f"{WORK}/*/src/lucide/{n}.svg")
    if not hits:
        print("missing icon", n)
        continue
    shutil.copy(hits[0], f"{SP}/src/lucide/{n}.svg")
print(len(os.listdir(f"{SP}/src/lucide")), "icons")
