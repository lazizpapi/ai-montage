"""cldinst6 (sources/cld+inst/cld+inst6.mp4, 23.86 s, 3840x2160 29.97 fps): why the bot goes on Railway, and signing up there.

sam-styling (skills/sam-styling) on the kit in sam.py, at cldinst1 v2's slower pace. Plan and word times: motion_scenario.md,
transcript.txt. The frame code (soft, compose, base_face, ...) is cldinst1's, as copied into cldinst2.

  F0   0.00-2.62   face punched in: "Bu sizga qanaqa foyda beradi?"
  P1   2.62-18.25  the bot lives in his laptop: on -> it answers on Instagram; off -> it dies; Railway (+ platforms like it):
                   the bot flies up into it and comes back to life; the laptop stays off and the bot keeps answering
  F1   18.25-19.85 face: a browser address bar low over the chest, "railway.com" types as he says it
  P2   19.85-end   railway.com: Railway's login rebuilt; Continue with Google; Google's account chooser; his dashboard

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
sam.FAMS.update({"inter": "Inter-VF.ttf", "gsans": "GoogleSansFlex-400.ttf", "gsans5": "GoogleSansFlex-500.ttf"})
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/cld+inst/cld+inst6.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 715
END = NFRAMES / FPS

# ================================================================ timeline (seconds; words from transcript.txt)
# "Bu sizga qanaqa foyda beradi?"
CAP0 = Caption([("Bu", 0.12, 0), ("sizga", 0.30, 0), ("qanaqa", 0.52, 1), ("foyda", 0.80, 1), ("beradi?", 1.06, 0)], t_out=1.95)
CAPS = [CAP0]

# "Misol uchun, hozir bizning botimiz faqat kompyuterimiz ichida yashab oʻtiribdi, va qachonki mening kompyuterim yoniq boʻlsa,
#  oʻsha bot ishlaydi."
P1 = (2.62, 18.25)
BOT = 2.82                      # "botimiz"         the AI bot
PC = 3.50                       # "kompyuterimiz"   the laptop builds around it
INSIDE = 4.00                   # "ichida"          the bot settles into the screen
ON = 6.33                       # "yoniq"           the power row, switched on
DM_T = 6.96                     # "bot"             the Instagram DM, someone writes
WORKS = 7.17                    # "ishlaydi"        line + dots, the reply, "Ishlayapti"
REPLY1 = (7.22, 7.62)
# "Ammo qachonki kompyuterimni oʻchirsam, u bot ham oʻchib qoladi."
CUR_IN = 8.23                   # "qachonki"        his cursor
OFF = 8.91                      # "oʻchirsam"       click: off, the screen goes dark
MSG2 = 9.43                     # "bot ham"         another message
DEAD = 9.73                     # "oʻchib qoladi"   the bot greys, the line greys, a red cross
# "Agar biz mana shu Railwayga oʻxshagan hosting platformalarida host qilsak, u bot biz kompyuterimizni oʻchirsak ham, bemalol ishlayveradi."
RW = 11.39                      # "Railwayga"
LIKE = 11.83                    # "oʻxshagan"       other platforms like it
HOSTING = 12.73                 # "hosting"
FLY, FLY_D = 13.87, 0.9         # "host qilsak"     the bot flies up into Railway
LAND = FLY + FLY_D
NOTE = 15.75                    # "kompyuterimizni" arrow; the note writes on "oʻchirsak ham"
ALIVE = 16.93                   # "bemalol"         Railway -> DM line, "Ishlayapti"
REPLY2 = (17.31, 17.78)         # "ishlayveradi"
DM_IN = ["Assalomu alaykum!", "Narxi qancha?"]                       # cldinst1's customer and wording
DM_OUT = ["Va alaykum assalom!", "Narxlar roʻyxatini yuboryapman."]

# "Shuning uchun, mana shu railway.com degan websaytga oʻtasiz,"
BAR = 18.50                     # "mana shu"        the address bar on the face
URL_T = (18.71, 19.51)          # "railway.com"
P2 = (19.85, END + 1.0)         # "websaytga"
LOAD = 20.23                    # "oʻtasiz"         the page loads
# "oʻzingizni Google akkauntingiz bilan roʻyxatdan oʻtvolasiz,"
CUR2 = 21.15
G_PICK = 21.58                  # "Google"          the Google button lit, GitHub dims
G_CLICK = 22.00                 # "akkauntingiz"    click -> Google's account chooser
ACC_CLICK = 22.50               # "roʻyxatdan"      his account
DONE = 22.90                    # "oʻtvolasiz"      his dashboard

PUNCH = [(0.0, P1[0] + 0.4)]
PUNCH_S, PUNCH_AT = 1.15, (0.47, 0.34)

# face <-> page, cldinst1 v2's slower version
T_PRE, T_BG, T_IN, T_OUT, T_BGOUT, T_BACK = 9 * FR, 8 * FR, 20 * FR, 10 * FR, 8 * FR, 18 * FR
FACE_BLUR, FACE_DIM, FACE_DRIFT = 26, 0.5, -18
PAGES = []                      # (t_in, t_out, draw fn, from_black) filled below


# ---- sound (sam-styling §9): a whoosh that swells into each page change, pops on arrivals, clicks, keys under typed text
def _pan(x):
    return round((x / 960 - 1) * 0.6, 2)


def _typing(t0, t1, x, db=-34, step=0.075):
    n = max(2, int((t1 - t0) / step))
    return [(round(t0 + (t1 - t0) * i / n + 0.012 * ((i * 7) % 3 - 1), 3), "key", db, _pan(x)) for i in range(n)]


SFX = [(P1[0], "whoosh", -27, 0.0), (P1[1], "whoosh", -29, 0.0), (P2[0], "whoosh", -27, 0.0), (FLY + 0.5, "whoosh", -33, 0.0)]
SFX += [(BOT, "pop", -30, _pan(560)), (PC, "pop", -31, _pan(560)), (ON, "pop", -31, _pan(560)), (DM_T, "pop", -30, _pan(1390)),
        (WORKS, "pop", -31, _pan(1390)), (MSG2, "pop", -30, _pan(1390)), (DEAD + 0.08, "pop", -30, _pan(950)),
        (RW, "pop", -30, _pan(950)), (LIKE, "pop", -33, _pan(560)), (LIKE + 0.12, "pop", -34, _pan(440)), (LAND, "pop", -30, _pan(1090)),
        (ALIVE, "pop", -31, _pan(1090)), (BAR, "pop", -31, 0.0), (LOAD, "pop", -32, 0.0), (G_CLICK + 0.08, "pop", -31, 0.0),
        (DONE + 0.12, "pop", -31, _pan(1560))]
SFX += [(OFF, "click", -26, _pan(640)), (G_CLICK, "click", -26, 0.0), (ACC_CLICK, "click", -26, 0.0)]
SFX += _typing(REPLY1[0], REPLY1[1], 1390) + _typing(REPLY2[0], REPLY2[1], 1390) + _typing(URL_T[0], URL_T[1], 960)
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


def avatar(c, cx, cy, r, kind="me", a=1.0, tone=0):
    if kind in ("me", "ustoz"):
        draw_image(c, "avatar" if kind == "me" else "ustoz", cx - r, cy - r, 2 * r, 2 * r, a)
    else:
        tones = [(70, 78, 92), (84, 76, 70), (64, 84, 80), (88, 80, 96), (78, 86, 70)]
        c.drawCircle(cx, cy, r, paint(tones[tone % len(tones)], a))
        icon(c, kind, cx, cy, r * 1.05, WHITE, 0.85 * a, 1.6)


def track(t, pts):
    """the cursor's position: eased moves between (time, point) keys"""
    if t <= pts[0][0]:
        return pts[0][1]
    for (t0, p0), (t1, p1) in zip(pts, pts[1:]):
        if t < t1:
            k = ease_io((t - t0) / (t1 - t0))
            return lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k)
    return pts[-1][1]


