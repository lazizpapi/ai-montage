"""1.3 montage ("1.3.mp4", 12.0 s promise). Scenario: motion_scenario.md in this folder.

B01 0.94-2.16  footage: "Juda ham" blurs in (left); x1.25 punch-in + "ODDIY" pop on "oddiy"; orange underline
B02 2.16-6.61  blue crumpled paper: API key tile rises, "API kalit yaratish" types -> pan -> card + "Pul toʻlash"
               -> pull back -> red strikes on "oʻtirmayman"
B03 7.39-end   footage: Claude tile (left) + ChatGPT tile (right), "Pro" / "Plus" pills; x1.25 punch-in on
               "hamma" + 1.2's bot / server / profile tiles rise bottom-centre, a green tick on each
Frames 0-0.94 and 6.61-7.39 pass through untouched.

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
SRC = f"{ROOT}/1.3.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1920, 1080
FPS_STR, FPS = "24000/1001", 24000 / 1001
NFRAMES = 288


def on_frame(t):
    """first frame start at or after t (cuts land on whole frames)"""
    return math.ceil(t * FPS - 1e-6) / FPS


# ---------------------------------------------------------------- timeline (seconds)
# MMS_FA word starts: juda 0.94 · ham 1.14 · oddiy 1.38 · boʻladi 1.64 · Sizga 2.16 · API 2.48 · kalit 2.82 ·
#   yarat 3.16 · unga 3.62 · qanaqadir 4.08 · pul 4.54 · toʻla 4.75 · boshingizni 5.29 · oʻtirmayman 5.85 ·
#   Prosta 6.61 · Claude 7.47 · GPT 8.05 · obunasi 8.35 · hamma 10.27 · narsamni 10.51 · bemalol 11.03 · end 12.01
END = NFRAMES / FPS

JUDA_IN, HAM_IN = 0.94, 1.14
PUNCH1 = on_frame(1.29)        # 2 frames before "oddiy"; "ODDIY" pops with the cut
UNDERLINE = (1.64, 1.94)       # "boʻladi"
CUT2 = on_frame(2.16)          # -> blue paper, on "Sizga"

KEY_RISE = (CUT2, CUT2 + 0.32) # lands on "API"
P1_T = 2.48                    # "API kalit yarat"
PAN = (4.22, 4.46)
CARD_POP = 4.46                # 2 frames before "pul"
P2_T = 4.54
PULL = (5.29, 5.61)            # "boshingizni"
STRIKES = (5.85, 6.00)         # "oʻtirmayman"
STRIKE_DUR = 0.30
CUT3 = on_frame(6.61)          # -> speaker, on "Prosta"

CLAUDE_POP = 7.39              # 2 frames before "Claude"
GPT_POP = 7.97                 # 2 frames before "GPT"
PILL_PRO, PILL_PLUS = 8.35, 8.43   # "obunasi"
PUNCH2 = on_frame(10.19)       # 2 frames before "hamma"
MINI_T = (10.27, 10.37, 10.47) # "hamma narsamni"
MINI_RISE = 0.25
CHECK_T = (11.03, 11.13, 11.23)    # "bemalol qila olasiz"

# sounds (sfx.py): (time, kind, peak dB, pan -1..1)
SFX = [
    (STRIKES[0] + 0.02, "scratch", -28, 0.0),
    (CLAUDE_POP + 0.06, "pop", -28, -0.45),
    (GPT_POP + 0.06, "pop", -28, 0.45),
    (CHECK_T[0] + 0.04, "tick", -28, 0.0),
]

# ---------------------------------------------------------------- look
WHITE = (255, 255, 255)
PILL_BLUE = (27, 144, 206)          # #1b90ce
INK_DARK = (43, 47, 54)             # #2b2f36
ORANGE = (217, 119, 87)             # #d97757
RED = (214, 47, 58)                 # #d62f3a
GOLD_FACE, GOLD_RIM, GOLD_LINE = (242, 193, 78), (217, 162, 39), (196, 140, 26)
TG = (3, 155, 229)                  # sampled from telegram.png (as in 1.2)
SLATE, SLATE2, SLATE3 = (43, 52, 64), (74, 88, 104), (107, 122, 140)
GREEN = (60, 207, 110)              # #3ccf6e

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


def stroke(rgb, w, alpha=1.0):
    return paint(rgb, alpha, Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                 StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


TF = {n: skia.Typeface.MakeFromFile(f"{SP}/fonts/Urbanist-{n}.ttf") for n in ("600", "700", "700i", "800", "900")}


def font(name, size):
    f = skia.Font(TF[name], size)
    f.setSubpixel(True)
    f.setHinting(skia.FontHinting.kNone)
    f.setLinearMetrics(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


F_JUDA = font("700i", 65)           # 6 %
F_ODDIY = font("900", 145)          # 13 %
F_PHRASE = font("600", 84)          # 7.8 %, phrases on the paper
F_API = font("800", 30)
F_PILL = font("700", 44)            # the series pill (1.1b), 4 %

SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())


def load(name):
    arr = np.ascontiguousarray(np.array(Image.open(f"{SP}/assets/{name}").convert("RGBA")))
    img = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return img.withDefaultMipmaps()


PAPER = load("paper.png")
IMG_CLAUDE = load("claude.png")
IMG_GPT = load("chatgpt.png")
IMG_KEY = load("key.png")            # the user's Flaticon icons
IMG_CARD = load("card.png")
IMG_TG = load("telegram.png")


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


def shadowed_string(c, s, x, y, f, alpha=1.0, blur=0.0, sh=0.38, sh_blur=9, sh_dy=4):
    """white text with a soft drop shadow (no glow); blur = un-blur amount for blur-ins"""
    if alpha <= 0.002:
        return
    c.drawString(s, x, y + sh_dy, f, shadow_paint(sh * alpha, sh_blur))
    p = paint(WHITE, alpha)
    if blur > 0.3:
        p.setImageFilter(skia.ImageFilters.Blur(blur, blur))
    c.drawString(s, x, y, f, p)


def typed(c, t, t0, text, f, x, y, per_char=0.05, anim=0.12):
    """letter typing: each char fades in, un-blurs and rises 6 px"""
    if t < t0:
        return
    for i, ch in enumerate(text):
        if ch == " ":
            continue
        p = clamp((t - t0 - i * per_char) / anim)
        if p <= 0:
            break
        e = ease_out_cubic(p)
        shadowed_string(c, ch, x + f.measureText(text[:i]), y + 6 * (1 - e), f, e, blur=3.5 * (1 - e),
                        sh=0.5, sh_blur=11, sh_dy=5)


def draw_partial(c, path, k, pen):
    """draw the first k (0..1) of a path's length"""
    if k <= 0:
        return
    pm = skia.PathMeasure(path, False)
    seg = skia.Path()
    pm.getSegment(0, pm.getLength() * clamp(k), seg, True)
    c.drawPath(seg, pen)


