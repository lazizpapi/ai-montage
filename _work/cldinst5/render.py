"""cldinst5 (sources/cld+inst/cld+inst5.mp4, 21.15 s, 3840x2160 29.97 fps): ChatPlace stays plugged into your Instagram;
it cost him 200-220 ming a month; to use OpenReply for free, ChatPlace has to come out first.

sam-styling (skills/sam-styling) on the kit in sam.py, at cldinst1 v2's slower pace. Plan and word times: motion_scenario.md,
transcript.txt. The frame code (soft, compose, base_face, ...) is cldinst1's, as copied into cldinst2.

  CAP  0.00-1.10   face punched in: "Bu nima degani?"
  PA   1.10-7.25   his Instagram header; ChatPlace and ManyChat; dotted lines into it ("ishlatgan"); solid blue + "Ulangan" pills
  FO   8.40-14.2   a glass card left of the head: "4-5 oydan beri" + month pips; ChatPlace header; "Oyiga 200-220 ming soʻm"
  PC   14.90-end   page A's diagram again, shifted right; OpenReply + "0 soʻm tekin" at left, its line stops short of the account;
                   ChatPlace lit, "1", the cursor clicks its link, the link breaks, ChatPlace crumbles; the account lights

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
SRC = f"{ROOT}/sources/cld+inst/cld+inst5.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 634
END = NFRAMES / FPS

# ================================================================ timeline (seconds; words from transcript.txt)
# "Bu nima degani?"
PUNCH = [(0.0, 1.42)]           # held until the page is opaque, so the framing does not jump under it
PUNCH_S, PUNCH_AT = 1.15, (0.47, 0.34)
CAP1 = Caption([("Bu", 0.16, 0), ("nima", 0.30, 1), ("degani?", 0.46, 1)], t_out=0.95)
CAPS = [CAP1]

# "Agar sizning akkauntingizda ChatPlace, ManyChat shunaqa oldin ishlatgan boʻlsangiz, sizning u Instagram akkauntingizga
#  ulangan boʻlib qoladi."
PA = (1.10, 7.25)
A_ACC = 1.42                    # "akkauntingizda"   his header
A_CP = 2.10                     # "ChatPlace"
A_MC = 2.78                     # "ManyChat"
A_USE = 3.72                    # "ishlatgan"        dotted lines draw up into the account, dots run
A_IG = 5.18                     # "Instagram"        the badge
A_LINK = 6.08                   # "ulangan"          the lines turn solid blue, "Ulangan" pills
A_STAY = 6.58                   # "boʻlib qoladi"    the tiles get the blue outline

# "Misol uchun, men oʻzim toʻrt-besh oydan beri ChatPlace'dan foydalanib, unga oyiga 220 mingmi toʻlardim, 200 mingmi, adashmasam."
FO = (8.40, 14.20)              # the card beside his head
F_TIME = 8.40                   # "toʻrt-besh oydan beri"
F_PIPS = 8.55                   #                    the month pips fill
F_CP = 9.70                     # "ChatPlace'dan"    the card grows a ChatPlace header
F_OYIGA = 11.20                 # "oyiga"            ... and a price section
F_220 = 11.80                   # "220 mingmi"       counts up
F_PAID = 12.70                  # "toʻlardim"        the pips go blue, one per month
F_200 = 13.15                   # "200 mingmi"       "200–" slides in front: 200–220 ming

# "Va endi men bu OpenReply'dan tekin foydalanmoqchi boʻlsam, men u yerdan ChatPlace'ni birinchi chiqarib yuborishim kerak,
#  oʻchirib qoʻyishim kerak Instagram akkauntdan."
PC = (14.90, END + 1)
C_OR = 15.30                    # "OpenReply'dan"
C_FREE = 16.30                  # "tekin"
C_WANT = 16.60                  # "foydalanmoqchi boʻlsam"   its line reaches for the account and stops short
C_CP = 18.25                    # "ChatPlace'ni"     lit; ManyChat dims
C_FIRST = 18.68                 # "birinchi"         the "1" chip
C_CLICK = 18.97                 # "chiqarib yuborishim"      the cursor clicks its link; the link breaks
C_GREY = 19.65                  # "oʻchirib"         grey
C_FALL = 19.95                  # "qoʻyishim"        falls apart
C_IG = 20.42                    # "Instagram akkauntdan"     the account lights
OR_NAME = "OpenReply"           # spelled as he says it; the logo was not supplied, so the series' bot tile stands in

# face <-> page, cldinst1 v2's slower version
T_PRE, T_BG, T_IN, T_OUT, T_BGOUT, T_BACK = 9 * FR, 8 * FR, 20 * FR, 10 * FR, 8 * FR, 18 * FR
FACE_BLUR, FACE_DIM, FACE_DRIFT = 26, 0.5, -18
PAGES = []                      # (t_in, t_out, draw fn, from_black) filled below
DIP = (-1, -1, -1, -1)          # no dip to black here


# ---- sound (sam-styling §9): a whoosh that swells into each page change, pops on arrivals, a click, the crumble
def _pan(x):
    return round((x / 960 - 1) * 0.6, 2)


SFX = [(PA[0], "whoosh", -27, 0.0), (PA[1], "whoosh", -29, 0.0), (PC[0], "whoosh", -27, 0.0),
       (F_TIME, "whoosh", -34, 0.0), (FO[1], "whoosh", -34, 0.0)]
SFX += [(A_ACC, "pop", -30, 0.0), (A_CP, "pop", -30, _pan(560)), (A_MC, "pop", -30, _pan(1360)), (A_IG, "pop", -31, _pan(1220)),
        (A_LINK + 0.2, "tick", -32, _pan(700)), (A_LINK + 0.3, "tick", -32, _pan(1220))]
SFX += [(F_PIPS + i * 0.11, "tick", -35, _pan(300)) for i in range(5)]
SFX += [(F_CP, "pop", -30, _pan(180)), (F_220, "pop", -31, _pan(300)), (F_200, "pop", -31, _pan(250))]
SFX += [(F_PAID + i * 0.08, "tick", -35, _pan(300)) for i in range(5)]
SFX += [(C_OR, "pop", -30, _pan(430)), (C_FREE, "pop", -30, _pan(430)), (C_FIRST, "pop", -31, _pan(810)),
        (C_CLICK, "click", -26, _pan(1100)), (C_FALL, "crumble", -28, _pan(960)), (C_IG, "tick", -32, _pan(1300))]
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


def avatar(c, cx, cy, r, kind="me", a=1.0, tone=0):
    if kind in ("me", "ustoz"):
        draw_image(c, "avatar" if kind == "me" else "ustoz", cx - r, cy - r, 2 * r, 2 * r, a)
    else:
        tones = [(70, 78, 92), (84, 76, 70), (64, 84, 80), (88, 80, 96), (78, 86, 70)]
        c.drawCircle(cx, cy, r, paint(tones[tone % len(tones)], a))
        icon(c, kind, cx, cy, r * 1.05, WHITE, 0.85 * a, 1.6)


PROFILES = {      # from the user's screenshots (creatives/insta-xondamir-profile.png, insta-ustozai-profile.webp), 2026-11-12
    "me": ("xondamir.ai", True, "Xondamir Xolmurodov", ("48", "17,1K", "17")),
    "ustoz": ("ustozai", False, "Ustoz AI", ("465", "70,7K", "16")),
}


def profile_card(c, cx, cy, who, a=1.0, lit=0.0, badge=0.0, w=520, h=232):
    """an Instagram profile header rebuilt from the real one: handle (+ verified), picture, name, posts / followers / following"""
    handle, verified, name, stats = PROFILES[who]
    x, y = cx - w / 2, cy - h / 2
    window(c, x, y, w, h, 28, a)
    text(c, handle, x + 34, y + 52, 29, WHITE, a, 600)
    if verified:
        vx = x + 34 + text_w(handle, 29, 600) + 20
        c.drawCircle(vx, y + 42, 12, paint((0, 149, 246), a))
        draw_on(c, tick_path(vx, y + 42, 12), stroke(WHITE, 2.6, a), 1.0)
    avatar(c, x + 88, y + 146, 54, who, a)
    text(c, name, x + 170, y + 116, 23, WHITE, a, 600)
    for i, (num, lab) in enumerate(zip(stats, ("posts", "followers", "following"))):
        sx = x + 170 + i * 112
        text(c, num, sx, y + 160, 27, WHITE, a, 600)
        text(c, lab, sx, y + 186, 18, WHITE, SEC * a, 400)
    if lit > 0.003:
        c.drawRRect(rrect(x - 5, y - 5, w + 10, h + 10, 33), stroke(BLUE, 3, lit * a))
    mini_tile(c, "instagram", x + w - 46, y + 46, 48, badge)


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


# ================================================================ the diagram: the account, the tools plugged into it
PW, PH = 600, 232               # the profile header
AY = 300                        # its centre
TY, TS = 720, 190               # the tools' row and tile size
LBL = TY + TS / 2 + 30 * 1.45   # baseline of a tile's name (tile(..., lsize=30))
LINK_BG, LINK_EDGE = (14, 28, 42), (60, 120, 170)


def link_path(tx, ax):
    """from the top of a tool's tile up into the bottom of the account"""
    return curve_path((tx, TY - TS / 2 - 12), (ax, AY + PH / 2 + 8), vertical=True)


