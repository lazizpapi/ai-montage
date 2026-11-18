"""reel1 montage (sources/REELS/1.mp4, 45.21 s, 1080x1920 29.97 fps): "3 plugins every web coder must use".

"Veb koderlar ishlatishi shart boʻlgan uchta plagin. Yoʻqotib qoʻymaslik uchun videoni saqlab qoʻying. Birinchisi bu
 Claude Code Setup. Bu plagin Anthropicning rasmiy plagini boʻlib, … MCP, skilllar, subagentlarni topib tanlaydi.
 Ikkinchisi bu Task Observer. … qanaqa ishlaysiz, qachon va qaysi tonda gapirishingizni toʻliq oʻrganib olib, …
 skilllarni har doim oʻzgartirib yaxshilab boradi. Uchinchisi bu Graphify, mana shu listdagi eng zoʻr plagin. …
 kod bazasidagi hamma narsani … maʼlumot sifatida shakllantirib oladi. … hamma fayllarni oʻqib emas, balki …
 tez topib oladi. Bu uchta plaginni … telegram kanalimdan bepulga … Kommentga uch soʻzini qoldiring …"

First reel in the REELS style (files/REELS_reference_learnings.md): the split layout (UI card on top, word-by-word
captions, him in a rounded window at the bottom with his head popping out over a light leaf-shadow plate), card
takeovers on a blurred copy of the card, white "Plagin / Birinchisi" chapter cards, a face close-up on the emotional
line and the "kommentga “UCH”" CTA. Accent #0083FC; glow on the CTA, card edges, border beams and dark-side accents
(the user asked to keep the reference's glow for reels).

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
SRC = f"{ROOT}/sources/REELS/1.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1080, 1920
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 1355
END = NFRAMES / FPS


def cut(t_word):
    """layout cuts land 2 frames before the clause's first word"""
    return round((t_word - 2 / FPS) * FPS) / FPS


# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
C_CH1 = cut(4.80)        # "Birinchisi"          white chapter 1
C_TK1 = cut(6.40)        # "Bu plagin"           takeover (the chapter card glides up)
C_SP2 = cut(9.04)        # "bu yordamida"        split: setup terminal
C_CH2 = cut(15.70)       # "Ikkinchisi"          white chapter 2
C_TK2 = cut(17.16)       # "Bu yordamida"        takeover: profile
C_SP3 = cut(22.42)       # "sizda"               split: SKILL.md diff
C_CH3 = cut(25.84)       # "Uchinchisi"          white chapter 3
C_CU1 = cut(27.10)       # "mana"                close-up: "eng zoʻr plagin"
C_TK3 = cut(28.74)       # "Bu plagin"           takeover: codebase -> graph
C_SP4 = cut(33.70)       # "Shu yordamida"       split: the graph finds what it needs
C_TK4 = cut(38.63)       # "Bu uchta"            takeover: Telegram post
C_CTA = cut(41.95)       # "Kommentga"           close-up CTA

SEGS = [(0.0, C_CH1, "full", "hook"), (C_CH1, C_TK1, "white", "ch1"), (C_TK1, C_SP2, "take", "tk1"),
        (C_SP2, C_CH2, "split", "sp2"), (C_CH2, C_TK2, "white", "ch2"), (C_TK2, C_SP3, "take", "tk2"),
        (C_SP3, C_CH3, "split", "sp3"), (C_CH3, C_CU1, "white", "ch3"), (C_CU1, C_TK3, "full", "cu1"),
        (C_TK3, C_SP4, "take", "tk3"), (C_SP4, C_TK4, "split", "sp4"), (C_TK4, C_CTA, "take", "tk4"),
        (C_CTA, END + 1, "full", "cta")]

# hook: Veb 0.08 · koderlar 0.28 · ishlatishi 0.66 · shart 1.12 · boʻlgan 1.38 · uchta 1.84 · plagin 2.10
TITLE_WORDS = [0.03, 0.10, 0.17, 0.24]
BOX_GROW = (0.12, 0.29)
BOX_TEXT = (0.27, 0.45)
HOOK_CARD_IN = 0.06
TYPE1 = (0.14, 0.50)
INSTALLING = 0.56
ROWS_IN = [0.66, 0.76, 0.86]
ROW_CHECK = [1.86, 2.04, 2.22]           # "uchta plagin"
INSTALLED = 2.36
TITLE_OUT = (2.50, 2.66)
HOOK_OUT = (2.50, 2.80)                  # the terminal drops away before "Yoʻqotib" 2.60
REELS_IN = (2.56, 2.88)                  # his own video becomes a Reel: action column, header, account row
# Yoʻqotib 2.60 · qoʻymaslik 2.96 · uchun 3.44 · videoni 3.72 · saqlab 4.08 · qoʻying 4.42
MASCOT_IN = (3.14, 3.46)                 # "uchun": the laptop critter hops in from the right and lands
CUR_IN = (3.56, 3.96)                    # "videoni": a cursor slides out of its laptop to the save icon
SAVE_CLICK = 4.08                        # "saqlab"
TOAST = 4.24                             # "qoʻying"
CUR_OUT = (4.44, 4.64)
# chapter 1: Birinchisi 4.80 · Claude 5.38 · Code 5.68 · Setup 5.88
# take 1: Anthropicning 7.04 · rasmiy 7.66 · plagini 8.00
HL_ANTH = (7.04, 7.30)
OFFICIAL = 7.66
# split 2: Claude 9.70 · Code 10.02 · avtomatik 10.36 · tarzda 10.88 · oʻziga 11.38 · MCP 12.70 · skilllar 13.24 ·
#   subagentlarni 13.88 · topib 14.62 · tanlaydi 14.96
TYPE2 = (9.70, 10.22)
ANALYZE = 10.38
DETECT = 10.90
ANALYZED = 11.30
RECO = 11.40
ROW2 = [12.66, 13.20, 13.84]
CHK2 = [14.60, 14.70, 14.80]
PICKED = 14.96
# chapter 2: Ikkinchisi 15.70 · Task 16.24 · Observer 16.56
# take 2: yordamida 17.30 · Claude 17.82 · qanaqa 18.46 · ishlaysiz 18.86 · qachon 19.36 · qaysi 19.86 · tonda 20.16 ·
#   gapirishingizni 20.44 · toʻliq 21.34 · oʻrganib 21.68 · olib 22.12
PUSH2 = (17.28, 17.60)
PROF_ROW = [18.44, 19.34, 19.84]
LEARN = (21.32, 22.16)
LEARNED = 22.18
# split 3: skilllarni 23.08 · har 23.62 · doim 23.88 · oʻzgartirib 24.28 · yaxshilab 24.86 · boradi 25.30
HL_SKILL = (23.06, 23.34)
AUTO = 23.60
STRIKE_OLD = 24.26
ADD1 = (24.38, 24.68)
ADD2 = (24.70, 25.00)
VER = [24.86, 25.10]
IMPROVED = 25.30
# chapter 3: Uchinchisi 25.84 · Graphify 26.46
# close-up 1: mana 27.10 · listdagi 27.38 · eng 27.86 · zoʻr 28.04 · plagin 28.30
# take 3: kod 29.42 · bazasidagi 29.70 · hamma 30.42 · narsani 30.70 · oʻziga 31.27 · maʼlumot 31.59 · sifatida 32.02 ·
#   shakllantirib 32.55
SCAN = (29.40, 30.30)
DOTS = 30.40
FLY = 31.25
EDGES = (31.78, 32.60)
GRAPH_OK = 32.55
# split 4: Claude 34.30 · hamma 34.73 · fayllarni 35.05 · oʻqib 35.48 · emas 35.74 · balki 36.06 · oʻziga 36.42 ·
#   kerak 36.70 · boʻladiganni 36.97 · tez 37.63 · topib 37.87
CLAUDE_NODE = 34.28
PULSE_ALL = 35.03
READ_ALL = 35.46
STRIKE_ALL = 35.72
PATH = (36.40, 37.30)
FOUND = 37.85
# take 4: uchta 38.75 · plaginni 38.97 · telegram 39.81 · kanalimdan 40.23 · bepulga 40.85 · olishingiz 41.29 ·
#   mumkin 41.59
TG_OPEN = (C_TK4 + 0.14, C_TK4 + 0.46)   # the Telegram logo pops on the cut, then the app opens out of it
TG_POST = 38.93                          # "plaginni": the post slides up
TG_ROWS = [39.03, 39.13, 39.23]
TG_LOGO = 39.79                          # "telegram": the badge pops
TG_NAME = (40.21, 40.50)                 # "kanalimdan": his name highlights
FREE = 40.83                             # "bepulga": BEPUL stamp, the card dips
TG_CUR = (41.02, 41.38)                  # "olishingiz": a cursor comes to link 1
TG_CLICK = 41.50                         # click on "mumkin"
# CTA: Kommentga 41.95 · uch 42.43
KOMMENT = 41.92
KEYWORD = 42.40

