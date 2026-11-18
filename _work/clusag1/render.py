"""clusag1 (sources/claude-usage/clusag1.mp4, 142.51 s, 3840x2160 29.97 fps). Part 1 of 5: "Claude limit, 8 lifehacks".

Look A, "Claude's own world": claude.ai rebuilt in its own paper, ink and orange (Source Serif 4 headings, Inter for UI),
cream cards over his face, the 90sec kind of motion (one soft entrance, no overshoot; his video shrinks into a window
and dissolves into the page, and opens back from one). Scenario: motion_scenario.md.

Five takeovers on the claude.ai page: the re-reading sweep (TK1), the tokenizer (TK2), the staircase (TK3), his four
follow-up messages (TK4), the edit button (TK5). Three objects run through the whole video: the limit card, the token
counter and the 8-lifehack navigator.

Word times: transcript.txt (whisper large-v3 corrected by hand in make_text.py, then align_mms.py).

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4 [f0 f1]
"""
import math
import os
import subprocess
import sys

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/claude-usage/clusag1.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 3840, 2160
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 4271
END = NFRAMES / FPS
SHUTTER = 0.5

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
# hook: "Bilarmidingiz, siz Claudeʼga yozgan oʻninchi xabar birinchi xabaringizdan oʻn bir marta qimmat ekanini?"
HOOK_IN = 0.55         # "siz"          the thread card comes in on the right
ROWS = [0.80 + i * 0.14 for i in range(10)]   # ten messages stack up, the 10th on "xabar" 2.06
ONE = 2.50             # "birinchi"     the cost bars grow in a wave, row 1 gets "1×"
ELEVEN = 4.04          # "oʻn bir"      row 10 turns orange, "11×" lands
QIMMAT = 4.66          # "qimmat"
HOOK_OUT = 5.22        # gone before the cut at 5.67
PR_IN = 6.00           # "gap promptda" a "prompt" pill, left
PR_STRIKE = 6.52       # "emas"
PR_OUT = 6.78

TK = [(6.88, 16.84), (47.91, 66.05), (73.91, 80.25), (98.40, 108.21), (123.08, 132.50)]
TIN, TOUT = 0.78, 0.55          # his video shrinks into a window and dissolves / opens back out of one


# TK1 "Claude yangi xabaringizni oʻqish uchun boshida yozgan har bitta xabaringizni qaytadan oʻqib chiqadi … limit … tez ketib qoladi"
T1_TYPE = (7.40, 8.40)          # "Claude yangi xabaringizni" the new message types in the composer
T1_SEND = 8.56                  # "oʻqish"
T1_SWEEP = (9.26, 12.38)        # "boshida … oʻqib chiqadi"  the reading sweep runs top to bottom
T1_LIM = 13.86                  # "limitingiz"
T1_BITES = [15.76, 16.00, 16.22]    # "tez ketib qoladi"
NEW_MSG = "Endi tugmani koʻk qil"   # my wording: he doesn't say a message

# my story: "Avvallari Claude limitimni har kun tugatib qoʻyardim, lekin … soatlab foydalanaman"
WEEK_IN = 17.30
HAR_KUN = 18.46                 # "har kun"      the seven days fill to red, one after another
TUGADI = 18.90                  # "tugatib"
LEKIN = 19.76                   # "lekin"        they drain back to calm
SOATLAB = 23.80                 # "soatlab"
WEEK_OUT = 24.70

# the promise: "8 ta lifehackʼdan keyin, 20 dollarlik … xuddi 100 dollarlik obunadan foydalangandek foydalanasiz"
NAV_IN = 26.52                  # "sakkizta"
NAV_DOCK = 28.30                # "siz"  the tiles glide into the top-left dock
PRO_IN = 28.50                  # "yigirma"
MAX_IN = 30.93                  # "yuz"
EQUAL = 32.01                   # "foydalangandek"   Pro's bar stretches to Max's
EQ_OK = 32.88                   # "foydalanasiz"
PLANS_OUT = 33.40
LIM2_IN = 36.59                 # "limitingizni"
LIM2_OK = 38.47                 # "qoʻymaysiz"
LIM2_OUT = 38.92

# like + subscribe (rea5's channel card), "boshladik" 43.15
YT_IN = (39.30, 39.78)
CUR_IN = (39.70, 40.42)
LIKE_CLICK = 40.73              # "like"
CUR_TO_SUB = (40.95, 41.38)
SUB_CLICK = 41.53               # "obuna"
MORPH = (SUB_CLICK + 0.03, SUB_CLICK + 0.37)
CUR_OUT = (41.95, 42.25)
YT_OUT = (42.75, 43.18)

# chapter 0: "Claude oʻzi qanaqasiga limitini ketkazishini tushunamiz"
CH0_WORDS = [("Limit", 45.15), ("qanday", 45.65), ("ketadi?", 46.59)]
CH0_OUT = 47.40

# TK2, the tokenizer
SOZ = 49.09                     # "soʻz"
YOQ = 50.05                     # "yoʻq"        strike
TOKEN = 51.15                   # "token"
SOZ_OUT = 51.90
COMP_IN = 52.19                 # "Misol"
SENT = [("Men", 52.89, 53.13), ("bugun", 53.17, 53.51), ("darsga", 53.55, 53.89), ("bordim", 53.93, 54.29)]
TORTTA = 55.15                  # "toʻrtta soʻz"
CL_UCHUN = 56.73                # "Claude uchun"
SPLIT = 57.09                   # the six token chunks
OLTITA = 57.57                  # "oltita token"
EQ_PUSH = 59.95                 # "bizning oʻnta"  the sentence goes up as the equation comes
EQ_A = 60.35                    # "oʻnta soʻz"
EQ_B = (61.93, 62.41)           # "oʻn oʻn beshta"
T2_LIM = 64.51                  # "Claude"
T2_FLY = (64.85, 65.55)
T2_BITE = 65.61                 # "yeydi"
TOKENS = ["Men", "bugun", "dars", "ga", "bor", "dim"]

# the mini thread on his face: "Har doim … Claude boshidan boʻlgan har bitta xabarni oʻqib chiqib … javobini beradi"
MT_IN = 66.31
MT_NEW = 67.25                  # "xabar"
MT_SWEEP = (68.75, 70.90)       # "boshidan … oʻqib chiqib"
MT_REPLY = 73.05                # "javobini"
MT_OUT = 73.42

# TK3, the staircase: "birinchi xabaringizga uch yuzta token ketsa, keyingilariga toʻrt besh minglab"
BAR1_RISE = 75.01               # "birinchi"
BAR1 = 75.93                    # "uch yuzta"
BARS = 77.33                    # "keyingi"
MINGLAB = 78.85                 # "minglab"
N_BARS = 16                     # 300 tokens a message: bar 16 = 4 800

# "token nimaligini tushungan boʻlsangiz juda zoʻr … lifehacklarim"
TOKP_IN = 80.61                 # "token"
TOKP_OK = 82.89                 # "zoʻr"
TOKP_OUT = 84.70
NAV2_IN = 85.13                 # "lifehacklarim"
CH1_TK = (87.55, 91.15)         # chapter 1 is a page of its own (from the cut at 87.55)
CH1 = 87.63                     # "Birinchi"     the number lands big
CH1_LABEL = 87.93               # "lifehack"     it glides left, "lifehack" + the title build
CH1_TITLE = 88.47               # "ketma-ket"
CH1_ANIM = 89.01                # "xabarlarni"   messages stack one after another, each throws a coin into the counter
CH1_OUT = 87.30                 # the docked navigator leaves into the window
TK.append(CH1_TK)
TINS = [TIN] * 5 + [0.45]       # a chapter page comes in faster, so the number can land on its word
XATO_IN = 91.01                 # "eng katta xato"
XATO_OUT = 94.60

# TK4, his four messages
QUOTES = [
    [("Yoʻq,", 98.50), ("men", 98.72), ("uni", 98.88), ("qil", 99.06), ("demadim,", 99.22), ("buni", 99.68), ("qil.", 99.92)],
    [("Bu", 100.36), ("men", 100.54), ("xohlagan", 100.70), ("narsa", 101.08), ("emas.", 101.40)],
    [("Boshqa", 101.96), ("fayl", 102.30), ("ishlat.", 102.64)],
    [("Menga", 103.06), ("bu", 103.26), ("faylni", 103.42), ("oʻzgartir.", 103.82)]]
MORE = [105.06, 105.66, 106.20, 106.88, 107.42, 107.76]   # "ketma-ket … doim … xato yozadi": more, faster

# the loop on his face: "xatoni toʻgʻrilash maqsadida yana ketma-ket xabarlarni …"
LOOP_IN = 108.30
LOOP_KEYS = [(108.30, -0.30), (108.82, 0.0), (110.90, 0.5), (112.22, 1.0), (113.00, 1.5)]   # laps; 0 = "xato" (top)
LOOP_HITS = [(108.82, 0), (110.90, 1), (112.22, 0), (113.00, 1)]
LOOP_OUT = 112.95

# "xabarlarimiz koʻpayib ketadi … boshidan qaytadan oʻqib chiqqani tufayli … limitimiz … tez ketib qoladi"
MT2_IN = 113.56
MT2_MORE = 115.82               # "koʻpayib"
MT2_SWEEP = (118.08, 119.36)    # "boshidan qaytadan oʻqib"
LIM4_IN = 120.48                # "limitimiz"
LIM4_BITES = [122.04, 122.26, 122.48]
MT2_OUT = 122.72

# TK5, the edit button
T5_HL = 125.54                  # "xabarimizni"
T5_CUR = (126.30, 127.10)       # the cursor comes onto the bubble
T5_EDIT = 127.68                # "edit"
T5_QALAM = 128.38               # "qalamcha"
T5_CLICK = 129.26               # "bosish"
T5_DEL = (130.30, 130.80)       # "oʻzgartirib"   the old text deletes
T5_TYPE = (130.90, 131.70)      # "tahrirlab"     the new one types
T5_SAVE = 131.88                # "joʻnatish"
OLD_MSG = "Bu men xohlagan narsa emas"
NEW_EDIT = "Faqat 2-faylni oʻzgartir"   # my wording

# "Koʻproq prompt bermaymiz, oʻsha promptni tahrirlab, qayta … beramiz … tejab qoladi"
CMP_L = 134.32                  # "koʻproq"
CMP_X = 135.06                  # "bermaymiz"
CMP_R = 137.32                  # "tahrirlab"
CMP_V = 138.48                  # "qayta"
CMP_OK = 139.30                 # "beramiz"
CMP_OUT = 139.50
LIM5_IN = 140.06                # "orqali"
NAV3_IN = 140.46                # "Claude"
TEJAB = 141.64                  # "tejab"

MOVES = [(a, a + tin, 8) for (a, b), tin in zip(TK, TINS)] + [(b - TOUT, b, 8) for a, b in TK] + [(CH1_LABEL, CH1_LABEL + 0.6, 6), 
    (NAV_DOCK, NAV_DOCK + 0.8, 6), (EQUAL, EQUAL + 0.4, 6), (YT_IN[0], YT_IN[1], 8), (YT_OUT[0], YT_OUT[1], 8),
    (CUR_IN[0], CUR_IN[1], 4), (CUR_TO_SUB[0], CUR_TO_SUB[1], 4), (T5_CUR[0], T5_CUR[1], 4)]
ACTIVE_FROM = HOOK_IN

