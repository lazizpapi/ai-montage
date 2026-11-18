"""1cld (sources/Claude-Course/1cld.mp4, 68.23 s, 3840x2160 29.97 fps): lesson 1 of the Claude course, the intro.

The clusag look on the clusag kit (../clusag_kit/kit.py): Claude's cream page, ink, one orange; Source Serif 4 + Inter;
soft entrances, his video shrinking into a window to open each full-page B-roll (~73 %), one small object on his face between.

  F1  1.40-6.68    right of the head: the course card (KURS, Claude, "Sizning sohangiz" slot, ✓)
  B1  5.90-18.49   professions: a tile per name, "=" on "farqi yoʻq", the ring of every field, the course bar, Claude in the
                   middle, lines out to every tile, ✓ in a wave
  F2  18.54-24.18  left: "Nima uchun aynan Claude?" word by word, an orange "?" on "savol"
  B2  23.40-39.47  Claude's models -> today's top models (ring + crown on Claude) -> claude.ai agent run (3 steps ✓) ->
                   the race: Claude / ChatGPT / Gemini on the same 4-step task
  F3  40.95-43.93  right: "Oddiy chat" struck red on "emas"
  B3  43.15-49.18  the ladder Oddiy chat -> Assistent -> Agent -> Sizning sohangiz; Claude climbs it; the course bar fills
  F4  49.81-54.18  left: "Claude nima?" / "Qanday ishlatiladi?"
  B4  53.40-end    Anthropic -> Claude; ChatGPT, Gemini, then Claude on a line; the big 4 + "xil yoʻli" + four "?" slots,
                   held to the end for the next clip

usage: render.py preview t1 t2 ...  |  render.py sheet NAME t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4 [f0 f1]
"""
import math
import os
import subprocess
import sys

SP = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(SP), "clusag_kit"))
import kit                      # noqa: E402
from kit import *               # noqa: E402,F401,F403

SP = os.path.dirname(os.path.abspath(__file__))     # `import *` brought the kit's own SP
kit.use(SP)
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/Claude-Course/1cld.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 2045
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
TIN, TOUT = 0.78, 0.55          # his video shrinks into a window and dissolves / opens back out of one (on his jump cuts)
B1 = (5.90, 18.49)
B2 = (23.40, 39.47)
B3 = (43.15, 49.18)
B4 = (53.40, 999.0)             # held to the end

# "Hammaga assalomu alaykum, bu kursda siz Claude sunʼiy intellektini oʻzingizning sferangizda toʻgʻri ishlatishni oʻrganib olasiz."
F1_IN = 1.40                    # "kursda"
F1_CLAUDE = 2.00                # "Claude"
F1_SLOT = 3.68                  # "sferangizda"
F1_OK = 4.42                    # "toʻgʻri ishlatishni"
# "Xohlaysiz siz vrach boʻling, xohlaysiz oʻqituvchi, targetolog, SMMchik, umuman farqi yoʻq, arxitektor boʻlasizmi,
#  har qanaqa sohada, mana shu kurs davomida oʻqib chiqib, siz Claude'ni oʻzingizning sohangizda toʻgʻri ishlatishni oʻrganib olasiz."
ROLES = [("Vrach", "stethoscope", 6.68), ("Oʻqituvchi", "graduation-cap", 7.68), ("Targetolog", "target", 8.24),
         ("SMMchik", "instagram", 8.96), ("Arxitektor", "ruler", 10.74)]
EQ = 9.90                       # "farqi"            "=" between the tiles
FARQ = 10.20                    # "yoʻq"             "Farqi yoʻq"
HAR = 11.78                     # "har qanaqa sohada" the row becomes the ring, the other fields fill in
KURS1 = (13.10, 13.36, 14.74)   # "mana shu kurs davomida oʻqib chiqib"  bar in, fill from / to
B1_CLAUDE = 15.14               # "Claude'ni"
B1_LINES = 16.04                # "sohangizda"
B1_CHECK = 16.60                # "toʻgʻri ishlatishni"   ✓ in a wave
# "Nima uchun aynan bu kurs faqat Claude sunʼiy intellekti haqida, deb siz agar savol qoʻysangiz,"
F2_WORDS = [("Nima", 18.54), ("uchun", 18.70), ("aynan", 18.80), ("Claude?", 19.66)]
F2_Q = 21.77                    # "savol"
# "sababi, hozirgi kunda Claude chiqaradigan sunʼiy intellekt modellari bugungi kundagi eng zoʻr va top modellardan biri."
CL2 = 24.14                     # "Claude"
MODELS = 25.61                  # "modellari"
SHELF = 26.45                   # "bugungi kundagi"  push to the shelf
ZOR = 27.57                     # "eng zoʻr"
TOP = 28.05                     # "top"
BIRI = 28.90                    # "biri"
# "Va uning agentlik qismi, yaʼni sizga assistent boʻlish yoki agent boʻlib sizga yordam berish qismi, juda ham zoʻr ishlaydi,"
AG_PUSH = 29.30                 # "Va"
AG_CHIP = 29.95                 # "agentlik"
AG_TYPE = (29.80, 30.95)
AG_SEND = 31.33                 # "assistent"
AG_REPLY = 31.81                # "boʻlish"
AG_RUN = 32.47                  # "agent boʻlib"
AG_STEPS = [32.55, 32.75, 32.95]
AG_TICKS = [33.29, 33.59, 33.83]    # "yordam berish qismi"
AG_DONE = 34.95                 # "zoʻr ishlaydi"
AG_MSG = "Shu haftalik hisobotni tayyorla"     # my wording
AG_ROWS = [("search", "Fayllarni oʻqidi"), ("table", "Jadval tuzdi"), ("file-text", "Hisobot yozdi")]  # my wording
# "chem boshqa sunʼiy intellektlar, misol uchun ChatGPT yoki Gemini'ga qaraganda."
RACE = 35.53                    # "chem"
LANES = [("ic_claude", "Claude", [36.05, 36.45, 36.85, 37.25]),
         ("ic_chatgpt", "ChatGPT", [36.35, 37.45]),
         ("ic_gemini", "Gemini", [36.30, 37.05, 38.25])]
