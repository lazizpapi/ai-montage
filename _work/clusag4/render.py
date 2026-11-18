"""clusag4 (sources/claude-usage/clusag4.mp4, 161.66 s, 3840x2160 29.97 fps). Part 4 of 5: lifehack 7, "toʻgʻri modelni tanlash".

Look A from clusag1 (kit.py): Claude's paper, ink and orange, soft entrances, his video shrinking into a window. After the
user's feedback on part 1 it's mostly B-roll: every lifehack opens on its own chapter page (the number big, then the title,
then the idea in motion), and the ideas play out as pages in the coins-and-counter vibe. Scenario: motion_scenario.md.

Pages: the chapter (a simple task sent to Opus/Fable bursts coins), the models table (Haiku, Sonnet, Opus 5.5, Fable unlock
plan by plan; speed and brains as meters, price as coins), the effort page (a Low → Max slider, Claude's thinking block, a
timer and the coins it burns), and the jadval he promises (task → model → effort → tokens). Face cards: the model/effort
picker that turns into the empty jadval, Sonnet's "Tavsiya", the four model chips.

Word times: transcript.txt (whisper corrected by hand in make_text.py, then align_mms.py).

usage: render.py sheet NAME t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4 [f0 f1]
"""
import sys

from kit import *

SRC = f"{ROOT}/sources/claude-usage/clusag4.mp4"
NFRAMES = 4845
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
# chapter 7: "Yettinchi lifehack, toʻgʻri modelni tanlash. … oddiy ishlarni ham Opus yoki Fable … koʻp tokenini sarflashiga"
CH_NUM = 0.12          # "Yettinchi"
CH_LABEL = 0.44        # "lifehack"
CH_TITLE = 1.00        # "toʻgʻri modelni tanlash"
CH_TASK = 4.52         # "oddiy ishlarni"   a simple task card
CH_OPUS = 5.76         # "Opus"
CH_FABLE = 6.52        # "Fable"
CH_ARROW = 7.38        # "qoʻyib"           the task goes to them
CH_COINS = (9.96, 11.10)   # "koʻp tokenini sarflashiga"  coins burst into the counter
CH_RED = 11.88         # "toʻgʻri kelib qoladi"     the counter turns red

# face: "qaysi modelni qanaqa effort … bilmaydi. Keling … oddiy bitta jadval orqali … tushuntirib beraman"
PK_IN = 13.00          # "Chunki"
PK_MODEL = 14.48       # "qaysi modelni"
PK_EFFORT = 15.84      # "effort"
PK_TABLE = 19.76       # "jadval"           the picker grows into an empty table
PK_H = [(20.94, 1), (22.08, 2), (23.44, 0)]   # "qaysi modelni", "qaysi kuchi", "qanday sharoitlarda" -> Model, Effort, Vazifa
PK_OUT = 24.85

# the models table: "bepul … ikkita model … Haiku … Sonnet … arzon … tez … aqlliroq … sekinroq"
FREE = 27.60           # "bepul"
SLOTS = 29.80          # "ikkita"
HAIKU = 31.44
SONNET = 32.70
H_ARZON = 34.27        # "arzon"
H_TEZ = 35.80          # "tez"
H_AQL = 38.27          # "Haiku modelidan"
S_AQL = 39.33          # "aqlliroq"
S_SEKIN = 41.19        # "sal sekinroq"

# face: "Haikudan koʻra ancha aqlliroq … Sonnetdan koʻproq foydalanishingiz kerak"
SV_IN = 42.30
SV_DIM = 43.79         # "aqlliroq"   Haiku dims
SV_STAMP = 46.53       # "koʻproq"    ★ Tavsiya on Sonnet
SV_OUT = 47.45

# the table again: "$20 … yangi model … Opus … Opus 5.5 … top … aqlliroq … sekin … Max yoki Ultra … Fable … eng kuchli … zoʻr … qimmat … sekin"
PRO = 50.01            # "dollarlik"
OPUS = 55.29
OPUS55 = 61.33         # "besh besh"
TOP = 63.83            # "top"
O_AQL = 67.59          # "aqlliroq"
O_SEKIN = 69.67        # "sekin"
MAXU = 71.43           # "Max yoki Ultra"
FABLE = 75.03
F_KUCHLI = 77.19       # "eng kuchli"
F_ZOR = 83.19          # "juda ham zoʻr"
F_QIMMAT = 85.61       # "qimmat"
F_SEKIN = 87.93        # "sekin"

# face: "bizda uch xil model bor. Va endi ularning effort ham bor"
CHIPS_IN = 89.25       # "bizda"
EFF_WORD = 91.77       # "effort"

# the effort page: "Effort degani … kuchi … besh xil … Low … Sonnet … harakat qilmasdan … bajaradi. … Opus … High yoki Max … koʻp vaqtini sarflab …"
EF_TITLE = 92.59       # "Effort degani"
EF_KUCH = 95.11        # "kuchi"
EF_FIVE = 96.93        # "besh xil"
EF_LOW = 98.19         # "Low"
EF_SONNET = 101.75     # "Sonnet"
EF_PANEL = 103.41      # "Sonnet modeli"
EF_RUN1 = (104.69, 106.40)   # "oʻzini harakat qilmasdan"
EF_DONE1 = 107.03      # "bajaradi"
EF_OPUS = 108.43       # "Opus"
EF_HIGH = 109.67       # "High"
EF_MAX = 110.56        # "Maxga"
EF_THINK = (112.95, 119.60)  # "koʻp vaqtini sarflab … koʻp oʻylaydi"
EF_DEEP = 114.66       # "mavzuning ichiga"
EF_KOP = 119.34        # "koʻp oʻylaydi"