def status_pill(c, cx, cy, alive, a=1.0, size=19):
    """"● Ishlayapti" (blue dot) or "Ishlamayapti" (grey dot)"""
    if a <= 0.003:
        return
    s = "Ishlayapti" if alive >= 0.5 else "Ishlamayapti"
    w = text_w(s, size, 500) + 64
    h = size * 1.9
    x = cx - w / 2
    c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), paint(mix((40, 41, 46), (18, 36, 54), alive), a))
    c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), stroke(mix((90, 91, 98), BLUE, alive), 1.4, 0.8 * a))
    dot = mix((130, 131, 138), BLUE, alive)
    if alive >= 0.5:
        ph = (math.sin(c_time[0] * 5.0) + 1) / 2                         # a slow heartbeat on the live dot
        c.drawCircle(x + 26, cy, 7 + 4 * ph, paint(BLUE, 0.25 * a * alive))
    c.drawCircle(x + 26, cy, 6, paint(dot, a))
    text(c, s, x + 44, cy + size * 0.36, size, mix((190, 190, 196), WHITE, alive), a, 500)


c_time = [0.0]                  # the frame's time, for the heartbeat


# ================================================================ P1: the bot lives in the laptop; Railway keeps it alive
LX, LY = 560, 510               # the laptop's screen centre
SW, SH = 440, 280
BX, BY = LX, 482                # the bot inside the screen
DX, DY, DW, DH = 1120, 262, 540, 560          # the Instagram DM window
CX, CY, CW, CH = 950, 160, 470, 170           # the Railway hosting card
SLOT = (CX + CW / 2 - 76, CY)                  # where the bot lands in the card
GHOSTS = [(616, 160), (486, 160)]              # platforms like Railway
DM_BLUE = (55, 151, 240)
POWER = (LX, 742)                              # the power row
TOG = (POWER[0] + 83, POWER[1])               # the switch's centre
SLIDE = DM_T - 0.4              # the laptop starts centred and slides left as the DM arrives


