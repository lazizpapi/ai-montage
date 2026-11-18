"""clusag3 (sources/claude-usage/clusag3.mp4, 140.47 s, 3840x2160 29.97 fps). Part 3 of 5: lifehack 5 (say "salom" to Claude in
the morning, and its better variant, a cron job) and lifehack 6 (switch off the connectors you don't use).

Look A from clusag1 (claude.ai's own paper, ink and orange, Source Serif 4 + Inter, the 90sec kind of motion), with the user's
feedback on part 1 applied: every lifehack is full-screen B-roll, not a card beside him. Each one opens on a big number, then its
title, then an animation, and the mechanics are drawn as things you can count (the 5-hour window's limit as coins that get eaten,
each connector paying coins on every message). Kit functions are copied from _work/clusag1/render.py. Timeline: files/clusag3_montage_notes.md.

Word times: transcript.txt (whisper large-v3 from the full video, corrected by hand in make_text.py, then align_mms.py).

usage: render.py preview t1 t2 ...  |  render.py sheet NAME t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4 [f0 f1]
"""
import math
import os
import subprocess
import sys

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/claude-usage/clusag3.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 3840, 2160
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 4210
END = NFRAMES / FPS
SHUTTER = 0.5

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
# jump cuts: 10.28, 54.02, 60.56, 74.71, 97.86, 103.04, 105.51
NAV0 = (0.22, 6.70)             # "keyingi"      the navigator docks top-left: 1-4 done, 5 is next

TK = [(6.59, 39.35), (43.65, 60.50), (66.00, 74.70), (76.10, 107.05), (108.40, 130.30), (135.30, 1e6)]   # TK4 holds chapter 6 past the 105.51 cut
TIN, TOUT = 0.78, 0.55          # his video shrinks into a window and dissolves / opens back out of one
TIN_OF = [0.45, TIN, TIN, TIN, TIN, TIN]   # TK1 opens on the chapter number, as part 1's chapter page does

# B1, lifehack 5: "Beshinchi lifehack, bu Claudeʼga ertalabdan salom berish"
CH5_NUM = 7.04                  # "Beshinchi"    the 5 comes in huge
CH5_LABEL = 7.44                # "lifehack"
CH5_WORDS = [("Claudeʼga", 8.40), ("ertalab", 8.84), ("salom", 9.52)]
CH5_ANIM = 9.52                 # "salom"        a sun comes up and a "Salom!" bubble pops out of it
S2_IN = 10.30                   # "Xoʻp, bu nima degani"   drift to the clock and the composer
CLOCK7 = 11.14                  # "ertalabdan"   the hands sweep to 07:00, the sun rises behind
SALOM_TYPE = (12.76, 13.04)     # "salom"
SALOM_SEND = 13.12              # "berasiz"
ALT_MSGS = 13.52                # "yoki qanaqadir bitta message"   any message does it
RING_IN = 15.54                 # "Bu sizga besh soatlik limitingizni"   the 5-hour ring
START = 18.44                   # "startini"     the "Salom!" flies into Start
START_PRESS = 18.92             # "bosib"        pressed: the ring starts running
TL_IN = 19.84                   # "Besh soatlik limitingizning starti"   drift to the day timeline
WIN1 = 20.32                    # "limitingizning"   the 07-12 window with its full coin row
CUR1 = [(21.86, 7.0), (23.84, 7.5), (24.62, 8.4), (25.48, 9.2), (26.02, 10.0)]
CHIPS1 = [(23.84, 7.4, "clipboard-list", "Ishlar"), (24.62, 8.7, "coffee", "Zavtrak"), (25.78, 10.0, "laptop", "Ish")]
QOLDI1 = 28.52                  # "uch soat yoki ikki soat qoladi"
OPUS1, FABLE1 = 33.06, 33.95    # "Opus yoki Fable"
EAT1 = (35.11, 36.45)           # "tanlab, qoʻyib ishlashingiz"   10 -> 12, the coins get eaten
WIN2 = 36.99                    # "shu orqali"   12:00, a fresh window
PRODUKTIV = 38.07               # "produktivroq"

# face: "Lekin, deylik, siz keldingiz, soat oʻnda ishga kelib …"
TEN_PILL = (41.41, 43.30)       # "soat oʻnda"

# B2, the late start: "… vazifalarni berib boshladingiz … oʻshanda boshlanadi … 2-3 soatda yeb qoʻyasiz … bilmay oʻtirasiz"
TASK2 = 44.31                   # "vazifalarni"
WIN_LATE = 49.43                # "oʻshanda boshlanadi"
START_LATE = 53.27              # "starti"
EAT2 = (54.63, 56.65)           # "Claude limitini allaqachon ikki uch soatda yeb qoʻyasiz"
IDLE2 = 57.77                   # "keyin qolgan ikki soat"
QMARK2 = 59.71                  # "bilmay"

# face: "Shuning uchun, ertalabdan koʻzingizni ochganingizda, Claudeʼga salom deb yozib qoʻysangiz"
SUN_PILL = (61.57, 65.75)       # "ertalabdan"
SALOM_B = 64.57                 # "salom"

# B3, both days side by side: "oddiy modelni … ishga kelguningizcha 2-3 soat … keyin qimmatroq modelni qoʻyib"
HAIKU3 = 66.41                  # "oddiy modelni"
ARRIVE3 = (68.29, 69.03)        # "ishga kelguningizcha"
BR3 = 70.31                     # "ikki uch soat"
OPUS3 = 72.15                   # "qimmatroq modelni"
EAT3 = (73.35, 74.10)           # "yaxshigina ishlatsangiz"
OK3 = 74.25                     # "boʻladi"

# B4, the better variant: "Uning zoʻr varianti, bu cron jobs qoʻyish …"
CRON_T = (76.45, 76.73)         # "cron" "jobs"
PANEL4 = 77.49                  # "agar Claudeʼning oʻzida"
AUTO4 = 78.77                   # "automation"
CRONTAB4 = 80.53                # "cron jobsini"
HH6, HH7 = 82.71, 83.23         # "oltini yoki yettini"
PICK4 = 83.61                   # "tanlab"
TASK4 = 85.59                   # "vazifani"
TASK4_TYPE = (88.79, 89.95)     # "qanaqadir kalendarni tekshirsin"
SAVE4 = 90.17                   # "deb"
FIRE4 = 90.56                   # "Va bu Claudeʼga ertalabdan …"   drift to the morning: the job fires
CLOCK4 = 91.66                  # "ertalabdan"   06:59 -> 07:00
RUN4 = (92.14, 92.95)           # "qanaqadir bitta vazifa"
DONE4 = 93.03                   # "beradi"
RING4 = 94.11                   # "berilgandan soʻng"
START4 = 97.00                  # "start beriladi"
TL4 = 97.98                     # "Toki siz ishga kelguningizcha"
ARRIVE4 = (98.38, 99.10)
BR4 = 100.36                    # "ikki uch soatlik"
OPUS4 = 102.32                  # "ishlay olishga"

# lifehack 6: "Oltinchi lifehack, connector va plaginlar"
CH6_NUM = 103.18
CH6_LABEL = 103.54
CH6_WORDS = [("Connector", 104.06), ("va", 104.66), ("plaginlar", 104.86)]
CH6_ANIM = 104.86

# B5: "… mana bu plus tugmasini bosib connectors qismiga oʻtsangiz … yoniq turgan boʻladi … kodlari va vazifalari … oʻqib chiqadi"
PLUS_HOVER = 108.78             # "plus"
PLUS_CLICK = 109.48             # "bosib"
CONN_ROW = 109.82               # "connectors"
SUBMENU = 110.32                # "qismiga oʻtsangiz"
ROWS5 = 111.50                  # "har xil MCPʼli connectorlar"
YONIQ = 113.92                  # "yoniq turgan"
SPLIT5 = 115.14                 # "Va buni yoniq turishining oʻziyam"   the list goes left, the limit comes right
BITE5 = 118.40                  # "sarflab qoʻyadi"
DOC5 = 119.32                   # "sababi ularning ichida"
KOD5, VAZ5, PROMPT5 = 120.96, 121.98, 122.86   # "kodlari", "vazifalari", "prompt yozilgan"
MSG5 = 124.80                   # "xabaringizda"   a message goes out
HOP5 = [126.30 + i * 0.27 for i in range(7)]   # "har bitta toolning ichiga kirib oʻqib chiqadi"
KERAK5 = 128.76                 # "kerakmas maʼlumot boʻlsa ham"

# B6: "… oʻchirib qoʻying, bemalol … unchalik koʻp tokenini behudaga sarflab bermaydi"
OFF6 = 135.62                   # "oʻchirib qoʻying"
RESEND6 = 136.56                # "bemalol"
HOP6 = 137.44                   # "Claudeʼingiz"
TEJAL6 = 139.14                 # "behudaga"

CONNECTORS = [("Gmail", "mail", (234, 67, 53)), ("Google Drive", "folder", (30, 142, 62)), ("Google Calendar", "calendar", (26, 115, 232)),
              ("Notion", "@notion", None), ("GitHub", "code", (24, 23, 23)), ("Calendly", "@calendly", None), ("Supabase", "bolt", (62, 176, 120))]
KEEP6 = 2                       # the one left on (Google Calendar)
TOK_PER = 1200                  # my number: tokens one connector's tool list costs a message

MOVES = [(a, a + d, 8) for (a, b), d in zip(TK, TIN_OF)] + [(b - TOUT, b, 8) for a, b in TK if b < 1e5] + [
    (S2_IN, S2_IN + 0.8, 8), (TL_IN, TL_IN + 0.8, 8), (FIRE4, FIRE4 + 0.8, 8), (TL4, TL4 + 0.8, 8), (CH6_NUM - 0.3, CH6_NUM + 0.5, 8),
    (PANEL4, PANEL4 + 0.8, 6), (SPLIT5, SPLIT5 + 0.8, 8), (CH5_NUM + 0.75, CH5_NUM + 1.4, 6), (CH6_NUM + 0.75, CH6_NUM + 1.4, 6),
    (START, START + 0.45, 4), (PLUS_HOVER - 0.6, PLUS_HOVER, 4)]
ACTIVE_FROM = NAV0[0]

SFX = [  # (time, kind, peak dB, pan)
    (NAV0[0], "pop", -31, -0.5), (TK[0][0], "swish", -29, 0.0), (CH5_NUM, "thump", -27, 0.0), (CH5_WORDS[0][1], "pop", -31, 0.2),
    (CH5_ANIM, "ding", -30, 0.3), (S2_IN, "swish", -31, 0.0), (CLOCK7, "tick", -31, -0.4), (SALOM_SEND, "click", -27, 0.3),
    (ALT_MSGS, "tick", -32, 0.3), (RING_IN, "pop", -30, 0.0), (START_PRESS, "click", -26, 0.0), (TL_IN, "swish", -31, 0.0),
    (WIN1, "pop", -30, -0.4)] + [(t0, "tick", -31, -0.3 + 0.15 * i) for i, (t0, *_r) in enumerate(CHIPS1)] + [
    (QOLDI1, "pop", -30, 0.0), (OPUS1, "pop", -29, 0.0), (FABLE1, "pop", -29, 0.1)] + [
    (EAT1[0] + i * (EAT1[1] - EAT1[0]) / 10, "bite", -33, 0.0) for i in range(0, 10, 2)] + [
    (WIN2, "swish", -31, 0.4), (PRODUKTIV, "ding", -28, 0.4), (TK[0][1] - TOUT, "swish", -30, 0.0), (TEN_PILL[0], "pop", -30, 0.5),
    (TK[1][0], "swish", -29, 0.0), (TASK2, "tick", -31, 0.0), (WIN_LATE, "pop", -29, 0.0), (START_LATE, "click", -28, 0.0)] + [
    (EAT2[0] + i * (EAT2[1] - EAT2[0]) / 10, "bite", -33, 0.0) for i in range(0, 10, 2)] + [
    (EAT2[1], "thump", -28, 0.0), (QMARK2, "pop", -30, 0.2), (TK[1][1] - TOUT, "swish", -30, 0.0),
    (SUN_PILL[0], "pop", -31, 0.5), (SALOM_B, "tick", -30, 0.5), (TK[2][0], "swish", -29, 0.0), (HAIKU3, "pop", -30, -0.3),
    (BR3, "pop", -30, 0.0), (OPUS3, "pop", -29, 0.0), (OK3, "ding", -28, 0.0), (TK[2][1] - TOUT, "swish", -30, 0.0),
    (TK[3][0], "swish", -29, 0.0), (CRON_T[0], "pop", -29, 0.0), (PANEL4, "swish", -31, 0.0), (AUTO4, "click", -27, -0.4),
    (CRONTAB4, "click", -27, 0.0), (HH6, "tick", -30, 0.0), (HH7, "tick", -30, 0.0), (PICK4, "ding", -30, 0.0),
    (TASK4_TYPE[0], "tick", -33, 0.2), (SAVE4, "click", -27, 0.3), (FIRE4, "swish", -31, 0.0), (CLOCK4, "tick", -30, 0.0),
    (DONE4, "ding", -29, 0.0), (RING4, "pop", -30, 0.0), (START4, "click", -27, 0.0), (TL4, "swish", -31, 0.0),
    (BR4, "pop", -30, 0.0), (OPUS4, "pop", -30, 0.0), (CH6_NUM - 0.2, "swish", -30, 0.0), (CH6_NUM, "thump", -27, 0.0),
    (CH6_WORDS[0][1], "pop", -31, 0.2), (CH6_ANIM + 0.3, "clunk", -28, 0.3), (TK[3][1] - TOUT, "swish", -30, 0.0),
    (TK[4][0], "swish", -29, 0.0), (PLUS_CLICK, "click", -26, -0.3), (CONN_ROW, "tick", -30, -0.2), (SUBMENU, "pop", -30, 0.2)] + [
    (ROWS5 + i * 0.12, "tick", -33, 0.1) for i in range(7)] + [
    (SPLIT5, "swish", -31, 0.0), (BITE5, "bite", -28, 0.4), (DOC5, "pop", -30, 0.4), (MSG5, "click", -27, 0.0)] + [
    (h, "tick", -30, -0.4) for h in HOP5] + [
    (KERAK5, "thump", -29, 0.0), (TK[4][1] - TOUT, "swish", -30, 0.0), (TK[5][0], "swish", -29, 0.0)] + [
    (OFF6 + i * 0.08, "click", -32, -0.4) for i in range(7) if i != KEEP6] + [
    (RESEND6, "click", -28, 0.0), (HOP6, "tick", -29, -0.4), (TEJAL6, "ding", -27, 0.3)]


