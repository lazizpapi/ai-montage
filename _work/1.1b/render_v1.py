"""1.1b montage ("1.1 (1).mp4", 8.2 s hook). Scenario: motion_scenario.md in this folder.

B01 0.00-1.96  footage: "Agar siz" wipes in top-left; </> tile + "Dasturchi" pill (left), SMM tile + pill (right)
B02 1.96-4.00  blue crumpled paper: person + Telegram badge + "Telegram menejer" -> pan -> person + briefcase
               + "Biznes egasi" -> snap zoom
B03 4.00-6.67  footage punched in x1.25: laptop tile + "Frilans" pill (left), coins piling up (right)
B04 6.67-end   footage becomes the player of a rebuilt YouTube page; push, snap zoom on "aynan"

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4  |  render.py info
"""
import math
import os
import subprocess
import sys

import numpy as np
import skia
from PIL import Image, ImageDraw

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
SRC = f"{ROOT}/1.1 (1).mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1920, 1080
FPS_STR, FPS = "24000/1001", 24000 / 1001


def on_frame(t):
    """first frame start at or after t (cuts land on whole frames)"""
    return math.ceil(t * FPS - 1e-6) / FPS


# ---------------------------------------------------------------- timeline (seconds)
# words: Agar 0.00 · siz 0.28 · dasturchi 0.40 · SMM-chi 1.14 · Telegram 1.96 · menejer 2.45 · biznes 2.92 ·
#        egasi 3.36 · frilans 4.04 · pul 4.72 · topish 4.90 · istagida 5.36 · mana 6.70 · aynan 7.40 · end 8.22
CUT2 = on_frame(1.94)          # -> paper, on "Telegram"
CUT3 = on_frame(4.00)          # -> punched-in footage, on "frilans"
CUT4 = on_frame(6.66)          # -> YouTube page, on "mana"
END = 197 / FPS

AGAR_WIPE = (0.0, 0.25)
SIZ_IN = 0.28
TILE1_POP, PILL1 = 0.32, 0.48  # "dasturchi"
TILE2_POP, PILL2 = 1.06, 1.20  # "SMM-chi"

GLYPH1_POP = CUT2
TG_BADGE = 2.02
PILL3 = 2.42                   # "menejer"
PAN = (2.66, 2.90)
BRIEF_POP = 2.96               # "biznes"
PILL4 = 3.32                   # "egasi"
SNAP2 = 3.48

LAPTOP_POP = CUT3
PILL5 = 4.10
COIN_T = [4.66, 4.90, 5.06, 5.18, 5.28, 5.36, 5.43, 5.49, 5.54, 5.59, 5.63, 5.67, 5.71, 5.75]   # 1st 2 frames before "pul"
COIN_STACK = [1, 0, 2, 1, 0, 2, 1, 0, 2, 1, 0, 2, 1, 1]                                  # stacks end 4 / 6 / 4
COIN_FALL = 0.16

SNAP4 = 7.36                   # "aynan"

# sounds (sfx.py): (time, kind, peak dB, pan -1..1)
SFX = [
    (TILE1_POP + 0.06, "pop", -28, -0.45),
    (TG_BADGE + 0.06, "pop", -28, 0.2),
    (COIN_T[0] + COIN_FALL, "coin", -30, 0.45),
]

# ---------------------------------------------------------------- look
WHITE = (255, 255, 255)
GLYPH = (243, 245, 248)
PILL_BLUE = (27, 144, 206)          # #1b90ce
INK_DARK = (43, 47, 54)             # #2b2f36
SCREEN_BLUE = (23, 143, 204)        # #178fcc
ORANGE = (217, 119, 87)             # #d97757
COIN_FACE, COIN_RIM, COIN_LINE = (242, 193, 78), (217, 162, 39), (196, 140, 26)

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


def paint(rgb, alpha=1.0, **kw):
    return skia.Paint(AntiAlias=True, Color4f=skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, alpha), **kw)