# the jadval: drift in on the cut at 120.19
DRIFT = 120.19
R1 = 121.70            # "berayotgan vazifangiz"
R1_ODDIY = 123.34      # "oddiy"
R1_ICONS = [(123.80, "file-text", "dokument"), (126.62, "palette", "rang"), (127.32, "layout-template", "shakl")]
R1_SONNET = 129.56
R1_HIGH = 130.50
R1_TAVSIYA = 132.32    # "maslahat beraman"
R1_KAM = 134.74        # "kam sarflaydi"
R1_TEZ = 136.48        # "tez"
R2_QIYIN = 138.02      # "qiyinroq"
R2_ICONS = [(139.84, "clipboard-list", "plan"), (140.82, "building-2", "arxitektura")]
R2_FABLE = 142.96
R2_OPUS = 143.68
R2_EXTRA = 145.12
R2_HIGH = 147.04
R2_ZOR = 149.30        # "zoʻr tushadi"
R2_OYLASH = 151.72     # "koʻproq oʻylashga"
R3_ORTA = 154.70       # "oʻrtacha"
R3_OPUS = 156.68       # "Opus besh besh"
R3_MED = 157.96        # "Medium"
R3_90 = 159.22         # "toʻqson foiz"
R3_OK = 160.98         # "bajara oladi"

TK = [(0.0, 12.85), (25.45, 42.10), (47.95, 88.80), (92.45, END + 1)]
TINS = [0.45, 0.78, 0.78, 0.78]
TOUT = 0.55

MOVES = [(a, a + tin, 8) for (a, b), tin in zip(TK, TINS)] + [(b - TOUT, b, 8) for a, b in TK[:3]] + [
    (CH_LABEL, CH_LABEL + 0.6, 6), (DRIFT, DRIFT + 0.8, 8), (EF_LOW, EF_LOW + 0.4, 4), (EF_HIGH, EF_HIGH + 0.45, 4),
    (EF_MAX, EF_MAX + 0.45, 4), (PK_TABLE, PK_TABLE + 0.6, 4)]
ACTIVE_FROM = 0.0

SFX = [  # (time, kind, peak dB, pan)
    (CH_NUM, "thump", -28, 0.0), (CH_LABEL, "swish", -32, -0.3), (CH_TITLE, "pop", -30, 0.2), (CH_TASK, "pop", -30, -0.2),
    (CH_OPUS, "pop", -30, 0.3), (CH_FABLE, "pop", -30, 0.3), (CH_ARROW, "swish", -32, 0.1)] + [
    (CH_COINS[0] + i * 0.08, "tick", -33, 0.45) for i in range(12)] + [
    (CH_RED, "thump", -29, 0.45), (TK[0][1] - TOUT, "swish", -30, 0.0), (PK_IN, "swish", -31, 0.45), (PK_MODEL, "pop", -30, 0.45),
    (PK_EFFORT, "pop", -30, 0.45), (PK_TABLE, "swish", -31, 0.45)] + [(t0, "tick", -31, 0.45) for t0, _ in PK_H] + [
    (TK[1][0], "swish", -29, 0.0), (FREE, "pop", -30, -0.3), (HAIKU, "pop", -29, -0.3), (SONNET, "pop", -29, -0.1),
    (H_ARZON, "tick", -30, -0.3), (H_TEZ, "tick", -30, -0.3), (S_AQL, "tick", -30, -0.1), (S_SEKIN, "tick", -31, -0.1),
    (TK[1][1] - TOUT, "swish", -30, 0.0), (SV_IN, "swish", -31, 0.45), (SV_STAMP, "thump", -28, 0.45),
    (TK[2][0], "swish", -29, 0.0), (PRO + 0.48, "click", -29, 0.2), (OPUS, "pop", -29, 0.2), (OPUS55, "tick", -31, 0.2),
    (TOP, "ding", -29, 0.2), (O_AQL, "tick", -30, 0.2), (O_SEKIN, "tick", -31, 0.2), (MAXU + 0.66, "click", -29, 0.5),
    (FABLE, "pop", -29, 0.5), (F_KUCHLI, "tick", -30, 0.5), (F_ZOR, "ding", -29, 0.5)] + [
    (F_QIMMAT + i * 0.1, "tick", -32, 0.5) for i in range(5)] + [
    (F_SEKIN, "tick", -31, 0.5), (TK[2][1] - TOUT, "swish", -30, 0.0)] + [(CHIPS_IN + i * 0.15, "tick", -31, 0.0) for i in range(4)] + [
    (EFF_WORD, "pop", -29, 0.0), (TK[3][0], "swish", -29, 0.0), (EF_TITLE, "pop", -30, -0.4)] + [
    (EF_FIVE + i * 0.14, "tick", -32, -0.4 + i * 0.2) for i in range(5)] + [
    (EF_LOW, "click", -28, -0.4), (EF_SONNET, "pop", -30, 0.5), (EF_PANEL, "swish", -32, -0.2), (EF_DONE1, "ding", -29, -0.2),
    (EF_OPUS, "pop", -30, 0.5), (EF_HIGH, "click", -28, 0.0), (EF_MAX, "click", -28, 0.4)] + [
    (EF_THINK[0] + i * 0.55, "tick", -34, 0.4) for i in range(12)] + [
    (EF_KOP, "thump", -29, 0.0), (DRIFT, "swish", -29, 0.0), (R1, "swish", -32, 0.0), (R1_ODDIY, "pop", -30, -0.4)] + [
    (t0, "tick", -31, -0.4) for t0, _, _ in R1_ICONS] + [
    (R1_SONNET, "pop", -29, 0.0), (R1_HIGH, "pop", -29, 0.2), (R1_TAVSIYA, "thump", -28, 0.0), (R1_KAM, "tick", -30, 0.4),
    (R1_TEZ, "ding", -30, 0.4), (R2_QIYIN, "pop", -30, -0.4)] + [(t0, "tick", -31, -0.4) for t0, _, _ in R2_ICONS] + [
    (R2_FABLE, "pop", -29, 0.0), (R2_OPUS, "pop", -30, 0.0), (R2_EXTRA, "pop", -29, 0.2), (R2_HIGH, "pop", -30, 0.2),
    (R2_ZOR, "ding", -29, 0.0)] + [(R2_OYLASH + i * 0.08, "tick", -33, 0.4) for i in range(5)] + [
    (R3_ORTA, "pop", -30, -0.4), (R3_OPUS, "pop", -29, 0.0), (R3_MED, "pop", -29, 0.2), (R3_90, "ding", -28, -0.3), (R3_OK, "ding", -28, 0.0)]

# ---------------------------------------------------------------- the models and efforts
MODELS = ["Haiku", "Sonnet", "Opus", "Fable"]
TINT = {"Haiku": (213, 227, 240), "Sonnet": (216, 230, 208), "Opus": (248, 220, 205), "Fable": (245, 234, 196)}
EFFORTS = ["Low", "Medium", "High", "Extra", "Max"]
GOLD = (196, 150, 52)


