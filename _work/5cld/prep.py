"""5cld prep: fonts, logos and Lucide icons into this folder (nothing to cut out).
python prep.py"""
import glob
import os
import shutil

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
for d in ("fonts", "assets", "src/lucide", "prev"):
    os.makedirs(f"{SP}/{d}", exist_ok=True)

# fonts: the clusag set (Inter, Inter Display, Source Serif 4, Roboto)
for f in glob.glob(f"{WORK}/clusag5/fonts/*.ttf"):
    shutil.copy(f, f"{SP}/fonts/")

# logos: Claude's fixed orange tile (clusag) and the squircle Claude (cl1's matched set)
shutil.copy(f"{WORK}/clusag5/assets/claude.png", f"{SP}/assets/claude.png")
shutil.copy(f"{WORK}/cl1/assets/ic_claude.png", f"{SP}/assets/ic_claude.png")

# Lucide icons used here, copied from whichever pipeline already has them
NEED = ["message-circle", "message-square-text", "plus", "graduation-cap", "laptop", "file-text", "book-open", "layout-template",
        "check", "sparkles", "paperclip", "lock", "search"]
for n in NEED:
    hits = glob.glob(f"{WORK}/*/src/lucide/{n}.svg")
    if not hits:
        print("missing icon", n)
        continue
    shutil.copy(hits[0], f"{SP}/src/lucide/{n}.svg")
print(len(os.listdir(f"{SP}/src/lucide")), "icons,", len(os.listdir(f"{SP}/fonts")), "fonts")
