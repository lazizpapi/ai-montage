"""reel7 montage (sources/REELS/03.11/4.mp4, 38.81 s, 2160x3840 -> 1080x1920, 29.97 fps): "a mentor skill for Claude".

"Endi siz ishlatayotgan sunʼiy intellekt Alex Hormozi, Alisher Isayev, Davron Turdiyev yoki boshqa mentorlar kabi
 savollaringizga javob va maslahatlar bera oladi. U qanaqa boʻladi? Siz Claudega oʻtib, … mentorni nomini slash
 komandasi bilan yozasiz va … savolni berasiz. Shu orqali siz oʻsha odamdan javoblar va maslahatlar olsangiz boʻladi.
 Bu skillni yaratish juda ham oson. … kitoblarini, audiolarini yoki podkastlarini tekst formatga oʻtkazib olasiz va
 mana shu men tayyorlab qoʻygan prompt bilan Claudega berasiz, boʻldi. Claude sizga avtomatik tarzda oʻsha odamni
 skillini yaratib beradi. Xuddi oʻsha promptni olish uchun kommentga mentor soʻzini yozib qoldiring va men sizga
 promptni tashlab beraman."

Seventh reel in the REELS style, a self-contained copy of reel3's kit (helpers, card frame, window + head pop-out,
backdrop, captions, wizard spark, io). Accent = Claude orange. One mentor tile (the user's cut-out photo standing in a
warm tile with the head over its top edge, serif name, orange /command) runs through the reel: the hook's row, the
claude.ai skills menu, the finished skill. Two Claude critters flank the hook title (reference 7). The photos and
books are the user's (creatives/mentors/, prepared by prep.py mentors); the prompt text is a stand-in (the user has
none yet), blurred after two lines.

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4 [f0 f1]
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
SRC = f"{ROOT}/sources/REELS/03.11/4.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1080, 1920
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 1163
END = NFRAMES / FPS


def cut(t_word):
    """layout cuts land 2 frames before the clause's first word"""
    return round((t_word - 2 / FPS) * FPS) / FPS


def uz(s):
    """Gemini writes the Uzbek apostrophes as '; on screen: oʻ gʻ (U+02BB), everything else ʼ (U+02BC)"""
    return re.sub(r"([oOgG])'", "\\1ʻ", s).replace("'", "ʼ")


# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
C_Q = cut(8.24)          # "U qanaqa boʻladi?"     his full shot + an orange ?
C_TK1 = cut(9.14)        # "Siz Claudega oʻtib"    takeover: claude.ai opens out of the spark; slash menu; question
C_SP1 = cut(15.30)       # "Shu orqali"            split: Hormozi's answer + three tips
C_OSON = cut(19.02)      # "Bu skillni"            his full shot: "juda ham OSON"
C_TK2 = cut(20.70)       # "Siz oʻzingiz"          takeover: books / audio / podcast -> .txt
C_SP2 = cut(26.74)       # "va mana shu"           split: his prompt + the files go into Claude
C_TK3 = cut(30.32)       # "Claude sizga"          takeover: SKILL.md writes itself -> the /hormozi tile
C_CTA = cut(34.10)       # "Xuddi oʻsha"           his full shot: kommentga MENTOR, comment -> DM

SEGS = [(0.0, C_Q, "split", "hook"), (C_Q, C_TK1, "full", "q"), (C_TK1, C_SP1, "take", "tk1"),
        (C_SP1, C_OSON, "split", "sp1"), (C_OSON, C_TK2, "full", "oson"), (C_TK2, C_SP2, "take", "tk2"),
        (C_SP2, C_TK3, "split", "sp2"), (C_TK3, C_CTA, "take", "tk3"), (C_CTA, END + 1, "full", "cta")]

# hook: Endi 0.10 · siz 0.30 · ishlatayotgan 0.46 · sunʼiy 1.00 · intellekt 1.22 · Alex 1.82 · Hormozi 2.12 ·
#   Alisher 2.74 · Isayev 3.08 · Davron 3.54 · Turdiyev 3.88 · yoki 4.30 · boshqa 4.56 · mentorlar 4.90 · kabi 5.32 ·
#   savollaringizga 5.68 · javob 6.32 · va 6.80 · maslahatlar 7.06 · bera 7.58 · oladi 7.76
TITLE_WORDS = [0.03, 0.10]
BOX_GROW = (0.12, 0.29)
BOX_TEXT = (0.27, 0.45)
CRIT_IN = [0.46, 0.58]                   # the laptop critter and the wizard pop in beside the box
HOOK_IN = 0.08                           # the mentors card fades in under the title
TILES = [1.80, 2.72, 3.52]               # each mentor's tile pops on his first name
MORE_SPARK = (4.40, 4.56)                # "boshqa": the wizard zaps the header...
MORE = 4.56                              # ...and ghost avatars + "+ boshqalar" pop in
GHOSTS = [MORE + 0.05 * i for i in range(4)]
HOOK_PUSH = (5.38, 5.70)                 # "kabi": push to the group chat
ASK0 = (5.72, 6.08)                      # "savollaringizga": the question types
REPLIES = [6.30, 6.78, 7.04]             # "javob", "va", "maslahatlar": each mentor replies (dots first)
# full: U 8.24 · qanaqa 8.34 · boʻladi 8.68
QMARK = 8.32
# take 1: Siz 9.14 · Claudega 9.38 · oʻtib 9.86 · oʻzingiz 10.32 · xohlagan 10.58 · mentorni 11.00 · nomini 11.48 ·
#   slash 11.98 · komandasi 12.34 · bilan 12.70 · yozasiz 12.90 · va 13.52 · oʻzingizda 13.80 · boʻlgan 14.12 ·
#   savolni 14.40 · berasiz 14.74
SPARK_IN = (9.36, 9.64)                  # "Claudega": the Claude spark spins in big
APP_OPEN = (9.84, 10.16)                 # "oʻtib": claude.ai opens out of it
CHIPS = [10.98, 11.06, 11.14]            # "mentorni": the three mentors as suggestion chips under the composer
KEY = 11.96                              # "slash": the / keycap pops and presses
SLASH = 12.04                            # "/" lands in the composer, the skills menu opens
MENU_OPEN = (12.04, 12.24)
HOVER = 12.32                            # "komandasi": the highlight lands on /hormozi
CMD_TYPE = (12.88, 13.20)                # "yozasiz": "/hormozi" completes, the other rows dim
CMD_CHIP = 13.30                         # the menu shuts; /hormozi becomes an orange chip
Q_TYPE = (13.78, 14.56)                  # "oʻzingizda boʻlgan savolni": the question types
SEND1 = 14.76                            # "berasiz"
# split 1: Shu 15.30 · orqali 15.48 · siz 15.88 · oʻsha 16.12 · odamdan 16.40 · javoblar 17.00 · va 17.60 ·
#   maslahatlar 17.76 · olsangiz 18.26 · boʻladi 18.54
WHO = 16.38                              # "odamdan": a ring round his avatar
ANS = (16.98, 17.50)                     # "javoblar": the answer streams in
TIPS = [17.74, 17.88, 18.02]             # "maslahatlar": three tips
TIP_OK = [17.86, 18.00, 18.14]
STYLE_PILL = 18.24                       # "olsangiz": "Alex Hormozi uslubida"
# full: Bu 19.02 · skillni 19.14 · yaratish 19.46 · juda 19.86 · ham 20.08 · oson 20.26
# take 2: Siz 20.70 · oʻzingiz 21.02 · xohlagan 21.28 · mentorni 21.70 · kitoblarini 22.46 · audiolarini 23.34 ·
#   yoki 23.94 · podkastlarini 24.14 · tekst 25.10 · formatga 25.32 · oʻtkazib 25.70 · olasiz 26.02
DROPS = [22.44, 23.32, 24.12]            # the books, the audio, the podcast drop into their slots
SCAN2 = (25.08, 25.66)                   # "tekst formatga": a scan line turns each source into a .txt page
COUNT = (25.68, 26.40)                   # "oʻtkazib olasiz": the word counter rolls
# split 2: va 26.74 · mana 26.92 · shu 27.16 · men 27.32 · tayyorlab 27.50 · qoʻygan 27.82 · prompt 28.12 ·
#   bilan 28.44 · Claudega 28.90 · berasiz 29.32 · boʻldi 29.74
DOC_IN = (26.90, 27.20)                  # "mana shu": his prompt slides up
DOC_RING = 27.48                         # "tayyorlab"
INTO = (28.88, 29.20)                    # "Claudega": the prompt flies into the composer as a file chip
TXT_CHIPS = [29.06, 29.14, 29.22]        # ...and the three .txt files join it
SEND2 = 29.34                            # "berasiz"
DONE = 29.72                             # "boʻldi"
# take 3: Claude 30.32 · sizga 30.60 · avtomatik 30.90 · tarzda 31.42 · oʻsha 31.84 · odamni 32.12 · skillini 32.65 ·
#   yaratib 33.19 · beradi 33.55
BUILD = (30.88, 32.56)                   # "avtomatik tarzda": SKILL.md types, the bar fills
FOLD = (32.62, 32.94)                    # "skillini": the file folds into the /hormozi tile
READY = 33.17                            # "yaratib beradi": "Skill tayyor"
# CTA: Xuddi 34.10 · oʻsha 34.33 · promptni 34.55 · olish 34.88 · uchun 35.09 · kommentga 35.37 · mentor 35.84 ·
#   soʻzini 36.20 · yozib 36.51 · qoldiring 36.73 · va 37.10 · men 37.23 · sizga 37.41 · promptni 37.66 ·
#   tashlab 38.05 · beraman 38.37
KOMMENT = 35.35
MENTOR = 35.82
CMT_IN = (36.18, 36.48)                  # "soʻzini": an Instagram comment bar drops in on top
CMT_TYPE = (36.50, 36.84)                # "yozib qoldiring": "mentor" types
CMT_SEND = 36.92
CMT_OUT = (37.04, 37.24)                 # it leaves upward...
DM_IN = (37.21, 37.55)                   # "men sizga": ...and his DM drops in
DM_LINK = (37.64, 37.98)                 # "promptni": the file name gets swept

