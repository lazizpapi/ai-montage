"""reel4 montage (sources/REELS/03.11/1.mp4, 40.61 s, 2160x3840 decoded at 1080x1920, 29.97 fps): "clone any app".

"Endi siz har qanaqa dasturni Claude Code bilan nusxalay olasiz. Shtobi keyingi oy unga oylik obuna toʻlamaslik
 uchun. Uning uchun sizga Replika degan skill kerak boʻladi. Bu skill siz biladigan boshqa skilllarga umuman
 oʻxshamaydi. Sababi buni ichida oʻn bir xil siz xohlagan dasturni yaratadigan skilllar turibdi. Siz buni Claude
 Codega oʻrnatib, prompt sifatida qanaqadir bitta dasturni nomini yozsangiz, Claude Code oʻsha dasturni toʻliq analiz
 qilib chiqib, userlarni xulosasini koʻrib, oʻsha dasturni sizga nusxalab beradi. Va oxirida xohlasangiz dasturni
 dizaynini oʻzgartirib, nusxalangan dasturni xuddi oʻzingizniki qilib oʻzlashtirib olsangiz ham boʻladi. Xuddi shu
 skillni test qilib koʻrmoqchi boʻlsangiz, kommentga plyus deb yozib qoldiring va men sizga skillni joʻnatib qoʻyaman."

Fourth reel in the REELS style: the Uzbek retelling of reference reel 1 ("Clone Any App With Claude Code",
Guidline-source/1.mp4 = 6.mp4), beat for beat. The kit is a copy of reel3's self-contained render.py. Accent = the
reference's blue. Cards: paid apps -> Claude Code -> copies, subscriptions rolling to $0, the real GitHub repo
(Jakeschincariol/replica-skill), a skills list, the "11 ta skill" badge + commands, the Claude Code terminal, the
Calendly flow map, the reviews stack, replica-build phones, replica-brand, the Slotted App Store card; the CTA is
"kommentga “+”" + his Instagram DM banner.

usage: render.py preview [name] t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4 [f0 f1]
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
ROOT = os.path.abspath(os.path.join(SP, "..", ".."))
SRC = f"{ROOT}/sources/REELS/03.11/1.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1080, 1920
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 1217
END = NFRAMES / FPS


def cut(t_word):
    """layout cuts land 2 frames before the clause's first word"""
    return round((t_word - 2 / FPS) * FPS) / FPS


# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
C_SUBS = cut(3.54)           # "Shtobi"            white: the title stays, the subscriptions card
C_GH = cut(6.50)             # "Uning uchun"       takeover: the GitHub repo
PUSH_SK = (9.41, 9.73)       # "Bu skill"          push to the skills list
C_CU1 = cut(11.54)           # "umuman"            his full shot
C_TK2 = cut(12.84)           # "Sababi"            takeover: 11 skills
C_SP1 = cut(17.56)           # "Siz buni"          split: the Claude Code terminal
C_TK3 = cut(22.36)           # "Claude Code oʻsha" takeover: the flow map
PUSH_REV = (25.52, 25.84)    # "userlarni"         push to the reviews
PUSH_BLD = (27.02, 27.34)    # "oʻsha dasturni"    push to replica-build
C_SP2 = cut(28.96)           # "Va oxirida"        split: replica-brand
PUSH_STORE = (31.82, 32.14)  # "nusxalangan"       push to the App Store card
C_CTA = cut(35.45)           # "Xuddi"             his full shot: CTA

SEGS = [(0.0, C_SUBS, "split", "hook"), (C_SUBS, C_GH, "white", "subs"), (C_GH, C_CU1, "take", "tk1"),
        (C_CU1, C_TK2, "full", "cu1"), (C_TK2, C_SP1, "take", "tk2"), (C_SP1, C_TK3, "split", "sp1"),
        (C_TK3, C_SP2, "take", "tk3"), (C_SP2, C_CTA, "split", "sp2"), (C_CTA, END + 1, "full", "cta")]

# hook: Endi 0.14 · siz 0.38 · har 0.62 · qanaqa 0.80 · dasturni 1.12 · Claude 1.76 · Code 2.10 · bilan 2.34 ·
#   nusxalay 2.64 · olasiz 3.12
TITLE_WORDS = [0.03, 0.10, 0.17]
BOX_GROW = (0.12, 0.29)
BOX_TEXT = (0.27, 0.45)
HOOK_IN = 0.08
APPS = [0.16, 0.24, 0.32, 0.40]          # the paid apps pop 2-3 frames apart
PRICES = [0.70, 0.78, 0.86, 0.94]        # "har qanaqa dasturni": red price chips
CC_PILL = 1.74                           # "Claude Code": the pill pops in the middle
ARROWS_IN = (1.84, 2.18)                 # arrows draw from the 4 apps into it
ARROWS_OUT = (2.58, 2.86)                # "nusxalay": arrows run out to the copies
COPIES = [2.66, 2.74, 2.82, 2.90]        # each copy scans in (0.24 s)
ZEROS = [3.10, 3.16, 3.22, 3.28]         # "olasiz": "$0" tags
# subs: Shtobi 3.54 · keyingi 3.84 · oy 4.24 · unga 4.42 · oylik 4.80 · obuna 5.20 · toʻlamaslik 5.48 · uchun 6.00
SUB_ROWS = [3.86, 3.96, 4.06, 4.16, 4.26]
TOTAL_IN = 4.78                          # "oylik obuna": the total bar
ROLL = [5.46 + 0.07 * i for i in range(5)]   # "toʻlamaslik": every price rolls to $0
ROLL_DUR = 0.34
TOTAL_ZERO = 5.98
# github: Uning 6.50 · uchun 6.68 · sizga 6.90 · Replika 7.42 · degan 7.90 · skill 8.30 · kerak 8.62 · boʻladi 8.92
SEL_REPO = (7.40, 7.64)                  # "Replica": selection on the repo name
SEL_ABOUT = (8.26, 8.62)                 # "skill": the About line
STAR = 8.60                              # "kerak": Star -> Starred + ring
# skills list: Bu 9.48 · skill 9.64 · siz 9.98 · biladigan 10.16 · boshqa 10.58 · skilllarga 10.86
SK_ROWS = [9.98 + 0.08 * i for i in range(6)]
SK_TAGS = [10.58 + 0.05 * i for i in range(6)]
# full: umuman 11.54 · oʻxshamaydi 12.00
# 11 skills: Sababi 12.84 · buni 13.28 · ichida 13.44 · oʻn 13.86 · bir 14.00 · xil 14.16 · siz 14.46 · xohlagan 14.70 ·
#   dasturni 15.14 · yaratadigan 15.56 · skilllar 16.48 · turibdi 16.88
BADGE_ROLL = (13.84, 14.22)              # "oʻn bir": the badge rolls to 11
CHIPS = [14.24 + 0.09 * i for i in range(11)]
RUN = [15.56 + 0.075 * i for i in range(11)]   # "yaratadigan": a light runs through all 11, ✓ each
BADGE_PULSE = 16.48
# terminal: Siz 17.56 · buni 17.74 · Claude 17.94 · Codega 18.26 · oʻrnatib 18.62 · prompt 19.30 · sifatida 19.54 ·
#   qanaqadir 19.94 · bitta 20.34 · dasturni 20.62 · nomini 21.10 · yozsangiz 21.44
TYPE1 = (17.62, 18.14)
OK1 = 18.22
TYPE2 = (18.28, 18.66)
OK2 = 18.80                              # "oʻrnatib": ✓ Installed
TYPE3 = (19.30, 19.84)                   # "prompt sifatida"
HINTS = [19.94, 20.34, 20.62]            # "qanaqadir bitta dasturni": the placeholder cycles app names
TYPE4 = (21.08, 21.54)                   # "nomini yozsangiz": calendly.com
APP_CHIP = 21.60
ENTER = 22.04
# map: Claude 22.36 · Code 22.74 · oʻsha 23.06 · dasturni 23.28 · toʻliq 23.72 · analiz 24.12 · qilib 24.48 · chiqib 24.66
SCREENS = [22.62 + 0.10 * i for i in range(5)]
LINKS = (23.10, 23.62)
COUNT = (23.70, 24.50)                   # "toʻliq analiz": 18 ta ekran · 7 ta oqim
RECON_OK = 24.70
# reviews: userlarni 25.59 · xulosasini 26.07 · koʻrib 26.68
REV_IN = [PUSH_REV[0], 25.86, 26.10]
REV_HL = [26.08, 26.24, 26.40]           # "xulosasini": the complaints sweep red
EXP_RING = 26.30
ISSUES = 26.66                           # "koʻrib": "3 ta muammo topildi"
# build: oʻsha 27.09 · dasturni 27.30 · sizga 27.70 · nusxalab 27.95 · beradi 28.39
STEPS = [27.36, 27.68, 27.94, 28.18, 28.42]   # screen 1..5 of 18
FIXES = [28.36, 28.46, 28.56]
# brand: Va 28.96 · oxirida 29.12 · xohlasangiz 29.57 · dasturni 30.32 · dizaynini 30.75 · oʻzgartirib 31.21
NAME_TYPE = (29.58, 30.08)
SWATCH = [30.76, 30.84, 30.92, 31.00]    # "dizaynini": the palette flips to orange
RECOLOR = (31.02, 31.30)
LOGO = 31.22                             # "oʻzgartirib": the S logo
# store: nusxalangan 31.89 · dasturni 32.45 · xuddi 32.85 · oʻzingizniki 33.19 · qilib 33.69 · oʻzlashtirib 33.95 ·
#   olsangiz 34.41 · ham 34.73 · boʻladi 34.93
STORE_PHONES = [32.30, 32.40, 32.50]
SIZ_RING = 33.17                         # "oʻzingizniki": ring on the developer "Siz"
STORE_PILLS = [33.94, 34.08, 34.22]
# CTA: Xuddi 35.45 · … · kommentga 37.45 · plyus 37.87 · deb 38.13 · yozib 38.27 · qoldiring 38.49 · va 38.89 ·
#   men 39.03 · sizga 39.21 · skillni 39.47 · joʻnatib 39.81 · qoʻyaman 40.15
KOMMENT = 37.43
PLUS = 37.85
DM_IN = (39.78, 40.10)                   # "joʻnatib": his DM drops in on top
DM_LINK = (40.14, 40.44)

# sounds: (time, kind, peak dB, pan); the voice peaks at about -1.5 dB. Dense like the reference (reels only).
SFX = [  # 42 in 40.6 s (the first pass had 47: stacked sounds and typing under short text trimmed)
    (0.02, "whoosh", -27, 0.0), (APPS[0], "ticks", -31, 0.0), (CC_PILL, "pop", -27, 0.0),
    (ARROWS_OUT[0], "sweep", -30, 0.0), (ZEROS[0], "ticks", -31, 0.0),
    (C_SUBS, "whoosh", -27, 0.0), (ROLL[0], "ticks", -31, 0.0),
    (TOTAL_ZERO, "kaching", -27, 0.2),
    (C_GH, "whoosh", -27, 0.0), (SEL_REPO[0], "sweep", -31, 0.0), (STAR, "pop", -28, 0.3),
    (PUSH_SK[0], "whoosh", -28, 0.0), (SK_ROWS[0], "ticks", -31, 0.0),
    (C_CU1, "whoosh", -27, 0.0), (12.00, "pop", -27, 0.0),
    (C_TK2, "whoosh", -27, 0.0), (BADGE_ROLL[0], "ticks", -31, 0.0),
    (CHIPS[0], "ticks", -31, 0.0), (BADGE_PULSE, "ding", -28, 0.0),
    (C_SP1, "whoosh", -27, 0.0), (TYPE1[0], "typing", -31, 0.0), (OK2, "ding", -28, 0.0),
    (TYPE3[0], "typing", -31, 0.0), (APP_CHIP, "pop", -29, 0.2),
    (C_TK3, "whoosh", -27, 0.0), (SCREENS[0], "ticks", -31, 0.0), (RECON_OK, "ding", -28, 0.0),
    (PUSH_REV[0], "whoosh", -28, 0.0), (REV_IN[2], "pop", -29, 0.0),
    (ISSUES, "error", -30, 0.0),
    (PUSH_BLD[0], "whoosh", -28, 0.0), (STEPS[1], "ticks", -31, 0.0), (FIXES[0], "ding", -28, 0.0),
    (C_SP2, "whoosh", -27, 0.0), (SWATCH[0], "ticks", -31, 0.0),
    (LOGO, "pop", -28, 0.0),
    (PUSH_STORE[0], "whoosh", -28, 0.0), (SIZ_RING, "pop", -28, 0.0), (STORE_PILLS[0], "ticks", -31, 0.0),
    (C_CTA, "whoosh", -27, 0.0), (PLUS, "pop", -26, 0.0), (DM_IN[0] + 0.12, "notify", -27, 0.0)]