def shadow_paint(alpha, blur):
    return paint((0, 0, 0), alpha, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


def font(name, size):
    f = skia.Font(TF[name], size)
    f.setSubpixel(True)
    f.setHinting(skia.FontHinting.kNone)
    f.setLinearMetrics(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


def text_w(f, s):
    return f.measureText(s)


SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())


def load(path):
    arr = np.ascontiguousarray(np.array(Image.open(path).convert("RGBA")))
    img = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return img.withDefaultMipmaps()


TF = {
    "U900": skia.Typeface.MakeFromFile(f"{SP}/fonts/Urbanist-900.ttf"),
    "U800": skia.Typeface.MakeFromFile(f"{SP}/fonts/Urbanist-800.ttf"),
    "U700": skia.Typeface.MakeFromFile(f"{SP}/fonts/Urbanist-700.ttf"),
    "R500": skia.Typeface.MakeFromFile(f"{SP}/fonts/Roboto-Medium.ttf"),
    "R700": skia.Typeface.MakeFromFile(f"{SP}/fonts/Roboto-Bold.ttf"),
}
F_HOOK = font("U900", 108)          # "Agar siz", 10 % of frame height
F_PILL = font("U700", 40)           # pills on the footage, 3.7 %
F_PILL_PAPER = font("U700", 42)     # pills on paper, 3.9 %
F_COIN = font("U800", 48)
F_YT = font("R500", 19)
F_YT_LOGO = font("R700", 25)

PAPER = load(f"{SP}/assets/paper.png")
PAPER_Y = -30                       # paper is 1140 tall; canvas y = screen y at zoom 1
TELEGRAM = load(f"{ROOT}/telegram.png")
YT_ICON = {n: load(f"{ROOT}/_work/4.1/assets/{n}.png") for n in ("like", "dislike", "share", "more")}


# ---------------------------------------------------------------- shared components
def pop_state(t, t0, dur=0.22, rot0=25.0, s0=0.5, back=2.4):
    """twist pop: (scale, rotation deg, alpha) or None before t0"""
    if t < t0:
        return None
    k = (t - t0) / dur
    return s0 + (1 - s0) * ease_out_back(k, back), rot0 * (1 - ease_out_cubic(k)), smooth(k / 0.25)


def bob(t, amp=4.0, period=1.6, phase=0.0):
    return amp * math.sin(2 * math.pi * (t / period + phase))


def with_alpha(c, alpha, fn):
    if alpha <= 0.002:
        return
    if alpha < 0.998:
        c.saveLayer(None, skia.Paint(Alphaf=alpha))
        fn()
        c.restore()
    else:
        fn()


def draw_tile(c, cx, cy, size, glyph, st):
    """white keycap tile with a soft shadow; st = pop_state"""
    if st is None:
        return
    s, rot, a = st

    def body():
        c.save()
        c.translate(cx, cy)
        c.rotate(rot)
        c.scale(s, s)
        r = size * 0.22
        c.drawRRect(rrect(-size / 2, -size / 2 + size * 0.07, size, size, r), shadow_paint(0.30, size * 0.11))
        c.drawRRect(rrect(-size / 2, -size / 2, size, size, r), paint(WHITE))
        c.drawRRect(rrect(-size / 2, -size / 2, size, size, r),
                    paint((0, 0, 0), 0.06, Style=skia.Paint.kStroke_Style, StrokeWidth=1.5))
        glyph(c, size)
        c.restore()
    with_alpha(c, a, body)


def draw_pill(c, t, t0, anchor_x, cy, label, f, direction):
    """blue label that grows out of anchor_x (direction +1 = rightward, -1 = leftward)"""
    if t < t0:
        return
    fs = f.getSize()
    tw = text_w(f, label)
    pad, ph = fs * 0.62, fs * 1.78
    pw = tw + 2 * pad
    k = (t - t0) / 0.14
    w = pw * min(ease_out_back(k, 1.8), 1.06)
    hgt = ph * lerp(0.7, 1.0, ease_out_cubic(k * 1.4))
    if w < 2:
        return
    x0 = anchor_x if direction > 0 else anchor_x - w
    r = ph * 0.30
    shape = rrect(x0, cy - hgt / 2, w, hgt, r)
    c.save()
    c.translate(0, 4)
    c.drawRRect(shape, shadow_paint(0.22 * smooth(k), 9))
    c.restore()
    c.drawRRect(shape, paint(PILL_BLUE))
    c.drawRRect(shape, paint(WHITE, 0.30, Style=skia.Paint.kStroke_Style, StrokeWidth=2))
    ta = smooth((t - t0 - 0.05) / 0.10)
    if ta > 0:
        c.save()
        c.clipRRect(shape, skia.ClipOp.kIntersect, True)
        tx = (anchor_x + pad if direction > 0 else anchor_x - pw + pad) + 8 * (1 - ta) * direction
        bounds = skia.Rect()
        f.measureText("Hg", skia.TextEncoding.kUTF8, bounds)
        base = cy + fs * 0.36
        c.drawString(label, tx, base, f, paint(WHITE, ta))
        c.restore()


# ---------------------------------------------------------------- glyphs (drawn centred at 0,0 in a tile of `s`)
def stroke(rgb, w, alpha=1.0):
    return paint(rgb, alpha, Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                 StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)


def polyline(pts, s):
    p = skia.Path()
    p.moveTo(pts[0][0] * s, pts[0][1] * s)
    for x, y in pts[1:]:
        p.lineTo(x * s, y * s)
    return p


def glyph_code(c, s):
    pen = stroke(INK_DARK, s * 0.075)
    c.drawPath(polyline([(-0.17, -0.17), (-0.33, 0.0), (-0.17, 0.17)], s), pen)
    c.drawPath(polyline([(0.17, -0.17), (0.33, 0.0), (0.17, 0.17)], s), pen)
    c.drawPath(polyline([(0.075, -0.21), (-0.075, 0.21)], s), stroke(ORANGE, s * 0.075))


def heart_path(cx, cy, h):
    p = skia.Path()
    p.moveTo(cx, cy + h * 0.38)
    p.cubicTo(cx - h * 0.75, cy - h * 0.05, cx - h * 0.38, cy - h * 0.62, cx, cy - h * 0.22)
    p.cubicTo(cx + h * 0.38, cy - h * 0.62, cx + h * 0.75, cy - h * 0.05, cx, cy + h * 0.38)
    p.close()
    return p


def glyph_smm(c, s):
    tail = skia.Path()
    tail.moveTo(-0.20 * s, 0.13 * s)
    tail.lineTo(-0.27 * s, 0.31 * s)
    tail.lineTo(-0.02 * s, 0.15 * s)
    tail.close()
    c.drawPath(tail, paint(PILL_BLUE))
    c.drawRRect(rrect(-0.31 * s, -0.27 * s, 0.62 * s, 0.45 * s, 0.13 * s), paint(PILL_BLUE))
    c.drawPath(heart_path(0, -0.045 * s, 0.34 * s), paint(WHITE))


def glyph_laptop(c, s):
    c.drawRRect(rrect(-0.31 * s, -0.27 * s, 0.62 * s, 0.42 * s, 0.045 * s), paint(INK_DARK))
    c.drawRRect(rrect(-0.27 * s, -0.235 * s, 0.54 * s, 0.35 * s, 0.02 * s), paint(SCREEN_BLUE))
    for i, (x, wd) in enumerate([(-0.21, 0.30), (-0.16, 0.22), (-0.16, 0.27), (-0.21, 0.16)]):
        c.drawRRect(rrect(x * s, (-0.18 + i * 0.075) * s, wd * s, 0.035 * s, 0.017 * s), paint(WHITE, 0.85))
    base = skia.Path()
    base.moveTo(-0.40 * s, 0.16 * s)
    base.lineTo(0.40 * s, 0.16 * s)
    base.lineTo(0.36 * s, 0.215 * s)
    base.lineTo(-0.36 * s, 0.215 * s)
    base.close()
    c.drawPath(base, paint((58, 63, 71)))
    c.drawRRect(rrect(-0.07 * s, 0.16 * s, 0.14 * s, 0.022 * s, 0.01 * s), paint((30, 33, 38)))


# ---------------------------------------------------------------- B01 · footage + hook words + role tiles
HOOK_X, HOOK_BASE = 90, 190
TILE1 = (185, 335, 150)             # cx, cy, size  (x 110-260, y 260-410)
TILE2 = (1595, 305, 150)            # (x 1520-1670, y 230-380)


def vignette(c, strength):
    sh = skia.GradientShader.MakeRadial(
        skia.Point(W / 2, H * 0.42), W * 0.72,
        [skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, strength)], [0.0, 0.55, 1.0])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))