# ---------------------------------------------------------------- palette (Claude's own paper, ink and accent)
PAGE = (245, 244, 237)                        # claude.ai background
CREAM, CREAM_2, WHITE = (250, 249, 245), (240, 238, 230), (255, 255, 255)
INK, GREY, MUTED, HAIR = (20, 20, 19), (115, 112, 104), (160, 156, 148), (222, 219, 210)
ACCENT = (217, 119, 87)
PEACH = (247, 224, 214)
RED, GREEN = (222, 52, 44), (34, 158, 88)
BAR_GREY = (214, 210, 200)
SKEL = (226, 222, 212)
TINTS = [(248, 220, 205), (240, 228, 198), (216, 230, 208), (213, 227, 240), (244, 214, 210), (245, 234, 196)]   # token chunks

# ---------------------------------------------------------------- layout (px)
RGT_X, RGT_W = 2540, 1180        # right zone (head + sway ends near x 2400; his right hand comes up below y 1880)
LFT_X, LFT_W = 160, 1200         # left zone (the head starts near x 1390 on the closest shot)
RAIL_W = 150                     # claude.ai's collapsed sidebar
CX = RAIL_W + (W - RAIL_W) / 2   # centre of the page's content area
COL_X, COL_W = CX - 850, 1700    # the chat column

TF = {k: skia.Typeface.MakeFromFile(f"{SP}/fonts/{v}.ttf") for k, v in {
    "ui": "Inter-Regular", "uisb": "Inter-SemiBold", "bold": "InterDisplay-Bold", "xb": "InterDisplay-ExtraBold",
    "serif": "SourceSerif4-Display", "rb": "Roboto-Regular", "rbm": "Roboto-Medium"}.items()}
_FONTS, _IMGS, _SVG = {}, {}, {}


# ---------------------------------------------------------------- easing + paint
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lerp(a, b, k):
    return a + (b - a) * k


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease_in_out(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_out(x):
    return 1 - (1 - clamp(x)) ** 3


def ease_out_quart(x):
    return 1 - (1 - clamp(x)) ** 4


def ease_in(x):
    return clamp(x) ** 3


def ease_out_back(x, back=1.7):
    x = clamp(x)
    return 1 + (back + 1) * (x - 1) ** 3 + back * (x - 1) ** 2


def bump(t, t0, amp, dur=0.26):
    x = (t - t0) / dur
    return amp * math.sin(math.pi * x) if 0 <= x <= 1 else 0.0


def keys(t, table):
    """piecewise smooth through (time, value) pairs, held at both ends"""
    if t <= table[0][0]:
        return table[0][1]
    for (t0, v0), (t1, v1) in zip(table, table[1:]):
        if t < t1:
            return lerp(v0, v1, smooth((t - t0) / (t1 - t0)))
    return table[-1][1]


def col(rgb, a=1.0):
    return skia.ColorSetARGB(int(255 * clamp(a)), *(int(v) for v in rgb))


def mix(a, b, k):
    return tuple(int(lerp(x, y, clamp(k))) for x, y in zip(a, b))


def paint(rgb, a=1.0, **kw):
    return skia.Paint(Color=col(rgb, a), AntiAlias=True, **kw)


def stroke(rgb, w, a=1.0, **kw):
    kw.setdefault("StrokeCap", skia.Paint.kRound_Cap)
    kw.setdefault("StrokeJoin", skia.Paint.kRound_Join)
    return paint(rgb, a, Style=skia.Paint.kStroke_Style, StrokeWidth=w, **kw)


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


def soft_shadow(c, x, y, w, h, r, a=0.22, sigma=46, dy=22):
    p = paint((0, 0, 0), a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sigma))
    c.drawRRect(rrect(x, y + dy, w, h, r), p)


def font(kind, size):
    key = (kind, round(size, 2))
    if key not in _FONTS:
        f = skia.Font(TF[kind], size)
        f.setSubpixel(True)
        f.setHinting(skia.FontHinting.kNone)
        f.setLinearMetrics(True)
        _FONTS[key] = f
    return _FONTS[key]


def tw(s, kind, size):
    return font(kind, size).measureText(s)


def text(c, s, x, base, kind, size, rgb=INK, a=1.0):
    if a > 0.002:
        c.drawString(s, x, base, font(kind, size), paint(rgb, a))


def ctext(c, s, cx, base, kind, size, rgb=INK, a=1.0):
    text(c, s, cx - tw(s, kind, size) / 2, base, kind, size, rgb, a)


def rtext(c, s, x, base, kind, size, rgb=INK, a=1.0):
    text(c, s, x - tw(s, kind, size), base, kind, size, rgb, a)


def fmt(n):
    return f"{int(round(n)):,}".replace(",", " ")


def image(name):
    if name not in _IMGS:
        arr = np.array(Image.open(f"{SP}/assets/{name}.png").convert("RGBA"))
        _IMGS[name] = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).withDefaultMipmaps()
    return _IMGS[name]


SAMPLE = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def draw_sprite(c, name, cx, cy, size, a=1.0, shadow=True):
    im = image(name)
    k = size / max(im.width(), im.height())
    w, h = im.width() * k, im.height() * k
    p = skia.Paint(AntiAlias=True, Alphaf=clamp(a))
    if shadow:
        p.setImageFilter(skia.ImageFilters.DropShadow(0, size * 0.025, size * 0.035, size * 0.035, col((0, 0, 0), 0.32)))
    c.drawImageRect(im, skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), SAMPLE, p)


def icon(c, name, cx, cy, size, rgb=INK, a=1.0, sw=1.8):
    """a Lucide line icon centred at (cx, cy), size = its 24-unit box in px (from 90sec's glass.py)"""
    if a <= 0:
        return
    key = (name, tuple(int(v) for v in rgb), round(sw, 2))
    if key not in _SVG:
        svg = open(f"{SP}/src/lucide/{name}.svg").read()
        svg = svg.replace("currentColor", "#%02x%02x%02x" % key[1]).replace('stroke-width="2"', f'stroke-width="{sw}"')
        data = skia.Data.MakeWithCopy(svg.encode())
        stream = skia.MemoryStream(data)        # keep both alive: the stream doesn't own the data
        dom = skia.SVGDOM.MakeFromStream(stream)
        if dom is None:
            raise RuntimeError(f"svg failed: {name}")
        dom.setContainerSize(skia.Size(24, 24))
        _SVG[key] = (dom, data, stream)
    c.save()
    c.translate(cx - size / 2, cy - size / 2)
    c.scale(size / 24, size / 24)
    if a < 0.999:
        c.saveLayer(None, skia.Paint(Alphaf=a))
        _SVG[key][0].render(c)
        c.restore()
    else:
        _SVG[key][0].render(c)
    c.restore()


def draw_on(c, path, pnt, k):
    if k <= 0:
        return
    if k < 1:
        total = 0.0
        m = skia.PathMeasure(path, False)
        while True:
            total += m.getLength()
            if not m.nextContour():
                break
        pnt.setPathEffect(skia.DashPathEffect.Make([total * k, total + 10], 0))
    c.drawPath(path, pnt)


def tick(c, cx, cy, r, rgb, k=1.0, w=None):
    p = skia.Path()
    p.moveTo(cx - r * 0.5, cy + r * 0.02)
    p.lineTo(cx - r * 0.12, cy + r * 0.4)
    p.lineTo(cx + r * 0.55, cy - r * 0.38)
    draw_on(c, p, stroke(rgb, w or r * 0.24), k)


def badge(c, x, y, r, t, t0, rgb=GREEN, cross=False):
    """a disc with a white ✓ or ✗ that settles in softly (no overshoot)"""
    k = clamp((t - t0) / 0.3)
    if k <= 0:
        return
    s = lerp(1.25, 1.0, ease_out_quart(k))
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.saveLayerAlpha(None, int(255 * smooth(k * 2)))
    c.drawCircle(0, 6, r, paint((0, 0, 0), 0.22, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * 0.2)))
    c.drawCircle(0, 0, r, paint(rgb))
    d = clamp((t - t0 - 0.08) / 0.2)
    if cross:
        for i, (a, b) in enumerate((((-1, -1), (1, 1)), ((1, -1), (-1, 1)))):
            p = skia.Path()
            p.moveTo(a[0] * r * 0.38, a[1] * r * 0.38)
            p.lineTo(b[0] * r * 0.38, b[1] * r * 0.38)
            draw_on(c, p, stroke(WHITE, r * 0.2), clamp(d * 2 - i))
    else:
        tick(c, 0, 0, r, WHITE, d)
    c.restore()
    c.restore()


def enter(t, t0, dur=0.7):
    """the one soft entrance (90sec): -> (alpha, rise px, scale)"""
    k = clamp((t - t0) / dur)
    e = ease_out_quart(k)
    return clamp(k / 0.45), (1 - e) * 50, lerp(0.95, 1.0, e)


def shown(c, t, t0, t1, x, y, w, h, fn, dur=0.7, out=0.45):
    """draw fn(c) in a w x h box at (x, y) with the soft entrance at t0 and a soft exit at t1"""
    if t < t0 or (t1 is not None and t >= t1 + out):
        return
    a, rise, s = enter(t, t0, dur)
    if t1 is not None and t > t1:
        k = clamp((t - t1) / out)
        a *= 1 - smooth(k)
        rise -= ease_in(k) * 40
        s *= lerp(1.0, 0.97, smooth(k))
    if a <= 0.002:
        return
    c.save()
    c.translate(x + w / 2, y + h / 2 + rise)
    c.scale(s, s)
    c.translate(-w / 2, -h / 2)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    fn(c)
    if a < 0.999:
        c.restore()
    c.restore()


def card(c, w, h, r=54, fill=CREAM):
    soft_shadow(c, 0, 0, w, h, r)
    c.drawRRect(rrect(0, 0, w, h, r), paint(fill))
    c.drawRRect(rrect(0, 0, w, h, r), stroke(HAIR, 3))


def card_head(c, title, size=88, x=56):
    draw_sprite(c, "claude", x + 40, 96, 96, shadow=False)
    text(c, title, x + 110, 126, "serif", size, INK)


def coin(c, cx, cy, r, rgb=ACCENT):
    """the token mark: two stacked coins, drawn as lines"""
    for dy in (r * 0.28, -r * 0.28):
        c.drawOval(skia.Rect.MakeXYWH(cx - r, cy + dy - r * 0.42, 2 * r, r * 0.84), paint(WHITE))
        c.drawOval(skia.Rect.MakeXYWH(cx - r, cy + dy - r * 0.42, 2 * r, r * 0.84), stroke(rgb, r * 0.16))


def pill(c, cx, cy, s, kind, size, fg, bg, pad=60, h=None, a=1.0, border=None):
    h = h or size * 1.75
    w = tw(s, kind, size) + 2 * pad
    c.drawRRect(rrect(cx - w / 2, cy - h / 2, w, h, h / 2), paint(bg, a))
    if border:
        c.drawRRect(rrect(cx - w / 2, cy - h / 2, w, h, h / 2), stroke(border, 3, a))
    ctext(c, s, cx, cy + size * 0.36, kind, size, fg, a)
    return w


def counter_pill(c, xr, y, n, a=1.0, size=76):
    """the token counter: a white pill with the coin mark, right-aligned at xr"""
    s = f"{fmt(n)} token"
    pw = tw(s, "uisb", size) + size * 3.1
    hh = size * 2
    x = xr - pw
    soft_shadow(c, x, y, pw, hh, hh / 2, a=0.12 * a, sigma=30, dy=12)
    c.drawRRect(rrect(x, y, pw, hh, hh / 2), paint(WHITE, a))
    c.drawRRect(rrect(x, y, pw, hh, hh / 2), stroke(HAIR, 3, a))
    if a > 0.99:
        coin(c, x + size * 1.32, y + hh / 2, size * 0.48)
    text(c, s, x + size * 2.2, y + hh / 2 + size * 0.36, "uisb", size, INK, a)


# ---------------------------------------------------------------- the limit card (a recurring object)
LIM_W, LIM_H = 1180, 520
_RNG = np.random.default_rng(3)
CRUMBS = [(_RNG.uniform(-1, 1), _RNG.uniform(-1, 1), _RNG.uniform(0.7, 1.3)) for _ in range(9)]


def bite_table(t_in, start, bites, ends):
    """(time, % left) keys: hold `start`, then one step down per bite"""
    tab = [(t_in, start)]
    for b, v in zip(bites, ends):
        tab += [(b, tab[-1][1]), (b + 0.08, v)]
    return tab


