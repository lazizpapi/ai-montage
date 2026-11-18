"""90sec (sources/90sec/90sec.mp4, 90.76 s, 3840x2160 29.97 fps): "learn to write the right prompt in 90 seconds: FIKR".

Look (the user's pick, 2026-11-03): a light stage (#F4F3EF) for the problem, the payoff and the end card; each letter's
section floods in its own colour (R coral, K amber, I teal, F blue). Inter Display for the big words, real-looking UI,
Fluent 3D emoji + the user's Apple-style coffee cup, bare with a soft shadow. One prompt box runs through the video and
fills row by row (R, K, I, F) as he dictates his example; at the end it is sent and an Instagram post comes back.
A hand-drawn version was rejected ("kids' cartoon style"), see motion_scenario.md.

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4 [first_frame last_frame]
"""
import json
import math
import os
import subprocess
import sys

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/90sec/90sec.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 3840, 2160
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 2720
END = NFRAMES / FPS
SHUTTER = 0.5

# ---------------------------------------------------------------- timeline (seconds; words from transcript.txt)
# hook, on his face
H_90 = 0.62            # "toʻqson"        the 90-second card pops right of the head
H_PILL = 2.62          # "toʻgʻri"        a prompt pill types "toʻgʻri prompt" left of the head
H_PILL_WORDS = [("toʻgʻri", 2.70, 2.96), ("prompt", 3.00, 3.24)]
H_OK = 4.26            # "olasiz"         ✓
H_OUT = 4.42           # both leave before the jump cut
# the problem, light stage
P_IN = 141 / FPS       # jump cut 4.705: the footage shrinks into a window and flies out left
P_GRID = 4.80          # "Sunʼiy intellektni"   an empty 10 x 10 grid builds
P_90 = 5.56            # "toʻqson"        90 squares fill, the counter rolls
P_90_LAND = 5.88       # "foiz"
P_ODAM = 6.18          # "odam"
P_GOOGLE = 6.54        # "xuddi"          Google + its search bar rise
P_TYPE = (6.94, 7.24)  # "Google'ni"      "kofe post" types
P_MORPH = 7.30         # "ishlatganday"   the bar turns into an AI chat box
P_SEND = 7.86          # "ishlatadi"      sent: the words fly up as a message
P_REPLY = 8.54         # "Va u sizga"     the bland reply
P_NO = 10.48           # "bermaydi"       ✗
P_WHY = 333 / FPS      # jump cut 11.11 / "Sababi": the chat pushes out, three panels come in
P_BOX = 11.56          # "siz bergan koʻrsatma": the small "kofe post" box, big at first
P_HEAD = 12.88         # "undan"          it settles; the two cards and the arrows come in
P_ITEMS = [13.34, 13.72, 14.06, 14.40]   # "aniq" "nimani" "xohlayotganingizni" (+)
P_FLY = 14.92          # "toʻliq"         the details fly at the small box
P_HIT = 15.22          # "ochib"          and bounce off it
P_GOT = 15.46          # "bermasligi"     the AI gets only a blurred cup and a "?"
P_BACK = 15.70         # the footage window flies back in
FACE2 = 483 / FPS      # jump cut 16.116: his full shot
# "one word", on his face
H2_PILL = 16.44        # "koʻrsatma"
H2_WORDS = [("koʻrsatma", 16.50, 16.96), ("=", 17.16, 17.22), ("prompt", 17.32, 17.56)]
H2_ONE = 18.74         # "bitta"
H2_OUT = 20.02         # "boʻladi"
# FIKR, light stage
T_IN = 612 / FPS       # jump cut 20.42: hard cut to the stage, a caret blinks
T_SLAM = 21.00         # "FIKR" 21.06: the letters slam in, 0.06 s apart
T_HOPS = [21.88, 22.34, 22.66, 22.96]    # "F" "I" "K" "R" spoken
T_DIM = 24.26          # "oxirgi"
T_ARROW = 24.30
T_RBUMP = 24.66        # "harfidan"
T_DIVE = 25.04         # "boshlaymiz": dive into the R
T_DIVE_END = 25.50
# R: Rol, coral
R_TITLE = 25.72        # "R" 25.76
R_REST = (26.50, 26.70)   # "rol"
R_Q = [("Sunʼiy", 26.96, 27.22), ("intellekt", 27.22, 27.54), ("sizga", 27.54, 27.76), ("kim", 27.84, 27.98),
       ("boʻlib", 28.02, 28.22), ("javob", 28.26, 28.46), ("bersin?", 28.50, 28.84)]
R_DOCK = 27.50
R_REEL = 27.80         # "kim": the role reel comes in spinning
R_STOPS = [28.92, 29.58, 30.30, 32.33]   # "Doktormi" "oʻqituvchimi" "SMM" "oʻrtogʻingizmi"
R_OUT = 987 / FPS      # jump cut 32.93: back to him
# tone, on his face
TONE_IN = 34.30        # "aynan"
TONE_KEYS = [(34.30, 0.14), (34.78, 0.14), (35.27, 0.90), (35.88, 0.30), (36.30, 0.66)]
TONE_OUT = 36.62
# R example, split: his video tile + the prompt box
RS_IN = 1107 / FPS     # jump cut 36.94
RS_COMP = 37.05        # "Misol"
RS_WORDS = [("Sen", 38.97, 39.21), ("tajribali", 39.29, 39.81), ("SMM", 39.93, 40.27), ("mutaxassisisan.", 40.31, 41.01)]
RS_ICON = 39.90        # "SMM": the megaphone
RS_OK = 41.25          # "yozdim"
# K: Kontekst, amber
K_WIPE = 41.62         # "Keyingi": the amber page slides in from the right
K_TITLE = 42.60        # "K" 42.67
K_REST = (43.07, 43.57)   # "kontekst"
K_DOCK = 43.80
K_WHO = 44.46          # "kimligingizni"
K_WHY = 45.42          # "nimaga"
K_COMP = 46.80
K_INTO = 47.19         # "yozasiz": the chips fly into the K row
K_OUT = 1427 / FPS     # jump cut 47.61
# more information, on his face
B_IN = 47.78           # "joyda"
B_CHIPS = [48.06, 48.74, 49.16]          # "koʻpincha" "koʻproq" "maʼlumot"
B_ON = 52.25           # "yaxshiroq tushunib"
B_OUT = 52.92
# K example, amber
KE_IN = 1597 / FPS     # jump cut 53.29: tight on the coffee cup
KE_COMP = 54.10
KE_MAP = 54.47         # "Toshkentda": pull back onto the map
KE_CAFE = 55.31        # "kofexonam": the café pin + place card
KE_STUD = 56.86        # "talabalar": students pop round the pin
KE_WORDS = [("Toshkentda", 54.47, 54.91), ("kichik", 54.97, 55.23), ("kofexonam", 55.31, 55.85), ("bor", 55.89, 56.09),
            ("va", 56.15, 56.21), ("mijozlarim", 56.27, 56.85), ("talabalar.", 56.91, 57.43)]
KE_OK = 57.79          # "yozdim"
# I: Instruksiya, teal
I_WIPE = 1744 / FPS    # jump cut 58.19: the teal page slides up
I_CURSOR = 59.15       # "I" 59.21: a giant text cursor blinks
I_REST = (59.53, 60.09)   # "instruksiya"
I_DOCK = 60.40
I_TASK = 61.60         # "vazifangiz"
I_OUT = 1866 / FPS     # jump cut 62.26
# write / draw / build, on his face
Q_IN = 63.47           # "nima qilib bersin?"
TOOLS = [("writing_hand", 64.24, (840, 560)), ("artist_palette", 64.94, (3000, 520)), ("hammer_and_wrench", 65.90, (3260, 1010))]
PILL_IN = 67.12        # "mana shu joyda"
TOOLS_INTO = 67.32
# I example, teal: the pill grows into the prompt box
IE_IN = 2046 / FPS     # jump cut 68.27
IE_WORDS = [("Yangi", 69.65, 69.93), ("kofe", 69.99, 70.25), ("taʼmi", 70.29, 70.51), ("uchun", 70.57, 70.79), ("Instagram", 70.93, 71.39),
            ("post", 71.43, 71.65), ("yozib", 71.69, 71.93), ("ber.", 71.95, 72.05)]
IE_IG = 70.90
IE_OK = 72.39
# F: Format, blue
F_WIPE = 2182 / FPS    # jump cut 72.81: the blue page slides in from the left
F_TITLE = 73.78        # "F" 73.83
F_REST = (74.31, 74.71)   # "format"
F_MORPH = 75.05        # "AI beradigan": the F turns into a page layout
F_FORMS = [(75.83, "para"), (76.11, "list"), (76.47, "table"), (76.95, "post")]
F_SWITCH = 77.05       # "va qancha"
F_LONG = 77.19
F_SHORT = 77.57        # "uzunlikda"
F_COMP = 2351 / FPS    # jump cut 78.45: the prompt box slides up
F_ROW = [("Post shaklida,", 78.60, 79.10), ("5 qatordan oshmasin,", 79.15, 79.85), ("uslubi — referensdagidek.", 80.80, 81.50)]
F_REF = 79.86          # "referens"
F_ATTACH = 81.08       # "joylaysiz"
# payoff, light
PY_IN = 2445 / FPS     # jump cut 81.58
PY_SEND = 81.85        # "intellekt": the cursor clicks send
PY_POST = 82.33        # "xohlagan"
PY_IMG = 82.71         # "natijani"
PY_LIKES = 83.21       # "chiqarib"
PY_OK = 83.55          # "beradi"
PY_OUT = 2516 / FPS    # jump cut 83.95
# "you don't need a smart model", on his face
M_IN = 86.90           # "aqlli model"
M_STRIKE = 87.83       # "emas"
M_OUT = 88.14
# the end card, light
E_IN = 88.27           # "balki"
E_FILL = [88.78, 88.94, 89.10, 89.26]    # the slots fill: R, K, I, F
E_SUB = [("=", 89.00, 89.06), ("toʻgʻri", 89.07, 89.35), ("koʻrsatma", 89.39, 89.83)]
E_OK = 90.28           # "kerak"

MOVES = [(P_IN, P_IN + 0.5, 10), (P_GRID, P_GRID + 0.5, 4), (P_GOOGLE, P_GOOGLE + 0.34, 6), (P_MORPH, P_MORPH + 0.4, 8),
         (P_SEND, P_SEND + 0.4, 8), (P_REPLY, P_REPLY + 0.3, 6), (P_NO, P_NO + 0.25, 4), (P_WHY, P_WHY + 0.42, 12),
         (P_BOX, P_BOX + 0.32, 4), (P_HEAD, P_HEAD + 0.5, 6), (P_FLY, P_GOT + 0.5, 6), (P_BACK, FACE2, 12), (H2_PILL, H2_PILL + 0.3, 4), (H2_ONE, H2_ONE + 0.3, 4), (H2_OUT, H2_OUT + 0.25, 4),
         (T_SLAM, T_SLAM + 0.4, 8)] + [(h, h + 0.27, 4) for h in T_HOPS] + [
         (T_ARROW, T_RBUMP + 0.2, 4), (T_DIVE, T_DIVE_END, 14), (R_TITLE, R_TITLE + 0.25, 6), (R_DOCK, R_DOCK + 0.42, 8),
         (R_REEL, R_STOPS[-1] + 0.4, 6), (TONE_IN, TONE_IN + 0.3, 4), (TONE_KEYS[1][0], TONE_KEYS[-1][0] + 0.2, 4), (TONE_OUT, TONE_OUT + 0.25, 4),
         (RS_IN, RS_IN + 0.46, 10), (RS_COMP, RS_COMP + 0.42, 6), (RS_ICON, RS_ICON + 0.3, 4), (K_WIPE, K_WIPE + 0.42, 12),
         (K_TITLE, K_TITLE + 0.25, 6), (K_DOCK, K_DOCK + 0.42, 8), (K_WHO, K_WHO + 0.3, 4), (K_WHY, K_WHY + 0.3, 4),
         (K_COMP, K_INTO + 0.42, 8), (B_IN, B_IN + 0.3, 4)] + [(b, b + 0.3, 4) for b in B_CHIPS] + [
         (B_ON, B_ON + 0.3, 4), (B_OUT, B_OUT + 0.25, 4), (KE_COMP, KE_COMP + 0.4, 6), (KE_MAP, KE_MAP + 0.7, 8), (KE_CAFE, KE_CAFE + 0.4, 6),
         (KE_STUD, KE_STUD + 0.4, 4), (I_WIPE, I_WIPE + 0.42, 12), (I_DOCK, I_DOCK + 0.42, 8), (I_TASK, I_TASK + 0.35, 6),
         (Q_IN, Q_IN + 0.3, 4)] + [(tt, tt + 0.3, 4) for _, tt, _ in TOOLS] + [
         (PILL_IN, TOOLS_INTO + 0.6, 8), (IE_IN, IE_IN + 0.62, 12), (IE_IG, IE_IG + 0.3, 4), (F_WIPE, F_WIPE + 0.42, 12),
         (F_TITLE, F_TITLE + 0.25, 6), (F_MORPH, F_MORPH + 0.5, 8)] + [(ft, ft + 0.26, 6) for ft, _ in F_FORMS] + [
         (F_SWITCH, F_SHORT + 0.3, 6), (F_COMP, F_COMP + 0.45, 10), (F_REF, F_REF + 0.4, 6), (F_ATTACH, F_ATTACH + 0.42, 8),
         (PY_IN, PY_IN + 0.45, 12), (PY_SEND - 0.3, PY_POST + 0.4, 8), (PY_IMG, PY_IMG + 0.3, 4), (PY_LIKES, PY_OK + 0.3, 4),
         (M_IN, M_IN + 0.3, 4), (M_STRIKE, M_STRIKE + 0.25, 6), (M_OUT, M_OUT + 0.22, 4), (E_IN, E_IN + 0.46, 12),
         (E_FILL[0], E_FILL[-1] + 0.3, 4), (E_OK, E_OK + 0.3, 4)]

