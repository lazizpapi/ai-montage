"""the YouTube channel card + cursor (rea5's, the user's real channel) doubled for 4K. Geometry is in "u" = pixels of yt-subs-section.png; F px per u."""
import math
import os

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
W, H = 3840, 2160

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
BAR_IN = (18.86, 19.30)         # card slides straight up after his jump cut, settled before "yoqqan"
CUR_IN = (19.76, 20.24)         # cursor glides in from the bottom-right onto Like ("videoga")
LIKE_CLICK = 20.34              # "like"
CUR_TO_SUB = (20.52, 20.92)     # "va menga"
SUB_CLICK = 21.02               # "obuna"
MORPH = (SUB_CLICK + 0.03, SUB_CLICK + 0.37)
RING2 = 999.0                   # rea5's second ring isn't used here
CUR_OUT = (21.34, 21.60)
BAR_OUT = (21.72, 21.98)        # card drops off before "Keyingi"

NAME = "Xondamir Xolmurodov"    # the user's channel (creatives/youtube-home.png)
SUBS = "4.83K subscribers"
LIKES = "12K"
SUB_LABEL, SUBD_LABEL = "Subscribe", "Subscribed"

# ---------------------------------------------------------------- geometry (u, from 4.1 / 1.4)
F = 2.30                        # screen px per u: card ~2980 px wide
CARD = (-18.0, -1.0, 1276.0, 128.0)
CARD_R = 36.0
BX = W / 2 - (CARD[0] + CARD[2]) / 2 * F
BY = H - 92 - CARD[3] * F
AVATAR = (9.5, 20.5, 80.0)
NAME_AT = (115.0, 56.1)         # ink-left, baseline
SUBS_AT = (115.0, 92.7)
BTN_X, BTN_Y, BTN_H = 481.0, 23.0, 80.0
BTN_BASE = 72.3
PILL_R, PILL_Y, PILL_H = 1248.0, 27.0, 80.0
LIKE_BASE = 76.1

INK = (15, 15, 15)
GREY_TEXT = (96, 96, 96)
PILL = (242, 242, 242)
DIVIDER = (198, 198, 198)
WHITE = (255, 255, 255)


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


def ease_out_quart(x):
    x = clamp(x)
    return 1 - (1 - x) ** 4


def ease_in_cubic(x):
    x = clamp(x)
    return x ** 3


def ease_in_out_cubic(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_out_back(x, s=1.70158):
    x = clamp(x)
    return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2


def keyframes(t, keys):
    """cosine-interpolated keyframes [(t, v), ...]"""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            k = (t - t0) / (t1 - t0)
            return lerp(v0, v1, (1 - math.cos(math.pi * k)) / 2)
    return keys[-1][1]


def ramp(t, on, off, dur=0.12):
    return smooth((t - on) / dur) * (1 - smooth((t - off) / dur))


def paint(rgb, alpha=1.0, **kw):
    return skia.Paint(AntiAlias=True, Color4f=skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, alpha), **kw)


def mix(c0, c1, t):
    return tuple(lerp(a, b, t) for a, b in zip(c0, c1))


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


TF = {w: skia.Typeface.MakeFromFile(f"{SP}/fonts/Roboto-{w}.ttf") for w in ("Regular", "Medium", "Bold")}


def font(weight, size):
    f = skia.Font(TF[weight], size)
    f.setSubpixel(True)
    f.setHinting(skia.FontHinting.kNone)
    f.setLinearMetrics(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


F_NAME = font("Medium", 31.74)
F_SUBS = font("Regular", 23.88)
F_BTN = font("Medium", 27.83)
F_LIKE = font("Medium", 27.14)


def ink(f, s):
    b = skia.Rect()
    f.measureText(s, skia.TextEncoding.kUTF8, b)
    return b


def text(c, s, f, ink_left, base, rgb, alpha=1.0):
    if alpha <= 0.002:
        return
    c.drawString(s, ink_left - ink(f, s).left(), base, f, paint(rgb, alpha))


UP, PAD = 4, 5                      # icon PNGs are 4x u, with a 5 u pad (see assets/meta.json)
SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())