def draw_limit(c, t, table, bites=(), red_at=None, tag=None):
    """Claude's limit as a card in local coords (LIM_W x LIM_H): logo + "Limit" + "5 soat" pill, a meter of what's left, "N % qoldi".
    tag: (time, kind) with kind "out" (red "Limit tugadi") or "ok" (green ✓ "Tejaldi") or "ok_plain" (✓ only)"""
    card(c, LIM_W, LIM_H)
    card_head(c, "Limit")
    pw = tw("5 soat", "uisb", 56) + 150
    c.drawRRect(rrect(LIM_W - 56 - pw, 50, pw, 96, 48), paint(INK))
    ox = LIM_W - 56 - pw + 52
    c.drawCircle(ox, 98, 24, stroke(WHITE, 7))
    c.drawLine(ox, 98, ox, 84, stroke(WHITE, 6))
    c.drawLine(ox, 98, ox + 10, 104, stroke(WHITE, 6))
    text(c, "5 soat", ox + 44, 118, "uisb", 56, WHITE)
    bx, by, bw, bh = 56, 196, LIM_W - 112, 150
    p = keys(t, table) / 100
    red = smooth((t - red_at) / 0.2) if red_at is not None else 0.0
    c.drawRRect(rrect(bx, by, bw, bh, 40), paint(CREAM_2))
    if p > 0.004:
        fw = max(bh * 0.6, bw * p)
        c.save()
        edge = bx + fw
        for b in bites:      # each bite leaves a scalloped edge that heals
            depth = 1 - smooth((t - b - 0.1) / 0.5)
            if b <= t and depth > 0:
                clip = skia.Path()
                for dy, rr in ((0.16, 0.34), (0.54, 0.38), (0.90, 0.30)):
                    clip.addCircle(edge + 4, by + bh * dy, bh * rr * depth)
                c.clipPath(clip, skia.ClipOp.kDifference, True)
        c.drawRRect(rrect(bx, by, fw, bh, 40), paint(mix(ACCENT, RED, red)))
        c.restore()
    for b in bites:
        dt = t - b
        if 0 <= dt < 0.42:
            x0 = bx + bw * keys(b + 0.1, table) / 100
            for ux, uy, s in CRUMBS:
                x = x0 + ux * 140 * dt / 0.42 + 40
                y = by + bh / 2 + uy * 55 - 150 * dt * s + 1500 * dt * dt
                c.drawCircle(x, y, 12 * s * (1 - dt / 0.42), paint(mix(ACCENT, RED, red)))
    rgb = mix(INK, RED, red)
    text(c, f"{int(round(p * 100))} %", bx, by + bh + 120, "xb", 104, rgb)
    text(c, "qoldi", bx + tw(f"{int(round(p * 100))} %", "xb", 104) + 34, by + bh + 120, "ui", 76, GREY)
    if tag:
        t0, kind = tag
        k = enter(t, t0, 0.3)[0]
        if k > 0 and kind == "out":
            pill(c, LIM_W - 56 - (tw("Limit tugadi", "uisb", 58) + 120) / 2, by + bh + 88, "Limit tugadi", "uisb", 58, WHITE, RED, a=k)
        elif kind in ("ok", "ok_plain"):
            if kind == "ok":
                text(c, "Tejaldi", LIM_W - 200 - tw("Tejaldi", "uisb", 66), by + bh + 112, "uisb", 66, GREEN, k)
            badge(c, LIM_W - 120, by + bh + 88, 60, t, t0)


# ---------------------------------------------------------------- the 8-lifehack navigator (a recurring object)
NAV_T, NAV_G = 150, 26
NAV_ROW = 8 * NAV_T + 7 * NAV_G
NAV_DOCK_XY, NAV_DOCK_S = (150, 110), 0.6


def nav_tile(c, x, y, s, i, cur=0.0, done=0.0, a=1.0):
    ts = NAV_T * s
    c.save()
    c.translate(x, y)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    grow = 1 + 0.08 * cur
    c.translate(ts / 2, ts / 2)
    c.scale(grow, grow)
    c.translate(-ts / 2, -ts / 2)
    soft_shadow(c, 0, 0, ts, ts, ts * 0.28, a=0.2, sigma=ts * 0.18, dy=ts * 0.08)
    c.drawRRect(rrect(0, 0, ts, ts, ts * 0.28), paint(mix(WHITE, ACCENT, cur)))
    c.drawRRect(rrect(0, 0, ts, ts, ts * 0.28), stroke(mix(HAIR, ACCENT, cur), 3 * s))
    ctext(c, str(i + 1), ts / 2, ts / 2 + ts * 0.2, "uisb", ts * 0.52, mix(GREY, WHITE, cur))
    if done > 0:
        c.save()
        c.translate(ts * 0.86, ts * 0.12)
        k = ease_out_quart(done)
        c.scale(lerp(1.3, 1.0, k), lerp(1.3, 1.0, k))
        c.drawCircle(0, 0, ts * 0.22, paint(GREEN, smooth(done * 2)))
        tick(c, 0, 0, ts * 0.22, WHITE, clamp(done * 1.5 - 0.3))
        c.restore()
    if a < 0.999:
        c.restore()
    c.restore()

# ---------------------------------------------------------------- a claude.ai thread (pages and the mini cards on his face)
class Msg:
    def __init__(self, kind, t0, text=None, lines=None, red=None, words=None, swap=None):
        self.kind, self.t0, self.text, self.lines, self.red, self.words = kind, t0, text, lines, red, words
        self.swap = swap              # (t, new lines, new red): a reply that regenerates


def msg_h(m, k):
    if m.kind == "u":
        return 130 * k
    return (40 + len(m.lines) * 56 + 20) * k


MSG_GAP = 44


def thread_layout(msgs, t, k):
    """-> [(msg, y, grow)], total height; each message grows in as it appears"""
    out, y = [], 0.0
    for m in msgs:
        g = ease_out_quart((t - m.t0) / 0.45)
        if g <= 0:
            continue
        out.append((m, y, g))
        y += (msg_h(m, k) + MSG_GAP * k) * g
    return out, y


def draw_msg(c, m, x, y, w, t, k, lit=0.0, size=64):
    a = smooth((t - m.t0) / 0.3)
    if a <= 0.002:
        return
    if m.kind == "u":
        hh = 130 * k
        if m.text is not None or m.words is not None:
            s = m.text if m.text is not None else " ".join(wd for wd, _ in m.words)
            bw = tw(s, "ui", size * k) + 90 * k
        else:
            bw = w * 0.85 * m.lines[0] + 90 * k
        bw = min(bw, w)
        bx = x + w - bw
        c.drawRRect(rrect(bx, y, bw, hh - 18 * k, 36 * k), paint(mix(CREAM_2, PEACH, lit), a))
        if m.words is not None:
            xx = bx + 45 * k
            for wd, t0 in m.words:
                wa = smooth((t - t0 + 0.04) / 0.16) * a
                text(c, wd, xx, y + 76 * k, "ui", size * k, INK, wa)
                xx += tw(wd + " ", "ui", size * k)
        elif m.text is not None:
            text(c, m.text, bx + 45 * k, y + 76 * k, "ui", size * k, INK, a)
        else:
            c.drawRRect(rrect(bx + 45 * k, y + 38 * k, bw - 90 * k, 34 * k, 17 * k), paint(BAR_GREY, a))
    else:
        lines, red = m.lines, m.red
        rega = 1.0
        if m.swap is not None and t >= m.swap[0]:
            g = (t - m.swap[0]) / 0.5
            if g < 0.5:
                rega = 1 - smooth(g * 2)
            else:
                lines, red = m.swap[1], m.swap[2]
                rega = smooth((g - 0.5) * 2)
        hh = msg_h(m, k)
        if lit > 0:
            c.drawRRect(rrect(x - 26 * k, y - 10 * k, w * 0.98, hh - 12 * k, 30 * k), paint(PEACH, 0.9 * lit * a))
        draw_sprite(c, "claude", x + 30 * k, y + 50 * k, 56 * k, a=a, shadow=False)
        for i, lw in enumerate(lines):
            rgb = (240, 190, 182) if i == red else SKEL
            c.drawRRect(rrect(x + 100 * k, y + (30 + i * 56) * k, (w - 140 * k) * lw, 32 * k, 16 * k), paint(rgb, a * rega))


def draw_thread(c, msgs, t, x, y0, w, avail, k=1.0, sweep=None, size=64):
    """the column, scrolled so the newest message stays in view; sweep = (t0, t1): an orange read line runs it top to bottom"""
    lay, total = thread_layout(msgs, t, k)
    scroll = max(0.0, total - avail)
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x - 60 * k, y0 - 20, w + 120 * k, avail + 40))
    sy = None
    if sweep is not None and t >= sweep[0]:
        lay0, tot0 = thread_layout(msgs, sweep[0], k)
        p = clamp((t - sweep[0]) / (sweep[1] - sweep[0]))
        sy = p * tot0
    for m, y, g in lay:
        lit = 0.0
        if sy is not None:
            mid = y + msg_h(m, k) / 2
            if sy >= mid:
                t_pass = sweep[0] + mid / max(1.0, thread_layout(msgs, sweep[0], k)[1]) * (sweep[1] - sweep[0])
                lit = lerp(0.35, 1.0, math.exp(-(t - t_pass) / 0.35))
                lit *= 1 - smooth((t - sweep[1] - 1.2) / 0.6)
        draw_msg(c, m, x, y0 + y - scroll, w, t, k, lit, size)
    if sy is not None and t < sweep[1] + 0.25:
        la = 1 - smooth((t - sweep[1]) / 0.25)
        yy = y0 + sy - scroll
        grad = skia.GradientShader.MakeLinear([skia.Point(0, yy - 160 * k), skia.Point(0, yy)], [col(ACCENT, 0), col(ACCENT, 0.16 * la)])
        c.drawRect(skia.Rect.MakeXYWH(x - 40 * k, yy - 160 * k, w + 80 * k, 160 * k), skia.Paint(Shader=grad))
        c.drawRRect(rrect(x - 40 * k, yy - 4 * k, w + 80 * k, 8 * k, 4 * k), paint(ACCENT, la))
    c.restore()


def mini_thread_card(c, t, msgs, sweep, tokens, size=64):
    """left zone: the thread as a cream card with the token counter in its header"""
    w, h, k = LFT_W, 1150, 0.85
    card(c, w, h)
    card_head(c, "Claude")
    counter_pill(c, w - 50, 46, tokens, size=50)
    c.drawLine(0, 190, w, 190, stroke(HAIR, 3))
    draw_thread(c, msgs, t, 90, 240, w - 180, h - 300, k, sweep, size)


# ---------------------------------------------------------------- the claude.ai page
def draw_rail(c):
    """claude.ai's collapsed sidebar: logo, new chat, chats, projects; the avatar at the bottom"""
    c.drawRect(skia.Rect.MakeXYWH(0, 0, RAIL_W, H), paint((240, 238, 230)))
    c.drawLine(RAIL_W, 0, RAIL_W, H, stroke(HAIR, 3))
    draw_sprite(c, "claude", RAIL_W / 2, 110, 70, shadow=False)
    c.drawCircle(RAIL_W / 2, 270, 44, paint(ACCENT))
    c.drawLine(RAIL_W / 2 - 18, 270, RAIL_W / 2 + 18, 270, stroke(WHITE, 7))
    c.drawLine(RAIL_W / 2, 252, RAIL_W / 2, 288, stroke(WHITE, 7))
    icon(c, "message-circle", RAIL_W / 2, 400, 64, GREY)
    icon(c, "layout-template", RAIL_W / 2, 510, 64, GREY)
    c.drawCircle(RAIL_W / 2, H - 110, 46, paint(INK))
    ctext(c, "X", RAIL_W / 2, H - 92, "uisb", 50, WHITE)


def draw_page_base(c, rail=1.0):
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))
    if rail >= 0.999:
        draw_rail(c)
    elif rail > 0.002:
        c.saveLayerAlpha(None, int(255 * rail))
        draw_rail(c)
        c.restore()


def send_button(c, x, y, press=1.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(press, press)
    c.drawRRect(rrect(-56, -56, 112, 112, 28), paint(ACCENT, a))
    pen = stroke(WHITE, 10, a)
    c.drawLine(0, 26, 0, -26, pen)
    c.drawLine(-22, -4, 0, -26, pen)
    c.drawLine(22, -4, 0, -26, pen)
    c.restore()


def composer(c, x, y, w, h, t, typed=None, caret=False, a=1.0, press=1.0, size=88):
    soft_shadow(c, x, y, w, h, 48, a=0.10 * a, sigma=40, dy=18)
    c.drawRRect(rrect(x, y, w, h, 48), paint(WHITE, a))
    c.drawRRect(rrect(x, y, w, h, 48), stroke(HAIR, 3, a))
    if typed:
        text(c, typed, x + 70, y + 120, "ui", size, INK, a)
        if caret and int(t * 2.4) % 2 == 0:
            c.drawRect(skia.Rect.MakeXYWH(x + 70 + tw(typed, "ui", size) + 8, y + 120 - size * 0.78, 7, size * 0.98), paint(ACCENT, a))
    else:
        text(c, "Claudeʼga yozing", x + 70, y + 120, "ui", size, (172, 168, 160), a)
    by = y + h - 76
    chip = "Opus 5.5"
    cw = tw(chip, "uisb", 46) + 70
    c.drawRRect(rrect(x + w - cw - 190, by - 40, cw, 80, 26), paint(CREAM_2, a))
    ctext(c, chip, x + w - cw / 2 - 190, by + 16, "uisb", 46, INK, a)
    send_button(c, x + w - 96, by, press, a)


def typed_at(s, t, t0, t1):
    n = int(round(len(s) * clamp((t - t0) / (t1 - t0))))
    return s[:n]



# ---------------------------------------------------------------- the cursor
CUR_PTS = [(0, 0), (0, 17.4), (4.0, 13.7), (6.9, 20.3), (9.4, 19.2), (6.6, 12.8), (11.6, 12.8)]
CUR_PATH = skia.Path()
CUR_PATH.moveTo(*CUR_PTS[0])
for _pt in CUR_PTS[1:]:
    CUR_PATH.lineTo(*_pt)
CUR_PATH.close()


def draw_cursor(c, x, y, s=8.6, a=1.0, press=1.0):
    if a <= 0.002:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * press, s * press)
    c.save()
    c.translate(0.35, 0.9)
    c.drawPath(CUR_PATH, paint((0, 0, 0), 0.38 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.9)))
    c.restore()
    c.drawPath(CUR_PATH, paint(WHITE, a, Style=skia.Paint.kStroke_Style, StrokeWidth=2.1, StrokeJoin=skia.Paint.kRound_Join))
    c.drawPath(CUR_PATH, paint((0, 0, 0), a))
    c.restore()


def copy_icon(c, cx, cy, s, rgb, a=1.0):
    c.drawRRect(rrect(cx - s * 0.32, cy - s * 0.18, s * 0.5, s * 0.5, s * 0.08), stroke(rgb, s * 0.075, a))
    c.drawRRect(rrect(cx - s * 0.16, cy - s * 0.34, s * 0.5, s * 0.5, s * 0.08), stroke(rgb, s * 0.075, a))