def model_chip(c, cx, cy, name, size=96, a=1.0, label=None):
    """a model as a pill in its tint: Claude's spark + the name in the serif; -> width"""
    s = label or name
    w = tw(s, "serif", size) + size * 2.3
    h = size * 1.9
    if a <= 0.002:
        return w
    soft_shadow(c, cx - w / 2, cy - h / 2, w, h, h / 2, a=0.12 * a, sigma=26, dy=10)
    c.drawRRect(rrect(cx - w / 2, cy - h / 2, w, h, h / 2), paint(TINT[name], a))
    c.drawRRect(rrect(cx - w / 2, cy - h / 2, w, h, h / 2), stroke(HAIR, 3, a))
    draw_sprite(c, "claude", cx - w / 2 + size * 0.95, cy, size * 0.8, a=a, shadow=False)
    text(c, s, cx - w / 2 + size * 1.6, cy + size * 0.34, "serif", size, INK, a)
    return w


def effort_chip(c, cx, cy, level, size=80, a=1.0, label=None):
    """an effort as a pill: five little bars filled to its level, then the name"""
    s = label or EFFORTS[level]
    w = tw(s, "uisb", size) + size * 3.4
    h = size * 1.9
    if a <= 0.002:
        return w
    soft_shadow(c, cx - w / 2, cy - h / 2, w, h, h / 2, a=0.10 * a, sigma=24, dy=10)
    c.drawRRect(rrect(cx - w / 2, cy - h / 2, w, h, h / 2), paint(WHITE, a))
    c.drawRRect(rrect(cx - w / 2, cy - h / 2, w, h, h / 2), stroke(HAIR, 3, a))
    bx = cx - w / 2 + size * 0.6
    for i in range(5):
        bh = size * (0.3 + 0.13 * i)
        c.drawRRect(rrect(bx + i * size * 0.3, cy + size * 0.42 - bh, size * 0.2, bh, size * 0.06), paint(ACCENT if i <= level else BAR_GREY, a))
    text(c, s, bx + size * 1.75, cy + size * 0.36, "uisb", size, INK, a)
    return w


def tok_pill(c, xr, y, n, a=1.0, size=96, rgb=INK):
    """the token counter, right-aligned at xr, in a colour"""
    s = f"{fmt(n)} token"
    pw = tw(s, "uisb", size) + size * 3.1
    hh = size * 2
    x = xr - pw
    if a <= 0.002:
        return pw
    soft_shadow(c, x, y, pw, hh, hh / 2, a=0.12 * a, sigma=30, dy=12)
    c.drawRRect(rrect(x, y, pw, hh, hh / 2), paint(WHITE, a))
    c.drawRRect(rrect(x, y, pw, hh, hh / 2), stroke(mix(HAIR, rgb, 0.0 if rgb == INK else 0.8), 3 if rgb == INK else 6, a))
    if a > 0.99:
        coin(c, x + size * 1.32, y + hh / 2, size * 0.48, ACCENT if rgb == INK else rgb)
    text(c, s, x + size * 2.2, y + hh / 2 + size * 0.36, "uisb", size, rgb, a)
    return pw


def fly_coin(c, t, t0, dur, p0, p1, r0, r1=None, lift=220):
    """one coin on an arc from p0 to p1; -> True once it has landed"""
    f = (t - t0) / dur
    if f >= 1:
        return True
    if f > 0:
        e = ease_in_out(f)
        coin(c, lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e) - math.sin(math.pi * e) * lift, lerp(r0, r1 or r0, e))
    return False


def bolt(c, cx, cy, s, rgb, a=1.0):
    """a lightning bolt in a white disc (Inter has no ⚡)"""
    c.drawCircle(cx, cy, s, paint(WHITE, a))
    p = skia.Path()
    for i, (px, py) in enumerate(((0.12, -0.62), (-0.34, 0.08), (-0.02, 0.08), (-0.12, 0.62), (0.34, -0.08), (0.02, -0.08))):
        (p.moveTo if i == 0 else p.lineTo)(cx + px * s, cy + py * s)
    p.close()
    c.drawPath(p, paint(rgb, a))


def lock_icon(c, cx, cy, s, rgb, a=1.0, open_k=0.0):
    c.drawRRect(rrect(cx - s * 0.42, cy - s * 0.05, s * 0.84, s * 0.62, s * 0.12), paint(rgb, a))
    p = skia.Path()
    lift = s * 0.22 * open_k
    p.moveTo(cx - s * 0.26, cy - s * 0.05 - lift)
    p.lineTo(cx - s * 0.26, cy - s * 0.24 - lift)
    p.arcTo(skia.Rect.MakeLTRB(cx - s * 0.26, cy - s * 0.52 - lift, cx + s * 0.26, cy + 0.0 - lift), 180, 180, False)
    p.lineTo(cx + s * 0.26, cy - s * 0.05 - lift * (1 - open_k) - (s * 0.12 if open_k > 0.5 else 0))
    c.drawPath(p, stroke(rgb, s * 0.11, a))


def stamp(c, cx, cy, t, t0, label="★ TAVSIYA", size=80, rot=-8):
    """a rubber stamp settling onto a card (soft: no overshoot)"""
    k = clamp((t - t0) / 0.28)
    if k <= 0:
        return
    s = lerp(1.45, 1.0, ease_out_quart(k))
    w = tw(label, "bold", size) + size * 1.2
    h = size * 1.9
    c.save()
    c.translate(cx, cy)
    c.rotate(rot)
    c.scale(s, s)
    c.saveLayerAlpha(None, int(255 * smooth(k * 2)))
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, size * 0.3), paint(WHITE, 0.85))
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, size * 0.3), stroke(ACCENT, size * 0.1))
    ctext(c, label, 0, size * 0.36, "bold", size, ACCENT)
    c.restore()
    c.restore()


def meter(c, x, y, fill, total=5, bw=96, bh=84, gap=20, rgb=ACCENT, a=1.0):
    """flat segmented meter; fill is fractional (blocks fill one after another)"""
    for i in range(total):
        c.drawRRect(rrect(x + i * (bw + gap), y, bw, bh, 18), paint(CREAM_2, a))
        f = clamp(fill - i)
        if f > 0:
            c.drawRRect(rrect(x + i * (bw + gap), y + bh * (1 - f), bw, bh * f, 18), paint(rgb, a))