SFX = [  # (time, kind, peak dB, pan): one small sound per key arrival, about 40 in 90 s
    (H_90 + 0.03, "pop", -28, 0.45), (H_OK, "ding", -30, -0.45),
    (P_IN, "swish", -30, -0.3), (P_SEND, "click", -27, 0.2), (P_NO, "thump", -27, 0.0), (P_BOX + 0.03, "pop", -29, 0.0),
    (P_BACK, "swish", -30, 0.0), (H2_ONE + 0.03, "pop", -28, 0.45),
    (T_SLAM + 0.06, "thump", -26, 0.0), (T_DIVE + 0.1, "swish", -29, 0.3)] + [(s, "clunk", -28, 0.0) for s in R_STOPS] + [
    (TONE_IN + 0.03, "pop", -29, 0.45), (RS_IN, "swish", -30, -0.4), (RS_OK, "ding", -30, 0.3),
    (K_WIPE, "swish", -29, 0.4), (K_WHO + 0.03, "pop", -29, -0.3), (K_WHY + 0.03, "pop", -29, 0.3),
    (B_ON, "ding", -29, 0.45), (KE_CAFE + 0.03, "pop", -29, 0.2), (KE_OK, "ding", -30, 0.0),
    (I_WIPE, "swish", -29, 0.0), (I_TASK + 0.03, "pop", -29, 0.0)] + [
    (tt + 0.03, "pop", -28, -0.45 if p[0] < 1920 else 0.45) for _, tt, p in TOOLS] + [
    (IE_IN + 0.05, "swish", -29, 0.0), (IE_OK, "ding", -30, 0.3),
    (F_WIPE, "swish", -29, -0.4), (F_SHORT, "click", -28, 0.0), (F_ATTACH + 0.3, "clunk", -29, -0.2),
    (PY_SEND, "click", -26, -0.3), (PY_LIKES, "pop", -30, 0.4), (PY_OK, "ding", -28, 0.4),
    (M_STRIKE, "scratch", -30, -0.45), (E_IN, "swish", -29, 0.0), (E_OK, "ding", -28, 0.0)]

# ---------------------------------------------------------------- palette and type
INK, SUB, HAIR, CARD = (20, 20, 20), (112, 110, 104), (226, 224, 218), (255, 255, 255)
GHOST = (196, 193, 186)
LET = {"R": (240, 94, 64), "K": (244, 172, 36), "I": (24, 164, 138), "F": (58, 104, 230)}
GREEN, RED = (34, 158, 88), (222, 52, 44)
GOOGLE = [(66, 133, 244), (234, 67, 53), (251, 188, 5), (66, 133, 244), (52, 168, 83), (234, 67, 53)]
WORDS = {"R": "Rol", "K": "Kontekst", "I": "Instruksiya", "F": "Format"}

TF = {k: skia.Typeface.MakeFromFile(f"{SP}/fonts/{v}.ttf") for k, v in {
    "xb": "InterDisplay-ExtraBold", "bold": "InterDisplay-Bold", "dsb": "InterDisplay-SemiBold",
    "med": "Inter-Medium", "reg": "Inter-Regular", "sb": "Inter-SemiBold",
    "gs": "GoogleSansFlex-500", "gsr": "GoogleSansFlex-400"}.items()}
_FONTS, _IMGS = {}, {}


# ---------------------------------------------------------------- easing + paint
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lerp(a, b, k):
    return a + (b - a) * k


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease_in_out(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_out(x):
    return 1 - (1 - clamp(x)) ** 3


def ease_in(x):
    return clamp(x) ** 3


def ease_out_back(x, back=1.7):
    x = clamp(x)
    return 1 + (back + 1) * (x - 1) ** 3 + back * (x - 1) ** 2


def prog(t, t0, dur):
    return clamp((t - t0) / dur)


def bump(t, t0, amp, dur=0.26):
    x = (t - t0) / dur
    return amp * math.sin(math.pi * x) if 0 <= x <= 1 else 0.0


def keys(t, table):
    if t <= table[0][0]:
        return table[0][1]
    for (t0, v0), (t1, v1) in zip(table, table[1:]):
        if t < t1:
            return lerp(v0, v1, ease_in_out((t - t0) / (t1 - t0)))
    return table[-1][1]


def col(rgb, a=1.0):
    return skia.ColorSetARGB(int(255 * clamp(a)), *rgb)


def mix(a, b, k):
    return tuple(int(lerp(x, y, k)) for x, y in zip(a, b))


def paint(rgb, a=1.0, **kw):
    return skia.Paint(Color=col(rgb, a), AntiAlias=True, **kw)


def stroke(rgb, w, a=1.0, **kw):
    kw.setdefault("StrokeCap", skia.Paint.kRound_Cap)
    kw.setdefault("StrokeJoin", skia.Paint.kRound_Join)
    return paint(rgb, a, Style=skia.Paint.kStroke_Style, StrokeWidth=w, **kw)


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


def shadow(c, rr, a=0.16, sigma=60, dy=30):
    if a <= 0:
        return
    r2 = skia.RRect(rr)
    r2.offset(0, dy)
    c.drawRRect(r2, paint((0, 0, 0), a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sigma)))


def card(c, x, y, w, h, r=60, a=1.0, sh=0.16, rgb=CARD):
    rr = rrect(x, y, w, h, r)
    shadow(c, rr, sh * a)
    c.drawRRect(rr, paint(rgb, a))
    return rr


def font(kind, size):
    key = (kind, round(size, 1))
    if key not in _FONTS:
        f = skia.Font(TF[kind], size)
        f.setSubpixel(True)
        f.setHinting(skia.FontHinting.kNone)
        f.setLinearMetrics(True)
        _FONTS[key] = f
    return _FONTS[key]


def tw(s, kind, size):
    return font(kind, size).measureText(s)


def text(c, s, x, base, kind, size, rgb=INK, a=1.0):
    if s:
        c.drawString(s, x, base, font(kind, size), paint(rgb, a))


def ctext(c, s, cx, base, kind, size, rgb=INK, a=1.0):
    text(c, s, cx - tw(s, kind, size) / 2, base, kind, size, rgb, a)


def typed(words, t, speed=0.9):
    """the visible part of a line typed word by word on the spoken words; (string, done)"""
    out = []
    for w, t0, t1 in words:
        if t < t0:
            break
        n = len(w) if t >= t0 + (t1 - t0) * speed else int(math.ceil(len(w) * (t - t0) / ((t1 - t0) * speed)))
        out.append(w[:max(1, n)])
        if n < len(w):
            return " ".join(out), False
    return " ".join(out), t >= words[-1][1]


def fit(s, kind, size, max_w):
    if tw(s, kind, size) <= max_w:
        return s
    while s and tw(s + "…", kind, size) > max_w:
        s = s[:-1]
    return s.rstrip(" ,") + "…"


def image(name, sub="ic"):
    key = (sub, name)
    if key not in _IMGS:
        arr = np.array(Image.open(f"{SP}/assets/{sub}/{name}.png").convert("RGBA"))
        _IMGS[key] = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return _IMGS[key]


SAMPLING = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def sprite(c, name, cx, cy, size, a=1.0, sh=0.30, grey=0.0, blur=0.0):
    im = image(name)
    k = size / max(im.width(), im.height())
    w, h = im.width() * k, im.height() * k
    p = skia.Paint(AntiAlias=True, Alphaf=clamp(a))
    filt = None
    if sh > 0:
        filt = skia.ImageFilters.DropShadow(0, size * 0.03, size * 0.04, size * 0.04, col((0, 0, 0), sh))
    if blur > 0:
        b = skia.ImageFilters.Blur(blur, blur)
        filt = b if filt is None else skia.ImageFilters.Compose(filt, b)
    if filt is not None:
        p.setImageFilter(filt)
    if grey > 0:
        g = grey
        m = [lerp(1, 0.3, g), 0.59 * g, 0.11 * g, 0, 0,
             0.3 * g, lerp(1, 0.59, g), 0.11 * g, 0, 0,
             0.3 * g, 0.59 * g, lerp(1, 0.11, g), 0, 0,
             0, 0, 0, 1, 0]
        p.setColorFilter(skia.ColorFilters.Matrix(m))
    c.drawImageRect(im, skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), SAMPLING, p)


def popped(c, x, y, t, t0, fn, twist=-8.0, dur=0.30, t_out=None, out=0.22, s0=0.45, scale=1.0):
    """a pop with a settling twist and an optional shrink-out; fn draws around the origin"""
    k = (t - t0) / dur
    if k <= 0 or (t_out is not None and t >= t_out + out):
        return
    s = lerp(s0, 1.0, ease_out_back(k, 2.0)) * scale
    a = clamp(k / 0.28)
    if t_out is not None and t > t_out:
        ko = (t - t_out) / out
        s *= 1 - ease_in(ko)
        a *= 1 - clamp((ko - 0.5) * 2)
    c.save()
    c.translate(x, y)
    c.rotate(twist * (1 - ease_out(k)))
    c.scale(s, s)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    fn(c)
    if a < 0.999:
        c.restore()
    c.restore()


def tick_path(cx, cy, r):
    p = skia.Path()
    p.moveTo(cx - r * 0.42, cy + r * 0.02)
    p.lineTo(cx - r * 0.12, cy + r * 0.32)
    p.lineTo(cx + r * 0.46, cy - r * 0.30)
    return p


def draw_on(c, path, pnt, k):
    if k <= 0:
        return
    if k < 1:
        m = skia.PathMeasure(path, False)
        total = 0.0
        while True:
            total += m.getLength()
            if not m.nextContour():
                break
        pnt.setPathEffect(skia.DashPathEffect.Make([total * k, total + 10], 0))
    c.drawPath(path, pnt)


def stamp(c, x, y, r, t, t0, rgb=GREEN, cross=False, fg=CARD):
    """a disc with a ✓ or ✗ that lands 1.7 -> 1 with a small pulse"""
    k = clamp((t - t0) / 0.14)
    if k <= 0:
        return
    s = lerp(1.7, 1.0, ease_in(k)) + bump(t, t0 + 0.14, 0.06, 0.2)
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.saveLayerAlpha(None, int(255 * smooth(k * 2)))
    c.drawCircle(0, r * 0.08, r, paint((0, 0, 0), 0.22, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * 0.2)))
    c.drawCircle(0, 0, r, paint(rgb))
    d = clamp((t - t0 - 0.05) / 0.14)
    if cross:
        for i, (a, b) in enumerate((((-1, -1), (1, 1)), ((1, -1), (-1, 1)))):
            p = skia.Path()
            p.moveTo(a[0] * r * 0.38, a[1] * r * 0.38)
            p.lineTo(b[0] * r * 0.38, b[1] * r * 0.38)
            draw_on(c, p, stroke(fg, r * 0.2), clamp(d * 2 - i))
    else:
        draw_on(c, tick_path(0, 0, r), stroke(fg, r * 0.2), d)
    c.restore()
    c.restore()


def caret_on(t):
    return (t * 2.0) % 1.0 < 0.62


# ---------------------------------------------------------------- stages
_STAGES = {}


def stage_img(name):
    if name not in _STAGES:
        arr = np.array(Image.open(f"{SP}/assets/stage/{name}.png").convert("RGBA"))
        _STAGES[name] = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kOpaque_AlphaType)
    return _STAGES[name]


def draw_stage(c, name):
    c.drawImage(stage_img(name), 0, 0)


def on_colour(name):
    return name in LET


def slide_panel(c, t, t0, dur, frm, draw_under, draw_new):
    """the next page slides over the current one from one side, with a soft shadow on its leading edge"""
    k = ease_in_out((t - t0) / dur)
    if k <= 0:
        draw_under(c)
        return
    if k < 1:
        draw_under(c)
    dx = {"right": W, "left": -W, "bottom": 0}[frm] * (1 - k)
    dy = {"right": 0, "left": 0, "bottom": H}[frm] * (1 - k)
    c.save()
    c.translate(dx, dy)
    if k < 1:
        # shadow strip on the leading edge
        sh = paint((0, 0, 0), 0.30, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60))
        if frm == "right":
            c.drawRect(skia.Rect.MakeXYWH(-40, 0, 80, H), sh)
        elif frm == "left":
            c.drawRect(skia.Rect.MakeXYWH(W - 40, 0, 80, H), sh)
        else:
            c.drawRect(skia.Rect.MakeXYWH(0, -40, W, 80), sh)
        c.clipRect(skia.Rect.MakeWH(W, H))
    draw_new(c)
    c.restore()