# sounds: (time, kind, peak dB, pan); the voice peaks at -1.5 dB. Dense like the reference (user, 2026-10-27):
# a whoosh on every card push / layout change, typing under typing, pops on items, ticks on checks.
SFX = [  # ~37 in 45 s, like the reference (reel 5: ~26 heard in 47 s)
    (0.02, "whoosh", -27, 0.0), (TYPE1[0], "typing", -31, 0.0), (ROW_CHECK[2], "tick", -29, 0.0),
    (HOOK_OUT[0], "whoosh", -27, 0.0), (MASCOT_IN[1], "pop", -27, 0.45), (SAVE_CLICK, "click", -25, 0.55),
    (C_CH1, "whoosh", -26, 0.0), (C_TK1, "whoosh", -27, 0.0), (OFFICIAL, "pop", -27, 0.2),
    (C_SP2, "whoosh", -27, 0.0), (TYPE2[0], "typing", -31, 0.0),
    (ROW2[0], "pop", -29, 0.0), (ROW2[1], "pop", -29, 0.0), (ROW2[2], "pop", -29, 0.0), (PICKED, "ding", -28, 0.0),
    (C_CH2, "whoosh", -26, 0.0), (C_TK2, "whoosh", -27, 0.0), (PUSH2[0], "whoosh", -28, 0.0),
    (PROF_ROW[0], "pop", -29, -0.2), (PROF_ROW[2], "pop", -29, 0.2),
    (LEARNED, "ding", -28, 0.0), (C_SP3, "whoosh", -27, 0.0), (ADD1[0], "typing", -31, 0.0),
    (IMPROVED, "pop", -28, 0.0), (C_CH3, "whoosh", -26, 0.0), (C_TK3, "whoosh", -27, 0.0),
    (C_SP4, "whoosh", -27, 0.0), (CLAUDE_NODE, "pop", -28, -0.2), (STRIKE_ALL, "sweep", -29, -0.2),
    (FOUND, "ding", -28, 0.1), (C_TK4, "pop", -27, 0.0), (TG_OPEN[0], "whoosh", -27, 0.0),
    (TG_LOGO, "pop", -28, 0.4), (FREE, "clunk", -26, 0.2), (TG_CLICK, "click", -26, -0.2),
    (KEYWORD, "pop", -26, 0.0)]

# ---------------------------------------------------------------- look
WHITE = (255, 255, 255)
INK = (11, 15, 17)
GREY = (108, 114, 122)
LIGHT_GREY = (232, 235, 239)
ACCENT = (0, 131, 252)            # the reference's blue (#0083FC ≈ Apple system blue)
ACCENT_DK = (84, 168, 255)        # the same blue lifted for dark surfaces
BEAM = (170, 214, 255)
SEL = (189, 220, 255)             # text selection
GREEN = (52, 199, 89)
RED = (255, 69, 58)
TG = (42, 171, 238)               # Telegram
TG_LINK = (36, 129, 204)
CLAUDE_OR = (217, 119, 87)
TERM_BG = (15, 15, 17)
TERM_ROW = (26, 26, 31)
TERM_TXT = (232, 232, 235)
TERM_DIM = (138, 138, 147)
CHAPTER_BG = (253, 253, 253)
YEL_TOP, YEL = (255, 253, 223), (252, 237, 81)

SPLIT_BOX = (117.0, 240.0, 846.0)          # x, top, width (heights come from each card)
HOOK_BOX = (160.0, 1130.0, 760.0)          # intro: the terminal sits low over his chest, on his own video
CH_SHIFT = 270.0                           # the chapter block is centred (user: "make it located in the middle")
CH_BOX = (117.0, 525.0 + CH_SHIFT, 846.0)
TAKE_CY = 900.0                            # takeover cards are centred on this line; the caption goes under
TAKE_X, TAKE_W = 90.0, 900.0
WIN = (78.0, 1300.0, 924.0)                # the rounded window his footage sits in (runs off the bottom)
WIN_R = 60.0
CAP_SPLIT = 1045.0                         # caption centre line in the split layout

# his footage in the split window at 1:1, his own framing (user: "my head is very big, not that close a shot")
S_SPLIT = 1.0
RAW_EDGE = 500.0                           # source row that sits on the window's top edge (just above the brows)
OX_SPLIT = 540 - 554 * S_SPLIT
OY_SPLIT = WIN[1] - RAW_EDGE * S_SPLIT
CAP_FULL = 1000.0                          # captions on his full video sit below the neck (user)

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
    [(2, [1]), (2, [1]), (3, [1, 2])],
    [(2, [], [0]), (2, [1]), (2, [0, 1])],
    [(2, []), (3, [])],
    [(2, []), (1, [0]), (2, [0]), (1, []), (2, []), (2, []), (2, [0]), (2, [1]), (1, []), (1, [0]), (1, [0]),
     (1, [0]), (2, [1])],
    [(2, []), (2, [])],
    [(2, []), (2, []), (2, [1]), (2, [0]), (2, [1]), (1, []), (3, [0]), (2, []), (1, [0]), (2, []), (1, [0]),
     (2, [0])],
    [(2, []), (1, []), (3, []), ("SPECIAL", 3)],
    [(2, []), (2, [0, 1]), (2, [0]), (2, [1]), (1, []), (2, [])],
    [(2, []), (2, []), (3, [], [2]), (2, []), (2, [0]), (3, [0])],
    [(3, [1]), (2, []), (2, [0]), (1, [0]), (2, [])],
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
HOOK_H = 460.0
PLUG = {"A": ("claude-code-setup", "by Anthropic", ["Finds and sets up the MCP servers, skills", "and subagents your project needs."],
              ["MCP", "Skills", "Subagents"]),
        "B": ("task-observer", "Claude Code plugin", ["Learns how you work and keeps", "improving your skills over time."],
              ["Skills", "Profile"]),
        "C": ("graphify", "Claude Code plugin", ["Turns your whole codebase into a", "knowledge graph for Claude."],
              ["Codebase", "Graph"])}
PLUG_H = 440.0
NAMES3 = ["claude-code-setup", "task-observer", "graphify"]


