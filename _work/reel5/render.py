"""reel5 montage (sources/REELS/03.11/2.mp4, 35.90 s, 2160x3840 decoded at 1080x1920, 29.97 fps):
"trending AI videos made free with Claude" (the lemo-opuscar skill), after reference reel 7.

"Mana qanaqa qilib siz xuddi shunaqa, hozir trendda yurgan AI videolarni Claude bilan tekinga yaratasiz. Birinchi
 boʻlib siz Claudega mana bu skillni oʻrnatib olasiz. Chunki bu skillni ichida Claudega beriladigan oltmish olti xil
 video stil animatsiyalari yotibdi. Soʻngra oʻzingiz xohlayotgan stilni tanlab, qanaqa video xohlayotganingizni
 Claudega toʻliq tushuntirib berasiz. Va Claude videoni oʻzi yaratadi. Agar siz unga ElevenLabsni ulab qoʻysangiz,
 u bemalol sound effect va ovozli video qilib yaratib, sizga videoni toʻliq MP toʻrt formatda render ham qilib
 beradi. Man bu haqida toʻliq video darslik tayyorladim, darslikni tekinga olish uchun kommentga plyus belgisini
 qoʻysangiz, man sizga darslikni tashlab beraman."

Fifth reel in the REELS style (files/REELS_reference_learnings.md §12; kit from _work/reel3). Accent = the series
blue (reference 7 keeps it for this topic; the orange critters need the contrast). Beats follow reference 7: split
hook with the user's own example videos and two Claude critters on the title, the skill's GitHub page, the 66-style
gallery with tiles growing out of the grid, the Claude Code style question + prompt, one project window whose lanes
fill (story, boards, sfx, voice) and renders an MP4, ElevenLabs connect, the tutorial card, the "+" CTA + DM banner.
Scenario: motion_scenario.md.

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
SRC = f"{ROOT}/sources/REELS/03.11/2.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1080, 1920
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 1076
END = NFRAMES / FPS


def cut(t_word):
    """layout cuts land 2 frames before the clause's first word"""
    return round((t_word - 2 / FPS) * FPS) / FPS


# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
C_FREE = cut(4.40)       # "tekinga yaratasiz"    his full shot, TEKINGA slams
C_REPO = cut(5.46)       # "Birinchi boʻlib"      takeover: the skill's GitHub page
C_GAL = cut(8.09)        # "Chunki bu skillni"    takeover: the 66-style gallery
C_ASK = cut(13.47)       # "Soʻngra"              split: Claude Code asks for the style, the prompt types
C_MAKE = cut(18.19)      # "Va Claude videoni"    takeover: the project window, story + storyboard
C_CONN = cut(19.87)      # "Agar siz unga"        split: Claude <-> ElevenLabs
C_SOUND = cut(22.29)     # "u bemalol"            takeover: the same project window, sfx + voice + render -> MP4
C_LESSON = cut(28.88)    # "Man bu haqida"        split: the tutorial card
C_CTA = cut(31.06)       # "darslikni tekinga"    his full shot: kommentga "+", DM banner

SEGS = [(0.0, C_FREE, "split", "hook"), (C_FREE, C_REPO, "full", "free"), (C_REPO, C_GAL, "take", "repo"),
        (C_GAL, C_ASK, "take", "gal"), (C_ASK, C_MAKE, "split", "ask"), (C_MAKE, C_CONN, "take", "make"),
        (C_CONN, C_SOUND, "split", "conn"), (C_SOUND, C_LESSON, "take", "sound"),
        (C_LESSON, C_CTA, "split", "lesson"), (C_CTA, END + 1, "full", "cta")]

# hook: Mana 0.14 · qanaqa 0.38 · qilib 0.72 · siz 0.98 · xuddi 1.16 · shunaqa 1.44 · hozir 1.92 · trendda 2.26 ·
#   yurgan 2.56 · AI 3.00 · videolarni 3.12 · Claude 3.72 · bilan 4.10
TITLE_WORDS = [0.10, 0.17, 0.24]
BOX_GROW = (0.20, 0.37)
BOX_TEXT = (0.35, 0.53)
CRIT_IN = [0.50, 0.62]                   # the two critters pop in beside the box
EX_IN = 0.12                             # the example card fades in under the title
EX_CUTS = [0.12, 1.14, 1.90, 2.98]       # hard swaps inside the card on "Mana", "xuddi", "hozir", "AI videolarni"
# free (full): tekinga 4.40 · yaratasiz 4.78
TEKIN = 4.40 - 1 / FPS
YARAT = 4.78 - 1 / FPS
# repo: Birinchi 5.46 · Claudega 6.24 · mana 6.70 · bu 6.90 · skillni 7.00 · oʻrnatib 7.34 · olasiz 7.68
REPO_SWEEP = (6.22, 6.50)                # "Claudega": the selection sweeps "for Claude Code" in the About text
REPO_RING = 6.68
TERM_UP = (7.18, 7.40)                   # a terminal strip slides up inside the page
INSTALL = (7.34, 7.70)                   # the install command types on "oʻrnatib"
INSTALLED = 7.74                         # "olasiz": ✓
# gallery: Chunki 8.09 · skillni 8.56 · ichida 8.91 · Claudega 9.51 · beriladigan 9.93 · oltmish 10.65 · olti 11.01 ·
#   xil 11.23 · video 11.51 · stil 11.89 · animatsiyalari 12.15 · yotibdi 12.83
WAVE = (8.12, 9.20)                      # the 66 tiles fill in a diagonal wave ("bu skillni ichida")
POPS = [(9.49, 10.56), (11.49, 12.11), (12.13, 12.80), (12.81, 99.0)]   # a tile grows out of the grid per beat
COUNT = (10.63, 11.19)                   # "oltmish olti": the 66 odometer, lands on "olti"
# ask (split): Soʻngra 13.47 · oʻzingiz 13.81 · xohlayotgan 14.07 · stilni 14.59 · tanlab 14.87 · qanaqa 15.39 ·
#   video 15.79 · xohlayotganingizni 16.01 · Claudega 16.73 · toʻliq 17.15 · tushuntirib 17.45 · berasiz 17.79
OPT_HOPS = [13.79, 14.05, 14.57]         # the › cursor hops down the style options, stops on the picked one
OPT_PICK = 14.86                         # "tanlab": ✓ and the answer line
PROMPT1 = (15.37, 16.66)                 # "qanaqa video xohlayotganingizni": the prompt types
PROMPT2 = (17.13, 17.76)                 # "toʻliq tushuntirib": more detail lines type, the box grows
SEND2 = 17.78                            # "berasiz": enter
# make (take): Va 18.19 · Claude 18.33 · videoni 18.65 · oʻzi 19.07 · yaratadi 19.25
STORY = (18.31, 18.95)                   # the story types into the preview, STORY blocks fill
BOARDS = [19.05 + 0.09 * i for i in range(6)]   # "oʻzi yaratadi": storyboard frames pop in
# conn (split): Agar 19.87 · siz 20.17 · unga 20.37 · ElevenLabsni 20.67 · ulab 21.45 · qoʻysangiz 21.69
EL_IN = 20.65
CABLE = (21.43, 21.68)                   # "ulab": the cable runs from Claude to ElevenLabs and snaps in
LINKED = 21.72
# sound (take): u 22.29 · bemalol 22.41 · sound 22.87 · effect 23.16 · va 23.50 · ovozli 23.71 · video 24.36 ·
#   qilib 24.64 · yaratib 24.86 · sizga 25.48 · videoni 25.76 · toʻliq 26.14 · MP 26.66 · toʻrt 26.90 ·
#   formatda 27.14 · render 27.66 · ham 27.98 · qilib 28.16 · beradi 28.36
SFX_CHIPS = [22.85, 23.00, 23.15]
VOICE = (23.69, 24.55)                   # the voice waveform draws
PLAY = 24.84                             # "yaratib": the playhead runs, the film plays in the preview
RENDER_PANEL = (25.40, 25.72)            # "sizga videoni": the storyboard pushes off, the render panel comes in
RENDER = (25.70, 27.92)                  # frame counter + bar to 100 % on "render"
MP4 = 26.64                              # "MP toʻrt": the .mp4 file drops out
MP4_OK = 28.34                           # "beradi": ✓
# lesson (split): Man 28.88 · toʻliq 29.58 · video 29.90 · darslik 30.12 · tayyorladim 30.42
LESSON_IN = 29.56
READY = 30.40
# cta (full): darslikni 31.06 · tekinga 31.60 · kommentga 32.46 · plyus 32.88 · tashlab 35.16
KOMMENT = 32.46 - 1 / FPS
PLUS = 32.88 - 1 / FPS
DM_IN = (35.10, 35.42)                   # "tashlab beraman": the DM banner drops in on top
DM_LINK = (35.48, 35.80)