# ---------------------------------------------------------------- his video
def draw_video(c, src, dst, crop=(0, 0, W, H), r=0.0, sh=0.0):
    x, y, w, h = dst
    rr = rrect(x, y, w, h, r)
    if sh > 0:
        shadow(c, rr, sh, 70, 40)
    c.save()
    if r > 0:
        c.clipRRect(rr, skia.ClipOp.kIntersect, True)
    c.drawImageRect(src, skia.Rect.MakeLTRB(*crop), skia.Rect.MakeXYWH(x, y, w, h), SAMPLING, None)
    c.restore()


def window_rect(k, target):
    """full frame (k = 0) to a target (x, y, w, h), keeping the image unstretched"""
    tx, ty, tw_, th_ = target
    return (lerp(0, tx, k), lerp(0, ty, k), lerp(W, tw_, k), lerp(H, th_, k))


WIN = (1100, 600, 1640, 923)      # the window his video shrinks into on the way out / back in


# ---------------------------------------------------------------- shared UI
def navigator(c, active, colour_stage, alpha=1.0, all_lit=False):
    if alpha <= 0:
        return
    c.saveLayerAlpha(None, int(255 * alpha))
    x = 250
    for ch in "FIKR":
        rr = rrect(x, 150, 120, 120, 34)
        lit = all_lit or ch == active
        if lit:
            c.drawRRect(rr, paint(INK if colour_stage else LET[ch]))
            ctext(c, ch, x + 60, 238, "xb", 78, CARD)
        elif colour_stage:
            c.drawRRect(rr, paint(CARD, 0.24))
            ctext(c, ch, x + 60, 238, "xb", 78, CARD, 0.92)
        else:
            c.drawRRect(rr, paint(HAIR))
            ctext(c, ch, x + 60, 238, "xb", 78, LET[ch], 0.6)
        x += 145
    c.restore()


def title_layout(word, size):
    return tw(word, "xb", size), tw(word[0], "xb", size)


def draw_title(c, letter, x, base, size, k_rest, initial_rgb, rest_rgb, a=1.0):
    """the section word with its initial in colour; the rest types on over k_rest"""
    word = WORDS[letter]
    text(c, word[0], x, base, "xb", size, initial_rgb, a)
    rest = word[1:]
    n = int(math.ceil(len(rest) * clamp(k_rest)))
    if n > 0:
        text(c, rest[:n], x + tw(word[0], "xb", size) - size * 0.012, base, "xb", size, rest_rgb, a)


def section_title(c, t, letter, t_in, rest, t_dock, colour_stage=True, size_big=None, base_big=1220):
    """big centred word -> docked header under the navigator (x 250, baseline 560, 240 px)"""
    word = WORDS[letter]
    if size_big is None:
        size_big = min(760, 3200 / (tw(word, "xb", 100) / 100))
    wbig = tw(word, "xb", size_big)
    kd = ease_in_out((t - t_dock) / 0.42)
    size = lerp(size_big, 240, kd)
    x = lerp(1920 - wbig / 2, 250, kd)
    base = lerp(base_big, 560, kd)
    k_in = prog(t, t_in, 0.2)
    if k_in <= 0:
        return
    s = lerp(1.35, 1.0, ease_out(k_in))
    c.save()
    c.translate(x + tw(word[0], "xb", size) / 2, base - size * 0.36)
    c.scale(s, s)
    c.translate(-(x + tw(word[0], "xb", size) / 2), -(base - size * 0.36))
    k_rest = prog(t, rest[0], max(0.12, rest[1] - rest[0]))
    draw_title(c, letter, x, base, size, k_rest, CARD if colour_stage else LET[letter], INK, smooth(k_in * 1.6))
    c.restore()


def chip(c, letter, x, y, size, filled=True, rgb=None):
    s = size * 1.36
    rgb = rgb or LET[letter]
    if filled:
        c.drawRRect(rrect(x, y, s, s, s * 0.28), paint(rgb))
        ctext(c, letter, x + s / 2, y + s * 0.73, "xb", size * 0.9, CARD)
    else:
        dash = stroke(GHOST, 4, PathEffect=skia.DashPathEffect.Make([18, 14], 0), StrokeCap=skia.Paint.kButt_Cap)
        c.drawRRect(rrect(x, y + 6, s, s - 12, s * 0.28), dash)
        ctext(c, letter, x + s / 2, y + s * 0.7, "xb", size * 0.8, GHOST)


def send_button(c, bx, by, r, press=0.0, rgb=INK, fg=CARD):
    s = 1 - 0.12 * press
    c.save()
    c.translate(bx, by)
    c.scale(s, s)
    c.drawCircle(0, 0, r, paint(rgb))
    ap = skia.Path()
    ap.moveTo(0, r * 0.5)
    ap.lineTo(0, -r * 0.45)
    ap.moveTo(-r * 0.42, -r * 0.05)
    ap.lineTo(0, -r * 0.47)
    ap.lineTo(r * 0.42, -r * 0.05)
    c.drawPath(ap, stroke(fg, r * 0.19))
    c.restore()


def composer(c, x, y, w, rows, t, size=78, oks=(), attach=None, send_press=0.0, a=1.0, sh=0.16):
    """the prompt box. rows: list of (letter, kind, payload): kind 'dashed' (payload = placeholder), 'full' (text),
    'typing' (word list). oks: {letter: t_ok}. attach: (k, label) for the reference chip row. Returns its height."""
    row_h = int(size * 1.62)
    pad_top, pad_bot = 70, 150 if attach is None else 260
    hgt = pad_top + len(rows) * row_h + pad_bot - 40
    rr = rrect(x, y, w, hgt, 72)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    shadow(c, rr, sh, 70, 36)
    c.drawRRect(rr, paint(CARD))
    ry = y + pad_top
    chip_s = size * 1.36
    tx = x + 64 + chip_s + 46
    max_w = w - (tx - x) - 220
    for lt, kind, payload in rows:
        if kind == "dashed":
            chip(c, lt, x + 64, ry, size, filled=False)
            text(c, payload + " …", tx, ry + chip_s * 0.7, "med", size * 0.88, GHOST)
        else:
            chip(c, lt, x + 64, ry, size)
            if kind == "typing":
                s, done = typed(payload, t)
                s_fit = fit(s, "med", size, max_w)
                text(c, s_fit, tx, ry + chip_s * 0.73, "med", size, INK)
                if not (lt in oks and t >= oks[lt]) and caret_on(t):
                    cx = tx + tw(s_fit, "med", size) + 14
                    c.drawRect(skia.Rect.MakeXYWH(cx, ry + chip_s * 0.1, 7, chip_s * 0.8), paint(LET[lt]))
            else:
                text(c, fit(payload, "med", size, max_w), tx, ry + chip_s * 0.73, "med", size, INK)
        if lt in oks:
            stamp(c, x + w - 120, ry + chip_s / 2, chip_s * 0.42, t, oks[lt])
        ry += row_h
    if attach is not None:
        k, label = attach
        if k > 0:
            ax, ay = x + 64, ry + 10
            aw = tw(label, "sb", size * 0.8) + 190
            c.save()
            c.translate(ax, ay + 60)
            c.scale(lerp(0.6, 1, ease_out_back(k)), lerp(0.6, 1, ease_out_back(k)))
            c.saveLayerAlpha(None, int(255 * clamp(k * 2)))
            c.drawRRect(rrect(0, -60, aw, 120, 40), paint((240, 238, 232)))
            sprite(c, "paperclip", 70, 0, 80, sh=0.0)
            text(c, label, 130, size * 0.28, "sb", size * 0.8, INK)
            c.restore()
            c.restore()
    send_button(c, x + w - 140, y + hgt - 130, 80, send_press)
    if a < 0.999:
        c.restore()
    return hgt


def cursor(c, x, y, s=1.0, press=0.0):
    """a macOS-style arrow pointer, tip at (x, y)"""
    p = skia.Path()
    pts = [(0, 0), (0, 92), (24, 70), (40, 110), (58, 102), (42, 64), (74, 64)]
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    c.save()
    c.translate(x, y)
    c.scale(s * (1 - 0.1 * press) * 1.6, s * (1 - 0.1 * press) * 1.6)
    c.drawPath(p, paint((0, 0, 0), 0.25, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4)))
    c.drawPath(p, paint(INK))
    c.drawPath(p, stroke(CARD, 6))
    c.restore()


# ---------------------------------------------------------------- the hook (face)
def draw_hook(c, t):
    # right of the head: the 90-second card with a ring that starts running down
    def timer(cc):
        card(cc, -280, -320, 560, 640, 64)
        cc.drawCircle(0, -40, 190, stroke(HAIR, 26))
        k = 1 - t / END
        oval = skia.Rect.MakeXYWH(-190, -230, 380, 380)
        pth = skia.Path()
        pth.addArc(oval, -90, 360 * k)
        cc.drawPath(pth, stroke(INK, 26))
        ctext(cc, "90", 0, 30, "xb", 200, INK)
        ctext(cc, "sekund", 0, 250, "sb", 76, SUB)
    popped(c, 3060, 640, t, H_90, timer, twist=8, t_out=H_OUT, scale=1.15)

    # left of the head: a prompt pill types "toʻgʻri prompt"
    def pill(cc):
        s, done = typed(H_PILL_WORDS, t)
        card(cc, -540, -95, 1080, 190, 95)
        text(cc, s, -470, 32, "med", 92, INK)
        if not done and caret_on(t):
            cc.drawRect(skia.Rect.MakeXYWH(-470 + tw(s, "med", 92) + 12, -48, 7, 100), paint(LET["R"]))
        stamp(cc, 455, 0, 62, t, H_OK)
    popped(c, 840, 820, t, H_PILL, pill, twist=-6, t_out=H_OUT)


# ---------------------------------------------------------------- the problem (light stage)
def grid_state(t):
    return prog(t, P_90, P_90_LAND - P_90)


def draw_problem_grid(c, t, a=1.0):
    if a <= 0:
        return
    c.saveLayerAlpha(None, int(255 * a))
    sq, gap = 62, 16
    x0, y0 = 330, 330
    fill = grid_state(t)
    for i in range(100):
        r_, c_ = divmod(i, 10)
        kb = prog(t, P_GRID + (r_ + c_) * 0.022, 0.16)
        if kb <= 0:
            continue
        s = ease_out_back(kb, 1.8)
        on = i < 90 and fill * 90 > i
        x, y = x0 + c_ * (sq + gap) + sq / 2, y0 + r_ * (sq + gap) + sq / 2
        c.drawRRect(rrect(x - sq * s / 2, y - sq * s / 2, sq * s, sq * s, 14 * s), paint(INK if on else HAIR))
    k = prog(t, P_90 - 0.06, 0.22)
    if k > 0:
        n = int(round(90 * ease_out(fill)))
        text(c, f"{n}%", 1180, 760 + 40 * (1 - ease_out(k)), "xb", 470, INK, smooth(k * 1.5))
    k2 = prog(t, P_ODAM, 0.25)
    if k2 > 0:
        text(c, "odam", 1200, 930 + 30 * (1 - ease_out(k2)), "med", 120, SUB, smooth(k2 * 1.5))
    c.restore()


def chat_avatar(c, x, y, r):
    c.drawCircle(x, y, r, paint(INK))
    ctext(c, "AI", x, y + r * 0.34, "xb", r * 0.9, CARD)


BLAND = ["Kofe — hayotimizning bir qismi.", "Har kuni kofe iching! #kofe"]


