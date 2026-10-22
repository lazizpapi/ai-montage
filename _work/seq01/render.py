"""seq01 montage ("Sequence 01.mp4", 14.2 s): the bot goes online -> the optional "one thing" -> it's the bot's memory.

B01   0.00-3.54  B-roll on the user's blue paper: a Telegram chat card slides in from the left; status goes
                 "offline" -> "online" (green dot) on "onlayn"; "/start" is typed and sent on "ishlashni", the bot
                 types, then replies; then the 1.1b push: B-roll off to the left, footage in from the right.
                 (v2: 0.5 s longer and slower texting, per the user; v1 is render_v1.py)
raw   3.54-5.96  untouched footage (user: no animation on "Lekin men bu yoqqa bitta narsani qoʻshmadim").
B03   5.96-8.62  an on/off switch right of the head flips on "qoʻshishingiz" and back on "qoʻshmasligingiz".
B04   8.67-10.94 "?" pops on "nima"; "Bu botning xotirasi" blurs in on the left; the user's robotic brain replaces
                 the "?" on "xotirasi".
B05  10.94-end   the brain stays; Telegram logo on "Telegramda", three senders with different messages on
                 "hamma har xil yozadi"; holds to the last frame (the example continues in the next clip).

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
SRC = f"{ROOT}/Sequence 01.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1920, 1080
FPS_STR, FPS = "24000/1001", 24000 / 1001
NFRAMES = 341                    # frame 0 is black in the source (sequence export); the B-roll covers it


def on_frame(t):
    """first frame start at or after t (cuts land on whole frames)"""
    return math.ceil(t * FPS - 1e-6) / FPS


END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds)
# words: endi 0.22 · botimiz 0.58 · onlayn 1.02 · ishlashni 1.82 · boshlaydi 2.24 · Lekin 2.98 · bitta 3.90 ·
#        xohlasangiz 6.02 · qoʻshishingiz 6.46 · qoʻshmasligingiz 7.57 · Bu 8.57 · nima 8.75 · Bu 9.13 · botning 9.47 ·
#        xotirasi 9.89 · Misol 10.75 · Telegramda 12.13 · hamma 12.65 · har 12.91 · xil 13.11 · Deylik 13.79
# B01 · B-roll
CARD_IN = (0.04, 0.46)         # the chat card slides in from the left edge
ONLINE = 0.96                  # green dot + "online", 2 frames before "onlayn"
TYPE_IN, TYPE_STEP = 1.30, 0.07   # "/start" is typed into the input bar letter by letter (v2: slower texting)
SEND = 1.80                    # the send button presses, the input clears ("ishlashni")
START_MSG = SEND + 0.02        # "/start" pops as a bubble
TYPING = 2.12                  # the bot's typing bubble; "/start" moves up, its ticks turn read
REPLY = 2.74                   # the typing bubble grows into the reply (after "boshlaydi")
PUSH_OUT = (on_frame(3.165), on_frame(3.54))   # v2: B-roll 0.5 s longer (user); footage in over "men bu yoqqa"
CAM_Z0, CAM_PUSH = 1.10, 0.025 # B-roll camera zoom, and its slow push per second
# B03 · switch
TOGGLE_IN = on_frame(5.96)     # "xohlasangiz"
TOGGLE_ON = 6.44               # "qoʻshishingiz"
TOGGLE_OFF = 7.55              # "qoʻshmasligingiz"
TOGGLE_OUT = (8.50, 8.62)
# B04 · "?" -> brain + words
Q_POP = 8.67                   # "nima"
WORDS = [("Bu", 9.10), ("botning", 9.44)]
XOT_T = 9.86                   # "xotirasi"
BRAIN_POP = 9.81               # 2 frames before "xotirasi"; the "?" spins out at the same moment
UNDERLINE = (10.02, 10.32)
TEXT_OUT = (10.72, 10.94)      # "Misol": the words slide down and fade
# B05 · Telegram senders
TG_POP = 12.08                 # "Telegramda"
ROW_T = (12.60, 12.86, 13.12)  # "hamma", "har", "xil"

# sounds (sfx.py): (time, kind, peak dB, pan -1..1)
SFX = [
    (ONLINE + 0.04, "blip", -27, -0.3),
    (TOGGLE_ON + 0.02, "click", -28, 0.7),
    (TOGGLE_OFF + 0.02, "click", -30, 0.7),
    (BRAIN_POP + 0.07, "pop", -27, 0.65),
]

# ---------------------------------------------------------------- look
WHITE = (255, 255, 255)
INK = (31, 35, 41)                  # #1f2329, Telegram text
GREY_TXT = (138, 144, 153)          # #8a9099
TG_BLUE = (42, 158, 241)            # #2a9ef1, Telegram "online"
TG_SEND = (51, 144, 236)            # #3390ec
CHAT_BG = (220, 230, 239)           # #dce6ef
OUT_BUBBLE = (225, 255, 199)        # #e1ffc7
OUT_META = (95, 168, 91)            # #5fa85b, time + ticks on an outgoing bubble
IN_META = (142, 154, 166)           # #8e9aa6
HAIR = (230, 233, 237)
GREEN = (52, 199, 89)               # #34c759, online dot + switch on
SWITCH_OFF = (201, 206, 214)        # #c9ced6
ORANGE = (217, 119, 87)             # #d97757, series accent
AVATAR_BG = (214, 234, 248)         # #d6eaf8


# ---------------------------------------------------------------- helpers
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, t):
    return a + (b - a) * t


def lerp3(c0, c1, t):
    return tuple(lerp(a, b, t) for a, b in zip(c0, c1))


def prog(t, span):
    return clamp((t - span[0]) / (span[1] - span[0]))


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease_out_cubic(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_in_cubic(x):
    x = clamp(x)
    return x ** 3


def ease_in_out_cubic(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_out_back(x, s=1.70158):
    x = clamp(x)
    return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2


def paint(rgb, alpha=1.0, **kw):
    return skia.Paint(AntiAlias=True, Color4f=skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, alpha), **kw)


def shadow_paint(alpha, blur, rgb=(0, 0, 0)):
    return paint(rgb, alpha, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))


def stroke(rgb, w, alpha=1.0):
    return paint(rgb, alpha, Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                 StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


TF = {
    "U800": skia.Typeface.MakeFromFile(f"{SP}/fonts/Urbanist-800.ttf"),
    "U900": skia.Typeface.MakeFromFile(f"{SP}/fonts/Urbanist-900.ttf"),
    "R400": skia.Typeface.MakeFromFile(f"{SP}/fonts/Roboto-Regular.ttf"),
    "R500": skia.Typeface.MakeFromFile(f"{SP}/fonts/Roboto-Medium.ttf"),
}


def font(name, size):
    f = skia.Font(TF[name], size)
    f.setSubpixel(True)
    f.setHinting(skia.FontHinting.kNone)
    f.setLinearMetrics(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


F_NAME = font("R500", 46)
F_STATUS = font("R400", 34)
F_MSG = font("R400", 38)
F_META = font("R400", 22)
F_ROW_META = font("R400", 24)
F_INPUT = font("R400", 34)
F_ROW = font("R400", 40)
F_WORD1 = font("U800", 84)          # "Bu botning", 7.8 %
F_WORD2 = font("U900", 140)         # "xotirasi", 13 %
F_Q = font("U900", 380)

SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())


def load(name):
    arr = np.ascontiguousarray(np.array(Image.open(f"{SP}/assets/{name}").convert("RGBA")))
    img = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return img.withDefaultMipmaps()


BG = load("bg_paper.png")            # 2400x1350, canvas origin offset below
BG_X, BG_Y = -240.0, -135.0
IMG_ROBOT = load("robot.png")
IMG_BRAIN = load("brain.png")
IMG_TG = load("telegram.png")
IMG_PEOPLE = [load(f"p_{n}.png") for n in ("dasturchi", "smm", "biznes")]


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


def draw_sprite(c, img, cx, cy, h, st, shadow=0.32):
    """a free-standing image (no tile, no outline), height h, centred; st = pop_state; soft drop shadow"""
    if st is None:
        return
    s, rot, a = st
    if a <= 0.002 or s <= 0.001:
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


def shadowed_string(c, s, x, y, f, alpha=1.0, blur=0.0, sh=0.42, sh_blur=10, sh_dy=4, rgb=WHITE):
    """text with a soft drop shadow (no glow); blur = un-blur amount for blur-ins"""
    if alpha <= 0.002:
        return
    c.drawString(s, x, y + sh_dy, f, shadow_paint(sh * alpha, sh_blur))
    p = paint(rgb, alpha)
    if blur > 0.3:
        p.setImageFilter(skia.ImageFilters.Blur(blur, blur))
    c.drawString(s, x, y, f, p)


# ---------------------------------------------------------------- B01 · the chat card on the paper
CARD_W, CARD_H = 860.0, 560.0
CARD_C = (960.0, 540.0)
HEAD_H, INPUT_H = 150.0, 80.0
AV_C, AV_R = (95.0, 75.0), 54.0
BUB_H, BUB_GAP, BUB_R = 72.0, 14.0, 22.0
STACK_BOTTOM = CARD_H - INPUT_H - 22      # bottom of the newest bubble
MSG_START = "/start"
MSG_REPLY = "Salom! Qanday yordam bera olaman?"
TIME_TXT = "21:04"
TYPING_W = 128.0


def bubble_path(x, y, w, h, outgoing):
    """Telegram bubble: rounded rect with a small tail at the bottom corner on the sender's side"""
    p = skia.Path()
    p.addRRect(rrect(x, y, w, h, BUB_R))
    tail = skia.Path()
    if outgoing:
        bx = x + w
        tail.moveTo(bx - 24, y + h)
        tail.lineTo(bx + 12, y + h)
        tail.quadTo(bx - 2, y + h - 6, bx, y + h - 24)
        tail.lineTo(bx - 24, y + h - 24)
    else:
        tail.moveTo(x + 24, y + h)
        tail.lineTo(x - 12, y + h)
        tail.quadTo(x + 2, y + h - 6, x, y + h - 24)
        tail.lineTo(x + 24, y + h - 24)
    tail.close()
    return skia.Op(p, tail, skia.PathOp.kUnion_PathOp)


