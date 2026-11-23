"""1.1 (sourses/claude-course/1.1.mp4, 85.25 s, 3840x2160 29.97 fps): the Claude course, Computer Use (the intro).

The clusag look on the clusag kit (../clusag_kit/kit.py), template _work/1cld/render.py. Jump cuts at 6.97, 12.25, 70.57.

  B1  0.25-6.97    P1: Claude's tagged cursor takes over a computer: a folder, the dock, Premiere, three buttons; Fayllar /
                   Ilovalar / Tugmalar tick
  F1  7.10-12.25   right: the lesson card, "Computer Use"
  F2  12.30-15.73  left: the question card, "Qachon? / Qanaqa foyda?"
  B2  14.95-70.57  P2 your day (Siz, seven days, one program, an error, it becomes Premiere, the error again) -> P3 the manual
                   loop (Muammo -> Screenshot -> YouTube / AI chat -> Oʻzingiz, "Siz: 4 qadam", 1-marta) -> P4 Targetolog +
                   Meta, the loop again (7 qadam, 2-marta) -> P5 Claude fixes both windows itself, "Hal qilindi"
  F3  71.01-78.78  right: the switch card, "Enable computer use" off, "Odatiy holatda: oʻchiq"
  B3  78.00-end    P6 English (the user's screenshot rebuilt, the cursor turns it on) and Русский (place unknown: a dashed "?"),
                   "Joylashuvi ikki xil", held to the end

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
SRC = f"{ROOT}/sourses/claude-course/1.1.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 2555
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
TIN, TOUT = 0.78, 0.55
B1 = (0.25, 6.97)
B2 = (14.95, 70.57)
B3 = (78.00, 999.0)             # held to the end (he stops mid-sentence)

# "Bilasizmi, Claude sizning kompyuteringizni toʻliq boshqarib, uning ichidagi hamma fayllarni yoki ilovalarni ichiga kirib,
#  tugmalarni bemalol bosa oladi."
P1_CL = 0.46                    # "Claude"
P1_PC = 0.90                    # "kompyuteringizni"
P1_GO = 1.58                    # "toʻliq"        Claude's cursor leaves the tile
P1_FRAME = 1.90                 # "boshqarib"     the orange frame + "Claude boshqaryapti"
P1_FILES = 3.26                 # "fayllarni"     double-click on the folder
P1_FILES_OK = 3.80
P1_APPS = 4.16                  # "ilovalarni"    the dock lights, one tile at a time
P1_HOVER = [4.16, 4.33, 4.50]
P1_OPEN = 4.62                  # "ichiga kirib"  Premiere opens
P1_BTNS = 5.18                  # "tugmalarni"
P1_CLICKS = [5.30, 5.62, 5.94]
P1_OK = 6.30                    # "bosa oladi"
# "Va bu darsimizda biz Computer Use, yaʼni Claude kompyuteringizni toʻliq boshqaradigan funksiya bilan tanishib oʻtamiz."
F1_IN = 7.10                    # "Va bu darsimizda"
F1_NAME = 8.10                  # "Computer Use"
F1_YANI = 8.80                  # "yaʼni"
F1_OK = 11.40                   # "tanishib oʻtamiz"
# "Xoʻp, bu funksiyaning oʻzi sizga qachon va qanaqa foydasi boʻladi?"
F2_IN = 12.30
F2_Q = [("Qachon?", 13.48), ("Qanaqa foyda?", 13.98)]
# "Misol uchun, deylik, siz kompyuterdan … foydalanadigan odamsiz, kundalik sharoitda kompyuterga kirib, oʻzingizning
#  ishingizni qaysidir bitta dasturda bajarasiz."
P2_SIZ = 16.16                  # "siz"
P2_PC = 16.42                   # "kompyuterdan"
P2_DAYS = 19.04                 # "kundalik"
P2_ON = 20.40                   # "kompyuterga kirib"   the screen lights
P2_APP = 22.56                  # "bitta dasturda"
P2_WORK = (23.30, 25.20)        # "bajarasiz"           the progress bar
# "Va shu sababli sizda oʻsha dasturda qanaqadir bitta muammo chiqishi mumkin."
P2_ERR = 26.66                  # "muammo"
P2_STALL = 27.12                # "chiqishi mumkin"
# "Deylik Premiere'da, Premiere Pro montajyorsiz, va Premiere Pro ilovasida sizda qanaqadir bitta muammo chiqdi."
P2_CLEAR = 28.06                # "Deylik"
P2_PR = 28.32                   # "Premiere'da"         the window becomes Premiere
P2_MONT = 29.68                 # "montajyorsiz"
P2_ERR2 = 32.44                 # "muammo chiqdi"
# "Oʻshanaqa muammolarni biz koʻp holatlarda nima qilamiz? Screenshot qilamiz-da, screenshot qilgandan keyin yoki
#  YouTube'dan soʻraymiz-da, yoki oʻsha AI chatimizga beramiz-da, mana shuni qanaqa toʻgʻrilash mumkin deb, oʻzimiz bittalab
#  toʻgʻrilashga harakat qilamiz-da."
P3_PUSH = 33.38
P3_HEAD = 35.43                 # "nima qilamiz"
P3_SHOT = 36.79                 # "Screenshot"
P3_YT = 40.01                   # "YouTube'dan"
P3_YOKI = 40.81                 # "yoki"
P3_AI = 41.81                   # "AI chatimizga"
P3_GIVE = 42.87                 # "beramiz"
P3_TYPE = (43.63, 44.87)        # "mana shuni qanaqa toʻgʻrilash mumkin"
P3_SELF = 44.91                 # "oʻzimiz"
P3_ONE = [45.33, 45.71, 46.09]  # "bittalab toʻgʻrilashga harakat"
P3_LOOP = 46.13                 # "harakat qilamiz"     the way back to Muammo, "1-marta"
Q_TEXT = ["Mana shuni qanaqa", "toʻgʻrilash mumkin?"]     # his words
# "Yoki misol uchun siz targetolog boʻlasiz, yoki boshqa qanaqadir soha kasb egasi boʻlasiz, biror ilovadan foydalanasiz,
#  misol uchun targetologlar Meta'dan foydalanib, oʻshatda ishlaydi."
P4_PUSH = 46.95
P4_TGT = 47.85                  # "targetolog"
P4_OTHERS = [50.27, 50.59, 50.95]   # "soha kasb egasi"
P4_APP = 51.91                  # "ilovadan"            an empty window
P4_META = 54.27                 # "Meta'dan"
P4_WORK = 55.41                 # "oʻshatda ishlaydi"   the campaigns switch on
# "Va oʻshatda qanaqadir xatolik boʻlganda, koʻp holatlarda ular screenshot qilib, sunʼiy intellektdan soʻraydi, yoki
#  YouTube'dan soʻraydi."
P4_ERR = 57.05                  # "xatolik"
P4_SHOT = 59.21                 # "screenshot"
P4_AI = 60.25                   # "intellektdan"
P4_YT = 61.21                   # "YouTube'dan"
P4_LOOP = 61.57                 # "soʻraydi"            back to the window, "2-marta"
# "Va bu muammoni biz bitta Claude sunʼiy intellektini kompyuterimizni toʻliq boshqarishga qoʻyib berganimiz orqali yechsa boʻladi."
P5_PUSH = 63.15                 # (the pause after "Va bu")
P5_PC = 63.79                   # "muammoni"
P5_CL = 64.87                   # "Claude"
P5_GO = 66.81                   # "toʻliq boshqarishga"
P5_FIX = [68.17, 68.75]         # "qoʻyib berganimiz"   a click on each window: ✗ -> ✓
P5_STRIKE = 69.03               # "orqali"
P5_OK = 69.77                   # "yechsa boʻladi"
# "Xoʻp, oʻsha funksiyadan foydalanish uchun sizga birinchi navbatda u funksiyani oʻzingizning Claude'ingizdan yoqib olishingiz
#  kerak, chunki u odatiy holatda oʻchiq turadi."
F3_IN = 71.01                   # "funksiyadan"
F3_STEP = 72.31                 # "birinchi navbatda"
F3_ROW = 73.31                  # "funksiyani"
F3_CUR = 74.69                  # "yoqib"
F3_OFF = 77.19                  # "oʻchiq turadi"
# "Hozir man sizga birinchi ingliz tilidagi Claude'ni qanaqa yoqilishini koʻrsatsam, keyin rus tilidagini koʻrsatsam, chunki
#  ikkalasining joylashuvi ikki xil. Hozir man sizga…"
P6_1 = 78.71                    # "birinchi"
P6_EN = 79.15                   # "ingliz tilidagi"
P6_ON = 80.59                   # "yoqilishini"         the cursor turns it on
P6_2 = 81.29                    # "keyin"
P6_RU = 81.47                   # "rus tilidagini"
P6_RING = 82.97                 # "ikkalasining joylashuvi"
P6_NE = 83.97                   # "ikki xil"

STEPS_AT = [P3_SHOT, P3_YT, P3_AI, P3_SELF, P4_SHOT, P4_AI, P4_YT]     # "Siz: N qadam" counts what you do by hand

MOVES = [(B1[0], B1[0] + TIN, 8), (B1[1] - TOUT, B1[1], 8), (B2[0], B2[0] + TIN, 8), (B2[1] - TOUT, B2[1], 8),
         (B3[0], B3[0] + TIN, 8), (P3_PUSH, P3_PUSH + 0.6, 8), (P4_PUSH, P4_PUSH + 0.6, 8), (P5_PUSH, P5_PUSH + 0.6, 8),
         (P1_GO, 2.55, 4), (3.70, 4.50, 4), (P1_OPEN, P1_CLICKS[-1], 4), (P3_SHOT + 0.1, P3_SHOT + 0.7, 4),
         (P3_GIVE - 0.1, P3_GIVE + 0.5, 4), (P4_SHOT + 0.1, P4_SHOT + 0.7, 4), (P5_GO, P5_FIX[1], 4), (79.9, P6_ON, 4)]
ACTIVE_FROM = B1[0]

DAYS = ["Du", "Se", "Ch", "Pa", "Ju", "Sh", "Ya"]

SFX = [  # (time, kind, peak dB, pan)
    (B1[0] + 0.05, "swish", -30, 0.0), (P1_CL, "pop", -30, -0.6), (P1_PC, "pop", -31, 0.3), (P1_GO, "swish", -33, -0.2),
    (P1_FRAME + 0.2, "pop", -31, 0.3), (P1_FILES, "click", -27, -0.2), (P1_FILES + 0.14, "click", -28, -0.2),
    (P1_FILES, "pop", -32, -0.1), (P1_FILES_OK, "tick", -32, -0.1)] + [
    (h, "tick", -34, 0.1 + i * 0.1) for i, h in enumerate(P1_HOVER)] + [
    (P1_OPEN, "click", -27, 0.3), (P1_OPEN + 0.1, "pop", -31, 0.3), (P1_BTNS, "pop", -32, 0.3)] + [
    (tc, "click", -27, 0.35) for tc in P1_CLICKS] + [
    (P1_OK, "ding", -29, 0.3), (B1[1] - TOUT, "swish", -31, 0.0),
    (F1_IN, "swish", -32, 0.5), (F1_NAME, "pop", -30, 0.5), (F1_YANI, "tick", -32, 0.5), (F1_OK, "ding", -29, 0.5),
    (F2_IN + 0.05, "swish", -32, -0.5), (F2_IN + 0.15, "pop", -30, -0.5), (F2_Q[0][1], "tick", -32, -0.5), (F2_Q[1][1], "tick", -32, -0.5),
    (B2[0] + 0.05, "swish", -30, 0.0), (P2_SIZ, "pop", -30, -0.6), (P2_PC, "pop", -31, 0.3),
    (P2_DAYS + 0.25, "tick", -34, -0.2), (P2_DAYS + 0.46, "tick", -34, 0.1), (P2_DAYS + 0.67, "tick", -34, 0.4),
    (P2_ON, "click", -29, 0.3), (P2_APP, "pop", -30, 0.3), (P2_ERR, "thump", -28, 0.3), (P2_STALL, "tick", -32, 0.3),
    (P2_PR, "swish", -33, 0.3), (P2_PR + 0.15, "pop", -30, 0.3), (P2_MONT, "pop", -30, -0.6), (P2_ERR2, "thump", -28, 0.3),
    (P3_PUSH, "swish", -31, 0.0), (P3_HEAD, "pop", -31, 0.0), (P3_SHOT, "shutter", -27, -0.5), (P3_SHOT + 0.65, "pop", -32, -0.3),
    (P3_YT, "pop", -30, 0.1), (P3_AI, "pop", -30, 0.1), (P3_GIVE + 0.45, "tick", -32, 0.1),
    (P3_SELF, "pop", -30, 0.6)] + [(t1 + 0.1, "tick", -34, 0.6) for t1 in P3_ONE] + [
    (P3_LOOP + 0.55, "ding", -31, -0.3),
    (P4_PUSH, "swish", -31, 0.0), (P4_TGT, "pop", -30, -0.6)] + [(tt, "tick", -33, -0.4 + i * 0.15) for i, tt in enumerate(P4_OTHERS)] + [
    (P4_APP, "pop", -31, -0.3), (P4_META, "pop", -29, -0.3), (P4_WORK, "click", -28, -0.3), (P4_WORK + 0.25, "click", -29, -0.3),
    (P4_ERR, "thump", -28, -0.3), (P4_SHOT, "shutter", -27, -0.2), (P4_SHOT + 0.65, "pop", -32, 0.5),
    (P4_AI, "pop", -31, 0.5), (P4_YT, "pop", -31, 0.5), (P4_LOOP + 0.4, "ding", -31, 0.2),
    (P5_PUSH, "swish", -31, 0.0), (P5_PC, "pop", -30, 0.3), (P5_PC + 0.3, "thump", -30, 0.3), (P5_CL, "pop", -29, -0.6),
    (P5_GO, "swish", -33, -0.2), (P5_GO + 0.35, "pop", -31, 0.3)] + [
    (tf, "click", -26, -0.1 + i * 0.5) for i, tf in enumerate(P5_FIX)] + [(tf + 0.15, "ding", -31, -0.1 + i * 0.5) for i, tf in enumerate(P5_FIX)] + [
    (P5_STRIKE, "scratch", -32, -0.6), (P5_STRIKE + 0.15, "pop", -31, -0.6), (P5_OK, "ding", -28, 0.2),
    (B2[1] - TOUT, "swish", -31, 0.0),
    (F3_IN, "swish", -32, 0.5), (F3_IN + 0.1, "pop", -30, 0.5), (F3_STEP, "tick", -32, 0.5), (F3_ROW, "pop", -31, 0.5),
    (F3_CUR + 0.45, "tick", -32, 0.5), (F3_OFF, "thump", -30, 0.5),
    (B3[0] + 0.05, "swish", -30, 0.0), (P6_1, "pop", -30, -0.5), (P6_EN, "pop", -30, -0.5), (P6_ON, "click", -26, -0.4),
    (P6_ON + 0.1, "ding", -31, -0.4), (P6_2, "pop", -30, 0.5), (P6_RU, "pop", -30, 0.5), (P6_RING, "tick", -32, -0.3),
    (P6_RING + 0.15, "tick", -32, 0.4), (P6_NE, "thump", -29, 0.0)]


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


def put_abs(c, t, t0, cx, cy, fn, dur=0.6, out=None, outdur=0.45):
    """put() for a fn that draws in page coordinates; (cx, cy) is the point it grows about"""
    def g(cc):
        cc.translate(-cx, -cy)
        fn(cc)
    put(c, t, t0, cx, cy, g, dur, out, outdur)


def at(c, x, y, s, fn, a=1.0):
    """fn(c) drawn in local coordinates, its origin at (x, y), scaled s"""
    if a <= 0.002:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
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


def done_disc(c, cx, cy, r, k, a=1.0, rgb=GREEN):
    """a disc with a ✓ that draws on as k goes 0 -> 1"""
    if k <= 0:
        return
    s = lerp(1.25, 1.0, ease_out_quart(k))
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.drawCircle(0, 0, r, paint(rgb, smooth(k * 2) * a))
    tick(c, 0, 0, r, WHITE, clamp(k * 1.5 - 0.3))
    c.restore()


def x_disc(c, cx, cy, r, k, a=1.0):
    """a red disc with a white ✗"""
    if k <= 0:
        return
    s = lerp(1.25, 1.0, ease_out_quart(k))
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.drawCircle(0, 0, r, paint(RED, smooth(k * 2) * a))
    for i, (p0, p1) in enumerate((((-1, -1), (1, 1)), ((1, -1), (-1, 1)))):
        p = skia.Path()
        p.moveTo(p0[0] * r * 0.36, p0[1] * r * 0.36)
        p.lineTo(p1[0] * r * 0.36, p1[1] * r * 0.36)
        draw_on(c, p, stroke(WHITE, r * 0.2, a), clamp(k * 2.5 - 0.4 - i * 0.5))
    c.restore()


def sprite_at(name, size, shadow=True):
    return lambda cc: draw_sprite(cc, name, 0, 0, size, shadow=shadow)


def toggle(c, x, y, h, on, a=1.0, on_rgb=ACCENT, off_rgb=BAR_GREY):
    """a switch, x/y = its left/top; on in 0..1"""
    w = h * 1.75
    c.drawRRect(rrect(x, y, w, h, h / 2), paint(mix(off_rgb, on_rgb, on), a))
    c.drawCircle(x + lerp(h / 2, w - h / 2, smooth(on)), y + h / 2, h * 0.4, paint(WHITE, a))


def glide(t, pts, arc=0.14):
    """(t, x, y) keys -> (x, y): eased between keys on a small upward arc, held at both ends"""
    if t <= pts[0][0]:
        return pts[0][1], pts[0][2]
    for (t0, x0, y0), (t1, x1, y1) in zip(pts, pts[1:]):
        if t < t1:
            e = ease_in_out((t - t0) / (t1 - t0))
            d = math.hypot(x1 - x0, y1 - y0)
            return lerp(x0, x1, e), lerp(y0, y1, e) - math.sin(math.pi * e) * d * arc
    return pts[-1][1], pts[-1][2]


def press_at(t, clicks, dur=0.16):
    return 1 - 0.16 * max([bump(t, tc, 1, dur) for tc in clicks] + [0])


def cl_cursor(c, x, y, a=1.0, press=1.0, tag=True, rgb=ACCENT, s=8.6):
    """Claude's cursor: the arrow in Claude orange with a "Claude" name tag"""
    if a <= 0.002:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * press, s * press)
    c.save()
    c.translate(0.35, 0.9)
    c.drawPath(CUR_PATH, paint((0, 0, 0), 0.32 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.9)))
    c.restore()
    c.drawPath(CUR_PATH, paint(WHITE, a, Style=skia.Paint.kStroke_Style, StrokeWidth=2.4, StrokeJoin=skia.Paint.kRound_Join))
    c.drawPath(CUR_PATH, paint(rgb, a))
    c.restore()
    if tag:
        tw_ = tw("Claude", "uisb", 54) + 70
        x0, y0 = x + 110 * s / 8.6, y + 150 * s / 8.6
        c.drawRRect(rrect(x0, y0, tw_, 92, 46), paint(rgb, a))
        text(c, "Claude", x0 + 35, y0 + 66, "uisb", 54, WHITE, a)