def keycap(c, size, shadow=1.0):
    """white keycap tile centred at 0,0 (radius 22 %, soft large shadow, hairline edge)"""
    r = size * 0.22
    c.drawRRect(rrect(-size / 2, -size / 2 + size * 0.07, size, size, r), shadow_paint(0.30 * shadow, size * 0.11))
    c.drawRRect(rrect(-size / 2, -size / 2, size, size, r), paint(WHITE))
    c.drawRRect(rrect(-size / 2, -size / 2, size, size, r),
                paint((0, 0, 0), 0.06, Style=skia.Paint.kStroke_Style, StrokeWidth=1.5))


def draw_sprite(c, img, cx, cy, h, st, shadow=0.32):
    """a free-standing image (no tile), height h, centred; st = pop_state; soft drop shadow, no glow"""
    if st is None:
        return
    s, rot, a = st
    if a <= 0.002:
        return
    w = h * img.width() / img.height()
    p = skia.Paint(AntiAlias=True, Alphaf=a)
    p.setImageFilter(skia.ImageFilters.DropShadow(0, h * 0.035, h * 0.045, h * 0.045, skia.Color4f(0, 0, 0, shadow)))
    c.save()
    c.translate(cx, cy)
    c.rotate(rot)
    c.scale(s, s)
    c.drawImageRect(img, skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), SMP, p)
    c.restore()


def draw_tile(c, cx, cy, size, glyph, st):
    """keycap tile with a glyph; st = pop_state"""
    if st is None:
        return
    s, rot, a = st

    def body():
        c.save()
        c.translate(cx, cy)
        c.rotate(rot)
        c.scale(s, s)
        keycap(c, size)
        glyph(c, size)
        c.restore()
    with_alpha(c, a, body)


