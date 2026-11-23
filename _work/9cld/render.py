"""9cld (sources/Claude-Course/9cld.mp4, 44.08 s, 3840x2160 29.97 fps): the Claude course, the plans (continues 8cld's list).

The clusag look on the clusag kit (../clusag_kit/kit.py), as 1cld. The plan cards are claude.ai's own plans page (the user's
screenshot ref/claude_plans.png: line glyph, serif name, one-line pitch, "100 $", "Per month", ✓ lines), rebuilt on Claude's
cream page in Uzbek. One long B-roll (his only jump cuts are at 38.87 and 43.31), then his face with one card.

  B1  0.35-38.87  S1 plans: Free + Pro (dim), Max and Ultra land, prices roll, coin stacks 0 / 1 / 5 / 10
                  S2 claude.ai: the model picker, Fable's lock opens with Max, picked; "Keyingi dars" card collects Fable
                  S3 Claude's models: Haiku · Sonnet · Opus · Fable, Fable ringed + crowned on "eng zoʻr"
                  S4 Ultra: "5 soatlik limit yoʻq" ✓, the limit card's "5 soat" struck; the limit card flies into "Keyingi dars"
                  S5 the four plans numbered 1-4, the advice: Free first (1), then Pro (2) ✓
                  S6 claude.ai on Free: two prompts, each bites the limit, "Limit tugadi", the composer locks
  F1  38.90-end   right of the head: "Foydalanish": Free's bar barely moves (✗), Pro's fills on "anchagina" (✓)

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
SRC = f"{ROOT}/sources/Claude-Course/9cld.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 1321
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
TIN, TOUT = 0.78, 0.55          # his video shrinks into a window / opens back out of one (ending on his jump cut)
CUT1, CUT2 = 1165 / FPS, 1298 / FPS     # his jump cuts: 38.872, 43.310
B1 = (0.35, CUT1)

# "Keyingisi, bizda Max plan bor va Ultra plan bor. Max plani bu 100 dollarlik, Ultrasi esa bu 200 dollarlik."
P_MAX = 0.84                    # "Max"
P_ULTRA = 1.86                  # "Ultra"
P_100 = 3.42                    # "100"
COINS_MAX = 3.62                # "dollarlik"
P_200 = 4.78                    # "200"
COINS_ULTRA = 4.98              # "dollarlik"
# "Max planida sizga yana bitta zoʻr narsani ochadigan funksiya bu Fable modeli."
S2 = 5.50                       # push ("Max planida" 5.58)
MAX_CHIP = 5.62                 # "Max"   the Max card
CUR_IN = 5.72
CHIP_CLICK = 6.12
PICK_OPEN = 6.20                # "sizga"
FABLE_ROW = 6.62                # "bitta zoʻr narsani"
UNLOCK = 7.28                   # "ochadigan"
FABLE_CLICK = 8.20              # "Fable"
PICK_CLOSE = 8.48
FABLE_SET = 8.70                # "modeli"
# "Bu model haqida ham keyingi darsimizda koʻrib chiqamiz."
NEXT_IN = 10.60                 # "keyingi"
NEXT_FLY = (10.84, 11.30)       # "darsimizda"
NEXT_OK = 11.36                 # "koʻrib chiqamiz"
# "Fable modeli qisqa qilib aytganda eng zoʻr modellardan mutlaqo."
S3 = 12.00                      # push ("Fable" 12.22)
ZOR = 13.78                     # "eng zoʻr"
CROWN = 14.15                   # "modellardan"
OK3 = 14.68                     # "mutlaqo"
# "Ultra planining esa eng zoʻr tomoni, bunda 5 soatlik limit yoʻq."
S4 = 15.45                      # push ("Ultra" 15.63)
U_TOMON = 16.65                 # "eng zoʻr tomoni"
U_LINE = 17.23                  # "bunda"
U_GLIDE = 17.20                 # "bunda"  the Ultra card moves aside
LIM4 = 17.70                    # "5 soatlik limit"
YOQ = 18.71                     # "yoʻq"
# "Limitlar haqida ham keyingi darsimizda tushuntirib beraman."
NEXT2_IN = 20.50                # "keyingi"
NEXT2_FLY = (20.72, 21.15)      # "darsimizda"
NEXT2_OK = 21.32                # "tushuntirib beraman"
# "Xoʻp, bizda koʻrib turganingizdek toʻrt xil plan bor."
S5 = 21.85                      # push ("Xoʻp" 22.03)
TORT = 23.67                    # "toʻrt xil plan"
# "Sizga maslahatim, birinchi boʻlib Free planni ishlatib koʻring. Agar yoqsa, albatta Pro planiga oʻting."
MASLAHAT = 25.37                # "maslahatim"
FREE_1 = 25.85                  # "birinchi boʻlib"
TRY = 26.89                     # "ishlatib koʻring"
LIKE = 28.37                    # "yoqsa"
ARROW = (28.73, 29.20)          # "albatta"
PRO_2 = 29.25                   # "Pro"
PRO_OK = 29.83                  # "oʻting"
# "Toʻgʻrisini aytganda, koʻpchilik Free, yaʼni tekin planni ishlatmoqchi boʻladi, va ikkita promptda limitga urib qoʻyadi."
S6 = 30.55                      # push ("Toʻgʻrisini" 30.79)
KOP = 31.55                     # "koʻpchilik"
FREE_CHIP = 32.13               # "Free"
TEKIN = 32.61                   # "tekin"
LIM6 = 32.95                    # (before the typing) the limit card at 100 %
TYPE1 = (33.05, 33.95)          # "ishlatmoqchi boʻladi"
SEND1 = 34.25                   # "va (ikkita)"
BITE1 = 34.78                   # the first prompt's coin lands
TYPE2 = (34.50, 35.20)
SEND2 = 35.45                   # "promptda"
BITE2 = 36.15                   # "limitga"
OUT6 = 36.60                    # "urib qoʻyadi"   red "Limit tugadi"
LOCK6 = 37.76                   # "shunaqa ishlaydi"  the composer locks
PROMPT1 = "Instagram uchun post yozib ber"      # my wording
PROMPT2 = "Yana 3 ta variant ber"               # my wording
# "Tekinda sizga foydalanishga uncha qoʻyib bermaydi. Lekin siz Pro planiga oʻtsangiz, siz Claude'dan anchagina foydalana olasiz."
F1_IN = 38.90                   # "Tekinda"
F1_FREE = (39.05, 39.90)        # "foydalanishga uncha"  Free's bar creeps to a stop
F1_NO = 40.26                   # "bermaydi"
F1_PRO = 41.40                  # "Pro planiga"
F1_FILL = (42.86, 43.50)        # "anchagina"
F1_OK = 43.30                   # "foydalana olasiz"

MOVES = [(B1[0], B1[0] + TIN, 8), (B1[1] - TOUT, B1[1], 8),
         (S2, S2 + 0.6, 8), (S3, S3 + 0.6, 8), (S4, S4 + 0.6, 8), (S5, S5 + 0.6, 8), (S6, S6 + 0.6, 8),
         (NEXT_FLY[0], NEXT_FLY[1], 4), (NEXT2_FLY[0], NEXT2_FLY[1], 4), (U_GLIDE, U_GLIDE + 0.6, 6), (SEND1, BITE1, 4), (SEND2 + 0.05, BITE2, 4)]
ACTIVE_FROM = 0.0

# ---------------------------------------------------------------- the plans (claude.ai's page, in Uzbek; ref/claude_plans.png)
PLANS = [  # name, pitch (theirs, translated), price, under the price, ✓ lines, coins (price / 20 $)
    ("Free", "Claudeʼni sinab koʻring", 0, "Hamma uchun tekin", ["Har 5 soatda", "cheklangan"], 0),
    ("Pro", "Har kungi ish uchun", 20, "oyiga", ["Freeʼdan koʻproq", "foydalanish"], 1),
    ("Max", "Kun boʻyi ish uchun", 100, "oyiga", ["Fable kiritilgan"], 5),
    ("Ultra", "Eng uzun vazifalar uchun", 200, "oyiga", ["5 soatlik limit yoʻq"], 10),
]
PC_W, PC_H, PC_G = 780, 1380, 80
PC_X = [(W - (4 * PC_W + 3 * PC_G)) / 2 + i * (PC_W + PC_G) for i in range(4)]
PC_Y = 400
COIN_R, COIN_GROUND = 92, 1300

SFX = [  # (time, kind, peak dB, pan)
    (B1[0] + 0.05, "swish", -30, 0.0), (P_MAX, "pop", -30, 0.1), (P_ULTRA, "pop", -30, 0.5),
    (P_100, "tick", -32, 0.1), (P_200, "tick", -32, 0.5),
    (S2, "swish", -31, 0.0), (MAX_CHIP, "pop", -31, -0.6), (CHIP_CLICK, "click", -27, 0.2),
    (UNLOCK, "click", -27, 0.2), (FABLE_CLICK, "click", -27, 0.1), (FABLE_SET, "ding", -29, 0.2),
     (NEXT_FLY[1], "pop", -31, 0.6), (NEXT_OK, "ding", -30, 0.6),
    (S3, "swish", -31, 0.0), (ZOR, "pop", -30, 0.4), (CROWN, "thump", -28, 0.4), (OK3, "ding", -29, 0.4),
    (S4, "swish", -31, 0.0), (U_TOMON, "pop", -31, -0.6), (LIM4, "pop", -30, 0.0), (YOQ, "scratch", -32, 0.0),
    (YOQ + 0.05, "thump", -29, 0.0), (YOQ + 0.3, "ding", -30, -0.6),
     (NEXT2_FLY[1], "pop", -31, 0.6), (NEXT2_OK, "ding", -30, 0.6),
    (S5, "swish", -31, 0.0)] + [(TORT + i * 0.1, "tick", -33, -0.6 + i * 0.4) for i in range(4)] + [
    (MASLAHAT, "pop", -31, 0.6), (FREE_1, "pop", -30, -0.6), (LIKE, "pop", -31, -0.6),
     (PRO_2, "pop", -30, -0.2), (PRO_OK, "ding", -29, -0.2),
    (S6, "swish", -31, 0.0), (KOP, "pop", -31, -0.3), (FREE_CHIP, "pop", -31, 0.0), (LIM6, "pop", -31, 0.6),
    (SEND1, "click", -26, 0.1), (BITE1, "bite", -29, 0.6), (SEND2, "click", -26, 0.1), (BITE2, "bite", -29, 0.6),
    (OUT6, "thump", -28, 0.6), (LOCK6, "clunk", -30, 0.1), (B1[1] - TOUT, "swish", -31, 0.0),
    (F1_IN, "pop", -31, 0.5), (F1_PRO, "pop", -31, 0.5), (F1_OK, "ding", -29, 0.5)]


# ---------------------------------------------------------------- small pieces (1cld's)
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


def done_disc(c, cx, cy, r, k, a=1.0, rgb=GREEN, cross=False):
    """a disc with a ✓ (or ✗) that draws on as k goes 0 -> 1"""
    if k <= 0:
        return
    s = lerp(1.25, 1.0, ease_out_quart(k))
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.drawCircle(0, 0, r, paint(rgb, smooth(k * 2) * a))
    if cross:
        e = clamp(k * 1.5 - 0.3)
        d = r * 0.36
        c.drawLine(-d, -d, lerp(-d, d, e), lerp(-d, d, e), stroke(WHITE, r * 0.2, a))
        if e > 0.5:
            e2 = (e - 0.5) * 2
            c.drawLine(d, -d, lerp(d, -d, e2), lerp(-d, d, e2), stroke(WHITE, r * 0.2, a))
    else:
        tick(c, 0, 0, r, WHITE, clamp(k * 1.5 - 0.3))
    c.restore()


def logo_ring(c, cx, cy, size, k, rgb=ACCENT, a=1.0):
    if k <= 0:
        return
    m = size * 0.09
    p = skia.Path()
    p.addRRect(rrect(cx - size / 2 - m, cy - size / 2 - m, size + 2 * m, size + 2 * m, size * 0.3))
    draw_on(c, p, stroke(rgb, size * 0.03, a), k)


def sprite_at(name, size, shadow=True):
    return lambda cc: draw_sprite(cc, name, 0, 0, size, shadow=shadow)


def fit(s, kind, size, wmax):
    while tw(s, kind, size) > wmax and size > 8:
        size *= 0.96
    return size


def coin_pile(c, t, cx, ground, n, r, t0=None, stagger=0.045, dur=0.32, a=1.0):
    """n coins on y = ground; with t0 they fall in one after another (accelerating, no bounce)"""
    step = r * 0.27
    for i in range(n):
        k = 1.0 if t0 is None else clamp((t - t0 - i * stagger) / dur)
        if k <= 0:
            continue
        y_end = ground - r * 0.42 - r * 0.24 - i * step
        coin_disc(c, cx, y_end - 240 * (1 - k * k), r, a * smooth(k * 3))


def plan_glyph(c, cx, cy, s, kind, rgb=INK, a=1.0):
    """claude.ai's plan marks, redrawn: a stem with 2 / 4 / 6 buds (Free, Pro, Max); Ultra a wheel on a stem with 2"""
    sw = s * 0.035
    p = stroke(rgb, sw, a)
    top = cy - s * 0.27
    if kind == 3:
        r = s * 0.19
        c.drawCircle(cx, top, r, p)
        c.drawCircle(cx, top, r * 0.3, p)
        for j in range(8):
            th = j * math.pi / 4
            c.drawLine(cx + math.cos(th) * r * 0.3, top + math.sin(th) * r * 0.3, cx + math.cos(th) * r, top + math.sin(th) * r, p)
    else:
        r = s * 0.12
        c.drawCircle(cx, top, r, p)
        c.drawCircle(cx, top, r * 0.34, paint(rgb, a))
    c.drawLine(cx, top + r, cx, cy + s * 0.46, p)
    n = {0: 2, 1: 4, 2: 6, 3: 2}[kind]
    for j in range(n):
        side = -1 if j % 2 == 0 else 1
        y0 = cy + s * (0.02 + 0.13 * (j // 2))
        ex, ey = cx + side * s * 0.25, y0 + s * 0.09
        c.drawLine(cx, y0 - s * 0.03, ex - side * s * 0.05, ey - s * 0.02, p)
        c.drawCircle(ex, ey, s * 0.05, p)


def plan_card(c, t, i, state):
    """one plan card in local coords (PC_W x PC_H). state: price (shown value or None), coins (n, t0 or None), lines (alpha),
    lit (orange outline), num (number disc alpha, its orange), dim"""
    name, pitch, price, under, lines, _ = PLANS[i]
    lit = state.get("lit", 0.0)
    soft_shadow(c, 0, 0, PC_W, PC_H, 54, a=0.16)
    c.drawRRect(rrect(0, 0, PC_W, PC_H, 54), paint(CREAM))
    c.drawRRect(rrect(0, 0, PC_W, PC_H, 54), stroke(mix(HAIR, ACCENT, lit), lerp(3, 8, lit)))
    plan_glyph(c, 125, 150, 190, i, mix(INK, ACCENT, lit))
    text(c, name, 70, 410, "serif", 150, INK)
    text(c, pitch, 70, 500, "ui", fit(pitch, "ui", 56, PC_W - 120), GREY)
    pv = state.get("price")
    if pv is not None:
        s = f"{int(round(pv))} $"
        text(c, s, 70, 690, "xb", 120, INK)
        text(c, under, 70, 775, "ui", 52, GREY, state.get("under", 1.0))
    c.drawLine(70, 840, PC_W - 70, 840, stroke(HAIR, 3))
    la = state.get("lines", 0.0)
    lb = state.get("line_bg", 0.0)
    if lb > 0:
        c.drawRRect(rrect(40, 868, PC_W - 80, 72 * len(lines) + 40, 30), paint(PEACH, lb * la))
    if la > 0:
        ok = state.get("line_ok", 1.0)
        icon(c, "check", 100, 925, 60, mix(GREY, GREEN, ok), la, sw=2.4)
        for j, ln in enumerate(lines):
            text(c, ln, 150, 945 + j * 72, "uisb", fit(ln, "uisb", 54, PC_W - 200), INK, la)
    n, t0 = state.get("coins", (0, None))
    if i == 0:
        c.drawOval(skia.Rect.MakeXYWH(PC_W / 2 - COIN_R, COIN_GROUND - COIN_R * 0.42 - COIN_R * 0.24 - COIN_R * 0.42,
                                      2 * COIN_R, COIN_R * 0.84), stroke(MUTED, 5, 0.6 * state.get("zero", 1.0)))
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(0, 850, PC_W, PC_H))     # coins drop in from under the divider
    coin_pile(c, t, PC_W / 2, COIN_GROUND, n, COIN_R, t0, dur=0.28)
    c.restore()
    na = state.get("num", 0.0)
    if na > 0:
        k = state.get("num_lit", 0.0)
        s = lerp(1.25, 1.0, ease_out_quart(clamp(na)))
        c.save()
        c.translate(PC_W - 95, 95)
        c.scale(s, s)
        c.drawCircle(0, 0, 54, paint(mix(INK, ACCENT, k), smooth(na * 2)))
        ctext(c, str(i + 1), 0, 22, "uisb", 62, WHITE, smooth(na * 2))
        c.restore()


def draw_plan(c, t, i, x, y, state, a=1.0, dy=0.0, scale=1.0):
    if a <= 0.002:
        return
    c.save()
    c.translate(x, y + dy)
    c.scale(scale, scale)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    plan_card(c, t, i, state)
    if a < 0.999:
        c.restore()
    c.restore()


# ---------------------------------------------------------------- "Keyingi dars": the next lesson collects its topics
NX, NY, NW = 2860, 560, 840
N_ROW0, N_ROW_H = 250, 200


def next_slot(j):
    return NX + NW / 2, NY + N_ROW0 + j * N_ROW_H + 80


def topic_chip(c, cx, cy, label, kind, s=1.0, a=1.0):
    """the topic as it sits in a row: Claude's tile (Fable) or the clock (Limitlar) + the name"""
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    w = NW - 100
    c.drawRRect(rrect(-w / 2, -80, w, 160, 40), paint(CREAM_2, a))
    if kind == "fable":
        draw_sprite(c, "claude", -w / 2 + 90, 0, 84, a, shadow=False)
    else:
        icon(c, "timer", -w / 2 + 90, 0, 84, ACCENT, a, sw=2.2)
    text(c, label, -w / 2 + 170, 25, "uisb", 70, INK, a)
    c.restore()


def next_card(c, t, t_in, rows):
    """rows: [(label, kind, t_arrive, t_ok)]; slides in from the right at t_in"""
    a, rise, _ = enter(t, t_in, 0.6)
    if a <= 0.002:
        return
    slide = (1 - ease_out_quart((t - t_in) / 0.6)) * 260
    n = sum(1 for r in rows if t >= r[2])
    hk = max([ease_in_out((t - r[2] + 0.45) / 0.35) + j for j, r in enumerate(rows) if t >= r[2] - 0.45], default=0.0)
    h = N_ROW0 + N_ROW_H * max(1.0, hk) + 40
    c.save()
    c.translate(NX + slide, NY)
    c.saveLayerAlpha(None, int(255 * a))
    card(c, NW, h, fill=WHITE)
    icon(c, "book-open", 100, 120, 86, ACCENT, sw=2.2)
    text(c, "Keyingi dars", 175, 148, "uisb", 72, INK)
    if n > 0:
        s = 1 + bump(t, max(r[2] for r in rows if t >= r[2]), 0.25, 0.3)
        c.save()
        c.translate(NW - 95, 118)
        c.scale(s, s)
        c.drawCircle(0, 0, 50, paint(INK))
        ctext(c, str(n), 0, 21, "uisb", 60, WHITE)
        c.restore()
    for j, (label, kind, t_arr, t_ok) in enumerate(rows):
        if t < t_arr:
            continue
        cy = N_ROW0 + j * N_ROW_H + 80
        topic_chip(c, NW / 2, cy, label, kind, a=smooth((t - t_arr) / 0.15))
        done_disc(c, NW - 120, cy, 46, clamp((t - t_ok) / 0.3))
    c.restore()
    c.restore()


# ---------------------------------------------------------------- S1 + S5: the plans page
def s_plans(c, t):
    page(c)
    s5 = t >= S5 - 0.01
    ha = enter(t, B1[0] if not s5 else S5, 0.6)[0]
    if not s5:
        text(c, "Claude planlari", PC_X[0], 285, "serif", 140, INK, ha)
    else:
        a1 = ha * (1 - smooth((t - TORT + 0.25) / 0.2))
        text(c, "Claude planlari", PC_X[0], 285, "serif", 140, INK, a1)
        a2, r2, _ = enter(t, TORT - 0.04, 0.5)
        if a2 > 0:
            text(c, "4", PC_X[0], 285 + r2 * 0.6, "serif", 140, ACCENT, a2)
            text(c, " xil plan", PC_X[0] + tw("4", "serif", 140), 285 + r2 * 0.6, "serif", 140, INK, a2)
        put(c, t, MASLAHAT, PC_X[3] + PC_W - 300, 235, lambda cc: chip(cc, 0, 0, "Maslahat", 70, ACCENT, PEACH, "lightbulb",
                                                                          border=None, icon_rgb=ACCENT), 0.5)
    for i in range(4):
        x = PC_X[i]
        if not s5:
            st = {"price": [0, 20, None, None][i], "coins": (PLANS[i][5], None)}
            if i < 2:
                draw_plan(c, t, i, x, PC_Y, st, a=0.5)
                continue
            t0 = P_MAX if i == 2 else P_ULTRA
            tp, tcn = (P_100, COINS_MAX) if i == 2 else (P_200, COINS_ULTRA)
            sa = enter(t, B1[0], 0.5)[0] * (1 - smooth((t - t0) / 0.3))
            if sa > 0:
                c.drawRRect(rrect(x, PC_Y, PC_W, PC_H, 54), paint(PAGE, sa))
                dashed_rrect(c, x, PC_Y, PC_W, PC_H, 54, MUTED, 6, sa)
            if t >= t0:
                a, rise, s = enter(t, t0, 0.6)
                st = {"price": roll(0, PLANS[i][2], t, tp, 0.5) if t >= tp else None, "under": smooth((t - tp) / 0.3),
                      "coins": (PLANS[i][5], tcn)}
                draw_plan(c, t, i, x, PC_Y, st, a=a, dy=rise)
        else:
            dim = 0.6 * smooth((t - MASLAHAT) / 0.4) if i >= 2 else 0.0
            lit = smooth((t - FREE_1) / 0.35) if i == 0 else (smooth((t - PRO_2) / 0.35) if i == 1 else 0.0)
            if i == 0:
                lit *= 1 - 0.5 * smooth((t - PRO_2) / 0.35)
            st = {"price": PLANS[i][2], "coins": (PLANS[i][5], None), "lines": 1.0, "lit": lit,
                  "num": clamp((t - TORT - i * 0.1) / 0.3), "num_lit": lit, "zero": 1 - smooth((t - TRY) / 0.3)}
            dy = -50 * lit
            draw_plan(c, t, i, x, PC_Y, st, a=1 - dim, dy=dy)
            if i == 0:
                put(c, t, TRY, x + PC_W / 2, PC_Y + dy + 1215, lambda cc: chip(cc, 0, 0, "Ishlatib koʻring", 60, WHITE, ACCENT,
                                                                               "message-circle", border=None, icon_rgb=WHITE), 0.45)
                k = clamp((t - LIKE) / 0.35)
                if k > 0:
                    c.save()
                    c.translate(x + PC_W - 120, PC_Y + dy + 360)
                    sc = lerp(0.6, 1.0, ease_out_quart(k))
                    c.scale(sc, sc)
                    c.drawCircle(0, 0, 78, paint(PEACH, smooth(k * 2)))
                    icon(c, "thumbs-up", 0, -4, 92, ACCENT, smooth(k * 2), sw=2.2)
                    c.restore()
            if i == 1:
                badge(c, x + PC_W - 110, PC_Y + dy + 650, 66, t, PRO_OK)
    if s5:     # Free -> Pro: an orange arrow under the cards on "albatta"
        k = ease_in_out((t - ARROW[0]) / (ARROW[1] - ARROW[0]))
        if k > 0:
            fx, px = PC_X[0] + PC_W / 2, PC_X[1] + PC_W / 2
            y0 = PC_Y + PC_H + 50
            p = skia.Path()
            p.moveTo(fx, y0)
            p.quadTo((fx + px) / 2, y0 + 260, px - 30, y0 + 20)
            draw_on(c, p, stroke(ACCENT, 16), k)
            if k > 0.9:
                ha_ = smooth((k - 0.9) / 0.1)
                hx, hy = px - 30, y0 + 20
                c.drawLine(hx, hy, hx - 70, hy + 22, stroke(ACCENT, 16, ha_))
                c.drawLine(hx, hy, hx - 22, hy + 72, stroke(ACCENT, 16, ha_))


# ---------------------------------------------------------------- the claude.ai column, drawn 1.22x with its centre at x 1690
ZOOM, ZX = 1.22, 1690.0


def to_screen(x, y):
    return ZX + (x - CX) * ZOOM, 1080 + (y - 1080) * ZOOM


def zoom_in(c):
    c.save()
    c.translate(ZX, 1080)
    c.scale(ZOOM, ZOOM)
    c.translate(-CX, -1080)


COMP_Y, COMP_H = 1580, 250


def composer2(c, t, chip_label, typed=None, caret=False, press=1.0, lock=0.0, chip_ok=0.0):
    """kit.composer with the model chip's name (and a chevron) as a parameter; lock greys it out with a lock on Send"""
    x, y, w, h = COL_X, COMP_Y, COL_W, COMP_H
    soft_shadow(c, x, y, w, h, 48, a=0.10, sigma=40, dy=18)
    c.drawRRect(rrect(x, y, w, h, 48), paint(mix(WHITE, CREAM_2, lock)))
    c.drawRRect(rrect(x, y, w, h, 48), stroke(HAIR, 3))
    if typed:
        text(c, typed, x + 70, y + 120, "ui", 80, INK)
        if caret and int(t * 2.4) % 2 == 0:
            c.drawRect(skia.Rect.MakeXYWH(x + 70 + tw(typed, "ui", 80) + 8, y + 120 - 80 * 0.78, 7, 80 * 0.98), paint(ACCENT))
    else:
        text(c, "Claudeʼga yozing", x + 70, y + 120, "ui", 80, mix((172, 168, 160), MUTED, lock))
    by = y + h - 76
    cw = tw(chip_label, "uisb", 46) + 120
    cx0 = x + w - cw - 190
    c.drawRRect(rrect(cx0, by - 40, cw, 80, 26), paint(mix(CREAM_2, PEACH, chip_ok)))
    text(c, chip_label, cx0 + 35, by + 16, "uisb", 46, INK)
    icon(c, "chevron-down", cx0 + cw - 42, by, 40, GREY, sw=2.2)
    if lock < 1:
        send_button(c, x + w - 96, by, press, 1 - lock)
    if lock > 0:
        c.drawRRect(rrect(x + w - 152, by - 56, 112, 112, 28), paint(BAR_GREY, lock))
        icon(c, "lock", x + w - 96, by, 60, WHITE, lock, sw=2.4)
    return cx0, by, cw


def chip_geom(label):
    cw = tw(label, "uisb", 46) + 120
    return COL_X + COL_W - cw - 190, COMP_Y + COMP_H - 76, cw


# ---------------------------------------------------------------- S2: the model picker, Fable unlocked by Max
MENU_W, ROW_H = 1240, 215
MENU_ROWS = ["Fable", "Opus", "Sonnet", "Haiku"]


def lock_mark(c, cx, cy, s, k, rgb):
    """a padlock; k 0 -> 1 lifts and swings its shackle open"""
    bw, bh = s * 0.78, s * 0.6
    c.drawRRect(rrect(cx - bw / 2, cy - bh * 0.15, bw, bh, s * 0.12), paint(rgb))
    c.save()
    lx = cx - s * 0.24
    c.translate(lx, cy - bh * 0.15)
    c.translate(0, -s * 0.16 * ease_out(k))
    c.rotate(-28 * ease_in_out(clamp((k - 0.3) / 0.7)))
    p = skia.Path()
    p.moveTo(0, 0)
    p.lineTo(0, -s * 0.2)
    p.arcTo(skia.Rect.MakeXYWH(0, -s * 0.44, s * 0.48, s * 0.48), 180, 180, False)
    p.lineTo(s * 0.48, 0)
    c.drawPath(p, stroke(rgb, s * 0.11))
    c.restore()


def picker(c, t):
    if t < PICK_OPEN:
        return
    k = ease_out_quart((t - PICK_OPEN) / 0.45)
    ca = 1 - smooth((t - PICK_CLOSE) / 0.3)
    a = smooth((t - PICK_OPEN) / 0.25) * ca
    if a <= 0.002:
        return
    cx0, by, cw = chip_geom("Opus")
    xr = cx0 + cw
    mh = len(MENU_ROWS) * ROW_H + 50
    x, y = xr - MENU_W, COMP_Y - 30 - mh
    c.save()
    c.translate(xr, COMP_Y - 30)
    c.scale(1, lerp(0.85, 1.0, k))
    c.translate(-xr, -(COMP_Y - 30))
    c.saveLayerAlpha(None, int(255 * a))
    soft_shadow(c, x, y, MENU_W, mh, 44, a=0.16, sigma=40, dy=18)
    c.drawRRect(rrect(x, y, MENU_W, mh, 44), paint(WHITE))
    c.drawRRect(rrect(x, y, MENU_W, mh, 44), stroke(HAIR, 3))
    picked = t >= FABLE_CLICK
    for j, name in enumerate(MENU_ROWS):
        ry = y + 25 + j * ROW_H
        fable = j == 0
        un = clamp((t - UNLOCK) / 0.5) if fable else 1.0
        lit = (smooth((t - FABLE_ROW) / 0.3) * (1 - 0.6 * smooth((t - UNLOCK - 0.4) / 0.4)) if fable else 0.0)
        if fable and picked:
            lit = 1.0
        if lit > 0:
            c.drawRRect(rrect(x + 20, ry, MENU_W - 40, ROW_H - 10, 34), paint(PEACH, lit))
        ra = lerp(0.42, 1.0, smooth(un)) if fable else 1.0
        draw_sprite(c, "claude", x + 115, ry + ROW_H / 2 - 5, 100, ra, shadow=False)
        text(c, name, x + 205, ry + ROW_H / 2 + 26, "uisb", 86, INK, ra)
        if fable:
            lock_mark(c, x + MENU_W - 120, ry + ROW_H / 2, 90, un, mix(MUTED, ACCENT, smooth(un)))
            ta = enter(t, UNLOCK + 0.08, 0.4)[0]
            if ta > 0:
                pill(c, x + 205 + tw(name, "uisb", 86) + 45 + (tw("Max", "uisb", 58) + 80) / 2, ry + ROW_H / 2 - 4, "Max",
                     "uisb", 58, ACCENT, PEACH, pad=40, a=ta, border=ACCENT)
        cur = (j == 1 and not picked) or (fable and picked)
        if cur and not fable:
            icon(c, "check", x + MENU_W - 120, ry + ROW_H / 2, 72, ACCENT, sw=2.6)
        if fable and picked:
            icon(c, "check", x + MENU_W - 260, ry + ROW_H / 2, 72, ACCENT, smooth((t - FABLE_CLICK) / 0.2), sw=2.6)
    c.restore()
    c.restore()
    return x, y


def cursor_pos(t):
    """local (zoomed) coords: in from the lower right, onto the chip, up to Fable, then away"""
    cx0, by, cw = chip_geom("Opus")
    chip_p = (cx0 + cw * 0.45, by + 10)
    mh = len(MENU_ROWS) * ROW_H + 50
    fab_p = (cx0 + cw - MENU_W + 470, COMP_Y - 30 - mh + 25 + ROW_H / 2 + 10)
    start = (COL_X + COL_W + 120, 1980)
    away = (COL_X + COL_W - 300, 1150)
    tab = [(CUR_IN, start), (CHIP_CLICK - 0.02, chip_p), (7.70, chip_p), (FABLE_CLICK - 0.02, fab_p), (8.75, fab_p), (9.40, away)]
    if t <= tab[0][0]:
        return tab[0][1]
    for (t0, p0), (t1, p1) in zip(tab, tab[1:]):
        if t < t1:
            e = ease_in_out((t - t0) / (t1 - t0))
            return lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e)
    return tab[-1][1]