# sounds: (time, kind, peak dB, pan); the voice peaks at about -1.5 dB. Dense like the reference (reels only).
SFX = [  # 36 in 36 s (a first pass had 46: ticks on the hook swaps, a pop per style, typing under short lines)
    (0.10, "whoosh", -27, 0.0), (CRIT_IN[0], "pop", -28, -0.45), (CRIT_IN[1], "pop", -29, 0.45),
    (C_FREE, "whoosh", -27, 0.0), (TEKIN, "thump", -26, 0.0),
    (C_REPO, "whoosh", -27, 0.0), (INSTALL[0], "typing", -31, 0.0), (INSTALLED, "ding", -28, 0.0),
    (C_GAL, "whoosh", -27, 0.0), (WAVE[0], "ticks", -31, 0.0), (POPS[0][0], "pop", -28, 0.0), (COUNT[0], "ticks", -31, 0.0),
    (COUNT[1], "ding", -28, 0.0), (POPS[1][0], "pop", -29, 0.0),
    (C_ASK, "whoosh", -27, 0.0), (OPT_PICK, "click", -26, 0.0), (PROMPT1[0], "typing", -31, 0.0),
    (SEND2, "click", -26, 0.0),
    (C_MAKE, "whoosh", -27, 0.0), (STORY[0], "typing", -32, 0.0), (BOARDS[0], "ticks", -31, 0.0),
    (C_CONN, "whoosh", -27, 0.0), (EL_IN, "pop", -28, 0.35), (CABLE[1], "click", -25, 0.1), (LINKED, "ding", -28, 0.0),
    (C_SOUND, "whoosh", -27, 0.0), (SFX_CHIPS[0], "pop", -29, 0.0), (VOICE[0], "sweep", -30, 0.0),
    (RENDER_PANEL[0], "whoosh", -28, 0.0), (MP4, "pop", -27, 0.0), (MP4_OK, "ding", -28, 0.0),
    (C_LESSON, "whoosh", -27, 0.0), (READY, "ding", -28, 0.0),
    (C_CTA, "whoosh", -27, 0.0), (PLUS, "thump", -26, 0.0), (DM_IN[0] + 0.12, "notify", -27, 0.0)]

# ---------------------------------------------------------------- look
WHITE = (255, 255, 255)
INK = (11, 15, 17)                # the reference's ink #0B0F11
GREY = (101, 109, 118)            # GitHub's muted grey
LIGHT_GREY = (234, 238, 242)
HAIR = (216, 222, 228)
CREAM = (250, 249, 245)           # claude.ai paper #FAF9F5 (the Claude logo tile)
CREAM_2 = (240, 237, 229)
ACCENT = (0, 131, 252)            # the series blue #0083FC
ACCENT_DK = (92, 172, 255)        # the same blue lifted for dark surfaces
BEAM = (178, 218, 255)
SEL = (189, 220, 255)             # the reference's text selection
GREEN = (46, 160, 67)             # GitHub green
GREEN_DK = (88, 214, 116)
RED = (224, 62, 52)
IG_BLUE = (0, 149, 246)
CLAUDE_OR = (217, 119, 87)        # Claude orange, inside Claude's own UI only
GOLD = (214, 178, 102)            # the OPUSCAR gallery's gold
GOLD_HI = (246, 222, 160)
TERM_BG = (21, 20, 19)
TERM_ROW = (33, 31, 29)
TERM_TXT = (236, 233, 227)
TERM_DIM = (146, 141, 132)
CHAPTER_BG = (253, 253, 252)
YEL_TOP, YEL = (255, 253, 223), (252, 237, 81)

SPLIT_BOX = (117.0, 240.0, 846.0)          # x, top, width (heights come from each card)
HOOK_BOX = (138.0, 470.0, 804.0)           # hook (split): the example card under the title
TAKE_CY = 900.0                            # takeover cards are centred on this line; the caption goes under
TAKE_X, TAKE_W = 90.0, 900.0
WIN = (78.0, 1300.0, 924.0)                # the rounded window his footage sits in (runs off the bottom)
WIN_R = 60.0
CAP_SPLIT = 1045.0

S_SPLIT = 1.0                              # his footage 1:1 (standing rule)
RAW_EDGE = 505.0                           # source row on the window's top edge (mid-forehead; hair top median 363)
OX_SPLIT = 540 - 571 * S_SPLIT             # head centre median x 571 (head.json)
OY_SPLIT = WIN[1] - RAW_EDGE * S_SPLIT
CAP_FULL = 1000.0                          # captions on his full video sit below the neck

MATTE_ROWS = 720

# per sentence: (n_words, accent word indices[, glitch word indices]); "SPECIAL" words are drawn by their own scene
PHRASE_PLAN = [
    [(3, []), (3, []), (3, [1]), (2, []), (2, [0]), ("SPECIAL", 2)],
    [(3, []), (4, [3]), (2, [0])],
    [(4, []), (2, []), (3, [0]), (2, []), (2, [0])],
    [(2, []), (3, [1]), (2, []), (1, []), (2, [1]), (2, [])],
    [(3, []), (2, [0])],
    [(3, []), (1, [0]), (2, []), (2, []), (2, [0, 1]), (3, [1]), (2, []), (3, []), (3, [0]), (2, [0]), (2, [])],
    [(3, []), (3, [2]), (1, [])],
    [(2, [1]), (2, []), ("SPECIAL", 9)],
]
# words shown differently from how they're said ("" = not drawn, its time still counts)
SHOW = {"oltmish": "66", "olti": "", "MP": "MP4", "toʻrt": ""}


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
TF["mono"] = skia.Typeface.MakeFromFile(next(p for p in ("C:/Windows/Fonts/CascadiaMono.ttf", "C:/Windows/Fonts/consola.ttf")
                                              if os.path.exists(p)))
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




# ================================================================ reel5: shared bits
import colorsys


def right_text(c, s, xr, base, kind, size, rgb=INK, a=1.0, **kw):
    text(c, s, xr - tw(s, kind, size), base, kind, size, rgb, a, **kw)


def wrap(s, kind, size, width):
    lines, cur = [], ""
    for wd in s.split():
        trial = (cur + " " + wd).strip()
        if tw(trial, kind, size) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    return lines + ([cur] if cur else [])


def hsv(h, s, v):
    r, g, b = colorsys.hsv_to_rgb(h / 360.0, s, v)
    return r * 255, g * 255, b * 255


JPG = {}
NCLIP = {}


def jpg(path):
    """a JPEG as a skia image (small cache: video frames are read once each)"""
    if path not in JPG:
        if len(JPG) > 96:
            JPG.clear()
        JPG[path] = to_skia(np.array(Image.open(path).convert("RGBA")))
    return JPG[path]


def draw_cover(c, img, x, y, w, h, r=0.0, a=1.0):
    """img scaled to cover the rect, centred, clipped to a rounded rect"""
    k = max(w / img.width(), h / img.height())
    iw, ih = img.width() * k, img.height() * k
    c.save()
    c.clipRRect(rrect(x, y, w, h, r), skia.ClipOp.kIntersect, True)
    c.drawImageRect(img, skia.Rect.MakeXYWH(x + (w - iw) / 2, y + (h - ih) / 2, iw, ih), CUBIC, skia.Paint(Alphaf=a))
    c.restore()