def ticks(c, x, y, double, rgb, alpha=1.0):
    """Telegram ✓ / ✓✓ at (x, y) = left end of the first tick's baseline"""
    pen = stroke(rgb, 2.6, alpha)
    for k in range(2 if double else 1):
        dx = k * 9
        path = skia.Path()
        path.moveTo(x + dx, y - 8)
        path.lineTo(x + dx + 5, y - 3)
        path.lineTo(x + dx + 15, y - 15)
        c.drawPath(path, pen)


def msg_width(text):
    return 26 + F_MSG.measureText(text) + 18 + F_META.measureText(TIME_TXT) + 22


def pop_scale(t, t0, dur=0.18):
    """bubble grow: (scale, alpha) about its tail corner, or None before t0"""
    if t < t0:
        return None
    k = (t - t0) / dur
    return lerp(0.55, 1.0, ease_out_back(k, 2.2)), smooth(k / 0.35)


def draw_out_bubble(c, t, bottom):
    st = pop_scale(t, START_MSG)
    if st is None:
        return
    s, a = st
    w = msg_width(MSG_START) + 26
    x1 = CARD_W - 34                      # right edge
    x0, y0 = x1 - w, bottom - BUB_H

    def body():
        c.save()
        c.translate(x1, bottom)
        c.scale(s, s)
        c.translate(-x1, -bottom)
        path = bubble_path(x0, y0, w, BUB_H, True)
        c.save()
        c.translate(0, 2)
        c.drawPath(path, shadow_paint(0.10, 2.5))
        c.restore()
        c.drawPath(path, paint(OUT_BUBBLE))
        c.drawString(MSG_START, x0 + 26, y0 + 49, F_MSG, paint(INK))
        mx = x1 - 22 - 26 - F_META.measureText(TIME_TXT)
        c.drawString(TIME_TXT, mx, y0 + 56, F_META, paint(OUT_META))
        read = t >= TYPING
        ticks(c, x1 - 40, y0 + 57, read, OUT_META)
        c.restore()
    with_alpha(c, a, body)