MX_X, MX_Y, MX_S = 235, 390, 0.85


def s_pick(c, t):
    draw_page_base(c)
    # the Max plan card, left: lights on "ochadigan", its "Fable kiritilgan" line ticks when Fable is picked
    a, rise, _ = enter(t, MAX_CHIP, 0.6)
    st = {"price": 100, "coins": (5, None), "lit": smooth((t - UNLOCK) / 0.35), "lines": enter(t, FABLE_SET, 0.4)[0],
          "line_bg": smooth((t - FABLE_SET) / 0.3), "line_ok": smooth((t - FABLE_SET - 0.2) / 0.3)}
    draw_plan(c, t, 2, MX_X, MX_Y, st, a=a, dy=rise, scale=MX_S)
    zoom_in(c)
    label = "Fable" if t >= FABLE_SET else "Opus"
    press = 1 - 0.1 * bump(t, CHIP_CLICK, 1, 0.18)
    composer2(c, t, label, chip_ok=smooth((t - FABLE_SET) / 0.3) * (1 - smooth((t - FABLE_SET - 1.2) / 0.6)))
    if FABLE_SET <= t:
        cx0, by, cw = chip_geom("Fable")
        badge(c, cx0 + cw + 10, by - 50, 34, t, FABLE_SET)
    picker(c, t)
    ca = smooth((t - CUR_IN) / 0.25) * (1 - smooth((t - 9.2) / 0.3))
    x, y = cursor_pos(t)
    press = 1 - 0.12 * (bump(t, CHIP_CLICK, 1, 0.16) + bump(t, FABLE_CLICK, 1, 0.16))
    draw_cursor(c, x, y, 7.0, ca, press)
    c.restore()
    # the next lesson collects Fable
    next_card(c, t, NEXT_IN, [("Fable", "fable", NEXT_FLY[1], NEXT_OK)])
    k = (t - NEXT_FLY[0]) / (NEXT_FLY[1] - NEXT_FLY[0])
    if 0 < k < 1:
        cx0, by, cw = chip_geom("Fable")
        p0 = to_screen(cx0 + cw / 2, by)
        slide = (1 - ease_out_quart((t - NEXT_IN) / 0.6)) * 260
        p1 = (next_slot(0)[0] + slide, next_slot(0)[1])
        e = ease_in_out(k)
        px, py = lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e) - math.sin(math.pi * e) * 220
        topic_chip(c, px, py, "Fable", "fable", s=lerp(0.55, 1.0, e))