# ---------------------------------------------------------------- look
WHITE = (255, 255, 255)
INK = (11, 15, 17)                # the reference's ink #0B0F11
GREY = (108, 113, 120)
LIGHT_GREY = (240, 242, 245)
HAIR = (222, 226, 231)
ACCENT = (0, 131, 252)            # reference 1's blue #0083FC
ACCENT_DK = (77, 166, 255)        # the same blue lifted for dark surfaces
ACCENT_LT = (232, 242, 255)
BEAM = (190, 225, 255)
SEL = (189, 220, 255)             # the reference's selection blue
GREEN = (22, 150, 80)
GREEN_BG = (223, 245, 231)
RED = (214, 52, 44)
RED_BG = (253, 229, 227)
REV_RED = (252, 208, 206)         # complaint highlight
ORANGE = (255, 106, 43)           # v1: the clone's brand, orange as in the reference
ORANGE_LT = (255, 228, 213)
BRAND = (124, 58, 237)            # v2 (user): the clone's own brand ("Slotted") is purple
BRAND_LT = (235, 226, 255)
HL_OR = (255, 122, 20)            # v2 (user): "the own text highlight orange, not blue"
HL_OR_DK = (255, 152, 72)
SEL_OR = (255, 216, 180)
HL_MODE = os.environ.get("HL", "B")   # user picked B (v2): every caption accent + selection orange; A = only the "yours" highlight
CAL_BLUE = (0, 107, 255)          # Calendly
GH_BLUE = (9, 105, 218)           # GitHub link blue
GH_BTN = (246, 248, 250)
GH_LINE = (209, 217, 224)
STAR_YEL = (227, 179, 65)
CLAUDE_OR = (217, 119, 87)
TERM_BG = (15, 15, 17)
TERM_ROW = (30, 30, 34)
TERM_TXT = (236, 236, 240)
TERM_DIM = (138, 142, 150)
CHAPTER_BG = (253, 253, 253)
IG_BLUE = (0, 149, 246)
YEL_TOP, YEL = (255, 253, 223), (252, 237, 81)

HOOK_BOX = (138.0, 480.0, 804.0)           # hook (split) and the white subscriptions beat: the card under the title
SPLIT_BOX = (117.0, 240.0, 846.0)          # x, top, width (heights come from each card)
TAKE_CY = 900.0                            # takeover cards are centred on this line; the caption goes under
TAKE_X, TAKE_W = 90.0, 900.0
WIN = (78.0, 1300.0, 924.0)                # the rounded window his footage sits in (runs off the bottom)
WIN_R = 60.0
CAP_SPLIT = 1045.0

S_SPLIT = 1.0                              # his footage 1:1 (standing rule)
RAW_EDGE = 500.0                           # source row on the window's top edge (just above the brows)
OX_SPLIT = 540 - 575 * S_SPLIT             # reel4 head centre median x 575 (head.json)
OY_SPLIT = WIN[1] - RAW_EDGE * S_SPLIT
CAP_FULL = 1000.0                          # captions on his full video sit under the chin

MATTE_ROWS = 720

# spoken -> caption spelling (the product's real name; "skill" + "lar" written with two l's)
WORD_FIX = {"Replika": "Replica", "skilllarga": "skillarga", "skilllar": "skillar"}

# per sentence: (n_words, accent word indices[, glitch word indices]); "SPECIAL" words are drawn by their own scene
PHRASE_PLAN = [
    [(2, []), (3, []), (3, [0, 1]), (2, [0])],
    [(2, []), (2, []), (2, [1]), (2, [], [0])],
    [(3, []), (2, [0]), (3, [])],
    [(2, []), (2, []), (2, [0]), ("SPECIAL", 2)],
    [(3, []), (3, [0, 1]), (3, []), (1, [0]), (2, [])],
    [(2, []), (2, []), (1, [0]), (2, [0]), (2, []), (1, []), (2, [0]),
     (2, []), (2, []), (2, [1]), (2, []),
     (2, [1]), (1, []),
     (2, []), (1, []), (2, [0])],
    [(2, []), (2, []), (2, [0]), (2, []), (2, [1]), (2, []), (3, [])],
    [(3, []), (2, [0]), (2, []), ("SPECIAL", 11)],
]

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
              "serif": "DMSerifDisplay-Italic", "serifD": "SourceSerif4-Display", "serifT": "SourceSerif4-Text"}
TF = {k: skia.Typeface.MakeFromFile(f"{SP}/fonts/{v}.ttf") for k, v in FONT_FILES.items()}
_MONO = [(f"{SP}/fonts/JetBrainsMono-Regular.ttf", f"{SP}/fonts/JetBrainsMono-Bold.ttf"),
         ("C:/Windows/Fonts/consola.ttf", "C:/Windows/Fonts/consolab.ttf"),
         ("/System/Library/Fonts/SFNSMono.ttf", "/System/Library/Fonts/SFNSMono.ttf")]
_reg, _bold = next(p for p in _MONO if os.path.exists(p[0]))
TF["mono"], TF["monob"] = skia.Typeface.MakeFromFile(_reg), skia.Typeface.MakeFromFile(_bold)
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
    for line in open(f"{SP}/transcript.txt", encoding="utf-8"):
        if line.startswith("## "):
            sents.append([])
        m = re.match(r"\[(\d+):([\d.]+)–(\d+):([\d.]+)\] (.+)", line.strip())
        if m and sents:
            w = m[5].strip(" ,.?")
            sents[-1].append((int(m[1]) * 60 + float(m[2]), int(m[3]) * 60 + float(m[4]), WORD_FIX.get(w, w)))
    return sents


SENTS = load_words()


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


def card_frame(c, bw, bh, t, dark=False, accent=ACCENT, a=1.0, title=None, chrome=True, fill=None,
               beam_rate=1.0):
    """card in base units (0,0)-(bw,bh): shadow, accent glow, fill, edge, beam, mac chrome; returns the clip rrect"""
    r = 21.0
    rr = rrect(0, 0, bw, bh, r)
    c.drawRRect(rrect(0, 12, bw, bh, r), blur_paint((0, 0, 0), 0.20 * a, 26))
    c.drawRRect(rr, blur_paint(accent, 0.42 * a, 13, skia.kOuter_BlurStyle))
    c.drawRRect(rr, paint(fill or (TERM_BG if dark else WHITE), a))
    if chrome:
        top = (30, 29, 27) if dark else tuple(v * 0.972 for v in (fill or WHITE))
        c.save()
        c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeXYWH(0, 0, bw, 54), paint(top, a))
        c.drawRect(skia.Rect.MakeXYWH(0, 54, bw, 1.2), paint((52, 50, 47) if dark else HAIR, a))
        for i, rgb in enumerate(((255, 95, 87), (254, 188, 46), (40, 200, 64))):
            c.drawCircle(30 + i * 23, 27, 7.5, paint(rgb, a))
        if title:
            ctext(c, title, bw / 2, 35, "uim", 20, (150, 150, 158) if dark else (110, 114, 120), a)
        c.restore()
    c.drawRRect(rr, stroke(accent, 2.6, 0.95 * a))
    beam(c, bw, bh, r, t * beam_rate, BEAM if accent == ACCENT else lerp_rgb(accent, WHITE, 0.55), a)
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
    if HL_MODE == "B" and rgb == SEL:
        rgb = SEL_OR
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



def icon_heart(c, cx, cy, s, rgb, w=3.4, a=1.0):
    p = skia.Path()
    p.moveTo(cx, cy + s * 0.42)
    p.cubicTo(cx - s * 0.62, cy - s * 0.02, cx - s * 0.52, cy - s * 0.62, cx, cy - s * 0.28)
    p.cubicTo(cx + s * 0.52, cy - s * 0.62, cx + s * 0.62, cy - s * 0.02, cx, cy + s * 0.42)
    c.drawPath(p, stroke(rgb, w, a, StrokeJoin=skia.Paint.kRound_Join))


def icon_comment(c, cx, cy, s, rgb, w=3.4, a=1.0):
    c.drawCircle(cx, cy, s * 0.42, stroke(rgb, w, a))
    p = skia.Path()
    p.moveTo(cx + s * 0.26, cy + s * 0.32)
    p.lineTo(cx + s * 0.46, cy + s * 0.48)
    p.lineTo(cx + s * 0.40, cy + s * 0.22)
    c.drawPath(p, stroke(rgb, w, a, StrokeJoin=skia.Paint.kRound_Join))


def icon_send(c, cx, cy, s, rgb, w=3.2, a=1.0):
    p = skia.Path()
    p.moveTo(cx - s * 0.45, cy - s * 0.40)
    p.lineTo(cx + s * 0.48, cy - s * 0.40)
    p.lineTo(cx - s * 0.02, cy + s * 0.46)
    p.close()
    p.moveTo(cx - s * 0.45, cy - s * 0.40)
    p.lineTo(cx + s * 0.02, cy - s * 0.02)
    p.lineTo(cx + s * 0.48, cy - s * 0.40)
    c.drawPath(p, stroke(rgb, w, a, StrokeJoin=skia.Paint.kRound_Join))


def bookmark_path(cx, cy, s):
    p = skia.Path()
    p.moveTo(cx - s * 0.34, cy - s * 0.46)
    p.lineTo(cx + s * 0.34, cy - s * 0.46)
    p.lineTo(cx + s * 0.34, cy + s * 0.48)
    p.lineTo(cx, cy + s * 0.16)
    p.lineTo(cx - s * 0.34, cy + s * 0.48)
    p.close()
    return p


REELS_X = 984.0                                   # the Reel's action column, right edge like Instagram
REELS_Y = {"heart": 1150.0, "comment": 1290.0, "send": 1425.0, "save": 1558.0, "more": 1672.0}
SAVE_TIP = (REELS_X + 8, REELS_Y["save"] + 12)
MASCOT_AT = (752.0, 1712.0)                       # where the critter lands (feet), on the desk left of the column
MASCOT_H = 230.0
NEAREST = skia.SamplingOptions(skia.FilterMode.kNearest)


def shadowed(c, draw, a=1.0):
    c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.DropShadow(0, 3, 5, 5, col((0, 0, 0), 0.55 * a)),
                                 Alphaf=a))
    draw()
    c.restore()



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


SHARPEN = skia.ImageFilters.MatrixConvolution(skia.ISize(3, 3), [0, -0.3, 0, -0.3, 2.2, -0.3, 0, -0.3, 0], 1.0, 0.0,
                                              skia.IPoint(1, 1), skia.TileMode.kClamp, False, None)


def draw_full(c, vid):
    """his own video, untouched framing (user: "show me whole"); a soft floor so white captions read on the shirt"""
    c.drawImage(vid, 0, 0)
    g = skia.GradientShader.MakeLinear([skia.Point(0, 860), skia.Point(0, H)], [col((0, 0, 0), 0), col((0, 0, 0), 0.52)])
    c.drawRect(skia.Rect.MakeXYWH(0, 860, W, H - 860), skia.Paint(Shader=g))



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




# ================================================================ reel4 cards (base units, 846 wide)
def right_text(c, s, xr, base, kind, size, rgb=INK, a=1.0, **kw):
    text(c, s, xr - tw(s, kind, size), base, kind, size, rgb, a, **kw)


def slide_in(t, t0, dist=16.0, dur=0.24):
    """(alpha, dy) for an item that fades up into place"""
    k = ease_out_cubic(clamp((t - t0) / dur))
    return smooth(k), dist * (1 - k)


def chip(c, cx, y, s, size, fill, ink, a=1.0, kind="uisb", padx=14, icon=None):
    """a centred pill; icon='check' draws a ✓ before the text; returns its rect"""
    h = size * 1.75
    wd = tw(s, kind, size) + 2 * padx + (size * 1.05 if icon else 0)
    x = cx - wd / 2
    c.drawRRect(rrect(x, y, wd, h, h / 2), paint(fill, a))
    tx = x + padx
    if icon == "check":
        check_mark(c, tx + size * 0.42, y + h / 2, size * 0.78, ink, a, width=size * 0.15)
        tx += size * 1.05
    text(c, s, tx, y + h / 2 + size * 0.36, kind, size, ink, a)
    return x, y, wd, h


