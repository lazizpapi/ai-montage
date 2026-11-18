"""reel3 montage (sources/REELS/3.mp4, 46.27 s, 1080x1920 29.97 fps): "which Claude model to use when".

"Claudeda qachon qaysi modelni ishlatishni bilmayotgan boʻlsangiz, mana bu video siz uchun. Videoni yoʻqotib
 qoʻymaslik uchun buni saqlab qoʻying. Sonnet modeli har kuni ishlatadigan kundalik modelimiz, … juda ham tez va
 umumiy mavzularda yaxshi javob bera oladi. Oddiy savollarmi yoki … bagni tekshirish kerakmi, bu model juda ham zoʻr
 eplaydi. Lekin qachonki Claude bilan ishimiz sal jiddiyroq boʻlsa, Opus modelini ishlatishni tavsiya qilaman. …
 bag, errorlarni topishda yoki … qiyin masala yoki dizaynlarni yaratishda ishlataman. Keyingisi esa bu Fable, …
 eng kuchli va eng qimmat boʻlgan sunʼiy intellekt modeli. … katta-katta proyektlarni arxitekturasini … Men oʻzim
 esa har doim plan tuzayotganda Fabledan foydalanaman. Claude uchun shunaqa qiziq videolar uchun menga obuna boʻlib
 qoʻying."

Third reel in the REELS style (files/REELS_reference_learnings.md, kit from _work/reel1). Accent = Claude orange
(the product's colour). One model card (Claude logo, serif name + version, role, Tezlik / Kuch / Narx meters) runs
through the three chapters; the hook rebuilds the claude.ai model picker; the save beat and the CTA use the wizard
critter (emojis/claude-mascot3.png) and its wand; the CTA is an Instagram follow chip (@xondamir.ai).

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
SRC = f"{ROOT}/sources/REELS/3.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1080, 1920
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 1387
END = NFRAMES / FPS


def cut(t_word):
    """layout cuts land 2 frames before the clause's first word"""
    return round((t_word - 2 / FPS) * FPS) / FPS


# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
C_SAVE = cut(4.32)       # "Videoni"              hard cut to his full video, dressed as a Reel
C_CH1 = cut(6.52)        # "Sonnet modeli"        white chapter 1
C_TK1 = cut(7.54)        # "ishlatadigan"         takeover: the Sonnet card glides up, the week row opens
C_SP1 = cut(9.20)        # "bu model juda ham tez" split: chat streams fast, topic chips
C_TK2 = cut(12.60)       # "Oddiy savollarmi"     takeover: simple chat -> push -> buggy code
C_CU1 = cut(16.36)       # "bu model juda ham zoʻr eplaydi"  his full shot
C_SP2 = cut(18.07)       # "Lekin qachonki"       split: difficulty gauge
C_CH2 = cut(20.67)       # "Opus modelini"        white chapter 2 (+ Tavsiya stamp)
C_TK3 = cut(22.47)       # "Bu modelni"           takeover: Opus card -> errors -> thinking -> design
C_CH3 = cut(28.65)       # "Keyingisi esa bu Fable"  white chapter 3
C_TK4 = cut(30.07)       # "bugungi kundagi"      takeover: Fable card -> leaderboard
C_SP3 = cut(33.77)       # "Qachonki siz"         split: big project -> architecture
C_SP4 = cut(39.83)       # "Men oʻzim"            split (push): Claude Code plan mode
C_CTA = cut(43.33)       # "Claude uchun"         his full shot: Instagram follow + wizard

SEGS = [(0.0, C_SAVE, "split", "hook"), (C_SAVE, C_CH1, "full", "save"), (C_CH1, C_TK1, "white", "ch1"), (C_TK1, C_SP1, "take", "tk1"),
        (C_SP1, C_TK2, "split", "sp1"), (C_TK2, C_CU1, "take", "tk2"), (C_CU1, C_SP2, "full", "cu1"),
        (C_SP2, C_CH2, "split", "sp2"), (C_CH2, C_TK3, "white", "ch2"), (C_TK3, C_CH3, "take", "tk3"),
        (C_CH3, C_TK4, "white", "ch3"), (C_TK4, C_SP3, "take", "tk4"), (C_SP3, C_SP4, "split", "sp3"),
        (C_SP4, C_CTA, "split", "sp4"), (C_CTA, END + 1, "full", "cta")]

# hook: Claudeda 0.06 · qachon 0.58 · qaysi 1.02 · modelni 1.32 · ishlatishni 1.66 · bilmayotgan 2.10 ·
#   boʻlsangiz 2.58 · mana 3.04 · bu 3.24 · video 3.40 · siz 3.70 · uchun 3.90
TITLE_WORDS = [0.03, 0.10, 0.17]
BOX_GROW = (0.12, 0.29)
BOX_TEXT = (0.27, 0.45)
PICK_IN = 0.08                           # the claude.ai composer fades in under the title (reference split hook)
MENU_OPEN = (0.30, 0.50)                 # the model menu opens above it
HOPS = [(0.54, 2), (0.98, 0), (1.28, 1), (1.62, 2), (2.06, 0)]   # can't decide: Sonnet, Fable, Opus, Sonnet, Fable
CUR_SHOW = 0.44
QMARK = 2.10                             # "bilmayotgan": a "?" pops by the cursor
MENU_CLOSE = (3.02, 3.20)                # "mana"
ASK_TYPE = (3.06, 3.86)                  # "mana bu video siz uchun": the composer types the viewer's question
SEND = 3.98
REELS_IN = (C_SAVE, C_SAVE + 0.26)       # hard cut to his own video, which becomes a Reel
# save: Videoni 4.32 · yoʻqotib 4.60 · qoʻymaslik 4.90 · uchun 5.32 · buni 5.56 · saqlab 5.78 · qoʻying 6.14
WIZ_IN = (4.58, 4.94)                    # the wizard rises from below the frame beside the action column
WAND = 5.48                              # wind-up
SPARK = (5.58, 5.78)                     # a pixel spark flies from the wand to 🔖
SAVE_CLICK = 5.78                        # "saqlab": the bookmark fills
TOAST = 6.12                             # "qoʻying"
# chapter 1: Sonnet 6.52 · modeli 6.86 · har 7.18 · kuni 7.38
# take 1: ishlatadigan 7.54 · kundalik 8.16 · modelimiz 8.62
WEEK = (7.60, 7.86)                      # the card grows a week row
DAYS = [7.86 + 0.06 * i for i in range(7)]
WEEK_OK = 8.30                           # "kundalik": "7/7 kun"
# split 1: tez 10.02 · umumiy 10.54 · mavzularda 10.86 · yaxshi 11.42 · javob 11.72
ANSWER = (10.00, 10.34)                  # "tez": the answer streams in at once
TOPICS = [10.84 + 0.07 * i for i in range(6)]
TOPIC_OK = [11.40 + 0.06 * i for i in range(6)]
# take 2: Oddiy 12.60 · savollarmi 12.88 · yoki 13.52 · ilovadagi 14.52 · bagni 15.14 · tekshirish 15.50 · kerakmi 15.90
Q1_TYPE = (12.62, 13.08)
A1 = 13.14
PUSH_CODE = (13.48, 13.80)
BUG = 15.12
SCAN = (15.48, 15.88)
FIXED = 15.92
# full: bu 16.36 · model 16.52 · juda 16.86 · ham 17.07 · zoʻr 17.25 · eplaydi 17.52
# split 2: Lekin 18.07 · Claude 18.77 · ishimiz 19.19 · sal 19.53 · jiddiyroq 19.79 · boʻlsa 20.15
TASK_TYPE = (19.17, 19.64)
NEEDLE = 19.77
SONNET_OFF = 20.13
OPUS_Q = 20.32
# chapter 2: Opus 20.67 · tavsiya 21.81 · qilaman 22.11
STAMP = 21.80
# take 3: Bu 22.47 · bag 23.49 · errorlarni 23.87 · topishda 24.37 · qanaqadir 25.13 · qiyin 25.89 · masala 26.23 ·
#   yoki 26.73 · dizaynlarni 26.99 · yaratishda 27.59 · ishlataman 28.15
PUSH_ERR = (22.92, 23.24)
ERR_ROWS = [23.85, 23.97, 24.09]
ERR_FOUND = [24.35, 24.45, 24.55]
ERR_PILL = 24.70
PUSH_THINK = (25.06, 25.38)
STEPS = [25.90, 26.06, 26.22]
THINK_DONE = 26.36
PUSH_DES = (26.64, 26.96)
FILL = [26.98, 27.10, 27.22, 27.34, 27.46, 27.58, 27.66, 27.74]
DES_OK = 28.13
# chapter 3: Keyingisi 28.65 · Fable 29.53
# take 4: bugungi 30.07 · eng 30.97 · kuchli 31.21 · qimmat 32.17 · sunʼiy 32.77 · modeli 33.33
PUSH_LB = (30.30, 30.62)
BARS_GROW = [31.16, 31.24, 31.32]
NO1 = 31.70
PRICE = [32.13, 32.21, 32.29]
FABLE_RING = 33.30
# split 3: katta-katta 34.39 · proyektlarni 34.89 · arxitekturasini 35.57 · tuzmoqchi 36.45 · modeldan 37.91 ·
#   maslahat 38.97
FILES = (34.37, 35.40)
ARCH = (35.52, 35.92)
BOXES = [35.62, 35.72, 35.82, 35.92, 36.02]
LINKS = (36.43, 36.95)
FABLE_TAG = 37.89
TAVSIYA = 38.95
# split 4: Men 39.83 · oʻzim 40.07 · har 40.89 · plan 41.33 · tuzayotganda 41.55 · Fabledan 42.21
PUSH_PLAN = (C_SP4, C_SP4 + 0.32)
PROMPT_TYPE = (40.02, 40.70)
PLAN_MODE = 41.31
PLAN_ITEMS = [41.55, 41.76, 41.97]
MODEL_RING = 42.19
# CTA: Claude 43.33 · qiziq 44.19 · videolar 44.45 · menga 45.13 · obuna 45.43 · boʻlib 45.69 · qoʻying 45.93
IG_IN = (43.34, 43.66)
WIZ2_IN = (44.36, 44.62)                 # the wizard pops in on the wall right of his head
MENGA = 45.11
ZAP = (45.22, 45.41)
FOLLOW = 45.41                           # "obuna": the button flips to "Obunadasiz"