# ---------------------------------------------------------------- S3: Claude's own models, Fable on top
SHELF = [("Haiku", 12.10), ("Sonnet", 12.16), ("Opus", 12.22), ("Fable", 12.28)]
SH_S, SH_Y = 440, 1120
SH_X = [W / 2 + (i - 1.5) * 720 for i in range(4)]


def s_models(c, t):
    page(c)
    put(c, t, S3 + 0.1, W / 2, 420, lambda cc: ctext(cc, "Claude modellari", 0, 0, "serif", 170, INK), 0.6)
    sa = enter(t, S3 + 0.1, 0.6)[0]
    c.drawRRect(rrect(560, SH_Y + SH_S / 2 + 40, W - 1120, 26, 13), paint(CREAM_2, sa))
    zor = ease_in_out((t - ZOR) / 0.45)
    for j, (label, t0) in enumerate(SHELF):
        hero = label == "Fable"
        y = SH_Y - (70 * zor if hero else 0)
        s = 1 + (0.1 * zor if hero else 0) + bump(t, CROWN, 0.05, 0.3) * hero
        dim = 0.0 if hero else 0.35 * zor

        def fn(cc, label=label, hero=hero, s=s, dim=dim):
            cc.scale(s, s)
            if dim > 0:
                cc.saveLayerAlpha(None, int(255 * (1 - dim)))
            draw_sprite(cc, "ic_claude", 0, 0, SH_S)
            if hero:
                logo_ring(cc, 0, 0, SH_S, zor)
            ctext(cc, label, 0, SH_S / 2 + 190 + (70 * zor if hero else 0) / s, "serif", 120, mix(INK, ACCENT, zor) if hero else INK)
            if dim > 0:
                cc.restore()
        put(c, t, t0, SH_X[j], y, fn, 0.6)
    k = clamp((t - CROWN) / 0.26)
    if k > 0:
        c.save()
        c.translate(SH_X[3], SH_Y - 70 - SH_S / 2 - 170)
        c.rotate(lerp(-14, 0, ease_out_quart(k)))
        sc = lerp(1.6, 1.0, ease_out_quart(k))
        c.scale(sc, sc)
        c.saveLayerAlpha(None, int(255 * smooth(k * 2)))
        icon(c, "crown", 0, 0, 230, ACCENT, sw=2.0)
        c.restore()
        c.restore()
    if t >= OK3:
        badge(c, SH_X[3] + SH_S * 0.6, SH_Y - 70 - SH_S * 0.55, 74, t, OK3)


