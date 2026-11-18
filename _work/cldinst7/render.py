"""cldinst7 (sources/cld+inst/cld+inst7.mp4, 39.97 s, 3840x2160 29.97 fps): how remote control eats the limit, and why it is worth it.

sam-styling (skills/sam-styling) on the kit in sam.py, at cldinst1 v2's slower pace. Plan and word times: motion_scenario.md,
transcript.txt. The frame code (soft, compose, base_face, ...) is cldinst1's.

  F    0.00-1.50    face
  PA   1.50-19.62   the browser's Meta page -> screenshot -> Claude -> "Testing" -> its cursor clicks -> screenshot again;
                    then the loop faster and faster while the Limit meter drains
  C    19.5-23.0    face punched in: "Shuning uchun aytib qoʻyaman"
  PB   23.00-28.35  the AI agent being built; "Birinchi marta"; a Limit card 100 % -> 0 % feeds it
  C    28.2-30.65   face punched in: "Lekin bu oʻshanga arziydi"
  PC   30.65-37.75  six months: AI agent built once, 0 every month; ChatPlace 200 ming every month
  FO   37.75-end    face: ChatPlace + "200 ming / oy" left of the head, struck, grey, crumbles; caption "... shartmas"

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
sys.path.insert(0, SP)
import sam                      # noqa: E402
from sam import *               # noqa: E402,F401,F403

SP = os.path.dirname(os.path.abspath(__file__))
sam.use(SP)
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/cld+inst/cld+inst7.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 1198
END = NFRAMES / FPS

# ================================================================ timeline (seconds; words from transcript.txt)
# ---- PA "Birinchi boʻlib, u oʻsha mana brauzerdagi mana shu page'ni koʻradi-yu, oʻziga rasmga tushirib oladi, qaysi tugmani bosish
#          kerakligini qaytib sunʼiy intellektga beradi."
PA = (1.50, 19.62)
BROWSER = 1.54                  # "brauzerdagi"
PAGE = 2.30                     # "page'ni"          the Meta page fills in
SHOT1 = 3.88                    # "tushirib"         flash, a copy lifts out
WHICH = [4.66, 4.94, 5.20]      # "qaysi tugmani bosish"   a dashed box per button
QMARK = 5.46                    # "kerakligini"
FLY1 = 6.30                     # "qaytib"           the copy flies to the AI
AI_IN = 6.58                    # "sunʼiy intellektga"
# "Sunʼiy intellekt aytadi: mana shu tugmani bos, misol uchun Testing degan tugmani bos deydi, keyin mishkani olib kelib, oʻsha
#  kursorini olib kelib, Testing'ni bosadi, yana qaytib skrinshot oladi."
SAYS = 8.36                     # "aytadi"
SAY_TYPE = (8.74, 9.58)         # "mana shu tugmani bos"
T_TESTING = 10.06               # "Testing"
CUR_GO = (11.64, 13.55)         # "keyin mishkani olib kelib, oʻsha kursorini olib kelib"
CLICK1 = 13.96                  # "bosadi"
SHOT2 = 15.14                   # "skrinshot"
# "Va shu holatda sizning limitingiz bir tez ketib qoladi, juda ham tez ketadi."
LOOP = [16.20, 16.78, 17.27, 17.68, 18.03, 18.33, 18.59, 18.82, 19.02, 19.20, 19.36]
LIMIT_IN = 17.11                # "limitingiz"
DRAIN = (16.20, 19.49)          # 100 % -> 4 %, faster and faster

# ---- C "Shuning uchun aytib qoʻyaman, agar siz mana shunaqa ..."
CAP1 = Caption([("Shuning", 20.31, 0), ("uchun", 20.51, 0), ("aytib", 21.01, 1), ("qoʻyaman", 21.15, 1)], t_out=22.45)

# ---- PB "... bot yaratmoqchi boʻlganingizda, birinchi martasida bitta limitingiz toʻliq ketib qoladi,"
PB = (23.00, 28.35)
B_BOT = 23.05                   # "bot"
B_BUILD = 23.27                 # "yaratmoqchi"      parts start flying in
B_ONCE = 24.73                  # "birinchi martasida"
B_LIMIT = 26.27                 # "bitta limitingiz"
B_DRAIN = (27.09, 27.91)        # "toʻliq ketib qoladi"

# ---- C "lekin bu oʻshanga arziydi, stoit, arziydi,"
CAP2 = Caption([("Lekin", 28.27, 0), ("bu", 28.49, 0), ("oʻshanga", 28.71, 0), ("arziydi", 28.99, 1)], t_out=30.30)

# ---- PC "sababi bir marta botni yasab olasiz va qaytib umuman pul toʻlashingiz kerak emas. Misol uchun ChatPlace'ga har oy 200 mingmi toʻlaydi,"
PC = (30.65, 37.75)
C_ONCE = 31.43                  # "bir marta"
C_BOT = 31.91                   # "botni"
C_BUILT = 32.17                 # "yasab olasiz"
C_MONTHS = 33.01                # "qaytib"
C_ZEROS = 33.39                 # "umuman pul toʻlashingiz"   0, 0, 0 ...
C_NONE = 34.21                  # "kerak emas"
C_CP = 35.81                    # "ChatPlace'ga"
C_PRICE = 36.33                 # "har oy 200 ming"   one cell per month
PRICE = "200 ming"              # whisper: "200" (4 runs); MMS leans to "yuz". Listed for the user to confirm

# ---- FO "endi umuman boshqa pul toʻlashingiz shartmas."
CAP3 = Caption([("Endi", 37.93, 0), ("umuman", 38.37, 0), ("boshqa", 38.69, 0), ("pul", 38.99, 0), ("toʻlashingiz", 39.13, 0),
                ("shartmas", 39.49, 1)], t_out=END + 1)
E_IN = 37.93                    # "endi"             ChatPlace beside the head
E_STRIKE = 38.99                # "pul"
E_GREY = 39.13                  # "toʻlashingiz"
E_FALL = 39.49                  # "shartmas"

CAPS = [CAP1, CAP2, CAP3]
PUNCH = [(19.49, 23.30), (28.22, 30.95)]     # caption stretches; from when the page starts to leave until the next page covers him
PUNCH_S, PUNCH_AT = 1.15, (0.47, 0.34)

# face <-> page, cldinst1 v2's slower version
T_PRE, T_BG, T_IN, T_OUT, T_BGOUT, T_BACK = 9 * FR, 8 * FR, 20 * FR, 10 * FR, 8 * FR, 18 * FR
FACE_BLUR, FACE_DIM, FACE_DRIFT = 26, 0.5, -18
PAGES = []                      # (t_in, t_out, draw fn, from_black) filled below


# ---- sound (sam-styling §9): whooshes into page changes, a shutter click per screenshot, clicks, keys, ticks, pops
def _pan(x):
    return round((x / 960 - 1) * 0.6, 2)


def _typing(t0, t1, x, db=-34, step=0.075):
    n = max(2, int((t1 - t0) / step))
    return [(round(t0 + (t1 - t0) * i / n + 0.012 * ((i * 7) % 3 - 1), 3), "key", db, _pan(x)) for i in range(n)]


SFX = [(a, "whoosh", -27, 0.0) for a in (PA[0], PB[0], PC[0])] + [(b, "whoosh", -29, 0.0) for b in (PA[1], PB[1], PC[1])]
SFX += [(FLY1 + 0.7, "whoosh", -33, 0.3), (SHOT2 + 0.75, "whoosh", -34, 0.3)]
SFX += [(SHOT1, "click", -26, _pan(560)), (SHOT2, "click", -27, _pan(560))]
SFX += [(e, "click", -30 - 1.2 * i, _pan(560)) for i, e in enumerate(LOOP[:6])]
SFX += [(CLICK1, "click", -25, _pan(250)), (AI_IN, "pop", -30, _pan(1560)), (T_TESTING, "pop", -30, _pan(1450)),
        (LIMIT_IN, "pop", -30, _pan(1560)), (B_ONCE, "pop", -30, _pan(560)), (B_LIMIT, "pop", -30, _pan(1340)),
        (B_DRAIN[1] + 0.05, "tick", -28, _pan(560)), (C_ONCE, "pop", -31, _pan(300)), (C_CP, "pop", -30, _pan(300)),
        (E_IN, "pop", -31, _pan(420)), (E_FALL + 0.04, "crumble", -28, _pan(420))]
SFX += [(C_ZEROS + i * 0.14, "tick", -33, _pan(640 + i * 205)) for i in range(6)]
SFX += [(C_PRICE + i * 0.13, "tick", -33, _pan(640 + i * 205)) for i in range(6)]
SFX += _typing(SAY_TYPE[0], SAY_TYPE[1], 1500)
SFX.sort()


# ================================================================ small shared pieces (cldinst1)
LIN = skia.SamplingOptions(skia.FilterMode.kLinear)


def soft(c, fn, t, a=1.0, blur=0.0, dy=0.0, s=1.0):
    """fn(c, t) drawn with an alpha, a blur, a vertical offset and a scale about the frame centre (c in 1080p units).
    A blurred full-frame layer at 4K costs 3-4 s, so the blurred states are drawn into a half- or quarter-size surface,
    blurred there and scaled up; the sharp state is drawn straight."""
    if a <= 0.003:
        return
    c.save()
    c.translate(0, dy)
    if abs(s - 1) > 1e-4:
        c.translate(VW / 2, VH / 2); c.scale(s, s); c.translate(-VW / 2, -VH / 2)
    if blur < 1.3 and a > 0.999:
        fn(c, t)
    else:
        f = 4 if blur >= 5 else 2
        surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(W // f, H // f, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))
        cc = surf.getCanvas()
        cc.clear(0)
        cc.scale(S / f, S / f)
        if blur > 0.3:
            cc.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(blur, blur)))
            fn(cc, t)
            cc.restore()
        else:
            fn(cc, t)
        c.scale(f / S, f / S)
        c.drawImage(surf.makeImageSnapshot(), 0, 0, LIN, skia.Paint(Alphaf=clamp(a)))
    c.restore()


def B(cx, cy, w, h=None, m=90):
    h = w if h is None else h
    return skia.Rect.MakeXYWH(cx - w / 2 - m, cy - h / 2 - m, w + 2 * m, h + 2 * m)


def mini_tile(c, name, cx, cy, size, k):
    if k > 0:
        with FX(c, k, cx, cy, s0=0.5, blur=4, bounds=B(cx, cy, size, m=30)):
            x, y = cx - size / 2, cy - size / 2
            c.drawRRect(rrect(x - 2.5, y - 2.5, size + 5, size + 5, size * 0.26 + 2.5), paint((14, 15, 20)))
            draw_image(c, name, x, y, size, size)


def shadow_label(c, s, cx, base, size, a, grey=0.0, rgb=WHITE):
    ctext(c, s, cx, base + 2, size, BLACK, 0.75 * a, 600, blur=7)
    ctext(c, s, cx, base, size, mix(rgb, (170, 170, 175), grey), a, 600)


def track(t, pts):
    """the cursor's position: eased moves between (time, point) keys"""
    if t <= pts[0][0]:
        return pts[0][1]
    for (t0, p0), (t1, p1) in zip(pts, pts[1:]):
        if t < t1:
            k = ease_io((t - t0) / (t1 - t0))
            return lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k)
    return pts[-1][1]


