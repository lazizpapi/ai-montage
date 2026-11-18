"""reel14 montage (sources/REELS/clusag/r7.mp4, 55.46 s + a 2.5 s silent CTA, 1680x1920 strip -> 1080x1920,
29.97 fps): clusag reel 7 of 8, "pick the right model and effort". Built on reel12's (reel11's, reel9's) renderer
(reel8 v2's kit, per-shot framing, coins, pushes, punches, the CTA). reel8's docstring follows for the shared parts:
"your 10th message costs 11x the first -> use the Edit button".

"Bilarmidingiz siz Claudeʼga yozgan oʻninchi xabar birinchi yozgan xabaringizdan oʻn bir marta qimmat ekanini. Yoʻq,
 gap promptda emas. Balki, Claude yangi xabaringizni oʻqish uchun boshida yozgan har bitta xabaringizni qaytadan oʻqib
 chiqadi va shu orqali sizning limitingiz … juda ham tez ketib qoladi. Koʻpchilik qiladigan eng katta xato … yana xabar
 yozishi. [his four corrections] Bunaqa holatda eng zoʻr yechim … edit tugmasi, qalamcha tugmasini bosish orqali,
 oʻzgartirib, tahrirlab qaytadan joʻnatish. Shu orqali … Claude oʻz tokenlarini tejab qoladi."

The source is a pre-cut of the 11-min YouTube talk (_work/clreels/cut.py): a full-height strip of the 4K frame, so the
renderer frames his head per shot (his own jump cuts + our joints, r7_cuts.json): his full shot is the 1080 of the 1680
centred on the shot's head, the split window shows the strip at S_SPLIT. Kit = reel7's renderer (itself reel3's):
helpers, card frame + beam, captions, split window + head pop-out, backdrop, io; reel6's stamp + segmented meter.
Accent = Claude orange; the cards are claude.ai cream.

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4 [f0 f1]
"""
import bisect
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
SRC = f"{ROOT}/sources/REELS/clusag/r7.mp4"
CUTS = json.load(open(f"{ROOT}/sources/REELS/clusag/r7_cuts.json", encoding="utf-8"))
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1080, 1920
SW = 1680                      # the source strip is 1680 wide
FPS_STR, FPS = "30000/1001", 30000 / 1001
NSRC = CUTS["frames"]          # 1503 frames of his footage
CTA_LEN = 2.5                  # v2: the silent CTA after his last word
NFRAMES = NSRC + int(round(CTA_LEN * FPS))
END = NFRAMES / FPS


def cut(t_word):
    """layout cuts land 2 frames before the clause's first word"""
    return round((t_word - 2 / FPS) * FPS) / FPS


def at_frame(f):
    return f / FPS


def uz(s):
    """on screen: oʻ gʻ (U+02BB), everything else ʼ (U+02BC)"""
    return re.sub(r"([oOgG])'", "\\1ʻ", s).replace("'", "ʼ")


# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
# reel14 = clusag reel 7/8, "pick the right model and effort": reel8 v2's rules. Story: easy tasks run on Fable Max
# (overkill, a big bill); effort = how hard the model tries (Low ... Max); three recipes: easy -> Sonnet 5.5 High,
# hard (plans, architecture) -> Fable / Opus at Extra or High, everyday -> Opus 5.5 Medium (90 % of tasks). His jump
# cuts at 1274 (42.51 s), 1408 (46.98 s), 1590 (53.05 s) and our joints at 320 (10.68 s), 427 (14.25 s), 923 (30.80 s)
# and 1165 (38.87 s) are layout cuts.
C_TK1 = cut(6.21)        # "Va bu … koʻp tokenini sarflashiga"   take: the overkill bill
C_SP1 = at_frame(320)    # "Effort degani … bor kuchi bilan"      split: the effort gauge
C_FULL1 = at_frame(427)  # "Shuning uchun, agar sizda … vazifangiz" full shot (+ "1. Oson vazifa")
C_TK2 = cut(17.06)       # "qandaydir oddiy … dokumentni oʻqib…"  take: easy tasks
C_SP2 = cut(20.32)       # "prosto rangini, yoki shaklini…"       split: the button recolours, reshapes
C_TK3 = cut(23.62)       # "Sonnet modelini High effortga…"       take: the recipe: Sonnet + High, Tavsiya
C_SP3 = cut(27.36)       # "chunki … kam sarflaydi … tez"         split: small bill, fast
C_SP4 = at_frame(923)    # "Agar sizda … qiyinroq vazifa"         split (push): 2. hard: the difficulty gauge
C_TK4 = cut(33.42)       # "umumiy plan tuzish, arxitektura…"     take: a plan + architecture boxes
C_TK5 = cut(36.92)       # "Fable yoki Opus modellarini"          take (push): the menu, both lit
C_SP5 = at_frame(1165)   # "Extraga … yoki da High effortga…"     split: the slider to Extra, then High
C_TK6 = at_frame(1274)   # "juda ham … koʻproq oʻylashga…"        take: the thinking block
C_FULL2 = at_frame(1408) # "Lekin siz umumiy oʻrtacha"            full shot (+ "3. Oʻrtacha")
C_TK7 = cut(49.26)       # "agar vazifalar … Opus besh besh … Medium" take: Opus 5.5 + Medium
C_END = at_frame(1590)   # "toʻqson foiz tasklarni bemalol…"     split: the three recipes, 90 %, series 7/8
C_CTA = NSRC / FPS

SEGS = [(0.0, C_TK1, "split", "hook"), (C_TK1, C_SP1, "take", "tk1"), (C_SP1, C_FULL1, "split", "sp1"),
        (C_FULL1, C_TK2, "full", "f1"), (C_TK2, C_SP2, "take", "tk2"), (C_SP2, C_TK3, "split", "sp2"),
        (C_TK3, C_SP3, "take", "tk3"), (C_SP3, C_SP4, "split", "sp3"), (C_SP4, C_TK4, "split", "sp4"),
        (C_TK4, C_TK5, "take", "tk4"), (C_TK5, C_SP5, "take", "tk5"), (C_SP5, C_TK6, "split", "sp5"),
        (C_TK6, C_FULL2, "take", "tk6"), (C_FULL2, C_TK7, "full", "f2"), (C_TK7, C_END, "take", "tk7"),
        (C_END, C_CTA, "split", "end"), (C_CTA, END + 1, "cta", "cta")]

# hook: Men 0.09 · juda 0.23 · ham 0.43 · koʻpchilik 0.57 · odamni 0.97 · kuzataman 1.31 · ular 2.03 · oddiy 2.29 ·
#   ishlarni 2.61 · ham 3.05 · Opus 3.53 · yoki 4.01 · Fable 4.29 · modellarni 4.61 · qoʻyib 5.15 · qilishadi 5.61
TITLE_WORDS = [0.05, 0.12]
BOX_GROW = (0.20, 0.37)
BOX_TEXT = (0.35, 0.53)
HOOK_IN = 0.08
EASY_T = [2.27, 2.45, 2.63]              # "oddiy ishlarni": three easy tasks
OPUS_T = 3.51                            # "Opus": every task gets a heavy model chip
FABLE_T = 4.27                           # "Fable": the chips turn Fable · Max
OVER_T = 5.59                            # "qilishadi": "Ortiqcha kuch"
# take 1: Va 6.21 · bu 6.41 · ularning 6.75 · juda 7.15 · ham 7.49 · koʻp 7.73 · tokenini 8.27 · sarflashiga 8.73 ·
#   toʻgʻri 9.65 · kelib 9.95 · qoladi 10.27
BILL1 = (7.70, 9.60)                     # "koʻp tokenini sarflashiga": coins pour, 45 000
NEED1 = 9.63                             # "toʻgʻri kelib qoladi": "kerak edi: 3 000"
# split 1: Effort 10.78 · degani 11.12 · bu 11.54 · oʻsha 12.06 · model 12.28 · qancha 12.66 · bor 13.04 · kuchi 13.30 ·
#   bilan 13.54 · ishlashi 13.80
EFF_IN = 10.76
EFF_SWEEP = (12.64, 13.60)               # "qancha bor kuchi bilan": the slider sweeps Low -> Max and back to High
# full 1: Shuning 14.34 · uchun 14.58 · agar 14.90 · sizda 15.18 · berayotgan 15.76 · vazifangiz 16.28
CHIP_F1 = 16.26
# take 2: qandaydir 17.06 · oddiy 17.40 · bitta 17.62 · dokumentni 17.86 · oʻqib 18.38 · chiqish 18.60 · yoki 18.94 ·
#   oddiy 19.22 · bitta 19.42 · narsani 19.66
DOC2 = 17.84                             # "dokumentni": a document card, read
READ2 = (18.36, 18.90)
THING2 = 19.64                           # "narsani": a second task card
# split 2: prosto 20.32 · rangini 20.68 · yoki 21.14 · shaklini 21.38 · oʻzgartirish 21.84 · kerak 22.36 ·
#   boʻladigan 22.60 · boʻlsa 23.02
COLOR2 = 20.66                           # "rangini": the button recolours
SHAPE2 = 21.36                           # "shaklini": it reshapes
OK2 = 21.82                              # "oʻzgartirish": ✓ "Oson"
# take 3: Sonnet 23.62 · modelini 23.94 · High 24.56 · effortga 25.10 · qoʻyib 25.62 · ishlatishni 25.94 ·
#   maslahat 26.38 · beraman 26.76
PICK3 = 23.60                            # "Sonnet": the menu highlights Sonnet 5.5
HIGH3 = 24.54                            # "High": the slider to High
TAVSIYA3 = 26.36                         # "maslahat": the ★ Tavsiya stamp
# split 3: chunki 27.36 · bu 27.64 · sizning 27.78 · juda 28.08 · ham 28.30 · tokeningizni 28.42 · kam 28.80 ·
#   sarflaydi 29.00 · va 29.66 · oʻzi 29.92 · juda 30.14 · ham 30.36 · tez 30.54
CHEAP3 = 28.78                           # "kam": a small green bill
FAST3 = 30.52                            # "tez": ⚡ 4 soniya
# split 4: Agar 31.04 · sizda 31.32 · qandaydir 31.54 · qiyinroq 31.98 · vazifa 32.58 · boʻlsa 32.98
PUSH4 = (C_SP4, C_SP4 + 0.30)
HARD4 = 31.96                            # "qiyinroq": the needle swings to Qiyin
# take 4: umumiy 33.42 · plan 33.80 · tuzish 34.08 · arxitektura 34.78 · qilish 35.44 · kerak 35.68 · boʻladigan 35.92 ·
#   boʻlsa 36.34
PLAN4 = [33.78, 33.94, 34.10]            # "plan tuzish": three plan rows
ARCH4 = (34.76, 35.60)                   # "arxitektura qilish": boxes pop and link
# take 5: Fable 36.92 · yoki 37.32 · Opus 37.64 · modellarini 37.94
PUSH5 = (C_TK5, C_TK5 + 0.30)
FABLE5 = 36.90
OPUS5 = 37.62
# split 5: Extraga 39.02 · qoʻyib 39.60 · yoki 39.96 · da 40.26 · High 40.94 · effortga 41.30 · qoʻyib 41.78 ·
#   ishlatish 42.04
EXTRA5 = 39.00
HIGH5 = 40.92
# take 6: juda 42.56 · ham 42.74 · sizga 42.92 · zoʻr 43.20 · tushadi 43.42 · chunki 44.04 · u 44.30 · modellar 44.38 ·
#   oʻzi 44.94 · koʻproq 45.16 · oʻylashga 45.62 · moslashgan 46.28
ZOR6 = 43.18
THINK6 = (44.30, 46.40)                  # "u modellar … koʻproq oʻylashga": the thinking steps stream
# full 2: Lekin 47.06 · siz 47.36 · umumiy 48.14 · oʻrtacha 48.60
CHIP_F2 = 48.58
# take 7: agar 49.26 · vazifalar 49.52 · boʻlsa 49.98 · Opus 50.58 · besh 50.92 · besh 51.16 · modelini 51.36 ·
#   Medium 51.86 · effortga 52.42 · qoʻyib 52.82
OPUS7 = 50.56
MED7 = 51.84
# end: toʻqson 53.12 · foiz 53.48 · tasklarni 53.76 · bemalol 54.40 · bajara 54.88 · oladi 55.24
TILES = [53.10 + 0.04 * i for i in range(8)]
PCT_E = (53.10, 53.80)
TILE7_OK = 53.74
NEXT_T = 54.30
TEJALDI = 54.86                          # "bajara oladi": ✓
# CTA (no audio)
YT_POP = C_CTA + 0.02
SPARKS = C_CTA + 0.24
CTA_WORDS = [C_CTA + 0.34, C_CTA + 0.46, C_CTA + 0.58]
COMMENT = C_CTA + 0.76
PLUS_POP = C_CTA + 0.94
ARROW = (C_CTA + 1.04, C_CTA + 1.46)
CIRCLE = (C_CTA + 1.30, C_CTA + 1.74)