# ---------------------------------------------------------------- S4: Ultra has no 5-hour limit
U_X, U_Y, U_S = 200, 300, 1.12
L4_S = 1.25
L4_CX, L4_CY = 1965, 1000
STRIKE = 0.22


def s_ultra(c, t):
    page(c)
    a, rise, _ = enter(t, S4 + 0.1, 0.6)
    lit = smooth((t - U_TOMON) / 0.35)
    st = {"price": 200, "coins": (10, None), "lines": enter(t, U_LINE, 0.4)[0], "line_ok": smooth((t - YOQ - 0.25) / 0.3),
          "lit": lit, "line_bg": smooth((t - U_LINE) / 0.3)}
    ux = lerp((W - PC_W * U_S) / 2, U_X, ease_in_out((t - U_GLIDE) / 0.6))    # centred, then aside for the limit card
    draw_plan(c, t, 3, ux, U_Y, st, a=a, dy=rise, scale=U_S)
    if t >= YOQ + 0.25:
        badge(c, ux + PC_W * U_S - 100, U_Y + 100, 62, t, YOQ + 0.25)
    # the limit card: lands on "5 soatlik limit", its "5 soat" struck on "yoʻq", dims; then flies into the next lesson
    fly = (t - NEXT2_FLY[0]) / (NEXT2_FLY[1] - NEXT2_FLY[0])
    if t >= LIM4 and fly < 1:
        la, lr, ls = enter(t, LIM4, 0.6)
        dim = 0.4 * smooth((t - YOQ - 0.2) / 0.4)
        cx, cy, sc = L4_CX, L4_CY + lr, ls * L4_S
        if fly > 0:
            e = ease_in_out(fly)
            tx, ty = next_slot(1)
            cx, cy = lerp(cx, tx, e), lerp(cy, ty, e) - math.sin(math.pi * e) * 200
            sc = lerp(L4_S, 0.16, e)
            la *= 1 - smooth((fly - 0.55) / 0.45)
        c.save()
        c.translate(cx, cy)
        c.scale(sc, sc)
        c.translate(-LIM_W / 2, -LIM_H / 2)
        c.saveLayerAlpha(None, int(255 * la * (1 - dim)))
        draw_limit(c, t, [(0, 100)])
        c.restore()
        k = clamp((t - YOQ) / STRIKE)
        if k > 0:
            pw = tw("5 soat", "uisb", 56) + 150
            x0 = LIM_W - 56 - pw - 30
            c.drawLine(x0, 108, x0 + (pw + 60) * ease_out(k), 88, stroke(RED, 14, la))
        c.restore()
    next_card(c, t, NEXT2_IN, [("Fable", "fable", -1, -1), ("Limitlar", "limit", NEXT2_FLY[1], NEXT2_OK)])