def red(k):
    """blue until a quarter is left, then red"""
    return mix(BLUE, RED, smooth((0.32 - k) / 0.12))


def limit_card(c, x, y, w, h, v, a=1.0, big=False):
    """Claude's usage limit, rebuilt: logo, "Limit", the percentage left and a bar. v = 0..1 left"""
    window(c, x, y, w, h, 24 if not big else 30, a)
    ls = 46 if big else 38
    draw_image(c, "claude", x + 28, y + 26, ls, ls, a)
    text(c, "Limit", x + 28 + ls + 16, y + 26 + ls * 0.72, 30 if big else 26, WHITE, a, 600)
    pct = f"{int(round(v * 100))} %"
    rtext(c, pct, x + w - 30, y + (118 if big else 64), 76 if big else 34, red(v), a, 700)
    bh = 16 if big else 12
    by = y + h - (44 if big else 34)
    c.drawRRect(rrect(x + 28, by, w - 56, bh, bh / 2), paint(WHITE, 0.1 * a))
    if v > 0.004:
        c.drawRRect(rrect(x + 28, by, (w - 56) * v, bh, bh / 2), paint(red(v), a))


# ================================================================ PA: screenshot -> AI -> click -> screenshot, faster and faster
BX, BY, BW, BH = 110, 150, 900, 650
PX, PY, PW, PH = BX, BY + 62, BW, BH - 62           # the page area inside the browser
BTNS = [("Testing", 40, 190), ("Sozlamalar", 250, 236), ("Live", 506, 132)]    # (label, x offset, width) in page units
BTN_Y, BTN_H = 236, 62
CL_X, CL_Y, CL_S = 1560, 270, 170                   # the Claude tile
PARK = (1330, 660)                                  # where the first copy waits while the question is asked
TH_W = 470
TH_H = TH_W * PH / PW


