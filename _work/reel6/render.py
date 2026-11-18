"""reel6 montage (sources/REELS/03.11/3.mp4, 2160x3840 decoded at 1080x1920, 29.97 fps, 38.10 s): Claude Code's /advisor.

"Claude Code’ga mana bu buyruqni yozish orqali siz limitingizni ancha tejab qolasiz. Uni nomi /advisor. Xoʻp, bu oʻzi
 qanaqa ishlaydi? Arzon model, misol uchun Sonnet, oʻzi oson vazifalarni bajaradi. Fayllar nomini oʻzgartirish, faylni
 oʻqish, qanaqadir tugmani rangini oʻzgartirish. Va qachonki qiyin vazifa kelsa, u avtomatik tarzda Opus modelini
 chaqiradi. Misol uchun database qanaqa ishlashi kerak, yangi funksiyani siz qanaqa qoʻshmoqchisiz, hammasini
 planlashtiradi. Va bu yerda Opus modeli xuddi menejer sifatida ishlaydi. Shu orqali siz muhim vazifalar va savollarda
 Opusdan, a oddiy ishlar uchun esa Sonnetdan foydalanasiz. Ishlatish uchun esa siz Claude’ga oʻtib, /advisor deb
 yozasiz va Opus modelini tanlaysiz, boʻldi."

Sixth reel in the REELS style (files/REELS_reference_learnings.md §12). Kit: reel3's assembled render.py (reel1's split /
take / white / full layouts, captions, card frame + beam, chapter, model card, stamp). Accent = Claude orange.
Two characters run through it: Sonnet 5.5 = "Ishchi" (worker), Opus 5.5 = "Maslahatchi" / "Menejer" (advisor, manager);
a Limit meter races in the hook and pays off in the two-lane card ("Hammasi Opus’da" vs "Advisor bilan").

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
ROOT = os.path.abspath(os.path.join(SP, "..", ".."))
SRC = f"{ROOT}/sources/REELS/03.11/3.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1080, 1920
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 1142
END = NFRAMES / FPS


def cut(t_word):
    """layout cuts land 2 frames before the clause's first word"""
    return round((t_word - 2 / FPS) * FPS) / FPS


def at_frame(n):
    """the source's own jump cuts (frames 122, 163, 453, 575, 720): the layout cuts sit on them so they vanish"""
    return n / FPS


# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
C_ADV = at_frame(122)    # "Uni nomi /advisor"    takeover: the command types big, autocomplete
C_Q = at_frame(163)      # "Xoʻp, bu oʻzi qanaqa" his full shot, "?" on the wall
C_CH1 = cut(6.88)        # "Arzon model"          white chapter: the Sonnet card
C_TK1 = cut(8.67)        # "oʻzi oson"            takeover: card glides up, task row -> push -> Sonnet terminal
C_SP1 = at_frame(453)    # "Va qachonki qiyin"    split: a hard task, Sonnet calls Opus
C_TK2 = at_frame(575)    # "Misol uchun database" takeover: Opus's plan board
C_CU = at_frame(720)     # "Va bu yerda Opus"     his full shot: "xuddi MENEJER", the Opus chip on top
C_TK3 = cut(27.16)       # "Shu orqali"           takeover: two lanes + the limit payoff
C_SP2 = cut(32.64)       # "Ishlatish uchun"      split: claude -> /advisor -> pick Opus -> "Boʻldi"

SEGS = [(0.0, C_ADV, "split", "hook"), (C_ADV, C_Q, "take", "adv"), (C_Q, C_CH1, "full", "q"),
        (C_CH1, C_TK1, "white", "ch1"), (C_TK1, C_SP1, "take", "tk1"), (C_SP1, C_TK2, "split", "sp1"),
        (C_TK2, C_CU, "take", "tk2"), (C_CU, C_TK3, "full", "cu"), (C_TK3, C_SP2, "take", "tk3"),
        (C_SP2, END + 1, "split", "sp2")]

# hook: Claude 0.06 · Code’ga 0.38 · mana 0.72 · bu 0.96 · buyruqni 1.08 · yozish 1.46 · orqali 1.78 · siz 2.26 ·
#   limitingizni 2.48 · ancha 3.02 · tejab 3.30 · qolasiz 3.58
TITLE_WORDS = [0.03, 0.10]
BOX_GROW = (0.12, 0.29)
BOX_TEXT = (0.27, 0.45)
HOOK_IN = 0.08                           # the Claude Code card fades in under the title
SLASH_TYPE = (1.06, 1.34)                # "buyruqni": "/ad" types
TEASE = 1.44                             # "yozish": the rest of the name hides behind a frosted "?" pill
LIM_RISE = (0.10, 2.44)                  # the limit races up (amber -> red)
LIM_RING = 2.46                          # "limitingizni"
LIM_DRAIN = (3.00, 3.56)                 # "ancha tejab": it drains back to green
LIM_OK = 3.56                            # "qolasiz": "✓ tejaladi"
# adv: Uni 4.20 · nomi 4.40 · /advisor 4.66
PILL_BURST = 4.62
ADV_TYPE = (4.66, 4.98)
SUGGEST = 4.72                           # autocomplete rows drop in
ADV_RING = 5.00
# q: Xoʻp 5.54 · bu 5.72 · oʻzi 5.86 · qanaqa 6.00 · ishlaydi 6.30
QMARK = 5.98
# ch1: Arzon 6.88 · model 7.18 · misol 7.53 · uchun 7.83 · Sonnet 8.06
PRICE_RING = 7.40                        # a ring round the one "$" (arzon)
SONNET_TAG = 8.04                        # "Sonnet": the "Ishchi" tag stamps on
# tk1: oʻzi 8.67 · oson 8.97 · vazifalarni 9.55 · bajaradi 10.11 · Fayllar 10.59 · nomini 11.11 · oʻzgartirish 11.41 ·
#   faylni 12.03 · oʻqish 12.37 · qanaqadir 12.97 · tugmani 13.73 · rangini 14.17 · oʻzgartirish 14.51
TASKROW = (8.95, 9.22)                   # "oson": the card grows an "Oson vazifalar" row
TASK_CHIPS = [9.53, 9.63, 9.73]          # "vazifalarni"
PUSH_WORK = (10.50, 10.82)               # "Fayllar": push to the Sonnet terminal
ROW_T = [11.09, 12.01, 13.71]            # each tool line lands on its object word
RENAME = (11.40, 11.82)                  # "oʻzgartirish": utils.js -> helpers.js retypes
READ = (12.35, 12.74)                    # "oʻqish": the read bar runs
RECOLOR = (14.15, 14.40)                 # "rangini": the button flips grey -> orange
ROW_OK = [11.95, 12.80, 14.52]
# sp1: Va 15.17 · qachonki 15.29 · qiyin 15.73 · vazifa 16.01 · kelsa 16.41 · u 16.85 · avtomatik 17.07 · tarzda 17.57 ·
#   Opus 18.01 · modelini 18.31 · chaqiradi 18.69
TASK2_TYPE = (15.15, 15.62)
HARD = 15.71                             # "qiyin": the red tag thumps in, the card shakes
ADV_LINE = 17.05                         # "avtomatik": "● advisor → Opus 5.5" + spinner
OPUS_IN = (17.99, 18.31)                 # "Opus": the Opus box slides in
PULSE = (18.67, 18.97)                   # "chaqiradi": a pulse runs Sonnet -> Opus
OPUS_ON = 18.97
# tk2: Misol 19.25 · database 19.69 · qanaqa 20.05 · ishlashi 20.35 · kerak 20.69 · yangi 21.05 · funksiyani 21.29 ·
#   siz 21.69 · qanaqa 21.89 · qoʻshmoqchisiz 22.13 · hammasini 22.73 · planlashtiradi 23.27
TABLES = [19.67, 19.79]                  # "database": users, orders
LINK1 = (20.33, 20.62)                   # "ishlashi"
NEWTAB = 21.03                           # "yangi": a dashed "+ yangi" table
NEWTAB_FILL = 21.27                      # "funksiyani": it fills in as payments + its link draws
LINK2 = (21.32, 21.62)
PLAN_T = [22.71, 22.99, 23.27]           # "hammasini planlashtiradi": three steps type, ✓ each
PLAN_OK = 23.72
# cu: Va 24.08 · bu 24.22 · yerda 24.38 · Opus 24.80 · modeli 25.08 · xuddi 25.38 · menejer 25.76 · sifatida 26.20
CHIP_IN = (24.78, 25.10)                 # "Opus": the Opus / Menejer chip drops in on top
XUDDI = 25.38 - 1 / FPS
MENEJER = 25.76 - 1 / FPS
# tk3: Shu 27.16 · muhim 27.90 · vazifalar 28.16 · savollarda 28.86 · Opusdan 29.56 · a 30.24 · oddiy 30.40 ·
#   ishlar 30.58 · uchun 30.86 · Sonnetdan 31.30 · foydalanasiz 31.80
OPUS_CHIPS = [27.88, 28.14, 28.84]       # "muhim", "vazifalar", "savollarda"
OPUS_RING = 29.54
SON_CHIPS = [30.38, 30.56, 30.74]        # "oddiy ishlar uchun"
SON_RING = 31.28
BARS = (31.78, 32.28)                    # "foydalanasiz": all-Opus fills red, advisor stops short
SAVED = 32.30
# sp2: Ishlatish 32.64 · Claude’ga 33.76 · oʻtib 34.44 · /advisor 34.94 · deb 35.68 · yozasiz 35.84 · va 36.32 ·
#   Opus 36.52 · modelini 36.80 · tanlaysiz 37.16 · boʻldi 37.68
CL_TYPE = (33.74, 34.10)                 # "Claude’ga": `claude` types in the shell
WELCOME = 34.42                          # "oʻtib": enter, Claude Code's welcome box
CMD_TYPE = (34.92, 35.40)                # "/advisor"
MENU_IN = 35.82                          # "yozasiz": enter, the advisor menu opens
HL_STEPS = [(35.82, 0), (36.30, 1), (36.50, 2)]   # the highlight walks down to Opus on "Opus"
PICKED = 37.14                           # "tanlaysiz": ✓, the status line reads "advisor: Opus 5.5"
DONE = 37.66                             # "boʻldi": the stamp