def draw_pill_under(c, t, t0, cx, top, label, f):
    """the series pill, growing down and out from the tile above it"""
    if t < t0:
        return
    fs = f.getSize()
    pad, ph = fs * 0.62, fs * 1.78
    pw = f.measureText(label) + 2 * pad
    k = (t - t0) / 0.14
    w = pw * min(ease_out_back(k, 1.8), 1.06)
    hgt = ph * lerp(0.6, 1.0, ease_out_cubic(k * 1.4))
    y0 = top - 14 * (1 - ease_out_cubic(k))
    if w < 2:
        return
    shape = rrect(cx - w / 2, y0, w, hgt, ph * 0.30)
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
        c.drawString(label, cx - pw / 2 + pad, y0 + hgt / 2 + fs * 0.36 + 6 * (1 - ta), f, paint(WHITE, ta))
        c.restore()


def vignette(c, strength):
    sh = skia.GradientShader.MakeRadial(
        skia.Point(W * 0.56, H * 0.42), W * 0.72,
        [skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, strength)], [0.0, 0.5, 1.0])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))


def punched(c, vid, z=1.25, centre=(960.0, 280.0)):
    c.save()
    c.translate(*centre)
    c.scale(z, z)
    c.translate(-centre[0], -centre[1])
    c.drawImage(vid, 0, 0, CUBIC)
    c.restore()


# ---------------------------------------------------------------- B01 · "Juda ham ODDIY" + punch-in
JUDA_X, JUDA_BASE = 128, 262
ODDIY_X, ODDIY_BASE = 112, 410
TEXT_DRIFT = 20.0                   # px/s to the right (keeps "ODDIY" clear of the punched-in head at x 635)


def draw_b01(c, t):
    vignette(c, 0.26 * smooth((t - JUDA_IN) / 0.12))
    c.save()
    c.translate(TEXT_DRIFT * (t - JUDA_IN), 0)
    sc = 1 + 0.03 * prog(t, (JUDA_IN, CUT2))
    c.translate(ODDIY_X, JUDA_BASE)
    c.scale(sc, sc)
    c.translate(-ODDIY_X, -JUDA_BASE)
    # "Juda ham": word-by-word blur-in
    x = JUDA_X
    for t0, word in ((JUDA_IN, "Juda "), (HAM_IN, "ham")):
        k = clamp((t - t0) / 0.12)
        if k > 0:
            c.save()
            s2 = lerp(1.04, 1.0, k)
            c.translate(x, JUDA_BASE)
            c.scale(s2, s2)
            shadowed_string(c, word, 0, 0, F_JUDA, k, blur=12 * (1 - k))
            c.restore()
        x += F_JUDA.measureText(word)
    # "ODDIY": pops with the punch-in cut
    if t >= PUNCH1:
        k = (t - PUNCH1) / 0.2
        s = lerp(0.6, 1.0, ease_out_back(k, 2.0))
        a = smooth(k / 0.4)
        wd = F_ODDIY.measureText("ODDIY")
        cx, cy = ODDIY_X + wd / 2, ODDIY_BASE - 52
        c.save()
        c.translate(cx, cy)
        c.scale(s, s)
        c.translate(-cx, -cy)
        shadowed_string(c, "ODDIY", ODDIY_X, ODDIY_BASE, F_ODDIY, a, blur=12 * (1 - clamp(k)), sh=0.42, sh_blur=12, sh_dy=6)
        c.restore()
        # Claude-orange hand-drawn underline, on "boʻladi"
        u = ease_out_cubic(prog(t, UNDERLINE))
        if u > 0:
            y = ODDIY_BASE + 30
            p = skia.Path()
            p.moveTo(ODDIY_X + 4, y + 6)
            p.cubicTo(ODDIY_X + wd * 0.35, y - 2, ODDIY_X + wd * 0.7, y + 2, ODDIY_X + wd + 10, y - 12)
            c.save()
            c.translate(0, 3)
            draw_partial(c, p, u, stroke((0, 0, 0), 11, 0.22))
            c.restore()
            draw_partial(c, p, u, stroke(ORANGE, 11))
    c.restore()