# ---------------------------------------------------------------- S6: the Free plan runs out in two prompts
LIM6_X, LIM6_Y, LIM6_S = 2745, 290, 0.86
B6 = bite_table(LIM6, 100, [BITE1, BITE2], [50, 0])
BUB1_Y, BUB2_Y = 470, 900


def lim6_meter_end(t):
    p = keys(t, B6) / 100
    return LIM6_X + (56 + (LIM_W - 112) * p) * LIM6_S, LIM6_Y + 271 * LIM6_S


def bubble(c, t, msg, y, t0):
    a, rise, _ = enter(t, t0, 0.45)
    if a <= 0:
        return
    bw = tw(msg, "ui", 76) + 110
    c.drawRRect(rrect(COL_X + COL_W - bw, y + rise, bw, 150, 44), paint(CREAM_2, a))
    text(c, msg, COL_X + COL_W - bw + 55, y + 100 + rise, "ui", 76, INK, a)


def reply_skel(c, t, y, t0, widths):
    a = smooth((t - t0) / 0.3)
    if a <= 0:
        return
    draw_sprite(c, "claude", COL_X + 40, y + 20, 76, a, shadow=False)
    for i, lw in enumerate(widths):
        k = ease_out((t - t0 - 0.1 - i * 0.12) / 0.4)
        if k > 0:
            c.drawRRect(rrect(COL_X + 130, y + i * 70, (COL_W - 160) * lw * k, 38, 19), paint(SKEL, a))