def arrow(c, p0, p1, k, rgb, a=1.0, w=3.2, head=11.0):
    """a straight arrow drawn on from p0 towards p1 (k 0..1); the head rides the tip"""
    if k <= 0.001 or a <= 0.003:
        return
    x, y = lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k)
    pen = stroke(rgb, w, a, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    c.drawLine(p0[0], p0[1], x, y, pen)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    hk = min(1.0, k * 4)
    for da in (2.55, -2.55):
        c.drawLine(x, y, x + head * hk * math.cos(ang + da), y + head * hk * math.sin(ang + da), pen)


def dashed_rr(c, x, y, w, h, r, rgb, a=1.0, width=2.4, dash=10.0):
    c.drawRRect(rrect(x, y, w, h, r), stroke(rgb, width, a, PathEffect=skia.DashPathEffect.Make([dash, dash * 0.7], 0)))


def lock_glyph(c, cx, cy, s, rgb, a=1.0):
    c.drawRRect(rrect(cx - s * 0.42, cy - s * 0.05, s * 0.84, s * 0.62, s * 0.12), paint(rgb, a))
    p = skia.Path()
    p.addArc(skia.Rect.MakeXYWH(cx - s * 0.28, cy - s * 0.52, s * 0.56, s * 0.7), 180, 180)
    c.drawPath(p, stroke(rgb, s * 0.13, a))


def browser_bar(c, bw, url, a=1.0):
    """Safari chrome over card_frame's 54-px strip: sidebar + back icons, a centred URL pill with a lock, share / +"""
    pen = stroke((128, 132, 140), 2.0, a, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    c.drawRRect(rrect(104, 18, 22, 18, 3), pen)
    c.drawLine(111, 18, 111, 36, pen)
    c.drawLine(150, 20, 143, 27, pen)
    c.drawLine(143, 27, 150, 34, pen)
    size = 19
    while tw(url, "ui", size) > bw - 330 and size > 13:
        size -= 0.5
    pw = tw(url, "ui", size) + 64
    px = bw / 2 - pw / 2 + 10
    c.drawRRect(rrect(px, 11, pw, 32, 9), paint((232, 234, 238), a))
    lock_glyph(c, px + 24, 26, 15, (110, 114, 120), a)
    dom = url.split("/")[0]
    text(c, dom, px + 40, 33, "uim", size, (40, 44, 50), a)
    text(c, url[len(dom):], px + 40 + tw(dom, "uim", size), 33, "ui", size, (120, 124, 132), a)
    c.drawRRect(rrect(bw - 98, 18, 16, 18, 3), pen)
    c.drawLine(bw - 90, 13, bw - 90, 27, pen)
    c.drawLine(bw - 52, 27, bw - 36, 27, pen)
    c.drawLine(bw - 44, 19, bw - 44, 35, pen)


# ---------------------------------------------------------------- app logos (vector stand-ins; Ps/Pr are exact type)
def app_tile(c, cx, cy, s, fill, a=1.0, border=None):
    r = s * 0.225
    c.drawRRect(rrect(cx - s / 2, cy - s / 2 + s * 0.04, s, s, r), blur_paint((0, 0, 0), 0.16 * a, s * 0.06))
    c.drawRRect(rrect(cx - s / 2, cy - s / 2, s, s, r), paint(fill, a))
    if border:
        c.drawRRect(rrect(cx - s / 2, cy - s / 2, s, s, r), stroke(border, max(1.0, s * 0.014), a))


def logo(c, name, cx, cy, s, a=1.0):
    if a <= 0.003:
        return
    if name in ("ps", "pr"):
        bg, ink, txt = ((0, 30, 54), (49, 168, 255), "Ps") if name == "ps" else ((0, 0, 91), (153, 153, 255), "Pr")
        app_tile(c, cx, cy, s, bg, a)
        ctext(c, txt, cx, cy + s * 0.18, "bold", s * 0.50, ink, a)
    elif name in ("notion", "calendly"):          # the user's logos (logos/notion.png, logos/calendly.png)
        app_tile(c, cx, cy, s, WHITE, a, border=(226, 226, 226))
        draw_img(c, name, cx, cy, s * (0.68 if name == "notion" else 0.66), a)
    elif name == "notion_v1":
        app_tile(c, cx, cy, s, WHITE, a, border=(226, 226, 226))
        u = s
        p = skia.Path()
        pts = [(-0.27, -0.22), (0.17, -0.27), (0.29, -0.17), (0.29, 0.27), (-0.17, 0.30), (-0.29, 0.19)]
        p.moveTo(cx + pts[0][0] * u, cy + pts[0][1] * u)
        for q in pts[1:]:
            p.lineTo(cx + q[0] * u, cy + q[1] * u)
        p.close()
        c.drawPath(p, paint(WHITE, a))
        c.drawPath(p, stroke(INK, s * 0.05, a, StrokeJoin=skia.Paint.kRound_Join))
        c.drawLine(cx - 0.27 * u, cy - 0.22 * u, cx - 0.17 * u, cy - 0.12 * u, stroke(INK, s * 0.04, a))
        c.drawLine(cx - 0.17 * u, cy - 0.12 * u, cx + 0.29 * u, cy - 0.17 * u, stroke(INK, s * 0.04, a))
        ctext(c, "N", cx + 0.04 * u, cy + 0.22 * u, "serifD", s * 0.40, INK, a)
    elif name == "calendly_v1":
        app_tile(c, cx, cy, s, WHITE, a, border=(226, 226, 226))
        p = skia.Path()
        r = s * 0.27
        p.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), 42, 276)
        c.drawPath(p, stroke(CAL_BLUE, s * 0.12, a, StrokeCap=skia.Paint.kRound_Cap))
        q = skia.Path()
        r2 = s * 0.11
        q.addArc(skia.Rect.MakeXYWH(cx - r2 + s * 0.02, cy - r2, 2 * r2, 2 * r2), 120, 250)
        c.drawPath(q, stroke((10, 200, 235), s * 0.07, a, StrokeCap=skia.Paint.kRound_Cap))
    elif name == "cc":
        app_tile(c, cx, cy, s, WHITE, a, border=(226, 226, 226))
        g = skia.GradientShader.MakeSweep(cx, cy, [col((255, 60, 60)), col((255, 50, 160)), col((150, 70, 255)),
                                                   col((255, 170, 40)), col((255, 60, 60))])
        pen = stroke(WHITE, s * 0.10, a, StrokeCap=skia.Paint.kRound_Cap)
        pen.setShader(g)
        for dx in (-0.12, 0.12):
            c.drawCircle(cx + dx * s, cy, s * 0.17, pen)
    elif name == "slotted":
        app_tile(c, cx, cy, s, BRAND, a)
        ctext(c, "S", cx, cy + s * 0.20, "xb", s * 0.58, WHITE, a)


def claude_badge(c, cx, cy, r, a=1.0, spin=0.0):
    c.drawCircle(cx, cy, r, paint(CLAUDE_OR, a))
    c.save()
    c.translate(cx, cy)
    c.rotate(spin)
    asterisk(c, 0, 0, r * 0.62, WHITE, a)
    c.restore()


# ---------------------------------------------------------------- hook: paid apps -> Claude Code -> your copies
HOOK_H = 506.0
APP_X = [106.0, 318.0, 528.0, 740.0]
HOOK_APPS = [("ps", "Photoshop", "$22.99/oy"), ("pr", "Premiere Pro", "$22.99/oy"), ("notion", "Notion", "$10/oy"),
             ("calendly", "Calendly", "$10/oy")]
PILL_Y, PILL_W, PILL_HH = 252.0, 300.0, 60.0
ICON_Y1, ICON_Y2, ICON_S = 92.0, 398.0, 88.0


def card_hook(c, t):
    card_frame(c, 846, HOOK_H, t, chrome=False)
    for i, (key, name, price) in enumerate(HOOK_APPS):
        cx = APP_X[i]
        if t >= APPS[i]:
            s, a = pop_k(t, APPS[i], 0.24, 0.5, 2.0)
            scaled(c, cx, ICON_Y1, s, a, lambda key=key, cx=cx: logo(c, key, cx, ICON_Y1, ICON_S))
            ctext(c, name, cx, 166, "uisb", 22, INK, a)
        if t >= PRICES[i]:
            s2, a2 = pop_k(t, PRICES[i], 0.22, 0.6)
            scaled(c, cx, 197, s2, a2, lambda cx=cx, price=price: chip(c, cx, 181, price, 18, RED_BG, RED))
        px = lerp(PILL_W * -0.36, PILL_W * 0.36, i / 3) + 423
        kin = ease_in_out_cubic(prog(t, (ARROWS_IN[0] + 0.04 * i, ARROWS_IN[1] - 0.12 + 0.04 * i)))
        arrow(c, (cx, 220), (px, PILL_Y - 6), kin, ACCENT, 0.9)
        kout = ease_in_out_cubic(prog(t, (ARROWS_OUT[0] + 0.03 * i, ARROWS_OUT[1] - 0.09 + 0.03 * i)))
        arrow(c, (px, PILL_Y + PILL_HH + 6), (cx, ICON_Y2 - ICON_S / 2 - 8), kout, ACCENT, 0.9)
        if t >= ARROWS_OUT[0]:
            k = clamp((t - COPIES[i]) / 0.24)
            x0, y0 = cx - ICON_S / 2, ICON_Y2 - ICON_S / 2
            a0 = smooth((t - ARROWS_OUT[0]) / 0.12)
            if k < 1:
                c.drawRRect(rrect(x0, y0, ICON_S, ICON_S, ICON_S * 0.225), paint(ACCENT_LT, a0))
                dashed_rr(c, x0, y0, ICON_S, ICON_S, ICON_S * 0.225, ACCENT, 0.85 * a0, 2.4, 9)
            if k > 0:
                yk = y0 + (ICON_S + 6) * ease_in_out_cubic(k)
                c.save()
                c.clipRect(skia.Rect.MakeLTRB(x0 - 12, y0 - 12, x0 + ICON_S + 12, yk))
                logo(c, key, cx, ICON_Y2, ICON_S)
                c.restore()
                if k < 1:
                    c.drawRect(skia.Rect.MakeXYWH(x0 - 6, yk - 2, ICON_S + 12, 4), paint(ACCENT, 0.9))
                    c.drawRect(skia.Rect.MakeXYWH(x0 - 6, yk - 6, ICON_S + 12, 12), blur_paint(ACCENT, 0.5, 6))
                if k >= 1:
                    s3, a3 = pop_k(t, COPIES[i] + 0.24, 0.22, 0.4)
                    scaled(c, cx + 38, ICON_Y2 - 38, s3, a3, lambda cx=cx: claude_badge(c, cx + 38, ICON_Y2 - 38, 14))
        if t >= ZEROS[i]:
            s4, a4 = pop_k(t, ZEROS[i], 0.22, 0.5)
            scaled(c, cx, 466, s4, a4, lambda cx=cx: chip(c, cx, 450, "$0", 21, GREEN_BG, GREEN, kind="bold"))
    if t >= CC_PILL:
        s, a = pop_k(t, CC_PILL, 0.26, 0.5, 2.2)
        s *= 1 + bump(t, ARROWS_IN[1] - 0.04, 0.06, 0.22)

        def _pill():
            x = 423 - PILL_W / 2
            c.drawRRect(rrect(x, PILL_Y + 5, PILL_W, PILL_HH, PILL_HH / 2), blur_paint((0, 0, 0), 0.22, 10))
            c.drawRRect(rrect(x, PILL_Y, PILL_W, PILL_HH, PILL_HH / 2), paint((20, 20, 19)))
            c.save()
            c.translate(x + 40, PILL_Y + PILL_HH / 2)
            c.rotate(max(0.0, t - ARROWS_OUT[0]) * 260)
            asterisk(c, 0, 0, 13, CLAUDE_OR)
            c.restore()
            text(c, "Claude Code", x + 66, PILL_Y + 40, "uisb", 28, WHITE)
        scaled(c, 423, PILL_Y + PILL_HH / 2, s, a, _pill)