# sounds: (time, kind, peak dB, pan); the voice peaks at about -1.5 dB. Dense like the reference (reels only).
SFX = [  # 43 in 46 s (reel1: 36 in 45 s)
    (0.02, "whoosh", -27, 0.0), *[(h, "tick", -31, 0.0) for h, _ in HOPS[::2]], (QMARK, "pop", -28, 0.2),
    (C_SAVE, "whoosh", -27, 0.0), (WIZ_IN[1] - 0.06, "pop", -27, 0.45), (SPARK[0], "sweep", -30, 0.5),
    (SAVE_CLICK, "click", -25, 0.6),
    (C_CH1, "whoosh", -26, 0.0), (C_TK1, "whoosh", -27, 0.0), (DAYS[0], "ticks", -31, 0.0),
    (C_SP1, "whoosh", -27, 0.0), (ANSWER[0], "typing", -31, 0.0), (TOPIC_OK[0], "ticks", -31, 0.0),
    (C_TK2, "whoosh", -27, 0.0), (Q1_TYPE[0], "typing", -31, 0.0), (PUSH_CODE[0], "whoosh", -28, 0.0),
    (BUG, "error", -29, 0.0), (FIXED, "ding", -28, 0.0),
    (17.25, "pop", -27, 0.0),
    (C_SP2, "whoosh", -27, 0.0), (NEEDLE + 0.14, "thump", -26, 0.0),
    (C_CH2, "whoosh", -26, 0.0), (STAMP, "clunk", -25, 0.3),
    (C_TK3, "whoosh", -27, 0.0), (PUSH_ERR[0], "whoosh", -28, 0.0), (ERR_ROWS[0], "error", -30, 0.0),
    (ERR_PILL, "ding", -28, 0.0), (PUSH_THINK[0], "whoosh", -28, 0.0), (PUSH_DES[0], "whoosh", -28, 0.0),
    (DES_OK, "ding", -28, 0.0),
    (C_CH3, "whoosh", -26, 0.0), (C_TK4, "whoosh", -27, 0.0), (PUSH_LB[0], "whoosh", -28, 0.0),
    (PRICE[2], "kaching", -27, 0.3),
    (C_SP3, "whoosh", -27, 0.0), (BOXES[0], "pop", -29, 0.0), (FABLE_TAG, "clunk", -26, -0.2),
    (PUSH_PLAN[0], "whoosh", -28, 0.0), (PROMPT_TYPE[0], "typing", -31, 0.0), (MODEL_RING, "pop", -28, 0.3),
    (C_CTA, "whoosh", -27, 0.0), (WIZ2_IN[1] - 0.06, "pop", -27, -0.4), (ZAP[0], "sweep", -30, -0.2),
    (FOLLOW, "click", -25, 0.0)]

# ---------------------------------------------------------------- look
WHITE = (255, 255, 255)
INK = (20, 20, 19)                # Claude's ink #141413
GREY = (115, 112, 104)            # warm grey for the Claude UIs
LIGHT_GREY = (234, 231, 224)
CREAM = (250, 249, 245)           # claude.ai paper #FAF9F5
CREAM_2 = (240, 237, 229)
HAIR = (224, 220, 211)
ACCENT = (217, 119, 87)           # Claude orange #D97757: the product's colour runs the reel
ACCENT_DK = (240, 150, 118)       # the same orange lifted for dark surfaces
BEAM = (255, 205, 178)
SEL = (248, 218, 200)             # text selection
GREEN = (52, 168, 83)
RED = (224, 62, 52)
RED_DK = (255, 110, 100)
IG_BLUE = (0, 149, 246)
TEAL = (86, 182, 170)             # Claude Code's plan-mode line
CLAUDE_OR = ACCENT
TERM_BG = (21, 20, 19)
TERM_ROW = (33, 31, 29)
TERM_TXT = (236, 233, 227)
TERM_DIM = (146, 141, 132)
CHAPTER_BG = (253, 253, 252)
YEL_TOP, YEL = (255, 253, 223), (252, 237, 81)
PIX_YEL = (250, 200, 64)          # the wand's sparkle yellow (sampled from the sprite)

SPLIT_BOX = (117.0, 240.0, 846.0)          # x, top, width (heights come from each card)
HOOK_BOX = (138.0, 480.0, 804.0)           # hook (split): the claude.ai picker under the title, y 480-946
CH_SHIFT = 270.0                           # the chapter block is centred
CH_BOX = (117.0, 525.0 + CH_SHIFT, 846.0)
TAKE_CY = 900.0                            # takeover cards are centred on this line; the caption goes under
TAKE_X, TAKE_W = 90.0, 900.0
WIN = (78.0, 1300.0, 924.0)                # the rounded window his footage sits in (runs off the bottom)
WIN_R = 60.0
CAP_SPLIT = 1045.0

S_SPLIT = 1.0                              # his footage 1:1 (standing rule)
RAW_EDGE = 500.0                           # source row on the window's top edge (just above the brows)
OX_SPLIT = 540 - 561 * S_SPLIT             # reel3 head centre median x 561 (head.json)
OY_SPLIT = WIN[1] - RAW_EDGE * S_SPLIT
CAP_FULL = 1000.0                          # captions on his full video sit below the neck

MATTE_ROWS = 720

