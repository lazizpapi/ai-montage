"""cl6 montage (sources/clauds/cl6.mp4, 6.27 s, 3840x2160 29.97 fps): project 1, all on green paper.

"Birinchi proyektim bu sunʼiy intellektni aqlini tekshirib koʻrish uchun quiz testlarni ishlaydigan Telegramda
 extension yaratdim."

The whole clip is B-roll (the footage is never seen). One chain builds left to right and holds to the end:
  "1-proyekt" top left  ·  Jev AI icon  →  robotic brain + IQ gauge  →  quiz card (Telegram quiz poll look)
P01   0.04-0.70  "1" pops top left on "Birinchi", "-proyekt" wipes in on "proyektim".
P02   1.14-1.90  the Jev icon twist-pops on the left ("sunʼiy intellektni"); the first arrow draws on to the right.
P03   1.92-2.95  the brain twist-pops in the middle on "aqlini"; the IQ gauge pops under it and its needle swings
                 up to the green on "tekshirib koʻrish".
P04   2.98-end   the second arrow draws on ("uchun"); the quiz card pops on the right on "quiz", its options on
                 "testlarni"; the right answer is picked and turns green on "ishlaydigan"; the Telegram logo pops
                 on the card's corner on "Telegramda". Holds to the last frame.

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
SRC = f"{ROOT}/sources/clauds/cl6.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 3840, 2160
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 188
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds)
# words (MMS_FA): Birinchi 0.04–0.28 · proyektim 0.30–0.70 · bu 0.76 · sunʼiy 1.14 · intellektni 1.36–1.82 ·
#        aqlini 1.92–2.27 · tekshirib 2.33 · koʻrish 2.71–2.93 · uchun 2.95–3.15 · quiz 3.47 · testlarni 3.73–4.11 ·
#        ishlaydigan 4.17–4.67 · Telegramda 4.75–5.23 · extension 5.27 · yaratdim 5.73–6.07
NUM_POP = 0.04                   # "1" on "Birinchi"
WORD_IN = (0.30, 0.62)           # "-proyekt" on "proyektim"
JEV_POP = 1.14                   # "sunʼiy intellektni"
ARROW1 = (1.52, 1.86)            # draws on towards the brain
BRAIN_POP = 1.90                 # "aqlini"
GAUGE_POP = 2.08
NEEDLE = (2.33, 2.85)            # "tekshirib koʻrish": the needle swings up
ARROW2 = (2.98, 3.32)            # "uchun"
CARD_POP = 3.40                  # "quiz"
OPT_POP = [3.62, 3.76, 3.90]     # "testlarni"
PICK = 4.20                      # "ishlaydigan": the answer is picked
REVEAL = 4.38                    # ... and turns green
TG_POP = 4.76                    # "Telegramda"

# sounds (sfx.py): (time, kind, peak dB, pan -1..1)
SFX = [
    (NUM_POP + 0.05, "pop", -29, -0.7),
    (JEV_POP + 0.06, "pop", -27, -0.6),
    (BRAIN_POP + 0.06, "pop", -27, 0.0),
    (CARD_POP + 0.06, "pop", -27, 0.6),
    (REVEAL + 0.02, "tick", -30, 0.6),
    (TG_POP + 0.06, "pop", -30, 0.7),
]

# ---------------------------------------------------------------- look
WHITE = (255, 255, 255)
YELLOW = (255, 212, 59)          # #ffd43b, as cl1/cl3: accents, arrows
INK = (31, 35, 40)
GREY = (139, 147, 156)
ROW_BG = (238, 241, 244)
RADIO = (184, 192, 200)
BLUE = (51, 144, 236)            # Telegram's accent blue
GREEN = (61, 174, 91)
SEG = [(229, 83, 75), YELLOW, (76, 194, 106)]   # gauge: red, yellow, green thirds

# label, top left
LABEL_X, LABEL_BASE, LABEL_SIZE = 230.0, 380.0, 230.0
NUM_TXT, WORD_TXT = "1", "-proyekt"
# the chain
CHAIN_Y = 1170.0
JEV_C, JEV_SIZE = (560.0, CHAIN_Y), 640.0
CARD_W, CARD_H, CARD_R = 860.0, 900.0, 56.0
CARD_X = 3620.0 - CARD_W         # right edge at 3620
CARD_Y = CHAIN_Y - CARD_H / 2
BRAIN_H = 600.0
BRAIN_W = BRAIN_H * 603 / 538
BRAIN_C = (((JEV_C[0] + JEV_SIZE / 2) + CARD_X) / 2, 1000.0)   # half way between the Jev icon and the card
GAUGE_C, GAUGE_R, GAUGE_STROKE = (BRAIN_C[0], 1585.0), 200.0, 46.0
IQ_SIZE, IQ_BASE = 140.0, 1585.0 + 185.0
ARROW_Y = 1090.0
ARROW1_TAIL, ARROW1_TIP = (JEV_C[0] + JEV_SIZE / 2 + 40, ARROW_Y), (BRAIN_C[0] - BRAIN_W / 2 - 30, ARROW_Y)
ARROW2_TAIL, ARROW2_TIP = (BRAIN_C[0] + BRAIN_W / 2 + 30, ARROW_Y), (CARD_X - 40, ARROW_Y)
# quiz card contents (card px)
PAD = 64.0
Q_TXT, Q_SIZE, Q_BASE = "2 + 2 × 2 = ?", 104.0, 150.0
SUB_TXT, SUB_SIZE, SUB_BASE = "Quiz", 58.0, 236.0
OPTS = ["8", "6", "4"]
RIGHT = 1
ROW_Y0, ROW_H, ROW_GAP, ROW_R = 300.0, 160.0, 28.0, 48.0
OPT_SIZE = 88.0
TG_SIZE = 220.0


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


def mix(a, b, k):
    return tuple(lerp(a[i], b[i], k) for i in range(3))


def paint(rgb, alpha=1.0, **kw):
    return skia.Paint(AntiAlias=True, Color4f=skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, alpha), **kw)


def shadow_paint(alpha, blur, rgb=(0, 0, 0)):
    return paint(rgb, alpha, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


TF = {
    "U900": skia.Typeface.MakeFromFile(f"{SP}/fonts/Urbanist-900.ttf"),
    "RB": skia.Typeface.MakeFromFile(f"{SP}/fonts/Roboto-Bold.ttf"),
    "RM": skia.Typeface.MakeFromFile(f"{SP}/fonts/Roboto-Medium.ttf"),
    "RR": skia.Typeface.MakeFromFile(f"{SP}/fonts/Roboto-Regular.ttf"),
}


def font(name, size):
    f = skia.Font(TF[name], size)
    f.setSubpixel(True)
    f.setHinting(skia.FontHinting.kNone)
    f.setLinearMetrics(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


F_LABEL = font("U900", LABEL_SIZE)
F_IQ = font("U900", IQ_SIZE)
F_Q = font("RB", Q_SIZE)
F_SUB = font("RR", SUB_SIZE)
F_OPT = font("RM", OPT_SIZE)

SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())


def to_skia(arr):
    arr = np.ascontiguousarray(arr)
    return skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)


def load(name):
    return to_skia(np.array(Image.open(f"{SP}/assets/{name}").convert("RGBA"))).withDefaultMipmaps()


BG = load("bg_paper.png")                  # 4224x2376, centred
BG_X, BG_Y = (W - BG.width()) / 2, (H - BG.height()) / 2
IMG_ARROW = load("arrow.png")
IMG_JEV = load("jev.png")
IMG_BRAIN = load("brain.png")
IMG_TG = load("telegram.png")
ARROW_TAIL_SRC, ARROW_TIP_SRC = (292.0, 5.0), (2.0, 250.0)   # in arrow.png px (as cl1)


# ---------------------------------------------------------------- pieces
def pop_scale(t, t0, dur=0.34, s0=0.35, back=2.2):
    u = (t - t0) / dur
    return s0 + (1 - s0) * ease_out_back(u, back), smooth(u / 0.25)


def draw_label(c, t):
    """"1" pops (yellow), then "-proyekt" wipes in beside it (white)"""
    if t < NUM_POP:
        return
    nw = F_LABEL.measureText(NUM_TXT)
    cap = F_LABEL.getMetrics().fCapHeight
    s, a = pop_scale(t, NUM_POP, 0.32, 0.3, 2.4)
    c.save()
    c.translate(LABEL_X + nw / 2, LABEL_BASE - cap / 2)
    c.scale(s, s)
    c.drawString(NUM_TXT, -nw / 2, cap / 2 + 10, F_LABEL, shadow_paint(0.28 * a, 14))
    c.drawString(NUM_TXT, -nw / 2, cap / 2, F_LABEL, paint(YELLOW, a))
    c.restore()
    k = ease_out_cubic(prog(t, WORD_IN))
    if k <= 0:
        return
    x0 = LABEL_X + nw + 6
    ww = F_LABEL.measureText(WORD_TXT)
    rise = 26 * (1 - k)
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(x0 - 10, LABEL_BASE - LABEL_SIZE * 1.1, x0 + (ww + 40) * k, LABEL_BASE + 60))
    c.drawString(WORD_TXT, x0, LABEL_BASE + rise + 10, F_LABEL, shadow_paint(0.28 * k, 14))
    c.drawString(WORD_TXT, x0, LABEL_BASE + rise, F_LABEL, paint(WHITE, smooth(k * 1.6)))
    c.restore()


def draw_arrow(c, t, span, tail, tip):
    """arrow.png placed so its tail and tip land on these points (it arcs upwards), drawn on from the tail"""
    k = ease_in_out_cubic(prog(t, span))
    if k <= 0:
        return
    vx, vy = tip[0] - tail[0], tip[1] - tail[1]
    sx, sy = ARROW_TIP_SRC[0] - ARROW_TAIL_SRC[0], ARROW_TIP_SRC[1] - ARROW_TAIL_SRC[1]
    s = math.hypot(vx, vy) / math.hypot(sx, sy)
    rot = math.degrees(math.atan2(vy, vx) - math.atan2(sy, sx))
    c.save()
    if k < 1:
        # draw-on: a half-plane that sweeps from the tail to the tip
        L = math.hypot(vx, vy)
        ux, uy = vx / L, vy / L
        reach = (L + 60) * k
        cxp, cyp = tail[0] + ux * reach, tail[1] + uy * reach
        nxp, nyp = -uy, ux
        big = 3000
        clip = skia.Path()
        clip.moveTo(tail[0] - ux * 400 + nxp * big, tail[1] - uy * 400 + nyp * big)
        clip.lineTo(cxp + nxp * big, cyp + nyp * big)
        clip.lineTo(cxp - nxp * big, cyp - nyp * big)
        clip.lineTo(tail[0] - ux * 400 - nxp * big, tail[1] - uy * 400 - nyp * big)
        clip.close()
        c.clipPath(clip, skia.ClipOp.kIntersect, True)
    c.translate(*tail)
    c.rotate(rot)
    c.scale(s, s)
    c.translate(-ARROW_TAIL_SRC[0], -ARROW_TAIL_SRC[1])
    p = skia.Paint(AntiAlias=True)
    p.setImageFilter(skia.ImageFilters.DropShadow(0, 4 / s, 5 / s, 5 / s, skia.Color4f(0, 0, 0, 0.22)))
    c.drawImage(IMG_ARROW, 0, 0, SMP, p)
    c.restore()


def draw_pop_image(c, img, t, t0, center, w, h, bob_amp=7.0, tilt=-16.0, bob_phase=0.0):
    """twist-pop (as cl1's Jev icon) then a slow bob"""
    if t < t0:
        return
    u = (t - t0) / 0.34
    s = 0.35 + 0.65 * ease_out_back(u, 2.2)
    rot = tilt * (1 - ease_out_cubic(u))
    a = smooth(u / 0.25)
    bob = bob_amp * math.sin(2 * math.pi * (t - t0) / 2.2 + bob_phase)
    c.save()
    c.translate(center[0], center[1] + bob)
    c.rotate(rot)
    c.scale(s, s)
    p = skia.Paint(AntiAlias=True, Alphaf=a)
    sz = max(w, h)
    p.setImageFilter(skia.ImageFilters.DropShadow(0, sz * 0.03, sz * 0.04, sz * 0.04, skia.Color4f(0, 0, 0, 0.30)))
    c.drawImageRect(img, skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), CUBIC, p)
    c.restore()