# ---------------------------------------------------------------- B02 · paper: the hassles, struck out
PAPER_X, PAPER_Y = -1500, -30       # canvas (0, 0) = paper (1500, 30); canvas = screen px at zoom 1
KEY_C, KEY_S = (960.0, 600.0), 330.0       # the key icon, free-standing (no tile)
P1_TXT, P1_RIGHT, P1_BASE = "API kalit yaratish", 770.0, 400.0
CARD_C, CARD_H = (1275.0, 668.0), 262.0      # the card icon, free-standing
CARD_W = CARD_H * IMG_CARD.width() / IMG_CARD.height()
P2_TXT, P2_X, P2_BASE = "Pul toʻlash", 1432.0, 700.0
P1_X = P1_RIGHT - F_PHRASE.measureText(P1_TXT)

# camera keys: (t, cx, cy, zoom, easing of the segment that ENDS at this key)
CAM2 = [
    (CUT2, 600, 520, 1.3, None),
    (PAN[0], 676, 520, 1.3, "lin"),              # drift right ~2.5 % of width per second
    (PAN[1], 1290, 610, 1.3, "io"),
    (PULL[0], 1315, 610, 1.3, "lin"),
    (PULL[1], 955, 545, 1.0, "io"),
    (CUT3, 955, 545, 1.02, "lin"),               # slow push to the cut
]


def camera2(t):
    if t <= CAM2[0][0]:
        return CAM2[0][1:4]
    for (t0, x0, y0, z0, _), (t1, x1, y1, z1, e) in zip(CAM2, CAM2[1:]):
        if t <= t1:
            p = (t - t0) / (t1 - t0)
            p = ease_in_out_cubic(p) if e == "io" else p
            z = math.exp(lerp(math.log(z0), math.log(z1), p))
            return lerp(x0, x1, p), lerp(y0, y1, p), z
    return CAM2[-1][1:4]


def strike_path(x0, x1, yc):
    """hand-drawn scribble: across rising slightly, a loop at the right end, back lower, a small loop, part way across"""
    L = x1 - x0
    p = skia.Path()
    p.moveTo(x0 - 20, yc + 2)
    p.cubicTo(x0 + L * 0.30, yc - 10, x0 + L * 0.65, yc - 2, x1 + 14, yc - 16)
    p.cubicTo(x1 + 44, yc - 20, x1 + 40, yc + 8, x1 + 6, yc + 12)
    p.cubicTo(x1 - L * 0.30, yc + 22, x0 + L * 0.30, yc + 8, x0 - 6, yc + 20)
    p.cubicTo(x0 - 34, yc + 22, x0 - 30, yc + 2, x0 + 6, yc + 4)
    p.cubicTo(x0 + L * 0.2, yc + 4, x0 + L * 0.35, yc - 2, x0 + L * 0.55, yc - 4)
    return p


STRIKE_PATHS = [
    strike_path(P1_X, P1_RIGHT, P1_BASE - 30),
    strike_path(CARD_C[0] - CARD_W / 2, P2_X + F_PHRASE.measureText(P2_TXT), P2_BASE - 30),
]


def draw_b02(c, t):
    cx, cy, z = camera2(t)
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(z, z)
    c.translate(-cx, -cy)
    c.drawImage(PAPER, PAPER_X, PAPER_Y, CUBIC)

    # the key rises from below the frame into the centre
    k = (t - KEY_RISE[0]) / (KEY_RISE[1] - KEY_RISE[0])
    y_from = CAM2[0][2] + H / 2 / 1.3 + KEY_S
    ky = lerp(y_from, KEY_C[1], ease_out_back(k, 1.4))
    draw_sprite(c, IMG_KEY, KEY_C[0], ky, KEY_S, (1.0, 0.0, 1.0))

    typed(c, t, P1_T, P1_TXT, F_PHRASE, P1_X, P1_BASE)
    draw_sprite(c, IMG_CARD, *CARD_C, CARD_H, pop_state(t, CARD_POP, dur=0.2, rot0=-17))
    typed(c, t, P2_T, P2_TXT, F_PHRASE, P2_X, P2_BASE, per_char=0.045)

    for path, t0 in zip(STRIKE_PATHS, STRIKES):
        e = ease_in_out_cubic((t - t0) / STRIKE_DUR) if t >= t0 else 0
        c.save()
        c.translate(0, 3)
        draw_partial(c, path, e, stroke((0, 0, 0), 11, 0.20))
        c.restore()
        draw_partial(c, path, e, stroke(RED, 11))
    c.restore()