def draw_in_bubble(c, t):
    """typing bubble (bouncing dots) that grows into the bot's reply"""
    st = pop_scale(t, TYPING)
    if st is None:
        return
    s, a = st
    full_w = msg_width(MSG_REPLY)
    k = ease_out_back(prog(t, (REPLY, REPLY + 0.20)), 1.4)
    w = lerp(TYPING_W, full_w, k)
    x0, y0 = 34.0, STACK_BOTTOM - BUB_H

    def body():
        c.save()
        c.translate(x0, STACK_BOTTOM)
        c.scale(s, s)
        c.translate(-x0, -STACK_BOTTOM)
        path = bubble_path(x0, y0, w, BUB_H, False)
        c.save()
        c.translate(0, 2)
        c.drawPath(path, shadow_paint(0.10, 2.5))
        c.restore()
        c.drawPath(path, paint(WHITE))
        dots_a = 1 - smooth(prog(t, (REPLY, REPLY + 0.06)))
        if dots_a > 0:
            for i in range(3):
                hop = max(0.0, math.sin(2 * math.pi * ((t - TYPING) * 2.6 - i * 0.16)))
                c.drawCircle(x0 + TYPING_W / 2 + (i - 1) * 24, y0 + BUB_H / 2 - 7 * hop, 7.5, paint(GREY_TXT, dots_a))
        ta = smooth(prog(t, (REPLY + 0.10, REPLY + 0.22)))
        if ta > 0:
            c.save()
            c.clipRect(skia.Rect.MakeXYWH(x0, y0, w, BUB_H))
            c.drawString(MSG_REPLY, x0 + 26, y0 + 48 + 6 * (1 - ta), F_MSG, paint(INK, ta))
            c.drawString(TIME_TXT, x0 + full_w - 22 - F_META.measureText(TIME_TXT), y0 + 56, F_META, paint(IN_META, ta))
            c.restore()
        c.restore()
    with_alpha(c, a, body)


