"""REA 5 montage (sources/REA/5rea.mp4, 4.44 s, 1920x1080 29.97 fps): like + subscribe, then dive into the monitor.

"Videoni boshlashimdan oldin videoga layk va menga obuna boʻlishni unutmang va bizlar boshladik."
 (Before I start the video, don't forget to like it and subscribe to me, and here we go.)

S01  0.00-1.00   "Videoni boshlashimdan oldin": plain.
S02  1.02-3.44   a floating YouTube channel card (1.4's vector UI, the user's real channel: avatar, name, subscribers)
                 rises bottom-centre; the cursor clicks Like on "layk", then Subscribe on "obuna" (-> grey
                 "Subscribed" + bell ring); the bell rings again on "unutmang"; the card drops off.
S03  3.48-4.40   "bizlar boshladik": the camera creeps toward the monitor behind him (upper left), then on
                 "boshladik" rockets into the white hub of its starburst wallpaper; the last frame is deep in the hub.
REA/6 head       the same move reversed: 6rea.mp4 opens deep in the same hub and pulls back out (camera is locked off,
                 the hub is at (446.3, 454.8) in both clips). `render.py full6 OUT.mp4` renders all of 6rea with it.

Card geometry is in "u" = pixels of yt-subs-section.png, as in _work/4.1 and _work/1.4; F px per u on screen.
usage: render.py preview t1 t2 ...  |  render.py preview6 t1 ...  |  render.py still t  |  render.py full OUT.mp4  |
       render.py full6 OUT.mp4  |  render.py info
"""
import math
import os
import subprocess
import sys

import numpy as np
import skia
from PIL import Image, ImageDraw, ImageFilter

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
SRC = f"{ROOT}/sources/REA/5rea.mp4"
SRC6 = f"{ROOT}/sources/REA/6rea.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1920, 1080
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 133
NFRAMES6 = 736
END = NFRAMES / FPS
LAST = (NFRAMES - 1) / FPS

# ---------------------------------------------------------------- timeline (seconds)
# words (MMS_FA): Videoni 0.08 · boshlashimdan 0.38 · oldin 0.94 · videoga 1.23 · layk 1.59–1.79 · va 1.85 ·
#   menga 1.95 · obuna 2.31–2.55 · boʻlishni 2.59 · unutmang 2.95–3.35 · va 3.45 · bizlar 3.58 · boshladik 3.90–4.36
BAR_IN = (1.02, 1.44)           # card slides straight up ("videoga"), settled before "layk"
CUR_IN = (0.98, 1.48)           # cursor glides in from the bottom-right onto Like
LIKE_CLICK = 1.60               # "layk"
CUR_TO_SUB = (1.80, 2.20)       # "va menga"
SUB_CLICK = 2.33                # "obuna"
MORPH = (SUB_CLICK + 0.03, SUB_CLICK + 0.37)
RING2 = 2.97                    # "unutmang": the bell rings again
CUR_OUT = (2.62, 2.88)
BAR_OUT = (3.20, 3.44)          # card drops off before the dive
DIVE = (3.48, LAST)             # creep on "bizlar", rocket on "boshladik"; ends deep in the hub on the last frame
DIVE_POW = 3.5                  # log-zoom = k**DIVE_POW: s ~1.25 at "boshladik" 3.90, then accelerates
OUT6 = (0.0, 0.75)              # REA/6 head: pull back out of the hub (reverse curve, decelerating)
SMAX = 32.0                     # zoom at the cut
HUB = (446.3, 454.8)            # white hub of the monitor's starburst wallpaper (same in 5rea and 6rea)

SFX = [  # (time, kind, peak dB, pan -1..1)
    (LIKE_CLICK, "click", -26, 0.30),
    (SUB_CLICK, "click", -26, -0.05),
    (LAST + 1 / FPS - 0.14, "swish", -27, -0.45),   # rises into the cut, toward the monitor (left)
]