# sounds: (time, kind, peak dB, pan); the voice peaks at about -1.5 dB. Dense like the reference (reels only).
SFX = [  # 43 in 39 s (reel3: 46 in 46 s)
    (0.02, "whoosh", -27, 0.0), (CRIT_IN[0] + 0.12, "pop", -30, -0.3),
    (TILES[0], "pop", -28, -0.3), (TILES[1], "pop", -28, 0.0), (TILES[2], "pop", -28, 0.3),
    (MORE_SPARK[0], "sweep", -30, 0.4),
    (HOOK_PUSH[0], "whoosh", -28, 0.0), (ASK0[0], "typing", -31, 0.2), (REPLIES[0], "pop", -30, -0.2),
    (REPLIES[2], "pop", -30, -0.2),
    (C_Q, "whoosh", -27, 0.0), (QMARK, "pop", -28, 0.4),
    (C_TK1, "whoosh", -27, 0.0), (SPARK_IN[0], "pop", -27, 0.0), (CHIPS[0], "ticks", -31, 0.0),
    (KEY + 0.04, "click", -25, 0.3), (CMD_CHIP + 0.20, "tick", -30, 0.0), (Q_TYPE[0], "typing", -31, 0.0),
    (SEND1, "click", -25, 0.3),
    (C_SP1, "whoosh", -27, 0.0), (ANS[0], "typing", -31, 0.0), (TIP_OK[0], "ticks", -31, 0.0),
    (STYLE_PILL, "ding", -29, 0.0),
    (C_OSON, "whoosh", -27, 0.0), (20.26, "pop", -27, 0.0),
    (C_TK2, "whoosh", -27, 0.0), (DROPS[0] + 0.22, "thump", -27, -0.3), (DROPS[1] + 0.22, "pop", -28, 0.0),
    (DROPS[2] + 0.22, "pop", -28, 0.3), (SCAN2[0], "sweep", -30, 0.0), (COUNT[1], "ding", -29, 0.0),
    (C_SP2, "whoosh", -27, 0.0), (INTO[0], "whoosh", -29, 0.0), (SEND2, "click", -25, 0.3), (DONE, "ding", -28, 0.0),
    (C_TK3, "whoosh", -27, 0.0), (BUILD[0], "typing", -31, 0.0), (BUILD[0] + 0.8, "typing", -31, 0.0),
    (READY, "ding", -28, 0.0),
    (C_CTA, "whoosh", -27, 0.0), (MENTOR, "pop", -27, 0.0), (CMT_SEND, "click", -26, 0.0),
    (DM_IN[0], "notify", -27, 0.0)]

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
TILE = (240, 233, 221)            # the mentor tile's warm paper
SKEL = (226, 221, 211)            # skeleton text bars
GREEN = (52, 168, 83)
RED = (224, 62, 52)
IG_BLUE = (0, 149, 246)
YT_RED = (255, 0, 0)
CLAUDE_OR = ACCENT
TERM_BG = (21, 20, 19)
TERM_ROW = (33, 31, 29)
TERM_TXT = (236, 233, 227)
TERM_DIM = (146, 141, 132)
YEL_TOP, YEL = (255, 253, 223), (252, 237, 81)
PIX_YEL = (250, 200, 64)          # the wand's sparkle yellow (sampled from the sprite)

SPLIT_BOX = (117.0, 240.0, 846.0)          # x, top, width (heights come from each card)
HOOK_BOX = (138.0, 480.0, 804.0)           # hook (split): the mentors card under the title, y 480-942
TAKE_CY = 900.0                            # takeover cards are centred on this line; the caption goes under
TAKE_X, TAKE_W = 90.0, 900.0
WIN = (78.0, 1300.0, 924.0)                # the rounded window his footage sits in (runs off the bottom)
WIN_R = 60.0
CAP_SPLIT = 1045.0

S_SPLIT = 1.0                              # his footage 1:1 (standing rule)
RAW_EDGE = 560.0                           # source row on the window's top edge (just above the brows, ~600)
OX_SPLIT = 540 - 593 * S_SPLIT             # reel7 head centre median x 593 (head.json)
OY_SPLIT = WIN[1] - RAW_EDGE * S_SPLIT     # hair top (median row 350) lands at y 1090, under the caption
CAP_FULL = 1000.0                          # captions on his full video: just under the chin (chin ~ 870)

MATTE_ROWS = 720

# per sentence: (n_words, accent word indices[, glitch word indices]); "SPECIAL" words are drawn by their own scene
PHRASE_PLAN = [
    [(2, [], [0]), (1, []), (2, [1]), (2, [1]), (2, [1]), (2, [1]), (3, [2]), (1, []), (1, []), (2, [0]), (1, [0]),
     (2, [])],
    [(3, [1])],
    [(2, [1]), (1, []), (2, []), (2, [0]), (2, [0]), (2, []), (2, []), (2, [1]), (1, [])],
    [(2, []), (2, []), (1, [0]), (2, []), (1, [0]), (2, [])],
    [(3, [1]), ("SPECIAL", 3)],
    [(2, []), (2, [1]), (1, [0]), (1, [0]), (2, [1]), (2, [0]), (2, []), (3, []), (2, []), (2, [1]), (2, [1]),
     (1, []), (1, [0])],
    [(2, [0]), (2, [0]), (2, []), (1, [0]), (2, [])],
    [(3, [2]), (2, []), ("SPECIAL", 11)],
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




# ================================================================ shared card bits (reel3)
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


def ig_glyph(c, cx, cy, s):
    g = skia.GradientShader.MakeLinear([skia.Point(cx - s / 2, cy + s / 2), skia.Point(cx + s / 2, cy - s / 2)],
                                       [col((254, 218, 117)), col((250, 126, 30)), col((214, 41, 118)),
                                        col((150, 47, 191))])
    c.drawRRect(rrect(cx - s / 2, cy - s / 2, s, s, s * 0.28), skia.Paint(AntiAlias=True, Shader=g))
    c.drawRRect(rrect(cx - s * 0.30, cy - s * 0.30, s * 0.6, s * 0.6, s * 0.17), stroke(WHITE, s * 0.075))
    c.drawCircle(cx, cy, s * 0.14, stroke(WHITE, s * 0.075))
    c.drawCircle(cx + s * 0.18, cy - s * 0.18, s * 0.04, paint(WHITE))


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


def lock_icon(c, cx, cy, s, rgb=WHITE, a=1.0):
    c.drawRRect(rrect(cx - s * 0.42, cy - s * 0.10, s * 0.84, s * 0.62, s * 0.12), paint(rgb, a))
    arc = skia.Path()
    arc.addArc(skia.Rect.MakeXYWH(cx - s * 0.27, cy - s * 0.52, s * 0.54, s * 0.66), 180, 180)
    c.drawPath(arc, stroke(rgb, s * 0.13, a))
    c.drawLine(cx - s * 0.27, cy - s * 0.19, cx - s * 0.27, cy - s * 0.08, stroke(rgb, s * 0.13, a))
    c.drawLine(cx + s * 0.27, cy - s * 0.19, cx + s * 0.27, cy - s * 0.08, stroke(rgb, s * 0.13, a))


# ================================================================ the mentors (the user's photos, prep.py mentors)
MENTORS = {"hormozi": ("Alex Hormozi", "/hormozi"), "isaev": ("Alisher Isayev", "/isayev"),
           "turdiyev": ("Davron Turdiyev", "/turdiyev")}
ORDER = ["hormozi", "isaev", "turdiyev"]
# per cut-out: x of the face centre (fraction of the sprite width), and the avatar circle (cx, cy, r as fractions of
# the sprite width / height / width); ZOOM > 1 pushes the photo's straight side edges out of narrow tiles
FACE_X = {"hormozi": 0.50, "isaev": 0.43, "turdiyev": 0.40}
AV = {"hormozi": (0.50, 0.36, 0.30), "isaev": (0.44, 0.31, 0.27), "turdiyev": (0.40, 0.33, 0.25)}
ZOOM = {"hormozi": 1.0, "isaev": 1.14, "turdiyev": 1.0}


def mentor_photo(c, key, x, y, w, h, over=24.0, rise=0.0, a=1.0, r=22.0):
    """the mentor's cut-out standing in the box (x, y, w, h): bottom-aligned, its hair top `over` px above the box
    top (the reel's head pop-out); sides and bottom clipped by the box"""
    img = image("m_" + key)
    s = (h + over) / img.height() * ZOOM[key]
    iw, ih = img.width() * s, img.height() * s
    ix = x + w / 2 - FACE_X[key] * iw
    iy = y + h - ih + rise
    c.save()
    if over > 0:
        c.clipRRect(rrect(x, y - over - 400, w, h + over + 400, r), skia.ClipOp.kIntersect, True)
    else:
        c.clipRRect(rrect(x, y, w, h, r), skia.ClipOp.kIntersect, True)
    c.drawImageRect(img, skia.Rect.MakeXYWH(ix, iy, iw, ih), CUBIC, skia.Paint(Alphaf=a))
    c.restore()


def avatar(c, key, cx, cy, r, a=1.0, bg=TILE):
    img = image("m_" + key)
    fx, fy, fr = AV[key]
    s = r / (fr * img.width())
    iw, ih = img.width() * s, img.height() * s
    c.save()
    c.clipRRect(skia.RRect.MakeOval(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r)), skia.ClipOp.kIntersect, True)
    c.drawCircle(cx, cy, r, paint(bg, a))
    c.drawImageRect(img, skia.Rect.MakeXYWH(cx - fx * iw, cy - fy * ih, iw, ih), CUBIC, skia.Paint(Alphaf=a))
    c.restore()