# sounds: (time, kind, peak dB, pan); the voice peaks at about -1.5 dB. Dense like the reference (reels only).
SFX = [
    (0.02, "whoosh", -27, 0.0), (SLASH_TYPE[0], "typing", -31, 0.0), (TEASE, "pop", -28, 0.1),
    (LIM_DRAIN[0], "sweep", -30, 0.0), (LIM_OK, "ding", -28, 0.2),
    (C_ADV, "whoosh", -27, 0.0), (ADV_TYPE[0] + 0.02, "typing", -31, 0.0),
    (QMARK, "pop", -28, 0.35),
    (C_CH1, "whoosh", -26, 0.0), (SONNET_TAG, "clunk", -27, 0.3),
    (C_TK1, "whoosh", -27, 0.0), (TASK_CHIPS[0], "ticks", -31, 0.0), (PUSH_WORK[0], "whoosh", -28, 0.0),
    (ROW_OK[0], "tick", -30, 0.0), (ROW_OK[1], "tick", -30, 0.0), (RECOLOR[0], "pop", -29, 0.25),
    (ROW_OK[2], "ding", -28, 0.0),
    (C_SP1, "whoosh", -27, 0.0), (HARD + 0.02, "thump", -26, 0.0),
    (PULSE[0], "sweep", -30, 0.1), (OPUS_ON, "ding", -28, 0.3),
    (C_TK2, "whoosh", -27, 0.0), (TABLES[0], "pop", -29, 0.0), (NEWTAB_FILL, "pop", -29, 0.2),
    (PLAN_T[0], "typing", -31, 0.0), (PLAN_OK, "ding", -28, 0.0),
    (C_CU, "whoosh", -27, 0.0), (CHIP_IN[1] - 0.04, "pop", -28, 0.0), (MENEJER, "pop", -27, 0.0),
    (C_TK3, "whoosh", -27, 0.0), (OPUS_CHIPS[0], "ticks", -31, 0.0),
    (SAVED, "kaching", -27, 0.2),
    (C_SP2, "whoosh", -27, 0.0), (CL_TYPE[0], "typing", -31, 0.0), (CMD_TYPE[0], "typing", -31, 0.0),
    (MENU_IN, "pop", -29, 0.0), (PICKED, "click", -25, 0.0),
    (DONE, "clunk", -25, 0.2)]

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
AMBER = (232, 168, 56)
GREEN_DK = (92, 196, 120)         # green on the terminal
TAG_BG, TAG_INK = (250, 232, 222), (178, 84, 52)   # Claude's soft orange tag
SONNET_C = (128, 116, 100)        # Sonnet's lane colour: Claude's warm grey-brown (Opus keeps the orange)

SPLIT_BOX = (117.0, 240.0, 846.0)          # x, top, width (heights come from each card)
HOOK_BOX = (138.0, 480.0, 804.0)           # hook (split): the Claude Code card under the title, y 480-927
CH_SHIFT = 270.0                           # the chapter block is centred
CH_BOX = (117.0, 525.0 + CH_SHIFT, 846.0)
TAKE_CY = 900.0                            # takeover cards are centred on this line; the caption goes under
TAKE_X, TAKE_W = 90.0, 900.0
WIN = (78.0, 1300.0, 924.0)                # the rounded window his footage sits in (runs off the bottom)
WIN_R = 60.0
CAP_SPLIT = 1045.0

S_SPLIT = 1.0                              # his footage 1:1 (standing rule)
RAW_EDGE = 500.0                           # source row on the window's top edge (just above the brows)
OX_SPLIT = 540 - 580 * S_SPLIT             # reel6 head centre median x 580 (head.json; he sways 514..675)
OY_SPLIT = WIN[1] - RAW_EDGE * S_SPLIT
CAP_FULL = 1000.0                          # captions on his full video sit below the neck

MATTE_ROWS = 720