# per sentence: (n_words, accent word indices[, glitch word indices]); "SPECIAL" words are drawn by their own scene
PHRASE_PLAN = [
    [(2, [1]), (2, [1]), (1, []), (2, [], [0]), (3, [2]), (2, [0])],
    [(1, []), (2, [], [0]), (2, []), (2, [0])],
    [(4, [0]), (1, []), (2, [0]), (2, []), (3, [2]), (2, [1]), (1, []), (2, [0]), (2, [])],
    [(2, [0]), (2, []), (2, [1]), (1, [0], [0]), (2, [0]), (2, []), ("SPECIAL", 4)],
    [(2, [], [0]), (2, [0]), (1, []), (2, [1]), (1, []), (2, [0]), (1, []), (2, [0])],
    [(2, []), (1, []), (2, [1], [0]), (1, []), (2, []), (2, [1]), (1, []), (2, [1]), (1, []), (1, [])],
    [(2, []), (2, [1]), (2, []), (2, [1]), (3, [2]), (1, []), (2, []), (1, [])],
    [(2, []), (1, [0]), (1, []), (1, [0]), (2, []), (2, []), (1, []), (1, []), (2, [0])],
    [(2, []), (1, []), (3, [2]), (1, []), (1, [0]), (1, [])],
    [(2, [0]), (2, [1]), (2, []), ("SPECIAL", 4)],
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



# ================================================================ reel3 cards (base units, 846 wide)
def star_path(cx, cy, r, k=0.45):
    p = skia.Path()
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * k
        x, y = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
        p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
    p.close()
    return p


def chevron(c, cx, cy, s, rgb, a=1.0, w=2.6):
    p = skia.Path()
    p.moveTo(cx - s, cy - s * 0.5)
    p.lineTo(cx, cy + s * 0.5)
    p.lineTo(cx + s, cy - s * 0.5)
    c.drawPath(p, stroke(rgb, w, a, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))


def bolt(c, cx, cy, s, rgb, a=1.0):
    p = skia.Path()
    for i, (u, v) in enumerate([(0.12, -0.5), (-0.32, 0.08), (-0.02, 0.08), (-0.14, 0.5), (0.32, -0.1), (0.02, -0.1)]):
        p.moveTo(cx + u * s, cy + v * s) if i == 0 else p.lineTo(cx + u * s, cy + v * s)
    p.close()
    c.drawPath(p, paint(rgb, a))


def model_chip(c, s, x, y, h=40, a=1.0, hl=False):
    """claude.ai's model switch: 'Sonnet 5.5 ⌄' (right-aligned at x)"""
    w = tw(s, "uim", 21) + 52
    if hl:
        c.drawRRect(rrect(x - w, y, w, h, 10), paint(CREAM_2, a))
    text(c, s, x - w + 14, y + h / 2 + 7.5, "uim", 21, (70, 66, 60), a)
    chevron(c, x - 20, y + h / 2, 6, (110, 106, 98), a, 2.2)
    return w


def user_bubble(c, s, y, a=1.0, right=806, size=26):
    w = tw(s, "ui", size) + 48
    c.drawRRect(rrect(right - w, y, w, size * 2.45, size * 0.9), paint(CREAM_2, a))
    text(c, s, right - w + 24, y + size * 1.62, "ui", size, INK, a)


def claude_mark(c, cx, cy, r, t=None, spin=False, a=1.0):
    """Claude's orange spark (the logo image), optionally turning while it works"""
    if spin and t is not None:
        c.save()
        c.translate(cx, cy)
        c.rotate((t * 160) % 360)
        c.translate(-cx, -cy)
    draw_img(c, "claude", cx, cy, 2 * r, a)
    if spin and t is not None:
        c.restore()


# ---------------------------------------------------------------- hook: the claude.ai model picker
MENU = [("Fable 5.1", "Eng kuchli model"), ("Opus 5.5", "Murakkab vazifalar uchun"),
        ("Sonnet 5.5", "Har kunlik ishlar uchun")]
ROW0, ROW_STEP = 16.0, 92.0
MENU_HH = ROW0 * 2 + ROW_STEP * 3 - 8      # 300
COMP_Y, COMP_H = MENU_HH + 16, 170.0       # the composer sits under the menu's slot
PICK_H = COMP_Y + COMP_H                   # 486
ASK = "Qaysi modelni qachon ishlataman?"


def hop_row(t):
    """the hovered menu row as a float (eases between rows)"""
    r = None
    for i, (t0, row) in enumerate(HOPS):
        if t >= t0:
            prev = HOPS[i - 1][1] if i > 0 else row
            k = ease_out_cubic((t - t0) / 0.14)
            r = lerp(prev, row, k)
    return r


def card_picker(c, t):
    # the composer (claude.ai's input box)
    y0 = COMP_Y
    c.drawRRect(rrect(0, y0 + 10, 846, COMP_H, 28), blur_paint((0, 0, 0), 0.20, 22))
    c.drawRRect(rrect(0, y0, 846, COMP_H, 28), paint(CREAM))
    c.drawRRect(rrect(0, y0, 846, COMP_H, 28), stroke(HAIR, 1.6))
    if t < ASK_TYPE[0]:
        text(c, "Qanday yordam bera olaman?", 34, y0 + 60, "ui", 31, (150, 146, 138))
    else:
        s, typing = typed(ASK, t, ASK_TYPE)
        text(c, s, 34, y0 + 60, "ui", 31, INK)
        if t < SEND:
            caret(c, 34 + tw(s, "ui", 31) - 4, y0 + 60, 31, t, INK, on=typing)
    by = y0 + 122
    c.drawCircle(56, by, 23, stroke((200, 195, 185), 2.0))
    c.drawLine(56, by - 10, 56, by + 10, stroke((120, 116, 108), 2.6, StrokeCap=skia.Paint.kRound_Cap))
    c.drawLine(46, by, 66, by, stroke((120, 116, 108), 2.6, StrokeCap=skia.Paint.kRound_Cap))
    menu_k = ease_out_cubic(prog(t, MENU_OPEN)) * (1 - smooth(prog(t, MENU_CLOSE)))
    model_chip(c, "Opus 5.5", 724, by - 23, 46, hl=menu_k > 0.05)
    ready = t >= ASK_TYPE[0]
    sk = 1.0 - bump(t, SEND, 0.14, 0.22)
    scaled(c, 777, by, sk, 1.0, lambda: c.drawRRect(rrect(746, by - 31, 62, 62, 16),
                                                     paint(ACCENT if ready else (232, 196, 180))))
    pen = stroke(WHITE, 3.6, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    c.drawLine(777, by + 13, 777, by - 13, pen)
    p = skia.Path()
    p.moveTo(766, by - 2)
    p.lineTo(777, by - 13)
    p.lineTo(788, by - 2)
    c.drawPath(p, pen)
    if t >= SEND:
        rk = clamp((t - SEND) / 0.32)
        c.drawRRect(rrect(746 - 14 * rk, by - 31 - 14 * rk, 62 + 28 * rk, 62 + 28 * rk, 16 + 10 * rk),
                    stroke(ACCENT, 3 * (1 - rk), 1 - rk))
    if menu_k <= 0.003:
        return
    # the model menu (opens upward from the model chip)
    mh = MENU_HH
    c.save()
    c.translate(600, y0 - 16)
    c.scale(lerp(0.92, 1.0, menu_k), lerp(0.80, 1.0, menu_k))
    c.translate(-600, -(y0 - 16))
    c.saveLayer(None, skia.Paint(Alphaf=smooth(menu_k)))
    top = y0 - 16 - mh
    c.drawRRect(rrect(0, top + 12, 846, mh, 22), blur_paint((0, 0, 0), 0.22, 24))
    c.drawRRect(rrect(0, top, 846, mh, 22), paint(WHITE))
    c.drawRRect(rrect(0, top, 846, mh, 22), stroke(HAIR, 1.4))
    hr = hop_row(t)
    if hr is not None:
        c.drawRRect(rrect(12, top + ROW0 + hr * ROW_STEP - 4, 822, ROW_STEP - 8, 14), paint(CREAM_2))
    for i, (name, desc) in enumerate(MENU):
        ry = top + ROW0 + i * ROW_STEP
        text(c, name, 36, ry + 39, "uisb", 30, INK)
        text(c, desc, 36, ry + 70, "ui", 22, GREY)
        if i == 1:
            check_mark(c, 792, ry + 40, 30, ACCENT, width=3.6)
    c.restore()
    c.restore()


def picker_point(row):
    """frame position of the cursor tip hovering a menu row"""
    s = HOOK_BOX[2] / 846.0
    top = COMP_Y - 16 - MENU_HH
    bx, by = 560.0, top + ROW0 + row * ROW_STEP + 46
    return HOOK_BOX[0] + bx * s, HOOK_BOX[1] + by * s


def hook_cursor(c, t):
    if not (CUR_SHOW <= t < MENU_CLOSE[1]):
        return
    hr = hop_row(t)
    row = hr if hr is not None else 2.0
    x, y = picker_point(row)
    if t < HOPS[0][0] + 0.14:
        k = ease_out_cubic(prog(t, (CUR_SHOW, HOPS[0][0] + 0.14)))
        x, y = lerp(x + 140, x, k), lerp(y + 180, y, k)
    x += 10 * math.sin(t * 7.0) * (1 if t < QMARK else 0.4)            # a restless hand
    a = smooth((t - CUR_SHOW) / 0.08) * (1 - smooth(prog(t, MENU_CLOSE)))
    draw_cursor(c, x, y, 1.0, a)
    if t >= QMARK:
        s, pa = pop_k(t, QMARK, 0.28, 0.3, 2.6)
        wob = 9 * math.sin((t - QMARK) * 9.0) * math.exp(-(t - QMARK) * 1.2)
        qx, qy = x + 74, y - 44

        def _q():
            c.save()
            c.translate(qx, qy)
            c.rotate(wob)
            c.drawCircle(0, 4, 36, blur_paint((0, 0, 0), 0.3, 8))
            c.drawCircle(0, 0, 36, paint(ACCENT))
            ctext(c, "?", 0, 17, "xb", 50, WHITE)
            c.restore()
        scaled(c, qx, qy, s, pa * a, _q)


# ---------------------------------------------------------------- the model card (one design, three models)
MODELS = {"S": ("Sonnet", "5.5", "Kundalik", "Tez va har kunlik ishlar uchun", (5, 3, 1)),
          "O": ("Opus", "5.5", "Jiddiy ishlar", "Murakkab kod, bag va dizayn uchun", (3, 4, 2)),
          "F": ("Fable", "5.1", "Eng kuchli", "Katta loyihalar va arxitektura uchun", (2, 5, 3))}
MODEL_H = 470.0
WEEK_H = 150.0
DAY_NAMES = ["Du", "Se", "Ch", "Pa", "Ju", "Sh", "Ya"]
CARD_T0 = {"S": C_CH1, "O": C_CH2, "F": C_CH3}


def model_h(m, t):
    return MODEL_H + (WEEK_H * ease_out_cubic(prog(t, WEEK)) if m == "S" else 0.0)


def meter(c, x, y, n, of, t0, t, rgb=ACCENT):
    for i in range(of):
        on = t >= t0 + i * 0.045 and i < n
        c.drawRRect(rrect(x + i * 98, y, 88, 16, 8), paint(LIGHT_GREY))
        if on:
            k = ease_out_cubic((t - (t0 + i * 0.045)) / 0.14)
            c.drawRRect(rrect(x + i * 98, y, 88 * k, 16, 8), paint(rgb))


def card_model(c, t, m):
    name, ver, tag, role, (sp, pw, pr) = MODELS[m]
    bh = model_h(m, t)
    t0 = CARD_T0[m] + 0.22
    card_frame(c, 846, bh, t, fill=CREAM, chrome=False, beam_rate=1.7 if m == "F" else 1.0)
    claude_mark(c, 62, 70, 22)
    text(c, "Claude", 94, 80, "uisb", 26, (70, 66, 60))
    tg_w = tw(tag, "uisb", 22) + 36
    c.drawRRect(rrect(806 - tg_w, 50, tg_w, 42, 21), paint((250, 232, 222)))
    text(c, tag, 806 - tg_w + 18, 78, "uisb", 22, (178, 84, 52))
    text(c, name, 38, 200, "serifD", 104, INK)
    text(c, ver, 38 + tw(name, "serifD", 104) + 18, 200, "serifD", 56, (168, 162, 150))
    text(c, role, 40, 252, "ui", 28, (92, 88, 80))
    c.drawRect(skia.Rect.MakeXYWH(40, 286, 766, 1.4), paint(HAIR))
    for i, (lab, n) in enumerate((("Tezlik", sp), ("Kuch", pw))):
        y = 336 + i * 56
        text(c, lab, 40, y + 14, "uim", 25, (92, 88, 80))
        meter(c, 230, y - 2, n, 5, t0 + i * 0.10, t)
    text(c, "Narx", 40, 462 - 14, "uim", 25, (92, 88, 80))
    x = 230
    for i in range(3):
        on = i < pr and t >= t0 + 0.2 + i * 0.05
        text(c, "$", x, 462 - 10, "bold", 34, INK if on else (214, 209, 199))
        x += tw("$", "bold", 34) + 10
    if m == "S" and t >= WEEK[0]:
        c.save()
        c.clipRect(skia.Rect.MakeXYWH(0, 0, 846, bh))
        c.drawRect(skia.Rect.MakeXYWH(40, MODEL_H - 6, 766, 1.4), paint(HAIR))
        text(c, "Har kuni", 40, MODEL_H + 84, "uim", 25, (92, 88, 80))
        for i, d in enumerate(DAY_NAMES):
            cx = 262 + i * 80
            ctext(c, d, cx, MODEL_H + 50, "uim", 21, GREY)
            c.drawCircle(cx, MODEL_H + 92, 23, stroke(HAIR, 2.0))
            if t >= DAYS[i]:
                s, a = pop_k(t, DAYS[i], 0.22, 0.4)
                scaled(c, cx, MODEL_H + 92, s, a, lambda cx=cx: (c.drawCircle(cx, MODEL_H + 92, 23, paint(ACCENT)),
                                                                 check_mark(c, cx, MODEL_H + 92, 30, WHITE, width=3.6)))
        if t >= WEEK_OK:
            s, a = pop_k(t, WEEK_OK)
            scaled(c, 70, MODEL_H + 112, s, a, lambda: text(c, "7 / 7", 40, MODEL_H + 124, "uisb", 25, ACCENT))
        c.restore()
    if m == "O" and t >= STAMP:
        tavsiya_stamp(c, t, STAMP, 628, 158)


def tavsiya_stamp(c, t, t0, cx, cy, label="TAVSIYA"):
    """a rubber stamp that slams in (1.7 -> 1) at a tilt"""
    k = clamp((t - t0) / 0.13)
    s = lerp(1.7, 1.0, ease_in_cubic(k)) if k < 1 else 1.0 + bump(t, t0 + 0.13, 0.05, 0.18)
    a = smooth(k / 0.5)
    w = tw(label, "xb", 34) + 92
    c.save()
    c.translate(cx, cy)
    c.rotate(-9)
    c.scale(s, s)
    c.saveLayer(None, skia.Paint(Alphaf=a))
    c.drawRRect(rrect(-w / 2, -36, w, 72, 14), paint((253, 240, 233)))
    c.drawRRect(rrect(-w / 2, -36, w, 72, 14), stroke(ACCENT, 4.0))
    c.drawPath(star_path(-w / 2 + 38, 0, 15), paint(ACCENT))
    text(c, label, -w / 2 + 64, 12, "xb", 34, ACCENT)
    c.restore()
    c.restore()


# ---------------------------------------------------------------- split 1: the chat streams fast, topics
CHAT_H = 660.0
REPLY = ["Mana 3 ta gʻoya:", "1. Kundalik ishdan 3 ta lifehack", "2. Oldin / keyin: bitta refaktor",
         "3. 60 soniyada bitta AI vosita"]
TOPIC_NAMES = ["Tarjima", "Email", "Retsept", "Gʻoyalar", "Kod", "Matematika"]


def card_chat(c, t):
    card_frame(c, 846, CHAT_H, t, title="claude.ai", fill=CREAM)
    model_chip(c, "Sonnet 5.5", 830, 7, 40)
    user_bubble(c, "Instagram uchun 3 ta post gʻoyasi ber", 80)
    claude_mark(c, 58, 196, 18, t, spin=t < ANSWER[1])
    if t < ANSWER[0]:
        for i in range(3):
            ph = (t * 3.2 - i * 0.18) % 1
            c.drawCircle(96 + i * 22, 198, 6, paint(GREY, 0.35 + 0.55 * math.sin(math.pi * ph) ** 2))
    else:
        total = sum(len(s) for s in REPLY)
        n = int(total * ease_out_cubic(prog(t, ANSWER)))
        for i, line in enumerate(REPLY):
            vis = line[:max(0, min(len(line), n))]
            n -= len(line)
            text(c, vis, 88 if i == 0 else 92, 208 + i * 46, "uisb" if i == 0 else "ui", 27, INK)
        # the timer: counts while it streams, lands on 0.9 s
        k = prog(t, ANSWER)
        s = f"{0.9 * k:.1f} s"
        w = tw(s, "uisb", 23) + 66
        c.drawRRect(rrect(806 - w, 176, w, 44, 22), paint((250, 232, 222)))
        bolt(c, 806 - w + 26, 198, 26, ACCENT)
        text(c, s, 806 - w + 46, 206, "uisb", 23, (178, 84, 52))
    c.drawRect(skia.Rect.MakeXYWH(40, 400, 766, 1.4), paint(HAIR, fade(t, TOPICS[0] - 0.1)))
    if t >= TOPICS[0] - 0.1:
        text(c, "Umumiy mavzular", 40, 448, "uim", 23, GREY, fade(t, TOPICS[0] - 0.1))
    x, y = 40.0, 476.0
    for i, name in enumerate(TOPIC_NAMES):
        w = tw(name, "uisb", 25) + 44 + 34
        if x + w > 806:
            x, y = 40.0, y + 74
        if t >= TOPICS[i]:
            s, a = pop_k(t, TOPICS[i], 0.24, 0.5)

            def _chip(x=x, y=y, w=w, name=name, i=i):
                ok = t >= TOPIC_OK[i]
                c.drawRRect(rrect(x, y, w, 56, 28), paint(WHITE))
                c.drawRRect(rrect(x, y, w, 56, 28), stroke(ACCENT if ok else HAIR, 2.0))
                text(c, name, x + 22, y + 37, "uisb", 25, INK)
                if ok:
                    check_badge(c, t, TOPIC_OK[i], x + w - 30, y + 28, 14)
                else:
                    c.drawCircle(x + w - 30, y + 28, 13, stroke(HAIR, 2.0))
            scaled(c, x + w / 2, y + 28, s, a, _chip)
        x += w + 14


# ---------------------------------------------------------------- take 2: simple chat -> buggy code
CHAT1_H = 470.0
Q1 = "Pythonda roʻyxatni qanday saralayman?"


def card_chat1(c, t):
    card_frame(c, 846, CHAT1_H, t, title="claude.ai", fill=CREAM)
    model_chip(c, "Sonnet 5.5", 830, 7, 40)
    s, typing = typed(Q1, t, Q1_TYPE)
    if t < Q1_TYPE[1] + 0.02:
        c.drawRRect(rrect(40, 90, 766, 76, 20), paint(WHITE))
        c.drawRRect(rrect(40, 90, 766, 76, 20), stroke(HAIR, 1.6))
        text(c, s, 66, 138, "ui", 26, INK)
        caret(c, 66 + tw(s, "ui", 26) - 4, 138, 26, t, INK, on=typing)
    else:
        user_bubble(c, Q1, 84)
    if t >= A1:
        a = fade(t, A1, 0.12)
        claude_mark(c, 58, 214, 18)
        text(c, "sorted() dan foydalaning:", 92, 224, "ui", 27, INK, a)
        c.drawRRect(rrect(92, 252, 714, 124, 14), paint(TERM_BG, a))
        text(c, "sorted([3, 1, 2])", 120, 302, "mono", 25, TERM_TXT, a)
        text(c, "# [1, 2, 3]", 120, 344, "mono", 23, TERM_DIM, a)


CODE_H = 600.0
CODE = [[("function ", "kw"), ("total", "fn"), ("(cart) {", "tx")],
        [("  let ", "kw"), ("sum = ", "tx"), ("0", "num"), (";", "tx")],
        [("  for ", "kw"), ("(let i = ", "tx"), ("0", "num"), ("; i ", "tx"), ("<=", "bug"), (" cart.length; i++) {", "tx")],
        [("    sum += cart[i].price;", "tx")],
        [("  }", "tx")],
        [("  return ", "kw"), ("sum;", "tx")],
        [("}", "tx")]]
SYN = {"kw": (255, 157, 120), "fn": (130, 196, 255), "tx": TERM_TXT, "num": (190, 220, 140), "bug": TERM_TXT}


def card_code(c, t):
    card_frame(c, 846, CODE_H, t, dark=True, title="cart.js — shop-app")
    y0, lh = 112.0, 54.0
    fixed = t >= FIXED
    for i, line in enumerate(CODE):
        y = y0 + i * lh
        if i == 2 and t >= BUG:
            k = fade(t, BUG, 0.10)
            rgb = (40, 120, 70) if fixed else (150, 40, 34)
            c.drawRect(skia.Rect.MakeXYWH(4, y - 36, 838, lh - 2), paint(rgb, 0.35 * k))
        ctext(c, str(i + 1), 44, y, "mono", 21, (92, 88, 82))
        x = 82
        for s, kind in line:
            if kind == "bug" and fixed:
                ka = fade(t, FIXED, 0.12)
                text(c, "<", x, y, "mono", 23, (120, 220, 140), ka)
                text(c, "<=", x, y, "mono", 23, RED_DK, 1 - ka)
                w = lerp(tw("<=", "mono", 23), tw("<", "mono", 23), ease_in_out_cubic(ka))
            else:
                text(c, s, x, y, "mono", 23, SYN[kind])
                w = tw(s, "mono", 23)
            if kind == "bug" and t >= BUG and not fixed:
                k = ease_out_cubic((t - BUG) / 0.16)
                pth = skia.Path()
                pth.moveTo(x - 2, y + 9)
                for j in range(1, int(10 * k) + 1):
                    pth.lineTo(x - 2 + j * (w + 4) / 10, y + 9 + (5 if j % 2 else 0))
                c.drawPath(pth, stroke(RED_DK, 2.6))
            x += w
    # the scan bar runs down the file
    if SCAN[0] <= t < SCAN[1] + 0.12:
        k = ease_in_out_cubic(prog(t, SCAN))
        y = lerp(y0 - 44, y0 + 6.4 * lh, k)
        a = 1 - smooth(prog(t, (SCAN[1], SCAN[1] + 0.12)))
        c.drawRect(skia.Rect.MakeXYWH(4, y - 28, 838, 28), paint(ACCENT_DK, 0.10 * a))
        c.drawRect(skia.Rect.MakeXYWH(4, y - 2, 838, 3), blur_paint(ACCENT_DK, 0.9 * a, 3))
        c.drawRect(skia.Rect.MakeXYWH(4, y - 1, 838, 2), paint(ACCENT_DK, a))
    # status line
    c.drawRect(skia.Rect.MakeXYWH(0, 498, 846, 1.2), paint((52, 50, 47)))
    if t < SCAN[0]:
        text(c, "Sonnet 5.5", 30, 552, "mono", 21, TERM_DIM)
    elif not fixed:
        spinner(c, 42, 545, 9, t, ACCENT_DK)
        text(c, "Sonnet tekshirmoqda…", 64, 552, "mono", 21, TERM_TXT)
    else:
        s, a = pop_k(t, FIXED)
        wd = tw("Bag topildi: 3-qator", "uisb", 24) + 36 + 24
        scaled(c, 24 + wd / 2, 545, s, a, lambda: pill(c, 24, 521, "Bag topildi: 3-qator", "uisb", 24, ACCENT, WHITE,
                                                      icon="check", h=48, glow=True))


# ---------------------------------------------------------------- split 2: the difficulty gauge
GAUGE_H = 660.0
GC, GR = (423.0, 470.0), 250.0


def card_gauge(c, t):
    card_frame(c, 846, GAUGE_H, t, title="Vazifa", fill=CREAM)
    text(c, "Vazifa:", 40, 118, "uim", 27, GREY)
    if t < TASK_TYPE[0]:
        text(c, "Oddiy savol", 146, 118, "uisb", 30, INK)
    else:
        s, typing = typed("Butun ilovani qayta yozish", t, TASK_TYPE)
        text(c, s, 146, 118, "uisb", 30, INK)
        caret(c, 146 + tw(s, "uisb", 30) - 4, 118, 30, t, INK, on=typing)
    cx, cy = GC
    rect = skia.Rect.MakeLTRB(cx - GR, cy - GR, cx + GR, cy + GR)
    zones = [(180, 60, (222, 218, 208), "Oddiy"), (240, 60, (244, 205, 182), "Oʻrta"), (300, 60, ACCENT, "Jiddiy")]
    for a0, sw, rgb, lab in zones:
        p = skia.Path()
        p.addArc(rect, a0 + 1.2, sw - 2.4)
        c.drawPath(p, stroke(rgb, 44))
        lx, ly = {"Oddiy": (cx - GR, cy + 50), "Oʻrta": (cx, cy - GR - 40), "Jiddiy": (cx + GR, cy + 50)}[lab]
        ctext(c, lab, lx, ly, "uisb", 25, (178, 84, 52) if lab == "Jiddiy" else GREY)
    k = clamp((t - NEEDLE) / 0.42)
    ang = lerp(206, 334, ease_out_back(k, 2.4)) if t >= NEEDLE else 206 + 3 * math.sin(t * 6)
    ar = math.radians(ang)
    c.drawLine(cx, cy, cx + (GR - 40) * math.cos(ar), cy + (GR - 40) * math.sin(ar),
               stroke(INK, 9, StrokeCap=skia.Paint.kRound_Cap))
    c.drawCircle(cx, cy, 20, paint(INK))
    c.drawCircle(cx, cy, 8, paint(CREAM))
    # model chips: Sonnet greys out, Opus waits
    off = smooth(prog(t, (SONNET_OFF, SONNET_OFF + 0.16)))
    w1 = tw("Sonnet", "uisb", 26) + 48
    x1 = 423 - w1 - 14
    c.drawRRect(rrect(x1, 556, w1, 58, 29), paint(lerp_rgb((250, 232, 222), LIGHT_GREY, off)))
    text(c, "Sonnet", x1 + 24, 594, "uisb", 26, lerp_rgb((178, 84, 52), (160, 156, 148), off))
    if off > 0:
        c.drawLine(x1 + 16, 585, x1 + 16 + (w1 - 32) * off, 585, stroke((150, 146, 138), 3.0))
    if t >= OPUS_Q:
        s, a = pop_k(t, OPUS_Q)
        w2 = tw("Opus", "uisb", 26) + 48

        def _o():
            c.drawRRect(rrect(437, 556, w2, 58, 29), paint(WHITE))
            c.drawRRect(rrect(437, 556, w2, 58, 29), stroke(ACCENT, 2.6,
                                                             PathEffect=skia.DashPathEffect.Make([10, 7], t * 30)))
            text(c, "Opus", 461, 594, "uisb", 26, INK)
        scaled(c, 437 + w2 / 2, 585, s, a, _o)


def gauge_shake(t):
    if t < NEEDLE + 0.14:
        return 0.0
    u = t - (NEEDLE + 0.14)
    return 11 * math.sin(u * 70) * math.exp(-u * 14)


# ---------------------------------------------------------------- take 3: errors, a hard problem, a design
ERR_H = 560.0
ERRS = [("TypeError: cart.items is undefined", "src/cart.ts:42"), ("Unhandled rejection: 401", "api/pay.ts:17"),
        ("Missing \"key\" prop in <List>", "ui/List.tsx:8")]


def card_errs(c, t):
    card_frame(c, 846, ERR_H, t, dark=True, title="claude — ~/shop-app")
    text(c, ">", 30, 106, "mono", 22, TERM_DIM)
    text(c, "checkout ishlamayapti, nega?", 58, 106, "mono", 22, TERM_TXT)
    done = t >= ERR_FOUND[-1]
    claude_mark(c, 40, 146, 12, t, spin=not done)
    text(c, "3 ta sabab topildi" if done else "Opus 5.5 loglarni tekshirmoqda…", 64, 153, "mono", 20,
         TERM_TXT if done else TERM_DIM)
    for i, ((msg, loc), t_in) in enumerate(zip(ERRS, ERR_ROWS)):
        if t < t_in:
            continue
        k = ease_out_cubic(clamp((t - t_in) / 0.22))
        y = 186 + i * 92 + 16 * (1 - k)
        flash = bump(t, t_in, 0.6, 0.30)
        c.save()
        c.saveLayer(None, skia.Paint(Alphaf=smooth(k)))
        c.drawRRect(rrect(24, y, 798, 78, 12), paint(lerp_rgb(TERM_ROW, (110, 36, 32), flash)))
        found = t >= ERR_FOUND[i]
        if found:
            c.drawRRect(rrect(24, y, 798, 78, 12), stroke(ACCENT_DK, 2.0, smooth((t - ERR_FOUND[i]) / 0.15)))
        c.drawCircle(56, y + 39, 15, paint(RED))
        c.drawLine(50, y + 33, 62, y + 45, stroke(WHITE, 2.8, StrokeCap=skia.Paint.kRound_Cap))
        c.drawLine(62, y + 33, 50, y + 45, stroke(WHITE, 2.8, StrokeCap=skia.Paint.kRound_Cap))
        text(c, msg, 86, y + 34, "mono", 19, RED_DK)
        text(c, loc, 86, y + 63, "mono", 17, TERM_DIM)
        check_badge(c, t, ERR_FOUND[i], 790, y + 39, 16)
        c.restore()
        c.restore()
    if t >= ERR_PILL:
        s, a = pop_k(t, ERR_PILL)
        wd = tw("3 ta xato topildi", "uisb", 24) + 36 + 24
        scaled(c, 30 + wd / 2, 488, s, a, lambda: pill(c, 30, 464, "3 ta xato topildi", "uisb", 24, ACCENT, WHITE,
                                                      icon="check", h=48, glow=True))


THINK_H = 600.0
STEP_TXT = ["Hozir: ichma-ich ikki sikl, O(n²)", "Saralab, ikki koʻrsatkich bilan yuramiz",
            "Natija: O(n log n), 40× tezroq"]


def card_think(c, t):
    card_frame(c, 846, THINK_H, t, title="claude.ai", fill=CREAM)
    model_chip(c, "Opus 5.5", 830, 7, 40)
    user_bubble(c, "Bu algoritmni tezroq qil: O(n²)", 80)
    done = t >= THINK_DONE
    bh = 92 + sum(64 * ease_out_cubic((t - s) / 0.16) for s in STEPS if t >= s)
    c.drawRRect(rrect(40, 182, 766, bh, 18), paint(WHITE))
    c.drawRRect(rrect(40, 182, 766, bh, 18), stroke(HAIR, 1.6))
    claude_mark(c, 80, 228, 15, t, spin=not done)
    text(c, "6 soniya fikrladi" if done else "Fikrlanmoqda…", 108, 238, "uisb", 26, INK if done else GREY)
    chevron(c, 770, 228, 8, GREY, 1.0, 2.4)
    c.save()
    c.clipRRect(rrect(40, 182, 766, bh, 18), skia.ClipOp.kIntersect, True)
    for i, (s_t, line) in enumerate(zip(STEPS, STEP_TXT)):
        if t < s_t:
            continue
        k = ease_out_cubic((t - s_t) / 0.2)
        y = 270 + i * 64 + 12 * (1 - k)
        c.saveLayer(None, skia.Paint(Alphaf=smooth(k)))
        c.drawCircle(84, y + 22, 17, paint((250, 232, 222)))
        ctext(c, str(i + 1), 84, y + 30, "uisb", 21, (178, 84, 52))
        text(c, line, 116, y + 31, "ui", 26, INK if i == 2 else (70, 66, 60))
        if i == 2:
            check_badge(c, t, s_t + 0.08, 770, y + 22, 15)
        c.restore()
    c.restore()


DES_H = 640.0


def skel(c, x, y, w, h, a=1.0, r=8):
    c.drawRRect(rrect(x, y, w, h, r), paint((232, 229, 222), a))


def card_design(c, t):
    card_frame(c, 846, DES_H, t, fill=WHITE)
    w_url = 300
    c.drawRRect(rrect(423 - w_url / 2, 12, w_url, 32, 10), paint((233, 230, 223)))
    ctext(c, "localhost:3000", 423, 34, "uim", 18, (110, 106, 98))
    f = [smooth((t - s) / 0.14) for s in FILL]
    # nav
    skel(c, 40, 82, 110, 26, 1 - f[0])
    for j, xx in enumerate((520, 620, 720)):
        skel(c, xx, 88, 80, 16, 1 - f[0])
    if f[0] > 0:
        text(c, "Kofe.", 40, 108, "serifD", 34, INK, f[0])
        for s, xx in (("Menyu", 520), ("Biz haqimizda", 600), ("Aloqa", 742)):
            text(c, s, xx, 104, "uim", 18, (90, 86, 80), f[0])
    c.drawRect(skia.Rect.MakeXYWH(24, 132, 798, 1.2), paint(HAIR))
    # hero copy
    skel(c, 40, 172, 440, 40, 1 - f[1])
    skel(c, 40, 226, 360, 40, 1 - f[1])
    if f[1] > 0:
        text(c, "Har kuni yangi", 40, 208, "serifD", 50, INK, f[1])
        text(c, "qovurilgan kofe", 40, 264, "serifD", 50, INK, f[1])
    skel(c, 40, 296, 400, 18, 1 - f[2])
    if f[2] > 0:
        text(c, "Toshkent boʻylab 30 daqiqada yetkazamiz", 40, 312, "ui", 19, GREY, f[2])
    skel(c, 40, 344, 220, 58, 1 - f[3], 29)
    if f[3] > 0:
        c.drawRRect(rrect(40, 344, 220, 58, 29), paint(ACCENT, f[3]))
        ctext(c, "Buyurtma berish", 150, 381, "uisb", 21, WHITE, f[3])
    # hero image
    skel(c, 520, 160, 286, 242, 1 - f[4], 18)
    if f[4] > 0:
        c.drawRRect(rrect(520, 160, 286, 242, 18), paint((196, 140, 98), f[4]))
        c.drawCircle(663, 300, 74, paint((236, 214, 190), f[4]))
        c.drawRRect(rrect(618, 232, 90, 74, 14), paint(WHITE, f[4]))
        c.drawCircle(712, 268, 18, stroke(WHITE, 8, f[4]))
        for j in range(3):
            c.drawLine(640 + j * 22, 220, 646 + j * 22, 196, stroke(WHITE, 4, 0.7 * f[4], StrokeCap=skia.Paint.kRound_Cap))
    # three feature cards
    for j, (title, sub) in enumerate((("Arabika", "100 % donli"), ("Tez", "30 daqiqa"), ("Yangi", "har kuni"))):
        x = 40 + j * 258
        skel(c, x, 438, 238, 150, 1 - f[5 + j], 16)
        if f[5 + j] > 0:
            a = f[5 + j]
            c.drawRRect(rrect(x, 438, 238, 150, 16), paint(CREAM, a))
            c.drawRRect(rrect(x, 438, 238, 150, 16), stroke(HAIR, 1.4, a))
            c.drawCircle(x + 38, 478, 16, paint(ACCENT, a))
            text(c, title, x + 24, 538, "uisb", 26, INK, a)
            text(c, sub, x + 24, 570, "ui", 20, GREY, a)
    if t >= DES_OK:
        s, a = pop_k(t, DES_OK)
        wd = tw("Dizayn tayyor", "uisb", 24) + 36 + 24
        scaled(c, 806 - wd / 2, 620, s, a, lambda: pill(c, 806 - wd, 596, "Dizayn tayyor", "uisb", 24, ACCENT, WHITE,
                                                       icon="check", h=48, glow=True))


# ---------------------------------------------------------------- take 4: the leaderboard
BOARD_H = 640.0
COLS = [("Sonnet", 0.50, "$"), ("Opus", 0.72, "$$"), ("Fable", 1.0, "$$$")]
COL_X = [250.0, 465.0, 680.0]
BAR_BASE, BAR_MAX = 452.0, 250.0


def card_board(c, t):
    card_frame(c, 846, BOARD_H, t, fill=CREAM, chrome=False, beam_rate=1.4)
    claude_mark(c, 58, 70, 20)
    text(c, "Claude modellari", 90, 82, "serifD", 40, INK)
    text(c, "Kuch", 40, BAR_BASE - 100, "uim", 24, GREY)
    text(c, "Narx", 40, 574, "uim", 24, GREY)
    c.drawRect(skia.Rect.MakeXYWH(150, BAR_BASE, 656, 1.6), paint(HAIR))
    for i, ((name, v, price), cx) in enumerate(zip(COLS, COL_X)):
        is_f = i == 2
        k = ease_out_cubic((t - BARS_GROW[i]) / 0.5) if t >= BARS_GROW[i] else 0.0
        h = BAR_MAX * v * k
        if h > 0.5:
            if is_f:
                c.drawRRect(rrect(cx - 62, BAR_BASE - h, 124, h, 14), blur_paint(ACCENT, 0.45, 16))
            c.drawRRect(rrect(cx - 62, BAR_BASE - h, 124, h, 14), paint(ACCENT if is_f else (214, 208, 197)))
        ctext(c, name, cx, BAR_BASE + 48, "serifD", 36, INK)
        if t >= PRICE[i]:
            s, a = pop_k(t, PRICE[i], 0.24, 0.5)
            scaled(c, cx, 562, s, a, lambda cx=cx, price=price, is_f=is_f: ctext(
                c, price, cx, 576, "bold", 38, ACCENT if is_f else INK))
        else:
            ctext(c, "·", cx, 576, "bold", 38, (214, 209, 199))
    if t >= NO1:
        s, a = pop_k(t, NO1)
        top = BAR_BASE - BAR_MAX - 58
        wd = tw("1-oʻrin", "uisb", 22) + 36
        scaled(c, COL_X[2], top + 20, s, a, lambda: pill(c, COL_X[2] - wd / 2, top, "1-oʻrin", "uisb", 22, INK, WHITE,
                                                         h=42))
    ring(c, t, FABLE_RING, (COL_X[2] - 92, BAR_BASE - BAR_MAX - 74, 184, 456), ACCENT, 20)


# ---------------------------------------------------------------- split 3: big project -> architecture
ARCH_H = 682.0
FNAMES = ["app/page.tsx", "app/layout.tsx", "api/auth.ts", "api/pay.ts", "api/users.ts", "lib/db.ts", "lib/cache.ts",
          "ui/Button.tsx", "ui/Modal.tsx", "ui/Table.tsx", "jobs/email.ts", "jobs/report.ts", "db/schema.sql",
          "db/seed.ts", "auth/jwt.ts", "auth/oauth.ts", "queue/worker.ts", "queue/retry.ts", "app/cart/page.tsx",
          "app/admin/page.tsx", "lib/stripe.ts", "lib/log.ts", "ui/Chart.tsx", "ui/Nav.tsx", "api/orders.ts",
          "api/search.ts", "db/migrate.ts", "lib/mail.ts", "auth/roles.ts", "queue/cron.ts", "ui/Form.tsx",
          "lib/i18n.ts", "api/files.ts"]
ABOX = [("Frontend", "Next.js", (423, 196)), ("API", "Node.js", (423, 356)), ("Auth", "JWT", (168, 356)),
        ("Queue", "Redis", (678, 356)), ("DB", "Postgres", (423, 516))]
ALINKS = [(0, 1), (1, 2), (1, 3), (1, 4)]
BW, BHH = 214.0, 96.0


def file_pos(i):
    col, row = i % 3, i // 3
    return 40 + col * 262, 150 + row * 40


def card_arch(c, t):
    card_frame(c, 846, ARCH_H, t, title="~/katta-loyiha", fill=CREAM)
    n_files = int(1248 * ease_in_out_cubic(prog(t, FILES)))
    if t >= FILES[0]:
        s = f"{n_files:,}".replace(",", " ") + " fayl"
        a = 1 - smooth(prog(t, (ARCH[0], ARCH[0] + 0.2))) * 0.0
        text(c, s, 806 - tw(s, "uisb", 28), 112, "uisb", 28, INK, a)
    gather = ease_in_out_cubic(prog(t, ARCH))
    for i, fn in enumerate(FNAMES):
        t_in = FILES[0] + i * 0.028
        if t < t_in:
            continue
        x, y = file_pos(i)
        k = ease_out_cubic((t - t_in) / 0.16)
        if gather > 0:
            tx, ty = ABOX[i % 5][2]
            x, y = lerp(x, tx - 6, gather), lerp(y, ty, gather)
        a = smooth(k) * (1 - smooth((gather - 0.6) / 0.4))
        if a <= 0.003:
            continue
        sc = lerp(1.0, 0.3, gather)
        c.save()
        c.translate(x, y)
        c.scale(sc, sc)
        c.saveLayer(None, skia.Paint(Alphaf=a))
        c.drawRRect(rrect(0, -16, 14, 18, 3), paint(ACCENT if i % 4 == 0 else (200, 194, 183)))
        text(c, fn, 24, 0, "mono", 17, (70, 66, 60))
        c.restore()
        c.restore()
    # links draw on, then a soft pulse runs along them
    for j, (p, q) in enumerate(ALINKS):
        k = ease_in_out_cubic(prog(t, (LINKS[0] + j * 0.08, LINKS[0] + j * 0.08 + 0.32)))
        if k <= 0:
            continue
        (x0, y0), (x1, y1) = ABOX[p][2], ABOX[q][2]
        if x0 == x1:
            y0, y1 = y0 + BHH / 2, y1 - BHH / 2
        else:
            x0, x1 = x0 + (BW / 2 if x1 > x0 else -BW / 2), x1 - (BW / 2 if x1 > x0 else -BW / 2)
        c.drawLine(x0, y0, lerp(x0, x1, k), lerp(y0, y1, k), stroke(ACCENT, 3.2, StrokeCap=skia.Paint.kRound_Cap))
        if k >= 1:
            u = ((t - LINKS[1]) * 1.4 + j * 0.27) % 1
            c.drawCircle(lerp(x0, x1, u), lerp(y0, y1, u), 6, paint(ACCENT))
    for i, ((name, sub, (bx, by)), t_in) in enumerate(zip(ABOX, BOXES)):
        if t < t_in:
            continue
        s, a = pop_k(t, t_in, 0.26, 0.5)

        def _b(name=name, sub=sub, bx=bx, by=by):
            c.drawRRect(rrect(bx - BW / 2, by - BHH / 2 + 6, BW, BHH, 18), blur_paint((0, 0, 0), 0.12, 10))
            c.drawRRect(rrect(bx - BW / 2, by - BHH / 2, BW, BHH, 18), paint(WHITE))
            c.drawRRect(rrect(bx - BW / 2, by - BHH / 2, BW, BHH, 18), stroke(HAIR, 2.0))
            ctext(c, name, bx, by - 2, "uisb", 29, INK)
            ctext(c, sub, bx, by + 30, "ui", 20, GREY)
        scaled(c, bx, by, s, a, _b)
    if t >= FABLE_TAG:
        s, a = pop_k(t, FABLE_TAG, 0.24, 1.5, 0.0)
        a = smooth((t - FABLE_TAG) / 0.06)
        w = tw("Fable 5.1", "uisb", 26) + 82

        def _tag():
            c.drawRRect(rrect(40, 82, w, 54, 27), paint(WHITE))
            c.drawRRect(rrect(40, 82, w, 54, 27), stroke(ACCENT, 2.6))
            claude_mark(c, 70, 109, 14)
            text(c, "Fable 5.1", 94, 118, "uisb", 26, INK)
        scaled(c, 40 + w / 2, 109, s, a, _tag)
        ring(c, t, FABLE_TAG + 0.12, (40, 82, w, 54), ACCENT, 32)
    if t >= TAVSIYA:
        s, a = pop_k(t, TAVSIYA)
        label = "Tavsiya: Fable"
        wd = tw(label, "uisb", 26) + 36 + 30

        def _p():
            c.drawRRect(rrect(423 - wd / 2, 600, wd, 54, 27), blur_paint(ACCENT, 0.5, 12))
            c.drawRRect(rrect(423 - wd / 2, 600, wd, 54, 27), paint(ACCENT))
            c.drawPath(star_path(423 - wd / 2 + 34, 627, 12), paint(WHITE))
            text(c, label, 423 - wd / 2 + 56, 636, "uisb", 26, WHITE)
        scaled(c, 423, 627, s, a, _p)


# ---------------------------------------------------------------- split 4: Claude Code plan mode
PLAN_H = 682.0
PLAN_LINES = ["1. Stripe SDK’ni ulash", "2. /api/checkout endpoint", "3. Webhook va testlar"]


def card_plan(c, t):
    card_frame(c, 846, PLAN_H, t, dark=True, title="claude — ~/shop-app")
    term_head(c, 70, t)
    s, typing = typed("Toʻlov tizimini qoʻshamiz", t, PROMPT_TYPE)
    text(c, ">", 30, 206, "mono", 22, TERM_DIM)
    text(c, s, 58, 206, "mono", 22, TERM_TXT)
    if t < PLAN_ITEMS[0]:
        caret(c, 58 + tw(s, "mono", 22), 206, 22, t, on=typing)
    if t >= PLAN_ITEMS[0] - 0.06:
        a = fade(t, PLAN_ITEMS[0] - 0.06)
        claude_mark(c, 40, 248, 11, t, spin=t < PLAN_ITEMS[-1] + 0.3, a=a)
        text(c, "Reja:", 62, 256, "mono", 22, ACCENT_DK, a)
    for i, (line, t_in) in enumerate(zip(PLAN_LINES, PLAN_ITEMS)):
        if t < t_in:
            continue
        s2, _ = typed(line, t, (t_in, t_in + 0.18))
        text(c, s2, 62, 300 + i * 44, "mono", 22, TERM_TXT)
    # the input box and the status line
    c.drawRRect(rrect(24, 452, 798, 74, 10), stroke((70, 66, 62), 1.6))
    text(c, ">", 44, 498, "mono", 22, TERM_DIM)
    if t >= PLAN_MODE:
        a = fade(t, PLAN_MODE, 0.08)
        s, pa = pop_k(t, PLAN_MODE, 0.22, 0.7)

        def _pm():
            c.drawRect(skia.Rect.MakeXYWH(32, 552, 5, 20), paint(TEAL))
            c.drawRect(skia.Rect.MakeXYWH(42, 552, 5, 20), paint(TEAL))
            text(c, "plan mode on", 58, 570, "mono", 20, TEAL)
            text(c, "(shift+tab to cycle)", 58 + tw("plan mode on ", "mono", 20), 570, "mono", 20, TERM_DIM)
        scaled(c, 150, 562, s, pa, _pm)
    else:
        text(c, "? for shortcuts", 32, 570, "mono", 20, TERM_DIM)
    on = t >= MODEL_RING
    lab = "Fable 5.1"
    wl = tw(lab, "mono", 20)
    s, a = pop_k(t, MODEL_RING, 0.24, 0.7) if on else (1.0, 1.0)
    scaled(c, 814 - wl / 2, 563, s, 1.0, lambda: text(c, lab, 814 - wl, 570, "mono", 20, ACCENT_DK if on else TERM_DIM))
    if on:
        ring(c, t, MODEL_RING + 0.06, (814 - wl - 4, 546, wl + 8, 32), ACCENT_DK, 10)


CARD_H = {"pick": PICK_H, "chat": CHAT_H, "chat1": CHAT1_H, "code": CODE_H, "gauge": GAUGE_H, "errs": ERR_H,
          "think": THINK_H, "design": DES_H, "board": BOARD_H, "arch": ARCH_H, "plan": PLAN_H}


def card_h(key, t):
    return model_h(key[1], t) if key[0] == "m" else CARD_H[key]


def draw_card(c, key, t):
    if key[0] == "m":
        card_model(c, t, key[1])
    else:
        {"pick": card_picker, "chat": card_chat, "chat1": card_chat1, "code": card_code, "gauge": card_gauge,
         "errs": card_errs, "think": card_think, "design": card_design, "board": card_board, "arch": card_arch,
         "plan": card_plan}[key](c, t)


# ================================================================ the wizard critter, its spark, the Reel UI
WIZ_H = 230.0
WAND_TIP = (0.899, 0.354)                 # the star on the wand, as a fraction of the sprite (left->right, top->bottom)
NEAREST = skia.SamplingOptions(skia.FilterMode.kNearest)
SAVE_AT = (984.0, 1558.0)
WIZ_AT = (742.0, 1712.0)                  # save beat: feet on the desk, left of the action column
WIZ2_AT = (930.0, 770.0)                  # CTA: on the wall right of his head, mirrored (wand points left/up)
BTN = (700.0, 238.0, 232.0, 66.0)         # the Instagram follow button at rest (frame px; the chip drops in above)


def wiz_pose(t, t_in, at, flick, click, pop=False):
    """(x, feet_y, sx, sy, rot): rises from below (or pops in from a puff) with a squash, bobs, winds up and
    flicks the wand, hops"""
    k = prog(t, t_in)
    x = at[0]
    if pop:
        y = at[1]
        sx = sy = max(0.001, ease_out_back(k, 2.2))
    else:
        y = lerp(H + 260, at[1], ease_out_back(k, 1.3))
        sx = sy = 1.0
    rot = 0.0
    if t >= t_in[1]:
        q = bump(t, t_in[1], 1.0, 0.18)
        sx, sy = 1 + 0.10 * q, 1 - 0.14 * q
        y = at[1] - 4 * math.sin((t - t_in[1]) * 5.0)
    rot = keyframes(t, [(flick, 0.0), (flick + 0.10, -9.0), (click - 0.02, -9.0), (click + 0.06, 7.0),
                        (click + 0.24, 0.0)]) if t >= flick else 0.0
    if t >= click:
        j = clamp((t - click - 0.06) / 0.34)
        y -= 70 * math.sin(math.pi * j)
        if j >= 1:
            q = bump(t, click + 0.40, 1.0, 0.16)
            sx, sy = 1 + 0.10 * q, 1 - 0.12 * q
    return x, y, sx, sy, rot


def wiz_tip(pose, m=1.0):
    img = image("mascot")
    x, y, sx, sy, rot = pose
    w = WIZ_H * img.width() / img.height()
    lx, ly = m * w * (WAND_TIP[0] - 0.5) * sx, -WIZ_H * (1 - WAND_TIP[1]) * sy
    r = math.radians(rot * m)
    return x + lx * math.cos(r) - ly * math.sin(r), y + lx * math.sin(r) + ly * math.cos(r)


def draw_wizard(c, t, pose, t0, m=1.0):
    if t < t0:
        return
    img = image("mascot")
    w = WIZ_H * img.width() / img.height()
    x, y, sx, sy, rot = pose
    c.save()
    c.translate(x, y)
    c.rotate(rot * m)
    c.scale(sx * m, sy)
    c.drawImageRect(img, skia.Rect.MakeXYWH(-w / 2, -WIZ_H, w, WIZ_H), NEAREST,
                    skia.Paint(ImageFilter=skia.ImageFilters.DropShadow(0, 6, 8, 8, col((0, 0, 0), 0.45))))
    c.restore()


def pix_star(c, x, y, s, rgb, a=1.0):
    """a pixel-art plus star like the one on the wand (blocks of s px)"""
    x, y = round(x / s) * s, round(y / s) * s
    for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)):
        c.drawRect(skia.Rect.MakeXYWH(x + dx * s - s / 2, y + dy * s - s / 2, s, s), paint(rgb, a))


