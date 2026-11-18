"""reel2 montage (sources/REELS/2.mp4, 36.30 s, 1080x1920 29.97 fps): "Claude Code for free with OmniRoute".

"Endi siz Claude kodni tekinga ishlatsangiz boʻladi. Ha, toʻgʻri eshitdingiz, tekinga. Uning uchun sizga OmniRoute degan
 plagin kerak boʻladi. Chunki bu plagin … ikki yuzdan ortiq eng zoʻr sunʼiy intellekt modellariga ulab qoʻyadi. Va sizga
 har oy bir yarim milliard bepul token beradi. Bu degani Claudeni limiti qachonki tugab qolsa, plagin avtomatik tarzda …
 keyingi eng zoʻr … modeliga ulab qoʻyadi. … sessiyani oʻrtasida toʻxtab qolmaysiz. Eng qizigʻi esa … promptlaringizni
 qisqartirib, tokenlarni tejashga ham harakat qiladi. Claudeni bepul ishlatib koʻrmoqchimisiz? Kommentga plyus qoldiring
 va men sizga shu plagin linkini tashlab beraman."

Second reel in the REELS style: reel1's engine (split / takeover / white / his full video, word captions, card frame
with glow + border beam, push, blurred-card backdrop, matte pop-out, critter, CTA) with a new timeline and new cards.
"Omni-rot" = OmniRoute (github.com/diegosouzapw/OmniRoute): the accent is its logo's coral #E54D5E and the product
cards borrow its dark dashboard. The rules from reel1 v2 hold (STYLE.md §7 reels rows). Plan: motion_scenario.md.

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4
"""
import json
import math
import os
import re
import subprocess
import sys

import numpy as np
import skia
from PIL import Image, ImageDraw

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
SRC = f"{ROOT}/sources/REELS/2.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1080, 1920
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 1088
END = NFRAMES / FPS


def cut(t_word):
    """layout cuts land 2 frames before the clause's first word"""
    return round((t_word - 2 / FPS) * FPS) / FPS


# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
C_CH = cut(4.56)         # "Uning uchun"         white: Plagin / OmniRoute + the repo card
C_TK1 = cut(7.24)        # "Chunki"              takeover: the repo card glides up, then pushes to the hub map
C_SP1 = cut(12.94)       # "Va sizga"            split: free tiers counter
C_SP2 = cut(15.74)       # "Bu degani"           split (push): Claude Code hits its limit
C_TK2 = cut(18.05)       # "plagin avtomatik"    takeover: the combo falls back to the next model
C_SP3 = cut(23.19)       # "Va shu orqali"       split: the same terminal carries on
C_CU1 = cut(25.93)       # "Eng qizigʻi"         his full video: "Eng / qizigʻi"
C_TK3 = cut(27.59)       # "promptlaringizni"    takeover: the prompt gets compressed
C_Q = cut(31.15)         # "Claudeni bepul"      his full video: the question + the critter
C_CTA = cut(32.91)       # "Kommentga"           his full video: CTA

HOOK_MODE = os.environ.get("HOOK", "A")   # A: the reference's split hook; B: his full video, one-line title
C_HA = cut(2.80)         # "Ha, toʻgʻri…"        (A) hard cut from the split hook to his full video
_HOOK = ([(0.0, C_HA, "split", "hook"), (C_HA, C_CH, "full", "tek")] if HOOK_MODE == "A"
         else [(0.0, C_CH, "full", "hook")])
SEGS = _HOOK + [(C_CH, C_TK1, "white", "ch"), (C_TK1, C_SP1, "take", "tk1"),
        (C_SP1, C_SP2, "split", "sp1"), (C_SP2, C_TK2, "split", "sp2"), (C_TK2, C_SP3, "take", "tk2"),
        (C_SP3, C_CU1, "split", "sp3"), (C_CU1, C_TK3, "full", "cu1"), (C_TK3, C_Q, "take", "tk3"),
        (C_Q, C_CTA, "full", "q"), (C_CTA, END + 1, "full", "cta")]

# hook: Endi 0.10 · siz 0.34 · Claude 0.52 · kodni 0.82 · tekinga 1.30 · ishlatsangiz 1.66 · boʻladi 2.14
TITLE_WORDS = [0.03, 0.10, 0.17]
BOX_GROW = (0.12, 0.29)
BOX_TEXT = (0.27, 0.45)
HOOK_CARD_IN = 0.06
BILL_ROWS = [0.50, 0.62, 0.74]           # "Claude kodni": Pro / Max 5x / Max 20x
ROLL = [1.30, 1.37, 1.44]                # "tekinga": every price rolls to $0
ROLL_DUR = 0.34
PAY_ZERO = 1.70                          # "ishlatsangiz": "Siz toʻlaysiz  $0 / oy" lands
TITLE_OUT = (2.56, 2.72)
HOOK_OUT = (2.56, 2.86)                  # the card drops away before "Ha" 2.80
# Ha 2.80 · toʻgʻri 3.08 · eshitdingiz 3.38 · tekinga 3.84
TEKIN = 3.84 - 1 / FPS                   # "TEKINGA" slams in, the frame shakes
# chapter: Uning 4.56 · OmniRoute 5.40 · degan 5.90 · plagin 6.14 · kerak 6.54 · boʻladi 6.80
OMNI_GROW = (5.36, 5.53)
OMNI_TEXT = (5.51, 5.68)
STAR = (6.50, 7.02)                      # "kerak boʻladi": the star counter rolls to 81.8k
# take 1: Chunki 7.24 · plagin 7.66 · sizni 8.14 · Claude 8.40 · kodingizni 8.70 · ikki 9.26 · yuzdan 9.48 ·
#   ortiq 9.80 · eng 10.22 · zoʻr 10.44 · sunʼiy 10.70 · intellekt 10.94 · modellariga 11.28 · ulab 12.06 · qoʻyadi 12.36
GLIDE = (C_TK1, C_TK1 + 0.30)
PUSH1 = (8.02, 8.36)
CC_NODE = 8.40                           # "Claude": the Claude Code node
HUB_IN = 8.70                            # "kodingizni": the OmniRoute hub + the link down to it
LINK1 = (8.74, 9.02)
COUNT = (9.26, 9.98)                     # "ikki yuzdan ortiq": 0 -> 200+
ICONS_IN = [10.22 + 0.19 * i for i in range(8)]     # "eng zoʻr sunʼiy intellekt modellariga"
SPOKES = (12.04, 12.36)                  # "ulab": the hub's spokes reach every model
LINKED = 12.38                           # "qoʻyadi": ✓ Ulandi
# split 1: Va 12.94 · har 13.36 · oy 13.60 · bir 13.78 · yarim 13.92 · milliard 14.16 · bepul 14.52 · token 14.86
MONTH = 13.36
ODO = (13.78, 14.50)
FREE_PILL = 14.52
BARS_IN = 14.86
# split 2: Bu 15.74 · Claudeni 16.28 · limiti 16.66 · qachonki 16.92 · tugab 17.32 · qolsa 17.62
PUSH_SP = (C_SP2, C_SP2 + 0.32)
STREAM_T0 = C_SP2 - 1.0                  # the session was already running when we arrive
LIMIT = 17.34                            # "tugab": usage 100 %, red box, the stream freezes
USAGE = [(0.0, 0.78), (16.62, 0.80), (17.10, 0.93), (LIMIT, 1.0)]
# take 2: plagin 18.05 · avtomatik 18.55 · Claudeni 19.46 · boshqa 19.91 · keyingi 20.32 · eng 20.79 · zoʻr 20.95 ·
#   modeliga 21.95 · ulab 22.41 · qoʻyadi 22.69
AUTO_PILL = 18.53
CLAUDE_OFF = 19.44
ROUTE = (19.92, 20.36)                   # "boshqa keyingi": the route marker slides to row 2
NEXT_GLOW = 20.77
GEM_ON = 22.39
CONNECTED = 22.67
# split 3: shu 23.31 · orqali 23.47 · sessiyani 24.01 · oʻrtasida 24.47 · toʻxtab 24.97 · qolmaysiz 25.33
FOLD = (C_SP3 + 0.04, C_SP3 + 0.30)
SWITCHED = 23.45
RESUME = 24.00
SESSION = (24.45, 25.40)
PAUSE = 24.95
PAUSE_X = 25.10
NONSTOP = 25.31
# full: Eng 25.93 · qizigʻi 26.07 · esa 26.41 · bu 26.65 · plagin 26.81 · sizni 27.31
ENG = 25.93 - 1 / FPS
QIZ = 26.07 - 1 / FPS
QIZ_END = 26.41 - 1 / FPS
# take 3: promptlaringizni 27.59 · qisqartirib 28.27 · tokenlarni 28.95 · tejashga 29.57 · harakat 30.23
STRIKE = 28.25
COLLAPSE = (28.74, 29.14)
TOK_ROLL = (28.95, 29.45)
SAVED = 29.55
ENGINE = 30.21
# question: Claudeni 31.15 · bepul 31.59 · ishlatib 31.85 · koʻrmoqchimisiz 32.15
MASCOT_IN = (31.12, 31.44)
BUBBLE = [(31.57, "$0"), (32.13, "?"), (33.30, "+")]
# CTA: Kommentga 32.91 · plyus 33.33 · men 34.13 · sizga 34.31 · linkini 35.19
KOMMENT = 32.88
KEYWORD = 33.30
JUMP = 33.30                             # the critter jumps on "plyus"
DM_IN = (34.10, 34.44)                   # "men sizga": the DM notification drops in
DM_LINK = (35.17, 35.45)                 # "linkini": the link gets swept

# sounds: (time, kind, peak dB, pan); voice peaks at -1.5 dB. Reels density (user, 2026-10-27).
SFX = [
    (0.02, "whoosh", -27, 0.0), (ROLL[0], "ticks", -31, 0.0),
    (PAY_ZERO, "kaching", -26, 0.0), (HOOK_OUT[0], "whoosh", -28, 0.0), (TEKIN, "thump", -24, 0.0),
    (C_CH, "whoosh", -26, 0.0), (OMNI_GROW[0], "pop", -28, 0.0),
    (C_TK1, "whoosh", -27, 0.0), (PUSH1[0], "whoosh", -28, 0.0), (CC_NODE, "pop", -28, 0.0),
    (COUNT[0], "ticks", -31, 0.0), (ICONS_IN[0], "pop", -30, -0.3), (LINKED, "ding", -28, 0.0),
    (C_SP1, "whoosh", -27, 0.0), (ODO[0], "ticks", -31, 0.0), (ODO[1], "ding", -28, 0.0),
    (C_SP2, "whoosh", -27, 0.0), (LIMIT, "error", -27, 0.0),
    (C_TK2, "whoosh", -27, 0.0), (AUTO_PILL, "pop", -28, 0.3), (CLAUDE_OFF, "clunk", -26, 0.0),
    (GEM_ON, "click", -25, 0.2), (CONNECTED, "ding", -28, 0.0),
    (C_SP3, "whoosh", -27, 0.0), (RESUME, "typing", -31, 0.0),
    (NONSTOP, "ding", -29, 0.0), (QIZ, "pop", -27, 0.0),
    (C_TK3, "whoosh", -27, 0.0), (STRIKE, "sweep", -30, 0.0), (TOK_ROLL[0], "ticks", -31, 0.2),
    (SAVED, "ding", -28, 0.0),
    (KEYWORD, "pop", -26, 0.0), (DM_IN[0] + 0.12, "notify", -27, 0.0)]