def card_hook(c, t):
    card_frame(c, 846, HOOK_H, t, dark=True, title="claude — ~/my-app")
    term_head(c, 68, t)
    s, typing = typed("/plugin install", t, TYPE1)
    text(c, ">", 30, 198, "mono", 22, TERM_DIM)
    text(c, s, 58, 198, "mono", 22, TERM_TXT)
    if t < INSTALLING + 0.2:
        caret(c, 58 + tw(s, "mono", 22), 198, 22, t, on=typing)
    if t >= INSTALLING:
        a = fade(t, INSTALLING)
        done = t >= INSTALLED
        c.drawCircle(38, 232, 6, paint(GREEN if done else ACCENT_DK, a))
        text(c, "3 plugins installed" if done else "Installing 3 plugins…", 56, 239, "mono", 20,
             TERM_TXT if done else TERM_DIM, a)
    for i, (name, t_in) in enumerate(zip(NAMES3, ROWS_IN)):
        if t < t_in:
            continue
        k = ease_out_cubic(clamp((t - t_in) / 0.24))
        y = 262 + i * 58 + 18 * (1 - k)
        c.save()
        c.saveLayer(None, skia.Paint(Alphaf=smooth(k)))
        c.drawRRect(rrect(24, y, 798, 48, 10), paint(TERM_ROW))
        c.drawCircle(52, y + 24, 14, paint(ACCENT))
        ctext(c, str(i + 1), 52, y + 31, "uisb", 18, WHITE)
        text(c, name, 82, y + 31, "mono", 21, TERM_TXT)
        if t < ROW_CHECK[i]:
            spinner(c, 790, y + 24, 11, t, TERM_DIM)
        else:
            check_badge(c, t, ROW_CHECK[i], 790, y + 24, 14)
        c.restore()
        c.restore()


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


def reels_ui(c, t):
    """his own video dressed as an Instagram Reel: header, action column, account row, progress bar"""
    k = ease_out_cubic(prog(t, REELS_IN))
    if k <= 0:
        return
    a = smooth(k)
    dx = 70 * (1 - k)
    x = REELS_X + dx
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
        text(c, "Xondamir Xolmurodov", 134, 1765, "bold", 31, WHITE)
        text(c, "Veb koderlar uchun 3 ta plagin…  koʻproq", 46, 1830, "ui", 27, WHITE, 0.92)
    shadowed(c, _acct, a)
    c.drawRect(skia.Rect.MakeXYWH(0, 1904, W, 5), paint(WHITE, 0.30 * a))
    c.drawRect(skia.Rect.MakeXYWH(0, 1904, W * t / END, 5), paint(WHITE, 0.95 * a))


def mascot_pose(t):
    """(x, feet_y, sx, sy): hop in on an arc, squash on landing, bob, jump on the click"""
    k = prog(t, MASCOT_IN)
    x = lerp(W + 180, MASCOT_AT[0], ease_out_cubic(k))
    y = MASCOT_AT[1] - 240 * math.sin(math.pi * k) * (1 - k * 0.15)
    sx = sy = 1.0
    if t >= MASCOT_IN[1]:
        q = bump(t, MASCOT_IN[1], 1.0, 0.18)
        sx, sy = 1 + 0.12 * q, 1 - 0.16 * q
        y = MASCOT_AT[1] - 4 * math.sin((t - MASCOT_IN[1]) * 5.0)
    if t >= SAVE_CLICK:
        j = clamp((t - SAVE_CLICK) / 0.34)
        y -= 90 * math.sin(math.pi * j)
        st = math.sin(math.pi * j)
        sx, sy = sx * (1 - 0.06 * st), sy * (1 + 0.08 * st)
        if j >= 1:
            q = bump(t, SAVE_CLICK + 0.34, 1.0, 0.16)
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


def laptop_point(t):
    x, y, _, _ = mascot_pose(t)
    w = MASCOT_H * image("mascot").width() / image("mascot").height()
    return x + w * 0.30, y - MASCOT_H * 0.22


def reels_cursor(c, t):
    if not (CUR_IN[0] <= t < CUR_OUT[1]):
        return
    start = laptop_point(t)
    if t < CUR_IN[1]:
        k = ease_out_cubic(prog(t, CUR_IN))
        x, y = bezier(start, (lerp(start[0], SAVE_TIP[0], 0.4), SAVE_TIP[1] - 90), SAVE_TIP, k)
        grow = lerp(0.35, 1.0, ease_out_back(clamp(k * 1.6), 2.0))
    elif t < CUR_OUT[0]:
        x, y = SAVE_TIP
        grow = 1.0
    else:
        k = ease_in_cubic(prog(t, CUR_OUT))
        x, y = SAVE_TIP[0] + 60 * k, SAVE_TIP[1] + 140 * k
        grow = 1.0
    sc = grow * (1.0 - 0.15 * keyframes(t, [(SAVE_CLICK - 0.01, 0), (SAVE_CLICK + 0.05, 1), (SAVE_CLICK + 0.15, 0)]))
    a = smooth((t - CUR_IN[0]) / 0.06) * (1 - smooth((t - (CUR_OUT[1] - 0.12)) / 0.12))
    draw_cursor(c, x, y, sc, a)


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


def plugin_icon(c, which, x, y, s, t):
    c.drawRRect(rrect(x, y + 4, s, s, s * 0.23), blur_paint((0, 0, 0), 0.18, 8))
    if which == "A":
        c.drawRRect(rrect(x, y, s, s, s * 0.23), paint(WHITE))
        c.drawRRect(rrect(x, y, s, s, s * 0.23), stroke((226, 229, 233), 1.5))
        draw_img(c, "claude", x + s / 2, y + s / 2, s * 0.74)
    elif which == "B":
        c.drawRRect(rrect(x, y, s, s, s * 0.23), paint((20, 20, 24)))
        cx, cy = x + s / 2, y + s / 2
        p = skia.Path()
        p.moveTo(cx - s * 0.32, cy)
        p.quadTo(cx, cy - s * 0.30, cx + s * 0.32, cy)
        p.quadTo(cx, cy + s * 0.30, cx - s * 0.32, cy)
        c.drawPath(p, stroke(WHITE, s * 0.05))
        blink = 1.0 - bump(t, 16.40, 0.85, 0.22)
        c.drawCircle(cx, cy, s * 0.11 * blink + 0.5, paint(ACCENT_DK))
    else:
        c.drawRRect(rrect(x, y, s, s, s * 0.23), paint(ACCENT))
        pts = [(0.30, 0.34), (0.70, 0.28), (0.52, 0.66), (0.24, 0.72), (0.78, 0.70)]
        pts = [(x + s * u, y + s * v) for u, v in pts]
        for i, j in ((0, 1), (0, 2), (1, 2), (2, 3), (2, 4)):
            c.drawLine(*pts[i], *pts[j], stroke(WHITE, s * 0.035, 0.9))
        for px, py in pts:
            c.drawCircle(px, py, s * 0.075, paint(WHITE))