def click_rings(c, x, y, t, clicks, rgb=ACCENT):
    for tc in clicks:
        ring_burst(c, x, y, t, tc, 26, 120, rgb, 0.4)


def arrow(c, x0, y0, x1, y1, k, rgb=MUTED, sw=10, a=1.0, head=34):
    """a straight arrow drawn on from (x0, y0)"""
    if k <= 0:
        return
    e = ease_out(k)
    xe, ye = lerp(x0, x1, e), lerp(y0, y1, e)
    c.drawLine(x0, y0, xe, ye, stroke(rgb, sw, a))
    d = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    ha = a * smooth((k - 0.5) * 3)
    if ha > 0:
        p = skia.Path()
        p.moveTo(xe, ye)
        p.lineTo(xe - ux * head - uy * head * 0.7, ye - uy * head + ux * head * 0.7)
        p.moveTo(xe, ye)
        p.lineTo(xe - ux * head + uy * head * 0.7, ye - uy * head - ux * head * 0.7)
        c.drawPath(p, stroke(rgb, sw, ha))


def path_arrow(c, pts, k, rgb=ACCENT, sw=12, a=1.0, head=40, r=80):
    """an arrow along a polyline with rounded corners, drawn on by k"""
    if k <= 0:
        return
    p = skia.Path()
    p.moveTo(*pts[0])
    for (xa, ya), (xb, yb), (xc, yc) in zip(pts, pts[1:], pts[2:]):
        d1, d2 = math.hypot(xb - xa, yb - ya), math.hypot(xc - xb, yc - yb)
        rr = min(r, d1 / 2, d2 / 2)
        p.lineTo(xb - (xb - xa) / d1 * rr, yb - (yb - ya) / d1 * rr)
        p.quadTo(xb, yb, xb + (xc - xb) / d2 * rr, yb + (yc - yb) / d2 * rr)
    p.lineTo(*pts[-1])
    draw_on(c, p, stroke(rgb, sw, a), ease_in_out(k))
    if k > 0.96:
        (xa, ya), (xb, yb) = pts[-2], pts[-1]
        d = math.hypot(xb - xa, yb - ya)
        ux, uy = (xb - xa) / d, (yb - ya) / d
        q = skia.Path()
        q.moveTo(xb - ux * head - uy * head * 0.7, yb - uy * head + ux * head * 0.7)
        q.lineTo(xb, yb)
        q.lineTo(xb - ux * head + uy * head * 0.7, yb - uy * head - ux * head * 0.7)
        c.drawPath(q, stroke(rgb, sw, a * smooth((k - 0.96) / 0.04)))


