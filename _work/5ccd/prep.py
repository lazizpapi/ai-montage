"""5ccd assets: the clusag fonts, Claude's tile and the Lucide icons this clip uses, copied from the neighbour pipelines.
python prep.py"""
import glob
import os
import shutil

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
for d in ("fonts", "assets", "src/lucide", "prev"):
    os.makedirs(f"{SP}/{d}", exist_ok=True)
for f in glob.glob(f"{WORK}/1ccd/fonts/*.ttf"):
    shutil.copy(f, f"{SP}/fonts/")
shutil.copy(f"{WORK}/1ccd/assets/claude.png", f"{SP}/assets/claude.png")
ICONS = ["laptop", "chevron-down", "message-circle", "user", "check", "folder", "x", "sparkles", "settings-2", "search", "plus",
         "monitor", "file-text", "send", "list"]
have = {os.path.basename(p)[:-4]: p for p in glob.glob(f"{WORK}/*/src/lucide/*.svg")}
for n in ICONS:
    if n in have:
        shutil.copy(have[n], f"{SP}/src/lucide/{n}.svg")
    else:
        print("missing icon:", n)
print("lucide available in the workspace:", len(have))
print(sorted(have))
