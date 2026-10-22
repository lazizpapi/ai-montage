"""cl7.1 montage (sources/clauds/cl7.1.mp4, 8.21 s, 3840x2160 29.97 fps): the model slot reels.

"Oʻzi avtomatik tarzda modellarni list qiladi. Misol uchun bizda Haiku bor, Sonnet, Opus bor va unga berib koʻradi,
 qaysi biri bunga yaxshi javob bera oladi."  (It lists the models by itself: e.g. Haiku, Sonnet, Opus; it tries them
 and sees which one answers this best.)

S01   0.00-1.06  footage, untouched.
S02   1.06-1.50  green paper slides up over the frame ("modellarni").
S03   1.44-4.80  three slot-machine reels pop in a stacked column in the middle and spin (model names, vertical
                 motion blur, drum shading). Each one slows down and lands on its name as he says it: Haiku, Sonnet,
                 Opus. Once settled, the drum look fades and a clean list of three is left.
S04   4.95-6.30  the list glides right; the Jev icon twist-pops on the left; three yellow arrows draw on from Jev to
                 the three models ("unga berib koʻradi").
S05   6.48-end   a yellow selector hops row to row on "qaysi biri bunga", slowing, and lands on Opus on "yaxshi": the
                 row fills green with a ✓, the other rows and arrows dim. Holds to the last frame.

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
SRC = f"{ROOT}/sources/clauds/cl7.1.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 3840, 2160
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 246
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds)
# words (MMS_FA): Oʻzi 0.10 · avtomatik 0.34 · tarzda 0.82 · modellarni 1.18–1.68 · list 1.76 · qiladi 2.00–2.26 ·
#        Misol 2.52 · uchun 2.74 · bizda 2.87 · Haiku 3.15–3.47 · bor 3.55 · Sonnet 3.99–4.29 · Opus 4.43–4.69 ·
#        bor 4.93–5.25 · va 5.57 · unga 5.75 · berib 5.97 · koʻradi 6.19–6.45 · qaysi 6.49 · biri 6.77 · bunga 6.93 ·
#        yaxshi 7.17–7.37 · javob 7.39 · bera 7.57 · oladi 7.77–7.99
PAPER = (1.06, 1.50)                 # green paper slides up ("modellarni")
REEL_POP = [1.44, 1.54, 1.64]        # each window pops in and its reel spins up
LAND = [3.15, 3.99, 4.43]            # the name first reaches the centre line: "Haiku", "Sonnet", "Opus"
GLIDE = (4.95, 5.45)                 # the list glides right to make room for Jev
JEV_POP = 5.30
ARROWS = [(5.74, 6.04), (5.86, 6.16), (5.98, 6.28)]   # "unga berib koʻradi": one arrow per model
HOPS = [6.50, 6.62, 6.74, 6.87, 7.00, 7.17]          # "qaysi biri bunga": the selector hops, slowing down
PICK = HOPS[-1]                      # "yaxshi": the last hop is the pick
CAM_PUSH = 0.008                     # slow push on the paper, per second

# sounds (sfx.py): (time, kind, peak dB, pan -1..1)
SFX = [
    (PAPER[0] + 0.02, "swish", -30, 0.0),
    *[(t + 0.10, "clunk", -29, 0.1) for t in LAND],
    (JEV_POP + 0.06, "pop", -27, -0.6),
    (PICK + 0.04, "tick", -30, 0.3),
]

# ---------------------------------------------------------------- content
REEL_NAMES = ["Haiku", "GPT-5", "Gemini", "Sonnet", "DeepSeek", "Grok", "Opus", "Kimi", "Llama"]
TARGETS = ["Haiku", "Sonnet", "Opus"]   # where each reel stops, top to bottom
REEL_ROT = [0, 3, 6]                    # each reel's strip starts at a different name
CHOSEN = 2                              # the row the selector lands on (Opus)

# ---------------------------------------------------------------- look
WHITE = (255, 255, 255)
YELLOW = (255, 212, 59)          # #ffd43b, the series' accent (arrows, handwriting)
INK = (31, 35, 40)
GREEN = (61, 174, 91)

# reels
ROW_W, ROW_H, ROW_R = 1440.0, 330.0, 72.0
ROW_GAP = 72.0
ROW_PITCH = ROW_H + ROW_GAP
LIST_CY = 1080.0
LIST_X0, LIST_X1 = 1920.0, 2643.0    # list centre x: while spinning, after the glide
NAME_SIZE = 205.0
DRUM_R = 182.0                       # the drum: a name d items away sits at angle d*DRUM_STEP, y = R sin
DRUM_STEP = math.radians(52)
VMAX = 13.0                          # items / s at full spin; under 15 (half an item per frame) or it seems to spin backwards
SPIN_UP = 0.40
DECEL = 1.00                         # the slow-down; its overshoot ease is ease_out_back with BACK
BACK = 0.8
SETTLE_FADE = 0.30                   # after the reel stops, the drum look fades over this
STREAK_SHUTTER = 1.0                 # motion streak length, in frames of travel
# Jev + arrows
JEV_C, JEV_SIZE = (827.0, LIST_CY), 700.0
ARROW_TAIL_X = JEV_C[0] + JEV_SIZE / 2 + 60
ARROW_TIP_GAP = 46.0                 # tip stops this far left of the window
ARROW_TAIL_DY = [-90.0, 0.0, 90.0]
ARROW_FLIP = [False, False, True]    # the bottom arrow arcs downward
# selector
SEL_PAD, SEL_STROKE = 20.0, 18.0
DIM = 0.42                           # opacity of the rows and arrows that were not picked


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


TF = {"U900": skia.Typeface.MakeFromFile(f"{SP}/fonts/Urbanist-900.ttf")}


def font(name, size):
    f = skia.Font(TF[name], size)
    f.setSubpixel(True)
    f.setHinting(skia.FontHinting.kNone)
    f.setLinearMetrics(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


F_NAME = font("U900", NAME_SIZE)
NAME_CAP = F_NAME.getMetrics().fCapHeight
NAME_W = {n: F_NAME.measureText(n) for n in REEL_NAMES}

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
ARROW_TAIL_SRC, ARROW_TIP_SRC = (292.0, 5.0), (2.0, 250.0)   # in arrow.png px (as cl1)


# ---------------------------------------------------------------- reels
N = len(REEL_NAMES)


def strip(i):
    return REEL_NAMES[REEL_ROT[i]:] + REEL_NAMES[:REEL_ROT[i]]


def _raw_pos(i, t):
    """reel position (items) and speed (items/s) before the phase shift: spin-up, cruise, ease_out_back stop"""
    t0 = REEL_POP[i]
    d0 = LAND[i] - DECEL / (BACK + 1)          # the target first crosses the centre at p = 1/(BACK+1)
    D = VMAX * DECEL / (BACK + 3)              # stop distance, so the stop starts at full speed
    def cruise(tt):
        u = (tt - t0) / SPIN_UP
        if u <= 0:
            return 0.0, 0.0
        if u < 1:
            return VMAX * SPIN_UP * (u ** 3 - u ** 4 / 2), VMAX * (3 * u * u - 2 * u ** 3)
        return VMAX * SPIN_UP / 2 + VMAX * (tt - t0 - SPIN_UP), VMAX
    if t < d0:
        return cruise(t)
    base, _ = cruise(d0)
    p = clamp((t - d0) / DECEL)
    x = p - 1
    g = 1 + (BACK + 1) * x ** 3 + BACK * x ** 2
    dg = 3 * (BACK + 1) * x * x + 2 * BACK * x
    return base + D * g, (D * dg / DECEL if p < 1 else 0.0)


def _shift(i):
    final, _ = _raw_pos(i, LAND[i] + DECEL)
    k = strip(i).index(TARGETS[i])
    return (k - final) % N


SHIFTS = [_shift(i) for i in range(3)]


def reel_state(i, t):
    s, v = _raw_pos(i, t)
    return s + SHIFTS[i], v


def settle_end(i):
    return LAND[i] + DECEL * (1 - 1 / (BACK + 1))


def list_cx(t):
    return lerp(LIST_X0, LIST_X1, ease_in_out_cubic(prog(t, GLIDE)))


def row_rect(i, t):
    cx = list_cx(t)
    cy = LIST_CY + (i - 1) * ROW_PITCH
    return cx - ROW_W / 2, cy - ROW_H / 2, cx, cy


def draw_check(c, cx, cy, r, k, rgb):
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


def draw_names(c, i, t, x, cx, cy, text_rgb):
    """the drum: every name within reach of the window, squashed by its angle and streaked by its speed
    (copies spread along the travel of one frame, summed with kPlus = a box motion blur)"""
    s, v = reel_state(i, t)
    names = strip(i)
    calm = smooth(prog(t, (settle_end(i), settle_end(i) + SETTLE_FADE)))    # 1 = only the landed name is left
    c.saveLayer(None, None)
    for k, name in enumerate(names):
        d = (s - k + N / 2) % N - N / 2
        th = d * DRUM_STEP
        if abs(th) >= math.radians(88):
            continue
        a = 1.0 - calm if abs(d) > 0.5 else 1.0
        if a <= 0.004:
            continue
        cos_t = math.cos(th)
        y = cy + DRUM_R * math.sin(th)
        streak = abs(v) * DRUM_STEP * DRUM_R * cos_t / FPS * STREAK_SHUTTER
        n = max(1, min(14, math.ceil(streak / 5)))
        p = paint(text_rgb, a / n, BlendMode=skia.BlendMode.kPlus)
        for j in range(n):
            off = ((j + 0.5) / n - 0.5) * streak if n > 1 else 0.0
            c.save()
            c.translate(cx, y + off)
            c.scale(1, cos_t)
            c.drawString(name, -NAME_W[name] / 2, NAME_CAP / 2, F_NAME, p)
            c.restore()
    c.restore()
    return calm


def selector_row(t):
    row = None
    for k, h in enumerate(HOPS):
        if t >= h:
            row = k % 3
    return row


def last_hop(t):
    return max([h for h in HOPS if h <= t], default=None)


def draw_reel(c, i, t):
    t0 = REEL_POP[i]
    if t < t0:
        return
    u = (t - t0) / 0.32
    s = 0.5 + 0.5 * ease_out_back(u, 1.9)
    a = smooth(u / 0.25)
    land = LAND[i] + 0.10
    punch = 1 + 0.045 * math.sin(math.pi * prog(t, (land, land + 0.24)))
    chosen = i == CHOSEN
    k_pick = ease_in_out_cubic(prog(t, (PICK, PICK + 0.28)))
    dim = 1 - (1 - DIM) * smooth(prog(t, (PICK, PICK + 0.25))) if not chosen else 1.0
    press = 1 - 0.04 * math.sin(math.pi * prog(t, (PICK, PICK + 0.18))) if chosen else 1.0
    x, y, cx, cy = row_rect(i, t)
    c.save()
    c.translate(cx, cy)
    c.scale(s * punch * press, s * punch * press)
    c.translate(-cx, -cy)
    if a * dim < 0.998:
        c.saveLayer(None, skia.Paint(Alphaf=a * dim))
    box = rrect(x, y, ROW_W, ROW_H, ROW_R)
    c.drawRRect(rrect(x, y + 22, ROW_W, ROW_H, ROW_R), shadow_paint(0.30, 30))
    c.drawRRect(box, paint(WHITE))
    c.save()
    c.clipRRect(box, skia.ClipOp.kIntersect, True)
    calm = draw_names(c, i, t, x, cx, cy, INK)
    # drum shading: darker towards the top and bottom edges while the reel is a drum
    shade = 0.34 * (1 - calm)
    if shade > 0.004:
        g = skia.GradientShader.MakeLinear(
            [skia.Point(0, y), skia.Point(0, y + ROW_H)],
            [skia.Color4f(0, 0, 0, shade), skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 0),
             skia.Color4f(0, 0, 0, shade)], [0.0, 0.36, 0.64, 1.0])
        c.drawRect(skia.Rect.MakeXYWH(x, y, ROW_W, ROW_H), skia.Paint(Shader=g))
    if chosen and k_pick > 0:
        # the green fills the row from the left; whatever it covers turns white, and a ✓ draws on at the right
        c.save()
        c.clipRect(skia.Rect.MakeXYWH(x, y, ROW_W * k_pick, ROW_H))
        c.drawRect(skia.Rect.MakeXYWH(x, y, ROW_W, ROW_H), paint(GREEN))
        draw_names(c, i, t, x, cx, cy, WHITE)
        ox, oy, orr = x + ROW_W - 150, cy, 70.0
        c.drawCircle(ox, oy, orr, paint(WHITE))
        draw_check(c, ox, oy, orr, smooth(prog(t, (PICK + 0.12, PICK + 0.36))), GREEN)
        c.restore()
    c.restore()
    # a yellow ring flashes as the reel locks
    flash = 1 - smooth(prog(t, (land, land + 0.40)))
    if t >= land and flash > 0.004:
        o = SEL_PAD * 0.6
        c.drawRRect(rrect(x - o, y - o, ROW_W + 2 * o, ROW_H + 2 * o, ROW_R + o),
                    paint(YELLOW, flash, Style=skia.Paint.kStroke_Style, StrokeWidth=SEL_STROKE * 0.8))
    if a * dim < 0.998:
        c.restore()
    c.restore()


def draw_selector(c, t):
    row = selector_row(t)
    if row is None:
        return
    x, y, cx, cy = row_rect(row, t)
    h = last_hop(t)
    pop = 1 + 0.05 * (1 - ease_out_cubic((t - h) / 0.12))
    if t >= PICK:
        pop *= 1 - 0.04 * math.sin(math.pi * prog(t, (PICK, PICK + 0.18)))
    o = SEL_PAD
    c.save()
    c.translate(cx, cy)
    c.scale(pop, pop)
    c.translate(-cx, -cy)
    ring = rrect(x - o, y - o, ROW_W + 2 * o, ROW_H + 2 * o, ROW_R + o)
    c.save()
    c.translate(0, 8)
    c.drawRRect(ring, paint((0, 0, 0), 0.20, Style=skia.Paint.kStroke_Style, StrokeWidth=SEL_STROKE,
                            MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6)))
    c.restore()
    c.drawRRect(ring, paint(YELLOW, Style=skia.Paint.kStroke_Style, StrokeWidth=SEL_STROKE))
    c.restore()


# ---------------------------------------------------------------- Jev + arrows
def draw_arrow(c, t, span, tail, tip, flip=False, alpha=1.0):
    """arrow.png placed so its tail and tip land on these points, drawn on from the tail; flip = arc the other way"""
    k = ease_in_out_cubic(prog(t, span))
    if k <= 0:
        return
    vx, vy = tip[0] - tail[0], tip[1] - tail[1]
    sx, sy = ARROW_TIP_SRC[0] - ARROW_TAIL_SRC[0], ARROW_TIP_SRC[1] - ARROW_TAIL_SRC[1]
    s = math.hypot(vx, vy) / math.hypot(sx, sy)
    rot = math.degrees(math.atan2(vy, vx) - math.atan2(sy, sx))
    c.save()
    if alpha < 0.998:
        c.saveLayer(None, skia.Paint(Alphaf=alpha))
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
    if flip:
        # mirror across the tail -> tip line
        ang = math.atan2(vy, vx)
        c.rotate(math.degrees(ang))
        c.scale(1, -1)
        c.rotate(-math.degrees(ang))
    c.rotate(rot)
    c.scale(s, s)
    c.translate(-ARROW_TAIL_SRC[0], -ARROW_TAIL_SRC[1])
    p = skia.Paint(AntiAlias=True)
    p.setImageFilter(skia.ImageFilters.DropShadow(0, (-4 if flip else 4) / s, 5 / s, 5 / s,
                                                  skia.Color4f(0, 0, 0, 0.22)))
    c.drawImage(IMG_ARROW, 0, 0, SMP, p)
    if alpha < 0.998:
        c.restore()
    c.restore()


def arrow_ends(i, t):
    x, y, cx, cy = row_rect(i, t)
    return (ARROW_TAIL_X, JEV_C[1] + ARROW_TAIL_DY[i]), (x - ARROW_TIP_GAP, cy)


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


# ---------------------------------------------------------------- B-roll
def draw_broll(c, t):
    k = ease_in_out_cubic(prog(t, PAPER))
    if k <= 0:
        return
    top = H * (1 - k)
    if k < 1:
        # the sheet's leading edge casts a soft shadow on the footage above it
        sh = skia.Paint(Shader=skia.GradientShader.MakeLinear(
            [skia.Point(0, top - 150), skia.Point(0, top)],
            [skia.ColorSetARGB(0, 0, 0, 0), skia.ColorSetARGB(82, 0, 0, 0)]))
        c.drawRect(skia.Rect.MakeLTRB(0, top - 150, W, top), sh)
    z = 1 + CAM_PUSH * max(0.0, t - PAPER[0])
    c.save()
    c.translate(0, top)
    c.translate(W / 2, H / 2)
    c.scale(z, z)
    c.translate(-W / 2, -H / 2)
    c.drawImage(BG, BG_X, BG_Y, CUBIC)
    dim_arrow = 1 - (1 - DIM) * smooth(prog(t, (PICK, PICK + 0.25)))
    for i in range(3):
        tail, tip = arrow_ends(i, t)
        draw_arrow(c, t, ARROWS[i], tail, tip, ARROW_FLIP[i], 1.0 if i == CHOSEN else dim_arrow)
    draw_pop_image(c, IMG_JEV, t, JEV_POP, JEV_C, JEV_SIZE, JEV_SIZE)
    for i in range(3):
        draw_reel(c, i, t)
    draw_selector(c, t)
    c.restore()


# ---------------------------------------------------------------- frame
def compose(frame, t, out):
    surf = skia.Surface(out)
    c = surf.getCanvas()
    if t < PAPER[1]:
        vid = skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
        c.drawImage(vid, 0, 0)
    draw_broll(c, t)
    return out


MOVES = [  # (start, end, samples): windows where something moves fast enough to need motion blur
    (PAPER[0], PAPER[1], 14), *[(t0, t0 + 0.34, 8) for t0 in REEL_POP], (GLIDE[0], GLIDE[1], 10),
    (JEV_POP, JEV_POP + 0.36, 10),
]
SHUTTER = 0.5


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b:
            n = max(n, k)
    return n


def render_frame(frame, t, out):
    if t < PAPER[0]:
        out[:] = frame
        return out
    n = blur_samples(t)
    if n == 1:
        return compose(frame, t, out)
    acc = np.zeros(out.shape, np.float32)
    for k in range(n):
        ts = t + ((k + 0.5) / n - 0.5) * SHUTTER / FPS
        acc += compose(frame, clamp(ts, 0.0, END - 1e-4), out)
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


def preview(times, scale=0.2, name="sheet"):
    tiles = []
    for t in times:
        t = snap(t)
        fr = grab(t) if t < PAPER[1] else np.zeros((H, W, 4), np.uint8)
        out = render_frame(fr, t, np.zeros_like(fr))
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
        enc.stdin.write(render_frame(frame, i / FPS, out).tobytes())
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
        t = snap(float(sys.argv[2]))
        fr = grab(t) if t < PAPER[1] else np.zeros((H, W, 4), np.uint8)
        Image.fromarray(render_frame(fr, t, np.zeros_like(fr))[..., :3]).save(f"{SP}/prev/still_{t:.2f}.png")
        print(f"{SP}/prev/still_{t:.2f}.png")
    elif sys.argv[1] == "full":
        full(sys.argv[2])
    elif sys.argv[1] == "info":
        print(dict(END=END, name_w={k: round(v) for k, v in NAME_W.items()}, cap=NAME_CAP, shifts=SHIFTS,
                   rows_final=[tuple(round(v) for v in row_rect(i, 9.0)) for i in range(3)],
                   arrows=[tuple(tuple(round(v) for v in p) for p in arrow_ends(i, 9.0)) for i in range(3)],
                   settle=[round(settle_end(i), 2) for i in range(3)]))