def needle_value(t):
    """0 = far left (low), 1 = far right (high). Swings up past the green mark, then settles with a small wobble"""
    if t < NEEDLE[1]:
        return 0.97 * ease_in_out_cubic(prog(t, NEEDLE))
    d = t - NEEDLE[1]
    return 0.92 + 0.05 * math.exp(-d / 0.15) * math.cos(2 * math.pi * d / 0.3) + 0.006 * math.sin(2 * math.pi * d / 0.9)


def draw_gauge(c, t):
    if t < GAUGE_POP:
        return
    s, a = pop_scale(t, GAUGE_POP, 0.30, 0.4, 2.0)
    cx, cy = GAUGE_C
    R = GAUGE_R
    v = needle_value(t)
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    if a < 0.998:
        c.saveLayer(None, skia.Paint(Alphaf=a))
    oval = skia.Rect.MakeLTRB(-R, -R, R, R)
    # soft shadow + dark track
    track = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=GAUGE_STROKE,
                       StrokeCap=skia.Paint.kButt_Cap, Color4f=skia.Color4f(0, 0, 0, 0.22))
    sh = skia.Paint(track)
    sh.setColor4f(skia.Color4f(0, 0, 0, 0.18))
    sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
    c.save()
    c.translate(0, 8)
    c.drawArc(oval, 180, 180, False, sh)
    c.restore()
    c.drawArc(oval, 180, 180, False, track)
    # the coloured thirds, filled up to the needle
    for i, rgb in enumerate(SEG):
        a0, a1 = i / 3, min((i + 1) / 3, v)
        if a1 <= a0:
            break
        segp = paint(rgb, Style=skia.Paint.kStroke_Style, StrokeWidth=GAUGE_STROKE, StrokeCap=skia.Paint.kButt_Cap)
        c.drawArc(oval, 180 + 180 * a0, 180 * (a1 - a0) + 0.4, False, segp)
    # needle
    ang = math.radians(180 + 180 * v)
    ux, uy = math.cos(ang), math.sin(ang)
    L, bw = R - 34, 15
    nd = skia.Path()
    nd.moveTo(ux * L, uy * L)
    nd.lineTo(-uy * bw, ux * bw)
    nd.lineTo(-ux * 26, -uy * 26)
    nd.lineTo(uy * bw, -ux * bw)
    nd.close()
    c.save()
    c.translate(0, 6)
    c.drawPath(nd, shadow_paint(0.25, 6))
    c.restore()
    c.drawPath(nd, paint(INK))
    c.drawCircle(0, 0, 32, paint(INK))
    c.drawCircle(0, 0, 11, paint(WHITE))
    # "IQ" under the hub
    tw = F_IQ.measureText("IQ")
    base = IQ_BASE - cy
    c.drawString("IQ", -tw / 2, base + 10, F_IQ, shadow_paint(0.28, 12))
    c.drawString("IQ", -tw / 2, base, F_IQ, paint(WHITE))
    if a < 0.998:
        c.restore()
    c.restore()