def s_free(c, t):
    draw_page_base(c)
    zoom_in(c)
    # "Koʻpchilik" -> "Free · tekin"
    put(c, t, KOP, CX - 420, 345, lambda cc: chip(cc, 0, 0, "Koʻpchilik", 70, INK, WHITE, "users"), 0.5)
    ak = ease_in_out((t - FREE_CHIP + 0.1) / 0.35)
    if ak > 0:
        c.drawLine(CX - 70, 345, lerp(CX - 70, CX + 50, ak), 345, stroke(ACCENT, 10))
        if ak >= 1:
            c.drawLine(CX + 50, 345, CX + 22, 319, stroke(ACCENT, 10))
            c.drawLine(CX + 50, 345, CX + 22, 371, stroke(ACCENT, 10))

    def free_chip(cc):
        ta = smooth((t - TEKIN) / 0.3)
        s1, s2 = "Free", " · tekin"
        w = tw(s1, "uisb", 70) + tw(s2, "uisb", 70) * ta + 98
        h = 133
        soft_shadow(cc, 0, -h / 2, w, h, h / 2, a=0.12, sigma=28, dy=10)
        cc.drawRRect(rrect(0, -h / 2, w, h, h / 2), paint(PEACH))
        text(cc, s1, 49, 25, "uisb", 70, ACCENT)
        text(cc, s2, 49 + tw(s1, "uisb", 70), 25, "uisb", 70, GREY, ta)
    put(c, t, FREE_CHIP, CX + 90, 345, free_chip, 0.5)
    # the two prompts and Claude's replies
    sent1, sent2 = t >= SEND1, t >= SEND2
    if not sent1:
        typed = typed_at(PROMPT1, t, *TYPE1) if t >= TYPE1[0] else None
    elif not sent2:
        typed = typed_at(PROMPT2, t, *TYPE2) if t >= TYPE2[0] else None
    else:
        typed = None
    press = 1 - 0.12 * (bump(t, SEND1, 1, 0.18) + bump(t, SEND2, 1, 0.18))
    lock = smooth((t - LOCK6) / 0.35)
    composer2(c, t, "Sonnet", typed, caret=typed is not None, press=press, lock=lock)
    if lock > 0:
        put(c, t, LOCK6, CX, COMP_Y - 90, lambda cc: chip(cc, 0, 0, "Limit tugadi", 60, WHITE, RED, "lock", border=None,
                                                           icon_rgb=WHITE), 0.45)
    if sent1:
        bubble(c, t, PROMPT1, BUB1_Y, SEND1)
        reply_skel(c, t, BUB1_Y + 230, SEND1 + 0.45, [0.92, 0.7, 0.5])
    if sent2:
        bubble(c, t, PROMPT2, BUB2_Y, SEND2)
        reply_skel(c, t, BUB2_Y + 230, SEND2 + 0.45, [0.8])
    c.restore()
    # the limit card, top right: each prompt pays a coin into it and it takes a bite
    a, rise, _ = enter(t, LIM6, 0.6)
    if a > 0:
        c.save()
        c.translate(LIM6_X, LIM6_Y + rise)
        c.scale(LIM6_S, LIM6_S)
        c.saveLayerAlpha(None, int(255 * a))
        draw_limit(c, t, B6, bites=[BITE1, BITE2], red_at=BITE2, tag=(OUT6, "out"))
        c.restore()
        c.restore()
        # the prompt counter
        n = (1 if t >= SEND1 else 0) + (1 if t >= SEND2 else 0)
        if n > 0:
            s = f"{n} ta prompt"
            sc = 1 + bump(t, SEND2 if n == 2 else SEND1, 0.12, 0.3)
            cxp = LIM6_X + LIM_W * LIM6_S / 2
            c.save()
            c.translate(cxp, LIM6_Y + LIM_H * LIM6_S + 150)
            c.scale(sc, sc)
            chip(c, 0, 0, s, 66, INK, WHITE, "message-circle", a=enter(t, SEND1, 0.4)[0])
            c.restore()
    for t_send, t_bite, by in ((SEND1, BITE1, BUB1_Y), (SEND2 + 0.05, BITE2, BUB2_Y)):
        k = (t - t_send) / (t_bite - t_send)
        if 0 < k < 1:
            p0 = to_screen(COL_X + COL_W - 200, by + 75)
            coin_fly(c, p0, lim6_meter_end(t_bite - 0.01), k, 64, arc=320)