def spark(c, t, span, p0, p1, lift=120):
    """a pixel spark from the wand to the target with a fading trail, then a burst of pixels"""
    if t < span[0]:
        return
    mid = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - lift)
    if t < span[1]:
        k = ease_in_out_cubic(prog(t, span))
        for j in range(7, -1, -1):
            kj = clamp(k - j * 0.06)
            x, y = bezier(p0, mid, p1, kj)
            s = 9 if j == 0 else 7
            pix_star(c, x, y, s, PIX_YEL, (1 - j / 8) * (1.0 if j == 0 else 0.6))
    u = (t - span[1]) / 0.36
    if 0 <= u < 1:
        for j in range(10):
            ang = j * math.pi / 5 + 0.3
            d = 30 + 90 * ease_out_cubic(u)
            x, y = p1[0] + d * math.cos(ang), p1[1] + d * math.sin(ang)
            s = 8
            c.drawRect(skia.Rect.MakeXYWH(round(x / s) * s, round(y / s) * s, s, s),
                       paint(PIX_YEL if j % 2 else WHITE, 1 - u))


def reels_ui(c, t):
    """his own video dressed as an Instagram Reel: header, action column, account row, progress bar"""
    k = ease_out_cubic(prog(t, REELS_IN))
    if k <= 0:
        return
    a = smooth(k)
    x = REELS_X + 70 * (1 - k)
    shadowed(c, lambda: text(c, "Reels", 46, 128, "bold", 52, WHITE), a)

    def _cam():
        c.drawRRect(rrect(990, 92, 56, 42, 10), stroke(WHITE, 4.5))
        c.drawCircle(1018, 113, 11, stroke(WHITE, 4.5))
    shadowed(c, _cam, a)
    shadowed(c, lambda: icon_heart(c, x, REELS_Y["heart"], 66, WHITE, 5.0), a)
    shadowed(c, lambda: icon_comment(c, x, REELS_Y["comment"], 64, WHITE, 5.0), a)
    shadowed(c, lambda: icon_send(c, x, REELS_Y["send"], 62, WHITE, 4.8), a)
    filled = t >= SAVE_CLICK
    s = 1.0 + bump(t, SAVE_CLICK, 0.32, 0.28)

    def _save():
        bp = bookmark_path(x, REELS_Y["save"], 64 * s)
        if filled:
            c.drawPath(bp, paint(WHITE, smooth((t - SAVE_CLICK) / 0.05)))
        c.drawPath(bp, stroke(WHITE, 5.0, StrokeJoin=skia.Paint.kRound_Join))
    shadowed(c, _save, a)
    if filled:
        rk = clamp((t - SAVE_CLICK) / 0.38)
        c.drawCircle(x, REELS_Y["save"], 40 + 70 * ease_out_cubic(rk), stroke(WHITE, 4 * (1 - rk), 0.9 * (1 - rk)))
    shadowed(c, lambda: [c.drawCircle(x + d, REELS_Y["more"], 5.5, paint(WHITE)) for d in (-15, 0, 15)], a)

    def _acct():
        c.drawCircle(84, 1752, 37, paint(WHITE))
        draw_img(c, "tg_avatar", 84, 1752, 68)
        text(c, "xondamir.ai", 134, 1765, "bold", 31, WHITE)
        text(c, "Qaysi Claude modeli qachon kerak?…  koʻproq", 46, 1830, "ui", 27, WHITE, 0.92)
    shadowed(c, _acct, a)
    c.drawRect(skia.Rect.MakeXYWH(0, 1904, W, 5), paint(WHITE, 0.30 * a))
    c.drawRect(skia.Rect.MakeXYWH(0, 1904, W * t / END, 5), paint(WHITE, 0.95 * a))