# ---------------------------------------------------------------- look
WHITE = (255, 255, 255)
INK = (11, 15, 17)
GREY = (108, 114, 122)
LIGHT_GREY = (232, 235, 239)
ACCENT = (229, 77, 94)            # OmniRoute's coral (#E54D5E, its logo gradient #E54D5E -> #C93D4E)
ACCENT_2 = (201, 61, 78)
ACCENT_DK = (255, 122, 136)       # the same coral lifted for dark surfaces
BEAM = (255, 196, 203)
SEL = (255, 214, 219)             # text selection
GREEN = (52, 199, 89)
GREEN_DK = (36, 160, 74)
RED = (255, 69, 58)
RED_TXT = (255, 120, 112)
GEM_BLUE = (66, 133, 244)
CLAUDE_OR = (217, 119, 87)
CL_CREAM = (250, 249, 245)        # claude.ai's own paper and ink
CL_ROW = (240, 238, 230)
CL_INK = (61, 57, 41)
TERM_BG = (15, 15, 17)
TERM_ROW = (26, 26, 31)
TERM_TXT = (232, 232, 235)
TERM_DIM = (138, 138, 147)
OR_BG = (18, 20, 23)              # OmniRoute's dark dashboard (docs/screenshots/MainOmniRoute.png)
OR_ROW = (31, 34, 39)
OR_LINE = (52, 56, 63)
OR_TXT = (236, 238, 241)
OR_DIM = (140, 146, 155)
CHAPTER_BG = (253, 253, 253)
YEL_TOP, YEL = (255, 253, 223), (252, 237, 81)

SPLIT_BOX = (117.0, 240.0, 846.0)          # x, top, width (heights come from each card)
HOOK_BOX = (200.0, 1250.0, 680.0)          # (B) the card sits low, under the caption, on his own video
HOOK_SPLIT_BOX = (117.0, 480.0, 846.0)     # (A) the card under the title on the plate (reference hook)
CH_SHIFT = 270.0                           # the chapter block is centred (reel1 v2)
CH_BOX = (117.0, 525.0 + CH_SHIFT, 846.0)
TAKE_CY = 900.0                            # takeover cards are centred on this line; the caption goes under
TAKE_X, TAKE_W = 90.0, 900.0
WIN = (78.0, 1300.0, 924.0)                # the rounded window his footage sits in (runs off the bottom)
WIN_R = 60.0
CAP_SPLIT = 1045.0                         # caption centre line in the split layout

# his footage in the split window at 1:1 (reel1 v2); head.json: hair top 355..403, head cx 470..634 (as reel1)
S_SPLIT = 1.0
RAW_EDGE = 500.0
OX_SPLIT = 540 - 554 * S_SPLIT
OY_SPLIT = WIN[1] - RAW_EDGE * S_SPLIT
CAP_FULL = 1000.0                          # captions on his full video sit below the neck

MATTE_ROWS = 720


# ---------------------------------------------------------------- helpers (argon2 / rea6)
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
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            k = (t - t0) / (t1 - t0)
            return lerp(v0, v1, (1 - math.cos(math.pi * k)) / 2)
    return keys[-1][1]


def bump(t, t0, amp, dur=0.24):
    return amp * keyframes(t - t0, [(0, 0), (dur * 0.33, 1), (dur, 0)]) if t >= t0 else 0.0


def fade(t, t0, dur=0.10):
    return smooth((t - t0) / dur)


def c4(rgb, a=1.0):
    return skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)


def col(rgb, a=1.0):
    return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(round(255 * clamp(a))))


def paint(rgb, alpha=1.0, **kw):
    return skia.Paint(AntiAlias=True, Color4f=c4(rgb, alpha), **kw)


def stroke(rgb, width, alpha=1.0, **kw):
    return paint(rgb, alpha, Style=skia.Paint.kStroke_Style, StrokeWidth=width, **kw)


def blur_paint(rgb, alpha, sigma, style=skia.kNormal_BlurStyle):
    return paint(rgb, alpha, MaskFilter=skia.MaskFilter.MakeBlur(style, max(0.1, sigma)))


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())
SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def to_skia(arr, alpha=skia.kUnpremul_AlphaType):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.kRGBA_8888_ColorType, alphaType=alpha)


# ---------------------------------------------------------------- type
FONT_FILES = {"semi": "InterDisplay-SemiBold", "bold": "InterDisplay-Bold", "xb": "InterDisplay-ExtraBold",
              "ui": "Inter-Regular", "uim": "Inter-Medium", "uisb": "Inter-SemiBold",
              "serif": "DMSerifDisplay-Italic"}
TF = {k: skia.Typeface.MakeFromFile(f"{SP}/fonts/{v}.ttf") for k, v in FONT_FILES.items()}
TF["mono"] = skia.Typeface.MakeFromFile("/System/Library/Fonts/SFNSMono.ttf")
_FONTS = {}


def font(kind, size):
    key = (kind, round(size, 2))
    if key not in _FONTS:
        f = skia.Font(TF[kind], size)
        f.setSubpixel(True)
        f.setHinting(skia.FontHinting.kNone)
        f.setLinearMetrics(True)
        f.setEdging(skia.Font.Edging.kAntiAlias)
        _FONTS[key] = f
    return _FONTS[key]


def fix(s, kind):
    """DM Serif Display has no ʻ / ʼ: use the usual typographic stand-ins ‘ ’"""
    return s.replace("ʻ", "‘").replace("ʼ", "’") if kind == "serif" else s


def tw(s, kind, size):
    return font(kind, size).measureText(fix(s, kind))


def text(c, s, x, base, kind, size, rgb=INK, a=1.0, sh=0.0, glow=None, shader=None, halo=0.0):
    if a <= 0.003:
        return
    s = fix(s, kind)
    f = font(kind, size)
    if halo > 0:                  # a soft dark cloud behind light text on his cream shirt
        c.drawString(s, x, base - size * 0.05, f, blur_paint((0, 0, 0), halo * a, size * 0.22))
    if sh > 0:
        c.drawString(s, x, base + size * 0.05, f, blur_paint((0, 0, 0), sh * a, size * 0.08))
    if glow is not None:
        g_rgb, g_a = glow
        c.drawString(s, x, base, f, blur_paint(g_rgb, g_a * a, size * 0.22))
        c.drawString(s, x, base, f, blur_paint(g_rgb, g_a * 0.8 * a, size * 0.08))
    p = paint(rgb, a)
    if kind == "serif":           # DM Serif has one weight: a hairline of stroke makes it as bold as the Bold sans
        p.setStyle(skia.Paint.kStrokeAndFill_Style)
        p.setStrokeWidth(size * 0.022)
        p.setStrokeJoin(skia.Paint.kRound_Join)
    if shader is not None:
        p.setShader(shader)
    c.drawString(s, x, base, f, p)


def ctext(c, s, cx, base, kind, size, rgb=INK, a=1.0, **kw):
    text(c, s, cx - tw(s, kind, size) / 2, base, kind, size, rgb, a, **kw)


def typed(s, t, span):
    n = int(round(len(s) * prog(t, span)))
    return s[:n], n < len(s) and t >= span[0]


# ---------------------------------------------------------------- words + captions
def load_words():
    sents = []
    for line in open(f"{SP}/transcript.txt"):
        if line.startswith("## "):
            sents.append([])
        m = re.match(r"\[(\d+):([\d.]+)–(\d+):([\d.]+)\] (.+)", line.strip())
        if m and sents:
            sents[-1].append((int(m[1]) * 60 + float(m[2]), int(m[3]) * 60 + float(m[4]), m[5].strip(" ,.?")))
    return sents


SENTS = load_words()
# per sentence: (n_words, accent word indices, glitch word indices); "SPECIAL" phrases are drawn by their own scenes
PHRASE_PLAN = [
    [(2, []), (2, [0]), (1, [0]), (2, [])],
    [(2, [1]), (1, []), ("SPECIAL", 1)],
    [(2, []), (1, []), (2, [0]), (1, []), (2, [])],
    [(2, []), (2, []), (2, [0]), (2, [0, 1]), (1, []), (2, [1]), (2, []), (1, [0]), (2, [0])],
    [(2, []), (2, [0, 1]), (2, [0, 1]), (1, [0]), (2, [0]), (1, [])],
    [(2, []), (2, [1]), (1, []), (2, [], [0]), (1, []), (2, [0]), (1, []), (2, [1]), (2, [1]), (1, []), (2, []),
     (1, []), (2, [0])],
    [(3, []), (1, []), (1, [0]), (1, []), (1, [], [0]), (1, [0])],
    [("SPECIAL", 2), (2, []), (2, []), (1, [0]), (1, [0]), (1, []), (1, [0]), (2, []), (1, [])],
    [(2, [1]), (1, []), (1, [])],
    [("SPECIAL", 11)],
]


def build_phrases():
    out = []
    barriers = []
    for sent, plan in zip(SENTS, PHRASE_PLAN):
        i = 0
        for p in plan:
            if p[0] == "SPECIAL":
                barriers.append(sent[i][0] - 1 / FPS)
                i += p[1]
                continue
            n, acc = p[0], p[1]
            gl = p[2] if len(p) > 2 else []
            words = sent[i:i + n]
            out.append({"words": words, "accent": set(acc), "glitch": set(gl)})
            i += n
        assert i == len(sent), (i, len(sent), sent)
    for a, b in zip(out, out[1:]):
        a["end"] = b["words"][0][0] - 1 / FPS
    out[-1]["end"] = out[-1]["words"][-1][1] + 0.5
    for ph in out:
        for bt in barriers:
            if ph["words"][0][0] < bt < ph["end"]:
                ph["end"] = bt
    return out


PHRASES = build_phrases()


def seg_at(t):
    for s in SEGS:
        if s[0] <= t < s[1]:
            return s
    return SEGS[-1]


# ---------------------------------------------------------------- card frame (border, glow, beam, chrome)
def beam(c, bw, bh, r, t, rgb, a):
    """the reference's border beam: two soft bright streaks running clockwise round the outline, ~495 px/s"""
    per = 2 * (bw + bh) - 8 * r + 2 * math.pi * r
    seg = 150.0
    phase = -(t * 495.0) % per
    path = skia.Path()
    path.addRRect(rrect(0, 0, bw, bh, r))
    for k, alpha in ((4.5, 0.55), (2.2, 1.0)):
        p = stroke(rgb, k * 1.6 if k > 3 else 2.6, a * alpha,
                   PathEffect=skia.DashPathEffect.Make([seg, per / 2 - seg], phase),
                   MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, k), StrokeCap=skia.Paint.kRound_Cap)
        c.drawPath(path, p)


def card_frame(c, bw, bh, t, dark=False, accent=ACCENT, a=1.0, title=None, chrome=True, fill=None):
    """card in base units (0,0)-(bw,bh): shadow, accent glow, fill, edge, beam, mac chrome; returns the clip rrect"""
    r = 21.0
    rr = rrect(0, 0, bw, bh, r)
    c.drawRRect(rrect(0, 12, bw, bh, r), blur_paint((0, 0, 0), 0.20 * a, 26))
    c.drawRRect(rr, blur_paint(accent, 0.42 * a, 13, skia.kOuter_BlurStyle))
    c.drawRRect(rr, paint(fill or (TERM_BG if dark else WHITE), a))
    if chrome:
        top = (22, 22, 26) if dark else (246, 247, 249)
        c.save()
        c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeXYWH(0, 0, bw, 54), paint(top, a))
        c.drawRect(skia.Rect.MakeXYWH(0, 54, bw, 1.2), paint((44, 44, 50) if dark else (226, 229, 233), a))
        for i, rgb in enumerate(((255, 95, 87), (254, 188, 46), (40, 200, 64))):
            c.drawCircle(30 + i * 23, 27, 7.5, paint(rgb, a))
        if title:
            ctext(c, title, bw / 2, 35, "uim", 20, (150, 150, 158) if dark else (110, 114, 120), a)
        c.restore()
    c.drawRRect(rr, stroke(accent, 2.6, 0.95 * a))
    beam(c, bw, bh, r, t, BEAM if accent == ACCENT else lerp_rgb(accent, WHITE, 0.55), a)
    return rr