def btn_center(i, ox=PX, oy=PY, s=1.0):
    _, bx, bw = BTNS[i]
    return ox + (bx + bw / 2) * s, oy + (BTN_Y + BTN_H / 2) * s


def meta_app(c, t, sel=0.0, press=0.0, boxes=(0, 0, 0)):
    """the Meta app page in its own units (PW x PH, origin top-left): logo, title, three buttons, rows"""
    draw_image(c, "meta_logo", 40, 36, 84)
    text(c, "Mening ilovam", 40, 160, 40, WHITE, 1, 600)
    skel(c, 40, 184, 280, 10)
    for i, (label, bx, bw) in enumerate(BTNS):
        fill = mix((46, 47, 54), BLUE_BTN, press) if i == 0 else (46, 47, 54)
        c.drawRRect(rrect(bx, BTN_Y, bw, BTN_H, BTN_H / 2), paint(fill))
        ctext(c, label, bx + bw / 2, BTN_Y + 40, 25, mix(WHITE, (8, 20, 34), press if i == 0 else 0), 1, 500)
        if i == 0 and sel > 0.003:
            c.drawRRect(rrect(bx - 6, BTN_Y - 6, bw + 12, BTN_H + 12, BTN_H / 2 + 6), stroke(BLUE, 3, sel))
        if boxes[i] > 0.003:
            k = boxes[i]
            c.drawRRect(rrect(bx - 6, BTN_Y - 6, bw + 12, BTN_H + 12, 12),
                        stroke(WHITE, 2.4, 0.85 * k, PathEffect=skia.DashPathEffect.Make([10, 8], 0)))
    for i, (ww, yy) in enumerate(((0.82, 360), (0.6, 402), (0.7, 444))):
        skel(c, 40, yy, (PW - 80) * ww, 14)
    c.drawRRect(rrect(40, 488, PW - 80, 70, 14), paint(WHITE, 0.05))


