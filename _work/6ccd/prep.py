"""1 (Claude Code course, sourses/caludec/1.mp4) prep: fonts, logos and Lucide icons into this folder.
python prep.py
Claude's tile and the fonts are 2.5cc's copies; the VS Code logo and the user's Antigravity mark (logos/antigravity.png, sent
2026-11-23, real alpha) are cropped to their alpha box. Lucide icons are collected from the other clips' src/ folders (no download)."""
import glob
import os
import shutil

from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
ROOT = os.path.dirname(WORK)
for d in ("fonts", "assets", "src/lucide", "prev"):
    os.makedirs(f"{SP}/{d}", exist_ok=True)

for f in glob.glob(f"{WORK}/2.5cc/fonts/*.ttf"):
    shutil.copy(f, f"{SP}/fonts/")
shutil.copy(f"{WORK}/2.5cc/assets/claude.png", f"{SP}/assets/claude.png")


def crop_alpha(src, dst, pad=0.02):
    im = Image.open(src).convert("RGBA")
    a = im.getchannel("A").point(lambda v: 255 if v > 8 else 0)
    box = a.getbbox()
    im = im.crop(box)
    p = int(max(im.size) * pad)
    out = Image.new("RGBA", (im.width + 2 * p, im.height + 2 * p), (0, 0, 0, 0))
    out.paste(im, (p, p))
    out.save(dst)
    print(os.path.basename(dst), out.size)


crop_alpha(f"{ROOT}/logos/vs-logo-removebg-preview.png", f"{SP}/assets/vscode.png")
crop_alpha(f"{ROOT}/logos/antigravity.png", f"{SP}/assets/antigravity_small.png")


def upscale_logo(src, dst, k=4):
    """a small logo with smooth colours: colours bled past the edge and upscaled bicubic; the alpha rebuilt sharp
    (x2k bicubic + a ~0.9 source-px blur, threshold, 2x box down)"""
    import numpy as np
    from PIL import ImageFilter
    im = Image.open(src).convert("RGBA")
    a = np.asarray(im.getchannel("A"), np.float32) / 255
    rgb = np.asarray(im.convert("RGB"), np.float32)
    # bleed: fill the transparent area with the average of opaque neighbours, a few passes
    w8 = (a > 0.5).astype(np.float32)
    acc = rgb * w8[..., None]
    for _ in range(12):
        s = sum(np.roll(np.roll(acc, dy, 0), dx, 1) for dy in (-1, 0, 1) for dx in (-1, 0, 1))
        n = sum(np.roll(np.roll(w8, dy, 0), dx, 1) for dy in (-1, 0, 1) for dx in (-1, 0, 1))
        fill = (w8 == 0) & (n > 0)
        acc[fill] = s[fill] / n[fill][:, None]
        w8 = np.where(fill, 1.0, w8)
    col = Image.fromarray(acc.clip(0, 255).astype(np.uint8)).resize((im.width * k, im.height * k), Image.BICUBIC)
    big = im.getchannel("A").resize((im.width * k * 2, im.height * k * 2), Image.BICUBIC)
    big = big.filter(ImageFilter.GaussianBlur(0.9 * k * 2 / 2))
    big = big.point(lambda v: 255 if v >= 128 else 0)
    alpha = big.resize((im.width * k, im.height * k), Image.BOX)
    out = col.convert("RGBA")
    out.putalpha(alpha)
    out.save(dst)
    print(os.path.basename(dst), out.size)


upscale_logo(f"{SP}/assets/antigravity_small.png", f"{SP}/assets/antigravity.png")

ICONS = ["user", "users", "zap", "folder", "ghost", "timer", "bot", "sparkles", "graduation-cap", "calendar", "monitor",
         "laptop", "square-terminal", "check", "x", "plus", "search", "settings-2", "message-circle", "list", "file-text",
         "book-open", "lightbulb", "send", "paperclip", "layout-template", "chevron-down"]
for name in ICONS:
    hits = [h for h in sorted(glob.glob(f"{WORK}/*/src/lucide/{name}.svg")) + sorted(glob.glob(f"{WORK}/*/src/handmade/{name}.svg")) if os.path.basename(os.path.dirname(os.path.dirname(os.path.dirname(h)))) != "1ccd"]
    if not hits:
        print("missing icon", name)
        continue
    shutil.copy(hits[0], f"{SP}/src/lucide/{name}.svg")
print(sorted(os.listdir(f"{SP}/assets")), len(os.listdir(f"{SP}/src/lucide")), "icons")
