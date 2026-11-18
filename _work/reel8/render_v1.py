"""reel8 montage (sources/REELS/clusag/r1_v1.mp4, 50.15 s, 1680x1920 strip -> 1080x1920, 29.97 fps): clusag reel 1 of 8,
"your 10th message costs 11x the first -> use the Edit button".

"Bilarmidingiz siz Claudeʼga yozgan oʻninchi xabar birinchi yozgan xabaringizdan oʻn bir marta qimmat ekanini. Yoʻq,
 gap promptda emas. Balki, Claude yangi xabaringizni oʻqish uchun boshida yozgan har bitta xabaringizni qaytadan oʻqib
 chiqadi va shu orqali sizning limitingiz … juda ham tez ketib qoladi. Koʻpchilik qiladigan eng katta xato … yana xabar
 yozishi. [his four corrections] Bunaqa holatda eng zoʻr yechim … edit tugmasi, qalamcha tugmasini bosish orqali,
 oʻzgartirib, tahrirlab qaytadan joʻnatish. Shu orqali … Claude oʻz tokenlarini tejab qoladi."

The source is a pre-cut of the 11-min YouTube talk (_work/clreels/cut.py): a full-height strip of the 4K frame, so the
renderer frames his head per shot (his own jump cuts + our joints, r1_cuts_v1.json): his full shot is the 1080 of the 1680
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
SRC = f"{ROOT}/sources/REELS/clusag/r1_v1.mp4"
CUTS = json.load(open(f"{ROOT}/sources/REELS/clusag/r1_cuts_v1.json", encoding="utf-8"))
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1080, 1920
SW = 1680                      # the source strip is 1680 wide
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = CUTS["frames"]       # 1503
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
C_FULL1 = at_frame(170)  # "Yoʻq, gap promptda emas"     his jump cut 5.67: his full shot, promptda / EMAS
C_TK1 = cut(6.88)        # "Balki, Claude yangi…"        takeover: the claude.ai thread, the read line
C_SP1 = cut(12.70)       # "va shu orqali … limitingiz"  split: the limit card takes three bites
C_FULL2 = at_frame(500)  # "Koʻpchilik qiladigan…"       joint 16.68: his full shot, eng katta / XATO
C_SP2 = cut(18.67)       # "bu sunʼiy intellekt…"        split: the wrong reply, the correction sent
C_TK2 = at_frame(753)    # "Yoʻq, men uni qil demadim…"  his jump cut 25.13: takeover, his four corrections
C_WH = at_frame(935)     # "Bunaqa holatda eng zoʻr…"    joint 31.20: white chapter "Eng zoʻr / yechim"
C_TK3 = cut(33.15)       # "biz yozgan xabarimizni…"     takeover (glide): the Edit button
C_SP3 = cut(40.81)       # "Shu orqali … bermaymiz"      split: the compare card, left column
C_TK4 = at_frame(1313)   # "oʻsha oʻzimiz bergan…"       joint 43.81: takeover, the compare card's right column
C_END = at_frame(1420)   # "va shu orqali … tejab qoladi" his jump cut 47.38: split, the limit refills + series

SEGS = [(0.0, C_FULL1, "split", "hook"), (C_FULL1, C_TK1, "full", "f1"), (C_TK1, C_SP1, "take", "tk1"),
        (C_SP1, C_FULL2, "split", "sp1"), (C_FULL2, C_SP2, "full", "f2"), (C_SP2, C_TK2, "split", "sp2"),
        (C_TK2, C_WH, "take", "tk2"), (C_WH, C_TK3, "white", "ch"), (C_TK3, C_SP3, "take", "tk3"),
        (C_SP3, C_TK4, "split", "sp3"), (C_TK4, C_END, "take", "tk4"), (C_END, END + 1, "split", "end")]

# hook: Bilarmidingiz 0.08 · siz 0.60 · Claudeʼga 0.82 · yozgan 1.20 · oʻninchi 1.70 · xabar 2.06 · birinchi 2.50 ·
#   yozgan 2.88 · xabaringizdan 3.20 · oʻn 4.04 · bir 4.20 · marta 4.38 · qimmat 4.66 · ekanini 4.98
TITLE_WORDS = [0.05]
BOX_GROW = (0.12, 0.29)
BOX_TEXT = (0.27, 0.45)
HOOK_IN = 0.08
BARS0 = 1.68                             # "oʻninchi xabar": the ten bars grow in a wave (row i at BARS0 + 0.06 i)
ONE_RING = 2.48                          # "birinchi": a ring round row 1 and its "1×"
ELEVEN = (4.02, 4.62)                    # "oʻn bir marta": row 10's label rolls 1× -> 11×
QIMMAT = 4.64                            # "qimmat": row 10 turns red and glows
# full 1: Yoʻq 5.74 · gap 6.00 · promptda 6.20 · emas 6.52
PROMPTDA = 6.18
EMAS = 6.50
# take 1: Balki 6.88 · Claude 7.32 · yangi 7.88 · xabaringizni 8.16 · oʻqish 8.56 · uchun 8.82 · boshida 9.26 ·
#   yozgan 9.58 · har 9.98 · bitta 10.24 · xabaringizni 10.50 · qaytadan 11.28 · oʻqib 11.86 · chiqadi 12.04
TK1_TYPE = (6.98, 7.84)                  # the new message types in the composer
TK1_SEND = 8.14                          # "xabaringizni": sent; the thread scrolls up to show it
READ = (9.24, 12.34)                     # "boshida … oʻqib chiqadi": the read line runs down the whole thread
# split 1: va 12.70 · shu 12.86 · orqali 13.08 · sizning 13.54 · limitingiz 13.86 · yaʼni 14.42 · tezda 14.70 ·
#   juda 15.32 · ham 15.58 · tez 15.76 · ketib 16.00 · qoladi 16.22
LIM_RING = 13.84
BITES = [14.68, 15.30, 15.74]            # "tezda", "juda", "tez": the meter loses a chunk each time
BITE_TO = [0.72, 0.48, 0.26, 0.04]
LIM_OUT = 15.98                          # "ketib qoladi": red "Limit tugadi" stamp
# full 2: Koʻpchilik 16.76 · qiladigan 17.20 · eng 17.74 · katta 17.89 · xato 18.18
ENG = 17.72
XATO = 18.16
# split 2: bu 18.67 · sunʼiy 18.92 · intellekt 19.17 · qachonki 19.53 · xato 20.17 · javob 20.46 · bersa 20.75 ·
#   yoki 21.11 · xato 21.37 · qilsa 21.65 · uni 22.29 · oʻsha 22.51 · joyda 22.68 · qaytadan 22.89 · toʻgʻrilab 23.39 ·
#   yana 24.04 · xabar 24.27 · yozishi 24.65
REPLY2 = (18.70, 19.60)                  # Claude's answer streams in
ERR = [20.15, 21.35]                     # each "xato": a line goes red with a wavy underline and a ✗
FIX_TYPE = (22.86, 23.80)                # "qaytadan toʻgʻrilab": the correction types
FIX_SEND = 24.25                         # "xabar": sent
PLUS1 = 24.62                            # "yozishi": "+1 xabar"
# take 2: his four lines (sentences 4-7) are typed into bubbles word by word; each gets a wrong reply
CHAIN_REPLY_LAG = 0.06
CHAIN_TOKENS = [1800, 6200, 11500, 16300, 21400]
CHAIN_LIMIT = [0.42, 0.30, 0.19, 0.10, 0.03]
# white: Bunaqa 31.29 · holatda 31.59 · eng 32.11 · zoʻr 32.29 · yechim 32.51 · bu 32.89
CH_HEAD = 32.08
CH_BOX_GROW = (32.48, 32.65)
CH_BOX_TEXT = (32.63, 32.80)
# take 3: biz 33.15 · yozgan 33.39 · xabarimizni 33.75 · qaytadan 34.79 · oʻsha 35.51 · edit 35.89 · tugmasi 36.15 ·
#   qalamcha 36.59 · tugmasini 36.99 · bosish 37.47 · orqali 37.77 · oʻzgartirib 38.51 · tahrirlab 39.11 ·
#   qaytadan 39.63 · joʻnatish 40.09
GLIDE = (C_TK3, C_TK3 + 0.30)
CUR_IN = (33.62, 34.02)                  # "xabarimizni": the cursor glides onto the bubble, copy + ✎ show
CUR_PEN = (35.46, 35.80)                 # "oʻsha": it moves to the ✎
EDIT_RING = 35.87                        # "edit": ring + "Edit" tooltip
PEN_PULSE = 36.57                        # "qalamcha"
CLICK1 = 37.45                           # "bosish": click, the bubble opens into the edit box
OPEN = (37.50, 37.80)
SEL_OLD = (38.49, 38.72)                 # "oʻzgartirib": the old text is selected...
DEL_OLD = 38.82                          # ...and deleted
NEW_TYPE = (39.09, 39.60)                # "tahrirlab": the new text types
CUR_SAVE = (39.64, 40.02)
CLICK2 = 40.07                           # "joʻnatish": Save
CLOSE = (40.08, 40.28)                   # the box closes into the bubble, "‹ 2 / 2 ›"
REGEN = (40.28, 40.54)                   # the reply regenerates clean, ✓
NEW_TEXT = "Faqat 2-faylni oʻzgartir"
OLD_TEXT = "Menga bu faylni oʻzgartir."
# split 3: Shu 40.81 · orqali 40.99 · biz 41.41 · yangi 41.57 · Claudeʼga 41.97 · koʻproq 42.53 · prompt 42.99 ·
#   bermaymiz 43.27
L_STACK = [42.50 + 0.09 * i for i in range(5)]    # "koʻproq prompt": five bubbles stack in the left column
L_BAR = (42.96, 43.24)                   # "prompt": the long red token bar
L_X = 43.25                              # "bermaymiz": ✗, the column dims
# take 4: oʻsha 43.93 · oʻzimiz 44.19 · bergan 44.51 · promptni 44.83 · tahrirlab 45.23 · qayta 46.19 · oʻsha 46.47 ·
#   promptni 46.67 · beramiz 47.01
R_BUB = 44.81                            # "promptni": one bubble in the right column
R_PEN = 45.21                            # "tahrirlab": its ✎ pulses, the text swaps
R_PAGER = 46.17                          # "qayta": "‹ 2 / 2 ›"
R_BAR = (46.95, 47.15)                   # "beramiz": the short green bar...
R_OK = 47.00                             # ...and ✓
# end: va 47.49 · shu 47.61 · orqali 47.77 · Claude 48.17 · oʻz 48.51 · tokenlarini 48.73 · tejab 49.35 · qoladi 49.71
TILES = [47.48 + 0.05 * i for i in range(8)]   # the series strip's eight tiles pop in
TILE1_OK = 48.71                         # "tokenlarini": tile 1 gets its ✓
REFILL = (49.33, 49.68)                  # "tejab": the meter refills to 78 %
TEJALDI = 49.69                          # "qoladi": the "✓ Tejaldi" stamp
NEXT_T = 48.98                           # tile 2 starts pulsing, "Keyingisi: Yangi chat"

# sounds: (time, kind, peak dB, pan); voice peaks at about -1.4 dB. Dense like the references (reels only).
SFX = [
    (0.02, "whoosh", -27, 0.0), (BARS0, "ticks", -31, 0.0),
    (ONE_RING, "pop", -29, -0.2), (ELEVEN[0], "ticks", -31, 0.2), (QIMMAT, "error", -28, 0.2),
    (C_FULL1, "whoosh", -27, 0.0), (EMAS, "pop", -27, 0.0),
    (C_TK1, "whoosh", -27, 0.0), (TK1_TYPE[0], "typing", -31, 0.0), (TK1_SEND, "click", -25, 0.3),
    (READ[0], "sweep", -30, 0.0), (READ[1] - 0.1, "ding", -29, 0.0),
    (C_SP1, "whoosh", -27, 0.0),
    (BITES[0], "thump", -27, 0.0), (BITES[1], "thump", -27, 0.0), (BITES[2], "thump", -27, 0.0),
    (LIM_OUT, "clunk", -26, 0.0),
    (C_FULL2, "whoosh", -27, 0.0), (XATO, "pop", -27, 0.0),
    (C_SP2, "whoosh", -27, 0.0), (ERR[0], "error", -29, 0.2), (ERR[1], "error", -29, 0.2),
    (FIX_TYPE[0], "typing", -31, 0.0), (FIX_SEND, "click", -25, 0.3), (PLUS1, "pop", -29, -0.2),
    (C_TK2, "whoosh", -27, 0.0),                            # + a tick per bubble and an error per reply (below)
    (C_WH, "whoosh", -27, 0.0), (CH_BOX_GROW[0], "pop", -29, 0.0),
    (C_TK3, "whoosh", -28, 0.0), (CLICK1, "click", -25, 0.2),
    (NEW_TYPE[0], "typing", -31, 0.0), (CLICK2, "click", -25, 0.2), (REGEN[1], "ding", -29, 0.0),
    (C_SP3, "whoosh", -27, 0.0), (L_STACK[0], "ticks", -31, -0.2), (L_X, "error", -29, -0.2),
    (C_TK4, "whoosh", -27, 0.0), (R_BUB, "pop", -29, 0.2), (R_OK, "ding", -28, 0.2),
    (C_END, "whoosh", -27, 0.0), (REFILL[0], "sweep", -30, 0.0),
    (TEJALDI, "kaching", -27, 0.0)]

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
    [(2, []), (2, [0]), (2, [0]), (2, [0]), (1, []), (3, []), (2, [0])],
    [(1, []), ("SPECIAL", 3)],
    [(2, [1]), (2, [0]), (2, []), (2, [0]), (3, [2]), (1, [0]), (2, []),
     (3, []), (2, [1]), (2, []), (3, [2]), (2, [1], [0])],
    [(2, []), ("SPECIAL", 3), (3, []), (1, []), (3, [0], [0]), (3, [1], [1]), (3, []), (2, [1]), (3, [1])],
    [("SPECIAL", 7)], [("SPECIAL", 5)], [("SPECIAL", 3)], [("SPECIAL", 4)],
    [(2, []), ("SPECIAL", 4), (2, []), (1, [0]), (2, []), (2, [0]), (2, [0]), (2, [0]), (1, [0]), (1, [0]),
     (2, [1])],
    [(2, []), (3, [2]), (2, [1]), (1, [0], [0]), (3, []), (2, [1]), (3, [0]), (1, [0]), (3, []), (3, [2]), (2, [0])],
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
    for line in open(f"{SP}/transcript_v1.txt"):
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
        a = np.array(Image.open(f"{SP}/matte_v1/{n}"), np.float32) / 255
        rows = np.where((a[:, 200:1480] > 0.5).any(1))[0]
        top = int(rows[0]) if len(rows) else -1
        blk = a[max(top, 0):max(top, 0) + 260]
        m = blk.sum()
        cx = float((blk * np.arange(SW)[None, :]).sum() / m) if m > 0 else SW / 2
        out.append({"top": top, "cx": cx})
    return out + [out[-1]] * (NFRAMES - len(out))


HEAD = json.load(open(f"{SP}/head_v1.json")) if os.path.exists(f"{SP}/head_v1.json") else _head_from_pngs()
SHOTS = sorted(set([0] + CUTS["shot_starts"] + [int(round(j * FPS)) for j in CUTS["joints"]]))


def _shot_stats():
    """per shot: head centre x, hair top, head width (the matte's extent 230 rows under the hair top); his own
    jump cuts change the zoom (head 555-632 px wide), so the split scales each shot to one head size"""
    out = []
    for a, b in zip(SHOTS, SHOTS[1:] + [NFRAMES]):
        hs = HEAD[a:b] or HEAD[-1:]
        cx = float(np.median([h["cx"] for h in hs]))
        tops = [h["top"] for h in hs if h["top"] >= 0]
        top = float(np.median(tops)) if tops else 150.0
        ws = []
        for f in range(a, min(b, NFRAMES), 6):
            fn = f"{SP}/matte_v1/{f:04d}.png"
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
    m = np.array(Image.open(f"{SP}/matte_v1/{min(fi, NFRAMES - 1):04d}.png"), np.uint16)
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


def composer(c, t, y, h, s="", typing=False, placeholder="Javob yozing…", send_t=None, ready=False):
    c.drawRRect(rrect(30, y + 6, 786, h, 24), blur_paint((0, 0, 0), 0.10, 14))
    c.drawRRect(rrect(30, y, 786, h, 24), paint(WHITE))
    c.drawRRect(rrect(30, y, 786, h, 24), stroke(HAIR, 1.6))
    base = y + 46
    if s:
        text(c, s, 60, base, "ui", 26, INK)
        caret(c, 60 + tw(s, "ui", 26) - 2, base, 26, t, INK, on=typing)
    else:
        text(c, placeholder, 60, base, "ui", 26, (150, 146, 138))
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


# ---------------------------------------------------------------- the title (hook)
def draw_title(c, t):
    size = 80.0
    ctext(c, "10-xabaringiz", 540, 300, "bold", size, INK, fade(t, TITLE_WORDS[0], 0.09))
    accent_box(c, "11× qimmat", 540, 322, 96, t, BOX_GROW, BOX_TEXT)


# ---------------------------------------------------------------- hook: what each message costs
HOOK_H = 494.0
BAR_X, BAR_W = 150.0, 548.0


def card_hook(c, t):
    card_frame(c, 846, HOOK_H, t, fill=CREAM, title="claude.ai")
    text(c, "Har bir xabar narxi", 40, 95, "uisb", 24, INK)
    right_text(c, "token", 806, 95, "ui", 21, GREY)
    unit = BAR_W / 11
    for i in range(10):
        y = 116 + i * 36
        last = i == 9
        t0 = BARS0 + i * 0.06
        text(c, f"{i + 1}-xabar", 40, y + 22, "uisb" if last else "ui", 21, INK if last else GREY)
        c.drawRRect(rrect(BAR_X, y + 6, BAR_W, 20, 10), paint((238, 234, 226)))
        k = ease_out_cubic(prog(t, (t0, t0 + 0.30)))
        ln = unit * (1 + i * 10 / 9) * k
        if ln < 1:
            continue
        rgb = BAR_GREY
        if last:
            rgb = lerp_rgb(ACCENT, RED, fade(t, QIMMAT, 0.12))
            if t >= QIMMAT:
                c.drawRRect(rrect(BAR_X, y + 6, ln, 20, 10), blur_paint(RED, 0.55 * fade(t, QIMMAT, 0.2), 11))
        elif i == 0 and t >= ONE_RING:
            rgb = lerp_rgb(BAR_GREY, INK, fade(t, ONE_RING, 0.12))
        c.drawRRect(rrect(BAR_X, y + 6, ln, 20, 10), paint(rgb))
    if t >= ONE_RING:                                      # "birinchi": 1×
        s, a = pop_k(t, ONE_RING, 0.22, 0.6)
        x1 = BAR_X + unit + 14
        scaled(c, x1 + 18, 116 + 16, s, a, lambda: text(c, "1×", x1, 116 + 24, "xb", 24, INK))
        ring(c, t, ONE_RING, (34, 116 + 1, x1 + 44 - 34, 30), INK, 10)
    if t >= ELEVEN[0]:                                     # "oʻn bir marta": 1× -> 11×, red on "qimmat"
        n = 1 + int(10 * ease_out_cubic(prog(t, ELEVEN)) + 1e-6)
        y = 116 + 9 * 36
        x10 = BAR_X + BAR_W + 12
        red = fade(t, QIMMAT, 0.12)
        rgb = lerp_rgb(ACCENT, RED, red)
        sk = 1.0 + bump(t, QIMMAT, 0.25, 0.26)
        glow = (RED, 0.5 * red) if red > 0 else None
        scaled(c, x10 + 30, y + 16, sk, 1.0, lambda: text(c, f"{n}×", x10, y + 28, "xb", 33, rgb, glow=glow))


# ---------------------------------------------------------------- the claude.ai thread (take 1, take 2)
def item_h(it):
    if it["k"] == "u":
        sz = it.get("size", 23)
        return sz * 2.45 if sz < 30 else sz * 2.2
    if it["k"] == "r":
        return 8 + 30 * len(it["lines"])
    return 40.0                                            # "think"


def draw_thread(c, t, items, top, bottom, read=None, pad=14.0, gap=18.0):
    """items arrive at it['t'] (eased into the layout), the view keeps the newest at the bottom; read = y of the
    read line in card units (items above it light up)"""
    hs = []
    for it in items:
        k = 1.0 if it.get("t") is None else ease_out_cubic(clamp((t - it["t"]) / 0.24))
        hs.append(k)
    total = sum((item_h(it) + gap) * k for it, k in zip(items, hs)) - gap + 2 * pad
    scroll = max(0.0, total - (bottom - top))
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(0, top, 846, bottom))
    y = top + pad - scroll
    for it, k in zip(items, hs):
        if k <= 0:
            continue
        hgt = item_h(it)
        lit = 0.0
        if read is not None and y < read:
            lit = smooth((read - y) / 60)
        a = smooth(k / 0.6)
        dy = 30 * (1 - k)
        if it["k"] == "u":
            words = it.get("words")
            s = it["s"]
            if words is not None:                          # typed on his voice
                n = sum(1 for wt in words if t >= wt - 1 / FPS)
                s = " ".join(it["s"].split()[:n])
            sz = it.get("size", 23)
            w = max(bubble_w(s, sz), 90.0)
            bubble(c, s, y + dy, size=sz, a=a, w=w, lit=lit, kind="uim" if sz >= 30 else "ui")
        elif it["k"] == "r":
            reply(c, t, 40, y + dy, it["lines"], it.get("t"), it.get("red", ()), it.get("red_t", ()), a=a, lit=lit)
        else:
            c.save()
            c.translate(54, y + dy + 18)
            c.rotate((t * 160) % 360)
            draw_img(c, "claude", 0, 0, 28, a)
            c.restore()
            text(c, it.get("s", "Oʻqilmoqda…"), 84, y + dy + 27, "ui", 23, GREY, a)
        y += (hgt + gap) * k
    c.restore()
    g = skia.GradientShader.MakeLinear([skia.Point(0, top), skia.Point(0, top + 34)], [col(CREAM), col(CREAM, 0)])
    c.drawRect(skia.Rect.MakeLTRB(0, top, 846, top + 34), skia.Paint(Shader=g))
    return y


TK1_H = 760.0
TA1 = (66.0, 590.0)                      # the thread area
NEW1 = "Endi tugmani koʻk qil"
THREAD1 = [{"k": "u", "s": "Menga landing sahifa qil"}, {"k": "r", "lines": [620, 560, 360]},
           {"k": "u", "s": "Sarlavhani kattaroq qil"}, {"k": "r", "lines": [590, 300]},
           {"k": "u", "s": "Rasmni chapga sur"}, {"k": "r", "lines": [630, 420]}]


def card_thread(c, t):
    card_frame(c, 846, TK1_H, t, fill=CREAM, title="claude.ai")
    items = THREAD1 + [{"k": "u", "s": NEW1, "t": TK1_SEND}, {"k": "think", "t": TK1_SEND + 0.30}]
    end_y = None
    read = None
    if t >= READ[0]:
        # the read line runs from the top of the thread to the end of the new message
        read = lerp(TA1[0] - 10, TA1[1] - 60, ease_in_out_cubic(prog(t, READ)))
    draw_thread(c, t, items, TA1[0], TA1[1], read)
    if read is not None and t < READ[1] + 0.25:
        a = 1 - smooth(prog(t, (READ[1], READ[1] + 0.25)))
        ry = max(read, TA1[0] + 4)
        c.drawRect(skia.Rect.MakeXYWH(20, ry - 2, 806, 4), blur_paint(ACCENT, 0.7 * a, 7))
        c.drawRect(skia.Rect.MakeXYWH(20, ry - 1.5, 806, 3), paint(ACCENT, a))
    if t >= READ[0]:
        token_pill(c, 5200 * ease_in_out_cubic(prog(t, READ)), fade(t, READ[0], 0.12),
                   rgb=ACCENT if t >= READ[1] else INK)
    s, typing = typed(NEW1, t, TK1_TYPE)
    composer(c, t, 606, 132, s if t < TK1_SEND else "", typing or t < TK1_SEND, send_t=TK1_SEND,
             ready=TK1_TYPE[0] <= t < TK1_SEND + 0.3)


# ---------------------------------------------------------------- split 1 / end: the limit card
LIM_H = 440.0


def draw_limit(c, t, frac, ring_t=None):
    claude_mark(c, 62, 64, 22)
    text(c, "Foydalanish limiti", 98, 75, "uisb", 30, INK)
    tag = "5 soatlik sessiya"
    tg = tw(tag, "uisb", 21) + 34
    c.drawRRect(rrect(806 - tg, 46, tg, 40, 20), paint(TINT))
    text(c, tag, 806 - tg + 17, 73, "uisb", 21, TAG_INK)
    rgb = lim_rgb(frac)
    pct = f"{int(round(frac * 100))}%"
    text(c, pct, 40, 226, "serifD", 116, rgb)
    text(c, "qoldi", 40 + tw(pct, "serifD", 116) + 18, 226, "ui", 32, GREY)
    seg_bar(c, 40, 262, 766, 52, frac, 20, rgb)
    if ring_t is not None:
        ring(c, t, ring_t, (40, 262, 766, 52), ACCENT, 12)
    text(c, "Qayta tiklanadi: 4 soat 12 daqiqada", 40, 372, "ui", 24, GREY)


def lim_frac_sp1(t):
    f = BITE_TO[0]
    for i, b in enumerate(BITES):
        if t >= b:
            f = lerp(BITE_TO[i], BITE_TO[i + 1], ease_out_cubic(prog(t, (b, b + 0.18))))
    return f


def bite_shake(t):
    dx = 0.0
    for b in BITES:
        u = t - b
        if 0 <= u < 0.35:
            dx += 8 * math.sin(u * 62) * math.exp(-u * 13)
    return dx


def crumbs(c, t):
    """each bite knocks a few cells' worth of crumbs off the meter"""
    rng = np.random.default_rng(5)
    for i, b in enumerate(BITES):
        u = t - b
        if not (0 <= u < 0.5):
            rng.random(24)
            continue
        f0, f1 = BITE_TO[i], BITE_TO[i + 1]
        for j in range(8):
            r = rng.random(3)
            x = 40 + 766 * lerp(f1, f0, (j + 0.5) / 8)
            vx, vy = (r[0] - 0.5) * 220, -180 - 160 * r[1]
            px, py = x + vx * u, 288 + vy * u + 900 * u * u
            sz = 7 + 6 * r[2]
            c.drawRRect(rrect(px - sz / 2, py - sz / 2, sz, sz, 2), paint(lim_rgb(f0), 1 - u / 0.5))


def card_lim(c, t):
    card_frame(c, 846, LIM_H, t, fill=CREAM, chrome=False)
    draw_limit(c, t, lim_frac_sp1(t), LIM_RING)
    crumbs(c, t)
    stamp(c, t, LIM_OUT, 616, 186, "Limit tugadi", icon="x", rgb=RED, fill=(253, 236, 233), size=32)


# ---------------------------------------------------------------- split 2: the wrong answer, the correction
WRONG_H = 596.0
U0 = "Login sahifasini tuzat"
R0 = [690, 640, 700, 500]
FIX_TEXT = "Yoʻq, bunday emas, qaytadan qil"


def card_wrong(c, t):
    card_frame(c, 846, WRONG_H, t, fill=CREAM, title="claude.ai")
    token_pill(c, roll_between(t, [FIX_SEND], [5200, 7900]), rgb=ACCENT if t >= FIX_SEND else INK)
    bubble(c, U0, 76, size=24)
    reply(c, t, 40, 158, R0, REPLY2[0], red=(1, 2), red_t=ERR, lh=34, step=0.2)
    if t >= FIX_SEND:
        k = ease_out_cubic(clamp((t - FIX_SEND) / 0.26))
        y = lerp(470, 318, k)
        bubble(c, FIX_TEXT, y, size=24, a=smooth(k / 0.5))
    if t >= PLUS1:
        s, a = pop_k(t, PLUS1, 0.24, 0.5)
        scaled(c, 100, 347, s, a, lambda: pill(c, 40, 328, "+1 xabar", "uisb", 21, TINT, TAG_INK))
    s, typing = typed(FIX_TEXT, t, FIX_TYPE)
    composer(c, t, 440, 128, s if t < FIX_SEND else "", typing, send_t=FIX_SEND,
             ready=FIX_TYPE[0] <= t < FIX_SEND + 0.3)


# ---------------------------------------------------------------- take 2: his four corrections, one after another
CHAIN_H = 880.0
TA2 = (66.0, 676.0)
CHAIN_TEXT = ["Yoʻq, men uni qil demadim, buni qil.", "Bu men xohlagan narsa emas.", "Boshqa fayl ishlat.",
              "Menga bu faylni oʻzgartir."]
CHAIN_LINES = [[540], [470, 260], [500], [520]]


def chain_times():
    out = []
    for i in range(4):
        sent = SENTS[4 + i]
        out.append(([w[0] for w in sent], sent[-1][1] + CHAIN_REPLY_LAG))
    return out


CHAIN_T = chain_times()
CHAIN_REPLIES = [r for _, r in CHAIN_T]


def card_chain(c, t):
    card_frame(c, 846, CHAIN_H, t, fill=CREAM, title="claude.ai")
    items = [{"k": "u", "s": U0}, {"k": "r", "lines": R0[:3], "red": (1, 2), "red_t": (0, 0)},
             {"k": "u", "s": FIX_TEXT}, {"k": "r", "lines": [560], "red": (0,), "red_t": (0,)}]
    for (words, rt), s, lines in zip(CHAIN_T, CHAIN_TEXT, CHAIN_LINES):
        items.append({"k": "u", "s": s, "t": words[0] - 1 / FPS, "words": words, "size": 31})
        items.append({"k": "r", "lines": lines, "t": rt, "red": tuple(range(len(lines))), "red_t": (rt,) * len(lines)})
    draw_thread(c, t, items, TA2[0], TA2[1])
    n = roll_between(t, CHAIN_REPLIES, CHAIN_TOKENS)
    token_pill(c, n, rgb=RED if t >= CHAIN_REPLIES[2] else INK)
    frac = roll_between(t, CHAIN_REPLIES, CHAIN_LIMIT)
    text(c, "Limit", 40, 708, "uisb", 24, GREY)
    seg_bar(c, 112, 690, 590, 22, frac, 20, lim_rgb(frac), gap=3, r=3)
    right_text(c, f"{int(round(frac * 100))}%", 806, 708, "xb", 25, lim_rgb(frac))
    composer(c, t, 734, 128)


# ---------------------------------------------------------------- white + take 3: the Edit button
EDIT_H = 640.0
U_Y = 92.0
BUB_SIZE = 27
EBOX = (40.0, U_Y, 766.0, 196.0)         # the edit box


def bub_rect(s):
    w = bubble_w(s, BUB_SIZE)
    return (806 - w, U_Y, w, BUB_SIZE * 2.45)


ICON_Y = U_Y + BUB_SIZE * 2.45 + 30
COPY_X, PEN_X = 726.0, 778.0
SAVE_R = (690.0, U_Y + 130, 100.0, 46.0)
CANCEL_R = (572.0, U_Y + 130, 108.0, 46.0)


def edit_phase(t):
    """0: bubble (old text), 1: opening/edit box, 2: closing/bubble (new text)"""
    if t < OPEN[0]:
        return 0
    if t < CLOSE[0]:
        return 1
    return 2


def card_edit(c, t):
    card_frame(c, 846, EDIT_H, t, fill=CREAM, title="claude.ai")
    ph = edit_phase(t)
    old_r, new_r = bub_rect(OLD_TEXT), bub_rect(NEW_TEXT)
    if ph == 0:
        rect, k_box = old_r, 0.0
    elif ph == 1:
        k_box = ease_in_out_cubic(prog(t, OPEN))
        rect = tuple(lerp(a, b, k_box) for a, b in zip(old_r, EBOX))
    else:
        k_box = 1 - ease_in_out_cubic(prog(t, CLOSE))
        rect = tuple(lerp(a, b, k_box) for a, b in zip(new_r, EBOX))
    x, y, w, h = rect
    rr = rrect(x, y, w, h, lerp(BUB_SIZE * 0.9, 20, k_box))
    c.drawRRect(rr, paint(lerp_rgb(CREAM_2, WHITE, k_box)))
    if k_box > 0:
        c.drawRRect(rr, stroke(ACCENT, 2.6, k_box))
    # text inside
    if ph == 0:
        text(c, OLD_TEXT, x + 24, y + BUB_SIZE * 1.62, "ui", BUB_SIZE, INK)
    elif ph == 1:
        tx = lerp(old_r[0] + 24, 68, k_box)
        base = lerp(old_r[1] + BUB_SIZE * 1.62, U_Y + 54, k_box)
        c.save()
        c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        if t < DEL_OLD:
            if t >= SEL_OLD[0]:
                sweep_hl(c, tx - 4, base - 32, tw(OLD_TEXT, "ui", BUB_SIZE) + 8, 42, t, SEL_OLD)
            text(c, OLD_TEXT, tx, base, "ui", BUB_SIZE, INK)
            if OPEN[1] <= t < SEL_OLD[0]:
                caret(c, tx + tw(OLD_TEXT, "ui", BUB_SIZE) - 2, base, BUB_SIZE, t, INK, on=False)
        else:
            s, typing = typed(NEW_TEXT, t, NEW_TYPE)
            if s:
                text(c, s, tx, base, "ui", BUB_SIZE, INK)
            caret(c, tx + tw(s, "ui", BUB_SIZE) - 2, base, BUB_SIZE, t, INK, on=typing)
        a_btn = smooth(prog(t, (OPEN[0] + 0.12, OPEN[1])))
        for (bx, by, bw, bh), lab, dark in ((CANCEL_R, "Cancel", False), (SAVE_R, "Save", True)):
            sk = 1 - bump(t, CLICK2, 0.08, 0.2) if dark else 1.0

            def _b(bx=bx, by=by, bw=bw, bh=bh, lab=lab, dark=dark):
                c.drawRRect(rrect(bx, by, bw, bh, 12), paint(INK if dark else WHITE, a_btn))
                if not dark:
                    c.drawRRect(rrect(bx, by, bw, bh, 12), stroke(HAIR, 1.6, a_btn))
                ctext(c, lab, bx + bw / 2, by + bh / 2 + 8, "uisb", 22, WHITE if dark else INK, a_btn)
            scaled(c, bx + bw / 2, by + bh / 2, sk, 1.0, _b)
        c.restore()
    else:
        text(c, NEW_TEXT, lerp(new_r[0] + 24, 68, k_box), lerp(new_r[1] + BUB_SIZE * 1.62, U_Y + 54, k_box), "ui",
             BUB_SIZE, INK)
    # hover icons under the bubble (copy, ✎), the ring and the tooltip
    if ph == 0 and t >= CUR_IN[1] - 0.1:
        a = fade(t, CUR_IN[1] - 0.1, 0.12)
        copy_icon(c, COPY_X, ICON_Y, 26, GREY, a)
        pk = 1 + bump(t, PEN_PULSE, 0.35, 0.3) - bump(t, CLICK1, 0.12, 0.18)
        hl = t >= EDIT_RING
        if hl:
            c.drawRRect(rrect(PEN_X - 22, ICON_Y - 22, 44, 44, 10), paint(CREAM_2, a))
        scaled(c, PEN_X, ICON_Y, pk, a, lambda: pencil(c, PEN_X, ICON_Y, 26, ACCENT if hl else GREY))
        ring(c, t, EDIT_RING, (PEN_X - 22, ICON_Y - 22, 44, 44), ACCENT, 12)
        if t >= EDIT_RING:
            ta = fade(t, EDIT_RING + 0.04, 0.12)
            tw_ = tw("Edit", "uisb", 21) + 28
            c.drawRRect(rrect(PEN_X - tw_ / 2, ICON_Y + 34, tw_, 38, 9), paint(INK, ta))
            ctext(c, "Edit", PEN_X, ICON_Y + 60, "uisb", 21, WHITE, ta)
    if ph == 2 and t >= CLOSE[0] + 0.1:
        a = fade(t, CLOSE[0] + 0.1, 0.14)
        right_text(c, "‹ 2 / 2 ›", 806, new_r[1] + new_r[3] + 38, "uim", 22, GREY, a)
    # Claude's reply under it: dims while editing, regenerates clean after Save
    box_bottom = y + h
    ry = box_bottom + (58 if ph == 2 else 44)
    if ph < 2:
        a = 1 - 0.65 * smooth(prog(t, OPEN))
        reply(c, t, 40, ry, [640, 600, 420], red=(1,), red_t=(0,), a=a, lh=34)
    elif t < REGEN[0]:
        c.save()
        c.translate(54, ry + 14)
        c.rotate((t * 200) % 360)
        draw_img(c, "claude", 0, 0, 28)
        c.restore()
    else:
        reply(c, t, 40, ry, [640, 600, 420], REGEN[0], lh=34, step=0.06)
        if t >= REGEN[1]:
            s, a = pop_k(t, REGEN[1], 0.24, 0.5)
            scaled(c, 740, ry + 116, s, a, lambda: pill(c, 674, ry + 97, "Toʻgʻri", "uisb", 21, (225, 244, 230),
                                                         GREEN_DK, icon="check"))
    composer(c, t, 500, 118)
    edit_cursor(c, t)


def edit_cursor(c, t):
    if t < CUR_IN[0] or t > CLOSE[1] + 0.25:
        return
    p_in, p_bub = (900.0, 620.0), (560.0, U_Y + 40)
    p_pen = (PEN_X + 2, ICON_Y + 4)
    p_save = (SAVE_R[0] + 56, SAVE_R[1] + 26)
    if t < CUR_PEN[0]:
        p = bezier(p_in, (720, 380), p_bub, ease_in_out_cubic(prog(t, CUR_IN)))
    elif t < CUR_SAVE[0]:
        k = ease_in_out_cubic(prog(t, CUR_PEN))
        p = (lerp(p_bub[0], p_pen[0], k), lerp(p_bub[1], p_pen[1], k))
        if t >= OPEN[0]:                       # the box opens under the cursor; it drifts aside
            k2 = ease_in_out_cubic(prog(t, OPEN))
            p = (lerp(p_pen[0], 640, k2), lerp(p_pen[1], U_Y + 230, k2))
    else:
        k = ease_in_out_cubic(prog(t, CUR_SAVE))
        p = (lerp(640, p_save[0], k), lerp(U_Y + 230, p_save[1], k))
    a = fade(t, CUR_IN[0], 0.12) * (1 - smooth(prog(t, (CLOSE[1], CLOSE[1] + 0.25))))
    press = 1 - bump(t, CLICK1, 0.14, 0.18) - bump(t, CLICK2, 0.14, 0.18)
    for tc in (CLICK1, CLICK2):
        if tc <= t < tc + 0.34:
            u = (t - tc) / 0.34
            c.drawCircle(p[0], p[1], 12 + 34 * ease_out_cubic(u), stroke(ACCENT, 3.0, 1 - u))
    draw_cursor(c, p[0], p[1], 0.82 * press, a)


# ---------------------------------------------------------------- split 3 / take 4: new messages vs Edit
CMP_H = 600.0
LCOL, RCOL, COLW = 30.0, 433.0, 383.0
L_BUBS = ["Yoʻq, buni qil", "Bu emas", "Boshqa fayl ishlat", "Bu faylni oʻzgartir", "Yana qayta qil"]
R_TEXT = ("Bu faylni oʻzgartir", "2-faylni oʻzgartir")


def card_cmp(c, t):
    card_frame(c, 846, CMP_H, t, fill=CREAM, chrome=False)
    for x in (LCOL, RCOL):
        c.drawRRect(rrect(x, 92, COLW, 376, 20), paint((244, 241, 234)))
    text(c, "Yangi xabarlar", LCOL + 6, 66, "uisb", 27, INK)
    pencil(c, RCOL + 20, 56, 26, ACCENT)
    text(c, "Edit", RCOL + 44, 66, "uisb", 27, INK)
    # left: a pile of new messages and a long red bill
    for i, msg in enumerate(L_BUBS):
        if t >= L_STACK[i]:
            s, a = pop_k(t, L_STACK[i], 0.22, 0.6)
            y = 106 + i * 70
            bw = tw(msg, "ui", 23) + 40

            def _bb(y=y, bw=bw, msg=msg):
                c.drawRRect(rrect(LCOL + COLW - 18 - bw, y, bw, 56, 20), paint(CREAM_2))
                text(c, msg, LCOL + COLW - 18 - bw + 20, y + 36, "ui", 23, INK)
            scaled(c, LCOL + COLW - 18 - bw / 2, y + 28, s, a, _bb)
    if t >= L_BAR[0]:
        k = ease_out_cubic(prog(t, L_BAR))
        text(c, f"{fmt_n(21400 * k)} token", LCOL + 4, 512, "xb", 30, RED)
        c.drawRRect(rrect(LCOL, 530, COLW, 22, 11), paint(LIGHT_GREY))
        c.drawRRect(rrect(LCOL, 530, COLW * k, 22, 11), paint(RED))
    x_badge(c, t, L_X, LCOL + COLW - 24, 56, 17)
    if t >= L_X + 0.12:
        c.drawRRect(rrect(LCOL - 4, 88, COLW + 8, 470, 22), paint(CREAM, 0.45 * fade(t, L_X + 0.12, 0.2)))
    # right: one edited message and a short green bill
    if t < R_BUB:
        dashed_slot(c, RCOL + 24, 108, COLW - 48, 60, 20)
        ctext(c, "?", RCOL + COLW / 2, 150, "xb", 32, (200, 194, 183))
    else:
        s, a = pop_k(t, R_BUB, 0.24, 0.6)
        msg = R_TEXT[1] if t >= R_PEN + 0.12 else R_TEXT[0]
        bw = tw(R_TEXT[0], "ui", 23) + 40

        def _rb():
            flash = bump(t, R_PEN, 1.0, 0.3)
            c.drawRRect(rrect(RCOL + COLW - 18 - bw, 106, bw, 56, 20), paint(lerp_rgb(CREAM_2, TINT, flash)))
            text(c, msg, RCOL + COLW - 18 - bw + 20, 142, "ui", 23, INK)
        scaled(c, RCOL + COLW - 18 - bw / 2, 134, s, a, _rb)
        pk = 1 + bump(t, R_PEN, 0.4, 0.3)
        scaled(c, RCOL + COLW - 18 - bw - 34, 135, pk, a, lambda: pencil(c, RCOL + COLW - 18 - bw - 34, 135, 24, ACCENT))
        if t >= R_PAGER:
            right_text(c, "‹ 2 / 2 ›", RCOL + COLW - 22, 200, "uim", 21, GREY, fade(t, R_PAGER, 0.12))
    if t >= R_BAR[0]:
        k = ease_out_cubic(prog(t, R_BAR))
        text(c, f"{fmt_n(3200 * k)} token", RCOL + 4, 512, "xb", 30, GREEN_DK)
        c.drawRRect(rrect(RCOL, 530, COLW, 22, 11), paint(LIGHT_GREY))
        c.drawRRect(rrect(RCOL, 530, max(22, COLW * 0.15 * k), 22, 11), paint(GREEN_DK))
    check_badge(c, t, R_OK, RCOL + COLW - 24, 56, 17, GREEN_DK)


# ---------------------------------------------------------------- end: the limit refills, the series strip
END_H = 648.0
TILE_S = 84.0
TILE_GAP = (766 - 8 * TILE_S) / 7


def card_end(c, t):
    card_frame(c, 846, END_H, t, fill=CREAM, chrome=False)
    frac = lerp(BITE_TO[-1], 0.78, ease_out_cubic(prog(t, REFILL)))
    draw_limit(c, t, frac)
    stamp(c, t, TEJALDI, 626, 186, "Tejaldi", icon="check", rgb=GREEN_DK, fill=(232, 246, 236), size=34)
    c.drawRect(skia.Rect.MakeXYWH(40, 408, 766, 1.4), paint(HAIR))
    text(c, "8 ta lifehack", 40, 458, "uisb", 25, INK)
    right_text(c, "1 / 8", 806, 458, "uim", 23, GREY)
    for i in range(8):
        if t < TILES[i]:
            continue
        x = 40 + i * (TILE_S + TILE_GAP)
        y = 480.0
        s, a = pop_k(t, TILES[i], 0.24, 0.5)

        def _tile(i=i, x=x):
            if i == 0:
                c.drawRRect(rrect(x, y, TILE_S, TILE_S, 18), paint(ACCENT))
                ctext(c, "1", x + TILE_S / 2, y + 58, "serifD", 44, WHITE)
            else:
                c.drawRRect(rrect(x, y, TILE_S, TILE_S, 18), paint(WHITE))
                nxt = i == 1 and t >= NEXT_T
                pa = 0.55 + 0.45 * math.cos((t - NEXT_T) * 7) if nxt else 1.0
                c.drawRRect(rrect(x, y, TILE_S, TILE_S, 18), stroke(ACCENT if nxt else HAIR, 3.0 if nxt else 1.6, pa))
                ctext(c, str(i + 1), x + TILE_S / 2, y + 58, "serifD", 44, ACCENT if nxt else (178, 172, 160))
        scaled(c, x + TILE_S / 2, y + TILE_S / 2, s, a, _tile)
    check_badge(c, t, TILE1_OK, 40 + TILE_S - 6, 486, 15, GREEN_DK)
    if t >= NEXT_T:
        a = fade(t, NEXT_T, 0.14)
        text(c, "Keyingisi: Yangi chat →", 40, 616, "uisb", 25, ACCENT, a)


CARD_H = {"hook": HOOK_H, "thread": TK1_H, "lim": LIM_H, "wrong": WRONG_H, "chain": CHAIN_H, "edit": EDIT_H,
          "cmp": CMP_H, "end": END_H}
CARD_FN = {"hook": card_hook, "thread": card_thread, "lim": card_lim, "wrong": card_wrong, "chain": card_chain,
           "edit": card_edit, "cmp": card_cmp, "end": card_end}
SPLIT_CARD = {"sp1": "lim", "sp2": "wrong", "sp3": "cmp", "end": "end"}
TAKE_CARD = {"tk1": "thread", "tk2": "chain", "tk3": "edit", "tk4": "cmp"}


# ================================================================ full shots: the slam under the chin
def draw_slam(c, t, word1, t1, word2, t2):
    if t >= t1:
        ctext(c, word1, 540, 1016, "serif", 92, WHITE, fade(t, t1), sh=0.6, halo=0.5)
    if t >= t2:
        big_word(c, t, t2, word2, 1160, 150)


# ================================================================ captions (layout)
CAP_SIZE = 74.0


def caption_style(seg):
    lay = seg[2]
    if lay == "split":
        return CAP_SPLIT, INK, 0.0, False
    if lay == "white":
        return card_bottom(CH_BOX, EDIT_H) + 98, INK, 0.0, False
    if lay == "take":
        bh = CARD_H[TAKE_CARD[seg[3]]]
        return TAKE_CY + bh * TAKE_W / 846.0 / 2 + 96, WHITE, 0.45, True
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


# ================================================================ scenes
def split_box(key):
    """split cards are centred in the space between Instagram's top bar and the caption (y 220-990)"""
    h = CARD_H[key]
    return (SPLIT_BOX[0], max(SPLIT_BOX[1], 220 + (770 - h) / 2), SPLIT_BOX[2])


def draw_split(c, t, seg, vid, frame, fi):
    c.drawImage(plate(), 0, 0)
    draw_window(c, vid, frame, fi)
    name = seg[3]
    if name == "hook":
        draw_title(c, t)
        a, sc = card_in(t, HOOK_IN)
        place(c, HOOK_BOX, HOOK_H, lambda cc: card_hook(cc, t), a=a, scale=sc)
    else:
        key = SPLIT_CARD[name]
        a, sc = card_in(t, seg[0])
        dx = bite_shake(t) if name == "sp1" else 0.0
        dip = 1 - bump(t, TEJALDI + 0.12, 0.025, 0.24) if name == "end" else 1.0
        place(c, split_box(key), CARD_H[key], lambda cc: CARD_FN[key](cc, t), a=a, scale=sc * dip, dx=dx)
    draw_captions(c, t, seg)


def draw_chapter(c, t):
    ctext(c, "Eng zoʻr", 540, 345 + CH_SHIFT, "bold", 84, INK, fade(t, CH_HEAD, 0.10))
    accent_box(c, "yechim", 540, 372 + CH_SHIFT, 92, t, CH_BOX_GROW, CH_BOX_TEXT)


def draw_white(c, t, seg):
    c.clear(col(CHAPTER_BG))
    draw_chapter(c, t)
    a, sc = card_in(t, seg[0])
    place(c, CH_BOX, EDIT_H, lambda cc: card_edit(cc, t), a=a, scale=sc)
    draw_captions(c, t, seg)


def take_box(key):
    h = CARD_H[key] * TAKE_W / 846.0
    return (TAKE_X, TAKE_CY - h / 2, TAKE_W), h


def draw_take(c, t, seg):
    key = TAKE_CARD[seg[3]]
    box, hh = take_box(key)
    bh = CARD_H[key]
    fn = CARD_FN[key]
    layer = skia.Surface(W, H)
    lc = layer.getCanvas()
    lc.clear(skia.ColorTRANSPARENT)
    if seg[3] == "tk3":                       # the chapter card glides up and grows into the takeover
        g = ease_out_cubic(prog(t, GLIDE))
        b = tuple(lerp(p, q, g) for p, q in zip(CH_BOX, box))
        place(lc, b, bh, lambda cc: fn(cc, t))
        img = layer.makeImageSnapshot()
        c.clear(col(CHAPTER_BG))
        bd = skia.Surface(W, H)
        place(bd.getCanvas(), box, bh, lambda cc: fn(cc, t))
        c.saveLayer(None, skia.Paint(Alphaf=g))
        backdrop(c, bd.makeImageSnapshot(), (box[0], box[1], box[2], hh))
        c.restore()
        if g < 1:
            a_h = 1 - g
            c.saveLayer(None, skia.Paint(Alphaf=a_h))
            draw_chapter(c, t)
            c.restore()
        c.drawImage(img, 0, 0)
    else:
        a, sc = card_in(t, seg[0])
        place(lc, box, bh, lambda cc: fn(cc, t), a=a, scale=sc)
        img = layer.makeImageSnapshot()
        backdrop(c, img, (box[0], box[1], box[2], hh))
        c.drawImage(img, 0, 0)
    draw_captions(c, t, seg)


def draw_full_scene(c, t, seg, vid, fi):
    draw_full(c, vid, fi)
    draw_captions(c, t, seg)
    if seg[3] == "f1":
        draw_slam(c, t, "gap promptda", SENTS[1][1][0] - 1 / FPS, "EMAS", EMAS)
    else:
        draw_slam(c, t, "eng katta", ENG, "XATO", XATO)


def compose(vid, frame, fi, t, out):
    surf = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType)    # N32 is BGRA on Windows
    c = surf.getCanvas()
    seg = seg_at(t)
    lay = seg[2]
    if lay == "split":
        draw_split(c, t, seg, vid, frame, fi)
    elif lay == "take":
        draw_take(c, t, seg)
    elif lay == "white":
        draw_white(c, t, seg)
    else:
        draw_full_scene(c, t, seg, vid, fi)
    return out