def role_tile(c, s, label, icon_name, dim=0.0, done=0.0, lit=0.0):
    """1cld's profession tile centred on (0, 0)"""
    w, h = s, s * 1.14
    r = s * 0.16
    x, y = -w / 2, -h / 2
    soft_shadow(c, x, y, w, h, r, a=0.16, sigma=s * 0.07, dy=s * 0.035)
    c.drawRRect(rrect(x, y, w, h, r), paint(mix(mix(WHITE, PEACH, lit * 0.5), (236, 246, 239), done * 0.6)))
    c.drawRRect(rrect(x, y, w, h, r), stroke(mix(mix(HAIR, ACCENT, lit), GREEN, done * 0.8), max(3, s * 0.008 + 3 * lit)))
    rgb = mix(INK, MUTED, dim)
    icon(c, icon_name, 0, y + h * 0.40, s * 0.42, mix(rgb, ACCENT, lit), sw=1.7)
    size = max(s * 0.15, 52)
    while tw(label, "uisb", size) > w * 0.9 and size > 8:
        size *= 0.94
    ctext(c, label, 0, y + h * 0.82, "uisb", size, mix(INK, GREY, dim))
    if done > 0:
        done_disc(c, x + w - s * 0.02, y + s * 0.02, s * 0.11, done)


def check_chip(c, cx, cy, s, icon_name, done, size=64):
    """a white chip that turns green-edged with a ✓ when done"""
    w = chip(c, cx, cy, s, size, INK, mix(WHITE, (236, 246, 239), done), icon_name, border=mix(HAIR, GREEN, done))
    done_disc(c, cx + w / 2 - 6, cy - size * 0.95 + 6, size * 0.48, done)
    return w


def steps_chip(c, cx, cy, n, t, strike=0.0, a=1.0):
    """'Siz: N qadam' with the user icon; the number bumps when it changes"""
    s = f"Siz: {n} qadam"
    sc = 1 + max([bump(t, tt, 0.08, 0.3) for tt in STEPS_AT] + [0])
    c.save()
    c.translate(cx, cy)
    c.scale(sc, sc)
    dim = 0.45 * smooth((strike - 0.6) / 0.4) if strike > 0 else 0.0
    if dim > 0:
        c.saveLayerAlpha(None, int(255 * (1 - dim)))
    w = chip(c, 0, 0, s, 72, INK, WHITE, "user", a=a)
    if dim > 0:
        c.restore()
    if strike > 0:
        k = clamp(strike / 0.5)
        c.drawLine(-w / 2 - 20, 10, -w / 2 - 20 + (w + 40) * ease_out(k), -10, stroke(RED, 14, a))
    c.restore()


def steps_now(t):
    return sum(1 for tt in STEPS_AT if t >= tt)


# ---------------------------------------------------------------- drawn things: a computer, a generic app, Premiere, Meta, an error
BEZEL = (38, 38, 40)
STAND = (206, 201, 191)
DESK = (236, 233, 224)          # the desktop on the screen
DARK_SCR = (58, 58, 60)


def screen_rect(m):
    x, y, w, h = m
    return x + 40, y + 40, w - 80, h - 80


def monitor(c, m, scr_rgb=DESK):
    x, y, w, h = m
    cx = x + w / 2
    c.drawRRect(rrect(cx - 110, y + h - 20, 220, 170, 20), paint(STAND))
    c.drawRRect(rrect(cx - 340, y + h + 130, 680, 50, 25), paint(STAND))
    soft_shadow(c, x, y, w, h, 50, a=0.22)
    c.drawRRect(rrect(x, y, w, h, 50), paint(BEZEL))
    sx, sy, sw, sh = screen_rect(m)
    c.drawRRect(rrect(sx, sy, sw, sh, 18), paint(scr_rgb))


def screen_frame(c, m, k, a=1.0):
    """the orange frame round the whole monitor while Claude is at the controls"""
    if k <= 0:
        return
    x, y, w, h = m
    p = skia.Path()
    p.addRRect(rrect(x - 26, y - 26, w + 52, h + 52, 70))
    draw_on(c, p, stroke(ACCENT, 16, a), ease_in_out(k))


def win_shadow(c, w, h, r=26):
    soft_shadow(c, 0, 0, w, h, r, a=0.22, sigma=34, dy=14)


def app_generic(c, w, h, prog=0.0, red=0.0):
    """a plain light program window in local coordinates: title bar, sidebar, skeleton content, a progress bar"""
    win_shadow(c, w, h)
    c.drawRRect(rrect(0, 0, w, h, 26), paint(WHITE))
    c.save()
    c.clipRRect(rrect(0, 0, w, h, 26), True)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, w, 100), paint(CREAM_2))
    for i in range(3):
        c.drawCircle(60 + i * 56, 50, 17, paint(BAR_GREY))
    c.drawRRect(rrect(w / 2 - 220, 36, 440, 28, 14), paint(SKEL))
    c.drawRect(skia.Rect.MakeXYWH(0, 100, w * 0.22, h - 100), paint(CREAM))
    for i in range(5):
        c.drawRRect(rrect(50, 170 + i * 95, w * 0.22 - 100, 34, 17), paint(SKEL))
    x0 = w * 0.22 + 70
    for i, lw in enumerate([0.55, 0.9, 0.8, 0.86, 0.5]):
        c.drawRRect(rrect(x0, 180 + i * 90, (w - x0 - 70) * lw, 38, 19), paint(SKEL))
    by = h - 150
    c.drawRRect(rrect(x0, by, w - x0 - 70, 50, 25), paint(CREAM_2))
    if prog > 0:
        c.drawRRect(rrect(x0, by, max(50, (w - x0 - 70) * prog), 50, 25), paint(mix(ACCENT, RED, red)))
    c.restore()
    c.drawRRect(rrect(0, 0, w, h, 26), stroke(HAIR, 3))


PR_BG, PR_BAR, PR_PANEL, PR_DEEP = (30, 30, 33), (20, 20, 22), (42, 42, 46), (16, 16, 18)
PR_VID, PR_AUD, PR_HEAD = (128, 150, 222), (86, 168, 122), (72, 140, 255)


def pr_buttons(w, h):
    """the three toolbar buttons of the Premiere window (local centres)"""
    tb = h * 0.11
    bs = tb * 0.72
    return [(w - 60 - bs / 2 - i * (bs + 26), tb / 2) for i in (2, 1, 0)], bs