def draw_avatar(c, t):
    cx, cy = AV_C
    clip = skia.Path()
    clip.addCircle(cx, cy, AV_R)
    c.save()
    c.clipPath(clip, skia.ClipOp.kIntersect, True)
    c.drawCircle(cx, cy, AV_R, paint(AVATAR_BG))
    iw = 132.0
    ih = iw * IMG_ROBOT.height() / IMG_ROBOT.width()
    c.drawImageRect(IMG_ROBOT, skia.Rect.MakeXYWH(cx - iw / 2, cy - AV_R + 6, iw, ih), SMP)
    c.restore()
    # online dot: pops with an overshoot, then one ring ripples out
    if t >= ONLINE:
        k = (t - ONLINE) / 0.20
        s = ease_out_back(k, 3.0)
        dx, dy = cx + AV_R * 0.71, cy + AV_R * 0.71
        rk = prog(t, (ONLINE + 0.04, ONLINE + 0.40))
        if 0 < rk < 1:
            c.drawCircle(dx, dy, lerp(14, 46, ease_out_cubic(rk)), stroke(GREEN, 4, 0.7 * (1 - rk)))
        c.drawCircle(dx, dy, 18 * s, paint(WHITE))
        c.drawCircle(dx, dy, 13 * s, paint(GREEN))


