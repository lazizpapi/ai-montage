"""The B + C mix on real frames: light base (problem, payoff, end), each letter's section in its own colour.

python look_mix.py -> prev/mix_R_split.jpg (39.9 s, coral, his video tile + the composer)
                      prev/mix_problem.jpg (7.0 s, light, 90 % waffle + Google bar)
"""
import numpy as np
import skia
from PIL import Image

from look_modern import (H, LETTERS, SP, W, check, col, ctext, font, paint, rrect, shadow, sprite, text, tw)

INK, SUB, HAIR, CARD = (20, 20, 20), (112, 110, 104), (226, 224, 218), (255, 255, 255)
LIGHT_BG, LIGHT_LIFT = (244, 243, 239), (250, 249, 246)
GRAIN = np.random.default_rng(1).normal(0, 1, (H, W)).astype(np.float32)
GOOGLE = [(66, 133, 244), (234, 67, 53), (251, 188, 5), (66, 133, 244), (52, 168, 83), (234, 67, 53)]


def surface():
    out = np.zeros((H, W, 4), np.uint8)
    return out, skia.Surface(out, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)


def stage(c, bg, lift, cx=1500, cy=700):
    c.clear(col(bg))
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(cx, cy), 2600, [col(lift), col(bg)]))
    c.drawRect(skia.Rect.MakeWH(W, H), p)


def save(out, name, g=2.4):
    img = np.clip(out[:, :, :3].astype(np.float32) + GRAIN[:, :, None] * g, 0, 255).astype(np.uint8)
    Image.fromarray(img).save(f"{SP}/prev/{name}.jpg", quality=92)
    Image.fromarray(img).resize((1920, 1080), Image.LANCZOS).save(f"{SP}/prev/{name}_s.jpg", quality=90)


def navigator(c, active, on_colour):
    x = 250
    for ch in "FIKR":
        rr = rrect(x, 150, 120, 120, 34)
        if ch == active:
            c.drawRRect(rr, paint(INK if on_colour else LETTERS[ch]))
            ctext(c, ch, x + 60, 238, "xb", 78, (255, 255, 255))
        elif on_colour:
            c.drawRRect(rr, paint((255, 255, 255), 0.24))
            ctext(c, ch, x + 60, 238, "xb", 78, (255, 255, 255), 0.9)
        else:
            c.drawRRect(rr, paint(HAIR))
            ctext(c, ch, x + 60, 238, "xb", 78, LETTERS[ch], 0.6)
        x += 145


def footage_tile(c, src, crop, x, y, h, r=70):
    """his video as a rounded tile with a soft shadow; crop = (x0, y0, x1, y1) in source pixels"""
    x0, y0, x1, y1 = crop
    w = h * (x1 - x0) / (y1 - y0)
    rr = rrect(x, y, w, h, r)
    shadow(c, rr, 0.22, 70, 40)
    c.save()
    c.clipRRect(rr, skia.ClipOp.kIntersect, True)
    c.drawImageRect(src, skia.Rect.MakeLTRB(*crop), skia.Rect.MakeXYWH(x, y, w, h),
                    skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), None)
    c.restore()
    return w


def composer(c, x, y, w, rows, filled, size=84):
    """the prompt box: one row per letter; rows[i] = (letter, text); the first `filled` rows are written"""
    row_h = int(size * 1.62)
    h = 90 + len(rows) * row_h + 150
    rr = rrect(x, y, w, h, 72)
    shadow(c, rr, 0.16, 70, 36)
    c.drawRRect(rr, paint(CARD))
    ry = y + 70
    for j, (lt, txt) in enumerate(rows):
        chip = int(size * 1.36)
        if j < filled:
            c.drawRRect(rrect(x + 64, ry, chip, chip, chip * 0.28), paint(LETTERS[lt]))
            ctext(c, lt, x + 64 + chip / 2, ry + chip * 0.73, "xb", size * 0.9, (255, 255, 255))
            text(c, txt, x + 64 + chip + 46, ry + chip * 0.73, "med", size, INK)
            if j == filled - 1:
                cx = x + 64 + chip + 46 + tw(txt, "med", size) + 16
                c.drawRect(skia.Rect.MakeXYWH(cx, ry + chip * 0.1, 8, chip * 0.8), paint(LETTERS[lt]))
        else:
            dash = paint((196, 193, 186), Style=skia.Paint.kStroke_Style, StrokeWidth=4, PathEffect=skia.DashPathEffect.Make([18, 14], 0))
            c.drawRRect(rrect(x + 64, ry + 6, chip, chip - 12, chip * 0.28), dash)
            ctext(c, lt, x + 64 + chip / 2, ry + chip * 0.7, "xb", size * 0.8, (196, 193, 186))
            text(c, txt + " …", x + 64 + chip + 46, ry + chip * 0.7, "med", size * 0.88, (196, 193, 186))
        ry += row_h
    bx, by = x + w - 140, y + h - 130
    c.drawCircle(bx, by, 80, paint(INK))
    ap = skia.Path()
    ap.moveTo(bx, by + 40)
    ap.lineTo(bx, by - 36)
    ap.moveTo(bx - 34, by - 4)
    ap.lineTo(bx, by - 38)
    ap.lineTo(bx + 34, by - 4)
    c.drawPath(ap, paint(CARD, Style=skia.Paint.kStroke_Style, StrokeWidth=15, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))
    return h