def draw_b01(c, t):
    vignette(c, 0.30)
    # "Agar siz": block drifts right 2 %/s and grows 3 % over the scene
    c.save()
    c.translate(HOOK_X + 38 * t, HOOK_BASE)
    sc = 1 + 0.03 * t / CUT2
    c.scale(sc, sc)
    agar, siz = "Agar ", "siz"
    wa = text_w(F_HOOK, agar)
    k = ease_out_cubic(prog(t, AGAR_WIPE))
    if k > 0:
        edge = lerp(-10, wa + 70, k)
        c.saveLayer(None, None)
        c.save()
        c.translate(0, 5)
        c.drawString(agar, 0, 0, F_HOOK, shadow_paint(0.40, 10))
        c.restore()
        c.drawString(agar, 0, 0, F_HOOK, paint(WHITE))
        mask = skia.GradientShader.MakeLinear([skia.Point(edge - 70, 0), skia.Point(edge, 0)],
                                              [skia.Color4f(0, 0, 0, 1), skia.Color4f(0, 0, 0, 0)])
        c.drawRect(skia.Rect.MakeLTRB(-50, -150, wa + 200, 60), skia.Paint(Shader=mask, BlendMode=skia.BlendMode.kDstIn))
        c.restore()
    ks = clamp((t - SIZ_IN) / 0.12)
    if ks > 0:
        c.save()
        c.translate(wa, 0)
        s2 = lerp(1.04, 1.0, ks)
        c.scale(s2, s2)
        blur = 12 * (1 - ks)
        p = paint(WHITE, ks)
        if blur > 0.3:
            p.setImageFilter(skia.ImageFilters.Blur(blur, blur))
        c.save()
        c.translate(0, 5)
        c.drawString(siz, 0, 0, F_HOOK, shadow_paint(0.40 * ks, 10))
        c.restore()
        c.drawString(siz, 0, 0, F_HOOK, p)
        c.restore()
    c.restore()

    # role tiles + pills
    b1 = bob(t, 4, 1.6)
    draw_tile(c, TILE1[0], TILE1[1] + b1, TILE1[2], glyph_code, pop_state(t, TILE1_POP))
    draw_pill(c, t, PILL1, TILE1[0] + TILE1[2] / 2 + 14, TILE1[1] + b1, "Dasturchi", F_PILL, +1)
    b2 = bob(t, 4, 1.6, 0.4)
    draw_tile(c, TILE2[0], TILE2[1] + b2, TILE2[2], glyph_smm, pop_state(t, TILE2_POP, rot0=-25))
    draw_pill(c, t, PILL2, TILE2[0] - TILE2[2] / 2 - 14, TILE2[1] + b2, "SMM-chi", F_PILL, -1)