def link_mid(path):
    pm = skia.PathMeasure(path, False)
    pos, _ = pm.getPosTan(pm.getLength() / 2)
    return pos.x(), pos.y()


def link(c, t, path, k, flow, solid, pill_k, a=1.0, brk=-1.0):
    """a tool's connection: dotted while in use (flow = dots running), solid blue + an "Ulangan" pill once connected;
    brk = seconds since it was cut: the two halves pull back to their ends and fade"""
    pm = skia.PathMeasure(path, False)
    L = pm.getLength()
    mx, my = link_mid(path)
    if brk <= 0:
        dotted(c, path, k, t, a=0.55 * a * (1 - solid), flow=flow * (1 - solid))
        if solid > 0.001:
            draw_on(c, path, stroke(BLUE, 3.4, a), solid)
    else:
        r = ease_out(prog(brk, 0, 0.45))
        fa = a * (1 - smooth(prog(brk, 0.3, 0.35)))
        gap = L / 2 * r
        for s0, s1 in ((0, L / 2 - gap - 6), (L / 2 + gap + 6, L)):
            if fa > 0.003 and s1 - s0 > 1:
                seg = skia.Path()
                pm.getSegment(s0, s1, seg, True)
                c.drawPath(seg, stroke(mix(BLUE, (150, 150, 156), r), 3.4, fa))
    pa = pill_k * a * (1 - smooth(prog(brk, 0, 0.3)) if brk > 0 else pill_k * a)
    if pa > 0.003:
        with FX(c, pill_k, mx, my, s0=0.7, blur=4, a=pa, blur_abs=6 * prog(brk, 0, 0.3) if brk > 0 else 0.0,
                bounds=B(mx, my, 170, 50, m=40)):
            pill(c, mx, my, "Ulangan", 19, BLUE, LINK_BG, 1.0, 600, 16, 40, border=LINK_EDGE, icon_name="link", icon_rgb=BLUE)