def lap_dx(t):
    return 400 * (1 - move(t, SLIDE, 0.85))


def cam(t):
    """the page steps down a little when Railway arrives above, so the whole diagram stays centred"""
    return 46 * move(t, RW - 0.35, 0.9)


def screen_on(t):
    return 1.0 - smooth(prog(t, OFF + 0.03, 0.35))


def draw_laptop(c, t):
    on = screen_on(t)
    x, y = LX - SW / 2, LY - SH / 2
    c.drawRRect(rrect(LX - 270, y + SH + 2, 540, 20, 8), paint((58, 59, 66)))
    c.drawRRect(rrect(LX - 50, y + SH + 2, 100, 7, 3), paint((36, 37, 43)))
    window(c, x, y, SW, SH, 18, fill=(16, 17, 22))
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeLinear([skia.Point(x, y), skia.Point(x + SW, y + SH)],
                                               [col(mix((7, 7, 10), (26, 44, 70), on)), col(mix((5, 5, 8), (14, 20, 34), on))]))
    c.drawRRect(rrect(x + 10, y + 10, SW - 20, SH - 20, 10), g)


def power_row(c, t, a=1.0, lit=0.0):
    on = 1 - ease_io(prog(t, OFF, 0.16))
    w, h = 290, 70
    x, y = POWER[0] - w / 2, POWER[1] - h / 2
    window(c, x, y, w, h, 22, a, fill=(30, 31, 36))
    icon(c, "power", x + 40, POWER[1], 28, mix((150, 151, 158), BLUE, on), a, 1.8)
    text(c, "Yoniq" if on >= 0.5 else "Oʻchiq", x + 72, POWER[1] + 9, 26, WHITE, a, 500)
    toggle(c, TOG[0] - 33, TOG[1] - 18, 66, 36, on, a)
    if lit > 0.003:
        c.drawRRect(rrect(x - 5, y - 5, w + 10, h + 10, 27), stroke(BLUE, 3, lit * a))


def dm_window(c, t):
    x, y = DX, DY
    window(c, x, y, DW, DH, 30)
    avatar(c, x + 58, y + 50, 28, "user", tone=1)
    text(c, "Mijoz", x + 100, y + 46, 26, WHITE, 1, 600)
    text(c, "Instagram", x + 100, y + 73, 18, WHITE, SEC, 400)
    draw_image(c, "instagram", x + DW - 74, y + 28, 44, 44)
    c.drawLine(x, y + 98, x + DW, y + 98, stroke(WHITE, 1.2, 0.09))
    right = x + DW - 26
    for s, t0, by in ((DM_IN[0], DM_T, y + 124), (DM_IN[1], MSG2, y + 304)):
        k = pop(t, t0)
        if k > 0:
            with FX(c, k, x + 60, by + 29, s0=0.7, blur=4, rise=16, bounds=skia.Rect.MakeXYWH(x, by - 40, DW, 140)):
                c.drawRRect(rrect(x + 26, by, text_w(s, 26, 400) + 52, 58, 29), paint(CHIP))
                text(c, s, x + 52, by + 38, 26, WHITE, 1, 400)
    for s, (t0, t1), by in ((DM_OUT[0], REPLY1, y + 208), (DM_OUT[1], REPLY2, y + 388)):
        if t >= t0:
            shown = typed(s, t, t0, t1)
            bw = text_w(shown, 26, 400) + 52
            ka = pop(t, t0, 0.3)
            c.drawRRect(rrect(right - bw, by, bw, 58, 29), paint(DM_BLUE, ka))
            text(c, shown, right - bw + 26, by + 38, 26, WHITE, ka, 400)
            icon(c, "bot", right - 132, by - 20, 22, BLUE, ka, 1.8)
            text(c, "AI bot", right - 114, by - 12, 19, BLUE, ka, 600)
    c.drawRRect(rrect(x + 26, y + DH - 82, DW - 52, 56, 28), stroke(WHITE, 1.4, 0.16))
    text(c, "Xabar yozing…", x + 56, y + DH - 46, 22, WHITE, 0.35, 400)


