"""7cld prep: the clusag fonts, Claude's tile and the Lucide icons this clip uses, copied into this folder.
The bed, moon, sun and loop arrow are drawn in render.py (no SVGs needed).
python prep.py"""
import glob
import os
import shutil

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
for d in ("fonts", "assets", "src/lucide"):
    os.makedirs(f"{SP}/{d}", exist_ok=True)

# fonts: the clusag set (Inter, Inter Display, Source Serif 4, Roboto)
for f in glob.glob(f"{WORK}/clusag5/fonts/*.ttf"):
    shutil.copy(f, f"{SP}/fonts/")

# Claude's fixed orange tile (clusag) and the matched squircle
shutil.copy(f"{WORK}/clusag5/assets/claude.png", f"{SP}/assets/claude.png")
shutil.copy(f"{WORK}/cl1/assets/ic_claude.png", f"{SP}/assets/ic_claude.png")

NEED = ["calendar", "users", "handshake", "laptop", "user", "check", "sparkles", "mouse-pointer-2", "timer", "bell", "zap"]
for n in NEED:
    hits = glob.glob(f"{WORK}/*/src/lucide/{n}.svg")
    if not hits:
        print("missing icon", n)
        continue
    shutil.copy(hits[0], f"{SP}/src/lucide/{n}.svg")
print(len(os.listdir(f"{SP}/src/lucide")), "icons,", len(os.listdir(f"{SP}/fonts")), "fonts")