# ---------------------------------------------------------------- small drawn icons (no Lucide file for these)
def sun_icon(c, cx, cy, r, rgb=ACCENT, a=1.0, rays=1.0):
    c.drawCircle(cx, cy, r, paint(rgb, a))
    for i in range(8):
        k = clamp(rays * 1.6 - i * 0.08)
        if k <= 0:
            continue
        ang = math.radians(i * 45 - 90)
        r0, r1 = r * 1.35, r * lerp(1.35, 1.75, k)
        c.drawLine(cx + r0 * math.cos(ang), cy + r0 * math.sin(ang), cx + r1 * math.cos(ang), cy + r1 * math.sin(ang),
                   stroke(rgb, r * 0.16, a))


def cal_icon(c, cx, cy, s, rgb, a=1.0, sw=None):
    sw = sw or s * 0.08
    c.drawRRect(rrect(cx - s * 0.42, cy - s * 0.34, s * 0.84, s * 0.76, s * 0.1), stroke(rgb, sw, a))
    c.drawLine(cx - s * 0.42, cy - s * 0.08, cx + s * 0.42, cy - s * 0.08, stroke(rgb, sw, a))
    for dx in (-0.2, 0.2):
        c.drawLine(cx + s * dx, cy - s * 0.46, cx + s * dx, cy - s * 0.24, stroke(rgb, sw, a))


def mail_icon(c, cx, cy, s, rgb, a=1.0):
    sw = s * 0.08
    c.drawRRect(rrect(cx - s * 0.42, cy - s * 0.3, s * 0.84, s * 0.6, s * 0.08), stroke(rgb, sw, a))
    p = skia.Path()
    p.moveTo(cx - s * 0.4, cy - s * 0.26)
    p.lineTo(cx, cy + s * 0.04)
    p.lineTo(cx + s * 0.4, cy - s * 0.26)
    c.drawPath(p, stroke(rgb, sw, a))


def folder_icon(c, cx, cy, s, rgb, a=1.0):
    p = skia.Path()
    x0, y0 = cx - s * 0.42, cy - s * 0.3
    p.moveTo(x0, y0 + s * 0.62)
    p.lineTo(x0, y0)
    p.lineTo(x0 + s * 0.3, y0)
    p.lineTo(x0 + s * 0.38, y0 + s * 0.1)
    p.lineTo(x0 + s * 0.84, y0 + s * 0.1)
    p.lineTo(x0 + s * 0.84, y0 + s * 0.62)
    p.close()
    c.drawPath(p, stroke(rgb, s * 0.08, a))


def code_icon(c, cx, cy, s, rgb, a=1.0):
    sw = s * 0.09
    for d in (-1, 1):
        p = skia.Path()
        p.moveTo(cx + d * s * 0.16, cy - s * 0.24)
        p.lineTo(cx + d * s * 0.4, cy)
        p.lineTo(cx + d * s * 0.16, cy + s * 0.24)
        c.drawPath(p, stroke(rgb, sw, a))


def bolt_icon(c, cx, cy, s, rgb, a=1.0):
    p = skia.Path()
    for x, y in ((0.06, -0.44), (-0.26, 0.06), (0.0, 0.06), (-0.06, 0.44), (0.26, -0.06), (0.0, -0.06)):
        (p.moveTo if p.isEmpty() else p.lineTo)(cx + s * x, cy + s * y)
    p.close()
    c.drawPath(p, paint(rgb, a))


def clock_icon(c, cx, cy, s, rgb, a=1.0):
    sw = s * 0.09
    c.drawCircle(cx, cy, s * 0.4, stroke(rgb, sw, a))
    c.drawLine(cx, cy, cx, cy - s * 0.22, stroke(rgb, sw, a))
    c.drawLine(cx, cy, cx + s * 0.16, cy + s * 0.08, stroke(rgb, sw, a))


def plug_icon(c, cx, cy, s, rgb, a=1.0):
    sw = s * 0.09
    c.drawRRect(rrect(cx - s * 0.26, cy - s * 0.1, s * 0.52, s * 0.34, s * 0.1), stroke(rgb, sw, a))
    for dx in (-0.12, 0.12):
        c.drawLine(cx + s * dx, cy - s * 0.1, cx + s * dx, cy - s * 0.34, stroke(rgb, sw, a))
    c.drawLine(cx, cy + s * 0.24, cx, cy + s * 0.44, stroke(rgb, sw, a))


def conn_tile(c, cx, cy, s, i, a=1.0):
    """a connector's mark: its logo, or its brand colour as a squircle with a line icon"""
    name, kind, rgb = CONNECTORS[i]
    if kind.startswith("@"):
        c.drawRRect(rrect(cx - s / 2, cy - s / 2, s, s, s * 0.26), paint(WHITE, a))
        c.drawRRect(rrect(cx - s / 2, cy - s / 2, s, s, s * 0.26), stroke(HAIR, 3, a))
        draw_sprite(c, kind[1:], cx, cy, s * 0.7, a, shadow=False)
        return
    c.drawRRect(rrect(cx - s / 2, cy - s / 2, s, s, s * 0.26), paint(rgb, a))
    fn = {"mail": mail_icon, "folder": folder_icon, "calendar": cal_icon, "code": code_icon, "bolt": bolt_icon}[kind]
    fn(c, cx, cy, s * 0.62, WHITE, a)


def toggle(c, x, y, h, on, a=1.0):
    """a switch, x/y = its left/top; on in 0..1"""
    w = h * 1.75
    c.drawRRect(rrect(x, y, w, h, h / 2), paint(mix(BAR_GREY, ACCENT, on), a))
    k = smooth(on)
    c.drawCircle(x + lerp(h / 2, w - h / 2, k), y + h / 2, h * 0.4, paint(WHITE, a))


# ---------------------------------------------------------------- a full-screen chapter: the number gets big, then the title, then an animation
def nav_row(c, t, cx, y, s, cur, done_at, t_in, a=1.0):
    """the 8 tiles in a row centred at cx: tiles before cur are done, cur is lit; done_at = (time, i) ticks one more"""
    row = (8 * NAV_T + 7 * NAV_G) * s
    for i in range(8):
        ea, er, _ = enter(t, t_in + i * 0.04, 0.6)
        done = 1.0 if i < cur else 0.0
        lit = 1.0 if i == cur else 0.0
        if done_at is not None and i == done_at[1]:
            done = clamp((t - done_at[0]) / 0.35)
            lit = 1 - smooth((t - done_at[0]) / 0.35)
        nav_tile(c, cx - row / 2 + i * (NAV_T + NAV_G) * s, y + er * 0.5, s, i, lit, done, ea * a)


CH_TX = 1380                    # part 1's chapter page (draw_chapter_page in _work/clusag1): title column


def chapter(c, t, n, t_num, t_label, words, anim, out=None, t_in=None):
    """n-lifehack, laid out as part 1's chapter page: the 8 tiles on top (earlier ones ✓, this one orange), the number lands at
    1500 px in the middle and glides left to 1150 px on the "lifehack" word, "lifehack" + the serif title build at x 1380 (word by
    word here), anim(c, t, x, y, w, h) draws in the area under the title. out: the drift away to the next scene"""
    a_out = 1.0 if out is None else 1 - smooth((t - out) / 0.5)
    if a_out <= 0:
        return
    t_in = t_num - 0.45 if t_in is None else t_in
    c.save()
    if out is not None and t > out:
        c.translate(-900 * ease_in_out((t - out) / 0.8), 0)
    c.saveLayerAlpha(None, int(255 * a_out))
    ns = 0.8
    nx0 = W / 2 - NAV_ROW * ns / 2
    for i in range(8):
        a, rise, _ = enter(t, t_in + 0.1 + i * 0.03, 0.5)
        cur = smooth((t - t_num) / 0.35) if i == n - 1 else 0.0
        nav_tile(c, nx0 + i * (NAV_T + NAV_G) * ns, 150 + rise * 0.6, ns, i, cur, 1.0 if i < n - 1 else 0.0, a)
    g = ease_in_out((t - t_label) / 0.6)
    size = lerp(1500, 1150, g)
    cx, cy = lerp(W / 2, 760, g), lerp(1180, 1200, g)
    a, rise, s_ = enter(t, t_num - 0.04, 0.6)
    s_ = lerp(0.85, 1.0, (s_ - 0.95) / 0.05)
    c.save()
    c.translate(cx, cy + rise)
    c.scale(s_, s_)
    ctext(c, str(n), 0, size * 0.35, "serif", size, ACCENT, a)
    c.restore()
    tx = CH_TX
    la, lr, _ = enter(t, t_label + 0.4, 0.5)
    text(c, "lifehack", tx, 700 + lr, "uisb", 100, ACCENT, la)
    lines, line, ww = [], [], 0.0
    for wd, t0 in words:          # wrap to the page's width
        w_ = tw(wd + " ", "serif", 220)
        if line and ww + w_ > W - 200 - tx:
            lines.append(line)
            line, ww = [], 0.0
        line.append((wd, t0, ww))
        ww += w_
    lines.append(line)
    for j, ln in enumerate(lines):
        for wd, t0, x in ln:
            wa, wr, _ = enter(t, t0 - 0.05, 0.55)
            text(c, wd, tx + x, 930 + j * 240 + wr, "serif", 220, INK, wa)
    ay = 1080 + 240 * (len(lines) - 1)
    anim(c, t, tx, ay, W - 200 - tx, H - 160 - ay)
    c.restore()
    c.restore()


def anim_salom(c, t, x, y, w, h):
    """a sun comes up over a horizon, and a "Salom!" bubble pops out of it"""
    k = ease_out_quart((t - CH5_ANIM + 0.2) / 0.9)
    if k <= 0:
        return
    hy = y + h * 0.62
    c.drawLine(x, hy, x + 900, hy, stroke(HAIR, 8, smooth(k * 2)))
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(x - 200, y - 400, x + 1200, hy))
    sun_icon(c, x + 300, hy + lerp(200, -90, k), 150, ACCENT, 1.0, clamp((t - CH5_ANIM - 0.3) / 0.6))
    c.restore()
    ba, br, bs = enter(t, CH5_ANIM + 0.35, 0.6)
    if ba > 0:
        bw = tw("Salom!", "ui", 130) + 140
        bx, by = x + 640, hy - 420 + br
        c.drawRRect(rrect(bx, by, bw, 220, 70), paint(CREAM_2, ba))
        text(c, "Salom!", bx + 70, by + 154, "ui", 130, INK, ba)


def anim_plug(c, t, x, y, w, h):
    """a plug slides into Claude: the connector's line and the spark light up"""
    k = ease_in_out((t - CH6_ANIM + 0.1) / 0.6)
    a = smooth((t - CH6_ANIM + 0.4) / 0.4)
    if a <= 0:
        return
    cy = y + h * 0.45
    sx = x + 1100
    c.drawRRect(rrect(sx - 130, cy - 130, 260, 260, 70), paint(WHITE, a))
    c.drawRRect(rrect(sx - 130, cy - 130, 260, 260, 70), stroke(HAIR, 4, a))
    draw_sprite(c, "claude", sx, cy, 170, a, shadow=False)
    px = lerp(x + 150, sx - 330, k)
    c.drawLine(x - 40, cy, px - 90, cy, stroke(MUTED, 14, a))
    c.save()
    c.translate(px, cy)
    c.rotate(-90)
    plug_icon(c, 0, 0, 260, INK, a)
    c.restore()
    if t >= CH6_ANIM + 0.5:
        rk = (t - CH6_ANIM - 0.5) / 0.5
        if rk < 1:
            c.drawCircle(sx, cy, 150 + 120 * ease_out(rk), stroke(ACCENT, 10 * (1 - rk), 1 - rk))
        c.drawLine(sx - 330 + 60, cy, sx - 140, cy, stroke(ACCENT, 14, smooth(rk * 2)))


def drift(t, t0, dur=0.8):
    """0..1 page change: the old content leaves left, the new one comes from the right"""
    return ease_in_out((t - t0) / dur)


def with_drift(c, e, side, fn):
    """draw fn shifted for a drift of e (side -1 = leaving, +1 = arriving)"""
    a = 1 - e if side < 0 else e
    if a <= 0.002:
        return
    dx = -900 * e if side < 0 else 900 * (1 - e)
    c.save()
    c.translate(dx, 0)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    fn(c)
    if a < 0.999:
        c.restore()
    c.restore()


# ---------------------------------------------------------------- the 5-hour ring
def ring_timer(c, t, cx, cy, r, t_start, a=1.0, label=True):
    """five hour segments; once started the time runs down (fast) and the segments empty clockwise"""
    run = max(0.0, t - t_start) * 160           # seconds of limit time per second on screen
    left = max(0.0, 5 * 3600 - run)
    sw = r * 0.16
    for i in range(5):
        a0 = -90 + i * 72 + 3
        p = skia.Path()
        p.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), a0, 66)
        c.drawPath(p, stroke(CREAM_2, sw, a, StrokeCap=skia.Paint.kButt_Cap))
        # segment i is hour i of the window; it empties from its start as time passes
        used = clamp(run / 3600 - i)
        if used < 1:
            p2 = skia.Path()
            p2.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), a0 + 66 * used, 66 * (1 - used))
            c.drawPath(p2, stroke(ACCENT, sw, a, StrokeCap=skia.Paint.kButt_Cap))
    hh, rem = divmod(int(left), 3600)
    mm, ss = divmod(rem, 60)
    ctext(c, f"{hh}:{mm:02d}:{ss:02d}", cx, cy + r * 0.12, "bold", r * 0.42, INK, a)
    if label:
        ctext(c, "5 soatlik limit", cx, cy + r * 0.42, "uisb", r * 0.13, GREY, a)


# ---------------------------------------------------------------- the day timeline: windows with their limit as coins
TL_X0, TL_X1 = 560, 3560        # 06:00 .. 18:00
PXH = (TL_X1 - TL_X0) / 12


def hx(h):
    return TL_X0 + (h - 6) * PXH


def big_coin(c, x, y, r, state, a=1.0):
    """state 1 = full, 0 = an empty dashed slot; the coin fills from the rim"""
    if state < 1:
        p = paint(BAR_GREY, a, Style=skia.Paint.kStroke_Style, StrokeWidth=r * 0.1)
        p.setPathEffect(skia.DashPathEffect.Make([r * 0.3, r * 0.22], 0))
        c.drawCircle(x, y, r, p)
    if state > 0:
        s = lerp(0.6, 1.0, ease_out_quart(state))
        c.drawCircle(x, y, r * s, paint(ACCENT, a * smooth(state * 2)))
        c.drawCircle(x, y, r * s * 0.66, stroke(WHITE, r * 0.1, a * 0.8 * smooth(state * 2)))


