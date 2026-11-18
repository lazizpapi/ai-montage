"""art1 montage (sources/art-illustration/Art Intro.mp4, 22.22 s, 3840x2160 29.97 fps): the first clip of the Art Illustration course.

"Bugundan Art Illustration kursimizni start beramiz. Sizga Art Illustration'ni professional oʻrgataman. Biz Procreate
 programmasida ishlaymiz. Vektor va raster ishni qanday chizishni men sizga darslarim davomida oʻrgataman. Bugun birinchi dars,
 va birinchi darsda biz mana bu bolakayni, mana bunday milliy personajga qanday aylantirishni oʻrganamiz. Xoʻp, qani boshladik."

T01   0.60-3.02  "Art Illustration" paints on the wall beside the head: orange gouache strokes, a brush riding them; spatter on "start".
B01   3.02-6.64  paper takeover (the artist's grey page + blue gouache): their real brush tabs, a pencil circle that gets painted
                 into the sphere study, their swatches; "Professional" on a stroke.
P01   7.36-9.30  the Procreate logo rises from behind the real iPad on the desk, opens into a rebuilt iPad, a Pencil draws a line.
V01   9.30-11.60 the same drum twice: vector (Bézier nodes, a handle pulled) and raster (the pixels show).
S01  12.00-15.72 a sketchbook riffles on "darslarim davomida", turns to a clean page, "1-dars" writes on.
H01  15.96-20.26 before / after on the speaker's open palms: the photo off the screen-right palm, the character on the screen-left palm as
                 a pencil drawing, painted in; a ribbon of the coat's colours runs from one to the other behind the head.
E01  21.20-end   a full Procreate canvas comes up with the photo imported, the Pencil starts the first circle.

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4
"""
import json
import math
import os
import subprocess
import sys

import numpy as np
import skia
from PIL import Image, ImageDraw

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
SRC = f"{ROOT}/sources/art-illustration/Art Intro.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 3840, 2160
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 666
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds)
# words (MMS_FA): Bugundan 0.08 · Art 0.64 · Illustration 0.84–1.40 · kursimizni 1.56 · start 2.22 · beramiz 2.56–2.98 ·
#   Sizga 3.12 · Art 3.60 · Illustrationni 3.82–4.76 · professional 5.04–5.78 · oʻrgataman 5.96–6.46 ·
#   Biz 6.78 · Procreate 7.46–7.90 · programmasida 7.94 · ishlaymiz 8.58–9.06 ·
#   Vektor 9.38–9.70 · va 9.76 · raster 10.00–10.32 · ishni 10.50 · qanday 10.79 · chizishni 11.06–11.38 · men 11.40 · sizga 11.56 ·
#   darslarim 12.01 · davomida 12.56 · oʻrgataman 13.06–13.51 · Bugun 13.73 · birinchi 14.01 · dars 14.31–14.59 · va 14.65 ·
#   birinchi 14.77 · darsda 15.11 · biz 15.49 · mana 15.91 · bu 16.15 · bolakayni 16.27–16.79 · mana 16.99 · bunday 17.19 ·
#   milliy 17.53 · personajga 17.79–18.29 · qanday 18.39 · aylantirishni 18.81–19.39 · oʻrganamiz 19.51–19.99 ·
#   Xoʻp 20.77 · qani 21.21 · boshladik 21.35–21.69
# T01
TITLE1 = (0.60, 0.84)            # "Art"
TITLE2 = (0.84, 1.42)            # "Illustration"
SPATTER = 2.20                   # "start"
# B01
PAPER_IN = (3.02, 3.44)          # "Sizga"
TAB_POP = [3.58, 3.76, 3.94, 4.12]   # "Art Illustrationni"
CIRCLE = (3.60, 4.46)            # the pencil outlines the sphere
SPHERE = (4.40, 5.00)            # it gets painted
SW_POP = 4.22                    # the swatches, a wave
PRO = (5.00, 5.70)               # "professional"
PAPER_OUT = (6.24, 6.64)         # end of "oʻrgataman"
# P01
LOGO_RISE = (7.34, 7.90)         # "Procreate"
IPAD_OPEN = (7.92, 8.26)         # "programmasida"
LINE = (8.18, 9.00)              # "ishlaymiz"
IPAD_OUT = (9.06, 9.28)
# V01
VEC_POP = 9.32                   # "Vektor"
VEC_PULL = (9.56, 9.98)          # a handle is pulled and let go
RAS_POP = 9.96                   # "raster"
RAS_STEPS = [9.96, 10.14, 10.32] # the resolution drops in three steps
VR_OUT = 11.34                   # end of "chizishni"
# S01
BOOK_POP = 11.96                 # "darslarim"
FLIPS = [12.28, 12.56, 12.82, 13.08, 13.56]   # page turns; the last one uncovers the clean page ("Bugun")
DARS = (14.00, 14.58)            # "birinchi dars": "1-dars" writes on
DARS_PULSE = 14.76               # the second "birinchi"
BOOK_OUT = 15.48
# H01
PHOTO_POP = 15.96                # "mana" (the hand is out by 16.0)
CHAR_POP = 16.98                 # "mana" (the hand rises)
COLOUR = (17.50, 18.30)          # "milliy personajga": the colour is painted in
RIBBON = (18.76, 19.34)          # "aylantirishni": the ribbon's head runs
RIBBON_TAIL = (19.24, 19.76)
CHAR_KICK = 19.30                # the ribbon lands
HOLD_OUT = 20.02                 # the hands drop after "oʻrganamiz"
# E01
UI_UP = (21.18, 21.60)           # "qani boshladik"
UI_LINE = (21.66, END + 0.5)     # the Pencil starts the first circle; still drawing on the last frame

# sounds (sfx.py): (time, kind, peak dB, pan -1..1)
SFX = [
    (TITLE1[0] + 0.02, "swish", -31, 0.45),
    (SPATTER + 0.04, "pop", -28, 0.55),
    (PAPER_IN[0] + 0.02, "swish", -30, 0.0),
    (PRO[0] + 0.05, "clunk", -25, 0.0),
    (PAPER_OUT[0] + 0.02, "swish", -31, 0.0),
    (7.46, "pop", -27, 0.3),
    (VEC_POP + 0.05, "pop", -28, -0.5),
    (RAS_POP + 0.05, "tick", -29, 0.5),
    (BOOK_POP + 0.06, "pop", -29, 0.45),
    (DARS[0] + 0.02, "clunk", -26, 0.45),
    (PHOTO_POP + 0.06, "pop", -27, 0.45),
    (CHAR_POP + 0.06, "pop", -27, -0.45),
    (RIBBON[0] + 0.02, "swish", -31, 0.0),
    (CHAR_KICK + 0.02, "tick", -28, -0.45),
    (UI_UP[0] + 0.02, "swish", -30, 0.0),
]

# ---------------------------------------------------------------- look (colours from the artist's sheet)
WHITE = (255, 255, 255)
INK = (43, 28, 18)               # the sheet's dark cocoa
ORANGE = (245, 160, 60)          # the drum
RIM = (178, 98, 44)
GRAPHITE = (70, 68, 74)
MAGENTA = (229, 30, 110)         # the coat's stripes:
TEAL = (24, 150, 120)
SKY = (40, 170, 220)
LIME = (132, 208, 47)
BLUE = (58, 110, 215)
RIBBON_COLS = [MAGENTA, ORANGE, LIME, TEAL, SKY, BLUE]
UI_BAR = (28, 28, 30)
UI_ICON = (235, 235, 238)
UI_CANVAS = (250, 250, 248)