def clip_frame(folder, t, t0):
    """a frame of an extracted clip (assets/<folder>/NNN.jpg, 30 fps) at local time t - t0, held on its last frame"""
    d = f"{SP}/assets/{folder}"
    n = NCLIP.setdefault(folder, len(os.listdir(d)))
    return jpg(f"{d}/{min(n - 1, max(0, int((t - t0) * 30))) + 1:03d}.jpg")


def star_path(cx, cy, r, k=0.45):
    p = skia.Path()
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * k
        x, y = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
        p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
    p.close()
    return p


def el_mark(c, cx, cy, h, rgb, a=1.0):
    """ElevenLabs' mark: two upright bars"""
    bw, gap = h * 0.2, h * 0.24
    for x in (cx - gap / 2 - bw, cx + gap / 2):
        c.drawRRect(rrect(x, cy - h / 2, bw, h, bw * 0.25), paint(rgb, a))


def ig_glyph(c, cx, cy, s):
    g = skia.GradientShader.MakeLinear([skia.Point(cx - s / 2, cy + s / 2), skia.Point(cx + s / 2, cy - s / 2)],
                                       [col((254, 218, 117)), col((250, 126, 30)), col((214, 41, 118)),
                                        col((150, 47, 191))])
    c.drawRRect(rrect(cx - s / 2, cy - s / 2, s, s, s * 0.28), skia.Paint(AntiAlias=True, Shader=g))
    c.drawRRect(rrect(cx - s * 0.30, cy - s * 0.30, s * 0.6, s * 0.6, s * 0.17), stroke(WHITE, s * 0.075))
    c.drawCircle(cx, cy, s * 0.14, stroke(WHITE, s * 0.075))
    c.drawCircle(cx + s * 0.18, cy - s * 0.18, s * 0.04, paint(WHITE))


# ---------------------------------------------------------------- the skill's 66 style stills (README order)
STYLE_FILES = [
    "memphis-diorama", "transit-map", "chalkboard", "isometric-picture-book", "printed-long-take", "circuit-board",
    "desktop-flythrough", "caption-news", "newsreel", "countdown", "city-symphony", "visual-investigation",
    "kino-montage", "telestrator", "news-package", "satellite-briefing", "briefing-board", "lidar-survey",
    "white-model", "data-physical", "teardown", "microscope", "archive-lighttable", "crayon-book", "watercolor",
    "ink-wash", "impasto", "one-line", "whiteboard", "urban-sketch", "shadow-puppet", "ukiyoe", "papercut-red",
    "paper-lantern", "risograph", "halftone-dossier", "woodcut", "engraving", "silkscreen-poster", "swiss-motion",
    "spy-titles", "art-deco", "blueprint", "stained-glass", "pictogram-motion", "ascii-crt", "dataviz",
    "iso-infographic", "dark-keynote", "living-screencast", "hologram-hud", "rubber-hose", "cel-anime-80s",
    "scifi-toon", "midcentury-toon", "pixel-rpg", "hd-2d", "microgame", "game-show", "silent-film", "backrooms",
    "brick-toy", "paper-popup", "tilt-shift", "lowpoly-island", "glass-product"]
POP_STYLES = [("watercolor", "HAND-DRAWN & PAINTING", "WATERCOLOR BRUSH"),
              ("midcentury-toon", "CARTOON & ANIME", "MID-CENTURY CARTOON"),
              ("pixel-rpg", "GAMES", "16-BIT PIXEL RPG"),
              ("lowpoly-island", "MATERIALS & 3D", "LOW-POLY ISLAND")]


def style_img(name):
    p = f"{SP}/assets/styles/{name}.jpg"
    return jpg(p) if os.path.exists(p) else None


def style_tile(c, name, x, y, w, h, r=4.0, a=1.0, label=False):
    img = style_img(name)
    if img is not None:
        draw_cover(c, img, x, y, w, h, r, a)
        return
    # stand-in until the skill's stills are downloaded: a flat tile in a colour taken from the name
    hue = sum(ord(ch) * (i + 7) for i, ch in enumerate(name)) * 37 % 360
    c.drawRRect(rrect(x, y, w, h, r), paint(hsv(hue, 0.38, 0.46), a))
    if label:
        ctext(c, name.replace("-", " ").upper(), x + w / 2, y + h / 2 + 10, "uisb", 26, WHITE, 0.85 * a)


# ================================================================ hook: title, critters, the user's example videos
EX_H = 500.0


def draw_title(c, t):
    words = "Trenddagi AI videolar".split()
    size = 78.0
    x = 540 - tw(" ".join(words), "bold", size) / 2
    for wd, t_in in zip(words, TITLE_WORDS):
        text(c, wd, x, 300, "bold", size, INK, fade(t, t_in, 0.09))
        x += tw(wd + " ", "bold", size)
    accent_box(c, "Claude bilan", 540, 322, 96, t, BOX_GROW, BOX_TEXT)


def draw_critters(c, t):
    """the reference's two Claude critters beside the accent box: the laptop one left, the wizard right (mirrored)"""
    bw = tw("Claude bilan", "serif", 96) + 96 * 0.62
    feet = 322 + 96 * 1.30
    for k, (name, hh, m) in enumerate((("crit_l", 132.0, 1.0), ("crit_r", 142.0, -1.0))):   # the hat clears the title
        t0 = CRIT_IN[k]
        if t < t0:
            continue
        s, a = pop_k(t, t0, 0.28, 0.3, 2.2)
        img = image(name)
        ww = hh * img.width() / img.height()
        cx = 540 + (-1 if k == 0 else 1) * (bw / 2 + 18 + ww / 2)
        bob = 4 * math.sin((t - t0) * 4.0 + k * 1.9) if t > t0 + 0.28 else 0.0
        c.save()
        c.translate(cx, feet + bob)
        c.scale(s * m, s)
        c.drawImageRect(img, skia.Rect.MakeXYWH(-ww / 2, -hh, ww, hh), NEAREST,
                        skia.Paint(Alphaf=a, ImageFilter=skia.ImageFilters.DropShadow(0, 5, 6, 6, col((0, 0, 0), 0.28))))
        c.restore()


def card_examples(c, t):
    """the user's own videos, hard-swapped inside the card on the words (the reference's hook card)"""
    rr = card_frame(c, 846, EX_H, t, chrome=False, fill=(12, 14, 20))
    k = max([i for i, x in enumerate(EX_CUTS) if t >= x] or [0])
    c.save()
    c.clipRRect(rr, skia.ClipOp.kIntersect, True)
    draw_cover(c, clip_frame(f"hook{k}", t, EX_CUTS[k]), 0, 0, 846, EX_H)
    c.restore()
    c.drawRRect(rr, stroke(ACCENT, 2.6, 0.95))
    beam(c, 846, EX_H, 21.0, t, BEAM, 1.0)


# ================================================================ repo: the skill's GitHub page
REPO_H = 830.0
ABOUT = ("A toolbox of film styles made in code for Claude Code: 66 ready to use, and your own. Each style is a "
         "style prompt plus a demo film made entirely in code by Claude Opus 5.5, with no video model.")
TOPICS = ["claude-code", "claude-code-skill", "ai-video", "animation", "motion-graphics", "filmmaking"]
GH_INK, GH_BLUE, GH_LINE = (31, 35, 40), (9, 105, 218), (208, 215, 222)
INSTALL_CMD = "claude plugin install lemo-opuscar@lemolab"