# ---------------------------------------------------------------- white: subscriptions rolling to $0
SUBS_H = 600.0
SUBS = [("cc", "Creative Cloud Pro", "Adobe · barcha ilovalar", 69.99), ("ps", "Photoshop", "Adobe · bitta ilova", 22.99),
        ("pr", "Premiere Pro", "Adobe · bitta ilova", 22.99), ("notion", "Notion", "Plus tarif", 10.0),
        ("calendly", "Calendly", "Standard tarif", 10.0)]
TOTAL = sum(p for *_, p in SUBS)


def price_str(v):
    return "$0" if v <= 0.004 else f"${v:.2f}"


def card_subs(c, t):
    card_frame(c, 846, SUBS_H, t, chrome=False)
    text(c, "Obunalar", 40, 64, "bold", 36, INK)
    right_text(c, "har oy toʻlanadi", 806, 62, "ui", 21, GREY)
    c.drawRect(skia.Rect.MakeXYWH(40, 86, 766, 1.4), paint(HAIR))
    for i, (key, name, sub, price) in enumerate(SUBS):
        if t < SUB_ROWS[i]:
            continue
        a, dy = slide_in(t, SUB_ROWS[i])
        y = 98 + i * 79 + dy
        logo(c, key, 68, y + 38, 52, a)
        text(c, name, 108, y + 34, "uisb", 27, INK, a)
        text(c, sub, 108, y + 60, "ui", 19, GREY, a)
        k = ease_out_cubic(clamp((t - ROLL[i]) / ROLL_DUR))
        v = price * (1 - k)
        zero = k >= 1
        right_text(c, "/oy", 806, y + 46, "ui", 19, GREY, a)
        xr = 806 - tw("/oy", "ui", 19) - 6
        s = price_str(v)
        sz = 29 * (1 + bump(t, ROLL[i] + ROLL_DUR, 0.10, 0.2))
        right_text(c, s, xr, y + 46, "bold", sz, ACCENT if zero else INK, a)
        if i < 4:
            c.drawRect(skia.Rect.MakeXYWH(108, y + 76, 698, 1.0), paint(HAIR, a * 0.8))
    if t >= TOTAL_IN:
        a, dy = slide_in(t, TOTAL_IN, 22)
        y = 504 + dy
        c.drawRRect(rrect(28, y, 790, 80, 18), paint(INK, a))
        text(c, "Jami", 58, y + 51, "uisb", 29, WHITE, a)
        if t < TOTAL_ZERO:
            k = clamp((t - ROLL[0]) / (TOTAL_ZERO - ROLL[0]))
            v = TOTAL * (1 - ease_in_cubic(k))
            right_text(c, "/oy", 790, y + 51, "ui", 21, (170, 174, 180), a)
            right_text(c, f"${v:.2f}", 790 - tw("/oy", "ui", 21) - 8, y + 53, "bold", 40, WHITE, a)
        else:
            k = clamp((t - TOTAL_ZERO) / 0.13)
            sc = lerp(1.35, 1.0, ease_out_cubic(k))
            gk = smooth((t - TOTAL_ZERO) / 0.2)
            g = skia.GradientShader.MakeLinear([skia.Point(0, y + 12), skia.Point(0, y + 66)],
                                               [col((205, 232, 255)), col(ACCENT_DK)])

            def _z():
                right_text(c, "$0", 790, y + 62, "xb", 62, WHITE, a, glow=(ACCENT_DK, 0.55 * gk), shader=g)
            scaled(c, 790 - tw("$0", "xb", 62) / 2, y + 40, sc, 1.0, _z)


# ---------------------------------------------------------------- takeover 1: the GitHub repo, then the skills list
GH_H = 600.0
GH_DESC = ["Eleven free Claude skills that clone any app:", "reverse-engineer it, rebuild it, test it for bugs,",
           "then fix what its users hate. Free, MIT."]
GH_TOPICS = ["agent-skills", "app-clone", "claude-code", "claude-skills", "reverse-engineering"]


def gh_button(c, x, y, label, count=None, icon=None, a=1.0, starred=0.0):
    h = 44
    wl = tw(label, "uim", 20)
    wc = tw(count, "uisb", 18) + 22 if count else 0
    wd = 24 + (26 if icon else 0) + wl + (14 + wc if count else 0) + 16
    c.drawRRect(rrect(x, y, wd, h, 9), paint(GH_BTN, a))
    c.drawRRect(rrect(x, y, wd, h, 9), stroke(GH_LINE, 1.4, a))
    tx = x + 16
    if icon == "bell":
        p = skia.Path()
        p.moveTo(tx + 2, y + 30)
        p.lineTo(tx + 18, y + 30)
        p.lineTo(tx + 15, y + 25)
        p.lineTo(tx + 15, y + 18)
        p.cubicTo(tx + 15, y + 11, tx + 5, y + 11, tx + 5, y + 18)
        p.lineTo(tx + 5, y + 25)
        p.close()
        c.drawPath(p, stroke((90, 96, 104), 2.0, a, StrokeJoin=skia.Paint.kRound_Join))
        tx += 26
    elif icon == "fork":
        pen = stroke((90, 96, 104), 2.0, a)
        for px, py in ((tx + 4, y + 13), (tx + 16, y + 13), (tx + 10, y + 32)):
            c.drawCircle(px, py, 3.2, pen)
        c.drawLine(tx + 4, y + 16, tx + 10, y + 24, pen)
        c.drawLine(tx + 16, y + 16, tx + 10, y + 24, pen)
        c.drawLine(tx + 10, y + 24, tx + 10, y + 29, pen)
        tx += 26
    elif icon == "star":
        sp = star_path(tx + 10, y + 22, 10.5)
        if starred > 0:
            c.drawPath(sp, paint(STAR_YEL, a * starred))
        c.drawPath(sp, stroke(STAR_YEL if starred > 0.5 else (90, 96, 104), 1.8, a, StrokeJoin=skia.Paint.kRound_Join))
        tx += 26
    text(c, label, tx, y + 29, "uim", 20, (31, 35, 40), a)
    tx += wl + 14
    if count:
        c.drawRRect(rrect(tx, y + 10, wc, 24, 12), paint((225, 229, 234), a))
        text(c, count, tx + 11, y + 28, "uisb", 18, (31, 35, 40), a)
    return x, y, wd, h


def star_path(cx, cy, r, k=0.45):
    p = skia.Path()
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * k
        x, y = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
        p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
    p.close()
    return p


def card_gh(c, t):
    card_frame(c, 846, GH_H, t)
    browser_bar(c, 846, "github.com/Jakeschincariol/replica-skill")
    # repo title row
    pen = stroke((90, 96, 104), 2.0)
    c.drawRRect(rrect(40, 86, 18, 24, 3), pen)
    c.drawLine(44, 86, 44, 110, pen)
    x = 72
    text(c, "Jakeschincariol", x, 108, "ui", 28, GH_BLUE)
    x += tw("Jakeschincariol", "ui", 28)
    text(c, " / ", x, 108, "ui", 28, GREY)
    x += tw(" / ", "ui", 28)
    sweep_hl(c, x - 4, 80, tw("replica-skill", "uisb", 28) + 8, 38, t, SEL_REPO)
    text(c, "replica-skill", x, 108, "uisb", 28, GH_BLUE)
    x += tw("replica-skill", "uisb", 28) + 14
    c.drawRRect(rrect(x, 84, tw("Public", "uim", 17) + 20, 28, 14), stroke(GH_LINE, 1.4))
    text(c, "Public", x + 10, 104, "uim", 17, GREY)
    # tabs
    tabs = [("Code", None), ("Issues", "18"), ("Pull requests", "9"), ("Actions", None)]
    x = 40
    for i, (lab, cnt) in enumerate(tabs):
        text(c, lab, x, 160, "uisb" if i == 0 else "ui", 21, INK if i == 0 else (60, 64, 70))
        wl = tw(lab, "uisb" if i == 0 else "ui", 21)
        if i == 0:
            c.drawRRect(rrect(x - 6, 176, wl + 12, 3.5, 1.7), paint((253, 140, 115)))
        if cnt:
            c.drawRRect(rrect(x + wl + 8, 141, tw(cnt, "uisb", 16) + 16, 24, 12), paint((225, 229, 234)))
            text(c, cnt, x + wl + 16, 159, "uisb", 16, (31, 35, 40))
            wl += tw(cnt, "uisb", 16) + 24
        x += wl + 34
    c.drawRect(skia.Rect.MakeXYWH(0, 180, 846, 1.4), paint(HAIR))
    # buttons
    gh_button(c, 40, 204, "Notifications", icon="bell")
    bx = 40 + 24 + 26 + tw("Notifications", "uim", 20) + 16 + 14
    fb = gh_button(c, bx, 204, "Fork", "1.3k", icon="fork")
    sk = clamp((t - STAR) / 0.18)
    sb = gh_button(c, fb[0] + fb[2] + 14, 204, "Starred" if sk > 0.5 else "Star", "7.3k", icon="star", starred=sk)
    if t >= STAR:
        s, a = pop_k(t, STAR, 0.3, 0.3, 2.4)
        cx, cy = sb[0] + 26, 226
        c.drawCircle(cx, cy, 16 + 26 * ease_out_cubic(clamp((t - STAR) / 0.3)),
                     stroke(STAR_YEL, 3 * (1 - clamp((t - STAR) / 0.3)), 1.0))
    ring(c, t, STAR, sb, r=12)
    # about
    text(c, "About", 40, 304, "bold", 27, INK)
    for i, ln in enumerate(GH_DESC):
        base = 346 + i * 36
        if i == 0:
            sweep_hl(c, 36, base - 27, tw(ln, "ui", 23) + 8, 35, t, SEL_ABOUT)
        text(c, ln, 40, base, "ui", 23, (31, 35, 40))
    x, y = 40, 440
    for tp in GH_TOPICS:
        wd = tw(tp, "uim", 18) + 26
        if x + wd > 806:
            x, y = 40, y + 44
        c.drawRRect(rrect(x, y, wd, 34, 17), paint((221, 244, 255)))
        text(c, tp, x + 13, y + 24, "uim", 18, GH_BLUE)
        x += wd + 10
    meta = [("MIT license", None), ("7.3k stars", None), ("1.3k forks", None)]
    x = 40
    for lab, _ in meta:
        c.drawCircle(x + 7, 554, 6, stroke((110, 114, 120), 1.8))
        text(c, lab, x + 22, 561, "ui", 20, (90, 96, 104))
        x += tw(lab, "ui", 20) + 54


SKL_H = 640.0
SKL = [("pdf", "PDF fayllar bilan ishlaydi"), ("docx", "Word hujjatlarini yozadi"), ("xlsx", "Excel jadvallarini tuzadi"),
       ("frontend-design", "Interfeys chizadi"), ("code-review", "Kodni tekshiradi"), ("webapp-testing", "Ilovani test qiladi")]


def file_glyph(c, x, y, s, rgb, a=1.0):
    p = skia.Path()
    p.moveTo(x, y)
    p.lineTo(x + s * 0.55, y)
    p.lineTo(x + s * 0.78, y + s * 0.23)
    p.lineTo(x + s * 0.78, y + s)
    p.lineTo(x, y + s)
    p.close()
    c.drawPath(p, stroke(rgb, 2.0, a, StrokeJoin=skia.Paint.kRound_Join))
    c.drawLine(x + s * 0.55, y, x + s * 0.55, y + s * 0.23, stroke(rgb, 2.0, a))
    c.drawLine(x + s * 0.55, y + s * 0.23, x + s * 0.78, y + s * 0.23, stroke(rgb, 2.0, a))


def copy_glyph(c, x, y, s, rgb, a=1.0):
    c.drawRRect(rrect(x + s * 0.28, y, s * 0.72, s * 0.72, s * 0.14), stroke(rgb, 2.6, a))
    c.drawRRect(rrect(x, y + s * 0.28, s * 0.72, s * 0.72, s * 0.14), paint(rgb, a))


