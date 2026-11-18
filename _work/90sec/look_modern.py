"""Three modern looks for the same moment (R: "Sen tajribali SMM mutaxassisisan", ~40 s).

python look_modern.py  ->  prev/look_A_dark.jpg, look_B_light.jpg, look_C_colour.jpg (+ small copies)
"""
import math
import os

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
W, H = 3840, 2160

TF = {k: skia.Typeface.MakeFromFile(f"{SP}/fonts/{v}.ttf") for k, v in {
    "xb": "InterDisplay-ExtraBold", "bold": "InterDisplay-Bold", "sb": "InterDisplay-SemiBold",
    "med": "Inter-Medium", "reg": "Inter-Regular", "uisb": "Inter-SemiBold"}.items()}
_F, _I = {}, {}

LOOKS = {
    "A_dark": dict(bg=(14, 15, 18), lift=(25, 26, 31), card=(27, 28, 33), border=(44, 46, 53), text=(245, 245, 247),
                   sub=(150, 152, 162), acc=(255, 107, 78), chip_txt=(255, 255, 255), dim=0.40, shadow=0.0, ghost=(70, 72, 80)),
    "B_light": dict(bg=(244, 243, 239), lift=(250, 249, 246), card=(255, 255, 255), border=(226, 224, 218), text=(20, 20, 20),
                    sub=(112, 110, 104), acc=(238, 86, 56), chip_txt=(255, 255, 255), dim=0.42, shadow=0.10, ghost=(196, 193, 186)),
    "C_colour": dict(bg=(238, 92, 62), lift=(246, 108, 78), card=(255, 255, 255), border=(255, 255, 255), text=(255, 255, 255),
                     sub=(255, 226, 216), acc=(20, 20, 20), chip_txt=(255, 255, 255), dim=0.55, shadow=0.16, ghost=(222, 218, 212),
                     card_text=(20, 20, 20), card_sub=(110, 106, 100)),
}
LETTERS = {"F": (64, 112, 236), "I": (30, 178, 150), "K": (245, 176, 40), "R": (255, 107, 78)}


def col(rgb, a=1.0):
    return skia.ColorSetARGB(int(255 * max(0, min(1, a))), *rgb)


def paint(rgb, a=1.0, **kw):
    return skia.Paint(Color=col(rgb, a), AntiAlias=True, **kw)


def font(k, size):
    key = (k, size)
    if key not in _F:
        f = skia.Font(TF[k], size)
        f.setSubpixel(True)
        f.setHinting(skia.FontHinting.kNone)
        f.setLinearMetrics(True)
        _F[key] = f
    return _F[key]


def tw(s, k, size):
    return font(k, size).measureText(s)


def text(c, s, x, y, k, size, rgb, a=1.0):
    c.drawString(s, x, y, font(k, size), paint(rgb, a))


def ctext(c, s, cx, y, k, size, rgb, a=1.0):
    text(c, s, cx - tw(s, k, size) / 2, y, k, size, rgb, a)


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


def shadow(c, rr, a, sigma=60, dy=30):
    if a <= 0:
        return
    p = paint((0, 0, 0), a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sigma))
    r2 = skia.RRect(rr)
    r2.offset(0, dy)
    c.drawRRect(r2, p)


def icon(name):
    if name not in _I:
        arr = np.array(Image.open(f"{SP}/assets/ic/{name}.png").convert("RGBA"))
        _I[name] = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return _I[name]


def sprite(c, name, cx, cy, size, a=1.0, shadow_a=0.30):
    im = icon(name)
    k = size / max(im.width(), im.height())
    w, h = im.width() * k, im.height() * k
    p = skia.Paint(AntiAlias=True, Alphaf=a)
    if shadow_a > 0:
        p.setImageFilter(skia.ImageFilters.DropShadow(0, size * 0.03, size * 0.04, size * 0.04, col((0, 0, 0), shadow_a)))
    c.drawImageRect(im, skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), p)


def grain(seed=1):
    r = np.random.default_rng(seed)
    g = r.normal(0, 1, (H, W)).astype(np.float32)
    return g


GRAIN = grain()


def background(c, L):
    c.clear(col(L["bg"]))
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(1500, 700), 2600, [col(L["lift"]), col(L["bg"])]))
    c.drawRect(skia.Rect.MakeWH(W, H), p)


def check(c, cx, cy, r, rgb):
    p = skia.Path()
    p.moveTo(cx - r * 0.42, cy + r * 0.02)
    p.lineTo(cx - r * 0.12, cy + r * 0.32)
    p.lineTo(cx + r * 0.46, cy - r * 0.30)
    c.drawPath(p, paint(rgb, Style=skia.Paint.kStroke_Style, StrokeWidth=r * 0.2, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))