def url_bar(c, s, bw):
    w = tw(s, "uim", 19) + 64
    x = (bw - w) / 2 + 20
    c.drawRRect(rrect(x, 11, w, 32, 9), paint(WHITE))
    c.drawRRect(rrect(x, 11, w, 32, 9), stroke(HAIR, 1.2))
    lx, ly = x + 22, 29
    c.drawRRect(rrect(lx - 6, ly - 2, 12, 9, 2), paint(GREY))
    p = skia.Path()
    p.addArc(skia.Rect.MakeXYWH(lx - 4, ly - 9, 8, 12), 180, 180)
    c.drawPath(p, stroke(GREY, 1.8))
    text(c, s, x + 38, 33, "uim", 19, (60, 64, 70))


def icon_bell(c, x, y):
    p = skia.Path()
    p.moveTo(x - 8, y + 5)
    p.cubicTo(x - 6, y + 2, x - 7, y - 9, x, y - 9)
    p.cubicTo(x + 7, y - 9, x + 6, y + 2, x + 8, y + 5)
    p.close()
    c.drawPath(p, stroke(GREY, 1.9, StrokeJoin=skia.Paint.kRound_Join))
    c.drawCircle(x, y + 8, 2.2, paint(GREY))


def icon_fork(c, x, y):
    pen = stroke(GREY, 1.9, StrokeCap=skia.Paint.kRound_Cap)
    for px, py in ((x - 5, y - 7), (x + 5, y - 7), (x, y + 8)):
        c.drawCircle(px, py, 2.6, pen)
    c.drawLine(x - 5, y - 4, x - 5, y - 1, pen)
    c.drawLine(x + 5, y - 4, x + 5, y - 1, pen)
    c.drawLine(x - 5, y - 1, x + 5, y - 1, pen)
    c.drawLine(x, y - 1, x, y + 5, pen)


def icon_star(c, x, y):
    c.drawPath(star_path(x, y, 9.5), stroke(GREY, 1.8, StrokeJoin=skia.Paint.kRound_Join))


def gh_button(c, x, y, label, count=None, icon=None):
    w = tw(label, "uim", 21) + 54 + (tw(count, "uisb", 19) + 28 if count else 0)
    c.drawRRect(rrect(x, y, w, 46, 8), paint((246, 248, 250)))
    c.drawRRect(rrect(x, y, w, 46, 8), stroke(GH_LINE, 1.4))
    icon(c, x + 23, y + 23)
    text(c, label, x + 42, y + 31, "uim", 21, GH_INK)
    if count:
        cx = x + 42 + tw(label, "uim", 21) + 10
        cw = tw(count, "uisb", 19) + 18
        c.drawRRect(rrect(cx, y + 10, cw, 26, 13), paint((228, 232, 236)))
        text(c, count, cx + 9, y + 29, "uisb", 19, GH_INK)
    return w


def card_repo(c, t):
    rr = card_frame(c, 846, REPO_H, t)
    url_bar(c, "github.com/lemomo-ai/lemo-opuscar", 846)
    y0 = 92.0
    c.drawCircle(60, y0 + 26, 26, paint((250, 204, 21)))                  # the owner's lemon-chick avatar
    for ex in (51, 69):
        c.drawCircle(ex, y0 + 22, 3.4, paint(INK))
    beak = skia.Path()
    beak.moveTo(55, y0 + 30)
    beak.lineTo(65, y0 + 30)
    beak.lineTo(60, y0 + 37)
    beak.close()
    c.drawPath(beak, paint((240, 120, 40)))
    text(c, "lemo-opuscar", 100, y0 + 38, "uisb", 36, GH_INK)
    nw = tw("lemo-opuscar", "uisb", 36)
    px = 100 + nw + 16
    c.drawRRect(rrect(px, y0 + 10, tw("Public", "uim", 18) + 26, 32, 16), stroke(GH_LINE, 1.4))
    text(c, "Public", px + 13, y0 + 32, "uim", 18, GREY)
    ring(c, t, REPO_RING, (30, y0 - 4, 70 + nw + 6, 60), ACCENT, 14)
    bx, by = 36.0, y0 + 76
    bx += gh_button(c, bx, by, "Notifications", icon=icon_bell) + 12
    bx += gh_button(c, bx, by, "Fork", "1.3k", icon=icon_fork) + 12
    gh_button(c, bx, by, "Star", "11.5k", icon=icon_star)
    c.drawRect(skia.Rect.MakeXYWH(36, by + 74, 774, 1.4), paint(HAIR))
    ya = by + 128
    text(c, "About", 36, ya, "uisb", 28, GH_INK)
    yl = ya + 50
    hl = "for Claude Code"
    for ln in wrap(ABOUT, "ui", 25, 774):
        if hl in ln:
            x0 = 36 + tw(ln[:ln.index(hl)], "ui", 25)
            sweep_hl(c, x0 - 3, yl - 24, tw(hl, "ui", 25) + 6, 33, t, REPO_SWEEP)
        text(c, ln, 36, yl, "ui", 25, GH_INK)
        yl += 38
    yl += 16
    c.drawCircle(46, yl - 8, 7, stroke(GREY, 1.8))
    text(c, "lemomo-ai.github.io/lemo-opuscar/", 64, yl, "uisb", 22, GH_BLUE)
    x, y = 36.0, yl + 24
    for tp in TOPICS:
        w = tw(tp, "uim", 18) + 28
        if x + w > 810:
            x, y = 36.0, y + 46
        c.drawRRect(rrect(x, y, w, 36, 18), paint((221, 244, 255)))
        text(c, tp, x + 14, y + 24, "uim", 18, GH_BLUE)
        x += w + 10
    # oʻrnatib: a Claude Code terminal strip slides up from the page's bottom edge and installs the skill
    k = ease_out_cubic(prog(t, TERM_UP))
    if k > 0:
        c.save()
        c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        ty = REPO_H - 24 - 132 + (1 - k) * 180
        c.drawRRect(rrect(24, ty + 10, 798, 132, 14), blur_paint((0, 0, 0), 0.3, 14))
        c.drawRRect(rrect(24, ty, 798, 132, 14), paint(TERM_BG))
        s, typing = typed(INSTALL_CMD, t, INSTALL)
        text(c, "$", 50, ty + 52, "mono", 23, GREEN_DK)
        text(c, s, 78, ty + 52, "mono", 23, TERM_TXT)
        if t < INSTALLED:
            caret(c, 78 + tw(s, "mono", 23), ty + 52, 23, t, on=typing)
        else:
            a = fade(t, INSTALLED, 0.10)
            check_mark(c, 62, ty + 96, 26, GREEN_DK, a, 3.4)
            text(c, "lemo-opuscar oʻrnatildi", 84, ty + 104, "mono", 23, GREEN_DK, a)
        c.restore()


# ================================================================ gallery: the skill's 66 styles
GAL_BG = (15, 13, 11)
GAL_H = 1054.0
G_COLS, G_ROWS = 6, 11
G_X0, G_Y0, G_GAP = 24.0, 160.0, 10.0
G_TW = (846 - 2 * G_X0 - (G_COLS - 1) * G_GAP) / G_COLS
G_TH = G_TW * 9 / 16
POP_IDX = [STYLE_FILES.index(n) for n, _, _ in POP_STYLES]
POP_RECT = (43.0, 290.0, 760.0, 427.5)     # where a tile grows to (base units); its title band sits under it


def tile_rect(i):
    r, cc = divmod(i, G_COLS)
    return G_X0 + cc * (G_TW + G_GAP), G_Y0 + r * (G_TH + G_GAP), G_TW, G_TH


def pop_states(t):
    """[(pop index, k)] for the tiles that are out: k 0 -> 1 as one grows, back to 0 as it returns"""
    out = []
    for j, (a, b) in enumerate(POPS):
        if a <= t < b:
            out.append((j, ease_out_back(clamp((t - a) / 0.30), 1.2)))
        elif b <= t < b + 0.22:
            out.append((j, 1 - ease_in_cubic(clamp((t - b) / 0.22))))
    return out                       # in POPS order: the newer tile grows over the one going back


def count_a(t):
    if t < COUNT[0]:
        return 0.0
    return fade(t, COUNT[0], 0.10) * (1 - fade(t, POPS[1][0], 0.14))