def railway_card(c, t):
    x, y = CX - CW / 2, CY - CH / 2
    window(c, x, y, CW, CH, 28)
    draw_image(c, "railway", x + 34, CY - 52, 64, 64)
    text(c, "Railway", x + 116, CY - 8, 36, WHITE, 1, 600)
    kh = smooth(prog(t, HOSTING - 0.05, 0.35))
    if kh > 0:
        text(c, "Hosting platforma", x + 116, CY + 26, 21, WHITE, SEC * kh, 400, blur=4 * (1 - kh))
    slot = 1 - smooth(prog(t, LAND - 0.1, 0.3))                             # the empty slot until the bot lands
    if slot > 0.003:
        sx, sy = SLOT
        c.drawRRect(rrect(sx - 50, sy - 50, 100, 100, 23), stroke(WHITE, 2.0, 0.35 * slot, PathEffect=skia.DashPathEffect.Make([8, 8], 0)))
    ka = pop(t, ALIVE)
    if ka > 0:
        with FX(c, ka, x + 140, CY + 54, s0=0.85, blur=4, bounds=skia.Rect.MakeXYWH(x, CY + 20, 300, 70)):
            status_pill(c, x + 112 + 96, CY + 56, 1.0, size=18)


def bot_state(t):
    """the bot's centre, size, grey, label alpha"""
    if t < LAND:
        s0 = 170 * (1 - move(t, INSIDE, 0.6)) + 116 * move(t, INSIDE, 0.6)
        grey = smooth(prog(t, DEAD, 10 * FR))
        if t < FLY:
            return BX + lap_dx(t), BY, s0, grey, 1.0, 0.0
        k = move(t, FLY, FLY_D)
        ax, ay = BX, BY
        bx, by = SLOT
        qx, qy = bx, ay - 10                                                # right first, then straight up into the slot from below,
        px = (1 - k) ** 2 * ax + 2 * (1 - k) * k * qx + k * k * bx          # clear of the card's text
        py = (1 - k) ** 2 * ay + 2 * (1 - k) * k * qy + k * k * by
        return px, py, lerp(116, 100, k), grey, 1 - smooth(prog(t, FLY, 0.25)), 5 * math.sin(math.pi * k)
    grey = 1 - smooth(prog(t, LAND - 0.05, 0.35))
    return SLOT[0], SLOT[1], 100, grey, 0.0, 0.0