SFX = [  # (time, kind, peak dB, pan)
    (HOOK_IN, "swish", -31, 0.45)] + [(r, "tick", -32, 0.45) for r in ROWS] + [
    (ONE + 0.1, "pop", -30, 0.45), (ELEVEN, "pop", -27, 0.45), (PR_IN, "pop", -30, -0.45), (PR_STRIKE, "scratch", -31, -0.45),
    (TK[0][0], "swish", -29, 0.0), (T1_SEND, "click", -27, 0.0), (T1_SWEEP[0], "swish", -32, 0.0), (T1_LIM, "pop", -30, 0.5)] + [
    (b, "bite", -28, 0.5) for b in T1_BITES] + [
    (TK[0][1] - TOUT, "swish", -30, 0.0), (WEEK_IN, "swish", -31, 0.45), (TUGADI, "thump", -29, 0.45), (LEKIN, "swish", -32, 0.45),
    (SOATLAB, "ding", -30, 0.45), (NAV_IN, "pop", -29, 0.0), (NAV_DOCK, "swish", -32, -0.4), (PRO_IN, "pop", -29, -0.5),
    (MAX_IN, "pop", -29, 0.5), (EQUAL, "swish", -30, -0.5), (EQ_OK, "ding", -28, -0.5), (LIM2_IN, "pop", -30, 0.5),
    (LIM2_OK, "ding", -29, 0.5), (YT_IN[0], "swish", -31, 0.0), (LIKE_CLICK, "click", -26, 0.3), (SUB_CLICK, "click", -26, -0.05),
    (CH0_WORDS[0][1], "pop", -31, -0.5), (TK[1][0], "swish", -29, 0.0), (SOZ, "pop", -30, 0.0), (YOQ, "scratch", -31, 0.0),
    (TOKEN, "pop", -29, 0.0)] + [(t0, "tick", -33, 0.0) for _, t0, _ in SENT] + [
    (SPLIT + i * 0.08, "tick", -31, -0.3 + i * 0.12) for i in range(6)] + [
    (OLTITA, "ding", -29, 0.0), (EQ_PUSH, "swish", -32, 0.0), (EQ_A, "pop", -30, 0.0), (EQ_B[1], "pop", -30, 0.0),
    (T2_BITE, "bite", -28, 0.5), (TK[1][1] - TOUT, "swish", -30, 0.0), (MT_NEW, "tick", -30, -0.5), (MT_SWEEP[0], "swish", -32, -0.5),
    (MT_REPLY, "tick", -31, -0.5), (TK[2][0], "swish", -29, 0.0), (BAR1, "pop", -29, -0.4), (BARS, "swish", -32, 0.0),
    (MINGLAB, "ding", -29, 0.4), (TK[2][1] - TOUT, "swish", -30, 0.0), (TOKP_IN, "pop", -30, -0.5), (TOKP_OK, "ding", -29, -0.5),
    (NAV2_IN, "pop", -31, -0.5), (CH1_TK[0], "swish", -30, 0.0), (CH1, "thump", -28, 0.0), (CH1_LABEL, "swish", -32, -0.3),
    (CH1_TITLE, "pop", -30, 0.2)] + [(CH1_ANIM + i * 0.3, "tick", -31, 0.5) for i in range(5)] + [(CH1_TK[1] - TOUT, "swish", -30, 0.0),
    (XATO_IN, "thump", -29, 0.5), (TK[3][0], "swish", -29, 0.0)] + [
    (q[0][1], "tick", -29, 0.3) for q in QUOTES] + [(m, "tick", -33, 0.0) for m in MORE] + [
    (TK[3][1] - TOUT, "swish", -30, 0.0), (LOOP_IN, "swish", -31, 0.5)] + [(t0, "tick", -30, 0.5) for t0, _ in LOOP_HITS] + [
    (MT2_IN, "swish", -31, -0.5), (MT2_MORE, "tick", -31, -0.5), (MT2_SWEEP[0], "swish", -32, -0.5), (LIM4_IN, "pop", -30, 0.5)] + [
    (b, "bite", -28, 0.5) for b in LIM4_BITES] + [
    (TK[4][0], "swish", -29, 0.0), (T5_CLICK, "click", -26, 0.2), (T5_SAVE, "click", -26, 0.2), (TK[4][1] - TOUT, "swish", -30, 0.0),
    (CMP_L, "pop", -30, -0.5), (CMP_X, "thump", -29, -0.5), (CMP_R, "pop", -30, 0.5), (CMP_OK, "ding", -28, 0.5),
    (LIM5_IN, "pop", -30, 0.5), (TEJAB, "ding", -27, 0.5)]

# ---------------------------------------------------------------- palette (Claude's own paper, ink and accent)
PAGE = (245, 244, 237)                        # claude.ai background
CREAM, CREAM_2, WHITE = (250, 249, 245), (240, 238, 230), (255, 255, 255)
INK, GREY, MUTED, HAIR = (20, 20, 19), (115, 112, 104), (160, 156, 148), (222, 219, 210)
ACCENT = (217, 119, 87)
PEACH = (247, 224, 214)
RED, GREEN = (222, 52, 44), (34, 158, 88)
BAR_GREY = (214, 210, 200)
SKEL = (226, 222, 212)
TINTS = [(248, 220, 205), (240, 228, 198), (216, 230, 208), (213, 227, 240), (244, 214, 210), (245, 234, 196)]   # token chunks

# ---------------------------------------------------------------- layout (px)
RGT_X, RGT_W = 2540, 1180        # right zone (head + sway ends near x 2400; his right hand comes up below y 1880)
LFT_X, LFT_W = 160, 1200         # left zone (the head starts near x 1390 on the closest shot)
RAIL_W = 150                     # claude.ai's collapsed sidebar
CX = RAIL_W + (W - RAIL_W) / 2   # centre of the page's content area
COL_X, COL_W = CX - 850, 1700    # the chat column

TF = {k: skia.Typeface.MakeFromFile(f"{SP}/fonts/{v}.ttf") for k, v in {
    "ui": "Inter-Regular", "uisb": "Inter-SemiBold", "bold": "InterDisplay-Bold", "xb": "InterDisplay-ExtraBold",
    "serif": "SourceSerif4-Display", "rb": "Roboto-Regular", "rbm": "Roboto-Medium"}.items()}
_FONTS, _IMGS, _SVG = {}, {}, {}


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


def ease_out_quart(x):
    return 1 - (1 - clamp(x)) ** 4


def ease_in(x):
    return clamp(x) ** 3


def ease_out_back(x, back=1.7):
    x = clamp(x)
    return 1 + (back + 1) * (x - 1) ** 3 + back * (x - 1) ** 2


def bump(t, t0, amp, dur=0.26):
    x = (t - t0) / dur
    return amp * math.sin(math.pi * x) if 0 <= x <= 1 else 0.0


def keys(t, table):
    """piecewise smooth through (time, value) pairs, held at both ends"""
    if t <= table[0][0]:
        return table[0][1]
    for (t0, v0), (t1, v1) in zip(table, table[1:]):
        if t < t1:
            return lerp(v0, v1, smooth((t - t0) / (t1 - t0)))
    return table[-1][1]


def col(rgb, a=1.0):
    return skia.ColorSetARGB(int(255 * clamp(a)), *(int(v) for v in rgb))


def mix(a, b, k):
    return tuple(int(lerp(x, y, clamp(k))) for x, y in zip(a, b))


def paint(rgb, a=1.0, **kw):
    return skia.Paint(Color=col(rgb, a), AntiAlias=True, **kw)


def stroke(rgb, w, a=1.0, **kw):
    kw.setdefault("StrokeCap", skia.Paint.kRound_Cap)
    kw.setdefault("StrokeJoin", skia.Paint.kRound_Join)
    return paint(rgb, a, Style=skia.Paint.kStroke_Style, StrokeWidth=w, **kw)


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


def soft_shadow(c, x, y, w, h, r, a=0.22, sigma=46, dy=22):
    p = paint((0, 0, 0), a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sigma))
    c.drawRRect(rrect(x, y + dy, w, h, r), p)


def font(kind, size):
    key = (kind, round(size, 2))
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
    if a > 0.002:
        c.drawString(s, x, base, font(kind, size), paint(rgb, a))


def ctext(c, s, cx, base, kind, size, rgb=INK, a=1.0):
    text(c, s, cx - tw(s, kind, size) / 2, base, kind, size, rgb, a)


def rtext(c, s, x, base, kind, size, rgb=INK, a=1.0):
    text(c, s, x - tw(s, kind, size), base, kind, size, rgb, a)


def fmt(n):
    return f"{int(round(n)):,}".replace(",", " ")


def image(name):
    if name not in _IMGS:
        arr = np.array(Image.open(f"{SP}/assets/{name}.png").convert("RGBA"))
        _IMGS[name] = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).withDefaultMipmaps()
    return _IMGS[name]


SAMPLE = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def draw_sprite(c, name, cx, cy, size, a=1.0, shadow=True):
    im = image(name)
    k = size / max(im.width(), im.height())
    w, h = im.width() * k, im.height() * k
    p = skia.Paint(AntiAlias=True, Alphaf=clamp(a))
    if shadow:
        p.setImageFilter(skia.ImageFilters.DropShadow(0, size * 0.025, size * 0.035, size * 0.035, col((0, 0, 0), 0.32)))
    c.drawImageRect(im, skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), SAMPLE, p)


def icon(c, name, cx, cy, size, rgb=INK, a=1.0, sw=1.8):
    """a Lucide line icon centred at (cx, cy), size = its 24-unit box in px (from 90sec's glass.py)"""
    if a <= 0:
        return
    key = (name, tuple(int(v) for v in rgb), round(sw, 2))
    if key not in _SVG:
        svg = open(f"{SP}/src/lucide/{name}.svg").read()
        svg = svg.replace("currentColor", "#%02x%02x%02x" % key[1]).replace('stroke-width="2"', f'stroke-width="{sw}"')
        data = skia.Data.MakeWithCopy(svg.encode())
        stream = skia.MemoryStream(data)        # keep both alive: the stream doesn't own the data
        dom = skia.SVGDOM.MakeFromStream(stream)
        if dom is None:
            raise RuntimeError(f"svg failed: {name}")
        dom.setContainerSize(skia.Size(24, 24))
        _SVG[key] = (dom, data, stream)
    c.save()
    c.translate(cx - size / 2, cy - size / 2)
    c.scale(size / 24, size / 24)
    if a < 0.999:
        c.saveLayer(None, skia.Paint(Alphaf=a))
        _SVG[key][0].render(c)
        c.restore()
    else:
        _SVG[key][0].render(c)
    c.restore()


def draw_on(c, path, pnt, k):
    if k <= 0:
        return
    if k < 1:
        total = 0.0
        m = skia.PathMeasure(path, False)
        while True:
            total += m.getLength()
            if not m.nextContour():
                break
        pnt.setPathEffect(skia.DashPathEffect.Make([total * k, total + 10], 0))
    c.drawPath(path, pnt)


def tick(c, cx, cy, r, rgb, k=1.0, w=None):
    p = skia.Path()
    p.moveTo(cx - r * 0.5, cy + r * 0.02)
    p.lineTo(cx - r * 0.12, cy + r * 0.4)
    p.lineTo(cx + r * 0.55, cy - r * 0.38)
    draw_on(c, p, stroke(rgb, w or r * 0.24), k)


def badge(c, x, y, r, t, t0, rgb=GREEN, cross=False):
    """a disc with a white ✓ or ✗ that settles in softly (no overshoot)"""
    k = clamp((t - t0) / 0.3)
    if k <= 0:
        return
    s = lerp(1.25, 1.0, ease_out_quart(k))
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.saveLayerAlpha(None, int(255 * smooth(k * 2)))
    c.drawCircle(0, 6, r, paint((0, 0, 0), 0.22, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * 0.2)))
    c.drawCircle(0, 0, r, paint(rgb))
    d = clamp((t - t0 - 0.08) / 0.2)
    if cross:
        for i, (a, b) in enumerate((((-1, -1), (1, 1)), ((1, -1), (-1, 1)))):
            p = skia.Path()
            p.moveTo(a[0] * r * 0.38, a[1] * r * 0.38)
            p.lineTo(b[0] * r * 0.38, b[1] * r * 0.38)
            draw_on(c, p, stroke(WHITE, r * 0.2), clamp(d * 2 - i))
    else:
        tick(c, 0, 0, r, WHITE, d)
    c.restore()
    c.restore()


def enter(t, t0, dur=0.7):
    """the one soft entrance (90sec): -> (alpha, rise px, scale)"""
    k = clamp((t - t0) / dur)
    e = ease_out_quart(k)
    return clamp(k / 0.45), (1 - e) * 50, lerp(0.95, 1.0, e)


def shown(c, t, t0, t1, x, y, w, h, fn, dur=0.7, out=0.45):
    """draw fn(c) in a w x h box at (x, y) with the soft entrance at t0 and a soft exit at t1"""
    if t < t0 or (t1 is not None and t >= t1 + out):
        return
    a, rise, s = enter(t, t0, dur)
    if t1 is not None and t > t1:
        k = clamp((t - t1) / out)
        a *= 1 - smooth(k)
        rise -= ease_in(k) * 40
        s *= lerp(1.0, 0.97, smooth(k))
    if a <= 0.002:
        return
    c.save()
    c.translate(x + w / 2, y + h / 2 + rise)
    c.scale(s, s)
    c.translate(-w / 2, -h / 2)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    fn(c)
    if a < 0.999:
        c.restore()
    c.restore()


def card(c, w, h, r=54, fill=CREAM):
    soft_shadow(c, 0, 0, w, h, r)
    c.drawRRect(rrect(0, 0, w, h, r), paint(fill))
    c.drawRRect(rrect(0, 0, w, h, r), stroke(HAIR, 3))


def card_head(c, title, size=88, x=56):
    draw_sprite(c, "claude", x + 40, 96, 96, shadow=False)
    text(c, title, x + 110, 126, "serif", size, INK)