# per sentence: (n_words, accent word indices[, glitch word indices]); "SPECIAL" words are drawn by their own scene
PHRASE_PLAN = [
    [(2, []), (3, [2]), (2, []), (2, [1]), (3, [1])],
    [(2, []), (1, [0])],
    [(3, []), (2, [0])],
    [(2, [0]), (3, [2]), (2, [1]), (2, [])],
    [(2, [0]), (1, []), (2, [1]), (1, []), (2, [1]), (1, [])],
    [(2, []), (3, [0], [0]), (2, [1]), (1, []), (2, [0]), (1, [])],
    [(2, []), (1, [0]), (3, []), (2, [1]), (2, []), (1, []), (1, []), (1, [0])],
    [(3, []), (2, [0]), ("SPECIAL", 4)],
    [(3, []), (2, [0]), (2, []), (1, [0]), (3, [1]), (2, []), (1, [0]), (1, [])],
    [(3, []), (3, [1]), (2, [0]), (1, []), (3, [1]), (1, []), (1, [0])],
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
TF["monob"] = skia.Typeface.MakeFromFile(next(p for p in ("/System/Library/Fonts/SFNSMono.ttf",
                                                          "C:/Windows/Fonts/consolab.ttf") if os.path.exists(p)))
TF["mono"] = skia.Typeface.MakeFromFile(next(p for p in ("/System/Library/Fonts/SFNSMono.ttf",
                                                         "C:/Windows/Fonts/consola.ttf") if os.path.exists(p)))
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




# ---------------------------------------------------------------- small Claude pieces (reel3)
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


# ---------------------------------------------------------------- the model card (reel3's design; Sonnet here)
MODELS = {"S": ("Sonnet", "5.5", "Ishchi", "Oson va arzon vazifalar uchun", (5, 3, 1))}
MODEL_H = 470.0
TASK_H = 150.0
TASK_NAMES = ["Fayl nomi", "Faylni oʻqish", "Tugma rangi"]
CARD_T0 = {"S": C_CH1}


def model_h(m, t):
    return MODEL_H + (TASK_H * ease_out_cubic(prog(t, TASKROW)) if m == "S" else 0.0)


def meter(c, x, y, n, of, t0, t, rgb=ACCENT):
    for i in range(of):
        on = t >= t0 + i * 0.045 and i < n
        c.drawRRect(rrect(x + i * 98, y, 88, 16, 8), paint(LIGHT_GREY))
        if on:
            k = ease_out_cubic((t - (t0 + i * 0.045)) / 0.14)
            c.drawRRect(rrect(x + i * 98, y, 88 * k, 16, 8), paint(rgb))


def stamp_k(t, t0, s0=1.6):
    """a stamp-like arrival: s0 -> 1 in 0.12 s (ease-in), a small rebound, quick fade-in"""
    k = clamp((t - t0) / 0.12)
    s = lerp(s0, 1.0, ease_in_cubic(k)) if k < 1 else 1.0 + bump(t, t0 + 0.12, 0.05, 0.18)
    return s, smooth(k / 0.5)


def task_chip(c, x, y, name, size=23, done=False, rgb=ACCENT, a=1.0):
    """a task pill: an empty (or ✓) circle and the task's name; returns its width"""
    w = tw(name, "uisb", size) + size * 2.9
    h = size * 2.26
    c.drawRRect(rrect(x, y, w, h, h / 2), paint(WHITE, a))
    c.drawRRect(rrect(x, y, w, h, h / 2), stroke(rgb if done else HAIR, 2.0, a))
    cx, cy, r = x + size * 1.05, y + h / 2, size * 0.48
    if done:
        c.drawCircle(cx, cy, r, paint(rgb, a))
        check_mark(c, cx, cy, r * 1.3, WHITE, a, width=size * 0.13)
    else:
        c.drawCircle(cx, cy, r, stroke((196, 190, 180), 2.0, a))
    text(c, name, x + size * 1.85, y + h / 2 + size * 0.36, "uisb", size, INK, a)
    return w


def chip_w(name, size=23):
    return tw(name, "uisb", size) + size * 2.9


def card_model(c, t, m):
    name, ver, tag, role, (sp, pw, pr) = MODELS[m]
    bh = model_h(m, t)
    t0 = CARD_T0[m] + 0.22
    card_frame(c, 846, bh, t, fill=CREAM, chrome=False)
    claude_mark(c, 62, 70, 22)
    text(c, "Claude", 94, 80, "uisb", 26, (70, 66, 60))
    if t >= SONNET_TAG:                                   # "Sonnet": the role tag stamps on
        tg_w = tw(tag, "uisb", 22) + 36
        s, a = stamp_k(t, SONNET_TAG)
        scaled(c, 806 - tg_w / 2, 71, s, a, lambda: (c.drawRRect(rrect(806 - tg_w, 50, tg_w, 42, 21), paint(TAG_BG)),
                                                     text(c, tag, 806 - tg_w + 18, 78, "uisb", 22, TAG_INK)))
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
    ring(c, t, PRICE_RING, (226, 462 - 44, tw("$", "bold", 34) + 8, 42), ACCENT, 10)   # arzon: one "$"
    if m == "S" and t >= TASKROW[0]:                      # "oson vazifalarni": the task row grows
        c.save()
        c.clipRect(skia.Rect.MakeXYWH(0, 0, 846, bh))
        c.drawRect(skia.Rect.MakeXYWH(40, MODEL_H - 6, 766, 1.4), paint(HAIR))
        text(c, "Oson vazifalar", 40, MODEL_H + 44, "uim", 25, (92, 88, 80))
        x = 40.0
        for i, nm in enumerate(TASK_NAMES):
            w = chip_w(nm)
            if t >= TASK_CHIPS[i]:
                s, a = pop_k(t, TASK_CHIPS[i], 0.24, 0.5)
                scaled(c, x + w / 2, MODEL_H + 94, s, a, lambda x=x, nm=nm: task_chip(c, x, MODEL_H + 68, nm))
            x += w + 16
        c.restore()


def stamp(c, t, t0, cx, cy, label, icon="star", rgb=ACCENT, fill=(253, 240, 233), size=34.0):
    """a rubber stamp that slams in (1.7 -> 1) at a tilt (reel3's TAVSIYA stamp, any label)"""
    k = clamp((t - t0) / 0.13)
    s = lerp(1.7, 1.0, ease_in_cubic(k)) if k < 1 else 1.0 + bump(t, t0 + 0.13, 0.05, 0.18)
    a = smooth(k / 0.5)
    w = tw(label, "xb", size) + size * 2.7
    h = size * 2.12
    c.save()
    c.translate(cx, cy)
    c.rotate(-9)
    c.scale(s, s)
    c.saveLayer(None, skia.Paint(Alphaf=a))
    c.drawRRect(rrect(-w / 2, -h / 2 + 8, w, h, 14), blur_paint((0, 0, 0), 0.25, 12))
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, 14), paint(fill))
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, 14), stroke(rgb, 4.0))
    ix = -w / 2 + size * 1.12
    if icon == "star":
        c.drawPath(star_path(ix, 0, size * 0.44), paint(rgb))
    else:
        check_mark(c, ix, 0, size * 1.05, rgb, width=size * 0.17)
    text(c, label, -w / 2 + size * 1.88, size * 0.35, "xb", size, rgb)
    c.restore()
    c.restore()


# ---------------------------------------------------------------- Claude Code pieces
def tool_dot(c, x, y, state, t, a=1.0):
    """Claude Code's ● before a tool call: blinking while it runs, green when done, orange for the advisor"""
    if state == "run":
        c.drawCircle(x, y, 7.5, paint(TERM_TXT, a * (0.35 + 0.65 * (0.5 + 0.5 * math.cos(t * 10)))))
    else:
        c.drawCircle(x, y, 7.5, paint(GREEN_DK if state == "ok" else ACCENT_DK, a))


def elbow(c, x, base, rgb=TERM_DIM, a=1.0):
    """Claude Code's ⎿ (not in the mono fonts)"""
    p = skia.Path()
    p.moveTo(x, base - 20)
    p.lineTo(x, base - 6)
    p.lineTo(x + 15, base - 6)
    c.drawPath(p, stroke(rgb, 2.2, a, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))


def lim_rgb(f):
    return GREEN_DK if f < 0.5 else AMBER if f < 0.75 else RED_DK


def seg_bar(c, x, y, w, h, frac, n, rgb_fn, a=1.0, off=(58, 55, 51), gap=4.0, r=3.0):
    """a flat segmented meter; rgb_fn(i) gives cell i's colour"""
    cw = (w - gap * (n - 1)) / n
    for i in range(n):
        cx = x + i * (cw + gap)
        c.drawRRect(rrect(cx, y, cw, h, r), paint(off, a))
        k = clamp(frac * n - i)
        if k > 0:
            c.drawRRect(rrect(cx, y, cw * k, h, min(r, cw * k / 2)), paint(rgb_fn(i), a))


def status_line(c, base, left, right, right_rgb=TERM_DIM, size=20.0):
    text(c, left, 30, base, "mono", size, TERM_DIM)
    text(c, right, 816 - tw(right, "mono", size), base, "mono", size, right_rgb)


def input_box(c, y, h=70.0):
    c.drawRRect(rrect(24, y, 798, h, 10), stroke((70, 66, 62), 1.6))


def tease_pill(c, t, x, y, w, h, qsize, gone=None):
    """the rest of the command hidden behind a frosted pill with a "?" (the hook's tease); it bursts at `gone`"""
    s, a = pop_k(t, TEASE, 0.24, 0.6)
    if gone is not None and t >= gone:
        k = clamp((t - gone) / 0.14)
        s *= 1 + 0.5 * ease_out_cubic(k)
        a *= 1 - k
    if a <= 0.003:
        return

    def _d():
        rr = rrect(x, y, w, h, h * 0.28)
        c.drawRRect(rr, paint((62, 58, 54)))
        c.save()
        c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        for i in range(5):                                     # blurred "letters" under the frost
            c.drawRRect(rrect(x + w * 0.12 + i * w * 0.155, y + h * 0.3, w * 0.11, h * 0.4, h * 0.08),
                        blur_paint((150, 142, 132), 0.55, h * 0.06))
        u = ((t * 0.8) % 1.5) - 0.25                           # a shimmer sweeps across
        g = skia.GradientShader.MakeLinear([skia.Point(x + w * (u - 0.35), 0), skia.Point(x + w * (u + 0.35), 0)],
                                           [col(WHITE, 0), col(WHITE, 0.16), col(WHITE, 0)])
        c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), skia.Paint(Shader=g))
        c.restore()
        c.drawRRect(rr, stroke((96, 90, 84), 1.6))
        ctext(c, "?", x + w / 2, y + h / 2 + qsize * 0.36, "xb", qsize, ACCENT_DK)
    scaled(c, x + w / 2, y + h / 2, s, a, _d)


