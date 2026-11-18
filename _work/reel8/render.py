"""reel8 montage v2 (sources/REELS/clusag/r1.mp4, 50.15 s + a 2.5 s silent CTA, 1680x1920 strip -> 1080x1920,
29.97 fps): clusag reel 1 of 8 (v1 = render_v1.py),
"your 10th message costs 11x the first -> use the Edit button".

"Bilarmidingiz siz Claudeʼga yozgan oʻninchi xabar birinchi yozgan xabaringizdan oʻn bir marta qimmat ekanini. Yoʻq,
 gap promptda emas. Balki, Claude yangi xabaringizni oʻqish uchun boshida yozgan har bitta xabaringizni qaytadan oʻqib
 chiqadi va shu orqali sizning limitingiz … juda ham tez ketib qoladi. Koʻpchilik qiladigan eng katta xato … yana xabar
 yozishi. [his four corrections] Bunaqa holatda eng zoʻr yechim … edit tugmasi, qalamcha tugmasini bosish orqali,
 oʻzgartirib, tahrirlab qaytadan joʻnatish. Shu orqali … Claude oʻz tokenlarini tejab qoladi."

The source is a pre-cut of the 11-min YouTube talk (_work/clreels/cut.py): a full-height strip of the 4K frame, so the
renderer frames his head per shot (his own jump cuts + our joints, r1_cuts.json): his full shot is the 1080 of the 1680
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
SRC = f"{ROOT}/sources/REELS/clusag/r1.mp4"
CUTS = json.load(open(f"{ROOT}/sources/REELS/clusag/r1_cuts.json", encoding="utf-8"))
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
_BEFORE_TIMELINE = set(globals())
# v2 (user, 2026-11-04: "the meanings are giving me a slow vibe… make it the better one"): a beat every ~3 s, pushes
# and punches on the stressed words, real words in the chat instead of skeleton bars, tokens as coins that fly into
# counters, one running story (Tugmani koʻk qil → Claude gets it wrong → the corrections pile up → Edit), and a
# silent YouTube CTA after his last word.
C_FULL1 = at_frame(170)  # "Yoʻq, gap promptda emas"     his jump cut 5.67: full shot, promptda / EMAS
C_SPA = cut(6.88)        # "Balki, Claude yangi…"        split: the new message types and sends
C_TKB = cut(9.26)        # "boshida yozgan har bitta…"   takeover: zoom out to the whole thread, read beam, coins
C_SPC = cut(12.70)       # "va shu orqali … limitingiz"  split: the limit drains, three bites
C_FULL2 = at_frame(500)  # "Koʻpchilik qiladigan…"       joint 16.68: full shot, eng katta / XATO
C_SPD = cut(18.67)       # "bu sunʼiy intellekt…"        split: Claude's wrong result (green "Send" button)
C_TKE = cut(22.29)       # "uni oʻsha joyda…"            takeover: the correction is typed and sent, coins
C_TKF = at_frame(753)    # "Yoʻq, men uni qil demadim…"  his jump cut 25.13: push to his four corrections
C_WH = at_frame(935)     # "Bunaqa holatda eng zoʻr…"    joint 31.20: white chapter, the big pencil
C_TKH = cut(33.15)       # "biz yozgan xabarimizni…"     takeover: hover, ✎, "Edit"
C_SPI = cut(36.59)       # "qalamcha tugmasini bosish"   split: zoomed on the pencil, click, the box opens
C_TKJ = cut(38.51)       # "oʻzgartirib, tahrirlab…"     takeover: rewrite, Save, the pile collapses, blue ✓
C_SPK = cut(40.81)       # "Shu orqali … bermaymiz"      split: compare, the new-messages column
C_TKL = at_frame(1313)   # "oʻsha oʻzimiz bergan…"       joint 43.81: takeover, the Edit column, −85 %
C_END = at_frame(1420)   # "va shu orqali … tejab qoladi" his jump cut 47.38: split, the limit refills + series
C_CTA = NSRC / FPS       # after his last word: the silent CTA (YouTube logo, "Toʻliq video uchun comment +")

SEGS = [(0.0, C_FULL1, "split", "hook"), (C_FULL1, C_SPA, "full", "f1"), (C_SPA, C_TKB, "split", "spA"),
        (C_TKB, C_SPC, "take", "tkB"), (C_SPC, C_FULL2, "split", "spC"), (C_FULL2, C_SPD, "full", "f2"),
        (C_SPD, C_TKE, "split", "spD"), (C_TKE, C_TKF, "take", "tkE"), (C_TKF, C_WH, "take", "tkF"),
        (C_WH, C_TKH, "white", "ch"), (C_TKH, C_SPI, "take", "tkH"), (C_SPI, C_TKJ, "split", "spI"),
        (C_TKJ, C_SPK, "take", "tkJ"), (C_SPK, C_TKL, "split", "spK"), (C_TKL, C_END, "take", "tkL"),
        (C_END, C_CTA, "split", "end"), (C_CTA, END + 1, "cta", "cta")]

# hook: Bilarmidingiz 0.08 · siz 0.60 · Claudeʼga 0.82 · yozgan 1.20 · oʻninchi 1.70 · xabar 2.06 · birinchi 2.50 ·
#   yozgan 2.88 · xabaringizdan 3.20 · oʻn 4.04 · bir 4.20 · marta 4.38 · qimmat 4.66 · ekanini 4.98
TITLE_WORDS = [0.05]
BOX_GROW = (0.12, 0.29)
BOX_TEXT = (0.27, 0.45)
HOOK_IN = 0.08
MSG_T = [0.30 + 0.155 * i for i in range(10)]   # ten messages pile into the chat, the 10th on "oʻninchi"
HOOK_PUSH = (2.38, 2.70)                 # "birinchi": push to the coins card
COIN1 = 2.84                             # "birinchi yozgan": one coin for the 1st message
RIGHT_IN = 3.18                          # "xabaringizdan": the 10th message's column
COINS11 = [4.02 + 0.052 * i for i in range(11)]  # "oʻn bir marta": eleven coins drop on the 10th
QIMMAT = 4.64                            # "qimmat": 11× turns red, the card punches
# full 1: Yoʻq 5.74 · gap 6.00 · promptda 6.20 · emas 6.52
PROMPTDA = 5.98
EMAS = 6.50
# split A: Balki 6.88 · Claude 7.32 · yangi 7.88 · xabaringizni 8.16 · oʻqish 8.56 · uchun 8.82
TYPE_A = (6.92, 7.78)
SEND_A = 8.14
READ_A = 8.54
# take B: boshida 9.26 · yozgan 9.58 · har 9.98 · bitta 10.24 · xabaringizni 10.50 · qaytadan 11.28 · oʻqib 11.86 ·
#   chiqadi 12.04
ZOOM_B = (9.19, 9.60)                    # zoom out from the new message to the whole thread
BEAM_B = (9.50, 12.30)                   # the read beam runs top -> bottom; each message spits a coin
# split C: va 12.70 · shu 12.86 · orqali 13.08 · sizning 13.54 · limitingiz 13.86 · yaʼni 14.42 · tezda 14.70 ·
#   juda 15.32 · ham 15.58 · tez 15.76 · ketib 16.00 · qoladi 16.22
LIM_RING = 13.84
LIM_KEYS = [(12.66, 0.72), (14.66, 0.58), (14.86, 0.42), (15.28, 0.40), (15.48, 0.24), (15.72, 0.22), (15.92, 0.06),
            (16.00, 0.05), (16.14, 0.0)]
BITES = [14.68, 15.30, 15.74, 16.00]
LIM_OUT = 16.04                          # "ketib qoladi": red "Limit tugadi" stamp
# full 2: Koʻpchilik 16.76 · qiladigan 17.20 · eng 17.74 · katta 17.89 · xato 18.18
ENG = 17.72
XATO = 18.16
# split D: bu 18.67 · sunʼiy 18.92 · intellekt 19.17 · qachonki 19.53 · xato 20.17 · javob 20.46 · bersa 20.75 ·
#   yoki 21.11 · xato 21.37 · qilsa 21.65
REPLY_D = (18.72, 19.30)                 # "Tayyor! Tugmani oʻzgartirdim." types
PREVIEW_D = 19.36                        # the preview pops: a GREEN button labelled "Send"
ERR_D = [20.15, 21.35]                   # each "xato": colour wrong, then the label wrong (✗, card shake)
# take E: uni 22.29 · oʻsha 22.51 · joyda 22.68 · qaytadan 22.89 · toʻgʻrilab 23.39 · yana 24.04 · xabar 24.27 ·
#   yozishi 24.65
TYPE_E = (22.86, 23.78)
SEND_E = 24.25
PLUS_E = 24.62
PUSH_EF = (C_TKF, C_TKF + 0.30)                 # push to the chain
# take F: his four lines (sentences 4-7) are typed into big bubbles; coins fly from each to the token pill
CHAIN_REPLY_LAG = 0.06
# white: Bunaqa 31.29 · holatda 31.59 · eng 32.11 · zoʻr 32.29 · yechim 32.51 · bu 32.89
PEN_POP = 31.26
CH_HEAD = [32.09, 32.27]
CH_BOX_GROW = (32.48, 32.65)
CH_BOX_TEXT = (32.63, 32.80)
# take H: biz 33.15 · yozgan 33.39 · xabarimizni 33.75 · qaytadan 34.79 · oʻsha 35.51 · edit 35.89 · tugmasi 36.15
CUR_IN = (33.60, 34.00)
BUB_HL = 34.77
CUR_PEN = (35.44, 35.80)
EDIT_RING = 35.87
# split I: qalamcha 36.59 · tugmasini 36.99 · bosish 37.47 · orqali 37.77
PEN_PULSE = 36.57
CLICK1 = 37.45
OPEN = (37.50, 37.80)
# take J: oʻzgartirib 38.51 · tahrirlab 39.11 · qaytadan 39.63 · joʻnatish 40.09
SEL_OLD = (38.49, 38.68)
DEL_OLD = 38.76
NEW_TYPE = (39.09, 39.64)
CUR_SAVE = (39.66, 40.02)
CLICK2 = 40.07
CLOSE = (40.08, 40.26)
COLLAPSE = (40.10, 40.44)                # the pile of corrections flies off
TOKEN_DROP = (40.12, 40.50)              # 21 400 -> 3 200
FIX_OK = 40.38                           # the button turns blue "Yuborish", ✓
# split K: Shu 40.81 · orqali 40.99 · biz 41.41 · yangi 41.57 · Claudeʼga 41.97 · koʻproq 42.53 · prompt 42.99 ·
#   bermaymiz 43.27
L_STACK = [42.50 + 0.09 * i for i in range(5)]
L_BAR = (42.96, 43.24)
L_X = 43.25
# take L: oʻsha 43.93 · oʻzimiz 44.19 · bergan 44.51 · promptni 44.83 · tahrirlab 45.23 · qayta 46.19 · oʻsha 46.47 ·
#   promptni 46.67 · beramiz 47.01
R_BUB = 44.81
R_PEN = 45.21
R_PAGER = 46.17
R_BAR = (46.95, 47.15)
R_OK = 47.00
MINUS85 = 47.06                          # "beramiz": the "−85% token" stamp
# end: va 47.49 · shu 47.61 · orqali 47.77 · Claude 48.17 · oʻz 48.51 · tokenlarini 48.73 · tejab 49.35 · qoladi 49.71
TILES = [47.48 + 0.05 * i for i in range(8)]
TILE1_OK = 48.71
NEXT_T = 48.98
COINS_IN = [49.22 + 0.05 * i for i in range(8)]  # "tejab": coins fly back into the meter
REFILL = (49.33, 49.70)
TEJALDI = 49.69
# CTA (no audio): the YouTube logo, "Toʻliq video uchun", "comment +", a drawn arrow to the comment button
YT_POP = C_CTA + 0.02
SPARKS = C_CTA + 0.24
CTA_WORDS = [C_CTA + 0.34, C_CTA + 0.46, C_CTA + 0.58]
COMMENT = C_CTA + 0.76
PLUS_POP = C_CTA + 0.94
ARROW = (C_CTA + 1.04, C_CTA + 1.46)
CIRCLE = (C_CTA + 1.30, C_CTA + 1.74)

# sounds: (time, kind, peak dB, pan); voice peaks at about -1.4 dB. Dense like the references (reels only).
SFX = [
    (0.02, "whoosh", -27, 0.0), (MSG_T[0], "ticks", -31, 0.2), (HOOK_PUSH[0], "whoosh", -28, 0.0), (COIN1, "tick", -28, -0.3),
    (COINS11[0], "ticks", -29, 0.3), (QIMMAT, "thump", -27, 0.2),
    (C_FULL1, "whoosh", -27, 0.0), (EMAS, "pop", -27, 0.0),
    (C_SPA, "whoosh", -27, 0.0), (TYPE_A[0], "typing", -31, 0.0), (SEND_A, "click", -25, 0.3),
    (C_TKB, "whoosh", -27, 0.0), (BEAM_B[0], "sweep", -30, 0.0), (BEAM_B[0] + 0.9, "ticks", -31, 0.2), (BEAM_B[1] - 0.05, "ding", -29, 0.3),
    (C_SPC, "whoosh", -27, 0.0), (BITES[0], "thump", -27, 0.0), (BITES[2], "thump", -27, 0.0), (LIM_OUT, "clunk", -26, 0.0),
    (C_FULL2, "whoosh", -27, 0.0), (XATO, "pop", -27, 0.0),
    (C_SPD, "whoosh", -27, 0.0), (PREVIEW_D, "pop", -29, 0.0), (ERR_D[0], "error", -28, 0.2),
    (ERR_D[1], "error", -28, 0.2),
    (C_TKE, "whoosh", -27, 0.0), (TYPE_E[0], "typing", -31, 0.0), (SEND_E, "click", -25, 0.3),
    (SEND_E + 0.30, "ticks", -31, 0.3),
    (PUSH_EF[0], "whoosh", -28, 0.0),                  # + a tick per bubble (below)
    (PEN_POP, "pop", -27, 0.0),
    (C_TKH, "whoosh", -28, 0.0),
    (CLICK1, "click", -25, 0.3),
    (C_TKJ, "whoosh", -28, 0.0), (NEW_TYPE[0], "typing", -31, 0.0), (CLICK2, "click", -25, 0.3),
    (COLLAPSE[0] + 0.12, "sweep", -30, 0.3), (FIX_OK, "ding", -28, 0.0),
    (C_SPK, "whoosh", -27, 0.0), (L_STACK[0], "ticks", -31, -0.3), (L_X, "error", -29, -0.3),
    (C_TKL, "whoosh", -27, 0.0), (MINUS85, "clunk", -26, 0.2),
    (C_END, "whoosh", -27, 0.0), (COINS_IN[0], "ticks", -31, 0.0), (TEJALDI, "kaching", -27, 0.0),
    (YT_POP, "pop", -26, 0.0), (PLUS_POP, "pop", -27, 0.2),
    (ARROW[0], "sweep", -30, 0.3), (CIRCLE[1] - 0.05, "ding", -29, 0.2)]

# v2.1: r1 was re-cut with silence-safe joints (the v1 cut clipped "bermaymiz", "qayta" and the tail of
# "oʻzgartir"; the new cut keeps those pauses, +22 frames). The timeline above is written on the v1 cut, so every
# time in it is mapped through his source frames onto the new cut. (The CTA times hang off the new end already.)
_OLD = json.load(open(f"{ROOT}/sources/REELS/clusag/r1_cuts_v1.json", encoding="utf-8"))
_OLD_END = _OLD["frames"] / FPS


def old_to_new(t):
    f = t * FPS
    for rn in _OLD["runs"]:
        n = rn["src_f1"] - rn["src_f0"]
        if rn["out_f0"] - 1e-6 <= f < rn["out_f0"] + n - 1e-6:        # half-open: a run's first frame is its own
            src = rn["src_f0"] + (f - rn["out_f0"])
            for nr in CUTS["runs"]:
                if nr["src_f0"] - 1e-6 <= src < nr["src_f1"] - 1e-6:
                    return (nr["out_f0"] + (src - nr["src_f0"])) / FPS
    return t


def _remap(v):
    if isinstance(v, bool) or isinstance(v, str):
        return v
    if isinstance(v, (int, float)):
        return old_to_new(v) if 0 <= v < _OLD_END else v
    if isinstance(v, tuple):
        return tuple(_remap(x) for x in v)
    if isinstance(v, list):
        return [_remap(x) for x in v]
    return v


for _k in sorted(set(globals()) - _BEFORE_TIMELINE):
    if _k.isupper() and not _k.startswith("_") and _k not in ("C_CTA", "YT_POP", "SPARKS", "CTA_WORDS", "COMMENT",
                                                              "PLUS_POP", "ARROW", "CIRCLE"):
        globals()[_k] = _remap(globals()[_k])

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


# ---------------------------------------------------------------- the title (hook)
def draw_title(c, t):
    size = 80.0
    ctext(c, "10-xabaringiz", 540, 300, "bold", size, INK, fade(t, TITLE_WORDS[0], 0.09))
    accent_box(c, "11× qimmat", 540, 322, 96, t, BOX_GROW, BOX_TEXT)


# ---------------------------------------------------------------- hook A: ten messages pile in
HOOK_H = 494.0
HOOK_MSGS = ["Salom!", "Menga sayt kerak", "Landing sahifa qil", "Sarlavhani kattalashtir", "Rasmni chapga sur",
             "Fonni oq qil", "Shriftni almashtir", "Menyu qoʻsh", "Footer qoʻsh", "Tugmani koʻk qil"]


def card_hookA(c, t):
    card_frame(c, 846, HOOK_H, t, fill=CREAM, title="claude.ai")
    n = sum(1 for x in MSG_T if t >= x)
    if n:
        chip_right(c, f"{n} ta xabar", 818, 9, sk=1 + bump(t, MSG_T[n - 1], 0.12, 0.16))
    top, bottom, step = 58.0, HOOK_H - 6, 72.0
    ks = [ease_out_cubic(clamp((t - x) / 0.18)) for x in MSG_T]
    scroll = max(0.0, sum(ks) * step + 16 - (bottom - top))
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(0, top, 846, bottom))
    y = top + 14 - scroll
    for i, (msg, k) in enumerate(zip(HOOK_MSGS, ks)):
        if k <= 0:
            continue
        last = i == 9
        yy = y + 26 * (1 - k)
        a = smooth(k / 0.5)
        w = bubble_w(msg, 26)
        bubble(c, msg, yy, size=26, a=a, lit=fade(t, MSG_T[9], 0.12) if last else 0.0)
        bx = 806 - w - 36
        c.drawCircle(bx, yy + 32, 21, paint(ACCENT if last else WHITE, a))
        c.drawCircle(bx, yy + 32, 21, stroke(ACCENT if last else HAIR, 1.6, a))
        ctext(c, str(i + 1), bx, yy + 40, "uisb", 21, WHITE if last else GREY, a)
        y += step * k
    c.restore()
    g = skia.GradientShader.MakeLinear([skia.Point(0, top), skia.Point(0, top + 30)], [col(CREAM), col(CREAM, 0)])
    c.drawRect(skia.Rect.MakeLTRB(0, top, 846, top + 30), skia.Paint(Shader=g))


# ---------------------------------------------------------------- hook B: one coin vs eleven
LCX, RCX, COIN_BASE = 212.0, 622.0, 446.0


def card_hookB(c, t):
    card_frame(c, 846, HOOK_H, t, fill=CREAM, chrome=False)
    text(c, "Har bir xabar narxi", 40, 62, "uisb", 27, INK)
    right_text(c, "token", 806, 62, "ui", 23, GREY)
    c.drawRect(skia.Rect.MakeXYWH(423, 96, 1.4, 360), paint(HAIR))
    ctext(c, "1-xabar", LCX, 118, "uim", 24, GREY)
    w = bubble_w("Salom!", 24)
    bubble(c, "Salom!", 136, right=LCX + w / 2, size=24)
    if t >= RIGHT_IN:
        s, a = pop_k(t, RIGHT_IN, 0.22, 0.6)

        def _r():
            ctext(c, "10-xabar", RCX, 118, "uisb", 24, INK)
            w2 = bubble_w("Tugmani koʻk qil", 24)
            bubble(c, "Tugmani koʻk qil", 136, right=RCX + w2 / 2, size=24, lit=1.0)
        scaled(c, RCX, 160, s, a, _r)
    else:
        dashed_slot(c, RCX - 160, 100, 320, 100, 20)
    n1 = coin_drops(c, t, LCX - 40, COIN_BASE, [COIN1])
    if n1:
        s, a = pop_k(t, COIN1 + 0.14, 0.22, 0.5)
        scaled(c, LCX + 70, COIN_BASE - 12, s, a, lambda: text(c, "1×", LCX + 36, COIN_BASE + 10, "xb", 56, INK))
    dx = shake(t, [QIMMAT], 6)
    n = coin_drops(c, t, RCX - 60 + dx, COIN_BASE, COINS11)
    if n:
        red = fade(t, QIMMAT, 0.12)
        rgb = lerp_rgb(ACCENT, RED, red)
        sk = 1.0 + bump(t, COINS11[n - 1] + 0.15, 0.10, 0.14) + bump(t, QIMMAT, 0.28, 0.26)
        glow = (RED, 0.55 * red) if red > 0 else None
        lab = f"{n}×"
        scaled(c, RCX + 74, COIN_BASE - 16, sk, 1.0,
               lambda: text(c, lab, RCX + 14, COIN_BASE + 12, "xb", 76, rgb, glow=glow))


def draw_hook(c, t):
    """the hook's two cards, pushed on "birinchi" """
    if t < HOOK_PUSH[0]:
        a, sc = card_in(t, HOOK_IN)
        place(c, HOOK_BOX, HOOK_H, lambda cc: card_hookA(cc, t), a=a, scale=sc * punch(t, [MSG_T[9]], 0.035))
    elif t < HOOK_PUSH[1]:
        k = ease_in_out_cubic(prog(t, HOOK_PUSH))
        place(c, HOOK_BOX, HOOK_H, lambda cc: card_hookA(cc, t), dx=-k * (W + 60))
        place(c, HOOK_BOX, HOOK_H, lambda cc: card_hookB(cc, t), dx=(1 - k) * (W + 60))
    else:
        place(c, HOOK_BOX, HOOK_H, lambda cc: card_hookB(cc, t), scale=punch(t, [QIMMAT], 0.04, 0.26))