SFX = [
    (0.02, "whoosh", -27, 0.0), (EASY_T[0], "ticks", -31, 0.0), (OPUS_T, "pop", -28, 0.2), (FABLE_T, "pop", -28, 0.2),
    (OVER_T, "error", -27, 0.0),
    (C_TK1, "whoosh", -27, 0.0), (BILL1[0], "ticks", -30, 0.0), (BILL1[0] + 0.7, "ticks", -30, 0.0), (NEED1, "thump", -28, 0.0),
    (C_SP1, "whoosh", -27, 0.0), (EFF_SWEEP[0], "sweep", -30, 0.0),
    (C_FULL1, "whoosh", -27, 0.0), (CHIP_F1, "pop", -28, 0.4),
    (C_TK2, "whoosh", -27, 0.0), (DOC2, "pop", -29, -0.2), (READ2[0], "sweep", -31, 0.0), (THING2, "pop", -29, 0.2),
    (C_SP2, "whoosh", -27, 0.0), (COLOR2, "tick", -28, 0.0), (SHAPE2, "tick", -28, 0.0), (OK2, "ding", -29, 0.0),
    (C_TK3, "whoosh", -27, 0.0), (HIGH3, "tick", -28, 0.0), (TAVSIYA3, "clunk", -26, 0.0),
    (C_SP3, "whoosh", -27, 0.0), (CHEAP3, "tick", -29, 0.0), (FAST3, "ding", -28, 0.0),
    (PUSH4[0], "whoosh", -28, 0.0), (HARD4, "thump", -27, 0.0),
    (C_TK4, "whoosh", -27, 0.0), (PLAN4[0], "ticks", -31, 0.0), (ARCH4[0], "ticks", -31, 0.0),
    (PUSH5[0], "whoosh", -28, 0.0), (OPUS5, "tick", -29, 0.0),
    (C_SP5, "whoosh", -27, 0.0), (EXTRA5, "tick", -28, 0.0), (HIGH5, "tick", -28, 0.0),
    (C_TK6, "whoosh", -27, 0.0), (ZOR6, "ding", -29, 0.0), (THINK6[0], "typing", -31, 0.0),
    (C_FULL2, "whoosh", -27, 0.0), (CHIP_F2, "pop", -28, 0.4),
    (C_TK7, "whoosh", -27, 0.0), (OPUS7, "tick", -28, 0.0), (MED7, "tick", -28, 0.0),
    (C_END, "whoosh", -27, 0.0), (PCT_E[0] + 0.1, "ticks", -31, 0.0), (TEJALDI, "kaching", -27, 0.0),
    (YT_POP, "pop", -26, 0.0), (PLUS_POP, "pop", -27, 0.2), (ARROW[0], "sweep", -30, 0.3),
    (CIRCLE[1] - 0.05, "ding", -29, 0.2)]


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
TINT = (250, 232, 222)            # light orange tint (tags, chips)
TAG_INK = (178, 84, 52)           # orange-brown ink on the tint
SKEL = (226, 221, 211)            # skeleton text bars
BAR_GREY = (205, 196, 182)        # the ordinary bars
GREEN = (52, 168, 83)
GREEN_DK = (46, 150, 84)
AMBER = (226, 160, 52)
RED = (224, 62, 52)
RED_TINT = (251, 226, 222)
CLAUDE_OR = ACCENT
TERM_BG = (21, 20, 19)
TERM_TXT = (236, 233, 227)
TERM_DIM = (146, 141, 132)
YEL_TOP, YEL = (255, 253, 223), (252, 237, 81)
CHAPTER_BG = (253, 253, 252)

SPLIT_BOX = (117.0, 240.0, 846.0)          # x, top, width (heights come from each card)
HOOK_BOX = (138.0, 480.0, 804.0)           # hook (split): the card under the title, y 480-950
TAKE_CY = 900.0                            # takeover cards are centred on this line; the caption goes under
TAKE_X, TAKE_W = 90.0, 900.0
CH_SHIFT = 100.0                           # the white chapter block sits lower so the block is centred
CH_BOX = (117.0, 530.0 + CH_SHIFT, 846.0)
WIN = (78.0, 1300.0, 924.0)                # the rounded window his footage sits in (runs off the bottom)
WIN_R = 60.0
CAP_SPLIT = 1045.0
CAP_FULL = 1000.0                          # captions on his full video: just under the chin

HEAD_W = 455.0                             # his head's width in the split window (his 4K framing is closer than his
                                           # reels': the strip shows at ~0.72-0.82, per shot)
HAIR_Y = 1092.0                            # where his hair top lands in the split (under the caption, as reel7)
MATTE_ROWS = 900

# per sentence: (n_words, accent word indices[, glitch word indices]); "SPECIAL" words are drawn by their own scene
PHRASE_PLAN = [
    [(3, []), (2, [0]), (1, [0]), (3, [1]), (2, [1]), (2, [1]), (3, [])],
    [(3, []), (3, [2]), (2, [0], [0]), (3, [])],
    [(2, [0]), (3, [2]), (3, [2]), (2, [])],
    [(2, []), (2, []), (2, [1]), (2, [1]), (2, [1]), (2, [0]), (3, [1]), (1, [0]), (2, [1]), (2, [1]), (1, [0]), (3, []),
     (2, [0]), (2, [0]), (2, []), (2, [0]), (3, []), (3, [2]), (2, [0]), (2, []), (3, [2])],
    [(2, []), (2, [1]), (2, []), (3, [1]), (2, [0]), (3, []), (2, [0]), (2, [0]), (2, [0]), (2, []), (2, [0]), (2, []),
     (3, []), (2, [0]), (3, [2]), (3, [1]), (1, [0])],
    [(2, []), (2, [1]), (3, [1]), (3, [0]), (1, []), (2, [0]), (1, []), (3, [0]), (3, [0])],
]


# ================================================================ kit (reel7's renderer, unchanged)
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
TF["mono"] = skia.Typeface.MakeFromFile("C:/Windows/Fonts/consola.ttf")    # Consolas (Windows)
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
            sents[-1].append((int(m[1]) * 60 + float(m[2]), int(m[3]) * 60 + float(m[4]), uz(m[5].strip(" ,."))))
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
    return lerp(0.4, 1.0, smooth(k)), lerp(0.965, 1.0, ease_out_cubic(k))   # v2: never a blank frame on the cut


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


# ================================================================ reel7: small helpers
def right_text(c, s, xr, base, kind, size, rgb=INK, a=1.0, **kw):
    text(c, s, xr - tw(s, kind, size), base, kind, size, rgb, a, **kw)


def skel(c, x, y, w, h, a=1.0, rgb=SKEL):
    c.drawRRect(rrect(x, y, w, h, h / 2), paint(rgb, a))


def dashed_slot(c, x, y, w, h, r=22):
    c.drawRRect(rrect(x, y, w, h, r), stroke((206, 200, 189), 2.2, PathEffect=skia.DashPathEffect.Make([12, 9], 0)))


def dots(c, x, cy, t, a=1.0):
    """three typing dots"""
    for i in range(3):
        ph = (t * 3.2 - i * 0.18) % 1
        c.drawCircle(x + i * 22, cy, 6, paint(GREY, a * (0.35 + 0.55 * math.sin(math.pi * ph) ** 2)))

def send_button(c, t, x, by, ready, t_send):
    sk = 1.0 - bump(t, t_send, 0.14, 0.22)
    scaled(c, x, by, sk, 1.0, lambda: c.drawRRect(rrect(x - 31, by - 31, 62, 62, 16),
                                                   paint(ACCENT if ready else (232, 196, 180))))
    pen = stroke(WHITE, 3.6, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    c.drawLine(x, by + 13, x, by - 13, pen)
    p = skia.Path()
    p.moveTo(x - 11, by - 2)
    p.lineTo(x, by - 13)
    p.lineTo(x + 11, by - 2)
    c.drawPath(p, pen)
    if t >= t_send:
        rk = clamp((t - t_send) / 0.32)
        c.drawRRect(rrect(x - 31 - 14 * rk, by - 31 - 14 * rk, 62 + 28 * rk, 62 + 28 * rk, 16 + 10 * rk),
                    stroke(ACCENT, 3 * (1 - rk), 1 - rk))


def plus_button(c, cx, by):
    c.drawCircle(cx, by, 23, stroke((200, 195, 185), 2.0))
    c.drawLine(cx, by - 10, cx, by + 10, stroke((120, 116, 108), 2.6, StrokeCap=skia.Paint.kRound_Cap))
    c.drawLine(cx - 10, by, cx + 10, by, stroke((120, 116, 108), 2.6, StrokeCap=skia.Paint.kRound_Cap))

# ---------------------------------------------------------------- speaker layers (per-shot framing of the strip)
PLATE = None
_CUT = {}
def _head_from_pngs():
    """while prep.py matte is still running (no head.json yet): the same stats from the matte frames done so far"""
    out = []
    names = sorted(os.listdir(f"{SP}/matte"))
    for n in names[:-1]:
        a = np.array(Image.open(f"{SP}/matte/{n}"), np.float32) / 255
        rows = np.where((a[:, 200:1480] > 0.5).any(1))[0]
        top = int(rows[0]) if len(rows) else -1
        blk = a[max(top, 0):max(top, 0) + 260]
        m = blk.sum()
        cx = float((blk * np.arange(SW)[None, :]).sum() / m) if m > 0 else SW / 2
        out.append({"top": top, "cx": cx})
    return out + [out[-1]] * (NSRC - len(out))


HEAD = json.load(open(f"{SP}/head.json")) if os.path.exists(f"{SP}/head.json") else _head_from_pngs()
SHOTS = sorted(set([0] + CUTS["shot_starts"] + [int(round(j * FPS)) for j in CUTS["joints"]]))


def _shot_stats():
    """per shot: head centre x, hair top, head width (the matte's extent 230 rows under the hair top); his own
    jump cuts change the zoom (head 555-632 px wide), so the split scales each shot to one head size"""
    out = []
    for a, b in zip(SHOTS, SHOTS[1:] + [NSRC]):
        hs = HEAD[a:b] or HEAD[-1:]
        cx = float(np.median([h["cx"] for h in hs]))
        tops = [h["top"] for h in hs if h["top"] >= 0]
        top = float(np.median(tops)) if tops else 150.0
        ws = []
        for f in range(a, min(b, NSRC), 6):
            fn = f"{SP}/matte/{f:04d}.png"
            if not os.path.exists(fn):
                continue
            row = np.array(Image.open(fn))[min(max(HEAD[f]["top"], 0) + 230, MATTE_ROWS - 1)]
            xs = np.where(row > 127)[0]
            if len(xs):
                ws.append(xs[-1] - xs[0])
        out.append((cx, top, float(np.median(ws)) if ws else 600.0))
    return out


SHOT_STATS = _shot_stats()


def shot_of(fi):
    return max(0, bisect.bisect_right(SHOTS, fi) - 1)


def plate():
    global PLATE
    if PLATE is None:
        PLATE = to_skia(np.array(Image.open(f"{SP}/assets/plate.png").convert("RGBA")))
    return PLATE


def cutout(frame, fi):
    """his head band with the RVM matte as alpha (premultiplied), for the pop-out above the window edge"""
    if fi in _CUT:
        return _CUT[fi]
    m = np.array(Image.open(f"{SP}/matte/{min(fi, NSRC - 1):04d}.png"), np.uint16)
    band = frame[:MATTE_ROWS].astype(np.uint16)
    out = np.empty((MATTE_ROWS, SW, 4), np.uint8)
    out[..., :3] = (band[..., :3] * m[..., None] + 127) // 255
    out[..., 3] = m
    img = to_skia(out, skia.kPremul_AlphaType)
    _CUT.clear()
    _CUT[fi] = img
    return img


def split_geom(fi):
    """the strip scaled so the shot's head is HEAD_W wide, the head centred and its hair top on HAIR_Y"""
    cx, top, hw = SHOT_STATS[shot_of(fi)]
    s = HEAD_W / hw
    ox = 540 - cx * s
    ox = min(WIN[0], max(WIN[0] + WIN[2] - SW * s, ox))
    return ox, HAIR_Y - top * s, s


def draw_window(c, vid, frame, fi):
    x, y, w = WIN
    ox, oy, s = split_geom(fi)
    c.save()
    c.clipRRect(rrect(x, y, w, H - y + 200, WIN_R), skia.ClipOp.kIntersect, True)
    c.drawImageRect(vid, skia.Rect.MakeXYWH(ox, oy, SW * s, H * s), CUBIC, skia.Paint())
    c.restore()
    img = cutout(frame, fi)
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(0, 0, W, y + 1.5), skia.ClipOp.kIntersect, True)
    c.drawImageRect(img, skia.Rect.MakeXYWH(ox, oy, SW * s, MATTE_ROWS * s), CUBIC, skia.Paint())
    c.restore()