def draw_check(c, cx, cy, r, k, rgb=WHITE):
    """a ✓ drawn on as k goes 0 -> 1"""
    if k <= 0:
        return
    pts = [(-0.42 * r, 0.02 * r), (-0.12 * r, 0.32 * r), (0.45 * r, -0.30 * r)]
    l1 = math.dist(pts[0], pts[1])
    l2 = math.dist(pts[1], pts[2])
    d = (l1 + l2) * k
    p = skia.Path()
    p.moveTo(cx + pts[0][0], cy + pts[0][1])
    if d <= l1:
        f = d / l1
        p.lineTo(cx + lerp(pts[0][0], pts[1][0], f), cy + lerp(pts[0][1], pts[1][1], f))
    else:
        f = (d - l1) / l2
        p.lineTo(cx + pts[1][0], cy + pts[1][1])
        p.lineTo(cx + lerp(pts[1][0], pts[2][0], f), cy + lerp(pts[1][1], pts[2][1], f))
    c.drawPath(p, paint(rgb, Style=skia.Paint.kStroke_Style, StrokeWidth=r * 0.24,
                        StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))


def draw_card(c, t):
    if t < CARD_POP:
        return
    u = (t - CARD_POP) / 0.34
    s = 0.55 + 0.45 * ease_out_back(u, 1.9)
    a = smooth(u / 0.22)
    rise = 80 * (1 - ease_out_cubic(u))
    bob = 6 * math.sin(2 * math.pi * (t - CARD_POP) / 2.4 + 1.3)
    x, y = CARD_X, CARD_Y + rise + bob
    cx, cy = x + CARD_W / 2, y + CARD_H / 2
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.translate(-cx, -cy)
    if a < 0.998:
        c.saveLayer(None, skia.Paint(Alphaf=a))
    c.drawRRect(rrect(x, y + 26, CARD_W, CARD_H, CARD_R), shadow_paint(0.32, 36))
    c.drawRRect(rrect(x, y, CARD_W, CARD_H, CARD_R), paint(WHITE))
    c.drawString(Q_TXT, x + PAD, y + Q_BASE, F_Q, paint(INK))
    c.drawString(SUB_TXT, x + PAD, y + SUB_BASE, F_SUB, paint(GREY))
    cap = F_OPT.getMetrics().fCapHeight
    k_pick = smooth(prog(t, (PICK, PICK + 0.12)))
    k_rev = ease_in_out_cubic(prog(t, (REVEAL, REVEAL + 0.30)))
    for i, txt in enumerate(OPTS):
        t0 = OPT_POP[i]
        if t < t0:
            continue
        uo = (t - t0) / 0.26
        so = 0.7 + 0.3 * ease_out_back(uo, 2.0)
        ao = smooth(uo / 0.3)
        slide = 50 * (1 - ease_out_cubic(uo))
        rx, ry = x + PAD + slide, y + ROW_Y0 + i * (ROW_H + ROW_GAP)
        rw = CARD_W - 2 * PAD
        right = i == RIGHT
        dim = 1 - 0.55 * k_rev if not right else 1.0
        press = 1 - 0.035 * math.sin(math.pi * prog(t, (PICK, PICK + 0.16))) if right else 1.0
        rcx, rcy = rx + rw / 2, ry + ROW_H / 2
        c.save()
        c.translate(rcx, rcy)
        c.scale(so * press, so * press)
        c.translate(-rcx, -rcy)
        c.saveLayer(None, skia.Paint(Alphaf=ao * dim))
        c.drawRRect(rrect(rx, ry, rw, ROW_H, ROW_R), paint(ROW_BG))
        # radio: empty ring -> blue dot (pick) -> white disc with a green ✓ (reveal)
        ox, oy, orr = rx + 76, ry + ROW_H / 2, 34.0
        if right and k_pick > 0:
            c.drawCircle(ox, oy, orr * (0.6 + 0.4 * k_pick), paint(BLUE))
        else:
            c.drawCircle(ox, oy, orr - 3.5, paint(RADIO, Style=skia.Paint.kStroke_Style, StrokeWidth=7))
        c.drawString(txt, rx + 150, ry + ROW_H / 2 + cap / 2, F_OPT, paint(INK))
        if right and k_rev > 0:
            # the green fills the row from the left; whatever it covers turns white
            c.save()
            c.clipRRect(rrect(rx, ry, rw, ROW_H, ROW_R), skia.ClipOp.kIntersect, True)
            c.clipRect(skia.Rect.MakeXYWH(rx, ry, rw * k_rev, ROW_H))
            c.drawRect(skia.Rect.MakeXYWH(rx, ry, rw, ROW_H), paint(GREEN))
            c.drawCircle(ox, oy, orr, paint(WHITE))
            draw_check(c, ox, oy, orr, smooth(prog(t, (REVEAL + 0.08, REVEAL + 0.30))), GREEN)
            c.drawString(txt, rx + 150, ry + ROW_H / 2 + cap / 2, F_OPT, paint(WHITE))
            c.restore()
        c.restore()
        c.restore()
    if a < 0.998:
        c.restore()
    c.restore()
    # Telegram on the card's top-right corner
    draw_pop_image(c, IMG_TG, t, TG_POP, (CARD_X + CARD_W - 30, CARD_Y - 10 + bob), TG_SIZE, TG_SIZE,
                   bob_amp=0.0, tilt=18.0)