NAME = "Xondamir Xolmurodov"    # the user's channel (creatives/youtube-home.png)
SUBS = "4.83K subscribers"
LIKES = "12K"
SUB_LABEL, SUBD_LABEL = "Subscribe", "Subscribed"

# ---------------------------------------------------------------- geometry (u, from 4.1 / 1.4)
F = 1.15                        # screen px per u: card ~1490 px wide
CARD = (-18.0, -1.0, 1276.0, 128.0)
CARD_R = 36.0
BX = W / 2 - (CARD[0] + CARD[2]) / 2 * F
BY = H - 46 - CARD[3] * F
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
CUR_SCALE = 4.3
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
        ctrl = (lerp(CUR_START[0], LIKE_TIP[0], 0.6), LIKE_TIP[1] - 30)
        x, y = bezier(CUR_START, ctrl, LIKE_TIP, k)
    elif t < CUR_TO_SUB[0]:
        x, y = LIKE_TIP
    elif t < CUR_TO_SUB[1]:
        k = ease_in_out_cubic(prog(t, CUR_TO_SUB))
        ctrl = (lerp(LIKE_TIP[0], SUB_TIP[0], 0.5), min(LIKE_TIP[1], SUB_TIP[1]) - 50)
        x, y = bezier(LIKE_TIP, ctrl, SUB_TIP, k)
    else:
        k = ease_in_cubic(prog(t, CUR_OUT))
        x, y = SUB_TIP[0] + 160 * k, SUB_TIP[1] + 200 * k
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


# ---------------------------------------------------------------- the dive
def dive_zoom(t, clip=5):
    """camera zoom s >= 1 at time t. 5rea: k**POW ramps log-zoom up to SMAX at the cut; 6rea: the mirror image."""
    if clip == 5:
        g = prog(t, DIVE) ** DIVE_POW
    else:
        g = (1 - prog(t, OUT6)) ** DIVE_POW
    return SMAX ** g


def dive_center(s):
    """where the hub sits on screen at zoom s: in place at s=1, drifting to frame centre as the zoom grows"""
    g = smooth(math.log(s) / math.log(SMAX) * 1.6)
    return lerp(HUB[0], W / 2, g), lerp(HUB[1], H / 2, g)


def src_blur(s):
    """source-pixel blur radius applied before a big zoom, so the magnified h264 blocks melt into the defocus"""
    return clamp(0.32 * (s - 1.6), 0.0, 2.6)


# ---------------------------------------------------------------- frame
SCENES = [(0.0, BAR_IN[0], "raw"), (BAR_IN[0], BAR_OUT[1] + 0.05, "card"), (BAR_OUT[1] + 0.05, DIVE[0], "raw"),
          (DIVE[0], END + 1, "dive")]
SCENES6 = [(0.0, OUT6[1], "dive"), (OUT6[1], 10 ** 6, "raw")]


def scene_of(t, clip=5):
    table = SCENES if clip == 5 else SCENES6
    for a, b, kind in table:
        if t < b - 1e-6:
            return a, b, kind
    return table[-1]


def to_skia(frame):
    return skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)


def compose(vid, t, out, kind, clip):
    surf = skia.Surface(out)
    c = surf.getCanvas()
    if kind == "dive":
        s = dive_zoom(t, clip)
        qx, qy = dive_center(s)
        c.clear(skia.ColorBLACK)
        c.save()
        c.translate(qx, qy)
        c.scale(s, s)
        c.translate(-HUB[0], -HUB[1])
        c.drawImage(vid, 0, 0, CUBIC)
        c.restore()
    else:
        c.drawImage(vid, 0, 0)
        if BAR_IN[0] <= t < BAR_OUT[1] + 0.05:
            draw_card(c, t)
        draw_cursor(c, t)
    return out