TITLE_X, TITLE_Y1, TITLE_Y2, TITLE_SIZE = 2240.0, 1060.0, 1350.0, 300.0
CHAR_H, CHAR_FX = 1370.0, 0.345   # height on screen; the feet's centre as a fraction of the width
PHOTO_H, PHOTO_DX, PHOTO_DY = 1130.0, 215.0, -56.0
BOOK_C, BOOK_W, BOOK_H = (2880.0, 980.0), 880.0, 1100.0
IPAD_C, IPAD_W, IPAD_H = (2990.0, 900.0), 1400.0, 1000.0
LID_A, LID_B = (1395.0, 2110.0), (2715.0, 1860.0)   # top edge of the real iPad's case


# ---------------------------------------------------------------- helpers
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, t):
    return a + (b - a) * t


def prog(t, span):
    return clamp((t - span[0]) / (span[1] - span[0]))


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease_out_cubic(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_in_out_cubic(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_out_back(x, s=1.70158):
    x = clamp(x)
    return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2


def ease_in_back(x, s=2.0):
    x = clamp(x)
    return (s + 1) * x ** 3 - s * x ** 2


def paint(rgb, alpha=1.0, **kw):
    return skia.Paint(AntiAlias=True, Color4f=skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, alpha), **kw)


def stroke(rgb, width, alpha=1.0, cap=skia.Paint.kRound_Cap):
    p = paint(rgb, alpha, Style=skia.Paint.kStroke_Style, StrokeWidth=width)
    p.setStrokeCap(cap)
    p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


def shadow_paint(alpha, blur, rgb=(0, 0, 0)):
    return paint(rgb, alpha, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


TF = {
    "BRUSH": skia.Typeface.MakeFromFile(f"{SP}/fonts/CaveatBrush-Regular.ttf"),
    "R500": skia.Typeface.MakeFromFile(f"{SP}/fonts/Roboto-Medium.ttf"),
}


def font(name, size):
    f = skia.Font(TF[name], size)
    f.setSubpixel(True)
    f.setHinting(skia.FontHinting.kNone)
    f.setLinearMetrics(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


F_TITLE = font("BRUSH", TITLE_SIZE)
F_PRO = font("BRUSH", 400)
F_VR = font("BRUSH", 250)
F_DARS = font("BRUSH", 330)

SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())
NEAREST = skia.SamplingOptions(skia.FilterMode.kNearest)


def to_skia(arr):
    arr = np.ascontiguousarray(arr)
    return skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)


def load_arr(name):
    return np.array(Image.open(f"{SP}/assets/{name}").convert("RGBA"))


def load(name):
    return to_skia(load_arr(name)).withDefaultMipmaps()


BG = load("bg_paper.png")
BG_X, BG_Y = (W - BG.width()) / 2, (H - BG.height()) / 2
IMG_CARD = load("card.png")
IMG_LOGO = load("procreate.png")
IMG_SPHERE = load("sphere.png")
IMG_TABS = [load(f"tab{k}.png") for k in range(4)]
IMG_SW = [load(f"sw{k}.png") for k in range(10)]
IMG_S1, IMG_S2, IMG_S3 = load("stroke1.png"), load("stroke2.png"), load("stroke3.png")
ARR_CHAR = load_arr("char.png")
IMG_CHAR = to_skia(ARR_CHAR).withDefaultMipmaps()
IMG_SKETCH = load("char_sketch.png")
CHAR_FIELD = np.load(f"{SP}/assets/char_field.npy")
ARR_SPHERE = load_arr("sphere.png")
_h, _w = ARR_SPHERE.shape[:2]
_yy, _xx = np.mgrid[0:_h, 0:_w].astype(np.float32)
_rng = np.random.default_rng(4)
_noise = np.asarray(Image.fromarray((_rng.random((_h // 24 + 2, _w // 3 + 2)) * 255).astype(np.uint8)).resize((_w, _h), Image.BICUBIC), np.float32) / 255
SPHERE_FIELD = (_xx / _w * 0.25 + _yy / _h * 0.75) * 0.85 + _noise * 0.15

_p = json.load(open(f"{SP}/palms.json"))
PALM_T0 = _p["t0"]
HEAD = json.load(open(f"{SP}/head.json")) if os.path.exists(f"{SP}/head.json") else None


def track(name, t):
    a = _p[name]
    u = clamp((t - PALM_T0) * FPS, 0, len(a["x"]) - 1.001)
    i = int(u)
    f = u - i
    return lerp(a["x"][i], a["x"][i + 1], f), lerp(a["y"][i], a["y"][i + 1], f)


def keyed(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (a, pa), (b, pb) in zip(keys, keys[1:]):
        if t <= b:
            k = smooth((t - a) / (b - a))
            return lerp(pa[0], pb[0], k), lerp(pa[1], pb[1], k)
    return keys[-1][1]


def palm_right(t):
    if t < 16.3:
        return keyed(t, [(15.9, (2585.0, 1640.0)), (16.3, track("right", 16.3))])
    return track("right", t)


def palm_left(t):
    if t < 17.45:
        return keyed(t, [(16.96, (1190.0, 1330.0)), (17.2, (1150.0, 1620.0)), (17.45, track("left", 17.45))])
    return track("left", t)


# ---------------------------------------------------------------- drawn props
def draw_brush(c, x, y, angle, scale=1.0, wet=ORANGE):
    """a round paintbrush with its tip at (x, y), pointing along -angle from straight down"""
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    c.scale(scale, scale)
    c.drawRRect(rrect(-44, -640, 110, 650, 40), shadow_paint(0.26, 22))
    p = skia.Path()
    p.moveTo(0, 0)
    p.cubicTo(-14, -30, -44, -90, -38, -160)
    p.lineTo(38, -160)
    p.cubicTo(44, -90, 14, -30, 0, 0)
    c.drawPath(p, paint(wet))
    p2 = skia.Path()
    p2.moveTo(-34, -160)
    p2.cubicTo(-30, -130, -20, -100, -8, -80)
    p2.lineTo(10, -100)
    p2.cubicTo(14, -130, 18, -150, 20, -160)
    c.drawPath(p2, paint((60, 42, 30), 0.85))
    fer = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
        [skia.Point(-40, 0), skia.Point(40, 0)],
        [skia.ColorSetRGB(150, 152, 158), skia.ColorSetRGB(240, 240, 244), skia.ColorSetRGB(128, 130, 136)]))
    c.drawRect(skia.Rect.MakeLTRB(-40, -270, 40, -156), fer)
    hd = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
        [skia.Point(-34, 0), skia.Point(34, 0)],
        [skia.ColorSetRGB(190, 120, 66), skia.ColorSetRGB(238, 184, 122), skia.ColorSetRGB(158, 94, 48)]))
    h2 = skia.Path()
    h2.moveTo(-34, -270)
    h2.cubicTo(-46, -400, -24, -560, -8, -660)
    h2.lineTo(8, -660)
    h2.cubicTo(24, -560, 46, -400, 34, -270)
    h2.close()
    c.drawPath(h2, hd)
    c.restore()


def draw_pencil(c, x, y, angle, scale=1.0):
    """an Apple Pencil-style stylus with its tip at (x, y)"""
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    c.scale(scale, scale)
    c.drawRRect(rrect(-30, -720, 76, 700, 30), shadow_paint(0.26, 20))
    tip = skia.Path()
    tip.moveTo(0, 0)
    tip.lineTo(-9, -22)
    tip.lineTo(9, -22)
    tip.close()
    c.drawPath(tip, paint((60, 60, 64)))
    cone = skia.Path()
    cone.moveTo(-9, -22)
    cone.cubicTo(-16, -50, -28, -82, -32, -112)
    cone.lineTo(32, -112)
    cone.cubicTo(28, -82, 16, -50, 9, -22)
    cone.close()
    body = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
        [skia.Point(-32, 0), skia.Point(32, 0)],
        [skia.ColorSetRGB(214, 214, 218), skia.ColorSetRGB(255, 255, 255), skia.ColorSetRGB(198, 198, 204)]))
    c.drawPath(cone, body)
    c.drawRRect(rrect(-32, -720, 64, 610, 22), body)
    c.restore()


def ui_icons(c, x, y, h, s):
    """Procreate's top bar icons, drawn: wrench, wand, S, arrow | brush, smudge, eraser, layers, colour"""
    p = stroke(UI_ICON, 3.2 * s)
    fill = paint(UI_ICON)
    cy = y + h / 2
    gap = 58 * s
    F = font("R500", 25 * s)
    c.drawString("Gallery", x + 26 * s, cy + 9 * s, F, paint(UI_ICON))
    ix = x + 150 * s
    c.drawLine(ix - 9 * s, cy + 11 * s, ix + 7 * s, cy - 7 * s, stroke(UI_ICON, 5 * s))
    c.drawCircle(ix + 9 * s, cy - 9 * s, 6 * s, p)
    ix += gap
    c.drawLine(ix - 10 * s, cy + 11 * s, ix + 6 * s, cy - 6 * s, stroke(UI_ICON, 4 * s))
    c.drawCircle(ix + 10 * s, cy - 10 * s, 3 * s, fill)
    ix += gap
    c.drawString("S", ix - 8 * s, cy + 10 * s, font("R500", 28 * s), paint(UI_ICON))
    ix += gap
    ar = skia.Path()
    ar.moveTo(ix - 8 * s, cy + 11 * s)
    ar.lineTo(ix + 11 * s, cy - 10 * s)
    ar.moveTo(ix - 3 * s, cy - 10 * s)
    ar.lineTo(ix + 11 * s, cy - 10 * s)
    ar.lineTo(ix + 11 * s, cy + 4 * s)
    c.drawPath(ar, p)
    return p, fill, cy


def draw_ui(c, x, y, w, h, s, t_line=None, photo=False):
    """the Procreate canvas (s = UI scale): white page, dark top bar, side sliders"""
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), paint(UI_CANVAS))
    bar = 62 * s
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, bar), paint(UI_BAR))
    p, fill, cy = ui_icons(c, x, y, bar, s)
    gap = 60 * s
    ix = x + w - 40 * s
    c.drawCircle(ix, cy, 15 * s, paint(ORANGE))
    c.drawCircle(ix, cy, 15 * s, stroke(UI_ICON, 2 * s))
    ix -= gap
    for dy, a in ((6, 0.65), (0, 1.0)):
        c.save()
        c.translate(ix, cy + (dy - 3) * s)
        c.rotate(45)
        c.drawRect(skia.Rect.MakeXYWH(-10 * s, -10 * s, 20 * s, 20 * s), stroke(UI_ICON, 2.6 * s, a))
        c.restore()
    ix -= gap
    c.save()
    c.translate(ix, cy)
    c.rotate(45)
    c.drawRRect(rrect(-14 * s, -8 * s, 28 * s, 16 * s, 3 * s), p)
    c.restore()
    ix -= gap
    c.drawLine(ix + 10 * s, cy - 12 * s, ix - 3 * s, cy + 3 * s, stroke(UI_ICON, 4 * s))
    c.drawCircle(ix - 7 * s, cy + 8 * s, 5 * s, fill)
    ix -= gap
    c.drawLine(ix + 11 * s, cy - 12 * s, ix - 3 * s, cy + 3 * s, stroke((90, 170, 255), 5 * s))
    c.drawCircle(ix - 7 * s, cy + 8 * s, 6 * s, paint((90, 170, 255)))
    # the two side sliders
    sx = x + 10 * s
    for sy, sh, nub in ((y + bar + 40 * s, 240 * s, 0.35), (y + bar + 340 * s, 240 * s, 0.62)):
        c.drawRRect(rrect(sx, sy, 22 * s, sh, 11 * s), paint((40, 40, 42), 0.72))
        c.drawRRect(rrect(sx - 2 * s, sy + sh * nub, 26 * s, 26 * s, 8 * s), paint((200, 200, 204)))
    if photo:
        ph = 620 * s
        pw = ph * IMG_CARD.width() / IMG_CARD.height()
        c.save()
        c.translate(x + 110 * s + pw / 2, y + bar + 50 * s + ph / 2)
        c.rotate(-3)
        pp = skia.Paint(AntiAlias=True)
        pp.setImageFilter(skia.ImageFilters.DropShadow(0, 10 * s, 12 * s, 12 * s, skia.Color4f(0, 0, 0, 0.22)))
        c.drawImageRect(IMG_CARD, skia.Rect.MakeXYWH(-pw / 2, -ph / 2, pw, ph), CUBIC, pp)
        c.restore()


