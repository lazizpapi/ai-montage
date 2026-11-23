"""2cld (sources/Claude-Course/2cld.mp4, 16.85 s, 3840x2160 29.97 fps): the Claude course, incognito mode.

The clusag look on the clusag kit (../clusag_kit/kit.py), as 1cld: Claude's cream page, ink, one orange; Source Serif 4 + Inter.
One continuous take (no jump cuts), so after the opening it is one long B-roll with a push in the middle (91 %):

  F1  0.42-2.33    right of the head: the Google chip, the incognito disc joins it on "bu narsa bor"
  B1  1.55-end     Google: a browser window; the Inkognito switch flips on "yoqish" and the window goes dark (Chrome's incognito);
                   a search types and runs; the search and two sites lift out as chips; the window glides left, a "Tarix" card
                   lands; the chips fly to it and fade out; a big 0 on "qolmaydi".
                   push -> claude.ai: the cursor clicks the ghost on "inkognito", the page goes dark as in the user's screenshot
                   (src/claude_incognito.png: spark + "You're incognito", dashed dark composer, the grey info line);
                   Google = Claude on "ham xuddi shunaqa"; a question types and sends; Claude's reply grows, held to the end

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
SRC = f"{ROOT}/sources/Claude-Course/2cld.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 505
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt, MMS times)
TIN, TOUT = 0.78, 0.55          # his video shrinks into a window and dissolves into the page
B1 = (1.55, 999.0)              # after "bor" (1.52); held to the end

# "Axir, Google'da ham bu narsa bor,"
F1_G = 0.42                     # "Google'da"        the Google chip
F1_INC = 0.98                   # "bu narsa bor"     the incognito disc joins it
# "Google'da bu funksiyani yoqish orqali, siz nimadirni poisk qilib koʻrsangiz, yaʼni izlab koʻrsangiz,"
FUNK = 2.48                     # "funksiyani"       an orange ring round the Inkognito switch
YOQ = 2.90                      # "yoqish"           the switch flips, the window goes dark
TYPE1 = (3.78, 4.62)            # "nimadirni poisk qilib"
QUERY = "sovgʻa gʻoyalari"      # my wording
ENTER = 5.24                    # "izlab"
# "oʻsha yozgan narsalaringiz, kirgan websaytlaringiz hech qanaqa oʻzining xotirasida saqlanib qolmaydi."
LIFT = [6.42, 7.36, 7.66]       # "yozgan", "kirgan", "websaytlaringiz"
GLIDE = 8.55                    # "hech qanaqa"      the window glides left with the chips
GLIDE_DUR = 0.6
TARIX_IN = 9.30                 # "xotirasida"       the Tarix card lands
FLY = [9.62, 9.74, 9.86]        # "saqlanib"         the chips fly to Tarix and fade out as they reach it
FLY_DUR = 0.5
ZERO = 10.30                    # "qolmaydi"         the big 0
# "Va inkognito rejimi ham xuddi shunaqa."
PUSH = 10.80                    # (the pause before "Va")   push to claude.ai
CUR_IN = 10.92
CLICK = 11.40                   # "inkognito"        the cursor clicks the ghost; the page goes dark
HEAD = 11.52                    #                    "Siz inkognitodasiz"
INFO = 11.80                    # "rejimi"           the info line
PAIR = [12.10, 12.27, 12.47]    # "ham", "xuddi", "shunaqa"   Google = Claude
# "Misal uchun, siz bu yerda har qanaqa narsani soʻrashingiz mumkin, misal uchun, deylik…"
TYPE2 = (13.90, 15.08)          # "har qanaqa narsani soʻrashingiz"
ASK = "Doʻstimga qanday sovgʻa olsam boʻladi?"     # my wording
SEND = 15.22                    # "mumkin"
REPLY = 15.80                   # "misal"

MOVES = [(B1[0], B1[0] + TIN, 8), (GLIDE, GLIDE + GLIDE_DUR, 6), (FLY[0], FLY[-1] + FLY_DUR, 4), (PUSH, PUSH + 0.6, 8),
         (CUR_IN, CLICK, 4), (SEND, SEND + 0.6, 6)]
ACTIVE_FROM = 0.0

SFX = [  # (time, kind, peak dB, pan)
    (F1_G, "pop", -30, 0.5), (F1_INC, "pop", -31, 0.6), (B1[0] + 0.05, "swish", -30, 0.0),
    (YOQ, "click", -26, 0.4), (ENTER, "click", -27, 0.0)] + [
    (t0, "pop", -31, -0.1 + i * 0.1) for i, t0 in enumerate(LIFT)] + [
    (GLIDE, "swish", -32, 0.0), (TARIX_IN, "pop", -31, 0.5), (FLY[0], "swish", -35, 0.3), (ZERO, "thump", -28, 0.5),
    (PUSH, "swish", -31, 0.0), (CLICK, "click", -26, 0.6), (HEAD, "pop", -30, 0.0),
    (PAIR[0], "pop", -31, -0.3), (PAIR[2], "pop", -31, 0.3), (SEND, "click", -26, 0.3), (SEND + 0.24, "pop", -31, 0.3)]

# ---------------------------------------------------------------- colours borrowed from the products
# Chrome (light, then incognito): the tab strip, the toolbar + active tab, the page, the search box, text
CH_STRIP = ((222, 225, 230), (32, 33, 36))
CH_TOOL = ((255, 255, 255), (53, 54, 58))
CH_PAGE = ((255, 255, 255), (32, 33, 36))
CH_FIELD = ((241, 243, 244), (40, 41, 44))
CH_BOX = ((255, 255, 255), (48, 49, 52))
CH_TXT = ((60, 64, 67), (232, 234, 237))
CH_MUTE = (154, 160, 166)
# claude.ai incognito (sampled from the user's screenshot src/claude_incognito.png)
CL_BG = (25, 25, 25)
CL_COMP = (48, 48, 48)
CL_EDGE = (100, 100, 98)
CL_TXT = (239, 239, 239)
CL_INFO = (165, 163, 156)
CL_SKEL = (62, 62, 60)


def dmix(pair, k):
    return mix(pair[0], pair[1], k)


# ---------------------------------------------------------------- small pieces
def page(c, rgb=PAGE):
    c.drawRect(skia.Rect.MakeWH(W, H), paint(rgb))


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


def toggle(c, x, y, h, on, a=1.0):
    """a switch (clusag3's), x/y = its left/top; on in 0..1"""
    w = h * 1.75
    c.drawRRect(rrect(x, y, w, h, h / 2), paint(mix(BAR_GREY, ACCENT, on), a))
    c.drawCircle(x + lerp(h / 2, w - h / 2, smooth(on)), y + h / 2, h * 0.4, paint(WHITE, a))


def incog_icon(c, cx, cy, size, rgb, a=1.0):
    """Chrome's incognito mark (a hat over round glasses), drawn in a 24-unit box"""
    if a <= 0.002:
        return
    c.save()
    c.translate(cx - size / 2, cy - size / 2)
    c.scale(size / 24, size / 24)
    p = paint(rgb, a)
    hat = skia.Path()
    hat.moveTo(5.0, 10.3)
    hat.lineTo(6.9, 4.7)
    hat.quadTo(7.4, 3.2, 8.9, 3.7)
    hat.lineTo(12.0, 4.7)
    hat.lineTo(15.1, 3.7)
    hat.quadTo(16.6, 3.2, 17.1, 4.7)
    hat.lineTo(19.0, 10.3)
    hat.close()
    c.drawPath(hat, p)
    c.drawRRect(rrect(1.6, 10.0, 20.8, 2.3, 1.15), p)
    s = stroke(rgb, 1.75, a)
    c.drawCircle(7.2, 17.3, 3.1, s)
    c.drawCircle(16.8, 17.3, 3.1, s)
    br = skia.Path()
    br.moveTo(10.3, 17.0)
    br.quadTo(12.0, 15.7, 13.7, 17.0)
    c.drawPath(br, s)
    c.restore()


def ghost_icon(c, cx, cy, size, rgb, a=1.0):
    """claude.ai's incognito ghost (the user's screenshot): a dome, three little feet, two square eyes cut out"""
    if a <= 0.002:
        return
    c.save()
    c.translate(cx - size / 2, cy - size / 2)
    c.scale(size / 24, size / 24)
    p = skia.Path()
    p.moveTo(4.0, 11.6)
    p.arcTo(skia.Rect.MakeLTRB(4.0, 3.6, 20.0, 19.6), 180, 180, False)
    p.lineTo(20.0, 19.8)
    xs = [20.0, 14.67, 9.33, 4.0]
    for i in range(3):
        p.quadTo((xs[i] + xs[i + 1]) / 2, 22.4, xs[i + 1], 19.8)
    p.close()
    p.addRRect(rrect(8.3, 9.7, 2.1, 3.1, 0.5))
    p.addRRect(rrect(13.6, 9.7, 2.1, 3.1, 0.5))
    p.setFillType(skia.PathFillType.kEvenOdd)
    c.drawPath(p, paint(rgb, a))
    c.restore()


def icon_chip(c, label, draw_icon, size, fg, bg, border):
    """a chip centred on (0, 0) with one of the icons drawn in code (incog_icon, ghost_icon) before the label"""
    h = size * 1.9
    iw = size * 1.25
    w = tw(label, "uisb", size) + size * 1.4 + iw
    x = -w / 2
    soft_shadow(c, x, -h / 2, w, h, h / 2, a=0.12, sigma=size * 0.4, dy=size * 0.15)
    c.drawRRect(rrect(x, -h / 2, w, h, h / 2), paint(bg))
    c.drawRRect(rrect(x, -h / 2, w, h, h / 2), stroke(border, 3))
    draw_icon(c, x + size * 0.7 + size * 0.45, 0, size * 0.95, fg)
    text(c, label, x + size * 0.7 + iw, size * 0.36, "uisb", size, fg)
    return w


def sprite_at(name, size, shadow=True):
    return lambda cc: draw_sprite(cc, name, 0, 0, size, shadow=shadow)


# ---------------------------------------------------------------- F1: Google has it too (right of the head)
F1_X, F1_Y = 3010, 880
F1_SIZE = 100


def f1_chip(c, t):
    if not (F1_G <= t < B1[0] + TIN):
        return
    pw = 60 + 120 + 34 + tw("Google", "uisb", F1_SIZE) + 80
    ph = 210

    def pill_fn(cc):
        soft_shadow(cc, -pw / 2, -ph / 2, pw, ph, ph / 2, a=0.2, sigma=40, dy=16)
        cc.drawRRect(rrect(-pw / 2, -ph / 2, pw, ph, ph / 2), paint(WHITE))
        draw_sprite(cc, "google", -pw / 2 + 60 + 60, 0, 120, shadow=False)
        text(cc, "Google", -pw / 2 + 60 + 120 + 34, F1_SIZE * 0.36, "uisb", F1_SIZE, INK)

    def disc_fn(cc):
        cc.drawCircle(0, 8, 108, paint((0, 0, 0), 0.22, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22)))
        cc.drawCircle(0, 0, 108, paint(CH_TOOL[1]))
        cc.drawCircle(0, 0, 108, stroke(WHITE, 8))
        incog_icon(cc, 0, 2, 132, CH_TXT[1])
    put(c, t, F1_G - 0.04, F1_X, F1_Y, pill_fn, 0.55)
    put(c, t, F1_INC - 0.04, F1_X + pw / 2 + 70, F1_Y, disc_fn, 0.5)