# ================================================================ PA: whatever you used before stays plugged into your account
AX, A_CPX, A_MCX = 960, 560, 1360


def p_a(c, t):
    for tx, ax in ((A_CPX, AX - 130), (A_MCX, AX + 130)):          # lines first, under the tiles
        link(c, t, link_path(tx, ax), ease_out(prog(t, A_USE, 0.5)), prog(t, A_USE + 0.25, 0.3),
             ease_io(prog(t, A_LINK, 0.45)), pop(t, A_LINK + 0.2))
    k = pop(t, A_ACC)
    if k > 0:
        with FX(c, k, AX, AY, s0=0.92, rise=30, bounds=B(AX, AY, PW, PH)):
            profile_card(c, AX, AY, "me", badge=pop(t, A_IG), w=PW, h=PH)
    for name, label, t0, cx in (("chatplace", "ChatPlace", A_CP, A_CPX), ("manychat", "ManyChat", A_MC, A_MCX)):
        k = pop(t, t0)
        if k > 0:
            with FX(c, k, cx, TY, bounds=B(cx, TY, TS, m=120)):
                tile(c, name, cx, TY, TS, label=label, lsize=30, lw=600, lit=smooth(prog(t, A_STAY, 0.35)))


PAGES += [(PA[0], PA[1], p_a, False)]


# ================================================================ face: four or five months, 200-220 ming a month
CX, CWD = 110, 600              # the card, left of his head over the plant
Y_HEAD, Y_TIME, Y_PRICE, Y_END = 120, 230, 360, 540