def load(path):
    arr = np.array(Image.open(path).convert("RGBA"))
    return skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)


ROWS = [("R", "Sen tajribali SMM mutaxassisisan."), ("K", "Kontekst"), ("I", "Instruksiya"), ("F", "Format")]


def mix_r_split():
    out, s = surface()
    c = s.getCanvas()
    stage(c, (238, 92, 62), (246, 110, 80), 2400, 600)
    navigator(c, "R", True)
    src = load(f"{SP}/stills/src_39.5.png")
    footage_tile(c, src, (1010, 40, 2470, 1940), 250, 400, 1520)
    # the section title, small now: R in white, "ol" in ink
    tx, ty = 1720, 640
    text(c, "R", tx, ty, "xb", 330, (255, 255, 255))
    text(c, "ol", tx + tw("R", "xb", 330) - 6, ty, "xb", 330, INK)
    composer(c, 1720, 820, 1870, ROWS, 1, size=78)
    # the role he picked, popped at the end of the row
    c.drawCircle(3470, 640 - 120, 125, paint((255, 255, 255), 0.30))
    sprite(c, "megaphone", 3470, 640 - 120, 190, shadow_a=0.30)
    save(out, "mix_R_split", 2.6)


def mix_problem():
    out, s = surface()
    c = s.getCanvas()
    stage(c, LIGHT_BG, LIGHT_LIFT)
    # 90 % of people: a 10 x 10 waffle, 90 filled
    sq, gap = 62, 16
    x0, y0 = 300, 330
    for i in range(100):
        r_, c_ = divmod(i, 10)
        on = i < 90
        c.drawRRect(rrect(x0 + c_ * (sq + gap), y0 + r_ * (sq + gap), sq, sq, 14), paint(INK if on else HAIR))
    text(c, "90%", 1180, 760, "xb", 470, INK)
    text(c, "odam", 1200, 930, "med", 120, SUB)
    # Google: the wordmark in its colours over a rebuilt search bar typing two words
    gx, gy = 1650, 1330
    word = "Google"
    gs = 250
    wx = gx + 1000 - tw(word, "xb", 1) * 0  # placeholder for centring below
    total = sum(font("xb", gs).measureText(ch) for ch in word)
    from look_modern import TF  # Google Sans Flex for the wordmark
    gfont = skia.Font(skia.Typeface.MakeFromFile(f"{SP}/fonts/GoogleSansFlex-500.ttf"), gs)
    total = sum(gfont.measureText(ch) for ch in word)
    x = gx + 1000 - total / 2
    for ch, rgb in zip(word, GOOGLE):
        c.drawString(ch, x, gy, gfont, paint(rgb))
        x += gfont.measureText(ch)
    bar = rrect(gx, gy + 110, 2000, 210, 105)
    shadow(c, bar, 0.14, 40, 18)
    c.drawRRect(bar, paint(CARD))
    c.drawRRect(bar, paint(HAIR, Style=skia.Paint.kStroke_Style, StrokeWidth=3))
    mx, my = gx + 120, gy + 215
    c.drawCircle(mx, my - 8, 34, paint((150, 150, 150), Style=skia.Paint.kStroke_Style, StrokeWidth=10))
    lp = skia.Path()
    lp.moveTo(mx + 24, my + 16)
    lp.lineTo(mx + 52, my + 44)
    c.drawPath(lp, paint((150, 150, 150), Style=skia.Paint.kStroke_Style, StrokeWidth=10, StrokeCap=skia.Paint.kRound_Cap))
    qf = skia.Font(skia.Typeface.MakeFromFile(f"{SP}/fonts/GoogleSansFlex-400.ttf"), 96)
    c.drawString("kofe post", gx + 210, my + 32, qf, paint(INK))
    c.drawRect(skia.Rect.MakeXYWH(gx + 210 + qf.measureText("kofe post") + 14, my - 50, 6, 104), paint((66, 133, 244)))
    save(out, "mix_problem", 2.2)


mix_r_split()
mix_problem()
print("ok")
