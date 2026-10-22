"""cl4 montage ("clauds" series 4/7): the 4.1 YouTube look on a 4K clip.

Voice: "Qoʻllab-quvvatlash uchun LAYK va PODPISKA tugmasini bosishni unutmang va bizlar BOSHLADIK."

~0.92 s the video pulls back into a white YouTube watch page (4.1 layout, rebuilt as vectors);
        the title "Jev AI Sun'iy Intellekti" rises in under the player, channel row below.
~1.47 s cursor clicks like ("layk") -> 9,999 rolls to 10K, thumb fills and pops.
~1.92 s cursor clicks "Подписаться" ("podpiska") -> grey "Вы подписаны", bell rings.
3.55-4.10 s back to the full-frame video on "bizlar boshladik". Nothing is drawn after that.

usage: render.py preview t1 t2 ...   |   render.py full OUT.mp4   |   render.py info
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
SRC = f"{ROOT}/sources/clauds/cl4.mp4"
import imageio_ffmpeg
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
W, H = 3840, 2160
FPS = 30000 / 1001

# ---------------------------------------------------------------- timeline (seconds)
# voice (MMS_FA, transcript.txt): uchun 0.70-0.91 · layk 1.45-1.59 (peak 1.45) ·
#   podpiska 1.73-2.11 (stress "pis" ~1.90) · tugmasini bosishni unutmang 2.13-3.42 ·
#   va bizlar 3.48-3.88 · boshladik 4.02-4.48
ZOOM_OUT = (0.92, 1.56)     # video shrinks into the watch page
CUR_IN = (1.10, 1.41)       # cursor glides in from the right onto the like button
LIKE_CLICK = 1.47
CUR_TO_SUB = (1.57, 1.87)   # like -> subscribe
SUB_CLICK = 1.92
MORPH = (1.95, 2.29)        # "Подписаться" -> "Вы подписаны"
CUR_OUT = (2.95, 3.40)
ZOOM_IN = (3.55, 4.10)      # back to full frame; plain video afterwards

LIKES_BEFORE, LIKES_AFTER = "9,999", "10K"
TITLE = "Jev AI Sun'iy Intellekti"
NAME = "Xondamir Xolmurodov"
SUBS = "3,38 тыс. подписчиков"
SUB_LABEL, SUBD_LABEL, SHARE_LABEL = "Подписаться", "Вы подписаны", "Поделиться"

# ---------------------------------------------------------------- geometry
# Row units "u" = pixels of yt-subs-section.png (2x retina CSS px), same as 4.1.
PWU = 1632.0                        # player width in page u (row right edge = player right)
PHU = PWU * H / W                   # player keeps the video's aspect: no crop, no bars
F_PAGE = H / (26 + PHU + 207)       # page fills the frame height
PX0 = (W - (PWU + 44) * F_PAGE) / 2
PLAYER = (PX0 + 22 * F_PAGE, 26 * F_PAGE, PWU * F_PAGE, PHU * F_PAGE)
PLAYER_R = 24 * F_PAGE              # 12 css px corner radius
ROW_DY = 26 + PHU + 77
RX, RY = PX0 + 10 * F_PAGE, ROW_DY * F_PAGE

# camera: p=1 page view (identity), p=0 player fills the frame
S0 = W / PLAYER[2]
QX = S0 * PLAYER[0] / (S0 - 1)
QY = S0 * PLAYER[1] / (S0 - 1)

# row elements, in u
AVATAR = (9.5, 20.5, 80.0)
NAME_AT = (115.0, 56.1)             # ink-left, baseline
SUBS_AT = (115.0, 92.7)
BTN_X, BTN_Y, BTN_H, BTN_W0 = 481.0, 23.0, 80.0, 237.0
BTN_BASE = 72.3
PILL_R, PILL_Y, PILL_H = 1248.0, 27.0, 80.0
LIKE_BASE = 76.1
SHARE_X0, SHARE_X1 = 1264.0, 1548.0
MORE_X0, MORE_D = 1564.0, 80.0
TITLE_AT = (11.0, -9.6)
SUB_TIP_U = (640.0, 74.0)           # where the cursor clicks on the subscribe button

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


def paint(rgb, alpha=1.0, **kw):
    return skia.Paint(AntiAlias=True, Color4f=skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, alpha), **kw)


def mix(c0, c1, t):
    return tuple(lerp(a, b, t) for a, b in zip(c0, c1))


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


# ---------------------------------------------------------------- assets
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
F_TITLE = font("Bold", 39.79)
F_SHARE = font("Medium", 27.75)


def ink(f, s):
    b = skia.Rect()
    f.measureText(s, skia.TextEncoding.kUTF8, b)
    return b


def text(c, s, f, ink_left, base, rgb, alpha=1.0):
    if alpha <= 0.002:
        return
    c.drawString(s, ink_left - ink(f, s).left(), base, f, paint(rgb, alpha))


UP = 4
PAD = 5
SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())


def load(path):
    arr = np.ascontiguousarray(np.array(Image.open(path).convert("RGBA")))
    img = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return img.withDefaultMipmaps(), arr.shape[1] / UP, arr.shape[0] / UP


ICON = {n: load(f"{SP}/assets/{n}.png") for n in
        ("like", "like_filled", "dislike", "bell", "chevron", "share", "more")}
AVATAR_IMG = load(f"{SP}/assets/avatar.png")


def icon(c, name, x0, y0, alpha=1.0):
    """draw icon so its ink box starts at (x0, y0) u"""
    if alpha <= 0.002:
        return
    img, w, h = ICON[name]
    c.drawImageRect(img, skia.Rect.MakeXYWH(x0 - PAD, y0 - PAD, w, h), SMP, skia.Paint(Alphaf=alpha))


W_BEFORE = ink(F_LIKE, LIKES_BEFORE).width()
W_AFTER = ink(F_LIKE, LIKES_AFTER).width()
W_SUBD_TXT = ink(F_BTN, SUBD_LABEL).width()
SUBD_W = 32 + 36 + 16 + W_SUBD_TXT + 16 + 28 + 34


def like_layout(wc):
    pw = 239 + wc
    x0 = PILL_R - pw
    icon_x = x0 + 36
    count_x = icon_x + 39 + 18
    div_x = count_x + wc + 32
    return x0, pw, icon_x, count_x, div_x, div_x + 2 + 37


LIKE_TIP_U = (like_layout(W_BEFORE)[2] + 31.0, 84.0)

# cursor (classic mac arrow), units -> px via CUR_SCALE; tip at (0,0)
CUR_PTS = [(0, 0), (0, 17.4), (4.0, 13.7), (6.9, 20.3), (9.4, 19.2), (6.6, 12.8), (11.6, 12.8)]
CUR_SCALE = 5.2 * F_PAGE / 1.477    # 4.1's cursor, scaled with the page
CUR_PATH = skia.Path()
CUR_PATH.moveTo(*CUR_PTS[0])
for pt in CUR_PTS[1:]:
    CUR_PATH.lineTo(*pt)
CUR_PATH.close()

# ---------------------------------------------------------------- state over time
def cam_scale(p):
    return S0 ** (1 - p)


def cam_map(p, x, y):
    s = cam_scale(p)
    return QX + s * (x - QX), QY + s * (y - QY)


def cubic_bezier(x1, y1, x2, y2):
    """CSS-style cubic-bezier easing"""
    def bx(s):
        return 3 * x1 * s * (1 - s) ** 2 + 3 * x2 * s * s * (1 - s) + s ** 3

    def by(s):
        return 3 * y1 * s * (1 - s) ** 2 + 3 * y2 * s * s * (1 - s) + s ** 3

    def f(x):
        x = clamp(x)
        lo, hi = 0.0, 1.0
        for _ in range(40):
            mid = (lo + hi) / 2
            if bx(mid) < x:
                lo = mid
            else:
                hi = mid
        return by((lo + hi) / 2)
    return f


EASE_ZOOM_OUT = cubic_bezier(0.42, 0.0, 0.18, 1.0)   # smooth start, long soft landing
EASE_ZOOM_IN = cubic_bezier(0.55, 0.0, 0.25, 1.0)
EASE_CURSOR = cubic_bezier(0.3, 0.05, 0.2, 1.0)


def zoom_p(t):
    """None = plain full-frame video, else camera progress p (1 = page view)."""
    if t < ZOOM_OUT[0] or t >= ZOOM_IN[1]:
        return None
    if t < ZOOM_OUT[1]:
        return EASE_ZOOM_OUT(prog(t, ZOOM_OUT))
    if t < ZOOM_IN[0]:
        return 1.0
    return 1 - EASE_ZOOM_IN(prog(t, ZOOM_IN))


def page_to_screen(u):
    return RX + u[0] * F_PAGE, RY + u[1] * F_PAGE


def bezier(p0, p1, p2, k):
    a = lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k)
    b = lerp(p1[0], p2[0], k), lerp(p1[1], p2[1], k)
    return lerp(a[0], b[0], k), lerp(a[1], b[1], k)


CUR_START = (W + 60, 1640.0)
SUB_TIP = page_to_screen(SUB_TIP_U)
LIKE_TIP = page_to_screen(LIKE_TIP_U)


def cursor_state(t, p):
    """(x, y, scale, alpha) or None; targets ride the camera so clicks land while it settles"""
    if t < CUR_IN[0] or t >= CUR_OUT[1] or p is None:
        return None
    like = cam_map(p, *LIKE_TIP)
    sub = cam_map(p, *SUB_TIP)
    if t < CUR_IN[1]:
        k = EASE_CURSOR(prog(t, CUR_IN))
        ctrl = (lerp(CUR_START[0], like[0], 0.55), min(CUR_START[1], like[1]) - 60)
        x, y = bezier(CUR_START, ctrl, like, k)
    elif t < CUR_TO_SUB[0]:
        x, y = like
    elif t < CUR_TO_SUB[1]:
        k = ease_in_out_cubic(prog(t, CUR_TO_SUB))
        ctrl = (lerp(like[0], sub[0], 0.5), min(like[1], sub[1]) - 110)
        x, y = bezier(like, ctrl, sub, k)
    elif t < CUR_OUT[0]:
        x, y = sub
    else:
        k = ease_in_out_cubic(prog(t, CUR_OUT))
        x, y = sub[0] + 120 * k, sub[1] + 90 * k
    scale = 1.0
    for tc in (LIKE_CLICK, SUB_CLICK):
        scale -= 0.15 * keyframes(t, [(tc - 0.01, 0), (tc + 0.05, 1), (tc + 0.15, 0)])
    alpha = smooth((t - CUR_IN[0]) / 0.06) * (1 - smooth((t - (CUR_OUT[1] - 0.25)) / 0.25))
    return x, y, scale, alpha


def ramp(t, on, off, dur=0.12):
    return smooth((t - on) / dur) * (1 - smooth((t - off) / dur))


# ---------------------------------------------------------------- drawing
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
    # click ripple
    rt = (t - SUB_CLICK) / 0.45
    if 0 <= rt <= 1:
        col = mix(WHITE, INK, m_c)
        a = lerp(0.30, 0.10, m_c) * (1 - rt) ** 2
        c.drawCircle(SUB_TIP_U[0], SUB_TIP_U[1], lerp(12, 300, ease_out_cubic(rt)), paint(col, a))
    # labels
    a_old = 1 - smooth((t - (SUB_CLICK + 0.01)) / 0.07)
    text(c, SUB_LABEL, F_BTN, BTN_X + (BTN_W0 - ink(F_BTN, SUB_LABEL).width()) / 2, BTN_BASE, WHITE, a_old)
    a_new = smooth((t - (SUB_CLICK + 0.05)) / 0.12)
    if a_new > 0:
        dx = 12 * (1 - a_new)
        bell_x = BTN_X + 32 + dx
        pop = lerp(0.35, 1.0, ease_out_back(prog(t, (SUB_CLICK + 0.05, SUB_CLICK + 0.31))))
        tau = t - (SUB_CLICK + 0.16)
        ring = 22 * math.exp(-tau / 0.35) * math.sin(2 * math.pi * 4.0 * tau) if tau > 0 else 0.0
        c.save()
        c.translate(bell_x + 18, 41)               # hang point at the top of the bell
        c.rotate(ring)
        c.scale(pop, pop)
        c.translate(-(bell_x + 18), -41)
        icon(c, "bell", bell_x, 41, a_new)
        c.restore()
        tx = bell_x + 36 + 16
        text(c, SUBD_LABEL, F_BTN, tx, BTN_BASE, INK, a_new)
        icon(c, "chevron", tx + W_SUBD_TXT + 16, 56, a_new)
    c.restore()


def draw_like(c, t):
    roll = ease_in_out_cubic(prog(t, (LIKE_CLICK + 0.03, LIKE_CLICK + 0.31)))
    wc = lerp(W_BEFORE, W_AFTER, ease_in_out_cubic(prog(t, (LIKE_CLICK + 0.06, LIKE_CLICK + 0.32))))
    x0, pw, icon_x, count_x, div_x, dis_x = like_layout(wc)
    shape = rrect(x0, PILL_Y, pw, PILL_H, PILL_H / 2)
    c.drawRRect(shape, paint(PILL))

    c.save()
    c.clipRRect(shape, skia.ClipOp.kIntersect, True)
    hov = ramp(t, CUR_IN[1] - 0.05, CUR_TO_SUB[0] + 0.10)
    if hov > 0:
        c.drawRect(skia.Rect.MakeXYWH(x0, PILL_Y, div_x - x0, PILL_H), paint((0, 0, 0), 0.055 * hov))
    rt = (t - LIKE_CLICK) / 0.42
    if 0 <= rt <= 1:
        c.save()
        c.clipRect(skia.Rect.MakeXYWH(x0, PILL_Y, div_x - x0, PILL_H))
        c.drawCircle(LIKE_TIP_U[0], LIKE_TIP_U[1], lerp(10, 190, ease_out_cubic(rt)), paint((0, 0, 0), 0.12 * (1 - rt) ** 2))
        c.restore()
    # rolling counter
    if roll < 1:
        text(c, LIKES_BEFORE, F_LIKE, count_x, LIKE_BASE - 40 * roll, INK, 1 - roll)
    if roll > 0:
        text(c, LIKES_AFTER, F_LIKE, count_x, LIKE_BASE + 40 * (1 - roll), INK, roll)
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

    # small burst around the thumb
    bt = (t - (LIKE_CLICK + 0.05)) / 0.34
    if 0 <= bt <= 1:
        e = ease_out_cubic(bt)
        cx, cy = icon_x + 19.5, 64
        pen = paint(INK, (1 - bt) ** 1.5, Style=skia.Paint.kStroke_Style, StrokeWidth=3.6,
                    StrokeCap=skia.Paint.kRound_Cap)
        for ang in (-150, -112, -75, -38, 142, 180, 218):
            a = math.radians(ang)
            r0 = lerp(30, 44, e)
            r1 = r0 + lerp(11, 2, e)
            c.drawLine(cx + r0 * math.cos(a), cy + r0 * math.sin(a),
                       cx + r1 * math.cos(a), cy + r1 * math.sin(a), pen)


def draw_row(c, t, p):
    """the page under the player: title + channel row, riding the camera"""
    ox, oy = cam_map(p, RX, RY)
    f = F_PAGE * cam_scale(p)
    c.save()
    c.translate(ox, oy)
    c.scale(f, f)

    title_a = smooth((p - 0.55) / 0.4) if t < ZOOM_OUT[1] else 1.0
    text(c, TITLE, F_TITLE, TITLE_AT[0], TITLE_AT[1] + 14 * (1 - title_a), INK, title_a)

    ax, ay, ad = AVATAR
    c.drawImageRect(AVATAR_IMG[0], skia.Rect.MakeXYWH(ax, ay, ad, ad), SMP, skia.Paint())
    text(c, NAME, F_NAME, *NAME_AT, INK)
    text(c, SUBS, F_SUBS, *SUBS_AT, GREY_TEXT)

    draw_subscribe(c, t)
    draw_like(c, t)

    c.drawRRect(rrect(SHARE_X0, PILL_Y, SHARE_X1 - SHARE_X0, PILL_H, PILL_H / 2), paint(PILL))
    icon(c, "share", 1298, 48)
    text(c, SHARE_LABEL, F_SHARE, 1358, 76.3, INK)
    c.drawCircle(MORE_X0 + MORE_D / 2, PILL_Y + PILL_H / 2, MORE_D / 2, paint(PILL))
    icon(c, "more", MORE_X0 + MORE_D / 2 - 16, 62.5)
    c.restore()


def draw_cursor(c, t, p):
    st = cursor_state(t, p)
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
    c.drawPath(CUR_PATH, paint(WHITE, a, Style=skia.Paint.kStroke_Style, StrokeWidth=2.1,
                               StrokeJoin=skia.Paint.kRound_Join))
    c.drawPath(CUR_PATH, paint((0, 0, 0), a))
    c.restore()


def compose(frame, t, out):
    """frame: HxWx4 uint8 RGBA source; out: HxWx4 buffer to draw into."""
    surf = skia.Surface(out)
    c = surf.getCanvas()
    vid = skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    p = zoom_p(t)
    if p is None or p < 1e-4:
        c.drawImage(vid, 0, 0)
        return out
    c.clear(skia.Color4f(1, 1, 1, 1))
    x0, y0 = cam_map(p, PLAYER[0], PLAYER[1])
    x1, y1 = cam_map(p, PLAYER[0] + PLAYER[2], PLAYER[1] + PLAYER[3])
    rad = PLAYER_R * cam_scale(p) * math.sqrt(max(p, 0))
    dst = skia.Rect.MakeLTRB(x0, y0, x1, y1)
    c.save()
    c.clipRRect(skia.RRect.MakeRectXY(dst, rad, rad), skia.ClipOp.kIntersect, True)
    c.drawImageRect(vid, dst, CUBIC)
    c.restore()
    draw_row(c, t, p)
    draw_cursor(c, t, p)
    return out


BLUR_N, SHUTTER = 10, 0.5


def blur_samples(t):
    """sub-frames for motion blur: many while the camera moves, fewer for cursor moves"""
    if ZOOM_OUT[0] < t < ZOOM_OUT[1] + 0.02 or ZOOM_IN[0] < t < ZOOM_IN[1] + 0.02:
        return BLUR_N
    for span in (CUR_IN, CUR_TO_SUB, CUR_OUT):
        if span[0] < t < span[1] + 0.02:
            return 6
    return 1


def render_frame(frame, t, out):
    """compose, with sub-frame motion blur while things move"""
    n = blur_samples(t)
    if n == 1:
        return compose(frame, t, out)
    acc = np.zeros(out.shape, np.float32)
    for k in range(n):
        dt = ((k + 0.5) / n - 0.5) * SHUTTER / FPS
        acc += compose(frame, t + dt, out)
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


def preview(times, scale=0.2, name="sheet"):
    tiles = []
    for t in times:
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
         "-r", "30000/1001", "-i", "-",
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
        if ZOOM_OUT[0] - 0.02 <= t < ZOOM_IN[1] + 0.02:
            enc.stdin.write(render_frame(frame, t, out).tobytes())
        else:
            enc.stdin.write(raw)
        i += 1
        if i % 15 == 0:
            print(f"  frame {i}  t={t:.2f}", flush=True)
    enc.stdin.close()
    enc.wait()
    dec.wait()
    print("frames", i, "->", out_path)


if __name__ == "__main__":
    os.makedirs(f"{SP}/prev", exist_ok=True)
    if sys.argv[1] == "preview":
        preview([float(x) for x in sys.argv[2:]])
    elif sys.argv[1] == "full":
        full(sys.argv[2])
    elif sys.argv[1] == "info":
        print(dict(F_PAGE=F_PAGE, PLAYER=PLAYER, RX=RX, RY=RY, S0=S0, Q=(QX, QY),
                   SUB_TIP=SUB_TIP, LIKE_TIP=LIKE_TIP, SUBD_W=SUBD_W, CUR_SCALE=CUR_SCALE))