def page_heading(c, t, t0, s, x=260, y=330, size=150, rgb=INK):
    a, rise, _ = enter(t, t0, 0.6)
    text(c, s, x, y + rise, "serif", size, rgb, a)


# ---------------------------------------------------------------- chapter 7
def anim_overkill(c, t, x, y, w, h):
    """a simple task goes to Opus and Fable, and the tokens pour out of them into the counter"""
    # the task card
    tw_, th_ = 1000, 330
    tx, ty = x, y + 230
    a, rise, _ = enter(t, CH_TASK, 0.6)
    if a > 0:
        c.save()
        c.translate(0, rise)
        soft_shadow(c, tx, ty, tw_, th_, 50, a=0.12 * a, sigma=30, dy=12)
        c.drawRRect(rrect(tx, ty, tw_, th_, 50), paint(WHITE, a))
        c.drawRRect(rrect(tx, ty, tw_, th_, 50), stroke(HAIR, 3, a))
        icon(c, "palette", tx + 150, ty + th_ / 2, 140, ACCENT, a, sw=1.8)
        text(c, "Oddiy ish", tx + 280, ty + 150, "uisb", 110, INK, a)
        text(c, "rangini oʻzgartirish", tx + 280, ty + 240, "ui", 70, GREY, a)
        c.restore()
    # Opus and Fable
    mx = x + 1640
    for name, t0, cy in (("Opus", CH_OPUS, y + 150), ("Fable", CH_FABLE, y + 600)):
        a, rise, s = enter(t, t0, 0.6)
        c.save()
        c.translate(mx, cy + rise)
        c.scale(s, s)
        model_chip(c, 0, 0, name, 140, a)
        c.restore()
    # the arrow
    k = ease_in_out((t - CH_ARROW) / 0.4)
    if k > 0:
        x0, x1 = tx + tw_ + 50, mx - 400
        yy = ty + th_ / 2
        c.drawLine(x0, yy, lerp(x0, x1, k), yy, stroke(MUTED, 9))
        if k >= 1:
            c.drawLine(x1 - 40, yy - 40, x1, yy, stroke(MUTED, 9))
            c.drawLine(x1 - 40, yy + 40, x1, yy, stroke(MUTED, 9))
    # the coins pour out into the counter, which turns red
    cpw = tw("48 000 token", "uisb", 110) + 110 * 3.1
    cxr, cy_ = tx + cpw, y + 650           # under the task card: the coins fly across to it
    landed = 0
    for i in range(14):
        t0 = CH_COINS[0] + i * 0.08
        src = (mx + 330, (y + 150) if i % 2 == 0 else (y + 600))
        if fly_coin(c, t, t0, 0.55, src, (cxr - cpw + 110 * 1.32, cy_ + 110), 60, 52, 300):
            landed += 1
    if t >= CH_COINS[0] - 0.3:
        red = smooth((t - CH_RED) / 0.25)
        n = 48000 * ease_out(clamp((t - CH_COINS[0] - 0.4) / (CH_COINS[1] - CH_COINS[0] + 0.2)))
        sc = 1 + bump(t, CH_RED, 0.08, 0.3)
        c.save()
        c.translate(cxr, cy_)
        c.scale(sc, sc)
        tok_pill(c, 0, 0, n, enter(t, CH_COINS[0] - 0.3, 0.4)[0], 110, mix(INK, RED, red))
        c.restore()


def page_ch7(c, t):
    draw_chapter_page(c, t, 7, TK[0][0], CH_NUM, CH_LABEL, [("Toʻgʻri modelni tanlash", CH_TITLE)], anim_overkill)


# ---------------------------------------------------------------- the models table
MCOL_X, MCOL_W, MCOL_G = 900, 660, 44
M_HEAD_Y, M_HEAD_H = 560, 280
M_BAND_Y = 900
M_ROWS = {"Tezlik": 1120, "Aql": 1400, "Narx": 1680}
PLAN = {0: ("Bepul", FREE), 1: ("Bepul", FREE), 2: ("$20 / oy", PRO), 3: ("Max · Ultra", MAXU)}
M_IN = [HAIKU, SONNET, OPUS, FABLE]
M_ACTIVE = [(HAIKU, 36.9), (37.09, 41.9), (OPUS, 70.0), (FABLE, 88.8)]
M_TEZ = [(H_TEZ, 5), (S_SEKIN, 4), (O_SEKIN, 2), (F_SEKIN, 1)]
M_AQL = [(H_AQL, 2), (S_AQL, 3), (O_AQL, 4), (F_KUCHLI, 5)]
M_NARX = [(H_ARZON, 1), (S_SEKIN + 0.25, 2), (O_AQL - 0.4, 3), (F_QIMMAT, 5)]


def col_x(i):
    return MCOL_X + i * (MCOL_W + MCOL_G)