def lerp_rgb(a, b, k):
    return tuple(lerp(x, y, k) for x, y in zip(a, b))


def place(c, box, bh, draw, a=1.0, scale=1.0, dx=0.0, dy=0.0):
    """draw(c) in base units (846 wide) into box = (x, top, width); optional scale about the card centre"""
    x, y, w = box
    s = w / 846.0
    c.save()
    c.translate(x + dx + w / 2, y + dy + bh * s / 2)
    c.scale(s * scale, s * scale)
    c.translate(-423, -bh / 2)
    if a < 0.998:
        c.saveLayer(None, skia.Paint(Alphaf=max(0.0, a)))
    draw(c)
    if a < 0.998:
        c.restore()
    c.restore()


def card_bottom(box, bh):
    return box[1] + bh * box[2] / 846.0


def card_in(t, t0):
    """a card fades in over 3 frames with a slight scale"""
    k = clamp((t - t0) / 0.10)
    return smooth(k), lerp(0.965, 1.0, ease_out_cubic(k))


# ---------------------------------------------------------------- small widgets
def asterisk(c, cx, cy, r, rgb, a=1.0):
    """Claude Code's ✻ (not in the fonts): 8 rounded spokes"""
    p = stroke(rgb, r * 0.32, a, StrokeCap=skia.Paint.kRound_Cap)
    for k in range(4):
        ang = k * math.pi / 4
        c.drawLine(cx - r * math.cos(ang), cy - r * math.sin(ang), cx + r * math.cos(ang), cy + r * math.sin(ang), p)


def check_mark(c, cx, cy, r, rgb, a=1.0, width=None):
    pen = stroke(rgb, width or r * 0.22, a, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    p = skia.Path()
    p.moveTo(cx - r * 0.42, cy + r * 0.02)
    p.lineTo(cx - r * 0.12, cy + r * 0.32)
    p.lineTo(cx + r * 0.45, cy - r * 0.30)
    c.drawPath(p, pen)


def check_badge(c, t, t0, cx, cy, r, rgb=ACCENT):
    """a filled disc with a white ✓ that pops in (ease-out-back from 0.4)"""
    if t < t0:
        return
    u = clamp((t - t0) / 0.22)
    s = lerp(0.4, 1.0, ease_out_back(u, 2.2))
    a = smooth(u / 0.4)
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.drawCircle(0, 0, r, paint(rgb, a))
    check_mark(c, 0, 0, r, WHITE, a)
    c.restore()


def spinner(c, cx, cy, r, t, rgb, a=1.0):
    ang = (t * 420) % 360
    path = skia.Path()
    path.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), ang, 270)
    c.drawPath(path, stroke(rgb, r * 0.28, a, StrokeCap=skia.Paint.kRound_Cap))


def pill(c, x, y, s, kind, size, fill, ink, a=1.0, padx=18, h=None, icon=None, glow=False):
    """rounded pill with text; returns its width"""
    h = h or size * 1.9
    wd = tw(s, kind, size) + 2 * padx + (size * 1.0 if icon else 0)
    if glow:
        c.drawRRect(rrect(x, y, wd, h, h / 2), blur_paint(fill, 0.5 * a, 12))
    c.drawRRect(rrect(x, y, wd, h, h / 2), paint(fill, a))
    tx = x + padx
    if icon == "check":
        check_mark(c, tx + size * 0.38, y + h / 2, size * 0.75, ink, a, width=size * 0.16)
        tx += size * 1.0
    text(c, s, tx, y + h / 2 + size * 0.36, kind, size, ink, a)
    return wd


def pop_k(t, t0, dur=0.26, s0=0.5, back=2.0):
    u = clamp((t - t0) / dur)
    return lerp(s0, 1.0, ease_out_back(u, back)), smooth(u / 0.35)


def scaled(c, cx, cy, s, a, draw):
    if a <= 0.003 or s <= 0.01:
        return
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.translate(-cx, -cy)
    if a < 0.998:
        c.saveLayer(None, skia.Paint(Alphaf=a))
    draw()
    if a < 0.998:
        c.restore()
    c.restore()


def sweep_hl(c, x, y, w, h, t, span, rgb=SEL, a=1.0):
    k = ease_in_out_cubic(prog(t, span))
    if k > 0:
        c.drawRRect(rrect(x, y, w * k, h, 5), paint(rgb, a))


def ring(c, t, t0, rect, rgb=ACCENT, r=12):
    """a focus ring that draws on and stays (the reference's 'Star' / 'Expensive' rings)"""
    if t < t0:
        return
    k = ease_out_cubic(clamp((t - t0) / 0.2))
    x, y, w, h = rect
    g = 8 * (1 - k)
    c.drawRRect(rrect(x - 6 - g, y - 6 - g, w + 12 + 2 * g, h + 12 + 2 * g, r), stroke(rgb, 3.0, k))


def term_head(c, y, t):
    """Claude Code's welcome box"""
    c.drawRRect(rrect(24, y, 798, 92, 10), stroke(CLAUDE_OR, 1.6))
    asterisk(c, 52, y + 30, 8, CLAUDE_OR)
    text(c, "Welcome to Claude Code!", 72, y + 37, "mono", 21, TERM_TXT)
    text(c, "/help for help, /status for your current setup", 48, y + 70, "mono", 17, TERM_DIM)


def caret(c, x, base, size, t, rgb=TERM_TXT, on=True):
    if on or (t * 2) % 1 < 0.6:
        c.drawRect(skia.Rect.MakeXYWH(x + 2, base - size * 0.82, size * 0.55, size * 1.02), paint(rgb, 0.9))


IMG = {}


def image(name):
    if name not in IMG:
        IMG[name] = to_skia(np.array(Image.open(f"{SP}/assets/{name}.png").convert("RGBA"))).withDefaultMipmaps()
    return IMG[name]


def draw_img(c, name, cx, cy, size, a=1.0):
    img = image(name)
    k = size / max(img.width(), img.height())
    w, h = img.width() * k, img.height() * k
    c.drawImageRect(img, skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), CUBIC, skia.Paint(Alphaf=a))


# ---------------------------------------------------------------- cards (all drawn in base units, 846 wide)
def right_text(c, s, xr, base, kind, size, rgb=INK, a=1.0, **kw):
    text(c, s, xr - tw(s, kind, size), base, kind, size, rgb, a, **kw)


def slide_in(t, t0, dist=16.0, dur=0.24):
    """(alpha, dy) for an item that fades up into place"""
    k = ease_out_cubic(clamp((t - t0) / dur))
    return smooth(k), dist * (1 - k)


def layer(c, a, draw):
    if a <= 0.003:
        return
    if a < 0.998:
        c.saveLayer(None, skia.Paint(Alphaf=a))
    draw()
    if a < 0.998:
        c.restore()


def coral_glow_text(c, s, x, base, kind, size, k_land, a=1.0):
    """counter landing: white -> coral gradient + glow over ~3 frames (the reference's counter pill)"""
    if k_land <= 0:
        text(c, s, x, base, kind, size, WHITE, a)
        return
    sh = skia.GradientShader.MakeLinear([skia.Point(0, base - size * 0.75), skia.Point(0, base)],
                                        [col(lerp_rgb(WHITE, (255, 214, 219), k_land)),
                                         col(lerp_rgb(WHITE, ACCENT_DK, k_land))])
    text(c, s, x, base, kind, size, WHITE, a, glow=(ACCENT, 0.55 * k_land), shader=sh)


def omni_logo(c, cx, cy, s, t=99.0, t0=-99.0, a=1.0):
    """OmniRoute's mark (public/favicon.svg, 32-unit grid) as vectors: coral rounded square, white hub + 6 spokes.
    The spokes grow out of the hub over 0.3 s after t0"""
    u = s / 32.0
    k = ease_out_cubic(clamp((t - t0) / 0.30))
    g = skia.GradientShader.MakeLinear([skia.Point(cx - s / 2, cy - s / 2), skia.Point(cx + s / 2, cy + s / 2)],
                                       [col(ACCENT), col(ACCENT_2)])
    c.drawRRect(rrect(cx - s / 2, cy - s / 2, s, s, 6 * u), skia.Paint(AntiAlias=True, Shader=g, Alphaf=a))
    pen = stroke(WHITE, 1.2 * u, a, StrokeCap=skia.Paint.kRound_Cap)
    ends = [((16, 13), (8, 8), 2.0), ((16, 13), (24, 8), 2.0), ((16, 19), (8, 24), 2.0), ((16, 19), (24, 24), 2.0),
            ((16, 13), (16, 5), 1.5), ((16, 19), (16, 27), 1.5)]
    for (x0, y0), (x1, y1), r in ends:
        ax, ay = cx + (x0 - 16) * u, cy + (y0 - 16) * u
        bx, by = cx + lerp(x0, x1, k) * u - 16 * u, cy + lerp(y0, y1, k) * u - 16 * u
        c.drawLine(ax, ay, bx, by, pen)
        if k > 0.6:
            c.drawCircle(bx, by, r * u * smooth((k - 0.6) / 0.4), paint(WHITE, a))
    c.drawCircle(cx, cy, 3 * u, paint(WHITE, a))


def odometer(c, value, digits, xr, base, size, draw_digit, sep_w):
    """right-aligned rolling digits: each place turns continuously with the value; leading zeros stay hidden.
    digits = how many digit places; groups of 3 get a gap of sep_w"""
    dw = tw("0", "xb", size)
    h = size * 1.05
    x = xr
    for p in range(digits):
        if p and p % 3 == 0:
            x -= sep_w
        x -= dw
        place = 10 ** p
        if value < place * 0.92 and p > 0:
            continue
        d = (value / place) % 10
        lo = int(math.floor(d)) % 10
        frac = d - math.floor(d)
        if p > 0:          # a real odometer: a place only turns while the places below it wrap round
            frac = smooth(clamp((frac - 0.86) / 0.14))
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x - 4, base - size * 0.92, x + dw + 4, base + size * 0.2))
        draw_digit(str(lo), x, base - frac * h)
        if frac > 0.001:
            draw_digit(str((lo + 1) % 10), x, base + (1 - frac) * h)
        c.restore()


# hook: Claude's own billing card (claude.ai paper + ink), every plan rolls to $0
BILL_H = 470.0
PLANS = [("Pro", "Claude Code bilan", 20), ("Max 5x", "5 barobar koʻp limit", 100), ("Max 20x", "20 barobar koʻp limit", 200)]


def card_bill(c, t):
    card_frame(c, 846, BILL_H, t, accent=CLAUDE_OR, fill=CL_CREAM, title="claude.ai  ·  Obuna")
    draw_img(c, "claude", 64, 106, 46)
    text(c, "Claude obunasi", 100, 117, "uisb", 31, CL_INK)
    right_text(c, "har oy", 806, 115, "ui", 23, (128, 124, 110))
    for i, ((name, sub, price), t_in) in enumerate(zip(PLANS, BILL_ROWS)):
        if t < t_in:
            continue
        a, dy = slide_in(t, t_in)
        y = 148 + i * 78 + dy

        def _row(i=i, name=name, sub=sub, price=price, y=y):
            c.drawRRect(rrect(28, y, 790, 66, 14), paint(CL_ROW))
            text(c, name, 52, y + 32, "uisb", 27, CL_INK)
            text(c, sub, 52, y + 56, "ui", 19, (128, 124, 110))
            k = ease_out_cubic(clamp((t - ROLL[i]) / ROLL_DUR))
            v = price * (1 - k)
            done = k >= 1
            s = "$0" if done else f"${int(math.ceil(v - 1e-6))}"
            sz = 34
            if done:
                sc = 1 + bump(t, ROLL[i] + ROLL_DUR, 0.22, 0.22)
                xr = 792
                wd = tw(s, "xb", sz)
                scaled(c, xr - wd / 2, y + 33, sc, 1.0, lambda: text(c, s, xr - wd, y + 45, "xb", sz, GREEN_DK))
                old = f"${price}"
                ox = xr - wd - 22 - tw(old, "uim", 22)
                oa = smooth((t - ROLL[i] - ROLL_DUR) / 0.12)
                text(c, old, ox, y + 42, "uim", 22, (150, 146, 132), oa)
                c.drawLine(ox - 2, y + 34, ox + tw(old, "uim", 22) + 2, y + 34, stroke(RED, 2.4, oa))
            else:
                right_text(c, s, 792, y + 45, "xb", sz, CL_INK)
        layer(c, a, _row)
    c.drawRect(skia.Rect.MakeXYWH(28, 390, 790, 1.5), paint((226, 222, 210)))
    text(c, "Siz toʻlaysiz", 40, 440, "uisb", 28, CL_INK, fade(t, BILL_ROWS[-1]))
    if t >= PAY_ZERO:
        s, a = pop_k(t, PAY_ZERO, 0.28, 0.4, 2.4)
        gk = smooth((t - PAY_ZERO) / 0.2)

        def _zero():
            w0 = tw("$0", "xb", 56)
            w1 = tw(" / oy", "uim", 26)
            x = 806 - w0 - w1
            text(c, "$0", x, 452, "xb", 56, GREEN_DK, glow=(GREEN, 0.45 * gk))
            text(c, " / oy", x + w0, 450, "uim", 26, (128, 124, 110))
        scaled(c, 740, 432, s, a, _zero)


