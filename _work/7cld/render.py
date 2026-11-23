"""7cld (sources/Claude-Course/7cld.mp4, 18.49 s, 3840x2160 29.97 fps): the Claude course, automation: "every morning at 7,
check my calendar", and Claude does it by itself before he wakes up.

The clusag look on the clusag kit (../clusag_kit/kit.py, imported, never edited): Claude's cream page, ink, one orange;
Source Serif 4 + Inter; soft entrances; his video shrinks into a window to open the page (86 % B-roll, held to the end).
clusag3's analog clock, sun and hour wheel are re-drawn here (not imported).

  F1  0.80-2.55   left of the head: "Sizga nima foydasi?" word by word, an orange "?" on "mumkin"
  B   2.55-end    "Avtomatizatsiya" (Claude + a turning loop) -> the title docks; the clock sweeps to 07:00 with the sun while
                  the task card fills in (wheel 07, Har kuni, "Kalendarimni tekshir", Saqlash -> Saqlandi)
                  -> the week (7 days, 07:00 each); you asleep, 06:59 -> 07:00, Claude wakes by itself
                  -> today's calendar read by Claude's line; the events fly into "Bugungi rejangiz", "3 ta ish", ✓ (held)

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
SRC = f"{ROOT}/sources/Claude-Course/7cld.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 554
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
TIN, TOUT = 0.78, 0.55          # his video shrinks into a window and dissolves into the page
B = (2.55, 999.0)               # held to the end (his jump cut at 14.75 stays hidden under the page)

# "Bu sizga nima foydasi tegishi mumkin?"
F1_IN = 0.80
F1_WORDS = [("Sizga", 0.86), ("nima", 1.14), ("foydasi?", 1.54)]
F1_Q = 2.22                     # "mumkin"           the "?" disc
# "Bu shunaqa avtomatizatsiya."
CL_IN = 2.80                    # "Bu shunaqa"       Claude's tile (seen through the dissolving window)
AUTO = 3.10                     # "avtomatizatsiya"  the title + the loop arrow
# "Misol uchun, har kuni ertalab soat yettida mana mening kalendarimni tekshir degan mana shunaqa zadacha berib qoʻysam,
#  yaʼni vazifa bersam,"
DOCK = 4.24                     # "Misol uchun"      the title docks as the header
CLK_IN = 4.70                   # after the title has mostly docked
FORM_IN = 4.80
HAR = 4.88                      # "har kuni"         "Har kuni" in Takrorlash
SWEEP7 = (5.30, 6.38)           # "ertalab soat yettida"   the clock 05:00 -> 07:00, the sun comes up
TYPE = (6.62, 7.80)             # "mana mening kalendarimni tekshir"
CUR_IN = 8.30                   # "mana shunaqa"     the cursor comes in
SAVE = 9.40                     # "berib qoʻysam"    Saqlash -> Saqlandi
VAZIFA = 10.34                  # "vazifa"           the Vazifa field pulses
# "bu har kuni, nima, men uygʻonmasimdan Claude oʻzi avtomatik tarzda uygʻonib, kalendarimni tekshiradi."
NIGHT_PUSH = 11.30              # "bu"
DAYS_T = 11.44                  # "har kuni"         seven day tiles
NIGHT = 12.04                   # "men uygʻonmasimdan"   the bed, the moon, z z z
CL_SLEEP = 12.90                # "Claude"           Claude's tile, grey
FLIP = 13.42                    # "avtomatik"        06:59 -> 07:00
WAKE = 14.10                    # "uygʻonib"         Claude turns orange, a spinner on today's tile
CAL_PUSH = 14.66                # (the jump cut is at 14.75)  push to the calendar
READ = (15.22, 15.92)           # "tekshiradi"       Claude's read line down the day
# "Yaʼni nima ish qilishim kerak, bugun qanaqa …larim bor."
ROWS = [16.12, 16.41, 16.73]    # "nima · ish qilishim · kerak"   the events fly into the reply
FLY = 0.45
COUNT = 17.27                   # "qanaqa"           "3 ta ish"
OK = 18.02                      # "bor"              ✓

FORM_TASK = "Kalendarimni tekshir"     # his words
DAYS = ["Du", "Se", "Ch", "Pa", "Ju", "Sh", "Ya"]
EVENTS = [("09:00", "users", "Jamoa bilan uchrashuv", TINTS[3]),       # my wording
          ("13:00", "handshake", "Mijoz bilan uchrashuv", TINTS[2]),
          ("16:00", "laptop", "Video montaj", TINTS[0])]

MOVES = [(B[0], B[0] + TIN, 8), (DOCK, DOCK + 0.8, 6), (NIGHT_PUSH, NIGHT_PUSH + 0.6, 8), (CAL_PUSH, CAL_PUSH + 0.6, 8),
         (ROWS[0], ROWS[-1] + FLY, 4)]
ACTIVE_FROM = F1_IN

# ---------------------------------------------------------------- B geometry
CLK_C, CLK_R = (1060, 1130), 430
HORIZON = 1640
FX, FY, FW, FH = 1960, 520, 1680, 1300         # the task card
DAY_W, DAY_GAP, DAY_Y, DAY_H = 380, 60, 230, 330
DAY_X = [W / 2 + (i - 3) * (DAY_W + DAY_GAP) for i in range(7)]
CAL_X, CAL_Y, CAL_W, CAL_H = 300, 370, 1500, 1420
REP_X, REP_Y, REP_W, REP_H = 2040, 370, 1500, 1420
EV_Y0, EV_DY, EV_H = 300, 360, 290              # event rows inside the calendar card
RP_Y0, RP_DY, RP_H = 300, 300, 240              # rows inside the reply card
COUNT_Y = 1255                                  # the "3 ta ish" pill (card-local)


def read_y(t):
    """the read line's y (page coordinates) while it runs down the day"""
    return lerp(CAL_Y + EV_Y0 - 40, CAL_Y + EV_Y0 + 2 * EV_DY + EV_H + 40, ease_in_out((t - READ[0]) / (READ[1] - READ[0])))