# ---------------------------------------------------------------- split A / take E: the bottom of the chat + composer
COMP_H = 560.0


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


def card_compA(c, t):
    card_frame(c, 846, COMP_H, t, fill=CREAM, title="claude.ai")
    bubble(c, "Rasmni chapga sur", 74, size=27)
    text_reply(c, t, 40, 158, "Rasmni chapga surdim. Yana nima qilamiz?", size=25)
    if t >= SEND_A:
        k = ease_out_cubic(clamp((t - SEND_A) / 0.30))
        w = bubble_w("Tugmani koʻk qil", 28)
        x_r = lerp(60 + w, 806, k)
        y = lerp(430, 232, k)
        bubble(c, "Tugmani koʻk qil", y, right=x_r, size=28)
    if t >= READ_A:
        a = fade(t, READ_A, 0.12)
        c.save()
        c.translate(55, 340)
        c.rotate((t * 180) % 360)
        draw_img(c, "claude", 0, 0, 30, a)
        c.restore()
        dots(c, 92, 340, t, a)
    s, typing = typed("Tugmani koʻk qil", t, TYPE_A)
    composer(c, t, 402, 140, s if t < SEND_A else "", typing or t < SEND_A, send_t=SEND_A,
             ready=TYPE_A[0] <= t < SEND_A + 0.3, size=30)


