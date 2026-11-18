"""cldinst1 prep: the user's logos -> 512 px app tiles in assets/, his avatar from the footage, the previous video's thumbnail.
python prep.py"""
import os
import subprocess

import numpy as np
from PIL import Image, ImageChops, ImageDraw

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
A = f"{SP}/assets"
os.makedirs(A, exist_ok=True)
N = 512
SS = 4


def squircle_mask(n=N, r=0.225):
    m = Image.new("L", (n * SS, n * SS), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, n * SS - 1, n * SS - 1], radius=int(n * SS * r), fill=255)
    return m.resize((n, n), Image.LANCZOS)


MASK = squircle_mask()


def tile(bg, art=None, scale=0.62):
    """a squircle tile filled with bg (colour or an RGB image) with art (RGBA) centred at scale of the tile width"""
    base = Image.new("RGBA", (N, N), bg + (255,)) if isinstance(bg, tuple) else bg.convert("RGBA").resize((N, N), Image.LANCZOS)
    if art is not None:
        art = art.crop(art.getchannel("A").getbbox())
        k = N * scale / max(art.size)
        art = art.resize((max(1, round(art.width * k)), max(1, round(art.height * k))), Image.LANCZOS)
        base.alpha_composite(art, ((N - art.width) // 2, (N - art.height) // 2))
    base.putalpha(ImageChops.multiply(base.getchannel("A"), MASK))
    return base


# Instagram: already a squircle with real alpha
im = Image.open(f"{ROOT}/logos/instagram.webp").convert("RGBA")
im.crop(im.getchannel("A").getbbox()).resize((N, N), Image.LANCZOS).save(f"{A}/instagram.png")

# Meta: opaque PNG with a baked checkerboard. Alpha from how blue a pixel is, colour kept.
m = np.asarray(Image.open(f"{ROOT}/logos/meta.png").convert("RGB")).astype(np.float32)
sat = m.max(2) - m.min(2)
alpha = np.clip((sat - 40) / 60, 0, 1)
rgb = m.copy()
rgb[alpha < 1] = [0, 100, 224]            # edge pixels take the logo's blue, so no grey fringe
meta = Image.fromarray(np.dstack([rgb, alpha * 255]).astype(np.uint8), "RGBA")
meta = meta.resize((meta.width * 2, meta.height * 2), Image.LANCZOS)
meta.crop(meta.getchannel("A").getbbox()).save(f"{A}/meta_logo.png")
tile((255, 255, 255), meta, 0.7).save(f"{A}/meta.png")

# ManyChat: black glyph on a white square -> white tile
tile(Image.open(f"{ROOT}/logos/manychat.png")).save(f"{A}/manychat.png")

# ChatPlace: its gradient squircle sits inside a white circle; cut the squircle out
cp = Image.open(f"{ROOT}/logos/chatplace.png").convert("RGBA")
a = np.asarray(cp).astype(np.int32)
col = (a[..., 3] > 200) & ((a[..., :3].max(2) - a[..., :3].min(2)) > 40)
ys, xs = np.where(col)
box = (int(xs.min()) + 3, int(ys.min()) + 3, int(xs.max()) - 2, int(ys.max()) - 2)
inner = cp.crop(box).convert("RGB")
tile(inner).save(f"{A}/chatplace.png")
print("chatplace inner", box)

# the kit's squircle icons
for n in ("claude", "chatgpt", "gemini"):
    Image.open(f"{ROOT}/_work/cl1/assets/ic_{n}.png").convert("RGBA").resize((N, N), Image.LANCZOS).save(f"{A}/{n}.png")

# Telegram: the round logo on a tile of its own blue
tg = Image.open(f"{ROOT}/logos/telegram.png").convert("RGBA")
blue = tuple(int(v) for v in np.asarray(tg)[tg.height // 2, 8, :3])
tile(blue, tg, 1.0).save(f"{A}/telegram.png")
tile((255, 255, 255), Image.open(f"{ROOT}/logos/youtube.png").convert("RGBA"), 0.62).save(f"{A}/youtube.png")
tile((255, 255, 255), Image.open(f"{ROOT}/logos/notion.png").convert("RGBA"), 0.62).save(f"{A}/notion.png")

# the previous video's thumbnail
Image.open(f"{ROOT}/creatives/claude-telegram-thumb.jpg").convert("RGB").save(f"{A}/thumb.png")

# avatars from the user's own screenshots (2026-11-12: "dont use my cute pout pic use these"; v1 cropped his face from the footage)
def circle(path, cx, cy, r, out, n=400):
    im = Image.open(path).convert("RGB").crop((cx - r, cy - r, cx + r, cy + r)).resize((n, n), Image.LANCZOS).convert("RGBA")
    cm = Image.new("L", (n * 4, n * 4), 0)
    ImageDraw.Draw(cm).ellipse([6, 6, n * 4 - 7, n * 4 - 7], fill=255)
    im.putalpha(cm.resize((n, n), Image.LANCZOS))
    im.save(f"{A}/{out}.png")


circle(f"{ROOT}/creatives/insta-xondamir-profile.png", 177, 310, 124, "avatar")       # his Instagram / Telegram / YouTube picture
circle(f"{ROOT}/creatives/insta-ustozai-profile.webp", 179, 307, 124, "ustoz")         # Ustoz AI, inside the story ring

sheet = Image.new("RGB", (6 * 260, 2 * 260), (20, 21, 26))
for i, n in enumerate(["instagram", "meta", "manychat", "chatplace", "claude", "chatgpt", "gemini", "telegram", "youtube", "notion", "avatar", "ustoz"]):
    t = Image.open(f"{A}/{n}.png").convert("RGBA")
    t.thumbnail((240, 240))
    sheet.paste(t, (i % 6 * 260 + 10, i // 6 * 260 + 10), t)
sheet.save(f"{SP}/prev/tiles.jpg", quality=92)
print("ok")
