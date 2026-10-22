"""argon2 montage (sources/argon/2argon.mp4, 88.25 s, 1920x1080 29.97 fps): the Gemini 4 Argon verdict.

"Agar siz Claude yoki GPT ishlatib yurgan boʻlsangiz, … oʻsha modellarda qolishingizni … tavsiya beraman. … yigirma
 dollar … Gemini 4 Argon … unchalik pastga tushib ketmagan … yuz dollarlik planda … yaxshiroq model chiqaradi. …
 Gemini 4 … 4–5 oy kutdik, ungacha GPT 6 va Fablelar chiqib … bozorini toʻldirib … yuz dollarlik plan bilan Gemini 4
 Argonga oʻtib … 10–15 kundan keyin Fable 5.5 chiqishi mumkin … GPT 7 Astra … 6.1 Astra … farq uncha katta emas …
 tavsiya bermayman, ultra plani bilan, yuz dollar … gaplashish … test … kod … kod yozishga … yuz dollarlik plani kerak
 … layk va podpiska … xayr."

Series look (argon, from argon1): Google's own language. Google Sans Flex, white + Google blue, Material pills/cards,
the Gemini app's off-white page as the B-roll surface, the Gemini sparkle (vector, its own colours).

B00  0.00-0.40   argon1 ends on the white page with the sparkle; here the page pulls back down off him
B01  0.50-26.4   Claude (left) + ChatGPT (right) beside the head; green ✓ stamps on "beraman"; "$20/oy" pills slide
                 out on "yigirma dollar"; they roll to "$100/oy" on "yuz dollarlik"; each logo pulses on its name;
                 dashed "?" squares (the next model) pop on "yaxshiroq model"
B02  12.96-19.0  low-centre card: Gemini's bar rises on "Gemini 4 argon", Claude's and GPT's nearly as high on
                 "yomon"; a dashed blue line at Argon's height on "pastga"
B03  26.90-61.4  the Gemini page comes up: release timeline. A dashed Argon slot with a spinner ("kutdik"), the
                 "4–5 oy" bracket, GPT-6 and Fable bars inside the wait, "$100/oy" chip, the Argon bar fills, the
                 "10–15 kun" bracket, ghost bars Fable 5.5 / GPT-7 Astra / GPT-6.1 Astra above Argon's line,
                 camera push onto the small gap on "farq uncha katta emas"; page goes back down
B04  63.50-67.6  Gemini Ultra "$100/oy" plan card on the left wall; red ✗ stamp at the end of the sentence
B05  70.45-82.4  chat · flask · code icons low centre on their words; the code icon comes forward, "$100/oy" pill,
                 padlock snaps on on "kerak"
B06  83.58-86.2  YouTube channel card + cursor: like, subscribe (rea5's kit)

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4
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
SRC = f"{ROOT}/sources/argon/2argon.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1920, 1080
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 2645
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds)
# words (MMS_FA): Claude 0.56 · GPT 1.12 · qolishingizni 4.24 · tavsiya 4.98 · beraman 5.34 · yigirma 7.12 ·
#   yigirma 8.02 · yomon 11.82 · Gemini 13.02 · argon 13.62 · yomon 14.90 · unchalik 16.14 · pastga 17.28 · (18.70) ·
#   yuz 19.84 · GPTni 21.78 · Claudeni 22.66 · yaxshiroq 24.98 · chiqaradi 25.57–25.98 · Gemini 27.34 · modelini 28.27 ·
#   kutdik 29.52 · besh 31.25 · oy 31.45 · GPT 32.57 · Fablelar 34.23 · bozorini 36.87 · toʻldirib 37.65 · yuz 40.03 ·
#   Gemini 41.49 · Argonga 42.19 · oʻtib 42.59 · oy 44.45 · oʻn besh kun 45.25 · Fable 47.01 · beshu besh 47.33 ·
#   Gemini 48.95 · GPT 50.93 · yetti 51.81 · Astra 52.13 · oltiyu 52.97 · Astra 53.59 · farq 56.97 · uncha 57.21 ·
#   katta 57.41 · emas 57.63 · oʻtib 59.11 · chiqarib 60.97–61.25 · Shuning 61.55 · bermayman 62.67 · ultra 63.55 ·
#   yuz 64.65 · dollar 64.79 · Gemini 65.63 · Argonni 66.17 · ishlatishga 66.57–67.01 · kundalik 68.35 ·
#   gaplashish 70.49 · test 73.77 · kod 74.99 · (76.35) · kod 76.99 · yuz 80.59 · kerak 81.39 · (81.86) ·
#   layk 84.47 · podpiska 85.02 · qoʻying 85.66–85.90 · Keyingi 86.24 · boʻling –88.26
OPEN = (0.00, 0.40)             # the white page (argon1's last frame) pulls down off him
CLAUDE_POP = 0.50               # "Claude"
GPT_POP = 1.06                  # "GPT"
STAMP = 5.30                    # "beraman": green ✓ on both ("stay with them")
PILL_IN = [7.08, 7.98]          # "yigirma dollar" · "yigirma dollarda"
ROLL = 19.80                    # "yuz dollarlik": $20 -> $100
PULSE = {"chatgpt": 21.74, "claude": 22.62}   # "GPTni" · "Claudeni"
GHOST = 24.94                   # "yaxshiroq model": dashed "?" squares
B01_OUT = 26.08
BARCARD = 12.96                 # "Gemini 4 argon": the card + Gemini's bar
SIDE_BARS = 14.86               # "yomon": Claude's and GPT's bars, nearly as high
GAP_LINE = 17.24                # "pastga": dashed line at Argon's height
BARCARD_OUT = 18.74
PAGE_IN = (26.90, 27.32)        # the page comes up, settled on "Gemini"
TL_DRAW = (27.30, 27.86)        # the timeline draws on
SLOT = 28.24                    # "modelini": the dashed Argon slot + spinner
WAIT_BR = (29.30, 29.84)        # "kutdik": the wait bracket draws on
WAIT_TXT = 31.21                # "toʻrt besh oy"
GPT6_UP = 32.54                 # "GPT olti"
FABLE_UP = 34.19                # "Fablelar"
FILL = 37.60                    # "toʻldirib": the two bars bounce
PRICE = 40.00                   # "yuz dollarlik": "$100/oy" chip in the slot
ARGON_UP = 41.45                # "Gemini": the Argon bar fills the slot
ARGON_LOGO = 42.15              # "Argonga"
FUT_BR = (45.20, 45.70)         # "oʻn besh kun": the future bracket
F55_UP = 46.97                  # "Fable 5.5"
REF_LINE = 48.91                # "Gemini toʻrtdan": dashed line at Argon's height across the future
G7_UP = 50.90                   # "GPT yetti Astra"
G61_UP = 52.94                  # "oltiyu bir Astra"
PUSH = (56.90, 57.55)           # "farq uncha katta emas": camera pushes onto the gap
GAP_ARROW = 57.20
PAGE_OUT = (60.95, 61.40)       # back to him before "Shuning"
ULTRA = 63.50                   # "ultra"
ULTRA_PRICE = 64.62             # "yuz dollar"
ULTRA_GEM = 65.60               # "Gemini 4 Argonni"
XSTAMP = 66.55                  # "ishlatishga": red ✗
ULTRA_OUT = 67.30
ICON_IN = {"chat": 70.45, "flask": 73.73, "code": 74.95}   # "gaplashish" · "test" · "kod"
FOCUS = (76.95, 77.45)          # "kod yozishga": the code icon comes forward, the others leave
PRICE2 = 80.55                  # "yuz dollarlik"
LOCK = 81.35                    # "kerak": the padlock snaps on
ICONS_OUT = 82.05
YT_BAR_IN = (83.62, 84.04)      # "video yoqqan"
YT_CUR_IN = (83.58, 84.10)
LIKE_CLICK = 84.48              # "layk"
YT_CUR_TO_SUB = (84.62, 84.96)
SUB_CLICK = 85.04               # "podpiska"
YT_MORPH = (SUB_CLICK + 0.03, SUB_CLICK + 0.37)
YT_CUR_OUT = (85.34, 85.60)
YT_BAR_OUT = (85.92, 86.18)     # gone before "Keyingi"; the goodbye is plain

SFX = [  # (time, kind, peak dB, pan -1..1); voice peaks ~-1.5 dB
    (OPEN[0] + 0.02, "swish", -31, 0.0),
    (CLAUDE_POP + 0.02, "pop", -28, -0.5),
    (GPT_POP + 0.02, "pop", -28, 0.55),
    (STAMP + 0.02, "tick", -29, 0.0),
    (PAGE_IN[0] + 0.02, "swish", -31, 0.0),
    (GPT6_UP + 0.02, "pop", -29, -0.4),
    (FABLE_UP + 0.02, "pop", -29, -0.2),
    (ARGON_UP + 0.30, "tick", -28, 0.0),
    (F55_UP + 0.02, "pop", -30, 0.25),
    (G7_UP + 0.02, "pop", -30, 0.45),
    (G61_UP + 0.02, "pop", -30, 0.65),
    (PAGE_OUT[0] + 0.02, "swish", -32, 0.0),
    (ULTRA + 0.02, "pop", -28, -0.5),
    (XSTAMP + 0.02, "clunk", -27, -0.5),
    (ICON_IN["chat"] + 0.02, "pop", -29, -0.25),
    (ICON_IN["flask"] + 0.02, "pop", -29, 0.0),
    (ICON_IN["code"] + 0.02, "pop", -29, 0.25),
    (LOCK + 0.02, "clunk", -27, 0.1),
    (LIKE_CLICK, "click", -26, 0.30),
    (SUB_CLICK, "click", -26, -0.05),
]

# ---------------------------------------------------------------- look (argon1)
WHITE = (255, 255, 255)
INK = (31, 31, 31)              # Gemini app text
INK2 = (68, 71, 70)
GREY_TXT = (95, 99, 104)
BLUE = (11, 87, 208)            # Google primary
SURFACE = (240, 244, 249)
DIVIDER = (225, 227, 225)
LINE = (196, 199, 197)
PAGE = (248, 250, 253)
GREEN = (52, 168, 83)           # Google green
RED = (217, 48, 37)             # Google red
ORANGE = (217, 119, 87)         # Claude
GPT_INK = (32, 33, 36)

# B01 (screen px): halfway between the frame edge and the face, above the shoulders
LOGO_C = {"claude": (390.0, 300.0), "chatgpt": (1530.0, 300.0)}
LOGO_S = 230.0
GHOST_C = {"claude": (150.0, 196.0), "chatgpt": (1770.0, 196.0)}
GHOST_S = 136.0
PILL_H = 62.0
# B02 card (low centre, under the chin)
BC = (680.0, 706.0, 560.0, 330.0)
BC_BASE = BC[1] + 232
BC_MAX = 180.0
BC_COLS = {"claude": BC[0] + BC[2] / 6, "gemini": BC[0] + BC[2] / 2, "chatgpt": BC[0] + BC[2] * 5 / 6}
BC_H = {"gemini": 1.0, "claude": 0.90, "chatgpt": 0.88}
# B03 chart (page px)
BASE = 820.0
BAR_W = 150.0
START_X = 170.0
BARS = {   # key: (x, height, colour, logo, label, ghost)
    "gpt6": (470.0, 350.0, GPT_INK, "chatgpt", "GPT-6", False),
    "fable": (700.0, 390.0, ORANGE, "claude", "Fable", False),
    "argon": (960.0, 450.0, BLUE, "gemini", "Gemini 4 Argon", False),
    "f55": (1240.0, 510.0, ORANGE, "claude", "Fable 5.5", True),
    "g7": (1470.0, 525.0, GPT_INK, "chatgpt", "GPT-7 Astra", True),
    "g61": (1700.0, 495.0, GPT_INK, "chatgpt", "GPT-6.1 Astra", True),
}
BAR_T = {"gpt6": GPT6_UP, "fable": FABLE_UP, "argon": ARGON_UP, "f55": F55_UP, "g7": G7_UP, "g61": G61_UP}
CHART_LOGO = 84.0
GAP_PT, PUSH_TO, PUSH_S = (1100.0, 340.0), (1010.0, 470.0), 1.45   # the gap glides to just above centre
DRIFT = 0.0015                  # page scale per second during the takeover
# B04 Ultra card (left wall)
UC = (110.0, 196.0, 520.0, 330.0)
# B05 icons (low centre)
ICON_C = {"chat": (700.0, 880.0), "flask": (960.0, 880.0), "code": (1220.0, 880.0)}
ICON_S = 190.0
CODE_TO, CODE_S1 = (960.0, 850.0), 250.0
PRICE2_C = (1215.0, 850.0)
LOCK_C, LOCK_S = (1058.0, 935.0), 165.0


# ---------------------------------------------------------------- helpers (argon1 / rea6)
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, t):
    return a + (b - a) * t


def lerp3(a, b, t):
    return tuple(lerp(x, y, t) for x, y in zip(a, b))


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


def ease_in_back(x, s=1.70158):
    x = clamp(x)
    return (s + 1) * x ** 3 - s * x ** 2


def ease_out_back(x, s=1.70158):
    x = clamp(x)
    return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2


def keyframes(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            k = (t - t0) / (t1 - t0)
            return lerp(v0, v1, (1 - math.cos(math.pi * k)) / 2)
    return keys[-1][1]


def ramp(t, on, off, dur=0.12):
    return smooth((t - on) / dur) * (1 - smooth((t - off) / dur))


def bump(t, t0, amp, dur=0.24):
    """a short 0 -> amp -> 0 pulse starting at t0"""
    return amp * keyframes(t - t0, [(0, 0), (dur * 0.33, 1), (dur, 0)]) if t >= t0 else 0.0


def paint(rgb, alpha=1.0, **kw):
    return skia.Paint(AntiAlias=True, Color4f=skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, alpha), **kw)


def stroke(rgb, width, alpha=1.0, **kw):
    return paint(rgb, alpha, Style=skia.Paint.kStroke_Style, StrokeWidth=width, **kw)


def dashed(rgb, width, alpha=1.0, on=14.0, off=10.0, phase=0.0):
    return stroke(rgb, width, alpha, PathEffect=skia.DashPathEffect.Make([on, off], phase),
                  StrokeCap=skia.Paint.kRound_Cap)


def shadow_paint(alpha, blur, rgb=(0, 0, 0)):
    return paint(rgb, alpha, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


TF = {w: skia.Typeface.MakeFromFile(f"{SP}/fonts/GoogleSansFlex-{w}.ttf") for w in (400, 500, 700)}
_FONTS = {}


def font(size, w=500):
    key = (round(size, 2), w)
    if key not in _FONTS:
        f = skia.Font(TF[w], size)
        f.setSubpixel(True)
        f.setHinting(skia.FontHinting.kNone)
        f.setLinearMetrics(True)
        f.setEdging(skia.Font.Edging.kAntiAlias)
        _FONTS[key] = f
    return _FONTS[key]


def tw(s, size, w=500):
    return font(size, w).measureText(s)


def text(c, s, x, base, size, w=500, rgb=WHITE, a=1.0, sh=0.0):
    """Google Sans text; sh > 0 adds the house soft shadow (for white text on the footage)"""
    if a <= 0.002:
        return
    f = font(size, w)
    if sh > 0:
        c.drawString(s, x, base + size * 0.06, f, shadow_paint(sh * a, size * 0.07))
    c.drawString(s, x, base, f, paint(rgb, a))


def ctext(c, s, cx, base, size, w=500, rgb=INK, a=1.0, sh=0.0):
    text(c, s, cx - tw(s, size, w) / 2, base, size, w, rgb, a, sh)


CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())
SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def to_skia(arr, alpha=skia.kUnpremul_AlphaType):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.kRGBA_8888_ColorType, alphaType=alpha)


def load(name):
    return to_skia(np.array(Image.open(f"{SP}/assets/{name}.png").convert("RGBA"))).withDefaultMipmaps()


IMG = {n: load(n) for n in ("claude", "chatgpt", "chat", "flask", "code", "padlock")}


def sprite(c, img, cx, cy, box, alpha=1.0, sh=True):
    """a bare cut-out fitted in a box, with the house drop shadow (y 3.2 %, blur 4.3 %, 0.31)"""
    k = box / max(img.width(), img.height())
    w, h = img.width() * k, img.height() * k
    r = skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h)
    if sh:
        f = skia.ImageFilters.DropShadowOnly(0, box * 0.032, box * 0.043 / 2, box * 0.043 / 2,
                                             skia.Color4f(0, 0, 0, 0.31 * alpha).toColor())
        c.drawImageRect(img, r, CUBIC, skia.Paint(ImageFilter=f))
    c.drawImageRect(img, r, CUBIC, skia.Paint(Alphaf=alpha))


def pop_scale(t, t0, dur=0.36, s0=0.55, back=1.8):
    u = (t - t0) / dur
    return s0 + (1 - s0) * ease_out_back(u, back), smooth(u / 0.3), u


def popped(c, t, t0, cx, cy, draw, rot0=6.0, out=None, out_dur=0.22, s0=0.55, dur=0.36):
    """draw() under an overshoot pop about (cx, cy); optional ease-in-back exit at `out`"""
    if t < t0 or (out is not None and t >= out + out_dur):
        return
    s, a, u = pop_scale(t, t0, dur, s0)
    if out is not None and t > out:
        k = prog(t, (out, out + out_dur))
        s *= 1 - ease_in_back(k, 2.0)
        a *= 1 - smooth((k - 0.5) / 0.5)
    if s <= 0.01:
        return
    c.save()
    c.translate(cx, cy)
    c.rotate(rot0 * (1 - ease_out_cubic(u)))
    c.scale(s, s)
    c.translate(-cx, -cy)
    if a < 0.998:
        c.saveLayer(None, skia.Paint(Alphaf=a))
    draw()
    if a < 0.998:
        c.restore()
    c.restore()


def blur_in(c, t, t0, cx, cy, draw, dur=0.20):
    """seq01's word blur-in: opacity 0 -> 1, blur 12 -> 0 px, scale 1.04 -> 1"""
    if t < t0:
        return
    k = clamp((t - t0) / dur)
    if k >= 1:
        draw()
        return
    s = lerp(1.04, 1.0, ease_out_cubic(k))
    sig = 6.0 * (1 - k)
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.translate(-cx, -cy)
    lp = skia.Paint(Alphaf=smooth(k))
    if sig > 0.05:
        lp.setImageFilter(skia.ImageFilters.Blur(sig, sig))
    c.saveLayer(None, lp)
    draw()
    c.restore()
    c.restore()