CORR = "Yoʻq, koʻk qil dedim!"


def card_compE(c, t):
    card_frame(c, 846, COMP_H, t, fill=CREAM, title="claude.ai")
    landed = sum(1 for i in range(4) if t >= SEND_E + 0.28 + i * 0.07 + 0.42)
    token_pill(c, lerp(5200, 7900, landed / 4), rgb=ACCENT if landed else INK)
    bubble(c, "Tugmani koʻk qil", 74, size=26)
    text_reply(c, t, 40, 152, "Tayyor! Tugmani oʻzgartirdim.", bad_t=0.0, size=25)
    mini_button(c, 86, 200, 0.62, BTN_GREEN, "Send", bad=True)
    if t >= SEND_E:
        k = ease_out_cubic(clamp((t - SEND_E) / 0.30))
        w = bubble_w(CORR, 28)
        bubble(c, CORR, lerp(430, 286, k), right=lerp(60 + w, 806, k), size=28)
    if t >= PLUS_E:
        s, a = pop_k(t, PLUS_E, 0.24, 0.5)
        w = bubble_w(CORR, 28)
        scaled(c, 806 - w - 90, 320, s, a, lambda: pill(c, 806 - w - 160, 300, "+1 xabar", "uisb", 22, TINT, TAG_INK))
    w = bubble_w(CORR, 28)
    for i in range(4):
        fly_coin(c, t, SEND_E + 0.28 + i * 0.07, (806 - w + 30 + i * 40, 316), (640, 27), 0.42, 14)
    s, typing = typed(CORR, t, TYPE_E)
    composer(c, t, 402, 140, s if t < SEND_E else "", typing or t < SEND_E, send_t=SEND_E,
             ready=TYPE_E[0] <= t < SEND_E + 0.3, size=30)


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