def eaten_coin(c, x, y, r, k, a=1.0):
    """a coin being eaten: it jumps up and fades out"""
    if 0 < k < 1:
        e = ease_out(k)
        c.drawCircle(x + 20 * e, y - 220 * e, r * (1 - 0.3 * e), paint(ACCENT, a * (1 - k)))


def draw_axis(c, y, a=1.0, labels=True):
    c.drawLine(TL_X0 - 40, y, TL_X1 + 40, y, stroke(HAIR, 6, a))
    for h in range(6, 19):
        x = hx(h)
        c.drawLine(x, y - 14, x, y + 14, stroke(MUTED, 4, a))
        if labels:
            ctext(c, f"{h:02d}:00", x, y + 86, "uisb", 50, GREY, a)


def draw_window(c, t, h0, y, t_in, eat=None, label="5 soat", idle_from=None, a=1.0, fresh=False, passed=None):
    """a 5-hour window from h0 on the axis at y, with ten coins (its limit); eat = (t0, t1, h_from, h_to): coins go in order"""
    ea, er, es = enter(t, t_in, 0.6)
    ea *= a
    if ea <= 0.002:
        return
    x0, x1 = hx(h0), hx(h0 + 5)
    top, bot = y - WIN_H - 40, y - 40
    c.save()
    c.translate((x0 + x1) / 2, (top + bot) / 2 + er)
    c.scale(es, es)
    c.translate(-(x0 + x1) / 2, -(top + bot) / 2)
    c.saveLayerAlpha(None, int(255 * ea))
    c.drawRRect(rrect(x0, top, x1 - x0, bot - top, 44), paint((251, 236, 228)))
    c.drawRRect(rrect(x0, top, x1 - x0, bot - top, 44), stroke(ACCENT, 6))
    if passed is not None:
        hp = keys(t, passed)
        if hp > h0:
            xp = hx(min(hp, h0 + 5))
            c.save()
            c.clipRRect(rrect(x0, top, x1 - x0, bot - top, 44), True)
            c.drawRect(skia.Rect.MakeLTRB(x0, top, xp, bot), paint((236, 232, 223)))
            c.restore()
    text(c, label, x0 + 44, top + 96, "uisb", 70, ACCENT)
    if idle_from is not None and t >= idle_from[0]:
        k = smooth((t - idle_from[0]) / 0.5)
        ix = hx(idle_from[1])
        c.save()
        c.clipRRect(rrect(ix, top, x1 - ix, bot - top, 44), True)
        c.clipRect(skia.Rect.MakeLTRB(ix, top, x1, bot))
        c.drawRect(skia.Rect.MakeLTRB(ix, top, x1, bot), paint((232, 229, 221), k))
        for j in range(-20, 40):
            xx = ix + j * 60
            c.drawLine(xx, bot, xx + (bot - top), top, stroke((214, 210, 200), 10, k))
        c.restore()
    n, r = 10, 74
    pitch = (x1 - x0 - 220) / 4
    for i in range(n):
        cx_ = x0 + 110 + (i % 5) * pitch
        cy = top + 240 + (i // 5) * 190
        state = 1.0
        if fresh:
            state = clamp((t - t_in - 0.2 - i * 0.05) / 0.25)
        k_eat = 0.0
        if eat is not None:
            te = eat[0] + (i + 0.5) * (eat[1] - eat[0]) / n
            k_eat = (t - te) / 0.35
            if k_eat >= 0:
                state = 0.0
        big_coin(c, cx_, cy, r, state)
        eaten_coin(c, cx_, cy, r, k_eat)
    c.restore()
    c.restore()


def time_cursor(c, t, table, y, a=1.0, top=None, qmark=None):
    """you on the axis: a line through the windows and the avatar disc"""
    h = keys(t, table)
    x = hx(h)
    if top is not None:
        c.drawLine(x, top, x, y, stroke(INK, 5, 0.45 * a))
    c.drawCircle(x, y, 50, paint(INK, a))
    ctext(c, "X", x, y + 20, "uisb", 54, WHITE, a)
    if qmark is not None and t >= qmark:
        qa, qr, _ = enter(t, qmark, 0.4)
        c.drawCircle(x + 90, y - 300 + qr, 64, paint(WHITE, qa * a))
        c.drawCircle(x + 90, y - 300 + qr, 64, stroke(HAIR, 3, qa * a))
        ctext(c, "?", x + 90, y - 270 + qr, "bold", 90, ACCENT, qa * a)
    return x


def chip(c, t, t0, h, y, icon_name, label, a=1.0):
    ea, er, _ = enter(t, t0, 0.5)
    ea *= a
    if ea <= 0.002:
        return
    w = tw(label, "uisb", 68) + 200
    x = hx(h) - w / 2
    c.drawRRect(rrect(x, y + er, w, 136, 68), paint(WHITE, ea))
    c.drawRRect(rrect(x, y + er, w, 136, 68), stroke(HAIR, 3, ea))
    icon(c, icon_name, x + 80, y + 68 + er, 70, GREY, ea, sw=2.0)
    text(c, label, x + 136, y + 92 + er, "uisb", 68, INK, ea)


def model_chip(c, t, t0, x, y, name, a=1.0):
    ea, er, es = enter(t, t0, 0.5)
    ea *= a
    if ea <= 0.002:
        return
    w = tw(name, "uisb", 60) + 170
    c.save()
    c.translate(x, y + er)
    c.scale(es, es)
    soft_shadow(c, -w / 2, -60, w, 120, 60, a=0.16 * ea, sigma=24, dy=10)
    c.drawRRect(rrect(-w / 2, -60, w, 120, 60), paint(INK, ea))
    draw_sprite(c, "claude", -w / 2 + 66, 0, 60, ea, shadow=False)
    text(c, name, -w / 2 + 116, 22, "uisb", 60, WHITE, ea)
    c.restore()


def bracket(c, t, t0, h0, h1, y, label, rgb=ACCENT):
    k = ease_in_out((t - t0) / 0.4)
    if k <= 0:
        return
    x0, x1 = hx(h0), hx(h0) + (hx(h1) - hx(h0)) * k
    c.drawLine(x0, y, x1, y, stroke(rgb, 10))
    c.drawLine(x0, y, x0, y + 40, stroke(rgb, 10))
    if k >= 1:
        c.drawLine(x1, y, x1, y + 40, stroke(rgb, 10))
    la = enter(t, t0 + 0.2, 0.4)[0]
    pill(c, (hx(h0) + hx(h1)) / 2, y - 80, label, "uisb", 62, WHITE, rgb, pad=50, a=la)


def flag(c, t, t0, h, y, label, rgb, icon_fn=None, a=1.0):
    """a marker standing on the axis at hour h: a pill with an optional drawn icon"""
    ea, er, _ = enter(t, t0, 0.5)
    ea *= a
    if ea <= 0.002:
        return
    w = tw(label, "uisb", 58) + (180 if icon_fn else 100)
    x = hx(h) - w / 2
    fy = y - WIN_H - 200
    c.drawLine(hx(h), fy + 60, hx(h), y, stroke(rgb, 5, 0.5 * ea))
    c.drawRRect(rrect(x, fy + er, w, 120, 60), paint(rgb, ea))
    if icon_fn:
        icon_fn(c, x + 66, fy + 60 + er, 34, WHITE, ea)
    text(c, label, x + (116 if icon_fn else 50), fy + 80 + er, "uisb", 58, WHITE, ea)


def sun_fn(c, x, y, r, rgb, a):
    sun_icon(c, x, y, r * 0.6, rgb, a)


# ---------------------------------------------------------------- B1: lifehack 5, the salom, the ring, the morning on the timeline
def page_b1(c, t):
    e2 = drift(t, S2_IN)
    draw_page_base(c, e2)
    e3 = drift(t, TL_IN)
    if e2 < 1:
        chapter(c, t, 5, CH5_NUM, CH5_LABEL, CH5_WORDS, anim_salom, out=S2_IN)
    if e2 > 0 and e3 < 1:
        with_drift(c, e2, +1, lambda cc: b1_salom(cc, t, e3))
    if e3 > 0:
        with_drift(c, e3, +1, lambda cc: b1_timeline(cc, t))


def analog_clock(c, cx, cy, r, hours, a=1.0):
    soft_shadow(c, cx - r, cy - r, 2 * r, 2 * r, r, a=0.16 * a, sigma=40, dy=18)
    c.drawCircle(cx, cy, r, paint(WHITE, a))
    c.drawCircle(cx, cy, r, stroke(HAIR, 6, a))
    for i in range(12):
        ang = math.radians(i * 30 - 90)
        r0 = r * (0.8 if i % 3 else 0.74)
        c.drawLine(cx + r0 * math.cos(ang), cy + r0 * math.sin(ang), cx + r * 0.88 * math.cos(ang), cy + r * 0.88 * math.sin(ang),
                   stroke(MUTED if i % 3 else INK, r * (0.025 if i % 3 else 0.04), a))
    ha = math.radians((hours % 12) * 30 - 90)
    ma = math.radians((hours % 1) * 360 - 90)
    c.drawLine(cx, cy, cx + r * 0.48 * math.cos(ha), cy + r * 0.48 * math.sin(ha), stroke(INK, r * 0.07, a))
    c.drawLine(cx, cy, cx + r * 0.72 * math.cos(ma), cy + r * 0.72 * math.sin(ma), stroke(INK, r * 0.045, a))
    c.drawCircle(cx, cy, r * 0.06, paint(ACCENT, a))


def b1_salom(c, t, e_out):
    """the clock goes to 07:00 with the sun behind it; "Salom!" types and sends; then the 5-hour ring and its Start"""
    # 1) clock + sun (left), composer (right)
    k_ring = drift(t, RING_IN)
    hours = lerp(6.45, 7.0, ease_in_out((t - CLOCK7) / 0.7))
    sunk = ease_out_quart((t - CLOCK7) / 1.0)
    cxl, cyl = 1060, 1050
    if k_ring < 1:
        c.save()
        c.translate(-900 * k_ring, 0)
        c.saveLayerAlpha(None, int(255 * (1 - k_ring)))
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(0, 0, W, 1620))
        sun_icon(c, cxl + 300, lerp(1500, 640, sunk), 170, ACCENT, 1.0, clamp((t - CLOCK7 - 0.4) / 0.6))
        c.restore()
        c.drawLine(300, 1620, 1900, 1620, stroke(HAIR, 8))
        analog_clock(c, cxl, cyl, 420, hours)
        ctext(c, f"0{int(hours)}:{int(round((hours % 1) * 60)) % 60:02d}", cxl, 1820, "bold", 150, INK)
        # composer + the sent bubble + the two "any message" ghosts
        cw = 1500
        x0 = 2050
        typing = typed_at("Salom!", t, *SALOM_TYPE) if t < SALOM_SEND else ""
        composer(c, x0, 1380, cw, 300, t, typing, SALOM_TYPE[0] - 0.4 <= t < SALOM_SEND, press=1 - bump(t, SALOM_SEND, 0.18, 0.2), size=100)
        if t >= SALOM_SEND:
            k = ease_out_quart((t - SALOM_SEND) / 0.5)
            bw = tw("Salom!", "ui", 110) + 120
            by = lerp(1420, 980, k)
            c.drawRRect(rrect(x0 + cw - bw, by, bw, 180, 56), paint(CREAM_2))
            text(c, "Salom!", x0 + cw - bw + 60, by + 124, "ui", 110, INK)
            for j, s in enumerate(("Hi", "Bugun nima qilamiz?")):
                ga, gr, _ = enter(t, ALT_MSGS + j * 0.25, 0.5)
                gw = tw(s, "ui", 80) + 100
                text_y = 760 - j * 220 + gr
                c.drawRRect(rrect(x0 + cw - gw, text_y, gw, 150, 48), paint(CREAM_2, 0.6 * ga))
                text(c, s, x0 + cw - gw + 50, text_y + 102, "ui", 80, GREY, 0.8 * ga)
        c.restore()
        c.restore()
    # 2) the ring with its Start button; the "Salom!" flies into Start
    if k_ring > 0:
        a = k_ring
        c.save()
        c.translate(900 * (1 - k_ring), 0)
        c.saveLayerAlpha(None, int(255 * a))
        started = t >= START_PRESS
        ring_timer(c, t, CX, 1000, 640, START_PRESS if started else 1e9)
        bw, bh = 520, 150
        press = 1 - bump(t, START_PRESS, 0.12, 0.22)
        c.save()
        c.translate(CX, 1840)
        c.scale(press, press)
        fill = mix(INK, ACCENT, smooth((t - START_PRESS) / 0.2))
        c.drawRRect(rrect(-bw / 2, -bh / 2, bw, bh, bh / 2), paint(fill))
        tri = skia.Path()
        tri.moveTo(-150, -34)
        tri.lineTo(-150, 34)
        tri.lineTo(-96, 0)
        tri.close()
        c.drawPath(tri, paint(WHITE))
        text(c, "Start", -60, 26, "uisb", 74, WHITE)
        c.restore()
        if START <= t < START_PRESS + 0.1:
            k = ease_in_out((t - START) / (START_PRESS - START))
            bx, by = lerp(2900, CX, k), lerp(600, 1840, k) - math.sin(math.pi * k) * 260
            s = lerp(1.0, 0.4, k)
            bwid = (tw("Salom!", "ui", 90) + 100) * s
            c.drawRRect(rrect(bx - bwid / 2, by - 75 * s, bwid, 150 * s, 50 * s), paint(CREAM_2, 1 - smooth((k - 0.8) * 5)))
            ctext(c, "Salom!", bx, by + 32 * s, "ui", 90 * s, INK, 1 - smooth((k - 0.8) * 5))
        elif RING_IN < t < START:
            ga = enter(t, RING_IN + 0.3, 0.5)[0]
            bwid = tw("Salom!", "ui", 90) + 100
            c.drawRRect(rrect(2900 - bwid / 2, 525, bwid, 150, 50), paint(CREAM_2, ga))
            ctext(c, "Salom!", 2900, 632, "ui", 90, INK, ga)
        if t >= START_PRESS:
            rk = (t - START_PRESS) / 0.5
            if rk < 1:
                c.drawCircle(CX, 1840, 90 + 160 * ease_out(rk), stroke(ACCENT, 12 * (1 - rk), 1 - rk))
        c.restore()
        c.restore()