def pr_editor(c, w, h, ph=0.12, pressed=(), t=0.0):
    """Premiere's own dark editor (local coords): title bar with the Pr mark, source + program monitors, a timeline of clips"""
    win_shadow(c, w, h)
    c.drawRRect(rrect(0, 0, w, h, 26), paint(PR_BG))
    c.save()
    c.clipRRect(rrect(0, 0, w, h, 26), True)
    tb = h * 0.11
    c.drawRect(skia.Rect.MakeXYWH(0, 0, w, tb), paint(PR_BAR))
    draw_sprite(c, "premiere", 30 + tb * 0.36, tb / 2, tb * 0.66, shadow=False)
    text(c, "Premiere Pro", 50 + tb * 0.72, tb / 2 + tb * 0.18, "uisb", tb * 0.5, (214, 214, 220))
    (b_xy, bs) = pr_buttons(w, h)
    for (bx, by_), ic, tp in zip(b_xy, ("scissors", "pencil", "send"), list(pressed) + [None] * 3):
        lit = smooth((t - tp) / 0.15) if tp is not None else 0.0
        c.drawRRect(rrect(bx - bs / 2, by_ - bs / 2, bs, bs, bs * 0.24), paint(mix((52, 52, 58), ACCENT, lit)))
        icon(c, ic, bx, by_, bs * 0.58, mix((210, 210, 216), WHITE, lit), sw=2.0)
    g = w * 0.014
    pw = (w - 3 * g) / 2
    py, phh = tb + g, h * 0.45
    c.drawRRect(rrect(g, py, pw, phh, 12), paint(PR_PANEL))
    for i, lw in enumerate([0.5, 0.8, 0.65, 0.72]):
        c.drawRRect(rrect(g + pw * 0.08, py + phh * (0.2 + i * 0.17), pw * 0.8 * lw, phh * 0.07, phh * 0.035), paint((66, 66, 72)))
    mx = 2 * g + pw
    c.drawRRect(rrect(mx, py, pw, phh, 12), paint(PR_DEEP))
    fw, fh = pw * 0.8, pw * 0.8 * 9 / 16
    fh = min(fh, phh * 0.82)
    fx, fy = mx + (pw - fw) / 2, py + (phh - fh) / 2
    c.drawRRect(rrect(fx, fy, fw, fh, 6), paint((70, 76, 92)))
    c.drawRRect(rrect(fx, fy + fh * 0.62, fw, fh * 0.38, 6), paint((88, 98, 84)))
    c.drawCircle(fx + fw * 0.72, fy + fh * 0.3, fh * 0.12, paint((214, 186, 120)))
    ty = py + phh + g
    th = h - ty - g
    c.drawRRect(rrect(g, ty, w - 2 * g, th, 12), paint(PR_PANEL))
    rx0, rx1 = g + w * 0.08, w - 2 * g
    c.drawRect(skia.Rect.MakeXYWH(rx0, ty + th * 0.04, rx1 - rx0, th * 0.1), paint((52, 52, 58)))
    for i in range(16):
        x = lerp(rx0, rx1, i / 16)
        c.drawLine(x, ty + th * 0.08, x, ty + th * 0.14, stroke((110, 110, 118), 2))
    tracks = [(PR_VID, [(0.0, 0.22), (0.24, 0.3), (0.56, 0.18)]), (PR_VID, [(0.1, 0.16), (0.62, 0.24)]),
              (PR_AUD, [(0.0, 0.5), (0.52, 0.4)]), (PR_AUD, [(0.18, 0.34)])]
    for j, (rgb, clips) in enumerate(tracks):
        yy = ty + th * (0.2 + j * 0.19)
        c.drawRRect(rrect(g + w * 0.012, yy, w * 0.05, th * 0.15, 6), paint((60, 60, 66)))
        for s0, ln in clips:
            c.drawRRect(rrect(lerp(rx0, rx1, s0), yy, (rx1 - rx0) * ln - 6, th * 0.15, 6), paint(rgb))
    hx = lerp(rx0, rx1, ph)
    c.drawLine(hx, ty + th * 0.04, hx, ty + th * 0.97, stroke(PR_HEAD, 4))
    c.drawRRect(rrect(hx - 14, ty + th * 0.02, 28, th * 0.1, 6), paint(PR_HEAD))
    c.restore()


META_BLUE = (8, 102, 255)


def meta_page(c, w, h, fill=1.0, on=0.0, err=0.0, t=0.0):
    """a Meta ads page rebuilt flat (local coords): title bar with the Meta mark, left nav, three campaign rows with switches"""
    win_shadow(c, w, h)
    c.drawRRect(rrect(0, 0, w, h, 26), paint(WHITE))
    c.save()
    c.clipRRect(rrect(0, 0, w, h, 26), True)
    tb = 110
    c.drawRect(skia.Rect.MakeXYWH(0, 0, w, tb), paint((244, 246, 249)))
    c.drawLine(0, tb, w, tb, stroke((226, 230, 236), 3))
    if fill > 0:
        draw_sprite(c, "meta", 110, tb / 2, 110, a=fill, shadow=False)
        text(c, "Meta", 190, tb / 2 + 22, "uisb", 62, INK, fill)
    else:
        c.drawRRect(rrect(60, tb / 2 - 16, 300, 32, 16), paint(SKEL))
    nw = 150
    c.drawRect(skia.Rect.MakeXYWH(0, tb, nw, h - tb), paint((248, 249, 251)))
    for i in range(5):
        c.drawRRect(rrect(nw / 2 - 34, tb + 60 + i * 120, 68, 68, 18), paint(mix(SKEL, (214, 226, 246), fill)))
    x0 = nw + 70
    c.drawRRect(rrect(x0, tb + 60, 520, 44, 22), paint(SKEL))
    bw = 170
    c.drawRRect(rrect(w - 70 - bw, tb + 40, bw, 86, 22), paint(mix(SKEL, META_BLUE, fill)))
    if fill > 0:
        icon(c, "plus", w - 70 - bw / 2, tb + 83, 56, WHITE, fill, sw=2.6)
    ry = tb + 180
    if err > 0:
        e = ease_out_quart(err)
        c.drawRRect(rrect(x0, ry, w - x0 - 70, 150 * e, 24), paint((253, 236, 235), smooth(err * 2)))
        c.drawRRect(rrect(x0, ry, w - x0 - 70, 150 * e, 24), stroke((240, 180, 176), 3, smooth(err * 2)))
        x_disc(c, x0 + 80, ry + 75 * e, 42, err)
        text(c, "Xatolik", x0 + 150, ry + 98 * e, "uisb", 66, RED, smooth(err * 2))
        c.drawRRect(rrect(x0 + 430, ry + 58 * e, w - x0 - 600, 34, 17), paint((244, 200, 196), smooth(err * 2)))
        ry += 180 * e
    c.drawLine(x0, ry + 20, w - 70, ry + 20, stroke((226, 230, 236), 3))
    for i in range(3):
        y = ry + 60 + i * 190
        ra = 1.0
        sk = mix(SKEL, (232, 236, 242), 0.3)
        tog = smooth((t - P4_WORK - i * 0.12) / 0.25) * on if on > 0 else 0.0
        toggle(c, x0, y + 30, 66, tog, ra, on_rgb=META_BLUE)
        c.drawRRect(rrect(x0 + 170, y + 22, 520, 40, 20), paint(sk, ra))
        c.drawRRect(rrect(x0 + 170, y + 88, 300, 30, 15), paint(SKEL, ra * 0.8))
        for j in range(3):
            c.drawRRect(rrect(x0 + 900 + j * 260, y + 44, 170, 40, 20), paint(mix(SKEL, (214, 226, 246), fill * 0.6), ra))
    c.restore()
    c.drawRRect(rrect(0, 0, w, h, 26), stroke((222, 226, 232), 3))


def err_dialog(c, k):
    """the error card (centred on 0, 0): red ✗, "Xatolik", two skeleton lines (no made-up message)"""
    if k <= 0:
        return
    w, h = 980, 430
    x, y = -w / 2, -h / 2
    soft_shadow(c, x, y, w, h, 40, a=0.26, sigma=40, dy=18)
    c.drawRRect(rrect(x, y, w, h, 40), paint(WHITE))
    c.drawRRect(rrect(x, y, w, h, 40), stroke((240, 190, 186), 4))
    x_disc(c, x + 150, y + 150, 80, clamp(k * 1.2))
    text(c, "Xatolik", x + 270, y + 185, "uisb", 104, RED)
    c.drawRRect(rrect(x + 80, y + 280, w - 160, 38, 19), paint((244, 206, 202)))
    c.drawRRect(rrect(x + 80, y + 345, (w - 160) * 0.6, 38, 19), paint((246, 220, 216)))


def show_k(t, t0, t1=None, dur=0.35, out=0.35):
    k = smooth((t - t0) / dur)
    if t1 is not None:
        k *= 1 - smooth((t - t1) / out)
    return k


def pop_in(c, cx, cy, k, fn):
    """fn(c) centred on (cx, cy), fading + scaling in with k"""
    if k <= 0.002:
        return
    c.save()
    c.translate(cx, cy + (1 - ease_out_quart(k)) * 40)
    s = lerp(0.94, 1.0, ease_out_quart(k))
    c.scale(s, s)
    if k < 0.999:
        c.saveLayerAlpha(None, int(255 * smooth(k * 1.5)))
    fn(c)
    if k < 0.999:
        c.restore()
    c.restore()


def thumb_pr(c, cx, cy, w, t=0.0):
    """a screenshot of the broken Premiere window: the editor small, the error on it, a white edge"""
    s = w / 1400
    h = 820 * s
    c.save()
    c.translate(cx - w / 2, cy - h / 2)
    c.drawRRect(rrect(-8, -8, w + 16, h + 16, 18), paint(WHITE))
    c.scale(s, s)
    pr_editor(c, 1400, 820, 0.5)
    c.translate(700, 410)
    c.scale(1.05, 1.05)
    err_dialog(c, 1.0)
    c.restore()


def thumb_meta(c, cx, cy, w):
    s = w / 2020
    h = 1120 * s
    c.save()
    c.translate(cx - w / 2, cy - h / 2)
    c.drawRRect(rrect(-8, -8, w + 16, h + 16, 18), paint(WHITE))
    c.scale(s, s)
    meta_page(c, 2020, 1120, 1.0, 1.0, 1.0, 999)
    c.restore()


def flash(c, x, y, w, h, t, t0, r=30):
    k = (t - t0) / 0.32
    if 0 <= k < 1:
        c.drawRRect(rrect(x, y, w, h, r), paint(WHITE, 0.9 * (1 - k) ** 1.5))


def fly(c, t, t0, dur, p0, p1, w0, w1, fn, arc=180):
    """fn(c, cx, cy, w) carried from p0 to p1 on an arc; returns True once it has landed"""
    k = (t - t0) / dur
    if k <= 0:
        return False
    if k >= 1:
        return True
    e = ease_in_out(k)
    x, y = lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e) - math.sin(math.pi * e) * arc
    fn(c, x, y, lerp(w0, w1, e))
    return False