def p1(c, t):
    c_time[0] = t
    c.save()
    c.translate(0, cam(t))
    ox = lap_dx(t)
    dead = smooth(prog(t, DEAD, 10 * FR))
    gone = smooth(prog(t, ALIVE - 0.2, 0.4))                                # the old line and its cross fade when the new one runs
    # the laptop -> DM line, then the Railway -> DM line (drawn first, under the objects)
    if t >= WORKS - 0.1:
        dotted(c, curve_path((LX + ox + SW / 2 + 6, BY + 10), (DX - 6, DY + 208 + 29)), ease_out(prog(t, WORKS - 0.05, 0.4)), t,
               rgb=mix(WHITE, (120, 120, 126), dead), a=0.55 * (1 - 0.45 * dead) * (1 - gone), flow=prog(t, WORKS, 0.3) * (1 - dead))
    if t >= ALIVE - 0.1:
        p = skia.Path()
        p.moveTo(CX + CW / 2 + 6, CY)
        p.cubicTo(CX + CW / 2 + 150, CY, DX + DW / 2 - 40, CY + 10, DX + DW / 2 - 40, DY - 6)
        dotted(c, p, ease_out(prog(t, ALIVE - 0.05, 0.45)), t, flow=prog(t, ALIVE + 0.2, 0.3))
    # the laptop
    c.save()
    c.translate(ox, 0)
    k = pop(t, PC)
    if k > 0:
        with FX(c, k, LX, LY, s0=0.88, rise=26, bounds=B(LX, LY + 30, SW + 120, SH + 80)):
            draw_laptop(c, t)
    # the power row on "yoniq"
    k = pop(t, ON)
    if k > 0:
        with FX(c, k, POWER[0], POWER[1], s0=0.88, rise=16, bounds=B(POWER[0], POWER[1], 300, 80, m=40)):
            power_row(c, t, lit=prog(t, ON + 0.1, 0.25) * (1 - prog(t, ON + 0.9, 0.4)))
    c.restore()
    # the DM
    k = pop(t, DM_T)
    if k > 0:
        with FX(c, k, DX + DW / 2, DY + DH / 2, s0=0.9, rise=30, bounds=skia.Rect.MakeXYWH(DX - 90, DY - 90, DW + 180, DH + 180)):
            dm_window(c, t)
    # the cross on the dead line
    kx = pop(t, DEAD + 0.05) * (1 - gone)
    if kx > 0:
        mx, my = (LX + SW / 2 + DX) / 2, (BY + 10 + DY + 237) / 2
        with FX(c, kx, mx, my, s0=0.5, blur=4, bounds=B(mx, my, 60, m=30)):
            c.drawCircle(mx, my, 24, paint((14, 15, 20)))
            c.drawCircle(mx, my, 20, paint(RED))
            icon(c, "x", mx, my, 24, WHITE, 1.0, 2.6)
    # Railway, and the platforms like it
    for i, (gx, gy) in enumerate(GHOSTS):
        k = pop(t, LIKE + 0.12 * i)
        if k > 0:
            with FX(c, k, gx, gy, bounds=B(gx, gy, 96, m=40)):
                dark_tile(c, "server", gx, gy, 92, a=0.6 - 0.12 * i, dashed=1.0, fill=0.45)
    k = pop(t, RW)
    if k > 0:
        with FX(c, k, CX, CY, s0=0.88, rise=24, bounds=B(CX, CY, CW, CH, m=80)):
            railway_card(c, t)
    # the bot: in the screen, then up into Railway
    k = pop(t, BOT)
    if k > 0:
        bx, by, size, grey, la, blur = bot_state(t)
        lit = prog(t, ALIVE, 0.3)
        with FX(c, k, bx, by, blur_abs=blur, bounds=B(bx, by, size, m=110)):
            if grey > 0.003:
                with FX(c, 1.0, a=1.0, grey=grey, dim=0.15 * grey, bounds=B(bx, by, size, m=90)):
                    dark_tile(c, "bot", bx, by, size, label="AI bot" if la > 0.003 else None, la=la, lit=lit)
            else:
                dark_tile(c, "bot", bx, by, size, label="AI bot" if la > 0.003 else None, la=la, lit=lit)
    # its status in the screen, while it lives there
    ks = pop(t, WORKS) * (1 - smooth(prog(t, FLY - 0.1, 0.3)))
    if ks > 0:
        with FX(c, ks, LX + ox, LY + 108, s0=0.85, blur=4, bounds=B(LX, LY + 108, 260, 50, m=30)):
            status_pill(c, LX + ox, LY + 108, 1 - dead, size=19)
    # "kompyuterimizni oʻchirsak ham": an arrow and a note to the dark laptop
    if t >= NOTE:
        arrow(c, (236, 362), (LX - SW / 2 + 6, LY - SH / 2 + 34), -0.28, ease_out(prog(t, NOTE, 0.38)), w=3.0)
        hand(c, "kompyuter oʻchiq", 70, 336, 42, ease_io(prog(t, NOTE + 0.45, 0.6)))
    # his cursor switches it off
    if CUR_IN <= t < OFF + 1.0:
        pts = [(CUR_IN, (820, 960)), (OFF - 0.08, (TOG[0] + 4, TOG[1] + 6)), (OFF + 0.4, (TOG[0] + 4, TOG[1] + 6)), (OFF + 1.0, (860, 980))]
        px, py = track(t, pts)
        click_ring(c, TOG[0], TOG[1], t, OFF)
        cursor(c, px, py, 2.4, prog(t, CUR_IN, 0.2) * (1 - prog(t, OFF + 0.6, 0.35)), press_k(t, OFF))
    c.restore()


