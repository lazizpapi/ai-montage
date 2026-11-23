"""4cld prep: the clusag fonts, Claude's tile and the Lucide icons this clip uses, copied into this folder.
python prep.py"""
import glob
import os
import shutil

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)

for f in glob.glob(f"{WORK}/clusag5/fonts/*.ttf"):          # Inter, Inter Display, Source Serif 4, Roboto
    shutil.copy(f, f"{SP}/fonts/")
shutil.copy(f"{WORK}/clusag5/assets/claude.png", f"{SP}/assets/claude.png")   # Claude's orange tile (fixed copy)

NEED = ["user", "book-open", "message-circle", "file-text", "paperclip", "plus", "square-pen", "check", "lightbulb"]
for n in NEED:
    hits = glob.glob(f"{WORK}/*/src/lucide/{n}.svg")
    if not hits:
        print("missing icon", n)
        continue
    shutil.copy(hits[0], f"{SP}/src/lucide/{n}.svg")
print(len(os.listdir(f"{SP}/src/lucide")), "icons")