# ---------------------------------------------------------------- B02 · paper canvas
CAM_X0, DRIFT2 = 1060.0, 58.0       # canvas x at screen centre; 3 % of width per second
GLYPH_H = 242
G1 = (1250.0, 560.0)                # glyph centres on the canvas (screen 1150 at the start)
G2 = (G1[0] + 1920, 560.0)


def cam2(t):
    cx = CAM_X0 + DRIFT2 * (t - CUT2) + 1920 * ease_in_out_cubic(prog(t, PAN))
    z = 1 + 0.4 * smooth((t - SNAP2) / (2 / FPS))
    return cx, z


def draw_person(c, cx, cy, st):
    if st is None:
        return
    s, rot, a = st
    hd, gap, sw, shh = 0.496 * GLYPH_H, 0.05 * GLYPH_H, 0.785 * GLYPH_H, 0.455 * GLYPH_H
    top = cy - GLYPH_H / 2

    def body():
        c.save()
        c.translate(cx, cy)
        c.rotate(rot)
        c.scale(s, s)
        c.translate(-cx, -cy)
        for dy, p in ((6, shadow_paint(0.16, 12)), (0, paint(GLYPH))):
            c.drawCircle(cx, top + hd / 2 + dy, hd / 2, p)
            c.drawOval(skia.Rect.MakeXYWH(cx - sw / 2, top + hd + gap + dy, sw, shh), p)
        c.restore()
    with_alpha(c, a, body)