def draw_problem_chat(c, t):
    """Google bar -> AI chat box -> sent -> bland reply -> ✗"""
    # the Google wordmark
    kg = prog(t, P_GOOGLE, 0.32)
    km = ease_in_out(prog(t, P_MORPH, 0.36))
    if kg > 0 and km < 1:
        a = smooth(kg * 1.5) * (1 - km)
        dy = 120 * (1 - ease_out(kg)) - 160 * km
        gf = font("gs", 250)
        word = "Google"
        x = 2650 - gf.measureText(word) / 2
        for ch, rgb in zip(word, GOOGLE):
            c.drawString(ch, x, 1330 + dy, gf, paint(rgb, a))
            x += gf.measureText(ch)
    if kg <= 0:
        return
    # the bar: Google pill -> chat composer at the bottom of the chat column
    bx0, by0, bw0, bh0, br0 = 1650, 1440, 2000, 210, 105
    bx1, by1, bw1, bh1, br1 = 920, 1700, 2000, 240, 120
    bx, by, bw, bh, br = (lerp(v0, v1, km) for v0, v1 in zip((bx0, by0, bw0, bh0, br0), (bx1, by1, bw1, bh1, br1)))
    by += 120 * (1 - ease_out(kg))
    a = smooth(kg * 1.5)
    rr = rrect(bx, by, bw, bh, br)
    shadow(c, rr, 0.14 * a, 40, 18)
    c.drawRRect(rr, paint(CARD, a))
    c.drawRRect(rr, stroke(HAIR, 3, a))
    my = by + bh / 2
    if km < 1:   # the magnifier fades as it becomes a chat box
        aa = a * (1 - km)
        c.drawCircle(bx + 120, my - 8, 34, stroke((150, 150, 150), 10, aa))
        lp = skia.Path()
        lp.moveTo(bx + 144, my + 16)
        lp.lineTo(bx + 172, my + 44)
        c.drawPath(lp, stroke((150, 150, 150), 10, aa))
    # the two words: typed, then sent as a user message
    q = "kofe post"
    n = int(round(len(q) * prog(t, P_TYPE[0], P_TYPE[1] - P_TYPE[0])))
    ks = ease_in_out(prog(t, P_SEND, 0.34))
    qx = lerp(bx + 210, bx + 90, km)
    if ks < 1 and n > 0:
        text(c, q[:n], qx, my + 32, "gsr" if km < 0.5 else "med", 96, INK, a * (1 - ks))
        if n < len(q) or (t < P_SEND and caret_on(t)):
            c.drawRect(skia.Rect.MakeXYWH(qx + tw(q[:n], "med", 96) + 14, my - 50, 6, 104), paint((66, 133, 244) if km < 0.5 else INK, a * (1 - ks)))
    if km > 0:
        send_button(c, bx + bw - 120, my, 72, press=bump(t, P_SEND, 1.0, 0.2), rgb=INK)
    # the user bubble, right aligned at the top of the column
    if ks > 0:
        uw = tw(q, "med", 110) + 160
        ux, uy = 2920 - uw, lerp(my - 80, 300, ks)
        c.drawRRect(rrect(ux, uy, uw, 170, 85), paint((233, 231, 225)))
        text(c, q, ux + 80, uy + 122, "med", 110, INK)
    # the reply: avatar, two bland lines, a grey picture
    kr = prog(t, P_REPLY, 0.3)
    if kr > 0:
        dim = smooth(prog(t, P_NO, 0.2))
        c.saveLayerAlpha(None, int(255 * smooth(kr * 1.6) * lerp(1, 0.55, dim)))
        sx = bump(t, P_NO, 1.0, 0.3) * 14 * math.sin((t - P_NO) * 60)
        c.translate(sx, 60 * (1 - ease_out(kr)))
        chat_avatar(c, 990, 640, 72)
        lines = BLAND
        total = sum(len(l) for l in lines)
        shown = int(total * prog(t, P_REPLY + 0.06, 0.9))
        y = 676
        for l in lines:
            k = max(0, min(len(l), shown))
            text(c, l[:k], 1110, y, "med", 100, INK)
            shown -= len(l)
            y += 140
        kp = prog(t, P_REPLY + 0.5, 0.3)
        if kp > 0:
            c.drawRRect(rrect(1110, 920, 900, 560, 44), paint((232, 230, 224), smooth(kp * 1.5)))
            sprite(c, "coffee", 1560, 1200, 400, a=0.55 * smooth(kp * 1.5), sh=0.0, grey=1.0)
        c.restore()
        stamp(c, 1110 + tw(BLAND[0], "med", 100) + 190, 640, 104, t, P_NO, RED, cross=True)


def head_items():
    """what you have in mind: (name, x, y, size) on the left card"""
    return [("coffee", 700, 960, 500), ("student", 1210, 740, 300), ("chip", 1060, 1330, 0), ("ig", 520, 1470, 190)]


def draw_ig_glyph(c, x, y, s, rgb=INK, a=1.0):
    c.drawRRect(rrect(x - s / 2, y - s / 2, s, s, s * 0.28), stroke(rgb, s * 0.09, a))
    c.drawCircle(x, y, s * 0.22, stroke(rgb, s * 0.09, a))
    c.drawCircle(x + s * 0.27, y - s * 0.27, s * 0.055, paint(rgb, a))


def draw_head_item(c, name, x, y, size, a=1.0, rot=0.0, scale=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(scale, scale)
    if name == "chip":
        w_ = tw("Yangi taʼm", "sb", 84) + 120
        c.drawRRect(rrect(-w_ / 2, -70, w_, 140, 70), paint(LET["R"], a))
        ctext(c, "Yangi taʼm", 0, 30, "sb", 84, CARD, a)
    elif name == "ig":
        draw_ig_glyph(c, 0, 0, size, INK, a)
    else:
        sprite(c, name, 0, 0, size, a=a, sh=0.28)
    c.restore()


def draw_problem_why(c, t, dx=0.0):
    """the instruction you gave (a tiny box) between what you want and what the AI got"""
    c.save()
    c.translate(dx, 0)
    lx, ly, lw, lh = 250, 430, 1300, 1280
    rx = 2290
    # "siz bergan koʻrsatma": the small box first, big in the middle, then it settles between the cards
    kbx = prog(t, P_BOX, 0.3)
    kset = ease_in_out(prog(t, P_HEAD, 0.4))
    kc = prog(t, P_HEAD, 0.4)
    if kc > 0:
        a = smooth(kc * 1.5)
        off = 260 * (1 - ease_out(kc))
        text(c, "Siz xohlagan", lx + 10 - off, 360, "sb", 84, SUB, a)
        text(c, "AI tushungan", rx + 10 + off, 360, "sb", 84, SUB, a)
        card(c, lx - off, ly, lw, lh, 64, a=a)
        card(c, rx + off, ly, lw, lh, 64, a=a)
        if t < P_GOT + 0.1:   # the AI's card holds only a faint question until the end
            ctext(c, "?", rx + off + lw / 2, ly + lh / 2 + 130, "xb", 380, HAIR, a * (1 - smooth(prog(t, P_GOT, 0.1))))
    if kbx > 0:
        a = smooth(kbx * 1.5)
        s = lerp(lerp(0.5, 1.6, ease_out_back(kbx, 1.6)), 1.0, kset) * (1 + bump(t, 12.12, 0.06, 0.28))
        bx, by, bw, bh = 1640, 995, 560, 150
        c.save()
        c.translate(bx + bw / 2, by + bh / 2)
        c.scale(s, s)
        c.translate(-(bx + bw / 2), -(by + bh / 2))
        shadow(c, rrect(bx, by, bw, bh, 75), 0.12 * a, 30, 14)
        c.drawRRect(rrect(bx, by, bw, bh, 75), paint(CARD, a))
        c.drawRRect(rrect(bx, by, bw, bh, 75), stroke(HAIR, 3, a))
        text(c, "kofe post", bx + 64, by + 100, "med", 76, INK, a)
        c.restore()
        kb = prog(t, P_HEAD + 0.2, 0.3)
        for x0, x1 in ((lx + lw + 10, bx - 14), (bx + bw + 14, rx - 10)):
            if kb <= 0:
                break
            ln = skia.Path()
            ln.moveTo(x0, by + bh / 2)
            ln.lineTo(x1, by + bh / 2)
            draw_on(c, ln, stroke(INK, 10), ease_out(kb))
            hp = skia.Path()
            hp.moveTo(x1 - 26, by + bh / 2 - 22)
            hp.lineTo(x1, by + bh / 2)
            hp.lineTo(x1 - 26, by + bh / 2 + 22)
            if kb >= 1:
                c.drawPath(hp, stroke(INK, 10))
    # the details pop in, then fly at the box, bounce off and drop away
    for i, ((name, x, y, size), t0) in enumerate(zip(head_items(), P_ITEMS)):
        kp = prog(t, t0, 0.3)
        if kp <= 0:
            continue
        t_go = P_FLY + 0.05 * i
        if t < t_go:
            s = lerp(0.45, 1.0, ease_out_back(kp, 2.0))
            draw_head_item(c, name, x, y, size, a=clamp(kp / 0.28), rot=-8 * (1 - ease_out(kp)), scale=s)
            continue
        hit_t = P_HIT + 0.03 * i
        ix, iy = 1600, 1070 + (i - 1.5) * 70
        if t < hit_t:
            k = ease_in((t - t_go) / (hit_t - t_go))
            draw_head_item(c, name, lerp(x, ix, k), lerp(y, iy, k), size, scale=lerp(1, 0.7, k))
        else:
            u = t - hit_t
            vx, vy = -700 - 160 * i, -1100 + 120 * i
            px, py = ix + vx * u, iy + vy * u + 0.5 * 9000 * u * u
            if py < H + 400:
                draw_head_item(c, name, px, py, size, rot=(-1) ** i * 420 * u, scale=0.7)
    # a crumb slips through: the AI gets a blurred grey cup and a "?"
    kc = prog(t, P_HIT + 0.02, P_GOT - P_HIT)
    if 0 < kc < 1:
        sprite(c, "coffee", lerp(1720, 2940, ease_in_out(kc)), 1070, 90, a=0.8, sh=0.0, grey=1.0)
    kg = prog(t, P_GOT, 0.3)
    if kg > 0:
        sprite(c, "coffee", 2940, 1020, lerp(90, 420, ease_out(kg)), a=0.55, sh=0.0, grey=1.0, blur=22)
    kq = prog(t, P_GOT + 0.12, 0.3)
    if kq > 0:
        s = lerp(0.4, 1.0, ease_out_back(kq, 2.0))
        c.save()
        c.translate(3330, 700)
        c.scale(s, s)
        c.drawCircle(0, 0, 120, paint(INK, clamp(kq * 3)))
        ctext(c, "?", 0, 62, "xb", 180, CARD, clamp(kq * 3))
        c.restore()
    c.restore()


def draw_problem(c, src, t):
    draw_stage(c, "light")
    # the grid and the chat share the first half; the chat pushes off left as the panels come in
    kw = ease_in_out(prog(t, P_WHY, 0.42))
    if kw < 1:
        c.save()
        c.translate(-W * kw, 0)
        draw_problem_grid(c, t, 1 - ease_in_out(prog(t, P_MORPH, 0.3)))
        draw_problem_chat(c, t)
        c.restore()
    if kw > 0:
        draw_problem_why(c, t, W * (1 - kw))
    # his video: out at the start, back in at the end
    k_out = prog(t, P_IN, 0.48)
    if k_out < 1:
        ks = ease_in_out(clamp(k_out / 0.62))
        kx = ease_in(clamp((k_out - 0.42) / 0.58))
        x, y, w, h = window_rect(ks, WIN)
        draw_video(c, src, (x - (WIN[0] + WIN[2] + 120) * kx, y, w, h), r=70 * ks, sh=0.25 * ks)
    k_in = prog(t, P_BACK, FACE2 - P_BACK)
    if k_in > 0:
        kx = 1 - ease_out(clamp(k_in / 0.5))
        kg = ease_in_out(clamp((k_in - 0.4) / 0.6))
        x, y, w, h = window_rect(1 - kg, WIN)
        draw_video(c, src, (x - (WIN[0] + WIN[2] + 120) * kx, y, w, h), r=70 * (1 - kg), sh=0.25 * (1 - kg))


# ---------------------------------------------------------------- "one word" (face)
def draw_h2(c, t):
    def pill(cc):
        s, done = typed(H2_WORDS, t)
        card(cc, -560, -95, 1120, 190, 95)
        parts = s.split(" ")
        x = -490
        for j, p in enumerate(parts):
            kind = "sb" if p.startswith("prompt") else "med"
            text(cc, p, x, 32, kind, 92, LET["R"] if p.startswith("prompt") else INK)
            x += tw(p + " ", kind, 92)
        if not done and caret_on(t):
            cc.drawRect(skia.Rect.MakeXYWH(x - tw(" ", "med", 92) + 12, -48, 7, 100), paint(INK))
    popped(c, 840, 820, t, H2_PILL, pill, twist=-6, t_out=H2_OUT)

    def one(cc):
        card(cc, -270, -330, 540, 660, 64)
        ctext(cc, "1", 0, 110, "xb", 430, INK)
        ctext(cc, "ta soʻz", 0, 250, "sb", 88, SUB)
    popped(c, 3060, 640, t, H2_ONE, one, twist=8, t_out=H2_OUT, scale=1.15)


# ---------------------------------------------------------------- FIKR (light stage)
LX = {ch: 1920 + (i - 1.5) * 820 for i, ch in enumerate("FIKR")}
L_BASE, L_SIZE = 1200, 900


def letter_centre(ch):
    return LX[ch], L_BASE - L_SIZE * 0.36


def draw_word_slot(c, ch, t, t0, word=None, k_word=0.0, a=1.0):
    k = prog(t, t0, 0.2)
    if k <= 0:
        return
    x = LX[ch]
    w_ = 560
    if word and k_word > 0:
        s = lerp(0.6, 1.0, ease_out_back(k_word, 2.0))
        c.save()
        c.translate(x, L_BASE + 230)
        c.scale(s, s)
        ctext(c, word, 0, 0, "bold", 116, LET[ch], a * clamp(k_word * 3))
        c.restore()
        return
    dash = stroke(GHOST, 5, a * smooth(k * 1.5), PathEffect=skia.DashPathEffect.Make([20, 16], 0), StrokeCap=skia.Paint.kButt_Cap)
    c.drawRRect(rrect(x - w_ / 2, L_BASE + 120, w_, 140, 40), dash)


def draw_fikr_letters(c, t, slots=True, fills=None, dim_at=None):
    for i, ch in enumerate("FIKR"):
        t0 = T_SLAM + 0.06 * i
        k = prog(t, t0, 0.16)
        if k <= 0:
            continue
        s = lerp(1.7, 1.0, ease_in(k))
        hop = bump(t, T_HOPS[i], 1.0, 0.26) * 90
        a = 1.0
        if dim_at is not None and ch != "R":
            a = lerp(1.0, 0.25, smooth(prog(t, dim_at, 0.25)))
        if ch == "R" and dim_at is not None:
            s *= 1 + bump(t, T_RBUMP, 0.10, 0.3)
        x, y = letter_centre(ch)
        c.save()
        c.translate(x, y - hop)
        c.scale(s, s)
        ctext(c, ch, 0, L_SIZE * 0.36, "xb", L_SIZE, LET[ch], a * smooth(k * 1.5))
        c.restore()
        if slots:
            if fills:
                draw_word_slot(c, ch, t, -1, WORDS[ch], prog(t, fills[ch], 0.25), a)
            else:
                draw_word_slot(c, ch, t, T_HOPS[i], a=a)


def draw_fikr(c, t):
    draw_stage(c, "light")
    if t < T_SLAM and caret_on(t - T_IN):
        c.drawRect(skia.Rect.MakeXYWH(1913, 820, 14, 300), paint(INK))
    zoom = 1.0
    if t > T_DIVE:
        u = prog(t, T_DIVE, T_DIVE_END - T_DIVE)
        zoom = math.exp(math.log(16) * ease_in(u))
    # dive into the R's stem
    fx, fy = LX["R"] - L_SIZE * 0.24, L_BASE - L_SIZE * 0.40
    c.save()
    c.translate(fx, fy)
    c.scale(zoom, zoom)
    c.translate(-fx, -fy)
    draw_fikr_letters(c, t, dim_at=T_DIM)
    ka = prog(t, T_ARROW, 0.36)
    if ka > 0:
        p = skia.Path()
        x0, x1 = LX["F"], LX["R"]
        p.moveTo(x0, 440)
        p.cubicTo(x0 + 500, 170, x1 - 500, 170, x1, 430)
        dim = 1 - smooth(prog(t, T_DIVE, 0.2))
        draw_on(c, p, stroke(INK, 16, dim), ease_in_out(ka))
        if ka >= 1:
            hp = skia.Path()
            hp.moveTo(x1 - 46, 380)
            hp.lineTo(x1, 432)
            hp.lineTo(x1 + 30, 366)
            c.drawPath(hp, stroke(INK, 16, dim))
    c.restore()
    kc = prog(t, T_DIVE_END - 0.12, 0.12)
    if kc > 0:
        c.saveLayerAlpha(None, int(255 * kc))
        draw_stage(c, "R")
        c.restore()


# ---------------------------------------------------------------- R: Rol (coral)
REEL = ["health_worker", "technologist", "teacher", "student", "megaphone", "camera", "person_raising_hand", "laptop"]
REEL_KEYS = [(R_REEL, -7.0), (R_STOPS[0], 0.0), (R_STOPS[1], 2.0), (R_STOPS[2], 4.0), (R_STOPS[3], 6.0)]


def reel_pos(t):
    """position on the drum in items; each stop lands with a small overshoot"""
    if t <= REEL_KEYS[0][0]:
        return REEL_KEYS[0][1]
    for (t0, v0), (t1, v1) in zip(REEL_KEYS, REEL_KEYS[1:]):
        if t < t1:
            lead = min(0.52, t1 - t0)
            if t < t1 - lead:
                return v0
            return lerp(v0, v1, ease_out_back((t - (t1 - lead)) / lead, 1.2))
    return REEL_KEYS[-1][1]


def draw_reel(c, t, cx, cy):
    k = prog(t, R_REEL, 0.35)
    if k <= 0:
        return
    a = smooth(k * 1.4)
    ww, wh = 1200, 1040
    pitch = 760
    c.save()
    c.translate(cx, cy + 120 * (1 - ease_out(k)))
    rr = rrect(-ww / 2, -wh / 2, ww, wh, 110)
    shadow(c, rr, 0.18 * a, 70, 36)
    c.drawRRect(rr, paint(CARD, a))
    c.save()
    c.clipRRect(rr, skia.ClipOp.kIntersect, True)
    pos = reel_pos(t)
    base = int(math.floor(pos))
    for j in range(base - 1, base + 3):
        d = j - pos
        if abs(d) > 1.2:
            continue
        s = 1 - 0.22 * min(1, abs(d))
        name = REEL[j % len(REEL)]
        sprite(c, name, 0, d * pitch, 620 * s, a=a * clamp(1.25 - abs(d) * 0.9), sh=0.28 * s)
    # the drum shading: white fades at the top and bottom edges
    for top in (True, False):
        g = skia.Paint(AntiAlias=True)
        y0, y1 = (-wh / 2, -wh / 2 + 240) if top else (wh / 2, wh / 2 - 240)
        g.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [col(CARD, a), col(CARD, 0)]))
        c.drawRect(skia.Rect.MakeLTRB(-ww / 2, min(y0, y1), ww / 2, max(y0, y1)), g)
    c.restore()
    # the pointer marks: two small coral notches at the centre line
    for side in (-1, 1):
        p = skia.Path()
        p.moveTo(side * (ww / 2 + 10), -40)
        p.lineTo(side * (ww / 2 - 50), 0)
        p.lineTo(side * (ww / 2 + 10), 40)
        p.close()
        c.drawPath(p, paint(INK, a))
    c.restore()