STEPS = [("search", "Oʻqish"), ("table", "Jadval"), ("file-text", "Hisobot"), ("send", "Yuborish")]   # my wording
RACE_RING = {1: 37.41, 2: 38.49}    # "ChatGPT", "Gemini'ga"
CL_WIN = 37.45
RACE_DIM = 38.62
# "Va Claude sunʼiy intellekti bu prosto oddiy chat qiladigan sunʼiy intellekt emas,"
F3_IN = 40.95                   # "oddiy chat"
EMAS = 42.85                    # "emas"
# "biz uni qanaqa qilib lyuboy sohangizga toʻgʻri keladigan darajaga keltirishni mana shu kurs davomida oʻrganib chiqamiz."
L_IN = 43.45                    # "qanaqa qilib"
L_TOP = 44.77                   # "sohangizga"
CLIMB = [46.03, 46.27, 46.49]   # "darajaga keltirishni"
HOP = 0.26
KURS3 = (47.37, 47.45, 48.30)   # "kurs davomida"
OK3 = 48.37                     # "oʻrganib chiqamiz"
L_RUNGS = [("message-circle", "Oddiy chat"), ("message-square-text", "Assistent"), ("bot", "Agent"), ("user", "Sizning sohangiz")]
# "Xoʻp, keling, oʻzi Claude sunʼiy intellekti nima va uni siz qanaqa qilib ishlatishingiz mumkin, shuni gaplashaylik."
F4_IN = 49.81                   # "Claude"
F4_Q1 = 50.63                   # "nima"
F4_Q2 = 51.77                   # "ishlatishingiz"
# "Claude sunʼiy intellekti bu Anthropic tomonidan chiqarilgan sunʼiy intellekt modeli, bu ChatGPT, Gemini'dan keyin chiqqan
#  sunʼiy intellekt boʻlib, uni Anthropic birinchi boʻlib chiqardi,"
CL4 = 53.81                     # "Claude"
ANT = 55.07                     # "Anthropic"
ARROW = (55.59, 56.10)          # "tomonidan chiqarilgan"
MODEL_TAG = 56.77               # "sunʼiy intellekt modeli"
LINE_IN = 57.73                 # "bu"
GPT4 = 58.17                    # "ChatGPT"
GEM4 = 58.81                    # "Gemini'dan"
CL4_SLOT = 59.31                # "keyin chiqqan"
ANT_CHIP = 61.39                # "Anthropic"
# "va Claude sunʼiy intellektini siz uch xil yoʻl yordamida ishlatsangiz boʻladi."
S3 = 62.75                      # push (before "va" 63.07)
CL5 = 63.33                     # "Claude"
CL5_UP = 65.30                  # (the pause before "uch") Claude moves up out of the way
THREE = 65.91                   # "uch"
XIL = 66.33                     # "xil"
YOL = 66.90                     # "yoʻl"
SLOTS = 67.10                   # "yordamida"

MOVES = [(B1[0], B1[0] + TIN, 8), (B1[1] - TOUT, B1[1], 8), (B2[0], B2[0] + TIN, 8), (B2[1] - TOUT, B2[1], 8),
         (B3[0], B3[0] + TIN, 8), (B3[1] - TOUT, B3[1], 8), (B4[0], B4[0] + TIN, 8),
         (SHELF, SHELF + 0.6, 8), (AG_PUSH, AG_PUSH + 0.6, 8), (RACE, RACE + 0.6, 8), (S3, S3 + 0.6, 8),
         (HAR, HAR + 0.8, 6), (CLIMB[0], CLIMB[-1] + HOP, 4), (ANT, ANT + 0.7, 6), (LINE_IN, LINE_IN + 0.5, 4),
         (CL5_UP, CL5_UP + 0.6, 6), (THREE, THREE + 0.6, 6), (XIL, XIL + 0.6, 6)]
ACTIVE_FROM = 0.0

# ---------------------------------------------------------------- B1 geometry
ROW_S, ROW_GAP, ROW_Y = 520, 110, 1000
ROW_X = [W / 2 + (i - 2) * (ROW_S + ROW_GAP) for i in range(5)]
RING_C, RING_R, RING_S = (1920, 950), (1500, 650), 345
EXTRA = [("Dizayner", "palette"), ("Dasturchi", "laptop"), ("Sotuvchi", "store"), ("Fotograf", "camera"), ("Usta", "hammer"),
         ("Sartarosh", "scissors"), ("Marketolog", "megaphone"), ("Rassom", "paintbrush"), ("Muhandis", "wrench"),
         ("Tadbirkor", "handshake")]
MAIN_SLOT = [11, 13, 0, 2, 4]   # the five named ones keep the top of the ring, near where they stood in the row
EXTRA_SLOT = [i for i in range(15) if i not in MAIN_SLOT]


def ring_slots(n, cx, cy, rx, ry):
    """n points equally spaced by arc length on an ellipse, from the top, clockwise on screen"""
    th = np.linspace(-math.pi / 2, 1.5 * math.pi, 6001)
    x, y = cx + rx * np.cos(th), cy + ry * np.sin(th)
    cum = np.concatenate([[0], np.cumsum(np.hypot(np.diff(x), np.diff(y)))])
    return [(float(x[j]), float(y[j])) for j in (np.searchsorted(cum, cum[-1] * i / n) for i in range(n))]


RING = ring_slots(15, *RING_C, *RING_R)

SFX = [  # (time, kind, peak dB, pan)
    (F1_IN, "swish", -32, 0.5), (F1_CLAUDE, "pop", -30, 0.5), (F1_SLOT, "tick", -31, 0.5), (F1_OK, "ding", -29, 0.5),
    (B1[0] + 0.05, "swish", -30, 0.0)] + [
    (t0, "pop", -30, (ROW_X[i] - W / 2) / W * 1.2) for i, (_, _, t0) in enumerate(ROLES)] + [
    (EQ, "tick", -33, 0.0)] + [
    (FARQ, "pop", -31, 0.0), (HAR, "swish", -32, 0.0)] + [
    (HAR + 0.3 + j * 0.25, "tick", -35, -0.5 + j * 1.0) for j in range(2)] + [
    (KURS1[0], "pop", -31, 0.0), (KURS1[2], "ding", -32, 0.3), (B1_CLAUDE, "thump", -28, 0.0), (B1_LINES, "swish", -33, 0.0)] + [
    (B1_CHECK + j * 0.35, "tick", -33, -0.4 + j * 0.8) for j in range(2)] + [
    (B1_CHECK + 0.78, "ding", -29, 0.0), (B1[1] - TOUT, "swish", -31, 0.0),
    (F2_WORDS[0][1], "swish", -32, -0.5), (F2_Q, "pop", -29, -0.4),
    (B2[0] + 0.05, "swish", -30, 0.0), (CL2, "pop", -30, -0.3)] + [
    (MODELS, "tick", -32, 0.3)] + [
    (SHELF, "swish", -31, 0.0)] + [(SHELF + 0.15, "tick", -33, 0.0)] + [
    (ZOR, "pop", -30, 0.0), (TOP, "thump", -28, 0.0), (BIRI, "ding", -29, 0.0),
    (AG_PUSH, "swish", -31, 0.0), (AG_CHIP, "pop", -31, 0.0), (AG_SEND, "click", -26, 0.3),
    (AG_RUN, "pop", -30, 0.0)] + [(t0, "tick", -31, 0.1) for t0 in AG_TICKS] + [
    (AG_DONE, "ding", -29, 0.0), (RACE, "swish", -31, 0.0)] + [
    ] + [
    (CL_WIN, "ding", -29, -0.5), (RACE_RING[1], "pop", -31, 0.0), (RACE_RING[2], "pop", -31, 0.5),
    (B2[1] - TOUT, "swish", -31, 0.0),
    (F3_IN, "pop", -30, 0.5), (EMAS, "scratch", -32, 0.5), (EMAS + 0.05, "thump", -29, 0.5),
    (B3[0] + 0.05, "swish", -30, 0.0)] + [(L_IN, "tick", -33, 0.0)] + [
    (L_IN + 0.1, "pop", -30, -0.6), (L_TOP, "pop", -30, 0.6)] + [
    (t0 + HOP, "tick", -31, -0.2 + i * 0.3) for i, t0 in enumerate(CLIMB)] + [
    (KURS3[0], "pop", -31, 0.0), (OK3, "ding", -29, 0.3), (B3[1] - TOUT, "swish", -31, 0.0),
    (F4_IN, "swish", -32, -0.5), (F4_Q1, "pop", -30, -0.5),
    (B4[0] + 0.05, "swish", -30, 0.0), (CL4, "pop", -30, 0.0), (ANT, "thump", -29, -0.4),
    (MODEL_TAG, "pop", -31, 0.4), (LINE_IN, "swish", -32, 0.0), (GPT4, "pop", -30, -0.5), (GEM4, "pop", -30, 0.0),
    (CL4_SLOT + 0.1, "pop", -29, 0.5), (ANT_CHIP, "tick", -31, 0.5), (S3, "swish", -31, 0.0), (CL5, "pop", -30, 0.0),
    (THREE, "thump", -27, 0.0), (YOL, "pop", -31, 0.2)] + [(SLOTS + i * 0.12, "tick", -32, -0.1 + i * 0.22) for i in range(4)]