def draw_poly(c, pts, k, p):
    """the first fraction k of a polyline"""
    if k <= 0:
        return
    lens = [math.dist(a, b) for a, b in zip(pts, pts[1:])]
    left = sum(lens) * clamp(k)
    path = skia.Path()
    path.moveTo(*pts[0])
    for (a, b), ln in zip(zip(pts, pts[1:]), lens):
        if left >= ln:
            path.lineTo(*b)
            left -= ln
        else:
            u = left / ln if ln > 0 else 0
            path.lineTo(lerp(a[0], b[0], u), lerp(a[1], b[1], u))
            break
    c.drawPath(path, p)


# ---------------------------------------------------------------- hook: Claude Code, "/ad" + a hidden name, the limit
HOOK_H = 486.0


def lim_hook(t):
    if t < LIM_DRAIN[0]:
        return lerp(0.58, 0.88, ease_in_out_cubic(prog(t, LIM_RISE)))
    return lerp(0.88, 0.34, ease_out_cubic(prog(t, LIM_DRAIN)))


def card_hook(c, t):
    card_frame(c, 846, HOOK_H, t, dark=True, title="claude — ~/my-app")
    term_head(c, 70, t)
    input_box(c, 180, 72)
    text(c, ">", 44, 228, "mono", 26, TERM_DIM)
    s, typing = typed("/ad", t, SLASH_TYPE)
    text(c, s, 74, 228, "mono", 26, ACCENT_DK)
    if t < TEASE:
        caret(c, 74 + tw(s, "mono", 26), 228, 26, t, on=typing)
    else:
        tease_pill(c, t, 74 + tw("/ad", "mono", 26) + 8, 192, 168, 46, 30)
    f = lim_hook(t)
    rgb = lim_rgb(f)
    text(c, "Foydalanish limiti", 30, 306, "uim", 24, TERM_DIM)
    pct = f"{int(round(f * 100))}%"
    text(c, pct, 816 - tw(pct, "uisb", 30), 308, "uisb", 30, rgb)
    seg_bar(c, 30, 326, 786, 34, f, 20, lambda i: rgb)
    ring(c, t, LIM_RING, (30, 326, 786, 34), ACCENT_DK, 10)
    if t >= LIM_OK:
        s, a = pop_k(t, LIM_OK)
        w = tw("limit tejaladi", "uisb", 23) + 36 + 23
        scaled(c, 30 + w / 2, 406, s, a, lambda: pill(c, 30, 384, "limit tejaladi", "uisb", 23, (40, 120, 70), WHITE,
                                                      icon="check", h=44))
    status_line(c, 464, "? for shortcuts", "Sonnet 5.5")


# ---------------------------------------------------------------- adv: "/advisor" types big, autocomplete
ADV_H = 520.0
SUGGEST_ROWS = [("/advisor", "Qiyin ishda Opus’dan maslahat"), ("/add-dir", "Ishchi papka qoʻshish"),
                ("/agents", "Agentlarni boshqarish")]


def card_adv(c, t):
    card_frame(c, 846, ADV_H, t, dark=True, title="claude — ~/my-app")
    c.drawRRect(rrect(24, 78, 798, 124, 12), stroke((96, 90, 84), 2.0))
    text(c, ">", 50, 160, "mono", 54, TERM_DIM)
    n = 3 + int(round(5 * prog(t, ADV_TYPE)))
    s = "/advisor"[:n]
    text(c, s, 104, 160, "mono", 54, ACCENT_DK)
    caret(c, 104 + tw(s, "mono", 54), 160, 54, t, on=ADV_TYPE[0] <= t < ADV_TYPE[1])
    tease_pill(c, t, 104 + tw("/ad", "mono", 54) + 12, 104, 290, 74, 48, gone=PILL_BURST)
    for i, (cmd, desc) in enumerate(SUGGEST_ROWS):
        t_in = SUGGEST + i * 0.06
        if t < t_in:
            continue
        a = fade(t, t_in, 0.12)
        y = 236 + i * 80 + 14 * (1 - ease_out_cubic((t - t_in) / 0.18))
        if i == 0:
            c.drawRRect(rrect(24, y, 798, 70, 12), paint((52, 42, 37), a))
        text(c, cmd, 50, y + 46, "mono", 32, ACCENT_DK if i == 0 else TERM_TXT, a)
        text(c, desc, 292, y + 45, "ui", 25, TERM_TXT if i == 0 else TERM_DIM, a)
    ring(c, t, ADV_RING, (24, 236, 798, 70), ACCENT_DK, 14)
    status_line(c, 498, "? for shortcuts", "Sonnet 5.5")


# ---------------------------------------------------------------- tk1: Sonnet does the easy tasks
WORK_H = 610.0


def card_work(c, t):
    card_frame(c, 846, WORK_H, t, dark=True, title="claude — ~/my-app")
    rows = [("Rename", "utils.js"), ("Read", "src/App.tsx"), ("Update", "Button.css")]
    for i, (tool, arg) in enumerate(rows):
        t_in = ROW_T[i]
        if t < t_in:
            continue
        a = fade(t, t_in, 0.10)
        y = 108 + i * 132 + 10 * (1 - ease_out_cubic((t - t_in) / 0.16))
        ok = t >= ROW_OK[i]
        tool_dot(c, 40, y - 9, "ok" if ok else "run", t, a)
        text(c, tool, 62, y, "monob", 27, TERM_TXT, a)
        x = 62 + tw(tool, "monob", 27)
        text(c, f"({arg})", x, y, "mono", 27, TERM_DIM, a)
        x += tw(f"({arg})", "mono", 27)
        if ok:
            s, pa = pop_k(t, ROW_OK[i], 0.22, 0.4)
            scaled(c, x + 32, y - 9, s, pa * a, lambda x=x, y=y: (c.drawCircle(x + 32, y - 9, 15, paint(GREEN_DK)),
                                                                  check_mark(c, x + 32, y - 9, 20, TERM_BG, width=3.2)))
        rb = y + 52
        elbow(c, 66, rb, a=a)
        if i == 0:                                       # utils.js -> helpers.js (the old name struck, the new typed)
            text(c, "utils.js", 96, rb, "mono", 25, TERM_TXT, a)
            ow = tw("utils.js", "mono", 25)
            k = ease_out_cubic(prog(t, (RENAME[0], RENAME[0] + 0.12)))
            if k > 0:
                c.drawLine(94, rb - 8, 94 + (ow + 4) * k, rb - 8, stroke(RED_DK, 2.6, a))
                text(c, "→", 96 + ow + 16, rb, "mono", 25, TERM_DIM, a * k)
                s2, typing = typed("helpers.js", t, (RENAME[0] + 0.08, RENAME[1]))
                nx = 96 + ow + 16 + tw("→ ", "mono", 25)
                text(c, s2, nx, rb, "mono", 25, GREEN_DK, a)
                if typing:
                    caret(c, nx + tw(s2, "mono", 25), rb, 25, t)
        elif i == 1:                                     # the read bar runs, the line count rolls
            k = ease_in_out_cubic(prog(t, READ))
            seg_bar(c, 96, rb - 22, 300, 18, k, 12, lambda j: ACCENT_DK, a)
            text(c, f"{int(round(120 * k))} qator oʻqildi", 420, rb, "mono", 24, TERM_DIM, a)
        else:                                            # background colour swaps, the live button follows
            k = smooth(prog(t, RECOLOR))
            hexs = "#9CA3AF" if k < 0.5 else "#D97757"
            text(c, "background:", 96, rb, "mono", 25, TERM_DIM, a)
            sx = 96 + tw("background: ", "mono", 25)
            c.drawRRect(rrect(sx, rb - 20, 22, 22, 5), paint(lerp_rgb((156, 163, 175), ACCENT, k), a))
            text(c, hexs, sx + 32, rb, "mono", 25, ACCENT_DK if k >= 0.5 else TERM_TXT, a)
            bx, by = 600.0, y - 48                       # the live preview: a "Yuborish" button
            s, pa = pop_k(t, t_in + 0.06, 0.24, 0.6)

            def _btn(bx=bx, by=by, k=k):
                c.drawRRect(rrect(bx - 14, by - 14, 234, 118, 16), paint((30, 29, 27)))
                c.drawRRect(rrect(bx - 14, by - 14, 234, 118, 16), stroke((58, 55, 51), 1.4))
                rgb = lerp_rgb((156, 163, 175), ACCENT, k)
                c.drawRRect(rrect(bx + 6, by + 14, 166, 62, 31), blur_paint(rgb, 0.45 * k, 12))
                c.drawRRect(rrect(bx + 6, by + 14, 166, 62, 31), paint(rgb))
                ctext(c, "Yuborish", bx + 89, by + 54, "uisb", 25, WHITE)
            scaled(c, bx + 103, by + 45, 1.0 + bump(t, RECOLOR[0], 0.06, 0.28), pa * a, _btn)
    input_box(c, 470, 66)
    text(c, ">", 44, 514, "mono", 24, TERM_DIM)
    c.drawCircle(38, 573, 6, paint(GREEN_DK))
    text(c, "Sonnet 5.5 · ishchi", 54, 580, "mono", 20, TERM_TXT)
    f = lerp(0.12, 0.17, smooth(prog(t, (ROW_T[0], ROW_OK[2]))))
    pct = f"limit {int(round(f * 100))}%"
    text(c, pct, 816 - tw(pct, "mono", 20), 580, "mono", 20, GREEN_DK)
    seg_bar(c, 816 - tw(pct, "mono", 20) - 196, 564, 180, 14, f, 10, lambda j: GREEN_DK)