def coin(c, cx, cy, r, rgb=ACCENT):
    """the token mark: two stacked coins, drawn as lines"""
    for dy in (r * 0.28, -r * 0.28):
        c.drawOval(skia.Rect.MakeXYWH(cx - r, cy + dy - r * 0.42, 2 * r, r * 0.84), paint(WHITE))
        c.drawOval(skia.Rect.MakeXYWH(cx - r, cy + dy - r * 0.42, 2 * r, r * 0.84), stroke(rgb, r * 0.16))


def pill(c, cx, cy, s, kind, size, fg, bg, pad=60, h=None, a=1.0, border=None):
    h = h or size * 1.75
    w = tw(s, kind, size) + 2 * pad
    c.drawRRect(rrect(cx - w / 2, cy - h / 2, w, h, h / 2), paint(bg, a))
    if border:
        c.drawRRect(rrect(cx - w / 2, cy - h / 2, w, h, h / 2), stroke(border, 3, a))
    ctext(c, s, cx, cy + size * 0.36, kind, size, fg, a)
    return w


def counter_pill(c, xr, y, n, a=1.0, size=76):
    """the token counter: a white pill with the coin mark, right-aligned at xr"""
    s = f"{fmt(n)} token"
    pw = tw(s, "uisb", size) + size * 3.1
    hh = size * 2
    x = xr - pw
    soft_shadow(c, x, y, pw, hh, hh / 2, a=0.12 * a, sigma=30, dy=12)
    c.drawRRect(rrect(x, y, pw, hh, hh / 2), paint(WHITE, a))
    c.drawRRect(rrect(x, y, pw, hh, hh / 2), stroke(HAIR, 3, a))
    if a > 0.99:
        coin(c, x + size * 1.32, y + hh / 2, size * 0.48)
    text(c, s, x + size * 2.2, y + hh / 2 + size * 0.36, "uisb", size, INK, a)


# ---------------------------------------------------------------- the limit card (a recurring object)
LIM_W, LIM_H = 1180, 520
_RNG = np.random.default_rng(3)
CRUMBS = [(_RNG.uniform(-1, 1), _RNG.uniform(-1, 1), _RNG.uniform(0.7, 1.3)) for _ in range(9)]


def bite_table(t_in, start, bites, ends):
    """(time, % left) keys: hold `start`, then one step down per bite"""
    tab = [(t_in, start)]
    for b, v in zip(bites, ends):
        tab += [(b, tab[-1][1]), (b + 0.08, v)]
    return tab


def draw_limit(c, t, table, bites=(), red_at=None, tag=None):
    """Claude's limit as a card in local coords (LIM_W x LIM_H): logo + "Limit" + "5 soat" pill, a meter of what's left, "N % qoldi".
    tag: (time, kind) with kind "out" (red "Limit tugadi") or "ok" (green ✓ "Tejaldi") or "ok_plain" (✓ only)"""
    card(c, LIM_W, LIM_H)
    card_head(c, "Limit")
    pw = tw("5 soat", "uisb", 56) + 150
    c.drawRRect(rrect(LIM_W - 56 - pw, 50, pw, 96, 48), paint(INK))
    ox = LIM_W - 56 - pw + 52
    c.drawCircle(ox, 98, 24, stroke(WHITE, 7))
    c.drawLine(ox, 98, ox, 84, stroke(WHITE, 6))
    c.drawLine(ox, 98, ox + 10, 104, stroke(WHITE, 6))
    text(c, "5 soat", ox + 44, 118, "uisb", 56, WHITE)
    bx, by, bw, bh = 56, 196, LIM_W - 112, 150
    p = keys(t, table) / 100
    red = smooth((t - red_at) / 0.2) if red_at is not None else 0.0
    c.drawRRect(rrect(bx, by, bw, bh, 40), paint(CREAM_2))
    if p > 0.004:
        fw = max(bh * 0.6, bw * p)
        c.save()
        edge = bx + fw
        for b in bites:      # each bite leaves a scalloped edge that heals
            depth = 1 - smooth((t - b - 0.1) / 0.5)
            if b <= t and depth > 0:
                clip = skia.Path()
                for dy, rr in ((0.16, 0.34), (0.54, 0.38), (0.90, 0.30)):
                    clip.addCircle(edge + 4, by + bh * dy, bh * rr * depth)
                c.clipPath(clip, skia.ClipOp.kDifference, True)
        c.drawRRect(rrect(bx, by, fw, bh, 40), paint(mix(ACCENT, RED, red)))
        c.restore()
    for b in bites:
        dt = t - b
        if 0 <= dt < 0.42:
            x0 = bx + bw * keys(b + 0.1, table) / 100
            for ux, uy, s in CRUMBS:
                x = x0 + ux * 140 * dt / 0.42 + 40
                y = by + bh / 2 + uy * 55 - 150 * dt * s + 1500 * dt * dt
                c.drawCircle(x, y, 12 * s * (1 - dt / 0.42), paint(mix(ACCENT, RED, red)))
    rgb = mix(INK, RED, red)
    text(c, f"{int(round(p * 100))} %", bx, by + bh + 120, "xb", 104, rgb)
    text(c, "qoldi", bx + tw(f"{int(round(p * 100))} %", "xb", 104) + 34, by + bh + 120, "ui", 76, GREY)
    if tag:
        t0, kind = tag
        k = enter(t, t0, 0.3)[0]
        if k > 0 and kind == "out":
            pill(c, LIM_W - 56 - (tw("Limit tugadi", "uisb", 58) + 120) / 2, by + bh + 88, "Limit tugadi", "uisb", 58, WHITE, RED, a=k)
        elif kind in ("ok", "ok_plain"):
            if kind == "ok":
                text(c, "Tejaldi", LIM_W - 200 - tw("Tejaldi", "uisb", 66), by + bh + 112, "uisb", 66, GREEN, k)
            badge(c, LIM_W - 120, by + bh + 88, 60, t, t0)


# ---------------------------------------------------------------- the 8-lifehack navigator (a recurring object)
NAV_T, NAV_G = 150, 26
NAV_ROW = 8 * NAV_T + 7 * NAV_G
NAV_DOCK_XY, NAV_DOCK_S = (150, 110), 0.6


def nav_tile(c, x, y, s, i, cur=0.0, done=0.0, a=1.0):
    ts = NAV_T * s
    c.save()
    c.translate(x, y)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    grow = 1 + 0.08 * cur
    c.translate(ts / 2, ts / 2)
    c.scale(grow, grow)
    c.translate(-ts / 2, -ts / 2)
    soft_shadow(c, 0, 0, ts, ts, ts * 0.28, a=0.2, sigma=ts * 0.18, dy=ts * 0.08)
    c.drawRRect(rrect(0, 0, ts, ts, ts * 0.28), paint(mix(WHITE, ACCENT, cur)))
    c.drawRRect(rrect(0, 0, ts, ts, ts * 0.28), stroke(mix(HAIR, ACCENT, cur), 3 * s))
    ctext(c, str(i + 1), ts / 2, ts / 2 + ts * 0.2, "uisb", ts * 0.52, mix(GREY, WHITE, cur))
    if done > 0:
        c.save()
        c.translate(ts * 0.86, ts * 0.12)
        k = ease_out_quart(done)
        c.scale(lerp(1.3, 1.0, k), lerp(1.3, 1.0, k))
        c.drawCircle(0, 0, ts * 0.22, paint(GREEN, smooth(done * 2)))
        tick(c, 0, 0, ts * 0.22, WHITE, clamp(done * 1.5 - 0.3))
        c.restore()
    if a < 0.999:
        c.restore()
    c.restore()


def draw_nav(c, t):
    """born under his chin with its title on "sakkizta", docked top-left; comes back for chapter 1 and the end"""
    # 1) born, then docked and gone with the plan cards
    if NAV_IN <= t < PLANS_OUT + 0.5:
        g = ease_in_out((t - NAV_DOCK) / 0.8)
        px, py = W / 2 - (NAV_ROW + 140) / 2, 1290
        pa, prise, ps = enter(t, NAV_IN - 0.15, 0.6)
        pa *= 1 - smooth((t - NAV_DOCK) / 0.35)
        if pa > 0.002:
            c.save()
            c.translate(px + (NAV_ROW + 140) / 2, py + 300 + prise)
            c.scale(ps, ps)
            c.translate(-(NAV_ROW + 140) / 2, -300)
            c.saveLayerAlpha(None, int(255 * pa))
            card(c, NAV_ROW + 140, 600)
            ctext(c, "8 ta lifehack", (NAV_ROW + 140) / 2, 190, "serif", 128, INK, enter(t, NAV_IN, 0.5)[0])
            c.restore()
            c.restore()
        out = 1 - smooth((t - PLANS_OUT) / 0.45)
        for i in range(8):
            a, rise, s = enter(t, NAV_IN + i * 0.06, 0.6)
            x0, y0 = px + 70 + i * (NAV_T + NAV_G), py + 330 + rise
            x1, y1 = NAV_DOCK_XY[0] + i * (NAV_T + NAV_G) * NAV_DOCK_S, NAV_DOCK_XY[1]
            gi = ease_in_out((t - NAV_DOCK - i * 0.03) / 0.8)
            nav_tile(c, lerp(x0, x1, gi), lerp(y0, y1, gi), lerp(1.0, NAV_DOCK_S, gi) * s, i, a=a * out)
    # 2) docked again for "lifehacklarim" and chapter 1, tile 1 lights up
    for t_in, t_out in ((NAV2_IN, CH1_OUT), (NAV3_IN, None)):
        if t < t_in or (t_out is not None and t >= t_out + 0.45):
            continue
        out = 1 - smooth((t - t_out) / 0.45) if t_out is not None else 1.0
        for i in range(8):
            a, rise, _ = enter(t, t_in + i * 0.04, 0.6)
            cur = smooth((t - CH1) / 0.35) if (i == 0 and t_out is not None) else (1.0 if (i == 0 and t_out is None) else 0.0)
            done = clamp((t - TEJAB) / 0.35) if (i == 0 and t_out is None) else 0.0
            if t_out is None and i == 0:
                cur = 1 - smooth((t - TEJAB) / 0.35)
            nav_tile(c, NAV_DOCK_XY[0] + i * (NAV_T + NAV_G) * NAV_DOCK_S, NAV_DOCK_XY[1] + rise * 0.5, NAV_DOCK_S, i, cur, done, a * out)


# ---------------------------------------------------------------- a claude.ai thread (pages and the mini cards on his face)
class Msg:
    def __init__(self, kind, t0, text=None, lines=None, red=None, words=None, swap=None):
        self.kind, self.t0, self.text, self.lines, self.red, self.words = kind, t0, text, lines, red, words
        self.swap = swap              # (t, new lines, new red): a reply that regenerates


def msg_h(m, k):
    if m.kind == "u":
        return 130 * k
    return (40 + len(m.lines) * 56 + 20) * k


MSG_GAP = 44


def thread_layout(msgs, t, k):
    """-> [(msg, y, grow)], total height; each message grows in as it appears"""
    out, y = [], 0.0
    for m in msgs:
        g = ease_out_quart((t - m.t0) / 0.45)
        if g <= 0:
            continue
        out.append((m, y, g))
        y += (msg_h(m, k) + MSG_GAP * k) * g
    return out, y


def draw_msg(c, m, x, y, w, t, k, lit=0.0, size=64):
    a = smooth((t - m.t0) / 0.3)
    if a <= 0.002:
        return
    if m.kind == "u":
        hh = 130 * k
        if m.text is not None or m.words is not None:
            s = m.text if m.text is not None else " ".join(wd for wd, _ in m.words)
            bw = tw(s, "ui", size * k) + 90 * k
        else:
            bw = w * 0.85 * m.lines[0] + 90 * k
        bw = min(bw, w)
        bx = x + w - bw
        c.drawRRect(rrect(bx, y, bw, hh - 18 * k, 36 * k), paint(mix(CREAM_2, PEACH, lit), a))
        if m.words is not None:
            xx = bx + 45 * k
            for wd, t0 in m.words:
                wa = smooth((t - t0 + 0.04) / 0.16) * a
                text(c, wd, xx, y + 76 * k, "ui", size * k, INK, wa)
                xx += tw(wd + " ", "ui", size * k)
        elif m.text is not None:
            text(c, m.text, bx + 45 * k, y + 76 * k, "ui", size * k, INK, a)
        else:
            c.drawRRect(rrect(bx + 45 * k, y + 38 * k, bw - 90 * k, 34 * k, 17 * k), paint(BAR_GREY, a))
    else:
        lines, red = m.lines, m.red
        rega = 1.0
        if m.swap is not None and t >= m.swap[0]:
            g = (t - m.swap[0]) / 0.5
            if g < 0.5:
                rega = 1 - smooth(g * 2)
            else:
                lines, red = m.swap[1], m.swap[2]
                rega = smooth((g - 0.5) * 2)
        hh = msg_h(m, k)
        if lit > 0:
            c.drawRRect(rrect(x - 26 * k, y - 10 * k, w * 0.98, hh - 12 * k, 30 * k), paint(PEACH, 0.9 * lit * a))
        draw_sprite(c, "claude", x + 30 * k, y + 50 * k, 56 * k, a=a, shadow=False)
        for i, lw in enumerate(lines):
            rgb = (240, 190, 182) if i == red else SKEL
            c.drawRRect(rrect(x + 100 * k, y + (30 + i * 56) * k, (w - 140 * k) * lw, 32 * k, 16 * k), paint(rgb, a * rega))