def silhouette(c, cx, cy, r, a=1.0):
    """a generic person in a grey circle (the 'other mentors')"""
    c.save()
    c.clipRRect(skia.RRect.MakeOval(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r)), skia.ClipOp.kIntersect, True)
    c.drawCircle(cx, cy, r, paint(LIGHT_GREY, a))
    c.drawCircle(cx, cy - r * 0.16, r * 0.36, paint((196, 191, 182), a))
    c.drawOval(skia.Rect.MakeXYWH(cx - r * 0.66, cy + r * 0.32, r * 1.32, r * 1.2), paint((196, 191, 182), a))
    c.restore()


def mentor_tile(c, t, key, x, y, w, h, t_in=None, size=1.0):
    """THE mentor tile: warm paper, the cut-out standing in it with the head over the top edge, serif name, orange
    /command under it"""
    rise = 46 * size * (1 - ease_out_cubic(clamp((t - t_in) / 0.34))) if t_in is not None else 0.0
    c.drawRRect(rrect(x, y, w, h, 22 * size), paint(TILE))
    mentor_photo(c, key, x, y, w, h, over=24 * size, rise=rise, r=22 * size)
    name, cmd = MENTORS[key]
    ctext(c, name, x + w / 2, y + h + 42 * size, "serifD", 29 * size, INK)
    ctext(c, cmd, x + w / 2, y + h + 78 * size, "mono", 23 * size, ACCENT)


def cmd_chip(c, key, x, y, h=46.0, size=25.0, sk=(1.0, 1.0)):
    """the /command as claude.ai shows a chosen skill: orange tint, the mentor's face, orange-brown name"""
    cmd = MENTORS[key][1]
    w = tw(cmd, "uisb", size) + 62
    s, a = sk

    def _d():
        c.drawRRect(rrect(x, y, w, h, 12), paint(TINT))
        avatar(c, key, x + 26, y + h / 2, h * 0.32, bg=(244, 214, 198))
        text(c, cmd, x + 46, y + h / 2 + size * 0.36, "uisb", size, TAG_INK)
    scaled(c, x + w / 2, y + h / 2, s, a, _d)
    return w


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


# ---------------------------------------------------------------- hook: the mentors card -> the group chat
HOOK_H = 486.0
TILE_W, TILE_GAP = 246.0, 24.0
TILE_Y, TILE_PH = 118.0, 244.0
GHOST_LAB = "+ boshqalar"


def tile_x(i):
    return 30 + i * (TILE_W + TILE_GAP)


def ghost_x(j):
    return 816 - tw(GHOST_LAB, "uisb", 24) - 34 - (3 - j) * 30


def card_tiles(c, t):
    card_frame(c, 846, HOOK_H, t, fill=CREAM, chrome=False)
    claude_mark(c, 56, 58, 20)
    text(c, "Claude", 88, 68, "uisb", 26, (70, 66, 60))
    text(c, "· Mentorlar", 88 + tw("Claude ", "uisb", 26), 68, "ui", 26, GREY)
    for i, key in enumerate(ORDER):
        x = tile_x(i)
        if t < TILES[i]:
            dashed_slot(c, x, TILE_Y, TILE_W, TILE_PH)
            continue
        s, a = pop_k(t, TILES[i], 0.26, 0.6)
        scaled(c, x + TILE_W / 2, TILE_Y + TILE_PH / 2, s, a,
               lambda x=x, key=key, i=i: mentor_tile(c, t, key, x, TILE_Y, TILE_W, TILE_PH, TILES[i]))
    if t >= GHOSTS[0]:                      # "boshqa mentorlar": grey avatars + "+ boshqalar" in the header
        for j in range(4):
            if t < GHOSTS[j]:
                continue
            s, a = pop_k(t, GHOSTS[j], 0.22, 0.4)
            gx = ghost_x(j)
            scaled(c, gx, 58, s, a, lambda gx=gx: (c.drawCircle(gx, 58, 23, paint(CREAM)), silhouette(c, gx, 58, 20)))
        text(c, GHOST_LAB, 816 - tw(GHOST_LAB, "uisb", 24), 67, "uisb", 24, GREY, fade(t, GHOSTS[3]))


def ghost_point():
    """frame position of the ghost cluster (the wizard's spark lands there)"""
    s = HOOK_BOX[2] / 846.0
    return HOOK_BOX[0] + (ghost_x(1) + ghost_x(2)) / 2 * s, HOOK_BOX[1] + 58 * s


QUESTION0 = "Biznesimni qanday oʻstiraman?"
REPLY_W = [520.0, 450.0, 580.0]


def card_group(c, t):
    card_frame(c, 846, HOOK_H, t, fill=CREAM, chrome=False)
    for i, key in enumerate(ORDER):
        cx = 58 + i * 34
        c.drawCircle(cx, 58, 25, paint(CREAM))
        avatar(c, key, cx, 58, 22)
    text(c, "Mentorlar guruhi", 58 + 2 * 34 + 42, 67, "uisb", 26, (70, 66, 60))
    right_text(c, "3 ta mentor", 816, 66, "ui", 22, GREY)
    if t >= ASK0[0]:
        s, typing = typed(QUESTION0, t, ASK0)
        user_bubble(c, s, 96)
    for i, key in enumerate(ORDER):
        r0 = REPLIES[i]
        y = 182 + i * 96
        if t < r0 - 0.22:
            continue
        a = fade(t, r0 - 0.22, 0.08)
        avatar(c, key, 66, y + 52, 28, a)
        text(c, MENTORS[key][0], 110, y + 18, "uisb", 20, GREY, a)
        if t < r0:
            c.drawRRect(rrect(104, y + 28, 100, 54, 20), paint(WHITE, a))
            c.drawRRect(rrect(104, y + 28, 100, 54, 20), stroke(HAIR, 1.4, a))
            dots(c, 132, y + 55, t, a)
        else:
            k = ease_out_cubic(clamp((t - r0) / 0.18))
            w = lerp(100, REPLY_W[i], k)
            c.drawRRect(rrect(104, y + 28, w, 64, 20), paint(WHITE))
            c.drawRRect(rrect(104, y + 28, w, 64, 20), stroke(HAIR, 1.4))
            skel(c, 128, y + 46, (w - 50) * 0.92, 11, smooth(k))
            skel(c, 128, y + 66, (w - 50) * 0.58, 11, smooth(k))


# ---------------------------------------------------------------- hook: the two critters beside the accent box
CRIT = [("critter_laptop", 118.0, 1.0), ("critter_wizard", 150.0, -1.0)]   # sprite, height, mirror (the wand -> left)
WAND_TIP = (0.899, 0.354)                 # the star on the wand, as a fraction of the sprite (left->right, top->bottom)


def crit_place(i):
    wbox = tw("mentor", "serif", 96) + 96 * 0.62
    name, h, m = CRIT[i]
    img = image(name)
    w = h * img.width() / img.height()
    feet = 322 + 96 * 1.30 + 2
    x = 540 - wbox / 2 - 26 - w / 2 if i == 0 else 540 + wbox / 2 + 22 + w / 2
    return x, feet, w, h


def crit_pose(t, i):
    """(x, feet_y, sx, sy, rot): pops in from the feet with a squash, then bobs; the wizard flicks its wand"""
    x, feet, w, h = crit_place(i)
    t_in = CRIT_IN[i]
    u = clamp((t - t_in) / 0.26)
    s = max(0.001, ease_out_back(u, 2.2))
    q = bump(t, t_in + 0.26, 1.0, 0.18)
    sx, sy = s * (1 + 0.08 * q), s * (1 - 0.12 * q)
    y = feet - 4 * math.sin((t - t_in) * 4.2 + 1.3 * i) * smooth(u)
    rot = 0.0
    flick = MORE_SPARK[0] - 0.12
    if i == 1 and t >= flick:
        rot = keyframes(t, [(flick, 0.0), (flick + 0.10, -10.0), (MORE_SPARK[0] + 0.02, 8.0),
                            (MORE_SPARK[0] + 0.30, 0.0)])
    return x, y, sx, sy, rot