def draw_header(c, t):
    draw_avatar(c, t)
    c.drawString("AI Bot", 175, 70, F_NAME, paint(INK))
    k = smooth(prog(t, (ONLINE + 0.04, ONLINE + 0.20)))
    if k < 1:
        c.drawString("offline", 175, 116 + 8 * k, F_STATUS, paint(GREY_TXT, 1 - k))
    if k > 0:
        c.drawString("online", 175, 116 - 8 * (1 - k), F_STATUS, paint(TG_BLUE, k))
    for i in range(3):                                            # ⋮ menu
        c.drawCircle(CARD_W - 46, 52 + i * 23, 4.6, paint(GREY_TXT))
    c.drawLine(0, HEAD_H, CARD_W, HEAD_H, paint(HAIR, StrokeWidth=2))


def draw_input(c, t):
    y0 = CARD_H - INPUT_H
    c.drawLine(0, y0, CARD_W, y0, paint(HAIR, StrokeWidth=2))
    n = 0 if t < TYPE_IN or t >= SEND else min(len(MSG_START), int((t - TYPE_IN) / TYPE_STEP) + 1)
    if n == 0:
        c.drawString("Xabar", 40, y0 + 52, F_INPUT, paint(GREY_TXT))
    else:
        c.drawString(MSG_START[:n], 40, y0 + 52, F_INPUT, paint(INK))
    if TYPE_IN - 0.30 <= t < SEND:                                # caret: solid while typing, blinks when idle
        typing = TYPE_IN <= t < TYPE_IN + len(MSG_START) * TYPE_STEP
        if typing or (t - TYPE_IN) % 0.5 < 0.28:
            cx = 40 + F_INPUT.measureText(MSG_START[:n]) + 3
            c.drawLine(cx, y0 + 22, cx, y0 + 60, paint(TG_SEND, StrokeWidth=3))
    sx, sy = CARD_W - 52, y0 + INPUT_H / 2                        # send button: blue circle + paper plane
    press = 1 - 0.16 * math.sin(math.pi * prog(t, (SEND - 0.06, SEND + 0.10)))
    c.save()
    c.translate(sx, sy)
    c.scale(press, press)
    c.translate(-sx, -sy)
    c.drawCircle(sx, sy, 27, paint(TG_SEND))
    plane = skia.Path()
    plane.moveTo(sx - 12, sy - 11)
    plane.lineTo(sx + 14, sy)
    plane.lineTo(sx - 12, sy + 11)
    plane.lineTo(sx - 8, sy)
    plane.close()
    c.drawPath(plane, paint(WHITE))
    c.restore()


def draw_card(c, t):
    k = prog(t, CARD_IN)
    if k <= 0:
        return
    e = ease_out_back(k, 1.25)
    cx = lerp(-CARD_W / 2 - 400, CARD_C[0], e)
    rot = -6 * (1 - ease_out_cubic(k))
    thump = 1 + 0.03 * math.sin(math.pi * prog(t, (ONLINE, ONLINE + 0.24)))
    c.save()
    c.translate(cx, CARD_C[1])
    c.rotate(rot)
    c.scale(thump, thump)
    c.translate(-CARD_W / 2, -CARD_H / 2)
    card = rrect(0, 0, CARD_W, CARD_H, 40)
    c.save()
    c.translate(0, 24)
    c.drawRRect(card, shadow_paint(0.36, 34, (8, 30, 70)))
    c.restore()
    c.save()
    c.clipRRect(card, skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeWH(CARD_W, CARD_H), paint(WHITE))
    c.drawRect(skia.Rect.MakeXYWH(0, HEAD_H, CARD_W, CARD_H - HEAD_H - INPUT_H), paint(CHAT_BG))
    draw_header(c, t)
    # message stack: "/start" sits at the bottom, then moves up when the typing bubble arrives under it
    up = ease_in_out_cubic(prog(t, (TYPING, TYPING + 0.16)))
    draw_out_bubble(c, t, STACK_BOTTOM - up * (BUB_H + BUB_GAP))
    draw_in_bubble(c, t)
    draw_input(c, t)
    c.restore()
    c.restore()