# ---------------------------------------------------------------- B1: Google's incognito window
WW, WH = 2600, 1660             # the window, in its own coordinates
STRIP_H, TOOL_H = 120, 250
WIN0 = (620, 250, 1.0)          # x, y, scale: centred
WIN1 = (170, 400, 0.82)         # after the glide: left, beside the Tarix card
BOX = (500, 900, 1600, 160)     # the search box
RES_Y = [1120, 1285, 1450]
RES_W = [(880, 520), (760, 600), (820, 440)]
TX, TY, TW_, TH_ = 2480, 400, 1200, 1360     # the Tarix card
ROW_Y, ROW_H = [310, 470, 630], 130


def win_xform(t):
    g = ease_in_out((t - GLIDE) / GLIDE_DUR)
    return lerp(WIN0[0], WIN1[0], g), lerp(WIN0[1], WIN1[1], g), lerp(WIN0[2], WIN1[2], g)


def chip_home(i):
    """where lifted chip i sits, in window coordinates (centre)"""
    if i == 0:
        return BOX[0] + 160 + tw(QUERY, "ui", 72) / 2 + 40, BOX[1] + BOX[3] / 2 - 70
    return 1040, RES_Y[i - 1] + 62 - 60


def lift_chip(c, i, cx, cy, a=1.0, s=1.0, lift=1.0):
    """the white chip: ✎ + the search for i = 0, a globe + a skeleton line for the sites"""
    if a <= 0.002:
        return
    size, h = 72, 140
    w = (tw(QUERY, "ui", size) + 230) if i == 0 else 700
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    soft_shadow(c, -w / 2, -h / 2, w, h, h / 2, a=lerp(0.12, 0.3, lift), sigma=lerp(20, 44, lift), dy=lerp(8, 24, lift))
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), paint(WHITE))
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), stroke(HAIR, 3))
    icon(c, "pencil" if i == 0 else "globe", -w / 2 + 95, 0, 70, ACCENT, sw=2.0)
    if i == 0:
        text(c, QUERY, -w / 2 + 160, size * 0.36, "ui", size, INK)
    else:
        c.drawRRect(rrect(-w / 2 + 160, -18, [430, 360][i - 1], 36, 18), paint(SKEL))
    if a < 0.999:
        c.restore()
    c.restore()


