"""3cld prep: fonts, logos and Lucide icons into this folder (all from earlier pipelines; nothing downloaded).
Four icons no pipeline had (folder, ghost, square-terminal, lock-open) are written by hand in Lucide's style in src/handmade/.
python prep.py"""
import glob
import os
import shutil

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
for d in ("fonts", "assets", "src/lucide"):
    os.makedirs(f"{SP}/{d}", exist_ok=True)

for f in glob.glob(f"{WORK}/clusag5/fonts/*.ttf"):          # Inter, Inter Display, Source Serif 4, Roboto
    shutil.copy(f, f"{SP}/fonts/")
shutil.copy(f"{WORK}/clusag5/assets/claude.png", f"{SP}/assets/claude.png")   # Claude's fixed orange tile

NEED = ["globe", "search", "sparkles", "lock", "user", "timer", "dollar-sign", "check", "crown", "brain-circuit", "list",
        "message-circle", "layout-template"]          # the last two: the claude.ai rail (kit draw_rail)
for n in NEED:
    hits = [h for h in glob.glob(f"{WORK}/*/src/lucide/{n}.svg") if os.path.basename(os.path.dirname(os.path.dirname(os.path.dirname(h)))) != "3cld"]
    if not hits:
        print("missing icon", n)
        continue
    shutil.copy(hits[0], f"{SP}/src/lucide/{n}.svg")
for f in glob.glob(f"{SP}/src/handmade/*.svg"):
    shutil.copy(f, f"{SP}/src/lucide/")
print(len(os.listdir(f"{SP}/src/lucide")), "icons")