# ---------------------------------------------------------------- B03 · Claude / ChatGPT + plans, then the build row
LOGO_H = 220                        # bare logos, no tile (20 % of frame height)
CLAUDE_C = (370.0, 300.0)           # x 260-480, y 190-410 (left zone, clear of the punched-in head at x 635)
GPT_C = (1550.0, 300.0)             # x 1441-1659
PILL_TOP = CLAUDE_C[1] + LOGO_H / 2 + 22
MINI_S = 132
MINI_X = (804.0, 960.0, 1116.0)
MINI_Y = 938.0


# 1.2's tile art, in its 200-unit tile space (keycap 200, inner square 156), in the finished state
def inner_rrect(size=156):
    return skia.RRect.MakeRectXY(skia.Rect(-size / 2, -size / 2, size / 2, size / 2), size * 0.22, size * 0.22)


def tg_badge(c, x, y, r):
    c.drawCircle(x, y, r + 5, paint(WHITE))
    c.drawImageRect(IMG_TG, skia.Rect(x - r, y - r, x + r, y + r), SMP)


def art_bot(c):
    c.drawRRect(inner_rrect(), paint(TG))
    w = paint(WHITE)
    c.drawRoundRect(skia.Rect(-46, -27, 46, 43), 20, 20, w)
    c.drawRoundRect(skia.Rect(-56, -5, -44, 21), 4, 4, w)
    c.drawRoundRect(skia.Rect(44, -5, 56, 21), 4, 4, w)
    c.drawLine(0, -27, 0, -42, stroke(WHITE, 6))
    c.drawCircle(0, -47, 9, paint(ORANGE))
    for ex in (-20, 20):
        c.drawRoundRect(skia.Rect(ex - 10, -5, ex + 10, 15), 10, 10, paint(TG))
    c.drawRoundRect(skia.Rect(-15, 24, 15, 30), 3, 3, paint(TG))
    tg_badge(c, 68, 68, 24)


def art_server(c):
    c.drawRRect(inner_rrect(), paint(SLATE))
    for uy in (-38, 0, 38):
        c.drawRoundRect(skia.Rect(-56, uy - 15, 56, uy + 15), 7, 7, paint(SLATE2))
        c.drawCircle(-38, uy, 6, paint(GREEN))
        for vx in (16, 28, 40):
            c.drawLine(vx, uy - 7, vx, uy + 7, stroke(SLATE3, 3))


def art_profile(c):
    c.save()
    path = skia.Path()
    path.addCircle(0, -4, 62)
    c.drawPath(path, paint(TG))
    c.clipPath(path, doAntiAlias=True)
    c.drawCircle(0, -24, 21, paint(WHITE))
    c.drawOval(skia.Rect(-40, 8, 40, 72), paint(WHITE))
    c.restore()
    tg_badge(c, 64, 64, 29)


MINI_ART = (art_bot, art_server, art_profile)


def check_badge(c, x, y, st):
    if st is None:
        return
    s, _, a = st
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawCircle(0, 3, 36, shadow_paint(0.20 * a, 5))
    c.drawCircle(0, 0, 36, paint(WHITE, a))
    c.drawCircle(0, 0, 31, paint(GREEN, a))
    chk = skia.Path()
    chk.moveTo(-14, 1)
    chk.lineTo(-4, 11)
    chk.lineTo(14, -10)
    c.drawPath(chk, stroke(WHITE, 7.5, a))
    c.restore()


def draw_minis(c, t):
    for i, (t0, x, art) in enumerate(zip(MINI_T, MINI_X, MINI_ART)):
        if t < t0:
            continue
        k = (t - t0) / MINI_RISE
        y = lerp(H + MINI_S, MINI_Y, ease_out_back(k, 1.6)) + bob(t, 2.5, 1.8, 0.2 * i)
        c.save()
        c.translate(x, y)
        c.scale(MINI_S / 200, MINI_S / 200)
        keycap(c, 200)
        art(c)
        check_badge(c, 72, -72, pop_state(t, CHECK_T[i], dur=0.16, rot0=0, s0=0.3, back=2.6))
        c.restore()