# ---------------------------------------------------------------- gouache helpers
def bezier(p0, p1, p2, p3, u):
    v = 1 - u
    return (v ** 3 * p0[0] + 3 * v * v * u * p1[0] + 3 * v * u * u * p2[0] + u ** 3 * p3[0],
            v ** 3 * p0[1] + 3 * v * v * u * p1[1] + 3 * v * u * u * p2[1] + u ** 3 * p3[1])


def poly_part(fn, u0, u1, n=90):
    path = skia.Path()
    first = True
    for i in range(n + 1):
        u = lerp(u0, u1, i / n)
        x, y = fn(u)
        if first:
            path.moveTo(x, y)
            first = False
        else:
            path.lineTo(x, y)
    return path


def draw_stroke_reveal(c, img, x, y, w, h, k):
    """a gouache stroke, painted left to right"""
    if k <= 0:
        return
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(x, y - 40, x + w * k, y + h + 40))
    c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, w, h), SMP, skia.Paint(AntiAlias=True))
    c.restore()


SPATTER_DOTS = [(rx, ry, rr) for rx, ry, rr in zip(
    np.random.default_rng(9).normal(0, 1, 26), np.random.default_rng(10).normal(0, 1, 26),
    np.random.default_rng(11).uniform(5, 21, 26))]


def draw_spatter(c, t, cx, cy):
    if t < SPATTER:
        return
    u = (t - SPATTER) / 0.22
    k = ease_out_cubic(u)
    for rx, ry, rr in SPATTER_DOTS:
        x = cx + rx * 120 * k
        y = cy + ry * 90 * k
        c.drawCircle(x, y, rr * min(1, u * 2.2), paint(ORANGE))


# ---------------------------------------------------------------- T01: the title on the wall
def text_w(s, f):
    return f.measureText(s)


def draw_title(c, t):
    if t < TITLE1[0] or t > PAPER_IN[1] + 0.02:
        return
    w1, w2 = text_w("Art", F_TITLE), text_w("Illustration", F_TITLE)
    k1, k2 = ease_out_cubic(prog(t, TITLE1)), ease_in_out_cubic(prog(t, TITLE2))
    s1w, s2w = w1 + 180, w2 + 160
    y1, y2 = TITLE_Y1 - 246, TITLE_Y2 - 240
    sx = TITLE_X - 90
    draw_stroke_reveal(c, IMG_S1, sx, y1, s1w, 305, k1)
    draw_stroke_reveal(c, IMG_S2, sx, y2, s2w, 318, k2)
    for s, y, w, k in (("Art", TITLE_Y1, w1, k1), ("Illustration", TITLE_Y2, w2, k2)):
        if k <= 0:
            continue
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(TITLE_X - 40, y - 400, TITLE_X - 40 + (w + 90) * k, y + 180))
        c.drawString(s, TITLE_X, y, F_TITLE, paint(INK))
        c.restore()
    draw_spatter(c, t, sx + s1w + 120, y1 + 90)
    # the brush rides the stroke, then leaves
    if t < TITLE2[1] + 0.34:
        if t < TITLE2[0]:
            bx, by = sx + s1w * k1, y1 + 200
        else:
            bx, by = sx + s2w * k2, y2 + 210
        ex = ease_in_back(prog(t, (TITLE2[1], TITLE2[1] + 0.32)))
        pop = smooth(prog(t, (TITLE1[0] - 0.02, TITLE1[0] + 0.1)))
        draw_brush(c, bx + 700 * ex, by - 900 * ex, 28, 0.86 * pop)