def draw_critters(c, t):
    for i, (name, h, m) in enumerate(CRIT):
        if t < CRIT_IN[i]:
            continue
        img = image(name)
        w = h * img.width() / img.height()
        x, y, sx, sy, rot = crit_pose(t, i)
        c.save()
        c.translate(x, y)
        c.rotate(rot * m)
        c.scale(sx * m, sy)
        c.drawImageRect(img, skia.Rect.MakeXYWH(-w / 2, -h, w, h), SMP,
                        skia.Paint(ImageFilter=skia.ImageFilters.DropShadow(0, 5, 6, 6, col((0, 0, 0), 0.32))))
        c.restore()


def wand_tip(t):
    name, h, m = CRIT[1]
    img = image(name)
    w = h * img.width() / img.height()
    x, y, sx, sy, rot = crit_pose(t, 1)
    lx, ly = m * w * (WAND_TIP[0] - 0.5) * sx, -h * (1 - WAND_TIP[1]) * sy
    r = math.radians(rot * m)
    return x + lx * math.cos(r) - ly * math.sin(r), y + lx * math.sin(r) + ly * math.cos(r)


def draw_title(c, t):
    size = 78.0
    words = "Claude endi".split()
    x = 540 - tw(" ".join(words), "bold", size) / 2
    for wd, t_in in zip(words, TITLE_WORDS):
        text(c, wd, x, 300, "bold", size, INK, fade(t, t_in, 0.09))
        x += tw(wd + " ", "bold", size)
    accent_box(c, "mentor", 540, 322, 96, t, BOX_GROW, BOX_TEXT)


# ---------------------------------------------------------------- full: the "?" on the wall
def qmark(c, t):
    if t < QMARK:
        return
    s, pa = pop_k(t, QMARK, 0.28, 0.3, 2.6)
    wob = 9 * math.sin((t - QMARK) * 9.0) * math.exp(-(t - QMARK) * 1.2)
    qx, qy = 905.0, 560.0

    def _q():
        c.save()
        c.translate(qx, qy)
        c.rotate(wob)
        c.drawCircle(0, 6, 58, blur_paint((0, 0, 0), 0.32, 12))
        c.drawCircle(0, 0, 58, paint(ACCENT))
        ctext(c, "?", 0, 28, "xb", 82, WHITE)
        c.restore()
    scaled(c, qx, qy, s, pa, _q)


# ---------------------------------------------------------------- take 1: claude.ai, the slash menu, the question
COMP_H = 660.0
GREET = "Xayrli kech, Xondamir"
GREET_Y = 156.0
CY0, CH = 200.0, 170.0                   # the composer box
QUESTION = "Narxni qanday oshiraman?"
MENU_Y = 392.0
SPARK_C = (540.0, 900.0)                 # where the big spark spins in (the card's centre)


def greet_spark():
    """the greeting's spark (x, y, r) in card units"""
    gw = tw(GREET, "serifD", 46)
    x0 = 423 - (gw + 62) / 2
    return x0 + 22, GREET_Y - 15, 22.0


def card_comp(c, t, spark=True):
    card_frame(c, 846, COMP_H, t, fill=CREAM, title="claude.ai")
    gx, gy, gr = greet_spark()
    if spark:
        claude_mark(c, gx, gy, gr)
    text(c, GREET, gx + gr + 18, GREET_Y, "serifD", 46, INK)
    y0 = CY0
    c.drawRRect(rrect(30, y0 + 8, 786, CH, 26), blur_paint((0, 0, 0), 0.14, 18))
    c.drawRRect(rrect(30, y0, 786, CH, 26), paint(WHITE))
    c.drawRRect(rrect(30, y0, 786, CH, 26), stroke(HAIR, 1.6))
    bx, base = 62.0, y0 + 62
    if t < SLASH:
        text(c, "Qanday yordam bera olaman?", bx, base, "ui", 30, (150, 146, 138))
        if t >= APP_OPEN[1]:
            caret(c, bx - 8, base, 30, t, INK, on=False)
    elif t < CMD_CHIP:
        s, typing = typed("hormozi", t, CMD_TYPE)
        s = "/" + s
        text(c, s, bx, base, "uim", 30, INK)
        caret(c, bx + tw(s, "uim", 30) - 2, base, 30, t, INK, on=typing or t < CMD_TYPE[0])
    else:
        cw = cmd_chip(c, "hormozi", bx - 12, base - 35, sk=pop_k(t, CMD_CHIP, 0.22, 0.7))
        s, typing = typed(QUESTION, t, Q_TYPE)
        qx = bx - 12 + cw + 14
        if s:
            text(c, s, qx, base, "ui", 30, INK)
        if t < SEND1:
            caret(c, qx + tw(s, "ui", 30) - 2, base, 30, t, INK, on=typing)
    by = y0 + 124
    plus_button(c, 66, by)
    model_chip(c, "Sonnet 5.5", 724, by - 23, 46)
    send_button(c, t, 777, by, t >= Q_TYPE[0], SEND1)
    # the mentors as suggestion chips under the composer, until the slash menu takes their place
    if CHIPS[0] <= t < SLASH + 0.12:
        a_out = 1 - smooth(prog(t, (SLASH, SLASH + 0.12)))
        x = 30.0
        for i, key in enumerate(ORDER):
            name = MENTORS[key][0]
            w = tw(name, "ui", 23) + 82
            if t >= CHIPS[i]:
                s, a = pop_k(t, CHIPS[i], 0.24, 0.6)

                def _chip(x=x, w=w, key=key, name=name):
                    c.drawRRect(rrect(x, MENU_Y, w, 60, 30), paint(WHITE))
                    c.drawRRect(rrect(x, MENU_Y, w, 60, 30), stroke(HAIR, 1.6))
                    avatar(c, key, x + 32, MENU_Y + 30, 20)
                    text(c, name, x + 62, MENU_Y + 38, "ui", 23, INK)
                scaled(c, x + w / 2, MENU_Y + 30, s, a * a_out, _chip)
            x += w + 14
    # the skills menu (opens on "/", shuts when the command is chosen)
    mk = ease_out_cubic(prog(t, MENU_OPEN)) * (1 - smooth(prog(t, (CMD_CHIP - 0.04, CMD_CHIP + 0.12))))
    if mk > 0.003:
        mh = 50 + 3 * 64 + 12
        c.save()
        c.translate(423, MENU_Y)
        c.scale(lerp(0.96, 1.0, mk), lerp(0.85, 1.0, mk))
        c.translate(-423, -MENU_Y)
        c.saveLayer(None, skia.Paint(Alphaf=smooth(mk)))
        c.drawRRect(rrect(30, MENU_Y + 10, 786, mh, 20), blur_paint((0, 0, 0), 0.20, 22))
        c.drawRRect(rrect(30, MENU_Y, 786, mh, 20), paint(WHITE))
        c.drawRRect(rrect(30, MENU_Y, 786, mh, 20), stroke(HAIR, 1.4))
        text(c, "Skills", 56, MENU_Y + 36, "uim", 21, GREY)
        if t >= HOVER:
            c.drawRRect(rrect(42, MENU_Y + 50, 762, 60, 14), paint(CREAM_2, fade(t, HOVER, 0.08)))
        dim = smooth(prog(t, CMD_TYPE))
        for i, key in enumerate(ORDER):
            ry = MENU_Y + 50 + i * 64
            ra = 1.0 - 0.62 * dim if i > 0 else 1.0
            avatar(c, key, 76, ry + 30, 22, ra)
            name, cmd = MENTORS[key]
            text(c, cmd, 112, ry + 39, "uisb", 26, INK, ra)
            text(c, name, 112 + tw(cmd, "uisb", 26) + 16, ry + 39, "ui", 22, GREY, ra)
            tg = tw("Skill", "uisb", 19) + 28
            c.drawRRect(rrect(790 - tg, ry + 14, tg, 34, 17), paint(TINT, ra))
            text(c, "Skill", 790 - tg + 14, ry + 37, "uisb", 19, TAG_INK, ra)
        c.restore()
        c.restore()
    skill_panel(c, t)
    keycap(c, t)


SKILL_TOPICS = ["Sotuv", "Taklif", "Narx", "Marketing"]