def browser(c, t, sel, press, flash):
    window(c, BX, BY, BW, BH, 24)
    for i in range(3):
        c.drawCircle(BX + 28 + i * 20, BY + 31, 6, paint(WHITE, 0.28))
    c.drawRRect(rrect(BX + 110, BY + 12, BW - 140, 38, 19), paint(BLACK, 0.35))
    icon(c, "lock", BX + 134, BY + 31, 17, WHITE, 0.55)
    text(c, "developers.facebook.com", BX + 152, BY + 38, 20, WHITE, 0.8, 400)
    c.drawLine(BX, BY + 62, BX + BW, BY + 62, stroke(WHITE, 1.2, 0.09))
    k = pop(t, PAGE)
    if k > 0:
        c.save()
        c.clipRect(skia.Rect.MakeXYWH(PX, PY, PW, PH))
        c.translate(PX, PY)
        with FX(c, k, PW / 2, PH / 2, s0=0.97, blur=6, rise=16, bounds=skia.Rect.MakeWH(PW, PH)):
            meta_app(c, t, sel, press)
        c.restore()
    if flash > 0.003:                                   # the screenshot
        c.drawRRect(rrect(PX + 3, PY, PW - 6, PH - 3, 20), paint(WHITE, 0.85 * flash))


def thumb(c, t, cx, cy, s, a=1.0, boxes=(0, 0, 0), press=0.0, sel=0.0, q=0.0):
    """a copy of the page as a card: centre (cx, cy), width TH_W * s"""
    if a <= 0.003 or s <= 0.01:
        return
    w, h = TH_W * s, TH_H * s
    x, y = cx - w / 2, cy - h / 2
    with FX(c, 1.0, a=a, bounds=skia.Rect.MakeXYWH(x - 60, y - 60, w + 120, h + 120)):
        card_frame(c, x, y, w, h, 14 * s, pad=6 * s)
        c.save()
        c.clipRRect(rrect(x, y, w, h, 14 * s), True)
        c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), paint(UI))
        c.translate(x, y)
        c.scale(w / PW, h / PH)
        meta_app(c, t, sel, press, boxes)
        c.restore()
        if q > 0.003:
            qx, qy = x + w - 6, y + 6
            with FX(c, q, qx, qy, s0=0.5, blur=4, bounds=B(qx, qy, 80, m=30)):
                c.drawCircle(qx, qy, 30, paint((14, 15, 20)))
                c.drawCircle(qx, qy, 25, paint(BLUE_BTN))
                ctext(c, "?", qx, qy + 12, 34, (8, 20, 34), 1, 700)


def flight(c, t, t0, dur, p0, s0, p1, s1, **kw):
    """a copy flying on an arc from p0 (size s0) into p1 (size s1), fading out as it arrives"""
    k = prog(t, t0, dur)
    if k <= 0 or k >= 1:
        return
    e = ease_io(k)
    x = lerp(p0[0], p1[0], e)
    y = lerp(p0[1], p1[1], e) - 110 * math.sin(math.pi * e)
    thumb(c, t, x, y, lerp(s0, s1, e), a=1 - smooth((k - 0.7) / 0.3), **kw)


def shots(t):
    n = int(t >= SHOT1) + int(t >= SHOT2) + sum(1 for e in LOOP if t >= e)
    return n


def drain(t):
    k = clamp((t - DRAIN[0]) / (DRAIN[1] - DRAIN[0]))
    return 1 - 0.96 * k ** 1.6