def head_cy(g):
    return g[1] - GLYPH_H / 2 + 0.248 * GLYPH_H


def glyph_briefcase(c, cx, cy, st):
    if st is None:
        return
    s, rot, a = st
    bw, bh = 132, 96

    def body():
        c.save()
        c.translate(cx, cy)
        c.rotate(rot)
        c.scale(s, s)
        c.drawRRect(rrect(-bw / 2, -bh / 2 + 6, bw, bh, 15), shadow_paint(0.16, 12))
        c.drawRRect(rrect(-25, -bh / 2 - 24, 50, 34, 12), stroke(GLYPH, 10))
        c.drawRRect(rrect(-bw / 2, -bh / 2, bw, bh, 15), paint(GLYPH))
        c.drawRect(skia.Rect.MakeXYWH(-bw / 2, -6, bw, 7), paint((205, 217, 230)))
        c.drawRRect(rrect(-11, -12, 22, 19, 4), paint((172, 190, 210)))
        c.restore()
    with_alpha(c, a, body)


def draw_b02(c, t):
    cx, z = cam2(t)
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(z, z)
    c.translate(-cx, -H / 2)
    c.drawImage(PAPER, 0, PAPER_Y, CUBIC)

    # idea 1: person + Telegram badge + pill
    draw_person(c, *G1, pop_state(t, GLYPH1_POP, dur=0.16, rot0=0, s0=0.0, back=2.0))
    bst = pop_state(t, TG_BADGE, dur=0.18, rot0=30)
    if bst is not None:
        s, rot, a = bst
        bx, by, bd = G1[0] + 0.30 * GLYPH_H, G1[1] + 0.33 * GLYPH_H, 97

        def badge():
            c.save()
            c.translate(bx, by)
            c.rotate(rot)
            c.scale(s, s)
            c.drawCircle(0, 4, bd / 2 + 6, shadow_paint(0.22, 8))
            c.drawCircle(0, 0, bd / 2 + 6, paint(WHITE))
            c.drawImageRect(TELEGRAM, skia.Rect.MakeXYWH(-bd / 2, -bd / 2, bd, bd), SMP, None)
            c.restore()
        with_alpha(c, a, badge)
    draw_pill(c, t, PILL3, G1[0] - 0.39 * GLYPH_H - 30, head_cy(G1), "Telegram menejer", F_PILL_PAPER, -1)

    # idea 2: person (already on the canvas; the pan reveals it) + briefcase + pill
    draw_person(c, *G2, (1.0, 0.0, 1.0))
    glyph_briefcase(c, G2[0] + 0.39 * GLYPH_H + 30 + 66, G2[1] + 0.22 * GLYPH_H, pop_state(t, BRIEF_POP, dur=0.18, rot0=-25))
    draw_pill(c, t, PILL4, G2[0] - 0.39 * GLYPH_H - 30, head_cy(G2), "Biznes egasi", F_PILL_PAPER, -1)
    c.restore()


# ---------------------------------------------------------------- B03 · punched-in footage, laptop + coins
PUNCH, PUNCH_C = 1.25, (960.0, 280.0)
TILE3 = (251, 331, 162)             # x 170-332, y 250-412
COIN_W, COIN_TH, COIN_RY = 100.0, 17.0, 18.0
STACK_X = [1560.0, 1672.0, 1784.0]   # over the blinds, clear of the warm lamp
STACK_BASE = 600.0