def draw_rsec(c, t):
    draw_stage(c, "R")
    navigator(c, "R", True, smooth(prog(t, T_DIVE_END, 0.25)))
    section_title(c, t, "R", R_TITLE, R_REST, R_DOCK)
    # the question types under the title, then docks with it
    kd = ease_in_out((t - R_DOCK) / 0.42)
    s, _ = typed(R_Q, t)
    size = lerp(104, 86, kd)
    wq = tw("Sunʼiy intellekt sizga kim boʻlib javob bersin?", "med", size)
    x = lerp(1920 - wq / 2, 256, kd)
    base = lerp(1480, 720, kd)
    text(c, s, x, base, "med", size, CARD, 0.92)
    draw_reel(c, t, 1920, 1420)


# ---------------------------------------------------------------- tone (face)
def draw_tone(c, t):
    def ui(cc):
        knob = keys(t, TONE_KEYS)
        card(cc, -640, -330, 1280, 660, 64)
        # a sample message whose tone follows the knob
        k = smooth((knob - 0.38) / 0.24)
        for j, (s, a) in enumerate((("Assalomu alaykum, hurmatli mijoz.", 1 - k), ("Salom! Qalaysiz?", k))):
            if a > 0.01:
                bw = tw(s, "med", 60) + 100
                cc.drawRRect(rrect(-570, -260, bw, 130, 65), paint((236, 234, 228), a))
                text(cc, s, -520, -176, "med", 60, INK, a)
        tx0, tx1, ty = -520, 520, 100
        cc.drawRRect(rrect(tx0, ty - 14, tx1 - tx0, 28, 14), paint(HAIR))
        kx = lerp(tx0, tx1, knob)
        cc.drawRRect(rrect(tx0, ty - 14, kx - tx0, 28, 14), paint(LET["R"]))
        cc.drawCircle(kx, ty + 6, 56, paint((0, 0, 0), 0.18, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10)))
        cc.drawCircle(kx, ty, 56, paint(CARD))
        cc.drawCircle(kx, ty, 56, stroke(HAIR, 4))
        text(cc, "Rasmiy", tx0, ty + 170, "sb", 64, SUB)
        text(cc, "Samimiy", tx1 - tw("Samimiy", "sb", 64), ty + 170, "sb", 64, SUB)
    popped(c, 3020, 640, t, TONE_IN, ui, twist=6, t_out=TONE_OUT, scale=1.1)


# ---------------------------------------------------------------- R example: split (coral)
TILE = (250, 400, 1168, 1520)
TILE_CROP = (1010, 40, 2470, 1940)
RS_ROWS = lambda: [("R", "typing", RS_WORDS), ("K", "dashed", "Kontekst"), ("I", "dashed", "Instruksiya"), ("F", "dashed", "Format")]


def tile_pose(k):
    """full frame -> the portrait tile; the crop keeps the tile's aspect and slides onto his face"""
    x, y, w, h = (lerp(a, b, k) for a, b in zip((0, 0, W, H), TILE))
    ch_ = lerp(H, TILE_CROP[3] - TILE_CROP[1], k)
    cw_ = ch_ * w / h
    cxc = lerp(W / 2, (TILE_CROP[0] + TILE_CROP[2]) / 2, k)
    cyc = lerp(H / 2, (TILE_CROP[1] + TILE_CROP[3]) / 2, k)
    crop = (cxc - cw_ / 2, cyc - ch_ / 2, cxc + cw_ / 2, cyc + ch_ / 2)
    return (x, y, w, h), crop


def draw_rsplit_page(c, src, t, with_video=True):
    draw_stage(c, "R")
    navigator(c, "R", True)
    k = ease_in_out(prog(t, RS_IN, 0.46))
    kc = prog(t, RS_COMP, 0.42)
    if kc > 0:
        a = smooth(kc * 1.4)
        dy = 160 * (1 - ease_out(kc))
        c.save()
        c.translate(0, dy)
        draw_title(c, "R", 1720, 640, 330, 1.0, CARD, INK, a)
        composer(c, 1720, 820, 1870, RS_ROWS(), t, size=78, oks={"R": RS_OK}, a=a)
        c.restore()
    ki = prog(t, RS_ICON, 0.3)
    if ki > 0:
        s = lerp(0.4, 1.0, ease_out_back(ki, 2.0))
        c.save()
        c.translate(1720 + tw("Rol", "xb", 330) + 190, 520)
        c.scale(s, s)
        c.drawCircle(0, 0, 125, paint(CARD, 0.30))
        sprite(c, "megaphone", 0, 0, 190, sh=0.30)
        c.restore()
    if with_video:
        dst, crop = tile_pose(k)
        draw_video(c, src, dst, crop, r=70 * k, sh=0.22 * k)


def draw_rsplit(c, src, t):
    draw_rsplit_page(c, src, t)


# ---------------------------------------------------------------- K: Kontekst (amber)
K_CHIPS = [("identification_card", "Kimsiz?", K_WHO, (1180, 1020)), ("bullseye", "Nimaga?", K_WHY, (2680, 1020))]


def k_rows(t, k_state):
    rows = [("R", "full", "Sen tajribali SMM mutaxassisisan.")]
    if k_state == "dashed":
        rows.append(("K", "dashed", "Kontekst"))
    return rows


def draw_ksec_page(c, t):
    draw_stage(c, "K")
    navigator(c, "K", True)
    section_title(c, t, "K", K_TITLE, K_REST, K_DOCK)
    ki = ease_in_out(prog(t, K_INTO, 0.4))
    for icon, label, t0, (x, y) in K_CHIPS:
        def fn(cc, icon=icon, label=label):
            w_ = tw(label, "bold", 160) + 500
            card(cc, -w_ / 2, -210, w_, 420, 210)
            sprite(cc, icon, -w_ / 2 + 230, 0, 290, sh=0.26)
            text(cc, label, -w_ / 2 + 420, 58, "bold", 160, INK)
        if ki <= 0:
            popped(c, x, y, t, t0, fn, twist=-6)
        else:
            # into the composer's K row
            tx, ty = 600, 1790
            c.save()
            c.translate(lerp(x, tx, ki), lerp(y, ty, ki))
            c.scale(lerp(1, 0.15, ki), lerp(1, 0.15, ki))
            c.saveLayerAlpha(None, int(255 * (1 - smooth(clamp((ki - 0.6) / 0.4)))))
            fn(c)
            c.restore()
            c.restore()
    kc = prog(t, K_COMP, 0.4)
    if kc > 0:
        a = smooth(kc * 1.4)
        c.save()
        c.translate(0, 300 * (1 - ease_out(kc)))
        rows = [("R", "full", "Sen tajribali SMM mutaxassisisan."), ("K", "dashed", "Kontekst")]
        composer(c, 250, 1480, W - 500, rows, t, size=72, a=a)
        kk = prog(t, K_INTO + 0.32, 0.25)
        if kk > 0:   # the K row's chip fills: it's waiting for his sentence
            chip(c, "K", 250 + 64, 1480 + 70 + int(72 * 1.62), 72)
        c.restore()