def draw_broll(c, t):
    c.drawImage(BG, BG_X, BG_Y, CUBIC)
    draw_label(c, t)
    draw_arrow(c, t, ARROW1, ARROW1_TAIL, ARROW1_TIP)
    draw_arrow(c, t, ARROW2, ARROW2_TAIL, ARROW2_TIP)
    draw_pop_image(c, IMG_JEV, t, JEV_POP, JEV_C, JEV_SIZE, JEV_SIZE)
    draw_gauge(c, t)
    draw_pop_image(c, IMG_BRAIN, t, BRAIN_POP, BRAIN_C, BRAIN_W, BRAIN_H, bob_amp=8.0, tilt=12.0, bob_phase=2.0)
    draw_card(c, t)


# ---------------------------------------------------------------- frame
def compose(t, out):
    surf = skia.Surface(out)
    c = surf.getCanvas()
    draw_broll(c, t)
    return out


MOVES = [  # (start, end, samples): windows where something moves fast enough to need motion blur
    (NUM_POP, NUM_POP + 0.34, 8), (JEV_POP, JEV_POP + 0.36, 10), (BRAIN_POP, BRAIN_POP + 0.36, 10),
    (GAUGE_POP, GAUGE_POP + 0.32, 8), (NEEDLE[0], NEEDLE[1] + 0.3, 8), (CARD_POP, CARD_POP + 0.36, 10),
    *[(t0, t0 + 0.28, 6) for t0 in OPT_POP], (TG_POP, TG_POP + 0.36, 8),
]
SHUTTER = 0.5


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b:
            n = max(n, k)
    return n