# ---------------------------------------------------------------- small pieces
def page(c):
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))


def put(c, t, t0, cx, cy, fn, dur=0.6, out=None, outdur=0.45, scale=1.0):
    """fn(c) draws centred on (0, 0); the soft entrance at t0, a soft exit at `out`"""
    if t < t0 or (out is not None and t >= out + outdur):
        return
    a, rise, s = enter(t, t0, dur)
    if out is not None and t > out:
        k = clamp((t - out) / outdur)
        a *= 1 - smooth(k)
        rise -= ease_in(k) * 40
    if a <= 0.002:
        return
    c.save()
    c.translate(cx, cy + rise)
    c.scale(s * scale, s * scale)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    fn(c)
    if a < 0.999:
        c.restore()
    c.restore()


def dashed_rrect(c, x, y, w, h, r, rgb=MUTED, sw=6, a=1.0, on=30, off=22):
    p = stroke(rgb, sw, a)
    p.setPathEffect(skia.DashPathEffect.Make([on, off], 0))
    c.drawRRect(rrect(x, y, w, h, r), p)


def spinner(c, cx, cy, r, t, rgb=ACCENT, a=1.0):
    p = skia.Path()
    p.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), (t * 420) % 360, 270)
    c.drawPath(p, stroke(rgb, r * 0.24, a))


def done_disc(c, cx, cy, r, k, a=1.0):
    """a green disc with a ✓ that draws on as k goes 0 -> 1"""
    if k <= 0:
        return
    s = lerp(1.25, 1.0, ease_out_quart(k))
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.drawCircle(0, 0, r, paint(GREEN, smooth(k * 2) * a))
    tick(c, 0, 0, r, WHITE, clamp(k * 1.5 - 0.3))
    c.restore()


def logo_ring(c, cx, cy, size, k, rgb=ACCENT, a=1.0):
    """an orange outline round a squircle logo, drawn on"""
    if k <= 0:
        return
    m = size * 0.09
    p = skia.Path()
    p.addRRect(rrect(cx - size / 2 - m, cy - size / 2 - m, size + 2 * m, size + 2 * m, size * 0.3))
    draw_on(c, p, stroke(rgb, size * 0.03, a), k)


def role_tile(c, s, label, icon_name, dim=0.0, done=0.0, lit=0.0):
    """a profession tile centred on (0, 0): white card, a Lucide icon, its name; done = the ✓ in its corner"""
    w, h = s, s * 1.14
    r = s * 0.16
    x, y = -w / 2, -h / 2
    soft_shadow(c, x, y, w, h, r, a=0.16, sigma=s * 0.07, dy=s * 0.035)
    c.drawRRect(rrect(x, y, w, h, r), paint(mix(WHITE, (236, 246, 239), done * 0.6)))
    c.drawRRect(rrect(x, y, w, h, r), stroke(mix(mix(HAIR, ACCENT, lit), GREEN, done * 0.8), max(3, s * 0.008)))
    rgb = mix(INK, MUTED, dim)
    icon(c, icon_name, 0, y + h * 0.40, s * 0.42, mix(rgb, ACCENT, lit), sw=1.7)
    size = max(s * 0.15, 52)
    while tw(label, "uisb", size) > w * 0.9 and size > 8:
        size *= 0.94
    ctext(c, label, 0, y + h * 0.82, "uisb", size, mix(INK, GREY, dim))
    if done > 0:
        done_disc(c, x + w - s * 0.02, y + s * 0.02, s * 0.11, done)


def kurs_bar(c, t, cx, y, w, t_in, f0, f1, ok_at):
    """the course: a white pill with the book, "Claude kursi" and a track that fills; ✓ at its end"""
    a, rise, _ = enter(t, t_in, 0.6)
    if a <= 0.002:
        return
    h = 140
    x = cx - w / 2
    c.save()
    c.translate(0, rise)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    soft_shadow(c, x, y, w, h, h / 2, a=0.14, sigma=34, dy=14)
    c.drawRRect(rrect(x, y, w, h, h / 2), paint(WHITE))
    c.drawRRect(rrect(x, y, w, h, h / 2), stroke(HAIR, 3))
    icon(c, "book-open", x + 100, y + h / 2, 80, ACCENT, sw=2.0)
    text(c, "Claude kursi", x + 170, y + h / 2 + 25, "uisb", 70, INK)
    tx = x + 170 + tw("Claude kursi", "uisb", 70) + 70
    tw_ = x + w - 170 - tx
    c.drawRRect(rrect(tx, y + h / 2 - 24, tw_, 48, 24), paint(CREAM_2))
    p = ease_in_out((t - f0) / (f1 - f0))
    if p > 0:
        c.drawRRect(rrect(tx, y + h / 2 - 24, max(48, tw_ * p), 48, 24), paint(ACCENT))
    done_disc(c, x + w - 90, y + h / 2, 50, clamp((t - ok_at) / 0.3))
    if a < 0.999:
        c.restore()
    c.restore()