def draw_full(c, vid, fi):
    """his own shot at 1:1 (the 1080 of the strip centred on the shot's head); a soft floor so captions read"""
    cx = SHOT_STATS[shot_of(fi)][0]
    ox = min(0.0, max(W - SW, 540 - cx))
    c.drawImage(vid, ox, 0)
    g = skia.GradientShader.MakeLinear([skia.Point(0, 860), skia.Point(0, H)], [col((0, 0, 0), 0), col((0, 0, 0), 0.52)])
    c.drawRect(skia.Rect.MakeXYWH(0, 860, W, H - 860), skia.Paint(Shader=g))


# ================================================================ reel8 pieces
def fmt_n(n):
    return f"{int(round(n)):,}".replace(",", " ")


def coin(c, cx, cy, r, a=1.0):
    c.drawCircle(cx, cy, r, paint(ACCENT, a))
    c.drawCircle(cx, cy, r * 0.62, stroke(WHITE, r * 0.18, 0.85 * a))


def token_pill(c, n, a=1.0, xr=818.0, y=6.0, rgb=INK):
    """the token counter in the card's chrome (right): a coin and 'N token'"""
    if a <= 0.003:
        return
    s = f"{fmt_n(n)} token"
    w = tw(s, "xb", 25) + 66
    c.drawRRect(rrect(xr - w, y, w, 43, 21.5), paint(WHITE, a))
    c.drawRRect(rrect(xr - w, y, w, 43, 21.5), stroke(HAIR, 1.4, a))
    coin(c, xr - w + 24, y + 21.5, 12.5, a)
    text(c, s, xr - w + 44, y + 30.5, "xb", 25, rgb, a)


def x_mark(c, cx, cy, r, rgb, a=1.0, width=None):
    pen = stroke(rgb, width or r * 0.22, a, StrokeCap=skia.Paint.kRound_Cap)
    c.drawLine(cx - r * 0.30, cy - r * 0.30, cx + r * 0.30, cy + r * 0.30, pen)
    c.drawLine(cx - r * 0.30, cy + r * 0.30, cx + r * 0.30, cy - r * 0.30, pen)


def x_badge(c, t, t0, cx, cy, r, rgb=RED):
    if t < t0:
        return
    u = clamp((t - t0) / 0.22)
    s = lerp(0.4, 1.0, ease_out_back(u, 2.2))
    a = smooth(u / 0.4)
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.drawCircle(0, 0, r, paint(rgb, a))
    x_mark(c, 0, 0, r * 1.25, WHITE, a, width=r * 0.26)
    c.restore()


def wavy(c, x, y, w, rgb=RED, a=1.0, amp=3.0, per=13.0):
    p = skia.Path()
    p.moveTo(x, y)
    n = max(2, int(w / 2))
    for i in range(1, n + 1):
        xx = x + w * i / n
        p.lineTo(xx, y + amp * math.sin((xx - x) / per * 2 * math.pi))
    c.drawPath(p, stroke(rgb, 2.4, a, StrokeCap=skia.Paint.kRound_Cap))


def pencil(c, cx, cy, s, rgb, a=1.0, w=2.4):
    """the edit pencil (✎ is in none of the fonts)"""
    c.save()
    c.translate(cx, cy)
    c.rotate(-45)
    pen = stroke(rgb, w, a, StrokeJoin=skia.Paint.kRound_Join, StrokeCap=skia.Paint.kRound_Cap)
    L, hw = s * 0.62, s * 0.17
    p = skia.Path()
    p.moveTo(-L, -hw)
    p.lineTo(L * 0.62, -hw)
    p.lineTo(L, 0)
    p.lineTo(L * 0.62, hw)
    p.lineTo(-L, hw)
    p.close()
    c.drawPath(p, pen)
    c.drawLine(-L * 0.62, -hw, -L * 0.62, hw, pen)
    c.restore()


def copy_icon(c, cx, cy, s, rgb, a=1.0, w=2.4):
    pen = stroke(rgb, w, a, StrokeJoin=skia.Paint.kRound_Join)
    c.drawRRect(rrect(cx - s * 0.18, cy - s * 0.42, s * 0.6, s * 0.6, s * 0.12), pen)
    c.drawRRect(rrect(cx - s * 0.42, cy - s * 0.18, s * 0.6, s * 0.6, s * 0.12), paint(CREAM, a))
    c.drawRRect(rrect(cx - s * 0.42, cy - s * 0.18, s * 0.6, s * 0.6, s * 0.12), pen)


def bubble_w(s, size=25):
    return tw(s, "ui", size) + 48


def bubble(c, s, y, right=806.0, size=25, a=1.0, w=None, lit=0.0, fill=CREAM_2, kind="ui"):
    """a user message (claude.ai's cream bubble, right-aligned); lit > 0 tints it orange (Claude reading it)"""
    w = w or bubble_w(s, size)
    h = size * 2.45 if size < 30 else size * 2.2
    rr = rrect(right - w, y, w, h, size * 0.9)
    c.drawRRect(rr, paint(lerp_rgb(fill, TINT, lit), a))
    if lit > 0:
        c.drawRRect(rr, stroke(ACCENT, 2.2, a * lit))
    if s:
        text(c, s, right - w + 24, y + h / 2 + size * 0.36, kind, size, INK, a)
    return h


def reply(c, t, x, y, widths, t_in=None, red=(), red_t=(), lh=30.0, a=1.0, lit=0.0, rgb=SKEL, step=0.08):
    """Claude's answer: the spark and skeleton lines streaming in; red lines get a wavy underline and a ✗"""
    claude_mark(c, x + 14, y + 14, 14, a=a)
    if lit > 0:
        c.drawRRect(rrect(x - 12, y - 6, 5, 16 + lh * len(widths), 2.5), paint(ACCENT, a * lit))
    for i, wd in enumerate(widths):
        k = 1.0 if t_in is None else ease_out_cubic(clamp((t - (t_in + i * step)) / 0.18))
        if k <= 0:
            continue
        yy = y + 7 + i * lh
        is_red = i in red and t >= red_t[list(red).index(i)]
        if is_red:
            u = clamp((t - red_t[list(red).index(i)]) / 0.14)
            skel(c, x + 44, yy, wd * k, 14, a * smooth(k), lerp_rgb(rgb, (240, 168, 156), u))
            c.save()
            c.clipRect(skia.Rect.MakeXYWH(x + 44, yy, wd * u, 40))
            wavy(c, x + 44, yy + 24, wd, RED, a)
            c.restore()
            x_badge(c, t, red_t[list(red).index(i)], x + 44 + wd + 24, yy + 7, 12)
        else:
            skel(c, x + 44, yy, wd * k, 14, a * smooth(k), rgb)
    return 8 + lh * len(widths)


def composer(c, t, y, h, s="", typing=False, placeholder="Javob yozing…", send_t=None, ready=False, size=26):
    c.drawRRect(rrect(30, y + 6, 786, h, 24), blur_paint((0, 0, 0), 0.10, 14))
    c.drawRRect(rrect(30, y, 786, h, 24), paint(WHITE))
    c.drawRRect(rrect(30, y, 786, h, 24), stroke(HAIR, 1.6))
    base = y + 20 + size
    if s:
        text(c, s, 60, base, "ui", size, INK)
        caret(c, 60 + tw(s, "ui", size) - 2, base, size, t, INK, on=typing)
    else:
        text(c, placeholder, 60, base, "ui", size, (150, 146, 138))
    by = y + h - 36
    plus_button(c, 64, by)
    model_chip(c, "Opus 5.5", 726, by - 22, 44)
    send_button(c, t, 778, by, ready, send_t if send_t is not None else 1e9)


def stamp(c, t, t0, cx, cy, label, icon="star", rgb=ACCENT, fill=(253, 240, 233), size=34.0):
    """a rubber stamp that slams in (1.7 -> 1) at a tilt (reel3's TAVSIYA stamp, any label)"""
    if t < t0:
        return
    k = clamp((t - t0) / 0.13)
    s = lerp(1.7, 1.0, ease_in_cubic(k)) if k < 1 else 1.0 + bump(t, t0 + 0.13, 0.05, 0.18)
    a = smooth(k / 0.5)
    w = tw(label, "xb", size) + size * 2.7
    h = size * 2.12
    c.save()
    c.translate(cx, cy)
    c.rotate(-8)
    c.scale(s, s)
    c.saveLayer(None, skia.Paint(Alphaf=a))
    c.drawRRect(rrect(-w / 2, -h / 2 + 8, w, h, 14), blur_paint((0, 0, 0), 0.25, 12))
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, 14), paint(fill))
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, 14), stroke(rgb, 4.0))
    ix = -w / 2 + size * 1.12
    if icon == "x":
        x_mark(c, ix, 0, size * 1.1, rgb, width=size * 0.17)
    else:
        check_mark(c, ix, 0, size * 1.05, rgb, width=size * 0.17)
    text(c, label, -w / 2 + size * 1.88, size * 0.35, "xb", size, rgb)
    c.restore()
    c.restore()


