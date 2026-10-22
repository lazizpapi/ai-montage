"""1.1b v2 asset prep (B-roll opening).

- assets/bg_paper.png: the user's blue crumpled paper (portrait 736x1308), rotated to landscape and scaled to
  2400x1350 (canvas with room for the camera moves), plus fine grain so the upscale doesn't look soft.
- assets/st_<name>.png: each character cropped to its alpha box, scaled to 600 px tall, no outline (the user
  asked for none) - ready to draw at any size.
- assets/st_money.png: a stack of banknotes drawn in the same glossy emoji style (stand-in until a real one comes).
"""
import os

import numpy as np
import skia
from PIL import Image, ImageFilter

SP = os.path.dirname(os.path.abspath(__file__))
A, SRC = f"{SP}/assets", f"{SP}/src"
os.makedirs(A, exist_ok=True)
rng = np.random.default_rng(5)

# ---------------------------------------------------------------- background
bg = Image.open(f"{SRC}/bg_paper_portrait.png").convert("RGB").transpose(Image.ROTATE_90)
bg = bg.resize((2400, 1350), Image.LANCZOS)
arr = np.asarray(bg).astype(np.float32)
g = rng.normal(0, 1, arr.shape[:2]).astype(np.float32)
g = np.asarray(Image.fromarray(((g * 40) + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) - 128
arr += (g / 40 * 3.0)[..., None]
Image.fromarray(arr.clip(0, 255).astype(np.uint8)).save(f"{A}/bg_paper.png")


# ---------------------------------------------------------------- stickers
def sticker(img, out, height=600, edge=0.035, pad=0.06, outline=True):
    img = img.convert("RGBA")
    img = img.crop(img.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox())
    s = height / img.height
    img = img.resize((max(1, round(img.width * s)), height), Image.LANCZOS)
    p = round(height * pad)
    canvas = Image.new("RGBA", (img.width + 2 * p, img.height + 2 * p), (0, 0, 0, 0))
    canvas.alpha_composite(img, (p, p))
    if not outline:                      # user (2026-10-09): no white shape around the emojis
        canvas.save(out)
        return canvas.size
    a = canvas.getchannel("A")
    r = height * edge
    grown = a.filter(ImageFilter.GaussianBlur(r)).point(lambda v: 255 if v > 6 else int(v * 42))   # round outward edge
    grown = grown.filter(ImageFilter.GaussianBlur(1.2))
    white = Image.new("RGBA", canvas.size, (255, 255, 255, 0))
    white.putalpha(grown)
    white.alpha_composite(canvas)
    white.save(out)
    return white.size


for name in ("dasturchi", "smm", "telegram", "biznes", "frilans"):
    print(name, sticker(Image.open(f"{SRC}/emoji_{name}.png"), f"{A}/st_{name}.png", outline=False))


def skia_png(w, h, draw):
    surf = skia.Surface(w, h)
    c = surf.getCanvas()
    c.clear(skia.Color4f(0, 0, 0, 0))
    draw(c)
    return Image.fromarray(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType))


def lin(p0, p1, cols):
    return skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)], [skia.Color4f(*[v / 255 for v in c], 1) for c in cols])


def money(c):
    """three banknotes fanned, glossy greens, a $ medallion - emoji-like"""
    for i, (dx, dy, rot) in enumerate([(-40, 30, -14), (30, 10, 9), (0, -10, -3)]):
        c.save()
        c.translate(400 + dx, 300 + dy)
        c.rotate(rot)
        w, h = 520, 270
        sh = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0, 0.15, 0.05, 0.35), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2 + 14, w, h), 26, 26), sh)
        body = skia.Paint(AntiAlias=True, Shader=lin((0, -h / 2), (0, h / 2), [(146, 214, 120), (74, 160, 76)]))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 26, 26), body)
        frame = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=8, Color4f=skia.Color4f(0.84, 0.95, 0.78, 0.9))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2 + 22, -h / 2 + 22, w - 44, h - 44), 16, 16), frame)
        c.drawCircle(0, 0, 82, skia.Paint(AntiAlias=True, Shader=lin((0, -82), (0, 82), [(214, 245, 196), (150, 214, 132)])))
        c.drawCircle(0, 0, 82, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=6, Color4f=skia.Color4f(0.29, 0.6, 0.3, 1)))
        tf = skia.Typeface.MakeFromFile(f"{SP}/fonts/Urbanist-900.ttf")
        f = skia.Font(tf, 128)
        tw = f.measureText("$")
        c.drawString("$", -tw / 2, 45, f, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0.2, 0.5, 0.22, 1)))
        for sx in (-1, 1):
            c.drawCircle(sx * 185, 0, 30, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0.84, 0.95, 0.78, 0.55)))
        gloss = skia.Paint(AntiAlias=True, Shader=lin((0, -h / 2), (0, -h / 2 + 90), [(255, 255, 255), (255, 255, 255)]), Alphaf=0.18)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2 + 6, -h / 2 + 6, w - 12, 70), 22, 22), gloss)
        c.restore()


print("money", sticker(skia_png(800, 620, money), f"{A}/st_money.png", outline=False))