def draw_broll(c, t):
    z = CAM_Z0 * (1 + CAM_PUSH * t)
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(z, z)
    c.translate(-W / 2, -H / 2)
    c.drawImage(BG, BG_X, BG_Y, CUBIC)
    draw_card(c, t)
    c.restore()


# ---------------------------------------------------------------- B03 · the on/off switch
SW_C = (1660.0, 330.0)               # over the blue-grey brick, right of the head
SW_W, SW_H = 250.0, 144.0


def draw_switch(c, t):
    if t < TOGGLE_IN or t >= TOGGLE_OUT[1]:
        return
    s = lerp(0.3, 1.0, ease_out_back((t - TOGGLE_IN) / 0.22, 2.4)) * (1 - ease_in_cubic(prog(t, TOGGLE_OUT)))
    a = smooth((t - TOGGLE_IN) / 0.06)
    on = ease_in_out_cubic(prog(t, (TOGGLE_ON, TOGGLE_ON + 0.16))) - ease_in_out_cubic(prog(t, (TOGGLE_OFF, TOGGLE_OFF + 0.16)))
    moving = math.sin(math.pi * prog(t, (TOGGLE_ON, TOGGLE_ON + 0.16))) + math.sin(math.pi * prog(t, (TOGGLE_OFF, TOGGLE_OFF + 0.16)))
    cy = SW_C[1] + bob(t, 6, 1.8)

    def body():
        c.save()
        c.translate(SW_C[0], cy)
        c.scale(s, s)
        track = rrect(-SW_W / 2, -SW_H / 2, SW_W, SW_H, SW_H / 2)
        c.save()
        c.translate(0, 10)
        c.drawRRect(track, shadow_paint(0.30, 16))
        c.restore()
        c.drawRRect(track, paint(lerp3(SWITCH_OFF, GREEN, on)))
        r = SW_H / 2 - 10
        kw = 2 * r * (1 + 0.22 * moving)                          # the knob stretches while it slides (iOS)
        travel = SW_W / 2 - 10 - kw / 2
        kx = lerp(-travel, travel, on)
        knob = rrect(kx - kw / 2, -r, kw, 2 * r, r)
        c.save()
        c.translate(0, 5)
        c.drawRRect(knob, shadow_paint(0.28, 8))
        c.restore()
        c.drawRRect(knob, paint(WHITE))
        c.restore()
    with_alpha(c, a, body)


# ---------------------------------------------------------------- B04 · "?" -> brain, "Bu botning xotirasi"
Q_C = (1660.0, 330.0)
BRAIN_C, BRAIN_H = (1605.0, 335.0), 420.0     # 601x536 art -> 471x420, x 1370-1840, y 125-545
TXT_X, TXT_BASE1, TXT_BASE2 = 110.0, 255.0, 400.0
TXT_DRIFT = 8.0                                # px/s to the right


def draw_question(c, t):
    if t < Q_POP or t >= BRAIN_POP + 0.12:
        return
    s, rot, a = pop_state(t, Q_POP, dur=0.24, rot0=20, s0=0.3, back=2.6)
    rot += 6 * math.sin(2 * math.pi * (t - Q_POP - 0.24) / 0.4) * math.exp(-max(0.0, t - Q_POP - 0.24) / 0.25) \
        if t > Q_POP + 0.24 else 0
    out = prog(t, (BRAIN_POP, BRAIN_POP + 0.12))
    s *= 1 - ease_in_cubic(out)
    rot += 90 * ease_in_cubic(out)
    if s <= 0.01:
        return
    tw = F_Q.measureText("?")
    cy = Q_C[1] + bob(t, 5, 1.7)

    def body():
        c.save()
        c.translate(Q_C[0], cy)
        c.rotate(rot)
        c.scale(s, s)
        shadowed_string(c, "?", -tw / 2, 135, F_Q, sh=0.40, sh_blur=16, sh_dy=8)
        c.restore()
    with_alpha(c, a, body)