def seg_bar(c, x, y, w, h, frac, n, rgb, a=1.0, off=LIGHT_GREY, gap=4.0, r=4.0):
    """a flat segmented meter"""
    cw = (w - gap * (n - 1)) / n
    for i in range(n):
        cx = x + i * (cw + gap)
        c.drawRRect(rrect(cx, y, cw, h, r), paint(off, a))
        k = clamp(frac * n - i)
        if k > 0:
            c.drawRRect(rrect(cx, y, cw * k, h, min(r, cw * k / 2)), paint(rgb, a))


def lim_rgb(f):
    return GREEN_DK if f >= 0.5 else AMBER if f >= 0.2 else RED


def roll_between(t, times, values, dur=0.30):
    """a value that rolls (ease-out) from values[i] to values[i+1] at times[i]"""
    v = values[0]
    for i, t0 in enumerate(times):
        if t >= t0:
            v = lerp(values[i], values[i + 1], ease_out_cubic(clamp((t - t0) / dur)))
    return v


# ---------------------------------------------------------------- v2 pieces: punches, coins, pushes
YT_RED = (255, 0, 0)
BTN_GREEN = (40, 167, 90)
BTN_BLUE = (37, 99, 235)


def punch(t, times, amp=0.03, dur=0.22):
    """a quick scale bump on stressed words"""
    return 1.0 + sum(bump(t, t0, amp, dur) for t0 in times)


def shake(t, times, amp=8.0):
    dx = 0.0
    for b in times:
        u = t - b
        if 0 <= u < 0.35:
            dx += amp * math.sin(u * 62) * math.exp(-u * 13)
    return dx


def coin3d(c, cx, cy, r, a=1.0, flip=1.0):
    """a token coin seen face-on; flip = cos of its spin while it flies"""
    if a <= 0.003:
        return
    sx = max(0.14, abs(flip))
    c.save()
    c.translate(cx, cy)
    c.scale(sx, 1.0)
    c.drawCircle(0, r * 0.12, r, paint(TAG_INK, a))
    c.drawCircle(0, 0, r, paint(ACCENT, a))
    c.drawCircle(0, 0, r * 0.64, stroke((255, 226, 208), r * 0.13, a))
    c.restore()


def fly_coin(c, t, t0, p0, p1, dur=0.42, r=13.0, lift=90.0):
    """a coin arcs from p0 to p1 (spinning); returns True once it has landed"""
    if t < t0:
        return False
    if t >= t0 + dur:
        return True
    k = ease_in_out_cubic((t - t0) / dur)
    mid = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - lift)
    x, y = bezier(p0, mid, p1, k)
    coin3d(c, x, y, r * lerp(1.0, 0.85, k), a=1.0 if k < 0.85 else (1 - k) / 0.15, flip=math.cos(k * math.pi * 3))
    return False


def flat_coin(c, cx, y, r, th, a=1.0):
    """one coin of a stack (top face at y)"""
    ry = r * 0.36
    c.drawOval(skia.Rect.MakeXYWH(cx - r, y - ry + th, 2 * r, 2 * ry), paint(TAG_INK, a))
    c.drawRect(skia.Rect.MakeXYWH(cx - r, y, 2 * r, th), paint(TAG_INK, a))
    c.drawOval(skia.Rect.MakeXYWH(cx - r, y - ry, 2 * r, 2 * ry), paint(ACCENT, a))
    c.drawOval(skia.Rect.MakeXYWH(cx - r * 0.62, y - ry * 0.62, r * 1.24, ry * 1.24), stroke((255, 226, 208), 2.4, a))


def coin_drops(c, t, cx, base, times, r=60.0, th=15.0):
    """coins falling onto a stack, one per time (gravity, a small bounce); returns how many have landed"""
    n = 0
    for i, t0 in enumerate(times):
        if t < t0:
            break
        u = (t - t0) / 0.15
        y_end = base - i * th
        if u < 1:
            y = lerp(y_end - 170, y_end, u * u)
        else:
            y = y_end - 7 * math.sin(min(1.0, (u - 1) * 0.15 / 0.12) * math.pi) * (u < 1 + 0.12 / 0.15)
            n += 1
        flat_coin(c, cx, y, r, th, smooth(u / 0.3))
    return n


def chip_right(c, s, xr, y, fill=TINT, ink=TAG_INK, size=21, sk=1.0, a=1.0):
    w = tw(s, "uisb", size) + 32
    h = size * 1.9
    scaled(c, xr - w / 2, y + h / 2, sk, a, lambda: (c.drawRRect(rrect(xr - w, y, w, h, h / 2), paint(fill)),
                                                     text(c, s, xr - w + 16, y + h / 2 + size * 0.36, "uisb", size,
                                                          ink)))
    return w


# ================================================================ reel8 v2 helpers (copied)
def text_reply(c, t, x, y, s, t_in=None, span=0.4, bad_t=None, size=25, a=1.0):
    """Claude's answer as real text (typed in over `span`); bad_t: a red wavy underline + ✗ (still wrong)"""
    claude_mark(c, x + 15, y + 16, 15, a=a)
    if t_in is not None:
        s_now, _ = typed(s, t, (t_in, t_in + span))
    else:
        s_now = s
    text(c, s_now, x + 46, y + 26, "ui", size, INK, a)
    if bad_t is not None and t >= bad_t and s_now == s:
        wd = tw(s, "ui", size)
        u = clamp((t - bad_t) / 0.16)
        c.save()
        c.clipRect(skia.Rect.MakeXYWH(x + 46, y, wd * u, 60))
        wavy(c, x + 46, y + 40, wd, RED, a)
        c.restore()
        x_badge(c, t, bad_t, x + 46 + wd + 26, y + 17, 13)


def mini_button(c, x, y, s, rgb, label, bad=False, good=False, strike_t=None, t=0.0):
    """the result's button as a little web-page preview (x, y = top-left, scale s)"""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rrect(0, 0, 300, 84, 42), paint(rgb))
    ctext(c, label, 150, 54, "uisb", 34, WHITE)
    if strike_t is not None and t >= strike_t:
        k = ease_out_cubic(clamp((t - strike_t) / 0.14))
        lw = tw(label, "uisb", 34) + 24
        c.drawLine(150 - lw / 2, 42, 150 - lw / 2 + lw * k, 42, stroke(RED, 5.0, StrokeCap=skia.Paint.kRound_Cap))
    c.restore()
    if bad:
        x_badge(c, 1.0, 0.0, x + 300 * s + 4, y + 6, 13)
    if good:
        check_badge(c, 1.0, 0.0, x + 300 * s + 4, y + 6, 14, GREEN_DK)


def draw_limit(c, t, frac, ring_t=None):
    claude_mark(c, 62, 64, 22)
    text(c, "Foydalanish limiti", 98, 75, "uisb", 30, INK)
    tag = "5 soatlik sessiya"
    tg = tw(tag, "uisb", 21) + 34
    c.drawRRect(rrect(806 - tg, 46, tg, 40, 20), paint(TINT))
    text(c, tag, 806 - tg + 17, 73, "uisb", 21, TAG_INK)
    rgb = lim_rgb(frac)
    pct = f"{int(round(frac * 100))}%"
    text(c, pct, 40, 230, "serifD", 124, rgb)
    text(c, "qoldi", 40 + tw(pct, "serifD", 124) + 18, 230, "ui", 33, GREY)
    seg_bar(c, 40, 266, 766, 56, frac, 20, rgb)
    if ring_t is not None:
        ring(c, t, ring_t, (40, 266, 766, 56), ACCENT, 12)
    text(c, "Qayta tiklanadi: 4 soat 12 daqiqada", 40, 384, "ui", 24, GREY)


def full_cap_y(seg):
    """per shot: about the height of his shoulders (the user: 'to the bottom of my chin, or the shoulders')"""
    _, top, hw = SHOT_STATS[shot_of(int(round(seg[0] * FPS)) + 1)]
    return top + 1.62 * hw


def draw_slam(c, t, seg, word1, t1, word2, t2):
    y = full_cap_y(seg)
    if t >= t1:
        ctext(c, word1, 540, y + 22, "serif", 92, WHITE, fade(t, t1), sh=0.6, halo=0.5)
    if t >= t2:
        big_word(c, t, t2, word2, y + 166, min(150.0, 150.0 * 940 / tw(word2, "xb", 150)))   # fit long words


def marker_path(path, k, c, rgb, width, a=1.0):
    """draw the first k of a path like a marker stroke"""
    if k <= 0:
        return
    pm = skia.PathMeasure(path, False, 1.0)
    seg = skia.Path()
    pm.getSegment(0, pm.getLength() * clamp(k), seg, True)
    c.drawPath(seg, stroke(rgb, width, a, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))


def cta_layout():
    size = 124.0
    wc = tw("comment", "serif", size)
    r = 66.0
    total = wc + 56 + 2 * r
    x0 = 540 - total / 2
    return size, x0, wc, r, (x0 + wc + 56 + r, 1112.0)


def draw_cta(c, t):
    c.drawImage(plate(), 0, 0)
    if t >= YT_POP:
        s, a = pop_k(t, YT_POP, 0.36, 0.3, 2.4)
        rot = 6 * math.sin((t - YT_POP) * 9) * math.exp(-(t - YT_POP) * 3)
        bob = 5 * math.sin((t - YT_POP) * 3.0)

        def _yt():
            c.save()
            c.translate(540, 640 + bob)
            c.rotate(rot)
            c.drawRRect(rrect(-200, -132, 400, 280, 70), blur_paint((0, 0, 0), 0.22, 26))
            draw_img(c, "youtube", 0, 0, 400)
            c.restore()
        scaled(c, 540, 640, s, a, _yt)
        ks = prog(t, (SPARKS, SPARKS + 0.30))                # three marker sparks round the logo
        for ang, r0 in ((-150, 250), (-115, 245), (-35, 255), (-65, 250)):
            th = math.radians(ang)
            p = skia.Path()
            p.moveTo(540 + r0 * math.cos(th), 640 + r0 * 0.78 * math.sin(th))
            p.lineTo(540 + (r0 + 60) * math.cos(th), 640 + (r0 + 60) * 0.78 * math.sin(th))
            marker_path(p, ks, c, INK, 8)
    x = 540 - tw("Toʻliq video uchun", "bold", 80) / 2
    for wd, t0 in zip(["Toʻliq", "video", "uchun"], CTA_WORDS):
        if t >= t0:
            text(c, wd, x, 960, "bold", 80, INK, fade(t, t0, 0.10))
        x += tw(wd + " ", "bold", 80)
    size, x0, wc, r, (pcx, pcy) = cta_layout()
    if t >= COMMENT:
        k = fade(t, COMMENT, 0.12)
        text(c, "comment", x0, pcy + size * 0.30, "serif", size, ACCENT, k)
    if t >= PLUS_POP:
        s, a = pop_k(t, PLUS_POP, 0.30, 0.3, 2.6)

        def _plus():
            c.drawCircle(pcx, pcy + 6, r, blur_paint((0, 0, 0), 0.25, 12))
            c.drawCircle(pcx, pcy, r, blur_paint(YT_RED, 0.45, 18, skia.kOuter_BlurStyle))
            c.drawCircle(pcx, pcy, r, paint(YT_RED))
            pen = stroke(WHITE, 15, StrokeCap=skia.Paint.kRound_Cap)
            c.drawLine(pcx - 30, pcy, pcx + 30, pcy, pen)
            c.drawLine(pcx, pcy - 30, pcx, pcy + 30, pen)
        scaled(c, pcx, pcy, s, a, _plus)
    # a hand-drawn arrow from the "+" down to Instagram's comment button (right column)
    p = skia.Path()
    p.moveTo(pcx + 22, pcy + r + 22)
    p.cubicTo(pcx + 60, pcy + 210, 900, 1330, 958, 1352)
    marker_path(p, ease_out_cubic(prog(t, ARROW)), c, INK, 9)
    if t >= ARROW[1] - 0.06:
        k = ease_out_cubic(prog(t, (ARROW[1] - 0.06, ARROW[1] + 0.12)))
        h = skia.Path()
        h.moveTo(958 - 52, 1352 - 6)
        h.lineTo(958, 1352)
        h.lineTo(958 - 30, 1352 - 46)
        marker_path(h, k, c, INK, 9)
    # a scribbled circle round the "+"
    q = skia.Path()
    for i in range(0, 64):
        u = i / 63 * 2 * math.pi * 1.12 - 2.2
        rr = r + 22 + 5 * math.sin(i * 0.9)
        pt = (pcx + rr * 1.06 * math.cos(u), pcy + rr * math.sin(u))
        q.moveTo(*pt) if i == 0 else q.lineTo(*pt)
    marker_path(q, ease_in_out_cubic(prog(t, CIRCLE)), c, ACCENT, 7)