def page_models(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))
    page_heading(c, t, TK[1][0] + 0.3, "Claude modellari", 260, 380, 170)
    # row labels
    for name, ry in M_ROWS.items():
        a = enter(t, TK[1][0] + 0.45, 0.6)[0]
        text(c, name, 260, ry + 76, "uisb", 84, GREY, a)
    text(c, "Plan", 260, M_BAND_Y + 84, "uisb", 84, GREY, enter(t, TK[1][0] + 0.45, 0.6)[0])
    for i, name in enumerate(MODELS):
        x = col_x(i)
        # the active column gets a peach wash
        act = smooth((t - M_ACTIVE[i][0]) / 0.3) * (1 - smooth((t - M_ACTIVE[i][1]) / 0.3))
        if act > 0:
            c.drawRRect(rrect(x - 24, M_HEAD_Y - 30, MCOL_W + 48, 1330, 40), paint(PEACH, 0.75 * act))
        # the plan band: free covers the first two columns; $20 and Max · Ultra unlock theirs
        label, t_band = PLAN[i]
        ba, br, _ = enter(t, t_band - 0.1, 0.5)
        if i != 1 and ba > 0:
            bw = MCOL_W * 2 + MCOL_G if i == 0 else MCOL_W
            fill = (226, 238, 220) if i == 0 else (PEACH if i == 2 else (245, 234, 196))
            c.drawRRect(rrect(x, M_BAND_Y + br, bw, 120, 60), paint(fill, ba))
            ctext(c, label, x + bw / 2, M_BAND_Y + 84 + br, "uisb", 72, INK, ba)
        # the header: a dashed slot (locked for Opus and Fable until their plan), then the model
        slot_a = enter(t, SLOTS if i < 2 else TK[1][0] + 0.6, 0.5)[0]
        g = ease_out_quart((t - M_IN[i]) / 0.5)
        if g < 1 and slot_a > 0:
            p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=6, Color=col(MUTED, slot_a * (1 - g)),
                           PathEffect=skia.DashPathEffect.Make([30, 20], 0))
            c.drawRRect(rrect(x, M_HEAD_Y, MCOL_W, M_HEAD_H, 50), p)
            if i >= 2:
                op = ease_in_out((t - PLAN[i][1] - 0.4) / 0.35)
                lock_icon(c, x + MCOL_W / 2, M_HEAD_Y + M_HEAD_H / 2 + 10, 110, MUTED, slot_a * (1 - g) * (1 - smooth((op - 0.6) / 0.4)), op)
        if g > 0:
            c.save()
            c.translate(x + MCOL_W / 2, M_HEAD_Y + M_HEAD_H / 2 + (1 - g) * 50)
            s = lerp(0.95, 1.0, g)
            c.scale(s, s)
            soft_shadow(c, -MCOL_W / 2, -M_HEAD_H / 2, MCOL_W, M_HEAD_H, 50, a=0.14 * g)
            c.drawRRect(rrect(-MCOL_W / 2, -M_HEAD_H / 2, MCOL_W, M_HEAD_H, 50), paint(TINT[name], g))
            c.drawRRect(rrect(-MCOL_W / 2, -M_HEAD_H / 2, MCOL_W, M_HEAD_H, 50), stroke(HAIR, 3, g))
            draw_sprite(c, "claude", 0, -60, 100, a=g, shadow=False)
            lbl = name
            if name == "Opus" and t >= OPUS55:
                lbl = "Opus 5.5"
            ctext(c, lbl, 0, 95, "serif", 116, INK, g)
            c.restore()
        # Opus: "top" with a crown
        if name == "Opus" and t >= TOP:
            a, rise, _ = enter(t, TOP, 0.5)
            w_ = tw("Top", "bold", 70) + 200
            yy = M_HEAD_Y - 150 + rise
            c.drawRRect(rrect(x + MCOL_W / 2 - w_ / 2, yy, w_, 116, 58), paint(INK, a))
            icon(c, "crown", x + MCOL_W / 2 - w_ / 2 + 74, yy + 56, 68, (255, 214, 120), a, sw=2.2)
            text(c, "Top", x + MCOL_W / 2 - w_ / 2 + 128, yy + 82, "bold", 70, WHITE, a)
        # the meters and the coins
        ta = enter(t, TK[1][0] + 0.6, 0.6)[0]
        mx = x + (MCOL_W - (5 * 104 + 4 * 20)) / 2
        t0, v = M_TEZ[i]
        meter(c, mx, M_ROWS["Tezlik"], v * ease_out_quart((t - t0) / 0.6), bw=104, bh=100, a=ta)
        t0, v = M_AQL[i]
        av = v * ease_out_quart((t - t0) / 0.6)
        meter(c, mx, M_ROWS["Aql"], av, bw=104, bh=100, a=ta)
        if name == "Fable" and t >= F_ZOR:     # "hamma qolgan modellardan zoʻr": it overflows
            k = ease_out_quart((t - F_ZOR) / 0.5)
            px = mx + 5 * 124 + 4
            c.drawRRect(rrect(px, M_ROWS["Aql"] + 10, 76 * k, 80, 20), paint(ACCENT, k))
            ctext(c, "+", px + 38, M_ROWS["Aql"] + 72, "bold", 76, WHITE, k)
        t0, v = M_NARX[i]
        for j in range(v):
            cxj = mx + 52 + j * 124
            if fly_coin(c, t, t0 + j * 0.1, 0.45, (cxj, M_ROWS["Narx"] - 300), (cxj, M_ROWS["Narx"] + 50), 54, 54, 0):
                coin(c, cxj, M_ROWS["Narx"] + 50, 54)


# ---------------------------------------------------------------- the effort page
EF_TRACK = (480, 3360, 900)          # x0, x1, y
EF_PANEL_X, EF_PANEL_Y, EF_PANEL_W = 420, 1180, 2300
THINK_LINES = [0.92, 0.78, 0.86, 0.64, 0.9, 0.72, 0.83, 0.58]
LINE_PITCH = 82


def effort_pos(t):
    return keys(t, [(EF_LOW, 0), (EF_HIGH, 0), (EF_HIGH + 0.45, 2), (EF_MAX, 2), (EF_MAX + 0.45, 4)])