def card_plugin(c, t, which, accent=ACCENT):
    name, by, desc, chips = PLUG[which]
    card_frame(c, 846, PLUG_H, t, accent=accent, title="Claude Code  ·  Plugins")
    plugin_icon(c, which, 40, 86, 104, t)
    text(c, name, 168, 132, "uisb", 40, INK)
    if which == "A":
        sweep_hl(c, 164, 146, tw(by, "ui", 25) + 10, 34, t, HL_ANTH)
    text(c, by, 168, 172, "ui", 25, GREY)
    if which == "A" and t >= OFFICIAL:
        s, a = pop_k(t, OFFICIAL)
        x0 = 168 + tw(name, "uisb", 40) + 18
        wd = tw("Official", "uisb", 22) + 2 * 16 + 22
        scaled(c, x0 + wd / 2, 117, s, a, lambda: pill(c, x0, 96, "Official", "uisb", 22, ACCENT, WHITE, icon="check",
                                                       padx=16, h=42, glow=True))
        ring(c, t, OFFICIAL + 0.08, (x0, 96, wd, 42), ACCENT, 26)
    for i, line in enumerate(desc):
        text(c, line, 40, 258 + i * 40, "ui", 28, (40, 44, 50))
    c.drawRRect(rrect(40, 346, 148, 52, 26), paint(accent))
    ctext(c, "Install", 114, 381, "uisb", 23, WHITE)
    x = 206
    for ch in chips:
        w = tw(ch, "uim", 20) + 32
        c.drawRRect(rrect(x, 351, w, 42, 21), paint(LIGHT_GREY))
        text(c, ch, x + 16, 378, "uim", 20, (70, 76, 84))
        x += w + 10


SETUP_H = 682.0
ROWS_SETUP = [("MCP servers", "github · postgres · playwright"), ("Skills", "frontend-design · testing"),
              ("Subagents", "code-reviewer · test-runner")]


def card_setup(c, t):
    card_frame(c, 846, SETUP_H, t, dark=True, title="claude — ~/my-app")
    term_head(c, 70, t)
    s, typing = typed("/claude-code-setup", t, TYPE2)
    text(c, ">", 30, 206, "mono", 22, TERM_DIM)
    text(c, s, 58, 206, "mono", 22, TERM_TXT)
    if t < ANALYZE + 0.1:
        caret(c, 58 + tw(s, "mono", 22), 206, 22, t, on=typing)
    if t >= ANALYZE:
        a = fade(t, ANALYZE)
        if t < ANALYZED:
            spinner(c, 38, 243, 7, t, CLAUDE_OR, a)
            text(c, "Analyzing your project…", 56, 250, "mono", 20, TERM_DIM, a)
        else:
            c.drawCircle(38, 243, 6, paint(GREEN))
            text(c, "Analyzed your project", 56, 250, "mono", 20, TERM_TXT)
    if t >= DETECT:
        text(c, "└ Next.js · TypeScript · Postgres", 56, 284, "mono", 19, TERM_DIM, fade(t, DETECT))
    if t >= RECO:
        text(c, "Recommended for this project:", 30, 334, "mono", 21, TERM_TXT, fade(t, RECO))
    for i, ((lab, val), t_in) in enumerate(zip(ROWS_SETUP, ROW2)):
        if t < t_in:
            continue
        k = ease_out_cubic(clamp((t - t_in) / 0.24))
        y = 356 + i * 80 + 16 * (1 - k)
        c.save()
        c.saveLayer(None, skia.Paint(Alphaf=smooth(k)))
        on = t >= CHK2[i]
        c.drawRRect(rrect(24, y, 798, 66, 12), paint(TERM_ROW))
        if on:
            c.drawRRect(rrect(24, y, 798, 66, 12), stroke(ACCENT_DK, 1.6, smooth((t - CHK2[i]) / 0.15)))
        text(c, lab, 46, y + 30, "mono", 19, ACCENT_DK)
        text(c, val, 46, y + 55, "mono", 18, TERM_TXT)
        c.drawCircle(788, y + 33, 15, stroke((80, 80, 90), 2))
        check_badge(c, t, CHK2[i], 788, y + 33, 16)
        c.restore()
        c.restore()
    if t >= PICKED:
        s, a = pop_k(t, PICKED)
        wd = tw("7 ta tanlandi", "uisb", 24) + 36 + 24
        scaled(c, 30 + wd / 2, 628, s, a, lambda: pill(c, 30, 604, "7 ta tanlandi", "uisb", 24, ACCENT, WHITE,
                                                      icon="check", h=48, glow=True))


PROF_H = 700.0
BARS = [0.15, 0.1, 0.08, 0.05, 0.05, 0.08, 0.2, 0.35, 0.5, 0.6, 0.55, 0.45, 0.4, 0.5, 0.6, 0.55, 0.5, 0.62, 0.75,
        0.9, 1.0, 0.95, 0.7, 0.35]


def chips_row(c, t, t0, items, x, y, step=0.12, size=23, fill=(237, 243, 255), ink=(20, 70, 160)):
    for i, s in enumerate(items):
        ti = t0 + i * step
        if t < ti:
            break
        w = tw(s, "uim", size) + 36
        k, a = pop_k(t, ti, 0.24, 0.6)
        scaled(c, x + w / 2, y + 23, k, a, lambda s=s, x=x, w=w: (
            c.drawRRect(rrect(x, y, w, 46, 23), paint(fill)), text(c, s, x + 18, y + 31, "uim", size, ink)))
        x += w + 12


def card_profile(c, t):
    card_frame(c, 846, PROF_H, t, title="task-observer")
    plugin_icon(c, "B", 40, 80, 64, t)
    text(c, "Claude sizni oʻrganmoqda", 124, 124, "uisb", 31, INK)
    pulse = 0.55 + 0.45 * math.sin(t * 6)
    c.drawCircle(702, 112, 6, paint(GREEN, pulse))
    text(c, "kuzatmoqda", 716, 120, "ui", 20, GREY)
    labels = ["Qanday ishlaysiz", "Qachon", "Qaysi tonda"]
    ys = [176, 300, 470]
    for i, (lab, y, t_in) in enumerate(zip(labels, ys, PROF_ROW)):
        a = 0.35 + 0.65 * fade(t, t_in - 0.02)
        text(c, lab, 40, y + 22, "uisb", 22, GREY, a)
    chips_row(c, t, PROF_ROW[0], ["avval reja", "kichik commitlar", "TypeScript"], 40, 214)
    # when: 24 bars by hour, rising in a wave
    base, x0, bw = 432, 40, 22.0
    for i, v in enumerate(BARS):
        k = ease_out_cubic(clamp((t - PROF_ROW[1] - i * 0.012) / 0.30))
        if k <= 0:
            continue
        h = 78 * v * k
        c.drawRRect(rrect(x0 + i * 31.5, base - h, bw, h, 4), paint(ACCENT if v > 0.7 else (178, 208, 255)))
    if t >= PROF_ROW[1] + 0.35:
        k, a = pop_k(t, PROF_ROW[1] + 0.35, 0.24, 0.6)
        scaled(c, 690, 336, k, a, lambda: pill(c, 600, 314, "kechqurun", "uim", 21, (237, 243, 255), (20, 70, 160), h=44))
    chips_row(c, t, PROF_ROW[2], ["qisqa", "doʻstona", "oʻzbekcha + English"], 40, 508)
    # learning bar
    if t >= LEARN[0] - 0.3:
        a = fade(t, LEARN[0] - 0.3, 0.2)
        k = ease_in_out_cubic(prog(t, LEARN))
        done = t >= LEARNED
        lab = "Toʻliq oʻrganildi" if done else f"Oʻrganilmoqda…  {int(round(k * 100))} %"
        if done:
            check_mark(c, 52, 600, 26, GREEN, a)
        text(c, lab, 76 if done else 40, 609, "uisb", 23, GREEN if done else INK, a)
        c.drawRRect(rrect(40, 628, 766, 16, 8), paint(LIGHT_GREY, a))
        c.drawRRect(rrect(40, 628, max(16, 766 * k), 16, 8), paint(GREEN if done else ACCENT, a))