# ---------------------------------------------------------------- P1: Claude at the controls
PC1 = (1380, 230, 2260, 1330)
FOLDER_XY = (1640, 430)
DOCK_X = [2300, 2510, 2720]
DOCK_Y = 1400
DOCK_APPS = ["meta", "youtube", "premiere"]
FILES_WIN = (1560, 420, 940, 600)
PR1_WIN = (2040, 330, 1420, 830)
PR1_BTN, PR1_BS = pr_buttons(PR1_WIN[2], PR1_WIN[3])
PR1_BTN = [(PR1_WIN[0] + bx, PR1_WIN[1] + by) for bx, by in PR1_BTN]
P1_PATH = [(P1_GO, 930, 870), (2.50, FOLDER_XY[0] + 20, FOLDER_XY[1] + 20), (3.70, FOLDER_XY[0] + 20, FOLDER_XY[1] + 20),
           (P1_HOVER[0], DOCK_X[0], DOCK_Y), (P1_HOVER[1], DOCK_X[1], DOCK_Y), (P1_HOVER[2], DOCK_X[2], DOCK_Y),
           (P1_OPEN + 0.05, DOCK_X[2], DOCK_Y)] + [
    (tc - 0.06, bx, by) for tc, (bx, by) in zip(P1_CLICKS, PR1_BTN)] + [(P1_CLICKS[-1] + 0.3, PR1_BTN[2][0] + 30, PR1_BTN[2][1] + 60)]
P1_DOWN = [P1_FILES, P1_FILES + 0.14, P1_OPEN] + P1_CLICKS
P1_CHIPS = [(1880, "Fayllar", "folder", P1_FILES, P1_FILES_OK), (2510, "Ilovalar", "layout-template", P1_APPS, P1_OPEN + 0.12),
            (3140, "Tugmalar", "mouse-pointer-2", P1_BTNS, P1_CLICKS[-1] + 0.12)]


def files_window(c, t):
    x, y, w, h = FILES_WIN
    c.save()
    c.translate(x, y)
    win_shadow(c, w, h)
    c.drawRRect(rrect(0, 0, w, h, 26), paint(WHITE))
    c.drawRRect(rrect(0, 0, w, 100, 26), paint(CREAM_2))
    c.drawRect(skia.Rect.MakeXYWH(0, 60, w, 40), paint(CREAM_2))
    folder(c, 80, 50, 64)
    text(c, "Fayllar", 135, 72, "uisb", 58, INK)
    c.drawRRect(rrect(0, 0, w, h, 26), stroke(HAIR, 3))
    for i, ext in enumerate(["PDF", "DOCX", "XLSX", "TXT"]):
        k = show_k(t, P1_FILES + 0.2 + i * 0.08, None, 0.3)
        pop_in(c, 135 + i * 223, 330, k, lambda cc, ext=ext: file_icon(cc, 0, 0, 230, ext))
    c.restore()


def s_hook(c, t):
    page(c)
    put(c, t, P1_CL, 700, 960, sprite_at("claude", 520), 0.6)
    put(c, t, P1_CL + 0.1, 700, 1420, lambda cc: ctext(cc, "Claude", 0, 0, "serif", 150, INK), 0.6)
    m = PC1
    sx, sy, sw, sh = screen_rect(m)
    frame_k = clamp((t - P1_FRAME) / 0.7)

    def mon(cc):
        monitor(cc, m)
        cc.save()
        cc.clipRRect(rrect(sx, sy, sw, sh, 18), True)
        # the folder on the desktop
        lit = smooth((t - P1_FILES) / 0.15)
        fx, fy = FOLDER_XY
        cc.drawRRect(rrect(fx - 110, fy - 100, 220, 250, 30), paint(PEACH, 0.8 * lit))
        folder(cc, fx, fy, 150)
        ctext(cc, "Fayllar", fx, fy + 125, "uisb", 52, INK)
        # the dock
        cc.drawRRect(rrect(2150, DOCK_Y - 90, 720, 180, 46), paint(WHITE, 0.92))
        cc.drawRRect(rrect(2150, DOCK_Y - 90, 720, 180, 46), stroke(HAIR, 3))
        for i, (dx, name) in enumerate(zip(DOCK_X, DOCK_APPS)):
            h0 = P1_HOVER[i]
            up = smooth((t - h0) / 0.12) * (1 - smooth((t - h0 - 0.22) / 0.15)) if i < 2 else smooth((t - h0) / 0.12)
            draw_sprite(cc, name, dx, DOCK_Y - 22 * up, 120)
            cc.drawCircle(dx, DOCK_Y + 74, 8, paint(ACCENT, smooth((t - h0) / 0.15)))
        # the files window, then Premiere over it
        k = show_k(t, P1_FILES + 0.1, None, 0.3)
        fcx, fcy = FILES_WIN[0] + FILES_WIN[2] / 2, FILES_WIN[1] + FILES_WIN[3] / 2
        pop_in(cc, fcx, fcy, k, lambda c2: (c2.translate(-fcx, -fcy), files_window(c2, t)))
        k = show_k(t, P1_OPEN + 0.08, None, 0.3)
        if k > 0:
            x, y, w, h = PR1_WIN
            pop_in(cc, x + w / 2, y + h / 2, k, lambda c2: (c2.translate(-w / 2, -h / 2), pr_editor(c2, w, h, 0.3, P1_CLICKS, t)))
        cc.restore()
        for tc, (bx, by) in zip(P1_CLICKS, PR1_BTN):
            ring_burst(cc, bx, by, t, tc, 40, 130, ACCENT, 0.4)
        ring_burst(cc, FOLDER_XY[0], FOLDER_XY[1], t, P1_FILES, 40, 150, ACCENT, 0.4)
        ring_burst(cc, DOCK_X[2], DOCK_Y, t, P1_OPEN, 40, 130, ACCENT, 0.4)
        screen_frame(cc, m, frame_k)
    put_abs(c, t, P1_PC, m[0] + m[2] / 2, m[1] + m[3] / 2, mon, 0.6)

    def ctrl(cc):
        w = pill(cc, 0, 0, "Claude boshqaryapti", "uisb", 70, WHITE, ACCENT, pad=64)
        done_disc(cc, w / 2 + 30, -50, 52, clamp((t - P1_OK) / 0.3))
    put(c, t, P1_FRAME + 0.2, m[0] + m[2] / 2, m[1], ctrl, 0.5)
    for cx_, label, ic, t0, tdone in P1_CHIPS:
        put(c, t, t0, cx_, 1960, lambda cc, label=label, ic=ic, tdone=tdone: check_chip(cc, 0, 0, label, ic, clamp((t - tdone) / 0.3)), 0.5)
    if t >= P1_GO:
        x, y = glide(t, P1_PATH)
        cl_cursor(c, x, y, smooth((t - P1_GO) / 0.2), press_at(t, P1_DOWN))


# ---------------------------------------------------------------- F1: the lesson card (right of the head)
F1_X, F1_Y, F1_W, F1_H = 2560, 380, 1160, 700


def f1_card(c, t):
    if not (F1_IN <= t < 12.24):        # the jump cut is at frame 367 (12.2456)
        return

    def fn(cc):
        card(cc, F1_W, F1_H)
        text(cc, "D A R S", 70, 130, "uisb", 54, ACCENT)
        a, r, _ = enter(t, F1_NAME, 0.6)
        if a > 0:
            draw_sprite(cc, "claude", 140, 280 + r, 150, a, shadow=False)
            text(cc, "Computer Use", 245, 330 + r, "serif", 130, INK, a)
        a, r, _ = enter(t, F1_YANI, 0.6)
        if a > 0:
            cc.drawLine(70, 420, F1_W - 70, 420, stroke(HAIR, 3, a))
            icon(cc, "monitor", 125, 520 + r, 96, INK, a, sw=2.0)
            cl_cursor(cc, 140, 500 + r, a, 1.0, tag=False, s=3.2)
            text(cc, "Claude kompyuteringizni", 215, 515 + r, "uisb", 64, INK, a)
            text(cc, "toʻliq boshqaradi", 215, 600 + r, "uisb", 64, INK, a)
        done_disc(cc, F1_W - 95, 110, 56, clamp((t - F1_OK) / 0.3))
    shown(c, t, F1_IN, None, F1_X, F1_Y, F1_W, F1_H, fn)


# ---------------------------------------------------------------- F2: the question (left of the head)
F2_X, F2_Y, F2_W, F2_H = 160, 400, 1200, 640


def f2_card(c, t):
    if not (F2_IN <= t < B2[0] + TIN):
        return

    def fn(cc):
        card(cc, F2_W, F2_H)
        draw_sprite(cc, "claude", 125, 130, 120, shadow=False)
        text(cc, "Savol", 215, 152, "uisb", 62, GREY)
        for j, (s, t0) in enumerate(F2_Q):
            a, r, _ = enter(t, t0 - 0.04, 0.45)
            text(cc, s, 70, 365 + j * 175 + r * 0.6, "serif", 150, INK, a)
        k = clamp((t - F2_IN - 0.15) / 0.35)
        if k > 0:
            cc.save()
            cc.translate(F2_W - 125, 125)
            s = lerp(0.6, 1.0, ease_out_back(k, 1.4))
            cc.rotate(14 * math.sin((t - F2_IN) * 9) * math.exp(-(t - F2_IN) * 2.6))
            cc.scale(s, s)
            cc.drawCircle(0, 0, 86, paint(ACCENT, smooth(k * 2)))
            ctext(cc, "?", 0, 44, "serif", 130, WHITE, smooth(k * 2))
            cc.restore()
    shown(c, t, F2_IN, None, F2_X, F2_Y, F2_W, F2_H, fn)


# ---------------------------------------------------------------- P2: your day, one program, a problem; it becomes Premiere
PC2 = (1380, 420, 2260, 1200)
SIZ = (700, 1000)
APP2 = (1520, 540, 1980, 960)
DAY_W, DAY_H, DAY_GAP = 230, 190, 32
DAY_X = [2510 + (i - 3) * (DAY_W + DAY_GAP) for i in range(7)]


def day_tile(c, i, t):
    lit = smooth((t - P2_DAYS - 0.25 - i * 0.07) / 0.3)
    x, y = -DAY_W / 2, -DAY_H / 2
    soft_shadow(c, x, y, DAY_W, DAY_H, 40, a=0.14, sigma=26, dy=10)
    c.drawRRect(rrect(x, y, DAY_W, DAY_H, 40), paint(mix(WHITE, PEACH, lit)))
    c.drawRRect(rrect(x, y, DAY_W, DAY_H, 40), stroke(mix(HAIR, ACCENT, lit), 3 + 3 * lit))
    ctext(c, DAYS[i], 0, 36, "serif", 104, INK)