def float_dy(t, phase):
    return 6 * math.sin(2 * math.pi * t / 2.8 + phase)


def stamp(c, t, t0, cx, cy, r, rgb, mark):
    """rea4/rea6 stamp: scale 1.7 -> 1 and -12° -> 0 over 0.22 s, then a 6 % pulse; a disc with a white ✓ or ✗"""
    if t < t0:
        return
    u = (t - t0) / 0.22
    s = lerp(1.7, 1.0, ease_out_cubic(u)) * (1 + bump(t, t0 + 0.22, 0.06, 0.18))
    a = smooth(u / 0.4)
    c.save()
    c.translate(cx, cy)
    c.rotate(-12 * (1 - ease_out_cubic(u)))
    c.scale(s, s)
    c.drawCircle(0, r * 0.08, r, shadow_paint(0.30 * a, r * 0.16))
    c.drawCircle(0, 0, r, paint(rgb, a))
    pen = stroke(WHITE, r * 0.2, a, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    p = skia.Path()
    if mark == "check":
        p.moveTo(-r * 0.42, r * 0.02)
        p.lineTo(-r * 0.12, r * 0.32)
        p.lineTo(r * 0.45, -r * 0.30)
    else:
        q = r * 0.34
        p.moveTo(-q, -q)
        p.lineTo(q, q)
        p.moveTo(q, -q)
        p.lineTo(-q, q)
    c.drawPath(p, pen)
    c.restore()


# ---------------------------------------------------------------- the Gemini sparkle (argon1: vector, its own colours)
def _sparkle_tex():
    """logos/gemini.png keyed off white, colours pushed outward so the vector edge never picks up the white fringe"""
    a = np.asarray(Image.open(f"{ROOT}/logos/gemini.png").convert("RGB")).astype(np.float32)
    al = np.clip((255 - a.min(2) - 60) / 120.0, 0, 1)

    def gblur(x, r=14):   # three box passes ≈ gaussian
        for _ in range(3):
            for ax in (0, 1):
                p = np.pad(x, [(r + 1, r) if a == ax else (0, 0) for a in (0, 1)], mode="edge")
                cs = np.cumsum(p, axis=ax)
                x = (np.take(cs, range(2 * r + 1, p.shape[ax]), axis=ax)
                     - np.take(cs, range(0, p.shape[ax] - 2 * r - 1), axis=ax)) / (2 * r + 1)
        return x
    num = [gblur(a[..., i] * al) for i in range(3)]
    den = gblur(al)
    ext = np.stack(num, -1) / np.maximum(den[..., None], 1e-4)
    rgb = np.where(al[..., None] > 0.98, a, ext)
    out = np.dstack([np.clip(rgb, 0, 255), np.full(al.shape, 255)]).astype(np.uint8)
    return to_skia(out, skia.kOpaque_AlphaType)


SPK_TEX = _sparkle_tex()
SPK_PATH = skia.Path()
_k, _R, _C = 0.68, 270.0, 277.0
SPK_PATH.moveTo(_C, _C - _R)
for (ax, ay), (bx, by) in [((0, -1), (1, 0)), ((1, 0), (0, 1)), ((0, 1), (-1, 0)), ((-1, 0), (0, -1))]:
    SPK_PATH.cubicTo(_C + _R * ax * _k, _C + _R * ay * _k, _C + _R * bx * _k, _C + _R * by * _k,
                     _C + _R * bx, _C + _R * by)
SPK_PATH.close()
SPK_SHADOW = skia.Path(SPK_PATH)
SPK_SHADOW.offset(0, 18)
SPK_SHADER = SPK_TEX.makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, SMP)