def draw_coin(c, x, y, sq=1.0, dollar=False):
    """y = centre of the top face"""
    c.save()
    c.translate(x, y + COIN_TH)
    c.scale(1.0, sq)
    c.translate(-x, -(y + COIN_TH))
    rx, ry = COIN_W / 2, COIN_RY
    side = skia.Path()
    side.addRect(skia.Rect.MakeLTRB(x - rx, y, x + rx, y + COIN_TH))
    side.addOval(skia.Rect.MakeLTRB(x - rx, y + COIN_TH - ry, x + rx, y + COIN_TH + ry))
    c.drawPath(side, paint(COIN_RIM))
    c.drawLine(x - rx, y + COIN_TH * 0.55, x - rx, y + COIN_TH, stroke(COIN_LINE, 1.2, 0.6))
    c.drawOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), paint(COIN_FACE))
    c.drawOval(skia.Rect.MakeLTRB(x - rx * 0.78, y - ry * 0.78, x + rx * 0.78, y + ry * 0.78), stroke(COIN_LINE, 2.2, 0.55))
    if dollar:
        c.save()
        c.translate(x, y)
        c.scale(1.0, 0.42)
        tw = text_w(F_COIN, "$")
        c.drawString("$", -tw / 2, 17, F_COIN, paint(COIN_LINE, 0.9))
        c.restore()
    c.restore()


def coin_layout():
    """per coin: (stack, level)"""
    levels, out = [0, 0, 0], []
    for st in COIN_STACK:
        out.append((st, levels[st]))
        levels[st] += 1
    return out


COINS = coin_layout()


def draw_coins(c, t):
    sway = bob(t, 2.0, 1.4)
    landed = [0, 0, 0]
    for i, t0 in enumerate(COIN_T):
        if t >= t0 + COIN_FALL:
            landed[COINS[i][0]] += 1
    for sx, n in zip(STACK_X, landed):              # contact shadows
        if n:
            c.drawOval(skia.Rect.MakeXYWH(sx - 62, STACK_BASE + COIN_TH - 8, 124, 36), shadow_paint(0.30, 10))
    order = sorted(range(len(COIN_T)), key=lambda i: (COINS[i][0], COINS[i][1]))
    for i in order:
        t0 = COIN_T[i]
        if t < t0:
            continue
        st, lv = COINS[i]
        rest = STACK_BASE - lv * COIN_TH + sway * lv / 6
        k = (t - t0) / COIN_FALL
        if k < 1:
            y = rest - 300 * (1 - k * k)                # gravity: ease-in fall
            sq = 1.0
        else:
            u = (t - t0 - COIN_FALL) / 0.08
            y = rest + 2 * math.sin(math.pi * clamp(u))
            sq = 1 - 0.10 * math.sin(math.pi * clamp(u))
        a = smooth(k / 0.25)
        top_of_stack = lv == max(l for (s2, l), tt in zip(COINS, COIN_T) if s2 == st and tt <= t)
        with_alpha(c, a, lambda: draw_coin(c, STACK_X[st], y, sq, dollar=top_of_stack))


def draw_b03(c, t):
    b = bob(t, 4, 1.6)
    draw_tile(c, TILE3[0], TILE3[1] + b, TILE3[2], glyph_laptop, pop_state(t, LAPTOP_POP))
    draw_pill(c, t, PILL5, TILE3[0] + TILE3[2] / 2 + 14, TILE3[1] + b, "Frilans", F_PILL, +1)
    draw_coins(c, t)


# ---------------------------------------------------------------- B04 · YouTube page
PLAYER = (269.0, 86.0, 1382.0, 1382.0 * 9 / 16)
PLAYER_R = 20.0
PIVOT = (PLAYER[0] + PLAYER[2] / 2, PLAYER[1] + PLAYER[3] / 2)
YT_INK, SKEL, SKEL2, PILLG = (15, 15, 15), (226, 226, 226), (236, 236, 236), (242, 242, 242)


def page_scale(t):
    base = 1 + 0.08 * (min(t, SNAP4) - CUT4) + 0.03 * max(0.0, t - SNAP4)
    return base * (1 + 0.2 * smooth((t - SNAP4) / (3 / FPS)))


def yt_icon(c, name, x, y, h, alpha=1.0):
    img = YT_ICON[name]
    w = h * img.width() / img.height()
    c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, w, h), SMP, skia.Paint(Alphaf=alpha))
    return w