def skill_panel(c, t):
    """once /hormozi is chosen, the menu's place shows the skill switched on: face, name, a toggle, his topics"""
    t0 = CMD_CHIP + 0.08
    if t < t0:
        return
    k = ease_out_cubic(clamp((t - t0) / 0.26))
    y = MENU_Y + 18 * (1 - k)
    c.saveLayer(None, skia.Paint(Alphaf=smooth(k)))
    c.drawRRect(rrect(30, y, 786, 206, 20), paint(WHITE))
    c.drawRRect(rrect(30, y, 786, 206, 20), stroke(HAIR, 1.4))
    avatar(c, "hormozi", 92, y + 66, 40)
    text(c, "Alex Hormozi", 150, y + 60, "serifD", 34, INK)
    text(c, "Mentor skill yoqildi", 150, y + 94, "ui", 22, GREY)
    on = smooth(clamp((t - t0 - 0.12) / 0.16))
    c.drawRRect(rrect(704, y + 46, 76, 42, 21), paint(lerp_rgb(LIGHT_GREY, ACCENT, on)))
    c.drawCircle(lerp(725, 759, on), y + 67, 17, paint(WHITE))
    x = 62.0
    for j, s in enumerate(SKILL_TOPICS):
        tj = t0 + 0.20 + j * 0.06
        if t >= tj:
            sk, a = pop_k(t, tj, 0.22, 0.6)
            w = tw(s, "uisb", 22) + 36
            scaled(c, x + w / 2, y + 156, sk, a, lambda x=x, w=w, s=s: (
                c.drawRRect(rrect(x, y + 134, w, 44, 22), paint(TINT)),
                text(c, s, x + 18, y + 164, "uisb", 22, TAG_INK)))
        x += tw(s, "uisb", 22) + 36 + 12
    c.restore()


def keycap(c, t):
    """the / key pops beside the greeting and presses on "slash" """
    if not (KEY - 0.12 <= t < KEY + 0.66):
        return
    s, a = pop_k(t, KEY - 0.12, 0.22, 0.5)
    a *= 1 - smooth(prog(t, (KEY + 0.46, KEY + 0.66)))
    press = bump(t, KEY + 0.04, 8.0, 0.20)
    x, y, w = 704.0, 70.0, 104.0

    def _k():
        c.drawRRect(rrect(x, y + 14, w, w - 6, 20), blur_paint((0, 0, 0), 0.22, 10))
        c.drawRRect(rrect(x, y + 8, w, w - 6, 20), paint((206, 199, 187)))
        c.drawRRect(rrect(x, y + press, w, w - 10, 20), paint(WHITE))
        c.drawRRect(rrect(x, y + press, w, w - 10, 20), stroke(HAIR, 1.6))
        ctext(c, "/", x + w / 2, y + press + 66, "xb", 60, INK)
    scaled(c, x + w / 2, y + w / 2, s, a, _k)


def tk1_intro(c, t, box, bh):
    """before claude.ai is open: the spark spins in big at the card's centre; on "oʻtib" the card grows out of it and
    the spark flies into the greeting"""
    s_box = box[2] / 846.0
    gx, gy, gr = greet_spark()
    fx, fy, fr = box[0] + gx * s_box, box[1] + gy * s_box, gr * s_box
    if t < APP_OPEN[0]:
        if t < SPARK_IN[0]:
            return
        k = prog(t, SPARK_IN)
        sc = ease_out_back(k, 1.8)
        rot = lerp(-200, 0, ease_out_cubic(k)) + (t - SPARK_IN[1]) * 40 * (t > SPARK_IN[1])
        c.save()
        c.translate(*SPARK_C)
        c.rotate(rot)
        draw_img(c, "claude", 0, 0, max(1.0, 190 * sc), smooth(k / 0.4))
        c.restore()
        return
    k = ease_in_out_cubic(prog(t, APP_OPEN))
    place(c, box, bh, lambda cc: card_comp(cc, t, spark=False), a=smooth(k / 0.5), scale=lerp(0.10, 1.0, k))
    x, y = lerp(SPARK_C[0], fx, k), lerp(SPARK_C[1], fy, k)
    c.save()
    c.translate(x, y)
    c.rotate((APP_OPEN[0] - SPARK_IN[1]) * 40 + (t - APP_OPEN[0]) * 220 * (1 - k))
    draw_img(c, "claude", 0, 0, lerp(190, 2 * fr, k))
    c.restore()


# ---------------------------------------------------------------- split 1: Hormozi's answer and three tips
ANS_H = 670.0
ANS_LINES = [("Narxni emas, qiymatni oshiring.", "uisb"), ("Natijaga ishongan mijoz qimmatga ham oladi.", "ui")]
TIP_TXT = ["Kafolat bering", "Natijani tezlashtiring", "Mijoz mehnatini kamaytiring"]


def card_answer(c, t):
    card_frame(c, 846, ANS_H, t, fill=CREAM, title="claude.ai")
    model_chip(c, "Sonnet 5.5", 830, 7, 40)
    cw = tw("/hormozi", "uisb", 22) + 62
    bw = cw + 12 + tw(QUESTION, "ui", 25) + 40
    bx = 806 - bw
    c.drawRRect(rrect(bx, 78, bw, 68, 22), paint(CREAM_2))
    cmd_chip(c, "hormozi", bx + 14, 90, h=44, size=22)
    text(c, QUESTION, bx + 14 + cw + 12, 121, "ui", 25, INK)
    avatar(c, "hormozi", 72, 206, 32)
    if t >= WHO:
        k = ease_out_cubic(clamp((t - WHO) / 0.22))
        c.drawCircle(72, 206, 39 + 8 * (1 - k), stroke(ACCENT, 3.2, k))
    text(c, "Alex Hormozi", 120, 198, "uisb", 28, INK)
    text(c, "Mentor skill · /hormozi", 120, 230, "ui", 21, GREY)
    if t < ANS[0]:
        dots(c, 52, 290, t)
    else:
        total = sum(len(s) for s, _ in ANS_LINES)
        n = int(total * ease_out_cubic(prog(t, ANS)))
        for i, (line, kind) in enumerate(ANS_LINES):
            vis = line[:max(0, min(len(line), n))]
            n -= len(line)
            text(c, vis, 40, 298 + i * 42, kind, 28 if i == 0 else 26, INK)
    c.drawRect(skia.Rect.MakeXYWH(40, 362, 766, 1.4), paint(HAIR, fade(t, TIPS[0] - 0.1)))
    for i, s_tip in enumerate(TIP_TXT):
        if t < TIPS[i]:
            continue
        y = 384 + i * 72
        s, a = pop_k(t, TIPS[i], 0.24, 0.6)

        def _row(y=y, i=i, s_tip=s_tip):
            ok = t >= TIP_OK[i]
            c.drawRRect(rrect(40, y, 766, 60, 16), paint(WHITE))
            c.drawRRect(rrect(40, y, 766, 60, 16), stroke(ACCENT if ok else HAIR, 2.0))
            c.drawCircle(78, y + 30, 18, paint(TINT))
            ctext(c, str(i + 1), 78, y + 38, "uisb", 22, TAG_INK)
            text(c, s_tip, 110, y + 39, "uisb", 25, INK)
            if ok:
                check_badge(c, t, TIP_OK[i], 772, y + 30, 16)
            else:
                c.drawCircle(772, y + 30, 15, stroke(HAIR, 2.0))
        scaled(c, 423, y + 30, s, a, _row)
    if t >= STYLE_PILL:
        s, a = pop_k(t, STYLE_PILL)
        lab = "Alex Hormozi uslubida"
        wd = tw(lab, "uisb", 23) + 36 + 23
        scaled(c, 40 + wd / 2, 618, s, a, lambda: pill(c, 40, 595, lab, "uisb", 23, ACCENT, WHITE, icon="check", h=46,
                                                     glow=True))


# ---------------------------------------------------------------- take 2: books, audio, podcast -> .txt
SRC_H = 610.0
SLOT_Y, SLOT_H = 124.0, 320.0
SLOT_LAB = ["Kitoblar", "Audio", "Podkast"]
TXT_NAMES = ["kitob.txt", "audio.txt", "podkast.txt"]
WAVE = [0.35, 0.6, 0.9, 0.55, 0.75, 1.0, 0.65, 0.4, 0.8, 0.95, 0.5, 0.7, 0.45, 0.85, 0.6, 0.3, 0.7, 0.9, 0.5, 0.65,
        0.4, 0.75, 0.55, 0.35]
TXT_W = [0.92, 0.78, 0.88, 0.6, 0.94, 0.82, 0.7, 0.9, 0.55, 0.86, 0.74]


def slot_x(i):
    return 30 + i * 270


def drop_k(t, t0, dur=0.30):
    u = clamp((t - t0) / dur)
    return -170 * (1 - ease_out_back(u, 1.4)), smooth(u / 0.3)


def draw_book(c, name, cx, cy, h, rot, a=1.0):
    img = image(name)
    w = h * img.width() / img.height()
    c.save()
    c.translate(cx, cy)
    c.rotate(rot)
    c.drawRect(skia.Rect.MakeXYWH(-w / 2 + 4, -h / 2 + 10, w, h), blur_paint((0, 0, 0), 0.30 * a, 10))
    c.drawImageRect(img, skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), CUBIC, skia.Paint(Alphaf=a))
    c.restore()