# ---------------------------------------------------------------- take B: the whole thread, re-read, coin by coin
THB_H = 770.0
THB_STEP = 67.0
THB_Y0 = 80.0


def thb_rows():
    out = []
    for i, msg in enumerate(HOOK_MSGS):
        y = THB_Y0 + i * THB_STEP
        out.append((msg, y, y + 28))
    return out


BEAM_Y = (THB_Y0 - 16, THB_Y0 + 10 * THB_STEP)


def beam_y(t):
    return lerp(BEAM_Y[0], BEAM_Y[1], prog(t, BEAM_B))


def coin_t(i):
    """when the beam reaches message i (its centre)"""
    yc = THB_Y0 + i * THB_STEP + 30
    return BEAM_B[0] + (yc - BEAM_Y[0]) / (BEAM_Y[1] - BEAM_Y[0]) * (BEAM_B[1] - BEAM_B[0])


COIN_TB = [coin_t(i) for i in range(10)]


def card_threadB(c, t):
    card_frame(c, 846, THB_H, t, fill=CREAM, title="claude.ai")
    landed = sum(1 for x in COIN_TB if t >= x + 0.42)
    if t >= BEAM_B[0]:
        token_pill(c, 520 * landed, fade(t, BEAM_B[0], 0.12), rgb=ACCENT if landed == 10 else INK)
    z = lerp(1.42, 1.0, ease_in_out_cubic(prog(t, ZOOM_B)))
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(0, 56, 846, THB_H))
    c.translate(806, THB_H - 40)
    c.scale(z, z)
    c.translate(-806, -(THB_H - 40))
    by = beam_y(t) if t >= BEAM_B[0] else -100
    for i, (msg, y, yc) in enumerate(thb_rows()):
        lit = fade(t, COIN_TB[i] - 0.06, 0.12) * (1 - 0.6 * fade(t, COIN_TB[i] + 0.5, 0.3))
        w = bubble_w(msg, 25)
        bubble(c, msg, y, size=25, lit=lit)
        bx = 806 - w - 36
        c.drawCircle(bx, y + 31, 20, paint(WHITE))
        c.drawCircle(bx, y + 31, 20, stroke(HAIR, 1.6))
        ctext(c, str(i + 1), bx, y + 39, "uisb", 20, GREY)
    if BEAM_B[0] <= t < BEAM_B[1] + 0.25:
        a = 1 - smooth(prog(t, (BEAM_B[1], BEAM_B[1] + 0.25)))
        c.drawRect(skia.Rect.MakeXYWH(24, by - 3, 798, 6), blur_paint(ACCENT, 0.75 * a, 8))
        c.drawRect(skia.Rect.MakeXYWH(24, by - 1.6, 798, 3.2), paint(ACCENT, a))
        if t < BEAM_B[1]:
            pill(c, 34, by - 44, "Oʻqiyapti…", "uisb", 20, ACCENT, WHITE, a)
    c.restore()
    for i, (msg, y, yc) in enumerate(thb_rows()):
        w = bubble_w(msg, 25)
        fly_coin(c, t, COIN_TB[i], (806 - w + 20, y + 30), (640, 27), 0.42, 14, lift=60)


# ---------------------------------------------------------------- split C / end: the limit card
LIM_H = 460.0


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


def lim_fracC(t):
    return keyframes(t, LIM_KEYS)


DRAIN_T = [12.78 + 0.19 * i for i in range(17)]


def card_limC(c, t):
    card_frame(c, 846, LIM_H, t, fill=CREAM, chrome=False)
    f = lim_fracC(t)
    draw_limit(c, t, f, LIM_RING)
    for t0 in DRAIN_T:                                      # tokens leaving the meter
        if t0 <= t < t0 + 0.5:
            fe = lim_fracC(t0)
            fly_coin(c, t, t0, (40 + 766 * fe, 292), (880, -60), 0.5, 14, lift=40)
    rng = np.random.default_rng(5)
    for i, b in enumerate(BITES):                           # crumbs off each bite
        u = t - b
        r = rng.random((8, 3))
        if not (0 <= u < 0.5):
            continue
        f0, f1 = lim_fracC(b - 0.02), lim_fracC(b + 0.25)
        for j in range(8):
            x = 40 + 766 * lerp(f1, f0, (j + 0.5) / 8)
            vx, vy = (r[j, 0] - 0.5) * 220, -180 - 160 * r[j, 1]
            px, py = x + vx * u, 294 + vy * u + 900 * u * u
            sz = 7 + 6 * r[j, 2]
            c.drawRRect(rrect(px - sz / 2, py - sz / 2, sz, sz, 2), paint(lim_rgb(f0), 1 - u / 0.5))
    stamp(c, t, LIM_OUT, 616, 190, "Limit tugadi", icon="x", rgb=RED, fill=(253, 236, 233), size=32)


# ---------------------------------------------------------------- split D: Claude's wrong result
RES_H = 560.0