def pa(c, t):
    sel = prog(t, T_TESTING, 0.3)
    press = smooth(prog(t, CLICK1, 0.15))
    flash = 0.0
    for e, a in [(SHOT1, 1.0), (SHOT2, 1.0)] + [(e, 0.6) for e in LOOP]:
        flash = max(flash, a * (1 - ease_out(prog(t, e, 0.3))) * float(t >= e))
    k = pop(t, BROWSER)
    if k > 0:
        with FX(c, k, BX + BW / 2, BY + BH / 2, s0=0.94, rise=30, bounds=B(BX + BW / 2, BY + BH / 2, BW, BH)):
            browser(c, t, sel, press, flash)
    # the screenshot counter under the browser
    n = shots(t)
    if n > 0:
        kc = pop(t, SHOT1)
        with FX(c, kc, 230, 856, bounds=B(230, 856, 200, 70, m=30)):
            pill(c, 230, 856, f"{n}", 26, WHITE, CHIP, 1, 600, pad=24, h=52, icon_name="camera")
    # Claude, and the arc the copies travel on
    k = pop(t, AI_IN)
    lit = max(prog(t, FLY1 + 0.7, 0.2) * (1 - prog(t, FLY1 + 1.2, 0.4)), prog(t, SAYS, 0.25) * (1 - prog(t, CUR_GO[0] + 0.4, 0.4)))
    if k > 0:
        pulse = 1 + 0.05 * math.sin(math.pi * clamp((t - FLY1 - 0.7) / 0.3)) * float(t >= FLY1 + 0.7)
        with FX(c, k, CL_X, CL_Y, s=lerp(0.9, 1.0, k) * pulse, bounds=B(CL_X, CL_Y, CL_S, m=110)):
            tile(c, "claude", CL_X, CL_Y, CL_S, label="Claude", lit=lit)
    # the first copy: lifts out, waits while "which button?", flies into Claude
    if SHOT1 <= t < FLY1 + 0.8:
        boxes = tuple(pop(t, w) for w in WHICH)
        if t < FLY1:
            m = move(t, SHOT1 + 0.08, 0.8)
            cx, cy = lerp(PX + PW / 2, PARK[0], m), lerp(PY + PH / 2, PARK[1], m)
            thumb(c, t, cx, cy, lerp(PW / TH_W, 1.0, m), boxes=boxes, q=pop(t, QMARK))
        else:
            flight(c, t, FLY1, 0.8, PARK, 1.0, (CL_X, CL_Y), 0.12, boxes=boxes)
    # Claude answers
    kb = pop(t, SAYS) * (1 - smooth(prog(t, LOOP[0] - 0.3, 0.4)))
    if kb > 0:
        bx, by, bw, bh = 1340, 440, 440, 180
        with FX(c, kb, bx + bw / 2, by, s0=0.92, rise=-20, bounds=skia.Rect.MakeXYWH(bx - 60, by - 60, bw + 120, bh + 120)):
            window(c, bx, by, bw, bh, 24)
            s = typed("Mana shu tugmani bos:", t, SAY_TYPE[0], SAY_TYPE[1])
            text(c, s, bx + 30, by + 58, 28, WHITE, 1, 400)
            kt = pop(t, T_TESTING)
            if kt > 0:
                with FX(c, kt, bx + 30 + 90, by + 120, s0=0.7, blur=4, bounds=B(bx + 120, by + 120, 200, 70, m=20)):
                    c.drawRRect(rrect(bx + 30, by + 92, 180, 56, 28), paint((46, 47, 54)))
                    c.drawRRect(rrect(bx + 24, by + 86, 192, 68, 34), stroke(BLUE, 3))
                    ctext(c, "Testing", bx + 120, by + 129, 24, WHITE, 1, 500)
    # its cursor fetches the button and clicks
    btn = btn_center(0)
    if CUR_GO[0] - 0.1 <= t < LOOP[0] - 0.4:          # (the loop's cursor takes over from the same spot)
        pts = [(CUR_GO[0], (CL_X + 40, CL_Y + 40)), (CUR_GO[0] + 0.9, (1180, 600)), (CUR_GO[1], (btn[0] + 10, btn[1] + 8)),
               (CLICK1 + 0.4, (btn[0] + 10, btn[1] + 8)), (SHOT2 + 0.2, (btn[0] + 70, btn[1] + 150))]
        px, py = track(t, pts)
        click_ring(c, btn[0] + 10, btn[1] + 8, t, CLICK1, BLUE)
        cursor(c, px, py, 2.4, prog(t, CUR_GO[0], 0.2), press_k(t, CLICK1), tag="Claude")
    # the second copy goes straight to Claude
    flight(c, t, SHOT2 + 0.1, 0.75, (PX + PW / 2, PY + PH / 2), PW / TH_W * 0.9, (CL_X, CL_Y), 0.12, press=1.0, sel=1.0)
    # again and again, faster: copies stream to Claude, the cursor hops and clicks
    if t >= LOOP[0] - 0.4:
        for i, e in enumerate(LOOP):
            gap = (LOOP[i + 1] - e) if i + 1 < len(LOOP) else 0.3
            flight(c, t, e + 0.03, max(0.35, min(0.6, gap * 1.4)), (PX + PW / 2, PY + PH / 2), 0.75, (CL_X, CL_Y), 0.1, press=1.0, sel=1.0)
        spots = [btn_center(1), (PX + 320, PY + 366), btn_center(2), (PX + 200, PY + 520), btn_center(0), (PX + 600, PY + 408)]
        pts = [(LOOP[0] - 0.4, (btn[0] + 70, btn[1] + 150))]
        for i, e in enumerate(LOOP):
            p = spots[i % len(spots)]
            pts += [(e + 0.12, p)]
        px, py = track(t, pts)
        clicks = [e + 0.14 for e in LOOP]
        for i, tc in enumerate(clicks):
            p = spots[i % len(spots)]
            click_ring(c, p[0], p[1], t, tc, BLUE)
        cursor(c, px, py, 2.4, 1.0, max(press_k(t, tc) for tc in clicks), tag="Claude")
    # the limit drains
    kl = pop(t, LIMIT_IN)
    if kl > 0:
        lx, ly, lw, lh = 1340, 470, 440, 140
        with FX(c, kl, lx + lw / 2, ly + lh / 2, s0=0.9, rise=24, bounds=skia.Rect.MakeXYWH(lx - 60, ly - 60, lw + 120, lh + 120)):
            limit_card(c, lx, ly, lw, lh, drain(t))


# ================================================================ PB: the first build costs one whole limit
BOT_X, BOT_Y, BOT_S = 560, 500, 220
LIM_X, LIM_Y, LIM_W, LIM_H = 1110, 390, 560, 250


def build(t):
    """how far the bot is built: slowly while he talks, then the rest as the limit drains"""
    return 0.5 * smooth(prog(t, B_BUILD, B_LIMIT - B_BUILD)) + 0.5 * smooth(prog(t, B_DRAIN[0], B_DRAIN[1] - B_DRAIN[0]))


