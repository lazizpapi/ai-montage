"""v3 look prototypes: glass + living gradients on four moments. python look_v3.py -> prev/v3_*.jpg"""
import subprocess

import numpy as np
import skia
from PIL import Image

from glass import *

FPS = 30000 / 1001
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()


def grab(t):
    fi = int(round(t * FPS))
    raw = subprocess.run([FF, "-v", "error", "-ss", f"{fi / FPS:.5f}", "-i", f"{SP}/../../sources/90sec/90sec.mp4", "-frames:v", "1",
                          "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba", "-f", "rawvideo", "-pix_fmt", "rgba", "-"],
                         stdout=subprocess.PIPE, check=True).stdout
    arr = np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy()
    return skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kOpaque_AlphaType)


def surface():
    out = np.zeros((H, W, 4), np.uint8)
    return out, skia.Surface(out, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)


def save(out, name):
    im = Image.fromarray(out[:, :, :3])
    im.save(f"{SP}/prev/{name}.jpg", quality=92)
    im.resize((1920, 1080), Image.LANCZOS).save(f"{SP}/prev/{name}_s.jpg", quality=90)


def navigator(c, active, on_light=False):
    x = 250
    for ch in "FIKR":
        on = ch == active
        glass(c, x, 150, 118, 118, 36, "milk" if on_light else "clear", 1.0, blur=False)
        if on:
            c.drawRRect(rrect(x, 150, 118, 118, 36), paint(WHITE, 0.96))
            ctext(c, ch, x + 59, 150 + 84, 70, BLUE, wght=650)
        else:
            ctext(c, ch, x + 59, 150 + 84, 70, (INK if on_light else WHITE), 0.55, wght=600)
        x += 140


def chip(c, letter, x, y, s, filled=True, on_light=False, live=False):
    if filled and live:
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeLinear([skia.Point(x, y), skia.Point(x + s, y + s)], [col(WARM), col(WARM_2)]))
        c.drawRRect(rrect(x, y, s, s, s * 0.3), g)
        ctext(c, letter, x + s / 2, y + s * 0.72, s * 0.62, WHITE, wght=650)
    elif filled:
        c.drawRRect(rrect(x, y, s, s, s * 0.3), paint(WHITE, 0.94))
        ctext(c, letter, x + s / 2, y + s * 0.72, s * 0.62, BLUE, wght=650)
    else:
        c.drawRRect(rrect(x, y, s, s, s * 0.3), stroke(INK if on_light else WHITE, 3, 0.28, PathEffect=skia.DashPathEffect.Make([14, 12], 0)))
        ctext(c, letter, x + s / 2, y + s * 0.72, s * 0.58, INK if on_light else WHITE, 0.35, wght=600)


def composer(c, x, y, w, rows, size=76, kind="clear"):
    on_light = kind == "milk"
    tc = INK if on_light else WHITE
    row_h = int(size * 1.7)
    hgt = 80 + len(rows) * row_h + 130
    glass(c, x, y, w, hgt, 64, kind, blur=True)
    ry = y + 70
    s = size * 1.32
    for j, (lt, txt, filled) in enumerate(rows):
        live = filled and (j == len(rows) - 1 or not rows[j + 1][2])
        chip(c, lt, x + 64, ry, s, filled, on_light, live)
        if filled:
            text(c, txt, x + 64 + s + 44, ry + s * 0.72, size, tc, wght=500)
        else:
            text(c, txt + " …", x + 64 + s + 44, ry + s * 0.70, size * 0.9, tc, 0.38, wght=500)
        ry += row_h
    bx, by = x + w - 130, y + hgt - 120
    c.drawCircle(bx, by, 70, paint(WHITE if not on_light else INK))
    icon(c, "arrow-right", bx, by, 76, INK if not on_light else WHITE, sw=2.4) if False else None
    ap = skia.Path()
    ap.moveTo(bx, by + 34)
    ap.lineTo(bx, by - 32)
    ap.moveTo(bx - 30, by - 4)
    ap.lineTo(bx, by - 34)
    ap.lineTo(bx + 30, by - 4)
    c.drawPath(ap, stroke(INK if not on_light else WHITE, 12))
    return hgt