def card_result(c, t):
    card_frame(c, 846, RES_H, t, fill=CREAM, title="claude.ai")
    token_pill(c, 5200)
    bubble(c, "Tugmani koʻk qil", 72, size=26)
    text_reply(c, t, 40, 150, "Tayyor! Tugmani oʻzgartirdim.", t_in=REPLY_D[0], span=REPLY_D[1] - REPLY_D[0], size=26)
    if t < PREVIEW_D:
        return
    s, a = pop_k(t, PREVIEW_D, 0.26, 0.7)
    dx = shake(t, ERR_D, 7)

    def _prev():
        x, y, w, h = 40 + dx, 214, 766, 312
        c.drawRRect(rrect(x, y + 6, w, h, 22), blur_paint((0, 0, 0), 0.10, 12))
        c.drawRRect(rrect(x, y, w, h, 22), paint(WHITE))
        c.drawRRect(rrect(x, y, w, h, 22), stroke(HAIR, 1.6))
        text(c, "Koʻrinish", x + 26, y + 40, "uisb", 21, GREY)
        skel(c, x + 26, y + 70, 300, 18)
        skel(c, x + 26, y + 102, 220, 14)
        c.drawRRect(rrect(x + 26, y + 136, 420, 56, 14), stroke(HAIR, 1.8))
        bx, by = x + 466, y + 122
        mini_button(c, bx, by, 0.9, BTN_GREEN, "Send", strike_t=ERR_D[1], t=t)
        if t >= ERR_D[0]:
            ring(c, t, ERR_D[0], (bx, by, 270, 76), RED, 40)
            sp, ap = pop_k(t, ERR_D[0], 0.22, 0.5)
            scaled(c, x + 160, y + 250, sp, ap, lambda: pill(c, x + 26, y + 230, "Rang xato: koʻk emas", "uisb", 23,
                                                             (253, 228, 224), RED, icon=None))
        if t >= ERR_D[1]:
            sp, ap = pop_k(t, ERR_D[1], 0.22, 0.5)
            scaled(c, x + 560, y + 250, sp, ap, lambda: pill(c, x + 396, y + 230, "Matn ham xato", "uisb", 23,
                                                             (253, 228, 224), RED))
    scaled(c, 423, 370, s, a, _prev)


# ---------------------------------------------------------------- take F: his four corrections, one after another
CHAIN_H = 900.0
TA2 = (64.0, 706.0)
CHAIN_TEXT = ["Yoʻq, men uni qil demadim, buni qil.", "Bu men xohlagan narsa emas.", "Boshqa fayl ishlat.",
              "Menga bu faylni oʻzgartir."]
CHAIN_REPLY = ["Uzr, qaytadan qildim.", "Tushundim, oʻzgartirdim.", "Boshqa faylni ishlatdim.", "Faylni oʻzgartirdim."]


def chain_times():
    out = []
    for i in range(4):
        sent = SENTS[4 + i]
        out.append(([w[0] for w in sent], sent[-1][1] + CHAIN_REPLY_LAG))
    return out


CHAIN_T = chain_times()
CHAIN_IN = [w[0] - 1 / FPS for w, _ in CHAIN_T]
CHAIN_COINS = [t0 + 0.10 + 0.07 * j for t0 in CHAIN_IN for j in range(3)]


def item_h(it):
    if it["k"] == "u":
        sz = it.get("size", 23)
        return sz * 2.45 if sz < 30 else sz * 2.2
    return 46.0


def draw_thread(c, t, items, top, bottom, pad=14.0, gap=16.0):
    """items arrive at it['t'] (eased in), the view keeps the newest at the bottom; returns each item's y"""
    ks = [1.0 if it.get("t") is None else ease_out_cubic(clamp((t - it["t"]) / 0.22)) for it in items]
    total = sum((item_h(it) + gap) * k for it, k in zip(items, ks)) - gap + 2 * pad
    scroll = max(0.0, total - (bottom - top))
    ys = []
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(0, top, 846, bottom))
    y = top + pad - scroll
    for it, k in zip(items, ks):
        ys.append(y)
        if k <= 0:
            continue
        a = smooth(k / 0.6)
        dy = 30 * (1 - k)
        if it["k"] == "u":
            s = it["s"]
            if it.get("words") is not None:
                n = sum(1 for wt in it["words"] if t >= wt - 1 / FPS)
                s = " ".join(it["s"].split()[:n])
            sz = it.get("size", 23)
            bubble(c, s, y + dy, size=sz, a=a, w=max(bubble_w(s, sz), 90.0), kind="uim" if sz >= 30 else "ui")
        else:
            text_reply(c, t, 40, y + dy, it["s"], bad_t=it.get("bad", 0.0), size=24, a=a)
        y += (item_h(it) + gap) * k
    c.restore()
    g = skia.GradientShader.MakeLinear([skia.Point(0, top), skia.Point(0, top + 34)], [col(CREAM), col(CREAM, 0)])
    c.drawRect(skia.Rect.MakeLTRB(0, top, 846, top + 34), skia.Paint(Shader=g))
    return ys, scroll


def card_chain(c, t):
    card_frame(c, 846, CHAIN_H, t, fill=CREAM, title="claude.ai")
    items = [{"k": "u", "s": "Tugmani koʻk qil"}, {"k": "r", "s": "Tayyor! Tugmani oʻzgartirdim."},
             {"k": "u", "s": CORR}, {"k": "r", "s": "Kechirasiz, tuzatdim."}]
    for (words, rt), s, rep in zip(CHAIN_T, CHAIN_TEXT, CHAIN_REPLY):
        items.append({"k": "u", "s": s, "t": words[0] - 1 / FPS, "words": words, "size": 31})
        items.append({"k": "r", "s": rep, "t": rt, "bad": rt + 0.12})
    ys, _ = draw_thread(c, t, items, TA2[0], TA2[1])
    landed = sum(1 for x in CHAIN_COINS if t >= x + 0.40)
    token_pill(c, 7900 + 13500 * landed / len(CHAIN_COINS), rgb=RED if landed > 4 else INK)
    n_msg = 1 + sum(1 for x in CHAIN_IN if t >= x)
    sk = 1 + bump(t, CHAIN_IN[n_msg - 2], 0.14, 0.18) if n_msg > 1 else 1.0
    w = tw(f"+{n_msg} xabar", "uisb", 21) + 32
    scaled(c, 118 + w / 2, 27, sk, 1.0, lambda: pill(c, 118, 8, f"+{n_msg} xabar", "uisb", 21, TINT, TAG_INK))
    for i, t0 in enumerate(CHAIN_IN):                       # each new bubble pays: three coins to the pill
        y = ys[4 + 2 * i] + 34
        for j in range(3):
            fly_coin(c, t, t0 + 0.10 + 0.07 * j, (700 - j * 60, min(max(y, 80), 690)), (640, 27), 0.40, 14, lift=50)
    frac = roll_between(t, CHAIN_IN, [0.42, 0.30, 0.19, 0.10, 0.03])
    text(c, "Limit", 40, 738, "uisb", 24, GREY)
    seg_bar(c, 112, 720, 590, 22, frac, 20, lim_rgb(frac), gap=3, r=3)
    right_text(c, f"{int(round(frac * 100))}%", 806, 738, "xb", 25, lim_rgb(frac))
    composer(c, t, 762, 124)


# ---------------------------------------------------------------- white: the big pencil
def draw_white(c, t, seg):
    c.clear(col(CHAPTER_BG))
    x = 540 - tw("Eng zoʻr", "bold", 88) / 2
    for wd, t0 in zip(["Eng", "zoʻr"], CH_HEAD):
        if t >= t0:
            s, a = pop_k(t, t0, 0.20, 0.7)
            ww = tw(wd, "bold", 88)
            scaled(c, x + ww / 2, 440, s, a, lambda x=x, wd=wd: text(c, wd, x, 470, "bold", 88, INK))
        x += tw(wd + " ", "bold", 88)
    accent_box(c, "yechim", 540, 498, 96, t, CH_BOX_GROW, CH_BOX_TEXT)
    if t >= PEN_POP:
        s, a = pop_k(t, PEN_POP, 0.34, 0.2, 2.6)
        rot = 14 * math.sin((t - PEN_POP) * 8) * math.exp(-(t - PEN_POP) * 2.5)
        cy = 840 + 6 * math.sin((t - PEN_POP) * 3.2)

        def _p():
            c.save()
            c.translate(540, cy)
            c.rotate(rot)
            c.drawCircle(0, 10, 150, blur_paint((0, 0, 0), 0.22, 22))
            c.drawCircle(0, 0, 150, blur_paint(ACCENT, 0.45, 26, skia.kOuter_BlurStyle))
            c.drawCircle(0, 0, 150, paint(ACCENT))
            pencil(c, 0, 0, 150, WHITE, w=11)
            c.restore()
        scaled(c, 540, cy, s, a, _p)
        tt = fade(t, PEN_POP + 0.22, 0.14)
        tw_ = tw("Edit", "uisb", 34) + 44
        c.drawRRect(rrect(540 - tw_ / 2, 1018, tw_, 60, 14), paint(INK, tt))
        ctext(c, "Edit", 540, 1060, "uisb", 34, WHITE, tt)
    draw_captions(c, t, seg)