# ---------------------------------------------------------------- B01: the paper page (page coordinates)
def pop_state(t, t0, dur=0.3, back=2.0):
    u = (t - t0) / dur
    return 0.45 + 0.55 * ease_out_back(u, back), smooth(u / 0.28), 7 * (1 - ease_out_cubic(u))


def draw_paper(c, t):
    kin = ease_in_out_cubic(prog(t, PAPER_IN))
    kout = ease_in_out_cubic(prog(t, PAPER_OUT))
    if kin <= 0 or kout >= 1:
        return
    y = H * (1 - kin) + H * kout
    if kin < 1 or kout > 0:
        # the leading edge's soft shadow on the footage
        if kin < 1:
            sh = skia.Paint(Shader=skia.GradientShader.MakeLinear(
                [skia.Point(0, y - 150), skia.Point(0, y)], [skia.ColorSetARGB(0, 0, 0, 0), skia.ColorSetARGB(82, 0, 0, 0)]))
            c.drawRect(skia.Rect.MakeLTRB(0, y - 150, W, y), sh)
        else:
            sh = skia.Paint(Shader=skia.GradientShader.MakeLinear(
                [skia.Point(0, y - 150), skia.Point(0, y)], [skia.ColorSetARGB(0, 0, 0, 0), skia.ColorSetARGB(82, 0, 0, 0)]))
            c.drawRect(skia.Rect.MakeLTRB(0, y - 150, W, y), sh)
    c.save()
    c.translate(0, y)
    c.clipRect(skia.Rect.MakeXYWH(0, 0, W, H))
    # slow push on the page
    push = 1 + 0.010 * max(0, t - PAPER_IN[0])
    c.translate(W / 2, H / 2)
    c.scale(push, push)
    c.translate(-W / 2, -H / 2)
    c.drawImage(BG, BG_X, BG_Y, CUBIC)
    # brush tabs, left
    for k, t0 in enumerate(TAB_POP):
        if t < t0:
            continue
        s, a, tw = pop_state(t, t0)
        tw_w, tw_h = 760.0, 760.0 * IMG_TABS[k].height() / IMG_TABS[k].width()
        cx, cy = 660.0, 360.0 + k * 320.0
        c.save()
        c.translate(cx, cy)
        c.rotate(-tw)
        c.scale(s, s)
        c.drawRRect(rrect(-tw_w / 2, -tw_h / 2 + 18, tw_w, tw_h, 26), shadow_paint(0.28 * a, 26))
        c.drawImageRect(IMG_TABS[k], skia.Rect.MakeXYWH(-tw_w / 2, -tw_h / 2, tw_w, tw_h), SMP, skia.Paint(AntiAlias=True, Alphaf=a))
        c.restore()
    # the sphere: pencil circle -> painted
    sph_h = 1180.0
    sph_w = sph_h * IMG_SPHERE.width() / IMG_SPHERE.height()
    sc = (1960.0, 800.0)
    R = 474.0                        # measured on the render: the ball's centre and radius
    circ = (sc[0] - 92.0, sc[1] - 146.0)
    kc = ease_in_out_cubic(prog(t, CIRCLE))
    if kc > 0:
        fn = lambda u: (circ[0] + R * math.cos(-2.1 + u * 6.4), circ[1] + R * math.sin(-2.1 + u * 6.4))
        c.drawPath(poly_part(fn, 0, kc, 140), stroke(GRAPHITE, 11, 0.9))
    kp = prog(t, SPHERE)
    if kp > 0:
        if kp < 1:
            soft = 0.06
            mask = np.clip((kp * (1 + soft) - SPHERE_FIELD) / soft, 0, 1)
            arr = ARR_SPHERE.copy()
            arr[..., 3] = (arr[..., 3] * mask).astype(np.uint8)
            img = to_skia(arr)
        else:
            img = IMG_SPHERE
        c.drawImageRect(img, skia.Rect.MakeXYWH(sc[0] - sph_w / 2, sc[1] - sph_h / 2, sph_w, sph_h), SMP, skia.Paint(AntiAlias=True))
    # pencil while outlining, brush while painting
    if CIRCLE[0] - 0.04 < t < CIRCLE[1]:
        a = -2.1 + kc * 6.4
        draw_pencil(c, circ[0] + R * math.cos(a), circ[1] + R * math.sin(a), 28, 0.95)
    if SPHERE[0] - 0.02 <= t < SPHERE[1] + 0.20:
        u = prog(t, SPHERE)
        bx = circ[0] + R * 0.8 * math.sin(u * 9.0)
        by = circ[1] - R + 2 * R * u
        ex = ease_in_back(prog(t, (SPHERE[1], SPHERE[1] + 0.2)))
        draw_brush(c, bx + 700 * ex, by - 700 * ex, 28, 0.95, wet=(244, 186, 150))
    # swatches, right, in the sheet's two columns
    for k in range(10):
        t0 = SW_POP + 0.045 * k
        if t < t0:
            continue
        s, a, tw = pop_state(t, t0, 0.26)
        im = IMG_SW[k]
        sz = 255.0
        ww, hh = sz, sz * im.height() / im.width()
        cx = (3020.0, 3370.0)[k % 2]
        cy = 310.0 + (k // 2) * 318.0
        c.save()
        c.translate(cx, cy)
        c.rotate(tw * 2)
        c.scale(s, s)
        c.drawImageRect(im, skia.Rect.MakeXYWH(-ww / 2, -hh / 2, ww, hh), SMP, skia.Paint(AntiAlias=True, Alphaf=a))
        c.restore()
    # "Professional"
    kpro = ease_in_out_cubic(prog(t, PRO))
    if kpro > 0:
        tw_ = text_w("Professional", F_PRO)
        x0 = 1760.0 - tw_ / 2
        base = 1880.0
        pulse = 1 + 0.03 * math.sin(math.pi * clamp((t - PRO[1]) / 0.2))
        c.save()
        c.translate(1760.0, base - 130)
        c.scale(pulse, pulse)
        c.translate(-1760.0, -(base - 130))
        draw_stroke_reveal(c, IMG_S3, x0 - 110, base - 346, tw_ + 230, 430, kpro)
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x0 - 40, base - 460, x0 - 40 + (tw_ + 90) * kpro, base + 200))
        c.drawString("Professional", x0, base, F_PRO, paint(INK))
        c.restore()
        c.restore()
    c.restore()