def draw_source(c, t, i, x):
    if i == 0:                              # two books: Isaev's behind, Hormozi's in front
        for j, (name, rot, dx) in enumerate((("book_osish", 7.0, 26.0), ("book_leads", -5.0, -16.0))):
            dy, a = drop_k(t, DROPS[0] + j * 0.07)
            if a > 0:
                draw_book(c, name, x + 123 + dx, SLOT_Y + 160 + dy, 236, rot, a)
        return
    dy, a = drop_k(t, DROPS[i])
    if a <= 0:
        return
    c.save()
    c.translate(0, dy)
    c.saveLayer(None, skia.Paint(Alphaf=a))
    y = SLOT_Y
    c.drawRRect(rrect(x, y + 8, 246, SLOT_H, 22), blur_paint((0, 0, 0), 0.16, 14))
    c.drawRRect(rrect(x, y, 246, SLOT_H, 22), paint(WHITE))
    c.drawRRect(rrect(x, y, 246, SLOT_H, 22), stroke(HAIR, 1.4))
    if i == 1:                              # an audio player: his book as audio
        c.drawRRect(rrect(x + 18, y + 18, 210, 150, 16), paint(TILE))
        mentor_photo(c, "isaev", x + 18, y + 18, 210, 150, over=0.0, r=16)
        text(c, "Oʻsish nuqtasi", x + 20, y + 204, "uisb", 22, INK)
        text(c, "Alisher Isayev · audio", x + 20, y + 230, "ui", 18, GREY)
        play = t >= DROPS[1] + 0.3
        for j, v in enumerate(WAVE):
            bx = x + 20 + j * 8.8
            hh = 34 * v * (0.75 + 0.25 * math.sin(t * 9 + j * 1.7)) if play else 34 * v * 0.6
            c.drawRRect(rrect(bx, y + 270 - hh / 2, 5, hh, 2.5), paint(ACCENT if j < 9 else SKEL))
        text(c, "1:12:40", x + 20, y + 306, "ui", 17, GREY)
    else:                                   # a YouTube podcast episode
        c.drawRRect(rrect(x + 12, y + 12, 222, 170, 14), paint((30, 30, 34)))
        mentor_photo(c, "turdiyev", x + 12, y + 12, 222, 170, over=0.0, r=14)
        c.drawRRect(rrect(x + 150, y + 112, 64, 44, 12), paint(YT_RED))
        p = skia.Path()
        p.moveTo(x + 175, y + 123)
        p.lineTo(x + 175, y + 145)
        p.lineTo(x + 193, y + 134)
        p.close()
        c.drawPath(p, paint(WHITE))
        c.drawRRect(rrect(x + 22, y + 150, 64, 24, 6), paint((0, 0, 0), 0.8))
        ctext(c, "58:12", x + 54, y + 168, "uisb", 16, WHITE)
        text(c, "Davron Turdiyev", x + 16, y + 218, "uisb", 21, INK)
        text(c, "YouTube · podkast", x + 16, y + 244, "ui", 18, GREY)
        skel(c, x + 16, y + 266, 200, 10)
        skel(c, x + 16, y + 286, 140, 10)
    c.restore()
    c.restore()


def txt_page(c, x):
    y = SLOT_Y
    p = skia.Path()
    p.moveTo(x + 18, y + 6)
    p.lineTo(x + 196, y + 6)
    p.lineTo(x + 228, y + 38)
    p.lineTo(x + 228, y + 306)
    p.lineTo(x + 18, y + 306)
    p.close()
    c.drawPath(p, blur_paint((0, 0, 0), 0.14, 10))
    c.drawPath(p, paint(WHITE))
    c.drawPath(p, stroke(HAIR, 1.4))
    q = skia.Path()
    q.moveTo(x + 196, y + 6)
    q.lineTo(x + 196, y + 38)
    q.lineTo(x + 228, y + 38)
    q.close()
    c.drawPath(q, paint(CREAM_2))
    pill(c, x + 36, y + 24, "TXT", "uisb", 18, TINT, TAG_INK, padx=12, h=32)
    for j, k in enumerate(TXT_W):
        skel(c, x + 36, y + 84 + j * 20, 174 * k, 9, rgb=(214, 208, 197))


def card_src(c, t):
    card_frame(c, 846, SRC_H, t, fill=CREAM, title="Mentor manbalari")
    scanning = t >= SCAN2[0]
    scan_y = lerp(SLOT_Y - 6, SLOT_Y + SLOT_H + 6, ease_in_out_cubic(prog(t, SCAN2)))
    for i in range(3):
        x = slot_x(i)
        ctext(c, SLOT_LAB[i], x + 123, 104, "uisb", 24, GREY)
        if t < DROPS[i]:
            dashed_slot(c, x, SLOT_Y, 246, SLOT_H)
            continue
        if not scanning:
            draw_source(c, t, i, x)
            continue
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x - 60, scan_y, x + 306, SLOT_Y + SLOT_H + 60))
        draw_source(c, t, i, x)
        c.restore()
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x - 20, SLOT_Y - 30, x + 266, scan_y))
        txt_page(c, x)
        c.restore()
        if t >= SCAN2[1] + i * 0.05:
            s, a = pop_k(t, SCAN2[1] + i * 0.05, 0.22, 0.6)
            scaled(c, x + 123, SLOT_Y + SLOT_H + 32, s, a,
                   lambda x=x, i=i: ctext(c, TXT_NAMES[i], x + 123, SLOT_Y + SLOT_H + 40, "mono", 22, INK))
    if SCAN2[0] <= t < SCAN2[1] + 0.12:
        a = 1 - smooth(prog(t, (SCAN2[1], SCAN2[1] + 0.12)))
        c.drawRect(skia.Rect.MakeXYWH(18, scan_y - 30, 810, 30), paint(ACCENT, 0.10 * a))
        c.drawRect(skia.Rect.MakeXYWH(18, scan_y - 2, 810, 4), blur_paint(ACCENT, 0.9 * a, 4))
        c.drawRect(skia.Rect.MakeXYWH(18, scan_y - 1, 810, 2.5), paint(ACCENT, a))
    if t >= COUNT[0] - 0.10:
        a = fade(t, COUNT[0] - 0.10, 0.10)
        n = int(round(184320 * ease_out_cubic(prog(t, COUNT))))
        num = f"{n:,}".replace(",", " ")
        landed = t >= COUNT[1]
        sk = 1.0 + bump(t, COUNT[1], 0.06, 0.2)
        w = tw("184 320", "uisb", 30) + tw(" soʻz", "uisb", 30) + 110
        x0 = 423 - w / 2

        def _cnt():
            if landed:
                c.drawRRect(rrect(x0, 508, w, 62, 31), blur_paint(ACCENT, 0.45, 12))
            c.drawRRect(rrect(x0, 508, w, 62, 31), paint(ACCENT if landed else WHITE, a))
            c.drawRRect(rrect(x0, 508, w, 62, 31), stroke(ACCENT, 2.2, a))
            file_icon(c, x0 + 26, 522, 34, WHITE if landed else ACCENT, a)
            xr = x0 + 66 + tw("184 320", "uisb", 30)
            right_text(c, num, xr, 550, "uisb", 30, WHITE if landed else TAG_INK, a)
            text(c, " soʻz", xr, 550, "uisb", 30, WHITE if landed else TAG_INK, a)
        scaled(c, 423, 539, sk, 1.0, _cnt)


# ---------------------------------------------------------------- split 2: his prompt + the files go into Claude
PROMPT_H = 690.0
DOC = (40.0, 76.0, 766.0, 372.0)          # x, y, w, h of the prompt page
PCY0, PCH = 470.0, 196.0                   # the composer
PROMPT_LINES = ["# Mentor skill yaratuvchi", "Sen shaxsiyat tahlilchisisan. Quyidagi"]
BLUR_LINES = ["matnlardan mentorning fikrlash uslubini,", "qoidalari va iboralarini ajratib ol.",
              "Keyin SKILL.md yarat: name, description,", "## Uslub   ## Qoidalar   ## Misollar"]
ATTACH = ["MENTOR_PROMPT.md"] + TXT_NAMES


def chip_rects():
    """(x, y, w, h) of the four attachment chips in the composer"""
    out, x = [], 46.0
    for i, s in enumerate(ATTACH):
        w = tw(s, "uisb", 20) + (66 if i == 0 else 58)
        out.append((x, PCY0 + 20, w, 50))
        x += w + 10
    return out


def prompt_doc(c, t):
    x, y, w, h = DOC
    c.drawRRect(rrect(x, y + 8, w, h, 16), blur_paint((0, 0, 0), 0.16, 16))
    c.drawRRect(rrect(x, y, w, h, 16), paint(WHITE))
    c.drawRRect(rrect(x, y, w, h, 16), stroke(HAIR, 1.4))
    file_icon(c, x + 26, y + 20, 30)
    text(c, "MENTOR_PROMPT.md", x + 62, y + 44, "mono", 22, INK)
    right_text(c, "@xondamir.ai", x + w - 26, y + 43, "ui", 21, GREY)
    c.drawRect(skia.Rect.MakeXYWH(x, y + 66, w, 1.2), paint(HAIR))
    text(c, PROMPT_LINES[0], x + 28, y + 112, "mono", 22, ACCENT)
    text(c, PROMPT_LINES[1], x + 28, y + 150, "mono", 21, INK)
    c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(6.5, 6.5)))
    for j, s in enumerate(BLUR_LINES):
        text(c, s, x + 28, y + 192 + j * 38, "mono", 21, INK)
    c.restore()
    lab = "kommentda"
    lw = tw(lab, "uisb", 23) + 86
    lx, ly = x + w / 2 - lw / 2, y + 222
    c.drawRRect(rrect(lx, ly + 6, lw, 56, 28), blur_paint((0, 0, 0), 0.25, 10))
    c.drawRRect(rrect(lx, ly, lw, 56, 28), paint(INK))
    lock_icon(c, lx + 34, ly + 30, 26)
    text(c, lab, lx + 58, ly + 36, "uisb", 23, WHITE)