MOVES = [(*BAR_IN, 10), (*CUR_IN, 6), (*CUR_TO_SUB, 6), (*CUR_OUT, 6), (*BAR_OUT, 10),
         (LIKE_CLICK, LIKE_CLICK + 0.4, 6), (SUB_CLICK, MORPH[1] + 0.3, 6), (RING2, RING2 + 0.4, 6)]
SHUTTER = 0.5


def dive_shutter(s):
    """half-frame shutter while the zoom only creeps (he stays readable on "bizlar"), opening to a full frame as it
    rockets: long radial streaks sell the speed"""
    return lerp(0.5, 1.0, smooth((s - 1.15) / 1.6))


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b + 0.02:
            n = max(n, k)
    return n


def dive_disp(t, clip):
    """px the frame corners travel during one dive exposure (sets the sample count, so the streaks stay smooth)"""
    def xf(tt):
        s = dive_zoom(tt, clip)
        return (s, *dive_center(s))
    s, qx, qy = xf(t)
    sh = dive_shutter(s)
    (s0, x0, y0), (s1, x1, y1) = xf(t - 0.5 * sh / FPS), xf(t + 0.5 * sh / FPS)
    d = 0.0
    for cx, cy in ((0, 0), (W, 0), (0, H), (W, H)):
        px, py = HUB[0] + (cx - qx) / s, HUB[1] + (cy - qy) / s
        d = max(d, math.hypot(x1 + s1 * (px - HUB[0]) - x0 - s0 * (px - HUB[0]),
                              y1 + s1 * (py - HUB[1]) - y0 - s0 * (py - HUB[1])))
    return d