def sprite_at(name, size, shadow=True):
    return lambda cc: draw_sprite(cc, name, 0, 0, size, shadow=shadow)


# ---------------------------------------------------------------- F1: the course card (right of the head)
F1_X, F1_Y, F1_W, F1_H = 2560, 380, 1160, 760


def f1_card(c, t):
    if not (F1_IN <= t < B1[0] + TIN):
        return

    def fn(cc):
        card(cc, F1_W, lerp(400, F1_H, ease_in_out((t - F1_SLOT + 0.1) / 0.5)))
        text(cc, "K U R S", 70, 130, "uisb", 54, ACCENT)
        a, r, _ = enter(t, F1_CLAUDE, 0.6)
        if a > 0:
            draw_sprite(cc, "claude", 150, 270 + r, 170, a, shadow=False)
            text(cc, "Claude", 270, 325 + r, "serif", 150, INK, a)
        sa, sr, _ = enter(t, F1_SLOT, 0.6)
        if sa > 0:
            ok = smooth((t - F1_OK) / 0.3)
            x, y, w, h = 70, 440 + sr, F1_W - 140, 240
            cc.saveLayerAlpha(None, int(255 * sa))
            cc.drawRRect(rrect(x, y, w, h, 44), paint((236, 246, 239), ok))
            if ok < 1:
                dashed_rrect(cc, x, y, w, h, 44, MUTED, 6, 1 - ok)
            cc.drawRRect(rrect(x, y, w, h, 44), stroke(GREEN, 6, ok))
            icon(cc, "user", x + 110, y + h / 2, 96, mix(GREY, INK, ok), sw=2.0)
            text(cc, "Sizning sohangiz", x + 200, y + h / 2 + 27, "uisb", 74, mix(GREY, INK, ok))
            cc.restore()
            badge(cc, x + w - 90, y + h / 2, 62, t, F1_OK)
    shown(c, t, F1_IN, None, F1_X, F1_Y, F1_W, F1_H, fn)


# ---------------------------------------------------------------- B1: every profession, one Claude
def s_roles(c, t):
    page(c)
    g = ease_in_out((t - HAR) / 0.8)
    # lines from Claude out to every tile (under everything)
    if t >= B1_LINES:
        for i, (px, py) in enumerate(RING):
            k = ease_out((t - B1_LINES - i * 0.025) / 0.4)
            if k <= 0:
                continue
            dx, dy = px - RING_C[0], py - RING_C[1]
            d = math.hypot(dx, dy)
            ux, uy = dx / d, dy / d
            r0, r1 = 290, d - RING_S * 0.62
            x0, y0 = RING_C[0] + ux * r0, RING_C[1] + uy * r0
            x1, y1 = RING_C[0] + ux * lerp(r0, r1, k), RING_C[1] + uy * lerp(r0, r1, k)
            c.drawLine(x0, y0, x1, y1, stroke(mix(HAIR, ACCENT, 0.55), 7))
            if k >= 1:
                ph = ((t - B1_LINES - 0.4 - i * 0.025) * 0.8) % 1.0
                c.drawCircle(lerp(x0, RING_C[0] + ux * r1, ph), lerp(y0, RING_C[1] + uy * r1, ph), 13, paint(ACCENT, 0.9))
    # "=" between the named tiles, and "Farqi yoʻq"
    eq_out = 1 - smooth((t - HAR) / 0.3)
    for i in range(4):
        t_eq = EQ + i * 0.08 if i < 3 else ROLES[4][2] + 0.2
        a, rise, s = enter(t, t_eq, 0.4)
        a *= eq_out
        if a > 0:
            x = (ROW_X[i] + ROW_X[i + 1]) / 2
            for dy in (-22, 22):
                c.drawRRect(rrect(x - 34, ROW_Y + dy - 9 + rise * 0.5, 68, 18, 9), paint(ACCENT, a))
    put(c, t, FARQ, W / 2, 1560, lambda cc: pill(cc, 0, 0, "Farqi yoʻq", "uisb", 84, WHITE, INK, pad=70), 0.5, out=HAR, outdur=0.3)
    # the other fields fill in round the ring
    for j, (label, ic) in enumerate(EXTRA):
        slot = EXTRA_SLOT[j]
        order = slot
        done = clamp((t - B1_CHECK - order * 0.05) / 0.35)
        px, py = RING[slot]
        put(c, t, HAR + 0.3 + j * 0.05, px, py, lambda cc, label=label, ic=ic, done=done:
            role_tile(cc, RING_S, label, ic, dim=1 - done, done=done), 0.6)
    # the five named ones: land in the row, then glide to the ring
    for i, (label, ic, t0) in enumerate(ROLES):
        slot = MAIN_SLOT[i]
        px, py = RING[slot]
        x, y = lerp(ROW_X[i], px, g), lerp(ROW_Y, py, g) - math.sin(math.pi * g) * 60
        s = lerp(ROW_S, RING_S, g)
        done = clamp((t - B1_CHECK - slot * 0.05) / 0.35)
        put(c, t, t0, x, y, lambda cc, label=label, ic=ic, s=s, done=done:
            role_tile(cc, s, label, ic, done=done), 0.6)
    # the course, then Claude in the middle
    kurs_bar(c, t, W / 2, 1890, 2300, KURS1[0], KURS1[1], KURS1[2], KURS1[2] + 0.05)
    put(c, t, B1_CLAUDE, *RING_C, sprite_at("claude", 470), 0.6)


# ---------------------------------------------------------------- F2: the viewer's question (left of the head)
F2_X, F2_Y, F2_W, F2_H = 160, 400, 1200, 600


def f2_card(c, t):
    if not (F2_WORDS[0][1] <= t < B2[0] + TIN):
        return

    def fn(cc):
        card(cc, F2_W, F2_H)
        draw_sprite(cc, "claude", 125, 130, 120, shadow=False)
        text(cc, "Savol", 215, 152, "uisb", 62, GREY)
        lines = [F2_WORDS[:2], F2_WORDS[2:]]
        for j, ln in enumerate(lines):
            x = 70
            for wd, t0 in ln:
                a, r, _ = enter(t, t0 - 0.04, 0.4)
                text(cc, wd, x, 350 + j * 175 + r * 0.6, "serif", 150, ACCENT if wd.startswith("Claude") else INK, a)
                x += tw(wd + " ", "serif", 150)
        # the "?" on "savol"
        k = clamp((t - F2_Q) / 0.35)
        if k > 0:
            cc.save()
            cc.translate(F2_W - 125, 125)
            s = lerp(0.6, 1.0, ease_out_back(k, 1.4))
            cc.rotate(14 * math.sin((t - F2_Q) * 9) * math.exp(-(t - F2_Q) * 2.6))
            cc.scale(s, s)
            cc.drawCircle(0, 0, 86, paint(ACCENT, smooth(k * 2)))
            ctext(cc, "?", 0, 44, "serif", 130, WHITE, smooth(k * 2))
            cc.restore()
    shown(c, t, F2_WORDS[0][1] - 0.05, None, F2_X, F2_Y, F2_W, F2_H, fn)