def browser(c, t):
    """the window in its own coordinates; light until "yoqish", then Chrome's incognito"""
    dk = smooth((t - YOQ - 0.05) / 0.45)
    soft_shadow(c, 0, 0, WW, WH, 48, a=0.22, sigma=60, dy=26)
    c.save()
    c.clipRRect(rrect(0, 0, WW, WH, 48), True)
    c.drawRect(skia.Rect.MakeWH(WW, WH), paint(dmix(CH_PAGE, dk)))
    c.drawRect(skia.Rect.MakeWH(WW, STRIP_H), paint(dmix(CH_STRIP, dk)))
    c.drawRect(skia.Rect.MakeXYWH(0, STRIP_H, WW, TOOL_H - STRIP_H), paint(dmix(CH_TOOL, dk)))
    c.drawLine(0, TOOL_H, WW, TOOL_H, stroke(mix((218, 220, 224), (60, 61, 65), dk), 3))
    # the tab
    c.drawRRect(rrect(40, 24, 680, 140, 30), paint(dmix(CH_TOOL, dk)))
    draw_sprite(c, "google", 115, 72, 60, shadow=False)
    text(c, "Google", 170, 92, "uisb", 56, dmix(CH_TXT, dk))
    icon(c, "x", 660, 72, 44, CH_MUTE, sw=2.2)
    # the address field
    c.drawRRect(rrect(50, 140, WW - 820, 90, 45), paint(dmix(CH_FIELD, dk)))
    icon(c, "lock", 120, 185, 46, CH_MUTE, sw=2.2)
    text(c, "google.com", 172, 204, "ui", 56, dmix(CH_TXT, dk))
    # the Inkognito switch (top right of the toolbar)
    gx, gy, gw, gh = WW - 720, 136, 670, 98
    c.drawRRect(rrect(gx, gy, gw, gh, gh / 2), paint(mix((241, 243, 244), (66, 67, 71), dk)))
    incog_icon(c, gx + 75, gy + gh / 2, 62, dmix(CH_TXT, dk))
    text(c, "Inkognito", gx + 130, gy + gh / 2 + 21, "uisb", 58, dmix(CH_TXT, dk))
    toggle(c, gx + gw - 150, gy + 22, 54, smooth((t - YOQ) / 0.25))
    rk = ease_out((t - FUNK) / 0.4) * (1 - smooth((t - YOQ - 0.6) / 0.4))
    if rk > 0:
        p = skia.Path()
        p.addRRect(rrect(gx - 14, gy - 14, gw + 28, gh + 28, (gh + 28) / 2))
        draw_on(c, p, stroke(ACCENT, 7), rk if t < YOQ else 1.0)
    # the page: the G (light), then the incognito mark + "Inkognito rejimi"
    draw_sprite(c, "google", WW / 2, 600, 340, a=1 - dk, shadow=False)
    ia, ir, _ = enter(t, YOQ + 0.1, 0.6)
    if ia > 0:
        incog_icon(c, WW / 2, 520 + ir, 300, CH_TXT[1], ia)
        ctext(c, "Inkognito rejimi", WW / 2, 790 + ir, "uisb", 96, CH_TXT[1], ia)
    # the search box
    bx, by, bw, bh = BOX
    press = 1 - 0.02 * bump(t, ENTER, 1, 0.2)
    c.save()
    c.translate(bx + bw / 2, by + bh / 2)
    c.scale(press, press)
    c.translate(-(bx + bw / 2), -(by + bh / 2))
    if dk < 1:
        soft_shadow(c, bx, by, bw, bh, bh / 2, a=0.1 * (1 - dk), sigma=24, dy=8)
    c.drawRRect(rrect(bx, by, bw, bh, bh / 2), paint(dmix(CH_BOX, dk)))
    c.drawRRect(rrect(bx, by, bw, bh, bh / 2), stroke((218, 220, 224), 3, 1 - dk))
    icon(c, "search", bx + 90, by + bh / 2, 64, CH_MUTE, sw=2.2)
    typed = typed_at(QUERY, t, *TYPE1)
    if typed:
        text(c, typed, bx + 160, by + bh / 2 + 26, "ui", 72, CH_TXT[1])
    if TYPE1[0] - 0.3 <= t < ENTER and int(t * 2.4) % 2 == 0:
        cx_ = bx + 160 + (tw(typed, "ui", 72) + 8 if typed else 0)
        c.drawRect(skia.Rect.MakeXYWH(cx_, by + bh / 2 - 40, 7, 74), paint(ACCENT))
    c.restore()
    # the results
    for i in range(3):
        ra, rr, _ = enter(t, ENTER + 0.06 + i * 0.1, 0.45)
        if ra <= 0:
            continue
        y0 = RES_Y[i] + rr
        c.drawCircle(560, y0 + 62, 34, paint((95, 99, 104), ra))
        c.drawRRect(rrect(630, y0 + 26, RES_W[i][0], 42, 21), paint((120, 124, 130), ra))
        c.drawRRect(rrect(630, y0 + 88, RES_W[i][1], 30, 15), paint((70, 72, 76), ra))
    c.restore()