# chapter: the GitHub repo card
REPO_H = 440.0


def star_path(cx, cy, r):
    p = skia.Path()
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        (p.moveTo if i == 0 else p.lineTo)(cx + rr * math.cos(ang), cy + rr * math.sin(ang))
    p.close()
    return p


def card_repo(c, t):
    card_frame(c, 846, REPO_H, t, title="github.com/diegosouzapw/OmniRoute")
    c.drawRRect(rrect(40, 90, 104, 104, 24), blur_paint((0, 0, 0), 0.18, 8))
    omni_logo(c, 92, 138, 104)
    text(c, "OmniRoute", 168, 132, "uisb", 40, INK)
    text(c, "diegosouzapw / OmniRoute", 168, 172, "ui", 25, GREY)
    pill(c, 168 + tw("OmniRoute", "uisb", 40) + 18, 101, "Public", "uim", 19, WHITE, GREY, padx=14, h=36)
    c.drawRRect(rrect(168 + tw("OmniRoute", "uisb", 40) + 18, 101, tw("Public", "uim", 19) + 28, 36, 18),
                stroke((208, 215, 222), 1.5))
    for i, line in enumerate(["Never stop coding. The free AI gateway:", "one endpoint, every model, auto-fallback."]):
        text(c, line, 40, 258 + i * 40, "ui", 28, (40, 44, 50))
    # Star button with the counter
    k = ease_out_cubic(prog(t, STAR))
    v = 81.8 * k
    cnt = f"{v:.1f}k" if v >= 1 else f"{int(v * 1000)}"
    bw = 120 + tw("81.8k", "uisb", 23) + 30
    x0, y0 = 40, 346
    c.drawRRect(rrect(x0, y0, bw, 52, 12), paint((246, 248, 250)))
    c.drawRRect(rrect(x0, y0, bw, 52, 12), stroke((208, 215, 222), 1.5))
    lit = t >= STAR[1]
    c.drawPath(star_path(x0 + 30, y0 + 26, 13), paint((227, 179, 65)) if lit else stroke((90, 96, 104), 2.2))
    text(c, "Star", x0 + 52, y0 + 34, "uisb", 23, INK)
    c.drawRect(skia.Rect.MakeXYWH(x0 + 112, y0, 1.5, 52), paint((208, 215, 222)))
    text(c, cnt, x0 + 128, y0 + 34, "uisb", 23, INK)
    ring(c, t, STAR[1], (x0, y0, bw, 52), ACCENT, 16)
    x = x0 + bw + 14
    for ch in ("MIT", "TypeScript", "1.5B token / oy"):
        w = tw(ch, "uim", 20) + 32
        c.drawRRect(rrect(x, 351, w, 42, 21), paint(LIGHT_GREY))
        text(c, ch, x + 16, 378, "uim", 20, (70, 76, 84))
        x += w + 10