def pb(c, t):
    bk = build(t)
    done = prog(t, B_DRAIN[1], 0.3)
    # the limit card feeds the bot
    kl = pop(t, B_LIMIT)
    if kl > 0:
        dotted(c, curve_path((LIM_X - 14, LIM_Y + LIM_H / 2), (BOT_X + BOT_S / 2 + 20, BOT_Y)), ease_out(prog(t, B_LIMIT + 0.15, 0.4)), t,
               flow=prog(t, B_LIMIT + 0.4, 0.3) * (1 - prog(t, B_DRAIN[1], 0.3)), speed=0.9)
        v = 1 - smooth(prog(t, B_DRAIN[0], B_DRAIN[1] - B_DRAIN[0]))
        with FX(c, kl, LIM_X + LIM_W / 2, LIM_Y + LIM_H / 2, s0=0.9, rise=24, bounds=B(LIM_X + LIM_W / 2, LIM_Y + LIM_H / 2, LIM_W, LIM_H)):
            limit_card(c, LIM_X, LIM_Y, LIM_W, LIM_H, v, big=True)
    # the bot, built from parts
    k = pop(t, B_BOT)
    if k > 0:
        with FX(c, k, BOT_X, BOT_Y, bounds=B(BOT_X, BOT_Y, BOT_S, m=140)):
            dark_tile(c, "bot", BOT_X, BOT_Y, BOT_S, label="AI agent", label_rgb=mix(WHITE, BLUE, done), dashed=1 - bk, fill=bk, lit=done)
            mini_tile(c, "instagram", BOT_X + BOT_S / 2 - 18, BOT_Y - BOT_S / 2 + 18, 56, pop(t, B_BUILD))
            pw = 260
            py = BOT_Y + BOT_S / 2 + 84
            c.drawRRect(rrect(BOT_X - pw / 2, py, pw, 10, 5), paint(WHITE, 0.1))
            c.drawRRect(rrect(BOT_X - pw / 2, py, pw * max(0.02, bk), 10, 5), paint(BLUE))
    starts = [B_BUILD + i * 0.42 for i in range(7)] + [B_DRAIN[0] + i * 0.12 for i in range(6)]
    glyphs = ["message-circle", "sparkles", "wrench", "instagram", "settings-2", "message-square-text"]
    for i, t0 in enumerate(starts):                                          # parts fly in from the left
        kk = prog(t, t0, 0.55)
        if 0 < kk < 1:
            e = ease_io(kk)
            sx, sy = 120, BOT_Y + (i % 5 - 2) * 70
            x, y = lerp(sx, BOT_X - 40, e), lerp(sy, BOT_Y, e) - 50 * math.sin(math.pi * e)
            a = clamp(kk * 5) * clamp((1 - kk) * 4)
            c.drawCircle(x, y, 24, paint((44, 45, 52), a))
            c.drawCircle(x, y, 24, stroke(WHITE, 1.3, 0.3 * a))
            icon(c, glyphs[i % len(glyphs)], x, y, 26, WHITE, a)
    k = pop(t, B_ONCE)
    if k > 0:
        with FX(c, k, BOT_X, 290, bounds=B(BOT_X, 290, 300, 70, m=30)):
            pill(c, BOT_X, 290, "Birinchi marta", 26, BLUE, (20, 34, 48), 1, 600, pad=26, h=58, border=BLUE)


# ================================================================ PC: built once, 0 every month; ChatPlace every month
COLS = [640 + i * 205 for i in range(6)]
ROW1, ROW2, HEAD_Y, LAB_X = 450, 760, 250, 300


def cell(c, cx, cy, k, s, rgb, size, lit=0.0, grey=0.0):
    if k <= 0:
        return
    with FX(c, k, cx, cy, s0=0.8, blur=5, bounds=B(cx, cy, 180, 120, m=30)):
        c.drawRRect(rrect(cx - 86, cy - 56, 172, 112, 18), paint(UI))
        c.drawRRect(rrect(cx - 86, cy - 56, 172, 112, 18), stroke(mix(WHITE, BLUE, lit), 1.4 + 1.4 * lit, 0.12 + 0.75 * lit))
        ctext(c, s, cx, cy + size * 0.36, size, rgb, 1, 700)


def pc(c, t):
    # month headers
    for i, x in enumerate(COLS):
        k = pop(t, C_MONTHS + i * 0.08)
        if k > 0:
            with FX(c, k, x, HEAD_Y, bounds=B(x, HEAD_Y, 120, 50, m=20)):
                ctext(c, f"{i + 1}-oy", x, HEAD_Y + 9, 26, WHITE, SEC, 500)
    # row 1: the AI agent, built once
    k = pop(t, C_ONCE)
    if k > 0:
        with FX(c, k, LAB_X, ROW1 - 136, bounds=B(LAB_X, ROW1 - 136, 220, 60, m=30)):
            pill(c, LAB_X, ROW1 - 136, "1 marta", 24, BLUE, (20, 34, 48), 1, 600, pad=22, h=52, border=BLUE)
    k = pop(t, C_BOT)
    if k > 0:
        built = smooth(prog(t, C_BUILT, 0.5))
        with FX(c, k, LAB_X, ROW1, bounds=B(LAB_X, ROW1, 160, m=110)):
            dark_tile(c, "bot", LAB_X, ROW1, 150, label="AI agent", dashed=1 - built, fill=built, lit=prog(t, C_BUILT + 0.5, 0.3))
    lit = prog(t, C_NONE, 0.3)
    for i, x in enumerate(COLS):
        cell(c, x, ROW1, pop(t, C_ZEROS + i * 0.14), "0", BLUE, 52, lit)
    # row 2: ChatPlace, every month
    k = pop(t, C_CP)
    if k > 0:
        with FX(c, k, LAB_X, ROW2, bounds=B(LAB_X, ROW2, 160, m=110)):
            tile(c, "chatplace", LAB_X, ROW2, 150, label="ChatPlace")
    for i, x in enumerate(COLS):
        cell(c, x, ROW2, pop(t, C_PRICE + i * 0.13), PRICE, WHITE, 32)