def gal_header(c):
    ctext(c, "L   E   M   O", 340, 52, "uim", 15, GOLD, 0.9)
    ctext(c, "OPUSCAR", 340, 114, "serifD", 66, GOLD)
    c.drawRect(skia.Rect.MakeXYWH(616, 40, 1.2, 92), paint(GOLD, 0.5))
    ctext(c, "66", 712, 104, "serifD", 58, GOLD_HI)
    ctext(c, "NOMINEES", 712, 132, "uim", 14, GOLD, 0.9)


def draw_pop(c, j, k):
    name, cat, title = POP_STYLES[j]
    sx, sy, sw, sh = tile_rect(POP_IDX[j])
    bx, by, bw, bh = POP_RECT
    x, y, w, h = lerp(sx, bx, k), lerp(sy, by, k), lerp(sw, bw, k), lerp(sh, bh, k)
    c.drawRRect(rrect(x, y + 10, w, h + 74 * clamp(k), 8), blur_paint((0, 0, 0), 0.6 * clamp(k), 24))
    style_tile(c, name, x, y, w, h, 6, label=True)
    c.drawRRect(rrect(x, y, w, h, 6), stroke(GOLD_HI, 2.2, clamp(k)))
    ab = clamp(k * 2 - 1)
    if ab > 0:
        c.drawRect(skia.Rect.MakeXYWH(x, y + h, w, 74), paint((8, 7, 6), 0.94 * ab))
        c.drawRect(skia.Rect.MakeXYWH(x + 14, y + h + 8, w - 28, 1.2), paint(GOLD, 0.6 * ab))
        ctext(c, cat, x + w / 2, y + h + 30, "uim", 15, GOLD, ab)
        ctext(c, title, x + w / 2, y + h + 62, "serifD", 30, GOLD_HI, ab)


def draw_count(c, t):
    a = count_a(t)
    if a <= 0:
        return
    n = int(round(66 * ease_out_cubic(prog(t, COUNT))))
    land = smooth((t - COUNT[1]) / 0.12) if t >= COUNT[1] else 0.0
    x, y, w, h = 233.0, 380.0, 380.0, 290.0
    c.saveLayer(None, skia.Paint(Alphaf=a))
    c.drawRRect(rrect(x, y + 12, w, h, 28), blur_paint((0, 0, 0), 0.55, 26))
    c.drawRRect(rrect(x, y, w, h, 28), paint((22, 19, 15), 0.96))
    c.drawRRect(rrect(x, y, w, h, 28), stroke(GOLD, 2.0, 0.8))
    rgb = lerp_rgb(WHITE, GOLD_HI, land)
    ctext(c, f"{n}", 423, y + 196, "serifD", 176, rgb, glow=(GOLD, 0.55 * land) if land > 0 else None)
    ctext(c, "ta video stil", 423, y + 252, "uim", 30, GOLD)
    c.restore()


def card_gallery(c, t):
    rr = card_frame(c, 846, GAL_H, t, dark=True, chrome=False, fill=GAL_BG)
    c.save()
    c.clipRRect(rr, skia.ClipOp.kIntersect, True)
    gal_header(c)
    span = WAVE[1] - WAVE[0] - 0.14
    for i, name in enumerate(STYLE_FILES):
        x, y, w, h = tile_rect(i)
        r, cc = divmod(i, G_COLS)
        k = clamp((t - (WAVE[0] + (r + cc) / (G_ROWS + G_COLS - 2) * span)) / 0.14)
        if k > 0:
            scaled(c, x + w / 2, y + h / 2, lerp(0.6, 1.0, ease_out_cubic(k)), smooth(k),
                   lambda name=name, x=x, y=y, w=w, h=h: style_tile(c, name, x, y, w, h, 3))
    states = pop_states(t)
    dim = max([clamp(k) for _, k in states] + [count_a(t)])
    if dim > 0:
        c.drawRect(skia.Rect.MakeXYWH(0, G_Y0 - 6, 846, GAL_H), paint((0, 0, 0), 0.55 * dim))
    for j, (a, b) in enumerate(POPS):                     # the slot a style came from keeps a gold ring
        if t >= a + 0.1:
            x, y, w, h = tile_rect(POP_IDX[j])
            c.drawRRect(rrect(x - 3, y - 3, w + 6, h + 6, 5), stroke(GOLD_HI, 3.0))
    draw_count(c, t)                 # under the pops, so its fade never ghosts over the next tile
    for j, k in states:
        draw_pop(c, j, k)
    c.restore()


# ================================================================ ask: Claude Code asks for the style, the prompt types
ASK_H = 720.0
OPTIONS = [("watercolor", "Watercolor Brush"), ("midcentury-toon", "Mid-century Cartoon"),
           ("pixel-rpg", "16-bit Pixel RPG"), (None, "Low-poly 3D")]     # the last one is the style of his own film
PROMPT_LINES = ["45 soniyalik video qil: bola Claudedan", "Madinaga javob yozib berishni soʻraydi.",
                "Avval rasmiy yozadi, keyin romantik,", "oxiri kulgili boʻlsin. Oʻzbek tilida."]


def card_ask(c, t):
    card_frame(c, 846, ASK_H, t, dark=True, title="Claude Code — ~/films")
    text(c, "> /lemo-opuscar", 36, 100, "mono", 22, TERM_DIM)
    c.drawCircle(44, 137, 6, paint(CLAUDE_OR))
    text(c, "Qaysi stilda qilamiz?", 62, 145, "mono", 23, TERM_TXT)
    sel = sum(1 for x in OPT_HOPS if t >= x)
    picked = t >= OPT_PICK
    for i, (st, label) in enumerate(OPTIONS):
        y = 172 + i * 82
        on = i == sel
        a = 1.0 if (not picked or on) else 0.38
        if on:
            c.drawRRect(rrect(24, y, 798, 74, 10), paint((38, 44, 56)))
            text(c, "›", 38, y + 48, "mono", 30, ACCENT_DK)
        if st is None:
            draw_cover(c, jpg(f"{SP}/assets/board1.jpg"), 66, y + 6, 110, 62, 6, a)
        else:
            style_tile(c, st, 66, y + 6, 110, 62, 6, a)
        text(c, f"{i + 1}. {label}", 196, y + 47, "mono", 24, ACCENT_DK if on else TERM_TXT, a)
        if on and picked:
            check_badge(c, t, OPT_PICK, 792, y + 37, 17, GREEN)
    # the prompt box: two lines on "qanaqa video xohlayotganingizni", two more on "toʻliq tushuntirib"
    yb = 518.0
    grow = ease_out_cubic(prog(t, (PROMPT2[0], PROMPT2[0] + 0.2)))
    hb = 104 + 72 * grow
    sent = t >= SEND2
    c.drawRRect(rrect(24, yb, 798, hb, 12), stroke(ACCENT_DK if sent else TERM_DIM, 2.4 if sent else 1.6,
                                                    1.0 - 0.5 * bump(t, SEND2, 1.0, 0.3) if sent else 1.0))
    text(c, ">", 42, yb + 44, "mono", 23, CLAUDE_OR)
    lines = []
    for spans, pair in ((PROMPT1, PROMPT_LINES[:2]), (PROMPT2, PROMPT_LINES[2:])):
        full = "\n".join(pair)
        s, _ = typed(full, t, spans)
        lines += s.split("\n") if s else []
    for i, ln in enumerate(lines):
        text(c, ln, 68, yb + 44 + i * 36, "mono", 22, TERM_TXT)
    if not sent and t >= PROMPT1[0]:
        last = lines[-1] if lines else ""
        caret(c, 68 + tw(last, "mono", 22), yb + 44 + max(0, len(lines) - 1) * 36, 22, t,
              on=(PROMPT1[0] <= t <= PROMPT1[1]) or (PROMPT2[0] <= t <= PROMPT2[1]))
    if sent:
        a = fade(t, SEND2 + 0.06, 0.1)
        spinner(c, 690, yb + hb - 26, 9, t, CLAUDE_OR, a)
        text(c, "ishlayapti…", 708, yb + hb - 19, "mono", 18, TERM_DIM, a)