def draw_thread(c, msgs, t, x, y0, w, avail, k=1.0, sweep=None, size=64):
    """the column, scrolled so the newest message stays in view; sweep = (t0, t1): an orange read line runs it top to bottom"""
    lay, total = thread_layout(msgs, t, k)
    scroll = max(0.0, total - avail)
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x - 60 * k, y0 - 20, w + 120 * k, avail + 40))
    sy = None
    if sweep is not None and t >= sweep[0]:
        lay0, tot0 = thread_layout(msgs, sweep[0], k)
        p = clamp((t - sweep[0]) / (sweep[1] - sweep[0]))
        sy = p * tot0
    for m, y, g in lay:
        lit = 0.0
        if sy is not None:
            mid = y + msg_h(m, k) / 2
            if sy >= mid:
                t_pass = sweep[0] + mid / max(1.0, thread_layout(msgs, sweep[0], k)[1]) * (sweep[1] - sweep[0])
                lit = lerp(0.35, 1.0, math.exp(-(t - t_pass) / 0.35))
                lit *= 1 - smooth((t - sweep[1] - 1.2) / 0.6)
        draw_msg(c, m, x, y0 + y - scroll, w, t, k, lit, size)
    if sy is not None and t < sweep[1] + 0.25:
        la = 1 - smooth((t - sweep[1]) / 0.25)
        yy = y0 + sy - scroll
        grad = skia.GradientShader.MakeLinear([skia.Point(0, yy - 160 * k), skia.Point(0, yy)], [col(ACCENT, 0), col(ACCENT, 0.16 * la)])
        c.drawRect(skia.Rect.MakeXYWH(x - 40 * k, yy - 160 * k, w + 80 * k, 160 * k), skia.Paint(Shader=grad))
        c.drawRRect(rrect(x - 40 * k, yy - 4 * k, w + 80 * k, 8 * k, 4 * k), paint(ACCENT, la))
    c.restore()


def mini_thread_card(c, t, msgs, sweep, tokens, size=64):
    """left zone: the thread as a cream card with the token counter in its header"""
    w, h, k = LFT_W, 1150, 0.85
    card(c, w, h)
    card_head(c, "Claude")
    counter_pill(c, w - 50, 46, tokens, size=50)
    c.drawLine(0, 190, w, 190, stroke(HAIR, 3))
    draw_thread(c, msgs, t, 90, 240, w - 180, h - 300, k, sweep, size)


# ---------------------------------------------------------------- the claude.ai page
def draw_rail(c):
    """claude.ai's collapsed sidebar: logo, new chat, chats, projects; the avatar at the bottom"""
    c.drawRect(skia.Rect.MakeXYWH(0, 0, RAIL_W, H), paint((240, 238, 230)))
    c.drawLine(RAIL_W, 0, RAIL_W, H, stroke(HAIR, 3))
    draw_sprite(c, "claude", RAIL_W / 2, 110, 70, shadow=False)
    c.drawCircle(RAIL_W / 2, 270, 44, paint(ACCENT))
    c.drawLine(RAIL_W / 2 - 18, 270, RAIL_W / 2 + 18, 270, stroke(WHITE, 7))
    c.drawLine(RAIL_W / 2, 252, RAIL_W / 2, 288, stroke(WHITE, 7))
    icon(c, "message-circle", RAIL_W / 2, 400, 64, GREY)
    icon(c, "layout-template", RAIL_W / 2, 510, 64, GREY)
    c.drawCircle(RAIL_W / 2, H - 110, 46, paint(INK))
    ctext(c, "X", RAIL_W / 2, H - 92, "uisb", 50, WHITE)


def draw_page_base(c):
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))
    draw_rail(c)