# ---------------------------------------------------------------- takes H, J + split I: Edit, and the pile goes away
EDIT_H = 790.0
U_Y = 84.0
BUB_SIZE = 28
ORIG = "Tugmani koʻk qil"
NEW_TEXT = "Tugmani koʻk qil, matni oʻzgarmasin"
EBOX_H = 166.0
PILE = [CORR, "Yoʻq, men uni qil demadim, buni qil.", "Bu men xohlagan narsa emas.", "Boshqa fayl ishlat.",
        "Menga bu faylni oʻzgartir."]
PILE_Y0, PILE_STEP = 224.0, 60.0
PREV_Y0 = 612.0


def bub_rect(s):
    w = bubble_w(s, BUB_SIZE)
    return (806 - w, U_Y, w, BUB_SIZE * 2.45)


ICON_Y = U_Y + BUB_SIZE * 2.45 + 30
COPY_X, PEN_X = 726.0, 778.0
EBOX = (40.0, U_Y, 766.0, EBOX_H)
SAVE_R = (690.0, U_Y + 104, 100.0, 46.0)
CANCEL_R = (572.0, U_Y + 104, 108.0, 46.0)


def edit_phase(t):
    if t < OPEN[0]:
        return 0
    if t < CLOSE[0]:
        return 1
    return 2


def edit_content(c, t):
    ph = edit_phase(t)
    old_r, new_r = bub_rect(ORIG), bub_rect(NEW_TEXT)
    if ph == 0:
        rect, k_box = old_r, 0.0
    elif ph == 1:
        k_box = ease_in_out_cubic(prog(t, OPEN))
        rect = tuple(lerp(a, b, k_box) for a, b in zip(old_r, EBOX))
    else:
        k_box = 1 - ease_in_out_cubic(prog(t, CLOSE))
        rect = tuple(lerp(a, b, k_box) for a, b in zip(new_r, EBOX))
    x, y, w, h = rect
    # the pile of corrections under it: dimmed, pushed down by the open box, flying off after Save
    shift = (EBOX_H - old_r[3]) * k_box
    for i, s in enumerate(PILE):
        py = PILE_Y0 + i * PILE_STEP + shift
        kf = ease_in_cubic(prog(t, (COLLAPSE[0] + 0.05 * i, COLLAPSE[0] + 0.05 * i + 0.22)))
        if kf >= 1:
            continue
        a = (0.62 if t < CLICK1 else 0.45) * (1 - kf)
        bubble(c, s, py, right=806 + 700 * kf, size=21, a=a)
        bw = bubble_w(s, 21)
        x_badge(c, 1.0, 0.0, 806 - bw - 22 + 700 * kf, py + 26, 11)
    # the result preview: green "Send" ✗ -> blue "Yuborish" ✓
    ok = t >= FIX_OK
    PREV_Y = lerp(PREV_Y0, 300.0, ease_in_out_cubic(prog(t, (COLLAPSE[1] - 0.12, COLLAPSE[1] + 0.20))))
    c.drawRect(skia.Rect.MakeXYWH(40, PREV_Y - 24, 766, 1.4), paint(HAIR))
    text(c, "Natija", 40, PREV_Y + 26, "uisb", 22, GREY)
    kb = fade(t, FIX_OK, 0.16)
    sb = 1 + bump(t, FIX_OK, 0.10, 0.24)
    scaled(c, 286, PREV_Y + 88, sb, 1.0,
           lambda: mini_button(c, 150, PREV_Y + 52, 0.9, lerp_rgb(BTN_GREEN, BTN_BLUE, kb), "Yuborish" if ok else "Send",
                               bad=not ok, good=ok))
    if ok:
        s, a = pop_k(t, FIX_OK + 0.08, 0.24, 0.5)
        scaled(c, 560, PREV_Y + 92, s, a, lambda: pill(c, 470, PREV_Y + 70, "Toʻgʻri", "uisb", 23, (225, 244, 230),
                                                       GREEN_DK, icon="check"))
    # the message / edit box
    hl = fade(t, BUB_HL, 0.14) * (1 - k_box) if ph == 0 else 0.0
    rr = rrect(x, y, w, h, lerp(BUB_SIZE * 0.9, 20, k_box))
    c.drawRRect(rr, paint(lerp_rgb(lerp_rgb(CREAM_2, TINT, hl), WHITE, k_box)))
    if k_box > 0 or hl > 0:
        c.drawRRect(rr, stroke(ACCENT, 2.6, max(k_box, hl)))
    if ph == 0:
        text(c, ORIG, x + 24, y + BUB_SIZE * 1.62, "ui", BUB_SIZE, INK)
    elif ph == 1:
        tx = lerp(old_r[0] + 24, 68, k_box)
        base = lerp(old_r[1] + BUB_SIZE * 1.62, U_Y + 52, k_box)
        c.save()
        c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        if t < DEL_OLD:
            if t >= SEL_OLD[0]:
                sweep_hl(c, tx - 4, base - 32, tw(ORIG, "ui", BUB_SIZE) + 8, 42, t, SEL_OLD)
            text(c, ORIG, tx, base, "ui", BUB_SIZE, INK)
        else:
            s, typing = typed(NEW_TEXT, t, NEW_TYPE)
            if s:
                text(c, s, tx, base, "ui", BUB_SIZE, INK)
            caret(c, tx + tw(s, "ui", BUB_SIZE) - 2, base, BUB_SIZE, t, INK, on=typing)
        a_btn = smooth(prog(t, (OPEN[0] + 0.12, OPEN[1])))
        for (bx, by, bw, bh), lab, dark in ((CANCEL_R, "Cancel", False), (SAVE_R, "Save", True)):
            sk = 1 - bump(t, CLICK2, 0.10, 0.2) if dark else 1.0

            def _b(bx=bx, by=by, bw=bw, bh=bh, lab=lab, dark=dark):
                c.drawRRect(rrect(bx, by, bw, bh, 12), paint(INK if dark else WHITE, a_btn))
                if not dark:
                    c.drawRRect(rrect(bx, by, bw, bh, 12), stroke(HAIR, 1.6, a_btn))
                ctext(c, lab, bx + bw / 2, by + bh / 2 + 8, "uisb", 22, WHITE if dark else INK, a_btn)
            scaled(c, bx + bw / 2, by + bh / 2, sk, 1.0, _b)
        c.restore()
    else:
        text(c, NEW_TEXT, lerp(new_r[0] + 24, 68, k_box), lerp(new_r[1] + BUB_SIZE * 1.62, U_Y + 52, k_box), "ui",
             BUB_SIZE, INK)
        if t >= CLOSE[0] + 0.1:
            right_text(c, "‹ 2 / 2 ›", 806, new_r[1] + new_r[3] + 38, "uim", 23, GREY, fade(t, CLOSE[0] + 0.1, 0.14))
    if ph == 0 and t >= CUR_IN[1] - 0.1:
        a = fade(t, CUR_IN[1] - 0.1, 0.12)
        copy_icon(c, COPY_X, ICON_Y, 26, GREY, a)
        pk = 1 + bump(t, PEN_PULSE, 0.45, 0.3) - bump(t, CLICK1, 0.14, 0.18)
        on = t >= EDIT_RING
        if on:
            c.drawRRect(rrect(PEN_X - 23, ICON_Y - 23, 46, 46, 10), paint(TINT, a))
        scaled(c, PEN_X, ICON_Y, pk, a, lambda: pencil(c, PEN_X, ICON_Y, 27, ACCENT if on else GREY))
        ring(c, t, EDIT_RING, (PEN_X - 23, ICON_Y - 23, 46, 46), ACCENT, 12)
        if on:
            ta = fade(t, EDIT_RING + 0.04, 0.12)
            tw_ = tw("Edit", "uisb", 22) + 28
            c.drawRRect(rrect(PEN_X - tw_ / 2, ICON_Y + 34, tw_, 40, 9), paint(INK, ta))
            ctext(c, "Edit", PEN_X, ICON_Y + 61, "uisb", 22, WHITE, ta)
    edit_cursor(c, t)