def s_google(c, t):
    page(c)
    x, y, s = win_xform(t)
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    browser(c, t)
    # the lifted chips, until they fly
    for i, t0 in enumerate(LIFT):
        if t < t0 or t >= FLY[i]:
            continue
        hx, hy = chip_home(i)
        k = ease_out_quart((t - t0) / 0.5)
        if i == 0:
            ox, oy = BOX[0] + 160 + tw(QUERY, "ui", 72) / 2 + 40, BOX[1] + BOX[3] / 2
        else:
            ox, oy = 1040, RES_Y[i - 1] + 62
        lift_chip(c, i, lerp(ox, hx, k), lerp(oy, hy, k), smooth((t - t0) / 0.2), lerp(0.94, 1.0, k), k)
    c.restore()
    # the Tarix card
    if t >= TARIX_IN:
        def tarix(cc):
            card(cc, TW_, TH_)
            icon(cc, "history", 125, 135, 100, INK, sw=2.0)
            text(cc, "Tarix", 205, 172, "serif", 120, INK)
            cc.drawLine(0, 255, TW_, 255, stroke(HAIR, 3))
            for j, ry in enumerate(ROW_Y):
                dashed_rrect(cc, 70, ry, TW_ - 140, ROW_H, 40, MUTED, 5)
            za, zr, zs = enter(t, ZERO - 0.04, 0.6)
            if za > 0:
                cc.save()
                cc.translate(TW_ / 2, 1150 + zr)
                sc = lerp(0.85, 1.0, (zs - 0.95) / 0.05)
                cc.scale(sc, sc)
                ctext(cc, "0", 0, 0, "serif", 440, ACCENT, za)
                cc.restore()
            ca, cr, _ = enter(t, ZERO + 0.1, 0.5)
            ctext(cc, "Hech narsa saqlanmaydi", TW_ / 2, 1275 + cr, "uisb", 68, GREY, ca)
        shown(c, t, TARIX_IN, None, TX, TY, TW_, TH_, tarix, 0.6)
    # the chips fly to Tarix and fade out as they reach it
    x1, y1, s1 = win_xform(FLY[0])
    for i, t0 in enumerate(FLY):
        k = (t - t0) / FLY_DUR
        tx_, ty_ = TX + TW_ / 2, TY + ROW_Y[i] + ROW_H / 2
        if 0 <= k < 1:
            hx, hy = chip_home(i)
            sx, sy = x1 + hx * s1, y1 + hy * s1
            e = ease_in_out(k)
            px, py = lerp(sx, tx_, e), lerp(sy, ty_, e) - math.sin(math.pi * e) * 180
            a = 1 - smooth((k - 0.5) / 0.5)
            lift_chip(c, i, px, py, a, lerp(s1, 0.62, e), 1 - e)
        ring_burst(c, tx_, ty_, t, t0 + FLY_DUR * 0.85, 40, 150, MUTED, 0.45)