def draw_b03(c, t):
    b1, b2 = bob(t, 4, 1.6), bob(t, 4, 1.6, 0.45)
    draw_sprite(c, IMG_CLAUDE, CLAUDE_C[0], CLAUDE_C[1] + b1, LOGO_H, pop_state(t, CLAUDE_POP))
    draw_pill_under(c, t, PILL_PRO, CLAUDE_C[0], PILL_TOP + b1, "Pro", F_PILL)
    draw_sprite(c, IMG_GPT, GPT_C[0], GPT_C[1] + b2, LOGO_H, pop_state(t, GPT_POP, rot0=-25), shadow=0.22)
    draw_pill_under(c, t, PILL_PLUS, GPT_C[0], PILL_TOP + b2, "Plus", F_PILL)
    draw_minis(c, t)


# ---------------------------------------------------------------- frame
# scenes: (start, end, kind); "raw" frames pass through untouched
# punch-ins split their scene too, so motion-blur sub-frames never mix two zoom levels
SCENES = [(0.0, JUDA_IN, "raw"), (JUDA_IN, PUNCH1, "b01"), (PUNCH1, CUT2, "b01"), (CUT2, CUT3, "b02"),
          (CUT3, CLAUDE_POP, "raw"), (CLAUDE_POP, PUNCH2, "b03"), (PUNCH2, END + 1, "b03")]


def scene_of(t):
    for a, b, kind in SCENES:
        if t < b - 1e-6:
            return a, b, kind
    return SCENES[-1]


def compose(frame, t, out, kind):
    surf = skia.Surface(out)
    c = surf.getCanvas()
    vid = skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    if kind == "b01":
        if t >= PUNCH1:
            punched(c, vid)
        else:
            c.drawImage(vid, 0, 0)
        draw_b01(c, t)
    elif kind == "b02":
        draw_b02(c, t)
    else:
        if t >= PUNCH2:
            punched(c, vid)
        else:
            c.drawImage(vid, 0, 0)
        draw_b03(c, t)
    return out


MOVES = [  # (start, end, samples): windows where something moves fast enough to need motion blur
    (JUDA_IN, JUDA_IN + 0.12, 6), (HAM_IN, HAM_IN + 0.12, 6), (PUNCH1, PUNCH1 + 0.22, 8), (*UNDERLINE, 6),
    (KEY_RISE[0], KEY_RISE[1] + 0.12, 12), (PAN[0], PAN[1] + 0.02, 14), (CARD_POP, CARD_POP + 0.22, 8),
    (PULL[0], PULL[1] + 0.02, 14), (STRIKES[0], STRIKES[1] + STRIKE_DUR, 6),
    (CLAUDE_POP, CLAUDE_POP + 0.24, 8), (GPT_POP, GPT_POP + 0.24, 8), (PILL_PRO, PILL_PLUS + 0.16, 6),
    (MINI_T[0], MINI_T[-1] + MINI_RISE + 0.05, 10), (CHECK_T[0], CHECK_T[-1] + 0.18, 6),
]
SHUTTER = 0.5


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b:
            n = max(n, k)
    return n


def render_frame(frame, t, out):
    lo, hi, kind = scene_of(t)
    if kind == "raw":
        out[:] = frame
        return out
    n = blur_samples(t)
    if n == 1:
        return compose(frame, t, out, kind)
    acc = np.zeros(out.shape, np.float32)
    for k in range(n):
        ts = t + ((k + 0.5) / n - 0.5) * SHUTTER / FPS
        acc += compose(frame, clamp(ts, lo, hi - 1e-4), out, kind)    # never blur across a cut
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
        t = i / FPS
        if scene_of(t)[2] == "raw":
            enc.stdin.write(raw)
        else:
            enc.stdin.write(render_frame(frame, t, out).tobytes())
        i += 1
        if i % 24 == 0:
            print(f"  frame {i}  t={t:.2f}", flush=True)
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
        print(dict(PUNCH1=PUNCH1, CUT2=CUT2, CUT3=CUT3, PUNCH2=PUNCH2, END=END, P1_X=P1_X,
                   P2_END=P2_X + F_PHRASE.measureText(P2_TXT), ODDIY_W=F_ODDIY.measureText("ODDIY")))