def load(path, up=UP):
    arr = np.ascontiguousarray(np.array(Image.open(path).convert("RGBA")))
    img = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return img.withDefaultMipmaps(), arr.shape[1] / up, arr.shape[0] / up


ICON = {n: load(f"{SP}/assets/{n}.png") for n in ("like", "like_filled", "dislike", "bell", "chevron")}
AVATAR_IMG = load(f"{SP}/assets/avatar.png", 1)


def icon(c, name, x0, y0, alpha=1.0):
    """draw icon so its ink box starts at (x0, y0) u"""
    if alpha <= 0.002:
        return
    img, w, h = ICON[name]
    c.drawImageRect(img, skia.Rect.MakeXYWH(x0 - PAD, y0 - PAD, w, h), SMP, skia.Paint(Alphaf=alpha))


BTN_W0 = 32 + ink(F_BTN, SUB_LABEL).width() + 32
W_SUBD_TXT = ink(F_BTN, SUBD_LABEL).width()
SUBD_W = 32 + 36 + 16 + W_SUBD_TXT + 16 + 28 + 34
W_LIKES = ink(F_LIKE, LIKES).width()


def like_layout(wc):
    pw = 239 + wc
    x0 = PILL_R - pw
    icon_x = x0 + 36
    count_x = icon_x + 39 + 18
    div_x = count_x + wc + 32
    return x0, pw, icon_x, count_x, div_x, div_x + 2 + 37


LIKE_TIP_U = (like_layout(W_LIKES)[2] + 31.0, 84.0)
SUB_TIP_U = (BTN_X + BTN_W0 * 0.62, 74.0)

# cursor (classic mac arrow); tip at (0,0)
CUR_PTS = [(0, 0), (0, 17.4), (4.0, 13.7), (6.9, 20.3), (9.4, 19.2), (6.6, 12.8), (11.6, 12.8)]
CUR_SCALE = 8.6
CUR_PATH = skia.Path()
CUR_PATH.moveTo(*CUR_PTS[0])
for pt in CUR_PTS[1:]:
    CUR_PATH.lineTo(*pt)
CUR_PATH.close()


def to_screen(u):
    return BX + u[0] * F, BY + u[1] * F


def bar_dy(t):
    """vertical offset of the card: below the frame -> in place -> dropped off"""
    hidden = H + 30 - (BY + CARD[1] * F)
    return hidden * (1 - ease_out_quart(prog(t, BAR_IN))) + hidden * ease_in_cubic(prog(t, BAR_OUT))


def bezier(p0, p1, p2, k):
    a = lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k)
    b = lerp(p1[0], p2[0], k), lerp(p1[1], p2[1], k)
    return lerp(a[0], b[0], k), lerp(a[1], b[1], k)


CUR_START = (W + 40, H + 60)
LIKE_TIP = to_screen(LIKE_TIP_U)
SUB_TIP = to_screen(SUB_TIP_U)


def cursor_state(t):
    """(x, y, scale, alpha) or None"""
    if t < CUR_IN[0] or t >= CUR_OUT[1]:
        return None
    if t < CUR_IN[1]:
        k = ease_out_cubic(prog(t, CUR_IN))
        ctrl = (lerp(CUR_START[0], LIKE_TIP[0], 0.6), LIKE_TIP[1] - 60)
        x, y = bezier(CUR_START, ctrl, LIKE_TIP, k)
    elif t < CUR_TO_SUB[0]:
        x, y = LIKE_TIP
    elif t < CUR_TO_SUB[1]:
        k = ease_in_out_cubic(prog(t, CUR_TO_SUB))
        ctrl = (lerp(LIKE_TIP[0], SUB_TIP[0], 0.5), min(LIKE_TIP[1], SUB_TIP[1]) - 100)
        x, y = bezier(LIKE_TIP, ctrl, SUB_TIP, k)
    else:
        k = ease_in_cubic(prog(t, CUR_OUT))
        x, y = SUB_TIP[0] + 320 * k, SUB_TIP[1] + 400 * k
    scale = 1.0
    for tc in (LIKE_CLICK, SUB_CLICK):
        scale -= 0.15 * keyframes(t, [(tc - 0.01, 0), (tc + 0.05, 1), (tc + 0.15, 0)])
    alpha = smooth((t - CUR_IN[0]) / 0.06) * (1 - smooth((t - (CUR_OUT[1] - 0.12)) / 0.12))
    return x, y, scale, alpha