def lit_at(i):
    """the time the read line reaches event i's middle"""
    y = CAL_Y + EV_Y0 + i * EV_DY + EV_H / 2
    y0, y1 = CAL_Y + EV_Y0 - 40, CAL_Y + EV_Y0 + 2 * EV_DY + EV_H + 40
    k = (y - y0) / (y1 - y0)
    # invert ease_in_out numerically
    lo, hi = 0.0, 1.0
    for _ in range(30):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ease_in_out(m) < k else (lo, m)
    return READ[0] + lo * (READ[1] - READ[0])


SFX = [  # (time, kind, peak dB, pan)
    (F1_IN, "swish", -32, -0.5), (F1_Q, "pop", -29, -0.4),
    (B[0] + 0.05, "swish", -30, 0.0), (CL_IN + 0.05, "pop", -31, 0.0), (AUTO, "thump", -29, 0.0),
    (HAR, "pop", -31, 0.4), (SWEEP7[1], "ding", -30, -0.3),
    (SAVE, "click", -26, 0.4), (SAVE + 0.1, "ding", -29, 0.4),
    (NIGHT_PUSH, "swish", -31, 0.0), (DAYS_T + 0.05, "tick", -33, -0.5), (DAYS_T + 0.35, "tick", -34, 0.5),
    (NIGHT, "pop", -31, -0.5), (FLIP, "tick", -30, 0.0), (WAKE, "ding", -29, 0.5),
    (CAL_PUSH, "swish", -31, 0.0)] + [
    (lit_at(i), "tick", -33, -0.5) for i in range(3)] + [
    (t0 + FLY, "pop", -31, 0.4) for t0 in ROWS] + [
    (COUNT, "pop", -30, 0.4), (OK, "ding", -29, 0.4)]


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