# ---------------------------------------------------------------- P01: logo -> iPad
def draw_procreate(c, t):
    if t < LOGO_RISE[0] or t > IPAD_OUT[1]:
        return
    kr = prog(t, LOGO_RISE)
    kopen = ease_out_back(prog(t, IPAD_OPEN), 1.2)
    kout = ease_in_back(prog(t, IPAD_OUT))
    # the iPad grows out of the logo
    if t >= IPAD_OPEN[0]:
        s = lerp(0.28, 1.0, kopen) * (1 - 0.72 * kout)
        a = smooth(prog(t, (IPAD_OPEN[0], IPAD_OPEN[0] + 0.08))) * (1 - smooth(prog(t, (IPAD_OUT[0] + 0.1, IPAD_OUT[1]))))
        c.save()
        c.translate(*IPAD_C)
        c.scale(s, s)
        if a < 0.998:
            c.saveLayer(None, skia.Paint(Alphaf=a))
        x, y, w, h = -IPAD_W / 2, -IPAD_H / 2, IPAD_W, IPAD_H
        c.drawRRect(rrect(x - 26, y - 26 + 26, w + 52, h + 52, 64), shadow_paint(0.34, 44))
        c.drawRRect(rrect(x - 26, y - 26, w + 52, h + 52, 64), paint((22, 22, 24)))
        c.drawRRect(rrect(x - 26, y - 26, w + 52, h + 52, 64), stroke((120, 122, 128), 4))
        c.save()
        c.clipRRect(rrect(x, y, w, h, 34), skia.ClipOp.kIntersect, True)
        draw_ui(c, x, y, w, h, 1.5)
        # the line the Pencil draws on the canvas
        k = ease_in_out_cubic(prog(t, LINE))
        P = [(-470.0, 280.0), (-180.0, -430.0), (150.0, 520.0), (480.0, -290.0)]
        fn = lambda u: bezier(P[0], P[1], P[2], P[3], u)
        if k > 0:
            c.drawPath(poly_part(fn, 0, k), stroke(MAGENTA, 30))
            q = [(-470.0, 280.0 + 58), (-180.0, -430.0 + 58), (150.0, 520.0 + 58), (480.0, -290.0 + 58)]
            k2 = ease_in_out_cubic(prog(t, (LINE[0] + 0.1, LINE[1])))
            if k2 > 0:
                fq = lambda u: bezier(q[0], q[1], q[2], q[3], u)
                c.drawPath(poly_part(fq, 0, k2), stroke(ORANGE, 30))
        c.restore()
        if t > LINE[0] - 0.08:
            k = ease_in_out_cubic(prog(t, LINE))
            px, py = bezier(P[0], P[1], P[2], P[3], k)
            ex = ease_in_back(prog(t, (LINE[1], LINE[1] + 0.2)))
            draw_pencil(c, px + 500 * ex, py - 700 * ex, 26, 0.9)
        if a < 0.998:
            c.restore()
        c.restore()
    # the logo: up from behind the desk iPad, along an arc, then into the screen
    if t < IPAD_OPEN[0] + 0.2:
        k = ease_out_cubic(kr)
        lid_y = lerp(LID_A[1], LID_B[1], (2240 - LID_A[0]) / (LID_B[0] - LID_A[0]))
        x, y = bezier((2240.0, lid_y + 300), (2240.0, 1000.0), (2500.0, 760.0), IPAD_C, k)
        size = lerp(420.0, 560.0, ease_out_back(prog(t, (LOGO_RISE[0] + 0.12, LOGO_RISE[1])), 2.0))
        kg = ease_in_back(prog(t, (IPAD_OPEN[0] + 0.02, IPAD_OPEN[0] + 0.2)))
        size *= 1 - 0.8 * kg
        a = 1 - smooth(prog(t, (IPAD_OPEN[0] + 0.06, IPAD_OPEN[0] + 0.2)))
        rot = -14 * (1 - ease_out_cubic(prog(t, (LOGO_RISE[0] + 0.1, LOGO_RISE[1]))))
        c.save()
        if y + size / 2 > lid_y - 10:
            clip = skia.Path()
            clip.moveTo(0, 0)
            clip.lineTo(W, 0)
            clip.lineTo(W, LID_B[1] - (W - LID_B[0]) * (LID_A[1] - LID_B[1]) / (LID_B[0] - LID_A[0]))
            clip.lineTo(0, LID_A[1] + LID_A[0] * (LID_A[1] - LID_B[1]) / (LID_B[0] - LID_A[0]))
            clip.close()
            c.clipPath(clip, skia.ClipOp.kIntersect, True)
        c.translate(x, y)
        c.rotate(rot)
        pp = skia.Paint(AntiAlias=True, Alphaf=a)
        pp.setImageFilter(skia.ImageFilters.DropShadow(0, size * 0.03, size * 0.045, size * 0.045, skia.Color4f(0, 0, 0, 0.32)))
        c.drawImageRect(IMG_LOGO, skia.Rect.MakeXYWH(-size / 2, -size / 2, size, size), CUBIC, pp)
        c.restore()


# ---------------------------------------------------------------- V01: vector / raster
def draw_drum(c, cx, cy, R, pull=0.0):
    """the boy's drum, flat; pull drags the top node upward (only the vector version moves)"""
    K = 0.5523 * R
    top = cy - R - pull
    path = skia.Path()
    path.moveTo(cx, top)
    path.cubicTo(cx + K, top, cx + R, cy - K, cx + R, cy)
    path.cubicTo(cx + R, cy + K, cx + K, cy + R, cx, cy + R)
    path.cubicTo(cx - K, cy + R, cx - R, cy + K, cx - R, cy)
    path.cubicTo(cx - R, cy - K, cx - K, top, cx, top)
    path.close()
    c.drawPath(path, paint(RIM))
    r2 = R * 0.86
    k2 = 0.5523 * r2
    t2 = cy - r2 - pull * 0.86
    inner = skia.Path()
    inner.moveTo(cx, t2)
    inner.cubicTo(cx + k2, t2, cx + r2, cy - k2, cx + r2, cy)
    inner.cubicTo(cx + r2, cy + k2, cx + k2, cy + r2, cx, cy + r2)
    inner.cubicTo(cx - k2, cy + r2, cx - r2, cy + k2, cx - r2, cy)
    inner.cubicTo(cx - r2, cy - k2, cx - k2, t2, cx, t2)
    inner.close()
    skin = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
        [skia.Point(cx - r2, cy + r2), skia.Point(cx + r2, cy - r2)],
        [skia.ColorSetRGB(240, 142, 52), skia.ColorSetRGB(255, 200, 96)]))
    c.drawPath(inner, skin)
    return path


_ras_cache = {}


def raster_drum(n):
    if n not in _ras_cache:
        s = skia.Surface(n, n)
        cv = s.getCanvas()
        cv.clear(skia.ColorTRANSPARENT)
        draw_drum(cv, n / 2, n / 2, n / 2 - 0.6)
        _ras_cache[n] = s.makeImageSnapshot()
    return _ras_cache[n]


V_C, R_C, DR = (580.0, 680.0), (2880.0, 660.0), 390.0


def group_exit(t, t0, idx=0):
    u = (t - t0 - idx * 0.05) / 0.22
    return 1 - 0.75 * ease_in_back(u), 1 - smooth((u - 0.45) / 0.55)


def draw_label(c, s, cx, base, t, t0, f=F_VR):
    if t < t0:
        return
    u = (t - t0) / 0.24
    a = smooth(u / 0.6)
    sc = 0.7 + 0.3 * ease_out_back(u, 2.0)
    w = f.measureText(s)
    c.save()
    c.translate(cx, base - 70)
    c.scale(sc, sc)
    c.drawString(s, -w / 2, 70 + 9, f, shadow_paint(0.42 * a, 13))
    c.drawString(s, -w / 2, 70, f, paint(WHITE, a))
    c.restore()