AY1 = 1640                     # the axis on the single-lane timeline pages
WIN_H = 560                    # a window's height above the axis


def page_header(c, t, t0, title, sub=None):
    a, r, _ = enter(t, t0, 0.6)
    text(c, title, TL_X0 - 40, 330 + r, "serif", 150, INK, a)
    if sub:
        text(c, sub, TL_X0 - 40 + tw(title, "serif", 150) + 50, 330 + r, "uisb", 70, GREY, a)


def b1_timeline(c, t):
    page_header(c, t, TL_IN + 0.2, "Ertalab salom", "5 soatlik limit qachon boshlanadi")
    draw_axis(c, AY1)
    cur = CUR1 + [(EAT1[0], 10.0), (EAT1[1], 12.0), (39.3, 12.6)]
    flag(c, t, WIN1, 7.0, AY1, "Salom!", ACCENT, sun_fn)
    draw_window(c, t, 7.0, AY1, WIN1, eat=(EAT1[0], EAT1[1]), passed=[(t0, min(h, 10.0)) for t0, h in cur])
    draw_window(c, t, 12.0, AY1, WIN2, label="Yangi 5 soat", fresh=True)
    for j, (t0, h, ic, lbl) in enumerate(CHIPS1):
        chip(c, t, t0, h, AY1 + 130 + (j % 2) * 160, ic, lbl)
    bracket(c, t, QOLDI1, 10.0, 12.0, AY1 - WIN_H - 120, "2–3 soat qoldi")
    model_chip(c, t, OPUS1, hx(10.45), AY1 - WIN_H - 330, "Opus")
    model_chip(c, t, FABLE1, hx(11.6), AY1 - WIN_H - 330, "Fable")
    time_cursor(c, t, cur, AY1, top=AY1 - WIN_H - 40)
    if t >= PRODUKTIV:
        a, r, _ = enter(t, PRODUKTIV, 0.5)
        pill(c, hx(14.5), AY1 - WIN_H - 200 + r, "produktivroq ↑", "uisb", 80, WHITE, GREEN, pad=64, a=a)


# ---------------------------------------------------------------- B2: the late start, 10:00, the limit gone by 12:30, then waiting
LATE_CUR = [(TK[1][0], 10.0), (EAT2[0], 10.0), (EAT2[1], 12.5), (IDLE2, 12.5), (60.5, 13.6)]


def lane_late(c, t, t_in, a=1.0, static=False):
    """the day that starts at 10:00: the window opens with the work, the coins are gone by 12:30, then two hours of waiting"""
    tt = 1e4 if static else t
    draw_axis(c, AY1, a)
    chip(c, tt, t_in + 0.1, 10.0, AY1 + 130, "laptop", "Ish", a)
    flag(c, tt, TASK2 if not static else 0, 10.0, AY1, "Vazifa", INK, None, a)
    draw_window(c, tt, 10.0, AY1, WIN_LATE if not static else 0, eat=EAT2, idle_from=(IDLE2, 12.5), a=a)
    if not static and t >= START_LATE:
        rk = (t - START_LATE) / 0.6
        if rk < 1:
            c.drawCircle(hx(10.0), AY1 - WIN_H / 2 - 40, 80 + 200 * ease_out(rk), stroke(ACCENT, 12 * (1 - rk), 1 - rk))
    if tt >= EAT2[1]:
        ea, r, _ = enter(tt, EAT2[1], 0.4)
        pill(c, hx(12.5), AY1 - WIN_H - 120 + r, "Limit tugadi", "uisb", 70, WHITE, RED, pad=56, a=ea * a)
    if tt >= IDLE2:
        ea, r, _ = enter(tt, IDLE2 + 0.3, 0.5)
        ctext(c, "2 soat kutish", (hx(12.5) + hx(15)) / 2, AY1 - 110 + r, "uisb", 70, GREY, ea * a)
    time_cursor(c, tt, LATE_CUR, AY1, a, top=AY1 - WIN_H - 40, qmark=QMARK2)


def page_b2(c, t):
    draw_page_base(c)
    page_header(c, t, TK[1][0] + 0.3, "Soat 10:00 da", "limit ish bilan boshlansa")
    lane_late(c, t, TK[1][0] + 0.3)


# ---------------------------------------------------------------- B3: the two days, one above the other
LANE_S = 0.68
LANE_TOP = AY1 - WIN_H - 600        # a lane's top in its own coordinates (its title)
LANE_BOT = AY1 + 290


def page_b3(c, t):
    draw_page_base(c)
    a0 = enter(t, TK[2][0] + 0.3, 0.6)[0]
    ox = (W - (TL_X1 + 240 - (TL_X0 - 40)) * LANE_S) / 2 - (TL_X0 - 40) * LANE_S
    lane_h = (LANE_BOT - LANE_TOP) * LANE_S
    # top: the morning salom (Haiku says hi; Opus after you arrive)
    c.save()
    c.translate(ox, 60 - LANE_TOP * LANE_S)
    c.scale(LANE_S, LANE_S)
    text(c, "Ertalab salom", TL_X0 - 40, LANE_TOP + 150, "serif", 170, INK, a0)
    draw_axis(c, AY1, a0)
    flag(c, t, TK[2][0] + 0.3, 7.0, AY1, "Salom!", ACCENT, sun_fn)
    model_chip(c, t, HAIKU3, hx(7.0) + 330, AY1 - WIN_H - 330, "Haiku")
    cur = [(ARRIVE3[0], 7.0), (ARRIVE3[1], 10.0), (EAT3[0], 10.0), (EAT3[1], 12.0)]
    draw_window(c, t, 7.0, AY1, TK[2][0] + 0.3, eat=(EAT3[0], EAT3[1]), passed=[(t0, min(h, 10.0)) for t0, h in cur])
    draw_window(c, t, 12.0, AY1, TK[2][0] + 0.45, label="Yangi 5 soat")
    bracket(c, t, BR3, 10.0, 12.0, AY1 - WIN_H - 120, "2–3 soat")
    model_chip(c, t, OPUS3, hx(11.0), AY1 - WIN_H - 330, "Opus")
    time_cursor(c, t, cur, AY1, a0, top=AY1 - WIN_H - 40)
    badge(c, TL_X1 + 120, AY1 - WIN_H / 2 - 40, 110, t, OK3)
    c.restore()
    # bottom: the late start, as it ended (dimmed)
    c.save()
    c.translate(ox, 60 + lane_h + 60 - LANE_TOP * LANE_S)
    c.scale(LANE_S, LANE_S)
    text(c, "Soat 10:00 da", TL_X0 - 40, LANE_TOP + 150, "serif", 170, GREY, a0)
    lane_late(c, t, 0, a0 * 0.55, static=True)
    badge(c, TL_X1 + 120, AY1 - WIN_H / 2 - 40, 110, t, OK3 + 0.15, RED, cross=True)
    c.restore()


# ---------------------------------------------------------------- B4: cron jobs, the job firing at 07:00, then chapter 6
def page_b4(c, t):
    e_fire = drift(t, FIRE4)
    e_tl = drift(t, TL4)
    e_ch6 = drift(t, CH6_NUM - 0.3)
    draw_page_base(c, 1 - e_ch6)
    if e_fire < 1:
        with_drift(c, e_fire, -1, lambda cc: b4_setup(cc, t))
    if e_fire > 0 and e_tl < 1:
        c.save()
        if e_tl > 0:
            c.translate(-900 * e_tl, 0)
            c.saveLayerAlpha(None, int(255 * (1 - e_tl)))
        c.translate(900 * (1 - e_fire), 0)
        if e_fire < 1:
            c.saveLayerAlpha(None, int(255 * e_fire))
        b4_fire(c, t)
        if e_fire < 1:
            c.restore()
        if e_tl > 0:
            c.restore()
        c.restore()
    if e_tl > 0 and e_ch6 < 1:
        c.save()
        if e_ch6 > 0:
            c.translate(-900 * e_ch6, 0)
            c.saveLayerAlpha(None, int(255 * (1 - e_ch6)))
        c.translate(900 * (1 - e_tl), 0)
        if e_tl < 1:
            c.saveLayerAlpha(None, int(255 * e_tl))
        b4_timeline(c, t)
        if e_tl < 1:
            c.restore()
        if e_ch6 > 0:
            c.restore()
        c.restore()
    if e_ch6 > 0:
        with_drift(c, e_ch6, +1, lambda cc: chapter(cc, t, 6, CH6_NUM, CH6_LABEL, CH6_WORDS, anim_plug, t_in=CH6_NUM - 0.3))


SIDE = ["Chats", "Projects", "Automation", "Settings"]


def b4_setup(c, t):
    # the title "cron jobs" big in the middle, then docked as the page header
    g = ease_in_out((t - PANEL4) / 0.8)
    la = enter(t, TK[3][0] + 0.3, 0.6)[0]
    x_big = CX - tw("cron jobs", "serif", 330) / 2
    tx, ty, ts = lerp(x_big, 320, g), lerp(1150, 330, g), lerp(330, 150, g)
    lab_y = lerp(880, 150, g)
    text(c, "Zoʻr variant", lerp(CX - tw("Zoʻr variant", "uisb", 90) / 2, 320, g), lab_y, "uisb", lerp(90, 64, g), ACCENT, la)
    for j, (wd, t0) in enumerate((("cron", CRON_T[0]), ("jobs", CRON_T[1]))):
        wa, wr, _ = enter(t, t0 - 0.05, 0.5)
        off = 0 if j == 0 else tw("cron ", "serif", ts)
        text(c, wd, tx + off, ty + wr * (1 - g), "serif", ts, INK, wa)
    if g <= 0:
        return
    # the settings window, drawn in local units (2460 x 1170) and scaled up: a side list, then the cron job form
    PS = 1.3
    px, py = 320, 460
    c.save()
    c.translate(px, py + (1 - g) * 120)
    c.scale(PS, PS)
    c.saveLayerAlpha(None, int(255 * g))
    pw, ph = 2460, 1170
    soft_shadow(c, 0, 0, pw, ph, 44, a=0.12)
    c.drawRRect(rrect(0, 0, pw, ph, 44), paint(WHITE))
    c.drawRRect(rrect(0, 0, pw, ph, 44), stroke(HAIR, 3))
    c.drawLine(560, 0, 560, ph, stroke(HAIR, 3))
    for i, s_ in enumerate(SIDE):
        y = 110 + i * 130
        sel = smooth((t - AUTO4) / 0.25) if s_ == "Automation" else 0.0
        if sel > 0:
            c.drawRRect(rrect(30, y - 66, 500, 108, 26), paint(CREAM_2, sel))
        text(c, s_, 76, y + 16, "uisb" if sel > 0.5 else "ui", 60, mix(GREY, INK, sel))
    ra = smooth((t - AUTO4 - 0.15) / 0.3)
    if ra > 0:
        rx = 640
        text(c, "Automation", rx, 140, "serif", 100, INK, ra)
        for j, s_ in enumerate(("Cron jobs", "Triggers")):
            on = smooth((t - CRONTAB4) / 0.25) if j == 0 else 0.0
            w_ = tw(s_, "uisb", 54) + 80
            x_ = rx + j * 380
            c.drawRRect(rrect(x_, 200, w_, 96, 48), paint(mix(CREAM_2, INK, on), ra))
            ctext(c, s_, x_ + w_ / 2, 266, "uisb", 54, mix(GREY, WHITE, on), ra)
        fa = smooth((t - CRONTAB4 - 0.2) / 0.35)
        if fa > 0:
            wy = 360
            text(c, "Vaqt", rx, wy + 60, "uisb", 54, GREY, fa)
            hh = keys(t, [(CRONTAB4, 5.0), (HH6 - 0.1, 5.0), (HH6 + 0.2, 6.0), (HH7 - 0.05, 6.0), (HH7 + 0.25, 7.0)])
            bx, by = rx, wy + 100
            c.drawRRect(rrect(bx, by, 640, 380, 36), paint(CREAM, fa))
            c.drawRRect(rrect(bx + 18, by + 136, 604, 110, 26), paint(PEACH, fa))
            c.save()
            c.clipRRect(rrect(bx, by, 640, 380, 36), True)
            for d in range(-2, 3):
                v = math.floor(hh) + d
                yy = by + 226 + (d - (hh - math.floor(hh))) * 118
                near = 1 - min(1.0, abs(d - (hh - math.floor(hh))))
                ctext(c, f"{int(v) % 24:02d}", bx + 180, yy, "bold", 100, mix(MUTED, INK, near), fa)
            ctext(c, ":", bx + 320, by + 222, "bold", 100, INK, fa)
            ctext(c, "00", bx + 460, by + 226, "bold", 100, INK, fa)
            c.restore()
            if t >= PICK4:
                badge(c, bx + 640 + 80, by + 190, 56, t, PICK4)
            text(c, "Takrorlash", rx + 900, wy + 60, "uisb", 54, GREY, fa)
            pill(c, rx + 900 + 210, wy + 200, "Har kuni", "uisb", 60, INK, CREAM_2, pad=56, a=fa)
            ty_ = 940
            ta = smooth((t - TASK4) / 0.35)
            text(c, "Vazifa", rx, ty_ - 26, "uisb", 54, GREY, ta)
            fw = 1500
            c.drawRRect(rrect(rx, ty_, fw, 160, 36), paint(WHITE, ta))
            c.drawRRect(rrect(rx, ty_, fw, 160, 36), stroke(mix(HAIR, ACCENT, ta * (t < SAVE4)), 4, ta))
            cal_icon(c, rx + 90, ty_ + 82, 80, ACCENT, ta)
            s_ = typed_at("Kalendarimni tekshir", t, *TASK4_TYPE)
            if s_:
                text(c, s_, rx + 170, ty_ + 108, "ui", 76, INK, ta)
            else:
                text(c, "Vazifa yozing…", rx + 170, ty_ + 108, "ui", 76, (172, 168, 160), ta)
            if TASK4_TYPE[0] <= t < SAVE4 and int(t * 2.4) % 2 == 0:
                c.drawRect(skia.Rect.MakeXYWH(rx + 170 + tw(s_, "ui", 76) + 6, ty_ + 44, 7, 82), paint(ACCENT, ta))
            sa = smooth((t - TASK4_TYPE[1] + 0.2) / 0.3)
            press = 1 - bump(t, SAVE4, 0.12, 0.22)
            c.save()
            c.translate(rx + fw + 60 + 190, ty_ + 80)
            c.scale(press, press)
            c.drawRRect(rrect(-190, -64, 380, 128, 40), paint(mix(INK, GREEN, smooth((t - SAVE4) / 0.2)), sa))
            ctext(c, "Saqlash" if t < SAVE4 + 0.1 else "Saqlandi", 0, 22, "uisb", 58, WHITE, sa)
            c.restore()
    c.restore()
    c.restore()
    # the cursor clicks Automation, Cron jobs, then Save (points in the panel's local units)
    if PANEL4 + 0.4 <= t < FIRE4:
        loc = lambda x, y: (px + x * PS, py + y * PS)
        p_auto, p_tab, p_save = loc(300, 370), loc(780, 250), loc(640 + 1500 + 250, 1020)
        if t < AUTO4:
            e = ease_out((t - PANEL4 - 0.4) / (AUTO4 - PANEL4 - 0.4))
            x, y = lerp(W + 60, p_auto[0], e), lerp(H, p_auto[1], e)
        elif t < CRONTAB4:
            e = ease_in_out((t - AUTO4 - 0.3) / (CRONTAB4 - AUTO4 - 0.3))
            x, y = lerp(p_auto[0], p_tab[0], e), lerp(p_auto[1], p_tab[1], e)
        else:
            e = ease_in_out((t - TASK4_TYPE[1] + 0.4) / 0.5)
            x, y = lerp(p_tab[0], p_save[0], e), lerp(p_tab[1], p_save[1], e)
        press = 1 - 0.15 * (bump(t, AUTO4, 1, 0.16) + bump(t, CRONTAB4, 1, 0.16) + bump(t, SAVE4, 1, 0.16))
        draw_cursor(c, x, y, 8.6, smooth((t - PANEL4 - 0.4) / 0.1), press)