def attach_chip(c, i, rect, sk=(1.0, 1.0)):
    x, y, w, h = rect

    def _d():
        c.drawRRect(rrect(x, y, w, h, 12), paint(TINT if i == 0 else CREAM_2))
        c.drawRRect(rrect(x, y, w, h, 12), stroke(ACCENT if i == 0 else HAIR, 1.6))
        file_icon(c, x + 14, y + 12, 26, ACCENT if i == 0 else GREY)
        text(c, ATTACH[i], x + 44, y + 33, "uisb", 20, TAG_INK if i == 0 else INK)
    scaled(c, x + w / 2, y + h / 2, sk[0], sk[1], _d)


def card_prompt(c, t):
    card_frame(c, 846, PROMPT_H, t, fill=CREAM, title="claude.ai")
    y0 = PCY0
    c.drawRRect(rrect(30, y0 + 8, 786, PCH, 26), blur_paint((0, 0, 0), 0.14, 18))
    c.drawRRect(rrect(30, y0, 786, PCH, 26), paint(WHITE))
    c.drawRRect(rrect(30, y0, 786, PCH, 26), stroke(HAIR, 1.6))
    rects = chip_rects()
    kf = ease_in_out_cubic(prog(t, INTO))
    if t < INTO[0] + 0.2:
        text(c, "Qanday yordam bera olaman?", 62, y0 + 62, "ui", 30, (150, 146, 138), 1 - fade(t, INTO[0], 0.2))
    if t >= INTO[0] + 0.18:
        attach_chip(c, 0, rects[0], pop_k(t, INTO[0] + 0.18, 0.22, 0.7))
    for i, t0 in enumerate(TXT_CHIPS):
        if t >= t0:
            attach_chip(c, i + 1, rects[i + 1], pop_k(t, t0, 0.22, 0.6))
    by = y0 + 146
    plus_button(c, 66, by)
    model_chip(c, "Sonnet 5.5", 724, by - 23, 46)
    send_button(c, t, 777, by, t >= INTO[1], SEND2)
    # the prompt page: slides up on "mana shu", ring on "tayyorlab", flies into the first chip on "Claudega"
    if DOC_IN[0] <= t < INTO[1]:
        k_in = ease_out_cubic(prog(t, DOC_IN))
        a_in = smooth(prog(t, DOC_IN))
        x, y, w, h = DOC
        tx, ty, tw_, th = rects[0]
        sc = lerp(1.0, tw_ / w, kf)
        cx, cy = lerp(x + w / 2, tx + tw_ / 2, kf), lerp(y + h / 2 + 70 * (1 - k_in), ty + th / 2, kf)
        a = a_in * (1 - smooth((kf - 0.45) / 0.4))
        c.save()
        c.translate(cx, cy)
        c.scale(sc, sc)
        c.translate(-(x + w / 2), -(y + h / 2))
        if a < 0.998:
            c.saveLayer(None, skia.Paint(Alphaf=max(0.0, a)))
        prompt_doc(c, t)
        if t < INTO[0]:
            ring(c, t, DOC_RING, DOC, ACCENT, 22)
        if a < 0.998:
            c.restore()
        c.restore()
    if t >= DONE:
        s, a = pop_k(t, DONE, 0.28, 0.4)
        scaled(c, 423, 230, s, a, lambda: (c.drawCircle(423, 230, 58, blur_paint(ACCENT, 0.4, 14)),
                                           check_badge(c, t, DONE, 423, 230, 54)))
        ctext(c, "Boʻldi!", 423, 352, "bold", 54, INK, fade(t, DONE + 0.06, 0.12))
        a2 = fade(t, DONE + 0.16, 0.12)
        lab = "Claude skillni yaratmoqda…"
        lw = tw(lab, "ui", 24)
        spinner(c, 423 - lw / 2 - 6, 398, 10, t, ACCENT, a2)
        text(c, lab, 423 - lw / 2 + 16, 406, "ui", 24, GREY, a2)


# ---------------------------------------------------------------- take 3: SKILL.md writes itself -> the tile
BUILD_H = 640.0
SKILL_LINES = [("---", "dim"), ("name: hormozi", "kw"), ("description: Alex Hormozi kabi javob", "tx"),
               ("  beradi va maslahat beradi", "tx"), ("---", "dim"), ("## Uslub", "acc"),
               ("- Qisqa, aniq, raqamlar bilan", "tx"), ("## Qoidalar", "acc"), ("- Avval qiymat, keyin narx", "tx"),
               ("- Kafolat va bonus taklif qil", "tx")]
SYN7 = {"dim": TERM_DIM, "kw": (255, 157, 120), "tx": TERM_TXT, "acc": ACCENT_DK}
PANEL = (40.0, 180.0, 766.0, 420.0)


def card_build(c, t):
    card_frame(c, 846, BUILD_H, t, fill=CREAM, title="claude.ai")
    ready = t >= READY
    if ready:
        check_badge(c, t, READY, 60, 110, 20)
    else:
        claude_mark(c, 60, 110, 20, t, spin=True)
    text(c, "Skill tayyor" if ready else "Skill yaratilmoqda…", 94, 120, "uisb", 28, INK)
    k = prog(t, BUILD)
    right_text(c, f"{int(round(100 * k))}%", 806, 120, "uisb", 25, TAG_INK)
    c.drawRRect(rrect(40, 144, 766, 10, 5), paint(LIGHT_GREY))
    if k > 0:
        c.drawRRect(rrect(40, 144, 766 * k, 10, 5), paint(ACCENT))
    kf = ease_in_out_cubic(prog(t, FOLD))
    if kf < 1:
        x, y, w, h = PANEL
        sc = lerp(1.0, 0.30, kf)
        a = 1 - smooth(kf / 0.75)
        c.save()
        c.translate(423, 390)
        c.scale(sc, sc)
        c.translate(-423, -390)
        c.saveLayer(None, skia.Paint(Alphaf=a))
        c.drawRRect(rrect(x, y, w, h, 16), paint(TERM_BG))
        text(c, "SKILL.md", x + 26, y + 36, "mono", 19, TERM_DIM)
        c.drawRect(skia.Rect.MakeXYWH(x, y + 54, w, 1.2), paint((52, 50, 47)))
        total = sum(len(s) for s, _ in SKILL_LINES)
        n = int(total * prog(t, BUILD))
        for j, (s, kind) in enumerate(SKILL_LINES):
            vis = s[:max(0, min(len(s), n))]
            if vis:
                text(c, vis, x + 26, y + 92 + j * 33, "mono", 22, SYN7[kind])
                if 0 < n < len(s) + 1 and n <= len(s):
                    caret(c, x + 26 + tw(vis, "mono", 22), y + 92 + j * 33, 22, t, TERM_TXT)
            n -= len(s)
        c.restore()
        c.restore()
    t_tile = FOLD[0] + 0.12
    if t >= t_tile:
        s, a = pop_k(t, t_tile, 0.30, 0.5)

        def _tile():
            mentor_tile(c, t, "hormozi", 278, 200, 290, 290, t_tile, size=1.15)
            if ready:
                check_badge(c, t, READY, 568, 204, 26)
        scaled(c, 423, 345, s, a, _tile)


CARD_H = {"comp": COMP_H, "answer": ANS_H, "src": SRC_H, "prompt": PROMPT_H, "build": BUILD_H}
CARD_FN = {"comp": card_comp, "answer": card_answer, "src": card_src, "prompt": card_prompt, "build": card_build}


# ================================================================ CTA: the comment bar, his DM, kommentga MENTOR
def comment_bar(c, t):
    """an Instagram comment field drops in on top (y 196): "mentor" types, Joylash pulses; it leaves upward"""
    if not (CMT_IN[0] <= t < CMT_OUT[1]):
        return
    k = ease_out_back(prog(t, CMT_IN), 1.2)
    dy = -360 * (1 - k) - 380 * ease_in_cubic(prog(t, CMT_OUT))
    a = smooth((t - CMT_IN[0]) / 0.12) * (1 - smooth(prog(t, CMT_OUT)))
    x, y, w, h = 120.0, 196.0 + dy, 840.0, 124.0
    c.saveLayer(None, skia.Paint(Alphaf=a))
    c.drawRRect(rrect(x, y + 8, w, h, 34), blur_paint((0, 0, 0), 0.35, 20))
    c.drawRRect(rrect(x, y, w, h, 34), paint((250, 250, 250), 0.98))
    silhouette(c, x + 66, y + h / 2, 36)
    c.drawRRect(rrect(x + 120, y + 26, 540, 72, 36), stroke((219, 219, 219), 2.0))
    s, typing = typed("mentor", t, CMT_TYPE)
    if not s:
        text(c, "Izoh qoʻshing…", x + 150, y + 72, "ui", 29, (142, 142, 142))
    else:
        text(c, s, x + 150, y + 72, "ui", 30, (0, 0, 0))
    if t < CMT_SEND:
        caret(c, x + 150 + tw(s, "ui", 30) - 2, y + 72, 30, t, (0, 0, 0), on=typing or not s)
    sk = 1.0 - bump(t, CMT_SEND, 0.10, 0.22)
    ready = bool(s)
    scaled(c, x + w - 92, y + h / 2, sk, 1.0,
           lambda: ctext(c, "Joylash", x + w - 92, y + h / 2 + 10, "uisb", 28, IG_BLUE, 1.0 if ready else 0.4))
    c.restore()