def draw_page_chrome(c):
    # top bar
    for i in range(3):
        c.drawRRect(rrect(34, 30 + i * 8, 24, 3, 1.5), paint(YT_INK))
    c.drawRRect(rrect(84, 25, 40, 28, 7), paint((255, 0, 0)))
    tri = skia.Path()
    tri.moveTo(99, 32)
    tri.lineTo(99, 46)
    tri.lineTo(111, 39)
    tri.close()
    c.drawPath(tri, paint(WHITE))
    c.drawString("YouTube", 130, 48, F_YT_LOGO, paint(YT_INK))
    c.drawRRect(rrect(640, 21, 560, 38, 19), paint((211, 211, 211), Style=skia.Paint.kStroke_Style, StrokeWidth=1.5))
    c.drawRRect(rrect(668, 35, 150, 10, 5), paint(SKEL2))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(1140, 21, 60, 38), 19, 19), paint((248, 248, 248)))
    c.drawCircle(1166, 38, 8, stroke((40, 40, 40), 2.2))
    c.drawLine(1172, 44, 1178, 50, stroke((40, 40, 40), 2.2))
    c.drawCircle(1236, 40, 19, paint(PILLG))
    c.drawRRect(rrect(1231, 30, 10, 15, 5), paint((40, 40, 40)))
    c.drawRRect(rrect(1700, 23, 104, 34, 17), paint(PILLG))
    c.drawCircle(1830, 40, 11, stroke((40, 40, 40), 2.0))
    c.drawCircle(1876, 40, 17, paint((200, 205, 212)))

    # under the player: title skeleton, channel row, action pills
    x0, y0 = PLAYER[0], PLAYER[1] + PLAYER[3]
    c.drawRRect(rrect(x0, y0 + 22, 700, 24, 12), paint(SKEL))
    ry = y0 + 64
    c.drawCircle(x0 + 26, ry + 26, 26, paint((214, 216, 220)))
    c.drawRRect(rrect(x0 + 66, ry + 8, 170, 16, 8), paint(SKEL))
    c.drawRRect(rrect(x0 + 66, ry + 33, 110, 12, 6), paint(SKEL2))
    sx = x0 + 262
    c.drawRRect(rrect(sx, ry + 4, 132, 44, 22), paint(YT_INK))
    c.drawString("Subscribe", sx + (132 - text_w(F_YT, "Subscribe")) / 2, ry + 33, F_YT, paint(WHITE))

    right = x0 + PLAYER[2]
    c.drawCircle(right - 22, ry + 26, 22, paint(PILLG))
    yt_icon(c, "more", right - 32, ry + 23, 6)
    dl0 = right - 54 - 118
    c.drawRRect(rrect(dl0, ry + 4, 118, 44, 22), paint(PILLG))
    c.drawLine(dl0 + 28, ry + 16, dl0 + 28, ry + 32, stroke(YT_INK, 2.2))
    c.drawPath(polyline([(dl0 + 21, ry + 26), (dl0 + 28, ry + 33), (dl0 + 35, ry + 26)], 1), stroke(YT_INK, 2.2))
    c.drawLine(dl0 + 19, ry + 37, dl0 + 37, ry + 37, stroke(YT_INK, 2.2))
    c.drawString("Download", dl0 + 46, ry + 33, F_YT, paint(YT_INK))
    sh0 = dl0 - 10 - 100
    c.drawRRect(rrect(sh0, ry + 4, 100, 44, 22), paint(PILLG))
    yt_icon(c, "share", sh0 + 16, ry + 15, 22)
    c.drawString("Share", sh0 + 46, ry + 33, F_YT, paint(YT_INK))
    lk0 = sh0 - 10 - 150
    c.drawRRect(rrect(lk0, ry + 4, 150, 44, 22), paint(PILLG))
    yt_icon(c, "like", lk0 + 16, ry + 14, 23)
    c.drawString("12K", lk0 + 46, ry + 33, F_YT, paint(YT_INK))
    c.drawRect(skia.Rect.MakeXYWH(lk0 + 92, ry + 14, 1.5, 24), paint((206, 206, 206)))
    yt_icon(c, "dislike", lk0 + 106, ry + 15, 23)