# ---------------------------------------------------------------- B2a: Claude's models, then today's top models
MENU_X, MENU_Y, MENU_W, MENU_H = 1760, 470, 1660, 1220
MENU_ROWS = ["Opus", "Sonnet", "Haiku"]


def s_models(c, t):
    page(c)
    put(c, t, CL2, 1080, 1080, sprite_at("ic_claude", 600), 0.6)
    put(c, t, CL2 + 0.15, 1080, 1580, lambda cc: ctext(cc, "Claude", 0, 0, "serif", 150, INK), 0.6)
    a, rise, _ = enter(t, MODELS - 0.12, 0.6)
    if a <= 0:
        return
    slide = (1 - ease_out_quart((t - MODELS + 0.12) / 0.6)) * -420
    c.save()
    c.translate(MENU_X + slide, MENU_Y + rise)
    c.saveLayerAlpha(None, int(255 * a))
    card(c, MENU_W, MENU_H, r=60, fill=WHITE)
    text(c, "Claude modellari", 90, 160, "uisb", 70, GREY)
    c.drawLine(0, 240, MENU_W, 240, stroke(HAIR, 3))
    for i, name in enumerate(MENU_ROWS):
        ra, rr, _ = enter(t, MODELS + i * 0.12, 0.5)
        y = 270 + i * 310
        if ra <= 0:
            continue
        c.drawRRect(rrect(50, y + 20 + rr, MENU_W - 100, 270, 44), paint(CREAM, ra))
        draw_sprite(c, "claude", 190, y + 155 + rr, 130, ra, shadow=False)
        text(c, name, 310, y + 200 + rr, "serif", 150, INK, ra)
    c.restore()
    c.restore()


SHELF_ORDER = [("ic_chatgpt", "ChatGPT"), ("ic_gemini", "Gemini"), ("ic_claude", "Claude"), ("ic_grok", "Grok"), ("ic_deepseek", "DeepSeek")]
SHELF_S, SHELF_Y = 440, 1120
SHELF_X = [W / 2 + (i - 2) * 640 for i in range(5)]


def s_shelf(c, t):
    page(c)
    put(c, t, SHELF + 0.1, W / 2, 420, lambda cc: ctext(cc, "Bugungi top modellar", 0, 0, "serif", 170, INK), 0.6)
    sa = enter(t, SHELF + 0.1, 0.6)[0]
    c.drawRRect(rrect(330, SHELF_Y + SHELF_S / 2 + 40, W - 660, 26, 13), paint(CREAM_2, sa))
    zor = ease_in_out((t - ZOR) / 0.45)
    for j, (name, label) in enumerate(SHELF_ORDER):
        hero = name == "ic_claude"
        t0 = SHELF + 0.15 if hero else SHELF + 0.25 + j * 0.08
        x = SHELF_X[j]
        y = SHELF_Y - (70 * zor if hero else 0)
        s = 1 + (0.1 * zor if hero else 0) + bump(t, TOP, 0.05, 0.3) * hero
        dim = 0.0 if hero else 0.3 * zor

        def fn(cc, name=name, label=label, hero=hero, s=s, dim=dim):
            cc.scale(s, s)
            if dim > 0:
                cc.saveLayerAlpha(None, int(255 * (1 - dim)))
            draw_sprite(cc, name, 0, 0, SHELF_S)
            if hero:
                logo_ring(cc, 0, 0, SHELF_S, zor)
            ctext(cc, label, 0, SHELF_S / 2 + 170 + (70 * zor if hero else 0) / s, "uisb", 76, mix(GREY, ACCENT, zor) if hero else GREY)
            if dim > 0:
                cc.restore()
        put(c, t, t0, x, y, fn, 0.6)
    # the crown on "top", ✓ on "biri"
    k = clamp((t - TOP) / 0.26)
    if k > 0:
        c.save()
        c.translate(SHELF_X[2], SHELF_Y - 70 - SHELF_S / 2 - 170)
        c.rotate(lerp(-14, 0, ease_out_quart(k)))
        sc = lerp(1.6, 1.0, ease_out_quart(k))
        c.scale(sc, sc)
        c.saveLayerAlpha(None, int(255 * smooth(k * 2)))
        icon(c, "crown", 0, 0, 230, ACCENT, sw=2.0)
        c.restore()
        c.restore()
    if t >= BIRI:
        badge(c, SHELF_X[2] + SHELF_S * 0.55, SHELF_Y - 70 - SHELF_S * 0.55, 74, t, BIRI)


# ---------------------------------------------------------------- B2b: claude.ai, the assistant becomes an agent
AG_ZOOM, AG_PIV = 1.22, (CX, 1080)     # the column is drawn 1.22x about this point so the scene fills the frame


