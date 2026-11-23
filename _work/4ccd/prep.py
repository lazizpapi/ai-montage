"""4 (Claude Code course, sourses/caludec/4.mp4) prep: fonts, Claude's tile, the Anthropic mark and Lucide icons into this folder.
python prep.py
The fonts and Claude's tile are clip 1's copies (_work/1ccd); the Anthropic A\\ mark is 1cld's cut-out (844x600). Lucide icons are
collected from the other clips' src/ folders (no download). GitHub has no logo file: its Lucide outline is drawn on a black squircle."""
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
shutil.copy(f"{WORK}/1cld/assets/anthropic.png", f"{SP}/assets/anthropic.png")

ICONS = ["user", "folder", "file-text", "check", "x", "plus", "list", "github", "server", "link", "map-pin", "thumbs-up",
         "laptop", "monitor", "calendar", "book-open", "square-terminal", "sparkles", "power", "list-checks", "clipboard-list",
         "chevron-down", "message-circle"]
for name in ICONS:
    hits = [h for h in sorted(glob.glob(f"{WORK}/*/src/lucide/{name}.svg")) + sorted(glob.glob(f"{WORK}/*/src/handmade/{name}.svg"))
            if os.sep + "4ccd" + os.sep not in h and "/4ccd/" not in h.replace("\\", "/")]
    if not hits:
        print("missing icon", name)
        continue
    shutil.copy(hits[0], f"{SP}/src/lucide/{name}.svg")
print(sorted(os.listdir(f"{SP}/assets")), sorted(os.listdir(f"{SP}/fonts")), len(os.listdir(f"{SP}/src/lucide")), "icons")


def crop_alpha(src, dst, pad=0.02):
    from PIL import Image
    im = Image.open(src).convert("RGBA")
    box = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    im = im.crop(box)
    p = int(max(im.size) * pad)
    out = Image.new("RGBA", (im.width + 2 * p, im.height + 2 * p), (0, 0, 0, 0))
    out.paste(im, (p, p))
    out.save(dst)
    print(os.path.basename(dst), out.size)


# the user's logos (2026-11-23, real alpha): GitHub's mark (the cat cut out of the dark disc) and Apple's
ROOT = os.path.dirname(WORK)
crop_alpha(f"{ROOT}/logos/github.png", f"{SP}/assets/github.png")
crop_alpha(f"{ROOT}/logos/apple.png", f"{SP}/assets/apple.png")