def edit_cursor(c, t):
    if t < CUR_IN[0] or t > CLOSE[1] + 0.25:
        return
    p_in, p_bub = (900.0, 620.0), (600.0, U_Y + 40)
    p_pen = (PEN_X + 2, ICON_Y + 4)
    p_save = (SAVE_R[0] + 56, SAVE_R[1] + 26)
    p_rest = (640.0, U_Y + EBOX_H + 40)
    if t < CUR_PEN[0]:
        p = bezier(p_in, (720, 380), p_bub, ease_in_out_cubic(prog(t, CUR_IN)))
    elif t < CUR_SAVE[0]:
        k = ease_in_out_cubic(prog(t, CUR_PEN))
        p = (lerp(p_bub[0], p_pen[0], k), lerp(p_bub[1], p_pen[1], k))
        if t >= OPEN[0]:
            k2 = ease_in_out_cubic(prog(t, OPEN))
            p = (lerp(p_pen[0], p_rest[0], k2), lerp(p_pen[1], p_rest[1], k2))
    else:
        k = ease_in_out_cubic(prog(t, CUR_SAVE))
        p = (lerp(p_rest[0], p_save[0], k), lerp(p_rest[1], p_save[1], k))
    a = fade(t, CUR_IN[0], 0.12) * (1 - smooth(prog(t, (CLOSE[1], CLOSE[1] + 0.25))))
    press = 1 - bump(t, CLICK1, 0.14, 0.18) - bump(t, CLICK2, 0.14, 0.18)
    for tc in (CLICK1, CLICK2):
        if tc <= t < tc + 0.34:
            u = (t - tc) / 0.34
            c.drawCircle(p[0], p[1], 12 + 34 * ease_out_cubic(u), stroke(ACCENT, 3.0, 1 - u))
    draw_cursor(c, p[0], p[1], 0.82 * press, a)


def card_edit(c, t):
    card_frame(c, 846, EDIT_H, t, fill=CREAM, title="claude.ai")
    n = roll_between(t, [TOKEN_DROP[0]], [21400, 3200], TOKEN_DROP[1] - TOKEN_DROP[0])
    token_pill(c, n, rgb=GREEN_DK if t >= TOKEN_DROP[0] else RED)
    edit_content(c, t)


EZ_H = 470.0


def card_editZ(c, t):
    """split I: the same card, zoomed in on the message and its pencil"""
    card_frame(c, 846, EZ_H, t, fill=CREAM, title="claude.ai")
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(0, 56, 846, EZ_H))
    z = 1.32
    c.translate(423, 250)
    c.scale(z, z)
    c.translate(-600, -(U_Y + 96))
    edit_content(c, t)
    c.restore()


# ---------------------------------------------------------------- split K / take L: new messages vs Edit
CMP_H = 640.0
LCOL, RCOL, COLW = 30.0, 433.0, 383.0
L_BUBS = ["Yoʻq, koʻk qil", "Bu emas", "Boshqa fayl ishlat", "Bu faylni oʻzgartir", "Yana qayta qil"]
R_TEXT = ("Tugmani koʻk qil", "Koʻk qil, matni qolsin")


def card_cmp(c, t):
    card_frame(c, 846, CMP_H, t, fill=CREAM, chrome=False)
    for x in (LCOL, RCOL):
        c.drawRRect(rrect(x, 92, COLW, 382, 20), paint((244, 241, 234)))
    text(c, "Yangi xabarlar", LCOL + 6, 66, "uisb", 28, INK)
    pencil(c, RCOL + 20, 56, 26, ACCENT)
    text(c, "Edit", RCOL + 44, 66, "uisb", 28, INK)
    landed_l = 0
    for i, msg in enumerate(L_BUBS):
        if t >= L_STACK[i]:
            s, a = pop_k(t, L_STACK[i], 0.22, 0.6)
            y = 106 + i * 72
            bw = tw(msg, "ui", 24) + 40

            def _bb(y=y, bw=bw, msg=msg):
                c.drawRRect(rrect(LCOL + COLW - 18 - bw, y, bw, 58, 20), paint(CREAM_2))
                text(c, msg, LCOL + COLW - 18 - bw + 20, y + 38, "ui", 24, INK)
            scaled(c, LCOL + COLW - 18 - bw / 2, y + 29, s, a, _bb)
            for j in range(2):
                if fly_coin(c, t, L_STACK[i] + 0.06 + 0.06 * j, (LCOL + COLW - 30 - bw, y + 30), (LCOL + 120, 520),
                            0.36, 13, lift=40):
                    landed_l += 1
    if t >= L_STACK[0]:
        text(c, f"{fmt_n(21400 * landed_l / 10)} token", LCOL + 4, 524, "xb", 32, RED)
        c.drawRRect(rrect(LCOL, 548, COLW, 24, 12), paint(LIGHT_GREY))
        c.drawRRect(rrect(LCOL, 548, max(24, COLW * landed_l / 10), 24, 12), paint(RED))
    x_badge(c, t, L_X, LCOL + COLW - 24, 56, 18)
    if t >= L_X + 0.12:
        c.drawRRect(rrect(LCOL - 4, 88, COLW + 8, 500, 22), paint(CREAM, 0.45 * fade(t, L_X + 0.12, 0.2)))
    if t < R_BUB:
        dashed_slot(c, RCOL + 24, 108, COLW - 48, 62, 20)
        ctext(c, "?", RCOL + COLW / 2, 151, "xb", 34, (200, 194, 183))
    else:
        s, a = pop_k(t, R_BUB, 0.24, 0.6)
        msg = R_TEXT[1] if t >= R_PEN + 0.12 else R_TEXT[0]
        bw = tw(R_TEXT[1], "ui", 24) + 40

        def _rb():
            flash = bump(t, R_PEN, 1.0, 0.3)
            c.drawRRect(rrect(RCOL + COLW - 18 - bw, 106, bw, 58, 20), paint(lerp_rgb(CREAM_2, TINT, flash)))
            text(c, msg, RCOL + COLW - 18 - bw + 20, 144, "ui", 24, INK)
        scaled(c, RCOL + COLW - 18 - bw / 2, 135, s, a, _rb)
        pk = 1 + bump(t, R_PEN, 0.45, 0.3)
        px = RCOL + COLW - 18 - bw - 30
        scaled(c, px, 135, pk, a, lambda: pencil(c, px, 135, 24, ACCENT))
        if t >= R_PAGER:
            right_text(c, "‹ 2 / 2 ›", RCOL + COLW - 22, 202, "uim", 22, GREY, fade(t, R_PAGER, 0.12))
    if t >= R_BAR[0]:
        k = ease_out_cubic(prog(t, R_BAR))
        text(c, f"{fmt_n(3200 * k)} token", RCOL + 4, 524, "xb", 32, GREEN_DK)
        c.drawRRect(rrect(RCOL, 548, COLW, 24, 12), paint(LIGHT_GREY))
        c.drawRRect(rrect(RCOL, 548, max(24, COLW * 0.15 * k), 24, 12), paint(GREEN_DK))
        fly_coin(c, t, R_BAR[0] - 0.3, (RCOL + 120, 140), (RCOL + 100, 520), 0.34, 13, lift=40)
    check_badge(c, t, R_OK, RCOL + COLW - 24, 56, 18, GREEN_DK)
    stamp(c, t, MINUS85, RCOL + COLW / 2 + 6, 330, "−85% token", icon="check", rgb=GREEN_DK, fill=(232, 246, 236),
          size=36)