def sparkle(c, cx, cy, size, rot=0.0, alpha=1.0, sh=True):
    if alpha <= 0.002 or size < 1:
        return
    k = size / (2 * _R + 12)
    c.save()
    c.translate(cx, cy)
    c.rotate(rot)
    c.scale(k, k)
    c.translate(-_C, -_C)
    if sh:
        c.drawPath(SPK_SHADOW, shadow_paint(0.28 * alpha, 22))
    c.drawPath(SPK_PATH, skia.Paint(AntiAlias=True, Shader=SPK_SHADER, Alphaf=alpha))
    c.drawPath(SPK_PATH, skia.Paint(AntiAlias=True, Shader=SPK_SHADER, Alphaf=alpha, Style=skia.Paint.kStroke_Style,
                                    StrokeWidth=12, StrokeJoin=skia.Paint.kRound_Join))
    c.restore()


def logo(c, key, cx, cy, size, a=1.0, sh=True):
    """argon1's logos: Claude's own orange square, ChatGPT's knot on its white app square, the Gemini sparkle"""
    if key == "claude":
        sprite(c, IMG["claude"], cx, cy, size, a, sh)
        return
    if key == "gemini":
        sparkle(c, cx, cy, size, 0, a, sh)
        return
    r = size * 0.225
    if sh:
        c.drawRRect(rrect(cx - size / 2, cy - size / 2 + size * 0.032, size, size, r), shadow_paint(0.31 * a, size * 0.043))
    c.drawRRect(rrect(cx - size / 2, cy - size / 2, size, size, r), paint(WHITE, a))
    sprite(c, IMG["chatgpt"], cx, cy, size * 0.64, a, sh=False)