def draw_ksec(c, src, t):
    slide_panel(c, t, K_WIPE, 0.42, "right", lambda cc: draw_rsplit_page(cc, src, t), lambda cc: draw_ksec_page(cc, t))


# ---------------------------------------------------------------- more information (face)
B_LIST = [("round_pushpin", "Joy"), ("busts_in_silhouette", "Mijozlar"), ("bullseye", "Maqsad")]


def draw_bulb(c, t):
    def ui(cc):
        card(cc, -700, -420, 1400, 840, 70)
        # chips on the left
        for j, ((icon, label), t0) in enumerate(zip(B_LIST, B_CHIPS)):
            k = prog(t, t0, 0.28)
            if k <= 0:
                continue
            fade = 1 - smooth(prog(t, B_ON + 0.25, 0.3)) * 0.5
            y = -250 + j * 240
            s = lerp(0.5, 1, ease_out_back(k, 2.0))
            cc.save()
            cc.translate(-380, y)
            cc.scale(s, s)
            w_ = tw(label, "sb", 76) + 230
            cc.drawRRect(rrect(-w_ / 2, -80, w_, 160, 80), paint((240, 238, 232), clamp(k * 3) * fade))
            sprite(cc, icon, -w_ / 2 + 95, 0, 110, a=clamp(k * 3) * fade, sh=0.2)
            text(cc, label, -w_ / 2 + 175, 27, "sb", 76, INK, clamp(k * 3) * fade)
            cc.restore()
        # the ring fills a third per chip; the bulb comes on at "tushunib"
        fill = sum(0.3 * ease_out(prog(t, t0, 0.3)) for t0 in B_CHIPS) + 0.1 * ease_out(prog(t, B_ON, 0.3))
        cx, cy, r = 330, 0, 250
        cc.drawCircle(cx, cy, r, stroke(HAIR, 34))
        pth = skia.Path()
        pth.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), -90, 360 * fill)
        cc.drawPath(pth, stroke(LET["K"], 34))
        on = smooth(prog(t, B_ON, 0.25))
        sprite(cc, "light_bulb", cx, cy, 300 * (1 + bump(t, B_ON, 0.12, 0.3)), a=lerp(0.55, 1, on), sh=0.25, grey=1 - on)
    popped(c, 3000, 640, t, B_IN, ui, twist=6, t_out=B_OUT)


# ---------------------------------------------------------------- K example: the pull-back (amber)
MAP = (720, 650, 2400, 920)        # the map card at zoom 1, between the header and the prompt box
PIN = (1920, 1130)


def draw_map(c, a):
    x, y, w, h = MAP
    rr = rrect(x, y, w, h, 70)
    shadow(c, rr, 0.18 * a, 70, 36)
    c.drawRRect(rr, paint((246, 243, 236), a))
    c.save()
    c.clipRRect(rr, skia.ClipOp.kIntersect, True)
    rng = np.random.default_rng(3)
    # parks, water, streets: a calm vector map
    for _ in range(6):
        px, py = rng.uniform(x, x + w), rng.uniform(y, y + h)
        c.drawRRect(rrect(px - 160, py - 90, rng.uniform(220, 420), rng.uniform(140, 260), 40), paint((214, 232, 204), a))
    river = skia.Path()
    river.moveTo(x - 50, y + h * 0.75)
    river.cubicTo(x + w * 0.3, y + h * 0.55, x + w * 0.55, y + h * 1.0, x + w + 50, y + h * 0.62)
    c.drawPath(river, stroke((190, 216, 236), 70, a))
    for i in range(7):
        yy = y + 70 + i * 140 + rng.uniform(-20, 20)
        c.drawLine(x, yy, x + w, yy + rng.uniform(-60, 60), stroke(CARD, 22 if i % 3 else 40, a))
    for i in range(12):
        xx = x + 60 + i * 210 + rng.uniform(-20, 20)
        c.drawLine(xx, y, xx + rng.uniform(-80, 80), y + h, stroke(CARD, 22 if i % 4 else 40, a))
    c.drawLine(x, y + h * 0.15, x + w, y + h * 0.95, stroke((252, 226, 160), 34, a))
    c.restore()
    # the city label
    lw = tw("Toshkent", "sb", 66) + 190
    c.drawRRect(rrect(x + 70, y + 70, lw, 120, 60), paint(CARD, a))
    sprite(c, "round_pushpin", x + 140, y + 130, 90, a=a, sh=0.2)
    text(c, "Toshkent", x + 200, y + 153, "sb", 66, INK, a)


def draw_kex_page(c, t):
    draw_stage(c, "K")
    navigator(c, "K", True)
    draw_title(c, "K", 250, 560, 240, 1.0, CARD, INK)
    # the camera: tight on the cup, pulling back as the context arrives
    km = ease_in_out(prog(t, KE_MAP, 0.7))
    zoom = lerp(3.2, 1.0, km)
    cx, cy = PIN
    c.save()
    c.translate(cx, cy)
    c.scale(zoom, zoom)
    c.translate(-cx, -cy)
    am = smooth(prog(t, KE_MAP + 0.1, 0.35))
    if am > 0:
        draw_map(c, am)
    kcafe = prog(t, KE_CAFE, 0.38)
    # the cup: alone, then shrinks into the café pin
    cup = lerp(300, 130, ease_in_out(kcafe))
    if kcafe > 0:
        a = smooth(kcafe * 1.6)
        pr = 120
        pp = skia.Path()
        pp.moveTo(cx, cy + pr + 70)
        pp.lineTo(cx - 60, cy + pr - 20)
        pp.lineTo(cx + 60, cy + pr - 20)
        pp.close()
        c.drawCircle(cx, cy + 6, pr, paint((0, 0, 0), 0.22 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)))
        c.drawPath(pp, paint(INK, a))
        c.drawCircle(cx, cy, pr, paint(INK, a))
        c.drawCircle(cx, cy, pr - 14, paint(CARD, a))
    sprite(c, "coffee", cx, cy, cup, sh=0.3)
    if kcafe > 0:
        k = ease_out_back(kcafe, 1.6)
        c.save()
        c.translate(cx + 190, cy - 190)
        c.scale(k, k)
        c.saveLayerAlpha(None, int(255 * clamp(kcafe * 3)))
        card(c, 0, -10, 860, 300, 54)
        c.drawRRect(rrect(30, 20, 240, 240, 36), paint(mix(LET["K"], CARD, 0.55)))
        sprite(c, "coffee", 150, 140, 190, sh=0.2)
        text(c, "Kichik kofexona", 310, 115, "sb", 66, INK)
        text(c, "★ 4,9 · Toshkent", 310, 205, "reg", 54, SUB)
        c.restore()
        c.restore()
    for j, (icon, dx, dy) in enumerate((("student", -300, -40), ("backpack", -190, 230), ("laptop", 230, 240))):
        k = prog(t, KE_STUD + 0.08 * j, 0.3)
        if k > 0:
            s = lerp(0.4, 1, ease_out_back(k, 2.0))
            sprite(c, icon, cx + dx, cy + dy, 230 * s, a=clamp(k * 3), sh=0.28)
    c.restore()
    # the prompt box at the bottom: R written, K typing on his words
    kc = prog(t, KE_COMP, 0.4)
    if kc > 0:
        c.save()
        c.translate(0, 300 * (1 - ease_out(kc)))
        rows = [("R", "full", "Sen tajribali SMM mutaxassisisan."), ("K", "typing", KE_WORDS)]
        composer(c, 250, 1630, W - 500, rows, t, size=68, oks={"K": KE_OK}, a=smooth(kc * 1.4))
        c.restore()


def draw_kex(c, t):
    draw_kex_page(c, t)


# ---------------------------------------------------------------- I: Instruksiya (teal)
def draw_isec_page(c, t):
    draw_stage(c, "I")
    navigator(c, "I", True)
    word = WORDS["I"]
    size_big = min(760, 3200 / (tw(word, "xb", 100) / 100))
    if t < I_REST[0]:
        # a giant text cursor blinks where the I will be
        k = prog(t, I_CURSOR, 0.12)
        wbig = tw(word, "xb", size_big)
        x = 1920 - wbig / 2 + tw("I", "xb", size_big) / 2
        if k > 0 and ((t - I_CURSOR) % 0.34 < 0.22 or t > I_REST[0] - 0.12):
            hgt = size_big * 0.78
            c.drawRect(skia.Rect.MakeXYWH(x - 22, 1220 - hgt, 44, hgt), paint(CARD))
            for yy in (1220 - hgt, 1220 - 44):
                c.drawRRect(rrect(x - 110, yy, 220, 44, 22), paint(CARD))
    else:
        section_title(c, t, "I", I_REST[0] - 0.2, I_REST, I_DOCK)
    k = prog(t, I_TASK, 0.32)
    if k > 0:
        def fn(cc):
            card(cc, -1100, -360, 2200, 720, 80)
            sprite(cc, "memo", -800, 0, 420, sh=0.26)
            text(cc, "Vazifa", -500, -50, "bold", 170, INK)
            cc.drawRRect(rrect(-500, 70, 130, 130, 30), stroke(GHOST, 9))
            cc.drawRRect(rrect(-320, 115, 1100, 44, 22), paint(HAIR))
        popped(c, 1920, 1250, t, I_TASK, fn, twist=-5)


def draw_isec(c, t):
    slide_panel(c, t, I_WIPE, 0.42, "bottom", lambda cc: draw_kex_page(cc, t), lambda cc: draw_isec_page(cc, t))


# ---------------------------------------------------------------- write / draw / build (face)
PILL = (1170, 1480, 1500, 220)


def draw_tools(c, t):
    def q(cc):
        cc.drawCircle(0, 0, 120, paint(CARD))
        ctext(cc, "?", 0, 62, "xb", 180, INK)
    popped(c, 3020, 500, t, Q_IN, q, twist=8, t_out=TOOLS[0][1])
    ki_all = [ease_in_out(prog(t, TOOLS_INTO + 0.06 * j, 0.4)) for j in range(3)]
    for j, (icon, t0, (x, y)) in enumerate(TOOLS):
        ki = ki_all[j]
        if ki <= 0:
            popped(c, x, y, t, t0, lambda cc, icon=icon: sprite(cc, icon, 0, 0, 420, sh=0.3), twist=-10 if x < 1920 else 10)
        elif ki < 1:
            tx, ty = PILL[0] + 140, PILL[1] + PILL[3] / 2
            s = lerp(1, 0.18, ki)
            sprite(c, icon, lerp(x, tx, ki), lerp(y, ty, ki), 420 * s, a=1 - smooth(clamp((ki - 0.7) / 0.3)), sh=0.3)
    kp = prog(t, PILL_IN, 0.32)
    if kp > 0:
        x, y, w, h = PILL
        c.save()
        c.translate(0, 200 * (1 - ease_out(kp)))
        c.saveLayerAlpha(None, int(255 * smooth(kp * 1.5)))
        card(c, x, y, w, h, h / 2)
        lit = prog(t, TOOLS_INTO + 0.3, 0.2) > 0
        chip(c, "I", x + 60, y + (h - 98) / 2, 72, filled=lit)
        text(c, "Instruksiya …", x + 60 + 98 + 40, y + h / 2 + 30, "med", 80, GHOST if not lit else SUB)
        c.restore()
        c.restore()


# ---------------------------------------------------------------- I example: the pill grows into the prompt box (teal)
IE_BOX = (300, 820, 3240)
IE_SIZE = 96


def draw_iex_page(c, t, grow=1.0):
    draw_stage(c, "I")
    navigator(c, "I", True)
    draw_title(c, "I", 250, 560, 240, 1.0, CARD, INK)
    rows = [("R", "full", "Sen tajribali SMM mutaxassisisan."), ("K", "full", "Toshkentda kichik kofexonam bor va mijozlarim talabalar."),
            ("I", "typing", IE_WORDS)]
    x, y, w = IE_BOX
    mid = 340
    # from the pill under his chin to the big box
    s = lerp(PILL[2] / w, 1.0, grow)
    px, py = PILL[0] + PILL[2] / 2, PILL[1] + PILL[3] / 2
    cx, cy = lerp(px, x + w / 2, grow), lerp(py, y + mid, grow)
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.translate(-(x + w / 2), -(y + mid))
    composer(c, x, y, w, rows, t, size=IE_SIZE, oks={"I": IE_OK})
    ki = prog(t, IE_IG, 0.3)
    if ki > 0:
        sc = lerp(0.4, 1, ease_out_back(ki, 2.0))
        row_y = y + 70 + 2 * int(IE_SIZE * 1.62) + IE_SIZE * 1.36 / 2
        draw_ig_glyph(c, x + w - 330, row_y, 120 * sc, INK, clamp(ki * 3))
    c.restore()


def draw_iex(c, src, t):
    k = ease_in_out(prog(t, IE_IN, 0.6))
    if k >= 1:
        draw_iex_page(c, t)
        return
    # the teal page opens as a circle from the pill; the pill becomes the box
    draw_video(c, src, (0, 0, W, H))
    draw_tools(c, t)
    px, py = PILL[0] + PILL[2] / 2, PILL[1] + PILL[3] / 2
    c.save()
    pth = skia.Path()
    pth.addCircle(px, py, lerp(0, 4300, k))
    c.clipPath(pth, skia.ClipOp.kIntersect, True)
    draw_iex_page(c, t, grow=k)
    c.restore()