def b4_fire(c, t):
    """06:59 -> 07:00, the job runs (spinner -> ✓), then the 5-hour ring starts"""
    k_ring = drift(t, RING4)
    mins = 59 if t < CLOCK4 else 0
    hrs = 6 if t < CLOCK4 else 7
    if k_ring < 1:
        c.save()
        c.translate(-900 * k_ring, 0)
        c.saveLayerAlpha(None, int(255 * (1 - k_ring)))
        sunk = ease_out_quart((t - CLOCK4) / 1.0)
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(0, 0, W, 1000))
        sun_icon(c, CX, lerp(1200, 560, sunk), 170, ACCENT, 1.0, clamp((t - CLOCK4 - 0.3) / 0.6))
        c.restore()
        c.drawLine(CX - 900, 1000, CX + 900, 1000, stroke(HAIR, 8))
        pulse = 1 + bump(t, CLOCK4, 0.06, 0.3)
        c.save()
        c.translate(CX, 830)
        c.scale(pulse, pulse)
        ctext(c, f"{hrs:02d}:{mins:02d}", 0, 0, "bold", 300, INK)
        c.restore()
        # the job's notification
        na, nr, _ = enter(t, CLOCK4 + 0.15, 0.5)
        if na > 0:
            nx, ny, nw, nh = CX - 1100, 1220 + nr, 2200, 420
            soft_shadow(c, nx, ny, nw, nh, 54, a=0.14 * na)
            c.drawRRect(rrect(nx, ny, nw, nh, 54), paint(WHITE, na))
            c.drawRRect(rrect(nx, ny, nw, nh, 54), stroke(HAIR, 3, na))
            draw_sprite(c, "claude", nx + 130, ny + 140, 110, na, shadow=False)
            text(c, "Cron job · har kuni 07:00", nx + 230, ny + 118, "uisb", 62, GREY, na)
            cal_icon(c, nx + 270, ny + 270, 90, ACCENT, na)
            text(c, "Kalendarimni tekshir", nx + 360, ny + 300, "ui", 92, INK, na)
            # spinner -> ✓
            sx, sy = nx + nw - 150, ny + nh / 2
            if t < DONE4:
                sa = smooth((t - RUN4[0]) / 0.2)
                p = skia.Path()
                p.addArc(skia.Rect.MakeXYWH(sx - 60, sy - 60, 120, 120), (t * 400) % 360, 260)
                c.drawPath(p, stroke(ACCENT, 14, sa * na))
            badge(c, sx, sy, 70, t, DONE4)
            if t >= DONE4:
                text(c, "Bajarildi", sx - 120 - tw("Bajarildi", "uisb", 64), sy + 24, "uisb", 64, GREEN, smooth((t - DONE4) / 0.3))
        c.restore()
        c.restore()
    if k_ring > 0:
        c.save()
        c.translate(900 * (1 - k_ring), 0)
        c.saveLayerAlpha(None, int(255 * k_ring))
        ring_timer(c, t, CX, 1060, 680, START4)
        pill(c, CX, 260, "07:00 · Kalendarimni tekshir ✓", "uisb", 64, INK, WHITE, pad=60, a=1.0, border=HAIR)
        if t >= START4:
            rk = (t - START4) / 0.6
            if rk < 1:
                c.drawCircle(CX, 1060, 700 + 160 * ease_out(rk), stroke(ACCENT, 12 * (1 - rk), 1 - rk))
        c.restore()
        c.restore()


def b4_timeline(c, t):
    page_header(c, t, TL4 + 0.2, "Cron job", "salomni Claude oʻzi aytadi")
    draw_axis(c, AY1)
    cur = [(TL4, 7.0), (ARRIVE4[0], 7.0), (ARRIVE4[1], 10.0)]
    flag(c, t, TL4 + 0.2, 7.0, AY1, "07:00", ACCENT, clock_icon)
    draw_window(c, t, 7.0, AY1, TL4 + 0.3, passed=cur)
    draw_window(c, t, 12.0, AY1, TL4 + 0.5, label="Yangi 5 soat")
    chip(c, t, ARRIVE4[0], 10.0, AY1 + 130, "laptop", "Ish")
    bracket(c, t, BR4, 10.0, 12.0, AY1 - WIN_H - 120, "2–3 soat")
    model_chip(c, t, OPUS4, hx(11.0), AY1 - WIN_H - 330, "Opus")
    time_cursor(c, t, cur, AY1, top=AY1 - WIN_H - 40)


# ---------------------------------------------------------------- B5: the + menu, the connectors, what each costs a message
ROW_H5 = 190


def conn_list(c, t, x, y, w, t_rows, on_fn, lit_fn=None, tag_fn=None, a=1.0):
    """the connectors as claude.ai lists them: mark, name, switch"""
    for i, (name, kind, rgb) in enumerate(CONNECTORS):
        ea, er, _ = enter(t, t_rows + i * 0.12, 0.45)
        ea *= a
        if ea <= 0.002:
            continue
        yy = y + i * ROW_H5 + er
        lit = lit_fn(i) if lit_fn else 0.0
        if lit > 0:
            c.drawRRect(rrect(x - 20, yy - 10, w + 40, ROW_H5 - 20, 36), paint(PEACH, ea * lit))
        conn_tile(c, x + 70, yy + ROW_H5 / 2 - 10, 120, i, ea)
        text(c, name, x + 180, yy + ROW_H5 / 2 + 14, "ui", 70, INK, ea)
        on = on_fn(i)
        toggle(c, x + w - 180, yy + ROW_H5 / 2 - 60, 100, on, ea)
        if tag_fn:
            k = tag_fn(i)
            if k > 0:
                pill(c, x + w - 420, yy + ROW_H5 / 2 - 10, "kerakmas", "uisb", 48, GREY, CREAM_2, pad=40, a=k * ea)


def big_counter(c, t, cx, y, n, rgb=INK, a=1.0, label="token"):
    s = fmt(n)
    sw = tw(s, "serif", 300)
    lw = tw(" " + label, "serif", 150)
    x0 = cx - (sw + lw + 200) / 2
    coin(c, x0 + 80, y - 100, 70)
    text(c, s, x0 + 200, y, "serif", 300, rgb, a)
    text(c, " " + label, x0 + 200 + sw, y, "serif", 150, GREY, a)


def page_b5(c, t):
    draw_page_base(c)
    e_split = drift(t, SPLIT5)
    lx, ly, lw = 820, 560, 1900          # the list before the split (the submenu)
    lx2, ly2 = 420, 420                  # after the split, on the left
    # 1) the composer and the + menu (before the split)
    if e_split < 1:
        c.save()
        c.translate(-900 * e_split, 0)
        c.saveLayerAlpha(None, int(255 * (1 - e_split)))
        cw = 2200
        cx0 = CX - cw / 2
        composer(c, cx0, 1700, cw, 300, t, None, False)
        # the + button
        hov = smooth((t - PLUS_HOVER) / 0.2)
        c.drawCircle(cx0 + 110, 1700 + 224, 56, paint(mix(WHITE, CREAM_2, hov)))
        c.drawCircle(cx0 + 110, 1700 + 224, 56, stroke(HAIR, 3))
        c.drawLine(cx0 + 86, 1924, cx0 + 134, 1924, stroke(INK, 7))
        c.drawLine(cx0 + 110, 1900, cx0 + 110, 1948, stroke(INK, 7))
        ma = enter(t, PLUS_CLICK + 0.05, 0.4)[0]
        if ma > 0:
            mx, my, mw = cx0, 1180, 900
            soft_shadow(c, mx, my, mw, 470, 40, a=0.14 * ma)
            c.drawRRect(rrect(mx, my, mw, 470, 40), paint(WHITE, ma))
            c.drawRRect(rrect(mx, my, mw, 470, 40), stroke(HAIR, 3, ma))
            for j, (lbl, ic) in enumerate((("Add files", "paperclip"), ("Connectors", None), ("Web search", "search"))):
                yy = my + 50 + j * 140
                hl = smooth((t - CONN_ROW) / 0.2) if lbl == "Connectors" else 0.0
                if hl > 0:
                    c.drawRRect(rrect(mx + 20, yy - 6, mw - 40, 120, 26), paint(CREAM_2, hl * ma))
                if ic:
                    icon(c, ic, mx + 90, yy + 54, 60, GREY, ma, sw=2.0)
                else:
                    plug_icon(c, mx + 90, yy + 54, 70, GREY, ma)
                text(c, lbl, mx + 160, yy + 76, "ui", 62, INK, ma)
                if lbl == "Connectors":
                    text(c, "›", mx + mw - 90, yy + 80, "uisb", 70, GREY, ma)
        # the submenu with the connector list
        sa = enter(t, SUBMENU, 0.45)[0]
        if sa > 0:
            sx, sy = cx0 + 960, 420
            soft_shadow(c, sx - 40, sy - 140, lw + 80, 7 * ROW_H5 + 200, 44, a=0.14 * sa)
            c.drawRRect(rrect(sx - 40, sy - 140, lw + 80, 7 * ROW_H5 + 200, 44), paint(WHITE, sa))
            c.drawRRect(rrect(sx - 40, sy - 140, lw + 80, 7 * ROW_H5 + 200, 44), stroke(HAIR, 3, sa))
            text(c, "Connectors", sx, sy - 40, "uisb", 64, GREY, sa)
            conn_list(c, t, sx, sy, lw, ROWS5, lambda i: 1.0,
                      lit_fn=lambda i: bump(t, YONIQ + i * 0.06, 1.0, 0.4), a=sa)
        # the cursor: to +, clicks; up to Connectors
        if PLUS_HOVER - 0.6 <= t < SPLIT5:
            p0 = (W + 60, H)
            p1 = (cx0 + 120, 1934)
            p2 = (cx0 + 500, 1180 + 50 + 140 + 60)
            if t < PLUS_HOVER:
                e = ease_out((t - PLUS_HOVER + 0.6) / 0.6)
                x, y = lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e)
            else:
                e = ease_in_out((t - PLUS_CLICK - 0.1) / (CONN_ROW - PLUS_CLICK - 0.1))
                x, y = lerp(p1[0], p2[0], e), lerp(p1[1], p2[1], e)
            draw_cursor(c, x, y, 8.6, 1.0, 1 - 0.15 * (bump(t, PLUS_CLICK, 1, 0.16) + bump(t, CONN_ROW, 1, 0.16)))
        c.restore()
        c.restore()
    if e_split <= 0:
        return
    # 2) after the split: the list on the left; the limit, then a tool's insides, then the counter on the right
    c.save()
    c.translate(900 * (1 - e_split), 0)
    c.saveLayerAlpha(None, int(255 * e_split))
    hop_i = None
    for i, h in enumerate(HOP5):
        if h <= t < h + 0.27:
            hop_i = i
    conn_list(c, t, lx2, ly2, 1500, -10, lambda i: 1.0,
              lit_fn=lambda i: max(math.exp(-max(0.0, t - HOP5[i]) / 0.35) if t >= HOP5[i] else 0.0, 0.0) * (t < KERAK5 + 1.0),
              tag_fn=lambda i: smooth((t - KERAK5 - i * 0.06) / 0.25))
    rx = 2450
    e_doc = drift(t, DOC5)
    e_cnt = drift(t, MSG5 - 0.3)
    # 2a) the limit card takes a bite on "sarflab qoʻyadi"
    if e_doc < 1:
        c.save()
        c.translate(0, -600 * e_doc)
        c.saveLayerAlpha(None, int(255 * (1 - e_doc)))
        c.save()
        c.translate(rx - 60, 760)
        c.scale(1.15, 1.15)
        draw_limit(c, t, bite_table(SPLIT5, 74, [BITE5], [52]), [BITE5])
        c.restore()
        c.restore()
        c.restore()
    # 2b) one tool's insides: its code, its tasks, its prompt; the others' pages fanned behind
    if e_doc > 0 and e_cnt < 1:
        c.save()
        c.translate(0, 600 * (1 - e_doc) - 900 * e_cnt)
        c.saveLayerAlpha(None, int(255 * e_doc * (1 - e_cnt)))
        dw, dh = 1240, 1420
        for j in range(4, 0, -1):
            soft_shadow(c, rx + j * 34, 380 + j * 34, dw, dh, 40, a=0.06)
            c.drawRRect(rrect(rx + j * 34, 380 + j * 34, dw, dh, 40), paint(CREAM))
            c.drawRRect(rrect(rx + j * 34, 380 + j * 34, dw, dh, 40), stroke(HAIR, 3))
        soft_shadow(c, rx, 380, dw, dh, 40, a=0.14)
        c.drawRRect(rrect(rx, 380, dw, dh, 40), paint(WHITE))
        c.drawRRect(rrect(rx, 380, dw, dh, 40), stroke(HAIR, 3))
        conn_tile(c, rx + 110, 490, 100, 2)
        text(c, "Google Calendar", rx + 190, 514, "uisb", 64, INK)
        rows = [("tools:", KOD5 - 0.1, GREY), ("list_events(date)", KOD5, INK), ("create_event(title, time)", KOD5 + 0.25, INK),
                ("find_free_time(day)", VAZ5, INK), ("update_event(id, …)", VAZ5 + 0.25, INK), ("prompt:", PROMPT5 - 0.05, GREY)]
        for j, (s, t0, rgb) in enumerate(rows):
            shown_s = typed_at(s, t, t0, t0 + 0.3)
            if shown_s:
                text(c, shown_s, rx + 80, 720 + j * 120, "ui", 64, rgb)
        for j, lw_ in enumerate((0.92, 0.85, 0.9, 0.6)):
            k = smooth((t - PROMPT5 - 0.1 - j * 0.12) / 0.25)
            c.drawRRect(rrect(rx + 80, 1440 + j * 80, (dw - 160) * lw_ * k, 34, 17), paint(SKEL))
        c.restore()
        c.restore()
    # 2c) a message goes out; Claude reads every tool; each pays coins into the counter
    if e_cnt > 0:
        c.save()
        c.translate(0, 600 * (1 - e_cnt))
        c.saveLayerAlpha(None, int(255 * e_cnt))
        bw = tw("Salom", "ui", 96) + 110
        c.drawRRect(rrect(rx + 1240 - bw, 420, bw, 170, 54), paint(CREAM_2))
        text(c, "Salom", rx + 1240 - bw + 55, 536, "ui", 96, INK)
        text(c, "har bir xabarda:", rx, 900, "uisb", 66, GREY)
        n = sum(TOK_PER * ease_out_quart((t - h - 0.2) / 0.3) for h in HOP5 if t >= h + 0.2)
        red = smooth((t - KERAK5) / 0.3)
        big_counter(c, t, rx + 600, 1250, n, mix(INK, RED, red))
        c.restore()
        c.restore()
        # the coins fly from each row to the counter
        for i, h in enumerate(HOP5):
            k = (t - h) / 0.45
            if 0 < k < 1:
                e = ease_in_out(k)
                sx, sy = lx2 + 1500 - 300, ly2 + i * ROW_H5 + ROW_H5 / 2
                ex, ey = rx + 280, 1150
                coin(c, lerp(sx, ex, e), lerp(sy, ey, e) - math.sin(math.pi * e) * 260, 56)
        # Claude's spark goes from row to row
        if HOP5[0] - 0.2 <= t < HOP5[-1] + 0.5:
            fi = clamp((t - HOP5[0]) / (HOP5[-1] - HOP5[0])) * 6
            sy = ly2 + fi * ROW_H5 + ROW_H5 / 2 - 10
            sa = smooth((t - HOP5[0] + 0.2) / 0.2) * (1 - smooth((t - HOP5[-1] - 0.25) / 0.25))
            draw_sprite(c, "claude", lx2 - 90, sy, 110, sa)
    c.restore()
    c.restore()