def save_toast(c, t):
    if t < TOAST:
        return
    k = ease_out_cubic(clamp((t - TOAST) / 0.22))
    s = "Saqlandi"
    w = tw(s, "uisb", 29) + 104
    x, y = 70, 1622 - 16 * k
    c.saveLayer(None, skia.Paint(Alphaf=smooth(k)))
    c.drawRRect(rrect(x, y + 6, w, 70, 35), blur_paint((0, 0, 0), 0.35, 10))
    c.drawRRect(rrect(x, y, w, 70, 35), paint(WHITE))
    c.drawPath(bookmark_path(x + 42, y + 35, 34), paint(INK))
    text(c, s, x + 72, y + 45, "uisb", 29, INK)
    c.restore()


def ig_dy(t):
    """the chip drops in from above to y 196 (under Instagram's top bar, above his hair), like reel2's DM banner"""
    return -360 * (1 - ease_out_back(prog(t, IG_IN), 1.2))


def ig_card(c, t):
    """his Instagram profile chip, compact, on top: avatar, handle, name, the blue follow button that flips on 'obuna'"""
    if t < IG_IN[0]:
        return
    a = smooth((t - IG_IN[0]) / 0.12)
    dy = ig_dy(t)
    x0, y0, w0, h0 = 120.0, 196.0 + dy, 840.0, 150.0
    c.saveLayer(None, skia.Paint(Alphaf=a))
    c.drawRRect(rrect(x0, y0 + 10, w0, h0, 34), blur_paint((0, 0, 0), 0.35, 22))
    c.drawRRect(rrect(x0, y0, w0, h0, 34), paint((250, 250, 250), 0.98))
    c.drawCircle(x0 + 82, y0 + 75, 51, stroke((219, 219, 219), 2.0))
    draw_img(c, "tg_avatar", x0 + 82, y0 + 75, 94)
    text(c, "xondamir.ai", x0 + 152, y0 + 68, "bold", 36, (0, 0, 0))
    text(c, "Xondamir Xolmurodov", x0 + 152, y0 + 106, "ui", 24, (115, 115, 115))
    bx, by, bw, bh = BTN[0], BTN[1] + dy, BTN[2], BTN[3]
    on = t >= FOLLOW
    s = 1.0 - bump(t, FOLLOW, 0.07, 0.22) if on else 1.0

    def _btn():
        if on:
            c.drawRRect(rrect(bx, by, bw, bh, 14), paint((239, 239, 239)))
            lab = "Obunadasiz"
            wl = tw(lab, "uisb", 26)
            text(c, lab, bx + bw / 2 - wl / 2 - 12, by + 43, "uisb", 26, (0, 0, 0))
            chevron(c, bx + bw / 2 + wl / 2 + 8, by + 33, 7, (0, 0, 0), 1.0, 2.8)
        else:
            c.drawRRect(rrect(bx, by, bw, bh, 14), paint(IG_BLUE))
            ctext(c, "Obuna boʻlish", bx + bw / 2, by + 43, "uisb", 26, WHITE)
    scaled(c, bx + bw / 2, by + bh / 2, s, 1.0, _btn)
    c.restore()
    if on:
        rk = clamp((t - FOLLOW) / 0.40)
        g = 22 * ease_out_cubic(rk)
        c.drawRRect(rrect(bx - g, by - g, bw + 2 * g, bh + 2 * g, 14 + g), stroke(IG_BLUE, 5 * (1 - rk), 0.9 * (1 - rk)))