def draw_dm(c, t):
    """the comment -> DM payoff: an iOS-style Instagram notification from him drops in on "men sizga" (reel2's,
    on top at y 196, 840 wide, above his hair)"""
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
    msg0 = "Mana prompt: "
    link = "MENTOR_PROMPT.md"
    sz = 24
    text(c, msg0, tx, y + 88, "ui", sz, (40, 44, 50))
    lx = tx + tw(msg0, "ui", sz)
    sweep_hl(c, lx - 4, y + 88 - sz * 0.86, tw(link, "uisb", sz) + 8, sz * 1.14, t, DM_LINK, rgb=SEL)
    text(c, link, lx, y + 88, "uisb", sz, TAG_INK)
    text(c, "Instagram · Direct", tx, y + 120, "ui", 19, GREY)
    c.restore()


def draw_oson(c, t):
    """"juda ham" (white serif italic) over "OSON" (yellow, glowing), just under the chin"""
    sent = SENTS[4]
    w_juda, w_oson = sent[3], sent[5]
    if t >= w_juda[0] - 1 / FPS:
        ctext(c, "juda ham", 540, 1016, "serif", 92, WHITE, fade(t, w_juda[0] - 1 / FPS), sh=0.6, halo=0.5)
    if t >= w_oson[0] - 1 / FPS:
        big_word(c, t, w_oson[0] - 1 / FPS, "OSON", 1170, 150)


def draw_cta(c, t):
    if t >= KOMMENT:
        a = fade(t, KOMMENT)
        sh = skia.GradientShader.MakeLinear([skia.Point(0, 975), skia.Point(0, 1045)], [col(WHITE), col((206, 208, 214))])
        ctext(c, "kommentga", 540, 1043, "serif", 96, WHITE, a, sh=0.65, shader=sh, halo=0.5)
    if t >= MENTOR - 0.02:
        big_word(c, t, MENTOR - 0.02, "MENTOR", 1226, 176)


# ================================================================ the wizard's pixel spark (reel3)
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


# ================================================================ captions (layout)
CAP_SIZE = 74.0
TAKE_CARD = {"tk1": "comp", "tk2": "src", "tk3": "build"}


def caption_style(seg):
    lay = seg[2]
    if lay == "split":
        return CAP_SPLIT, INK, 0.0, False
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
def draw_split(c, t, seg, vid, frame, fi):
    c.drawImage(plate(), 0, 0)
    draw_window(c, vid, frame, fi)
    name = seg[3]
    if name == "hook":
        draw_title(c, t)
        draw_critters(c, t)
        if t < HOOK_PUSH[0]:
            a, sc = card_in(t, HOOK_IN)
            place(c, HOOK_BOX, HOOK_H, lambda cc: card_tiles(cc, t), a=a, scale=sc)
        elif t < HOOK_PUSH[1]:
            k = ease_in_out_cubic(prog(t, HOOK_PUSH))
            place(c, HOOK_BOX, HOOK_H, lambda cc: card_tiles(cc, t), dx=-k * (W + 60))
            place(c, HOOK_BOX, HOOK_H, lambda cc: card_group(cc, t), dx=(1 - k) * (W + 60))
        else:
            place(c, HOOK_BOX, HOOK_H, lambda cc: card_group(cc, t))
        if MORE_SPARK[0] <= t < HOOK_PUSH[0]:
            spark(c, t, MORE_SPARK, wand_tip(MORE_SPARK[0]), ghost_point(), lift=50)
        draw_captions(c, t, seg)
        return
    key = {"sp1": "answer", "sp2": "prompt"}[name]
    a, sc = card_in(t, seg[0])
    place(c, SPLIT_BOX, CARD_H[key], lambda cc: CARD_FN[key](cc, t), a=a, scale=sc)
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
    if seg[3] == "tk1" and t < APP_OPEN[1]:
        # the backdrop comes from the open card; in front, the spark spins in and claude.ai grows out of it
        place(lc, box, bh, lambda cc: fn(cc, t))
        backdrop(c, layer.makeImageSnapshot(), (box[0], box[1], box[2], hh))
        tk1_intro(c, t, box, bh)
    else:
        a, sc = card_in(t, seg[0])
        place(lc, box, bh, lambda cc: fn(cc, t), a=a, scale=sc)
        img = layer.makeImageSnapshot()
        backdrop(c, img, (box[0], box[1], box[2], hh))
        c.drawImage(img, 0, 0)
    draw_captions(c, t, seg)


def draw_full_scene(c, t, seg, vid):
    """his own video: the "?" beat, "juda ham OSON", the CTA (kommentga MENTOR, comment bar -> DM)"""
    draw_full(c, vid)
    name = seg[3]
    draw_captions(c, t, seg)
    if name == "q":
        qmark(c, t)
    elif name == "oson":
        draw_oson(c, t)
    else:
        draw_cta(c, t)
        comment_bar(c, t)
        draw_dm(c, t)


def compose(vid, frame, fi, t, out):
    surf = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType)    # N32 is BGRA on Windows
    c = surf.getCanvas()
    seg = seg_at(t)
    lay = seg[2]
    if lay == "split":
        draw_split(c, t, seg, vid, frame, fi)
    elif lay == "take":
        draw_take(c, t, seg)
    else:
        draw_full_scene(c, t, seg, vid)
    return out


# ---------------------------------------------------------------- motion blur windows
def _pop(t0, n=5, d=0.26):
    return (t0, t0 + d, n)


MOVES = [(*HOOK_PUSH, 12), (*SPARK_IN, 6), (*APP_OPEN, 10), (*DOC_IN, 6), (*INTO, 10), (*FOLD, 8), (*CMT_IN, 6),
         (*CMT_OUT, 6), (*DM_IN, 6), (*MORE_SPARK, 6), (MORE_SPARK[1], MORE_SPARK[1] + 0.36, 4),
         (SEND1, SEND1 + 0.22, 4), (SEND2, SEND2 + 0.22, 4), (KEY - 0.12, KEY + 0.26, 5), (*MENU_OPEN, 5),
         _pop(QMARK), _pop(CMD_CHIP, 4, 0.22), _pop(STYLE_PILL), _pop(DONE, 5, 0.28), _pop(FOLD[0] + 0.12, 6, 0.30),
         _pop(MENTOR - 0.02, 4, 0.14), _pop(20.26 - 1 / FPS, 4, 0.14), _pop(COUNT[1], 4, 0.2)] + \
        [_pop(t0) for t0 in TILES + CRIT_IN] + [_pop(t0, 4, 0.24) for t0 in CHIPS + TIPS + GHOSTS + TXT_CHIPS] + \
        [(d, d + 0.36, 6) for d in DROPS]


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
            "-vf", "scale=1080:1920:flags=lanczos:in_color_matrix=bt709:in_range=tv,format=rgba",
            "-f", "rawvideo", "-pix_fmt", "rgba", "-"]


def grab(fi):
    """one source frame: fast seek to just before frame fi, then take the first frame (frame-accurate decode)"""
    ss = max(0.0, (fi - 0.3) / FPS)
    raw = subprocess.run(decode_cmd(("-ss", f"{ss:.4f}"), ("-frames:v", "1")), capture_output=True, check=True).stdout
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
    """frames f0..f1-1 (a chunk, for parallel renders: seek to just before f0; concat the chunks with -c copy)"""
    seek = ("-ss", f"{max(0.0, (f0 - 0.3) / FPS):.4f}") if f0 > 0 else ()
    dec = subprocess.Popen(decode_cmd(seek), stdout=subprocess.PIPE, bufsize=W * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
         "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,"
                "setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709",   # ffmpeg 7 drops -color_* here
         "-c:v", "libx264", "-preset", "medium", "-crf", "16",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    out = np.zeros((H, W, 4), np.uint8)
    i = f0
    while i < f1:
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
        out = render_frame(fr, fi / FPS, np.zeros_like(fr), fi)
        Image.fromarray(out[..., :3]).save(f"{SP}/prev/still_{fi / FPS:.2f}.png")
        print(f"{SP}/prev/still_{fi / FPS:.2f}.png")
    elif cmd == "full":
        full(sys.argv[2], *(int(x) for x in sys.argv[3:5]))