# sounds that follow his own words (take 2): a tick as each bubble starts, an error on two of the wrong replies
SFX += [(w[0] - 0.02, "tick", -30, 0.3) for w, _ in CHAIN_T[1:]]   # (his lines follow each other in 0.1 s: no
                                                                     # sound for the replies, they'd stack)
SFX.sort()


# ---------------------------------------------------------------- motion blur windows
def _pop(t0, n=5, d=0.26):
    return (t0, t0 + d, n)


MOVES = [(*GLIDE, 10), (TK1_SEND, TK1_SEND + 0.3, 6), (FIX_SEND, FIX_SEND + 0.28, 6), (*CUR_IN, 6), (*CUR_PEN, 6),
         (*CUR_SAVE, 6), (*OPEN, 6), (*CLOSE, 6),
         _pop(EMAS - 0.02, 4, 0.14), _pop(XATO - 0.02, 4, 0.14), _pop(LIM_OUT, 5, 0.2), _pop(TEJALDI, 5, 0.2),
         _pop(ONE_RING, 4, 0.22), _pop(PLUS1, 4, 0.24), _pop(R_BUB, 4, 0.24)] + \
        [(b, b + 0.3, 5) for b in BITES] + [_pop(x, 4, 0.22) for x in TILES + L_STACK] + \
        [(rt, rt + 0.24, 4) for rt in CHAIN_REPLIES] + [(w[0] - 1 / FPS, w[0] + 0.24, 4) for w, _ in CHAIN_T]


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
    """one source frame: fast seek to just before frame fi, then take the first frame (frame-accurate decode)"""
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
    """frames f0..f1-1 (a chunk, for parallel renders: seek to just before f0; concat the chunks with -c copy)"""
    seek = ("-ss", f"{max(0.0, (f0 - 0.3) / FPS):.4f}") if f0 > 0 else ()
    dec = subprocess.Popen(decode_cmd(seek), stdout=subprocess.PIPE, bufsize=SW * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
         "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,"
                "setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    out = np.zeros((H, W, 4), np.uint8)
    i = f0
    while i < f1:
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