def send_button(c, x, y, press=1.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(press, press)
    c.drawRRect(rrect(-56, -56, 112, 112, 28), paint(ACCENT, a))
    pen = stroke(WHITE, 10, a)
    c.drawLine(0, 26, 0, -26, pen)
    c.drawLine(-22, -4, 0, -26, pen)
    c.drawLine(22, -4, 0, -26, pen)
    c.restore()


def composer(c, x, y, w, h, t, typed=None, caret=False, a=1.0, press=1.0, size=88):
    soft_shadow(c, x, y, w, h, 48, a=0.10 * a, sigma=40, dy=18)
    c.drawRRect(rrect(x, y, w, h, 48), paint(WHITE, a))
    c.drawRRect(rrect(x, y, w, h, 48), stroke(HAIR, 3, a))
    if typed:
        text(c, typed, x + 70, y + 120, "ui", size, INK, a)
        if caret and int(t * 2.4) % 2 == 0:
            c.drawRect(skia.Rect.MakeXYWH(x + 70 + tw(typed, "ui", size) + 8, y + 120 - size * 0.78, 7, size * 0.98), paint(ACCENT, a))
    else:
        text(c, "Claudeʼga yozing", x + 70, y + 120, "ui", size, (172, 168, 160), a)
    by = y + h - 76
    chip = "Opus 5.5"
    cw = tw(chip, "uisb", 46) + 70
    c.drawRRect(rrect(x + w - cw - 190, by - 40, cw, 80, 26), paint(CREAM_2, a))
    ctext(c, chip, x + w - cw / 2 - 190, by + 16, "uisb", 46, INK, a)
    send_button(c, x + w - 96, by, press, a)


def typed_at(s, t, t0, t1):
    n = int(round(len(s) * clamp((t - t0) / (t1 - t0))))
    return s[:n]


# TK1: three exchanges, the new message, the sweep
T1_MSGS = [Msg("u", 0, lines=[0.42]), Msg("c", 0, lines=[0.95, 0.6]),
           Msg("u", 0, lines=[0.3]), Msg("c", 0, lines=[0.9, 0.7]),
           Msg("u", T1_SEND, text=NEW_MSG)]
PAGE_K = 1.6                    # the thread a little bigger than claude.ai's, so it reads at 4K
LIM_PAGE = 0.72                 # the limit card on the page, top right under the counter


def page_tk1(c, t):
    draw_page_base(c)
    a0 = enter(t, TK[0][0] + 0.25, 0.7)
    c.save()
    c.translate(0, a0[1])
    c.saveLayerAlpha(None, int(255 * a0[0]))
    draw_thread(c, T1_MSGS, t, COL_X, 150, COL_W, 1480, PAGE_K, T1_SWEEP)
    typing = typed_at(NEW_MSG, t, *T1_TYPE) if t < T1_SEND else ""
    composer(c, COL_X, 1680, COL_W, 300, t, typing, T1_TYPE[0] <= t < T1_SEND, press=1 - bump(t, T1_SEND, 0.18, 0.2))
    p = smooth((t - T1_SWEEP[0]) / (T1_SWEEP[1] - T1_SWEEP[0]))
    counter_pill(c, W - 120, 90, 5200 * p)
    c.restore()
    c.restore()

    def lim(cc):
        draw_limit(cc, t, bite_table(T1_LIM, 62, T1_BITES, [40, 21, 4]), T1_BITES, T1_BITES[-1] + 0.05,
                   (T1_BITES[-1] + 0.1, "out"))
    c.save()
    c.translate(W - 120 - LIM_W * LIM_PAGE, 300)
    c.scale(LIM_PAGE, LIM_PAGE)
    shown(c, t, T1_LIM, None, 0, 0, LIM_W, LIM_H, lim, 0.6)
    c.restore()


# TK2: soʻz → token, the tokenizer, the equation, the bite
def chunk_layout(size, pad, gap):
    ws = [tw(s, "uisb", size) + 2 * pad for s in TOKENS]
    total = sum(ws) + gap * (len(ws) - 1)
    out, x = [], CX - total / 2
    for w_ in ws:
        out.append((x, w_))
        x += w_ + gap
    return out, total


def page_tk2(c, t):
    draw_page_base(c)
    n_tok = 15 * smooth((t - EQ_B[0]) / (EQ_B[1] - EQ_B[0] + 0.2)) if t >= EQ_B[0] else 0
    n_tok = max(n_tok, sum(1 for i in range(6) if t >= SPLIT + i * 0.08))
    counter_pill(c, W - 120, 90, n_tok, enter(t, TK[1][0] + 0.3, 0.6)[0])

    # 1) "soʻz" struck on "yoʻq", then "token"
    if t < SOZ_OUT + 0.5:
        out = 1 - smooth((t - SOZ_OUT) / 0.4)
        a, rise, s = enter(t, SOZ, 0.6)
        slide = ease_in_out((t - TOKEN) / 0.6)
        sw = tw("soʻz", "serif", 360)
        x0 = CX - sw / 2 - slide * 620
        text(c, "soʻz", x0, 1240 + rise, "serif", 360, mix(INK, MUTED, slide), a * out)
        k = ease_in_out((t - YOQ) / 0.32)
        if k > 0:
            c.drawLine(x0 - 30, 1130 + rise, x0 - 30 + (sw + 60) * k, 1130 + rise, stroke(RED, 22, out))
        ta, trise, _ = enter(t, TOKEN, 0.6)
        tw_ = tw("token", "serif", 360)
        text(c, "token", CX - tw_ / 2 + 520, 1240 + trise, "serif", 360, ACCENT, ta * out)

    # 2) the composer, the four words, the arrow, the six chunks, "4 soʻz → 6 token"; pushed up on "Umumiy"
    push = ease_in_out((t - EQ_PUSH) / 0.7)
    if t >= COMP_IN and push < 1:
        c.save()
        c.translate(0, -1400 * push)
        c.saveLayerAlpha(None, int(255 * (1 - smooth(push * 1.6))))
        cw_, ch_ = 2300, 400
        cx0, cy0 = CX - cw_ / 2, 430
        a, rise, _ = enter(t, COMP_IN, 0.6)
        c.save()
        c.translate(0, rise)
        c.saveLayerAlpha(None, int(255 * a))
        soft_shadow(c, cx0, cy0, cw_, ch_, 48, a=0.10, sigma=40, dy=18)
        c.drawRRect(rrect(cx0, cy0, cw_, ch_, 48), paint(WHITE))
        c.drawRRect(rrect(cx0, cy0, cw_, ch_, 48), stroke(HAIR, 3))
        size = 104
        x, base = cx0 + 80, cy0 + 150
        caret, word_x = None, []
        for s, t0, t1 in SENT:
            if t < t0:
                break
            nch = max(1, int(round(len(s) * clamp((t - t0) / (t1 - t0)))))
            text(c, s[:nch], x, base, "ui", size, INK)
            word_x.append((x, tw(s, "ui", size)))
            caret = x + tw(s[:nch], "ui", size)
            x += tw(s + " ", "ui", size)
        if caret is None:
            text(c, "Claudeʼga yozing", cx0 + 80, base, "ui", size, (172, 168, 160))
        elif t < SENT[-1][2] + 0.6 and int(t * 2.4) % 2 == 0:
            c.drawRect(skia.Rect.MakeXYWH(caret + 8, base - 82, 7, 100), paint(ACCENT))
        for i, (wx, ww) in enumerate(word_x):
            k = smooth((t - TORTTA - i * 0.1) / 0.25)
            if k > 0:
                c.drawLine(wx, base + 30, wx + ww, base + 30, stroke(MUTED, 5, k))
                ctext(c, str(i + 1), wx + ww / 2, base + 100, "uisb", 54, GREY, k)
        if t >= TORTTA + 0.3:
            k = enter(t, TORTTA + 0.3, 0.5)[0]
            pw = tw("4 soʻz", "uisb", 60) + 80
            c.drawRRect(rrect(cx0 + cw_ - 80 - pw, cy0 + 70, pw, 100, 50), paint(CREAM_2, k))
            ctext(c, "4 soʻz", cx0 + cw_ - 80 - pw / 2, cy0 + 141, "uisb", 60, GREY, k)
        by = cy0 + ch_ - 80
        chip = "Opus 5.5"
        chip_w = tw(chip, "uisb", 48) + 72
        c.drawRRect(rrect(cx0 + cw_ - chip_w - 200, by - 42, chip_w, 84, 26), paint(CREAM_2))
        ctext(c, chip, cx0 + cw_ - chip_w / 2 - 200, by + 17, "uisb", 48, INK)
        send_button(c, cx0 + cw_ - 100, by)
        c.restore()
        c.restore()
        ay0, ay1 = cy0 + ch_ + 70, 1110
        k = ease_in_out((t - CL_UCHUN) / 0.4)
        if k > 0:
            p = skia.Path()
            p.moveTo(CX, ay0)
            p.lineTo(CX, lerp(ay0, ay1, k))
            c.drawPath(p, stroke(MUTED, 7))
            if k >= 1:
                c.drawLine(CX - 30, ay1 - 30, CX, ay1, stroke(MUTED, 7))
                c.drawLine(CX + 30, ay1 - 30, CX, ay1, stroke(MUTED, 7))
            draw_sprite(c, "claude", CX + 110, (ay0 + ay1) / 2, 76, a=smooth(k * 2), shadow=False)
            text(c, "Claude uchun", CX + 170, (ay0 + ay1) / 2 + 26, "uisb", 72, GREY, smooth(k * 2))
        size, pad, gap = 160, 40, 26
        lay, total = chunk_layout(size, pad, gap)
        ty = 1190
        for i, (x0, w_) in enumerate(lay):
            ea, er, es = enter(t, SPLIT + i * 0.08, 0.5)
            if ea <= 0:
                continue
            c.save()
            c.translate(x0 + w_ / 2, ty + 125 + er)
            c.scale(es, es)
            c.saveLayerAlpha(None, int(255 * ea))
            c.drawRRect(rrect(-w_ / 2, -125, w_, 250, 36), paint(TINTS[i]))
            ctext(c, TOKENS[i], 0, 58, "uisb", size, INK)
            c.restore()
            c.restore()
            ctext(c, str(i + 1), x0 + w_ / 2, ty + 335 + er, "uisb", 60, ACCENT, ea)
        if t >= OLTITA - 0.05:
            ea, er, _ = enter(t, OLTITA - 0.05, 0.6)
            y = 1860 + er
            left, right = "4 soʻz", "6 token"
            lw, rw = tw(left, "serif", 190), tw(right, "serif", 190)
            aw = 260
            x0 = CX - (lw + aw + rw) / 2
            text(c, left, x0, y, "serif", 190, GREY, ea)
            ax = x0 + lw + 50
            c.drawLine(ax, y - 66, ax + aw - 100, y - 66, stroke(MUTED, 9, ea))
            c.drawLine(ax + aw - 140, y - 106, ax + aw - 100, y - 66, stroke(MUTED, 9, ea))
            c.drawLine(ax + aw - 140, y - 26, ax + aw - 100, y - 66, stroke(MUTED, 9, ea))
            text(c, right, x0 + lw + aw, y, "serif", 190, ACCENT, ea)
        c.restore()
        c.restore()

    # 3) "10 soʻz ≈ 10–15 token"
    if t >= EQ_A - 0.1:
        rise_in = (1 - ease_in_out((t - EQ_PUSH) / 0.7)) * 1200
        y = 1220 + rise_in
        a1, r1, _ = enter(t, EQ_A - 0.1, 0.6)
        lw = tw("10 soʻz", "serif", 260)
        eq = tw("≈", "serif", 260)
        rw = tw("10–15 token", "serif", 260)
        x0 = CX - (lw + eq + rw + 160) / 2
        fly = smooth((t - T2_FLY[0]) / (T2_FLY[1] - T2_FLY[0]))
        dim = 1 - 0.5 * fly
        text(c, "10 soʻz", x0, y + r1, "serif", 260, INK, a1 * dim)
        a2, r2, _ = enter(t, EQ_B[0] - 0.1, 0.6)
        text(c, "≈", x0 + lw + 80, y + r2, "serif", 260, MUTED, a2 * dim)
        rx = x0 + lw + eq + 160
        text(c, "10", rx, y + r2, "serif", 260, ACCENT, a2 * dim)
        a3, r3, _ = enter(t, EQ_B[1] - 0.05, 0.5)
        text(c, "–15 token", rx + tw("10", "serif", 260), y + r3, "serif", 260, ACCENT, a3 * dim)
        # the tokens fly into the limit card on "Claude oʻzining limitini"
        if T2_FLY[0] <= t < T2_BITE + 0.1:
            tx, ty = W - 120 - LIM_W * LIM_PAGE * 0.5, 300 + 170
            for j in range(9):
                kj = clamp((t - T2_FLY[0] - j * 0.06) / 0.5)
                if 0 < kj < 1:
                    sx, sy = rx + 160 + j * 60, y - 100
                    e = ease_in_out(kj)
                    xx = lerp(sx, tx, e)
                    yy = lerp(sy, ty, e) - math.sin(math.pi * e) * 300
                    coin(c, xx, yy, 64 * (1 - 0.4 * e))

    def lim(cc):
        draw_limit(cc, t, bite_table(T2_LIM, 70, [T2_BITE], [52]), [T2_BITE])
    c.save()
    c.translate(W - 120 - LIM_W * LIM_PAGE, 300)
    c.scale(LIM_PAGE, LIM_PAGE)
    shown(c, t, T2_LIM, None, 0, 0, LIM_W, LIM_H, lim, 0.6)
    c.restore()


# TK3: the staircase. Bar n = n blocks of 300 tokens: the earlier messages (re-read) in grey, the new one in orange
def page_tk3(c, t):
    draw_page_base(c)
    bw, gap = 130, 44
    total_w = N_BARS * bw + (N_BARS - 1) * gap
    x0, base, blk = CX - total_w / 2, 1800, 80
    c.drawLine(x0 - 60, base + 14, x0 + total_w + 60, base + 14, stroke(HAIR, 5))
    a0 = enter(t, TK[2][0] + 0.3, 0.6)[0]
    text(c, "token", x0 - 60, 330, "uisb", 64, GREY, a0)
    rtext(c, "xabar →", x0 + total_w + 60, base + 230, "uisb", 64, GREY, a0)
    latest = 0
    for n in range(1, N_BARS + 1):
        t0 = BAR1_RISE if n == 1 else BARS + (n - 2) * 0.09
        g = ease_out_quart((t - t0) / 0.4)
        if g <= 0:
            continue
        latest = n
        x = x0 + (n - 1) * (bw + gap)
        nb = n * g
        for b in range(int(math.ceil(nb))):
            frac = clamp(nb - b)
            hh = (blk - 8) * frac
            y = base - b * blk - hh
            rgb = ACCENT if b == n - 1 else BAR_GREY
            c.drawRRect(rrect(x, y, bw, hh, 14), paint(rgb, smooth(g * 3)))
        ctext(c, str(n), x + bw / 2, base + 120, "uisb", 58, GREY, smooth(g * 3))
    if t >= BAR1:
        a, rise, _ = enter(t, BAR1, 0.5)
        pill(c, x0 + bw / 2, base - blk - 110 + rise, "300", "uisb", 62, INK, WHITE, pad=40, a=a, border=HAIR)
    if t >= MINGLAB - 0.1:
        a, rise, _ = enter(t, MINGLAB - 0.1, 0.5)
        x = x0 + (N_BARS - 1) * (bw + gap) + bw / 2
        pill(c, x - 90, base - N_BARS * blk - 110 + rise, "4 800", "uisb", 66, WHITE, ACCENT, pad=44, a=a)
    n_now = 300 * latest if latest else 0
    if latest:
        t0 = BAR1_RISE if latest == 1 else BARS + (latest - 2) * 0.09
        n_now = 300 * (latest - 1) + 300 * ease_out_quart((t - t0) / 0.4)
    counter_pill(c, W - 120, 90, n_now, a0)


# TK4: his four messages, each answered wrong (a red line), and more, faster
def _tk4_msgs():
    ms = [Msg("u", 0, lines=[0.45]), Msg("c", 0, lines=[0.92, 0.78, 0.5], red=1)]
    for q in QUOTES:
        ms.append(Msg("u", q[0][1] - 0.06, words=q))
        ms.append(Msg("c", q[-1][1] + 0.42, lines=[0.86, 0.6], red=1))
    for i, tm in enumerate(MORE):
        ms.append(Msg("u", tm, lines=[0.35 + 0.1 * (i % 3)]) if i % 2 == 0 else Msg("c", tm, lines=[0.8, 0.55], red=0))
    return ms


T4_MSGS = _tk4_msgs()
T4_COUNT = [(TK[3][0], 1800), (QUOTES[0][0][1], 3100), (QUOTES[1][0][1], 4900), (QUOTES[2][0][1], 7100), (QUOTES[3][0][1], 9800),
            (MORE[0], 9800), (MORE[-1] + 0.3, 21400)]


def page_tk4(c, t):
    draw_page_base(c)
    a0 = enter(t, TK[3][0] + 0.25, 0.7)
    c.save()
    c.translate(0, a0[1])
    c.saveLayerAlpha(None, int(255 * a0[0]))
    draw_thread(c, T4_MSGS, t, COL_X, 200, COL_W, 1800, PAGE_K, None, 64)
    counter_pill(c, W - 120, 90, keys(t, T4_COUNT))
    c.restore()
    c.restore()


# TK5: the edit button
CUR_PTS = [(0, 0), (0, 17.4), (4.0, 13.7), (6.9, 20.3), (9.4, 19.2), (6.6, 12.8), (11.6, 12.8)]
CUR_PATH = skia.Path()
CUR_PATH.moveTo(*CUR_PTS[0])
for _pt in CUR_PTS[1:]:
    CUR_PATH.lineTo(*_pt)
CUR_PATH.close()


def draw_cursor(c, x, y, s=8.6, a=1.0, press=1.0):
    if a <= 0.002:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * press, s * press)
    c.save()
    c.translate(0.35, 0.9)
    c.drawPath(CUR_PATH, paint((0, 0, 0), 0.38 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.9)))
    c.restore()
    c.drawPath(CUR_PATH, paint(WHITE, a, Style=skia.Paint.kStroke_Style, StrokeWidth=2.1, StrokeJoin=skia.Paint.kRound_Join))
    c.drawPath(CUR_PATH, paint((0, 0, 0), a))
    c.restore()


def copy_icon(c, cx, cy, s, rgb, a=1.0):
    c.drawRRect(rrect(cx - s * 0.32, cy - s * 0.18, s * 0.5, s * 0.5, s * 0.08), stroke(rgb, s * 0.075, a))
    c.drawRRect(rrect(cx - s * 0.16, cy - s * 0.34, s * 0.5, s * 0.5, s * 0.08), stroke(rgb, s * 0.075, a))