def draw_captions(c, t, seg):
    if seg[2] == "cta":
        return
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


def split_box(key):
    """split cards are centred in the space between Instagram's top bar and the caption (y 220-990)"""
    h = CARD_H[key]
    return (SPLIT_BOX[0], max(SPLIT_BOX[1], 220 + (770 - h) / 2), SPLIT_BOX[2])


def take_box(key):
    h = CARD_H[key] * TAKE_W / 846.0
    return (TAKE_X, TAKE_CY - h / 2, TAKE_W), h


# ---------------------------------------------------------------- reel7's file icon
def file_icon(c, x, y, h, rgb=ACCENT, a=1.0):
    """a page with a folded corner, (x, y) top-left"""
    w = h * 0.78
    f = h * 0.30
    p = skia.Path()
    p.moveTo(x, y)
    p.lineTo(x + w - f, y)
    p.lineTo(x + w, y + f)
    p.lineTo(x + w, y + h)
    p.lineTo(x, y + h)
    p.close()
    c.drawPath(p, paint(rgb, a))
    q = skia.Path()
    q.moveTo(x + w - f, y)
    q.lineTo(x + w - f, y + f)
    q.lineTo(x + w, y + f)
    q.close()
    c.drawPath(q, paint(WHITE, 0.45 * a))


# ================================================================ reel9 pieces (copied)
CAP_SIZE = 74.0
CHAT_MSGS = ["Salom!", "Sayt qilamiz", "Sarlavha yoz", "Rangni oʻzgartir", "Rasm qoʻsh", "Menyu qil",
             "Footer kerak", "Shriftni almashtir", "Tugmani koʻk qil", "Logoni kattalashtir"]


def title_line(c, t, words, base=300.0, size=74.0):
    x = 540 - tw(" ".join(words), "bold", size) / 2
    for wd, t_in in zip(words, TITLE_WORDS):
        text(c, wd, x, base, "bold", size, INK, fade(t, t_in, 0.09))
        x += tw(wd + " ", "bold", size)


def count_chip(c, t, n, xr=818.0, y=9.0, red_from=20, t_bump=None):
    red = n >= red_from
    fill, ink = ((253, 228, 224), RED) if red else (TINT, TAG_INK)
    sk = 1 + (bump(t, t_bump, 0.14, 0.18) if t_bump is not None else 0.0)
    chip_right(c, f"{n} ta xabar", xr, y, fill=fill, ink=ink, size=22, sk=sk)


def scroll_thread(c, t, times, top, bottom, size=25, step=None, lit_last=False, a=1.0, msgs=CHAT_MSGS):
    """a chat whose user messages arrive at `times` (eased) and scroll up"""
    step = step or size * 2.45 + 12
    ks = [ease_out_cubic(clamp((t - x) / 0.16)) if x is not None else 1.0 for x in times]
    scroll = max(0.0, sum(ks) * step + 16 - (bottom - top))
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(0, top, 846, bottom))
    y = top + 14 - scroll
    for i, k in enumerate(ks):
        if k <= 0:
            continue
        msg = msgs[i % len(msgs)]
        if y + step > top - 10:
            bubble(c, msg, y + 22 * (1 - k), size=size, a=a * smooth(k / 0.5),
                   lit=1.0 if (lit_last and i == len(times) - 1) else 0.0)
        y += step * k
    c.restore()
    g = skia.GradientShader.MakeLinear([skia.Point(0, top), skia.Point(0, top + 30)], [col(CREAM), col(CREAM, 0)])
    c.drawRect(skia.Rect.MakeLTRB(0, top, 846, top + 30), skia.Paint(Shader=g))


def greet(c, cx, y, a=1.0, size=36):
    s = "Xayrli kech, Xondamir"
    w = tw(s, "serifD", size) + 48
    claude_mark(c, cx - w / 2 + 16, y - size * 0.32, 17, a=a)
    text(c, s, cx - w / 2 + 44, y, "serifD", size, INK, a)


def mini_composer(c, t, x, y, w, h, s="", typing=False, placeholder="Javob yozing…", send_t=None, ready=False,
                  size=24, chip=None, a=1.0):
    c.drawRRect(rrect(x, y + 5, w, h, 20), blur_paint((0, 0, 0), 0.10 * a, 12))
    c.drawRRect(rrect(x, y, w, h, 20), paint(WHITE, a))
    c.drawRRect(rrect(x, y, w, h, 20), stroke(HAIR, 1.5, a))
    tx = x + 22
    if chip is not None:
        tx += chip_attach(c, x + 16, y + 14, chip, a) + 12
    if s:
        text(c, s, tx, y + 18 + size, "ui", size, INK, a)
        caret(c, tx + tw(s, "ui", size) - 2, y + 18 + size, size, t, INK, on=typing)
    elif chip is None:
        text(c, placeholder, tx, y + 18 + size, "ui", size, (150, 146, 138), a)
    by = y + h - 30
    sx = x + w - 34
    send_button(c, t, sx, by, ready, send_t if send_t is not None else 1e9)


def chip_attach(c, x, y, label, a=1.0, h=44.0):
    """a pasted-text chip (claude.ai shows long pastes as a file-like chip)"""
    w = tw(label, "uisb", 20) + 64
    c.drawRRect(rrect(x, y, w, h, 12), paint(TINT, a))
    c.drawRRect(rrect(x, y, w, h, 12), stroke((238, 196, 176), 1.4, a))
    file_icon(c, x + 14, y + 9, 26, ACCENT, a)
    text(c, label, x + 44, y + h / 2 + 7, "uisb", 20, TAG_INK, a)
    return w


def long_chat(c, t, x0, top, bottom, n, a=1.0, size=22):
    """the old, long chat (static), its newest messages at the bottom"""
    step = size * 2.45 + 10
    y = bottom - 12 - step
    i = n - 1
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(x0, top, 846, bottom))
    while y > top - step and i >= 0:
        if i % 2 == 0:
            bubble(c, CHAT_MSGS[i % len(CHAT_MSGS)], y, size=size, a=a)
        else:
            claude_mark(c, x0 + 28, y + 26, 12, a=a)
            skel(c, x0 + 52, y + 20, 300 - 40 * (i % 3), 12, a)
        y -= step
        i -= 1
    c.restore()


def wall_chip(c, t, seg, t0, label, icon=None):
    if t < t0:
        return
    cx = SHOT_STATS[shot_of(int(round(seg[0] * FPS)) + 1)][0]
    _, top, hw = SHOT_STATS[shot_of(int(round(seg[0] * FPS)) + 1)]
    ox = min(0.0, max(W - SW, 540 - cx))
    x = min(W - 30, cx + ox + hw * 0.55 + 20)
    y = top + hw * 0.55
    s, a = pop_k(t, t0, 0.28, 0.3, 2.6)
    wob = 6 * math.sin((t - t0) * 9.0) * math.exp(-(t - t0) * 1.6)
    w = tw(label, "uisb", 30) + 44 + (36 if icon else 0)
    x = min(x, W - 24 - w)

    def _c():
        c.save()
        c.translate(x + w / 2, y + 32)
        c.rotate(wob)
        c.drawRRect(rrect(-w / 2, -32 + 6, w, 64, 32), blur_paint((0, 0, 0), 0.30, 12))
        c.drawRRect(rrect(-w / 2, -32, w, 64, 32), paint(ACCENT))
        tx = -w / 2 + 22
        if icon == "bolt":
            bolt(c, tx + 12, 0, 30, WHITE)
            tx += 36
        text(c, label, tx, 11, "uisb", 30, WHITE)
        c.restore()
    scaled(c, x + w / 2, y + 32, s, a, _c)


def caption_style(seg):
    lay = seg[2]
    if lay == "split":
        return CAP_SPLIT, INK, 0.0, False
    if lay == "take":
        bh = CARD_H[TAKE_CARD[seg[3]]]
        return TAKE_CY + bh * TAKE_W / 846.0 / 2 + 96, WHITE, 0.45, True
    return full_cap_y(seg), WHITE, 0.65, True


def draw_split(c, t, seg, vid, frame, fi):
    c.drawImage(plate(), 0, 0)
    draw_window(c, vid, frame, fi)
    name = seg[3]
    if name == "hook":
        draw_title(c, t)
        draw_hook(c, t)
    else:
        key = SPLIT_CARD[name]
        a, sc = card_in(t, seg[0])
        dx = shake(t, CARD_SHAKE.get(key, []))
        dip = 1 - bump(t, TEJALDI + 0.12, 0.025, 0.24) if name == "end" else 1.0
        drift = 1 + 0.03 * smooth(prog(t, (seg[0], seg[1])))
        place(c, split_box(key), CARD_H[key], lambda cc: CARD_FN[key](cc, t), a=a,
              scale=sc * dip * drift * punch(t, CARD_PUNCH.get(key, [])), dx=dx)
    draw_captions(c, t, seg)


def draw_take(c, t, seg):
    name = seg[3]
    key = TAKE_CARD[name]
    box, hh = take_box(key)
    bh = CARD_H[key]
    fn = CARD_FN[key]
    sc_p = punch(t, CARD_PUNCH.get(key, []), 0.025)
    dx = shake(t, CARD_SHAKE.get(key, []))
    drift = 1 + 0.03 * smooth(prog(t, (seg[0], seg[1])))
    layer = skia.Surface(W, H)
    lc = layer.getCanvas()
    lc.clear(skia.ColorTRANSPARENT)
    place(lc, box, bh, lambda cc: fn(cc, t), scale=sc_p * drift, dx=dx)
    full_img = layer.makeImageSnapshot()
    backdrop(c, full_img, (box[0], box[1], box[2], hh))
    push = PUSH_FROM.get(name)
    if push is not None and t < push[1][1]:                 # push: the previous card out left, this one in from right
        k = ease_in_out_cubic(prog(t, push[1]))
        pkey = push[0]
        pbox, _ = take_box(pkey)
        place(c, pbox, CARD_H[pkey], lambda cc: CARD_FN[pkey](cc, t), dx=-k * (W + 60))
        place(c, box, bh, lambda cc: fn(cc, t), dx=(1 - k) * (W + 60))
    else:
        a, sc = card_in(t, seg[0])
        if a < 0.999 or sc < 0.999:
            lc.clear(skia.ColorTRANSPARENT)
            place(lc, box, bh, lambda cc: fn(cc, t), a=a, scale=sc * sc_p * drift, dx=dx)
            c.drawImage(layer.makeImageSnapshot(), 0, 0)
        else:
            c.drawImage(full_img, 0, 0)
    draw_captions(c, t, seg)