def page_edge(c, y):
    """soft shadow on the page's leading (top) edge"""
    g = skia.GradientShader.MakeLinear([skia.Point(0, y - 90), skia.Point(0, y)],
                                       [skia.Color4f(0, 0, 0, 0).toColor(), skia.Color4f(0, 0, 0, 0.26).toColor()])
    c.drawRect(skia.Rect.MakeLTRB(0, y - 90, W, y), skia.Paint(Shader=g))


# argon1's page header: "✦ Gemini [4 Argon ▾]"
SPK_P = (91.0, 79.0, 54.0)
GEM_P = (136.0, 96.0, 44.0)
CHIP_P = (290.0, 56.0, 50.0)
CHIPTXT_P = (312.0, 92.0, 30.0)
CHIP_W = tw("4 Argon", CHIPTXT_P[2]) + 76


def draw_header(c, a=1.0):
    sparkle(c, SPK_P[0], SPK_P[1], SPK_P[2], 0, a, sh=False)
    text(c, "Gemini", GEM_P[0], GEM_P[1], GEM_P[2], 500, INK, a)
    x, y, h = CHIP_P
    c.drawRRect(rrect(x, y, CHIP_W, h, h / 2), paint(SURFACE, a))
    ax = x + CHIP_W - 36
    p = skia.Path()
    p.moveTo(ax, y + 20)
    p.lineTo(ax + 16, y + 20)
    p.lineTo(ax + 8, y + 30)
    p.close()
    c.drawPath(p, paint(INK2, a))
    text(c, "4 Argon", CHIPTXT_P[0], CHIPTXT_P[1], CHIPTXT_P[2], 500, INK, a)


# ---------------------------------------------------------------- B00 the opening page (argon1's end state)
def draw_open(c, t):
    if t >= OPEN[1]:
        return
    oy = H * ease_in_out_cubic(prog(t, OPEN))
    c.save()
    c.translate(0, oy)
    if oy > 0.5:
        page_edge(c, 0)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), paint(PAGE))
    sparkle(c, W / 2, H / 2, 300, 0, 1, sh=False)
    c.restore()


# ---------------------------------------------------------------- B01 logos, ✓, price pills, ghosts
P20, P100 = "$20/oy", "$100/oy"


def price_pill(c, cx, top, t, t_in):
    """white Material pill under a logo: slides down from under it, then rolls $20 -> $100 on ROLL"""
    if t < t_in:
        return
    k_in = ease_out_cubic(prog(t, (t_in, t_in + 0.30)))
    k = ease_in_out_cubic(prog(t, (ROLL, ROLL + 0.30)))
    w = lerp(tw(P20, 32, 700), tw(P100, 32, 700), k) + 52
    y = top - 34 * (1 - k_in)
    a = smooth(k_in / 0.5)
    shape = rrect(cx - w / 2, y, w, PILL_H, PILL_H / 2)
    c.drawRRect(rrect(cx - w / 2, y + 5, w, PILL_H, PILL_H / 2), shadow_paint(0.26 * a, 8))
    c.drawRRect(shape, paint(WHITE, a))
    c.save()
    c.clipRRect(shape, True)
    base = y + PILL_H / 2 + 11
    ctext(c, P20, cx, base - PILL_H * k, 32, 700, INK, a)
    if k > 0:
        ctext(c, P100, cx, base + PILL_H * (1 - k), 32, 700, INK, a)
    c.restore()


def ghost_square(c, cx, cy, s, rgb):
    r = s * 0.225
    c.drawRRect(rrect(cx - s / 2, cy - s / 2 + 5, s, s, r), shadow_paint(0.20, 9))
    c.drawRRect(rrect(cx - s / 2, cy - s / 2, s, s, r), paint(WHITE, 0.93))
    c.drawRRect(rrect(cx - s / 2 + 3, cy - s / 2 + 3, s - 6, s - 6, r - 3), dashed(rgb, 5, 1.0, 16, 11))
    ctext(c, "?", cx, cy + s * 0.2, s * 0.56, 700, rgb)


def draw_b01(c, t):
    if t < CLAUDE_POP or t > B01_OUT + 0.4:
        return
    for i, (key, t0) in enumerate((("claude", CLAUDE_POP), ("chatgpt", GPT_POP))):
        if t < t0:
            continue
        bx, by = LOGO_C[key]
        cy = by + float_dy(t, 1.4 * i)
        out = B01_OUT + 0.06 + 0.06 * i
        # the ghost ("the next model") on the outer side
        gx, gy = GHOST_C[key]
        gy += float_dy(t, 1.4 * i + 2.0)
        popped(c, t, GHOST + 0.05 * i, gx, gy, lambda gx=gx, gy=gy, key=key:
               ghost_square(c, gx, gy, GHOST_S, ORANGE if key == "claude" else GPT_INK),
               rot0=(-10 if i == 0 else 10), out=B01_OUT + 0.05 * i)

        def body(key=key, bx=bx, cy=cy, i=i):
            price_pill(c, bx, cy + LOGO_S / 2 + 26, t, PILL_IN[i])
            s = 1 + bump(t, PULSE[key], 0.08, 0.26)
            c.save()
            c.translate(bx, cy)
            c.scale(s, s)
            c.translate(-bx, -cy)
            logo(c, key, bx, cy, LOGO_S)
            c.restore()
            stamp(c, t, STAMP + 0.06 * i, bx + LOGO_S * 0.40, cy + LOGO_S * 0.36, 38, GREEN, "check")
        popped(c, t, t0, bx, cy, body, rot0=(-8 if i == 0 else 8), out=out)


# ---------------------------------------------------------------- B02 the low-centre bar card
def draw_barcard(c, t):
    if t < BARCARD or t > BARCARD_OUT + 0.3:
        return
    x, y, w, h = BC

    def body():
        c.drawRRect(rrect(x + 10, y + 20, w - 20, h - 6, 32), shadow_paint(0.32, 24))
        c.drawRRect(rrect(x, y, w, h, 32), paint(WHITE))
        c.drawLine(x + 36, BC_BASE, x + w - 36, BC_BASE, stroke(DIVIDER, 3))
        for j, key in enumerate(("claude", "gemini", "chatgpt")):
            cx = BC_COLS[key]
            t0 = BARCARD + 0.09 if key == "gemini" else SIDE_BARS + 0.07 * (j // 2)
            k = ease_out_back(prog(t, (t0, t0 + 0.50)), 1.2) if t >= t0 else 0.0
            bh = BC_MAX * BC_H[key] * k
            col = {"claude": ORANGE, "gemini": BLUE, "chatgpt": GPT_INK}[key]
            if bh > 0.5:
                c.save()
                c.clipRect(skia.Rect.MakeLTRB(cx - 60, y, cx + 60, BC_BASE))
                c.drawRRect(rrect(cx - 48, BC_BASE - bh, 96, bh + 30, 18), paint(col))
                c.restore()
            logo(c, key, cx, BC_BASE + 46, 54, 1.0, sh=False)
        if t >= GAP_LINE:   # dashed blue line at Argon's height, drawn left -> right
            k = ease_out_cubic(prog(t, (GAP_LINE, GAP_LINE + 0.40)))
            ly = BC_BASE - BC_MAX
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(x + 30, ly - 10, lerp(x + 30, x + w - 30, k), ly + 10))
            c.drawLine(x + 36, ly, x + w - 36, ly, dashed(BLUE, 4, 1.0, 14, 10))
            c.restore()

    popped(c, t, BARCARD, x + w / 2, y + h / 2, body, rot0=-3.0, out=BARCARD_OUT)