def card_skl(c, t):
    card_frame(c, 846, SKL_H, t, title="Skills")
    c.drawRRect(rrect(28, 76, 790, 96, 16), paint(ACCENT_LT))
    c.drawRRect(rrect(28, 76, 790, 96, 16), stroke(ACCENT, 2.4))
    copy_glyph(c, 52, 104, 40, ACCENT)
    text(c, "replica-skill", 112, 118, "monob", 27, INK)
    text(c, "Har qanday dasturni nusxalaydi", 112, 150, "ui", 20, GREY)
    chip(c, 730, 104, "11 ta skill", 20, ACCENT, WHITE, kind="bold")
    text(c, "Siz biladigan skillar", 40, 218, "uim", 20, GREY)
    for i, (name, desc) in enumerate(SKL):
        if t < SK_ROWS[i]:
            continue
        a, dy = slide_in(t, SK_ROWS[i])
        dim = 1 - 0.35 * smooth((t - SK_TAGS[i] - 0.1) / 0.2)
        y = 236 + i * 66 + dy
        c.drawRRect(rrect(28, y, 790, 56, 12), paint(LIGHT_GREY, a))
        file_glyph(c, 50, y + 14, 28, (140, 144, 150), a * dim)
        text(c, name, 92, y + 36, "mono", 23, INK, a * dim)
        text(c, desc, 360, y + 36, "ui", 19, GREY, a * dim)
        if t >= SK_TAGS[i]:
            s, a2 = pop_k(t, SK_TAGS[i], 0.2, 0.6)
            scaled(c, 740, y + 28, s, a2 * a, lambda y=y: chip(c, 740, y + 13, "1 ta vazifa", 16, (226, 229, 233),
                                                                 (110, 114, 120), kind="uim"))


# ---------------------------------------------------------------- takeover 2: "11 ta skill"
EL_H = 750.0
CMDS = ["recon", "architect", "design", "build", "backend", "test", "diff", "entrepreneur", "brand", "launch", "deploy"]


def odometer(c, value, digits, xr, base, size, draw_digit, sep_w, kind="xb"):
    """right-aligned rolling digits (reel2): each place turns with the value; leading zeros stay hidden"""
    dw = tw("0", kind, size)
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
        if p > 0:
            frac = smooth(clamp((frac - 0.86) / 0.14))
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x - 4, base - size * 0.92, x + dw + 4, base + size * 0.2))
        draw_digit(str(lo), x, base - frac * h)
        if frac > 0.001:
            draw_digit(str((lo + 1) % 10), x, base + (1 - frac) * h)
        c.restore()


def card_eleven(c, t):
    card_frame(c, 846, EL_H, t, chrome=False)
    ctext(c, "github.com/Jakeschincariol/replica-skill", 423, 48, "mono", 19, (120, 124, 132))
    bs = 1 + bump(t, BADGE_PULSE, 0.06, 0.26)

    def _badge():
        c.drawRRect(rrect(60, 84, 210, 196, 40), blur_paint((0, 0, 0), 0.25, 14))
        c.drawRRect(rrect(60, 76, 210, 196, 40), paint((14, 18, 24)))
        c.drawRRect(rrect(60, 76, 210, 196, 40), stroke((60, 66, 76), 1.6))
        v = lerp(1, 11, ease_out_cubic(prog(t, BADGE_ROLL)))      # one ordinary skill -> eleven
        land = smooth((t - BADGE_ROLL[1]) / 0.12)
        g = skia.GradientShader.MakeLinear([skia.Point(0, 120), skia.Point(0, 240)],
                                           [col(lerp_rgb(WHITE, (205, 232, 255), land)),
                                            col(lerp_rgb(WHITE, ACCENT_DK, land))])

        def dd(s, x, base):
            text(c, s, x, base, "xb", 150, WHITE, 1.0, shader=g, glow=(ACCENT_DK, 0.45 * land) if land > 0 else None)
        dw = tw("0", "xb", 150)
        odometer(c, v, 2, 165 + dw, 228, 150, dd, 0)
    scaled(c, 165, 174, bs, 1.0, _badge)
    text(c, "ta skill", 300, 214, "bold", 92, INK)
    for i, cmd in enumerate(CMDS):
        if t < CHIPS[i]:
            continue
        s, a = pop_k(t, CHIPS[i], 0.22, 0.7, 1.6)
        col_i, row = i % 2, i // 2
        x, y = 40 + col_i * 393, 312 + row * 70
        run = clamp((t - RUN[i]) / 0.30)

        def _chip(x=x, y=y, cmd=cmd, run=run, i=i):
            c.drawRRect(rrect(x, y, 373, 56, 12), paint(lerp_rgb(LIGHT_GREY, ACCENT_LT, smooth(run * 3)) if run > 0
                                                      else LIGHT_GREY))
            if 0 < run < 1:
                c.drawRRect(rrect(x, y, 373, 56, 12), blur_paint(ACCENT, 0.45 * (1 - run), 10, skia.kOuter_BlurStyle))
            if run > 0:
                c.drawRRect(rrect(x, y, 373, 56, 12), stroke(ACCENT, 2.0, smooth(run * 3)))
            text(c, "/replica-", x + 18, y + 37, "mono", 22, (130, 134, 140))
            text(c, cmd, x + 18 + tw("/replica-", "mono", 22), y + 37, "monob", 22, INK)
            check_badge(c, t, RUN[i] + 0.04, x + 344, y + 28, 13)
        scaled(c, x + 186, y + 28, s, a, _chip)


# ---------------------------------------------------------------- split 1: the Claude Code terminal
TERM_H = 560.0
L1 = "/plugin marketplace add Jakeschincariol/replica-skill"
L3 = "/plugin install replica-skill@replica-skill"
L5 = "/replica-skill:replica-recon "
HINT_APPS = ["notion.so", "figma.com", "calendly.com"]


def card_term(c, t):
    card_frame(c, 846, TERM_H, t, dark=True, title="claude — my-app")
    term_head(c, 76, t)
    sz = 21
    x0 = 40
    px = x0 + tw("> ", "mono", sz)

    def prompt_line(base, s, span, done_at):
        if t < span[0]:
            return
        shown, typing = typed(s, t, span)
        text(c, ">", x0, base, "mono", sz, TERM_DIM)
        text(c, shown, px, base, "mono", sz, TERM_TXT)
        if t < done_at:
            caret(c, px + tw(shown, "mono", sz), base, sz, t, on=typing)

    prompt_line(232, L1, TYPE1, OK1)
    if t >= OK1:
        a, dy = slide_in(t, OK1, 8, 0.16)
        text(c, "└ Successfully added marketplace: replica-skill", px, 268 + dy, "mono", 19, TERM_DIM, a)
    prompt_line(320, L3, TYPE2, OK2)
    if t >= OK2:
        a, dy = slide_in(t, OK2, 8, 0.16)
        check_mark(c, px + 9, 350 + dy, 20, ACCENT_DK, a, width=3.0)
        text(c, "Installed replica-skill · 11 skills", px + 28, 357 + dy, "mono", 20, TERM_TXT, a)
    if t >= TYPE3[0]:
        base = 414
        shown, typing = typed(L5, t, TYPE3)
        text(c, ">", x0, base, "mono", sz, TERM_DIM)
        text(c, shown, px, base, "mono", sz, TERM_TXT)
        hx = px + tw(L5, "mono", sz)
        if t >= TYPE4[0]:
            s2, typing2 = typed("calendly.com", t, TYPE4)
            text(c, s2, hx, base, "mono", sz, TERM_TXT)
            end_x = hx + tw(s2, "mono", sz)
            if t < ENTER:
                caret(c, end_x, base, sz, t, on=typing2)
            if t >= APP_CHIP:
                s, a = pop_k(t, APP_CHIP, 0.22, 0.4)
                scaled(c, end_x + 30, base - 7, s, a, lambda: logo(c, "calendly", end_x + 30, base - 7, 32))
        elif t >= TYPE3[1]:
            h_i = sum(1 for hh in HINTS if t >= hh) - 1
            if h_i >= 0:
                hs, _ = typed(HINT_APPS[h_i], t, (HINTS[h_i], HINTS[h_i] + 0.12))
                text(c, hs, hx, base, "mono", sz, (95, 99, 106))
            caret(c, hx, base, sz, t, on=False)
        elif typing:
            caret(c, px + tw(shown, "mono", sz), base, sz, t, on=True)
    if t >= ENTER:
        a = fade(t, ENTER, 0.08)
        c.save()
        c.translate(x0 + 9, 457)
        c.rotate((t - ENTER) * 300)
        asterisk(c, 0, 0, 9, CLAUDE_OR, a)
        c.restore()
        text(c, "Mapping every screen and feature…", x0 + 30, 464, "mono", 20, CLAUDE_OR, a)
    text(c, "? for shortcuts", x0, TERM_H - 28, "mono", 17, (90, 94, 100))


# ---------------------------------------------------------------- phones (build / brand / store / map)
def skel(c, x, y, w, h, a=1.0, r=6, rgb=(234, 236, 240)):
    c.drawRRect(rrect(x, y, w, h, r), paint(rgb, a))