def page_effort(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))
    a, rise, _ = enter(t, EF_TITLE, 0.6)
    text(c, "Effort", 420, 470 + rise, "serif", 230, INK, a)
    a2, rise2, _ = enter(t, EF_KUCH, 0.6)
    text(c, "= kuch", 420 + tw("Effort", "serif", 230) + 60, 470 + rise2, "serif", 230, MUTED, a2)
    # the model, top right: Sonnet, then Opus
    for name, t_in, t_out in (("Sonnet", EF_SONNET, EF_OPUS), ("Opus", EF_OPUS, None)):
        a, rise, s = enter(t, t_in, 0.5)
        if t_out is not None:
            a *= 1 - smooth((t - t_out) / 0.3)
        if a > 0.002:
            c.save()
            c.translate(W - 420 - 380, 390 + rise)
            c.scale(s, s)
            model_chip(c, 0, 0, name, 124, a, "Opus 5.5" if name == "Opus" else None)
            c.restore()
    # the slider: five stops, the knob, the track filled up to it
    x0, x1, ty = EF_TRACK
    ta = enter(t, EF_FIVE - 0.4, 0.5)[0]
    c.drawRRect(rrect(x0, ty - 22, x1 - x0, 44, 22), paint(CREAM_2, ta))
    pos = effort_pos(t)
    if t >= EF_LOW:
        c.drawRRect(rrect(x0, ty - 22, max(44, (x1 - x0) * pos / 4), 44, 22), paint(ACCENT))
    for i, e in enumerate(EFFORTS):
        sx = lerp(x0, x1, i / 4)
        a, rise, _ = enter(t, EF_FIVE + i * 0.14, 0.45)
        on = t >= EF_LOW and pos >= i - 0.01
        c.drawCircle(sx, ty, 30, paint(ACCENT if on else WHITE, a))
        c.drawCircle(sx, ty, 30, stroke(ACCENT if on else HAIR, 5, a))
        ctext(c, e, sx, ty + 150 + rise, "uisb", 84, INK if abs(pos - i) < 0.5 and t >= EF_LOW else GREY, a)
    if t >= EF_LOW:
        ka, _, ks = enter(t, EF_LOW, 0.4)
        kx = lerp(x0, x1, pos / 4)
        pulse = bump(t, EF_LOW, 0.15, 0.3) + bump(t, EF_HIGH + 0.4, 0.12, 0.3) + bump(t, EF_MAX + 0.4, 0.12, 0.3)
        soft_shadow(c, kx - 70, ty - 70, 140, 140, 70, a=0.25 * ka, sigma=20, dy=10)
        c.drawCircle(kx, ty, 70 * (1 + pulse) * ks, paint(WHITE, ka))
        c.drawCircle(kx, ty, 70 * (1 + pulse) * ks, stroke(ACCENT, 14, ka))
    # Claude's thinking block: a short run (Sonnet, Low), then a long one (Opus, Max)
    if t >= EF_PANEL:
        a, rise, _ = enter(t, EF_PANEL, 0.6)
        run2 = t >= EF_OPUS
        reset = smooth((t - EF_OPUS) / 0.3) * (1 - smooth((t - EF_OPUS - 0.3) / 0.3)) if run2 else 0.0
        if not run2:
            n_lines = 1 if t >= EF_RUN1[0] + 0.4 else 0
            secs = 2 * smooth((t - EF_RUN1[0]) / (EF_RUN1[1] - EF_RUN1[0]))
            done = t >= EF_RUN1[1]
            tokens = 320 * smooth((t - EF_RUN1[0]) / (EF_RUN1[1] - EF_RUN1[0]))
        else:
            n_lines = int(clamp((t - EF_DEEP) / (EF_KOP - EF_DEEP)) * len(THINK_LINES) + (1 if t >= EF_DEEP else 0))
            n_lines = min(n_lines, len(THINK_LINES))
            secs = 48 * clamp((t - EF_THINK[0]) / (EF_THINK[1] - EF_THINK[0]))
            done = t >= EF_KOP
            tokens = 18400 * smooth((t - EF_THINK[0]) / (EF_THINK[1] - EF_THINK[0]))
        ph = 240 + LINE_PITCH * n_lines + (40 if n_lines else 0)
        c.save()
        c.translate(0, rise)
        c.saveLayerAlpha(None, int(255 * a * (1 - 0.6 * reset)))
        x, y, w = EF_PANEL_X, EF_PANEL_Y, EF_PANEL_W
        soft_shadow(c, x, y, w, ph, 44, a=0.10, sigma=34, dy=14)
        c.drawRRect(rrect(x, y, w, ph, 44), paint(WHITE))
        c.drawRRect(rrect(x, y, w, ph, 44), stroke(HAIR, 3))
        draw_sprite(c, "claude", x + 110, y + 120, 92, shadow=False)
        if run2 and t < EF_THINK[0]:
            head = "Thinking…"
        else:
            head = f"Thought for {int(secs + 0.5)}s" if done else f"Thinking… {int(secs)}s"
        text(c, head, x + 200, y + 150, "uisb", 96, INK if done else GREY)
        for j in range(n_lines):
            la = smooth((t - (EF_RUN1[0] + 0.4 if not run2 else EF_DEEP + j * (EF_KOP - EF_DEEP) / len(THINK_LINES))) / 0.3)
            c.drawRRect(rrect(x + 200, y + 240 + j * LINE_PITCH, (w - 300) * THINK_LINES[j], 42, 21), paint(SKEL, la))
        if not run2:
            badge(c, x + w - 110, y + 110, 62, t, EF_DONE1)
        c.restore()
        c.restore()
        # its tokens, as coins into the counter on the right
        cxr, cy_ = W - 300, EF_PANEL_Y + 30
        c.save()
        c.translate(cxr, cy_)
        sc = 1 + bump(t, EF_KOP, 0.08, 0.3)
        c.scale(sc, sc)
        pw = tok_pill(c, 0, 0, tokens, a, 104)
        c.restore()
        land = (cxr - pw + 104 * 1.32, cy_ + 104)
        starts = [EF_RUN1[0] + 0.3, EF_RUN1[0] + 0.9] if not run2 else [EF_THINK[0] + i * 0.28 for i in range(24)]
        for t0 in starts:
            fly_coin(c, t, t0, 0.55, (x + w - 120, y + ph / 2), land, 50, 44, 200)


# ---------------------------------------------------------------- the jadval
JX0, JX1 = 260, 3580
J_COLS = {"Vazifa": 330, "Model": 1900, "Effort": 2760, "Token": 3330}
J_ROW_Y, J_ROW_H, J_ROW_G = 430, 470, 50


def row_card(c, t, r, t_in, ring=0.0):
    y = J_ROW_Y + r * (J_ROW_H + J_ROW_G)
    a, rise, _ = enter(t, t_in, 0.6)
    if a <= 0.002:
        return y, 0.0
    soft_shadow(c, JX0, y + rise, JX1 - JX0, J_ROW_H, 50, a=0.10 * a, sigma=34, dy=14)
    c.drawRRect(rrect(JX0, y + rise, JX1 - JX0, J_ROW_H, 50), paint(WHITE, a))
    c.drawRRect(rrect(JX0, y + rise, JX1 - JX0, J_ROW_H, 50), stroke(HAIR, 3, a))
    if ring > 0:
        c.drawRRect(rrect(JX0 - 14, y - 14, JX1 - JX0 + 28, J_ROW_H + 28, 60), stroke(ACCENT, 10, ring))
    return y + rise, a