def s_agent(c, t):
    draw_page_base(c)
    c.save()
    c.translate(*AG_PIV)
    c.scale(AG_ZOOM, AG_ZOOM)
    c.translate(-AG_PIV[0], -AG_PIV[1])
    put(c, t, AG_CHIP, CX, 330, lambda cc: chip(cc, 0, 0, "Agent", 76, ACCENT, PEACH, "bot", border=None, icon_rgb=ACCENT), 0.5)
    sent = t >= AG_SEND
    # the composer types the task and sends it
    press = 1 - 0.12 * bump(t, AG_SEND, 1, 0.18)
    typed = "" if sent else typed_at(AG_MSG, t, *AG_TYPE)
    composer(c, COL_X, 1580, COL_W, 250, t, typed or None, caret=not sent and t >= AG_TYPE[0], press=press, size=80)
    # the thread: the task, then Claude's answer
    if sent:
        a, rise, _ = enter(t, AG_SEND, 0.45)
        bw = tw(AG_MSG, "ui", 76) + 110
        c.drawRRect(rrect(COL_X + COL_W - bw, 440 + rise, bw, 150, 44), paint(CREAM_2, a))
        text(c, AG_MSG, COL_X + COL_W - bw + 55, 540 + rise, "ui", 76, INK, a)
    if t >= AG_REPLY:
        a = smooth((t - AG_REPLY) / 0.3)
        draw_sprite(c, "claude", COL_X + 40, 720, 76, a, shadow=False)
        run = ease_out_quart((t - AG_RUN) / 0.55)
        la = a * (1 - smooth((t - AG_RUN) / 0.25))
        for i, lw in enumerate([0.9, 0.62]):
            c.drawRRect(rrect(COL_X + 130, 690 + i * 70, (COL_W - 160) * lw, 38, 19), paint(SKEL, la))
        if run > 0:
            px, py, pw, ph_ = COL_X + 130, 680, COL_W - 130, 760
            c.save()
            c.clipRect(skia.Rect.MakeXYWH(px - 40, py - 40, pw + 80, ph_ * run + 80))
            soft_shadow(c, px, py, pw, ph_, 46, a=0.12, sigma=36, dy=14)
            c.drawRRect(rrect(px, py, pw, ph_, 46), paint(WHITE))
            c.drawRRect(rrect(px, py, pw, ph_, 46), stroke(HAIR, 3))
            icon(c, "bot", px + 100, py + 105, 84, ACCENT, sw=2.0)
            text(c, "Agent", px + 175, py + 132, "uisb", 74, INK)
            nd = sum(1 for tt in AG_TICKS if t >= tt)
            ok = smooth((t - AG_TICKS[-1]) / 0.3)
            rtext(c, f"{nd} / 3", px + pw - 70, py + 132, "uisb", 74, mix(GREY, GREEN, ok))
            for i, (ic, label) in enumerate(AG_ROWS):
                ra, rr, _ = enter(t, AG_STEPS[i], 0.4)
                if ra <= 0:
                    continue
                y = py + 210 + i * 170
                dk = clamp((t - AG_TICKS[i]) / 0.3)
                c.drawRRect(rrect(px + 50, y + rr, pw - 100, 145, 36), paint(mix(CREAM, (236, 246, 239), dk), ra))
                icon(c, ic, px + 140, y + 72 + rr, 76, mix(GREY, INK, dk), ra, sw=2.0)
                text(c, label, px + 220, y + 97 + rr, "uisb", 70, mix(GREY, INK, dk), ra)
                if dk < 1:
                    spinner(c, px + pw - 140, y + 72 + rr, 34, t, ACCENT, ra * (1 - dk))
                done_disc(c, px + pw - 140, y + 72 + rr, 44, dk, ra)
            c.restore()
    # "Bajarildi" on the panel's lower edge
    put(c, t, AG_DONE, COL_X + 130 + (COL_W - 130) / 2, 1440,
        lambda cc: chip(cc, 0, 0, "Bajarildi", 84, WHITE, GREEN, "check", border=None, icon_rgb=WHITE), 0.45)
    c.restore()


# ---------------------------------------------------------------- B2c: the race
LANE_W, LANE_H, LANE_Y = 1060, 1780, 190
LANE_X = [W / 2 - LANE_W * 1.5 - 120 + i * (LANE_W + 120) for i in range(3)]


def s_race(c, t):
    page(c)
    for li, (logo, name, ticks) in enumerate(LANES):
        x0 = LANE_X[li]
        a, rise, _ = enter(t, RACE + 0.1 + li * 0.1, 0.6)
        if a <= 0:
            continue
        win = smooth((t - CL_WIN) / 0.35) if li == 0 else 0.0
        dim = 0.0 if li == 0 else 0.45 * smooth((t - RACE_DIM) / 0.4)
        c.save()
        c.translate(x0, LANE_Y + rise)
        c.saveLayerAlpha(None, int(255 * a * (1 - dim)))
        card(c, LANE_W, LANE_H, fill=mix(CREAM, (238, 247, 240), win))
        if win > 0:
            c.drawRRect(rrect(0, 0, LANE_W, LANE_H, 54), stroke(GREEN, 7, win))
        ls = 1 + bump(t, RACE_RING.get(li, -9), 0.08, 0.3)
        c.save()
        c.translate(170, 170)
        c.scale(ls, ls)
        draw_sprite(c, logo, 0, 0, 200)
        c.restore()
        ring_burst(c, 170, 170, t, RACE_RING.get(li, -9), 110, 230)
        text(c, name, 310, 205, "serif", 120, INK)
        for si, (ic, label) in enumerate(STEPS):
            y = 400 + si * 270
            start = RACE + 0.5 if si == 0 else (ticks[si - 1] if si - 1 < len(ticks) else None)
            dk = clamp((t - ticks[si]) / 0.3) if si < len(ticks) else 0.0
            going = start is not None and t >= start
            c.drawRRect(rrect(60, y, LANE_W - 120, 220, 40), paint(mix(WHITE, (236, 246, 239), dk)))
            c.drawRRect(rrect(60, y, LANE_W - 120, 220, 40), stroke(HAIR, 3))
            icon(c, ic, 165, y + 110, 84, mix(MUTED, INK, max(dk, 0.6 * going)), sw=2.0)
            text(c, label, 250, y + 135, "uisb", 74, mix(MUTED, INK, max(dk, 0.6 * going)))
            if going and dk < 1:
                spinner(c, LANE_W - 165, y + 110, 40, t + li * 0.3, ACCENT, 1 - dk)
            done_disc(c, LANE_W - 165, y + 110, 52, dk)
        nd = sum(1 for tt in ticks if t >= tt)
        text(c, f"{nd} / 4", 80, LANE_H - 110, "serif", 170, mix(INK, GREEN, win))
        if li == 0 and t >= CL_WIN:
            badge(c, LANE_W - 150, LANE_H - 165, 80, t, CL_WIN)
        c.restore()
        c.restore()


# ---------------------------------------------------------------- F3: "Oddiy chat" struck on "emas" (right of the head)
def f3_pill(c, t):
    if not (F3_IN <= t < B3[0] + TIN):
        return
    k = clamp((t - EMAS) / 0.22)

    def fn(cc):
        dim = 0.4 * smooth((t - EMAS - 0.15) / 0.3)
        if dim > 0:
            cc.saveLayerAlpha(None, int(255 * (1 - dim)))
        w = chip(cc, 0, 0, "Oddiy chat", 124, INK, WHITE, "message-circle")
        if dim > 0:
            cc.restore()
        if k > 0:
            x0 = -w / 2 - 30
            cc.drawLine(x0, 8, x0 + (w + 60) * ease_out(k), -8, stroke(RED, 16))
    put(c, t, F3_IN, 3160, 820, fn, 0.55)


# ---------------------------------------------------------------- B3: the ladder up to your own field
RUNG_W, RUNG_GAP, RUNG_BOT = 840, 40, 1760
RUNG_X = [W / 2 - 2 * RUNG_W - 1.5 * RUNG_GAP + i * (RUNG_W + RUNG_GAP) for i in range(4)]
RUNG_TOP = [1480 - i * 330 for i in range(4)]
CL3_S = 320