# ---------------------------------------------------------------- card drawing (u space)
def bell_ring(t):
    """degrees: a ring right after the subscribe click, a second one on "unutmang" """
    deg = 0.0
    for t0, amp in ((SUB_CLICK + 0.16, 22), (RING2, 26)):
        tau = t - t0
        if tau > 0:
            deg += amp * math.exp(-tau / 0.35) * math.sin(2 * math.pi * 4.0 * tau)
    return deg


def draw_subscribe(c, t):
    m_w = ease_in_out_cubic(prog(t, MORPH))
    m_c = ease_in_out_cubic(prog(t, (SUB_CLICK + 0.04, SUB_CLICK + 0.16)))
    hov = ramp(t, CUR_TO_SUB[1] - 0.06, CUR_OUT[0] + 0.04)
    bw = lerp(BTN_W0, SUBD_W, m_w)
    shape = rrect(BTN_X, BTN_Y, bw, BTN_H, BTN_H / 2)
    top = mix(mix((38, 38, 38), (56, 56, 56), hov), mix(PILL, (229, 229, 229), hov), m_c)
    bot = mix(mix((16, 16, 16), (34, 34, 34), hov), mix(PILL, (229, 229, 229), hov), m_c)
    sh = skia.GradientShader.MakeLinear(
        [skia.Point(0, BTN_Y), skia.Point(0, BTN_Y + BTN_H)],
        [skia.Color4f(*(v / 255 for v in top), 1), skia.Color4f(*(v / 255 for v in bot), 1)])
    c.drawRRect(shape, skia.Paint(AntiAlias=True, Shader=sh))
    c.save()
    c.clipRRect(shape, skia.ClipOp.kIntersect, True)
    rt = (t - SUB_CLICK) / 0.45
    if 0 <= rt <= 1:
        col = mix(WHITE, INK, m_c)
        c.drawCircle(SUB_TIP_U[0], SUB_TIP_U[1], lerp(12, 300, ease_out_cubic(rt)),
                     paint(col, lerp(0.30, 0.10, m_c) * (1 - rt) ** 2))
    a_old = 1 - smooth((t - (SUB_CLICK + 0.01)) / 0.07)
    text(c, SUB_LABEL, F_BTN, BTN_X + 32, BTN_BASE, WHITE, a_old)
    a_new = smooth((t - (SUB_CLICK + 0.05)) / 0.12)
    if a_new > 0:
        bell_x = BTN_X + 32 + 12 * (1 - a_new)
        pop = lerp(0.35, 1.0, ease_out_back(prog(t, (SUB_CLICK + 0.05, SUB_CLICK + 0.31))))
        pop *= keyframes(t - RING2, [(-0.01, 1), (0.07, 1.22), (0.20, 1)])
        c.save()
        c.translate(bell_x + 18, 41)
        c.rotate(bell_ring(t))
        c.scale(pop, pop)
        c.translate(-(bell_x + 18), -41)
        icon(c, "bell", bell_x, 41, a_new)
        c.restore()
        tx = bell_x + 36 + 16
        text(c, SUBD_LABEL, F_BTN, tx, BTN_BASE, INK, a_new)
        icon(c, "chevron", tx + W_SUBD_TXT + 16, 56, a_new)
    c.restore()