def popped_at(c, t, t0, cx, cy, fn):
    a, rise, s = enter(t, t0, 0.5)
    if a <= 0.002:
        return
    c.save()
    c.translate(cx, cy + rise)
    c.scale(s, s)
    fn(c, a)
    c.restore()


def task_icons(c, t, x, y, items):
    for j, (t0, name, cap) in enumerate(items):
        a, rise, _ = enter(t, t0, 0.45)
        ix = x + 80 + j * 300
        icon(c, name, ix, y + rise, 120, ACCENT, a, sw=1.8)
        ctext(c, cap, ix, y + 140 + rise, "ui", 54, GREY, a)


def coins_row(c, t, x, y, n, t0, r=40, gap=92):
    for j in range(n):
        if fly_coin(c, t, t0 + j * 0.08, 0.45, (x + j * gap, y - 260), (x + j * gap, y), r, r, 0):
            coin(c, x + j * gap, y, r)


def page_jadval(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))
    ha = enter(t, DRIFT + 0.2, 0.6)[0]
    for name, x in J_COLS.items():
        if name == "Vazifa":
            text(c, name, x, 340, "uisb", 74, GREY, ha)
        else:
            ctext(c, name, x, 340, "uisb", 74, GREY, ha)
    c.drawLine(JX0, 380, JX1, 380, stroke(HAIR, 4, ha))
    mxc, exc, txc = J_COLS["Model"], J_COLS["Effort"], J_COLS["Token"]
    # row 1: the simple jobs -> Sonnet, High, few tokens, fast
    y, a = row_card(c, t, 0, R1)
    if a > 0:
        la, lr, _ = enter(t, R1_ODDIY, 0.5)
        text(c, "Oddiy", 330, y + 170 + lr, "serif", 140, INK, la)
        task_icons(c, t, 330, y + 300, R1_ICONS)
        popped_at(c, t, R1_SONNET, mxc, y + J_ROW_H / 2, lambda cc, a_: model_chip(cc, 0, 0, "Sonnet", 96, a_))
        popped_at(c, t, R1_HIGH, exc, y + J_ROW_H / 2, lambda cc, a_: effort_chip(cc, 0, 0, 2, 82, a_))
        coins_row(c, t, txc - 40, y + 190, 1, R1_KAM, 46)
        if t >= R1_KAM:
            ta, tr, _ = enter(t, R1_KAM, 0.4)
            text(c, "kam", txc + 30, y + 214 + tr, "uisb", 76, GREY, ta)
        if t >= R1_TEZ:
            ta, tr, _ = enter(t, R1_TEZ, 0.4)
            pw_ = pill(c, txc + 24, y + 340 + tr, "tez", "uisb", 66, WHITE, GREEN, pad=46, a=ta)
            bolt(c, txc + 24 - pw_ / 2 - 6, y + 340 + tr, 46, GREEN, ta)
        stamp(c, mxc + 10, y + 70, t, R1_TAVSIYA, size=62, rot=-6)
    # row 2: the hard jobs -> Fable or Opus, Extra or High, many tokens
    y, a = row_card(c, t, 1, R2_QIYIN - 0.2)
    if a > 0:
        la, lr, _ = enter(t, R2_QIYIN, 0.5)
        text(c, "Qiyin", 330, y + 170 + lr, "serif", 140, INK, la)
        task_icons(c, t, 330, y + 300, R2_ICONS)
        popped_at(c, t, R2_FABLE, mxc, y + 140, lambda cc, a_: model_chip(cc, 0, 0, "Fable", 84, a_))
        popped_at(c, t, R2_OPUS, mxc, y + 330, lambda cc, a_: model_chip(cc, 0, 0, "Opus", 84, a_))
        popped_at(c, t, R2_EXTRA, exc, y + 140, lambda cc, a_: effort_chip(cc, 0, 0, 3, 74, a_))
        popped_at(c, t, R2_HIGH, exc, y + 330, lambda cc, a_: effort_chip(cc, 0, 0, 2, 74, a_))
        coins_row(c, t, txc - 150, y + 190, 4, R2_OYLASH, 40, 90)
        if t >= R2_OYLASH + 0.4:
            ta, tr, _ = enter(t, R2_OYLASH + 0.4, 0.4)
            ctext(c, "koʻp", txc + 10, y + 330 + tr, "uisb", 76, GREY, ta)
        badge(c, JX1 - 70, y + 70, 48, t, R2_ZOR)
    # row 3: the everyday 90 % -> Opus 5.5, Medium
    ring = smooth((t - R3_90) / 0.35)
    y, a = row_card(c, t, 2, R3_ORTA - 0.2, ring)
    if a > 0:
        la, lr, _ = enter(t, R3_ORTA, 0.5)
        text(c, "Oʻrtacha", 330, y + 170 + lr, "serif", 140, INK, la)
        if t >= R3_90:
            na, nr, ns = enter(t, R3_90, 0.5)
            text(c, "90 %", 330, y + 380 + nr, "serif", 190, ACCENT, na)
            text(c, "tasklar", 330 + tw("90 %", "serif", 190) + 40, y + 380 + nr, "ui", 74, GREY, na)
        popped_at(c, t, R3_OPUS, mxc, y + J_ROW_H / 2, lambda cc, a_: model_chip(cc, 0, 0, "Opus", 96, a_, "Opus 5.5"))
        popped_at(c, t, R3_MED, exc, y + J_ROW_H / 2, lambda cc, a_: effort_chip(cc, 0, 0, 1, 82, a_))
        coins_row(c, t, txc - 60, y + 230, 2, R3_MED + 0.3, 42)
        badge(c, JX1 - 70, y + 70, 48, t, R3_OK)


def page_tk3(c, t):
    """the effort page, then on the cut at 120.19 it drifts left and the jadval comes in from the right"""
    if t < DRIFT:
        page_effort(c, t)
        return
    k = ease_in_out((t - DRIFT) / 0.8)
    if k >= 1:
        page_jadval(c, t)
        return
    page_jadval(c, t)
    c.save()
    c.saveLayerAlpha(None, int(255 * (1 - smooth(k * 1.4))))
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))
    c.translate(-700 * k, 0)
    page_effort(c, t)
    c.restore()
    c.restore()


def page_tk2(c, t):
    page_models(c, t)


PAGES = [page_ch7, page_models, page_tk2, page_tk3]