# ---------------------------------------------------------------- sp1: a hard task, Sonnet calls Opus
CALL_H = 682.0
NODE_W, NODE_H = 330.0, 196.0
NODE_S, NODE_O = (40.0, 196.0), (476.0, 196.0)


def call_shake(t):
    if not HARD <= t < HARD + 0.32:
        return 0.0
    u = t - HARD
    return 13 * math.sin(u * 62) * math.exp(-u * 13)


def draw_node(c, t, x, y, name, ver, role, role_bg, role_ink, active, a=1.0, spin=False):
    rr = rrect(x, y, NODE_W, NODE_H, 18)
    if active:
        c.drawRRect(rr, blur_paint(ACCENT_DK, 0.5 * a, 14, skia.kOuter_BlurStyle))
    c.drawRRect(rr, paint(TERM_ROW, a))
    c.drawRRect(rr, stroke(ACCENT_DK if active else (70, 66, 62), 2.2 if active else 1.6, a))
    claude_mark(c, x + NODE_W - 42, y + 42, 18, t, spin=spin, a=a)
    text(c, name, x + 28, y + 88, "serifD", 54, TERM_TXT, a)
    text(c, ver, x + 28 + tw(name, "serifD", 54) + 10, y + 88, "serifD", 30, TERM_DIM, a)
    rw = tw(role, "uisb", 22) + 36
    c.drawRRect(rrect(x + 28, y + 118, rw, 44, 22), paint(role_bg, a))
    text(c, role, x + 46, y + 147, "uisb", 22, role_ink, a)


def card_call(c, t):
    card_frame(c, 846, CALL_H, t, dark=True, title="claude — ~/my-app")
    input_box(c, 76, 72)
    text(c, ">", 44, 124, "mono", 26, TERM_DIM)
    s, typing = typed("Toʻlov tizimini qoʻsh", t, TASK2_TYPE)
    text(c, s, 74, 124, "mono", 26, TERM_TXT)
    if t < HARD:
        caret(c, 74 + tw(s, "mono", 26), 124, 26, t, on=typing)
    else:                                                # "qiyin": a red tag thumps in
        sk, a = stamp_k(t, HARD, 1.7)
        w = tw("Qiyin", "uisb", 24) + 64
        x0 = 806 - w

        def _tag():
            c.drawRRect(rrect(x0, 88, w, 48, 24), blur_paint(RED, 0.45, 12))
            c.drawRRect(rrect(x0, 88, w, 48, 24), paint(RED))
            c.drawCircle(x0 + 24, 112, 10, stroke(WHITE, 2.4))
            c.drawLine(x0 + 24, 106, x0 + 24, 113, stroke(WHITE, 2.6, StrokeCap=skia.Paint.kRound_Cap))
            c.drawCircle(x0 + 24, 117.5, 1.6, paint(WHITE))
            text(c, "Qiyin", x0 + 44, 121, "uisb", 24, WHITE)
        scaled(c, x0 + w / 2, 112, sk, a, _tag)
    on = t >= OPUS_ON
    draw_node(c, t, *NODE_S, "Sonnet", "5.5", "Ishchi", (70, 62, 54), TERM_TXT, active=not on, a=0.62 if on else 1.0,
              spin=not on and t >= HARD)
    sx, sy = NODE_S[0] + NODE_W, NODE_S[1] + NODE_H / 2
    ox = NODE_O[0]
    if t >= ADV_LINE:                                    # "avtomatik": the advisor slot opens, dashed
        a = fade(t, ADV_LINE, 0.12)
        if not on:
            c.drawLine(sx + 6, sy, ox - 6, sy, stroke(TERM_DIM, 2.4, a, PathEffect=skia.DashPathEffect.Make([10, 8], 0)))
        if t < OPUS_IN[1]:
            c.drawRRect(rrect(*NODE_O, NODE_W, NODE_H, 18),
                        stroke((96, 90, 84), 2.0, a * (1 - prog(t, OPUS_IN)),
                               PathEffect=skia.DashPathEffect.Make([14, 10], -t * 40)))
            spinner(c, NODE_O[0] + NODE_W / 2, NODE_O[1] + NODE_H / 2, 20, t, TERM_DIM, a * (1 - prog(t, OPUS_IN)))
    if t >= OPUS_IN[0]:                                  # "Opus": the Opus box slides in (clipped to the card)
        k = ease_out_cubic(prog(t, OPUS_IN))
        c.save()
        c.clipRRect(rrect(0, 0, 846, CALL_H, 21), skia.ClipOp.kIntersect, True)
        draw_node(c, t, NODE_O[0] + 260 * (1 - k), NODE_O[1], "Opus", "5.5", "Maslahatchi", ACCENT, WHITE,
                  active=on, a=smooth(k * 1.6), spin=on)
        c.restore()
    if t >= PULSE[0]:                                    # "chaqiradi": the call runs along the link
        k = ease_in_out_cubic(prog(t, PULSE))
        if on:
            c.drawLine(sx + 6, sy, ox - 6, sy, stroke(ACCENT_DK, 3.2))
            u = ((t - OPUS_ON) * 1.3) % 1
            c.drawCircle(lerp(sx + 6, ox - 6, u), sy, 5, paint(WHITE, 0.8))
        else:
            px = lerp(sx + 6, ox - 6, k)
            c.drawLine(sx + 6, sy, px, sy, stroke(ACCENT_DK, 3.2))
            c.drawCircle(px, sy, 11, blur_paint(ACCENT_DK, 0.7, 6))
            c.drawCircle(px, sy, 6.5, paint(WHITE))
    if t >= ADV_LINE:
        a = fade(t, ADV_LINE, 0.10)
        tool_dot(c, 40, 452, "adv" if on else "run", t, a)
        text(c, "advisor", 62, 461, "monob", 26, TERM_TXT, a)
        text(c, " → Opus 5.5", 62 + tw("advisor", "monob", 26), 461, "mono", 26, ACCENT_DK, a)
        if not on:
            spinner(c, 62 + tw("advisor → Opus 5.5", "mono", 26) + 34, 452, 11, t, TERM_DIM, a)
        else:
            elbow(c, 66, 512)
            s2, _ = typed("Opus reja tuzmoqda…", t, (OPUS_ON + 0.04, OPUS_ON + 0.34))
            text(c, s2, 96, 512, "mono", 25, TERM_DIM)
    input_box(c, 552, 66)
    text(c, ">", 44, 596, "mono", 24, TERM_DIM)
    if on:
        lab = "Opus 5.5 · advisor"
        s, pa = pop_k(t, OPUS_ON, 0.24, 0.7)
        wl = tw(lab, "mono", 20)
        text(c, "? for shortcuts", 30, 660, "mono", 20, TERM_DIM)
        scaled(c, 816 - wl / 2, 653, s, 1.0, lambda: text(c, lab, 816 - wl, 660, "mono", 20, ACCENT_DK))
        ring(c, t, OPUS_ON + 0.06, (816 - wl - 4, 636, wl + 8, 32), ACCENT_DK, 10)
    else:
        status_line(c, 660, "? for shortcuts", "Sonnet 5.5")


# ---------------------------------------------------------------- tk2: Opus plans (database, the new feature, steps)
PLANB_H = 760.0
TBW, TBY = 230.0, 146.0
TABS = [("users", [("id", "int"), ("email", "text"), ("ism", "text")], 40.0),
        ("orders", [("id", "int"), ("user_id", "int"), ("summa", "int")], 308.0),
        ("payments", [("id", "int"), ("order_id", "int"), ("holat", "text")], 576.0)]