# ---------------------------------------------------------------- B03 the page: release timeline
def bar_k(t, t0, dur=0.50):
    return ease_out_back(prog(t, (t0, t0 + dur)), 1.25) if t >= t0 else 0.0


def draw_bar(c, x, h, rgb, ghost, a=1.0):
    if h <= 0.5:
        return
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(x - BAR_W, 0, x + BAR_W, BASE))
    r = rrect(x - BAR_W / 2, BASE - h, BAR_W, h + 40, 24)
    if ghost:
        c.drawRRect(r, paint(rgb, 0.10 * a))
        c.drawRRect(rrect(x - BAR_W / 2 + 2.5, BASE - h + 2.5, BAR_W - 5, h + 40, 22), dashed(rgb, 5, a, 18, 12))
    else:
        c.drawRRect(rrect(x - BAR_W / 2 + 6, BASE - h + 10, BAR_W - 12, h + 40, 24), shadow_paint(0.18 * a, 14))
        c.drawRRect(r, paint(rgb, a))
    c.restore()


def spinner(c, cx, cy, r, t, a):
    """Material circular progress: a rotating arc whose length breathes"""
    ph = (t - SLOT) * 1.35
    start = 360 * ph + 120 * math.sin(2 * math.pi * ph * 0.7)
    sweep = 70 + 190 * (0.5 + 0.5 * math.sin(2 * math.pi * ph * 0.7))
    c.drawArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), start, sweep, False,
              stroke(BLUE, 9, a, StrokeCap=skia.Paint.kRound_Cap))


def bracket(c, x0, x1, y, k, label, t_txt, t):
    """a thin bracket under the timeline (ticks up at both ends), drawn left -> right, with a label under it"""
    if k <= 0:
        return
    xe = lerp(x0, x1, k)
    pen = stroke(GREY_TXT, 4, 1.0, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    p = skia.Path()
    p.moveTo(x0, y - 18)
    p.lineTo(x0, y)
    p.lineTo(xe, y)
    if k >= 1:
        p.lineTo(x1, y - 18)
    c.drawPath(p, pen)
    blur_in(c, t, t_txt, (x0 + x1) / 2, y + 40,
            lambda: ctext(c, label, (x0 + x1) / 2, y + 56, 40, 700, INK))


def chart_cam(c, t):
    """slow drift about the frame centre, plus the push that carries the gap to PUSH_TO"""
    k = ease_in_out_cubic(prog(t, PUSH))
    sd = 1 + DRIFT * max(0.0, t - PAGE_IN[1])
    gx, gy = W / 2 + (GAP_PT[0] - W / 2) * sd, 560 + (GAP_PT[1] - 560) * sd   # the gap after the drift
    sp = lerp(1.0, PUSH_S, k)
    c.translate(lerp(gx, PUSH_TO[0], k), lerp(gy, PUSH_TO[1], k))
    c.scale(sp, sp)
    c.translate(-gx, -gy)
    c.translate(W / 2, 560)
    c.scale(sd, sd)
    c.translate(-W / 2, -560)


def draw_chart(c, t):
    # the timeline itself
    k = ease_in_out_cubic(prog(t, TL_DRAW))
    if k > 0:
        c.drawLine(90, BASE, lerp(90, 1830, k), BASE, stroke(LINE, 5, 1.0, StrokeCap=skia.Paint.kRound_Cap))
    popped(c, t, TL_DRAW[0] + 0.05, START_X, BASE, lambda: (
        c.drawCircle(START_X, BASE, 15, paint(WHITE)), c.drawCircle(START_X, BASE, 15, stroke(LINE, 5)),
        sparkle(c, START_X, BASE - 62, 60, 0, 1, sh=False)), rot0=0)
    # brackets: the wait, the next weeks
    bracket(c, START_X, BARS["argon"][0] - 14, BASE + 96, ease_out_cubic(prog(t, WAIT_BR)), "4–5 oy", WAIT_TXT, t)
    bracket(c, BARS["argon"][0] + 14, BARS["g61"][0], BASE + 96, ease_out_cubic(prog(t, FUT_BR)), "10–15 kun",
            FUT_BR[0] + 0.10, t)

    ax, ah = BARS["argon"][0], BARS["argon"][1]
    # the Argon slot (dashed, waiting) -> filled bar
    if t >= SLOT:
        fill = bar_k(t, ARGON_UP)
        sa = 1 - smooth(prog(t, (ARGON_UP + 0.25, ARGON_UP + 0.45)))
        if sa > 0:
            popped(c, t, SLOT, ax, BASE - ah / 2, lambda: draw_bar(c, ax, ah, BLUE, True, sa), rot0=0, s0=0.8)
        draw_bar(c, ax, ah * fill, BLUE, False)
        so = prog(t, (ARGON_UP - 0.05, ARGON_UP + 0.15))
        if so < 1:
            c.save()
            c.translate(ax, BASE - ah / 2)
            c.scale(1 - ease_in_back(so, 2.0) if so > 0 else 1, 1 - ease_in_back(so, 2.0) if so > 0 else 1)
            c.translate(-ax, -(BASE - ah / 2))
            popped(c, t, SLOT + 0.12, ax, BASE - ah / 2, lambda: spinner(c, ax, BASE - ah / 2, 36, t, 1.0), rot0=0)
            c.restore()
    # solid past bars + ghosts of the future
    for key in ("gpt6", "fable", "f55", "g7", "g61"):
        x, bh, col, lg, label, ghost = BARS[key]
        t0 = BAR_T[key]
        if t < t0:
            continue
        j = ("gpt6", "fable").index(key) if key in ("gpt6", "fable") else 0
        bounce = 1 + bump(t, FILL + 0.08 * j, 0.06, 0.30) if not ghost else 1.0
        draw_bar(c, x, bh * bar_k(t, t0) * bounce, col, ghost)
    # the price chip in the slot (stays on the bar)
    if t >= PRICE:
        cy = BASE - 70
        pw = tw(P100, 33, 700) + 34
        popped(c, t, PRICE, ax, cy, lambda: (
            c.drawRRect(rrect(ax - pw / 2, cy - 27, pw, 54, 27), shadow_paint(0.22, 7)),
            c.drawRRect(rrect(ax - pw / 2, cy - 30, pw, 60, 30), paint(WHITE)),
            ctext(c, P100, ax, cy + 12, 33, 700, INK)), rot0=-8)
    # the reference line at Argon's height across the future, and the gap arrow
    ry = BASE - ah
    if t >= REF_LINE:
        k = ease_out_cubic(prog(t, (REF_LINE, REF_LINE + 0.45)))
        x0 = ax + BAR_W / 2 + 10
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x0 - 4, ry - 10, lerp(x0, 1830, k), ry + 10))
        c.drawLine(x0, ry, 1830, ry, dashed(BLUE, 4, 1.0, 14, 10))
        c.restore()
    if t >= GAP_ARROW:
        k = ease_out_cubic(prog(t, (GAP_ARROW, GAP_ARROW + 0.30)))
        gx = (ax + BAR_W / 2 + BARS["f55"][0] - BAR_W / 2) / 2
        top = BASE - BARS["f55"][1]
        pen = stroke(INK, 4, 1.0, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
        c.drawLine(gx - 14, top, lerp(gx - 14, BARS["f55"][0] - BAR_W / 2 - 6, k), top, dashed(INK, 3, 1.0, 6, 6))
        yt = lerp(ry - 4, top + 4, k)
        c.drawLine(gx, ry - 4, gx, yt, pen)
        for yy, d in ((ry - 4, 1), (yt, -1)):   # arrowheads
            if d == -1 and k < 0.6:
                continue
            p = skia.Path()
            p.moveTo(gx - 9, yy + 11 * d)
            p.lineTo(gx, yy)
            p.lineTo(gx + 9, yy + 11 * d)
            c.drawPath(p, pen)
    # logos ride the bar tops; labels under the timeline
    for key, (x, bh, col, lg, label, ghost) in BARS.items():
        t0 = BAR_T[key] if key != "argon" else SLOT
        if t < t0:
            continue
        if key == "argon":
            top = BASE - ah
            lt = ARGON_LOGO
        else:
            j = ("gpt6", "fable").index(key) if key in ("gpt6", "fable") else 0
            bounce = 1 + bump(t, FILL + 0.08 * j, 0.06, 0.30) if not ghost else 1.0
            top = BASE - bh * bar_k(t, t0) * bounce
            lt = t0 + 0.12
        ly = top - CHART_LOGO / 2 - 16
        popped(c, t, lt, x, ly, lambda key=key, lg=lg, x=x, ly=ly: logo(c, lg, x, ly, CHART_LOGO * (1.08 if lg == "gemini" else 1.0)),
               rot0=(-10 if ghost else 8))
        on = key != "argon" or t >= ARGON_UP
        rgb = INK if on else GREY_TXT
        blur_in(c, t, t0 + 0.06, x, BASE + 40, lambda label=label, x=x, rgb=rgb: ctext(c, label, x, BASE + 52, 30, 700, rgb))


def page_offset(t):
    """0 = the page fills the frame, H = below the frame"""
    if t < PAGE_OUT[0]:
        return H * (1 - ease_in_out_cubic(prog(t, PAGE_IN)))
    return H * ease_in_out_cubic(prog(t, PAGE_OUT))


def draw_page(c, t):
    if not (PAGE_IN[0] <= t < PAGE_OUT[1]):
        return
    oy = page_offset(t)
    if oy >= H - 0.5:
        return
    c.save()
    c.translate(0, oy)
    if oy > 0.5:
        page_edge(c, 0)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), paint(PAGE))
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(0, 0, W, H))
    chart_cam(c, t)
    draw_chart(c, t)
    c.restore()
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, 140), paint(PAGE, 0.92))
    draw_header(c)
    c.restore()