def s_day(c, t):
    page(c)
    put(c, t, P2_SIZ, *SIZ, lambda cc: role_tile(cc, 520, "Siz", "user"), 0.6)
    put(c, t, P2_MONT, SIZ[0], 1560, lambda cc: chip(cc, 0, 0, "Montajyor", 74, ACCENT, PEACH, "scissors", border=None, icon_rgb=ACCENT), 0.5)
    for i in range(7):
        put(c, t, P2_DAYS + i * 0.05, DAY_X[i], 240, lambda cc, i=i: day_tile(cc, i, t), 0.5)
    m = PC2
    sx, sy, sw, sh = screen_rect(m)

    def mon(cc):
        monitor(cc, m, mix(DARK_SCR, DESK, smooth((t - P2_ON) / 0.45)))
        cc.save()
        cc.clipRRect(rrect(sx, sy, sw, sh, 18), True)
        x, y, w, h = APP2
        ka = show_k(t, P2_APP, None, 0.35)
        kp = smooth((t - P2_PR) / 0.45)
        prog = 0.72 * ease_in_out((t - P2_WORK[0]) / (P2_WORK[1] - P2_WORK[0]))
        red = smooth((t - P2_STALL) / 0.3)
        if kp < 1:
            pop_in(cc, x + w / 2, y + h / 2, ka * (1 - kp), lambda c2: (c2.translate(-w / 2, -h / 2), app_generic(c2, w, h, prog, red)))
        if kp > 0:
            ph = 0.1 + 0.5 * clamp((t - P2_PR - 0.5) / (P2_ERR2 - P2_PR - 0.5))
            pop_in(cc, x + w / 2, y + h / 2, kp, lambda c2: (c2.translate(-w / 2, -h / 2), pr_editor(c2, w, h, ph)))
        cc.restore()
        k1 = show_k(t, P2_ERR, P2_CLEAR, 0.35, 0.35)
        pop_in(cc, x + w / 2, y + h / 2, k1, lambda c2: err_dialog(c2, clamp((t - P2_ERR) / 0.4)))
        k2 = show_k(t, P2_ERR2, None, 0.35)
        pop_in(cc, x + w / 2, y + h / 2, k2, lambda c2: err_dialog(c2, clamp((t - P2_ERR2) / 0.4)))
    put_abs(c, t, P2_PC, m[0] + m[2] / 2, m[1] + m[3] / 2, mon, 0.6)
    put(c, t, P2_APP + 0.1, 2510, 1975, lambda cc: chip(cc, 0, 0, "1 ta dastur", 68, INK, WHITE, "layout-template"), 0.5)


# ---------------------------------------------------------------- P3: what we do by hand, as a loop
N1 = (630, 1040, 600, 600)       # Muammo (cx, cy, w, h)
N2 = (1430, 1040, 600, 600)      # Screenshot
NY = (2320, 710, 780, 380)       # YouTube
NA = (2320, 1310, 780, 500)      # AI chat
N4 = (3210, 1040, 600, 600)      # Oʻzingiz
COUNT_XY = (3290, 330)


def node_card(c, n, lit=0.0):
    cx, cy, w, h = n
    x, y = cx - w / 2, cy - h / 2
    soft_shadow(c, x, y, w, h, 46, a=0.15, sigma=34, dy=14)
    c.drawRRect(rrect(x, y, w, h, 46), paint(mix(WHITE, PEACH, lit * 0.45)))
    c.drawRRect(rrect(x, y, w, h, 46), stroke(mix(HAIR, ACCENT, lit), 3 + 4 * lit))


def lit_for(t, t0, t1=None):
    k = smooth((t - t0) / 0.25)
    if t1 is not None:
        k *= 1 - smooth((t - t1) / 0.4)
    return k


def s_loop(c, t):
    page(c)
    put(c, t, P3_HEAD, W / 2, 380, lambda cc: ctext(cc, "Biz nima qilamiz?", 0, 0, "serif", 150, INK), 0.6)
    put(c, t, P3_SHOT, *COUNT_XY, lambda cc: steps_chip(cc, 0, 0, steps_now(t), t), 0.5)
    # Muammo: the broken Premiere window
    def muammo(cc):
        node_card(cc, N1)
        thumb_pr(cc, N1[0], N1[1] - 60, 440)
        ctext(cc, "Muammo", N1[0], N1[1] + 235, "uisb", 66, RED)
        flash(cc, N1[0] - N1[2] / 2, N1[1] - N1[3] / 2, N1[2], N1[3], t, P3_SHOT, 46)
    put_abs(c, t, P3_PUSH + 0.15, N1[0], N1[1], muammo, 0.6)
    # the arrows
    arrow(c, 950, 1040, 1110, 1040, clamp((t - P3_SHOT + 0.25) / 0.35))
    arrow(c, 1750, 960, 1910, 790, clamp((t - P3_YT + 0.25) / 0.35))
    arrow(c, 1750, 1120, 1910, 1270, clamp((t - P3_AI + 0.25) / 0.35))
    arrow(c, 2730, 790, 2890, 960, clamp((t - P3_SELF + 0.25) / 0.35))
    arrow(c, 2730, 1280, 2890, 1120, clamp((t - P3_SELF + 0.25) / 0.35))
    put(c, t, P3_YOKI, NY[0], 1000, lambda cc: ctext(cc, "yoki", 0, 20, "uisb", 62, GREY), 0.4)
    # Screenshot
    shot_landed = t >= P3_SHOT + 0.7

    def shot(cc):
        node_card(cc, N2, lit_for(t, P3_SHOT, P3_YT))
        icon(cc, "camera", N2[0], N2[1] - 170, 150, INK, sw=1.8)
        if shot_landed:
            thumb_pr(cc, N2[0], N2[1] + 40, 300)
        ctext(cc, "Screenshot", N2[0], N2[1] + 235, "uisb", 66, INK)
    put_abs(c, t, P3_SHOT - 0.05, N2[0], N2[1], shot, 0.6)
    # YouTube
    def yt(cc):
        node_card(cc, NY, lit_for(t, P3_YT, P3_AI))
        draw_sprite(cc, "youtube", NY[0] - 230, NY[1] - 60, 170)
        text(cc, "YouTube", NY[0] - 110, NY[1] - 32, "uisb", 74, INK)
        cc.drawRRect(rrect(NY[0] - 320, NY[1] + 50, 640, 90, 45), paint(CREAM_2))
        icon(cc, "search", NY[0] - 260, NY[1] + 95, 54, GREY, sw=2.2)
        cc.drawRRect(rrect(NY[0] - 200, NY[1] + 81, 300, 28, 14), paint(SKEL))
    put_abs(c, t, P3_YT - 0.05, NY[0], NY[1], yt, 0.6)
    # AI chat: the screenshot is given to it, the question types
    gave = t >= P3_GIVE + 0.5

    def ai(cc):
        node_card(cc, NA, lit_for(t, P3_AI, P3_SELF))
        icon(cc, "bot", NA[0] - 300, NA[1] - 168, 84, INK, sw=2.0)
        text(cc, "AI chat", NA[0] - 230, NA[1] - 142, "uisb", 70, INK)
        if gave:
            thumb_pr(cc, NA[0] - 230, NA[1] - 40, 200)
        typed = typed_at(" ".join(Q_TEXT), t, *P3_TYPE)
        if typed:
            l1 = typed[:len(Q_TEXT[0])]
            l2 = typed[len(Q_TEXT[0]) + 1:]
            cc.drawRRect(rrect(NA[0] - 350, NA[1] + 40, 700, 190, 36), paint(CREAM_2))
            text(cc, l1, NA[0] - 310, NA[1] + 115, "ui", 56, INK)
            if l2:
                text(cc, l2, NA[0] - 310, NA[1] + 190, "ui", 56, INK)
            if t < P3_TYPE[1] + 0.6 and int(t * 2.4) % 2 == 0:
                last = l2 if l2 else l1
                cx_ = NA[0] - 310 + tw(last, "ui", 56) + 8
                cc.drawRect(skia.Rect.MakeXYWH(cx_, NA[1] + (190 if l2 else 115) - 44, 6, 56), paint(ACCENT))
    put_abs(c, t, P3_AI - 0.05, NA[0], NA[1], ai, 0.6)
    # Oʻzingiz: you fix it yourself, one by one
    def self_(cc):
        node_card(cc, N4, lit_for(t, P3_SELF, P3_LOOP + 0.6))
        icon(cc, "wrench", N4[0], N4[1] - 175, 130, INK, sw=1.8)
        for j, tj in enumerate(P3_ONE):
            y = N4[1] - 50 + j * 85
            k = clamp((t - tj) / 0.3)
            cc.drawRRect(rrect(N4[0] - 200, y - 26, 52, 52, 14), paint(mix(WHITE, BAR_GREY, k)))
            cc.drawRRect(rrect(N4[0] - 200, y - 26, 52, 52, 14), stroke(BAR_GREY, 3))
            tick(cc, N4[0] - 174, y, 30, GREY, k)
            cc.drawRRect(rrect(N4[0] - 120, y - 16, [300, 240, 270][j], 32, 16), paint(SKEL))
        ctext(cc, "Oʻzingiz", N4[0], N4[1] + 235, "uisb", 66, INK)
        if t >= P3_SELF + 0.2:
            wob = t - P3_SELF
            draw_cursor(cc, N4[0] + 140 + 40 * math.sin(wob * 3.1), N4[1] - 40 + 70 * math.sin(wob * 1.7) + 50 * smooth(wob - 0.3), 6.0,
                        smooth((t - P3_SELF - 0.2) / 0.2))
    put_abs(c, t, P3_SELF - 0.05, N4[0], N4[1], self_, 0.6)
    # the screenshot flies from Muammo to Screenshot, then a copy into the AI chat
    fly(c, t, P3_SHOT + 0.1, 0.6, (N1[0], N1[1] - 60), (N2[0], N2[1] + 40), 440, 300, lambda cc, x, y, w: thumb_pr(cc, x, y, w), 200)
    fly(c, t, P3_GIVE - 0.1, 0.6, (N2[0], N2[1] + 40), (NA[0] - 230, NA[1] - 40), 300, 200, lambda cc, x, y, w: thumb_pr(cc, x, y, w), 160)
    # the way back to Muammo: a loop you go round by hand
    path_arrow(c, [(N4[0], N4[1] + 320), (N4[0], 1770), (N1[0], 1770), (N1[0], N1[1] + 320)], clamp((t - P3_LOOP) / 0.6))
    put(c, t, P3_LOOP + 0.45, W / 2, 1770, lambda cc: pill(cc, 0, 0, "1-marta", "uisb", 66, WHITE, INK, pad=56), 0.5)