def pip(c, x, y, s, fill, paid, last=False):
    if last:                                                    # "toʻrt-besh": the fifth month is the uncertain one
        c.drawRRect(rrect(x, y, s, s, 8), stroke(WHITE, 1.6, 0.5, PathEffect=skia.DashPathEffect.Make([5, 5], 0)))
        if fill > 0.003:
            c.save()
            c.clipRect(skia.Rect.MakeXYWH(x, y, s / 2, s))
            c.drawRRect(rrect(x, y, s, s, 8), paint(mix(WHITE, BLUE, paid), 0.85 * fill))
            c.restore()
    else:
        c.drawRRect(rrect(x, y, s, s, 8), stroke(WHITE, 1.6, 0.25))
        if fill > 0.003:
            c.drawRRect(rrect(x, y, s, s, 8), paint(mix(WHITE, BLUE, paid), 0.85 * fill))


def fo_card(c, t):
    kin, kout = pop(t, F_TIME), smooth(prog(t, FO[1], 12 * FR))
    if kin <= 0 or kout >= 1:
        return
    top = lerp(Y_TIME, Y_HEAD, move(t, F_CP - 0.1, 0.85))
    bot = lerp(Y_PRICE, Y_END, move(t, F_OYIGA - 0.1, 0.85))
    cx = CX + CWD / 2
    with FX(c, kin, cx, (top + bot) / 2, s0=0.92, rise=24, a=kin * (1 - kout), blur_abs=8 * kout, dy=-14 * kout,
            bounds=skia.Rect.MakeXYWH(CX - 90, Y_HEAD - 90, CWD + 180, Y_END - Y_HEAD + 200)):
        window(c, CX, top, CWD, bot - top, 30, fill=GLASS)
        c.save()
        c.clipRRect(rrect(CX, top, CWD, bot - top, 30), True)
        # "toʻrt-besh oydan beri": the time and the months
        y0 = Y_TIME
        icon(c, "calendar", CX + 62, y0 + 46, 40, BLUE, 1, 1.9)
        text(c, "4–5", CX + 100, y0 + 62, 48, BLUE, 1, 700)
        text(c, " oydan beri", CX + 100 + text_w("4–5", 48, 700), y0 + 62, 30, WHITE, 1, 300)
        for i in range(5):
            pip(c, CX + 102 + i * 44, y0 + 84, 30, smooth(prog(t, F_PIPS + i * 0.11, 0.22)),
                smooth(prog(t, F_PAID + i * 0.08, 0.18)), i == 4)
        # "ChatPlace'dan foydalanib": whose months they are
        kh = pop(t, F_CP)
        if kh > 0:
            with FX(c, kh, CX + 70, 175, s0=0.8, blur=5, rise=14, bounds=skia.Rect.MakeXYWH(CX, Y_HEAD - 40, CWD, 160)):
                tile(c, "chatplace", CX + 72, 175, 80)
                text(c, "ChatPlace", CX + 130, 170, 34, WHITE, 1, 600)
                text(c, "Oylik obuna", CX + 130, 202, 22, WHITE, SEC, 400)
            c.drawLine(CX + 26, Y_TIME, CX + CWD - 26, Y_TIME, stroke(WHITE, 1.2, 0.1 * kh))
        # "oyiga 220 mingmi toʻlardim, 200 mingmi": the price, both numbers he says
        ko = pop(t, F_OYIGA)
        if ko > 0:
            c.drawLine(CX + 26, Y_PRICE, CX + CWD - 26, Y_PRICE, stroke(WHITE, 1.2, 0.1 * ko))
            text(c, "Oyiga", CX + 46, Y_PRICE + 44, 24, WHITE, SEC * ko, 400)
            text(c, "soʻm", CX + 46, Y_PRICE + 164, 26, WHITE, 0.7 * ko, 400)
        kn = pop(t, F_220, 0.35)
        if kn > 0:
            val = int(round(220 * ease_out(prog(t, F_220 - 0.1, 0.7))))
            k2 = pop(t, F_200, 0.45)
            sh = text_w("200–", 72, 700) * move(t, F_200 - 0.1, 0.5)
            base = Y_PRICE + 126
            if k2 > 0:
                text(c, "200–", CX + 46, base, 72, BLUE, k2, 700, blur=5 * (1 - k2))
            text(c, f"{val} ming", CX + 46 + sh, base, 72, BLUE, kn, 700, blur=5 * (1 - kn))
        c.restore()


# ================================================================ PC: to use OpenReply for free, ChatPlace comes out first
CAX, C_CPX, C_MCX = 1300, 960, 1640
ORX, ORY = 430, 470