def draw_brain(c, t):
    st = pop_state(t, BRAIN_POP, dur=0.28, rot0=15, s0=0.3, back=2.6)
    if st is None:
        return
    s, rot, a = st
    s *= 1 + 0.015 * math.sin(2 * math.pi * (t - BRAIN_POP) / 2.2)
    draw_sprite(c, IMG_BRAIN, BRAIN_C[0], BRAIN_C[1] + bob(t - BRAIN_POP, 6, 2.0), BRAIN_H, (s, rot, a), shadow=0.38)


def blur_word(c, t, t0, s, x, y, f, dur=0.20):
    """word blur-in: opacity 0->1, blur 12->0, scale 1.04->1 about its left baseline"""
    if t < t0:
        return
    k = ease_out_cubic((t - t0) / dur)
    c.save()
    c.translate(x, y)
    sc = lerp(1.04, 1.0, k)
    c.scale(sc, sc)
    shadowed_string(c, s, 0, 0, f, alpha=smooth((t - t0) / dur), blur=12 * (1 - k), sh_blur=12, sh_dy=5)
    c.restore()


def draw_words(c, t):
    if t < WORDS[0][1] or t >= TEXT_OUT[1]:
        return
    out = ease_in_cubic(prog(t, TEXT_OUT))

    def body():
        c.save()
        c.translate(TXT_DRIFT * (t - WORDS[0][1]), 40 * out)
        x = TXT_X
        for w, t0 in WORDS:
            blur_word(c, t, t0, w, x, TXT_BASE1, F_WORD1)
            x += F_WORD1.measureText(w + " ")
        blur_word(c, t, XOT_T, "xotirasi", TXT_X - 4, TXT_BASE2, F_WORD2, dur=0.24)
        k = ease_in_out_cubic(prog(t, UNDERLINE))
        if k > 0:
            x0, x1, y = TXT_X + 2, TXT_X + F_WORD2.measureText("xotirasi") - 6, TXT_BASE2 + 34
            line = skia.Path()
            line.moveTo(x0, y)
            line.quadTo((x0 + x1) / 2, y + 7, lerp(x0, x1, k), y - 2 * k)
            c.save()
            c.translate(0, 4)
            c.drawPath(line, paint((0, 0, 0), 0.30, Style=skia.Paint.kStroke_Style, StrokeWidth=13,
                                   StrokeCap=skia.Paint.kRound_Cap, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5)))
            c.restore()
            c.drawPath(line, stroke(ORANGE, 13))
        c.restore()
    with_alpha(c, 1 - out, body)


# ---------------------------------------------------------------- B05 · Telegram senders
TG_C, TG_H = (150.0, 165.0), 130.0
ROW_Y = (318.0, 462.0, 606.0)
PERSON_X, PERSON_H = 150.0, 132.0
ROW_BUB_X, ROW_BUB_H = 236.0, 90.0
ROW_MSGS = ("Salom, bormisiz?", "Assalomu alaykum!", "Narxi qancha??")
ROW_TIMES = ("21:05", "21:05", "21:06")


def draw_row(c, t, i):
    t0 = ROW_T[i]
    y = ROW_Y[i] + bob(t, 3, 1.9, i * 0.3)
    draw_sprite(c, IMG_PEOPLE[i], PERSON_X, y, PERSON_H, pop_state(t, t0, dur=0.22, rot0=-15 if i % 2 else 15, s0=0.3, back=2.6),
                shadow=0.30)
    st = pop_scale(t, t0 + 0.06)
    if st is None:
        return
    s, a = st
    msg, tm = ROW_MSGS[i], ROW_TIMES[i]
    w = 28 + F_ROW.measureText(msg) + 18 + F_ROW_META.measureText(tm) + 22
    x0, y0 = ROW_BUB_X, y - ROW_BUB_H / 2
    bottom = y0 + ROW_BUB_H

    def body():
        c.save()
        c.translate(x0, bottom)
        c.scale(s, s)
        c.translate(-x0, -bottom)
        path = bubble_path(x0, y0, w, ROW_BUB_H, False)
        c.save()
        c.translate(0, 6)
        c.drawPath(path, shadow_paint(0.30, 10))
        c.restore()
        c.drawPath(path, paint(WHITE))
        c.drawString(msg, x0 + 28, y0 + 59, F_ROW, paint(INK))
        c.drawString(tm, x0 + w - 22 - F_ROW_META.measureText(tm), y0 + 69, F_ROW_META, paint(IN_META))
        c.restore()
    with_alpha(c, a, body)