# ---------------------------------------------------------------- on his face
def draw_picker(c, t):
    """right: Claude's two dropdowns, each with a "?"; on "jadval" the card grows into the empty table"""
    grow = ease_in_out((t - PK_TABLE) / 0.6)
    w, h = RGT_W, lerp(470, 1180, grow)

    def fn(cc):
        card(cc, w, h)
        card_head(cc, "Claude")
        # the two dropdowns: side by side first, then they dock into the table header
        for j, (lbl, t0, hx) in enumerate((("Model", PK_MODEL, 520), ("Effort", PK_EFFORT, 870))):
            a, rise, s = enter(t, t0, 0.5)
            if a <= 0.002:
                continue
            x0, y0 = 70 + j * 540, 260
            x = lerp(x0, hx - 150, grow)
            y = lerp(y0, 300, grow) + rise
            pw = lerp(480, 300, grow)
            hl = max([smooth((t - th) / 0.25) * (1 - smooth((t - th - 1.1) / 0.3)) for th, col_ in PK_H if col_ == j + 1] + [0.0])
            cc.drawRRect(rrect(x, y, pw, 130, 40), paint(mix(CREAM_2, PEACH, hl), a))
            if hl > 0:
                cc.drawRRect(rrect(x, y, pw, 130, 40), stroke(ACCENT, 6, hl * a))
            text(cc, lbl, x + 40, y + 88, "uisb", 66, INK, a)
            if grow < 1:   # the chevron and the wobbling "?"
                ga = a * (1 - grow)
                cx_ = x + pw - 120
                cc.drawLine(cx_ - 16, y + 56, cx_, y + 74, stroke(GREY, 7, ga))
                cc.drawLine(cx_ + 16, y + 56, cx_, y + 74, stroke(GREY, 7, ga))
                wob = math.sin((t - t0) * 7) * 10 * (1 - smooth((t - t0 - 1.6) / 0.4))
                cc.save()
                cc.translate(x + pw - 30, y - 10)
                cc.rotate(wob)
                cc.drawCircle(0, 0, 52, paint(ACCENT, ga))
                ctext(cc, "?", 0, 26, "bold", 74, WHITE, ga)
                cc.restore()
        if grow > 0:
            # the table: a "Vazifa" header and three empty rows filling in as skeletons
            ga = smooth(grow * 1.5)
            hl = smooth((t - PK_H[2][0]) / 0.25) * (1 - smooth((t - PK_H[2][0] - 1.1) / 0.3))
            a, rise, _ = enter(t, PK_H[2][0], 0.5)
            cc.drawRRect(rrect(70, 300 + rise, 300, 130, 40), paint(mix(CREAM_2, PEACH, hl), a))
            if hl > 0:
                cc.drawRRect(rrect(70, 300 + rise, 300, 130, 40), stroke(ACCENT, 6, hl * a))
            text(cc, "Vazifa", 110, 388 + rise, "uisb", 66, INK, a)
            for r in range(3):
                ry = 490 + r * 200
                k = enter(t, PK_TABLE + 0.4 + r * 0.25, 0.5)[0] * ga
                p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5, Color=col(MUTED, k),
                               PathEffect=skia.DashPathEffect.Make([24, 16], 0))
                cc.drawRRect(rrect(70, ry, w - 140, 160, 36), p)
                for cx_, ww in ((110, 220), (520, 260), (870, 200)):
                    cc.drawRRect(rrect(cx_, ry + 62, ww, 36, 18), paint(SKEL, k))
    shown(c, t, PK_IN, PK_OUT, RGT_X, 300, RGT_W, 1180, fn)


def draw_sonnet_card(c, t):
    def fn(cc):
        w, h = RGT_W, 640
        card(cc, w, h)
        dim = smooth((t - SV_DIM) / 0.3)
        cc.save()
        cc.saveLayerAlpha(None, int(255 * (1 - 0.6 * dim)))
        model_chip(cc, 380, 170, "Haiku", 104)
        cc.restore()
        model_chip(cc, 400, 440, "Sonnet", 124)
        if dim > 0:
            cc.drawLine(160, 170, 160 + 440 * ease_in_out((t - SV_DIM) / 0.35), 170, stroke(MUTED, 8, dim))
        stamp(cc, 900, 440, t, SV_STAMP, size=64, rot=-10)
    shown(c, t, SV_IN, SV_OUT, RGT_X, 560, RGT_W, 640, fn)


def draw_model_chips(c, t):
    """low centre: the four models; on "effort" they lift and an Effort pill comes under them"""
    if t < CHIPS_IN - 0.1 or t >= TK[3][0] + 0.8:
        return
    ws = [model_chip(c, 0, 0, m, 108, 0.0) for m in MODELS]
    total = sum(ws) + 40 * 3
    x = W / 2 - total / 2
    lift = ease_in_out((t - EFF_WORD) / 0.5) * 230
    for i, m in enumerate(MODELS):
        a, rise, s = enter(t, CHIPS_IN + i * 0.15, 0.5)
        c.save()
        c.translate(x + ws[i] / 2, 1660 + rise - lift)
        c.scale(s, s)
        model_chip(c, 0, 0, m, 108, a)
        c.restore()
        x += ws[i] + 40
    if t >= EFF_WORD:
        a, rise, s = enter(t, EFF_WORD, 0.5)
        c.save()
        c.translate(W / 2, 1700 + rise)
        c.scale(s, s)
        effort_chip(c, 0, 0, 4, 110, a, "Effort")
        c.restore()


def face_overlays(c, t):
    draw_picker(c, t)
    draw_sonnet_card(c, t)
    draw_model_chips(c, t)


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
    tin = TINS[i]
    PAGES[i](c, t)
    if t < a + tin:
        k = ease_in_out((t - a) / tin)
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
    if cmd == "sheet":
        preview([float(x) for x in sys.argv[3:]], sys.argv[2])
    elif cmd == "still":
        os.makedirs(f"{SP}/prev", exist_ok=True)
        still(float(sys.argv[2])).save(f"{SP}/prev/still_{sys.argv[2]}.jpg", quality=92)
    elif cmd == "full":
        f0 = int(sys.argv[3]) if len(sys.argv) > 3 else 0
        f1 = int(sys.argv[4]) if len(sys.argv) > 4 else NFRAMES
        full(sys.argv[2], f0, f1)