# ================================================================ chapter heading, hook title, captions, CTA
CH_WORD = {"ch1": ("1-model", "Sonnet"), "ch2": ("2-model", "Opus"), "ch3": ("3-model", "Fable")}
CH_KEY = {"ch1": "mS", "ch2": "mO", "ch3": "mF"}


def draw_chapter(c, t, seg, a=1.0):
    t0 = seg[0]
    head, word = CH_WORD[seg[3]]
    ctext(c, head, 540, 345 + CH_SHIFT, "bold", 84, INK, a * fade(t, t0 + 0.03, 0.10))
    accent_box(c, word, 540, 372 + CH_SHIFT, 92, t, (t0 + 0.10, t0 + 0.27), (t0 + 0.25, t0 + 0.40), a)


def draw_title(c, t):
    a = 1.0
    words = "Claudeda qaysi model".split()
    size = 78.0
    full_s = " ".join(words)
    x = 540 - tw(full_s, "bold", size) / 2
    for wd, t_in in zip(words, TITLE_WORDS):
        text(c, wd, x, 300, "bold", size, INK, a * fade(t, t_in, 0.09))
        x += tw(wd + " ", "bold", size)
    accent_box(c, "qachon?", 540, 322, 96, t, BOX_GROW, BOX_TEXT, a)