PAGES += [(P1[0], P1[1], p1, False)]


# ================================================================ F1: the address bar on his chest
def fo_bar(c, t):
    k = pop(t, BAR)
    if k <= 0:
        return
    ko = smooth(prog(t, P2[0] - T_PRE, T_PRE))
    if ko >= 1:
        return
    w, h = 600, 82
    cx, cy = 960, 900
    with FX(c, k, cx, cy, s0=0.9, rise=24, a=k * (1 - ko), blur_abs=10 * ko, bounds=B(cx, cy, w, h, m=60)):
        x, y = cx - w / 2, cy - h / 2
        soft_shadow(c, x, y, w, h, h / 2, 0.5, 22, 12)
        c.drawRRect(rrect(x, y, w, h, h / 2), paint(UI, 0.96))
        c.drawRRect(rrect(x + 0.7, y + 0.7, w - 1.4, h - 1.4, h / 2), stroke(WHITE, 1.4, 0.2))
        icon(c, "globe", x + 50, cy, 30, WHITE, 0.6, 1.7)
        url = typed("railway.com", t, URL_T[0], URL_T[1])
        text(c, url, x + 86, cy + 12, 34, WHITE, 1, 400)
        if t < URL_T[1] + 0.4 and int(t * 2.4) % 2 == 0:                     # the caret
            cxr = x + 88 + text_w(url, 34, 400)
            c.drawRect(skia.Rect.MakeXYWH(cxr, cy - 18, 2.5, 36), paint(BLUE))


def bar_alpha(t):
    return pop(t, BAR) * (1 - smooth(prog(t, P2[0] - T_PRE, T_PRE)))


# ================================================================ P2: railway.com -> Continue with Google -> his dashboard
WX, WY, WW, WH = 300, 92, 1320, 900
RW_BG, RW_LINE, RW_GREY = (19, 17, 28), (33, 31, 45), (135, 133, 147)
LC = 960, 548                    # the login card's centre
GBTN = (960, 684)                # the Google button's centre (in the card's own units)
LS = 1.15                        # the login card is drawn 15 % larger than Railway's own proportions, to read at 1080p
GBTN_S = (LC[0] + (GBTN[0] - LC[0]) * LS, LC[1] + (GBTN[1] - LC[1]) * LS)
ACC = (960, 628)                 # his row in Google's chooser


def railway_login(c, t, pick):
    cx, cy = LC
    w, h = 480, 410
    x, y = cx - w / 2, cy - h / 2 - 20
    c.drawRRect(rrect(x, y, w, h, 16), paint(RW_BG))
    c.drawRRect(rrect(x, y, w, h, 16), stroke(RW_LINE, 1.6))
    draw_image(c, "railway", cx - 42, y + 40, 84, 84)
    ctext(c, "Welcome to Railway", cx, y + 170, 29, WHITE, 1, 500, fam="inter")
    ctext(c, "Instant deployments, effortless scale", cx, y + 210, 22, RW_GREY, 1, 400, fam="inter")
    bw, bh = 420, 54
    # GitHub (shown neutral, not Railway's purple) dims when Google is picked
    gy = y + 262
    a_gh = 1 - 0.55 * pick
    c.drawRRect(rrect(cx - bw / 2, gy, bw, bh, 9), paint((46, 44, 58), a_gh))
    icon(c, "github", cx - 108, gy + bh / 2, 24, WHITE, a_gh, 1.9)
    text(c, "Continue with GitHub", cx - 86, gy + bh / 2 + 8, 21, WHITE, a_gh, 500, fam="inter")
    gy2 = GBTN[1] - bh / 2
    pr = press_k(t, G_CLICK)
    c.save()
    c.translate(cx, GBTN[1]); c.scale(1 - 0.03 * pr, 1 - 0.03 * pr); c.translate(-cx, -GBTN[1])
    c.drawRRect(rrect(cx - bw / 2, gy2, bw, bh, 9), paint(RW_LINE))
    c.drawRRect(rrect(cx - bw / 2, gy2, bw, bh, 9), stroke((51, 50, 62), 1.5))
    draw_image(c, "google_g", cx - 120, gy2 + bh / 2 - 12, 24, 24)
    text(c, "Continue with Google", cx - 86, gy2 + bh / 2 + 8, 21, WHITE, 1, 500, fam="inter")
    if pick > 0.003:
        c.drawRRect(rrect(cx - bw / 2 - 6, gy2 - 6, bw + 12, bh + 12, 14), stroke(BLUE, 3, pick))
    c.restore()
    ctext(c, "Log in using email", cx, y + h + 44, 18, RW_GREY, 1, 400, fam="inter")