GREY_M = [0.2126, 0.7152, 0.0722, 0, 0] * 3 + [0, 0, 0, 1, 0]
IDENT_M = [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0]


def sprite_grey(c, name, cx, cy, size, g, a=1.0):
    """draw_sprite with its colour drained by g (0 = as it is, 1 = grey), with the kit's soft shadow"""
    im = kit.image(name)
    k = size / max(im.width(), im.height())
    w, h = im.width() * k, im.height() * k
    m = [lerp(i, j, g) for i, j in zip(IDENT_M, GREY_M)]
    p = skia.Paint(AntiAlias=True, Alphaf=clamp(a), ColorFilter=skia.ColorFilters.Matrix(m))
    p.setImageFilter(skia.ImageFilters.DropShadow(0, size * 0.025, size * 0.035, size * 0.035, col((0, 0, 0), 0.32 * (1 - 0.5 * g))))
    c.drawImageRect(im, skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), SAMPLE, p)


# ---------------------------------------------------------------- drawn icons (clusag3's sun + clock; a loop, a moon, a bed)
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


def loop_arrow(c, cx, cy, r, k, rot, rgb=ACCENT, sw=18, a=1.0):
    """an orange circular arrow (300° + a head) round (cx, cy), drawn on by k, turned by rot degrees"""
    if k <= 0:
        return
    sweep = 300 * k
    p = skia.Path()
    p.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), rot, sweep)
    c.drawPath(p, stroke(rgb, sw, a, StrokeCap=skia.Paint.kRound_Cap))
    end = math.radians(rot + sweep)
    ex, ey = cx + r * math.cos(end), cy + r * math.sin(end)
    tx, ty = -math.sin(end), math.cos(end)          # tangent (clockwise on screen)
    nx, ny = math.cos(end), math.sin(end)
    hs = sw * 2.6
    head = skia.Path()
    head.moveTo(ex + tx * hs, ey + ty * hs)
    head.lineTo(ex - tx * hs * 0.2 + nx * hs * 0.9, ey - ty * hs * 0.2 + ny * hs * 0.9)
    head.lineTo(ex - tx * hs * 0.2 - nx * hs * 0.9, ey - ty * hs * 0.2 - ny * hs * 0.9)
    head.close()
    c.drawPath(head, paint(rgb, a * smooth(k * 3)))


def moon(c, cx, cy, r, rgb=GREY, a=1.0):
    outer = skia.Path()
    outer.addCircle(cx, cy, r)
    bite = skia.Path()
    bite.addCircle(cx + r * 0.55, cy - r * 0.35, r * 0.88)
    c.drawPath(skia.Op(outer, bite, skia.PathOp.kDifference_PathOp), paint(rgb, a))