def hook():
    out, s = surface()
    c = s.getCanvas()
    c.drawImage(grab(1.8), 0, 0)
    # right: the 90-second glass disc with a four-colour ring
    cx, cy, R = 3060, 600, 300
    glass(c, cx - R, cy - R, 2 * R, 2 * R, R, "milk")
    c.drawCircle(cx, cy, R - 70, stroke(INK, 14, 0.08))
    ring = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=14, StrokeCap=skia.Paint.kRound_Cap)
    ring.setShader(skia.GradientShader.MakeSweep(cx, cy, [col(ACC["R"]), col(ACC["K"]), col(ACC["I"]), col(ACC["F"]), col(ACC["R"])]))
    pth = skia.Path()
    pth.addArc(skia.Rect.MakeXYWH(cx - R + 70, cy - R + 70, 2 * R - 140, 2 * R - 140), -90, 360 * 0.98)
    c.drawPath(pth, ring)
    ctext(c, "90", cx, cy + 60, 210, INK, wght=600)
    ctext(c, "sekund", cx, cy + 150, 60, GREY, wght=500)
    # left: a glass pill typing the promise
    px, py, pw, ph = 300, 730, 1060, 180
    glass(c, px, py, pw, ph, ph / 2, "milk")
    icon(c, "sparkles", px + 100, py + ph / 2, 84, INK, sw=1.7)
    text(c, "toʻgʻri prompt", px + 175, py + ph / 2 + 30, 84, INK, wght=550)
    c.drawRect(skia.Rect.MakeXYWH(px + 175 + text_w("toʻgʻri prompt", 84, 550) + 14, py + 46, 6, 90), paint(ACC["R"]))
    save(out, "v3_hook")


def fikr_left():
    out, s = surface()
    c = s.getCanvas()
    c.drawImage(grab(22.75), 0, 0)
    px, py, pw, ph = 230, 380, 1130, 700
    glass(c, px, py, pw, ph, 70, "milk")
    text(c, "Bitta soʻz", px + 80, py + 130, 64, GREY, wght=500)
    xs = [px + 140 + i * 265 for i in range(4)]
    grow = {"F": 1.0, "I": 1.0, "K": 0.6, "R": 0.0}
    for ch, x in zip("FIKR", xs):
        k = grow[ch]
        size = 260 * (1 + 0.32 * k)
        f = font(size, 650)
        wch = f.measureText(ch)
        base = py + 470
        if k > 0:
            p = gradient_text_paint(x - wch / 2, base - size * 0.72, x + wch / 2, base, (96, 150, 255), BLUE)
            c.drawString(ch, x - wch / 2, base, f, p)
        else:
            c.drawString(ch, x - wch / 2, base, f, paint(INK))
    text(c, "F · I · K · R", px + 80, py + 610, 56, GREY_2, wght=500)
    save(out, "v3_fikr_left")


def rsplit():
    out, s = surface()
    c = s.getCanvas()
    t = 40.3
    draw_gradient(c, t, "R", seed=5)
    # the giant glass R behind everything
    gp = glyph_path("R", 2300, 650)
    gp.offset(2620, 2330)
    glass_path(c, gp, "clear", 0.75, blur=False, rim_w=5)
    navigator(c, "R")
    # his video as a framed tile
    src = grab(t)
    tx, ty, tw_, th_ = 250, 400, 1168, 1520
    rr = rrect(tx, ty, tw_, th_, 64)
    s2 = skia.RRect(rr)
    s2.offset(0, 40)
    c.drawRRect(s2, paint((0, 0, 0), 0.25, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60)))
    c.save()
    c.clipRRect(rr, skia.ClipOp.kIntersect, True)
    c.drawImageRect(src, skia.Rect.MakeLTRB(1010, 40, 2470, 1940), skia.Rect.MakeXYWH(tx, ty, tw_, th_), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), None)
    c.restore()
    c.drawRRect(rr, stroke(WHITE, 4, 0.45))
    # title + the role he picked
    text(c, "Rol", 1700, 640, 300, WHITE, wght=600)
    icon_tile(c, "megaphone", 1700 + text_w("Rol", 300, 600) + 190, 540, 220, "clear", accent=WHITE)
    text(c, "Sunʼiy intellekt kim boʻlib javob bersin?", 1706, 760, 64, WHITE, 0.72, wght=500)
    rows = [("R", "Sen tajribali SMM mutaxassisisan.", True), ("K", "Kontekst", False), ("I", "Instruksiya", False), ("F", "Format", False)]
    composer(c, 1700, 860, 1890, rows, size=74)
    draw_grain(c, 0.06)
    save(out, "v3_rsplit")