# ---------------------------------------------------------------- B1 after the push: claude.ai goes incognito
GB = (3650, 160, 140)           # the ghost button: centre, size
CMP_W, CMP_H = 2000, 290
CMP_X = CX - CMP_W / 2


def rail(c, dk):
    """claude.ai's collapsed sidebar (the kit's), fading to the incognito dark"""
    c.drawRect(skia.Rect.MakeXYWH(0, 0, RAIL_W, H), paint(mix((240, 238, 230), (32, 32, 31), dk)))
    c.drawLine(RAIL_W, 0, RAIL_W, H, stroke(mix(HAIR, (52, 52, 50), dk), 3))
    draw_sprite(c, "claude", RAIL_W / 2, 110, 70, shadow=False)
    c.drawCircle(RAIL_W / 2, 270, 44, paint(ACCENT))
    c.drawLine(RAIL_W / 2 - 18, 270, RAIL_W / 2 + 18, 270, stroke(WHITE, 7))
    c.drawLine(RAIL_W / 2, 252, RAIL_W / 2, 288, stroke(WHITE, 7))
    ic = mix(GREY, (150, 148, 140), dk)
    icon(c, "message-circle", RAIL_W / 2, 400, 64, ic)
    icon(c, "layout-template", RAIL_W / 2, 510, 64, ic)
    c.drawCircle(RAIL_W / 2, H - 110, 46, paint(mix(INK, (70, 70, 68), dk)))
    ctext(c, "X", RAIL_W / 2, H - 92, "uisb", 50, WHITE)