DIFF_H = 682.0
CODE = [("---", "dim"), ("name: frontend-design", "txt"), ("description: Build UI the way I like it", "txt"),
        ("---", "dim"), ("", "txt"), ("## Rules", "acc"), ("- Explain every step in detail", "old"),
        ("+ Keep answers short", "add1"), ("+ Match my casual tone", "add2"), ("- Use Tailwind for styling", "txt")]


def card_diff(c, t):
    card_frame(c, 846, DIFF_H, t, dark=True, title="")
    # title with the file name highlight
    ttl = "skills / frontend-design / SKILL.md"
    tx = 423 - tw(ttl, "uim", 20) / 2
    sw = tw("SKILL.md", "uim", 20)
    sweep_hl(c, tx + tw(ttl, "uim", 20) - sw - 5, 14, sw + 10, 28, t, HL_SKILL, rgb=(40, 90, 170))
    text(c, ttl, tx, 35, "uim", 20, (170, 170, 178))
    # version + auto pills
    vx = 730
    c.drawRRect(rrect(vx, 74, 86, 40, 20), paint((28, 60, 110)))
    c.save()
    c.clipRRect(rrect(vx, 74, 86, 40, 20), skia.ClipOp.kIntersect, True)
    ver = 1 + sum(t >= v for v in VER)
    for v_t, frm in zip(VER, (1, 2)):
        pass
    k = 0.0
    for v_t in VER:
        if v_t <= t < v_t + 0.18:
            k = ease_out_cubic((t - v_t) / 0.18)
    if k > 0:
        text(c, f"v{ver - 1}", vx + 26, 101 - 34 * k, "uisb", 21, WHITE, 1 - k)
        text(c, f"v{ver}", vx + 26, 101 + 34 * (1 - k), "uisb", 21, WHITE, k)
    else:
        text(c, f"v{ver}", vx + 26, 101, "uisb", 21, WHITE)
    c.restore()
    if t >= AUTO:
        s, a = pop_k(t, AUTO)
        wd = tw("avtomatik", "uim", 20) + 64

        def _auto():
            c.drawRRect(rrect(vx - wd - 12, 74, wd, 40, 20), paint((32, 32, 38)))
            ang = (t - AUTO) * 300
            cx, cy = vx - wd + 14, 94
            p = skia.Path()
            p.addArc(skia.Rect.MakeXYWH(cx - 9, cy - 9, 18, 18), ang, 290)
            c.drawPath(p, stroke(ACCENT_DK, 3, StrokeCap=skia.Paint.kRound_Cap))
            text(c, "avtomatik", vx - wd + 30, 101, "uim", 20, TERM_TXT)
        scaled(c, vx - wd / 2 - 12, 94, s, a, _auto)
    # code with a gutter
    y = 162
    n = 1
    for line, kind in CODE:
        if kind == "add1" and t < ADD1[0]:
            continue
        if kind == "add2" and t < ADD2[0]:
            continue
        if kind in ("add1", "add2"):
            span = ADD1 if kind == "add1" else ADD2
            s, _ = typed(line, t, span)
            c.drawRect(skia.Rect.MakeXYWH(0, y - 27, 846, 38), paint((24, 60, 36), fade(t, span[0], 0.08)))
            text(c, f"{n:>2}", 24, y, "mono", 18, (90, 140, 100))
            text(c, s, 70, y, "mono", 21, (120, 230, 140))
        elif kind == "old":
            red = t >= STRIKE_OLD
            if red:
                c.drawRect(skia.Rect.MakeXYWH(0, y - 27, 846, 38), paint((70, 24, 26), fade(t, STRIKE_OLD, 0.08)))
            text(c, f"{n:>2}", 24, y, "mono", 18, (140, 90, 90) if red else (90, 90, 98))
            text(c, line, 70, y, "mono", 21, (255, 120, 112) if red else TERM_TXT)
            if red:
                k = ease_out_cubic(prog(t, (STRIKE_OLD, STRIKE_OLD + 0.18)))
                c.drawLine(70, y - 7, 70 + tw(line, "mono", 21) * k, y - 7, stroke((255, 120, 112), 2.4))
        else:
            rgb = {"dim": TERM_DIM, "txt": TERM_TXT, "acc": ACCENT_DK}[kind]
            text(c, f"{n:>2}", 24, y, "mono", 18, (90, 90, 98))
            text(c, line, 70, y, "mono", 21, rgb)
        y += 44
        n += 1
    if t >= IMPROVED:
        s, a = pop_k(t, IMPROVED)
        wd = tw("↑  yaxshilandi", "uisb", 24) + 36
        scaled(c, 30 + wd / 2, 628, s, a, lambda: pill(c, 30, 604, "↑  yaxshilandi", "uisb", 24, GREEN, WHITE, h=48,
                                                      glow=True))


GRAPH_H = 682.0
FILES = ["app/page.tsx", "api/auth.ts", "lib/db.ts", "lib/session.ts", "ui/Navbar.tsx", "ui/Button.tsx",
         "hooks/useUser.ts", "utils/format.ts", "types/user.ts", "package.json"]
NODES = {0: (560, 150), 1: (735, 455), 2: (760, 585), 3: (585, 440), 4: (430, 215), 5: (400, 345),
         6: (500, 300), 7: (700, 225), 8: (620, 585), 9: (440, 560)}
EDGES_G = [(0, 4), (0, 6), (0, 7), (4, 5), (6, 3), (3, 1), (1, 2), (3, 2), (6, 8), (1, 8), (0, 9), (5, 9)]
CLAUDE_XY = (372, 470)
PATH_NODES = [6, 3, 1]          # Claude -> useUser -> session -> auth


def node_pos(i, t):
    """file row -> graph node: each flies on its own stagger"""
    row = (52, 112 + i * 52)
    k = ease_in_out_cubic(clamp((t - FLY - i * 0.07) / 0.42))
    return lerp(row[0] + 230, NODES[i][0], k), lerp(row[1] - 7, NODES[i][1], k), k


