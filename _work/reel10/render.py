"""reel10 montage (sources/REELS/clusag/r3.mp4, 43.21 s + a 2.5 s silent CTA, 1680x1920 strip -> 1080x1920,
29.97 fps): clusag reel 3 of 8, "give Claude every task in one prompt, not one by one". Built on reel9's renderer
(reel8 v2's kit, per-shot framing, coins, pushes, punches, the CTA). reel8's docstring follows for the shared parts:
"your 10th message costs 11x the first -> use the Edit button".

"Bilarmidingiz siz Claudeʼga yozgan oʻninchi xabar birinchi yozgan xabaringizdan oʻn bir marta qimmat ekanini. Yoʻq,
 gap promptda emas. Balki, Claude yangi xabaringizni oʻqish uchun boshida yozgan har bitta xabaringizni qaytadan oʻqib
 chiqadi va shu orqali sizning limitingiz … juda ham tez ketib qoladi. Koʻpchilik qiladigan eng katta xato … yana xabar
 yozishi. [his four corrections] Bunaqa holatda eng zoʻr yechim … edit tugmasi, qalamcha tugmasini bosish orqali,
 oʻzgartirib, tahrirlab qaytadan joʻnatish. Shu orqali … Claude oʻz tokenlarini tejab qoladi."

The source is a pre-cut of the 11-min YouTube talk (_work/clreels/cut.py): a full-height strip of the 4K frame, so the
renderer frames his head per shot (his own jump cuts + our joints, r3_cuts.json): his full shot is the 1080 of the 1680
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
SRC = f"{ROOT}/sources/REELS/clusag/r3.mp4"
CUTS = json.load(open(f"{ROOT}/sources/REELS/clusag/r3_cuts.json", encoding="utf-8"))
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
# reel10 = clusag reel 3/8, "give Claude all the tasks in one prompt": reel8 v2's rules. Story: a coffee-shop landing
# page; four tasks sent one by one (four reads, four bills) vs one prompt with everything (one read, faster, cheaper).
# His jump cuts at frames 280 (9.34 s) and 945 (31.53 s) and our joint at 1186 (39.57 s) are layout cuts.
C_FULL1 = at_frame(280)  # "Lekin yoʻq, unaqa emas"        full shot: unaqa / EMAS
C_SP1 = cut(10.61)       # "Siz Claudeʼga buyruq…"         split: the prompt starts
C_TK1 = cut(13.15)       # "hamma vazifalarni, toʻliq…"    take: four tasks + the context in ONE message, sent
C_SP2 = cut(16.13)       # "Claude umumiy kontekstga…"     split: one read, every task ✓, "Birdan tushundi"
C_TK2 = cut(20.26)       # "va kamroq token ishlatib"      take: four bills vs one (coins)
C_TK2B = cut(22.26)      # "siz xohlagan natijani…"        take (push): the race, the one prompt finishes first
C_FULL2 = cut(25.55)     # "Shuning uchun … prompt…"       full shot (+ "1 ta prompt" chip on the wall)
C_TK3 = cut(28.02)       # "hamma vazifalarni bitta…"      take: four messages fold into one prompt
C_SP3 = at_frame(945)    # "Shu bilan … reloadini…"        split: re-reads 3× -> 1×
C_TK4 = cut(35.32)       # "Yaʼni … kamroq qaytadan…"      take: two threads, the read beam runs 3 times vs once
C_END = at_frame(1186)   # "va bu bilan … tejab qoladi"    split: the limit refills, the series strip 3/8
C_CTA = NSRC / FPS       # after his last word: the silent CTA

SEGS = [(0.0, C_FULL1, "split", "hook"), (C_FULL1, C_SP1, "full", "f1"), (C_SP1, C_TK1, "split", "sp1"),
        (C_TK1, C_SP2, "take", "tk1"), (C_SP2, C_TK2, "split", "sp2"), (C_TK2, C_TK2B, "take", "tk2"),
        (C_TK2B, C_FULL2, "take", "tk2b"), (C_FULL2, C_TK3, "full", "f2"), (C_TK3, C_SP3, "take", "tk3"),
        (C_SP3, C_TK4, "split", "sp3"), (C_TK4, C_END, "take", "tk4"), (C_END, C_CTA, "split", "end"),
        (C_CTA, END + 1, "cta", "cta")]

# hook: Bilasizmi 0.07 · toʻqson 0.49 · foiz 0.85 · odamga 1.15 · keladigan 1.55 · xayol 1.97 · bu 2.49 ·
#   Claudeʼga 2.73 · men 3.39 · agar 3.61 · boʻlib 3.91 · boʻlib 4.25 · oʻzimning 4.55 · vazifamni 5.23 · bersam 5.75 ·
#   Claude 6.41 · shu 6.69 · orqali 6.83 · tezroq 7.23 · va 7.73 · yaxshiroq 7.85 · ishlaydi 8.27 · deb 8.59 ·
#   oʻylaydi 8.83
TITLE_WORDS = [0.05, 0.12]
BOX_GROW = (0.20, 0.37)
BOX_TEXT = (0.35, 0.53)
HOOK_IN = 0.08
PEOPLE = [0.47 + 0.07 * i for i in range(9)]  # "toʻqson foiz odamga": nine of ten people light up
PCT = (0.47, 1.10)                       # the 90 % counts up
THOUGHT = 1.95                           # "xayol": the thought bubble
HOOK_PUSH1 = (3.30, 3.62)                # "men agar": push to the four separate messages
SPLIT_MSGS = [3.88, 4.22, 4.54, 5.20]    # "boʻlib boʻlib oʻzimning vazifamni": one message per task
HOOK_PUSH2 = (6.32, 6.64)                # "Claude shu orqali": push to what they expect
EXPECT = [7.21, 7.83]                    # "tezroq", "yaxshiroq": two meters fill, ✓
DOUBT = 8.57                             # "deb oʻylaydi": the ✓s turn into "?"
# full 1: Lekin 9.43 · yoʻq 9.71 · unaqa 9.91 · emas 10.19
UNAQA = 9.89
EMAS = 10.17
# split 1: Siz 10.61 · Claudeʼga 10.81 · buyruq 11.25 · berganingizda 11.57 · iloji 12.37 · boricha 12.71
TYPE1 = (11.23, 12.30)
# take 1: hamma 13.15 · vazifalarni 13.47 · toʻliq 14.23 · kontekstni 14.57 · birdan 15.09 · bersangiz 15.39
TASKS_IN = [13.14, 13.32, 13.50, 13.68]  # "hamma vazifalarni": four task lines pop into the same prompt
CTX_TYPE = (14.21, 15.00)                # "toʻliq kontekstni": the context line types
SEND1 = 15.37                            # "bersangiz": one message sent
# split 2: Claude 16.13 · umumiy 16.54 · kontekstga 16.85 · qarab 17.38 · siz 17.71 · nimani 17.99 ·
#   xohlayotganingizni 18.35 · birdan 19.27 · tushunib 19.57 · oladi 19.85
READ2 = (16.20, 17.50)                   # "umumiy kontekstga qarab": one read over the one message
TICKS2 = [17.97, 18.20, 18.43, 18.66]    # "nimani xohlayotganingizni": every task gets its ✓
GOT2 = 19.25                             # "birdan tushunib oladi": "Birdan tushundi"
# take 2: va 20.26 · kamroq 20.46 · token 21.16 · ishlatib 21.52
BILL_L = [20.30 + 0.09 * i for i in range(12)]   # four bills' coins (one-by-one)
BILL_R = [20.48, 20.60, 20.72]                   # one bill's coins (one prompt)
BILL_NUM = 21.14                         # "token": the totals land
# take 2b: siz 22.26 · xohlagan 22.49 · natijani 22.96 · tezroq 23.57 · ishlab 24.32 · chiqarib 24.47 · beradi 24.97
PUSH2B = (C_TK2B, C_TK2B + 0.30)
RACE = (22.50, 24.30)                    # the one prompt's bar fills; the other crawls
DONE_R = 24.30                           # "ishlab chiqarib": ✓ Tayyor + the page pops
# full 2: Shuning 25.55 · uchun 25.83 · agar 26.19 · siz 26.43 · qandaydir 26.57 · prompt 26.99 · bersangiz 27.29
PROMPT_CHIP = 26.97
# take 3: hamma 28.02 · vazifalarni 28.32 · bitta 29.02 · promptga 29.32 · sigʻdirishga 30.05 · harakat 30.62 ·
#   qiling 31.10
FOUR_IN = [27.98, 28.10, 28.22, 28.34]   # "hamma vazifalarni": four separate messages
MERGE = (29.00, 29.70)                   # "bitta promptga": they fly into one prompt box
FIT = 30.03                              # "sigʻdirishga": "✓ Sigʻdi", 4 -> 1 ta xabar
SEND3 = 31.08                            # "qiling": the send button pulses
# split 3: Shu 31.62 · bilan 31.80 · Claude 32.08 · kontekst 32.54 · reloadini 33.02 · ikki 33.68 · uch 33.88 ·
#   barobarga 34.02 · kamaytiradi 34.48
RELOADS = [32.52, 32.74, 32.96]          # "kontekst reloadini": three re-reads spin (split way)
ROLL3 = (33.66, 34.20)                   # "ikki uch barobarga": 3× -> 1×
KAM3 = 34.46                             # "kamaytiradi": "2–3× kam"
# take 4: Yaʼni 35.32 · sizning 35.56 · kontekstingizni 35.84 · ikki 36.86 · uch 37.06 · barobar 37.22 ·
#   kamroq 37.50 · qaytadan 38.14 · oʻqib 38.74 · chiqadi 38.96
LAPS_L = [(35.70, 36.60), (36.62, 37.52), (37.54, 38.44)]   # the left thread is read three times
LAP_R = (35.70, 36.60)                   # the right one once
OK4 = 37.48                              # "kamroq": ✓ on the right
# end: va 39.70 · bu 39.88 · bilan 40.04 · sizning 40.46 · Claudeʼingiz 40.74 · ancha 41.46 · limitingizni 41.80 ·
#   tejab 42.40 · qoladi 42.74
TILES = [39.66 + 0.05 * i for i in range(8)]
TILE3_OK = 40.72
NEXT_T = 41.40
COINS_IN = [41.80 + 0.05 * i for i in range(8)]
REFILL = (41.90, 42.40)
TEJALDI = 42.38
# CTA (no audio)
YT_POP = C_CTA + 0.02
SPARKS = C_CTA + 0.24
CTA_WORDS = [C_CTA + 0.34, C_CTA + 0.46, C_CTA + 0.58]
COMMENT = C_CTA + 0.76
PLUS_POP = C_CTA + 0.94
ARROW = (C_CTA + 1.04, C_CTA + 1.46)
CIRCLE = (C_CTA + 1.30, C_CTA + 1.74)

SFX = [
    (0.02, "whoosh", -27, 0.0), (PEOPLE[0], "ticks", -31, 0.2), (THOUGHT, "pop", -28, 0.2),
    (HOOK_PUSH1[0], "whoosh", -28, 0.0), (SPLIT_MSGS[0], "tick", -29, 0.2), (SPLIT_MSGS[2], "tick", -29, 0.2),
    (HOOK_PUSH2[0], "whoosh", -28, 0.0), (DOUBT, "pop", -27, 0.2),
    (C_FULL1, "whoosh", -27, 0.0), (EMAS, "pop", -27, 0.0),
    (C_SP1, "whoosh", -27, 0.0), (TYPE1[0], "typing", -31, 0.0),
    (C_TK1, "whoosh", -27, 0.0), (TASKS_IN[1], "ticks", -31, 0.0), (CTX_TYPE[0], "typing", -31, 0.0),
    (SEND1, "click", -25, 0.3),
    (C_SP2, "whoosh", -27, 0.0), (READ2[0], "sweep", -30, 0.0), (TICKS2[0], "ticks", -31, 0.0), (GOT2, "ding", -28, 0.0),
    (C_TK2, "whoosh", -27, 0.0), (BILL_L[0], "ticks", -30, -0.3),
    (BILL_R[0], "tick", -29, 0.3), (BILL_NUM, "thump", -28, -0.3),
    (PUSH2B[0], "whoosh", -28, 0.0), (RACE[0], "sweep", -30, 0.3), (DONE_R, "ding", -27, 0.3),
    (C_FULL2, "whoosh", -27, 0.0), (PROMPT_CHIP, "pop", -28, 0.4),
    (C_TK3, "whoosh", -27, 0.0), (MERGE[0] + 0.05, "sweep", -30, 0.0),
    (FIT, "ding", -28, 0.0), (SEND3, "click", -25, 0.3),
    (C_SP3, "whoosh", -27, 0.0), (RELOADS[0], "ticks", -31, -0.3), (ROLL3[0], "ticks", -31, 0.0), (KAM3, "clunk", -26, 0.0),
    (C_TK4, "whoosh", -27, 0.0), (LAPS_L[0][0], "sweep", -31, -0.3), (LAPS_L[1][0], "sweep", -31, -0.3), (OK4, "ding", -28, 0.3),
    (C_END, "whoosh", -27, 0.0), (COINS_IN[0], "ticks", -31, 0.0), (TEJALDI, "kaching", -27, 0.0),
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
    [(1, [0]), (3, [0]), (2, [1]), (2, [1]), (2, []), (2, [0]), (3, [1]), (3, [0]), (1, [0]), (2, [1]), (3, [])],
    [(2, []), ("SPECIAL", 2)],
    [(2, [1]), (2, [0]), (2, []), (2, [0]), (2, [1]), (2, [0]), (1, [0]), (3, [1]), (2, []), (1, [0]), (3, [0]),
     (2, [1]), (2, [0]), (2, []), (2, [1]), (3, [0])],
    [(2, []), (2, []), (3, [1]), (2, [0]), (2, [0]), (1, [0]), (2, [])],
    [(3, [2]), (2, [1]), (3, [0]), (1, [0])],
    [(1, []), (2, [1]), (3, []), (1, [0]), (3, [0]), (3, []), (2, [1]), (2, [1]), (2, [0])],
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
        big_word(c, t, t2, word2, y + 166, 150)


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


# ================================================================ reel10 cards
TASK_LINES = [("Sarlavha:", "«Eng mazali kofe»"), ("Rang:", "koʻk va oq"), ("Tugma:", "«Buyurtma berish»"),
              ("Footer:", "manzil va telefon")]
SPLIT_TEXTS = ["Sarlavha yoz", "Rangini koʻk qil", "Tugma qoʻsh", "Footer qil"]
CONTEXT = "Kontekst: kofe doʻkoni, talabalar uchun"


def draw_title(c, t):
    title_line(c, t, ["Vazifani", "boʻlib-boʻlib"])
    accent_box(c, "bermang", 540, 322, 96, t, BOX_GROW, BOX_TEXT)


def person(c, cx, cy, s, rgb, a=1.0):
    """a simple person icon (head + shoulders)"""
    c.drawCircle(cx, cy - s * 0.34, s * 0.19, paint(rgb, a))
    p = skia.Path()
    p.moveTo(cx - s * 0.36, cy + s * 0.44)
    p.cubicTo(cx - s * 0.36, cy - s * 0.04, cx + s * 0.36, cy - s * 0.04, cx + s * 0.36, cy + s * 0.44)
    p.close()
    c.drawPath(p, paint(rgb, a))


# ---------------------------------------------------------------- hook A: 90 % of people
HOOK_H = 494.0


def card_hookA(c, t):
    card_frame(c, 846, HOOK_H, t, fill=CREAM, chrome=False)
    k = ease_out_cubic(prog(t, PCT))
    s = f"{int(round(90 * k))}%"
    text(c, s, 40, 230, "serifD", 150, ACCENT)
    text(c, "odam shunday", 46, 290, "uisb", 30, GREY)
    text(c, "oʻylaydi", 46, 330, "uisb", 30, GREY)
    for i in range(10):
        x = 470 + (i % 5) * 70
        y = 110 + (i // 5) * 112
        lit = i < 9 and t >= PEOPLE[i]
        sk = 1 + (bump(t, PEOPLE[i], 0.25, 0.22) if i < 9 else 0)
        scaled(c, x, y, sk, 1.0, lambda x=x, y=y, lit=lit: person(c, x, y + 30, 84, ACCENT if lit else (214, 208, 197)))
    if t >= THOUGHT:
        sp, ap = pop_k(t, THOUGHT, 0.26, 0.5)

        def _th():
            for r, (dx, dy) in ((9, (560, 372)), (14, (590, 352))):
                c.drawCircle(dx, dy, r, paint(WHITE))
                c.drawCircle(dx, dy, r, stroke(HAIR, 1.6))
            c.drawRRect(rrect(40, 372, 766, 90, 45), paint(WHITE))
            c.drawRRect(rrect(40, 372, 766, 90, 45), stroke(HAIR, 1.8))
            ctext(c, "«Boʻlib-boʻlib bersam, tezroq boʻladi»", 423, 428, "uim", 29, INK)
        scaled(c, 423, 417, sp, ap, _th)


# ---------------------------------------------------------------- hook B: one message per task
def card_hookB(c, t):
    card_frame(c, 846, HOOK_H, t, fill=CREAM, title="claude.ai")
    n = sum(1 for x in SPLIT_MSGS if t >= x)
    if n:
        count_chip(c, t, n, red_from=3, t_bump=SPLIT_MSGS[n - 1])
    for i, (s, t0) in enumerate(zip(SPLIT_TEXTS, SPLIT_MSGS)):
        if t < t0:
            continue
        y = 74 + i * 102
        k = ease_out_cubic(clamp((t - t0) / 0.22))
        w = bubble_w(s, 28)
        bubble(c, s, y + 26 * (1 - k), size=28, a=smooth(k / 0.5))
        bx = 806 - w - 40
        c.drawCircle(bx, y + 34, 23, paint(WHITE, smooth(k / 0.5)))
        c.drawCircle(bx, y + 34, 23, stroke(HAIR, 1.6, smooth(k / 0.5)))
        ctext(c, str(i + 1), bx, y + 43, "uisb", 23, GREY, smooth(k / 0.5))
        if t >= t0 + 0.18:                                  # Claude reads the whole thread again for each one
            ra = fade(t, t0 + 0.18, 0.12)
            c.save()
            c.translate(64, y + 34)
            c.rotate((t * 220) % 360)
            draw_img(c, "claude", 0, 0, 30, ra)
            c.restore()
            text(c, "qayta oʻqiyapti…" if t < t0 + 0.7 or i == 3 else "oʻqidi", 92, y + 43, "ui", 22, GREY, ra)


# ---------------------------------------------------------------- hook C: what they expect
def card_hookC(c, t):
    card_frame(c, 846, HOOK_H, t, fill=CREAM, chrome=False)
    text(c, "Kutilgan natija", 40, 72, "uisb", 28, INK)
    doubt = fade(t, DOUBT, 0.14)
    for i, (lab, t0) in enumerate(zip(["Tezroq", "Yaxshiroq"], EXPECT)):
        y = 130 + i * 140
        text(c, lab, 40, y + 40, "serifD", 54, INK)
        k = ease_out_cubic(prog(t, (t0, t0 + 0.34)))
        rgb = lerp_rgb(GREEN_DK, (190, 184, 172), doubt)
        seg_bar(c, 330, y + 8, 400, 44, k, 10, rgb, gap=5, r=6)
        if t >= t0 + 0.30:
            if doubt < 0.5:
                check_badge(c, t, t0 + 0.30, 778, y + 30, 22, GREEN_DK)
            else:
                sp, ap = pop_k(t, DOUBT, 0.26, 0.4, 2.6)
                scaled(c, 778, y + 30, sp, ap, lambda y=y: (c.drawCircle(778, y + 30, 24, paint(ACCENT)),
                                                            ctext(c, "?", 778, y + 43, "xb", 34, WHITE)))
    if t >= DOUBT:
        sp, ap = pop_k(t, DOUBT + 0.06, 0.24, 0.5)
        scaled(c, 423, 440, sp, ap, lambda: ctext(c, "…deb oʻylaydi", 423, 452, "serif", 46, ACCENT))


def draw_hook(c, t):
    stages = [(None, card_hookA), (HOOK_PUSH1, card_hookB), (HOOK_PUSH2, card_hookC)]
    cur = 0
    for i, (p, _) in enumerate(stages[1:], 1):
        if t >= p[0]:
            cur = i
    p = stages[cur][0]
    if p is not None and t < p[1]:
        k = ease_in_out_cubic(prog(t, p))
        place(c, HOOK_BOX, HOOK_H, lambda cc: stages[cur - 1][1](cc, t), dx=-k * (W + 60))
        place(c, HOOK_BOX, HOOK_H, lambda cc: stages[cur][1](cc, t), dx=(1 - k) * (W + 60))
    elif cur == 0:
        a, sc = card_in(t, HOOK_IN)
        place(c, HOOK_BOX, HOOK_H, lambda cc: card_hookA(cc, t), a=a, scale=sc * punch(t, [THOUGHT], 0.03))
    else:
        place(c, HOOK_BOX, HOOK_H, lambda cc: stages[cur][1](cc, t),
              scale=punch(t, SPLIT_MSGS if cur == 1 else [DOUBT], 0.025))


# ---------------------------------------------------------------- split 1 / take 1: everything in one prompt
PROMPT_H = 640.0
TITLE1 = "Kofe doʻkoni uchun landing sahifa qil:"


def prompt_box(c, t, x, y, w, title_s, n_tasks, task_t=None, ctx=None, typing=False, a=1.0):
    """the composer as a big prompt: the title line, the task bullets, the context line"""
    h = 70 + 46 * n_tasks + (52 if ctx is not None else 0) + 70
    c.drawRRect(rrect(x, y + 6, w, h, 24), blur_paint((0, 0, 0), 0.10 * a, 14))
    c.drawRRect(rrect(x, y, w, h, 24), paint(WHITE, a))
    c.drawRRect(rrect(x, y, w, h, 24), stroke(HAIR, 1.6, a))
    text(c, title_s, x + 28, y + 50, "uim", 27, INK, a)
    yy = y + 98
    for i in range(n_tasks):
        k = 1.0 if task_t is None else ease_out_cubic(clamp((t - task_t[i]) / 0.18))
        if k <= 0:
            continue
        lab, val = TASK_LINES[i]
        dx = 30 * (1 - k)
        c.drawCircle(x + 40 + dx, yy - 9, 5, paint(ACCENT, a * k))
        text(c, lab, x + 58 + dx, yy, "uisb", 25, INK, a * k)
        text(c, val, x + 58 + dx + tw(lab + " ", "uisb", 25), yy, "ui", 25, (70, 66, 60), a * k)
        yy += 46
    if ctx is not None:
        text(c, ctx, x + 28, yy + 8, "ui", 25, TAG_INK, a)
        if typing:
            caret(c, x + 28 + tw(ctx, "ui", 25) - 2, yy + 8, 25, t, INK)
    return h


def card_sp1(c, t):
    card_frame(c, 846, PROMPT_H, t, fill=CREAM, title="claude.ai")
    greet(c, 423, 130, size=38)
    s, typing = typed(TITLE1, t, TYPE1)
    h = prompt_box(c, t, 40, 190, 766, s, 0)
    if typing or t < TYPE1[0]:
        caret(c, 68 + tw(s, "uim", 27) - 2, 240, 27, t, INK, on=typing)
    pill(c, 40, 560, "1 ta prompt", "uisb", 22, TINT, TAG_INK)


def card_tk1(c, t):
    card_frame(c, 846, PROMPT_H, t, fill=CREAM, title="claude.ai")
    if t < SEND1:
        greet(c, 423, 130, size=38)
        ctx, typing = typed(CONTEXT, t, CTX_TYPE)
        prompt_box(c, t, 40, 170, 766, TITLE1, 4, TASKS_IN, ctx if t >= CTX_TYPE[0] else None, typing)
        send_button(c, t, 770, 540, True, SEND1)
        pill(c, 40, 566, "1 ta prompt", "uisb", 22, TINT, TAG_INK)
        return
    k = ease_out_cubic(clamp((t - SEND1) / 0.32))      # sent: the whole prompt becomes one bubble up top
    s = lerp(1.0, 0.82, k)
    c.save()
    c.translate(lerp(40, 806 - 766 * 0.82, k), lerp(170, 70, k))
    c.scale(s, s)
    c.drawRRect(rrect(0, 0, 766, 70 + 46 * 4 + 52 + 40, 28), paint(CREAM_2))
    text(c, TITLE1, 28, 50, "uim", 27, INK)
    yy = 98
    for lab, val in TASK_LINES:
        c.drawCircle(40, yy - 9, 5, paint(ACCENT))
        text(c, lab, 58, yy, "uisb", 25, INK)
        text(c, val, 58 + tw(lab + " ", "uisb", 25), yy, "ui", 25, (70, 66, 60))
        yy += 46
    text(c, CONTEXT, 28, yy + 8, "ui", 25, TAG_INK)
    c.restore()
    if t >= SEND1 + 0.2:
        sp, ap = pop_k(t, SEND1 + 0.2, 0.24, 0.5)
        scaled(c, 120, 470, sp, ap, lambda: pill(c, 40, 450, "1 ta xabar", "uisb", 23, (225, 244, 230), GREEN_DK,
                                                  icon="check"))


# ---------------------------------------------------------------- split 2: one read, every task understood
READ_H = 620.0


def card_sp2(c, t):
    card_frame(c, 846, READ_H, t, fill=CREAM, title="claude.ai")
    s = 0.82
    c.save()
    c.translate(806 - 766 * s, 70)
    c.scale(s, s)
    bh = 70 + 46 * 4 + 52 + 40
    c.drawRRect(rrect(0, 0, 766, bh, 28), paint(CREAM_2))
    text(c, TITLE1, 28, 50, "uim", 27, INK)
    yy = 98
    for i, (lab, val) in enumerate(TASK_LINES):
        if t >= TICKS2[i]:
            check_badge(c, t, TICKS2[i], 40, yy - 9, 13, GREEN_DK)
        else:
            c.drawCircle(40, yy - 9, 5, paint(ACCENT))
        text(c, lab, 58, yy, "uisb", 25, INK)
        text(c, val, 58 + tw(lab + " ", "uisb", 25), yy, "ui", 25, (70, 66, 60))
        yy += 46
    text(c, CONTEXT, 28, yy + 8, "ui", 25, TAG_INK)
    if READ2[0] <= t < READ2[1] + 0.2:                     # one read, top to bottom
        by = lerp(0, bh, prog(t, READ2))
        a = 1 - smooth(prog(t, (READ2[1], READ2[1] + 0.2)))
        c.drawRect(skia.Rect.MakeXYWH(-10, by - 3, 786, 6), blur_paint(ACCENT, 0.7 * a, 8))
        c.drawRect(skia.Rect.MakeXYWH(-10, by - 1.6, 786, 3.2), paint(ACCENT, a))
    c.restore()
    claude_mark(c, 55, 430, 16)
    if t < GOT2:
        text(c, "Hammasini bir marta oʻqiyapti…", 86, 440, "ui", 25, GREY)
    else:
        text(c, "Tushundim: 4 ta vazifa, kofe doʻkoni uslubida.", 86, 440, "ui", 25, INK)
    pill(c, 40, 490, "1 marta oʻqidi", "uisb", 22, TINT, TAG_INK)
    stamp(c, t, GOT2, 600, 530, "Birdan tushundi", icon="check", rgb=GREEN_DK, fill=(232, 246, 236), size=30)


# ---------------------------------------------------------------- take 2 / 2b: four bills vs one, the race
TWO_H = 620.0


def lane_head(c, x, w, title, sub, rgb):
    text(c, title, x + 20, 76, "uisb", 28, rgb)
    text(c, sub, x + 20, 112, "ui", 22, GREY)


def card_tk2(c, t):
    card_frame(c, 846, TWO_H, t, fill=CREAM, chrome=False)
    for x in (30.0, 433.0):
        c.drawRRect(rrect(x, 36, 383, 548, 22), paint((244, 241, 234)))
    lane_head(c, 30, 383, "Boʻlib-boʻlib", "4 ta xabar · 4 marta oʻqiydi", RED)
    lane_head(c, 433, 383, "Bitta prompt", "1 ta xabar · 1 marta oʻqiydi", GREEN_DK)
    n_l = 0
    for i, t0 in enumerate(BILL_L):                         # four stacks of three
        st = i // 3
        times = BILL_L[st * 3:st * 3 + 3]
        if i % 3 == 0:
            n_l += coin_drops(c, t, 92 + st * 86, 440, times, r=34, th=11)
    n_r = coin_drops(c, t, 624, 440, BILL_R, r=34, th=11)
    if t >= BILL_L[0]:
        k = min(1.0, n_l / 12)
        text(c, f"{fmt_n(12800 * k)} token", 50, 540, "xb", 34, RED)
    if t >= BILL_R[0]:
        k = min(1.0, n_r / 3)
        text(c, f"{fmt_n(3900 * k)} token", 453, 540, "xb", 34, GREEN_DK)
    if t >= BILL_NUM:
        sp, ap = pop_k(t, BILL_NUM, 0.24, 0.5)
        scaled(c, 622, 220, sp, ap, lambda: pill(c, 520, 196, "3× arzon", "uisb", 26, (225, 244, 230), GREEN_DK,
                                                  icon="check"))


def mini_page(c, x, y, w, a=1.0):
    """the finished landing page (a small mock): header, title, blue button"""
    h = w * 0.66
    c.drawRRect(rrect(x, y, w, h, 14), paint(WHITE, a))
    c.drawRRect(rrect(x, y, w, h, 14), stroke(HAIR, 1.4, a))
    c.drawRect(skia.Rect.MakeXYWH(x, y + 30, w, 1.2), paint(HAIR, a))
    for i in range(3):
        c.drawCircle(x + 18 + i * 14, y + 15, 4.5, paint((214, 208, 197), a))
    ctext(c, "Eng mazali kofe", x + w / 2, y + 30 + h * 0.30, "serifD", w * 0.11, INK, a)
    bw = w * 0.52
    c.drawRRect(rrect(x + (w - bw) / 2, y + h * 0.56, bw, h * 0.18, h * 0.09), paint(BTN_BLUE, a))
    ctext(c, "Buyurtma berish", x + w / 2, y + h * 0.56 + h * 0.125, "uisb", w * 0.055, WHITE, a)


def card_tk2b(c, t):
    card_frame(c, 846, TWO_H, t, fill=CREAM, chrome=False)
    text(c, "Natija qaysi biri tezroq?", 40, 72, "uisb", 28, INK)
    rows = [("Boʻlib-boʻlib", RED, 0.46), ("Bitta prompt", GREEN_DK, 1.0)]
    for i, (lab, rgb, end) in enumerate(rows):
        y = 140 + i * 130
        text(c, lab, 40, y, "uim", 27, INK)
        k = ease_in_out_cubic(prog(t, RACE))
        f = end * k
        if i == 0:                                          # it stalls on every re-read
            f = end * k - 0.03 * math.sin(k * 20) * (k < 1)
        c.drawRRect(rrect(40, y + 20, 766, 34, 17), paint(LIGHT_GREY))
        c.drawRRect(rrect(40, y + 20, max(34, 766 * clamp(f)), 34, 17), paint(rgb))
        if i == 0:
            right_text(c, f"{min(4, 1 + int(k * 2.2))}/4", 806, y, "uisb", 24, RED)
        elif t >= DONE_R:
            sp, ap = pop_k(t, DONE_R, 0.24, 0.5)
            scaled(c, 740, y - 8, sp, ap, lambda y=y: pill(c, 680, y - 32, "Tayyor", "uisb", 22, (225, 244, 230),
                                                             GREEN_DK, icon="check"))
    if t >= DONE_R:
        sp, ap = pop_k(t, DONE_R + 0.08, 0.30, 0.5)
        scaled(c, 423, 470, sp, ap, lambda: mini_page(c, 263, 370, 320))


# ---------------------------------------------------------------- take 3: four messages fold into one prompt
MERGE_H = 660.0


def card_tk3(c, t):
    card_frame(c, 846, MERGE_H, t, fill=CREAM, title="claude.ai")
    km = ease_in_out_cubic(prog(t, MERGE))
    n = 4 if km < 0.5 else 1
    chip_right(c, f"{n} ta xabar", 818, 9, fill=((253, 228, 224) if n == 4 else (225, 244, 230)),
               ink=(RED if n == 4 else GREEN_DK), size=22, sk=1 + bump(t, MERGE[0] + 0.35, 0.14, 0.2))
    # the prompt box at the bottom grows as the tasks land in it
    landed = sum(1 for i in range(4) if km >= 0.4 + i * 0.15)
    box_y = 300.0
    prompt_box(c, t, 40, box_y, 766, "Landing sahifa qil:", landed)
    for i, (s, t0) in enumerate(zip(SPLIT_TEXTS, FOUR_IN)):     # the four separate messages
        if t < t0:
            continue
        ki = ease_in_out_cubic(clamp((km - i * 0.15) / 0.55))
        if ki >= 1:
            continue
        k_in = ease_out_cubic(clamp((t - t0) / 0.2))
        w = bubble_w(s, 24)
        x_r = 806 - (i % 2) * 300
        y = 76 + (i // 2) * 90
        tx_r, ty = lerp(x_r, 300 + w, ki), lerp(y, box_y + 76 + 46 * i, ki)
        bubble(c, s, ty + 20 * (1 - k_in), right=tx_r, size=24, a=smooth(k_in / 0.5) * (1 - ki * 0.6))
    if t >= FIT:
        sp, ap = pop_k(t, FIT, 0.24, 0.5)
        scaled(c, 690, 590, sp, ap, lambda: pill(c, 600, 570, "Sigʻdi", "uisb", 24, (225, 244, 230), GREEN_DK,
                                                  icon="check"))
    if t >= MERGE[1]:
        send_button(c, t, 770, box_y + 70 + 46 * 4 + 32, True, SEND3)


# ---------------------------------------------------------------- split 3: re-reads 3× -> 1×
RELOAD_H = 480.0


def reload_icon(c, cx, cy, r, rgb, t=None, spin_t=None, a=1.0):
    ang = 0.0
    if spin_t is not None and t is not None and t >= spin_t:
        ang = 360 * ease_in_out_cubic(clamp((t - spin_t) / 0.4))
    c.save()
    c.translate(cx, cy)
    c.rotate(ang)
    p = skia.Path()
    p.addArc(skia.Rect.MakeXYWH(-r, -r, 2 * r, 2 * r), -60, 300)
    c.drawPath(p, stroke(rgb, r * 0.22, a, StrokeCap=skia.Paint.kRound_Cap))
    hx, hy = r * math.cos(math.radians(-60)), r * math.sin(math.radians(-60))
    q = skia.Path()
    q.moveTo(hx + r * 0.36, hy - r * 0.10)
    q.lineTo(hx, hy)
    q.lineTo(hx + r * 0.05, hy + r * 0.40)
    c.drawPath(q, stroke(rgb, r * 0.22, a, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))
    c.restore()


def card_sp3(c, t):
    card_frame(c, 846, RELOAD_H, t, fill=CREAM, chrome=False)
    text(c, "Kontekst qayta oʻqiladi", 40, 72, "uisb", 30, INK)
    text(c, "Boʻlib-boʻlib", 40, 150, "uim", 26, GREY)
    for i, t0 in enumerate(RELOADS):
        reload_icon(c, 330 + i * 92, 140, 30, RED, t, t0)
    text(c, "Bitta prompt", 40, 260, "uim", 26, GREY)
    reload_icon(c, 330, 250, 30, GREEN_DK, t, RELOADS[0])
    k = ease_out_cubic(prog(t, ROLL3))
    n = 3 - 2 * k
    s = f"{n:.0f}×" if k in (0, 1) else f"{n:.1f}×"
    rgb = lerp_rgb(RED, GREEN_DK, k)
    sk = 1 + bump(t, ROLL3[1], 0.12, 0.2)
    scaled(c, 690, 200, sk, 1.0, lambda: ctext(c, s, 690, 236, "serifD", 130, rgb))
    stamp(c, t, KAM3, 560, 380, "2–3× kam", icon="check", rgb=GREEN_DK, fill=(232, 246, 236), size=36)


# ---------------------------------------------------------------- take 4: three reads vs one
DUO_H = 640.0


def mini_thread(c, t, x, w, n, laps, rgb, top=110.0):
    for i in range(n):
        y = top + i * 78
        c.drawRRect(rrect(x + w - 240, y, 220, 52, 20), paint(CREAM_2))
        skel(c, x + w - 216, y + 20, 160, 12, rgb=(214, 208, 197))
    bottom = top + n * 78
    for j, (a0, a1) in enumerate(laps):
        if a0 <= t < a1 + 0.1:
            by = lerp(top - 10, bottom, prog(t, (a0, a1)))
            a = 1 - smooth(prog(t, (a1, a1 + 0.1)))
            c.drawRect(skia.Rect.MakeXYWH(x + 10, by - 3, w - 20, 6), blur_paint(ACCENT, 0.7 * a, 7))
            c.drawRect(skia.Rect.MakeXYWH(x + 10, by - 1.6, w - 20, 3.2), paint(ACCENT, a))
    done = sum(1 for a0, a1 in laps if t >= a1)
    return done


def card_tk4(c, t):
    card_frame(c, 846, DUO_H, t, fill=CREAM, chrome=False)
    for x in (30.0, 433.0):
        c.drawRRect(rrect(x, 36, 383, 568, 22), paint((244, 241, 234)))
    lane_head(c, 30, 383, "Boʻlib-boʻlib", "4 ta xabar", RED)
    lane_head(c, 433, 383, "Bitta prompt", "1 ta xabar", GREEN_DK)
    dl = mini_thread(c, t, 30, 383, 4, LAPS_L, RED, top=150)
    dr = mini_thread(c, t, 433, 383, 1, [LAP_R], GREEN_DK, top=150)
    cur = sum(1 for a0, a1 in LAPS_L if t >= a0)
    text(c, f"{cur}× oʻqidi", 50, 560, "xb", 34, RED)
    text(c, f"{1 if t >= LAP_R[0] else 0}× oʻqidi", 453, 560, "xb", 34, GREEN_DK)
    check_badge(c, t, OK4, 780, 72, 20, GREEN_DK)


# ---------------------------------------------------------------- end: the limit refills, the series strip
END_H = 648.0
TILE_S = 84.0
TILE_GAP = (766 - 8 * TILE_S) / 7
SERIES_N = 3
NEXT_LABEL = "Keyingisi: Projects →"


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


def card_end(c, t):
    card_frame(c, 846, END_H, t, fill=CREAM, chrome=False)
    frac = lerp(0.35, 0.82, ease_out_cubic(prog(t, REFILL)))
    draw_limit(c, t, frac)
    for i, t0 in enumerate(COINS_IN):
        fly_coin(c, t, t0, (880 - 20 * i, -60), (60 + 40 * i + 250, 294), 0.42, 14, lift=30)
    stamp(c, t, TEJALDI, 626, 190, "Tejaldi", icon="check", rgb=GREEN_DK, fill=(232, 246, 236), size=34)
    c.drawRect(skia.Rect.MakeXYWH(40, 412, 766, 1.4), paint(HAIR))
    series_strip(c, t)


CARD_H = {"sp1": PROMPT_H, "tk1": PROMPT_H, "sp2": READ_H, "tk2": TWO_H, "tk2b": TWO_H, "tk3": MERGE_H,
          "sp3": RELOAD_H, "tk4": DUO_H, "end": END_H}
CARD_FN = {"sp1": card_sp1, "tk1": card_tk1, "sp2": card_sp2, "tk2": card_tk2, "tk2b": card_tk2b, "tk3": card_tk3,
           "sp3": card_sp3, "tk4": card_tk4, "end": card_end}
SPLIT_CARD = {"sp1": "sp1", "sp2": "sp2", "sp3": "sp3", "end": "end"}
TAKE_CARD = {"tk1": "tk1", "tk2": "tk2", "tk2b": "tk2b", "tk3": "tk3", "tk4": "tk4"}
PUSH_FROM = {"tk2b": ("tk2", PUSH2B)}
CARD_PUNCH = {"tk1": [SEND1], "sp2": [GOT2], "tk2": [BILL_NUM], "tk2b": [DONE_R], "tk3": [FIT, SEND3],
              "sp3": [KAM3], "tk4": [OK4], "end": [TEJALDI]}
CARD_SHAKE = {}


def draw_full_scene(c, t, seg, vid, fi):
    draw_full(c, vid, fi)
    draw_captions(c, t, seg)
    if seg[3] == "f1":
        draw_slam(c, t, seg, "unaqa", UNAQA, "EMAS", EMAS)
    else:
        wall_chip(c, t, seg, PROMPT_CHIP, "1 ta prompt")


SFX.sort()


# ---------------------------------------------------------------- motion blur windows
def _pop(t0, n=5, d=0.26):
    return (t0, t0 + d, n)


MOVES = [(*HOOK_PUSH1, 12), (*HOOK_PUSH2, 12), (*PUSH2B, 12), (SEND1, SEND1 + 0.34, 6), (*MERGE, 6),
         _pop(THOUGHT, 4), _pop(DOUBT, 4), _pop(EMAS - 0.02, 4, 0.14), _pop(GOT2, 5, 0.2), _pop(BILL_NUM, 4),
         _pop(DONE_R, 5, 0.3), _pop(PROMPT_CHIP, 5, 0.28), _pop(FIT, 4), _pop(KAM3, 5, 0.2), _pop(OK4, 4),
         _pop(TEJALDI, 5, 0.2), _pop(YT_POP, 6, 0.36), _pop(PLUS_POP, 5, 0.30)] + \
        [_pop(x, 3, 0.22) for x in SPLIT_MSGS + TASKS_IN + FOUR_IN + TILES] + \
        [(x, x + 0.17, 3) for x in BILL_L + BILL_R]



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