ROW_Y0, ROW_DY = TBY + 44, 44.0
TBH = 44 + 3 * ROW_DY + 10
PLAN_LINES = ["payments jadvalini qoʻshish", "/api/checkout endpoint", "Toʻlov tugmasi va testlar"]


def table(c, name, rows, x, a=1.0, new=False):
    rr = rrect(x, TBY, TBW, TBH, 14)
    c.drawRRect(rrect(x, TBY + 6, TBW, TBH, 14), blur_paint((0, 0, 0), 0.10 * a, 10))
    c.drawRRect(rr, paint(WHITE, a))
    c.save()
    c.clipRRect(rr, skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeXYWH(x, TBY, TBW, 44), paint(TAG_BG if new else CREAM_2, a))
    c.restore()
    c.drawRRect(rr, stroke(ACCENT if new else HAIR, 2.0, a))
    text(c, name, x + 16, TBY + 30, "uisb", 23, TAG_INK if new else INK, a)
    if new:
        w = tw("YANGI", "uisb", 15) + 16
        c.drawRRect(rrect(x + TBW - w - 10, TBY + 12, w, 22, 11), paint(ACCENT, a))
        text(c, "YANGI", x + TBW - w - 2, TBY + 28, "uisb", 15, WHITE, a)
    for j, (fld, typ) in enumerate(rows):
        yb = ROW_Y0 + j * ROW_DY + 29
        text(c, fld, x + 16, yb, "mono", 20, INK, a)
        text(c, typ, x + TBW - 16 - tw(typ, "mono", 20), yb, "mono", 20, (168, 162, 150), a)
        if j < 2:
            c.drawRect(skia.Rect.MakeXYWH(x + 12, ROW_Y0 + (j + 1) * ROW_DY, TBW - 24, 1.0), paint(HAIR, a))


def link_pts(i):
    """table i's id row -> table i+1's foreign-key row (row 1), an elbow through the gap"""
    x0 = TABS[i][2] + TBW
    x1 = TABS[i + 1][2]
    y0, y1 = ROW_Y0 + 0.5 * ROW_DY, ROW_Y0 + 1.5 * ROW_DY
    xm = (x0 + x1) / 2
    return [(x0, y0), (xm, y0), (xm, y1), (x1, y1)]