# ---------------------------------------------------------------- P4: another field, the same loop
PROF_S, PROF_Y = 360, 470
PROF_X = [500, 920, 1340, 1760]
PROFS = [("Targetolog", "target"), ("Dizayner", "palette"), ("Buxgalter", "table"), ("Dasturchi", "square-terminal")]
META4 = (220, 800, 2020, 1120)
SN = (3050, 600, 900, 330)
AN = (3050, 1060, 900, 330)
YN = (3050, 1520, 900, 330)


def small_node(c, n, lit, draw_icon, label):
    cx, cy, w, h = n
    node_card(c, n, lit)
    draw_icon(c, cx - w / 2 + 130, cy)
    text(c, label, cx - w / 2 + 250, cy + 26, "uisb", 74, INK)


def s_meta(c, t):
    page(c)
    put(c, t, P4_SHOT - 0.05, *COUNT_XY, lambda cc: steps_chip(cc, 0, 0, steps_now(t), t), 0.5)
    for i, (label, ic) in enumerate(PROFS):
        t0 = P4_TGT if i == 0 else P4_OTHERS[i - 1]
        put(c, t, t0, PROF_X[i], PROF_Y, lambda cc, label=label, ic=ic, i=i:
            role_tile(cc, PROF_S, label, ic, dim=0.0 if i == 0 else 0.5, lit=smooth((t - P4_TGT - 0.2) / 0.3) if i == 0 else 0.0), 0.55)
    x, y, w, h = META4
    fill = smooth((t - P4_META) / 0.5)
    on = 1.0 if t >= P4_WORK else 0.0
    err = clamp((t - P4_ERR) / 0.45)

    def win(cc):
        cc.translate(x, y)
        meta_page(cc, w, h, fill, on, err, t)
        flash(cc, 0, 0, w, h, t, P4_SHOT, 26)
    put_abs(c, t, P4_APP, x + w / 2, y + h / 2, lambda cc: (cc.save(), win(cc), cc.restore()), 0.6)
    # the loop again, faster: its three places wait as dashed slots from the moment the window opens
    for j, (n, tn) in enumerate(((SN, P4_SHOT), (AN, P4_AI), (YN, P4_YT))):
        ga = enter(t, P4_APP + 0.3 + j * 0.08, 0.5)[0] * (1 - smooth((t - tn) / 0.3))
        if ga > 0:
            cx_, cy_, w_, h_ = n
            dashed_rrect(c, cx_ - w_ / 2, cy_ - h_ / 2, w_, h_, 46, MUTED, 6, ga)
            c.drawCircle(cx_ - w_ / 2 + 130, cy_, 52, paint(SKEL, ga))
            c.drawRRect(rrect(cx_ - w_ / 2 + 250, cy_ - 18, 360, 36, 18), paint(SKEL, ga))
    # the arrows
    arrow(c, 2260, 980, 2580, 660, clamp((t - P4_SHOT + 0.2) / 0.3))
    arrow(c, SN[0], SN[1] + 175, SN[0], AN[1] - 175, clamp((t - P4_AI + 0.2) / 0.3))
    arrow(c, AN[0], AN[1] + 175, AN[0], YN[1] - 175, clamp((t - P4_YT + 0.2) / 0.3))
    landed = t >= P4_SHOT + 0.7

    def sn(cc):
        small_node(cc, SN, lit_for(t, P4_SHOT, P4_AI), lambda c2, ix, iy: icon(c2, "camera", ix, iy, 110, INK, sw=1.8), "Screenshot")
        if landed:
            thumb_meta(cc, SN[0] + 330, SN[1], 170)
    put_abs(c, t, P4_SHOT - 0.05, SN[0], SN[1], sn, 0.5)
    put_abs(c, t, P4_AI - 0.05, AN[0], AN[1], lambda cc: small_node(cc, AN, lit_for(t, P4_AI, P4_YT),
            lambda c2, ix, iy: icon(c2, "bot", ix, iy, 110, INK, sw=1.8), "AI chat"), 0.5)
    put_abs(c, t, P4_YT - 0.05, YN[0], YN[1], lambda cc: small_node(cc, YN, lit_for(t, P4_YT, P4_LOOP + 0.8),
            lambda c2, ix, iy: draw_sprite(c2, "youtube", ix, iy, 130), "YouTube"), 0.5)
    fly(c, t, P4_SHOT + 0.1, 0.6, (x + w / 2, y + h / 2), (SN[0] + 330, SN[1]), 700, 170, lambda cc, xx, yy, ww: thumb_meta(cc, xx, yy, ww), 160)
    path_arrow(c, [(YN[0] - YN[2] / 2 - 20, YN[1]), (2260, YN[1])], clamp((t - P4_LOOP) / 0.4))
    put(c, t, P4_LOOP + 0.3, 2420, 1700, lambda cc: pill(cc, 0, 0, "2-marta", "uisb", 62, WHITE, INK, pad=50), 0.5)


# ---------------------------------------------------------------- P5: Claude does it itself
PC5 = (1240, 300, 2400, 1280)
PRW5 = (1340, 560, 1050, 615)      # the Premiere window (Pr local 1400 x 820 at 0.75)
MW5 = (2470, 580, 1050, 582)       # the Meta window (local 2020 x 1120 at 0.52)
CL5 = (620, 800)
P5_PATH = [(P5_GO, 860, 760), (P5_FIX[0] - 0.05, PRW5[0] + PRW5[2] / 2, PRW5[1] + PRW5[3] / 2 + 40),
           (P5_FIX[1] - 0.05, MW5[0] + MW5[2] / 2, MW5[1] + MW5[3] / 2 + 40), (P5_FIX[1] + 0.5, MW5[0] + MW5[2] / 2 + 60, MW5[1] + MW5[3] / 2 + 120)]


def s_claude(c, t):
    page(c)
    m = PC5
    sx, sy, sw, sh = screen_rect(m)

    def mon(cc):
        monitor(cc, m)
        cc.save()
        cc.clipRRect(rrect(sx, sy, sw, sh, 18), True)
        for (x, y, w, h), kind, tf in ((PRW5, "pr", P5_FIX[0]), (MW5, "meta", P5_FIX[1])):
            fixed = smooth((t - tf - 0.05) / 0.3)
            cc.save()
            cc.translate(x, y)
            if kind == "pr":
                cc.scale(w / 1400, w / 1400)
                pr_editor(cc, 1400, 820, 0.5 + 0.3 * clamp((t - tf) / 1.5) if t > tf else 0.5)
                pop_in(cc, 700, 410, 1 - fixed, lambda c2: err_dialog(c2, 1.0))
            else:
                cc.scale(w / 2020, w / 2020)
                meta_page(cc, 2020, 1120, 1.0, 1.0, 1 - fixed, 999)
            cc.restore()
        cc.restore()
        for (x, y, w, h), tf in ((PRW5, P5_FIX[0]), (MW5, P5_FIX[1])):
            fixed = clamp((t - tf - 0.05) / 0.3)
            if fixed < 1:
                x_disc(cc, x + w - 10, y + 10, 64, 1.0, 1 - smooth(fixed * 2))
            done_disc(cc, x + w - 10, y + 10, 64, fixed)
            ring_burst(cc, x + w / 2, y + h / 2 + 40, t, tf, 40, 140, ACCENT, 0.4)
        screen_frame(cc, m, clamp((t - P5_GO - 0.25) / 0.7))
    put_abs(c, t, P5_PC, m[0] + m[2] / 2, m[1] + m[3] / 2, mon, 0.6)
    put(c, t, P5_GO + 0.35, m[0] + m[2] / 2, m[1], lambda cc: pill(cc, 0, 0, "Claude boshqaryapti", "uisb", 70, WHITE, ACCENT, pad=64), 0.5)
    put(c, t, P5_CL, *CL5, sprite_at("claude", 460), 0.6)
    put(c, t, P5_CL + 0.1, CL5[0], CL5[1] + 360, lambda cc: ctext(cc, "Claude", 0, 0, "serif", 140, INK), 0.6)
    put(c, t, P5_PC + 0.1, CL5[0], 1560, lambda cc: steps_chip(cc, 0, 0, steps_now(t), t, max(0.0, t - P5_STRIKE) if t >= P5_STRIKE else 0.0), 0.5)
    put(c, t, P5_STRIKE + 0.15, CL5[0], 1790, lambda cc: chip(cc, 0, 0, "Claude oʻzi", 72, ACCENT, PEACH, "mouse-pointer-2", border=None, icon_rgb=ACCENT), 0.5)
    put(c, t, P5_OK, m[0] + m[2] / 2, 1950, lambda cc: chip(cc, 0, 0, "Hal qilindi", 80, WHITE, GREEN, "check", border=None, icon_rgb=WHITE), 0.5)
    if t >= P5_GO:
        x, y = glide(t, P5_PATH)
        cl_cursor(c, x, y, smooth((t - P5_GO) / 0.2), press_at(t, P5_FIX))