def draw_b05(c, t):
    draw_sprite(c, IMG_TG, TG_C[0], TG_C[1] + bob(t, 4, 1.8), TG_H, pop_state(t, TG_POP, dur=0.24, rot0=-20, s0=0.3, back=2.6),
                shadow=0.25)
    for i in range(3):
        draw_row(c, t, i)


# ---------------------------------------------------------------- frame
# scenes: (start, end, kind); "raw" frames pass through untouched
SCENES = [(0.0, PUSH_OUT[1], "broll"), (PUSH_OUT[1], TOGGLE_IN, "raw"), (TOGGLE_IN, END + 1, "face")]


def scene_of(t):
    for a, b, kind in SCENES:
        if t < b - 1e-6:
            return a, b, kind
    return SCENES[-1]


def compose(frame, t, out, kind):
    surf = skia.Surface(out)
    c = surf.getCanvas()
    vid = skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    if kind == "broll":
        k = ease_in_out_cubic(prog(t, PUSH_OUT))
        if k <= 0:
            draw_broll(c, t)
            return out
        # push (as 1.1b): the B-roll slides off to the left while the footage slides in from the right
        c.save()
        c.translate(-W * k, 0)
        draw_broll(c, t)
        c.restore()
        c.drawImage(vid, W * (1 - k), 0)
        return out
    c.drawImage(vid, 0, 0)
    draw_switch(c, t)
    draw_question(c, t)
    draw_brain(c, t)
    draw_words(c, t)
    draw_b05(c, t)
    return out


MOVES = [  # (start, end, samples): windows where something moves fast enough to need motion blur
    (CARD_IN[0], CARD_IN[1] + 0.04, 12), (ONLINE, ONLINE + 0.26, 6), (START_MSG, START_MSG + 0.2, 6),
    (TYPING, TYPING + 0.2, 6), (REPLY, REPLY + 0.24, 6), (PUSH_OUT[0], PUSH_OUT[1], 16),
    (TOGGLE_IN, TOGGLE_IN + 0.24, 8), (TOGGLE_ON, TOGGLE_ON + 0.18, 8), (TOGGLE_OFF, TOGGLE_OFF + 0.18, 8), (*TOGGLE_OUT, 8),
    (Q_POP, Q_POP + 0.28, 8), (WORDS[0][1], WORDS[0][1] + 0.2, 6), (WORDS[1][1], WORDS[1][1] + 0.2, 6),
    (BRAIN_POP, BRAIN_POP + 0.32, 10), (*UNDERLINE, 6), (*TEXT_OUT, 8),
    (TG_POP, TG_POP + 0.26, 8), (ROW_T[0], ROW_T[-1] + 0.28, 8),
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
    return min(round(t * FPS), NFRAMES - 1) / FPS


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
        enc.stdin.write(raw if scene_of(t)[2] == "raw" else render_frame(frame, t, out).tobytes())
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
        print(dict(END=END, PUSH_OUT=PUSH_OUT, TOGGLE_IN=TOGGLE_IN, scenes=SCENES,
                   start_w=msg_width(MSG_START), reply_w=msg_width(MSG_REPLY),
                   xot_w=F_WORD2.measureText("xotirasi"), line1_w=F_WORD1.measureText("Bu botning"),
                   rows=[(m, round(ROW_BUB_X + 28 + F_ROW.measureText(m) + 18 + F_ROW_META.measureText("21:05") + 22)) for m in ROW_MSGS]))
