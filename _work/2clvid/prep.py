"""copy the shared kit into assets/ and fonts/, crop sprites to their alpha box. Run from _work/2clvid/."""
import os
import shutil

from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
os.makedirs(f"{SP}/assets", exist_ok=True)
os.makedirs(f"{SP}/fonts", exist_ok=True)

SPRITES = {
    "claude": f"{WORK}/1.2/assets/claude.png",
    "chatgpt": f"{WORK}/../logos/chatgpt-logo-removebg-preview.png",
    "ic_claude": f"{WORK}/cl1/assets/ic_claude.png",
    "ic_chatgpt": f"{WORK}/cl1/assets/ic_chatgpt.png",
    "ic_deepseek": f"{WORK}/cl1/assets/ic_deepseek.png",
    "ic_gemini": f"{WORK}/cl1/assets/ic_gemini.png",
    "ic_grok": f"{WORK}/cl1/assets/ic_grok.png",
    "ic_kimi": f"{WORK}/cl1/assets/ic_kimi.png",
    "ic_perplexity": f"{WORK}/cl1/assets/ic_perplexity.png",
    "photoshop": f"{WORK}/../logos/photoshop.png",
}
for name, src in SPRITES.items():
    im = Image.open(src).convert("RGBA")
    im = im.crop(im.getchannel("A").getbbox())
    if max(im.size) > 1000:
        im.thumbnail((1000, 1000), Image.LANCZOS)
    im.save(f"{SP}/assets/{name}.png")
    print(name, im.size)

shutil.copy(f"{WORK}/1clvid/assets/bg_dark.png", f"{SP}/assets/bg_dark.png")
for f in ("Inter-Regular", "Inter-SemiBold", "InterDisplay-Bold", "InterDisplay-ExtraBold", "SourceSerif4-Display"):
    shutil.copy(f"{WORK}/reel3/fonts/{f}.ttf", f"{SP}/fonts/{f}.ttf")


# the user's logos on the same white squircle as the kit's ChatGPT icon, so they sit together on screen
import numpy as np

mask = Image.open(f"{SP}/assets/ic_chatgpt.png").getchannel("A")
for name, src in (("veo_ic", f"{WORK}/../logos/veo.png"), ("seedance_ic", f"{WORK}/../logos/seedance.png")):
    im = Image.open(src).convert("RGBA")
    a = np.array(im).astype(int)
    ink = (a[..., 3] > 40) & (a[..., :3].max(axis=2) - a[..., :3].min(axis=2) > 40)   # coloured pixels only: skips white and the grey edge
    ys, xs = np.where(ink)
    im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    im.thumbnail((330, 330), Image.LANCZOS)
    tile = Image.new("RGBA", mask.size, (255, 255, 255, 255))
    tile.alpha_composite(im, ((mask.width - im.width) // 2, (mask.height - im.height) // 2))
    tile.putalpha(mask)
    tile.save(f"{SP}/assets/{name}.png")

# the Claude app icon in green: terracotta -> green, the white spark stays
a = np.array(Image.open(f"{SP}/assets/ic_claude.png").convert("RGBA")).astype(float)
w = np.clip((a[..., 2] - 87) / (255 - 87), 0, 1)[..., None]
a[..., :3] = w * 255 + (1 - w) * np.array((34, 158, 88))
Image.fromarray(a.astype(np.uint8)).save(f"{SP}/assets/ic_claude_green.png")