CAP_SIZE = 74.0
TAKE_KEYS = {"tk1": ["mS"], "tk2": ["chat1", "code"], "tk3": ["mO", "errs", "think", "design"], "tk4": ["mF", "board"]}


def caption_style(seg):
    lay = seg[2]
    if lay == "split":
        return CAP_SPLIT, INK, 0.0, False
    if lay == "white":
        return card_bottom(CH_BOX, MODEL_H) + 98, INK, 0.0, False
    if lay == "take":
        hmax = max((MODEL_H + WEEK_H) if k == "mS" else card_h(k, 0) for k in TAKE_KEYS[seg[3]])
        return TAKE_CY + hmax * TAKE_W / 846.0 / 2 + 96, WHITE, 0.45, True
    return CAP_FULL, WHITE, 0.65, True


def draw_captions(c, t, seg):
    cy, ink, sh, dark = caption_style(seg)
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
            glow = (ACCENT_DK, 0.55) if (acc and dark) else None
            draw_word(c, s, x, base, kind, sz, rgb, 1.0, sh, glow, ws - 1 / FPS, t, i in ph["glitch"],
                      halo=0.55 if seg[2] == "full" else 0.0)
            x += tw(s, kind, sz) + tw(" ", "bold", size)


def big_word(c, t, t0, word, base, size, kind="xb"):
    k = clamp((t - t0) / 0.13)
    s = lerp(1.15, 1.0, ease_out_cubic(k))
    glow_k = smooth((t - t0) / 0.24)
    wd = tw(word, kind, size)

    def _d():
        text(c, word, 540 - wd / 2, base, kind, size, YEL, smooth(k), sh=0.7, halo=0.6, glow=(YEL, 0.5 * glow_k),
             shader=yellow_shader(base - size * 0.75, base))
    scaled(c, 540, base - size * 0.35, s, 1.0, _d)