def p_c(c, t):
    mdim = smooth(prog(t, C_CP, 0.4))
    # ManyChat is not the subject here: dim and out of focus once ChatPlace is named
    with FX(c, 1, a=1 - 0.55 * mdim, blur_abs=5 * mdim, bounds=skia.Rect.MakeXYWH(C_MCX - 300, 380, 560, 560)):
        link(c, t, link_path(C_MCX, CAX + 130), 1, 0, 1, 1)
        tile(c, "manychat", C_MCX, TY, TS, label="ManyChat", lsize=30, lw=600)
    # OpenReply's line reaches for the account and stops short of it
    kw = ease_out(prog(t, C_WANT, 0.6))
    if kw > 0:
        dotted(c, curve_path((ORX + 112, ORY), (CAX - PW / 2 - 4, AY + 40)), 0.84 * kw, t, a=0.6, flow=prog(t, C_WANT + 0.35, 0.3))
    # ChatPlace's link: cut on "chiqarib yuborishim"
    cp_path = link_path(C_CPX, CAX - 130)
    link(c, t, cp_path, 1, 0, 1, 1, brk=t - C_CLICK - 0.05)
    profile_card(c, CAX, AY, "me", badge=1.0, w=PW, h=PH, lit=smooth(prog(t, C_IG, 0.3)))
    # ChatPlace: lit, "1", grey, falls apart
    g = prog(t, C_GREY, 10 * FR)
    tt = t - C_FALL
    if tt <= 0:
        tile(c, "chatplace", C_CPX, TY, TS, label="ChatPlace", lsize=30, lw=600, lit=smooth(prog(t, C_CP, 0.3)) * (1 - g), grey=g)
    else:
        crumble(c, "chatplace", C_CPX, TY, TS, tt)
        shadow_label(c, "ChatPlace", C_CPX, LBL + 300 * tt * tt, 30, 1 - prog(tt, 0.05, 0.3), 1.0)
    kn = pop(t, C_FIRST) * (1 - smooth(prog(t, C_FALL, 0.25)))
    if kn > 0:
        nx, ny = C_CPX - 152, TY - 64
        with FX(c, kn, nx, ny, s0=0.6, blur=4, bounds=B(nx, ny, 60, m=30)):
            num_chip(c, nx, ny, 1, 1.0)
    # OpenReply and its price
    k = pop(t, C_OR)
    if k > 0:
        with FX(c, k, ORX, ORY, bounds=B(ORX, ORY, 190, m=130)):
            dark_tile(c, "bot", ORX, ORY, 190, label=OR_NAME, lsize=30)
    k = pop(t, C_FREE)
    if k > 0:
        fx, fy, fw, fh = ORX - 125, ORY + 175, 250, 118
        with FX(c, k, ORX, fy + fh / 2, s0=0.85, blur=6, rise=18, bounds=skia.Rect.MakeXYWH(fx - 60, fy - 50, fw + 120, fh + 120)):
            window(c, fx, fy, fw, fh, 24, fill=GLASS)
            ctext(c, "0 soʻm", ORX, fy + 64, 54, BLUE, 1, 700)
            ctext(c, "tekin", ORX, fy + 98, 24, WHITE, 0.8, 400)
    # his cursor clicks ChatPlace's link
    mx, my = link_mid(cp_path)
    pts = [(C_CLICK - 0.62, (mx + 150, 1010)), (C_CLICK - 0.06, (mx, my)), (C_CLICK + 0.25, (mx, my)),
           (C_CLICK + 0.8, (mx + 90, my + 150))]
    ca = smooth(prog(t, C_CLICK - 0.62, 0.25)) * (1 - smooth(prog(t, C_CLICK + 0.6, 0.3)))
    click_ring(c, mx, my, t, C_CLICK)
    cx_, cy_ = track(t, pts)
    cursor(c, cx_, cy_, 2.4, ca, press_k(t, C_CLICK))


PAGES += [(PC[0], PC[1], p_c, False)]


# ================================================================ the frame (cldinst1)
def face_overlays(c, t):
    for cap in CAPS:
        cap.draw(c, t)
    fo_card(c, t)


def face_dim(t):
    d = 0.2 if any(a <= t < b for a, b in PUNCH) else 0.0
    k = smooth(prog(t, FO[0] - 0.1, 0.4)) * (1 - smooth(prog(t, FO[1], 0.4)))
    return max(d, 0.22 * k)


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
    if FO[0] - 0.2 <= t < FO[1] + 0.5:
        return False
    return True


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