# ================================================================ the project window (make + sound)
PROJ_H = 884.0
PV = (24.0, 74.0, 300.0, 533.0)            # preview pane (9:16, the film is vertical)
RP = (344.0, 74.0, 478.0, 533.0)           # right panel: the storyboard, then the render panel
LANES = [("STORY", (226, 220, 205)), ("BOARDS", (200, 170, 255)), ("VOICE", ACCENT_DK), ("SFX", GREEN_DK)]
LANE_Y0, LANE_STEP, LANE_H = 662.0, 54.0, 44.0
TX0, TX1 = 160.0, 822.0
FILM_BG = (30, 28, 58)
STORY_TXT = ["Bola Madinaga javob", "yoza olmaydi. Claude", "yordamga keladi…"]
SFX_NAMES = ["whoosh", "ding", "kulgi"]
CODE_LINES = [("// render.js — Claude yozgan", TERM_DIM), ("for (let f = 0; f < 1350; f++) {", TERM_TXT),
              ("  drawScene(ctx, f / 30);", TERM_TXT), ("  await encoder.add(canvas);", TERM_TXT),
              ("}", TERM_TXT), ("encoder.save(\"madina.mp4\");", (255, 190, 120))]
WAVE_H = [0.25 + 0.75 * abs(math.sin(i * 0.71) * math.sin(i * 0.23 + 1.3)) for i in range(110)]


def board_rect(i):
    tw_, th_ = 147.0, 261.5
    gx = RP[0] + (RP[2] - (3 * tw_ + 20)) / 2
    r, cc = divmod(i, 3)
    return gx + cc * (tw_ + 10), RP[1] + r * (th_ + 10), tw_, th_


def preview_pane(c, t):
    x, y, w, h = PV
    if t >= PLAY:
        draw_cover(c, clip_frame("film", t, PLAY), x, y, w, h, 12)
    elif t >= BOARDS[0]:
        draw_cover(c, jpg(f"{SP}/assets/board0.jpg"), x, y, w, h, 12)
    else:
        c.drawRRect(rrect(x, y, w, h, 12), paint(FILM_BG))
        a = fade(t, STORY[0] - 0.05, 0.1)
        ctext(c, "Madina", x + w / 2, y + 230, "serif", 54, WHITE, a)
        full = "\n".join(STORY_TXT)
        s, _ = typed(full, t, STORY)
        for i, ln in enumerate(s.split("\n") if s else []):
            ctext(c, ln, x + w / 2, y + 290 + i * 28, "ui", 19, (220, 216, 240))
    c.drawRRect(rrect(x, y, w, h, 12), stroke((60, 58, 56), 1.4))


def storyboard(c, t):
    for i in range(6):
        x, y, w, h = board_rect(i)
        if t < BOARDS[i]:
            c.drawRRect(rrect(x, y, w, h, 8), stroke((70, 67, 63), 1.6,
                                                     PathEffect=skia.DashPathEffect.Make([8, 6], 0)))
            text(c, f"{i + 1:02d}", x + 10, y + 26, "mono", 16, TERM_DIM)
            continue
        s, a = pop_k(t, BOARDS[i], 0.22, 0.6, 1.8)
        scaled(c, x + w / 2, y + h / 2, s, a,
               lambda i=i, x=x, y=y, w=w, h=h: draw_cover(c, jpg(f"{SP}/assets/board{i}.jpg"), x, y, w, h, 8))
        text(c, f"{i + 1:02d}", x + 10, y + 26, "mono", 16, WHITE, a, sh=0.6)


def file_icon(c, x, y, s, a=1.0):
    """a document with a folded corner and an accent 'MP4' band"""
    w, h = 54 * s, 68 * s
    p = skia.Path()
    p.moveTo(x, y)
    p.lineTo(x + w - 16 * s, y)
    p.lineTo(x + w, y + 16 * s)
    p.lineTo(x + w, y + h)
    p.lineTo(x, y + h)
    p.close()
    c.drawPath(p, paint(WHITE, a))
    c.drawRect(skia.Rect.MakeXYWH(x - 6 * s, y + 34 * s, w + 6 * s, 22 * s), paint(ACCENT, a))
    ctext(c, "MP4", x + w / 2 - 3 * s, y + 51 * s, "bold", 16 * s, WHITE, a)


def render_panel(c, t):
    x, y, w, h = RP
    c.drawRRect(rrect(x, y, w, h, 12), paint((30, 29, 27)))
    for i, (ln, rgb) in enumerate(CODE_LINES):
        text(c, ln, x + 20, y + 40 + i * 30, "mono", 17, rgb)
    k = prog(t, RENDER)
    n = int(round(1350 * k))
    text(c, f"frame {n:04d} / 1350", x + 20, y + 252, "mono", 26, TERM_TXT)
    bx, by, bw = x + 20, y + 276, w - 40
    c.drawRRect(rrect(bx, by, bw, 16, 8), paint((55, 53, 50)))
    if k > 0:
        c.drawRRect(rrect(bx, by, max(16, bw * k), 16, 8), paint(ACCENT))
    right_text(c, f"{int(round(100 * k))} %", x + w - 20, y + 252, "mono", 24, ACCENT_DK if k >= 1 else TERM_DIM)
    if t >= MP4:
        s, a = pop_k(t, MP4, 0.28, 0.5, 2.0)
        cy = y + 400

        def _chip():
            c.drawRRect(rrect(x + 20, cy - 62, w - 40, 124, 16), paint((44, 42, 39)))
            file_icon(c, x + 46, cy - 34, 1.0)
            text(c, "madina.mp4", x + 124, cy - 6, "uisb", 28, WHITE)
            text(c, "45 soniya · H.264", x + 124, cy + 28, "ui", 20, TERM_DIM)
        scaled(c, x + w / 2, cy, s, a, _chip)
        check_badge(c, t, MP4_OK, x + w - 52, cy, 20, GREEN)


def lanes(c, t):
    for j, lab in enumerate(("0:00", "0:15", "0:30", "0:45")):
        xx = TX0 + j * (TX1 - TX0) / 3
        c.drawRect(skia.Rect.MakeXYWH(xx, LANE_Y0 - 30, 1.2, 10), paint(TERM_DIM, 0.8))
        text(c, lab, xx + 5, LANE_Y0 - 18, "mono", 14, TERM_DIM)
    for li, (name, rgb) in enumerate(LANES):
        y = LANE_Y0 + li * LANE_STEP
        c.drawCircle(34, y + LANE_H / 2, 5, paint(rgb))
        text(c, name, 48, y + LANE_H / 2 + 6, "mono", 17, TERM_TXT)
        if name in ("VOICE", "SFX") and t >= C_SOUND - 0.5:
            el_mark(c, 136, y + LANE_H / 2, 16, TERM_DIM)
        c.drawRRect(rrect(TX0, y, TX1 - TX0, LANE_H, 6), paint((30, 29, 27)))
        tw_ = TX1 - TX0
        if name == "STORY":
            for i in range(10):
                if t >= STORY[0] + i / 10 * (STORY[1] - STORY[0]):
                    c.drawRRect(rrect(TX0 + 6 + i * tw_ / 10, y + 8, tw_ / 10 - 8, LANE_H - 16, 4), paint(rgb, 0.9))
        elif name == "BOARDS":
            bw = (tw_ - 12 - 5 * 6) / 6
            for i in range(6):
                if t >= BOARDS[i]:
                    _, a = pop_k(t, BOARDS[i], 0.2)
                    draw_cover(c, jpg(f"{SP}/assets/board{i}.jpg"), TX0 + 6 + i * (bw + 6), y + 5, bw, LANE_H - 10, 4, a)
        elif name == "VOICE":
            k = prog(t, VOICE)
            n = len(WAVE_H)
            for i in range(int(n * k)):
                hh = WAVE_H[i] * (LANE_H - 12)
                c.drawRect(skia.Rect.MakeXYWH(TX0 + 6 + i * (tw_ - 12) / n, y + LANE_H / 2 - hh / 2, 3, hh), paint(rgb))
        else:
            for i, (t0, nm) in enumerate(zip(SFX_CHIPS, SFX_NAMES)):
                if t < t0:
                    continue
                s, a = pop_k(t, t0, 0.22, 0.5, 2.0)
                cx = TX0 + (0.12 + 0.33 * i) * tw_
                cw = tw(nm, "uim", 17) + 46

                def _chip(cx=cx, cw=cw, nm=nm):
                    c.drawRRect(rrect(cx, y + 6, cw, LANE_H - 12, 8), paint((32, 120, 70)))
                    el_mark(c, cx + 16, y + LANE_H / 2, 14, WHITE)
                    text(c, nm, cx + 30, y + LANE_H / 2 + 6, "uim", 17, WHITE)
                scaled(c, cx + cw / 2, y + LANE_H / 2, s, a, _chip)
    if t >= PLAY:                                           # the playhead
        xx = TX0 + 6 + (TX1 - TX0 - 12) * clamp((t - PLAY) / 45.0)
        c.drawRect(skia.Rect.MakeXYWH(xx - 1.2, LANE_Y0 - 32, 2.4, 4 * LANE_STEP + 26), paint(RED))
        c.drawCircle(xx, LANE_Y0 - 32, 6, paint(RED))