def dark_composer(c, x, y, w, h, t, typed, caret, a=1.0, press=1.0):
    """the incognito composer from the screenshot: dark fill, a dashed edge, + bottom left"""
    if a <= 0.002:
        return
    c.drawRRect(rrect(x, y, w, h, 48), paint(CL_COMP, a))
    dashed_rrect(c, x, y, w, h, 48, CL_EDGE, 4, a, 16, 12)
    if typed:
        text(c, typed, x + 70, y + 120, "ui", 80, CL_TXT, a)
    else:
        text(c, "Qanday yordam bera olaman?", x + 70, y + 120, "ui", 80, (150, 148, 142), a)
    if caret and int(t * 2.4) % 2 == 0:
        cx_ = x + 70 + (tw(typed, "ui", 80) + 8 if typed else -6)
        c.drawRect(skia.Rect.MakeXYWH(cx_, y + 120 - 62, 7, 78), paint(ACCENT, a))
    by = y + h - 76
    icon(c, "plus", x + 90, by, 64, (200, 198, 190), a, sw=2.0)
    rtext(c, "Opus 5.5", x + w - 190, by + 18, "uisb", 50, (220, 218, 210), a)
    if typed:
        send_button(c, x + w - 96, by, press, a * smooth(len(typed) / 3))