# ---------------------------------------------------------------- F1: Free vs Pro, right of the head
F1_X, F1_Y, F1_W, F1_H = 2560, 400, 1160, 640
BAR_X, BAR_W, BAR_H = 400, 560, 64


def f1_card(c, t):
    if t < F1_IN:
        return

    def fn(cc):
        card(cc, F1_W, F1_H)
        draw_sprite(cc, "claude", 125, 130, 120, shadow=False)
        text(cc, "Foydalanish", 215, 152, "uisb", 62, GREY)
        for j, (name, t_in, fill, f0, f1, rgb, ok_at, cross) in enumerate([
                ("Free", F1_IN + 0.1, 0.16, *F1_FREE, MUTED, F1_NO, True),
                ("Pro", F1_PRO, 0.92, *F1_FILL, ACCENT, F1_OK, False)]):
            ra, rr, _ = enter(t, t_in, 0.5)
            if ra <= 0:
                continue
            y = 330 + j * 190 + rr * 0.6
            cc.saveLayerAlpha(None, int(255 * ra))
            text(cc, name, 70, y + 40, "serif", 120, INK)
            cc.drawRRect(rrect(BAR_X, y - BAR_H / 2, BAR_W, BAR_H, BAR_H / 2), paint(CREAM_2))
            p = fill * ease_out((t - f0) / (f1 - f0))
            if p > 0:
                cc.drawRRect(rrect(BAR_X, y - BAR_H / 2, max(BAR_H, BAR_W * p), BAR_H, BAR_H / 2), paint(rgb))
            cc.restore()
            done_disc(cc, F1_W - 100, y, 50, clamp((t - ok_at) / 0.3), rgb=RED if cross else GREEN, cross=cross)
    shown(c, t, F1_IN - 0.04, None, F1_X, F1_Y, F1_W, F1_H, fn)


# ---------------------------------------------------------------- frame
STRETCHES = [(B1, [(B1[0], s_plans), (S2, s_pick), (S3, s_models), (S4, s_ultra), (S5, s_plans), (S6, s_free)])]


def face_overlays(c, t):
    f1_card(c, t)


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
            page(c)     # kit.push_scenes leaves the strip behind both sliding scenes undrawn (stale or black pixels)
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
    if t < B1[0] or (B1[1] <= t < F1_IN - 0.04):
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