def draw_like(c, t):
    x0, pw, icon_x, count_x, div_x, dis_x = like_layout(W_LIKES)
    shape = rrect(x0, PILL_Y, pw, PILL_H, PILL_H / 2)
    c.drawRRect(shape, paint(PILL))
    c.save()
    c.clipRRect(shape, skia.ClipOp.kIntersect, True)
    hov = ramp(t, CUR_IN[1] - 0.05, CUR_TO_SUB[0] + 0.12)
    if hov > 0:
        c.drawRect(skia.Rect.MakeXYWH(x0, PILL_Y, div_x - x0, PILL_H), paint((0, 0, 0), 0.055 * hov))
    rt = (t - LIKE_CLICK) / 0.42
    if 0 <= rt <= 1:
        c.save()
        c.clipRect(skia.Rect.MakeXYWH(x0, PILL_Y, div_x - x0, PILL_H))
        c.drawCircle(LIKE_TIP_U[0], LIKE_TIP_U[1], lerp(10, 190, ease_out_cubic(rt)), paint((0, 0, 0), 0.12 * (1 - rt) ** 2))
        c.restore()
    text(c, LIKES, F_LIKE, count_x, LIKE_BASE, INK)
    c.restore()
    c.drawRect(skia.Rect.MakeXYWH(div_x, 43, 2, 48), paint(DIVIDER))
    icon(c, "dislike", dis_x, 47)
    # thumb: fill + pop
    tau = t - LIKE_CLICK
    s = keyframes(tau, [(0, 1), (0.09, 1.28), (0.20, 0.93), (0.30, 1.04), (0.40, 1.0)])
    r = keyframes(tau, [(0, 0), (0.09, -16), (0.20, 6), (0.30, -2), (0.40, 0)])
    filled = smooth((tau - 0.02) / 0.06)
    piv = (icon_x + 14, 86)
    c.save()
    c.translate(*piv)
    c.rotate(r)
    c.scale(s, s)
    c.translate(-piv[0], -piv[1])
    icon(c, "like", icon_x, 45, 1 - filled)
    icon(c, "like_filled", icon_x, 45, filled)
    c.restore()
    bt = (t - (LIKE_CLICK + 0.05)) / 0.34
    if 0 <= bt <= 1:
        e = ease_out_cubic(bt)
        cx, cy = icon_x + 19.5, 64
        pen = paint(INK, (1 - bt) ** 1.5, Style=skia.Paint.kStroke_Style, StrokeWidth=3.6, StrokeCap=skia.Paint.kRound_Cap)
        for ang in (-150, -112, -75, -38, 142, 180, 218):
            a = math.radians(ang)
            r0 = lerp(30, 44, e)
            r1 = r0 + lerp(11, 2, e)
            c.drawLine(cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + r1 * math.cos(a), cy + r1 * math.sin(a), pen)


def draw_card(c, t):
    c.save()
    c.translate(BX, BY + bar_dy(t))
    c.scale(F, F)
    card = rrect(CARD[0], CARD[1], CARD[2] - CARD[0], CARD[3] - CARD[1], CARD_R)
    c.save()
    c.translate(0, 8)
    c.drawRRect(card, paint((0, 0, 0), 0.30, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16)))
    c.restore()
    c.drawRRect(card, paint(WHITE))
    ax, ay, ad = AVATAR
    c.drawImageRect(AVATAR_IMG[0], skia.Rect.MakeXYWH(ax, ay, ad, ad), CUBIC, skia.Paint(AntiAlias=True))
    text(c, NAME, F_NAME, *NAME_AT, INK)
    text(c, SUBS, F_SUBS, *SUBS_AT, GREY_TEXT)
    draw_subscribe(c, t)
    draw_like(c, t)
    c.restore()


def draw_cursor(c, t):
    st = cursor_state(t)
    if st is None:
        return
    x, y, s, a = st
    if a <= 0.002:
        return
    c.save()
    c.translate(x, y)
    c.scale(CUR_SCALE * s, CUR_SCALE * s)
    c.save()
    c.translate(0.35, 0.9)
    c.drawPath(CUR_PATH, paint((0, 0, 0), 0.38 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.9)))
    c.restore()
    c.drawPath(CUR_PATH, paint(WHITE, a, Style=skia.Paint.kStroke_Style, StrokeWidth=2.1, StrokeJoin=skia.Paint.kRound_Join))
    c.drawPath(CUR_PATH, paint((0, 0, 0), a))
    c.restore()