def s_claude(c, t):
    dk = smooth((t - CLICK - 0.02) / 0.5)
    page(c, mix(PAGE, CL_BG, dk))
    rail(c, dk)
    out = smooth((t - SEND) / 0.25)           # the greeting folds away once the question is sent
    mv = ease_in_out((t - SEND - 0.05) / 0.6)
    cy_ = lerp(950, 1700, mv)
    # the composer: claude.ai's light one, then the incognito one
    if dk < 1:
        composer(c, CMP_X, cy_, CMP_W, CMP_H, t, None, a=1 - dk, size=80)
    sent = t >= SEND
    typed = "" if sent else typed_at(ASK, t, *TYPE2)
    press = 1 - 0.12 * bump(t, SEND, 1, 0.18)
    dark_composer(c, CMP_X, cy_, CMP_W, CMP_H, t, typed, not sent and t >= HEAD + 0.3, dk, press)
    # the ghost button (top right), clicked on "inkognito"
    gx, gy, gs = GB
    gp = 1 - 0.1 * bump(t, CLICK, 1, 0.2)
    c.save()
    c.translate(gx, gy)
    c.scale(gp, gp)
    c.drawRRect(rrect(-gs / 2, -gs / 2, gs, gs, 36), paint(mix(CREAM_2, (52, 52, 50), dk)))
    c.drawRRect(rrect(-gs / 2, -gs / 2, gs, gs, 36), stroke(mix(HAIR, (70, 70, 68), dk), 3))
    ghost_icon(c, 0, 0, 84, mix(INK, CL_TXT, dk))
    rk = ease_out((t - CLICK) / 0.35)
    if rk > 0:
        p = skia.Path()
        p.addRRect(rrect(-gs / 2 - 14, -gs / 2 - 14, gs + 28, gs + 28, 46))
        draw_on(c, p, stroke(ACCENT, 7), rk)
    c.restore()
    # the title, as in the screenshot's title bar: ghost + Inkognito
    put(c, t, HEAD - 0.05, CX, 160, lambda cc: (ghost_icon(cc, -tw("Inkognito", "uisb", 64) / 2 - 30, -2, 72, CL_TXT),
                                                 text(cc, "Inkognito", -tw("Inkognito", "uisb", 64) / 2 + 30, 23, "uisb", 64, CL_TXT)), 0.5)
    # the heading: the spark + "Siz inkognitodasiz"
    if out < 1:
        c.save()
        if out > 0:
            c.saveLayerAlpha(None, int(255 * (1 - out)))
        hw = 190 + 50 + tw("Siz inkognitodasiz", "serif", 170)
        put(c, t, HEAD, CX, 735, lambda cc: (draw_sprite(cc, "spark", -hw / 2 + 95, -10, 190, shadow=False),
                                             text(cc, "Siz inkognitodasiz", -hw / 2 + 240, 50, "serif", 170, CL_TXT)), 0.6)
        # the info line on "rejimi"
        put(c, t, INFO, CX, 1430, lambda cc: (ctext(cc, "Inkognito chatlar tarixda, xotirada va qidiruvda", 0, -45, "ui", 66, CL_INFO),
                                              ctext(cc, "saqlanmaydi", 0, 45, "ui", 66, CL_INFO)), 0.55)
        # Google = Claude on "ham xuddi shunaqa"
        def gchip(cc):
            icon_chip(cc, "Google", incog_icon, 74, CL_TXT, (44, 44, 43), (78, 78, 76))

        def cchip(cc):
            icon_chip(cc, "Claude", ghost_icon, 74, CL_TXT, (44, 44, 43), (78, 78, 76))

        def eq(cc):
            for dy in (-20, 20):
                cc.drawRRect(rrect(-36, dy - 9, 72, 18, 9), paint(ACCENT))
        put(c, t, PAIR[0], CX - 400, 480, gchip, 0.55)
        put(c, t, PAIR[1], CX, 480, eq, 0.45)
        put(c, t, PAIR[2], CX + 400, 480, cchip, 0.55)
        if out > 0:
            c.restore()
        c.restore()
    # after Send: the question at the top, Claude's reply growing under it
    if sent:
        a, rise, _ = enter(t, SEND + 0.22, 0.5)
        bw = tw(ASK, "ui", 76) + 120
        c.drawRRect(rrect(CMP_X + CMP_W - bw, 360 + rise, bw, 160, 46), paint((52, 52, 50), a))
        text(c, ASK, CMP_X + CMP_W - bw + 60, 465 + rise, "ui", 76, CL_TXT, a)
    if t >= REPLY:
        a = smooth((t - REPLY) / 0.3)
        draw_sprite(c, "spark", CMP_X + 45, 680, 90, a, shadow=False)
        for i, lw in enumerate([0.92, 0.84, 0.88, 0.6]):
            k = ease_out((t - REPLY - 0.12 - i * 0.2) / 0.35)
            if k > 0:
                c.drawRRect(rrect(CMP_X + 130, 650 + i * 84, (CMP_W - 160) * lw * k, 42, 21), paint(CL_SKEL, a))
    # the cursor: in, onto the ghost, click, away
    if CUR_IN <= t < CLICK + 0.9:
        k = ease_in_out((t - CUR_IN) / (CLICK - 0.04 - CUR_IN))
        x, y = lerp(3080, gx + 8, k), lerp(1060, gy + 14, k)
        if t > CLICK + 0.25:
            k2 = ease_in_out((t - CLICK - 0.25) / 0.6)
            x, y = lerp(gx + 8, gx - 260, k2), lerp(gy + 14, gy + 330, k2)
        ca = smooth((t - CUR_IN) / 0.2) * (1 - smooth((t - CLICK - 0.4) / 0.4))
        draw_cursor(c, x, y, 8.6, ca, 1 - 0.12 * bump(t, CLICK, 1, 0.18))


# ---------------------------------------------------------------- frame
STRETCHES = [(B1, [(B1[0], s_google), (PUSH, s_claude)])]


def face_overlays(c, t):
    f1_chip(c, t)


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