def page_tk5(c, t):
    draw_page_base(c)
    k = 1.7
    size = 64 * k
    a0 = enter(t, TK[4][0] + 0.25, 0.7)
    c.save()
    c.translate(0, a0[1])
    c.saveLayerAlpha(None, int(255 * a0[0]))
    counter_pill(c, W - 120, 90, 9800 + 300 * smooth((t - T5_SAVE) / 0.6))
    # the reply above, from the stacked thread, half out of view
    old = Msg("c", 0, lines=[0.9, 0.82, 0.5], red=1)
    draw_msg(c, old, COL_X, -40, COL_W, t, k)
    # the message: a bubble -> an edit box on the click -> a bubble again with "‹ 2 / 2 ›"
    by = 560
    e_open = ease_in_out((t - T5_CLICK - 0.04) / 0.35)
    e_close = ease_in_out((t - T5_SAVE - 0.04) / 0.35)
    edit = e_open * (1 - e_close)
    if t < T5_CLICK:
        s = OLD_MSG
    elif t < T5_DEL[0]:
        s = OLD_MSG
    elif t < T5_DEL[1]:
        s = OLD_MSG[:int(round(len(OLD_MSG) * (1 - clamp((t - T5_DEL[0]) / (T5_DEL[1] - T5_DEL[0])))))]
    else:
        s = typed_at(NEW_EDIT, t, *T5_TYPE)
    bub_w = tw(s if t >= T5_SAVE else OLD_MSG, "ui", size) + 90 * k
    bw = lerp(bub_w, COL_W, edit)
    bh = lerp(112 * k, 420, edit)
    bx = COL_X + COL_W - bw
    hl = smooth((t - T5_HL) / 0.3) * (1 - edit) * (1 - smooth((t - T5_SAVE) / 0.3))
    fill = mix(CREAM_2, WHITE, edit)
    c.drawRRect(rrect(bx, by, bw, bh, 36 * k), paint(fill))
    if edit > 0:
        c.drawRRect(rrect(bx, by, bw, bh, 36 * k), stroke(ACCENT, 5, edit))
    if hl > 0:
        c.drawRRect(rrect(bx - 14, by - 14, bw + 28, bh + 28, 36 * k + 14), stroke(ACCENT, 6, hl * 0.8))
    tx = bx + 45 * k
    text(c, s, tx, by + 74 * k + edit * 10, "ui", size, INK)
    if T5_CLICK < t < T5_SAVE and int(t * 2.4) % 2 == 0:
        c.drawRect(skia.Rect.MakeXYWH(tx + tw(s, "ui", size) + 6, by + 74 * k + edit * 10 - size * 0.8, 7, size), paint(ACCENT))
    if edit > 0.02:
        ea = smooth((edit - 0.5) * 2)
        sbx = bx + bw - 60
        sw = tw("Save", "uisb", 56) + 100
        c.drawRRect(rrect(sbx - sw, by + bh - 140, sw, 100, 26), paint(INK, ea))
        ctext(c, "Save", sbx - sw / 2, by + bh - 70, "uisb", 56, WHITE, ea)
        cw = tw("Cancel", "uisb", 56) + 100
        c.drawRRect(rrect(sbx - sw - 30 - cw, by + bh - 140, cw, 100, 26), paint(WHITE, ea))
        c.drawRRect(rrect(sbx - sw - 30 - cw, by + bh - 140, cw, 100, 26), stroke(HAIR, 3, ea))
        ctext(c, "Cancel", sbx - sw - 30 - cw / 2, by + bh - 70, "uisb", 56, INK, ea)
        press = bump(t, T5_SAVE, 0.4, 0.2)
        if press > 0:
            c.drawRRect(rrect(sbx - sw, by + bh - 140, sw, 100, 26), paint(WHITE, 0.25 * press))
    # the action row under the bubble: copy + ✎ (on hover); after the save: ‹ 2 / 2 ›
    ry = by + bh + 80
    ra = smooth((t - T5_CUR[1] + 0.2) / 0.25) * (1 - edit)
    ex, cx_ = COL_X + COL_W - 60, COL_X + COL_W - 190
    ring = smooth((t - T5_EDIT) / 0.25) * (1 - smooth((t - T5_CLICK - 0.1) / 0.2))
    pulse = bump(t, T5_QALAM, 0.12, 0.3)
    if ra > 0:
        copy_icon(c, cx_, ry, 74, GREY, ra)
        c.save()
        c.translate(ex, ry)
        c.scale(1 + pulse, 1 + pulse)
        if ring > 0:
            c.drawCircle(0, 0, 66, paint(PEACH, ring))
            c.drawCircle(0, 0, 66, stroke(ACCENT, 6, ring))
        icon(c, "pencil", 0, 0, 74, mix(GREY, ACCENT, ring), ra, sw=2.0)
        c.restore()
        if ring > 0:
            tpw = tw("Edit", "uisb", 50) + 60
            c.drawRRect(rrect(ex - tpw / 2, ry + 100, tpw, 86, 20), paint(INK, ring * ra))
            ctext(c, "Edit", ex, ry + 160, "uisb", 50, WHITE, ring * ra)
    if t >= T5_SAVE:
        va = smooth((t - T5_SAVE - 0.3) / 0.3)
        vx = COL_X + COL_W - 60
        rtext(c, "‹  2 / 2  ›", vx, ry + 22, "uisb", 58, GREY, va)
    # Claude's reply below: wrong (a red line) until the save, then it regenerates right
    rep = Msg("c", 0, lines=[0.92, 0.8, 0.62], red=1, swap=(T5_SAVE + 0.2, [0.9, 0.84, 0.66], None))
    draw_msg(c, rep, COL_X, ry + 240 + edit * 40, COL_W, t, k)
    c.restore()
    c.restore()
    # the cursor: in onto the bubble, to ✎, clicks; then to Save
    if t >= T5_CUR[0]:
        p0 = (W + 80, H + 100)
        p1 = (bx + bw * 0.55, by + 90)
        p2 = (ex + 6, ry + 6)
        sbx = COL_X + COL_W - 60
        p3 = (sbx - 120, by + 420 - 90)
        if t < T5_CUR[1]:
            e = ease_out((t - T5_CUR[0]) / (T5_CUR[1] - T5_CUR[0]))
            x, y = lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e)
        elif t < T5_EDIT:
            e = ease_in_out((t - T5_CUR[1]) / (T5_EDIT - T5_CUR[1]))
            x, y = lerp(p1[0], p2[0], e), lerp(p1[1], p2[1], e)
        elif t < T5_TYPE[1]:
            x, y = p2
            if t > T5_CLICK + 0.3:
                e = ease_in_out((t - T5_CLICK - 0.3) / 0.5)
                x, y = lerp(p2[0], p2[0] + 260, e), lerp(p2[1], p2[1] + 300, e)
        else:
            e = ease_in_out((t - T5_TYPE[1]) / (T5_SAVE - T5_TYPE[1] - 0.02))
            x, y = lerp(p2[0] + 260, p3[0], e), lerp(p2[1] + 300, p3[1], e)
        press = 1 - 0.15 * (bump(t, T5_CLICK, 1, 0.16) + bump(t, T5_SAVE, 1, 0.16))
        ca = smooth((t - T5_CUR[0]) / 0.1) * (1 - smooth((t - T5_SAVE - 0.4) / 0.3))
        draw_cursor(c, x, y, 8.6, ca, press)


# ---------------------------------------------------------------- a lifehack chapter: the number big, the title, the lifehack in motion
def draw_chapter_page(c, t, n, t_in, t_num, t_label, title, anim):
    """n = the lifehack's number (1-8); title = [(line, t)]; anim(c, t, x, y, w, h) draws in the area under the title"""
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))
    ns = 0.8
    nx0 = W / 2 - NAV_ROW * ns / 2
    for i in range(8):
        a, rise, _ = enter(t, t_in + 0.1 + i * 0.03, 0.5)
        cur = smooth((t - t_num) / 0.35) if i == n - 1 else 0.0
        nav_tile(c, nx0 + i * (NAV_T + NAV_G) * ns, 150 + rise * 0.6, ns, i, cur, 1.0 if i < n - 1 else 0.0, a)
    # the number: lands big in the middle, then glides left to make room
    g = ease_in_out((t - t_label) / 0.6)
    size = lerp(1500, 1150, g)
    cx, cy = lerp(W / 2, 760, g), lerp(1180, 1200, g)
    a, rise, s = enter(t, t_num - 0.04, 0.6)
    s = lerp(0.85, 1.0, (s - 0.95) / 0.05)
    c.save()
    c.translate(cx, cy + rise)
    c.scale(s, s)
    ctext(c, str(n), 0, size * 0.35, "serif", size, ACCENT, a)
    c.restore()
    tx = CH_TX
    la, lr, _ = enter(t, t_label + 0.4, 0.5)
    text(c, "lifehack", tx, 700 + lr, "uisb", 100, ACCENT, la)
    for j, (line, t0) in enumerate(title):
        ta, tr, _ = enter(t, t0, 0.55)
        text(c, line, tx, 930 + j * 240 + tr, "serif", 220, INK, ta)
    ay = 1080 + 240 * (len(title) - 1)
    anim(c, t, tx, ay, W - 200 - tx, H - 160 - ay)


CH_TX = 1380


def bubble(c, x, y, w, h, a=1.0, fill=WHITE, bar=BAR_GREY):
    """a user message on the page: white, hairline, soft shadow, one skeleton line"""
    soft_shadow(c, x, y, w, h, h * 0.3, a=0.10 * a, sigma=26, dy=10)
    c.drawRRect(rrect(x, y, w, h, h * 0.3), paint(fill, a))
    c.drawRRect(rrect(x, y, w, h, h * 0.3), stroke(HAIR, 3, a))
    c.drawRRect(rrect(x + 50, y + h / 2 - 18, w - 100, 36, 18), paint(bar, a))


def anim_stack(c, t, x, y, w, h):
    """chapter 1: messages land one after another on the right; each throws a coin into the big counter under the title"""
    widths = [0.42, 0.3, 0.5, 0.26, 0.38]
    bh, gap = 150, 34
    xr = x + w
    size = 110
    landed, last_land = 0, None
    for i, wf in enumerate(widths):
        t0 = CH1_ANIM + i * 0.3
        k = ease_out_quart((t - t0) / 0.4)
        if k <= 0:
            continue
        bw = 1500 * wf + 100
        by = y + i * (bh + gap)
        dx = (1 - k) * 260
        bubble(c, xr - bw + dx, by, bw, bh, smooth(k * 2))
        f = (t - t0 - 0.15) / 0.45
        if f >= 1:
            landed, last_land = i + 1, t0 + 0.6
    pa = enter(t, CH1_ANIM - 0.3, 0.4)[0]
    if pa > 0:
        s = f"{fmt(1200 * landed)} token"
        pw = tw(s, "uisb", size) + size * 3.1
        sc = 1 + max([bump(t, CH1_ANIM + i * 0.3 + 0.6, 0.07, 0.22) for i in range(5)])
        c.save()
        c.translate(x, y + 40)
        c.scale(sc, sc)
        counter_pill(c, pw, 0, 1200 * landed, pa, size=size)
        c.restore()
    for i, wf in enumerate(widths):
        t0 = CH1_ANIM + i * 0.3
        f = (t - t0 - 0.15) / 0.45
        if 0 < f < 1:
            bw = 1500 * wf + 100
            by = y + i * (bh + gap)
            e = ease_in_out(f)
            sx, sy = xr - bw - 30, by + bh / 2
            ex, ey = x + size * 1.32, y + 40 + size
            coin(c, lerp(sx, ex, e), lerp(sy, ey, e) - math.sin(math.pi * e) * 260, lerp(56, 50, e))


def page_ch1(c, t):
    draw_chapter_page(c, t, 1, CH1_TK[0], CH1, CH1_LABEL, [("Ketma-ket xabarlar", CH1_TITLE)], anim_stack)


PAGES = [page_tk1, page_tk2, page_tk3, page_tk4, page_tk5, page_ch1]


# ---------------------------------------------------------------- overlays on his face
def draw_hook(c, t):
    ROW_H, UNIT, bx = 104, 66, 300
    cost = [1 + i * 10 / 9 for i in range(10)]     # message 1 costs 1, message 10 costs 11

    def fn(cc):
        w, h = RGT_W, 1600
        card(cc, w, h)
        card_head(cc, "Claude")
        for i in range(10):
            k = clamp((t - ROWS[i]) / 0.22)
            if k <= 0:
                continue
            y = 196 + i * ROW_H
            ra = smooth(k)
            dy = (1 - ease_out(k)) * 26
            lit10 = smooth((t - ELEVEN) / 0.25) if i == 9 else 0.0
            lit1 = smooth((t - ONE) / 0.25) * (1 - smooth((t - ELEVEN) / 0.3)) if i == 0 else 0.0
            lbl = f"{i + 1}-xabar"
            bw = tw(lbl, "uisb", 44) + 56
            cc.drawRRect(rrect(bx - 40 - bw, y + dy, bw, 80, 26), paint(mix(CREAM_2, PEACH, lit10), ra))
            text(cc, lbl, bx - 40 - bw + 28, y + dy + 56, "uisb", 44, mix(INK, ACCENT, lit10), ra)
            g = ease_in_out((t - ONE - i * 0.07) / 0.5)
            if g > 0:
                bl = max(22, cost[i] * UNIT * g)
                rgb = mix(BAR_GREY, ACCENT, lit10) if i == 9 else mix(BAR_GREY, INK, 0.75 * lit1)
                cc.drawRRect(rrect(bx, y + dy + 14, bl, 52, 26), paint(rgb, ra))
            if i == 0 and t >= ONE + 0.18:
                text(cc, "1×", bx + cost[0] * UNIT + 30, y + 58, "uisb", 54, GREY, smooth((t - ONE - 0.18) / 0.3))
        if t >= ELEVEN:
            ea, er, _ = enter(t, ELEVEN, 0.6)
            text(cc, "11×", 60, 1500 + er * 0.6, "serif", 250, ACCENT, ea)
            text(cc, "qimmat", 60 + tw("11×", "serif", 250) + 40, 1484, "serif", 120, INK, enter(t, QIMMAT, 0.5)[0])
    shown(c, t, HOOK_IN, HOOK_OUT, RGT_X, 220, RGT_W, 1600, fn, out=0.4)


def draw_prompt_pill(c, t):
    def fn(cc):
        w = pill(cc, 450, 110, "prompt", "uisb", 110, INK, CREAM, pad=90, h=220, border=HAIR)
        k = ease_in_out((t - PR_STRIKE) / 0.25)
        if k > 0:
            cc.drawLine(450 - w / 2 + 40, 110, 450 - w / 2 + 40 + (w - 80) * k, 110, stroke(RED, 18))
    shown(c, t, PR_IN, PR_OUT, 400, 700, 900, 220, fn, 0.5, 0.3)