# ---------------------------------------------------------------- B04 the Ultra plan card
def draw_ultra(c, t):
    if t < ULTRA or t > ULTRA_OUT + 0.3:
        return
    x, y, w, h = UC
    dim = smooth(prog(t, (XSTAMP + 0.10, XSTAMP + 0.35)))

    def body():
        c.drawRRect(rrect(x + 10, y + 20, w - 20, h - 6, 32), shadow_paint(0.34, 24))
        c.drawRRect(rrect(x, y, w, h, 32), paint(WHITE))
        c.saveLayer(None, skia.Paint(Alphaf=1 - 0.55 * dim))
        rot = -90 * (1 - ease_out_cubic(prog(t, (ULTRA_GEM, ULTRA_GEM + 0.40)))) if t >= ULTRA_GEM else 0.0
        s = 1 + bump(t, ULTRA_GEM, 0.25, 0.40)
        sparkle(c, x + 64, y + 66, 58 * s, rot, 1, sh=False)
        text(c, "Gemini", x + 104, y + 81, 40, 500, INK)
        text(c, "Ultra", x + 40, y + 196, 104, 700, INK)
        blur_in(c, t, ULTRA_PRICE, x + 160, y + 262, lambda: (
            text(c, "$100", x + 42, y + 284, 70, 700, BLUE),
            text(c, "/oy", x + 50 + tw("$100", 70, 700), y + 284, 40, 500, GREY_TXT)))
        c.restore()
        stamp(c, t, XSTAMP, x + w - 34, y + 34, 56, RED, "cross")

    popped(c, t, ULTRA, x + w / 2, y + h / 2, body, rot0=-5.0, out=ULTRA_OUT)


# ---------------------------------------------------------------- B05 chat · test · code, then the padlock
def draw_icons(c, t):
    if t < ICON_IN["chat"] or t > ICONS_OUT + 0.45:
        return
    kf = ease_in_out_cubic(prog(t, FOCUS))
    for i, key in enumerate(("chat", "flask", "code")):
        t0 = ICON_IN[key]
        if t < t0:
            continue
        bx, by = ICON_C[key]
        if key == "code":
            cx, cy = lerp(bx, CODE_TO[0], kf), lerp(by, CODE_TO[1], kf)
            sz = lerp(ICON_S, CODE_S1, kf)
            out = ICONS_OUT
        else:
            cx, cy, sz = bx, by, ICON_S
            out = FOCUS[0] + 0.06 * i
        cy += float_dy(t, 1.2 * i) * (1 - kf if key == "code" else 1)
        popped(c, t, t0, cx, cy, lambda key=key, cx=cx, cy=cy, sz=sz: sprite(c, IMG[key], cx, cy, sz),
               rot0=(-12, 6, 12)[i], out=out)
    if t >= PRICE2:
        px, py = PRICE2_C
        pw = tw(P100, 36, 700) + 56

        def pill():
            c.drawRRect(rrect(px - pw / 2, py - 32 + 6, pw, 64, 32), shadow_paint(0.26, 9))
            c.drawRRect(rrect(px - pw / 2, py - 32, pw, 64, 32), paint(WHITE))
            ctext(c, P100, px, py + 13, 36, 700, INK)
        popped(c, t, PRICE2, px - pw / 2, py, pill, rot0=-6, out=ICONS_OUT + 0.10)
    if t >= LOCK:
        u = (t - LOCK) / 0.22
        s = lerp(1.7, 1.0, ease_out_cubic(u)) * (1 + bump(t, LOCK + 0.22, 0.06, 0.18))
        if t > ICONS_OUT + 0.05:
            s *= 1 - ease_in_back(prog(t, (ICONS_OUT + 0.05, ICONS_OUT + 0.27)), 2.0)
        if s > 0.01:
            c.save()
            c.translate(*LOCK_C)
            c.rotate(-12 * (1 - ease_out_cubic(u)))
            c.scale(s, s)
            c.translate(-LOCK_C[0], -LOCK_C[1])
            sprite(c, IMG["padlock"], LOCK_C[0], LOCK_C[1], LOCK_S, smooth(u / 0.4))
            c.restore()


# ---------------------------------------------------------------- B06 YouTube channel card + cursor (rea5)
YT_NAME = "Xondamir Xolmurodov"    # the user's channel (creatives/youtube-home.png)
YT_SUBS = "4.83K subscribers"
YT_LIKES = "12K"
SUB_LABEL, SUBD_LABEL = "Subscribe", "Subscribed"
F = 1.15                        # screen px per u (pixels of yt-subs-section.png)
CARD = (-18.0, -1.0, 1276.0, 128.0)
CARD_R = 36.0
BX = W / 2 - (CARD[0] + CARD[2]) / 2 * F
BY = H - 46 - CARD[3] * F
AVATAR = (9.5, 20.5, 80.0)
NAME_AT = (115.0, 56.1)
SUBS_AT = (115.0, 92.7)
BTN_X, BTN_Y, BTN_H = 481.0, 23.0, 80.0
BTN_BASE = 72.3
PILL_R, PILL_Y, YT_PILL_H = 1248.0, 27.0, 80.0
LIKE_BASE = 76.1
YT_INK = (15, 15, 15)
YT_GREY = (96, 96, 96)
YT_PILL = (242, 242, 242)
YT_DIV = (198, 198, 198)