def climb_pos(t):
    """Claude's centre on the ladder: on rung n, hopping along an arc between rungs"""
    n = 0
    for i, t0 in enumerate(CLIMB):
        k = (t - t0) / HOP
        if k <= 0:
            break
        if k < 1:
            e = ease_in_out(k)
            xa, xb = RUNG_X[i] + RUNG_W / 2, RUNG_X[i + 1] + RUNG_W / 2
            ya, yb = RUNG_TOP[i] - CL3_S / 2 - 20, RUNG_TOP[i + 1] - CL3_S / 2 - 20
            return lerp(xa, xb, e), lerp(ya, yb, e) - math.sin(math.pi * e) * 170
        n = i + 1
    return RUNG_X[n] + RUNG_W / 2, RUNG_TOP[n] - CL3_S / 2 - 20


def s_ladder(c, t):
    page(c)
    lit = smooth((t - L_TOP) / 0.4)
    for i, (ic, label) in enumerate(L_RUNGS):
        top = i == 3
        passed = clamp((t - CLIMB[i] - 0.15) / 0.3) if i < 3 else clamp((t - OK3) / 0.3)

        def fn(cc, i=i, ic=ic, label=label, top=top, passed=passed):
            x, y, w, h = -RUNG_W / 2, 0, RUNG_W, RUNG_BOT - RUNG_TOP[i]
            hl = lit if top else 0.0
            soft_shadow(cc, x, y, w, h, 46, a=0.14, sigma=36, dy=14)
            cc.drawRRect(rrect(x, y, w, h, 46), paint(mix(WHITE, PEACH, hl * 0.7)))
            cc.drawRRect(rrect(x, y, w, h, 46), stroke(mix(HAIR, ACCENT, hl), 5))
            icon(cc, ic, x + 105, y + 112, 92, mix(INK, ACCENT, hl), sw=2.0)
            if top:     # two lines, so it stays the same size as the others
                text(cc, "Sizning", x + 180, y + 142, "uisb", 84, INK)
                text(cc, "sohangiz", x + 180, y + 240, "uisb", 84, INK)
            else:
                text(cc, label, x + 180, y + 142, "uisb", 84, INK)
            done_disc(cc, x + w - 85, y + 110, 52, passed)
            if top:     # the fields from B1, in a row on the top rung
                for j, (_, ric, _) in enumerate(ROLES):
                    ea = enter(t, L_TOP + 0.1 + j * 0.08, 0.45)[0]
                    if ea > 0:
                        ix = x + 125 + j * 148
                        cc.drawRRect(rrect(ix - 65, y + 320, 130, 130, 34), paint(WHITE, ea))
                        cc.drawRRect(rrect(ix - 65, y + 320, 130, 130, 34), stroke(HAIR, 3, ea))
                        icon(cc, ric, ix, y + 385, 76, INK, ea, sw=2.0)
        put(c, t, L_IN - 0.1 + i * 0.1, RUNG_X[i] + RUNG_W / 2, RUNG_TOP[i], fn, 0.6)
    x, y = climb_pos(t)
    put(c, t, L_IN + 0.05, x, y, sprite_at("ic_claude", CL3_S), 0.5)
    kurs_bar(c, t, W / 2, 1880, 2300, KURS3[0], KURS3[1], KURS3[2], OK3)


# ---------------------------------------------------------------- F4: what is Claude, how do we use it (left of the head)
F4_X, F4_Y, F4_W, F4_H = 160, 400, 1200, 640


def f4_card(c, t):
    if not (F4_IN <= t < B4[0] + TIN):
        return

    def fn(cc):
        card(cc, F4_W, F4_H)
        draw_sprite(cc, "claude", 125, 130, 120, shadow=False)
        a1, r1, _ = enter(t, F4_IN + 0.05, 0.5)
        text(cc, "Claude", 70, 345 + r1 * 0.6, "serif", 160, ACCENT, a1)
        a2, r2, _ = enter(t, F4_Q1 - 0.04, 0.45)
        text(cc, "nima?", 70 + tw("Claude ", "serif", 160), 345 + r2 * 0.6, "serif", 160, INK, a2)
        a3, r3, _ = enter(t, F4_Q2 - 0.04, 0.5)
        if a3 > 0:
            cc.drawLine(70, 430, F4_W - 70, 430, stroke(HAIR, 3, a3))
            text(cc, "Qanday ishlatiladi?", 70, 560 + r3 * 0.6, "serif", 104, INK, a3)
    shown(c, t, F4_IN - 0.05, None, F4_X, F4_Y, F4_W, F4_H, fn)


# ---------------------------------------------------------------- B4a + B4b: Anthropic makes Claude; who came out when
ORI_Y = 960
ANT_X, CLR_X = 1080, 2760
TL_Y = 1080
TL_X = [900, 1920, 2940]


def s_origin(c, t):
    page(c)
    g = ease_in_out((t - ANT) / 0.7)
    out = LINE_IN
    # Claude lands in the middle, then moves right to make room for Anthropic
    cx = lerp(W / 2, CLR_X, g)
    put(c, t, CL4, cx, ORI_Y, sprite_at("ic_claude", 520), 0.6, out=out)
    put(c, t, CL4 + 0.1, cx, ORI_Y + 400, lambda cc: ctext(cc, "Claude", 0, 0, "serif", 140, INK), 0.6, out=out)
    # Anthropic, the arrow, the tag
    put(c, t, ANT, ANT_X, ORI_Y, sprite_at("anthropic", 560, shadow=False), 0.6, out=out)
    put(c, t, ANT + 0.08, ANT_X, ORI_Y + 400, lambda cc: ctext(cc, "Anthropic", 0, 0, "serif", 140, INK), 0.6, out=out)
    k = ease_in_out((t - ARROW[0]) / (ARROW[1] - ARROW[0]))
    if k > 0:
        oa = 1 - smooth((t - out) / 0.45)
        x0, x1 = ANT_X + 420, CLR_X - 380
        xe = lerp(x0, x1, k)
        p = stroke(ACCENT, 16, oa)
        c.drawLine(x0, ORI_Y, xe, ORI_Y, p)
        c.drawLine(xe, ORI_Y, xe - 50, ORI_Y - 44, p)
        c.drawLine(xe, ORI_Y, xe - 50, ORI_Y + 44, p)
    put(c, t, MODEL_TAG, CLR_X, ORI_Y + 610, lambda cc: chip(cc, 0, 0, "Sunʼiy intellekt modeli", 78, INK, WHITE, "sparkles"),
        0.5, out=out)
    # the line: ChatGPT, Gemini, then Claude
    lk = ease_in_out((t - LINE_IN - 0.1) / 0.45)
    if lk > 0:
        c.drawLine(380, TL_Y, lerp(380, 3460, lk), TL_Y, stroke(HAIR, 8))
        if lk >= 1:
            c.drawLine(3460, TL_Y, 3410, TL_Y - 40, stroke(HAIR, 8))
            c.drawLine(3460, TL_Y, 3410, TL_Y + 40, stroke(HAIR, 8))
    for i, (logo, name, t0) in enumerate([("ic_chatgpt", "ChatGPT", GPT4), ("ic_gemini", "Gemini", GEM4), ("ic_claude", "Claude", CL4_SLOT)]):
        x = TL_X[i]
        sa = enter(t, LINE_IN + 0.2 + i * 0.08, 0.4)[0] * (1 - smooth((t - t0) / 0.3))
        if sa > 0:
            c.drawRRect(rrect(x - 210, TL_Y - 210, 420, 420, 100), paint(PAGE, sa))
            dashed_rrect(c, x - 210, TL_Y - 210, 420, 420, 100, MUTED, 6, sa)
        put(c, t, t0, x, TL_Y, sprite_at(logo, 420), 0.6)
        if logo == "ic_claude" and t >= t0:
            put(c, t, t0, x, TL_Y, lambda cc: logo_ring(cc, 0, 0, 420, ease_out((t - t0 - 0.2) / 0.4)), 0.6)
        put(c, t, t0 + 0.08, x, TL_Y + 370, lambda cc, name=name: ctext(cc, name, 0, 0, "serif", 120, INK), 0.6)

    def ant_chip(cc):
        w = tw("Anthropic", "uisb", 64) + 230
        h = 122
        soft_shadow(cc, -w / 2, -h / 2, w, h, h / 2, a=0.12, sigma=26, dy=10)
        cc.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), paint(WHITE))
        cc.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), stroke(HAIR, 3))
        draw_sprite(cc, "anthropic", -w / 2 + 95, 0, 76, shadow=False)
        text(cc, "Anthropic", -w / 2 + 165, 23, "uisb", 64, INK)
    put(c, t, ANT_CHIP, TL_X[2], TL_Y + 540, ant_chip, 0.5)