def render_frame(t, out):
    """the footage is never visible: every frame is the paper scene"""
    n = blur_samples(t)
    if n == 1:
        return compose(t, out)
    acc = np.zeros(out.shape, np.float32)
    for k in range(n):
        ts = t + ((k + 0.5) / n - 0.5) * SHUTTER / FPS
        acc += compose(clamp(ts, 0.0, END - 1e-4), out)
    out[:] = np.round(acc / n).astype(np.uint8)
    return out


# ---------------------------------------------------------------- io
def snap(t):
    return min(round(t * FPS), NFRAMES - 1) / FPS


def new_frame():
    return np.zeros((H, W, 4), np.uint8)


def preview(times, scale=0.2, name="sheet"):
    tiles = []
    for t in times:
        t = snap(t)
        out = render_frame(t, new_frame())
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
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
         "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    out = new_frame()
    for i in range(NFRAMES):
        enc.stdin.write(render_frame(i / FPS, out).tobytes())
        if (i + 1) % 30 == 0:
            print(f"  frame {i + 1}  t={(i + 1) / FPS:.2f}", flush=True)
    enc.stdin.close()
    enc.wait()
    print("frames", NFRAMES, "->", out_path)


if __name__ == "__main__":
    os.makedirs(f"{SP}/prev", exist_ok=True)
    if sys.argv[1] == "preview":
        preview([float(x) for x in sys.argv[2:]])
    elif sys.argv[1] == "still":
        t = snap(float(sys.argv[2]))
        Image.fromarray(render_frame(t, new_frame())[..., :3]).save(f"{SP}/prev/still_{t:.2f}.png")
        print(f"{SP}/prev/still_{t:.2f}.png")
    elif sys.argv[1] == "full":
        full(sys.argv[2])
    elif sys.argv[1] == "info":
        print(dict(END=END, brain_c=BRAIN_C, brain_wh=(round(BRAIN_W), BRAIN_H),
                   arrow1=(ARROW1_TAIL, ARROW1_TIP), arrow2=(ARROW2_TAIL, ARROW2_TIP),
                   card=(CARD_X, CARD_Y, CARD_W, CARD_H), label_w=F_LABEL.measureText(NUM_TXT + WORD_TXT),
                   q_w=F_Q.measureText(Q_TXT)))