def draw_vector_raster(c, t):
    if t < VEC_POP or t > VR_OUT + 0.34:
        return
    # vector
    u = (t - VEC_POP) / 0.32
    s = (0.45 + 0.55 * ease_out_back(u, 2.0))
    es, ea = group_exit(t, VR_OUT, 0)
    c.save()
    c.translate(*V_C)
    c.rotate(-10 * (1 - ease_out_cubic(u)))
    c.scale(s * es, s * es)
    a = smooth(u / 0.28) * ea
    c.saveLayer(None, skia.Paint(Alphaf=a))
    c.drawCircle(0, 22, DR, shadow_paint(0.28, 24))
    kp = prog(t, VEC_PULL)
    pull = 74 * math.sin(math.pi * ease_in_out_cubic(kp)) if 0 < kp < 1 else 0.0
    draw_drum(c, 0, 0, DR, pull)
    # nodes + handles, one by one on the word
    K = 0.5523 * DR
    nodes = [(0, -DR - pull, 1, 0), (DR, 0, 0, 1), (0, DR, 1, 0), (-DR, 0, 0, 1)]
    for k, (nx, ny, hx, hy) in enumerate(nodes):
        kn = ease_out_back((t - VEC_POP - 0.06 - k * 0.05) / 0.2, 2.0)
        if kn <= 0:
            continue
        L = K * 0.82 * kn
        c.drawLine(nx - hx * L, ny - hy * L, nx + hx * L, ny + hy * L, stroke(WHITE, 5))
        for sg in (-1, 1):
            c.drawCircle(nx + sg * hx * L, ny + sg * hy * L, 15 * kn, paint(MAGENTA))
            c.drawCircle(nx + sg * hx * L, ny + sg * hy * L, 15 * kn, stroke(WHITE, 4))
        q = 22 * kn
        c.drawRect(skia.Rect.MakeLTRB(nx - q, ny - q, nx + q, ny + q), paint(WHITE))
        c.drawRect(skia.Rect.MakeLTRB(nx - q, ny - q, nx + q, ny + q), stroke((40, 40, 44), 4))
    c.restore()
    c.restore()
    if ea > 0:
        c.save()
        c.translate(V_C[0], 1270)
        c.scale(es, es)
        c.translate(-V_C[0], -1270)
        c.saveLayer(None, skia.Paint(Alphaf=ea))
        draw_label(c, "Vektor", V_C[0], 1270, t, VEC_POP + 0.04)
        c.restore()
        c.restore()
    # raster
    if t >= RAS_POP:
        u = (t - RAS_POP) / 0.3
        s = 0.45 + 0.55 * ease_out_back(u, 2.0)
        es, ea = group_exit(t, VR_OUT, 1)
        n = 96
        for tt, nn in zip(RAS_STEPS, (96, 44, 22)):
            if t >= tt:
                n = nn
        c.save()
        c.translate(*R_C)
        c.rotate(10 * (1 - ease_out_cubic(u)))
        c.scale(s * es, s * es)
        a = smooth(u / 0.28) * ea
        c.saveLayer(None, skia.Paint(Alphaf=a))
        c.drawCircle(0, 22, DR, shadow_paint(0.28, 24))
        c.drawImageRect(raster_drum(n), skia.Rect.MakeXYWH(-DR, -DR, 2 * DR, 2 * DR), NEAREST)
        c.restore()
        c.restore()
        if ea > 0:
            c.save()
            c.translate(R_C[0], 1270)
            c.scale(es, es)
            c.translate(-R_C[0], -1270)
            c.saveLayer(None, skia.Paint(Alphaf=ea))
            draw_label(c, "Raster", R_C[0], 1270, t, RAS_POP + 0.04)
            c.restore()
            c.restore()


# ---------------------------------------------------------------- S01: the sketchbook
def doodle(c, k, w, h):
    """pencil studies on the pages, drawn in graphite (coordinates about the page centre)"""
    g = stroke(GRAPHITE, 10, 0.9)
    f = stroke(GRAPHITE, 6, 0.6)
    if k == 0:   # sphere with hatching
        R = 240
        c.drawCircle(0, 30, R, g)
        for i in range(9):
            x = 40 + i * 22
            yy = math.sqrt(max(0, R * R - x * x))
            c.drawLine(x, 30 + yy * 0.86, x + 70, 30 + yy * 0.2, f)
        c.drawOval(skia.Rect.MakeLTRB(-260, 262, 200, 312), f)
    elif k == 1:  # cube
        p = skia.Path()
        for a, b in (((-180, -60), (60, -160)), ((60, -160), (240, -40)), ((240, -40), (0, 70)), ((0, 70), (-180, -60)),
                     ((-180, -60), (-180, 190)), ((-180, 190), (0, 330)), ((0, 330), (0, 70)), ((0, 330), (240, 200)), ((240, 200), (240, -40))):
            p.moveTo(*a)
            p.lineTo(*b)
        c.drawPath(p, g)
        for i in range(10):
            c.drawLine(20 + i * 22, 90 - i * 10, 20 + i * 22, 300 - i * 10, f)
    elif k == 2:  # an eye
        p = skia.Path()
        p.moveTo(-270, 40)
        p.quadTo(0, -210, 270, 30)
        p.quadTo(0, 200, -270, 40)
        c.drawPath(p, g)
        c.drawCircle(0, 20, 96, g)
        c.drawCircle(0, 20, 42, paint(GRAPHITE, 0.9))
        c.drawCircle(24, -8, 15, paint(WHITE))
        for i in range(7):
            x = -190 + i * 62
            c.drawLine(x, -70 - 40 * math.sin(i / 6 * math.pi), x - 18 + i * 6, -110 - 56 * math.sin(i / 6 * math.pi), f)
    elif k == 3:  # a leaf
        p = skia.Path()
        p.moveTo(-40, 310)
        p.cubicTo(-300, 120, -180, -210, 80, -300)
        p.cubicTo(200, -100, 170, 190, -40, 310)
        c.drawPath(p, g)
        c.drawLine(-60, 360, 70, -220, g)
        for i in range(5):
            y = 200 - i * 90
            c.drawLine(-30 + i * 22, y, -160 + i * 26, y - 96, f)
            c.drawLine(-30 + i * 22, y, 110 + i * 10, y - 110, f)
    elif k == 4:  # a hat (the boy's doʻppi)
        p = skia.Path()
        p.moveTo(-260, 130)
        p.lineTo(-200, -120)
        p.quadTo(0, -220, 200, -120)
        p.lineTo(260, 130)
        p.quadTo(0, 240, -260, 130)
        c.drawPath(p, g)
        q = skia.Path()
        q.moveTo(-232, 30)
        q.quadTo(0, 130, 232, 30)
        c.drawPath(q, f)
        c.drawLine(-200, -120, 0, 8 + 66, f)
        c.drawLine(200, -120, 0, 8 + 66, f)


def draw_page(c, k, w, h):
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, 26), paint((252, 249, 241)))
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, 26), stroke((226, 220, 206), 3))
    if k < 5:
        doodle(c, k, w, h)