def card_graph(c, t, part):
    card_frame(c, 846, GRAPH_H, t, dark=True, title="graphify — ~/my-app")
    split = part == "split"
    # file tree
    tree_a = 0.28 if split else (1.0 - 0.6 * smooth((t - FLY - 0.5) / 0.6))
    if split and t >= READ_ALL:
        tree_a = 0.28 - 0.1 * fade(t, STRIKE_ALL)
    scan_k = prog(t, SCAN)
    for i, f in enumerate(FILES):
        y = 112 + i * 52
        lit = 0 < scan_k < 1 and abs(scan_k * 10 - i - 0.5) < 0.9
        if lit:
            c.drawRRect(rrect(16, y - 30, 300, 42, 8), paint((32, 54, 92), tree_a))
        dot_t = DOTS + i * 0.035
        if t >= dot_t or split:
            c.drawCircle(34, y - 9, 6, paint(ACCENT_DK, tree_a * (fade(t, dot_t, 0.08) if not split else 1)))
        text(c, f, 50, y, "mono", 19, TERM_TXT, tree_a)
    c.drawRect(skia.Rect.MakeXYWH(330, 70, 1.2, 580), paint((44, 44, 50)))
    if split and t >= READ_ALL:
        a = fade(t, READ_ALL)
        ctext(c, "barcha fayllarni oʻqish", 168, 642, "uisb", 22, (255, 120, 112), a)
        k = ease_out_cubic(prog(t, (STRIKE_ALL, STRIKE_ALL + 0.22)))
        if k > 0:
            c.drawLine(24, 360, 24 + 290 * k, 360 - 230 * k, stroke(RED, 6, StrokeCap=skia.Paint.kRound_Cap))
            c.drawLine(24, 130, 24 + 290 * k, 130 + 230 * k, stroke(RED, 6, StrokeCap=skia.Paint.kRound_Cap))
    # graph
    path_k = ease_in_out_cubic(prog(t, PATH)) if split else 0.0
    dim = 1.0 - 0.6 * smooth(path_k * 3) if split else 1.0
    pos = {i: node_pos(i, t if not split else FLY + 9) for i in range(len(FILES))}
    for n_, (i, j) in enumerate(EDGES_G):
        ek = ease_in_out_cubic(clamp((t - EDGES[0] - n_ * 0.06) / 0.25)) if not split else 1.0
        if ek <= 0:
            continue
        (x1, y1, _), (x2, y2, _) = pos[i], pos[j]
        c.drawLine(x1, y1, lerp(x1, x2, ek), lerp(y1, y2, ek), stroke((96, 112, 140), 2.2, 0.85 * dim))
    if split and t >= CLAUDE_NODE:
        s, a = pop_k(t, CLAUDE_NODE)
        # the found path, drawn on along Claude -> nodes
        pts = [CLAUDE_XY] + [NODES[i] for i in PATH_NODES]
        total = len(pts) - 1
        for k in range(total):
            kk = clamp(path_k * total - k)
            if kk <= 0:
                continue
            (x1, y1), (x2, y2) = pts[k], pts[k + 1]
            c.drawLine(x1, y1, lerp(x1, x2, kk), lerp(y1, y2, kk), blur_paint(ACCENT_DK, 0.7, 6))
            c.drawLine(x1, y1, lerp(x1, x2, kk), lerp(y1, y2, kk), stroke(ACCENT_DK, 4, StrokeCap=skia.Paint.kRound_Cap))

        def _claude():
            c.drawCircle(*CLAUDE_XY, 34, blur_paint(CLAUDE_OR, 0.45, 12))
            c.drawCircle(*CLAUDE_XY, 32, paint(WHITE))
            draw_img(c, "claude", CLAUDE_XY[0], CLAUDE_XY[1], 46)
        scaled(c, CLAUDE_XY[0], CLAUDE_XY[1], s, a, _claude)
    for i in range(len(FILES)):
        x, y, k = pos[i]
        if k <= 0 and not split:
            continue
        on_path = split and i in PATH_NODES[1:] and path_k >= (PATH_NODES.index(i) + 0.9) / len(PATH_NODES)
        pulse = 1.0 + (bump(t, PULSE_ALL + i * 0.04, 0.45, 0.30) if split else 0.0)
        a_n = (dim if not on_path else 1.0) if split else smooth(k * 3)
        rgb = ACCENT_DK if (on_path or not split) else (150, 170, 200)
        if on_path:
            c.drawCircle(x, y, 22, blur_paint(ACCENT_DK, 0.6, 10))
            c.drawCircle(x, y, 20, stroke(ACCENT_DK, 2.4))
        c.drawCircle(x, y, 12 * pulse, paint(rgb, a_n))
        lab = FILES[i].split("/")[-1]
        text(c, lab, x + 20, y + 7, "mono", 16, TERM_TXT if (on_path or not split) else (170, 175, 186),
             a_n * (smooth((k - 0.7) / 0.3) if not split else 1.0))
    if not split and t >= GRAPH_OK:
        s, a = pop_k(t, GRAPH_OK)
        wd = tw("graph.json tayyor", "uisb", 23) + 36 + 23
        scaled(c, 560 + wd / 2, 628, s, a, lambda: pill(c, 560, 605, "graph.json tayyor", "uisb", 23, ACCENT, WHITE,
                                                       icon="check", h=46, glow=True))
    if split and t >= FOUND:
        s, a = pop_k(t, FOUND)
        wd = tw("2 ta fayl topildi", "uisb", 23) + 36 + 23
        scaled(c, 560 + wd / 2, 628, s, a, lambda: pill(c, 560, 605, "2 ta fayl topildi", "uisb", 23, ACCENT, WHITE,
                                                       icon="check", h=46, glow=True))


TG_H = 760.0


def chain_icon(c, cx, cy, s, rgb):
    for dx in (-0.22, 0.22):
        c.save()
        c.translate(cx + dx * s, cy)
        c.rotate(-40)
        c.drawRRect(rrect(-s * 0.32, -s * 0.16, s * 0.64, s * 0.32, s * 0.16), stroke(rgb, s * 0.085))
        c.restore()


TG_BG = (18, 24, 31)            # sampled from creatives/telegram-channel.png (Telegram dark theme)
TG_PANEL = (26, 34, 44)
TG_ROW = (33, 43, 56)
TG_LINK_DK = (120, 186, 244)
TG_SUB = (139, 152, 166)
TG_TXT = (238, 242, 246)


def card_tg(c, t):
    """his real channel (creatives/telegram-channel.png) in Telegram's dark theme: the channel bar, then a new post
    with the three plugins as link previews (their own icons), BEPUL stamp, a tap on the first link"""
    card_frame(c, 846, TG_H, t, accent=TG, chrome=False, fill=TG_BG)
    rr = rrect(0, 0, 846, TG_H, 21)
    c.save()
    c.clipRRect(rr, skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, 846, 112), paint(TG_PANEL))
    p = skia.Path()
    p.moveTo(44, 38)
    p.lineTo(28, 56)
    p.lineTo(44, 74)
    c.drawPath(p, stroke(TG_LINK_DK, 4, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))
    draw_img(c, "tg_avatar", 108, 56, 76)
    name = "Xondamir Xolmurodov"
    sweep_hl(c, 158, 22, tw(name, "uisb", 31) + 14, 44, t, TG_NAME, rgb=(38, 84, 140))
    text(c, name, 165, 54, "uisb", 31, TG_TXT)
    text(c, "2 177 subscribers", 165, 89, "ui", 22, TG_SUB)
    if t >= TG_POST:
        k = ease_out_back(clamp((t - TG_POST) / 0.34), 1.3)
        bx, by, bw, bh = 40, 148 + 260 * (1 - k), 766, 584
        c.saveLayer(None, skia.Paint(Alphaf=smooth((t - TG_POST) / 0.12)))
        c.drawRRect(rrect(bx, by, bw, bh, 22), paint(TG_PANEL))
        text(c, "Veb koderlar uchun 3 ta plagin", bx + 30, by + 58, "uisb", 31, TG_TXT)
        text(c, "Hammasi bepul, havolalar pastda:", bx + 30, by + 98, "ui", 23, TG_SUB)
        for i, (which, t_in) in enumerate(zip("ABC", TG_ROWS)):
            if t < t_in:
                continue
            kk = ease_out_cubic(clamp((t - t_in) / 0.22))
            y = by + 126 + i * 136 + 14 * (1 - kk)
            c.save()
            c.saveLayer(None, skia.Paint(Alphaf=smooth(kk)))
            row = rrect(bx + 22, y, bw - 44, 118, 16)
            c.drawRRect(row, paint(TG_ROW))
            if i == 0 and t >= TG_CLICK:
                rk = clamp((t - TG_CLICK) / 0.45)
                c.save()
                c.clipRRect(row, skia.ClipOp.kIntersect, True)
                c.drawRRect(row, paint(TG, 0.16 * smooth(rk * 3)))
                c.drawCircle(bx + 420, y + 59, 40 + 520 * ease_out_cubic(rk), paint(TG, 0.30 * (1 - rk)))
                c.restore()
            plugin_icon(c, which, bx + 42, y + 19, 80, t)
            text(c, NAMES3[i], bx + 144, y + 54, "uisb", 29, TG_LINK_DK)
            text(c, "Claude Code plugin", bx + 144, y + 90, "ui", 21, TG_SUB)
            c.restore()
            c.restore()
        text(c, "21:00", bx + bw - 80, by + bh - 20, "ui", 18, TG_SUB)
        c.restore()
    c.restore()
    if t >= TG_LOGO:
        s, a = pop_k(t, TG_LOGO, 0.30, 0.4)
        scaled(c, 786, 56, s, a, lambda: (c.drawCircle(786, 60, 36, blur_paint((0, 0, 0), 0.35, 8)),
                                           draw_img(c, "telegram", 786, 56, 72)))
    if t >= FREE:
        u = clamp((t - FREE) / 0.22)
        s = lerp(1.7, 1.0, ease_out_cubic(u)) * (1 + bump(t, FREE + 0.22, 0.06, 0.18))
        a = smooth(u / 0.4)
        c.save()
        c.translate(640, 682)
        c.rotate(lerp(-22, -10, ease_out_cubic(u)))
        c.scale(s, s)
        wd = tw("BEPUL", "xb", 46) + 56
        c.drawRRect(rrect(-wd / 2, -40, wd, 80, 16), blur_paint(GREEN, 0.45 * a, 12))
        c.drawRRect(rrect(-wd / 2, -40, wd, 80, 16), paint(GREEN, a))
        ctext(c, "BEPUL", 0, 17, "xb", 46, WHITE, a)
        c.restore()