def bed(c, cx, cy, s, rgb=INK, a=1.0):
    """a bed with a sleeper under the blanket, line style; s = its width"""
    k = s / 900
    sw = 16 * k
    pen = stroke(rgb, sw, a, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    c.save()
    c.translate(cx, cy)
    c.scale(k, k)
    pen = stroke(rgb, 16, a, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    c.drawRRect(rrect(-470, -330, 70, 420, 30), pen)                 # headboard
    c.drawRRect(rrect(-400, -40, 860, 110, 24), pen)                 # frame
    for x in (-380, 440):
        c.drawLine(x, 70, x, 160, pen)                               # legs
    c.drawRRect(rrect(-370, -150, 230, 100, 46), pen)                # pillow
    c.drawCircle(-250, -205, 70, pen)                                # his head
    blanket = skia.Path()
    blanket.moveTo(-125, -40)
    blanket.cubicTo(-125, -190, 60, -230, 200, -170)
    blanket.cubicTo(330, -120, 420, -110, 440, -40)
    c.drawPath(blanket, pen)
    c.restore()


def zzz(c, x, y, t, t0, a=1.0):
    """three "z" floating up from (x, y), on a loop"""
    if t < t0:
        return
    for i in range(3):
        ph = ((t - t0) * 0.55 + i / 3) % 1.0
        za = a * smooth(ph / 0.2) * (1 - smooth((ph - 0.65) / 0.35)) * clamp((t - t0 - i * 0.12) / 0.3)
        if za <= 0:
            continue
        size = lerp(70, 130, ph)
        text(c, "z", x + ph * 260, y - ph * 380, "uisb", size, GREY, za)


# ---------------------------------------------------------------- F1: the viewer's question (left of the head)
F1_X, F1_Y, F1_W, F1_H = 160, 400, 1200, 600


def f1_card(c, t):
    if not (F1_IN <= t < B[0] + TIN):
        return

    def fn(cc):
        card(cc, F1_W, F1_H)
        draw_sprite(cc, "claude", 125, 130, 120, shadow=False)
        text(cc, "Savol", 215, 152, "uisb", 62, GREY)
        lines = [F1_WORDS[:2], F1_WORDS[2:]]
        for j, ln in enumerate(lines):
            x = 70
            for wd, t0 in ln:
                a, r, _ = enter(t, t0 - 0.04, 0.4)
                text(cc, wd, x, 350 + j * 175 + r * 0.6, "serif", 150, INK, a)
                x += tw(wd + " ", "serif", 150)
        k = clamp((t - F1_Q) / 0.35)
        if k > 0:
            cc.save()
            cc.translate(F1_W - 125, 125)
            s = lerp(0.6, 1.0, ease_out_back(k, 1.4))
            cc.rotate(14 * math.sin((t - F1_Q) * 9) * math.exp(-(t - F1_Q) * 2.6))
            cc.scale(s, s)
            cc.drawCircle(0, 0, 86, paint(ACCENT, smooth(k * 2)))
            ctext(cc, "?", 0, 44, "serif", 130, WHITE, smooth(k * 2))
            cc.restore()
    shown(c, t, F1_IN, None, F1_X, F1_Y, F1_W, F1_H, fn)


# ---------------------------------------------------------------- B1: automation; the example set up (clock + task card)
TITLE = "Avtomatizatsiya"


def s_setup(c, t):
    page(c)
    g = ease_in_out((t - DOCK) / 0.8)
    # Claude's tile with its loop, big in the middle, then small at the head of the page
    tcx, tcy, ts = lerp(W / 2, 330, g), lerp(800, 300, g), lerp(440, 150, g)
    rot = -90 + max(0.0, t - AUTO - 0.6) * 38
    lk = ease_out((t - AUTO) / 0.7)
    put(c, t, CL_IN, tcx, tcy, lambda cc: (draw_sprite(cc, "claude", 0, 0, ts),
                                         loop_arrow(cc, 0, 0, ts * 0.86, lk, rot, sw=lerp(18, 8, g))), 0.6)
    # the title: centred under the tile, then the header
    big, small = 230, 150
    size = lerp(big, small, g)
    x = lerp(W / 2 - tw(TITLE, "serif", big) / 2, 480, g)
    base = lerp(1480, 350, g)
    a, rise, _ = enter(t, AUTO - 0.04, 0.6)
    text(c, TITLE, x, base + rise * (1 - g), "serif", size, INK, a)
    ma, mr, _ = enter(t, DOCK + 0.45, 0.5)
    text(c, "misol", 480 + tw(TITLE + "  ", "serif", small), 350 + mr, "uisb", 70, GREY, ma)
    if t < CLK_IN:
        return
    # the clock (left): 05:00 -> 07:00 on "ertalab soat yettida", the sun comes up behind it
    hours = lerp(5.0, 7.0, ease_in_out((t - SWEEP7[0]) / (SWEEP7[1] - SWEEP7[0])))
    sunk = ease_out_quart((t - SWEEP7[0]) / 1.3)

    def clock_fn(cc):
        cx, cy = 0, 0
        cc.save()
        cc.clipRect(skia.Rect.MakeLTRB(-900, -1200, 900, HORIZON - CLK_C[1]))
        sun_icon(cc, cx + 340, lerp(700, -330, sunk), 150, ACCENT, 1.0, clamp((t - SWEEP7[0] - 0.5) / 0.6))
        cc.restore()
        cc.drawLine(-760, HORIZON - CLK_C[1], 760, HORIZON - CLK_C[1], stroke(HAIR, 8))
        analog_clock(cc, cx, cy, CLK_R, hours)
        hh, mm = int(hours), int(round((hours % 1) * 60)) % 60
        pulse = 1 + bump(t, SWEEP7[1], 0.06, 0.3)
        cc.save()
        cc.translate(0, HORIZON - CLK_C[1] + 230)
        cc.scale(pulse, pulse)
        ctext(cc, f"{hh:02d}:{mm:02d}", 0, 0, "bold", 150, INK)
        cc.restore()
    put(c, t, CLK_IN, *CLK_C, clock_fn, 0.6)
    # the task card (right)
    put(c, t, FORM_IN, FX + FW / 2, FY + FH / 2, lambda cc: task_card(cc, t, hours), 0.6)
    # the cursor clicks Saqlash
    if t >= CUR_IN:
        sx, sy = FX + FW - 80 - 220, FY + 1180
        e = ease_out((t - CUR_IN) / (SAVE - 0.1 - CUR_IN))
        x, y = lerp(W + 80, sx + 150, e), lerp(H + 60, sy + 30, e)
        d = ease_in_out((t - SAVE - 0.25) / 0.6)                  # then it moves off the label
        x, y = x + 110 * d, y + 170 * d
        press = 1 - 0.15 * bump(t, SAVE, 1, 0.16)
        draw_cursor(c, x, y, 8.6, smooth((t - CUR_IN) / 0.15), press)


def task_card(c, t, hours):
    """the Claude-styled 'Yangi vazifa' card (a stand-in, not the real app), centred on (0, 0)"""
    c.translate(-FW / 2, -FH / 2)
    soft_shadow(c, 0, 0, FW, FH, 54, a=0.14)
    c.drawRRect(rrect(0, 0, FW, FH, 54), paint(WHITE))
    c.drawRRect(rrect(0, 0, FW, FH, 54), stroke(HAIR, 3))
    draw_sprite(c, "claude", 125, 125, 110, shadow=False)
    text(c, "Yangi vazifa", 215, 160, "serif", 110, INK)
    c.drawLine(0, 250, FW, 250, stroke(HAIR, 3))
    # Vaqt: the hour wheel, in step with the clock
    text(c, "Vaqt", 80, 360, "uisb", 60, GREY)
    bx, by, bw, bh = 80, 400, 640, 380
    c.drawRRect(rrect(bx, by, bw, bh, 36), paint(CREAM))
    c.drawRRect(rrect(bx + 18, by + 136, bw - 36, 110, 26), paint(PEACH))
    c.save()
    c.clipRRect(rrect(bx, by, bw, bh, 36), True)
    hh = hours
    for d in range(-2, 3):
        v = math.floor(hh) + d
        yy = by + 226 + (d - (hh - math.floor(hh))) * 118
        near = 1 - min(1.0, abs(d - (hh - math.floor(hh))))
        ctext(c, f"{int(v) % 24:02d}", bx + 180, yy, "bold", 100, mix(MUTED, INK, near))
    ctext(c, ":", bx + 320, by + 222, "bold", 100, INK)
    ctext(c, "00", bx + 460, by + 226, "bold", 100, INK)
    c.restore()
    done_disc(c, bx + bw + 90, by + bh / 2, 56, clamp((t - SWEEP7[1]) / 0.3))
    # Takrorlash: "Har kuni"
    text(c, "Takrorlash", 980, 360, "uisb", 60, GREY)
    ha, hr, _ = enter(t, HAR - 0.04, 0.5)
    if ha > 0:
        pw = pill(c, 980 + (tw("Har kuni", "uisb", 72) + 120) / 2, 590 + hr, "Har kuni", "uisb", 72, INK, PEACH, pad=60, a=ha)
        icon(c, "calendar", 980 + pw + 90, 590 + hr, 96, ACCENT, ha, sw=2.0)
    # Vazifa: the typed task
    ty = 900
    text(c, "Vazifa", 80, ty - 34, "uisb", 60, GREY)
    fw_ = FW - 160
    typing = TYPE[0] - 0.3 <= t < SAVE
    pulse = bump(t, VAZIFA, 1.0, 0.5)
    c.drawRRect(rrect(80, ty, fw_, 170, 40), paint(mix(WHITE, PEACH, 0.6 * pulse)))
    c.drawRRect(rrect(80, ty, fw_, 170, 40), stroke(mix(HAIR, ACCENT, max(float(typing), pulse)), 5))
    icon(c, "calendar", 170, ty + 85, 84, ACCENT, sw=2.0)
    s_ = typed_at(FORM_TASK, t, *TYPE)
    if s_:
        text(c, s_, 250, ty + 112, "ui", 84, INK)
    else:
        text(c, "Vazifa yozing…", 250, ty + 112, "ui", 84, (172, 168, 160))
    if typing and int(t * 2.4) % 2 == 0:
        c.drawRect(skia.Rect.MakeXYWH(250 + tw(s_, "ui", 84) + 8, ty + 44, 7, 86), paint(ACCENT))
    # Saqlash -> Saqlandi
    sa = smooth((t - TYPE[1] + 0.2) / 0.3)
    if sa > 0:
        press = 1 - bump(t, SAVE, 0.1, 0.22)
        saved = smooth((t - SAVE) / 0.2)
        c.save()
        c.translate(FW - 80 - 220, 1180)
        c.scale(press, press)
        c.drawRRect(rrect(-220, -72, 440, 144, 44), paint(mix(INK, GREEN, saved), sa))
        label = "Saqlash" if t < SAVE + 0.1 else "Saqlandi"
        if t >= SAVE + 0.1:
            tick(c, -tw(label, "uisb", 64) / 2 - 22, 0, 54, WHITE, clamp((t - SAVE - 0.1) / 0.25), 11)
            ctext(c, label, 34, 23, "uisb", 64, WHITE, sa)
        else:
            ctext(c, label, 0, 23, "uisb", 64, WHITE, sa)
        c.restore()


# ---------------------------------------------------------------- B2: every day; you asleep, Claude wakes up by itself
def day_tile(c, i, t, wake_k):
    """a day of the week with the 07:00 job, centred on (0, 0); today (i = 0) is orange and runs after the wake"""
    today = i == 0
    x, y = -DAY_W / 2, -DAY_H / 2
    soft_shadow(c, x, y, DAY_W, DAY_H, 46, a=0.14, sigma=30, dy=12)
    c.drawRRect(rrect(x, y, DAY_W, DAY_H, 46), paint(PEACH if today else WHITE))
    c.drawRRect(rrect(x, y, DAY_W, DAY_H, 46), stroke(ACCENT if today else HAIR, 5 if today else 3))
    ctext(c, DAYS[i], 0, y + 140, "serif", 120, INK)
    icon(c, "calendar", x + 95, y + 250, 64, ACCENT, sw=2.0)
    text(c, "07:00", x + 145, y + 273, "uisb", 62, INK)
    if today and wake_k > 0:
        spinner(c, x + DAY_W - 60, y + 60, 30, t, ACCENT, wake_k)


def s_night(c, t):
    page(c)
    wake_k = smooth((t - WAKE - 0.15) / 0.3)
    for i in range(7):
        put(c, t, DAYS_T + i * 0.06, DAY_X[i], DAY_Y + DAY_H / 2, lambda cc, i=i: day_tile(cc, i, t, wake_k), 0.55)
    # you, asleep (left)
    def you(cc):
        moon(cc, -300, -560, 110, GREY)
        bed(cc, 0, 0, 900, INK)
        zzz(cc, -200, -330, t, NIGHT + 0.2)
        ctext(cc, "Siz", 0, 330, "uisb", 80, GREY)
    put(c, t, NIGHT, 900, 1450, you, 0.6)
    # the time (middle): 06:59 -> 07:00 on "avtomatik"
    def clock_txt(cc):
        k = ease_in_out((t - FLIP) / 0.35)
        pulse = 1 + bump(t, FLIP + 0.3, 0.06, 0.3)
        cc.save()
        cc.scale(pulse, pulse)
        cc.save()
        cc.clipRect(skia.Rect.MakeLTRB(-600, -260, 600, 60))
        ctext(cc, "06:59", 0, -k * 300, "bold", 260, INK, 1 - k)
        ctext(cc, "07:00", 0, 300 * (1 - k), "bold", 260, mix(INK, ACCENT, k), k)
        cc.restore()
        cc.restore()
    put(c, t, NIGHT + 0.15, 1950, 1420, clock_txt, 0.6)
    # Claude (right): grey and still, wakes up orange on "uygʻonib"
    def claude(cc):
        g = 1 - smooth((t - WAKE) / 0.35)
        s = 1 + bump(t, WAKE, 0.08, 0.35)
        cc.save()
        cc.scale(s, s)
        sprite_grey(cc, "claude", 0, 0, 460, g, lerp(1.0, 0.75, g))
        cc.restore()
        ring_burst(cc, 0, 0, t, WAKE, 260, 420, ACCENT, 0.5)
        ctext(cc, "Claude", 0, 400, "serif", 130, mix(GREY, INK, 1 - g))
    put(c, t, CL_SLEEP, 2960, 1250, claude, 0.6)


# ---------------------------------------------------------------- B3: today's calendar, read by Claude; the reply (held)
def event_row(c, i, x, y, w, h, lit=0.0, read=0.0, compact=False, a=1.0):
    tm, ic, title, tint = EVENTS[i]
    c.drawRRect(rrect(x, y, w, h, 36), paint(mix(CREAM, tint, 0.9 if not compact else 0.0), a))
    c.drawRRect(rrect(x, y, w, h, 36), stroke(mix(HAIR, ACCENT, lit), 5 if lit > 0 else 3, a))
    if not compact:
        c.drawRRect(rrect(x, y, 22, h, 11), paint(mix(MUTED, ACCENT, read), a))
    text(c, tm, x + 60, y + h / 2 + 30, "bold", 84, GREY, a)
    icon(c, ic, x + 380, y + h / 2, 92, INK, a, sw=2.0)
    size = 76
    while tw(title, "uisb", size) > w - 560 - 40 and size > 40:
        size *= 0.95
    text(c, title, x + 460, y + h / 2 + 27, "uisb", size, INK, a)


def s_cal(c, t):
    page(c)
    # the calendar card (left)
    def cal_card(cc):
        cc.translate(-CAL_W / 2, -CAL_H / 2)
        soft_shadow(cc, 0, 0, CAL_W, CAL_H, 54, a=0.14)
        cc.drawRRect(rrect(0, 0, CAL_W, CAL_H, 54), paint(WHITE))
        cc.drawRRect(rrect(0, 0, CAL_W, CAL_H, 54), stroke(HAIR, 3))
        icon(cc, "calendar", 125, 125, 110, ACCENT, sw=2.0)
        text(cc, "Bugun", 215, 165, "serif", 120, INK)
        rtext(cc, "Kalendar", CAL_W - 80, 155, "uisb", 62, GREY)
        cc.drawLine(0, 250, CAL_W, 250, stroke(HAIR, 3))
        for i in range(3):
            ry = EV_Y0 + i * EV_DY
            lt = lit_at(i)
            lit = smooth((t - lt + 0.1) / 0.2) * (1 - 0.6 * smooth((t - lt - 0.3) / 0.4))
            read = smooth((t - lt) / 0.25)
            event_row(cc, i, 70, ry, CAL_W - 140, EV_H, lit, read)
    put(c, t, CAL_PUSH + 0.05, CAL_X + CAL_W / 2, CAL_Y + CAL_H / 2, cal_card, 0.6)
    # Claude's read line down the day
    if READ[0] <= t < READ[1] + 0.4:
        la = smooth((t - READ[0]) / 0.15) * (1 - smooth((t - READ[1]) / 0.4))
        y = read_y(t)
        c.drawRRect(rrect(CAL_X + 40, y - 6, CAL_W - 80, 12, 6), paint(ACCENT, la))
        draw_sprite(c, "claude", CAL_X + 10, y, 120, la, shadow=False)
    # the reply (right)
    def reply(cc):
        cc.translate(-REP_W / 2, -REP_H / 2)
        soft_shadow(cc, 0, 0, REP_W, REP_H, 54, a=0.14)
        cc.drawRRect(rrect(0, 0, REP_W, REP_H, 54), paint(CREAM))
        cc.drawRRect(rrect(0, 0, REP_W, REP_H, 54), stroke(HAIR, 3))
        draw_sprite(cc, "claude", 125, 125, 110, shadow=False)
        text(cc, "Bugungi rejangiz", 215, 165, "serif", 110, INK)
        rtext(cc, "07:00", REP_W - 80, 155, "uisb", 62, GREY)
        cc.drawLine(0, 250, REP_W, 250, stroke(HAIR, 3))
        for i in range(3):
            ry = RP_Y0 + i * RP_DY
            if t < ROWS[i] + FLY:
                cc.drawRRect(rrect(70, ry, REP_W - 140, RP_H, 36), paint(SKEL, 0.35))
        n = sum(1 for t0 in ROWS if t >= t0 + FLY)
        ca, cr, _ = enter(t, COUNT - 0.04, 0.5)
        if ca > 0:
            pill(cc, REP_W / 2, COUNT_Y + cr, f"{n} ta ish", "uisb", 84, WHITE, ACCENT, pad=80, a=ca)
        if t >= OK:
            badge(cc, REP_W / 2 + (tw("3 ta ish", "uisb", 84) + 160) / 2 + 120, COUNT_Y, 80, t, OK)
    put(c, t, CAL_PUSH + 0.15, REP_X + REP_W / 2, REP_Y + REP_H / 2, reply, 0.6)
    # the events fly across into the reply as rows, ✓ each
    for i, t0 in enumerate(ROWS):
        if t < t0:
            continue
        k = ease_in_out((t - t0) / FLY)
        x0, y0 = CAL_X + 70, CAL_Y + EV_Y0 + i * EV_DY + (EV_H - RP_H) / 2
        x1, y1 = REP_X + 70, REP_Y + RP_Y0 + i * RP_DY
        x, y = lerp(x0, x1, k), lerp(y0, y1, k) - math.sin(math.pi * k) * 160
        w = lerp(CAL_W - 140, REP_W - 140, k)
        if k < 1:
            soft_shadow(c, x, y, w, RP_H, 36, a=0.18 * math.sin(math.pi * k), sigma=40, dy=24)
        event_row(c, i, x, y, w, RP_H, compact=k >= 1, a=1.0)
        done_disc(c, x + w - 90, y + RP_H / 2, 50, clamp((t - t0 - FLY) / 0.3))


# ---------------------------------------------------------------- frame
STRETCHES = [(B, [(B[0], s_setup), (NIGHT_PUSH, s_night), (CAL_PUSH, s_cal)])]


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
            page(c)                 # under the push, so nothing shows through the cross-fade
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
