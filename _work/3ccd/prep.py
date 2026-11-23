"""3 (Claude Code course, sourses/caludec/3.mp4) prep: fonts, Claude's tile and Lucide icons into this folder.
python prep.py            fonts, tile, icons (1ccd's copies, no download)
python prep.py c2last     clip 2's last frame (rendered with _work/2ccd/render.py, imported read-only) -> assets/c2_last.png:
                          this clip opens on it (clip 2 ends held on its Cloud page)."""
import glob
import os
import shutil
import sys

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
ROOT = os.path.dirname(WORK)
for d in ("fonts", "assets", "src/lucide", "prev"):
    os.makedirs(f"{SP}/{d}", exist_ok=True)

if len(sys.argv) > 1 and sys.argv[1] == "c2last":
    # import clip 2's renderer in-process (it writes nothing unless its CLI is used) and render its last frame
    sys.path.insert(0, f"{WORK}/2ccd")
    os.chdir(f"{WORK}/2ccd")
    import render as r2   # noqa: E402
    t = (r2.NFRAMES - 1) / r2.FPS
    im = r2.still(t)
    im.save(f"{SP}/assets/c2_last.png")
    print("clip 2 last frame", r2.NFRAMES - 1, f"t={t:.3f}", im.size, "-> assets/c2_last.png")
    sys.exit()

for f in glob.glob(f"{WORK}/1ccd/fonts/*.ttf"):
    shutil.copy(f, f"{SP}/fonts/")
shutil.copy(f"{WORK}/1ccd/assets/claude.png", f"{SP}/assets/claude.png")
ICONS = ["monitor", "laptop", "bot", "check", "x", "user", "chevron-down"]
for name in ICONS:
    hits = sorted(glob.glob(f"{WORK}/1ccd/src/lucide/{name}.svg")) + sorted(glob.glob(f"{WORK}/*/src/lucide/{name}.svg"))
    hits = [h for h in hits if "3ccd" not in h]
    if not hits:
        print("missing icon", name)
        continue
    shutil.copy(hits[0], f"{SP}/src/lucide/{name}.svg")
print(sorted(os.listdir(f"{SP}/assets")), sorted(os.listdir(f"{SP}/src/lucide")))