HALF = np.zeros((H // 2, W // 2, 4), np.uint8)


def render_dive(vid, t, out, clip):
    """radial motion blur by brute force: one sample per ~1.5 px of travel; heavy blur is accumulated at half
    resolution (invisible under that much streaking) and scaled back up"""
    disp = dive_disp(t, clip)
    half = disp > 12
    n = int(clamp(math.ceil(disp / (3.0 if half else 1.5)), 1, 160))
    if n == 1:
        return compose(vid, t, out, "dive", clip)
    buf = HALF if half else out
    acc = np.zeros(buf.shape, np.float32)
    sh = dive_shutter(dive_zoom(t, clip))
    for k in range(n):
        ts = t + ((k + 0.5) / n - 0.5) * sh / FPS
        surf = skia.Surface(buf)
        c = surf.getCanvas()
        if half:
            c.scale(0.5, 0.5)
        s = dive_zoom(ts, clip)
        qx, qy = dive_center(s)
        c.clear(skia.ColorBLACK)
        c.translate(qx, qy)
        c.scale(s, s)
        c.translate(-HUB[0], -HUB[1])
        c.drawImage(vid, 0, 0, SMP if half else CUBIC)
        del surf
        acc += buf
    acc /= n
    if half:
        img = Image.fromarray(np.round(acc).astype(np.uint8)).resize((W, H), Image.BICUBIC)
        out[:] = np.asarray(img)
    else:
        out[:] = np.round(acc).astype(np.uint8)
    return out


def render_frame(frame, t, out, clip=5):
    lo, hi, kind = scene_of(t, clip)
    if kind == "raw":
        out[:] = frame
        return out
    if kind == "dive":
        r = src_blur(dive_zoom(t, clip))
        if r > 0.05:
            frame = np.asarray(Image.fromarray(frame).filter(ImageFilter.GaussianBlur(r)))
        return render_dive(to_skia(np.ascontiguousarray(frame)), t, out, clip)
    vid = to_skia(np.ascontiguousarray(frame))
    n = blur_samples(t)
    shutter = SHUTTER
    if n == 1:
        return compose(vid, t, out, kind, clip)
    acc = np.zeros(out.shape, np.float32)
    for k in range(n):
        ts = t + ((k + 0.5) / n - 0.5) * shutter / FPS
        acc += compose(vid, clamp(ts, lo, hi - 1e-4), out, kind, clip)
    out[:] = np.round(acc / n).astype(np.uint8)
    return out


# ---------------------------------------------------------------- io
def decode_cmd(src, extra_in=(), extra_out=()):
    return [FFMPEG, "-v", "error", *extra_in, "-i", src, *extra_out,
            "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba",
            "-f", "rawvideo", "-pix_fmt", "rgba", "-"]


def grab(t, src):
    raw = subprocess.run(decode_cmd(src, ("-ss", f"{t:.4f}"), ("-frames:v", "1")), capture_output=True, check=True).stdout
    return np.frombuffer(raw[:W * H * 4], np.uint8).reshape(H, W, 4).copy()


def snap(t, n=NFRAMES):
    return min(round(t * FPS), n - 1) / FPS


def preview(times, clip=5, scale=0.25, name="sheet"):
    src, n = (SRC, NFRAMES) if clip == 5 else (SRC6, NFRAMES6)
    tiles = []
    for t in times:
        t = snap(t, n)
        fr = grab(t, src)
        out = render_frame(fr, t, np.zeros_like(fr), clip)
        im = Image.fromarray(out[..., :3])
        im.save(f"{SP}/prev/full{'' if clip == 5 else '6'}_{t:.2f}.jpg", quality=92)
        tiles.append((t, im.resize((int(W * scale), int(H * scale)), Image.LANCZOS)))
    cols = 4
    tw, th = tiles[0][1].size
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * (th + 26)), "white")
    d = ImageDraw.Draw(sheet)
    for i, (t, im) in enumerate(tiles):
        x, y = (i % cols) * tw, (i // cols) * (th + 26)
        sheet.paste(im, (x, y + 26))
        d.text((x + 6, y + 6), f"{'' if clip == 5 else 'REA6 '}{t:.2f} s", fill="black")
    sheet.save(f"{SP}/prev/{name}.jpg", quality=88)
    print("sheet", f"{SP}/prev/{name}.jpg")


def full(out_path, clip=5):
    src = SRC if clip == 5 else SRC6
    dec = subprocess.Popen(decode_cmd(src), stdout=subprocess.PIPE, bufsize=W * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
         "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "15",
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
        enc.stdin.write(raw if scene_of(t, clip)[2] == "raw" else render_frame(frame, t, out, clip).tobytes())
        i += 1
        if i % 30 == 0:
            print(f"  frame {i}  t={t:.2f}", flush=True)
    enc.stdin.close()
    enc.wait()
    dec.wait()
    print("frames", i, "->", out_path)


if __name__ == "__main__":
    os.makedirs(f"{SP}/prev", exist_ok=True)
    cmd = sys.argv[1]
    if cmd == "preview":
        preview([float(x) for x in sys.argv[2:]])
    elif cmd == "preview6":
        preview([float(x) for x in sys.argv[2:]], clip=6, name="sheet6")
    elif cmd == "still":
        t = snap(float(sys.argv[2]))
        fr = grab(t, SRC)
        Image.fromarray(render_frame(fr, t, np.zeros_like(fr))[..., :3]).save(f"{SP}/prev/still_{t:.2f}.png")
        print(f"{SP}/prev/still_{t:.2f}.png")
    elif cmd == "full":
        full(sys.argv[2])
    elif cmd == "full6":
        full(sys.argv[2], clip=6)
    elif cmd == "info":
        print(dict(BX=BX, BY=BY, LIKE_TIP=LIKE_TIP, SUB_TIP=SUB_TIP, BTN_W0=BTN_W0, NAME_W=ink(F_NAME, NAME).width(),
                   zoom={round(t, 2): round(dive_zoom(t), 2) for t in (3.6, 3.8, 3.9, 4.0, 4.1, 4.2, 4.3, LAST)},
                   zoom6={round(t, 2): round(dive_zoom(t, 6), 2) for t in (0, 1 / FPS, 0.1, 0.2, 0.3, 0.45, 0.6)}))