def compose(vid, frame, fi, t, out):
    surf = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType)    # N32 is BGRA on Windows
    c = surf.getCanvas()
    seg = seg_at(t)
    lay = seg[2]
    if lay == "split":
        draw_split(c, t, seg, vid, frame, fi)
    elif lay == "take":
        draw_take(c, t, seg)
    elif lay == "cta":
        draw_cta(c, t)
    else:
        draw_full_scene(c, t, seg, vid, fi)
    return out


# ================================================================ reel10 pieces (copied)
def series_strip(c, t, y=484.0):
    text(c, "8 ta lifehack", 40, y - 22, "uisb", 25, INK)
    right_text(c, f"{SERIES_N} / 8", 806, y - 22, "uim", 23, GREY)
    for i in range(8):
        if t < TILES[i]:
            continue
        x = 40 + i * (TILE_S + TILE_GAP)
        s, a = pop_k(t, TILES[i], 0.24, 0.5)

        def _tile(i=i, x=x):
            if i < SERIES_N:
                c.drawRRect(rrect(x, y, TILE_S, TILE_S, 18), paint(ACCENT if i == SERIES_N - 1 else (238, 196, 176)))
                ctext(c, str(i + 1), x + TILE_S / 2, y + 58, "serifD", 44, WHITE)
            else:
                c.drawRRect(rrect(x, y, TILE_S, TILE_S, 18), paint(WHITE))
                nxt = i == SERIES_N and t >= NEXT_T
                pa = 0.55 + 0.45 * math.cos((t - NEXT_T) * 7) if nxt else 1.0
                c.drawRRect(rrect(x, y, TILE_S, TILE_S, 18), stroke(ACCENT if nxt else HAIR, 3.0 if nxt else 1.6, pa))
                ctext(c, str(i + 1), x + TILE_S / 2, y + 58, "serifD", 44, ACCENT if nxt else (178, 172, 160))
        scaled(c, x + TILE_S / 2, y + TILE_S / 2, s, a, _tile)
    for i in range(SERIES_N - 1):
        if t >= TILES[0]:
            check_badge(c, 1.0, 0.0, 40 + i * (TILE_S + TILE_GAP) + TILE_S - 6, y + 6, 15, GREEN_DK)
    check_badge(c, t, TILE3_OK, 40 + (SERIES_N - 1) * (TILE_S + TILE_GAP) + TILE_S - 6, y + 6, 15, GREEN_DK)
    if t >= NEXT_T:
        text(c, NEXT_LABEL, 40, y + 136, "uisb", 26, ACCENT, fade(t, NEXT_T, 0.14))


# ================================================================ reel11 pieces (copied)
def folder_icon(c, cx, cy, s, rgb, a=1.0):
    p = skia.Path()
    p.moveTo(cx - s * 0.5, cy - s * 0.32)
    p.lineTo(cx - s * 0.12, cy - s * 0.32)
    p.lineTo(cx, cy - s * 0.2)
    p.lineTo(cx + s * 0.5, cy - s * 0.2)
    p.lineTo(cx + s * 0.5, cy + s * 0.36)
    p.lineTo(cx - s * 0.5, cy + s * 0.36)
    p.close()
    c.drawPath(p, stroke(rgb, s * 0.10, a, StrokeJoin=skia.Paint.kRound_Join))


def draw_split(c, t, seg, vid, frame, fi):
    """reel9's draw_split + a split -> split push (SPLIT_PUSH)"""
    c.drawImage(plate(), 0, 0)
    draw_window(c, vid, frame, fi)
    name = seg[3]
    if name == "hook":
        draw_title(c, t)
        draw_hook(c, t)
    else:
        key = SPLIT_CARD[name]
        push = SPLIT_PUSH.get(name)
        if push is not None and t < push[1][1]:
            k = ease_in_out_cubic(prog(t, push[1]))
            pkey = push[0]
            place(c, split_box(pkey), CARD_H[pkey], lambda cc: CARD_FN[pkey](cc, t), dx=-k * (W + 60))
            place(c, split_box(key), CARD_H[key], lambda cc: CARD_FN[key](cc, t), dx=(1 - k) * (W + 60))
        else:
            a, sc = card_in(t, seg[0]) if push is None else (1.0, 1.0)
            dx = shake(t, CARD_SHAKE.get(key, []))
            drift = 1 + 0.03 * smooth(prog(t, (seg[0], seg[1])))
            place(c, split_box(key), CARD_H[key], lambda cc: CARD_FN[key](cc, t), a=a,
                  scale=sc * drift * punch(t, CARD_PUNCH.get(key, [])), dx=dx)
    draw_captions(c, t, seg)


# ================================================================ reel11's doc icon
DOC_COL = {"PDF": (220, 64, 52), "DOCX": (43, 108, 214), "XLSX": (33, 140, 80), "PPTX": (214, 98, 43)}


def doc_icon(c, x, y, h, kind="PDF", a=1.0):
    """a document with a folded corner and a coloured type band (top-left x, y)"""
    w = h * 0.78
    f = h * 0.26
    p = skia.Path()
    p.moveTo(x, y)
    p.lineTo(x + w - f, y)
    p.lineTo(x + w, y + f)
    p.lineTo(x + w, y + h)
    p.lineTo(x, y + h)
    p.close()
    c.drawPath(p, paint(WHITE, a))
    c.drawPath(p, stroke(HAIR, max(1.2, h * 0.02), a))
    q = skia.Path()
    q.moveTo(x + w - f, y)
    q.lineTo(x + w - f, y + f)
    q.lineTo(x + w, y + f)
    q.close()
    c.drawPath(q, paint(CREAM_2, a))
    rgb = DOC_COL.get(kind, ACCENT)
    c.drawRRect(rrect(x - h * 0.06, y + h * 0.52, w * 0.86, h * 0.24, h * 0.04), paint(rgb, a))
    ctext(c, kind, x - h * 0.06 + w * 0.43, y + h * 0.69, "xb", h * 0.15, WHITE, a)
    for i in range(3):
        skel(c, x + w * 0.16, y + h * (0.20 + 0.09 * i), w * (0.56 - 0.12 * i), max(2, h * 0.04), a, rgb=(226, 221, 211))


# ================================================================ reel14 cards
LEVELS = ["Low", "Medium", "High", "Extra", "Max"]
MODELS = [("Haiku 4.5", "Eng tez, eng arzon"), ("Sonnet 5.5", "Kundalik ishlar uchun"),
          ("Opus 5.5", "Murakkab vazifalar"), ("Fable 5.1", "Eng kuchli")]


def draw_title(c, t):
    title_line(c, t, ["Oddiy", "ishga"])
    accent_box(c, "Fable shart emas", 540, 322, 96, t, BOX_GROW, BOX_TEXT)


def model_chip2(c, x, y, name, level, rgb=ACCENT, a=1.0, size=21):
    s = f"{name} · {level}"
    w = tw(s, "uisb", size) + 48
    c.drawRRect(rrect(x, y, w, size * 1.9, size * 0.95), paint(INK, a))
    claude_mark(c, x + 20, y + size * 0.95, size * 0.45, a=a)
    text(c, s, x + 36, y + size * 1.32, "uisb", size, WHITE, a)
    return w


def effort_slider(c, t, x, y, w, keys, a=1.0, label=True):
    """five levels Low..Max; keys = [(t, level)] the thumb springs to"""
    lv = 0.0
    for i, (t0, v) in enumerate(keys):
        if t >= t0:
            prev = keys[i - 1][1] if i else 0
            lv = lerp(prev, v, ease_out_back(clamp((t - t0) / 0.3), 1.4))
    if label:
        text(c, "Effort", x, y - 20, "uisb", 22, GREY, a)
    c.drawRRect(rrect(x, y, w, 14, 7), paint(LIGHT_GREY, a))
    fx = x + w * lv / 4
    rgb = lerp_rgb(GREEN_DK, RED, clamp(lv / 4))
    c.drawRRect(rrect(x, y, max(14, fx - x), 14, 7), paint(rgb, a))
    for i, lab in enumerate(LEVELS):
        px = x + w * i / 4
        on = abs(lv - i) < 0.5
        c.drawCircle(px, y + 7, 7, paint(WHITE if px > fx else rgb, a))
        ctext(c, lab, px, y + 50, "uisb" if on else "ui", 21, INK if on else GREY, a)
    c.drawCircle(fx, y + 7, 18, blur_paint((0, 0, 0), 0.25 * a, 6))
    c.drawCircle(fx, y + 7, 17, paint(WHITE, a))
    c.drawCircle(fx, y + 7, 17, stroke(rgb, 4.0, a))
    return lv


def model_menu(c, t, y0, hl=None, on=(), on_t=None, a=1.0, compact=False):
    """claude.ai's model list; hl = (index, t) highlight hops; on = indices outlined"""
    step = 78 if compact else 94
    for i, (nm, desc) in enumerate(MODELS):
        y = y0 + i * step
        cur = hl is not None and any(i == j and t >= tj for j, tj in hl) and \
            max((tj for j, tj in hl if t >= tj), default=-1) == max((tj for j, tj in hl if j == i and t >= tj), default=-2)
        if cur:
            c.drawRRect(rrect(30, y, 786, step - 12, 18), paint(TINT, a))
        if i in on and (on_t is None or t >= on_t):
            c.drawRRect(rrect(30, y, 786, step - 12, 18), stroke(ACCENT, 2.4, a))
        claude_mark(c, 70, y + (step - 12) / 2, 16, a=a)
        text(c, nm, 104, y + 38, "uisb", 27, INK, a)
        text(c, desc, 104, y + (64 if not compact else 60), "ui", 20, GREY, a)


# ---------------------------------------------------------------- hook: easy tasks, heavy models
HOOK_H = 494.0
EASY = ["Tugma rangini oʻzgartir", "Matndagi xatoni tuzat", "Hujjatni oʻqib ber"]


def person(c, cx, cy, s, rgb, a=1.0):
    c.drawCircle(cx, cy - s * 0.34, s * 0.19, paint(rgb, a))
    q = skia.Path()
    q.moveTo(cx - s * 0.36, cy + s * 0.44)
    q.cubicTo(cx - s * 0.36, cy - s * 0.04, cx + s * 0.36, cy - s * 0.04, cx + s * 0.36, cy + s * 0.44)
    q.close()
    c.drawPath(q, paint(rgb, a))


PEOPLE_T = [0.55 + 0.07 * i for i in range(6)]       # "koʻpchilik odamni": people pop; "kuzataman": he watches