def draw_book(c, t):
    if t < BOOK_POP or t > BOOK_OUT + 0.3:
        return
    u = (t - BOOK_POP) / 0.3
    s = 0.45 + 0.55 * ease_out_back(u, 2.0)
    es, ea = group_exit(t, BOOK_OUT, 0)
    a = smooth(u / 0.28) * ea
    pulse = 1 + 0.035 * math.sin(math.pi * clamp((t - DARS_PULSE) / 0.24))
    w, h = BOOK_W, BOOK_H
    c.save()
    c.translate(*BOOK_C)
    c.rotate(6 * (1 - ease_out_cubic(u)) + 2.2)
    c.scale(s * es * pulse, s * es * pulse)
    if a < 0.998:
        c.saveLayer(None, skia.Paint(Alphaf=a))
    # the back pages
    c.drawRRect(rrect(-w / 2 + 12, -h / 2 + 34, w, h, 26), shadow_paint(0.34, 34))
    for i in (3, 2, 1):
        c.drawRRect(rrect(-w / 2 + i * 5, -h / 2 + i * 7, w, h, 26), paint((236, 230, 216)))
    # which page lies on top, and which is turning
    top = sum(1 for f in FLIPS if t >= f + 0.18)
    draw_page(c, min(top, 5), w, h)
    for k, f in enumerate(FLIPS):
        if f <= t < f + 0.18:
            th = ease_in_out_cubic((t - f) / 0.18) * math.pi * 0.5
            cs = math.cos(th)
            persp = math.sin(th) * 120
            m = skia.Matrix()
            ok = m.setPolyToPoly(
                [skia.Point(-w / 2, -h / 2), skia.Point(w / 2, -h / 2), skia.Point(w / 2, h / 2), skia.Point(-w / 2, h / 2)],
                [skia.Point(-w / 2, -h / 2), skia.Point(w / 2, -h / 2), skia.Point(w / 2 + persp, -h / 2 + h * cs), skia.Point(-w / 2 - persp, -h / 2 + h * cs)])
            c.save()
            if ok:
                c.concat(m)
            draw_page(c, k, w, h)
            c.restore()
    # "1-dars" on the clean page
    kd = ease_in_out_cubic(prog(t, DARS))
    if kd > 0:
        tw_ = F_DARS.measureText("1-dars")
        x0 = -tw_ / 2
        draw_stroke_reveal(c, IMG_S1, x0 - 70, -196, tw_ + 150, 300, kd)
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x0 - 30, -320, x0 - 30 + (tw_ + 70) * kd, 200))
        c.drawString("1-dars", x0, 60, F_DARS, paint(INK))
        c.restore()
    # the binding: a row of rings
    for i in range(11):
        x = -w / 2 + 70 + i * (w - 140) / 10
        c.drawRRect(rrect(x - 9, -h / 2 - 28, 18, 58, 9), paint((96, 100, 108)))
    if a < 0.998:
        c.restore()
    c.restore()


# ---------------------------------------------------------------- H01: before / after on the palms
def hold_exit(t, idx):
    return group_exit(t, HOLD_OUT, idx)


def draw_photo(c, t):
    if t < PHOTO_POP or t > HOLD_OUT + 0.36:
        return
    px, py = palm_right(t)
    u = (t - PHOTO_POP) / 0.36
    s = 0.30 + 0.70 * ease_out_back(u, 1.9)
    a = smooth(u / 0.25)
    es, ea = hold_exit(t, 0)
    h = PHOTO_H
    w = h * IMG_CARD.width() / IMG_CARD.height()
    c.save()
    c.translate(px + PHOTO_DX * 0.2, py + PHOTO_DY)
    c.scale(s * es, s * es)
    c.rotate(3.5 + 7 * (1 - ease_out_cubic(u)))
    pp = skia.Paint(AntiAlias=True, Alphaf=a * ea)
    pp.setImageFilter(skia.ImageFilters.DropShadow(0, h * 0.03, h * 0.04, h * 0.04, skia.Color4f(0, 0, 0, 0.32)))
    c.drawImageRect(IMG_CARD, skia.Rect.MakeXYWH(-w / 2 + PHOTO_DX * 0.8, -h, w, h), CUBIC, pp)
    c.restore()


def char_image(t):
    k = prog(t, COLOUR)
    if k <= 0:
        return IMG_SKETCH, None
    if k >= 1:
        return IMG_CHAR, None
    soft = 0.08
    mask = np.clip((k * (1 + soft) - CHAR_FIELD) / soft, 0, 1)
    arr = ARR_CHAR.copy()
    arr[..., 3] = (arr[..., 3] * mask).astype(np.uint8)
    return IMG_SKETCH, to_skia(arr)


def draw_character(c, t):
    if t < CHAR_POP or t > HOLD_OUT + 0.40:
        return
    px, py = palm_left(t)
    u = (t - CHAR_POP) / 0.42
    s = 0.25 + 0.75 * ease_out_back(u, 1.7)
    a = smooth(u / 0.2)
    es, ea = hold_exit(t, 1)
    kick = 1 + 0.06 * math.sin(math.pi * clamp((t - CHAR_KICK) / 0.26))
    h = CHAR_H
    w = h * IMG_CHAR.width() / IMG_CHAR.height()
    fx, fy = px - 240, py + 22
    # a contact shadow on the hand
    c.drawOval(skia.Rect.MakeLTRB(fx - 300 * s, fy - 34 * s, fx + 320 * s, fy + 34 * s), shadow_paint(0.26 * a * ea, 24))
    c.save()
    c.translate(fx, fy)
    c.rotate(-8 * (1 - ease_out_cubic(u)))
    c.scale(s * es * kick, s * es * (2 - kick))
    base, over = char_image(t)
    rect = skia.Rect.MakeXYWH(-w * CHAR_FX, -h, w, h)
    pp = skia.Paint(AntiAlias=True, Alphaf=a * ea)
    pp.setImageFilter(skia.ImageFilters.DropShadow(0, h * 0.02, h * 0.03, h * 0.03, skia.Color4f(0, 0, 0, 0.30)))
    c.drawImageRect(base, rect, CUBIC, pp)
    if over is not None:
        c.drawImageRect(over, rect, SMP, skia.Paint(AntiAlias=True, Alphaf=a * ea))
    c.restore()
    # the brush that paints the colour in
    if COLOUR[0] - 0.04 <= t < COLOUR[1] + 0.2:
        k = prog(t, COLOUR)
        bx = fx - w * CHAR_FX + w * (0.5 + 0.42 * math.sin(k * 15))
        by = fy - h + h * k
        ex = ease_in_back(prog(t, (COLOUR[1], COLOUR[1] + 0.2)))
        pop = smooth(prog(t, (COLOUR[0] - 0.04, COLOUR[0] + 0.06)))
        draw_brush(c, bx - 500 * ex, by - 800 * ex, 24, 0.82 * pop, wet=MAGENTA)


def ribbon_fn(i, t):
    """one stripe's centre line, from the photo over the head to the character; offset across the band"""
    px, py = palm_right(t)
    lx, ly = palm_left(t)
    off = (i - 2.5) * 44
    p0 = (px - 40, py - 760 + off * 0.7)
    p1 = (px - 300, -210.0 + off)     # high enough to bridge over the head, in full view
    p2 = (lx + 330, -190.0 + off)
    p3 = (lx + 150, ly - 1000 + off * 0.7)
    return lambda u: bezier(p0, p1, p2, p3, u)


def draw_ribbon(c, t):
    k1 = ease_in_out_cubic(prog(t, RIBBON))
    k0 = ease_in_out_cubic(prog(t, RIBBON_TAIL))
    if k1 <= 0 or k0 >= 1:
        return
    for i, col in enumerate(RIBBON_COLS):
        d = (i - 2.5) * 0.012
        a, b = clamp(k0 + d), clamp(k1 + d)
        if b > a:
            # a dry painted edge, not a clean vector band
            p = stroke(col, 36 + (i * 7) % 13)
            p.setPathEffect(skia.DiscretePathEffect.Make(22, 3.5, 7 + i))
            c.drawPath(poly_part(ribbon_fn(i, t), a, b, 70), p)


def ribbon_on(t):
    return RIBBON[0] <= t < RIBBON_TAIL[1]