def google_chooser(c, t):
    cx, cy = 960, 560
    w, h = 580, 372
    x, y = cx - w / 2, cy - h / 2
    soft_shadow(c, x, y, w, h, 20, 0.55, 30, 16)
    c.drawRRect(rrect(x, y, w, h, 20), paint(WHITE))
    draw_image(c, "google_g", x + 34, y + 30, 26, 26)
    text(c, "Sign in with Google", x + 72, y + 51, 19, (68, 71, 70), 1, 400, fam="gsans")
    c.drawLine(x, y + 78, x + w, y + 78, stroke(BLACK, 1.2, 0.1))
    text(c, "Choose an account", x + 34, y + 136, 34, (31, 31, 31), 1, 400, fam="gsans")
    text(c, "to continue to ", x + 34, y + 174, 20, (68, 71, 70), 1, 400, fam="gsans")
    text(c, "Railway", x + 34 + text_w("to continue to ", 20, 400, "gsans"), y + 174, 20, (11, 87, 208), 1, 500, fam="gsans5")
    ry = ACC[1]
    hov = prog(t, ACC_CLICK - 0.25, 0.15)
    if hov > 0:
        c.drawRect(skia.Rect.MakeXYWH(x, ry - 38, w, 76), paint((232, 240, 254), hov))
    avatar(c, x + 60, ry, 24, "me")
    text(c, "Xondamir Xolmurodov", x + 100, ry - 4, 21, (31, 31, 31), 1, 500, fam="gsans5")
    c.drawRRect(rrect(x + 100, ry + 10, 200, 11, 5.5), paint(BLACK, 0.12))     # the email, left out on purpose
    c.drawLine(x, ry + 44, x + w, ry + 44, stroke(BLACK, 1.2, 0.1))
    c.drawCircle(x + 60, ry + 88, 20, stroke((95, 99, 104), 1.6))
    icon(c, "user", x + 60, ry + 88, 24, (95, 99, 104), 1, 1.6)
    text(c, "Use another account", x + 100, ry + 95, 20, (31, 31, 31), 1, 500, fam="gsans5")


def railway_dash(c, t):
    x0, y0 = WX, WY + 64
    c.drawLine(x0, y0 + 74, x0 + WW, y0 + 74, stroke(RW_LINE, 1.6))
    draw_image(c, "railway", x0 + 36, y0 + 19, 36, 36)
    text(c, "Projects", x0 + 90, y0 + 46, 22, WHITE, 1, 500, fam="inter")
    skel(c, x0 + 210, y0 + 33, 80, 10, 1, k=0.14)
    skel(c, x0 + 314, y0 + 33, 70, 10, 1, k=0.14)
    ax, ay = x0 + WW - 62, y0 + 37
    ka = pop(t, DONE + 0.12)
    with FX(c, ka, ax, ay, s0=0.6, blur=4, bounds=B(ax, ay, 60, m=30)):
        avatar(c, ax, ay, 21, "me")
        c.drawCircle(ax, ay, 26, stroke(BLUE, 3, prog(t, DONE + 0.3, 0.3)))
    text(c, "Projects", x0 + 60, y0 + 170, 36, WHITE, 1, 600, fam="inter")
    c.drawRRect(rrect(x0 + WW - 200, y0 + 132, 140, 50, 9), paint((46, 44, 58)))
    ctext(c, "+ New", x0 + WW - 130, y0 + 165, 21, WHITE, 1, 500, fam="inter")
    bx, by, bw, bh = x0 + 60, y0 + 222, WW - 120, 300
    c.drawRRect(rrect(bx, by, bw, bh, 16), stroke((70, 68, 84), 2.0, 1, PathEffect=skia.DashPathEffect.Make([10, 9], 0)))
    ctext(c, "+ New Project", x0 + WW / 2, by + bh / 2 + 10, 28, RW_GREY, 1, 500, fam="inter")