def draw_week(c, t):
    days = ["Du", "Se", "Ch", "Pa", "Ju", "Sh", "Ya"]

    def fn(cc):
        w, h = RGT_W, 1180
        card(cc, w, h)
        card_head(cc, "Limit")
        tx0, tw_, top, th = 90, 110, 240, 640
        gap = (w - 2 * tx0 - 7 * tw_) / 6
        for i, d in enumerate(days):
            x = tx0 + i * (tw_ + gap)
            used = keys(t, [(WEEK_IN, 0.15), (HAR_KUN + i * 0.07, 0.15), (HAR_KUN + i * 0.07 + 0.3, 1.0),
                            (LEKIN + i * 0.1, 1.0), (LEKIN + i * 0.1 + 0.45, 0.42)])
            full = smooth((used - 0.9) / 0.1)
            cc.drawRRect(rrect(x, top, tw_, th, 36), paint(CREAM_2))
            fh = th * used
            cc.drawRRect(rrect(x, top + th - fh, tw_, fh, 36), paint(mix(ACCENT, RED, full)))
            ctext(cc, d, x + tw_ / 2, top + th + 110, "uisb", 58, GREY)
        tag = enter(t, TUGADI, 0.4)[0] * (1 - smooth((t - LEKIN) / 0.35))
        if tag > 0:
            pill(cc, w - 70 - (tw("Limit tugadi", "uisb", 58) + 120) / 2, 98, "Limit tugadi", "uisb", 58, WHITE, RED, a=tag)
        if t >= SOATLAB:
            a, rise, _ = enter(t, SOATLAB, 0.5)
            hrs = 1 + int(4 * smooth((t - SOATLAB) / 0.7) + 0.0001)
            s = f"{hrs} soat"
            pw = tw("5 soat", "uisb", 58) + 170
            px = w - 70 - pw
            cc.drawRRect(rrect(px, 50 + rise, pw, 100, 50), paint(GREEN, a))
            icon(cc, "timer", px + 62, 100 + rise, 60, WHITE, a, sw=2.2)
            text(cc, s, px + 110, 120 + rise, "uisb", 58, WHITE, a)
    shown(c, t, WEEK_IN, WEEK_OUT, RGT_X, 320, RGT_W, 1180, fn)


def plan_card(cc, t, name, price, fill, stretch=None, ok=None):
    w, h = 1180, 640
    card(cc, w, h)
    card_head(cc, name, 100)
    text(cc, price, 56, 360, "bold", 170, INK)
    text(cc, "/ oy", 56 + tw(price, "bold", 170) + 30, 360, "ui", 76, GREY)
    bx, by, bw, bh = 56, 430, w - 112, 130
    cc.drawRRect(rrect(bx, by, bw, bh, 40), paint(CREAM_2))
    f = fill
    if stretch is not None:
        f = lerp(fill, 1.0, ease_in_out((t - stretch) / 0.45))
    cc.drawRRect(rrect(bx, by, max(bh, bw * f), bh, 40), paint(ACCENT))
    if stretch is None and f > 0.8:
        text(cc, "limit", bx + 50, by + bh / 2 + 22, "ui", 62, WHITE)
    elif stretch is None:
        text(cc, "limit", bx + max(bh, bw * f) + 30, by + bh / 2 + 22, "ui", 62, GREY)
    else:
        a = smooth((t - stretch - 0.2) / 0.3)
        c_old = bx + bw * fill
        cc.drawLine(c_old, by + 22, c_old, by + bh - 22, stroke(WHITE, 8, 0.75 * a))
        text(cc, "xuddi Max", c_old + 40, by + bh / 2 + 24, "uisb", 66, WHITE, a)
        if t < stretch:
            text(cc, "limit", bx + bw * fill + 30, by + bh / 2 + 22, "ui", 62, GREY, 1 - smooth((t - stretch + 0.2) / 0.2))
    if ok is not None:
        badge(cc, w - 110, 96, 62, t, ok)


def draw_plans(c, t):
    shown(c, t, PRO_IN, PLANS_OUT, LFT_X + 20, 560, 1180, 640, lambda cc: plan_card(cc, t, "Pro", "$20", 0.2, EQUAL, EQ_OK))
    shown(c, t, MAX_IN, PLANS_OUT, RGT_X, 560, 1180, 640, lambda cc: plan_card(cc, t, "Max", "$100", 1.0))


def draw_face_limits(c, t):
    shown(c, t, LIM2_IN, LIM2_OUT, RGT_X, 460, LIM_W, LIM_H,
          lambda cc: draw_limit(cc, t, [(LIM2_IN, 72)], tag=(LIM2_OK, "ok_plain")))
    shown(c, t, LIM4_IN, MT2_OUT, RGT_X, 520, LIM_W, LIM_H, out=0.32, fn=
          lambda cc: draw_limit(cc, t, bite_table(LIM4_IN, 38, LIM4_BITES, [24, 11, 0]), LIM4_BITES, LIM4_BITES[-1] + 0.04,
                                (LIM4_BITES[-1], "out")))
    shown(c, t, LIM5_IN, None, RGT_X, 460, LIM_W, LIM_H,
          lambda cc: draw_limit(cc, t, [(LIM5_IN, 78)], tag=(TEJAB, "ok")))


def chapter_card(cc, t, label, title_lines, t_label, t_title):
    w, h = LFT_W, 560 if label else 470
    card(cc, w, h)
    y = 80
    if label:
        a, rise, _ = enter(t, t_label, 0.5)
        text(cc, label, 80, 130 + rise, "uisb", 76, ACCENT, a)
        y = 160
    for j, (ln, t0) in enumerate(title_lines):
        a, rise, _ = enter(t, t0, 0.55)
        text(cc, ln, 80, y + 150 + j * 160 + rise, "serif", 150, INK, a)


def draw_chapters(c, t):
    def ch0(cc):
        w, h = LFT_W, 470
        card(cc, w, h)
        x = 80
        for j, (wd, t0) in enumerate(CH0_WORDS):
            a, rise, _ = enter(t, t0, 0.55)
            line, xx = (0, x + (tw("Limit ", "serif", 150) if j == 1 else 0)) if j < 2 else (1, x)
            text(cc, wd, xx, 210 + line * 170 + rise, "serif", 150, INK, a)
    shown(c, t, CH0_WORDS[0][1] - 0.15, CH0_OUT, LFT_X, 620, LFT_W, 470, ch0, 0.6)



def draw_token_pill(c, t):
    def fn(cc):
        w, h = 760, 230
        soft_shadow(cc, 0, 0, w, h, h / 2)
        cc.drawRRect(rrect(0, 0, w, h, h / 2), paint(CREAM))
        cc.drawRRect(rrect(0, 0, w, h, h / 2), stroke(HAIR, 3))
        coin(cc, 130, h / 2, 56)
        text(cc, "token", 230, h / 2 + 44, "serif", 124, INK)
        badge(cc, w - 120, h / 2, 64, t, TOKP_OK)
    shown(c, t, TOKP_IN, TOKP_OUT, 440, 760, 760, 230, fn)


def draw_xato(c, t):
    def fn(cc):
        w, h = 1060, 230
        soft_shadow(cc, 0, 0, w, h, h / 2)
        cc.drawRRect(rrect(0, 0, w, h, h / 2), paint(RED))
        cc.drawCircle(120, h / 2, 64, paint(WHITE))
        for (a, b) in (((-1, -1), (1, 1)), ((1, -1), (-1, 1))):
            cc.drawLine(120 + a[0] * 24, h / 2 + a[1] * 24, 120 + b[0] * 24, h / 2 + b[1] * 24, stroke(RED, 12))
        text(cc, "Eng katta xato", 220, h / 2 + 40, "uisb", 108, WHITE)
    shown(c, t, XATO_IN, XATO_OUT, RGT_X + 60, 700, 1060, 230, fn)


MT_MSGS = [Msg("u", 0, lines=[0.45]), Msg("c", 0, lines=[0.86, 0.8, 0.5]),
           Msg("u", MT_NEW, lines=[0.4]), Msg("c", MT_REPLY, lines=[0.9, 0.75, 0.6])]
MT2_MSGS = [Msg("u", 0, lines=[0.45]), Msg("c", 0, lines=[0.9, 0.7], red=1), Msg("u", 0, lines=[0.3]), Msg("c", 0, lines=[0.86, 0.5], red=0)] + [
    Msg("u" if i % 2 == 0 else "c", MT2_MORE + i * 0.12, lines=[0.38] if i % 2 == 0 else [0.84, 0.55], red=None if i % 2 == 0 else 1)
    for i in range(6)]


def draw_mini_threads(c, t):
    shown(c, t, MT_IN, MT_OUT, LFT_X, 440, LFT_W, 1150,
          lambda cc: mini_thread_card(cc, t, MT_MSGS, MT_SWEEP, 2900 * smooth((t - MT_SWEEP[0]) / (MT_SWEEP[1] - MT_SWEEP[0]))))
    shown(c, t, MT2_IN, MT2_OUT, LFT_X, 440, LFT_W, 1150,
          lambda cc: mini_thread_card(cc, t, MT2_MSGS, MT2_SWEEP, 4200 + 14000 * smooth((t - MT2_SWEEP[0]) / (MT2_SWEEP[1] - MT2_SWEEP[0]))))


def draw_loop(c, t):
    def fn(cc):
        w, h = RGT_W, 1240
        card(cc, w, h)
        card_head(cc, "Claude")
        laps = keys(t, LOOP_KEYS)
        counter_pill(cc, w - 50, 46, 2100 + 2600 * max(0.0, laps) * 2, size=50)
        cx, cy, r = w / 2, 720, 360
        cc.drawCircle(cx, cy, r, stroke(CREAM_2, 34))
        # the trail behind the dot
        ang = -90 + 360 * laps
        sweep = min(140.0, 360 * max(0.0, laps + 0.3))
        if sweep > 0:
            p = skia.Path()
            p.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), ang - sweep, sweep)
            cc.drawPath(p, stroke(PEACH, 34))
        for j, (lbl, ay) in enumerate((("xato", -1), ("yangi xabar", 1))):
            hit = max([bump(t, th, 0.1, 0.35) for th, s in LOOP_HITS if s == j] + [0.0])
            sx, sy = cx, cy + ay * r
            cc.save()
            cc.translate(sx, sy)
            cc.scale(1 + hit, 1 + hit)
            if j == 0:
                pw = pill(cc, 0, 0, "xato", "uisb", 70, WHITE, RED, pad=70, h=130)
            else:
                pw = pill(cc, 0, 0, "yangi xabar", "uisb", 70, INK, CREAM_2, pad=70, h=130, border=HAIR)
            cc.restore()
        dx, dy = cx + r * math.cos(math.radians(ang)), cy + r * math.sin(math.radians(ang))
        if laps > -0.29:
            cc.drawCircle(dx, dy, 34, paint(ACCENT))
            cc.drawCircle(dx, dy, 34, stroke(WHITE, 6))
        icon(cc, "message-circle", cx, cy, 200, MUTED, 1.0, sw=1.4)
    shown(c, t, LOOP_IN, LOOP_OUT, RGT_X, 380, RGT_W, 1240, fn)