# ---------------------------------------------------------------- F: Format (blue)
CARD_F = (1240, 560, 1360)          # the answer card: x, y, width (centred under the header)


def f_layout(form, long_):
    """rects (x, y, w, h, kind) inside the answer card, local to its top-left; kind: 'bar', 'line', 'img', 'dot', 'cell'"""
    W_ = CARD_F[2]
    els = []
    if form == "skel":
        els = [(80, 90, 900, 70, "bar"), (80, 210, 700, 46, "line")]
    elif form == "para":
        els = [(80, 90, 900, 70, "bar")] + [(80, 220 + i * 80, (W_ - 160) * (0.72 if i == 5 else 1), 40, "line") for i in range(6)]
    elif form == "list":
        els = [(80, 90, 900, 70, "bar")]
        for i in range(5):
            els += [(80, 230 + i * 110, 40, 40, "dot"), (150, 230 + i * 110, (W_ - 230) * (0.9 - 0.1 * (i % 2)), 40, "line")]
    elif form == "table":
        els = [(80, 90, 900, 70, "bar")]
        cw = (W_ - 160 - 2 * 30) / 3
        for r_ in range(4):
            for c_ in range(3):
                els.append((80 + c_ * (cw + 30), 220 + r_ * 120, cw, 90, "cell"))
    elif form == "post":
        els = [(0, 0, W_, 760, "img")]
        n = 8 if long_ else 4
        els += [(80, 820 + i * 70, (W_ - 160) * (0.6 if i == n - 1 else 1), 34, "line") for i in range(n)]
    return els


def f_height(form, long_):
    return {"skel": 340, "para": 760, "list": 860, "table": 760, "post": (820 + (8 if long_ else 4) * 70 + 40)}[form]


def f_state(t):
    """(layout elements, card height) at t: morphs between forms over 0.22 s, the length change over 0.3 s"""
    seq = [(F_MORPH, "skel")] + F_FORMS
    cur = "skel"
    t_cur = F_MORPH
    prev = None
    for tt, form in seq:
        if t >= tt:
            prev, cur, t_cur = cur, form, tt
    long_ = t < F_SHORT
    k = ease_in_out(prog(t, t_cur, 0.22)) if prev else 1.0
    a_els, b_els = f_layout(prev or cur, True), f_layout(cur, True)
    if cur == "post":
        kl = ease_in_out(prog(t, F_SHORT, 0.3))
        b_short = f_layout("post", False)
        b_long = f_layout("post", True)
        b_els = [b_long[i] if i >= len(b_short) else tuple(lerp(p, q, kl) for p, q in zip(b_long[i][:4], b_short[i][:4])) + (b_long[i][4],)
                 for i in range(len(b_long))]
        # the four extra lines fold away
        b_els = [(e[0], e[1], e[2], e[3] * (1 - kl) if i >= len(b_short) else e[3], e[4]) for i, e in enumerate(b_els)]
    n = max(len(a_els), len(b_els))
    out = []
    for i in range(n):
        ea = a_els[i] if i < len(a_els) else (a_els[-1][0], a_els[-1][1], 0, 0, a_els[-1][4])
        eb = b_els[i] if i < len(b_els) else (eb_prev[0], eb_prev[1], 0, 0, eb_prev[4])
        eb_prev = eb
        out.append((tuple(lerp(p, q, k) for p, q in zip(ea[:4], eb[:4])), eb[4] if k > 0.5 else ea[4]))
    ha = f_height(prev or cur, True)
    hb = f_height(cur, True if cur != "post" else True)
    hgt = lerp(ha, hb, k)
    if cur == "post":
        hgt = lerp(f_height("post", True), f_height("post", False), ease_in_out(prog(t, F_SHORT, 0.3)))
        if prev and t < t_cur + 0.22:
            hgt = lerp(ha, f_height("post", True), k)
    return out, hgt


def draw_answer_card(c, t, x, y, s=1.0, a=1.0):
    els, hgt = f_state(t)
    w_ = CARD_F[2]
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rr = rrect(0, 0, w_, hgt, 60)
    shadow(c, rr, 0.18 * a, 70, 36)
    c.drawRRect(rr, paint(CARD, a))
    c.save()
    c.clipRRect(rr, skia.ClipOp.kIntersect, True)
    for (ex, ey, ew, eh), kind in els:
        if ew < 2 or eh < 2:
            continue
        if kind == "img":
            c.drawRect(skia.Rect.MakeXYWH(ex, ey, ew, eh), paint((243, 227, 207), a))
            sprite(c, "coffee", ex + ew / 2, ey + eh / 2, min(ew, eh) * 0.62, a=a, sh=0.3)
        elif kind == "bar":
            c.drawRRect(rrect(ex, ey, ew, eh, eh / 2), paint(INK, a))
        elif kind == "dot":
            c.drawCircle(ex + ew / 2, ey + eh / 2, ew / 2, paint(LET["F"], a))
        elif kind == "cell":
            c.drawRRect(rrect(ex, ey, ew, eh, 18), paint((236, 239, 248), a))
        else:
            c.drawRRect(rrect(ex, ey, ew, eh, eh / 2), paint(HAIR, a))
    c.restore()
    c.restore()
    return hgt * s


def draw_switch(c, t, x, y, w, a=1.0):
    k = prog(t, F_SWITCH, 0.3)
    if k <= 0:
        return
    a *= smooth(k * 1.5)
    opts = ["Qisqa", "Oʻrta", "Uzun"]
    seg_w = w / 3
    c.drawRRect(rrect(x, y, w, 150, 75), paint(CARD, a * 0.28))
    pos = lerp(2, 0, ease_in_out(prog(t, F_SHORT, 0.28)))
    kx = x + 10 + pos * seg_w
    c.drawRRect(rrect(kx, y + 10, seg_w - 20, 130, 65), paint(CARD, a))
    for i, o in enumerate(opts):
        on = abs(pos - i) < 0.5
        ctext(c, o, x + seg_w * (i + 0.5), y + 100, "sb", 70, INK if on else CARD, a)


REF = (3150, 1600)                 # the reference post, centre (under the answer card's switch)


def draw_reference(c, t, cx, cy, s=1.0, a=1.0):
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    text(c, "Referens", -300, -440, "sb", 76, CARD, a)
    rr = rrect(-300, -390, 600, 760, 40)
    shadow(c, rr, 0.2 * a, 50, 26)
    c.drawRRect(rr, paint(CARD, a))
    c.drawRect(skia.Rect.MakeXYWH(-300, -330, 600, 480), paint((222, 205, 182), a))
    sprite(c, "coffee", 0, -90, 300, a=a, sh=0.3)
    c.drawCircle(-250, -360, 18, paint(LET["R"], a))
    c.drawRRect(rrect(-220, -372, 200, 24, 12), paint(HAIR, a))
    for i in range(3):
        c.drawRRect(rrect(-250, 190 + i * 52, 500 * (0.7 if i == 2 else 1), 26, 13), paint(HAIR, a))
    c.restore()


def f_rows(t):
    return [("R", "full", "Sen tajribali SMM mutaxassisisan."), ("K", "full", "Toshkentda kichik kofexonam bor va mijozlarim talabalar."),
            ("I", "full", "Yangi kofe taʼmi uchun Instagram post yozib ber."), ("F", "typing", F_ROW)]


def f_strokes():
    """the big F of the title as three rects (stem, top arm, middle arm), in screen pixels"""
    word = WORDS["F"]
    size = min(760, 3200 / (tw(word, "xb", 100) / 100))
    x0 = 1920 - tw(word, "xb", size) / 2
    f = font("xb", size)
    b = f.getPath(f.textToGlyphs("F")[0]).getBounds()
    l, tp, r, bt = x0 + b.left(), 1220 + b.top(), x0 + b.right(), 1220 + b.bottom()
    w_, h_ = r - l, bt - tp
    sw, ah = w_ * 0.34, h_ * 0.19
    return [(l, tp, sw, h_), (l, tp, w_, ah), (l, tp + h_ * 0.43, w_ * 0.9, ah)]


def draw_fsec_page(c, t):
    draw_stage(c, "F")
    navigator(c, "F", True)
    section_title(c, t, "F", F_TITLE, F_REST, F_MORPH)
    km = ease_in_out(prog(t, F_MORPH, 0.5))
    kc = ease_in_out(prog(t, F_COMP, 0.45))
    if 0 < km < 1:
        # F's own move: a copy of the letter's three strokes peels off and becomes the page layout:
        # the stem opens into the card, the arms become its heading and first line
        cx, cy, cw = CARD_F
        targets = [(cx, cy, cw, 340), (cx + 80, cy + 90, 900, 70), (cx + 80, cy + 210, 700, 46)]
        for j, (src_r, dst_r) in enumerate(zip(f_strokes(), targets)):
            x, y, w_, h_ = (lerp(p, q, km) for p, q in zip(src_r, dst_r))
            rgb = CARD if j == 0 else mix(CARD, INK if j == 1 else HAIR, ease_in(km))
            c.drawRRect(rrect(x, y, w_, h_, lerp(4, 60 if j == 0 else h_ / 2, km)), paint(rgb))
    if km >= 1:
        s = lerp(1.0, 0.62, kc)
        x = lerp(CARD_F[0], 2560, kc)
        y = lerp(CARD_F[1], 300, kc)
        hgt = draw_answer_card(c, t, x, y, s)
        draw_switch(c, t, x, y + hgt + 50 * s, CARD_F[2] * s)
    if kc > 0:
        c.save()
        c.translate(0, 900 * (1 - kc))
        ka = ease_in_out(prog(t, F_ATTACH, 0.4))
        composer(c, 250, 900, 2160, f_rows(t), t, size=66, attach=(prog(t, F_ATTACH + 0.3, 0.3), "referens.jpg"))
        c.restore()
    kr = prog(t, F_REF, 0.38)
    if kr > 0:
        ka = ease_in_out(prog(t, F_ATTACH, 0.4))
        if ka < 1:
            tx, ty = 250 + 64 + 120, 900 + 70 + 4 * int(66 * 1.62) + 70
            cx = lerp(REF[0] + 700 * (1 - ease_out(kr)), tx, ka)
            cy = lerp(REF[1], ty, ka)
            draw_reference(c, t, cx, cy, lerp(0.85, 0.12, ka), smooth(kr * 1.6) * (1 - smooth(clamp((ka - 0.7) / 0.3))))


def draw_fsec(c, t):
    slide_panel(c, t, F_WIPE, 0.42, "left", lambda cc: draw_iex_page(cc, t), lambda cc: draw_fsec_page(cc, t))


# ---------------------------------------------------------------- payoff (light)
POST = (2280, 150, 1220)