PAGES += [(PA[0], PA[1], pa, False), (PB[0], PB[1], pb, False), (PC[0], PC[1], pc, False)]


# ================================================================ face: ChatPlace is not needed any more
def fo_end(c, t):
    k = pop(t, E_IN)
    if k <= 0:
        return
    cx, cy, sz = 420, 370, 190
    g = prog(t, E_GREY, 10 * FR)
    tt = t - E_FALL
    if tt <= 0:
        with FX(c, k, cx, cy, bounds=B(cx, cy, sz, m=160)):
            tile(c, "chatplace", cx, cy, sz, grey=g)
            shadow_label(c, "ChatPlace", cx, cy + 140, 30, 1.0, g)
    else:
        crumble(c, "chatplace", cx, cy, sz, tt)
        shadow_label(c, "ChatPlace", cx, cy + 140 + 300 * tt * tt, 30, 1 - prog(tt, 0.0, 0.14), 1.0)
    # the price under it: struck on "pul", falls with the tile
    pa_ = k * (1 - prog(tt, 0.0, 0.2)) if tt > 0 else k
    if pa_ > 0:
        py = cy + 214 + (300 * tt * tt if tt > 0 else 0)
        with FX(c, 1.0, a=pa_, bounds=B(cx, py, 300, 70, m=30)):
            w = pill(c, cx, py, f"{PRICE} / oy", 26, mix(WHITE, (170, 170, 175), g), (24, 25, 30), 1, 600, pad=24, h=56)
            draw_on(c, line_path((cx - w / 2 + 10, py + 2), (cx + w / 2 - 10, py - 3)), stroke(RED, 4.5), ease_out(prog(t, E_STRIKE, 10 * FR)))


# ================================================================ the frame (cldinst1)
def face_overlays(c, t):
    for cap in CAPS:
        cap.draw(c, t)
    fo_end(c, t)


def face_dim(t):
    d = 0.0
    for a, b in PUNCH:
        if a <= t < b:
            d = 0.2
    return max(d, 0.2 * smooth(prog(t, E_IN - 0.1, 0.5)))


_PAGE_ARR = []


def page_arr():
    if not _PAGE_ARR:
        _PAGE_ARR.append(np.ascontiguousarray(page_image().toarray(colorType=skia.kRGBA_8888_ColorType)))
    return _PAGE_ARR[0]


def np_blend(out, top, k):
    """out = out * (1 - k) + top * k; top is an array or a grey level"""
    k8 = int(round(clamp(k) * 256))
    if k8 <= 0:
        return
    if k8 >= 256:
        out[:] = top
        return
    acc = out.astype(np.uint16)
    acc *= 256 - k8
    acc += (top.astype(np.uint16) * k8) if isinstance(top, np.ndarray) else np.uint16(int(top) * k8)
    acc >>= 8
    out[:] = acc


def np_lower_dim(out, a):
    """the lower part of the picture darkens a little while a caption is up"""
    if a <= 0.003:
        return
    y0 = int(0.52 * H)
    fac = (256 * (1 - 0.62 * a * np.linspace(0, 1, H - y0))).astype(np.uint16)
    acc = out[y0:].astype(np.uint16)
    acc *= fac[:, None, None]
    acc >>= 8
    out[y0:] = acc