def draw_compare(c, t):
    def left(cc):
        w, h = LFT_W, 1240
        card(cc, w, h)
        dim = smooth((t - CMP_X) / 0.3)
        text(cc, "Ketma-ket", 80, 150, "serif", 120, INK)
        k = 0.8
        y = 250
        for i in range(4):
            m = Msg("u" if i % 2 == 0 else "c", 0, lines=[0.4] if i % 2 == 0 else [0.85, 0.6], red=None if i % 2 == 0 else 1)
            draw_msg(cc, m, 90, y, w - 180, t, k)
            y += msg_h(m, k) + MSG_GAP * k
        bx, by, bw, bh = 80, h - 230, w - 160, 120
        cc.drawRRect(rrect(bx, by, bw, bh, 40), paint(CREAM_2))
        g = ease_out_quart((t - CMP_L - 0.2) / 0.6)
        cc.drawRRect(rrect(bx, by, max(bh, bw * g), bh, 40), paint(RED))
        coin(cc, bx + 80, by + bh / 2, 34, WHITE)
        if dim > 0:
            cc.drawRRect(rrect(0, 0, w, h, 54), paint(PAGE, 0.45 * dim))
        badge(cc, w - 110, 110, 64, t, CMP_X, RED, cross=True)

    def right(cc):
        w, h = RGT_W, 1240
        card(cc, w, h)
        text(cc, "Edit", 80, 150, "serif", 120, INK)
        icon(cc, "pencil", 80 + tw("Edit", "serif", 120) + 80, 112, 90, ACCENT, sw=2.0)
        k = 1.0
        m = Msg("u", 0, text=NEW_EDIT)
        draw_msg(cc, m, 90, 300, w - 180, t, k, size=64)
        va = 1.0 if t >= CMP_V else 0.5
        rtext(cc, "‹  2 / 2  ›", w - 90, 300 + 112 * k + 90, "uisb", 60, mix(GREY, ACCENT, smooth((t - CMP_V) / 0.3)), va)
        draw_msg(cc, Msg("c", 0, lines=[0.9, 0.8, 0.6]), 90, 620, w - 180, t, k)
        bx, by, bw, bh = 80, h - 230, w - 160, 120
        cc.drawRRect(rrect(bx, by, bw, bh, 40), paint(CREAM_2))
        g = ease_out_quart((t - CMP_R - 0.2) / 0.6)
        cc.drawRRect(rrect(bx, by, max(bh, bw * 0.24 * g), bh, 40), paint(ACCENT))
        coin(cc, bx + 80, by + bh / 2, 34, WHITE)
        badge(cc, w - 110, 110, 64, t, CMP_OK)
    shown(c, t, CMP_L, CMP_OUT, LFT_X, 380, LFT_W, 1240, left)
    shown(c, t, CMP_R, CMP_OUT, RGT_X, 380, RGT_W, 1240, right)


# ---------------------------------------------------------------- like + subscribe: rea5's channel card (1.4's vector UI) at 4K
YT_F = 2.3
YT_CARD = (-18.0, -1.0, 1276.0, 128.0)
YT_BX = W / 2 - (YT_CARD[0] + YT_CARD[2]) / 2 * YT_F
YT_BY = H - 92 - YT_CARD[3] * YT_F
AVATAR = (9.5, 20.5, 80.0)
BTN_X, BTN_Y, BTN_H, BTN_BASE = 481.0, 23.0, 80.0, 72.3
PILL_R, PILL_Y, PILL_H, LIKE_BASE = 1248.0, 27.0, 80.0, 76.1
YT_INK, YT_GREY, YT_PILL, YT_DIV = (15, 15, 15), (96, 96, 96), (242, 242, 242), (198, 198, 198)
UP, PAD = 4, 5


def yt_icon(c, name, x0, y0, a=1.0):
    img = image(name)
    c.drawImageRect(img, skia.Rect.MakeXYWH(x0 - PAD, y0 - PAD, img.width() / UP, img.height() / UP), SAMPLE, skia.Paint(Alphaf=a))


def ink_left(s, kind, size):
    b = skia.Rect()
    font(kind, size).measureText(s, skia.TextEncoding.kUTF8, b)
    return b


def yt_text(c, s, kind, size, x, base, rgb, a=1.0):
    text(c, s, x - ink_left(s, kind, size).left(), base, kind, size, rgb, a)


SUB_W0 = 32 + ink_left("Subscribe", "rbm", 27.83).width() + 32
SUBD_TW = ink_left("Subscribed", "rbm", 27.83).width()
SUBD_W = 32 + 36 + 16 + SUBD_TW + 16 + 28 + 34
LIKES_W = ink_left("12K", "rbm", 27.14).width()
LIKE_X0 = PILL_R - (239 + LIKES_W)
LIKE_ICON_X = LIKE_X0 + 36
LIKE_DIV_X = LIKE_ICON_X + 39 + 18 + LIKES_W + 32
LIKE_TIP = (YT_BX + (LIKE_ICON_X + 31.0) * YT_F, YT_BY + 84.0 * YT_F)
SUB_TIP = (YT_BX + (BTN_X + SUB_W0 * 0.62) * YT_F, YT_BY + 74.0 * YT_F)


def draw_yt(c, t):
    if t < YT_IN[0] or t >= YT_OUT[1]:
        return
    hidden = H + 30 - (YT_BY + YT_CARD[1] * YT_F)
    dy = hidden * (1 - ease_out_quart((t - YT_IN[0]) / (YT_IN[1] - YT_IN[0]))) + hidden * ease_in((t - YT_OUT[0]) / (YT_OUT[1] - YT_OUT[0]))
    c.save()
    c.translate(YT_BX, YT_BY + dy)
    c.scale(YT_F, YT_F)
    shape = rrect(YT_CARD[0], YT_CARD[1], YT_CARD[2] - YT_CARD[0], YT_CARD[3] - YT_CARD[1], 36)
    c.save()
    c.translate(0, 8)
    c.drawRRect(shape, paint((0, 0, 0), 0.30, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16)))
    c.restore()
    c.drawRRect(shape, paint(WHITE))
    ax, ay, ad = AVATAR
    av = image("avatar")
    c.drawImageRect(av, skia.Rect.MakeXYWH(ax, ay, ad, ad), skia.SamplingOptions(skia.CubicResampler.Mitchell()), skia.Paint(AntiAlias=True))
    yt_text(c, "Xondamir Xolmurodov", "rbm", 31.74, 115.0, 56.1, YT_INK)
    yt_text(c, "4.83K subscribers", "rb", 23.88, 115.0, 92.7, YT_GREY)
    # subscribe -> subscribed
    m_w = ease_in_out((t - MORPH[0]) / (MORPH[1] - MORPH[0]))
    m_c = ease_in_out((t - SUB_CLICK - 0.04) / 0.12)
    bw = lerp(SUB_W0, SUBD_W, m_w)
    c.drawRRect(rrect(BTN_X, BTN_Y, bw, BTN_H, BTN_H / 2), paint(mix((24, 24, 24), YT_PILL, m_c)))
    yt_text(c, "Subscribe", "rbm", 27.83, BTN_X + 32, BTN_BASE, WHITE, 1 - smooth((t - SUB_CLICK - 0.01) / 0.07))
    a_new = smooth((t - SUB_CLICK - 0.05) / 0.12)
    if a_new > 0:
        bx = BTN_X + 32 + 12 * (1 - a_new)
        yt_icon(c, "bell", bx, 41, a_new)
        yt_text(c, "Subscribed", "rbm", 27.83, bx + 52, BTN_BASE, YT_INK, a_new)
        yt_icon(c, "chevron", bx + 52 + SUBD_TW + 16, 56, a_new)
    # like pill
    pw = 239 + LIKES_W
    c.drawRRect(rrect(LIKE_X0, PILL_Y, pw, PILL_H, PILL_H / 2), paint(YT_PILL))
    yt_text(c, "12K", "rbm", 27.14, LIKE_ICON_X + 57, LIKE_BASE, YT_INK)
    c.drawRect(skia.Rect.MakeXYWH(LIKE_DIV_X, 43, 2, 48), paint(YT_DIV))
    yt_icon(c, "dislike", LIKE_DIV_X + 39, 47)
    tau = t - LIKE_CLICK
    s = keys(tau, [(0, 1), (0.09, 1.22), (0.22, 0.96), (0.36, 1.0)])
    filled = smooth((tau - 0.02) / 0.06)
    c.save()
    c.translate(LIKE_ICON_X + 14, 86)
    c.scale(s, s)
    c.translate(-(LIKE_ICON_X + 14), -86)
    yt_icon(c, "like", LIKE_ICON_X, 45, 1 - filled)
    yt_icon(c, "like_filled", LIKE_ICON_X, 45, filled)
    c.restore()
    c.restore()
    # the cursor
    if CUR_IN[0] <= t < CUR_OUT[1]:
        if t < CUR_IN[1]:
            e = ease_out((t - CUR_IN[0]) / (CUR_IN[1] - CUR_IN[0]))
            x, y = lerp(W + 60, LIKE_TIP[0], e), lerp(H + 80, LIKE_TIP[1], e)
        elif t < CUR_TO_SUB[0]:
            x, y = LIKE_TIP
        elif t < CUR_TO_SUB[1]:
            e = ease_in_out((t - CUR_TO_SUB[0]) / (CUR_TO_SUB[1] - CUR_TO_SUB[0]))
            x, y = lerp(LIKE_TIP[0], SUB_TIP[0], e), lerp(LIKE_TIP[1], SUB_TIP[1], e) - math.sin(math.pi * e) * 100
        else:
            e = ease_in((t - CUR_OUT[0]) / (CUR_OUT[1] - CUR_OUT[0]))
            x, y = SUB_TIP[0] + 320 * e, SUB_TIP[1] + 400 * e
        press = 1 - 0.15 * (bump(t, LIKE_CLICK, 1, 0.16) + bump(t, SUB_CLICK, 1, 0.16))
        a = smooth((t - CUR_IN[0]) / 0.06) * (1 - smooth((t - CUR_OUT[1] + 0.12) / 0.12))
        draw_cursor(c, x, y + dy, 8.6, a, press)


def face_overlays(c, t):
    draw_hook(c, t)
    draw_prompt_pill(c, t)
    draw_week(c, t)
    draw_plans(c, t)
    draw_nav(c, t)
    draw_face_limits(c, t)
    draw_yt(c, t)
    draw_chapters(c, t)
    draw_mini_threads(c, t)
    draw_token_pill(c, t)
    draw_xato(c, t)
    draw_loop(c, t)
    draw_compare(c, t)


# ---------------------------------------------------------------- frame
def takeover(t):
    for i, (a, b) in enumerate(TK):
        if a <= t < b:
            return i
    return None


def footage_window(c, src, s, a, t):
    """his video (with whatever is on it) as a rounded window scaled s about the frame centre"""
    if a <= 0.002:
        return
    w, h = W * s, H * s
    x, y = (W - w) / 2, (H - h) / 2
    r = lerp(0, 90, clamp((1 - s) / 0.5))
    c.save()
    c.saveLayerAlpha(None, int(255 * a))
    soft_shadow(c, x, y, w, h, r, a=0.3, sigma=60, dy=30)
    c.clipRRect(rrect(x, y, w, h, r), True)
    c.translate(x, y)
    c.scale(s, s)
    c.drawImage(src, 0, 0, SAMPLE, skia.Paint(AntiAlias=True))
    face_overlays(c, t)
    c.restore()
    c.restore()


def scene(c, src, t):
    i = takeover(t)
    if i is None:
        c.drawImage(src, 0, 0)
        face_overlays(c, t)
        return
    a, b = TK[i]
    tin = TINS[i]
    PAGES[i](c, t)
    if t < a + tin:
        k = ease_in_out((t - a) / tin)
        footage_window(c, src, lerp(1.0, 0.5, k), 1 - smooth((k - 0.35) / 0.65), t)
    elif t >= b - TOUT:
        k = ease_in_out((t - (b - TOUT)) / TOUT)
        footage_window(c, src, lerp(0.5, 1.0, k), smooth(k / 0.5), t)


def blur_samples(t):
    return max([n for a, b, n in MOVES if a <= t < b], default=1)


def render_frame(frame, t, out):
    """frame: H x W x 4 uint8 source; out: same-shape array written in place"""
    if t < ACTIVE_FROM:
        out[:] = frame
        return
    src = skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kOpaque_AlphaType)
    surf = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    n = blur_samples(t)
    if n == 1:
        scene(surf.getCanvas(), src, t)
        return
    acc = np.zeros((H, W, 4), np.float32)
    for k in range(n):
        scene(surf.getCanvas(), src, t + (k + 0.5) / n * SHUTTER / FPS)
        acc += out
    out[:] = (acc / n + 0.5).astype(np.uint8)


def decode_cmd(extra_in=(), extra_out=()):
    return [FFMPEG, "-v", "error", *extra_in, "-i", SRC, *extra_out, "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba",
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
    for i, t in enumerate(times):
        sheet.paste(still(t).resize((tw_, th_), Image.LANCZOS), (i % cols * tw_, i // cols * th_))
    sheet.save(f"{SP}/prev/{name}.jpg", quality=90)


def full(out_path, f0=0, f1=NFRAMES):
    """frames f0..f1-1 (so the render can run in chunks joined with the concat demuxer)"""
    dec = subprocess.Popen(decode_cmd(("-ss", f"{f0 / FPS:.5f}") if f0 else (), ("-frames:v", str(f1 - f0))),
                           stdout=subprocess.PIPE, bufsize=W * H * 4)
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
        if i % 60 == 0:
            print(f"  frame {i}/{f1}", flush=True)
        i += 1
    enc.stdin.close()
    enc.wait()
    print("frames", i - f0, "->", out_path, flush=True)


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
        f0 = int(sys.argv[3]) if len(sys.argv) > 3 else 0
        f1 = int(sys.argv[4]) if len(sys.argv) > 4 else NFRAMES
        full(sys.argv[2], f0, f1)