# take 1: Claude Code -> OmniRoute hub -> 200+ models
HUB_H = 920.0
HUB_XY = (423.0, 372.0)
HUB_S = 150.0
CC_XY = (423.0, 150.0)
ICONS = ["gemini", "chatgpt", "deepseek", "qwen", "grok", "kimi", "ollama", "perplexity"]
ICON_S = 100.0
ICON_XY = [(153 + 180 * (i % 4), 592 + 128 * (i // 4)) for i in range(8)]


def pulse_dots(c, p0, p1, t, t0, period=0.7, n=2, rgb=ACCENT_DK):
    """small bright dots running from p0 to p1 once the link exists"""
    if t < t0:
        return
    for j in range(n):
        u = ((t - t0) / period + j / n) % 1.0
        x, y = lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u)
        a = math.sin(math.pi * u)
        c.drawCircle(x, y, 9, blur_paint(rgb, 0.6 * a, 6))
        c.drawCircle(x, y, 4.5, paint(WHITE, a))


def card_hub(c, t):
    card_frame(c, 846, HUB_H, t, dark=True, fill=OR_BG, title="OmniRoute  ·  localhost:20128")
    hx, hy = HUB_XY
    # link Claude Code -> hub
    k = ease_in_out_cubic(prog(t, LINK1))
    if k > 0:
        y0, y1 = CC_XY[1] + 48, hy - HUB_S / 2 - 6
        c.drawLine(hx, y0, hx, lerp(y0, y1, k), stroke(ACCENT, 4, StrokeCap=skia.Paint.kRound_Cap))
        pulse_dots(c, (hx, y0), (hx, y1), t, LINK1[1], 0.6, 1)
    # spokes hub -> models (behind the icons)
    for i, (x, y) in enumerate(ICON_XY):
        kk = ease_in_out_cubic(clamp((t - SPOKES[0] - i * 0.025) / (SPOKES[1] - SPOKES[0])))
        if kk <= 0:
            continue
        p0 = (hx, hy + HUB_S / 2 + 4)
        p1 = (x, y - ICON_S / 2 - 6)
        c.drawLine(*p0, lerp(p0[0], p1[0], kk), lerp(p0[1], p1[1], kk), stroke(ACCENT, 3, 0.75,
                                                                              StrokeCap=skia.Paint.kRound_Cap))
        pulse_dots(c, p0, p1, t, SPOKES[1] + i * 0.05, 0.9, 1)
    # Claude Code node
    if t >= CC_NODE:
        s, a = pop_k(t, CC_NODE)

        def _cc():
            x0, y0 = CC_XY[0] - 170, CC_XY[1] - 48
            c.drawRRect(rrect(x0, y0, 340, 96, 22), paint(OR_ROW))
            c.drawRRect(rrect(x0, y0, 340, 96, 22), stroke(OR_LINE, 1.6))
            draw_img(c, "claude", x0 + 52, CC_XY[1], 52)
            text(c, "Claude Code", x0 + 92, CC_XY[1] + 11, "uisb", 32, OR_TXT)
        scaled(c, *CC_XY, s, a, _cc)
    if t >= LINKED:
        s, a = pop_k(t, LINKED)
        wd = tw("Ulandi", "uisb", 23) + 36 + 23
        scaled(c, 622 + wd / 2, 150, s, a, lambda: pill(c, 622, 127, "Ulandi", "uisb", 23, GREEN, WHITE,
                                                       icon="check", h=46, glow=True))
    # the hub
    if t >= HUB_IN:
        s, a = pop_k(t, HUB_IN, 0.30, 0.4)

        def _hub():
            c.drawRRect(rrect(hx - HUB_S / 2, hy - HUB_S / 2, HUB_S, HUB_S, 28), blur_paint(ACCENT, 0.55, 22))
            omni_logo(c, hx, hy, HUB_S, t, HUB_IN + 0.08)
        scaled(c, hx, hy, s, a, _hub)
    # model icons
    for i, ((x, y), name, t_in) in enumerate(zip(ICON_XY, ICONS, ICONS_IN)):
        if t < t_in:
            continue
        s, a = pop_k(t, t_in, 0.26, 0.45)

        def _ic(x=x, y=y, name=name):
            c.drawRRect(rrect(x - ICON_S / 2, y - ICON_S / 2 + 6, ICON_S, ICON_S, 26), blur_paint((0, 0, 0), 0.45, 10))
            draw_img(c, f"ic_{name}", x, y, ICON_S)
        scaled(c, x, y, s, a, _ic)
    # counter pill
    if t >= COUNT[0]:
        s, a = pop_k(t, COUNT[0], 0.22, 0.6)
        u = prog(t, COUNT)
        v = int(round(200 * (0.88 * u / 0.8 if u < 0.8 else 0.88 + 0.12 * ease_out_cubic((u - 0.8) / 0.2))))
        land = smooth((t - COUNT[1]) / 0.10)

        def _cnt():
            num = f"{v}+" if t >= COUNT[1] else f"{v}"
            w0, w1 = tw("200+", "xb", 58), tw("  ta model", "uisb", 32)
            x = 423 - (w0 + w1) / 2
            c.drawRRect(rrect(x - 34, 806, w0 + w1 + 68, 84, 42), paint((10, 11, 13)))
            c.drawRRect(rrect(x - 34, 806, w0 + w1 + 68, 84, 42), stroke(lerp_rgb(OR_LINE, ACCENT, land), 2))
            coral_glow_text(c, num, x, 868, "xb", 58, land)
            text(c, "  ta model", x + w0, 863, "uisb", 32, OR_TXT)
        scaled(c, 423, 848, s, a, _cnt)


# split 1: free tiers (1.5 B tokens a month)
FREE_H = 640.0
PROVIDERS = [("Gemini", 450, "450M"), ("Cerebras", 360, "360M"), ("Groq", 300, "300M"), ("+ 14 provayder", 390, "390M")]


def odo_value(t):
    u = prog(t, ODO)
    if u < 0.72:
        return 1.40e9 * u / 0.72
    return 1.40e9 + 0.10e9 * ease_out_cubic((u - 0.72) / 0.28)


def card_free(c, t):
    card_frame(c, 846, FREE_H, t, dark=True, fill=OR_BG, title="OmniRoute  ·  Free tiers")
    omni_logo(c, 62, 104, 44)
    text(c, "Bepul tokenlar", 98, 115, "uisb", 31, OR_TXT)
    if t >= MONTH:
        s, a = pop_k(t, MONTH)
        wd = tw("har oy", "uisb", 23) + 40
        scaled(c, 806 - wd / 2, 104, s, a, lambda: pill(c, 806 - wd, 81, "har oy", "uisb", 23, (64, 30, 36), ACCENT_DK,
                                                       padx=20, h=46))
    # odometer
    v = odo_value(t)
    land = smooth((t - ODO[1]) / 0.10)
    size = 100
    sep = size * 0.30
    dw = tw("0", "xb", size)
    total = 10 * dw + 3 * sep
    xr = 423 + total / 2
    base = 292

    def _digit(s, x, b):
        coral_glow_text(c, s, x, b, "xb", size, land)
    if t < ODO[0]:
        text(c, "0", xr - dw, base, "xb", size, (70, 74, 80))
    else:
        odometer(c, v, 10, xr, base, size, _digit, sep)
    # "token" + BEPUL
    tk = "token"
    wt = tw(tk, "uisb", 32)
    bp_w = tw("BEPUL", "xb", 26) + 40 if t >= FREE_PILL else 0
    x = 423 - (wt + (bp_w + 16 if bp_w else 0)) / 2
    text(c, tk, x, 352, "uisb", 32, OR_DIM)
    if t >= FREE_PILL:
        s, a = pop_k(t, FREE_PILL, 0.26, 0.4)
        px = x + wt + 16
        scaled(c, px + bp_w / 2, 340, s, a, lambda: pill(c, px, 318, "BEPUL", "xb", 26, GREEN, WHITE, padx=20, h=48,
                                                        glow=True))
    # provider quota bars
    c.drawRect(skia.Rect.MakeXYWH(28, 392, 790, 1.2), paint(OR_LINE))
    for i, (name, amt, lab) in enumerate(PROVIDERS):
        y = 440 + i * 52
        a = 0.45 + 0.55 * fade(t, BARS_IN + i * 0.08)
        text(c, name, 40, y + 8, "uim", 23, OR_TXT, a)
        c.drawRRect(rrect(260, y - 8, 430, 14, 7), paint(OR_ROW))
        k = ease_out_cubic(clamp((t - BARS_IN - i * 0.08) / 0.40))
        if k > 0:
            c.drawRRect(rrect(260, y - 8, max(14, 430 * amt / 450 * k), 14, 7), paint(GREEN))
        right_text(c, lab, 806, y + 8, "uisb", 23, OR_DIM, a)


# split 2 / split 3: the Claude Code session (limit -> switched -> carries on)
TERM_H = 640.0
STREAM = [("dot", "Update(app/login/page.tsx)"), ("dim", "└ Updated with 12 additions"),
          ("add", "+ const session = await auth()"), ("add", "+ if (!session) redirect('/login')"),
          ("add", "+ return <LoginForm onSubmit={signIn} />"), ("dot", "Update(lib/auth.ts)")]
STREAM2 = [("sw", "Switched to gemini-3.1-pro · OmniRoute"), ("dot", "Update(lib/auth.ts)"),
           ("dim", "└ Updated with 4 additions"), ("add", "+ export const auth = getServerSession"),
           ("add", "+ session.maxAge = 60 * 60 * 24"), ("dot", "Run(npm test)"), ("dim", "└ 14 passed")]
LINE_H = 36.0
VIEW = (238.0, 486.0)        # the stream's window (y)


def stream_lines(part):
    """[(t_in, kind, text)] of everything printed so far in this session"""
    out = [(STREAM_T0 + i * 0.30, k, s) for i, (k, s) in enumerate(STREAM)]
    if part == "resume":
        out.append((SWITCHED, *STREAM2[0]))
        out += [(RESUME + i * 0.26, k, s) for i, (k, s) in enumerate(STREAM2[1:])]
    return out


def term_line(c, kind, s, y, a=1.0):
    if kind == "dot":
        c.drawCircle(40, y - 7, 6, paint(GREEN, a))
        text(c, s, 58, y, "mono", 20, TERM_TXT, a)
    elif kind == "sw":
        c.drawCircle(40, y - 7, 6, paint(ACCENT_DK, a))
        text(c, s, 58, y, "mono", 20, ACCENT_DK, a)
    elif kind == "dim":
        text(c, s, 58, y, "mono", 19, TERM_DIM, a)
    else:
        text(c, s, 58, y, "mono", 19, (120, 230, 140), a)


def card_term(c, t, part):
    card_frame(c, 846, TERM_H, t, dark=True, title="claude — ~/my-app")
    term_head(c, 70, t)
    text(c, ">", 30, 212, "mono", 22, TERM_DIM)
    text(c, "login sahifasini tuzat", 58, 212, "mono", 22, TERM_TXT)
    lines = [l for l in stream_lines(part) if t >= l[0] and (part == "resume" or l[0] < LIMIT)]
    n = len(lines)
    rows = int((VIEW[1] - VIEW[0]) // LINE_H)          # 6 visible + the status row
    # scroll: the newest line stays in view, eased
    extra = 0.0
    for i, (t_in, _, _) in enumerate(lines):
        if i + 2 > rows:
            extra += ease_out_cubic(clamp((t - t_in) / 0.18))
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(0, VIEW[0], 846, VIEW[1]))
    for i, (t_in, kind, s) in enumerate(lines):
        y = VIEW[0] + 30 + (i - extra) * LINE_H
        term_line(c, kind, s, y, fade(t, t_in, 0.08))
    # status row under the last line
    y = VIEW[0] + 30 + (n - extra) * LINE_H
    working = (part == "limit" and t < LIMIT) or (part == "resume" and t >= RESUME)
    if working:
        asterisk(c, 40, y - 7, 8, CLAUDE_OR if part == "limit" else GEM_BLUE)
        text(c, "Working…  (esc to interrupt)", 58, y, "mono", 19, TERM_DIM)
    c.restore()
    # the limit box
    if part == "limit" and t >= LIMIT:
        k = ease_out_cubic(clamp((t - LIMIT) / 0.18))
        h = 58 * k
        c.drawRRect(rrect(24, 494, 798, h, 10), paint((58, 18, 20)))
        c.drawRRect(rrect(24, 494, 798, h, 10), stroke(RED, 1.8))
        if k > 0.5:
            a = smooth((k - 0.5) / 0.5)
            c.drawLine(44, 512, 60, 528, stroke(RED_TXT, 3, a, StrokeCap=skia.Paint.kRound_Cap))
            c.drawLine(60, 512, 44, 528, stroke(RED_TXT, 3, a, StrokeCap=skia.Paint.kRound_Cap))
            text(c, "Claude usage limit reached · resets 5pm", 76, 528, "mono", 20, RED_TXT, a)
    if part == "resume" and t < FOLD[1]:
        k = 1 - ease_in_cubic(prog(t, FOLD))
        if k > 0.01:
            c.drawRRect(rrect(24, 494 + 29 * (1 - k), 798, 58 * k, 10), paint((58, 18, 20), k))
            c.drawRRect(rrect(24, 494 + 29 * (1 - k), 798, 58 * k, 10), stroke(RED, 1.8, k))
    # bottom bar: usage (limit) / session timeline (resume)
    if part == "limit":
        u = keyframes(t, USAGE)
        red = t >= LIMIT
        text(c, "Usage", 30, 600, "mono", 19, TERM_DIM)
        c.drawRRect(rrect(120, 588, 560, 16, 8), paint(TERM_ROW))
        c.drawRRect(rrect(120, 588, 560 * u, 16, 8), paint(RED if red else CLAUDE_OR))
        right_text(c, f"{int(round(u * 100))} %", 816, 602, "uisb", 22, RED_TXT if red else TERM_TXT)
    else:
        text(c, "Sessiya", 30, 600, "mono", 19, TERM_DIM)
        bx, bw = 130, 550
        seam = bx + bw * 0.62
        c.drawRRect(rrect(bx, 588, bw, 16, 8), paint(TERM_ROW))
        c.drawRRect(rrect(bx, 588, seam - bx, 16, 8), paint(CLAUDE_OR))
        g = ease_in_out_cubic(prog(t, SESSION))
        if g > 0:
            c.drawRect(skia.Rect.MakeXYWH(seam - 8, 588, 8, 16), paint(CLAUDE_OR))
            c.drawRRect(rrect(seam - 2, 588, max(10, (bx + bw - seam) * g), 16, 8), paint(GEM_BLUE))
        right_text(c, "claude → gemini", 816, 602, "uim", 19, TERM_DIM)
        if t >= PAUSE:
            s, a = pop_k(t, PAUSE, 0.24, 0.5)

            def _pause():
                c.drawCircle(seam, 566, 22, paint((40, 40, 46)))
                c.drawRoundRect(skia.Rect.MakeXYWH(seam - 9, 555, 6, 22), 2, 2, paint(WHITE))
                c.drawRoundRect(skia.Rect.MakeXYWH(seam + 3, 555, 6, 22), 2, 2, paint(WHITE))
            scaled(c, seam, 566, s, a, _pause)
            kx = ease_out_cubic(prog(t, (PAUSE_X, PAUSE_X + 0.14)))
            if kx > 0:
                p = stroke(RED, 5, StrokeCap=skia.Paint.kRound_Cap)
                c.drawLine(seam - 20, 546, seam - 20 + 40 * kx, 546 + 40 * kx, p)
        if t >= NONSTOP:
            s, a = pop_k(t, NONSTOP)
            lab = "Toʻxtovsiz davom etadi"
            wd = tw(lab, "uisb", 23) + 36 + 23
            scaled(c, 30 + wd / 2, 519, s, a, lambda: pill(c, 30, 496, lab, "uisb", 23, GREEN, WHITE, icon="check",
                                                          h=46, glow=True))


# take 2: the OmniRoute combo falls back from Claude to the next model
COMBO_H = 800.0
COMBO = [("claude", "Claude Sonnet 4.5", "Anthropic"), ("gemini", "Gemini 3.1 Pro", "Google"),
         ("chatgpt", "GPT-5", "OpenAI"), ("deepseek", "DeepSeek V3", "DeepSeek")]
ROW_Y0, ROW_STEP, ROW_HH = 206.0, 124.0, 108.0


def toggle(c, x, y, on_k, a=1.0):
    c.drawRRect(rrect(x, y, 64, 36, 18), paint(lerp_rgb((70, 74, 80), ACCENT, on_k), a))
    c.drawCircle(x + 18 + 28 * on_k, y + 18, 14, paint(WHITE, a))


def bolt(c, cx, cy, s, rgb, a=1.0):
    p = skia.Path()
    for i, (u, v) in enumerate([(0.15, -0.5), (-0.3, 0.08), (0.0, 0.08), (-0.15, 0.5), (0.3, -0.08), (0.0, -0.08)]):
        (p.moveTo if i == 0 else p.lineTo)(cx + u * s, cy + v * s)
    p.close()
    c.drawPath(p, paint(rgb, a))


def card_combo(c, t):
    card_frame(c, 846, COMBO_H, t, dark=True, fill=OR_BG, title="OmniRoute  ·  Combos")
    text(c, "Combo: claude-code", 40, 120, "uisb", 32, OR_TXT)
    text(c, "Limit tugasa → keyingi model", 40, 164, "ui", 23, OR_DIM)
    if t >= AUTO_PILL:
        s, a = pop_k(t, AUTO_PILL)
        lab = "Auto-fallback"
        wd = tw(lab, "uisb", 22) + 66

        def _auto():
            c.drawRRect(rrect(806 - wd, 88, wd, 46, 23), blur_paint(ACCENT, 0.5, 12))
            c.drawRRect(rrect(806 - wd, 88, wd, 46, 23), paint(ACCENT))
            bolt(c, 806 - wd + 28, 111, 24, WHITE)
            text(c, lab, 806 - wd + 46, 119, "uisb", 22, WHITE)
        scaled(c, 806 - wd / 2, 111, s, a, _auto)
    rk = ease_in_out_cubic(prog(t, ROUTE))
    route_y = ROW_Y0 + rk * ROW_STEP
    for i, (ic, name, prov) in enumerate(COMBO):
        t_in = C_TK2 + 0.06 + i * 0.06
        if t < t_in:
            continue
        a, dy = slide_in(t, t_in, 14, 0.22)
        y = ROW_Y0 + i * ROW_STEP + dy

        def _row(i=i, ic=ic, name=name, prov=prov, y=y):
            off = i == 0 and t >= CLAUDE_OFF
            fill = OR_ROW
            if off:
                fill = lerp_rgb(OR_ROW, (64, 22, 26), smooth((t - CLAUDE_OFF) / 0.12))
            if i == 1 and t >= NEXT_GLOW:
                c.drawRRect(rrect(30, y, 786, ROW_HH, 18), blur_paint(ACCENT, 0.55 * fade(t, NEXT_GLOW, 0.15), 16))
            c.drawRRect(rrect(30, y, 786, ROW_HH, 18), paint(fill))
            c.drawRRect(rrect(30, y, 786, ROW_HH, 18), stroke(OR_LINE, 1.5))
            c.drawCircle(76, y + ROW_HH / 2, 19, paint(OR_LINE))
            ctext(c, str(i + 1), 76, y + ROW_HH / 2 + 8, "uisb", 22, OR_TXT)
            draw_img(c, f"ic_{ic}", 150, y + ROW_HH / 2, 66, 0.45 if off else 1.0)
            text(c, name, 200, y + 48, "uisb", 28, OR_DIM if off else OR_TXT)
            text(c, prov, 200, y + 82, "ui", 20, OR_DIM)
            # status tag
            if i == 0:
                tag, rgb = ("Limit 100 %", RED_TXT) if off else ("Faol", GREEN)
            elif i == 1 and t >= GEM_ON:
                tag, rgb = "Ulandi", GREEN
            else:
                tag, rgb = "Navbatda", OR_DIM
            tx = 708 - tw(tag, "uim", 21)
            if rgb == GREEN:
                c.drawCircle(tx - 16, y + ROW_HH / 2 - 1, 6, paint(GREEN))
            text(c, tag, tx, y + ROW_HH / 2 + 8, "uim", 21, rgb)
            if i == 0:
                on = 1.0 - ease_in_out_cubic(clamp((t - CLAUDE_OFF - 0.04) / 0.16))
            elif i == 1:
                on = ease_in_out_cubic(clamp((t - GEM_ON) / 0.16))
            else:
                on = 0.0
            toggle(c, 730, y + ROW_HH / 2 - 18, on)
        layer(c, a, _row)
    # the route marker: a coral rail on the active row's edge
    if t >= C_TK2 + 0.06:
        a = fade(t, C_TK2 + 0.10)
        c.drawRRect(rrect(30, route_y, 786, ROW_HH, 18), stroke(ACCENT, 3.0, a))
        c.drawRRect(rrect(30, route_y + 18, 8, ROW_HH - 36, 4), paint(ACCENT, a))
    if t >= CONNECTED:
        s, a = pop_k(t, CONNECTED)
        lab = "Gemini 3.1 Pro ulandi"
        wd = tw(lab, "uisb", 24) + 36 + 24
        scaled(c, 423, 732, s, a, lambda: pill(c, 423 - wd / 2, 708, lab, "uisb", 24, GREEN, WHITE, icon="check", h=48,
                                              glow=True))


# take 3: the prompt gets compressed (OmniRoute's RTK + Caveman engines)
PROMPT_H = 640.0
PWORDS = [("Salom!", None), ("Iltimos,", None), ("menga", None), ("yordam", None), ("bera", None),
          ("olasanmi?", None), ("Men", None), ("loyihamdagi", None), ("login", "login"), ("sahifasini", "sahifasini"),
          ("tuzatmoqchiman,", "tuzat:"), ("chunki", None), ("u", None), ("negadir", None),
          ("ishlamayapti", "ishlamayapti,"), ("va", None), ("doim", None), ("xato", "xato"),
          ("beryapti.", "beryapti."), ("Rahmat!", None)]
P_SIZE = 31.0
P_X0, P_X1, P_BASE, P_LH = 84.0, 792.0, 196.0, 50.0


def flow(widths):
    pos = []
    x, y = P_X0, P_BASE
    sp = tw(" ", "uim", P_SIZE)
    for w in widths:
        if x > P_X0 and x + w > P_X1:
            x, y = P_X0, y + P_LH
        pos.append((x, y))
        x += w + sp
    return pos


P_START = flow([tw(w, "uim", P_SIZE) for w, _ in PWORDS])
_KEPT = [i for i, (_, f) in enumerate(PWORDS) if f]
P_END = dict(zip(_KEPT, flow([tw(PWORDS[i][1], "uim", P_SIZE) for i in _KEPT])))
_DROP = [i for i, (_, f) in enumerate(PWORDS) if not f]


def card_prompt(c, t):
    card_frame(c, 846, PROMPT_H, t, dark=True, title="claude — ~/my-app")
    text(c, "Siz yozgan prompt", 40, 112, "uim", 23, TERM_DIM)
    # token counter
    k = ease_out_cubic(prog(t, TOK_ROLL))
    v = int(round(lerp(248, 62, k)))
    done = t >= TOK_ROLL[1]
    w1 = tw(" token", "uim", 23)
    right_text(c, " token", 806, 112, "uim", 23, TERM_DIM)
    right_text(c, str(v), 806 - w1, 113, "xb", 30, GREEN if done else TERM_TXT)
    c.drawRRect(rrect(30, 138, 786, 340, 16), paint((22, 22, 26)))
    c.drawRRect(rrect(30, 138, 786, 340, 16), stroke((60, 60, 68), 1.6))
    text(c, ">", 50, P_BASE, "mono", 26, CLAUDE_OR)
    ck = ease_in_out_cubic(prog(t, COLLAPSE))
    for i, (w, final) in enumerate(PWORDS):
        x0, y0 = P_START[i]
        if final is None:
            j = _DROP.index(i)
            ts = STRIKE + j * 0.028
            sk = ease_out_cubic(clamp((t - ts) / 0.12))
            a = 1.0 - smooth(ck * 1.8)
            if a <= 0.003:
                continue
            rgb = lerp_rgb(TERM_TXT, RED_TXT, smooth(sk * 2))
            text(c, w, x0, y0, "uim", P_SIZE, rgb, a * (1 - 0.25 * sk))
            if sk > 0:
                c.drawLine(x0 - 2, y0 - 10, x0 - 2 + (tw(w, "uim", P_SIZE) + 4) * sk, y0 - 10,
                           stroke(RED, 3, a, StrokeCap=skia.Paint.kRound_Cap))
        else:
            x1, y1 = P_END[i]
            x, y = lerp(x0, x1, ck), lerp(y0, y1, ck)
            if final != w:
                text(c, w, x, y, "uim", P_SIZE, TERM_TXT, 1 - smooth(ck * 2))
                text(c, final, x, y, "uim", P_SIZE, TERM_TXT, smooth(ck * 2 - 0.4))
            else:
                text(c, w, x, y, "uim", P_SIZE, TERM_TXT)
    # token bar
    text(c, "Tokenlar", 40, 530, "mono", 19, TERM_DIM)
    c.drawRRect(rrect(150, 517, 666, 16, 8), paint(TERM_ROW))
    c.drawRRect(rrect(150, 517, max(16, 666 * v / 248), 16, 8), paint(lerp_rgb(ACCENT, GREEN, k)))
    if t >= SAVED:
        s, a = pop_k(t, SAVED)
        lab = "−75 % token"
        wd = tw(lab, "xb", 26) + 44
        scaled(c, 40 + wd / 2, 588, s, a, lambda: pill(c, 40, 562, lab, "xb", 26, GREEN, WHITE, padx=22, h=52,
                                                      glow=True))
    if t >= ENGINE:
        lab = "siqish: RTK + Caveman"
        a, dy = slide_in(t, ENGINE, 10, 0.2)
        wd = tw(lab, "uim", 20) + 36
        layer(c, a, lambda: pill(c, 806 - wd, 566 + dy, lab, "uim", 20, (40, 40, 46), TERM_DIM, padx=18, h=44))


CARD_H = {"bill": BILL_H, "repo": REPO_H, "hub": HUB_H, "free": FREE_H, "term": TERM_H, "combo": COMBO_H,
          "prompt": PROMPT_H}


# ---------------------------------------------------------------- cursor (argon2's arrow)
CUR_PTS = [(0, 0), (0, 17.4), (4.0, 13.7), (6.9, 20.3), (9.4, 19.2), (6.6, 12.8), (11.6, 12.8)]
CUR_PATH = skia.Path()
CUR_PATH.moveTo(*CUR_PTS[0])
for _pt in CUR_PTS[1:]:
    CUR_PATH.lineTo(*_pt)
CUR_PATH.close()
CUR_SCALE = 3.4


def bezier(p0, p1, p2, k):
    a = lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k)
    b = lerp(p1[0], p2[0], k), lerp(p1[1], p2[1], k)
    return lerp(a[0], b[0], k), lerp(a[1], b[1], k)


def draw_cursor(c, x, y, s, a):
    if a <= 0.003:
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


# ---------------------------------------------------------------- speaker layers
PLATE = None
_CUT = {}


def plate():
    global PLATE
    if PLATE is None:
        PLATE = to_skia(np.array(Image.open(f"{SP}/assets/plate.png").convert("RGBA")))
    return PLATE


def cutout(frame, fi):
    """his head band with the RVM matte as alpha (premultiplied), for the pop-out above the window edge"""
    if fi in _CUT:
        return _CUT[fi]
    m = np.array(Image.open(f"{SP}/matte/{min(fi, NFRAMES - 1):04d}.png"), np.uint16)
    band = frame[:MATTE_ROWS].astype(np.uint16)
    out = np.empty((MATTE_ROWS, W, 4), np.uint8)
    out[..., :3] = (band[..., :3] * m[..., None] + 127) // 255
    out[..., 3] = m
    img = to_skia(out, skia.kPremul_AlphaType)
    _CUT.clear()
    _CUT[fi] = img
    return img


def draw_window(c, vid, frame, fi):
    x, y, w = WIN
    c.save()
    c.clipRRect(rrect(x, y, w, H - y + 200, WIN_R), skia.ClipOp.kIntersect, True)
    c.drawImageRect(vid, skia.Rect.MakeXYWH(OX_SPLIT, OY_SPLIT, W * S_SPLIT, H * S_SPLIT), CUBIC, skia.Paint())
    c.restore()
    img = cutout(frame, fi)
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(0, 0, W, y + 1.5), skia.ClipOp.kIntersect, True)
    c.drawImageRect(img, skia.Rect.MakeXYWH(OX_SPLIT, OY_SPLIT, W * S_SPLIT, MATTE_ROWS * S_SPLIT), CUBIC,
                    skia.Paint())
    c.restore()