def kmap():
    out, s = surface()
    c = s.getCanvas()
    t = 56.6
    draw_gradient(c, t, "K", seed=7)
    gp = glyph_path("K", 2300, 650)
    gp.offset(2700, 2330)
    glass_path(c, gp, "clear", 0.75, blur=False, rim_w=5)
    navigator(c, "K")
    text(c, "Kontekst", 250, 560, 240, WHITE, wght=600)
    # the map as glass with a faint street map inside
    mx, my, mw, mh = 720, 660, 2400, 900
    glass(c, mx, my, mw, mh, 60, "clear", blur=True)
    c.save()
    c.clipRRect(rrect(mx, my, mw, mh, 60), skia.ClipOp.kIntersect, True)
    rng = np.random.default_rng(3)
    for i in range(8):
        yy = my + 60 + i * 120 + rng.uniform(-20, 20)
        c.drawLine(mx, yy, mx + mw, yy + rng.uniform(-50, 50), stroke(WHITE, 8 if i % 3 else 16, 0.16))
    for i in range(12):
        xx = mx + 60 + i * 210 + rng.uniform(-20, 20)
        c.drawLine(xx, my, xx + rng.uniform(-70, 70), my + mh, stroke(WHITE, 8 if i % 4 else 16, 0.16))
    river = skia.Path()
    river.moveTo(mx - 50, my + mh * 0.75)
    river.cubicTo(mx + mw * 0.3, my + mh * 0.55, mx + mw * 0.55, my + mh * 1.0, mx + mw + 50, my + mh * 0.62)
    c.drawPath(river, stroke(WHITE, 70, 0.16))
    c.restore()
    glass(c, mx + 60, my + 60, 420, 120, 60, "milk", blur=False)
    icon(c, "map-pin", mx + 125, my + 120, 66, INK, sw=1.9)
    text(c, "Toshkent", mx + 175, my + 142, 60, INK, wght=550)
    # the café pin + place card
    cx, cy = 1920, 1110
    c.drawCircle(cx, cy + 10, 120, paint((0, 0, 0), 0.2, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 20)))
    c.drawCircle(cx, cy, 112, paint(WHITE))
    icon(c, "coffee", cx, cy, 120, BLUE, sw=1.9)
    glass(c, cx + 180, cy - 290, 820, 260, 50, "milk", blur=False)
    text(c, "Kichik kofexona", cx + 250, cy - 185, 66, INK, wght=600)
    text(c, "★ 4,9  ·  Toshkent", cx + 250, cy - 100, 52, GREY, wght=500)
    for name, dx, dy in (("graduation-cap", -330, -80), ("backpack", -230, 220), ("laptop", 250, 230)):
        icon_tile(c, name, cx + dx, cy + dy, 200, "clear", accent=WHITE)
    rows = [("R", "Sen tajribali SMM mutaxassisisan.", True), ("K", "Toshkentda kichik kofexonam bor va mijozlarim talabalar.", True)]
    composer(c, 250, 1640, W - 500, rows, size=64)
    draw_grain(c, 0.06)
    save(out, "v3_kmap")


def problem():
    out, s = surface()
    c = s.getCanvas()
    t = 7.0
    draw_gradient(c, t, "frost", seed=2)
    sq, gap = 62, 18
    x0, y0 = 330, 340
    for i in range(100):
        r_, c_ = divmod(i, 10)
        x, y = x0 + c_ * (sq + gap), y0 + r_ * (sq + gap)
        if i < 90:
            g = skia.Paint(AntiAlias=True)
            g.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x0 + 800, y0 + 800)], [col((96, 150, 255)), col(BLUE)]))
            c.drawRRect(rrect(x, y, sq, sq, 18), g)
        else:
            c.drawRRect(rrect(x, y, sq, sq, 18), paint(WHITE, 0.7))
            c.drawRRect(rrect(x, y, sq, sq, 18), stroke(INK, 2, 0.08))
    text(c, "90%", 1200, 740, 440, INK, wght=600)
    text(c, "odam", 1216, 900, 110, GREY, wght=500)
    gf = skia.Font(skia.Typeface.MakeFromFile(f"{SP}/fonts/GoogleSansFlex-500.ttf"), 230)
    word, cols = "Google", [(66, 133, 244), (234, 67, 53), (251, 188, 5), (66, 133, 244), (52, 168, 83), (234, 67, 53)]
    x = 2650 - gf.measureText(word) / 2
    for ch, rgb in zip(word, cols):
        c.drawString(ch, x, 1300, gf, paint(rgb))
        x += gf.measureText(ch)
    glass(c, 1650, 1400, 2000, 210, 105, "milk", blur=False)
    icon(c, "search", 1650 + 115, 1505, 80, GREY, sw=2.0)
    text(c, "kofe post", 1650 + 200, 1505 + 34, 92, INK, wght=500)
    c.drawRect(skia.Rect.MakeXYWH(1650 + 200 + text_w("kofe post", 92, 500) + 14, 1455, 6, 100), paint(BLUE))
    draw_grain(c, 0.05)
    save(out, "v3_problem")


problem()
hook()
fikr_left()
rsplit()
kmap()
print("ok")