def card_hook(c, t):
    card_frame(c, 846, HOOK_H, t, fill=CREAM, title="claude.ai")
    out = smooth(prog(t, (EASY_T[0] - 0.25, EASY_T[0])))
    if out < 1:
        for i, t0 in enumerate(PEOPLE_T):
            if t < t0:
                continue
            s, a = pop_k(t, t0, 0.24, 0.5)
            x = 133 + i * 116
            scaled(c, x, 250, s * (1 - 0.3 * out), a * (1 - out), lambda x=x, i=i: person(c, x, 250, 110,
                                                                                        ACCENT if i % 2 == 0 else (205, 196, 182)))
    for i, (s, t0) in enumerate(zip(EASY, EASY_T)):
        if t < t0:
            continue
        y = 80 + i * 118
        k = ease_out_cubic(clamp((t - t0) / 0.2))
        bubble(c, s, y + 20 * (1 - k), right=lerp(700, 806, k), size=25, a=smooth(k / 0.5))
        pill(c, 806 - bubble_w(s, 25) - 104, y + 14, "oson", "uisb", 18, (225, 244, 230), GREEN_DK, a=smooth(k / 0.5))
        if t >= OPUS_T:
            nm, lv = ("Opus 5.5", "High") if t < FABLE_T else ("Fable 5.1", "Max")
            tt = OPUS_T if t < FABLE_T else FABLE_T
            sp, ap = pop_k(t, tt + 0.05 * i, 0.22, 0.6)
            xr = 806
            w = tw(f"{nm} · {lv}", "uisb", 21) + 48
            scaled(c, xr - w / 2, y + 88, sp, ap, lambda xr=xr, w=w, y=y, nm=nm, lv=lv: model_chip2(c, xr - w, y + 70, nm, lv))
    stamp(c, t, OVER_T, 260, 420, "Ortiqcha kuch", icon="x", rgb=RED, fill=(253, 236, 233), size=30)


def draw_hook(c, t):
    a, sc = card_in(t, HOOK_IN)
    place(c, HOOK_BOX, HOOK_H, lambda cc: card_hook(cc, t), a=a, scale=sc * punch(t, [OPUS_T, FABLE_T, OVER_T], 0.025))


# ---------------------------------------------------------------- take 1: the overkill bill
BILL_H = 600.0


def card_tk1(c, t):
    card_frame(c, 846, BILL_H, t, fill=CREAM, chrome=False)
    text(c, "Tugma rangini oʻzgartir", 40, 80, "uim", 30, INK)
    model_chip2(c, 40, 104, "Fable 5.1", "Max")
    k = ease_out_cubic(prog(t, BILL1))
    coin_drops(c, t, 520, 470, [BILL1[0] + 0.13 * i for i in range(14)], r=60, th=15)
    text(c, f"{fmt_n(45000 * k)}", 40, 330, "serifD", 110, RED if k > 0.3 else INK)
    text(c, "token", 44, 380, "uisb", 30, GREY)
    if t >= NEED1:
        sp, ap = pop_k(t, NEED1, 0.24, 0.5)
        scaled(c, 220, 500, sp, ap, lambda: pill(c, 40, 476, "kerak edi: 3 000", "uisb", 27, (225, 244, 230), GREEN_DK))


# ---------------------------------------------------------------- split 1: effort = how hard it tries
EFF_H = 470.0


def card_sp1(c, t):
    card_frame(c, 846, EFF_H, t, fill=CREAM, chrome=False)
    text(c, "Effort", 40, 92, "serifD", 60, INK)
    text(c, "= qancha kuch bilan ishlaydi", 210, 90, "uim", 28, GREY)
    lv = effort_slider(c, t, 80, 230, 686, [(EFF_IN, 1), (EFF_SWEEP[0], 4), (EFF_SWEEP[1] - 0.2, 2)], label=False)
    seg_bar(c, 80, 340, 686, 40, (lv + 1) / 5, 10, lerp_rgb(GREEN_DK, RED, clamp(lv / 4)), gap=4, r=5)
    text(c, "kuch", 80, 418, "uisb", 22, GREY)
    right_text(c, "token", 766, 418, "uisb", 22, GREY)


# ---------------------------------------------------------------- take 2 / split 2: easy tasks
TASK_H = 620.0


def card_tk2(c, t):
    card_frame(c, 846, TASK_H, t, fill=CREAM, chrome=False)
    pill(c, 40, 40, "1. Oson vazifa", "uisb", 26, (225, 244, 230), GREEN_DK)
    if t >= DOC2:
        s, a = pop_k(t, DOC2, 0.24, 0.6)

        def _doc():
            doc_icon(c, 60, 130, 170, "PDF")
            text(c, "Shartnoma.pdf", 240, 190, "uisb", 30, INK)
            text(c, "Oʻqib, qisqacha ayt", 240, 232, "ui", 25, GREY)
            if t >= READ2[0]:
                k = prog(t, READ2)
                c.drawRect(skia.Rect.MakeXYWH(50, 140 + 160 * k, 160, 4), paint(ACCENT))
        scaled(c, 300, 220, s, a, _doc)
    if t >= THING2:
        s, a = pop_k(t, THING2, 0.24, 0.6)

        def _t():
            c.drawRRect(rrect(40, 360, 766, 200, 22), paint(WHITE))
            c.drawRRect(rrect(40, 360, 766, 200, 22), stroke(HAIR, 1.5))
            text(c, "Bitta narsani oʻzgartir", 70, 420, "uisb", 30, INK)
            mini_button_r(c, 70, 450, (40, 167, 90), "Yuborish", 12)
        scaled(c, 423, 460, s, a, _t)


def mini_button_r(c, x, y, rgb, label, r, w=260.0, h=76.0):
    c.drawRRect(rrect(x, y, w, h, r), paint(rgb))
    ctext(c, label, x + w / 2, y + h / 2 + 11, "uisb", 30, WHITE)


def card_sp2(c, t):
    card_frame(c, 846, TASK_H, t, fill=CREAM, chrome=False)
    pill(c, 40, 40, "1. Oson vazifa", "uisb", 26, (225, 244, 230), GREEN_DK)
    text(c, "Tugmaning rangi va shakli", 40, 160, "uisb", 30, INK)
    kc = ease_in_out_cubic(prog(t, (COLOR2, COLOR2 + 0.3)))
    ks = ease_in_out_cubic(prog(t, (SHAPE2, SHAPE2 + 0.3)))
    rgb = lerp_rgb((40, 167, 90), BTN_BLUE, kc)
    r = lerp(12, 46, ks)
    sk = 1 + bump(t, COLOR2, 0.10, 0.22) + bump(t, SHAPE2, 0.10, 0.22)
    scaled(c, 423, 300, sk, 1.0, lambda: mini_button_r(c, 253, 254, rgb, "Yuborish", r, w=340, h=92))
    if t >= COLOR2:
        text(c, "rang ✓", 120, 430, "uisb", 26, GREEN_DK, fade(t, COLOR2, 0.12))
    if t >= SHAPE2:
        text(c, "shakl ✓", 560, 430, "uisb", 26, GREEN_DK, fade(t, SHAPE2, 0.12))
    stamp(c, t, OK2, 423, 530, "Oson ish", icon="check", rgb=GREEN_DK, fill=(232, 246, 236), size=32)


# ---------------------------------------------------------------- take 3 / split 3: the recipe for easy tasks
REC_H = 660.0


def card_tk3(c, t):
    card_frame(c, 846, REC_H, t, fill=CREAM, title="claude.ai")
    model_menu(c, t, 70, hl=[(1, PICK3)], on=(1,), on_t=PICK3, compact=True)
    effort_slider(c, t, 80, 450, 686, [(C_TK3, 1), (HIGH3, 2)])
    stamp(c, t, TAVSIYA3, 600, 590, "★ Tavsiya", icon="check", rgb=ACCENT, fill=(253, 240, 233), size=32)


def card_sp3(c, t):
    card_frame(c, 846, REC_H, t, fill=CREAM, chrome=False)
    model_chip2(c, 40, 40, "Sonnet 5.5", "High", size=24)
    text(c, "Token", 40, 190, "uisb", 26, GREY)
    if t >= CHEAP3:
        k = ease_out_cubic(prog(t, (CHEAP3, CHEAP3 + 0.3)))
        c.drawRRect(rrect(40, 210, 766, 34, 17), paint(LIGHT_GREY))
        c.drawRRect(rrect(40, 210, max(34, 766 * 0.07 * k), 34, 17), paint(GREEN_DK))
        right_text(c, f"{fmt_n(3000 * k)} token", 806, 190, "xb", 30, GREEN_DK)
        text(c, "Fable Max bilan edi: 45 000", 40, 290, "ui", 24, RED, fade(t, CHEAP3 + 0.2, 0.15))
    text(c, "Tezlik", 40, 400, "uisb", 26, GREY)
    if t >= FAST3:
        sp, ap = pop_k(t, FAST3, 0.26, 0.5)

        def _f():
            c.drawRRect(rrect(40, 420, 360, 110, 26), paint(INK))
            bolt(c, 100, 475, 54, YEL)
            text(c, "4 soniya", 140, 494, "serifD", 54, WHITE)
        scaled(c, 220, 475, sp, ap, _f)


# ---------------------------------------------------------------- split 4 / take 4: hard tasks
HARD_H = 560.0


def gauge(c, t, cx, cy, r, val):
    """a half-circle difficulty gauge, val 0 (oson) .. 1 (qiyin)"""
    for i, rgb in enumerate((GREEN_DK, AMBER, RED)):
        p = skia.Path()
        p.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), 180 + i * 60 + 2, 56)
        c.drawPath(p, stroke(rgb, r * 0.16))
    ang = math.radians(180 + 180 * val)
    c.drawLine(cx, cy, cx + r * 0.82 * math.cos(ang), cy + r * 0.82 * math.sin(ang),
               stroke(INK, 8, StrokeCap=skia.Paint.kRound_Cap))
    c.drawCircle(cx, cy, 16, paint(INK))
    text(c, "Oson", cx - r - 10, cy + 44, "uisb", 22, GREEN_DK)
    right_text(c, "Qiyin", cx + r + 10, cy + 44, "uisb", 22, RED)


def card_sp4(c, t):
    card_frame(c, 846, HARD_H, t, fill=CREAM, chrome=False)
    pill(c, 40, 40, "2. Qiyin vazifa", "uisb", 26, (253, 228, 224), RED)
    v = 0.15 + 0.75 * ease_out_back(prog(t, (HARD4, HARD4 + 0.4)), 1.6)
    gauge(c, t, 423, 380, 230, v)


def card_tk4(c, t):
    card_frame(c, 846, HARD_H, t, fill=CREAM, chrome=False)
    pill(c, 40, 40, "2. Qiyin vazifa", "uisb", 26, (253, 228, 224), RED)
    text(c, "Reja", 40, 150, "uisb", 26, GREY)
    for i, s in enumerate(["1. Foydalanuvchi va rollar", "2. Toʻlov tizimi", "3. Maʼlumotlar bazasi"]):
        if t >= PLAN4[i]:
            text(c, s, 40, 196 + i * 44, "ui", 25, INK, fade(t, PLAN4[i], 0.12))
            check_badge(c, t, PLAN4[i] + 0.1, 380, 188 + i * 44, 12, GREEN_DK)
    text(c, "Arxitektura", 440, 150, "uisb", 26, GREY)
    k = prog(t, ARCH4)
    boxes = [("Frontend", 520, 190), ("API", 700, 190), ("Auth", 520, 300), ("DB", 700, 300)]
    for j, (nm, x, y) in enumerate(boxes):
        if k >= j * 0.2:
            s, a = pop_k(t, ARCH4[0] + (ARCH4[1] - ARCH4[0]) * j * 0.2, 0.22, 0.5)
            scaled(c, x, y, s, a, lambda nm=nm, x=x, y=y: (c.drawRRect(rrect(x - 72, y - 30, 144, 60, 14), paint(INK)),
                                                           ctext(c, nm, x, y + 9, "uisb", 22, WHITE)))
    if k >= 0.85:
        a = fade(t, ARCH4[0] + (ARCH4[1] - ARCH4[0]) * 0.85, 0.15)
        pen = stroke(ACCENT, 3.0, a)
        c.drawLine(592, 190, 628, 190, pen)
        c.drawLine(520, 220, 520, 270, pen)
        c.drawLine(700, 220, 700, 270, pen)
        c.drawLine(592, 300, 628, 300, pen)