# ---------------------------------------------------------------- end: the limit refills, the series strip
END_H = 648.0
TILE_S = 84.0
TILE_GAP = (766 - 8 * TILE_S) / 7


def card_end(c, t):
    card_frame(c, 846, END_H, t, fill=CREAM, chrome=False)
    frac = lerp(0.04, 0.78, ease_out_cubic(prog(t, REFILL)))
    draw_limit(c, t, frac)
    for i, t0 in enumerate(COINS_IN):
        fly_coin(c, t, t0, (880 - 20 * i, -60), (60 + 40 * i + 90, 294), 0.42, 14, lift=30)
    stamp(c, t, TEJALDI, 626, 190, "Tejaldi", icon="check", rgb=GREEN_DK, fill=(232, 246, 236), size=34)
    c.drawRect(skia.Rect.MakeXYWH(40, 412, 766, 1.4), paint(HAIR))
    text(c, "8 ta lifehack", 40, 462, "uisb", 25, INK)
    right_text(c, "1 / 8", 806, 462, "uim", 23, GREY)
    for i in range(8):
        if t < TILES[i]:
            continue
        x = 40 + i * (TILE_S + TILE_GAP)
        y = 484.0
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
    check_badge(c, t, TILE1_OK, 40 + TILE_S - 6, 490, 15, GREEN_DK)
    if t >= NEXT_T:
        text(c, "Keyingisi: Yangi chat →", 40, 620, "uisb", 26, ACCENT, fade(t, NEXT_T, 0.14))


CARD_H = {"thread": THB_H, "compA": COMP_H, "compE": COMP_H, "lim": LIM_H, "result": RES_H, "chain": CHAIN_H,
          "edit": EDIT_H, "editZ": EZ_H, "cmp": CMP_H, "end": END_H}
CARD_FN = {"thread": card_threadB, "compA": card_compA, "compE": card_compE, "lim": card_limC, "result": card_result,
           "chain": card_chain, "edit": card_edit, "editZ": card_editZ, "cmp": card_cmp, "end": card_end}
SPLIT_CARD = {"spA": "compA", "spC": "lim", "spD": "result", "spI": "editZ", "spK": "cmp", "end": "end"}
TAKE_CARD = {"tkB": "thread", "tkE": "compE", "tkF": "chain", "tkH": "edit", "tkJ": "edit", "tkL": "cmp"}
CARD_PUNCH = {"compA": [SEND_A], "lim": [LIM_RING] + BITES, "result": ERR_D, "compE": [SEND_E], "chain": CHAIN_IN,
              "edit": [EDIT_RING, CLICK2, FIX_OK], "editZ": [PEN_PULSE, CLICK1], "cmp": [L_X, R_OK, MINUS85],
              "end": [TEJALDI], "thread": []}
CARD_SHAKE = {"lim": BITES, "result": ERR_D, "cmp": [L_X]}


# ================================================================ full shots: captions and slams at his shoulders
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


# ================================================================ the CTA (silent)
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


# ================================================================ captions (layout)
CAP_SIZE = 74.0


def caption_style(seg):
    lay = seg[2]
    if lay == "split":
        return CAP_SPLIT, INK, 0.0, False
    if lay == "white":
        return 1190.0, INK, 0.0, False
    if lay == "take":
        bh = CARD_H[TAKE_CARD[seg[3]]]
        return TAKE_CY + bh * TAKE_W / 846.0 / 2 + 96, WHITE, 0.45, True
    return full_cap_y(seg), WHITE, 0.65, True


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
    sc_p = punch(t, CARD_PUNCH.get(key, []), 0.025)
    dx = shake(t, CARD_SHAKE.get(key, []))
    if seg[3] == "tkF" and t < PUSH_EF[1]:                  # push from the correction to his four lines
        k = ease_in_out_cubic(prog(t, PUSH_EF))
        pbox, _ = take_box("compE")
        place(lc, box, bh, lambda cc: fn(cc, t))           # the backdrop comes from the incoming card, unshifted
        backdrop(c, layer.makeImageSnapshot(), (box[0], box[1], box[2], hh))
        c.saveLayer(None, None)
        place(c, pbox, COMP_H, lambda cc: card_compE(cc, t), dx=-k * (W + 60))
        place(c, box, bh, lambda cc: fn(cc, t), dx=(1 - k) * (W + 60))
        c.restore()
    else:
        a, sc = card_in(t, seg[0]) if seg[3] not in ("tkF",) else (1.0, 1.0)
        drift = 1 + 0.03 * smooth(prog(t, (seg[0], seg[1])))
        place(lc, box, bh, lambda cc: fn(cc, t), a=a, scale=sc * sc_p * drift, dx=dx)
        img = layer.makeImageSnapshot()
        if a < 0.999:                                       # the backdrop always comes from the finished card
            full_l = skia.Surface(W, H)
            place(full_l.getCanvas(), box, bh, lambda cc: fn(cc, t), scale=sc_p * drift, dx=dx)
            backdrop(c, full_l.makeImageSnapshot(), (box[0], box[1], box[2], hh))
        else:
            backdrop(c, img, (box[0], box[1], box[2], hh))
        c.drawImage(img, 0, 0)
    draw_captions(c, t, seg)


def draw_full_scene(c, t, seg, vid, fi):
    draw_full(c, vid, fi)
    draw_captions(c, t, seg)
    if seg[3] == "f1":
        draw_slam(c, t, seg, "gap promptda", PROMPTDA, "EMAS", EMAS)
    else:
        draw_slam(c, t, seg, "eng katta", ENG, "XATO", XATO)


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
    elif lay == "cta":
        draw_cta(c, t)
    else:
        draw_full_scene(c, t, seg, vid, fi)
    return out


# sounds that follow his own words (take F): a tick as each bubble lands
SFX += [(t0 + 0.02, "tick", -30, 0.3) for t0 in CHAIN_IN[1:]]
SFX.sort()


# ---------------------------------------------------------------- motion blur windows
def _pop(t0, n=5, d=0.26):
    return (t0, t0 + d, n)


MOVES = [(*HOOK_PUSH, 12), (*PUSH_EF, 12), (*ZOOM_B, 8), (SEND_A, SEND_A + 0.30, 6), (SEND_E, SEND_E + 0.30, 6),
         (*COLLAPSE, 6), (*CUR_IN, 6), (*CUR_PEN, 6), (*CUR_SAVE, 6), (*OPEN, 6), (*CLOSE, 6),
         _pop(QIMMAT, 5, 0.26), _pop(EMAS - 0.02, 4, 0.14), _pop(XATO - 0.02, 4, 0.14), _pop(LIM_OUT, 5, 0.2),
         _pop(PREVIEW_D, 4, 0.26), _pop(PLUS_E, 4, 0.24), _pop(PEN_POP, 6, 0.34), _pop(R_BUB, 4, 0.24),
         _pop(MINUS85, 5, 0.2), _pop(TEJALDI, 5, 0.2), _pop(YT_POP, 6, 0.36), _pop(PLUS_POP, 5, 0.30),
         _pop(FIX_OK, 4, 0.24)] + \
        [_pop(x, 3, 0.18) for x in MSG_T] + [(x, x + 0.17, 3) for x in COINS11 + [COIN1]] + \
        [_pop(x, 4, 0.22) for x in TILES + L_STACK] + [(x, x + 0.22, 4) for x in CHAIN_IN] + \
        [(b, b + 0.30, 5) for b in BITES + ERR_D]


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