def p2(c, t):
    x, y, w, h = WX, WY, WW, WH
    window(c, x, y, w, h, 24)
    c.save()
    c.clipRRect(rrect(x, y, w, h, 24), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y + 64, w, h - 64), paint(RW_BG))
    c.restore()
    for i in range(3):
        c.drawCircle(x + 30 + i * 20, y + 32, 6, paint(WHITE, 0.28))
    c.drawRRect(rrect(x + 110, y + 12, 640, 40, 20), paint(BLACK, 0.35))
    icon(c, "lock", x + 136, y + 32, 17, WHITE, 0.55)
    done = t >= DONE + 0.05
    text(c, "railway.com" + ("/dashboard" if done else ""), x + 156, y + 40, 21, WHITE, 0.85, 400)
    c.drawLine(x, y + 64, x + w, y + 64, stroke(WHITE, 1.2, 0.09))
    lk = prog(t, P2[0] + 0.05, LOAD - P2[0] + 0.05)                       # the loading line
    if 0 < lk < 1 or (t < LOAD + 0.35 and lk >= 1):
        c.drawRect(skia.Rect.MakeXYWH(x, y + 63, w * ease_out(lk), 3), paint(BLUE, 1 - prog(t, LOAD + 0.1, 0.25)))
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x, y + 65, w, h - 65))
    kl = ease_soft(prog(t, LOAD - 0.05, 0.45))
    sw = smooth(prog(t, DONE, 0.4))
    if kl > 0 and sw < 1:
        pick = smooth(prog(t, G_PICK, 0.3))
        with FX(c, kl, LC[0], LC[1], s0=0.97, blur=8, rise=30, a=kl * (1 - sw), blur_abs=8 * sw,
                bounds=skia.Rect.MakeXYWH(x, y + 65, w, h - 65)):
            c.save()
            c.translate(*LC); c.scale(LS, LS); c.translate(-LC[0], -LC[1])
            railway_login(c, t, pick)
            c.restore()
    if sw > 0:
        with FX(c, sw, LC[0], LC[1], s0=0.98, blur=8, rise=24, bounds=skia.Rect.MakeXYWH(x, y + 65, w, h - 65)):
            railway_dash(c, t)
    c.restore()
    # Google's chooser over the page
    kg = pop(t, G_CLICK + 0.08) * (1 - smooth(prog(t, DONE - 0.1, 0.3)))
    if kg > 0:
        with FX(c, kg, 960, 560, s0=0.92, blur=6, rise=20, bounds=B(960, 560, 580, 372, m=80)):
            google_chooser(c, t)
    # his cursor: to Google, click; to his account, click
    if t >= CUR2:
        pts = [(CUR2, (1380, 920)), (G_PICK + 0.25, (GBTN_S[0] + 50, GBTN_S[1] + 6)), (G_CLICK + 0.2, (GBTN_S[0] + 50, GBTN_S[1] + 6)),
               (ACC_CLICK - 0.06, (ACC[0] - 60, ACC[1] + 4)), (ACC_CLICK + 0.3, (ACC[0] - 60, ACC[1] + 4)), (DONE + 0.6, (1340, 760))]
        px, py = track(t, pts)
        click_ring(c, GBTN_S[0] + 44, GBTN_S[1], t, G_CLICK)
        click_ring(c, ACC[0] - 64, ACC[1], t, ACC_CLICK, (60, 120, 220))
        cursor(c, px, py, 2.4, prog(t, CUR2, 0.2) * (1 - prog(t, DONE + 0.4, 0.4)), max(press_k(t, G_CLICK), press_k(t, ACC_CLICK)))


PAGES += [(P2[0], P2[1], p2, False)]


# ================================================================ the frame (cldinst1)
def face_overlays(c, t):
    for cap in CAPS:
        cap.draw(c, t)
    fo_bar(c, t)


def face_dim(t):
    d = 0.0
    for a, b in PUNCH:
        if a <= t < b:
            d = 0.2
    return d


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
    """the lower part of the picture darkens a little while a caption (or the address bar) is up"""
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
    np_lower_dim(out, max([cap.alpha(t) for cap in CAPS] + [0.75 * bar_alpha(t)]))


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
    if BAR - 0.2 <= t < P2[0]:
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