def card_project(c, t):
    rr = card_frame(c, 846, PROJ_H, t, dark=True, title="Claude Code — ~/films/madina")
    c.save()
    c.clipRRect(rr, skia.ClipOp.kIntersect, True)
    preview_pane(c, t)
    k = ease_in_out_cubic(prog(t, RENDER_PANEL))
    x, y, w, h = RP
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x - 4, y - 4, w + 8, h + 8), skia.ClipOp.kIntersect, True)
    if k < 1:
        c.save()
        c.translate(-k * (w + 40), 0)
        storyboard(c, t)
        c.restore()
    if k > 0:
        c.save()
        c.translate((1 - k) * (w + 40), 0)
        render_panel(c, t)
        c.restore()
    c.restore()
    lanes(c, t)
    c.restore()


# ================================================================ conn: Claude <-> ElevenLabs
CONN_H = 560.0
TILE_L = (88.0, 140.0, 220.0, 220.0)
TILE_R = (538.0, 140.0, 220.0, 220.0)


def card_conn(c, t):
    card_frame(c, 846, CONN_H, t, title="Claude — Ulagichlar")
    x, y, w, h = TILE_L
    c.drawRRect(rrect(x, y, w, h, 44), paint(CREAM))
    c.drawRRect(rrect(x, y, w, h, 44), stroke(HAIR, 1.6))
    draw_img(c, "claude", x + w / 2, y + h / 2, 118)
    ctext(c, "Claude", x + w / 2, y + h + 56, "bold", 32, INK)
    # the cable draws on "ulab" and snaps into ElevenLabs
    p0, c1, c2, p1 = (x + w, y + h / 2), (x + w + 90, y + h / 2 + 110), (TILE_R[0] - 90, y + h / 2 + 110), (TILE_R[0], y + h / 2)
    k = ease_in_out_cubic(prog(t, CABLE))
    if k > 0:
        pts = []
        for i in range(41):
            u = k * i / 40
            pts.append(tuple((1 - u) ** 3 * a + 3 * (1 - u) ** 2 * u * b + 3 * (1 - u) * u * u * cc + u ** 3 * d
                             for a, b, cc, d in zip(p0, c1, c2, p1)))
        path = skia.Path()
        path.moveTo(*pts[0])
        for pt in pts[1:]:
            path.lineTo(*pt)
        c.drawPath(path, stroke(INK, 8, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))
        hx, hy = pts[-1]
        c.drawRRect(rrect(hx - 22, hy - 13, 26, 26, 6), paint(INK))
        c.drawRect(skia.Rect.MakeXYWH(hx + 2, hy - 8, 8, 4), paint(GREY))
        c.drawRect(skia.Rect.MakeXYWH(hx + 2, hy + 4, 8, 4), paint(GREY))
    x, y, w, h = TILE_R
    if t >= EL_IN:
        s, a = pop_k(t, EL_IN, 0.28, 0.4, 2.0)
        s *= 1 + bump(t, CABLE[1], 0.06, 0.22)

        def _tile():
            c.drawRRect(rrect(x, y + 8, w, h, 44), blur_paint((0, 0, 0), 0.16, 14))
            c.drawRRect(rrect(x, y, w, h, 44), paint(WHITE))
            c.drawRRect(rrect(x, y, w, h, 44), stroke(HAIR, 1.6))
            el_mark(c, x + w / 2, y + h / 2, 100, (0, 0, 0))
            ctext(c, "ElevenLabs", x + w / 2, y + h + 56, "bold", 32, INK)
        scaled(c, x + w / 2, y + h / 2, s, a, _tile)
    if t >= CABLE[1]:
        rk = clamp((t - CABLE[1]) / 0.36)
        g = 26 * ease_out_cubic(rk)
        c.drawRRect(rrect(x - g, y - g, w + 2 * g, h + 2 * g, 44 + g), stroke(ACCENT, 5 * (1 - rk), 1 - rk))
    if t >= LINKED:
        s, a = pop_k(t, LINKED, 0.24, 0.5, 2.0)
        wd = tw("Ulandi", "uisb", 28) + 2 * 22 + 28
        scaled(c, 423, 486, s, a, lambda: pill(c, 423 - wd / 2, 486 - 27, "Ulandi", "uisb", 28, GREEN, WHITE,
                                                icon="check", h=54, padx=22))


# ================================================================ lesson: his tutorial
LESSON_H = 600.0
TH = (24.0, 24.0, 798.0, 449.0)


def card_lesson(c, t):
    card_frame(c, 846, LESSON_H, t, chrome=False)
    x, y, w, h = TH
    if t < LESSON_IN:
        c.drawRRect(rrect(x, y, w, h, 16), paint(LIGHT_GREY))
        c.drawRRect(rrect(x + 36, y + h - 100, 460, 26, 13), paint((222, 227, 232)))
        c.drawRRect(rrect(x + 36, y + h - 60, 300, 26, 13), paint((222, 227, 232)))
    else:
        s, a = pop_k(t, LESSON_IN, 0.30, 0.85, 1.6)

        def _thumb():
            draw_cover(c, jpg(f"{SP}/assets/lesson.jpg"), x, y, w, h, 16)
            c.save()
            c.clipRRect(rrect(x, y, w, h, 16), skia.ClipOp.kIntersect, True)
            c.drawRect(skia.Rect.MakeXYWH(x, y + h - 130, w, 130), paint((8, 10, 14), 0.72))
            c.restore()
            text(c, "Claude bilan AI video:", x + 32, y + h - 76, "bold", 38, WHITE)
            text(c, "toʻliq darslik", x + 32, y + h - 28, "bold", 38, YEL)
            c.drawCircle(x + w / 2, y + h / 2 - 50, 50, paint(WHITE, 0.94))
            tri = skia.Path()
            tri.moveTo(x + w / 2 - 15, y + h / 2 - 76)
            tri.lineTo(x + w / 2 + 25, y + h / 2 - 50)
            tri.lineTo(x + w / 2 - 15, y + h / 2 - 24)
            tri.close()
            c.drawPath(tri, paint(ACCENT))
        scaled(c, x + w / 2, y + h / 2, s, a, _thumb)
    c.drawCircle(64, 530, 31, stroke(HAIR, 1.6))
    c.save()
    c.clipRRect(rrect(34, 500, 60, 60, 30), skia.ClipOp.kIntersect, True)
    draw_img(c, "tg_avatar", 64, 530, 60)
    c.restore()
    text(c, "xondamir.ai", 110, 524, "bold", 28, INK)
    text(c, "Video darslik · bepul", 110, 556, "ui", 22, GREY)
    if t >= READY:
        s, a = pop_k(t, READY, 0.24, 0.5, 2.0)
        wd = tw("Tayyor", "uisb", 26) + 2 * 20 + 26
        scaled(c, x + w - 24 - wd / 2, y + 48, s, a,
               lambda: pill(c, x + w - 24 - wd, y + 24, "Tayyor", "uisb", 26, GREEN, WHITE, icon="check", h=50, padx=20))