# ---------------------------------------------------------------- B4c: the ways (held to the end)
N_WAYS = 4                      # the user's call (2026-11-18): 4 ways on screen, though he says "uch" (3)
SL_X, SL_Y, SL_W, SL_H, SL_GAP = 1380, 1130, 500, 520, 50


def s_three(c, t):
    page(c)
    # Claude lands in the middle, then moves up beside the number
    g = ease_in_out((t - CL5_UP) / 0.6)
    put(c, t, CL5, lerp(W / 2, 760, g), lerp(1000, 560, g), sprite_at("claude", lerp(560, 230, g)), 0.6)
    # the big number (the chapter page's number: lands at 1500 px, glides left on the next word)
    if t >= THREE - 0.04:
        n = ease_in_out((t - XIL) / 0.6)
        size = lerp(1500, 1150, n)
        cx, cy = lerp(W / 2, 760, n), lerp(1180, 1200, n)
        a, rise, s = enter(t, THREE - 0.04, 0.6)
        s = lerp(0.85, 1.0, (s - 0.95) / 0.05)
        c.save()
        c.translate(cx, cy + rise)
        c.scale(s, s)
        ctext(c, str(N_WAYS), 0, size * 0.35, "serif", size, ACCENT, a)
        c.restore()
    la, lr, _ = enter(t, XIL + 0.3, 0.5)
    text(c, "Claude'ni ishlatishning", CH_TX_, 700 + lr, "uisb", 100, ACCENT, la)
    ta, tr, _ = enter(t, YOL - 0.04, 0.55)
    text(c, "xil yoʻli", CH_TX_, 930 + tr, "serif", 220, INK, ta)
    for i in range(N_WAYS):
        x = SL_X + i * (SL_W + SL_GAP)

        def fn(cc, i=i):
            cc.drawRRect(rrect(-SL_W / 2, -SL_H / 2, SL_W, SL_H, 56), paint(WHITE, 0.55))
            dashed_rrect(cc, -SL_W / 2, -SL_H / 2, SL_W, SL_H, 56, MUTED, 7)
            cc.drawCircle(-SL_W / 2 + 90, -SL_H / 2 + 90, 50, paint(INK))
            ctext(cc, str(i + 1), -SL_W / 2 + 90, -SL_H / 2 + 112, "uisb", 62, WHITE)
            ctext(cc, "?", 0, 110, "serif", 300, MUTED)
        put(c, t, SLOTS + i * 0.12, x + SL_W / 2, SL_Y + SL_H / 2, fn, 0.55)


CH_TX_ = 1380


# ---------------------------------------------------------------- frame
STRETCHES = [(B1, [(B1[0], s_roles)]),
             (B2, [(B2[0], s_models), (SHELF, s_shelf), (AG_PUSH, s_agent), (RACE, s_race)]),
             (B3, [(B3[0], s_ladder)]),
             (B4, [(B4[0], s_origin), (S3, s_three)])]


def face_overlays(c, t):
    f1_card(c, t)
    f2_card(c, t)
    f3_pill(c, t)
    f4_card(c, t)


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
    for (a, b), scenes in STRETCHES:
        if a <= t < b:
            push_scenes(c, t, scenes)
            if t < a + TIN:
                k = ease_in_out((t - a) / TIN)
                footage_window(c, src, lerp(1.0, 0.5, k), 1 - smooth((k - 0.35) / 0.65), t)
            elif t >= b - TOUT:
                k = ease_in_out((t - (b - TOUT)) / TOUT)
                footage_window(c, src, lerp(0.5, 1.0, k), smooth(k / 0.5), t)
            return
    c.drawImage(src, 0, 0)
    face_overlays(c, t)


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
        im = still(t)
        im.save(f"{SP}/prev/s_{t:.2f}.jpg", quality=90)
        sheet.paste(im.resize((tw_, th_), Image.LANCZOS), (i % cols * tw_, i // cols * th_))
    sheet.save(f"{SP}/prev/{name}.jpg", quality=90)


def full(out_path, f0=0, f_end=NFRAMES):
    """frames f0..f_end-1 (so the render can run in chunks joined with the concat demuxer)"""
    dec = subprocess.Popen(decode_cmd(("-ss", f"{f0 / FPS:.5f}") if f0 else (), ("-frames:v", str(f_end - f0))),
                           stdout=subprocess.PIPE, bufsize=W * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-threads", "4",
         "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    out = np.zeros((H, W, 4), np.uint8)
    i = f0
    while i < f_end:
        raw = dec.stdout.read(W * H * 4)
        if len(raw) < W * H * 4:
            break
        frame = np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy()
        render_frame(frame, i / FPS, out)
        enc.stdin.write(out.tobytes())
        if i % 60 == 0:
            print(f"  frame {i}/{f_end}", flush=True)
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
        full(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 0, int(sys.argv[4]) if len(sys.argv) > 4 else NFRAMES)