# ---------------------------------------------------------------- takeover backdrop
def backdrop(c, layer_img, box, a=1.0):
    """the card itself, scaled about its centre until it covers the frame, blurred hard and darkened
    (the reference's takeover background); box = (x, y, w, h) of the card in frame pixels"""
    sw, sh = W // 8, H // 8
    small = skia.Surface(sw, sh)
    sc = small.getCanvas()
    sc.clear(col((26, 28, 30)))
    bx, by, bw, bh = box
    k_cov = max(W / bw, H / bh) * 1.12
    sc.save()
    sc.scale(1 / 8, 1 / 8)
    sc.translate(W / 2, H / 2)
    sc.scale(k_cov, k_cov)
    sc.translate(-(bx + bw / 2), -(by + bh / 2))
    sc.drawImage(layer_img, 0, 0, SMP, skia.Paint())
    sc.restore()
    img = small.makeImageSnapshot()
    blurred = skia.Surface(sw, sh)
    bc = blurred.getCanvas()
    bc.drawImage(img, 0, 0, SMP, skia.Paint(ImageFilter=skia.ImageFilters.Blur(4.5, 4.5, skia.TileMode.kClamp)))
    k = 0.36
    cf = skia.ColorFilters.Matrix([k, 0, 0, 0, 6 / 255, 0, k, 0, 0, 6 / 255, 0, 0, k, 0, 7 / 255, 0, 0, 0, 1, 0])
    c.drawImageRect(blurred.makeImageSnapshot(), skia.Rect.MakeWH(W, H), SMP, skia.Paint(ColorFilter=cf, Alphaf=a))
    g = skia.GradientShader.MakeRadial(skia.Point(540, 820), 1300, [col((0, 0, 0), 0), col((0, 0, 0), 0.45)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=g, Alphaf=a))