def screen_content(c, x, y, w, h, kind, acc, app, a=1.0):
    """an app screen drawn in a w-wide box; u = w / 200"""
    u = w / 200.0
    lt = lerp_rgb(acc, WHITE, 0.86)
    if kind != "skel":
        c.drawRRect(rrect(x + 12 * u, y + 30 * u, 14 * u, 14 * u, 4 * u), paint(acc if app != "Untitled" else (200, 202, 206), a))
        if app != "Untitled":
            ctext(c, app[0], x + 19 * u, y + 41 * u, "xb", 10 * u, WHITE, a)
        text(c, app, x + 32 * u, y + 41 * u, "uim", 10 * u, (90, 94, 100), a)
        c.drawCircle(x + w - 20 * u, y + 37 * u, 7 * u, paint((222, 224, 228), a))
    if kind == "skel":
        skel(c, x + 12 * u, y + 30 * u, 70 * u, 12 * u, a)
        skel(c, x + 12 * u, y + 56 * u, 110 * u, 20 * u, a)
        for i in range(4):
            skel(c, x + 12 * u, y + (92 + i * 46) * u, w - 24 * u, 38 * u, a, r=8 * u)
        skel(c, x + 12 * u, y + h - 44 * u, w - 24 * u, 26 * u, a, r=13 * u)
        return
    if kind == "today":
        text(c, "Today", x + 12 * u, y + 74 * u, "bold", 20 * u, INK, a)
        text(c, "Seshanba, 23-iyun", x + 12 * u, y + 88 * u, "ui", 8.5 * u, GREY, a)
        for i, (nm, tm) in enumerate((("Intro call", "30 min · 9:30"), ("Design review", "45 min · 11:00"),
                                      ("Coffee chat", "15 min · 14:00"), ("Team sync", "30 min · 16:30"))):
            yy = y + (98 + i * 44) * u
            c.drawRRect(rrect(x + 12 * u, yy, w - 24 * u, 38 * u, 7 * u), paint(lt if app != "Untitled" else (245, 246, 248), a))
            c.drawRRect(rrect(x + 12 * u, yy, 4 * u, 38 * u, 2 * u), paint(acc, a))
            text(c, nm, x + 22 * u, yy + 16 * u, "uisb", 10 * u, INK, a)
            text(c, tm, x + 22 * u, yy + 29 * u, "ui", 8 * u, GREY, a)
        btn = "New event"
    elif kind == "types":
        text(c, "Event types", x + 12 * u, y + 74 * u, "bold", 18 * u, INK, a)
        for i, (nm, tm) in enumerate((("Intro call", "One-on-one · 30 min"), ("Consultation", "One-on-one · 60 min"),
                                      ("Workshop", "Group · 90 min"))):
            yy = y + (92 + i * 62) * u
            c.drawRRect(rrect(x + 12 * u, yy, w - 24 * u, 54 * u, 7 * u), stroke((226, 228, 232), 1.2 * u, a))
            c.drawRRect(rrect(x + 12 * u, yy, 4 * u, 54 * u, 2 * u), paint(acc, a))
            text(c, nm, x + 22 * u, yy + 17 * u, "uisb", 10 * u, INK, a)
            text(c, tm, x + 22 * u, yy + 29 * u, "ui", 8 * u, GREY, a)
            c.drawRRect(rrect(x + 22 * u, yy + 35 * u, 42 * u, 12 * u, 6 * u), stroke((180, 184, 190), 1.0 * u, a))
            text(c, "Copy link", x + 27 * u, yy + 44 * u, "uim", 6.5 * u, (90, 94, 100), a)
        btn = "New event type"
    elif kind == "book":
        text(c, "Book a time", x + 12 * u, y + 74 * u, "bold", 18 * u, INK, a)
        text(c, "Intro call · 30 min", x + 12 * u, y + 88 * u, "ui", 8.5 * u, GREY, a)
        text(c, "June 2026", x + 12 * u, y + 110 * u, "uisb", 10 * u, INK, a)
        for i, dn in enumerate("SMTWTFS"):
            ctext(c, dn, x + (24 + i * 25.5) * u, y + 126 * u, "uim", 7.5 * u, GREY, a)
        for d in range(30):
            col_i, row = (d + 1) % 7, (d + 1) // 7
            cx, cy = x + (24 + col_i * 25.5) * u, y + (142 + row * 19) * u
            if d + 1 == 23:
                c.drawCircle(cx, cy - 3 * u, 8.5 * u, paint(acc, a))
            ctext(c, str(d + 1), cx, cy, "uim", 8 * u, WHITE if d + 1 == 23 else INK, a)
        for i, tm in enumerate(("9:30", "10:00", "10:30")):
            bx = x + (14 + i * 59) * u
            yy = y + 252 * u
            if i == 1:
                c.drawRRect(rrect(bx, yy, 54 * u, 22 * u, 6 * u), paint(acc, a))
            else:
                c.drawRRect(rrect(bx, yy, 54 * u, 22 * u, 6 * u), stroke((200, 204, 210), 1.2 * u, a))
            ctext(c, tm, bx + 27 * u, yy + 15 * u, "uisb", 8.5 * u, WHITE if i == 1 else INK, a)
        btn = "Confirm"
    elif kind == "plans":
        text(c, "Plans", x + 12 * u, y + 74 * u, "bold", 18 * u, INK, a)
        yy = y + 90 * u
        c.drawRRect(rrect(x + 12 * u, yy, w - 24 * u, 190 * u, 9 * u), stroke(acc, 1.6 * u, a))
        text(c, "Pro", x + 24 * u, yy + 24 * u, "bold", 14 * u, INK, a)
        text(c, "Bitta oddiy narx", x + 24 * u, yy + 38 * u, "ui", 8.5 * u, acc, a)
        for i, ln in enumerate(("Cheksiz event turlari", "Eslatmalar", "To‘lovlar", "Kalendar sinxron", "Jamoa sahifasi")):
            check_mark(c, x + 28 * u, yy + (60 + i * 22) * u, 10 * u, acc, a, width=1.5 * u)
            text(c, ln, x + 38 * u, yy + (63 + i * 22) * u, "ui", 8.5 * u, INK, a)
        btn = "Choose Pro"
    elif kind == "billing":
        text(c, "Billing", x + 12 * u, y + 74 * u, "bold", 18 * u, INK, a)
        yy = y + 92 * u
        c.drawRRect(rrect(x + 12 * u, yy, w - 24 * u, 70 * u, 8 * u), paint((245, 246, 248), a))
        text(c, "Pro · $8/oy", x + 22 * u, yy + 22 * u, "uisb", 11 * u, INK, a)
        text(c, "Keyingi toʻlov: 1-iyul", x + 22 * u, yy + 38 * u, "ui", 8 * u, GREY, a)
        for i in range(3):
            skel(c, x + 12 * u, y + (176 + i * 26) * u, (w - 24 * u) * (0.9 - 0.15 * i), 12 * u, a)
        c.drawRRect(rrect(x + 12 * u, y + 262 * u, w - 24 * u, 26 * u, 8 * u), stroke((214, 52, 44), 1.4 * u, a))
        ctext(c, "Bir bosishda bekor qilish", x + w / 2, y + 279 * u, "uisb", 8.5 * u, (214, 52, 44), a)
        btn = None
    elif kind == "recap":
        text(c, "Recaps", x + 12 * u, y + 74 * u, "bold", 18 * u, INK, a)
        yy = y + 88 * u
        c.drawRRect(rrect(x + 12 * u, yy, w - 24 * u, 110 * u, 8 * u), paint((226, 205, 186), a))
        c.drawCircle(x + w / 2, yy + 44 * u, 16 * u, paint((150, 108, 86), a))
        p = skia.Path()
        p.addOval(skia.Rect.MakeXYWH(x + w / 2 - 38 * u, yy + 66 * u, 76 * u, 70 * u))
        c.save()
        c.clipRRect(rrect(x + 12 * u, yy, w - 24 * u, 110 * u, 8 * u), skia.ClipOp.kIntersect, True)
        c.drawPath(p, paint((120, 92, 150), a))
        c.restore()
        for i in range(4):
            skel(c, x + 12 * u, y + (210 + i * 18) * u, (w - 24 * u) * (0.95 - 0.12 * i), 10 * u, a)
        btn = None
    elif kind == "contacts":
        text(c, "Contacts", x + 12 * u, y + 74 * u, "bold", 18 * u, INK, a)
        for i, rgb in enumerate(((236, 196, 160), (180, 210, 240), (210, 190, 230), (190, 225, 200), (240, 210, 180))):
            yy = y + (92 + i * 38) * u
            c.drawCircle(x + 26 * u, yy + 14 * u, 11 * u, paint(rgb, a))
            skel(c, x + 44 * u, yy + 6 * u, 80 * u, 9 * u, a, rgb=(226, 228, 232))
            skel(c, x + 44 * u, yy + 19 * u, 56 * u, 7 * u, a, rgb=(238, 240, 243))
            c.drawRRect(rrect(x + w - 42 * u, yy + 7 * u, 26 * u, 14 * u, 7 * u), paint(acc if i % 2 == 0 else (210, 212, 216), a))
            c.drawCircle(x + w - (22 if i % 2 == 0 else 35) * u, yy + 14 * u, 5 * u, paint(WHITE, a))
        btn = None
    if btn:
        c.drawRRect(rrect(x + 12 * u, y + h - 44 * u, w - 24 * u, 26 * u, 13 * u), paint(acc if app != "Untitled" else INK, a))
        ctext(c, btn, x + w / 2, y + h - 27 * u, "uisb", 9.5 * u, WHITE, a)


def phone(c, x, y, w, h, kind, k_fill=1.0, acc=INK, app="Untitled", a=1.0, bezel=True):
    """a phone (bezel + island + 9:41) whose screen crossfades from a skeleton to the app screen"""
    if a <= 0.003:
        return
    r = w * 0.16
    c.drawRRect(rrect(x, y + 6, w, h, r), blur_paint((0, 0, 0), 0.18 * a, 10))
    c.drawRRect(rrect(x, y, w, h, r), paint((20, 20, 22) if bezel else (214, 218, 224), a))
    bw = 7 * w / 214 if bezel else 1.5
    inner = rrect(x + bw, y + bw, w - 2 * bw, h - 2 * bw, r - bw)
    c.save()
    c.clipRRect(inner, skia.ClipOp.kIntersect, True)
    c.drawRRect(inner, paint(WHITE, a))
    sx, sw = x + bw, w - 2 * bw
    u = sw / 200.0
    if bezel:
        c.drawRRect(rrect(sx + sw / 2 - 26 * u, y + bw + 7 * u, 52 * u, 14 * u, 7 * u), paint((20, 20, 22), a))
    text(c, "9:41", sx + 14 * u, y + bw + 18 * u, "uisb", 9 * u, INK, a)
    if k_fill < 1:
        screen_content(c, sx, y + bw, sw, h - 2 * bw, "skel", acc, app, a * (1 - k_fill))
    if k_fill > 0:
        screen_content(c, sx, y + bw, sw, h - 2 * bw, kind, acc, app, a * k_fill)
    c.restore()


# ---------------------------------------------------------------- takeover 3: flow map, reviews, replica-build
MAP_H = 720.0
MAP_SCR = [("Home", "today", 70, 96), ("Event types", "types", 348, 96), ("Booking page", "book", 626, 96),
           ("Recaps", "recap", 209, 392), ("Contacts", "contacts", 487, 392)]
MAP_PW, MAP_PH = 150.0, 232.0
MAP_LINKS = [((220, 212), (344, 212)), ((498, 212), (622, 212)), ((150, 332), (244, 388)), ((696, 332), (598, 388)),
             ((359, 508), (483, 508))]


def card_map(c, t):
    card_frame(c, 846, MAP_H, t, chrome=False)
    logo(c, "calendly", 62, 52, 40)
    text(c, "calendly.com", 94, 62, "bold", 29, INK)
    k = prog(t, COUNT)
    n1, n2 = int(round(18 * ease_out_cubic(k))), int(round(7 * ease_out_cubic(clamp(k * 1.3))))
    parts = [(str(n1), "bold", ACCENT), (" ta ekran · ", "uim", GREY), (str(n2), "bold", ACCENT), (" ta oqim", "uim", GREY)]
    sizes = {"bold": 30, "uim": 21}
    total = sum(tw(s, kd, sizes[kd]) for s, kd, _ in parts)
    x = 806 - total
    land = 1 + bump(t, COUNT[1], 0.08, 0.22)
    for s, kd, rgb in parts:
        text(c, s, x, 62, kd, sizes[kd] * (land if kd == "bold" else 1.0), rgb)
        x += tw(s, kd, sizes[kd])
    c.drawRect(skia.Rect.MakeXYWH(40, 84, 766, 1.4), paint(HAIR))
    for i, (p0, p1) in enumerate(MAP_LINKS):
        kk = ease_in_out_cubic(prog(t, (LINKS[0] + i * 0.08, LINKS[0] + i * 0.08 + 0.20)))
        arrow(c, p0, p1, kk, ACCENT, 1.0, 3.4, 12)
    for i, (lab, kind, x, y) in enumerate(MAP_SCR):
        if t < SCREENS[i]:
            continue
        s, a = pop_k(t, SCREENS[i], 0.24, 0.6, 1.8)
        scaled(c, x + MAP_PW / 2, y + MAP_PH / 2, s, a,
               lambda x=x, y=y, kind=kind: phone(c, x, y, MAP_PW, MAP_PH, kind, 1.0, CAL_BLUE, "Calendly", bezel=False))
        ctext(c, lab, x + MAP_PW / 2, y + MAP_PH + 32, "uisb", 22, INK, a)
    text(c, "replica/recon.md", 806 - tw("replica/recon.md", "mono", 18), MAP_H - 26, "mono", 18, (130, 134, 140))
    if t >= RECON_OK:
        s, a = pop_k(t, RECON_OK, 0.24, 0.5)
        scaled(c, 160, MAP_H - 34, s, a, lambda: chip(c, 160, MAP_H - 52, "recon.md tayyor", 19, ACCENT, WHITE,
                                                       kind="bold", icon="check"))


REV_H = 820.0
REV_A_H, REV_B_H, REV_C_H = 280.0, 236.0, 232.0
REV_Y = [0.0, 296.0, 548.0]
REV_A = ["Their customer service is absolutely awful, reached", "out to them a few weeks ago explaining that I no",
         "longer had access to a work email that my account"]
G2_TAGS = [("Calendar Integration", "87", True), ("Missing Features", "53", False), ("Calendar Issues", "46", False),
           ("Expensive", "38", False), ("Scheduling Issues", "34", False)]


def hl_line(c, x, base, s, size, t, t0, kind="ui", rgb=REV_RED, dur=0.24):
    sweep_hl(c, x - 3, base - size * 0.95, tw(s, kind, size) + 6, size * 1.3, t, (t0, t0 + dur), rgb=rgb)


def rev_card(c, t, idx):
    h = (REV_A_H, REV_B_H, REV_C_H)[idx]
    url = ("apps.apple.com/us/app/calendly-mobile/id1451094657", "g2.com/products/calendly/reviews",
           "reddit.com/r/micro_saas/comments/1txifhi")[idx]
    card_frame(c, 846, h, t)
    browser_bar(c, 846, url)
    if idx == 0:
        text(c, "Terrible customer service", 40, 104, "bold", 26, INK)
        right_text(c, "05/08/2023", 806, 102, "ui", 19, GREY)
        for i in range(5):
            sp = star_path(52 + i * 26, 128, 10)
            c.drawPath(sp, paint((255, 149, 0)) if i == 0 else stroke((255, 149, 0), 1.8))
        lead = "Their customer service is absolutely awful,"
        hl_line(c, 40, 176, lead, 22, t, REV_HL[0])
        for i, ln in enumerate(REV_A):
            text(c, ln, 40, 176 + i * 33, "ui", 22, (40, 44, 50))
    elif idx == 1:
        x, y = 40, 82
        for i, (lab, n, good) in enumerate(G2_TAGS):
            s = f"{lab} ({n})"
            wd = tw(s, "uim", 21) + 58
            if x + wd > 806:
                x, y = 40, y + 52
            rgb = (24, 150, 120) if good else (230, 90, 40)
            c.drawRRect(rrect(x, y, wd, 40, 20), stroke(lerp_rgb(rgb, WHITE, 0.45), 1.6))
            c.drawRRect(rrect(x + 14, y + 12, 16, 16, 4), paint(rgb))
            text(c, s, x + 40, y + 27, "uim", 21, INK)
            if lab == "Expensive":
                ring(c, t, EXP_RING, (x, y, wd, 40), r=24)
            x += wd + 12
    else:
        c.drawCircle(58, 98, 18, paint((255, 69, 0)))
        c.drawCircle(58, 102, 9, paint(WHITE))
        text(c, "r/micro_saas", 88, 98, "uisb", 20, INK)
        text(c, "5 oy oldin", 88 + tw("r/micro_saas", "uisb", 20) + 12, 98, "ui", 19, GREY)
        lead = "No way im gonna pay calendly $100/year,"
        hl_line(c, 40, 166, lead, 27, t, REV_HL[2], kind="uim")
        text(c, lead + " made", 40, 166, "uim", 27, INK)
        text(c, "an alternative for personal use case", 40, 204, "uim", 27, INK)