def base_face(out, frame, t, blur=0.0, dim=0.0, dy=0.0):
    """his footage into out: punched in on caption segments, blurred and darkened around the pages (dy in 1080p units)"""
    punch = any(a <= t < b for a, b in PUNCH)
    src, f = frame, 1
    if blur > 0.8:                               # box-average down, blur there
        f = 4 if blur >= 4 else 2
        acc = np.zeros((H // f, W // f, 4), np.uint16)
        for a in range(f):
            for b in range(f):
                acc += frame[a::f, b::f]
        small = np.ascontiguousarray((acc // (f * f)).astype(np.uint8))
        img = skia.Image.fromarray(small, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kOpaque_AlphaType)
        src = np.zeros_like(small)
        sg = blur * S / f
        skia.Surface(src, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType).getCanvas().drawImage(
            img, 0, 0, LIN, skia.Paint(ImageFilter=skia.ImageFilters.Blur(sg, sg, skia.TileMode.kClamp, None)))
    if punch or abs(dy) > 0.01 or f > 1:
        kd = 1 + 2.2 * abs(dy) / VH              # drifting: grow a touch so no edge shows
        kp = PUNCH_S if punch else 1.0
        px, py = PUNCH_AT[0] * W, PUNCH_AT[1] * H
        k = kd * kp
        bx = (W / 2) * (1 - kd) + kd * px * (1 - kp)
        by = dy * S + (H / 2) * (1 - kd) + kd * py * (1 - kp)
        box = (-bx / k / f, -by / k / f, (W - bx) / k / f, (H - by) / k / f)
        im = Image.frombuffer("RGBX", (src.shape[1], src.shape[0]), src, "raw", "RGBX", 0, 1)
        out[:] = np.asarray(im.resize((W, H), Image.BILINEAR, box=box))
    else:
        out[:] = frame
    d = 1 - (1 - dim) * (1 - face_dim(t))
    if d > 0.003:
        lut = (np.arange(256) * (1 - d)).astype(np.uint8)
        np.take(lut, out, out=out)
    np_lower_dim(out, max(cap.alpha(t) for cap in CAPS))


def compose(frame, t, out):
    """the frame's full-size layers into out; returns what Skia then draws on top: (fn, alpha, blur, dy) or None, face overlays?"""
    for a, b, fn, from_black in PAGES:
        if a - T_PRE <= t < b + T_BACK:
            if t < a:                                           # the face blurs, darkens and drifts up
                pre = 0.0 if from_black else smooth(prog(t, a - T_PRE, T_PRE))
                base_face(out, frame, t, FACE_BLUR * pre, FACE_DIM * pre, FACE_DRIFT * pre)
                return None, True
            kin = ease_soft(prog(t, a - 2 * FR, T_IN))
            kout = smooth(prog(t, b - T_OUT, T_OUT))
            leave = prog(t, b - T_BGOUT / 2, T_BGOUT)           # the page background goes from b - 4 to b + 4 frames
            if leave <= 0:                                      # the page
                bg = 1.0 if from_black else smooth(prog(t, a, T_BG))
                if bg < 1:
                    base_face(out, frame, t, FACE_BLUR, FACE_DIM, FACE_DRIFT)
                    np_blend(out, page_arr(), bg)
                else:
                    out[:] = page_arr()
                return (fn, clamp(kin * 1.5) * (1 - kout), 12 * (1 - kin) + 14 * kout, 80 * (1 - kin) - 50 * ease_in(kout)), False
            ko = ease_soft(prog(t, b - T_BGOUT / 2, T_BACK))    # the page lifts away; the face comes out of blur
            base_face(out, frame, t, FACE_BLUR * (1 - ko), FACE_DIM * (1 - ko), FACE_DRIFT * (1 - ko))
            np_blend(out, page_arr(), 1 - smooth(leave))
            content = (fn, (1 - kout) * (1 - smooth(leave)), 14 * kout, -50 * ease_in(kout)) if kout < 1 else None
            return content, True
    base_face(out, frame, t)
    return None, True


def is_plain(t):
    """frames that pass through untouched"""
    if any(a - T_PRE - FR <= t < b + T_BACK + FR for a, b, _, _ in PAGES):
        return False
    if any(a <= t < b for a, b in PUNCH) or any(cap.t_in - 0.45 <= t < cap.t_out + 0.45 for cap in CAPS):
        return False
    return t < E_IN - 0.25


def render_frame(frame, t, out):
    """frame: H x W x 4 uint8 source; out: same-shape array written in place"""
    if is_plain(t):
        out[:] = frame
        return
    content, overlays = compose(frame, t, out)
    surf = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    c = surf.getCanvas()
    c.save()
    c.scale(S, S)
    if content:
        soft(c, content[0], t, content[1], content[2], content[3])
    if overlays:
        face_overlays(c, t)
    c.restore()
    del c, surf


def decode_cmd(extra_in=(), extra_out=()):
    return [FFMPEG, "-v", "error", *extra_in, "-i", SRC, *extra_out, "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba",
            "-f", "rawvideo", "-pix_fmt", "rgba", "-"]


def grab(t):
    fi = int(round(t * FPS))
    raw = subprocess.run(decode_cmd(("-ss", f"{fi / FPS:.5f}"), ("-frames:v", "1")), stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy(), fi


def still(t):
    frame, fi = grab(t)
    out = np.zeros((H, W, 4), np.uint8)
    render_frame(frame, t, out)
    return Image.fromarray(out).convert("RGB")


def preview(times, name="sheet", cols=4, tw_=960):
    os.makedirs(f"{SP}/prev", exist_ok=True)
    th_ = tw_ * 9 // 16
    rows = math.ceil(len(times) / cols)
    sheet = Image.new("RGB", (cols * tw_, rows * th_))
    for i, t in enumerate(times):
        sheet.paste(still(t).resize((tw_, th_), Image.LANCZOS), (i % cols * tw_, i // cols * th_))
    sheet.save(f"{SP}/prev/{name}.jpg", quality=90)


def full(out_path, f0=0, f_end=NFRAMES):
    """frames f0..f_end-1 (so the render can run in chunks joined with the concat demuxer)"""
    dec = subprocess.Popen(decode_cmd(("-ss", f"{f0 / FPS:.5f}") if f0 else (), ("-frames:v", str(f_end - f0))),
                           stdout=subprocess.PIPE, bufsize=W * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-threads", "6", "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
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