CARD_H = {"hook": HOOK_H, "A": PLUG_H, "B": PLUG_H, "C": PLUG_H, "setup": SETUP_H, "prof": PROF_H,
          "diff": DIFF_H, "graph": GRAPH_H, "tg": TG_H}


def draw_card(c, key, t, part=None):
    if key == "hook":
        card_hook(c, t)
    elif key in ("A", "B", "C"):
        card_plugin(c, t, key)
    elif key == "setup":
        card_setup(c, t)
    elif key == "prof":
        card_profile(c, t)
    elif key == "diff":
        card_diff(c, t)
    elif key == "graph":
        card_graph(c, t, part)
    elif key == "tg":
        card_tg(c, t)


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


# ---------------------------------------------------------------- chapter heading, hook title
CH_WORD = {"ch1": "Birinchisi", "ch2": "Ikkinchisi", "ch3": "Uchinchisi"}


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


def draw_chapter(c, t, seg, a=1.0):
    t0 = seg[0]
    head = "Plagin"
    ctext(c, head, 540, 345 + CH_SHIFT, "bold", 84, INK, a * fade(t, t0 + 0.03, 0.10))
    accent_box(c, CH_WORD[seg[3]], 540, 372 + CH_SHIFT, 92, t, (t0 + 0.10, t0 + 0.27), (t0 + 0.25, t0 + 0.40), a)


def draw_title(c, t):
    if t >= TITLE_OUT[1]:
        return
    a = 1 - smooth(prog(t, TITLE_OUT))
    words = "Veb koderlar ishlatishi shart".split()
    size = 76.0
    full = " ".join(words)
    while tw(full, "bold", size) > 980:
        size -= 1
    x = 540 - tw(full, "bold", size) / 2
    for wd, t_in in zip(words, TITLE_WORDS):
        text(c, wd, x, 178, "bold", size, WHITE, a * fade(t, t_in, 0.09), sh=0.6)
        x += tw(wd + " ", "bold", size)
    accent_box(c, "3 ta plagin", 540, 202, 96, t, BOX_GROW, BOX_TEXT, a)


# ---------------------------------------------------------------- captions
CAP_SIZE = 74.0


def caption_style(seg):
    lay = seg[2]
    if lay == "split":
        return CAP_SPLIT, INK, 0.0, False
    if lay == "white":
        return card_bottom(CH_BOX, PLUG_H) + 98, INK, 0.0, False
    if lay == "take":
        key = {"tk1": "A", "tk2": "prof", "tk3": "graph", "tk4": "tg"}[seg[3]]
        b = take_box(key)
        return b[1] + b[3] + 96, WHITE, 0.45, True
    return CAP_FULL, WHITE, 0.65, True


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


def draw_captions(c, t, seg):
    if seg[3] in ("cta",):
        return
    cy, ink, sh, dark = caption_style(seg)
    for ph in PHRASES:
        t0 = ph["words"][0][0] - 1 / FPS
        if not (t0 <= t < ph["end"]) or t0 < seg[0] - 0.02:      # a caption never crosses a cut
            continue
        if seg[3] == "cu1" and ph["words"][0][2] == "eng":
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


def yellow_shader(top, bottom):
    return skia.GradientShader.MakeLinear([skia.Point(0, top), skia.Point(0, bottom)], [col(YEL_TOP), col(YEL)])


def draw_close1(c, t):
    """"mana shu listdagi" -> "eng" (white serif italic) over "zoʻr plagin" (yellow, glowing)"""
    w_eng = SENTS[6][6]
    w_zor = SENTS[6][7]
    w_pl = SENTS[6][8]
    if t >= w_eng[0] - 1 / FPS:
        ctext(c, "eng", 540, 1016, "serif", 88, WHITE, fade(t, w_eng[0] - 1 / FPS), sh=0.6, halo=0.5)
    if t >= w_zor[0] - 1 / FPS:
        k = clamp((t - (w_zor[0] - 1 / FPS)) / 0.13)
        s = lerp(1.14, 1.0, ease_out_cubic(k))
        glow_k = smooth((t - w_zor[0]) / 0.22)
        words = "zoʻr" if t < w_pl[0] - 1 / FPS else "zoʻr plagin"
        size = 124
        wd = tw(words, "xb", size)

        def _d():
            text(c, words, 540 - wd / 2, 1146, "xb", size, YEL, smooth(k), sh=0.7, halo=0.6, glow=(YEL, 0.5 * glow_k),
                 shader=yellow_shader(1146 - size * 0.75, 1146))
        scaled(c, 540, 1106, s, 1.0, _d)


def draw_cta(c, t):
    if t >= KOMMENT:
        a = fade(t, KOMMENT)
        sh = skia.GradientShader.MakeLinear([skia.Point(0, 975), skia.Point(0, 1045)], [col(WHITE), col((206, 208, 214))])
        ctext(c, "kommentga", 540, 1043, "serif", 96, WHITE, a, sh=0.65, shader=sh, halo=0.5)
    if t >= KEYWORD:
        k = clamp((t - KEYWORD) / 0.13)
        s = lerp(1.16, 1.0, ease_out_cubic(k))
        glow_k = smooth((t - KEYWORD) / 0.24)
        size = 210
        word = "“UCH”"
        wd = tw(word, "xb", size)

        def _d():
            text(c, word, 540 - wd / 2, 1236, "xb", size, YEL, smooth(k), sh=0.7, halo=0.6, glow=(YEL, 0.55 * glow_k),
                 shader=yellow_shader(1236 - size * 0.74, 1236))
        scaled(c, 540, 1166, s, 1.0, _d)