def draw_post(c, t, x, y, w):
    k = prog(t, PY_POST, 0.36)
    if k <= 0:
        return
    a = smooth(k * 1.5)
    c.save()
    c.translate(0, 200 * (1 - ease_out(k)))
    hdr, img = 170, w
    hgt = hdr + img + 520
    rr = rrect(x, y, w, hgt, 50)
    shadow(c, rr, 0.18 * a, 70, 36)
    c.drawRRect(rr, paint(CARD, a))
    # header: avatar + account
    c.drawCircle(x + 90, y + 85, 54, paint(mix(LET["K"], CARD, 0.4), a))
    sprite(c, "coffee", x + 90, y + 88, 70, a=a, sh=0.0)
    text(c, "kofexona_toshkent", x + 170, y + 80, "sb", 54, INK, a)
    text(c, "Toshkent", x + 170, y + 136, "reg", 44, SUB, a)
    for i in range(3):
        c.drawCircle(x + w - 120 + i * 30, y + 85, 8, paint(INK, a))
    ki = prog(t, PY_IMG, 0.3)
    iy = y + hdr
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x, iy, w, img))
    c.drawRect(skia.Rect.MakeXYWH(x, iy, w, img), paint((236, 228, 216), a))
    if ki > 0:
        c.drawRect(skia.Rect.MakeXYWH(x, iy, w, img), paint((246, 214, 170), a * smooth(ki * 1.4)))
        sprite(c, "coffee", x + w / 2, iy + img / 2 + 30, lerp(560, 760, ease_out(ki)), a=a * smooth(ki * 1.5), sh=0.32)
        tag = "Yangi taʼm"
        tw_ = tw(tag, "xb", 92) + 110
        c.drawRRect(rrect(x + 60, iy + img - 200, tw_, 140, 70), paint(INK, a * smooth(ki * 1.5)))
        text(c, tag, x + 115, iy + img - 98, "xb", 92, CARD, a * smooth(ki * 1.5))
    c.restore()
    # actions: heart (fills red when the likes land), comment, share
    ay = iy + img + 90
    kl = prog(t, PY_LIKES, 0.4)
    heart_s = 92 * (1 + bump(t, PY_LIKES, 0.25, 0.3))
    sprite(c, "red_heart", x + 100, ay, heart_s, a=a if kl > 0 else a * 0.0001, sh=0.0)
    if kl <= 0:
        hp = skia.Path()
        hp.addCircle(x + 100, ay, 40)
        c.drawCircle(x + 80, ay - 10, 26, stroke(INK, 9, a))
        c.drawCircle(x + 120, ay - 10, 26, stroke(INK, 9, a))
        tri = skia.Path()
        tri.moveTo(x + 56, ay)
        tri.lineTo(x + 100, ay + 46)
        tri.lineTo(x + 144, ay)
        c.drawPath(tri, stroke(INK, 9, a))
    c.drawCircle(x + 230, ay, 40, stroke(INK, 9, a))
    sp = skia.Path()
    sp.moveTo(x + 320, ay - 36)
    sp.lineTo(x + 400, ay)
    sp.lineTo(x + 320, ay + 36)
    sp.close()
    c.drawPath(sp, stroke(INK, 9, a))
    likes = int(round(1248 * ease_out(kl)))
    text(c, f"{likes:,}".replace(",", " ") + " ta yoqtirish", x + 60, ay + 130, "sb", 54, INK, a)
    cap = "Yangi taʼm keldi! Darsdan keyin bir chashka — talabalarga −10%."
    shown = int(len(cap) * prog(t, PY_IMG + 0.05, 0.45))
    lines, cur = [], ""
    for word in cap[:shown].split(" "):
        if tw(cur + " " + word, "reg", 50) > w - 140 and cur:
            lines.append(cur)
            cur = word
        else:
            cur = (cur + " " + word).strip()
    lines.append(cur)
    yy = ay + 215
    for ln in lines[:2]:
        text(c, ln, x + 60, yy, "reg", 50, INK, a)
        yy += 66
    if prog(t, PY_IMG + 0.4, 0.2) > 0:
        text(c, "#kofe #toshkent #talabalar", x + 60, yy, "reg", 50, (40, 90, 170), a * smooth(prog(t, PY_IMG + 0.4, 0.2) * 2))
    # hearts float up
    for j in range(5):
        hk = prog(t, PY_LIKES + 0.06 * j, 0.7)
        if 0 < hk < 1:
            sprite(c, "red_heart", x + 100 + (j - 2) * 34 + math.sin(hk * 6 + j) * 30, ay - 80 - hk * 520, 70 * (1 - 0.3 * hk),
                   a=1 - hk, sh=0.0)
    stamp(c, x + w - 30, y + 30, 92, t, PY_OK)
    c.restore()


def draw_payoff_page(c, t, comp_from=None):
    draw_stage(c, "light")
    navigator(c, None, False, all_lit=True)
    # the full prompt: centred, then it shrinks left as the post builds on the right
    kmove = ease_in_out(prog(t, PY_SEND + 0.12, 0.42))
    s = lerp(1.0, 0.70, kmove)
    x0, y0 = lerp(560, 200, kmove), lerp(560, 760, kmove)
    rows = [("R", "full", "Sen tajribali SMM mutaxassisisan."), ("K", "full", "Toshkentda kichik kofexonam bor va mijozlarim talabalar."),
            ("I", "full", "Yangi kofe taʼmi uchun Instagram post yozib ber."), ("F", "full", "Post shaklida, 5 qatordan oshmasin, uslubi — referensdagidek.")]
    c.save()
    c.translate(x0, y0)
    c.scale(s, s)
    press = bump(t, PY_SEND, 1.0, 0.22)
    hgt = composer(c, 0, 0, 2720, rows, t, size=66, attach=(1.0, "referens.jpg"), send_press=press)
    c.restore()
    # the cursor comes in and clicks send
    kcur = prog(t, PY_SEND - 0.3, 0.3)
    if kcur > 0 and t < PY_SEND + 0.5:
        bx, by = x0 + (2720 - 140) * s, y0 + (hgt - 130) * s
        cx = lerp(bx + 500, bx, ease_out(kcur))
        cy = lerp(by + 400, by, ease_out(kcur))
        cursor(c, cx, cy, 1.0, press)
    draw_post(c, t, *POST)


def draw_payoff(c, t):
    slide_panel(c, t, PY_IN, 0.42, "bottom", lambda cc: draw_fsec_page(cc, t), lambda cc: draw_payoff_page(cc, t))


# ---------------------------------------------------------------- "you don't need a smart model" (face)
def draw_model(c, t):
    def ui(cc):
        label = "Eng aqlli model"
        w_ = tw(label, "sb", 80) + 330
        dim = smooth(prog(t, M_STRIKE + 0.1, 0.2))
        sx = bump(t, M_STRIKE + 0.1, 1.0, 0.3) * 12 * math.sin((t - M_STRIKE) * 70)
        cc.translate(sx, 0)
        cc.saveLayerAlpha(None, int(255 * lerp(1, 0.6, dim)))
        card(cc, -w_ / 2, -100, w_, 200, 100)
        sprite(cc, "crown", -w_ / 2 + 110, -6, 120, sh=0.2)
        text(cc, label, -w_ / 2 + 200, 28, "sb", 80, INK)
        ch = skia.Path()
        ch.moveTo(w_ / 2 - 100, -14)
        ch.lineTo(w_ / 2 - 76, 12)
        ch.lineTo(w_ / 2 - 52, -14)
        cc.drawPath(ch, stroke(INK, 10))
        cc.restore()
        ks = prog(t, M_STRIKE, 0.2)
        if ks > 0:
            ln = skia.Path()
            ln.moveTo(-w_ / 2 + 40, 4)
            ln.lineTo(w_ / 2 - 40, -4)
            draw_on(cc, ln, stroke(RED, 18), ease_out(ks))
    popped(c, 830, 820, t, M_IN, ui, twist=-6, t_out=M_OUT)


# ---------------------------------------------------------------- end card (light)
def draw_end_page(c, t):
    draw_stage(c, "light")
    fills = dict(zip("RKIF", E_FILL))
    for i, ch in enumerate("FIKR"):
        x, y = letter_centre(ch)
        ctext(c, ch, x, L_BASE - 60, "xb", L_SIZE * 0.9, LET[ch])
        draw_word_slot(c, ch, t, -1, WORDS[ch], prog(t, fills[ch], 0.25))
    s, _ = typed(E_SUB, t)
    if s:
        ctext(c, s, 1920 - 70, 1830, "bold", 120, INK)
    stamp(c, 1920 - 70 + tw("= toʻgʻri koʻrsatma", "bold", 120) / 2 + 140, 1790, 86, t, E_OK)


def draw_end(c, src, t):
    def under(cc):
        draw_video(cc, src, (0, 0, W, H))
        draw_model(cc, t)
    slide_panel(c, t, E_IN, 0.46, "bottom", under, lambda cc: draw_end_page(cc, t))


# ---------------------------------------------------------------- the frame
def overlays_face(c, t):
    if t < P_IN:
        draw_hook(c, t)
    elif FACE2 <= t < T_IN:
        draw_h2(c, t)
    elif R_OUT <= t < RS_IN:
        draw_tone(c, t)
    elif K_OUT <= t < KE_IN:
        draw_bulb(c, t)
    elif I_OUT <= t < IE_IN:
        draw_tools(c, t)
    elif PY_OUT <= t < E_IN:
        draw_model(c, t)


def face_has_overlay(t):
    """True when something is drawn over the full-frame footage"""
    spans = [(H_90, H_OUT + 0.25), (H2_PILL, H2_OUT + 0.25), (TONE_IN, TONE_OUT + 0.25), (B_IN, B_OUT + 0.25),
             (Q_IN, IE_IN), (M_IN, M_OUT + 0.25)]
    return any(a <= t < b for a, b in spans)


def is_face(t):
    return (t < P_IN or FACE2 <= t < T_IN or R_OUT <= t < RS_IN or K_OUT <= t < KE_IN or I_OUT <= t < IE_IN or PY_OUT <= t < E_IN)


def scene(c, src, t):
    if is_face(t):
        draw_video(c, src, (0, 0, W, H))
        overlays_face(c, t)
    elif t < FACE2:
        draw_problem(c, src, t)
    elif t < T_DIVE_END:
        draw_fikr(c, t)
    elif t < R_OUT:
        draw_rsec(c, t)
    elif t < K_WIPE:
        draw_rsplit(c, src, t)
    elif t < K_OUT:
        draw_ksec(c, src, t)
    elif t < I_WIPE:
        draw_kex(c, t)
    elif t < I_OUT:
        draw_isec(c, t)
    elif t < F_WIPE:
        draw_iex(c, src, t)
    elif t < PY_IN:
        draw_fsec(c, t)
    elif t < PY_OUT:
        draw_payoff(c, t)
    else:
        draw_end(c, src, t)


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a <= t < b:
            n = max(n, k)
    return n


def segment_of(t):
    """moves never blur across a segment change (the cuts stay sharp)"""
    edges = [P_IN, FACE2, T_IN, T_DIVE_END, R_OUT, RS_IN, K_WIPE, K_OUT, KE_IN, I_WIPE, I_OUT, IE_IN, F_WIPE, PY_IN, PY_OUT, E_IN]
    return sum(1 for e in edges if t >= e)


def render_frame(frame, t, out):
    """frame: H x W x 4 uint8 source; out: same-shape array written in place"""
    if is_face(t) and not face_has_overlay(t):
        out[:] = frame
        return
    src = skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kOpaque_AlphaType)
    surf = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    n = blur_samples(t)
    if n == 1:
        scene(surf.getCanvas(), src, t)
        return
    seg = segment_of(t)
    ts = [t + (k + 0.5) / n * SHUTTER / FPS for k in range(n)]
    ts = [x for x in ts if segment_of(x) == seg] or [t]
    acc = np.zeros((H, W, 4), np.float32)
    for x in ts:
        scene(surf.getCanvas(), src, x)
        acc += out
    out[:] = (acc / len(ts) + 0.5).astype(np.uint8)


# ---------------------------------------------------------------- io
def decode_cmd(extra_in=(), extra_out=()):
    # thread caps keep four parallel 4K chunks inside 16 GB (uncapped, the decoders and x264 pushed the Mac into swap)
    return [FFMPEG, "-v", "error", "-threads", "4", *extra_in, "-i", SRC, *extra_out, "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba",
            "-f", "rawvideo", "-pix_fmt", "rgba", "-"]


def grab(t):
    fi = int(round(t * FPS))
    cmd = decode_cmd(("-ss", f"{fi / FPS:.5f}"), ("-frames:v", "1"))
    raw = subprocess.run(cmd, stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy(), fi


def still(t):
    frame, fi = grab(t)
    out = np.zeros((H, W, 4), np.uint8)
    render_frame(frame, fi / FPS, out)
    return Image.fromarray(out).convert("RGB")


def preview(times, name="sheet"):
    os.makedirs(f"{SP}/prev", exist_ok=True)
    tw_, th_ = 960, 540
    cols = 4
    rows = math.ceil(len(times) / cols)
    sheet = Image.new("RGB", (cols * tw_, rows * th_))
    from PIL import ImageDraw, ImageFont
    d = ImageDraw.Draw(sheet)
    fnt = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 30)
    for i, t in enumerate(times):
        sheet.paste(still(t).resize((tw_, th_), Image.LANCZOS), (i % cols * tw_, i // cols * th_))
        x, y = i % cols * tw_, i // cols * th_
        d.rectangle([x, y, x + 110, y + 40], fill="black")
        d.text((x + 6, y + 4), f"{t:.2f}", fill="yellow", font=fnt)
    sheet.save(f"{SP}/prev/{name}.jpg", quality=88)


def full(out_path, f0=0, f1=NFRAMES):
    extra_in = ("-ss", f"{f0 / FPS:.6f}") if f0 > 0 else ()
    dec = subprocess.Popen(decode_cmd(extra_in, ("-frames:v", str(f1 - f0))), stdout=subprocess.PIPE, bufsize=W * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-threads", "4",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    out = np.zeros((H, W, 4), np.uint8)
    i = f0
    while i < f1:
        raw = dec.stdout.read(W * H * 4)
        if len(raw) < W * H * 4:
            break
        frame = np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy()
        render_frame(frame, i / FPS, out)
        enc.stdin.write(out.tobytes())
        if (i - f0) % 60 == 0:
            print(f"  frame {i} ({f0}-{f1})", flush=True)
        i += 1
    enc.stdin.close()
    enc.wait()
    print("frames", i - f0, "->", out_path)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "preview":
        preview([float(x) for x in sys.argv[2:]])
    elif cmd == "sheet":
        preview([float(x) for x in sys.argv[3:]], sys.argv[2])
    elif cmd == "still":
        os.makedirs(f"{SP}/prev", exist_ok=True)
        still(float(sys.argv[2])).save(f"{SP}/prev/still_{sys.argv[2]}.jpg", quality=92)
    elif cmd == "full":
        if len(sys.argv) > 4:
            full(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
        else:
            full(sys.argv[2])