# ---------------------------------------------------------------- F3: the switch, off by default (right of the head)
F3_X, F3_Y, F3_W, F3_H = 2560, 380, 1160, 800
F3_TOG = (F3_W - 70 - 105 * 1.75, 468, 105)     # the switch: left, top, height (card-local)


def f3_card(c, t):
    if not (F3_IN <= t < B3[0] + TIN):
        return

    def fn(cc):
        card(cc, F3_W, F3_H)
        draw_sprite(cc, "claude", 125, 125, 120, shadow=False)
        text(cc, "Computer Use", 215, 160, "serif", 110, INK)
        a, r, _ = enter(t, F3_STEP, 0.5)
        if a > 0:
            cc.drawCircle(110, 305 + r, 46, paint(ACCENT, a))
            ctext(cc, "1", 110, 328 + r, "uisb", 62, WHITE, a)
            text(cc, "Birinchi qadam", 185, 328 + r, "uisb", 66, ACCENT, a)
        a, r, _ = enter(t, F3_ROW, 0.55)
        if a > 0:
            cc.drawRRect(rrect(50, 410 + r, F3_W - 100, 220, 36), paint(WHITE, a))
            cc.drawRRect(rrect(50, 410 + r, F3_W - 100, 220, 36), stroke(HAIR, 3, a))
            text(cc, "Enable computer use", 100, 500 + r, "uisb", 62, INK, a)
            cc.drawRRect(rrect(100, 545 + r, 520, 30, 15), paint(SKEL, a))
            tx, ty, th = F3_TOG
            toggle(cc, tx, ty + r, th, 0.0, a)
            # the ring pulses where you will turn it on
            if t >= F3_CUR + 0.4:
                ph = ((t - F3_CUR - 0.4) / 1.1) % 1.0
                cc.drawRRect(rrect(tx - 18 - 30 * ph, ty - 18 - 30 * ph, th * 1.75 + 36 + 60 * ph, th + 36 + 60 * ph, (th + 36) / 2 + 30 * ph),
                             stroke(ACCENT, 8, 0.9 * (1 - ph)))
        if t >= F3_CUR:
            tx, ty, th = F3_TOG
            x, y = glide(t, [(F3_CUR, F3_W - 120, F3_H + 40), (F3_CUR + 0.45, tx + th * 1.75 * 0.3, ty + th * 0.6)])
            draw_cursor(cc, x, y, 6.4, smooth((t - F3_CUR) / 0.2))
        a, r, _ = enter(t, F3_OFF, 0.5)
        if a > 0:
            pill(cc, F3_W / 2, 712 + r, "Odatiy holatda: oʻchiq", "uisb", 62, WHITE, GREY, pad=56, a=a)
    shown(c, t, F3_IN, None, F3_X, F3_Y, F3_W, F3_H, fn)


# ---------------------------------------------------------------- P6: English, then Russian (held to the end)
WIN_W, WIN_H, WIN_Y = 1640, 1250, 560
EN_X, RU_X = 230, 1970
D_BG, D_BAR, D_TXT, D_SUB, D_CHIP, D_OFF, D_BLUE, D_SKEL = (31, 31, 31), (24, 24, 24), (238, 238, 236), (165, 164, 160), (52, 52, 52), (84, 84, 84), (44, 122, 226), (58, 58, 58)
EN_TOG = (WIN_W - 90 - 112 * 1.75, 470, 112)     # local: the "Enable computer use" switch
RU_SLOT = (90, 900, 112 * 1.75, 112)            # local: where the Russian page's switch might be: unknown, a dashed "?"


def dark_window(c, w, h):
    win_shadow(c, w, h, 30)
    c.drawRRect(rrect(0, 0, w, h, 30), paint(D_BG))
    c.save()
    c.clipRRect(rrect(0, 0, w, h, 30), True)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, w, 110), paint(D_BAR))
    draw_sprite(c, "claude", 75, 55, 58, shadow=False)
    text(c, "Claude", 125, 74, "uisb", 54, D_SUB)
    for i in range(3):
        c.drawLine(w - 80 - i * 90 - 18, 55, w - 80 - i * 90 + 18, 55, stroke(D_SUB, 4))
    c.restore()


def en_page(c, t):
    dark_window(c, WIN_W, WIN_H)
    text(c, "Computer use", 90, 260, "uisb", 84, D_TXT)
    cw = tw("Local only", "uisb", 52) + 60
    x0 = 90 + tw("Computer use", "uisb", 84) + 36
    c.drawRRect(rrect(x0, 196, cw, 84, 42), paint(D_CHIP))
    text(c, "Local only", x0 + 30, 256, "uisb", 52, D_SUB)
    c.drawLine(90, 340, WIN_W - 90, 340, stroke((52, 52, 52), 3))
    text(c, "Enable computer use", 90, 520, "uisb", 70, D_TXT)
    for i, ln in enumerate(["Let Claude take control of your screen,", "mouse, and keyboard to work in the", "apps you allow."]):
        text(c, ln, 90, 605 + i * 72, "ui", 54, D_SUB)
    tx, ty, th = EN_TOG
    on = smooth((t - P6_ON) / 0.25)
    toggle(c, tx, ty, th, on, on_rgb=D_BLUE, off_rgb=D_OFF)
    for i, lw in enumerate([0.55, 0.42]):
        y = 900 + i * 150
        c.drawRRect(rrect(150, y, (WIN_W - 520) * lw, 40, 20), paint(D_SKEL))
        c.drawRRect(rrect(150, y + 62, (WIN_W - 520) * 0.8, 30, 15), paint((48, 48, 48)))


def ru_page(c, t):
    dark_window(c, WIN_W, WIN_H)
    c.drawRRect(rrect(90, 210, 560, 56, 28), paint(D_SKEL))
    c.drawLine(90, 340, WIN_W - 90, 340, stroke((52, 52, 52), 3))
    for i, lw in enumerate([0.7, 0.5, 0.62]):
        y = 430 + i * 150
        c.drawRRect(rrect(90, y, (WIN_W - 180) * lw, 44, 22), paint(D_SKEL))
        c.drawRRect(rrect(90, y + 66, (WIN_W - 180) * 0.85, 30, 15), paint((48, 48, 48)))
    x, y, w, h = RU_SLOT
    dashed_rrect(c, x, y, w, h, h / 2, (150, 150, 146), 6, 1.0, 22, 16)
    ctext(c, "?", x + w / 2, y + h / 2 + 34, "serif", 100, (190, 190, 186))
    c.drawRRect(rrect(x + w + 50, y + 30, 520, 44, 22), paint(D_SKEL))


def lang_head(c, n, label, num_rgb):
    c.drawCircle(0, 0, 62, paint(num_rgb))
    ctext(c, str(n), 0, 30, "uisb", 80, WHITE)
    text(c, label, 100, 32, "uisb", 90, INK)


def s_lang(c, t):
    page(c)
    put(c, t, P6_1, EN_X + 62, 400, lambda cc: lang_head(cc, 1, "English", ACCENT), 0.5)
    put(c, t, P6_2, RU_X + 62, 400, lambda cc: lang_head(cc, 2, "Русский", ACCENT), 0.5)
    put_abs(c, t, P6_EN, EN_X + WIN_W / 2, WIN_Y + WIN_H / 2, lambda cc: at(cc, EN_X, WIN_Y, 1.0, lambda c2: en_page(c2, t)), 0.6)
    put_abs(c, t, P6_RU, RU_X + WIN_W / 2, WIN_Y + WIN_H / 2, lambda cc: at(cc, RU_X, WIN_Y, 1.0, lambda c2: ru_page(c2, t)), 0.6)
    # the cursor turns the English switch on
    tx, ty, th = EN_TOG
    if t >= 79.75:
        x, y = glide(t, [(79.75, EN_X + WIN_W - 300, WIN_Y + WIN_H - 120), (P6_ON - 0.05, EN_X + tx + th * 1.2, WIN_Y + ty + th * 0.55),
                         (P6_ON + 0.6, EN_X + tx + th * 1.5, WIN_Y + ty + th * 1.4)])
        draw_cursor(c, x, y, 7.2, smooth((t - 79.75) / 0.2), press_at(t, [P6_ON]))
    ring_burst(c, EN_X + tx + th * 0.875, WIN_Y + ty + th / 2, t, P6_ON, 60, 170, D_BLUE, 0.4)
    # both places ring orange, then "≠" and "Joylashuvi ikki xil"
    k = clamp((t - P6_RING) / 0.5)
    if k > 0:
        for (x, y, w, h), t0 in (((EN_X + tx, WIN_Y + ty, th * 1.75, th), P6_RING), ((RU_X + RU_SLOT[0], WIN_Y + RU_SLOT[1], RU_SLOT[2], RU_SLOT[3]), P6_RING + 0.15)):
            kk = clamp((t - t0) / 0.5)
            p = skia.Path()
            p.addRRect(rrect(x - 24, y - 24, w + 48, h + 48, (h + 48) / 2))
            draw_on(c, p, stroke(ACCENT, 12), ease_in_out(kk))
    put(c, t, P6_NE, W / 2, WIN_Y + WIN_H / 2, lambda cc: (cc.drawCircle(0, 0, 100, paint(WHITE)), cc.drawCircle(0, 0, 100, stroke(HAIR, 4)),
                                                         ctext(cc, "≠", 0, 52, "serif", 170, ACCENT)), 0.5)
    put(c, t, P6_NE + 0.12, W / 2, 1985, lambda cc: chip(cc, 0, 0, "Joylashuvi ikki xil", 80, INK, WHITE, "settings-2"), 0.5)


# ---------------------------------------------------------------- frame
STRETCHES = [(B1, [(B1[0], s_hook)]),
             (B2, [(B2[0], s_day), (P3_PUSH, s_loop), (P4_PUSH, s_meta), (P5_PUSH, s_claude)]),
             (B3, [(B3[0], s_lang)])]


def face_overlays(c, t):
    f1_card(c, t)
    f2_card(c, t)
    f3_card(c, t)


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
            page(c)                     # under push_scenes: the strip between sliding scenes is never stale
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
        if i % 30 == 0:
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