def accent_box(c, s, cx, top, size, t, grow, text_span, a=1.0):
    """the reference's accent box: grows from a vertical line, then its serif italic text fades in left to right"""
    w_full = tw(s, "serif", size) + size * 0.62
    h = size * 1.30
    k = ease_out_cubic(prog(t, grow))
    if k <= 0:
        return
    w = max(8.0, w_full * k)
    c.drawRRect(rrect(cx - w / 2, top, w, h, 7), paint(ACCENT, a))
    kt = prog(t, text_span)
    if kt > 0:
        x0 = cx - tw(s, "serif", size) / 2
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(0, top, x0 + (tw(s, "serif", size) + 30) * kt, top + h))
        ctext(c, s, cx, top + h * 0.76, "serif", size, WHITE, a * smooth(kt * 2))
        c.restore()



def draw_word(c, s, x, base, kind, size, rgb, a, sh, glow, t_in, t, glitch, halo=0.0):
    k = clamp((t - t_in) / 0.10)
    if k <= 0:
        return
    alpha = smooth(k)
    if glitch and t - t_in < 0.16:
        j = 1 - (t - t_in) / 0.16
        off = 9 * j * (1 if int((t - t_in) * 60) % 2 == 0 else -0.6)
        text(c, s, x - off, base, kind, size, (255, 40, 60), 0.75 * alpha * j)
        text(c, s, x + off, base + 2 * j, kind, size, (0, 220, 255), 0.75 * alpha * j)
    blur = 3.5 * (1 - k)
    if blur > 0.2:
        c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(blur, blur)))
    text(c, s, x, base, kind, size, rgb, alpha, sh=sh, glow=glow, halo=halo)
    if blur > 0.2:
        c.restore()


def yellow_shader(top, bottom):
    return skia.GradientShader.MakeLinear([skia.Point(0, top), skia.Point(0, bottom)], [col(YEL_TOP), col(YEL)])



def draw_full(c, vid, t=0.0):
    """his own video, untouched framing; a soft floor so white captions read on the shirt.
    On "TEKINGA" the frame shakes for 0.3 s (scaled 2 % so no edge shows)"""
    j = clamp(1 - (t - TEKIN) / 0.30) if t >= TEKIN else 0.0
    if j > 0:
        c.save()
        c.translate(540 + 11 * j * math.sin(t * 97), 960 + 8 * j * math.cos(t * 83))
        c.scale(1 + 0.022 * j, 1 + 0.022 * j)
        c.translate(-540, -960)
        c.drawImage(vid, 0, 0, CUBIC)
        c.restore()
    else:
        c.drawImage(vid, 0, 0)
    g = skia.GradientShader.MakeLinear([skia.Point(0, 860), skia.Point(0, H)], [col((0, 0, 0), 0), col((0, 0, 0), 0.52)])
    c.drawRect(skia.Rect.MakeXYWH(0, 860, W, H - 860), skia.Paint(Shader=g))


# ---------------------------------------------------------------- the critter (question + CTA) and the DM banner
MASCOT_AT = (806.0, 1712.0)                       # feet, on the desk at the right
MASCOT_H = 230.0
NEAREST = skia.SamplingOptions(skia.FilterMode.kNearest)


def mascot_pose(t):
    """(x, feet_y, sx, sy): hop in on an arc from the right, squash on landing, bob, jump on "plyus" """
    k = prog(t, MASCOT_IN)
    x = lerp(W + 200, MASCOT_AT[0], ease_out_cubic(k))
    y = MASCOT_AT[1] - 240 * math.sin(math.pi * k) * (1 - k * 0.15)
    sx = sy = 1.0
    if t >= MASCOT_IN[1]:
        q = bump(t, MASCOT_IN[1], 1.0, 0.18)
        sx, sy = 1 + 0.12 * q, 1 - 0.16 * q
        y = MASCOT_AT[1] - 4 * math.sin((t - MASCOT_IN[1]) * 5.0)
    if t >= JUMP:
        j = clamp((t - JUMP) / 0.34)
        y -= 90 * math.sin(math.pi * j)
        st = math.sin(math.pi * j)
        sx, sy = sx * (1 - 0.06 * st), sy * (1 + 0.08 * st)
        if j >= 1:
            q = bump(t, JUMP + 0.34, 1.0, 0.16)
            sx, sy = 1 + 0.10 * q, 1 - 0.13 * q
    return x, y, sx, sy


def draw_mascot(c, t):
    if t < MASCOT_IN[0]:
        return
    img = image("mascot")
    h = MASCOT_H
    w = h * img.width() / img.height()
    x, y, sx, sy = mascot_pose(t)
    lift = clamp((MASCOT_AT[1] - y) / 240)
    c.drawOval(skia.Rect.MakeXYWH(x - w * 0.36, MASCOT_AT[1] - 12, w * 0.72, 26),
               blur_paint((0, 0, 0), 0.45 * (1 - lift) * smooth((t - MASCOT_IN[0]) / 0.2), 8))
    c.save()
    c.translate(x, y)
    c.scale(sx, sy)
    c.drawImageRect(img, skia.Rect.MakeXYWH(-w / 2, -h, w, h), NEAREST, skia.Paint())
    c.restore()


def draw_bubble(c, t):
    """a speech bubble over the critter's head: "$0" on "bepul", "?" on the question, "+" on "plyus" """
    cur = None
    for t0, s in BUBBLE:
        if t >= t0:
            cur = (t0, s)
    if cur is None:
        return
    t0, s = cur
    x, y, _, _ = mascot_pose(t)
    bx, by = x + 40, y - MASCOT_H - 96           # bubble centre, above and right of the head
    first = t0 == BUBBLE[0][0]
    sc, a = pop_k(t, t0, 0.26, 0.4 if first else 0.8)
    rgb = {"$0": GREEN_DK, "?": INK, "+": ACCENT}[s]

    def _b():
        w, h = 132, 104
        c.drawRRect(rrect(bx - w / 2, by - h / 2 + 6, w, h, 30), blur_paint((0, 0, 0), 0.35, 10))
        p = skia.Path()
        p.addRRect(rrect(bx - w / 2, by - h / 2, w, h, 30))
        tail = skia.Path()
        tail.moveTo(bx - 34, by + h / 2 - 8)
        tail.lineTo(bx - 52, by + h / 2 + 30)
        tail.lineTo(bx - 6, by + h / 2 - 8)
        tail.close()
        c.drawPath(p, paint(WHITE))
        c.drawPath(tail, paint(WHITE))
        ctext(c, s, bx, by + 22, "xb", 60, rgb)
    scaled(c, bx - 30, by + 50, sc, a, _b)


def ig_glyph(c, cx, cy, s):
    g = skia.GradientShader.MakeLinear([skia.Point(cx - s / 2, cy + s / 2), skia.Point(cx + s / 2, cy - s / 2)],
                                       [col((254, 218, 117)), col((250, 126, 30)), col((214, 41, 118)),
                                        col((150, 47, 191))])
    c.drawRRect(rrect(cx - s / 2, cy - s / 2, s, s, s * 0.28), skia.Paint(AntiAlias=True, Shader=g))
    c.drawRRect(rrect(cx - s * 0.30, cy - s * 0.30, s * 0.6, s * 0.6, s * 0.17), stroke(WHITE, s * 0.075))
    c.drawCircle(cx, cy, s * 0.14, stroke(WHITE, s * 0.075))
    c.drawCircle(cx + s * 0.18, cy - s * 0.18, s * 0.04, paint(WHITE))


def draw_dm(c, t):
    """the comment -> DM payoff: an iOS-style Instagram notification from him drops in on "men sizga".
    v3: on top but lowered below Instagram's top bar (y 196), narrower (840), above his hair (top >= 355)"""
    if t < DM_IN[0]:
        return
    k = ease_out_back(prog(t, DM_IN), 1.2)
    a = smooth((t - DM_IN[0]) / 0.12)
    w, h = 840.0, 140.0
    x, y = (W - w) / 2, 196 - 360 * (1 - k)
    c.saveLayer(None, skia.Paint(Alphaf=a))
    c.drawRRect(rrect(x, y + 8, w, h, 34), blur_paint((0, 0, 0), 0.35, 20))
    c.drawRRect(rrect(x, y, w, h, 34), paint((246, 246, 248), 0.97))
    c.save()
    c.clipRRect(rrect(x + 24, y + 33, 74, 74, 37), skia.ClipOp.kIntersect, True)
    draw_img(c, "tg_avatar", x + 61, y + 70, 74)
    c.restore()
    c.drawCircle(x + 89, y + 98, 16, paint(WHITE))
    ig_glyph(c, x + 89, y + 98, 26)
    tx = x + 120
    text(c, "Xondamir Xolmurodov", tx, y + 50, "uisb", 26, INK)
    right_text(c, "hozir", x + w - 28, y + 48, "ui", 20, GREY)
    msg0 = "OmniRoute linki: "
    link = "github.com/diegosouzapw/OmniRoute"
    sz = 23
    while tw(msg0 + link, "ui", sz) > w - 150:
        sz -= 0.5
    text(c, msg0, tx, y + 88, "ui", sz, (40, 44, 50))
    lx = tx + tw(msg0, "ui", sz)
    sweep_hl(c, lx - 4, y + 88 - sz * 0.86, tw(link, "ui", sz) + 8, sz * 1.14, t, DM_LINK, rgb=SEL)
    text(c, link, lx, y + 88, "ui", sz, ACCENT_2)
    text(c, "Instagram · Direct", tx, y + 120, "ui", 19, GREY)
    c.restore()


# ---------------------------------------------------------------- chapter heading, hook title
def draw_chapter(c, t, a=1.0):
    ctext(c, "Plagin", 540, 345 + CH_SHIFT, "bold", 84, INK, a * fade(t, C_CH + 0.03, 0.10))
    accent_box(c, "OmniRoute", 540, 372 + CH_SHIFT, 92, t, OMNI_GROW, OMNI_TEXT, a)


def draw_title(c, t):
    """(A) the reference hook title on the plate: ink line + coral box, 2 lines;
    (B) on his video: one white line "Claude Code endi [tekin]", lowered out of Instagram's top bar"""
    if HOOK_MODE == "B" and t >= TITLE_OUT[1]:
        return
    a = 1 - smooth(prog(t, TITLE_OUT)) if HOOK_MODE == "B" else 1.0
    words = "Claude Code endi".split()
    size = 78.0
    if HOOK_MODE == "A":
        x = 540 - tw(" ".join(words), "bold", size) / 2
        for wd, t_in in zip(words, TITLE_WORDS):
            text(c, wd, x, 300, "bold", size, INK, a * fade(t, t_in, 0.09))
            x += tw(wd + " ", "bold", size)
        accent_box(c, "tekin", 540, 322, 100, t, BOX_GROW, BOX_TEXT, a)
        return
    bsize = 84
    wbox = tw("tekin", "serif", bsize) + bsize * 0.62
    total = tw(" ".join(words) + " ", "bold", size) + wbox
    x = 540 - total / 2
    for wd, t_in in zip(words, TITLE_WORDS):
        text(c, wd, x, 290, "bold", size, WHITE, a * fade(t, t_in, 0.09), sh=0.6)
        x += tw(wd + " ", "bold", size)
    accent_box(c, "tekin", x + wbox / 2, 290 - bsize * 1.30 * 0.76 - 2, bsize, t, BOX_GROW, BOX_TEXT, a)


# ---------------------------------------------------------------- captions
CAP_SIZE = 74.0


def take_box(key):
    h = CARD_H[key] * TAKE_W / 846.0
    return TAKE_X, TAKE_CY - h / 2, TAKE_W, h


def caption_style(seg, t):
    lay = seg[2]
    if lay == "split":
        return CAP_SPLIT, INK, 0.0, False
    if lay == "white":
        return card_bottom(CH_BOX, REPO_H) + 98, INK, 0.0, False
    if lay == "take":
        if seg[3] == "tk1":
            k = ease_in_out_cubic(prog(t, PUSH1))
            a, b = take_box("repo"), take_box("hub")
            return lerp(a[1] + a[3], b[1] + b[3], k) + 96, WHITE, 0.45, True
        b = take_box({"tk2": "combo", "tk3": "prompt"}[seg[3]])
        return b[1] + b[3] + 96, WHITE, 0.45, True
    return CAP_FULL, WHITE, 0.65, True