RTF = {w: skia.Typeface.MakeFromFile(f"{SP}/fonts/Roboto-{w}.ttf") for w in ("Regular", "Medium", "Bold")}


def rfont(weight, size):
    f = skia.Font(RTF[weight], size)
    f.setSubpixel(True)
    f.setHinting(skia.FontHinting.kNone)
    f.setLinearMetrics(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


F_NAME = rfont("Medium", 31.74)
F_SUBS = rfont("Regular", 23.88)
F_BTN = rfont("Medium", 27.83)
F_LIKE = rfont("Medium", 27.14)


def ink(f, s):
    b = skia.Rect()
    f.measureText(s, skia.TextEncoding.kUTF8, b)
    return b


def ytext(c, s, f, ink_left, base, rgb, alpha=1.0):
    if alpha <= 0.002:
        return
    c.drawString(s, ink_left - ink(f, s).left(), base, f, paint(rgb, alpha))


UP, PAD = 4, 5


def yload(path, up=UP):
    arr = np.ascontiguousarray(np.array(Image.open(path).convert("RGBA")))
    img = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return img.withDefaultMipmaps(), arr.shape[1] / up, arr.shape[0] / up


ICON = {n: yload(f"{SP}/assets/yt/{n}.png") for n in ("like", "like_filled", "dislike", "bell", "chevron")}
AVATAR_IMG = yload(f"{SP}/assets/yt/avatar.png", 1)


def yicon(c, name, x0, y0, alpha=1.0):
    if alpha <= 0.002:
        return
    img, w, h = ICON[name]
    c.drawImageRect(img, skia.Rect.MakeXYWH(x0 - PAD, y0 - PAD, w, h), SMP, skia.Paint(Alphaf=alpha))


BTN_W0 = 32 + ink(F_BTN, SUB_LABEL).width() + 32
W_SUBD_TXT = ink(F_BTN, SUBD_LABEL).width()
SUBD_W = 32 + 36 + 16 + W_SUBD_TXT + 16 + 28 + 34
W_LIKES = ink(F_LIKE, YT_LIKES).width()


def like_layout(wc):
    pw = 239 + wc
    x0 = PILL_R - pw
    icon_x = x0 + 36
    count_x = icon_x + 39 + 18
    div_x = count_x + wc + 32
    return x0, pw, icon_x, count_x, div_x, div_x + 2 + 37


LIKE_TIP_U = (like_layout(W_LIKES)[2] + 31.0, 84.0)
SUB_TIP_U = (BTN_X + BTN_W0 * 0.62, 74.0)
CUR_PTS = [(0, 0), (0, 17.4), (4.0, 13.7), (6.9, 20.3), (9.4, 19.2), (6.6, 12.8), (11.6, 12.8)]
CUR_SCALE = 4.3
CUR_PATH = skia.Path()
CUR_PATH.moveTo(*CUR_PTS[0])
for _pt in CUR_PTS[1:]:
    CUR_PATH.lineTo(*_pt)
CUR_PATH.close()


def to_screen(u):
    return BX + u[0] * F, BY + u[1] * F


def bar_dy(t):
    hidden = H + 30 - (BY + CARD[1] * F)
    return hidden * (1 - ease_out_quart(prog(t, YT_BAR_IN))) + hidden * ease_in_cubic(prog(t, YT_BAR_OUT))


def bezier(p0, p1, p2, k):
    a = lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k)
    b = lerp(p1[0], p2[0], k), lerp(p1[1], p2[1], k)
    return lerp(a[0], b[0], k), lerp(a[1], b[1], k)


CUR_START = (W + 40, H + 60)
LIKE_TIP = to_screen(LIKE_TIP_U)
SUB_TIP = to_screen(SUB_TIP_U)


def cursor_state(t):
    if t < YT_CUR_IN[0] or t >= YT_CUR_OUT[1]:
        return None
    if t < YT_CUR_IN[1]:
        k = ease_out_cubic(prog(t, YT_CUR_IN))
        ctrl = (lerp(CUR_START[0], LIKE_TIP[0], 0.6), LIKE_TIP[1] - 30)
        x, y = bezier(CUR_START, ctrl, LIKE_TIP, k)
    elif t < YT_CUR_TO_SUB[0]:
        x, y = LIKE_TIP
    elif t < YT_CUR_TO_SUB[1]:
        k = ease_in_out_cubic(prog(t, YT_CUR_TO_SUB))
        ctrl = (lerp(LIKE_TIP[0], SUB_TIP[0], 0.5), min(LIKE_TIP[1], SUB_TIP[1]) - 50)
        x, y = bezier(LIKE_TIP, ctrl, SUB_TIP, k)
    else:
        k = ease_in_cubic(prog(t, YT_CUR_OUT))
        x, y = SUB_TIP[0] + 160 * k, SUB_TIP[1] + 200 * k
    scale = 1.0
    for tc in (LIKE_CLICK, SUB_CLICK):
        scale -= 0.15 * keyframes(t, [(tc - 0.01, 0), (tc + 0.05, 1), (tc + 0.15, 0)])
    alpha = smooth((t - YT_CUR_IN[0]) / 0.06) * (1 - smooth((t - (YT_CUR_OUT[1] - 0.12)) / 0.12))
    return x, y, scale, alpha


def bell_ring(t):
    tau = t - (SUB_CLICK + 0.16)
    return 22 * math.exp(-tau / 0.35) * math.sin(2 * math.pi * 4.0 * tau) if tau > 0 else 0.0


def draw_subscribe(c, t):
    m_w = ease_in_out_cubic(prog(t, YT_MORPH))
    m_c = ease_in_out_cubic(prog(t, (SUB_CLICK + 0.04, SUB_CLICK + 0.16)))
    hov = ramp(t, YT_CUR_TO_SUB[1] - 0.06, YT_CUR_OUT[0] + 0.04)
    bw = lerp(BTN_W0, SUBD_W, m_w)
    shape = rrect(BTN_X, BTN_Y, bw, BTN_H, BTN_H / 2)
    top = lerp3(lerp3((38, 38, 38), (56, 56, 56), hov), lerp3(YT_PILL, (229, 229, 229), hov), m_c)
    bot = lerp3(lerp3((16, 16, 16), (34, 34, 34), hov), lerp3(YT_PILL, (229, 229, 229), hov), m_c)
    sh = skia.GradientShader.MakeLinear(
        [skia.Point(0, BTN_Y), skia.Point(0, BTN_Y + BTN_H)],
        [skia.Color4f(*(v / 255 for v in top), 1), skia.Color4f(*(v / 255 for v in bot), 1)])
    c.drawRRect(shape, skia.Paint(AntiAlias=True, Shader=sh))
    c.save()
    c.clipRRect(shape, skia.ClipOp.kIntersect, True)
    rt = (t - SUB_CLICK) / 0.45
    if 0 <= rt <= 1:
        col = lerp3(WHITE, YT_INK, m_c)
        c.drawCircle(SUB_TIP_U[0], SUB_TIP_U[1], lerp(12, 300, ease_out_cubic(rt)),
                     paint(col, lerp(0.30, 0.10, m_c) * (1 - rt) ** 2))
    a_old = 1 - smooth((t - (SUB_CLICK + 0.01)) / 0.07)
    ytext(c, SUB_LABEL, F_BTN, BTN_X + 32, BTN_BASE, WHITE, a_old)
    a_new = smooth((t - (SUB_CLICK + 0.05)) / 0.12)
    if a_new > 0:
        bell_x = BTN_X + 32 + 12 * (1 - a_new)
        pop = lerp(0.35, 1.0, ease_out_back(prog(t, (SUB_CLICK + 0.05, SUB_CLICK + 0.31))))
        c.save()
        c.translate(bell_x + 18, 41)
        c.rotate(bell_ring(t))
        c.scale(pop, pop)
        c.translate(-(bell_x + 18), -41)
        yicon(c, "bell", bell_x, 41, a_new)
        c.restore()
        tx = bell_x + 36 + 16
        ytext(c, SUBD_LABEL, F_BTN, tx, BTN_BASE, YT_INK, a_new)
        yicon(c, "chevron", tx + W_SUBD_TXT + 16, 56, a_new)
    c.restore()