def draw_close1(c, t):
    """"juda ham" (white serif italic) over "zoʻr eplaydi" (yellow, glowing), below the neck"""
    sent = SENTS[3]
    w_juda, w_zor, w_ep = sent[11], sent[13], sent[14]
    if t >= w_juda[0] - 1 / FPS:
        ctext(c, "juda ham", 540, 1016, "serif", 92, WHITE, fade(t, w_juda[0] - 1 / FPS), sh=0.6, halo=0.5)
    if t >= w_zor[0] - 1 / FPS:
        big_word(c, t, w_zor[0] - 1 / FPS, "zoʻr" if t < w_ep[0] - 1 / FPS else "zoʻr eplaydi", 1146, 124)


def draw_cta(c, t):
    if t >= MENGA:
        a = fade(t, MENGA)
        sh = skia.GradientShader.MakeLinear([skia.Point(0, 975), skia.Point(0, 1045)], [col(WHITE), col((206, 208, 214))])
        ctext(c, "menga", 540, 1043, "serif", 96, WHITE, a, sh=0.65, shader=sh, halo=0.5)
    if t >= FOLLOW - 0.02:
        big_word(c, t, FOLLOW - 0.02, "OBUNA", 1236, 190)


# ================================================================ scenes
def draw_split(c, t, seg, vid, frame, fi):
    c.drawImage(plate(), 0, 0)
    draw_window(c, vid, frame, fi)
    name = seg[3]
    if name == "hook":
        draw_title(c, t)
        a, sc = card_in(t, PICK_IN)
        place(c, HOOK_BOX, PICK_H, lambda cc: card_picker(cc, t), a=a, scale=sc)
        hook_cursor(c, t)
        draw_captions(c, t, seg)
        return
    key = {"sp1": "chat", "sp2": "gauge", "sp3": "arch", "sp4": "plan"}[name]
    if name == "sp4" and t < PUSH_PLAN[1]:
        k = ease_in_out_cubic(prog(t, PUSH_PLAN))
        place(c, SPLIT_BOX, ARCH_H, lambda cc: card_arch(cc, t), dx=-k * (W + 60))
        place(c, SPLIT_BOX, PLAN_H, lambda cc: card_plan(cc, t), dx=(1 - k) * (W + 60))
    else:
        a, sc = card_in(t, seg[0])
        dx = gauge_shake(t) if name == "sp2" else 0.0
        place(c, SPLIT_BOX, CARD_H[key], lambda cc: draw_card(cc, key, t), a=a, scale=sc, dx=dx)
    draw_captions(c, t, seg)


def draw_white(c, t, seg):
    c.clear(col(CHAPTER_BG))
    draw_chapter(c, t, seg)
    key = CH_KEY[seg[3]]
    a, sc = card_in(t, seg[0] + 0.12)
    dip = 1 - bump(t, STAMP + 0.12, 0.025, 0.24) if seg[3] == "ch2" else 1.0
    place(c, CH_BOX, MODEL_H, lambda cc: card_model(cc, t, key[1]), a=a, scale=sc * dip)
    draw_captions(c, t, seg)


def take_box(key, t=0.0):
    h = card_h(key, t) * TAKE_W / 846.0
    return TAKE_X, TAKE_CY - h / 2, TAKE_W, h


PUSHES = {"tk2": [PUSH_CODE], "tk3": [PUSH_ERR, PUSH_THINK, PUSH_DES], "tk4": [PUSH_LB]}


def take_cards(c, t, seg):
    """draws the takeover's card(s) on c; returns (x, y, w, h) of the card the backdrop is made from"""
    name = seg[3]
    keys = TAKE_KEYS[name]
    pushes = PUSHES.get(name, [])
    stage = sum(1 for p in pushes if t >= p[0])
    k_push = ease_in_out_cubic(prog(t, pushes[stage - 1])) if stage > 0 else 1.0
    out = None

    def first_box():
        key = keys[0]
        tb = take_box(key, t)
        if key[0] == "m":                      # the chapter card glides into the takeover
            g = ease_out_cubic(prog(t, (seg[0], seg[0] + 0.30)))
            box = tuple(lerp(a, b, g) for a, b in zip(CH_BOX, tb[:3]))
            return box, 1.0, 1.0
        a, sc = card_in(t, seg[0])
        return tb[:3], a, sc

    def draw_at(idx, dx):
        key = keys[idx]
        if idx == 0:
            box, a, sc = first_box()
        else:
            box, a, sc = take_box(key, t)[:3], 1.0, 1.0
        place(c, box, card_h(key, t), lambda cc: draw_card(cc, key, t), a=a, scale=sc, dx=dx)
        return box[0], box[1], box[2], card_h(key, t) * box[2] / 846.0

    if stage > 0 and k_push < 1.0:
        b_old = draw_at(stage - 1, -k_push * (W + 60))
        b_new = draw_at(stage, (1 - k_push) * (W + 60))
        out = b_new if k_push > 0.5 else b_old
        out = (out[0], out[1], out[2], out[3])
    else:
        out = draw_at(stage, 0.0)
    return out


def draw_take(c, t, seg):
    layer = skia.Surface(W, H)
    lc = layer.getCanvas()
    lc.clear(skia.ColorTRANSPARENT)
    box = take_cards(lc, t, seg)
    img = layer.makeImageSnapshot()
    chapter = {"tk1": "ch1", "tk3": "ch2", "tk4": "ch3"}.get(seg[3])
    if chapter and t < seg[0] + 0.14:
        k = smooth((t - seg[0]) / 0.13)
        c.clear(col(CHAPTER_BG))
        draw_chapter(c, t, (seg[0] - 2, seg[1], "white", chapter), a=1 - k)
        backdrop(c, img, box, k)
    else:
        backdrop(c, img, box)
    c.drawImage(img, 0, 0)
    draw_captions(c, t, seg)


def draw_full_scene(c, t, seg, vid):
    """his own video: the save beat (Reel + wizard), the 'zoʻr eplaydi' line, the CTA (IG chip + wizard)"""
    draw_full(c, vid)
    name = seg[3]
    if name == "save":
        reels_ui(c, t)
        pose = wiz_pose(t, WIZ_IN, WIZ_AT, WAND, SAVE_CLICK)
        draw_wizard(c, t, pose, WIZ_IN[0])
        if t >= SPARK[0]:
            spark(c, t, SPARK, wiz_tip(wiz_pose(SPARK[0], WIZ_IN, WIZ_AT, WAND, SAVE_CLICK)), SAVE_AT, lift=70)
        save_toast(c, t)
        draw_captions(c, t, seg)
    elif name == "cu1":
        draw_captions(c, t, seg)
        draw_close1(c, t)
    else:
        draw_captions(c, t, seg)
        draw_cta(c, t)
        ig_card(c, t)
        pose = wiz_pose(t, WIZ2_IN, WIZ2_AT, ZAP[0] - 0.14, FOLLOW, pop=True)
        if t >= WIZ2_IN[0]:
            puff = (WIZ2_AT[0], WIZ2_AT[1] - WIZ_H * 0.45)
            spark(c, t, (WIZ2_IN[0] - 0.01, WIZ2_IN[0]), puff, puff)
        draw_wizard(c, t, pose, WIZ2_IN[0], m=-1.0)
        if t >= ZAP[0]:
            spark(c, t, ZAP, wiz_tip(wiz_pose(ZAP[0], WIZ2_IN, WIZ2_AT, ZAP[0] - 0.14, FOLLOW, pop=True), -1.0),
                  (BTN[0] + BTN[2] * 0.5, BTN[1] + ig_dy(t) + BTN[3] / 2), lift=60)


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


MOVES = [(SEND, SEND + 0.22, 4), (*MENU_OPEN, 5), (*MENU_CLOSE, 5), (*REELS_IN, 6), (*WIZ_IN, 8), (*SPARK, 6),
         (SAVE_CLICK, SAVE_CLICK + 0.36, 6), (C_TK1, C_TK1 + 0.30, 10), (*WEEK, 6), (C_TK3, C_TK3 + 0.30, 10),
         (C_TK4, C_TK4 + 0.30, 10), (*PUSH_CODE, 12), (*PUSH_ERR, 12), (*PUSH_THINK, 12), (*PUSH_DES, 12),
         (*PUSH_LB, 12), (*PUSH_PLAN, 12), (NEEDLE, NEEDLE + 0.42, 6), (STAMP, STAMP + 0.16, 5), (*ARCH, 6),
         (*IG_IN, 6), (*WIZ2_IN, 8), (*ZAP, 6), (FOLLOW, FOLLOW + 0.40, 5), (FABLE_TAG, FABLE_TAG + 0.2, 5),
         _pop(QMARK), _pop(WEEK_OK), _pop(FIXED), _pop(ERR_PILL), _pop(DES_OK), _pop(NO1), _pop(TAVSIYA),
         _pop(MODEL_RING), _pop(FOLLOW - 0.02, 4, 0.14), _pop(17.25 - 0.04, 4, 0.14)] + \
        [_pop(t0, 4, 0.24) for t0 in TOPICS + ERR_ROWS + BOXES + PRICE] + [(b, b + 0.5, 4) for b in BARS_GROW]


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