def draw_captions(c, t, seg):
    if seg[3] == "cta":
        return
    cy, ink, sh, dark = caption_style(seg, t)
    for ph in PHRASES:
        t0 = ph["words"][0][0] - 1 / FPS
        if not (t0 <= t < ph["end"]) or t0 < seg[0] - 0.02:      # a caption never crosses a cut
            continue
        size = CAP_SIZE
        while True:
            parts = []
            for i, (ws, we, s) in enumerate(ph["words"]):
                kind = "serif" if i in ph["accent"] else "bold"
                sz = size * 1.14 if kind == "serif" else size
                parts.append((s, kind, sz, ws, i))
            total = sum(tw(s, k, z) for s, k, z, _, _ in parts) + tw(" ", "bold", size) * (len(parts) - 1)
            if total <= 960 or size < 50:
                break
            size -= 2
        x = 540 - total / 2
        base = cy + size * 0.36
        for s, kind, sz, ws, i in parts:
            acc = kind == "serif"
            rgb = (ACCENT_DK if dark else ACCENT) if acc else ink
            glow = (ACCENT, 0.55) if (acc and dark) else None
            draw_word(c, s, x, base, kind, sz, rgb, 1.0, sh, glow, ws - 1 / FPS, t, i in ph["glitch"],
                      halo=0.55 if seg[2] == "full" else 0.0)
            x += tw(s, kind, sz) + tw(" ", "bold", size)


def slam(c, word, base, size, t0, t, shrink=1.16):
    """a yellow word landing from 1.16x with a blooming glow (the reference's CTA keyword)"""
    k = clamp((t - t0) / 0.13)
    s = lerp(shrink, 1.0, ease_out_cubic(k))
    glow_k = smooth((t - t0) / 0.22)
    wd = tw(word, "xb", size)

    def _d():
        text(c, word, 540 - wd / 2, base, "xb", size, YEL, smooth(k), sh=0.7, halo=0.6, glow=(YEL, 0.5 * glow_k),
             shader=yellow_shader(base - size * 0.75, base))
    scaled(c, 540, base - size * 0.35, s, 1.0, _d)


def draw_tekin(c, t):
    if t >= TEKIN:
        slam(c, "TEKINGA", 1100, 156, TEKIN, t, 1.3)


def draw_qiz(c, t):
    """"Eng" (white serif italic) over "qizigʻi" (yellow, glowing); gone before "esa" """
    if not (ENG <= t < QIZ_END):
        return
    a_out = 1 - smooth((t - (QIZ_END - 0.08)) / 0.08)
    ctext(c, "Eng", 540, 1016, "serif", 92, WHITE, fade(t, ENG) * a_out, sh=0.6, halo=0.5)
    if t >= QIZ:
        c.saveLayer(None, skia.Paint(Alphaf=a_out))
        slam(c, "qizigʻi", 1150, 136, QIZ, t)
        c.restore()


def draw_cta(c, t):
    if t >= KOMMENT:
        a = fade(t, KOMMENT)
        sh = skia.GradientShader.MakeLinear([skia.Point(0, 975), skia.Point(0, 1045)], [col(WHITE), col((206, 208, 214))])
        ctext(c, "kommentga", 540, 1043, "serif", 96, WHITE, a, sh=0.65, shader=sh, halo=0.5)
    if t >= KEYWORD:
        slam(c, "+", 1290, 300, KEYWORD, t)


# ---------------------------------------------------------------- scenes
def draw_split(c, t, seg, vid, frame, fi):
    c.drawImage(plate(), 0, 0)
    draw_window(c, vid, frame, fi)
    name = seg[3]
    if name == "hook":
        draw_title(c, t)
        a, sc = card_in(t, HOOK_CARD_IN)
        place(c, HOOK_SPLIT_BOX, BILL_H, lambda cc: card_bill(cc, t), a=a, scale=sc)
    elif name == "sp1":
        a, sc = card_in(t, seg[0])
        place(c, SPLIT_BOX, FREE_H, lambda cc: card_free(cc, t), a=a, scale=sc)
    elif name == "sp2":
        k = ease_in_out_cubic(prog(t, PUSH_SP))
        if k < 1:
            place(c, SPLIT_BOX, FREE_H, lambda cc: card_free(cc, t), dx=-k * (W + 60))
        place(c, SPLIT_BOX, TERM_H, lambda cc: card_term(cc, t, "limit"), dx=(1 - k) * (W + 60))
    elif name == "sp3":
        a, sc = card_in(t, seg[0])
        place(c, SPLIT_BOX, TERM_H, lambda cc: card_term(cc, t, "resume"), a=a, scale=sc)
    draw_captions(c, t, seg)


def draw_white(c, t, seg):
    c.clear(col(CHAPTER_BG))
    draw_chapter(c, t)
    a, sc = card_in(t, seg[0] + 0.12)
    place(c, CH_BOX, REPO_H, lambda cc: card_repo(cc, t), a=a, scale=sc)
    draw_captions(c, t, seg)


def take_cards(c, t, seg):
    """draws the takeover's card(s) on c; returns (x, y, w, h) of the card the backdrop is made from"""
    name = seg[3]
    if name == "tk1":
        tb = take_box("repo")
        g = ease_out_cubic(prog(t, GLIDE))
        box = tuple(lerp(a, b, g) for a, b in zip(CH_BOX, tb[:3]))
        out = (box[0], box[1], box[2], REPO_H * box[2] / 846.0)
        k = ease_in_out_cubic(prog(t, PUSH1))
        if k < 1:
            place(c, box, REPO_H, lambda cc: card_repo(cc, t), dx=-k * (W + 60))
        if t >= PUSH1[0]:
            hb = take_box("hub")
            place(c, hb[:3], HUB_H, lambda cc: card_hub(cc, t), dx=(1 - k) * (W + 60))
            if k > 0.5:
                out = hb
        return out
    key, draw = {"tk2": ("combo", card_combo), "tk3": ("prompt", card_prompt)}[name]
    b = take_box(key)
    a, sc = card_in(t, seg[0])
    place(c, b[:3], CARD_H[key], lambda cc: draw(cc, t), a=a, scale=sc)
    return b


def draw_take(c, t, seg):
    lay = skia.Surface(W, H)
    lc = lay.getCanvas()
    lc.clear(skia.ColorTRANSPARENT)
    box = take_cards(lc, t, seg)
    img = lay.makeImageSnapshot()
    if seg[3] == "tk1" and t < seg[0] + 0.14:
        k = smooth((t - seg[0]) / 0.13)
        c.clear(col(CHAPTER_BG))
        draw_chapter(c, t, a=1 - k)
        backdrop(c, img, box, k)
    else:
        backdrop(c, img, box)
    c.drawImage(img, 0, 0)
    draw_captions(c, t, seg)


def draw_full_scene(c, t, seg, vid):
    """his own video: the hook (title + bill card + TEKINGA), "Eng qizigʻi", the question (critter), the CTA (+ DM)"""
    draw_full(c, vid, t)
    name = seg[3]
    if name == "hook":
        draw_title(c, t)
        if t < HOOK_OUT[1]:
            k = ease_in_cubic(prog(t, HOOK_OUT))
            a, sc = card_in(t, HOOK_CARD_IN)
            place(c, HOOK_BOX, BILL_H, lambda cc: card_bill(cc, t), a=a * (1 - smooth(prog(t, HOOK_OUT))), scale=sc,
                  dy=k * 560)
        draw_captions(c, t, seg)
        draw_tekin(c, t)
    elif name == "tek":
        draw_captions(c, t, seg)
        draw_tekin(c, t)
    elif name == "cu1":
        draw_captions(c, t, seg)
        draw_qiz(c, t)
    else:
        if name == "q":
            draw_captions(c, t, seg)
        else:
            draw_cta(c, t)
            draw_dm(c, t)


def compose(vid, frame, fi, t, out):
    surf = skia.Surface(out)
    c = surf.getCanvas()
    seg = seg_at(t)
    lay = seg[2]
    if lay == "split":
        draw_split(c, t, seg, vid, frame, fi)
    elif lay == "white":
        draw_white(c, t, seg)
    elif lay == "take":
        draw_take(c, t, seg)
    else:
        draw_full_scene(c, t, seg, vid)
    return out


# ---------------------------------------------------------------- motion blur windows
def _pop(t0, n=5, d=0.26):
    return (t0, t0 + d, n)


MOVES = [(*HOOK_OUT, 8 if HOOK_MODE == 'B' else 1), (*GLIDE, 10), (*PUSH1, 12), (*PUSH_SP, 12),
         (*DM_IN, 8), (*COLLAPSE, 6), (*ROUTE, 6), (TEKIN, TEKIN + 0.30, 6),
         _pop(PAY_ZERO), _pop(CC_NODE), _pop(HUB_IN), _pop(LINKED), _pop(FREE_PILL), _pop(AUTO_PILL),
         _pop(CONNECTED), _pop(NONSTOP), _pop(SAVED), _pop(KEYWORD, 4, 0.14), _pop(QIZ, 4, 0.14),
         _pop(TEKIN, 4, 0.14)] + [_pop(t0, 4, 0.24) for t0 in BILL_ROWS + ICONS_IN]


SHUTTER = 0.5


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b + 0.02:
            n = max(n, k)
    return n


def render_frame(frame, t, out, fi=None):
    fi = int(round(t * FPS)) if fi is None else fi
    vid = to_skia(frame, skia.kPremul_AlphaType)
    n = blur_samples(t)
    if n == 1:
        return compose(vid, frame, fi, t, out)
    acc = np.zeros(out.shape, np.float32)
    for k in range(n):
        ts = t + ((k + 0.5) / n - 0.5) * SHUTTER / FPS
        acc += compose(vid, frame, fi, ts, out)
    out[:] = np.round(acc / n).astype(np.uint8)
    return out


# ---------------------------------------------------------------- io
def decode_cmd(extra_in=(), extra_out=()):
    return [FFMPEG, "-v", "error", *extra_in, "-i", SRC, *extra_out,
            "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba",
            "-f", "rawvideo", "-pix_fmt", "rgba", "-"]


def grab(fi):
    raw = subprocess.run(decode_cmd((), ("-vf", f"select=eq(n\\,{fi}),scale=in_color_matrix=bt709:in_range=tv,format=rgba",
                                         "-vsync", "0", "-frames:v", "1")), capture_output=True, check=True).stdout
    return np.frombuffer(raw[:W * H * 4], np.uint8).reshape(H, W, 4).copy()


def preview(times, scale=0.3, name="sheet"):
    tiles = []
    for t in times:
        fi = min(int(round(t * FPS)), NFRAMES - 1)
        t = fi / FPS
        fr = grab(fi)
        out = render_frame(fr, t, np.zeros_like(fr), fi)
        im = Image.fromarray(out[..., :3])
        im.save(f"{SP}/prev/full_{t:.2f}.jpg", quality=92)
        tiles.append((t, im.resize((int(W * scale), int(H * scale)), Image.LANCZOS)))
    cols = min(6, len(tiles))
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
        enc.stdin.write(render_frame(frame, i / FPS, out, i).tobytes())
        i += 1
        if i % 90 == 0:
            print(f"  frame {i}  t={i / FPS:.2f}", flush=True)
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
        fi = min(int(round(float(sys.argv[2]) * FPS)), NFRAMES - 1)
        fr = grab(fi)
        out = render_frame(fr, fi / FPS, np.zeros_like(fr), fi)
        Image.fromarray(out[..., :3]).save(f"{SP}/prev/still_{fi / FPS:.2f}.png")
        print(f"{SP}/prev/still_{fi / FPS:.2f}.png")
    elif cmd == "full":
        full(sys.argv[2])