# ---------------------------------------------------------------- E01: the canvas
def draw_end(c, t):
    k = ease_in_out_cubic(prog(t, UI_UP))
    if k <= 0:
        return
    y = H * (1 - k)
    if k < 1:
        sh = skia.Paint(Shader=skia.GradientShader.MakeLinear(
            [skia.Point(0, y - 150), skia.Point(0, y)], [skia.ColorSetARGB(0, 0, 0, 0), skia.ColorSetARGB(82, 0, 0, 0)]))
        c.drawRect(skia.Rect.MakeLTRB(0, y - 150, W, y), sh)
    c.save()
    c.translate(0, y)
    draw_ui(c, 0, 0, W, H, 2.0, photo=True)
    # the first circle, the head of the character, in pencil
    kl = prog(t, UI_LINE)
    if kl > 0:
        cx, cy, R = 2460.0, 1140.0, 470.0
        fn = lambda u: (cx + R * math.cos(-2.0 + u * 6.4), cy + R * 0.96 * math.sin(-2.0 + u * 6.4))
        c.drawPath(poly_part(fn, 0, ease_out_cubic(kl), 120), stroke(GRAPHITE, 14, 0.9))
        px, py = fn(ease_out_cubic(kl))
        c.save()
        c.translate(0, 0)
        draw_pencil(c, px, py, 28, 1.2 * smooth(kl * 14))
        c.restore()
    c.restore()


# ---------------------------------------------------------------- frame
_matte_cache = {}


def person_image(frame, i):
    """the speaker cut from this frame by the matte (1080p, scaled up)"""
    m = Image.open(f"{SP}/matte/{i:04d}.png").resize((W, H), Image.BILINEAR)
    arr = np.array(frame)
    arr[..., 3] = np.asarray(m)
    return to_skia(arr)


def compose(frame, t, out, fi):
    surf = skia.Surface(out)
    c = surf.getCanvas()
    vid = skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    c.clear(skia.ColorBLACK)
    c.drawImage(vid, 0, 0)
    if ribbon_on(t):
        draw_ribbon(c, t)
        c.drawImage(person_image(frame, fi), 0, 0)
    draw_title(c, t)
    draw_procreate(c, t)
    draw_vector_raster(c, t)
    draw_book(c, t)
    draw_photo(c, t)
    draw_character(c, t)
    draw_paper(c, t)
    draw_end(c, t)
    return out


# windows with no overlay at all pass the source frame through untouched
ACTIVE = [(TITLE1[0], PAPER_OUT[1]), (LOGO_RISE[0], IPAD_OUT[1]), (VEC_POP, VR_OUT + 0.34), (BOOK_POP, BOOK_OUT + 0.30),
          (PHOTO_POP, HOLD_OUT + 0.42), (UI_UP[0], END + 1)]
MOVES = [  # (start, end, samples): windows where something moves fast enough to need motion blur
    (*TITLE1, 4), (*TITLE2, 4), (TITLE2[1], TITLE2[1] + 0.34, 6),
    (*PAPER_IN, 22), (*PAPER_OUT, 22), *[(a, a + 0.3, 4) for a in TAB_POP], (PRO[0], PRO[0] + 0.1, 4),
    (LOGO_RISE[0], IPAD_OPEN[1] + 0.02, 8), (IPAD_OUT[0], IPAD_OUT[1], 8), (LINE[1], LINE[1] + 0.2, 6),
    (VEC_POP, VEC_POP + 0.32, 5), (RAS_POP, RAS_POP + 0.3, 5), (VR_OUT, VR_OUT + 0.34, 5),
    (BOOK_POP, BOOK_POP + 0.3, 5), *[(f, f + 0.18, 5) for f in FLIPS], (BOOK_OUT, BOOK_OUT + 0.3, 5),
    (PHOTO_POP, PHOTO_POP + 0.36, 6), (CHAR_POP, CHAR_POP + 0.42, 6), (RIBBON[0], RIBBON_TAIL[1], 6), (HOLD_OUT, HOLD_OUT + 0.4, 6),
    (*UI_UP, 22),
]
SHUTTER = 0.5


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b:
            n = max(n, k)
    return n


def render_frame(frame, t, out, fi):
    if not any(a - 0.5 / FPS < t < b for a, b in ACTIVE):
        out[:] = frame
        return out
    n = blur_samples(t)
    if n == 1:
        return compose(frame, t, out, fi)
    acc = np.zeros(out.shape, np.float32)
    for k in range(n):
        ts = t + ((k + 0.5) / n - 0.5) * SHUTTER / FPS
        acc += compose(frame, clamp(ts, 0.0, END - 1e-4), out, fi)
    out[:] = np.round(acc / n).astype(np.uint8)
    return out


# ---------------------------------------------------------------- io
def decode_cmd(extra_in=(), extra_out=()):
    return [FFMPEG, "-v", "error", *extra_in, "-i", SRC, *extra_out,
            "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba",
            "-f", "rawvideo", "-pix_fmt", "rgba", "-"]


def grab(t):
    raw = subprocess.run(decode_cmd(("-ss", f"{t:.4f}"), ("-frames:v", "1")), capture_output=True, check=True).stdout
    return np.frombuffer(raw[:W * H * 4], np.uint8).reshape(H, W, 4).copy()


def snap(t):
    return min(round(t * FPS), NFRAMES - 1)


def preview(times, scale=0.2, name="sheet"):
    tiles = []
    for t in times:
        i = snap(t)
        t = i / FPS
        fr = grab(t)
        out = render_frame(fr, t, np.zeros_like(fr), i)
        im = Image.fromarray(out[..., :3])
        im.resize((W // 2, H // 2), Image.LANCZOS).save(f"{SP}/prev/full_{t:.2f}.jpg", quality=90)
        tiles.append((t, im.resize((int(W * scale), int(H * scale)), Image.LANCZOS)))
    cols = 4
    tw, th = tiles[0][1].size
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * (th + 26)), "white")
    d = ImageDraw.Draw(sheet)
    for i, (t, im) in enumerate(tiles):
        x, y = (i % cols) * tw, (i // cols) * (th + 26)
        sheet.paste(im, (x, y + 26))
        d.text((x + 6, y + 6), f"{t:.2f} s", fill="black")
    sheet.save(f"{SP}/prev/{name}.jpg", quality=88)
    print("sheet", f"{SP}/prev/{name}.jpg")


def full(out_path):
    dec = subprocess.Popen(decode_cmd(), stdout=subprocess.PIPE, bufsize=W * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
         "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    out = np.zeros((H, W, 4), np.uint8)
    i = 0
    while True:
        raw = dec.stdout.read(W * H * 4)
        if len(raw) < W * H * 4:
            break
        frame = np.frombuffer(raw, np.uint8).reshape(H, W, 4)
        t = i / FPS
        enc.stdin.write(render_frame(frame, t, out, i).tobytes())
        i += 1
        if i % 30 == 0:
            print(f"  frame {i}  t={i / FPS:.2f}", flush=True)
    enc.stdin.close()
    enc.wait()
    dec.wait()
    print("frames", i, "->", out_path)


if __name__ == "__main__":
    os.makedirs(f"{SP}/prev", exist_ok=True)
    if sys.argv[1] == "preview":
        preview([float(x) for x in sys.argv[2:]])
    elif sys.argv[1] == "still":
        i = snap(float(sys.argv[2]))
        fr = grab(i / FPS)
        Image.fromarray(render_frame(fr, i / FPS, np.zeros_like(fr), i)[..., :3]).save(f"{SP}/prev/still_{i / FPS:.2f}.png")
    elif sys.argv[1] == "full":
        full(sys.argv[2])