# ---------------------------------------------------------------- B6: the switches go off; the same message now costs one tool
def page_b6(c, t):
    draw_page_base(c)
    a0 = enter(t, TK[5][0] + 0.2, 0.6)[0]
    nav_row(c, t, CX, 120, 0.62, 5, (TEJAL6, 5), TK[5][0])
    lx2, ly2 = 420, 420
    off = [1.0 if i == KEEP6 else 1 - smooth((t - OFF6 - i * 0.08) / 0.18) for i in range(7)]
    lit = lambda i: (math.exp(-max(0.0, t - HOP6) / 0.4) if (i == KEEP6 and t >= HOP6) else 0.0)
    conn_list(c, t, lx2, ly2, 1500, -10, lambda i: off[i], lit_fn=lit)
    # dim the rows that are off
    for i in range(7):
        if i != KEEP6 and off[i] < 1:
            c.drawRRect(rrect(lx2 - 20, ly2 + i * ROW_H5 - 10, 1540, ROW_H5 - 20, 36), paint(PAGE, 0.5 * (1 - off[i])))
    rx = 2450
    bw = tw("Salom", "ui", 96) + 110
    sa = enter(t, RESEND6 - 0.2, 0.5)[0]
    c.drawRRect(rrect(rx + 1240 - bw, 420, bw, 170, 54), paint(CREAM_2, sa))
    text(c, "Salom", rx + 1240 - bw + 55, 536, "ui", 96, INK, sa)
    text(c, "har bir xabarda:", rx, 900, "uisb", 66, GREY, a0)
    # the old number, struck; the new one
    old = fmt(7 * TOK_PER)
    text(c, old, rx + 300, 1060, "serif", 130, MUTED, a0)
    c.drawLine(rx + 280, 1020, rx + 320 + tw(old, "serif", 130), 1020, stroke(RED, 12, a0))
    n = TOK_PER * ease_out_quart((t - HOP6 - 0.2) / 0.3) if t >= HOP6 + 0.2 else 0
    big_counter(c, t, rx + 600, 1420, n, mix(INK, GREEN, smooth((t - TEJAL6) / 0.3)), a0)
    k = (t - HOP6) / 0.45
    if 0 < k < 1:
        e = ease_in_out(k)
        sx, sy = lx2 + 1200, ly2 + KEEP6 * ROW_H5 + ROW_H5 / 2
        coin(c, lerp(sx, rx + 280, e), lerp(sy, 1320, e) - math.sin(math.pi * e) * 260, 56)
    if t >= TEJAL6:
        a, r, _ = enter(t, TEJAL6, 0.5)
        pill(c, rx + 600, 1720 + r, "Tejaldi", "uisb", 80, WHITE, GREEN, pad=70, a=a)
    if HOP6 - 0.3 <= t < HOP6 + 0.6:
        draw_sprite(c, "claude", lx2 - 90, ly2 + KEEP6 * ROW_H5 + ROW_H5 / 2 - 10, 110,
                    smooth((t - HOP6 + 0.3) / 0.2) * (1 - smooth((t - HOP6 - 0.35) / 0.25)))


PAGES = [page_b1, page_b2, page_b3, page_b4, page_b5, page_b6]


# ---------------------------------------------------------------- overlays on his face
def draw_nav_face(c, t):
    if t < NAV0[0] or t >= NAV0[1] + 0.45:
        return
    out = 1 - smooth((t - NAV0[1]) / 0.45)
    for i in range(8):
        a, rise, _ = enter(t, NAV0[0] + i * 0.04, 0.6)
        cur = (0.55 + 0.45 * math.sin((t - NAV0[0]) * 4)) if i == 4 else 0.0
        nav_tile(c, NAV_DOCK_XY[0] + i * (NAV_T + NAV_G) * NAV_DOCK_S, NAV_DOCK_XY[1] + rise * 0.5, NAV_DOCK_S, i, cur,
                 1.0 if i < 4 else 0.0, a * out)


def draw_ten_pill(c, t):
    def fn(cc):
        w, h = 760, 230
        soft_shadow(cc, 0, 0, w, h, h / 2)
        cc.drawRRect(rrect(0, 0, w, h, h / 2), paint(CREAM))
        cc.drawRRect(rrect(0, 0, w, h, h / 2), stroke(HAIR, 3))
        clock_icon(cc, 130, h / 2, 120, INK)
        text(cc, "10:00", 230, h / 2 + 52, "bold", 150, INK)
    shown(c, t, TEN_PILL[0], TEN_PILL[1], RGT_X + 200, 760, 760, 230, fn)


def draw_sun_pill(c, t):
    def fn(cc):
        w, h = 980, 560
        soft_shadow(cc, 0, 0, w, h, 60)
        cc.drawRRect(rrect(0, 0, w, h, 60), paint(CREAM))
        cc.drawRRect(rrect(0, 0, w, h, 60), stroke(HAIR, 3))
        sun_icon(cc, 140, 130, 56, ACCENT, 1.0, clamp((t - SUN_PILL[0]) / 0.6))
        text(cc, "07:00", 260, 166, "bold", 120, INK)
        ba, br, _ = enter(t, SALOM_B, 0.45)
        bw = tw("Salom!", "ui", 120) + 120
        cc.drawRRect(rrect(w - 60 - bw, 280 + br, bw, 200, 64), paint(CREAM_2, ba))
        text(cc, "Salom!", w - 60 - bw + 60, 280 + br + 142, "ui", 120, INK, ba)
    shown(c, t, SUN_PILL[0], SUN_PILL[1], RGT_X + 100, 600, 980, 560, fn)


def face_overlays(c, t):
    draw_nav_face(c, t)
    draw_ten_pill(c, t)
    draw_sun_pill(c, t)


# ---------------------------------------------------------------- frame
def takeover(t):
    for i, (a, b) in enumerate(TK):
        if a <= t < b:
            return i
    return None


def footage_window(c, src, s, a, t):
    """his video (with whatever is on it) as a rounded window scaled s about the frame centre"""
    if a <= 0.002:
        return
    w, h = W * s, H * s
    x, y = (W - w) / 2, (H - h) / 2
    r = lerp(0, 90, clamp((1 - s) / 0.5))
    c.save()
    c.saveLayerAlpha(None, int(255 * a))
    soft_shadow(c, x, y, w, h, r, a=0.3, sigma=60, dy=30)
    c.clipRRect(rrect(x, y, w, h, r), True)
    c.translate(x, y)
    c.scale(s, s)
    c.drawImage(src, 0, 0, SAMPLE, skia.Paint(AntiAlias=True))
    face_overlays(c, t)
    c.restore()
    c.restore()


def scene(c, src, t):
    i = takeover(t)
    if i is None:
        c.drawImage(src, 0, 0)
        face_overlays(c, t)
        return
    a, b = TK[i]
    PAGES[i](c, t)
    if t < a + TIN_OF[i]:
        k = ease_in_out((t - a) / TIN_OF[i])
        footage_window(c, src, lerp(1.0, 0.5, k), 1 - smooth((k - 0.35) / 0.65), t)
    elif t >= b - TOUT:
        k = ease_in_out((t - (b - TOUT)) / TOUT)
        footage_window(c, src, lerp(0.5, 1.0, k), smooth(k / 0.5), t)


def blur_samples(t):
    return max([n for a, b, n in MOVES if a <= t < b], default=1)


def render_frame(frame, t, out):
    """frame: H x W x 4 uint8 source; out: same-shape array written in place"""
    if t < ACTIVE_FROM:
        out[:] = frame
        return
    src = skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kOpaque_AlphaType)
    surf = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    n = blur_samples(t)
    if n == 1:
        scene(surf.getCanvas(), src, t)
        return
    acc = np.zeros((H, W, 4), np.float32)
    for k in range(n):
        scene(surf.getCanvas(), src, t + (k + 0.5) / n * SHUTTER / FPS)
        acc += out
    out[:] = (acc / n + 0.5).astype(np.uint8)


def decode_cmd(extra_in=(), extra_out=()):
    return [FFMPEG, "-v", "error", *extra_in, "-i", SRC, *extra_out, "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba",
            "-f", "rawvideo", "-pix_fmt", "rgba", "-"]


def grab(t):
    fi = int(round(t * FPS))
    cmd = decode_cmd(("-ss", f"{fi / FPS:.5f}"), ("-frames:v", "1"))
    raw = subprocess.run(cmd, stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy(), fi


def still(t):
    frame, fi = grab(t)
    out = np.zeros((H, W, 4), np.uint8)
    render_frame(frame, fi / FPS, out)
    return Image.fromarray(out).convert("RGB")


def preview(times, name="sheet"):
    os.makedirs(f"{SP}/prev", exist_ok=True)
    tw_, th_ = 960, 540
    cols = 4
    rows = math.ceil(len(times) / cols)
    sheet = Image.new("RGB", (cols * tw_, rows * th_))
    for i, t in enumerate(times):
        sheet.paste(still(t).resize((tw_, th_), Image.LANCZOS), (i % cols * tw_, i // cols * th_))
    sheet.save(f"{SP}/prev/{name}.jpg", quality=90)


def full(out_path, f0=0, f1=NFRAMES):
    """frames f0..f1-1 (so the render can run in chunks joined with the concat demuxer)"""
    dec = subprocess.Popen(decode_cmd(("-ss", f"{f0 / FPS:.5f}") if f0 else (), ("-frames:v", str(f1 - f0))),
                           stdout=subprocess.PIPE, bufsize=W * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-threads", "4",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    out = np.zeros((H, W, 4), np.uint8)
    i = f0
    while i < f1:
        raw = dec.stdout.read(W * H * 4)
        if len(raw) < W * H * 4:
            break
        frame = np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy()
        render_frame(frame, i / FPS, out)
        enc.stdin.write(out.tobytes())
        if i % 60 == 0:
            print(f"  frame {i}/{f1}", flush=True)
        i += 1
    enc.stdin.close()
    enc.wait()
    print("frames", i - f0, "->", out_path, flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "preview":
        preview([float(x) for x in sys.argv[2:]])
    elif cmd == "sheet":
        preview([float(x) for x in sys.argv[3:]], sys.argv[2])
    elif cmd == "still":
        os.makedirs(f"{SP}/prev", exist_ok=True)
        still(float(sys.argv[2])).save(f"{SP}/prev/still_{sys.argv[2]}.jpg", quality=92)
    elif cmd == "full":
        f0 = int(sys.argv[3]) if len(sys.argv) > 3 else 0
        f1 = int(sys.argv[4]) if len(sys.argv) > 4 else NFRAMES
        full(sys.argv[2], f0, f1)
