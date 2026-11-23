"""2.5 (claude-course) prep: fonts, logos and Lucide icons into this folder.
python prep.py
All the logos are 2.1cc's prepared copies (Claude; Notion; Drive and Excel redrawn as vectors; Google G; Instagram; YouTube).
Lucide icons are collected from the other clips' src/lucide/ folders (no download)."""
import glob
import os
import shutil

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
for d in ("fonts", "assets", "src/lucide", "prev"):
    os.makedirs(f"{SP}/{d}", exist_ok=True)

for f in glob.glob(f"{WORK}/2.1cc/fonts/*.ttf"):
    shutil.copy(f, f"{SP}/fonts/")
for n in ("claude", "notion", "drive", "google", "excel", "instagram", "youtube"):
    shutil.copy(f"{WORK}/2.1cc/assets/{n}.png", f"{SP}/assets/{n}.png")

ICONS = ["user", "users", "file-text", "plus", "message-circle", "layout-template", "link", "search", "sparkles",
         "folder", "check", "x", "send", "paperclip", "settings-2"]
for name in ICONS:
    hits = sorted(glob.glob(f"{WORK}/*/src/lucide/{name}.svg"))
    if not hits:
        print("missing icon", name)
        continue
    shutil.copy(hits[0], f"{SP}/src/lucide/{name}.svg")
print(sorted(os.listdir(f"{SP}/assets")), len(os.listdir(f"{SP}/src/lucide")), "icons")