# ---------------------------------------------------------------- take 5 / split 5: Fable or Opus, Extra or High
HMENU_H = 660.0


def card_tk5(c, t):
    card_frame(c, 846, HMENU_H, t, fill=CREAM, title="claude.ai")
    model_menu(c, t, 80, hl=[(3, FABLE5), (2, OPUS5)], on=(2, 3), on_t=OPUS5)
    if t >= OPUS5:
        for i, tt in ((2, OPUS5), (3, FABLE5)):
            check_badge(c, t, OPUS5 + 0.05 * (i - 2), 770, 80 + i * 94 + 41, 18, GREEN_DK)


def card_sp5(c, t):
    card_frame(c, 846, HMENU_H, t, fill=CREAM, chrome=False)
    model_chip2(c, 40, 40, "Fable / Opus", "?", size=24)
    effort_slider(c, t, 80, 240, 686, [(C_SP5, 1), (EXTRA5, 3), (HIGH5, 2)])
    if t >= EXTRA5:
        sp, ap = pop_k(t, EXTRA5, 0.22, 0.5)
        scaled(c, 220, 420, sp, ap, lambda: pill(c, 40, 396, "Extra", "uisb", 28, ACCENT, WHITE))
    if t >= HIGH5:
        sp, ap = pop_k(t, HIGH5, 0.22, 0.5)
        scaled(c, 420, 420, sp, ap, lambda: (text(c, "yoki", 190, 432, "serif", 34, GREY),
                                              pill(c, 270, 396, "High", "uisb", 28, ACCENT, WHITE)))
    text(c, "Koʻproq oʻylaydi, sekinroq, qimmatroq", 40, 540, "ui", 24, GREY, fade(t, HIGH5 + 0.2, 0.2))


# ---------------------------------------------------------------- take 6: it thinks harder
THINK_H = 620.0
STEPS = ["Talablarni ajrataman…", "Variantlarni solishtiraman…", "Xavflarni tekshiraman…", "Eng yaxshi rejani tanlayman"]


def card_tk6(c, t):
    card_frame(c, 846, THINK_H, t, fill=CREAM, title="claude.ai")
    claude_mark(c, 64, 100, 20, t=t, spin=t < THINK6[1])
    text(c, "Oʻylayapti…" if t < THINK6[1] else "Oʻyladi: 2 daqiqa", 98, 110, "uisb", 28, INK)
    c.drawRRect(rrect(40, 150, 766, 300, 18), paint(CREAM_2))
    for i, s in enumerate(STEPS):
        t0 = THINK6[0] + (THINK6[1] - THINK6[0]) * i / 4
        if t >= t0:
            y = 200 + i * 62
            text(c, s, 70, y, "ui", 26, INK if i == 3 else (92, 88, 80), fade(t, t0, 0.14))
            check_badge(c, t, t0 + 0.3, 770, y - 8, 14, GREEN_DK)
    stamp(c, t, ZOR6, 560, 530, "Zoʻr tushadi", icon="check", rgb=GREEN_DK, fill=(232, 246, 236), size=32)


# ---------------------------------------------------------------- take 7: everyday tasks -> Opus 5.5 Medium
def card_tk7(c, t):
    card_frame(c, 846, REC_H, t, fill=CREAM, title="claude.ai")
    model_menu(c, t, 70, hl=[(2, OPUS7)], on=(2,), on_t=OPUS7, compact=True)
    effort_slider(c, t, 80, 450, 686, [(C_TK7, 2), (MED7, 1)])
    pill(c, 40, 570, "3. Oʻrtacha vazifa", "uisb", 24, TINT, TAG_INK)


# ---------------------------------------------------------------- end: the three recipes, 90 %, the series
END_H = 680.0
TILE_S = 84.0
TILE_GAP = (766 - 8 * TILE_S) / 7
SERIES_N = 7
NEXT_LABEL = "Keyingisi: pik soatlar →"
TILE3_OK = TILE7_OK
RECIPES = [("Oson", "Sonnet 5.5 · High", GREEN_DK), ("Qiyin", "Fable / Opus · Extra", RED),
           ("Oʻrtacha", "Opus 5.5 · Medium", ACCENT)]


def card_end(c, t):
    card_frame(c, 846, END_H, t, fill=CREAM, chrome=False)
    for i, (lab, rec, rgb) in enumerate(RECIPES):
        y = 50 + i * 86
        c.drawRRect(rrect(40, y, 766, 72, 18), paint(WHITE))
        c.drawRRect(rrect(40, y, 766, 72, 18), stroke(rgb if i == 2 else HAIR, 2.4 if i == 2 else 1.4))
        text(c, lab, 70, y + 46, "uisb", 27, rgb)
        right_text(c, rec, 780, y + 46, "uim", 26, INK)
    k = ease_out_cubic(prog(t, PCT_E))
    text(c, f"{int(round(90 * k))}%", 40, 400, "serifD", 104, ACCENT)
    text(c, "tasklar uchun yetadi", 246, 390, "uim", 28, GREY)
    stamp(c, t, TEJALDI, 640, 360, "Bemalol", icon="check", rgb=GREEN_DK, fill=(232, 246, 236), size=30)
    c.drawRect(skia.Rect.MakeXYWH(40, 440, 766, 1.4), paint(HAIR))
    series_strip(c, t, y=516.0)


CARD_H = {"tk1": BILL_H, "sp1": EFF_H, "tk2": TASK_H, "sp2": TASK_H, "tk3": REC_H, "sp3": REC_H, "sp4": HARD_H,
          "tk4": HARD_H, "tk5": HMENU_H, "sp5": HMENU_H, "tk6": THINK_H, "tk7": REC_H, "end": END_H}
CARD_FN = {"tk1": card_tk1, "sp1": card_sp1, "tk2": card_tk2, "sp2": card_sp2, "tk3": card_tk3, "sp3": card_sp3,
           "sp4": card_sp4, "tk4": card_tk4, "tk5": card_tk5, "sp5": card_sp5, "tk6": card_tk6, "tk7": card_tk7,
           "end": card_end}
SPLIT_CARD = {"sp1": "sp1", "sp2": "sp2", "sp3": "sp3", "sp4": "sp4", "sp5": "sp5", "end": "end"}
TAKE_CARD = {"tk1": "tk1", "tk2": "tk2", "tk3": "tk3", "tk4": "tk4", "tk5": "tk5", "tk6": "tk6", "tk7": "tk7"}
PUSH_FROM = {"tk5": ("tk4", PUSH5)}
SPLIT_PUSH = {"sp4": ("sp3", PUSH4)}
CARD_PUNCH = {"tk1": [NEED1], "sp1": [EFF_SWEEP[0]], "tk2": [DOC2, THING2], "sp2": [OK2], "tk3": [HIGH3, TAVSIYA3],
              "sp3": [CHEAP3, FAST3], "sp4": [HARD4], "tk5": [OPUS5], "sp5": [EXTRA5, HIGH5], "tk6": [ZOR6],
              "tk7": [MED7], "end": [TEJALDI]}
CARD_SHAKE = {"sp4": [HARD4]}


def draw_full_scene(c, t, seg, vid, fi):
    draw_full(c, vid, fi)
    draw_captions(c, t, seg)
    if seg[3] == "f1":
        wall_chip(c, t, seg, CHIP_F1, "1. Oson")
    else:
        wall_chip(c, t, seg, CHIP_F2, "3. Oʻrtacha")


SFX.sort()


# ---------------------------------------------------------------- motion blur windows
def _pop(t0, n=5, d=0.26):
    return (t0, t0 + d, n)


MOVES = [(*PUSH4, 12), (*PUSH5, 12), (*EFF_SWEEP, 4),
         _pop(OPUS_T, 4), _pop(FABLE_T, 4), _pop(OVER_T, 5, 0.2), _pop(NEED1, 4), _pop(CHIP_F1, 5, 0.28),
         _pop(DOC2, 4), _pop(THING2, 4), _pop(OK2, 5, 0.2), _pop(TAVSIYA3, 5, 0.2), _pop(FAST3, 4), _pop(HARD4, 4, 0.4),
         _pop(EXTRA5, 4), _pop(HIGH5, 4), _pop(ZOR6, 5, 0.2), _pop(CHIP_F2, 5, 0.28), _pop(TEJALDI, 5, 0.2),
         _pop(YT_POP, 6, 0.36), _pop(PLUS_POP, 5, 0.30)] + \
        [_pop(x, 3, 0.22) for x in EASY_T + TILES] + [(x, x + 0.17, 3) for x in [BILL1[0] + 0.13 * i for i in range(14)]]



# ---------------------------------------------------------------- io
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


def decode_cmd(extra_in=(), extra_out=()):
    return [FFMPEG, "-v", "error", *extra_in, "-i", SRC, *extra_out,
            "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba",
            "-f", "rawvideo", "-pix_fmt", "rgba", "-"]


def grab(fi):
    """one source frame: fast seek to just before frame fi, then take the first frame (frame-accurate decode);
    the CTA frames after his footage reuse his last frame (unseen)"""
    fi = min(fi, NSRC - 1)
    ss = max(0.0, (fi - 0.3) / FPS)
    raw = subprocess.run(decode_cmd(("-ss", f"{ss:.4f}"), ("-frames:v", "1")), capture_output=True, check=True).stdout
    return np.frombuffer(raw[:SW * H * 4], np.uint8).reshape(H, SW, 4).copy()


def preview(times, scale=0.3, name="sheet"):
    tiles = []
    for t in times:
        fi = min(int(round(t * FPS)), NFRAMES - 1)
        t = fi / FPS
        fr = grab(fi)
        out = render_frame(fr, t, np.zeros((H, W, 4), np.uint8), fi)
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
    """frames f0..f1-1 (a chunk, for parallel renders: seek to just before f0; concat the chunks with -c copy).
    Past his last frame (the CTA) the last frame is held; it is never seen."""
    seek = ("-ss", f"{max(0.0, (f0 - 0.3) / FPS):.4f}") if f0 > 0 else ()
    dec = subprocess.Popen(decode_cmd(seek), stdout=subprocess.PIPE, bufsize=SW * H * 4) if f0 < NSRC else None
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
         "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,"
                "setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    out = np.zeros((H, W, 4), np.uint8)
    frame = None if dec is not None else grab(NSRC - 1)
    i = f0
    while i < f1:
        if i < NSRC and dec is not None:
            raw = dec.stdout.read(SW * H * 4)
            if len(raw) < SW * H * 4:
                break
            frame = np.frombuffer(raw, np.uint8).reshape(H, SW, 4)
        enc.stdin.write(render_frame(frame, i / FPS, out, i).tobytes())
        i += 1
        if i % 90 == 0:
            print(f"  frame {i}  t={i / FPS:.2f}", flush=True)
    enc.stdin.close()
    enc.wait()
    if dec is not None:
        dec.kill()
        dec.wait()
    print("frames", f0, "..", i, "->", out_path)


if __name__ == "__main__":
    os.makedirs(f"{SP}/prev", exist_ok=True)
    cmd = sys.argv[1]
    if cmd == "preview":
        preview([float(x) for x in sys.argv[2:]])
    elif cmd == "still":
        fi = min(int(round(float(sys.argv[2]) * FPS)), NFRAMES - 1)
        fr = grab(fi)
        out = render_frame(fr, fi / FPS, np.zeros((H, W, 4), np.uint8), fi)
        Image.fromarray(out[..., :3]).save(f"{SP}/prev/still_{fi / FPS:.2f}.png")
        print(f"{SP}/prev/still_{fi / FPS:.2f}.png")
    elif cmd == "full":
        full(sys.argv[2], *(int(x) for x in sys.argv[3:5]))