def card_rev(c, t):
    for idx in range(3):
        if t < REV_IN[idx]:
            continue
        a, dy = (1.0, 0.0) if idx == 0 else slide_in(t, REV_IN[idx], 60, 0.26)
        c.save()
        c.translate(0, REV_Y[idx] + dy)
        if a < 0.998:
            c.saveLayer(None, skia.Paint(Alphaf=a))
        rev_card(c, t, idx)
        if a < 0.998:
            c.restore()
        c.restore()
    if t >= ISSUES:
        s, a = pop_k(t, ISSUES, 0.24, 0.5)
        scaled(c, 423, REV_H - 18, s, a, lambda: chip(c, 423, REV_H - 40, "3 ta muammo topildi", 21, RED, WHITE,
                                                       kind="bold"))


BLD_H = 690.0
BLD_KINDS = ["today", "types", "book", "plans", "billing"]
BLD_FIX = ["oson bekor qilish", "arzon narx", "ortiqchasiz"]


def card_build(c, t):
    card_frame(c, 846, BLD_H, t, chrome=False)
    text(c, "replica-build", 40, 56, "monob", 25, INK)
    n = sum(1 for s in STEPS if t >= s)
    shown = max(1, n)
    sz = 21 * (1 + bump(t, STEPS[n - 1], 0.12, 0.2)) if n else 21
    parts = [("ekran ", "ui", GREY, 21), (str(shown), "bold", ACCENT, sz * 30 / 21), (" / 18", "ui", GREY, 21)]
    total = sum(tw(s, k, z) for s, k, _, z in parts)
    x = 806 - total
    for s, k, rgb, z in parts:
        text(c, s, x, 56, k, z, rgb)
        x += tw(s, k, z)
    c.drawRRect(rrect(40, 78, 766, 7, 3.5), paint((232, 235, 239)))
    pk = shown / 18 if n else 0.0
    if n:
        pk = lerp((n - 1) / 18, n / 18, ease_out_cubic(clamp((t - STEPS[n - 1]) / 0.2)))
    c.drawRRect(rrect(40, 78, max(7, 766 * pk), 7, 3.5), paint(ACCENT))
    off = 0.0
    for j in range(3, 5):
        if t >= STEPS[j]:
            off += 276 * ease_in_out_cubic(clamp((t - STEPS[j]) / 0.24))
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(12, 96, 834, 590))
    for i, kind in enumerate(BLD_KINDS):
        x = 40 + i * 276 - off
        if x > 846 or x < -240:
            continue
        kf = ease_out_cubic(clamp((t - STEPS[i]) / 0.22))
        phone(c, x, 110, 214, 460, kind, kf, INK, "Untitled")
    c.restore()
    for i, fx in enumerate(BLD_FIX):
        if t >= FIXES[i]:
            s, a = pop_k(t, FIXES[i], 0.24, 0.5)
            cx = 147 + i * 276
            scaled(c, cx, 628, s, a, lambda cx=cx, fx=fx: chip(c, cx, 610, fx, 19, ACCENT, WHITE, kind="bold",
                                                                 icon="check"))


# ---------------------------------------------------------------- split 2: replica-brand, then the App Store card
BRD_H = 620.0
SW0 = [(24, 24, 26), (140, 142, 146), (232, 234, 237), (255, 255, 255)]
SW1 = [BRAND, (28, 28, 30), BRAND_LT, (255, 255, 255)]


def card_brand(c, t):
    card_frame(c, 846, BRD_H, t, chrome=False)
    text(c, "replica-brand", 40, 56, "monob", 25, INK)
    c.drawRect(skia.Rect.MakeXYWH(40, 78, 766, 1.4), paint(HAIR))
    rk = smooth(prog(t, RECOLOR))
    acc = lerp_rgb(INK, BRAND, rk)
    name = "Slotted" if t >= NAME_TYPE[1] else "Untitled"
    phone(c, 40, 100, 230, 494, "book", 1.0, acc, name)
    x0 = 320
    text(c, "Name", x0, 128, "uim", 21, GREY)
    focus = NAME_TYPE[0] - 0.1 <= t
    c.drawRRect(rrect(x0, 142, 486, 66, 12), paint(WHITE))
    c.drawRRect(rrect(x0, 142, 486, 66, 12), stroke(ACCENT if focus and t < RECOLOR[1] else (206, 210, 216), 2.0))
    if t < NAME_TYPE[0]:
        text(c, "Untitled app", x0 + 22, 185, "ui", 27, (160, 164, 170))
        if focus:
            caret(c, x0 + 18, 186, 27, t, ACCENT, on=False)
    else:
        s, typing = typed("Slotted", t, NAME_TYPE)
        text(c, s, x0 + 22, 185, "uisb", 28, INK)
        if t < RECOLOR[1]:
            c.drawRect(skia.Rect.MakeXYWH(x0 + 24 + tw(s, "uisb", 28), 160, 2.6, 32), paint(ACCENT, 1.0 if typing or (t * 2) % 1 < 0.6 else 0))
    text(c, "Palette", x0, 262, "uim", 21, GREY)
    for i in range(4):
        x = x0 + i * 124
        k = clamp((t - SWATCH[i]) / 0.18)
        sx = abs(math.cos(math.pi * k)) if 0 < k < 1 else 1.0
        rgb = SW1[i] if k >= 0.5 else SW0[i]

        def _sw(x=x, rgb=rgb):
            c.drawRRect(rrect(x, 278, 104, 104, 18), paint(rgb))
            c.drawRRect(rrect(x, 278, 104, 104, 18), stroke((214, 218, 224), 1.4))
        c.save()
        c.translate(x + 52, 330)
        c.scale(max(0.02, sx), 1.0)
        c.translate(-(x + 52), -330)
        _sw()
        c.restore()
    text(c, "Logo", x0, 436, "uim", 21, GREY)
    if t < LOGO:
        c.drawRRect(rrect(x0, 452, 118, 118, 22), paint((246, 247, 249)))
        dashed_rr(c, x0, 452, 118, 118, 22, (170, 174, 180), 1.0, 2.4, 9)
    else:
        s, a = pop_k(t, LOGO, 0.26, 0.4, 2.2)
        scaled(c, x0 + 59, 511, s, a, lambda: logo(c, "slotted", x0 + 59, 511, 118))


STR_H = 700.0
STR_PILLS = ["landing sahifa", "App Store", "oʻz domeningizda"]


def card_store(c, t):
    card_frame(c, 846, STR_H, t, chrome=False)
    logo(c, "slotted", 116, 116, 150)
    text(c, "Slotted", 220, 96, "bold", 50, INK)
    text(c, "Uchrashuvlar, ortiqchasiz", 220, 134, "ui", 24, GREY)
    dev = "Siz"
    text(c, dev, 220, 176, "bold", 27, HL_OR)
    ring(c, t, SIZ_RING, (216, 148, tw(dev, "bold", 27) + 8, 36), rgb=HL_OR, r=14)
    c.drawRRect(rrect(690, 70, 116, 52, 26), paint(ACCENT))
    ctext(c, "GET", 748, 105, "bold", 25, WHITE)
    for i, kind in enumerate(("today", "book", "plans")):
        if t < STORE_PHONES[i]:
            continue
        a, dy = slide_in(t, STORE_PHONES[i], 30, 0.26)
        phone(c, 84 + i * 248, 222 + dy, 182, 372, kind, 1.0, BRAND, "Slotted", a)
    ws = [tw(s, "bold", 19) + 28 + 19 * 1.05 for s in STR_PILLS]
    x = 423 - (sum(ws) + 16 * 2) / 2
    for i, s in enumerate(STR_PILLS):
        cx = x + ws[i] / 2
        if t >= STORE_PILLS[i]:
            sk, a = pop_k(t, STORE_PILLS[i], 0.24, 0.5)
            scaled(c, cx, 640, sk, a, lambda cx=cx, s=s: chip(c, cx, 623, s, 19, ACCENT, WHITE, kind="bold", icon="check"))
        x += ws[i] + 16


CARD_H = {"hook": HOOK_H, "subs": SUBS_H, "gh": GH_H, "skl": SKL_H, "eleven": EL_H, "term": TERM_H, "map": MAP_H,
          "rev": REV_H, "build": BLD_H, "brand": BRD_H, "store": STR_H}
CARD_FN = {"hook": card_hook, "subs": card_subs, "gh": card_gh, "skl": card_skl, "eleven": card_eleven, "term": card_term,
           "map": card_map, "rev": card_rev, "build": card_build, "brand": card_brand, "store": card_store}


def draw_card(c, key, t):
    CARD_FN[key](c, t)


# ================================================================ title, captions, full-shot words, DM
def draw_title(c, t):
    words = "Har qanday dasturni".split()
    size = 78.0
    x = 540 - tw(" ".join(words), "bold", size) / 2
    for wd, t_in in zip(words, TITLE_WORDS):
        text(c, wd, x, 300, "bold", size, INK, fade(t, t_in, 0.09))
        x += tw(wd + " ", "bold", size)
    accent_box(c, "nusxalang", 540, 322, 96, t, BOX_GROW, BOX_TEXT)


CAP_SIZE = 74.0
SPLIT_KEYS = {"hook": ["hook"], "sp1": ["term"], "sp2": ["brand", "store"]}
TAKE_KEYS = {"tk1": ["gh", "skl"], "tk2": ["eleven"], "tk3": ["map", "rev", "build"]}
PUSHES = {"tk1": [PUSH_SK], "tk3": [PUSH_REV, PUSH_BLD], "sp2": [PUSH_STORE]}


def key_at(seg, t):
    keys = (TAKE_KEYS if seg[2] == "take" else SPLIT_KEYS)[seg[3]]
    stage = sum(1 for p in PUSHES.get(seg[3], []) if t >= p[0])
    return keys[min(stage, len(keys) - 1)]


def caption_style(seg, t0):
    lay = seg[2]
    if lay == "split":
        return CAP_SPLIT, INK, 0.0, False
    if lay == "white":
        return card_bottom(HOOK_BOX, SUBS_H) + 92, INK, 0.0, False
    if lay == "take":
        h = CARD_H[key_at(seg, t0 + 0.02)] * TAKE_W / 846.0
        return TAKE_CY + h / 2 + 96, WHITE, 0.45, True
    return CAP_FULL, WHITE, 0.65, True


def draw_captions(c, t, seg):
    for ph in PHRASES:
        t0 = ph["words"][0][0] - 1 / FPS
        if not (t0 <= t < ph["end"]) or t0 < seg[0] - 0.02:      # a caption never crosses a cut
            continue
        cy, ink, sh, dark = caption_style(seg, t0)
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
        orange = HL_MODE == "B" or any(w[2] == "oʻzingizniki" for w in ph["words"])
        a_rgb, a_dk = (HL_OR, HL_OR_DK) if orange else (ACCENT, ACCENT_DK)
        for s, kind, sz, ws, i in parts:
            acc = kind == "serif"
            rgb = (a_dk if dark else a_rgb) if acc else ink
            glow = (a_dk, 0.55) if (acc and dark) else None
            draw_word(c, s, x, base, kind, sz, rgb, 1.0, sh, glow, ws - 1 / FPS, t, i in ph["glitch"],
                      halo=0.55 if seg[2] == "full" else 0.0)
            x += tw(s, kind, sz) + tw(" ", "bold", size)