def card_planb(c, t):
    card_frame(c, 846, PLANB_H, t, fill=CREAM, chrome=False)
    claude_mark(c, 62, 66, 21, t, spin=t < PLAN_OK)
    text(c, "Opus", 94, 80, "serifD", 44, INK)
    text(c, "5.5", 94 + tw("Opus", "serifD", 44) + 10, 80, "serifD", 28, (168, 162, 150))
    tg_w = tw("Reja", "uisb", 22) + 36
    c.drawRRect(rrect(806 - tg_w, 46, tg_w, 42, 21), paint(TAG_BG))
    text(c, "Reja", 806 - tg_w + 18, 74, "uisb", 22, TAG_INK)
    text(c, "Database", 40, 130, "uim", 21, GREY, fade(t, TABLES[0] - 0.08))
    for i in range(2):
        if t >= TABLES[i]:
            s, a = pop_k(t, TABLES[i], 0.26, 0.5)
            nm, rows, x = TABS[i]
            scaled(c, x + TBW / 2, TBY + TBH / 2, s, a, lambda nm=nm, rows=rows, x=x: table(c, nm, rows, x))
    x2 = TABS[2][2]
    if NEWTAB <= t:                                      # "yangi funksiyani": a dashed slot, then the new table
        k = smooth(prog(t, (NEWTAB_FILL, NEWTAB_FILL + 0.14)))
        s, a = pop_k(t, NEWTAB, 0.24, 0.6)

        def _slot():
            c.drawRRect(rrect(x2, TBY, TBW, TBH, 14), stroke(ACCENT, 2.4, 1 - k,
                                                              PathEffect=skia.DashPathEffect.Make([12, 9], -t * 30)))
            ctext(c, "+ yangi", x2 + TBW / 2, TBY + TBH / 2 + 10, "uisb", 28, ACCENT, 1 - k)
        scaled(c, x2 + TBW / 2, TBY + TBH / 2, s, a, _slot)
        if k > 0:
            sk = 1.0 + bump(t, NEWTAB_FILL, 0.05, 0.24)
            scaled(c, x2 + TBW / 2, TBY + TBH / 2, sk, k, lambda: table(c, *TABS[2][:2], x2, new=True))
    pen = stroke(ACCENT, 3.0, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    for i, span in enumerate((LINK1, LINK2)):
        k = ease_in_out_cubic(prog(t, span))
        pts = link_pts(i)
        draw_poly(c, pts, k, pen)
        if k > 0:
            c.drawCircle(*pts[0], 5.5, paint(ACCENT))
        if k >= 1:
            c.drawCircle(*pts[-1], 5.5, paint(ACCENT))
    c.drawRect(skia.Rect.MakeXYWH(40, 384, 766, 1.4), paint(HAIR))
    text(c, "Reja", 40, 440, "serifD", 40, INK)
    for i, (line, t_in) in enumerate(zip(PLAN_LINES, PLAN_T)):
        y = 500 + i * 70
        if t < t_in:                                     # skeleton rows wait for the plan to type in
            c.drawCircle(62, y - 10, 19, stroke(HAIR, 2.0))
            c.drawRRect(rrect(100, y - 22, tw(line, "ui", 28) * (0.9 - 0.12 * i), 22, 11), paint(LIGHT_GREY))
            continue
        if t >= t_in + 0.26:
            check_badge(c, t, t_in + 0.26, 62, y - 10, 19, ACCENT)
        else:
            c.drawCircle(62, y - 10, 19, stroke((196, 190, 180), 2.0, fade(t, t_in - 0.04)))
            ctext(c, str(i + 1), 62, y - 1, "uisb", 22, GREY, fade(t, t_in - 0.04))
        s, _ = typed(line, t, (t_in, t_in + 0.22))
        text(c, s, 100, y, "mono" if line.startswith("/") else "ui", 28, INK)
    if t >= PLAN_OK:
        s, a = pop_k(t, PLAN_OK)
        lab = "Reja tayyor"
        w = tw(lab, "uisb", 24) + 36 + 24
        scaled(c, 806 - w / 2, 708, s, a, lambda: pill(c, 806 - w, 686, lab, "uisb", 24, ACCENT, WHITE, icon="check",
                                                     h=46))


# ---------------------------------------------------------------- cu: the Opus / Menejer chip on top
MGR = (250.0, 200.0, 580.0, 124.0)                       # x, y, w, h in frame px (above his hair, out of IG's bar)


def mgr_chip(c, t):
    if t < CHIP_IN[0]:
        return
    x, y, w, h = MGR
    k = clamp((t - CHIP_IN[0]) / (CHIP_IN[1] - CHIP_IN[0]))
    dy = -230 * (1 - ease_out_back(k, 1.4))
    a = smooth(k / 0.4)
    c.save()
    c.translate(x, y + dy)
    if a < 0.998:
        c.saveLayer(None, skia.Paint(Alphaf=a))
    card_frame(c, w, h, t, fill=CREAM, chrome=False)
    claude_mark(c, 58, h / 2, 26)
    text(c, "Opus", 100, h / 2 + 20, "serifD", 58, INK)
    text(c, "5.5", 100 + tw("Opus", "serifD", 58) + 10, h / 2 + 20, "serifD", 32, (168, 162, 150))
    mg = t >= MENEJER
    lab = "Menejer" if mg else "Maslahatchi"
    tg_w = tw(lab, "uisb", 26) + 40
    s, pa = stamp_k(t, MENEJER, 1.5) if mg else (1.0, 1.0)

    def _tag():
        c.drawRRect(rrect(w - 28 - tg_w, h / 2 - 25, tg_w, 50, 25), paint(ACCENT if mg else TAG_BG))
        text(c, lab, w - 28 - tg_w + 20, h / 2 + 9, "uisb", 26, WHITE if mg else TAG_INK)
    scaled(c, w - 28 - tg_w / 2, h / 2, s, pa, _tag)
    if a < 0.998:
        c.restore()
    c.restore()


# ---------------------------------------------------------------- tk3: two lanes, then the limit payoff
LANES_H = 800.0
LANE_Y = {"O": 116.0, "S": 316.0}
LANE_H = 180.0
LANE_TASKS = {"O": ["Arxitektura", "Database", "Savol"], "S": ["Fayl nomi", "Oʻqish", "Tugma rangi"]}
LANE_T = {"O": OPUS_CHIPS, "S": SON_CHIPS}
CHIP_SIZE = 22.0


def lane_slots(m):
    x = 292.0
    out = []
    for nm in LANE_TASKS[m]:
        out.append(x)
        x += chip_w(nm, CHIP_SIZE) + 10
    return out


def card_lanes(c, t):
    card_frame(c, 846, LANES_H, t, fill=CREAM, chrome=False)
    claude_mark(c, 58, 66, 20)
    text(c, "Advisor rejimi", 90, 77, "uisb", 28, INK)
    lab = "/advisor"
    lw = tw(lab, "mono", 22) + 28
    c.drawRRect(rrect(806 - lw, 46, lw, 42, 10), paint(CREAM_2))
    text(c, lab, 806 - lw + 14, 74, "mono", 22, TAG_INK)
    lanes = (("O", "Opus", "Menejer", ACCENT, WHITE, ACCENT),
             ("S", "Sonnet", "Ishchi", (236, 229, 218), SONNET_C, SONNET_C))
    for m, name, role, rbg, rink, rgb in lanes:
        y = LANE_Y[m]
        c.drawRRect(rrect(24, y, 798, LANE_H, 20), paint(WHITE))
        c.drawRRect(rrect(24, y, 798, LANE_H, 20), stroke(HAIR, 1.6))
        c.drawRRect(rrect(24, y + 22, 6, LANE_H - 44, 3), paint(rgb))
        text(c, name, 52, y + 84, "serifD", 52, INK)
        rw = tw(role, "uisb", 21) + 34
        c.drawRRect(rrect(52, y + 106, rw, 40, 20), paint(rbg))
        text(c, role, 69, y + 133, "uisb", 21, rink)
        c.drawRect(skia.Rect.MakeXYWH(274, y + 24, 1.2, LANE_H - 48), paint(HAIR))
    for m, name, role, rbg, rink, rgb in lanes:          # chips after both lanes, so they fly over them
        y = LANE_Y[m]
        for nm, sx, t_in in zip(LANE_TASKS[m], lane_slots(m), LANE_T[m]):
            if t < t_in:
                continue
            k = ease_out_cubic((t - t_in) / 0.30)
            cw = chip_w(nm, CHIP_SIZE)
            x = lerp(423 - cw / 2, sx, k)
            yy = lerp(LANES_H + 40, y + LANE_H / 2 - CHIP_SIZE * 1.13, k)
            scaled(c, x + cw / 2, yy + CHIP_SIZE * 1.13, lerp(0.7, 1.0, k), smooth(k / 0.3),
                   lambda x=x, yy=yy, nm=nm, t_in=t_in, rgb=rgb: task_chip(c, x, yy, nm, CHIP_SIZE,
                                                                          done=t >= t_in + 0.34, rgb=rgb))
    ring(c, t, OPUS_RING, (24, LANE_Y["O"], 798, LANE_H), ACCENT, 22)
    ring(c, t, SON_RING, (24, LANE_Y["S"], 798, LANE_H), SONNET_C, 22)
    # the limit payoff: everything on Opus fills red, the advisor split stops far short
    c.drawRect(skia.Rect.MakeXYWH(40, 528, 766, 1.4), paint(HAIR))
    text(c, "Limit sarfi", 40, 580, "uim", 24, GREY)
    k = ease_out_cubic(prog(t, BARS))
    text(c, "Hammasi Opus’da", 40, 645, "ui", 25, INK)
    seg_bar(c, 330, 622, 476, 30, k, 16, lambda i: RED, off=LIGHT_GREY)
    text(c, "Advisor bilan", 40, 715, "ui", 25, INK)
    seg_bar(c, 330, 692, 476, 30, 0.375 * k, 16, lambda i: SONNET_C if i < 4 else ACCENT, off=LIGHT_GREY)
    if t >= SAVED:
        s, a = pop_k(t, SAVED)
        lab = "limit tejaldi"
        w = tw(lab, "uisb", 23) + 36 + 23
        scaled(c, 806 - w / 2, 707, s, a, lambda: pill(c, 806 - w, 685, lab, "uisb", 23, (40, 140, 80), WHITE,
                                                     icon="check", h=44, glow=True))


# ---------------------------------------------------------------- sp2: how to turn it on
SETUP_H = 682.0
MENU_ROWS = [("Oʻchiq", "Faqat asosiy model"), ("Sonnet 5.5", "Tez maslahatchi"), ("Opus 5.5", "Eng kuchli maslahatchi")]


def hl_row(t):
    r = None
    for i, (t0, row) in enumerate(HL_STEPS):
        if t >= t0:
            prev = HL_STEPS[i - 1][1] if i > 0 else row
            r = lerp(prev, row, ease_out_cubic((t - t0) / 0.12))
    return r


def card_setup(c, t):
    welcome = t >= WELCOME
    card_frame(c, 846, SETUP_H, t, dark=True, title="claude — ~/my-app" if welcome else "Terminal — ~/my-app")
    pr = "~/my-app $ "
    text(c, pr, 30, 100, "mono", 24, GREEN_DK)
    s, typing = typed("claude", t, CL_TYPE)
    text(c, s, 30 + tw(pr, "mono", 24), 100, "mono", 24, TERM_TXT)
    if not welcome:
        caret(c, 30 + tw(pr + s, "mono", 24), 100, 24, t, on=typing)
        return
    sk, a = pop_k(t, WELCOME, 0.24, 0.85)
    scaled(c, 423, 166, sk, a, lambda: term_head(c, 120, t))
    input_box(c, 232, 70)
    text(c, ">", 44, 279, "mono", 26, TERM_DIM, a)
    s, typing = typed("/advisor", t, CMD_TYPE)
    text(c, s, 74, 279, "mono", 26, ACCENT_DK)
    if t < MENU_IN:
        caret(c, 74 + tw(s, "mono", 26), 279, 26, t, on=typing)
    picked = t >= PICKED
    if t >= MENU_IN:
        k = ease_out_cubic(prog(t, (MENU_IN, MENU_IN + 0.18)))
        c.save()
        c.clipRect(skia.Rect.MakeXYWH(0, 318, 846, 268 * k + 2))
        c.drawRRect(rrect(24, 318, 798, 266, 12), stroke((70, 66, 62), 1.6))
        text(c, "Advisor modelini tanlang", 46, 360, "mono", 23, ACCENT_DK)
        hr = hl_row(t)
        if hr is not None:
            c.drawRRect(rrect(36, 380 + hr * 56, 774, 50, 10), paint((52, 42, 37)))
            p = skia.Path()                              # Claude Code's ❯ (not in the mono fonts)
            p.moveTo(52, 396 + hr * 56)
            p.lineTo(61, 405 + hr * 56)
            p.lineTo(52, 414 + hr * 56)
            c.drawPath(p, stroke(ACCENT_DK, 3.0, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))
        for i, (nm, desc) in enumerate(MENU_ROWS):
            yb = 414 + i * 56
            sel = hr is not None and abs(hr - i) < 0.5
            rgb = ACCENT_DK if (picked and i == 2) else TERM_TXT if sel else TERM_DIM
            text(c, f"{i + 1}. {nm}", 80, yb, "mono", 24, rgb)
            text(c, desc, 400, yb, "ui", 22, TERM_TXT if sel else TERM_DIM)
        if picked:
            check_badge(c, t, PICKED, 780, 405 + 2 * 56, 16, ACCENT_DK)
        text(c, "Enter: tanlash · Esc: bekor", 46, 566, "mono", 19, TERM_DIM)
        c.restore()
    lab = "advisor: Opus 5.5" if picked else "advisor: off"
    wl = tw(lab, "mono", 20)
    text(c, "? for shortcuts", 30, 652, "mono", 20, TERM_DIM)
    s2, pa = pop_k(t, PICKED, 0.24, 0.7) if picked else (1.0, 1.0)
    scaled(c, 816 - wl / 2, 645, s2, 1.0, lambda: text(c, lab, 816 - wl, 652, "mono", 20,
                                                        ACCENT_DK if picked else TERM_DIM))
    if picked:
        ring(c, t, PICKED + 0.06, (816 - wl - 4, 628, wl + 8, 32), ACCENT_DK, 10)
    if t >= DONE:
        stamp(c, t, DONE, 470, 456, "BOʻLDI", icon="check", rgb=(40, 150, 85), fill=(234, 250, 238), size=58)


CARD_H = {"hook": HOOK_H, "adv": ADV_H, "work": WORK_H, "call": CALL_H, "planb": PLANB_H, "lanes": LANES_H,
          "setup": SETUP_H}


def card_h(key, t):
    return model_h(key[1], t) if key[0] == "m" else CARD_H[key]


def draw_card(c, key, t):
    if key[0] == "m":
        card_model(c, t, key[1])
    else:
        {"hook": card_hook, "adv": card_adv, "work": card_work, "call": card_call, "planb": card_planb,
         "lanes": card_lanes, "setup": card_setup}[key](c, t)


# ================================================================ chapter heading, hook title, captions
CH_WORD = {"ch1": ("Arzon model", "Sonnet")}
CH_KEY = {"ch1": "mS"}


def draw_chapter(c, t, seg, a=1.0):
    t0 = seg[0]
    head, word = CH_WORD[seg[3]]
    ctext(c, head, 540, 345 + CH_SHIFT, "bold", 84, INK, a * fade(t, t0 + 0.03, 0.10))
    accent_box(c, word, 540, 372 + CH_SHIFT, 92, t, (t0 + 0.10, t0 + 0.27), (t0 + 0.25, t0 + 0.40), a)


def draw_title(c, t):
    a = 1.0
    words = "Limitni tejaydigan".split()
    size = 78.0
    full_s = " ".join(words)
    x = 540 - tw(full_s, "bold", size) / 2
    for wd, t_in in zip(words, TITLE_WORDS):
        text(c, wd, x, 300, "bold", size, INK, a * fade(t, t_in, 0.09))
        x += tw(wd + " ", "bold", size)
    accent_box(c, "buyruq", 540, 322, 96, t, BOX_GROW, BOX_TEXT, a)


CAP_SIZE = 74.0
TAKE_KEYS = {"adv": ["adv"], "tk1": ["mS", "work"], "tk2": ["planb"], "tk3": ["lanes"]}


def caption_style(seg):
    lay = seg[2]
    if lay == "split":
        return CAP_SPLIT, INK, 0.0, False
    if lay == "white":
        return card_bottom(CH_BOX, MODEL_H) + 98, INK, 0.0, False
    if lay == "take":
        hmax = max((MODEL_H + TASK_H) if k == "mS" else card_h(k, 0) for k in TAKE_KEYS[seg[3]])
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


def draw_close_cu(c, t):
    """"xuddi" (white serif italic) over "MENEJER" (yellow, glowing), under the chin"""
    if t >= XUDDI:
        ctext(c, "xuddi", 540, 1016, "serif", 92, WHITE, fade(t, XUDDI), sh=0.6, halo=0.5)
    if t >= MENEJER:
        big_word(c, t, MENEJER, "MENEJER", 1160, 150)


QBUB = (905.0, 640.0)                    # the "?" on the wall right of his head (his head never reaches x 820)


def qmark(c, t):
    if t < QMARK:
        return
    s, pa = pop_k(t, QMARK, 0.28, 0.3, 2.6)
    wob = 9 * math.sin((t - QMARK) * 9.0) * math.exp(-(t - QMARK) * 1.2)
    qx, qy = QBUB

    def _q():
        c.save()
        c.translate(qx, qy)
        c.rotate(wob)
        c.drawCircle(0, 6, 60, blur_paint((0, 0, 0), 0.35, 12))
        c.drawCircle(0, 0, 60, paint(ACCENT))
        ctext(c, "?", 0, 29, "xb", 86, WHITE)
        c.restore()
    scaled(c, qx, qy, s, pa, _q)


# ================================================================ scenes
def draw_split(c, t, seg, vid, frame, fi):
    c.drawImage(plate(), 0, 0)
    draw_window(c, vid, frame, fi)
    name = seg[3]
    if name == "hook":
        draw_title(c, t)
        a, sc = card_in(t, HOOK_IN)
        place(c, HOOK_BOX, HOOK_H, lambda cc: card_hook(cc, t), a=a, scale=sc)
    else:
        key = {"sp1": "call", "sp2": "setup"}[name]
        a, sc = card_in(t, seg[0])
        dx = call_shake(t) if name == "sp1" else 0.0
        dip = 1 - bump(t, DONE + 0.12, 0.025, 0.24) if name == "sp2" else 1.0
        place(c, SPLIT_BOX, CARD_H[key], lambda cc: draw_card(cc, key, t), a=a, scale=sc * dip, dx=dx)
    draw_captions(c, t, seg)


def draw_white(c, t, seg):
    c.clear(col(CHAPTER_BG))
    draw_chapter(c, t, seg)
    key = CH_KEY[seg[3]]
    a, sc = card_in(t, seg[0] + 0.12)
    dip = 1 - bump(t, SONNET_TAG + 0.12, 0.02, 0.24)
    place(c, CH_BOX, MODEL_H, lambda cc: card_model(cc, t, key[1]), a=a, scale=sc * dip)
    draw_captions(c, t, seg)


def take_box(key, t=0.0):
    h = card_h(key, t) * TAKE_W / 846.0
    return TAKE_X, TAKE_CY - h / 2, TAKE_W, h


PUSHES = {"tk1": [PUSH_WORK]}


def take_cards(c, t, seg):
    """draws the takeover's card(s) on c; returns (x, y, w, h) of the card the backdrop is made from"""
    name = seg[3]
    keys = TAKE_KEYS[name]
    pushes = PUSHES.get(name, [])
    stage = sum(1 for p in pushes if t >= p[0])
    k_push = ease_in_out_cubic(prog(t, pushes[stage - 1])) if stage > 0 else 1.0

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
        return b_new if k_push > 0.5 else b_old
    return draw_at(stage, 0.0)


def draw_take(c, t, seg):
    layer = skia.Surface(W, H)
    lc = layer.getCanvas()
    lc.clear(skia.ColorTRANSPARENT)
    box = take_cards(lc, t, seg)
    img = layer.makeImageSnapshot()
    chapter = {"tk1": "ch1"}.get(seg[3])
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
    """his own video: the question ("?" on the wall) and the manager line (Opus chip on top, "xuddi MENEJER")"""
    draw_full(c, vid)
    draw_captions(c, t, seg)
    if seg[3] == "q":
        qmark(c, t)
    else:
        mgr_chip(c, t)
        draw_close_cu(c, t)


def compose(vid, frame, fi, t, out):
    surf = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType)   # explicit: N32 is BGRA on Windows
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