def draw_b04(c, t, vid):
    c.clear(skia.Color4f(1, 1, 1, 1))
    s = page_scale(t)
    c.save()
    c.translate(*PIVOT)
    c.scale(s, s)
    c.translate(-PIVOT[0], -PIVOT[1])
    draw_page_chrome(c)
    dst = skia.Rect.MakeXYWH(*PLAYER)
    c.save()
    c.clipRRect(skia.RRect.MakeRectXY(dst, PLAYER_R, PLAYER_R), skia.ClipOp.kIntersect, True)
    c.drawImageRect(vid, dst, CUBIC)
    c.restore()
    c.restore()


# ---------------------------------------------------------------- frame
SCENES = [(0.0, CUT2), (CUT2, CUT3), (CUT3, CUT4), (CUT4, END + 1)]


def scene_of(t):
    for i, (a, b) in enumerate(SCENES):
        if t < b - 1e-6:
            return i
    return len(SCENES) - 1


def compose(frame, t, out, sc):
    surf = skia.Surface(out)
    c = surf.getCanvas()
    vid = skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    if sc == 0:
        c.drawImage(vid, 0, 0)
        draw_b01(c, t)
    elif sc == 1:
        draw_b02(c, t)
    elif sc == 2:
        c.save()
        c.translate(*PUNCH_C)
        c.scale(PUNCH, PUNCH)
        c.translate(-PUNCH_C[0], -PUNCH_C[1])
        c.drawImage(vid, 0, 0, CUBIC)
        c.restore()
        draw_b03(c, t)
    else:
        draw_b04(c, t, vid)
    return out


MOVES = [  # (start, end, samples): windows where something moves fast enough to need motion blur
    (*AGAR_WIPE, 8), (SIZ_IN, SIZ_IN + 0.12, 8), (TILE1_POP, TILE1_POP + 0.24, 8), (PILL1, PILL1 + 0.16, 6),
    (TILE2_POP, TILE2_POP + 0.24, 8), (PILL2, PILL2 + 0.16, 6),
    (GLYPH1_POP, GLYPH1_POP + 0.18, 8), (TG_BADGE, TG_BADGE + 0.2, 8), (PILL3, PILL3 + 0.16, 6),
    (PAN[0], PAN[1] + 0.02, 16), (BRIEF_POP, BRIEF_POP + 0.2, 8), (PILL4, PILL4 + 0.16, 6), (SNAP2, SNAP2 + 0.1, 10),
    (LAPTOP_POP, LAPTOP_POP + 0.24, 8), (PILL5, PILL5 + 0.16, 6), (COIN_T[0], COIN_T[-1] + COIN_FALL + 0.1, 8),
    (SNAP4, SNAP4 + 0.14, 10),
]
SHUTTER = 0.5


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b:
            n = max(n, k)
    return n


def render_frame(frame, t, out):
    sc = scene_of(t)
    lo, hi = SCENES[sc]
    n = blur_samples(t)
    if n == 1:
        return compose(frame, t, out, sc)
    acc = np.zeros(out.shape, np.float32)
    for k in range(n):
        ts = t + ((k + 0.5) / n - 0.5) * SHUTTER / FPS
        acc += compose(frame, clamp(ts, lo, hi - 1e-4), out, sc)    # never blur across a cut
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
    return round(t * FPS) / FPS


def preview(times, scale=0.25, name="sheet"):
    tiles = []
    for t in times:
        t = snap(t)
        fr = grab(t)
        out = render_frame(fr, t, np.zeros_like(fr))
        im = Image.fromarray(out[..., :3])
        im.save(f"{SP}/prev/full_{t:.2f}.jpg", quality=92)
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
        enc.stdin.write(render_frame(frame, i / FPS, out).tobytes())
        i += 1
        if i % 24 == 0:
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
        t = snap(float(sys.argv[2]))
        fr = grab(t)
        Image.fromarray(render_frame(fr, t, np.zeros_like(fr))[..., :3]).save(f"{SP}/prev/still_{t:.2f}.png")
        print(f"{SP}/prev/still_{t:.2f}.png")
    elif sys.argv[1] == "full":
        full(sys.argv[2])
    elif sys.argv[1] == "info":
        print(dict(CUT2=CUT2, CUT3=CUT3, CUT4=CUT4, END=END, PLAYER=PLAYER, coins=COINS))