# ================================================================ captions, full-shot words, DM banner
CAP_SIZE = 74.0
TAKE_H = {"repo": REPO_H, "gal": GAL_H, "make": PROJ_H, "sound": PROJ_H}
TAKE_DRAW = {"repo": card_repo, "gal": card_gallery, "make": card_project, "sound": card_project}
SPLIT_H = {"ask": ASK_H, "conn": CONN_H, "lesson": LESSON_H}
SPLIT_DRAW = {"ask": card_ask, "conn": card_conn, "lesson": card_lesson}


def caption_style(seg):
    lay = seg[2]
    if lay == "split":
        return CAP_SPLIT, INK, 0.0, False
    if lay == "take":
        return TAKE_CY + TAKE_H[seg[3]] * TAKE_W / 846.0 / 2 + 96, WHITE, 0.45, True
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
                s = SHOW.get(s, s)
                if not s:
                    continue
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


def draw_free(c, t):
    """"tekinga yaratasiz": TEKINGA slams in yellow under the chin, "yaratasiz" (white serif) under it"""
    if t >= TEKIN:
        big_word(c, t, TEKIN, "TEKINGA", 1080, 136)
    if t >= YARAT:
        ctext(c, "yaratasiz", 540, 1196, "serif", 92, WHITE, fade(t, YARAT), sh=0.6, halo=0.5)


def draw_dm(c, t):
    """the payoff: an iOS-style Instagram DM banner from him drops in on top (y 196, 840 wide), reel2's move"""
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
    msg0, link = "Mana darslik: ", "Claude bilan AI video"
    text(c, msg0, tx, y + 88, "ui", 23, (40, 44, 50))
    lx = tx + tw(msg0, "ui", 23)
    sweep_hl(c, lx - 4, y + 88 - 20, tw(link, "uisb", 23) + 8, 26, t, DM_LINK, rgb=SEL)
    text(c, link, lx, y + 88, "uisb", 23, ACCENT)
    text(c, "Instagram · Direct", tx, y + 120, "ui", 19, GREY)
    c.restore()


def draw_cta(c, t):
    if t >= KOMMENT:
        sh = skia.GradientShader.MakeLinear([skia.Point(0, 975), skia.Point(0, 1045)], [col(WHITE), col((206, 208, 214))])
        ctext(c, "kommentga", 540, 1043, "serif", 96, WHITE, fade(t, KOMMENT), sh=0.65, shader=sh, halo=0.5)
    if t >= PLUS:
        big_word(c, t, PLUS, "+", 1262, 230)
    draw_dm(c, t)


# ================================================================ scenes
def split_box(h):
    """split cards are centred in the band between Instagram's top bar and the caption"""
    return SPLIT_BOX[0], SPLIT_BOX[1] + max(0.0, 740.0 - h) / 2, SPLIT_BOX[2]


def draw_split(c, t, seg, vid, frame, fi):
    c.drawImage(plate(), 0, 0)
    draw_window(c, vid, frame, fi)
    name = seg[3]
    if name == "hook":
        draw_title(c, t)
        draw_critters(c, t)
        a, sc = card_in(t, EX_IN)
        place(c, HOOK_BOX, EX_H, lambda cc: card_examples(cc, t), a=a, scale=sc)
    else:
        a, sc = card_in(t, seg[0])
        h = SPLIT_H[name]
        place(c, split_box(h), h, lambda cc: SPLIT_DRAW[name](cc, t), a=a, scale=sc)
    draw_captions(c, t, seg)


def take_box(h):
    hh = h * TAKE_W / 846.0
    return TAKE_X, TAKE_CY - hh / 2, TAKE_W


def draw_take(c, t, seg):
    layer = skia.Surface(W, H)
    lc = layer.getCanvas()
    lc.clear(skia.ColorTRANSPARENT)
    h = TAKE_H[seg[3]]
    box = take_box(h)
    a, sc = card_in(t, seg[0])
    place(lc, box, h, lambda cc: TAKE_DRAW[seg[3]](cc, t), a=a, scale=sc)
    img = layer.makeImageSnapshot()
    backdrop(c, img, (box[0], box[1], box[2], h * box[2] / 846.0))
    c.drawImage(img, 0, 0)
    draw_captions(c, t, seg)


def draw_full_scene(c, t, seg, vid):
    draw_full(c, vid)
    draw_captions(c, t, seg)
    if seg[3] == "free":
        draw_free(c, t)
    else:
        draw_cta(c, t)


def compose(vid, frame, fi, t, out):
    # explicit RGBA: skia's default (N32) is BGRA on Windows and swaps red and blue
    surf = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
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


MOVES = [(*BOX_GROW, 5), *[_pop(x, 6) for x in CRIT_IN], _pop(TEKIN, 4, 0.14), _pop(PLUS, 4, 0.14),
         (*TERM_UP, 6), _pop(INSTALLED, 4, 0.22), _pop(REPO_RING, 4, 0.2),
         *[(a, a + 0.30, 8) for a, _ in POPS], *[(b, b + 0.24, 6) for _, b in POPS[:3]], (COUNT[1], COUNT[1] + 0.2, 4),
         *[(x, x + 0.16, 4) for x in OPT_HOPS], _pop(OPT_PICK, 4, 0.22),
         *[_pop(x, 4, 0.22) for x in BOARDS], _pop(EL_IN, 6), (*CABLE, 6), _pop(LINKED, 4, 0.22),
         *[_pop(x, 4, 0.22) for x in SFX_CHIPS], (*RENDER_PANEL, 12), _pop(MP4, 6, 0.30), _pop(MP4_OK, 4, 0.22),
         _pop(LESSON_IN, 6, 0.30), _pop(READY, 4, 0.22), (*DM_IN, 8)]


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
def decode_cmd(extra_in=(), extra_out=(), pre=""):
    """the 2160x3840 source scaled to the 1080x1920 deliverable"""
    return [FFMPEG, "-v", "error", *extra_in, "-i", SRC, *extra_out,
            "-vf", f"{pre}scale={W}:{H}:flags=lanczos:in_color_matrix=bt709:in_range=tv,format=rgba",
            "-f", "rawvideo", "-pix_fmt", "rgba", "-"]


def grab(fi):
    """one source frame, exact: a coarse seek 1 s early, then select by the original timestamp (reel4's fix;
    a plain -ss can keep the frame before)"""
    sel = f"select='between(t,{(fi - 0.5) / FPS:.5f},{(fi + 0.5) / FPS:.5f})',"
    raw = subprocess.run(decode_cmd(("-ss", f"{max(0.0, fi / FPS - 1.0):.4f}", "-copyts"), ("-frames:v", "1"), sel),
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


def full(out_path, f0=0, f1=NFRAMES):
    """frames f0..f1-1 (a chunk when run in parallel; join the chunks with the concat demuxer, -c copy).
    The chunk starts with trim on the frame count, not -ss: a seek to (f0 - 0.5) / FPS landed one frame early on two
    of five chunks of this HEVC source (the footage lagged the overlays by a frame)"""
    pre = f"trim=start_frame={f0}:end_frame={f1},setpts=PTS-STARTPTS," if f0 > 0 else ""
    dec = subprocess.Popen(decode_cmd((), ("-frames:v", str(f1 - f0)), pre), stdout=subprocess.PIPE,
                           bufsize=W * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
         "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    out = np.zeros((H, W, 4), np.uint8)
    i = f0                                    # the source frame index: the chunk's timeline starts at f0, not 0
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
        full(sys.argv[2], *map(int, sys.argv[3:5]))

