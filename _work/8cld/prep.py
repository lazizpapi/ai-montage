"""8cld prep: fonts, logos and Lucide icons into this folder (all copied from finished pipelines; nothing new downloaded).
python prep.py"""
import glob
import os
import shutil

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
os.makedirs(f"{SP}/fonts", exist_ok=True)
os.makedirs(f"{SP}/assets", exist_ok=True)
os.makedirs(f"{SP}/src/lucide", exist_ok=True)

# fonts: the clusag set (Inter, Inter Display, Source Serif 4, Roboto)
for f in glob.glob(f"{WORK}/clusag5/fonts/*.ttf"):
    shutil.copy(f, f"{SP}/fonts/")

# logos: Claude's fixed copy, the matched squircle set (cl1)
shutil.copy(f"{WORK}/clusag5/assets/claude.png", f"{SP}/assets/claude.png")
for n in ["claude", "chatgpt", "gemini"]:
    shutil.copy(f"{WORK}/cl1/assets/ic_{n}.png", f"{SP}/assets/ic_{n}.png")
for n in ["notion", "calendly"]:      # the clusag3 crops, for the Connectors tile
    shutil.copy(f"{WORK}/clusag3/assets/{n}.png", f"{SP}/assets/{n}.png")

# Lucide icons, copied from whichever pipeline already has them
NEED = ["github", "check", "sparkles", "chevron-down", "calendar", "lock", "message-circle", "layout-template"]   # the last two: the kit's rail
for n in NEED:
    hits = [h for h in glob.glob(f"{WORK}/*/src/lucide/{n}.svg") if os.path.basename(os.path.dirname(os.path.dirname(os.path.dirname(h)))) != "8cld"]
    if not hits:
        print("missing icon", n)
        continue
    shutil.copy(hits[0], f"{SP}/src/lucide/{n}.svg")
print(len(os.listdir(f"{SP}/src/lucide")), "icons")