def big_word(c, t, t0, word, base, size, kind="xb"):
    size = min(size, 960 / max(1.0, tw(word, kind, 1.0)))
    k = clamp((t - t0) / 0.13)
    s = lerp(1.15, 1.0, ease_out_cubic(k))
    glow_k = smooth((t - t0) / 0.24)
    wd = tw(word, kind, size)

    def _d():
        text(c, word, 540 - wd / 2, base, kind, size, YEL, smooth(k), sh=0.7, halo=0.6, glow=(YEL, 0.5 * glow_k),
             shader=yellow_shader(base - size * 0.75, base))
    scaled(c, 540, base - size * 0.35, s, 1.0, _d)


def draw_close1(c, t):
    """"umuman" (white serif italic) over "OʻXSHAMAYDI" (yellow, glowing), under the chin"""
    sent = SENTS[3]
    w_um, w_ox = sent[6], sent[7]
    if t >= w_um[0] - 1 / FPS:
        ctext(c, "umuman", 540, 1016, "serif", 96, WHITE, fade(t, w_um[0] - 1 / FPS), sh=0.6, halo=0.5)
    if t >= w_ox[0] - 1 / FPS:
        big_word(c, t, w_ox[0] - 1 / FPS, "OʻXSHAMAYDI", 1150, 124)


def draw_cta(c, t):
    if t >= KOMMENT:
        a = fade(t, KOMMENT)
        sh = skia.GradientShader.MakeLinear([skia.Point(0, 975), skia.Point(0, 1045)], [col(WHITE), col((206, 208, 214))])
        ctext(c, "kommentga", 540, 1043, "serif", 96, WHITE, a, sh=0.65, shader=sh, halo=0.5)
    if t >= PLUS - 0.02:
        draw_plus(c, t, PLUS - 0.02, 1280)


def draw_plus(c, t, t0, base, size=300.0):
    """the comment keyword: a bare yellow glowing "+" (reel2: the user dropped the quotes), 1.15 -> 1"""
    k = clamp((t - t0) / 0.13)
    s = lerp(1.15, 1.0, ease_out_cubic(k))
    glow_k = smooth((t - t0) / 0.24)
    parts = [("+", size, base)]
    gap = 0.0
    total = sum(tw(p, "xb", z) for p, z, _ in parts) + 2 * gap
    x = 540 - total / 2

    def _d():
        xx = x
        for p, z, b in parts:
            text(c, p, xx, b, "xb", z, YEL, smooth(k), sh=0.7, halo=0.6, glow=(YEL, 0.5 * glow_k),
                 shader=yellow_shader(base - size * 0.62, base))
            xx += tw(p, "xb", z) + gap
    scaled(c, 540, base - size * 0.3, s, 1.0, _d)


def ig_glyph(c, cx, cy, s):
    g = skia.GradientShader.MakeLinear([skia.Point(cx - s / 2, cy + s / 2), skia.Point(cx + s / 2, cy - s / 2)],
                                       [col((254, 218, 117)), col((250, 126, 30)), col((214, 41, 118)),
                                        col((150, 47, 191))])
    c.drawRRect(rrect(cx - s / 2, cy - s / 2, s, s, s * 0.28), skia.Paint(AntiAlias=True, Shader=g))
    c.drawRRect(rrect(cx - s * 0.30, cy - s * 0.30, s * 0.6, s * 0.6, s * 0.17), stroke(WHITE, s * 0.075))
    c.drawCircle(cx, cy, s * 0.14, stroke(WHITE, s * 0.075))
    c.drawCircle(cx + s * 0.18, cy - s * 0.18, s * 0.04, paint(WHITE))


def draw_dm(c, t):
    """reel2's payoff: an iOS-style Instagram DM from him drops in on top (y 196, 840 wide) on "joʻnatib" """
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
    text(c, "xondamir.ai", tx, y + 50, "uisb", 26, INK)
    right_text(c, "hozir", x + w - 28, y + 48, "ui", 20, GREY)
    msg0 = "Mana skill: "
    link = "github.com/Jakeschincariol/replica-skill"
    sz = 23
    while tw(msg0 + link, "ui", sz) > w - 150:
        sz -= 0.5
    text(c, msg0, tx, y + 88, "ui", sz, (40, 44, 50))
    lx = tx + tw(msg0, "ui", sz)
    sweep_hl(c, lx - 4, y + 88 - sz * 0.86, tw(link, "ui", sz) + 8, sz * 1.14, t, DM_LINK, rgb=SEL)
    text(c, link, lx, y + 88, "ui", sz, (0, 100, 210))
    text(c, "Instagram · Direct", tx, y + 120, "ui", 19, GREY)
    c.restore()


# ================================================================ scenes
def push_stage(t, name):
    pushes = PUSHES.get(name, [])
    stage = sum(1 for p in pushes if t >= p[0])
    k = ease_in_out_cubic(prog(t, pushes[stage - 1])) if stage > 0 else 1.0
    return stage, k


def draw_pushed(c, t, seg, keys, box_of):
    """the segment's card(s); a push slides the old card out left and the new one in from the right as one strip.
    returns (x, y, w, h) of the card on screen (for the takeover backdrop)"""
    stage, k = push_stage(t, seg[3])

    def at(idx, dx, first):
        key = keys[idx]
        box = box_of(key)
        a, sc = card_in(t, seg[0] + (HOOK_IN if key == "hook" else 0.0)) if first else (1.0, 1.0)
        place(c, box, CARD_H[key], lambda cc: draw_card(cc, key, t), a=a, scale=sc, dx=dx)
        return box[0], box[1], box[2], CARD_H[key] * box[2] / 846.0

    if stage > 0 and k < 1.0:
        b_old = at(stage - 1, -k * (W + 60), stage - 1 == 0)
        b_new = at(stage, (1 - k) * (W + 60), False)
        return b_new if k > 0.5 else b_old
    return at(stage, 0.0, stage == 0)


def take_box(key):
    h = CARD_H[key] * TAKE_W / 846.0
    return TAKE_X, TAKE_CY - h / 2, TAKE_W


def draw_split(c, t, seg, vid, frame, fi):
    c.drawImage(plate(), 0, 0)
    draw_window(c, vid, frame, fi)
    if seg[3] == "hook":
        draw_title(c, t)
        draw_pushed(c, t, seg, ["hook"], lambda k: HOOK_BOX)
    else:
        draw_pushed(c, t, seg, SPLIT_KEYS[seg[3]], lambda k: SPLIT_BOX)
    draw_captions(c, t, seg)


def draw_white(c, t, seg):
    c.clear(col(CHAPTER_BG))
    draw_title(c, t)
    a, sc = card_in(t, seg[0] + 0.02)
    place(c, HOOK_BOX, SUBS_H, lambda cc: card_subs(cc, t), a=a, scale=sc)
    draw_captions(c, t, seg)


def draw_take(c, t, seg):
    layer = skia.Surface(W, H)
    lc = layer.getCanvas()
    lc.clear(skia.ColorTRANSPARENT)
    box = draw_pushed(lc, t, seg, TAKE_KEYS[seg[3]], take_box)
    img = layer.makeImageSnapshot()
    backdrop(c, img, box)
    c.drawImage(img, 0, 0)
    draw_captions(c, t, seg)


def draw_full_scene(c, t, seg, vid):
    draw_full(c, vid)
    draw_captions(c, t, seg)
    if seg[3] == "cu1":
        draw_close1(c, t)
    else:
        draw_cta(c, t)
        draw_dm(c, t)


def compose(vid, frame, fi, t, out):
    surf = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType)   # N32 is BGRA on Windows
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


MOVES = [(*PUSH_SK, 12), (*PUSH_REV, 12), (*PUSH_BLD, 12), (*PUSH_STORE, 12), (*DM_IN, 8),
         (*ARROWS_IN, 4), (*ARROWS_OUT, 4), (*BADGE_ROLL, 6), (*COUNT, 4), (TOTAL_ZERO, TOTAL_ZERO + 0.16, 5),
         (REV_IN[1], REV_IN[1] + 0.26, 6), (REV_IN[2], REV_IN[2] + 0.26, 6), (*LINKS, 4),
         (STEPS[3], STEPS[3] + 0.26, 8), (STEPS[4], STEPS[4] + 0.26, 8), (*RECOLOR, 4),
         _pop(CC_PILL, 6), _pop(STAR, 4, 0.3), _pop(BADGE_PULSE, 4), _pop(RECON_OK), _pop(ISSUES), _pop(LOGO),
         _pop(SIZ_RING, 4, 0.2), _pop(PLUS - 0.02, 4, 0.14), _pop(11.98, 4, 0.14), _pop(APP_CHIP, 4)] + \
        [_pop(t0, 4, 0.24) for t0 in APPS + ZEROS + CHIPS + SCREENS + FIXES + STORE_PILLS + PRICES] + \
        [(t0, t0 + 0.26, 5) for t0 in STORE_PHONES] + [(s, s + 0.18, 4) for s in SWATCH] + \
        [(s, s + ROLL_DUR, 4) for s in ROLL]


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


# ---------------------------------------------------------------- io (the 4K source is scaled to 1080x1920 on decode)
VF = f"scale={W}:{H}:flags=lanczos:in_color_matrix=bt709:in_range=tv,format=rgba"


def decode_cmd():
    return [FFMPEG, "-v", "error", "-i", SRC, "-vf", VF, "-f", "rawvideo", "-pix_fmt", "rgba", "-"]


def grab(fi):
    """frame fi: a coarse -ss 1 s early, then select the frame whose original pts (kept by -copyts) is within half a
    frame of fi / FPS. A plain -ss (fi - 0.5) / FPS sometimes kept the frame before (reel5 found it, 2026-11-03)"""
    ts = max(0.0, fi / FPS - 1.0)
    lo, hi = (fi - 0.5) / FPS, (fi + 0.5) / FPS
    raw = subprocess.run([FFMPEG, "-v", "error", "-ss", f"{ts:.5f}", "-copyts", "-i", SRC, "-frames:v", "1",
                          "-vf", f"select='between(t,{lo:.5f},{hi:.5f})',{VF}", "-fps_mode", "passthrough",
                          "-f", "rawvideo", "-pix_fmt", "rgba", "-"], capture_output=True, check=True).stdout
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


def full(out_path, f0=0, f1=NFRAMES):
    """render frames f0..f1-1 (a chunk when run in parallel; join the chunks with the concat demuxer, -c copy).
    The chunk is cut with trim=start_frame (exact): -ss (f0 - 0.5) / FPS landed one frame early on 2 of 5 chunks"""
    trim = f"trim=start_frame={f0}:end_frame={f1},setpts=PTS-STARTPTS," if (f0 > 0 or f1 < NFRAMES) else ""
    dec = subprocess.Popen([FFMPEG, "-v", "error", "-i", SRC, "-vf", trim + VF,
                            "-f", "rawvideo", "-pix_fmt", "rgba", "-"], stdout=subprocess.PIPE, bufsize=W * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
         "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    out = np.zeros((H, W, 4), np.uint8)
    i = f0
    while True:
        raw = dec.stdout.read(W * H * 4)
        if len(raw) < W * H * 4 or i >= f1:
            break
        frame = np.frombuffer(raw, np.uint8).reshape(H, W, 4)
        enc.stdin.write(render_frame(frame, i / FPS, out, i).tobytes())
        i += 1
        if i % 90 == 0:
            print(f"  frame {i}  t={i / FPS:.2f}", flush=True)
    enc.stdin.close()
    enc.wait()
    dec.wait()
    print("frames", f0, "..", i, "->", out_path)


if __name__ == "__main__":
    os.makedirs(f"{SP}/prev", exist_ok=True)
    cmd = sys.argv[1]
    if cmd == "preview":
        args = sys.argv[2:]
        name = "sheet"
        if args and not args[0].replace(".", "").isdigit():
            name, args = args[0], args[1:]
        preview([float(x) for x in args], name=name)
    elif cmd == "still":
        fi = min(int(round(float(sys.argv[2]) * FPS)), NFRAMES - 1)
        fr = grab(fi)
        out = render_frame(fr, fi / FPS, np.zeros_like(fr), fi)
        Image.fromarray(out[..., :3]).save(f"{SP}/prev/still_{fi / FPS:.2f}.png")
        print(f"{SP}/prev/still_{fi / FPS:.2f}.png")
    elif cmd == "full":
        full(sys.argv[2], *[int(x) for x in sys.argv[3:5]])