def render(name, L):
    out = np.zeros((H, W, 4), np.uint8)
    s = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    c = s.getCanvas()
    background(c, L)
    card_text = L.get("card_text", L["text"])
    card_sub = L.get("card_sub", L["sub"])
    acc = L["acc"]
    r_col = LETTERS["R"] if name != "C_colour" else (255, 255, 255)

    # --- the FIKR navigator (top left): the active letter lit
    x = 250
    for ch in "FIKR":
        on = ch == "R"
        rgb = (LETTERS[ch] if name != "C_colour" else (255, 255, 255))
        rr = rrect(x, 150, 120, 120, 34)
        if on:
            c.drawRRect(rr, paint(rgb if name != "C_colour" else (20, 20, 20)))
            ctext(c, ch, x + 60, 150 + 88, "xb", 78, (255, 255, 255))
        else:
            c.drawRRect(rr, paint(L["border"] if name != "C_colour" else (255, 255, 255), 1.0 if name != "C_colour" else 0.22))
            ctext(c, ch, x + 60, 150 + 88, "xb", 78, rgb, 0.55 if name != "C_colour" else 0.85)
        x += 145

    # --- the word: big initial in the letter's colour
    size = 640
    text(c, "R", 230, 880, "xb", size, r_col)
    text(c, "ol", 230 + tw("R", "xb", size) - 10, 880, "xb", size, L["text"] if name != "C_colour" else (20, 20, 20))
    text(c, "Sunʼiy intellekt kim", 250, 1075, "med", 96, L["sub"])
    text(c, "boʻlib javob bersin?", 250, 1195, "med", 96, L["sub"])

    # --- the four roles: bare 3D icons, the picked one on a disc in the letter's colour
    roles = ["health_worker", "teacher", "megaphone", "person_raising_hand"]
    xs = [1870, 2440, 3010, 3560]
    for i, ic in enumerate(roles):
        sel = i == 2
        cx, cy = xs[i], 560
        if sel:
            disc = LETTERS["R"] if name != "C_colour" else (255, 255, 255)
            c.drawCircle(cx, cy, 300, paint(disc, 0.18 if name != "C_colour" else 0.28))
            c.drawCircle(cx, cy, 300, paint(disc, Style=skia.Paint.kStroke_Style, StrokeWidth=9))
            sprite(c, ic, cx, cy, 400, shadow_a=0.32)
            bd = LETTERS["R"] if name != "C_colour" else (20, 20, 20)
            c.drawCircle(cx + 215, cy - 215, 62, paint(bd))
            check(c, cx + 215, cy - 213, 62, (255, 255, 255))
        else:
            sprite(c, ic, cx, cy, 300, a=L["dim"] + 0.12, shadow_a=0.22)

    # --- the prompt composer: one row per letter, only R filled so far
    px, py, pw, ph = 250, 1340, W - 500, 640
    rr = rrect(px, py, pw, ph, 72)
    shadow(c, rr, L["shadow"] * 1.3, 70, 36)
    c.drawRRect(rr, paint(L["card"]))
    if name == "A_dark":
        c.drawRRect(rr, paint(L["border"], Style=skia.Paint.kStroke_Style, StrokeWidth=3))
    rows = [("R", "Sen tajribali SMM mutaxassisisan."), ("K", "Kontekst"), ("I", "Instruksiya"), ("F", "Format")]
    ry = py + 70
    for j, (lt, txt) in enumerate(rows):
        filled = j == 0
        lc = LETTERS[lt]
        if filled:
            c.drawRRect(rrect(px + 70, ry, 120, 120, 34), paint(lc))
            ctext(c, lt, px + 130, ry + 88, "xb", 80, (255, 255, 255))
            text(c, txt, px + 240, ry + 88, "med", 92, card_text)
            cxp = px + 240 + tw(txt, "med", 92) + 18
            c.drawRect(skia.Rect.MakeXYWH(cxp, ry + 10, 8, 104), paint(lc))
            ry += 160
        else:
            c.drawRRect(rrect(px + 70, ry, 120, 110, 34), paint(L["ghost"], 0.55 if name == "A_dark" else 0.8, Style=skia.Paint.kStroke_Style, StrokeWidth=4,
                                                               PathEffect=skia.DashPathEffect.Make([18, 14], 0)))
            ctext(c, lt, px + 130, ry + 80, "xb", 70, L["ghost"])
            text(c, txt + " …", px + 240, ry + 82, "med", 80, L["ghost"])
            ry += 130
    # send button
    bx, by = px + pw - 150, py + ph - 150
    c.drawCircle(bx, by, 88, paint(card_text))
    ap = skia.Path()
    ap.moveTo(bx, by + 44)
    ap.lineTo(bx, by - 40)
    ap.moveTo(bx - 38, by - 4)
    ap.lineTo(bx, by - 42)
    ap.lineTo(bx + 38, by - 4)
    c.drawPath(ap, paint(L["card"], Style=skia.Paint.kStroke_Style, StrokeWidth=16, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))

    # grain
    img = out[:, :, :3].astype(np.float32) + GRAIN[:, :, None] * (3.2 if name == "A_dark" else 2.4)
    img = np.clip(img, 0, 255).astype(np.uint8)
    im = Image.fromarray(img)
    im.save(f"{SP}/prev/look_{name}.jpg", quality=92)
    im.resize((1920, 1080), Image.LANCZOS).save(f"{SP}/prev/look_{name}_s.jpg", quality=90)


if __name__ == "__main__":
    for name, L in LOOKS.items():
        render(name, L)
    print("ok")