MOVES = [(C_TK1, C_TK1 + 0.30, 10), (*TASKROW, 6), (*PUSH_WORK, 12), (*OPUS_IN, 8), (*PULSE, 6), (*CHIP_IN, 8),
         (HARD, HARD + 0.32, 6), (DONE, DONE + 0.16, 5), (SONNET_TAG, SONNET_TAG + 0.16, 4),
         (MENEJER, MENEJER + 0.16, 4), (PILL_BURST, PILL_BURST + 0.16, 4), (MENU_IN, MENU_IN + 0.2, 4), (*BARS, 4),
         _pop(TEASE), _pop(QMARK), _pop(LIM_OK), _pop(WELCOME), _pop(SAVED), _pop(PLAN_OK), _pop(NEWTAB),
         _pop(OPUS_ON, 4, 0.24), _pop(PICKED, 4, 0.24), _pop(HARD, 5, 0.14)] + \
        [_pop(t0, 4, 0.24) for t0 in TASK_CHIPS + TABLES] + [(t0, t0 + 0.30, 6) for t0 in OPUS_CHIPS + SON_CHIPS]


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
            "-vf", f"scale={W}:{H}:flags=lanczos:in_color_matrix=bt709:in_range=tv,format=rgba",
            "-f", "rawvideo", "-pix_fmt", "rgba", "-"]


def grab(fi):
    """frame fi via a fast seek (decoding the 4K HEVC from frame 0 for every still is far too slow)"""
    raw = subprocess.run(decode_cmd(("-ss", f"{fi / FPS - 0.002:.4f}"), ("-frames:v", "1")),
                         capture_output=True, check=True).stdout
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