def draw_like(c, t):
    x0, pw, icon_x, count_x, div_x, dis_x = like_layout(W_LIKES)
    shape = rrect(x0, PILL_Y, pw, YT_PILL_H, YT_PILL_H / 2)
    c.drawRRect(shape, paint(YT_PILL))
    c.save()
    c.clipRRect(shape, skia.ClipOp.kIntersect, True)
    hov = ramp(t, YT_CUR_IN[1] - 0.05, YT_CUR_TO_SUB[0] + 0.12)
    if hov > 0:
        c.drawRect(skia.Rect.MakeXYWH(x0, PILL_Y, div_x - x0, YT_PILL_H), paint((0, 0, 0), 0.055 * hov))
    rt = (t - LIKE_CLICK) / 0.42
    if 0 <= rt <= 1:
        c.save()
        c.clipRect(skia.Rect.MakeXYWH(x0, PILL_Y, div_x - x0, YT_PILL_H))
        c.drawCircle(LIKE_TIP_U[0], LIKE_TIP_U[1], lerp(10, 190, ease_out_cubic(rt)), paint((0, 0, 0), 0.12 * (1 - rt) ** 2))
        c.restore()
    ytext(c, YT_LIKES, F_LIKE, count_x, LIKE_BASE, YT_INK)
    c.restore()
    c.drawRect(skia.Rect.MakeXYWH(div_x, 43, 2, 48), paint(YT_DIV))
    yicon(c, "dislike", dis_x, 47)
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
    yicon(c, "like", icon_x, 45, 1 - filled)
    yicon(c, "like_filled", icon_x, 45, filled)
    c.restore()
    bt = (t - (LIKE_CLICK + 0.05)) / 0.34
    if 0 <= bt <= 1:
        e = ease_out_cubic(bt)
        cx, cy = icon_x + 19.5, 64
        pen = paint(YT_INK, (1 - bt) ** 1.5, Style=skia.Paint.kStroke_Style, StrokeWidth=3.6,
                    StrokeCap=skia.Paint.kRound_Cap)
        for ang in (-150, -112, -75, -38, 142, 180, 218):
            a = math.radians(ang)
            r0 = lerp(30, 44, e)
            r1 = r0 + lerp(11, 2, e)
            c.drawLine(cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + r1 * math.cos(a), cy + r1 * math.sin(a), pen)


def draw_yt(c, t):
    if t < YT_BAR_IN[0] or t > YT_BAR_OUT[1]:
        return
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
    ytext(c, YT_NAME, F_NAME, *NAME_AT, YT_INK)
    ytext(c, YT_SUBS, F_SUBS, *SUBS_AT, YT_GREY)
    draw_subscribe(c, t)
    draw_like(c, t)
    c.restore()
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
    c.drawPath(CUR_PATH, paint(WHITE, a, Style=skia.Paint.kStroke_Style, StrokeWidth=2.1,
                               StrokeJoin=skia.Paint.kRound_Join))
    c.drawPath(CUR_PATH, paint((0, 0, 0), a))
    c.restore()


# ---------------------------------------------------------------- frame
ACTIVE = [(0.0, OPEN[1] + 0.02), (CLAUDE_POP, B01_OUT + 0.42), (PAGE_IN[0], PAGE_OUT[1] + 0.02),
          (ULTRA, ULTRA_OUT + 0.3), (ICON_IN["chat"], ICONS_OUT + 0.5), (YT_CUR_IN[0], YT_BAR_OUT[1] + 0.02)]


def active(t):
    return any(a <= t < b for a, b in ACTIVE)


def compose(vid, t, out):
    surf = skia.Surface(out)
    c = surf.getCanvas()
    covered = (t < OPEN[1] and t <= OPEN[0] + 1e-6) or (PAGE_IN[1] <= t < PAGE_OUT[0])
    if not covered:
        c.drawImage(vid, 0, 0)
    if not (PAGE_IN[1] <= t < PAGE_OUT[0]):
        draw_b01(c, t)
        draw_barcard(c, t)
        draw_ultra(c, t)
        draw_icons(c, t)
        draw_yt(c, t)
    draw_page(c, t)
    draw_open(c, t)
    return out


def _pop(t0, n=6, d=0.36):
    return (t0, t0 + d, n)


MOVES = [(*OPEN, 20), _pop(CLAUDE_POP), _pop(GPT_POP), (STAMP, STAMP + 0.3, 6), (PILL_IN[0], PILL_IN[0] + 0.3, 6),
         (PILL_IN[1], PILL_IN[1] + 0.3, 6), (ROLL, ROLL + 0.3, 8), _pop(BARCARD), (BARCARD, BARCARD + 0.6, 6),
         (SIDE_BARS, SIDE_BARS + 0.6, 6), (BARCARD_OUT, BARCARD_OUT + 0.24, 6), _pop(GHOST, 6, 0.42),
         (B01_OUT, B01_OUT + 0.36, 6), (*PAGE_IN, 20), _pop(SLOT), (GPT6_UP, GPT6_UP + 0.5, 6),
         (FABLE_UP, FABLE_UP + 0.5, 6), _pop(PRICE), (ARGON_UP, ARGON_UP + 0.55, 6), _pop(ARGON_LOGO),
         (F55_UP, F55_UP + 0.5, 6), (G7_UP, G7_UP + 0.5, 6), (G61_UP, G61_UP + 0.5, 6), (*PUSH, 10),
         (*PAGE_OUT, 20), _pop(ULTRA), (XSTAMP, XSTAMP + 0.3, 6), (ULTRA_OUT, ULTRA_OUT + 0.24, 6),
         _pop(ICON_IN["chat"]), _pop(ICON_IN["flask"]), _pop(ICON_IN["code"]), (*FOCUS, 8), _pop(PRICE2),
         (LOCK, LOCK + 0.3, 6), (ICONS_OUT, ICONS_OUT + 0.36, 6), (*YT_BAR_IN, 8), (*YT_CUR_IN, 8),
         (*YT_CUR_TO_SUB, 8), (*YT_CUR_OUT, 6), (*YT_BAR_OUT, 8)]
SHUTTER = 0.5


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b + 0.02:
            n = max(n, k)
    return n


def render_frame(frame, t, out):
    if not active(t):
        out[:] = frame
        return out
    vid = to_skia(frame, skia.kPremul_AlphaType)
    n = blur_samples(t)
    if n == 1:
        return compose(vid, t, out)
    acc = np.zeros(out.shape, np.float32)
    for k in range(n):
        ts = t + ((k + 0.5) / n - 0.5) * SHUTTER / FPS
        acc += compose(vid, ts, out)
    out[:] = np.round(acc / n).astype(np.uint8)
    return out


def is_raw(t):
    return not active(t)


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
    tw_, th = tiles[0][1].size
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw_, rows * (th + 26)), "white")
    d = ImageDraw.Draw(sheet)
    for i, (t, im) in enumerate(tiles):
        x, y = (i % cols) * tw_, (i // cols) * (th + 26)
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
        enc.stdin.write(raw if is_raw(t) else render_frame(frame, t, out).tobytes())
        i += 1
        if i % 120 == 0:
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
    elif cmd == "still":
        t = snap(float(sys.argv[2]))
        fr = grab(t)
        Image.fromarray(render_frame(fr, t, np.zeros_like(fr))[..., :3]).save(f"{SP}/prev/still_{t:.2f}.png")
        print(f"{SP}/prev/still_{t:.2f}.png")
    elif cmd == "full":
        full(sys.argv[2])