# ---------------------------------------------------------------- scenes
def draw_split(c, t, seg, vid, frame, fi):
    c.drawImage(plate(), 0, 0)
    draw_window(c, vid, frame, fi)
    name = seg[3]
    if name == "sp2":
        a, sc = card_in(t, seg[0])
        place(c, SPLIT_BOX, SETUP_H, lambda cc: card_setup(cc, t), a=a, scale=sc)
    elif name == "sp3":
        a, sc = card_in(t, seg[0])
        place(c, SPLIT_BOX, DIFF_H, lambda cc: card_diff(cc, t), a=a, scale=sc)
    elif name == "sp4":
        a, sc = card_in(t, seg[0])
        place(c, SPLIT_BOX, GRAPH_H, lambda cc: card_graph(cc, t, "split"), a=a, scale=sc)
    draw_captions(c, t, seg)


def draw_white(c, t, seg):
    c.clear(col(CHAPTER_BG))
    draw_chapter(c, t, seg)
    key = {"ch1": "A", "ch2": "B", "ch3": "C"}[seg[3]]
    a, sc = card_in(t, seg[0] + 0.12)
    place(c, CH_BOX, PLUG_H, lambda cc: card_plugin(cc, t, key), a=a, scale=sc)
    draw_captions(c, t, seg)


def take_box(key):
    h = CARD_H[key] * TAKE_W / 846.0
    return TAKE_X, TAKE_CY - h / 2, TAKE_W, h


def take_cards(c, t, seg):
    """draws the takeover's card(s) on c; returns (x, y, w, h) of the card the backdrop is made from"""
    name = seg[3]
    if name in ("tk1", "tk2"):
        key = "A" if name == "tk1" else "B"
        tb = take_box(key)
        g = ease_out_cubic(prog(t, (seg[0], seg[0] + 0.30)))
        box = tuple(lerp(a, b, g) for a, b in zip(CH_BOX, tb[:3]))
        out = (box[0], box[1], box[2], PLUG_H * box[2] / 846.0)
        if name == "tk1" or t < PUSH2[1]:
            k = ease_in_out_cubic(prog(t, PUSH2)) if name == "tk2" else 0.0
            place(c, box, PLUG_H, lambda cc: card_plugin(cc, t, key), dx=-k * (W + 60))
        if name == "tk2" and t >= PUSH2[0]:
            k = ease_in_out_cubic(prog(t, PUSH2))
            pb = take_box("prof")
            place(c, pb[:3], PROF_H, lambda cc: card_profile(cc, t), dx=(1 - k) * (W + 60))
            if k > 0.5:
                out = pb
        return out
    if name == "tk3":
        b = take_box("graph")
        a, sc = card_in(t, seg[0])
        place(c, b[:3], GRAPH_H, lambda cc: card_graph(cc, t, "take"), a=a, scale=sc)
        return b
    b = take_box("tg")
    cx, cy = b[0] + b[2] / 2, TAKE_CY
    k_open = ease_out_cubic(prog(t, TG_OPEN))
    if t < TG_OPEN[1]:
        s_logo, a_logo = pop_k(t, C_TK4, 0.22, 0.4)
        a_logo *= 1 - smooth(prog(t, (TG_OPEN[0] + 0.06, TG_OPEN[1] - 0.04)))
        size = 230 * s_logo * (1 + 0.5 * k_open)
        if a_logo > 0.003:
            c.drawCircle(cx, cy + 8, size * 0.47, blur_paint((0, 0, 0), 0.4 * a_logo, 18))
            draw_img(c, "telegram", cx, cy, size, a_logo)
    if t >= TG_OPEN[0]:
        sc = lerp(0.16, 1.0, k_open) * (1 - bump(t, FREE + 0.02, 0.03, 0.26))
        a = smooth(prog(t, (TG_OPEN[0], TG_OPEN[0] + 0.12)))
        place(c, b[:3], TG_H, lambda cc: card_tg(cc, t), a=a, scale=sc)
    if TG_CUR[0] <= t < seg[1]:
        s = b[2] / 846.0
        tip = (b[0] + (40 + 430) * s, b[1] + (148 + 126 + 70) * s)
        start = (W + 40, b[1] + b[3] + 120)
        if t < TG_CUR[1]:
            k = ease_out_cubic(prog(t, TG_CUR))
            x, y = bezier(start, (lerp(start[0], tip[0], 0.5), tip[1] + 80), tip, k)
        else:
            x, y = tip
        scl = 1.0 - 0.15 * keyframes(t, [(TG_CLICK - 0.01, 0), (TG_CLICK + 0.05, 1), (TG_CLICK + 0.15, 0)])
        draw_cursor(c, x, y, scl, smooth((t - TG_CUR[0]) / 0.06))
    return b


def draw_take(c, t, seg):
    layer = skia.Surface(W, H)
    lc = layer.getCanvas()
    lc.clear(skia.ColorTRANSPARENT)
    box = take_cards(lc, t, seg)
    img = layer.makeImageSnapshot()
    if seg[3] in ("tk1", "tk2") and t < seg[0] + 0.14:
        k = smooth((t - seg[0]) / 0.13)
        c.clear(col(CHAPTER_BG))
        draw_chapter(c, t, (seg[0] - 2, seg[1], "white", "ch1" if seg[3] == "tk1" else "ch2"), a=1 - k)
        backdrop(c, img, box, k)
    else:
        backdrop(c, img, box)
    c.drawImage(img, 0, 0)
    draw_captions(c, t, seg)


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


def draw_full_scene(c, t, seg, vid):
    """his own video: the intro (title, terminal, then the Reel + critter + save), the close-up line, the CTA"""
    draw_full(c, vid)
    name = seg[3]
    if name == "hook":
        draw_title(c, t)
        if t < HOOK_OUT[1]:
            k = ease_in_cubic(prog(t, HOOK_OUT))
            a, sc = card_in(t, HOOK_CARD_IN)
            place(c, HOOK_BOX, HOOK_H, lambda cc: card_hook(cc, t), a=a * (1 - smooth(prog(t, HOOK_OUT))), scale=sc,
                  dy=k * 560)
        reels_ui(c, t)
        draw_mascot(c, t)
        save_toast(c, t)
        reels_cursor(c, t)
        draw_captions(c, t, seg)
    elif name == "cu1":
        draw_captions(c, t, seg)
        draw_close1(c, t)
    else:
        draw_cta(c, t)


# ---------------------------------------------------------------- motion blur windows
def _pop(t0, n=5, d=0.26):
    return (t0, t0 + d, n)


MOVES = [(*HOOK_OUT, 8), (*REELS_IN, 6), (*MASCOT_IN, 8), (SAVE_CLICK, SAVE_CLICK + 0.36, 6),
         (CUR_IN[0], CUR_IN[1], 6), (CUR_OUT[0], CUR_OUT[1], 6), (*TG_OPEN, 12), (C_TK4, C_TK4 + 0.22, 5),
         (TG_POST, TG_POST + 0.34, 8), (*TG_CUR, 6), (FREE, FREE + 0.26, 6), (C_TK1, C_TK1 + 0.30, 10),
         (C_TK2, C_TK2 + 0.30, 10), (*PUSH2, 12), _pop(OFFICIAL), _pop(PICKED), _pop(IMPROVED), _pop(GRAPH_OK),
         _pop(FOUND), _pop(CLAUDE_NODE), (FLY, FLY + 1.1, 6), _pop(KEYWORD, 4, 0.14),
         _pop(SENTS[6][7][0] - 0.04, 4, 0.14)] + [_pop(t0, 4, 0.24) for t0 in ROWS_IN + ROW2 + TG_ROWS]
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
