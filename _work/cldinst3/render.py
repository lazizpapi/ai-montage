"""cldinst3 (sources/cld+inst/cld+inst3.mp4, 47.18 s, 3840x2160 29.97 fps): part 3 of "connect Claude / GPT / Gemini to Instagram".
Part 2 ends on "which AI?"; this part answers it: ChatPlace's keyword trick needs no AI, a real conversation in the DMs does.

sam-styling (skills/sam-styling) on the kit in sam.py (copied from _work/cldinst1, v2 timings). Plan: motion_scenario.md;
word times: transcript.txt (MMS on hand-corrected whisper).

  PA   0.62-20.75   ChatPlace -> his reel -> keyword rule ("plus" -> link) -> a viewer comments "plus" -> the link is sent in a DM
  F    20.75-23.90  face: "Unaqa holatda bizga sunʼiy intellekt kerak boʻlmaydi"; the AI tile beside his head goes grey
  PB   23.90-44.95  his Instagram DMs: people write, one thread opens, questions; the AI connects and answers
  F    44.95-end    face: "Oʻshanaqa holatda bizga AI kerak boʻladi"; the AI tile comes back, blue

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
SRC = f"{ROOT}/sources/cld+inst/cld+inst3.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 1414
END = NFRAMES / FPS

# ================================================================ timeline (seconds; words from transcript.txt)
PAGES = []                      # (t_in, t_out, draw fn, from_black) filled below
PUNCH = []                      # no punched-in face segments in this part
PUNCH_S, PUNCH_AT = 1.15, (0.47, 0.34)

# ---- PA "Yaʼni ChatPlace, agar bilsangiz, qanaqadir reels joylaganingizdan soʻng, oʻsha reelsga qanaqadir bitta kalit soʻz ... qoldirasiz.
#          Misol uchun, mana shu kommentga plus yozib qoldirsangiz, mana shu sizga mana shu linkni tashlab beraman deb, biz koʻpincha
#          kontent qilamiz. Va oʻsha, misol uchun, plus soʻzini qoldiradimi yoki kalit degan soʻz yozib qoldirganmi, biz avtomatik
#          tarzda oʻsha linkni joʻnatamiz."
PA = (0.62, 21.0)
A_CP = 0.92                     # "ChatPlace"
A_REEL = 3.04                   # "reels joylaganingizdan"
A_THAT = 4.22                   # "oʻsha reelsga"          the reel lights
A_KEY = 5.54                    # "kalit soʻz"             ChatPlace becomes the rule card
A_COMM = 8.70                   # "kommentga"              the comment icon lights; the reel's text types
A_PLUS = 9.10                   # "plus"                   the word flies into the keyword field
A_LINK = 10.93                  # "linkni"                 the reply field gets the link
A_MANY = 12.37                  # "koʻpincha kontent"      more reels like it
A_MANY_BACK = 13.80
A_C1 = 15.09                    # "plus soʻzini qoldiradimi"   a viewer comments
A_MATCH = 16.27                 # "kalit degan soʻz"       the comment matches the rule
A_AUTO = 18.35                  # "avtomatik tarzda"       the switch
A_DM = 19.39                    # "oʻsha linkni"           the DM
A_SEND = 19.85                  # "joʻnatamiz"             the link flies into it
REEL_TEXT = [("Kommentga", 8.70, 9.04, 34, 600, WHITE), ("“plus”", 9.10, 9.30, 64, 700, BLUE),
             ("yozib qoldirsangiz,", 9.36, 10.14, 30, 400, WHITE), ("linkni tashlab", 10.93, 11.29, 30, 400, WHITE),
             ("beraman", 11.30, 11.62, 30, 400, WHITE)]      # what he says he writes on such a reel

# ---- face "Unaqa holatda bizga sunʼiy intellekt kerak boʻlmaydi."
CAP1 = Caption([("Unaqa", 21.03, 0), ("holatda", 21.31, 0), ("bizga", 21.71, 0), ("sunʼiy", 21.95, 0), ("intellekt", 22.11, 0),
                ("kerak", 22.39, 1), ("boʻlmaydi", 22.67, 1)], t_out=23.10)
F1_TILE, F1_GREY, F1_OUT = 21.95, 22.39, 23.05

# ---- PB "Lekin agar shaxsiy chat qilish kerak boʻladigan boʻlsa, misol uchun men ... berganman, bunda sizni oʻzingizni shaxsiy
#          profilingizga odam yozadi. Misol uchun, ..., uni qanaqa qilib tuzatsa boʻladi, nima maslahat berasiz deb soʻraydi. Yoki ularni
#          uslugalarini soʻraydi. Oʻshanaqa holatda siz AI-ni ulab qoʻysangiz, AI shaxsiyning oʻzida bemalol uslugani aytadi, nima qilish
#          kerakligini aytadi, manzilni tashlab beradi."
PB = (23.90, 44.95)
B_WIN = 24.13                   # "shaxsiy chat"           his DMs
B_ME = 28.27                    # "oʻzingizni shaxsiy profilingizga"
B_ROWS = 29.55                  # "odam yozadi"            new chats arrive
B_OPEN = 30.27                  # "Misol uchun"            the first one opens
B_SLIDE = 30.50
B_Q1, B_Q2, B_Q3 = 31.83, 32.99, 35.58      # "uni qanaqa qilib tuzatsa boʻladi" / "nima maslahat berasiz" / "uslugalarini soʻraydi"
B_AI = 38.28                    # "AI-ni"
B_LINK = 38.56                  # "ulab qoʻysangiz"
B_DOTS = 39.40                  # "AI shaxsiyning oʻzida"  typing
B_R1, B_R2, B_R3 = 41.72, 42.54, 43.72      # "uslugani aytadi" / "nima qilish kerakligini aytadi" / "manzilni tashlab beradi"
Q_TEXT = [["Uni qanaqa qilib tuzatsa boʻladi?"], ["Nima maslahat berasiz?"], ["Qanaqa uslugalaringiz bor?"]]   # 1-2 his words; 3 mine
R_TEXT = [["Xizmatlarimiz: diagnostika,", "taʼmirlash va kafolat."], ["Avval rasmini yuboring,", "usta koʻrib aytib beradi."]]  # mine

# ---- face "Oʻshanaqa holatda bizga AI kerak boʻladi."
CAP2 = Caption([("Oʻshanaqa", 45.30, 0), ("holatda", 45.62, 0), ("bizga", 45.92, 0), ("AI", 46.20, 1), ("kerak", 46.44, 1),
                ("boʻladi", 46.70, 1)], t_out=END + 1)
F2_TILE = 46.20
CAPS = [CAP1, CAP2]

# face <-> page, cldinst1 v2's slower version
T_PRE, T_BG, T_IN, T_OUT, T_BGOUT, T_BACK = 9 * FR, 8 * FR, 20 * FR, 10 * FR, 8 * FR, 18 * FR
FACE_BLUR, FACE_DIM, FACE_DRIFT = 26, 0.5, -18


# ---- sound (sam-styling §9): a soft wide whoosh peaking on every page change, pops on things that arrive, clicks and ticks,
#      keys under typed text, nothing during continuous motion. (time, kind, peak dB, pan)
def _pan(x):
    return round((x / 960 - 1) * 0.6, 2)


def _typing(t0, t1, x, db=-34, step=0.075):
    n = max(2, int((t1 - t0) / step))
    return [(round(t0 + (t1 - t0) * i / n + 0.012 * ((i * 7) % 3 - 1), 3), "key", db, _pan(x)) for i in range(n)]


SFX = [(PA[0], "whoosh", -27, 0.0), (PB[0], "whoosh", -27, 0.0), (PA[1], "whoosh", -29, 0.0), (PB[1], "whoosh", -29, 0.0)]
SFX += [(A_KEY + 0.3, "whoosh", -32, 0.0), (A_MANY + 0.15, "whoosh", -33, -0.3), (B_SLIDE + 0.3, "whoosh", -32, -0.2),
        (A_SEND + 0.35, "whoosh", -33, 0.4)]
SFX += [(A_REEL, "pop", -30, _pan(470)), (A_PLUS + 0.75, "pop", -30, _pan(1100)), (A_LINK, "pop", -31, _pan(1100)),
        (A_C1, "pop", -30, _pan(470)), (A_SEND + 0.3, "pop", -29, _pan(1560)), (F1_TILE, "pop", -30, _pan(1560)),
        (B_Q1, "pop", -30, _pan(450)), (B_Q2, "pop", -30, _pan(450)), (B_Q3, "pop", -30, _pan(450)), (B_AI, "pop", -29, _pan(1480)),
        (B_R1, "pop", -29, _pan(800)), (B_R2, "pop", -29, _pan(800)), (B_R3, "pop", -29, _pan(800)), (F2_TILE, "pop", -30, _pan(1560))]
SFX += [(A_MATCH, "tick", -30, _pan(900)), (A_AUTO, "click", -28, _pan(1180)), (B_OPEN, "click", -29, _pan(600))]
SFX += [(B_ROWS + i * 0.12, "tick", -33, _pan(630)) for i in range(4)]
SFX += _typing(A_COMM, 10.14, 470) + _typing(A_LINK, 11.62, 470)
SFX.sort()


# ================================================================ small shared pieces (from cldinst1)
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
    """eased moves between (time, point) keys"""
    if t <= pts[0][0]:
        return pts[0][1]
    for (t0, p0), (t1, p1) in zip(pts, pts[1:]):
        if t < t1:
            k = ease_io((t - t0) / (t1 - t0))
            return lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k)
    return pts[-1][1]


def shadow_label(c, s, cx, base, size, a, grey=0.0, rgb=WHITE):
    ctext(c, s, cx, base + 2, size, BLACK, 0.75 * a, 600, blur=7)
    ctext(c, s, cx, base, size, mix(rgb, (170, 170, 175), grey), a, 600)


def link_chip(c, cx, cy, a=1.0, size=24, lit=0.0):
    """the link: [link icon] link, a blue pill"""
    w = text_w("link", size, 600) + size * 2.9
    h = size * 1.9
    x = cx - w / 2
    c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), paint((20, 34, 48), a))
    c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), stroke(BLUE, 1.6, a))
    icon(c, "link", x + size * 1.15, cy, size * 1.05, BLUE, a, 2.0)
    text(c, "link", x + size * 1.95, cy + size * 0.36, size, BLUE, a, 600)
    if lit > 0.003:
        c.drawRRect(rrect(x - 5, cy - h / 2 - 5, w + 10, h + 10, h / 2 + 5), stroke(BLUE, 2.6, lit * a))
    return w


def kw_chip(c, cx, cy, a=1.0, size=26, lit=0.0):
    """the keyword "plus", a blue pill"""
    w = text_w("plus", size, 700) + size * 1.6
    h = size * 1.8
    x = cx - w / 2
    c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), paint(BLUE_BTN, a))
    ctext(c, "plus", cx, cy + size * 0.36, size, (8, 20, 34), a, 700)
    if lit > 0.003:
        c.drawRRect(rrect(x - 6, cy - h / 2 - 6, w + 12, h + 12, h / 2 + 6), stroke(BLUE, 2.6, lit * a))


# ================================================================ PA: ChatPlace's keyword trick
RX, RY, RW, RH = 470, 505, 330, 586         # the reel (9:16)
CX0, CY0, CW, CH = 770, 300, 480, 410        # the rule card
ROW_Y = [CY0 + 158, CY0 + 252, CY0 + 346]    # keyword, reply, automatic
FIELD_CX = CX0 + 345
DM = (1340, 330, 420, 390)


def reel_card(c, cx, cy, t, w=RW, h=RH, lit=0.0, comm=0.0, text_on=True, play=True):
    """one of his reels, rebuilt: a dark picture with the call to action on it, the right rail, his picture and handle"""
    x, y = cx - w / 2, cy - h / 2
    card_frame(c, x, y, w, h, 26, 8)
    c.save()
    c.clipRRect(rrect(x, y, w, h, 26), True)
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeLinear([skia.Point(x, y), skia.Point(x + w * 0.4, y + h)], [col((30, 40, 62)), col((10, 11, 17))]))
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), g)
    text(c, "Reels", x + 22, y + 44, 24, WHITE, 1, 600)
    icon(c, "camera", x + w - 34, y + 36, 26, WHITE, 0.9, 1.8)
    if text_on:
        tx = cx - 16
        for (s, t0, t1, size, wg, rgb), base in zip(REEL_TEXT, (y + 136, y + 214, y + 262, y + 318, y + 358)):
            shown = s if not play else typed(s, t, t0 - 0.05, t1)
            if shown:
                ctext(c, shown, tx + (text_w(shown, size, wg) - text_w(s, size, wg)) / 2, base, size, rgb, 1, wg)
    rail = x + w - 34
    for i, (name, yy) in enumerate((("heart", y + h - 238), ("message-circle", y + h - 172), ("send", y + h - 106))):
        on = comm if name == "message-circle" else 0.0
        icon(c, name, rail, yy, 30, mix(WHITE, BLUE, on), 1, 1.9)
        skel(c, rail - 13, yy + 24, 26, 7, k=0.35)
        if on > 0.003:
            c.drawCircle(rail, yy, 27, stroke(BLUE, 2.2, on))
    avatar(c, x + 40, y + h - 66, 20)
    text(c, "xondamir.ai", x + 70, y + h - 59, 21, WHITE, 1, 600)
    skel(c, x + 22, y + h - 34, 200, 8, k=0.3)
    c.drawRect(skia.Rect.MakeXYWH(x, y + h - 5, w, 5), paint(WHITE, 0.25))
    if play:
        c.drawRect(skia.Rect.MakeXYWH(x, y + h - 5, w * (((t - A_REEL) / 9.0) % 1.0), 5), paint(WHITE, 0.85))
    c.restore()
    if lit > 0.003:
        c.drawRRect(rrect(x - 14, y - 14, w + 28, h + 28, 38), stroke(BLUE, 3, lit))


def rule_card(c, t, a=1.0):
    """ChatPlace's rule, rebuilt: keyword -> reply, automatic"""
    x, y, w, h = CX0, CY0, CW, CH
    window(c, x, y, w, h, 28, a)
    text(c, "ChatPlace", x + 104, y + 62, 30, WHITE, a, 600)
    c.drawLine(x, y + 104, x + w, y + 104, stroke(WHITE, 1.2, 0.09 * a))
    for i, (glyph, label) in enumerate((("key-round", "Kalit soʻz"), ("send", "Javob"), ("zap", "Avtomatik"))):
        k = pop(t, A_KEY + 0.25 + i * 0.12)
        if k <= 0:
            continue
        ry = ROW_Y[i]
        with FX(c, k, x + 120, ry, s0=0.96, rise=14, a=k * a, bounds=skia.Rect.MakeXYWH(x, ry - 60, w, 120)):
            icon(c, glyph, x + 42, ry, 28, WHITE, 0.85, 1.7)
            text(c, label, x + 74, ry + 9, 25, WHITE, SEC, 400)
            if i < 2:
                c.drawRRect(rrect(x + 232, ry - 30, 226, 60, 16), paint(BLACK, 0.3))
                filled = prog(t, A_PLUS + 0.72, 0.1) if i == 0 else pop(t, A_LINK)
                c.drawRRect(rrect(x + 232, ry - 30, 226, 60, 16),
                            stroke(WHITE, 1.4, 0.3 * (1 - filled), PathEffect=skia.DashPathEffect.Make([7, 7], 0)))
            else:
                toggle(c, x + w - 100, ry - 18, 66, 36, ease_io(prog(t, A_AUTO, 0.22)))
    if t >= A_PLUS + 0.72:
        kw_chip(c, FIELD_CX, ROW_Y[0], a, lit=prog(t, A_MATCH, 0.25))
    k = pop(t, A_LINK)
    if k > 0:
        with FX(c, k, FIELD_CX, ROW_Y[1], s0=0.7, blur=4, bounds=B(FIELD_CX, ROW_Y[1], 200, 60, m=30)):
            link_chip(c, FIELD_CX, ROW_Y[1], lit=prog(t, A_SEND, 0.2) * (1 - prog(t, A_SEND + 0.6, 0.3)))


def comment_row(c, t, a=1.0, lit=0.0):
    x, y, w, h = RX - RW / 2, RY + RH / 2 + 30, RW, 84
    window(c, x, y, w, h, 24, a)
    avatar(c, x + 42, y + h / 2, 22, "user", a, tone=2)
    skel(c, x + 78, y + 22, 96, 9, a, k=0.35)
    text(c, "plus", x + 78, y + 64, 28, WHITE, a, 500)
    icon(c, "heart", x + w - 34, y + h / 2, 20, WHITE, 0.45 * a, 1.8)
    if lit > 0.003:
        pw = text_w("plus", 28, 500)
        c.drawRRect(rrect(x + 70, y + 38, pw + 16, 36, 9), stroke(BLUE, 2.4, lit * a))
    return x + w, y + h / 2


def dm_window(c, t, a=1.0):
    x, y, w, h = DM
    window(c, x, y, w, h, 28, a)
    avatar(c, x + 52, y + 50, 26, "user", a, tone=2)
    text(c, "Mijoz", x + 92, y + 46, 26, WHITE, a, 600)
    text(c, "Instagram", x + 92, y + 72, 18, WHITE, SEC * a, 400)
    draw_image(c, "instagram", x + w - 70, y + 28, 42, 42, a)
    c.drawLine(x, y + 98, x + w, y + 98, stroke(WHITE, 1.2, 0.09 * a))
    c.drawRRect(rrect(x + 24, y + h - 78, w - 48, 54, 27), stroke(WHITE, 1.3, 0.16 * a))
    text(c, "Xabar yozing…", x + 50, y + h - 43, 21, WHITE, 0.35 * a, 400)


DM_BUBBLE = (DM[0] + DM[2] - 30 - 150, DM[1] + 150)      # the link's place in the DM (centre of its chip)


def pa(c, t):
    # the reel, and the reels like it ("koʻpincha kontent qilamiz")
    k = pop(t, A_REEL)
    fan = ease_io(prog(t, A_MANY, 0.7)) * (1 - ease_io(prog(t, A_MANY_BACK, 0.7)))
    if fan > 0.003:
        for sgn in (-1, 1):
            with FX(c, 1.0, RX, RY, s=lerp(0.9, 0.84, fan), dx=sgn * 128 * fan, dy=-10 * fan, a=fan, dim=0.45, blur=0, blur_abs=1.5,
                    bounds=B(RX + sgn * 128, RY, RW, RH, m=60)):
                reel_card(c, RX, RY, t, play=False)
    # lines: reel -> keyword; comment -> keyword (the match); reply -> DM
    dotted(c, curve_path((RX + RW / 2 + 22, RY - 60), (CX0 - 14, ROW_Y[0])), ease_out(prog(t, A_KEY + 0.4, 0.45)), t,
           flow=prog(t, A_PLUS + 0.3, 0.3) * (1 - prog(t, A_PLUS + 1.2, 0.3)))
    if t >= A_C1:
        dotted(c, curve_path((RX + RW / 2 + 12, RY + RH / 2 + 72), (CX0 - 14, ROW_Y[0] + 20)), ease_out(prog(t, A_MATCH, 0.4)), t,
               flow=prog(t, A_MATCH + 0.25, 0.3), a=0.55)
    if t >= A_DM:
        dotted(c, curve_path((CX0 + CW + 14, ROW_Y[1]), (DM[0] - 14, DM[1] + 150)), ease_out(prog(t, A_DM + 0.1, 0.4)), t,
               flow=prog(t, A_SEND, 0.3))
    if k > 0:
        with FX(c, k, RX, RY, s0=0.9, rise=40, blur=8, bounds=B(RX, RY, RW, RH, m=70)):
            reel_card(c, RX, RY, t, lit=prog(t, A_THAT, 0.3) * (1 - prog(t, A_KEY + 0.4, 0.4)), comm=prog(t, A_COMM, 0.25))
    k = pop(t, A_C1)
    if k > 0:
        with FX(c, k, RX, RY + RH / 2 + 72, s0=0.9, rise=24, bounds=B(RX, RY + RH / 2 + 72, RW, 84, m=50)):
            comment_row(c, t, lit=prog(t, A_MATCH, 0.25))
    # ChatPlace: big alone, then it becomes the rule card's header
    m = move(t, A_KEY - 0.15, 0.85)
    tx, ty, ts = lerp(960, CX0 + 56, m), lerp(470, CY0 + 52, m), lerp(220, 64, m)
    kc = ease_soft(prog(t, A_KEY - 0.05, 0.6))
    if kc > 0:
        with FX(c, kc, CX0 + CW / 2, CY0 + 60, s0=0.94, rise=30, blur=8, bounds=skia.Rect.MakeXYWH(CX0 - 60, CY0 - 60, CW + 120, CH + 120)):
            rule_card(c, t)
    k = pop(t, A_CP)
    if k > 0:
        with FX(c, k, tx, ty, bounds=B(tx, ty, ts, m=ts * 0.6)):
            tile(c, "chatplace", tx, ty, ts)
            if m < 1:
                ctext(c, "ChatPlace", tx, ty + ts / 2 + 48, 32, WHITE, 1 - m * 2.5, 600)
    # "plus" lifts off the reel and lands in the keyword field
    kk = prog(t, A_PLUS + 0.12, 0.6)
    if 0 < kk < 1:
        e = ease_io(kk)
        px, py = lerp(RX - 16, FIELD_CX, e), lerp(RY - RH / 2 + 192, ROW_Y[0], e) - 70 * math.sin(math.pi * e)
        kw_chip(c, px, py, clamp(kk * 6), size=lerp(30, 26, e))
    # the DM, and the link flying into it
    k = pop(t, A_DM)
    if k > 0:
        with FX(c, k, DM[0] + DM[2] / 2, DM[1] + DM[3] / 2, s0=0.92, rise=30, bounds=B(DM[0] + DM[2] / 2, DM[1] + DM[3] / 2, DM[2], DM[3], m=60)):
            dm_window(c, t)
            kb = pop(t, A_SEND + 0.3, 0.4)
            if kb > 0:
                bx, by = DM[0] + DM[2] - 30 - 300, DM[1] + 120
                with FX(c, kb, bx + 300, by + 30, s0=0.85, blur=3, bounds=skia.Rect.MakeXYWH(bx - 20, by - 50, 340, 150)):
                    c.drawRRect(rrect(bx, by, 300, 62, 28), paint((55, 151, 240)))
                    icon(c, "link", bx + 34, by + 31, 24, WHITE, 1, 2.2)
                    text(c, "Siz soʻragan link", bx + 58, by + 40, 23, WHITE, 1, 500)
    kk = prog(t, A_SEND - 0.12, 0.45)
    if 0 < kk < 1:
        e = ease_io(kk)
        px, py = lerp(FIELD_CX, DM[0] + DM[2] - 180, e), lerp(ROW_Y[1], DM[1] + 151, e) - 60 * math.sin(math.pi * e)
        link_chip(c, px, py, clamp((1 - kk) * 4))


# ================================================================ face: the AI tile beside his head
def fo_ai(c, t):
    cx, cy = 1560, 300
    for t_in, t_out, grey_t, label, lit_t in ((F1_TILE, F1_OUT, F1_GREY, "Sunʼiy intellekt", None), (F2_TILE, END + 1, None, "AI", F2_TILE + 0.3)):
        kin, kout = pop(t, t_in), smooth(prog(t, t_out, 12 * FR))
        if kin <= 0 or kout >= 1:
            continue
        g = smooth(prog(t, grey_t, 10 * FR)) if grey_t else 0.0
        lit = prog(t, lit_t, 0.3) if lit_t else 0.0
        with FX(c, kin, cx, cy, a=kin * (1 - kout) * (1 - 0.3 * g), blur_abs=8 * kout, dy=-14 * kout, grey=g, dim=0.5 * g,
                bounds=B(cx, cy, 190, m=110)):
            dark_tile(c, "sparkles", cx, cy, 180, lit=lit)
        with FX(c, kin, cx, cy + 126, a=kin * (1 - kout), blur_abs=8 * kout, dy=-14 * kout, bounds=B(cx, cy + 126, 300, 60, m=40)):
            ctext(c, label, cx, cy + 138, 31, BLACK, 0.9, 600, blur=9)          # a stronger shadow: the label sits on the bright wall
            shadow_label(c, label, cx, cy + 136, 31, 1.0, rgb=mix(mix(WHITE, BLUE, lit), (190, 190, 196), 0.5 * g))


# ================================================================ PB: his DMs, a customer's questions, the AI answers
WX, WY, WW, WH = 280, 140, 700, 800          # the DM window
BODY_TOP, BODY_BOT = WY + 112, WY + WH - 104
RH_ROW = 104


def inbox(c, t, dx):
    x, y, w = WX + dx, WY, WW
    avatar(c, x + 58, y + 54, 26)
    text(c, "xondamir.ai", x + 98, y + 64, 29, WHITE, 1, 600)
    icon(c, "chevron-down", x + 98 + text_w("xondamir.ai", 29, 600) + 20, y + 56, 22, WHITE, 0.8, 2.0)
    icon(c, "square-pen", x + w - 52, y + 54, 28, WHITE, 0.85, 1.8)
    lit = prog(t, B_ME, 0.3)
    if lit > 0:
        c.drawRRect(rrect(x + 22, y + 18, text_w("xondamir.ai", 29, 600) + 136, 72, 36), stroke(BLUE, 2.8, lit))
    text(c, "Xabarlar", x + 34, y + 140, 25, WHITE, 1, 600)
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x, y + 160, w, WH - 170))
    arr = [ease_io(prog(t, B_ROWS - 0.1 + j * 0.14, 0.4)) for j in range(4)]       # each new chat pushes the list down
    for i in range(4):                                       # the chats he already has: read
        ry = y + 222 + (i + sum(arr)) * RH_ROW
        avatar(c, x + 74, ry, 36, "user", 0.55, tone=i + 3)
        skel(c, x + 128, ry - 20, 150 + 30 * (i % 2), 11, k=0.22)
        skel(c, x + 128, ry + 10, 240 - 40 * (i % 3), 9, k=0.12)
    for i in range(4):                                       # "odam yozadi": new ones arrive at the top, unread
        k = pop(t, B_ROWS + i * 0.14, 0.45)
        if k <= 0:
            continue
        ry = y + 222 + (sum(arr[i + 1:]) - (1 - arr[i])) * RH_ROW     # comes down from under the title, the list moves as one
        sel = prog(t, B_OPEN, 0.2) if i == 3 else 0.0
        with FX(c, k, x + w / 2, ry, s0=0.97, rise=-20, bounds=skia.Rect.MakeXYWH(x, ry - 60, w, 120)):
            if sel > 0:
                c.drawRRect(rrect(x + 14, ry - 46, w - 28, 92, 18), paint(WHITE, 0.07 * sel))
                c.drawRRect(rrect(x + 14, ry - 46, w - 28, 92, 18), stroke(BLUE, 2.4, sel))
            avatar(c, x + 74, ry, 36, "user", tone=i)
            skel(c, x + 128, ry - 20, 140 + 25 * ((i + 1) % 3), 11, k=0.6)
            skel(c, x + 128, ry + 10, 230 - 35 * (i % 3), 9, k=0.32)
            c.drawCircle(x + w - 50, ry, 8, paint(BLUE_BTN))
    c.restore()


def bubble_size(lines, size=29):
    return max(text_w(s, size, 400) for s in lines) + 52, 62 + (len(lines) - 1) * 40


def location_card(c, x, y, a=1.0):
    w, h = 320, 236
    c.drawRRect(rrect(x, y, w, h, 24), paint((55, 151, 240), a))
    c.save()
    c.clipRRect(rrect(x + 8, y + 8, w - 16, 150, 18), True)
    c.drawRect(skia.Rect.MakeXYWH(x + 8, y + 8, w - 16, 150), paint((36, 44, 58), a))
    for (x0, y0, x1, y1, wd) in ((0, 40, 320, 80, 10), (0, 120, 320, 96, 6), (90, 0, 130, 160, 8), (230, 0, 200, 160, 6), (0, 10, 160, 150, 4)):
        c.drawLine(x + x0, y + y0, x + x1, y + y1, stroke(WHITE, wd, 0.13 * a))
    c.drawRect(skia.Rect.MakeXYWH(x + 170, y + 24, 46, 34), paint((52, 74, 62), a))
    c.restore()
    px, py = x + w / 2, y + 74
    c.drawCircle(px, py + 10, 10, paint(BLACK, 0.3 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4)))
    icon(c, "map-pin", px, py - 6, 46, WHITE, a, 2.4)
    text(c, "Manzil", x + 24, y + 196, 25, WHITE, a, 600)
    text(c, "Xaritada ochish", x + 24, y + 224, 19, WHITE, 0.8 * a, 400)
    return w, h


def thread_items(t):
    """(t0, kind, payload, height) of the messages in the order they arrive"""
    items = []
    for tq, lines in zip((B_Q1, B_Q2, B_Q3), Q_TEXT):
        items.append((tq, "in", lines, bubble_size(lines)[1]))
    items.append((B_DOTS, "out", None, 30 + bubble_size(R_TEXT[0])[1]))   # typing dots, then reply 1 in their place ("AI" tag above)
    items.append((B_R2, "out", R_TEXT[1], bubble_size(R_TEXT[1])[1]))
    items.append((B_R3, "loc", None, 236))
    return items


def thread(c, t, dx):
    x, y, w = WX + dx, WY, WW
    if dx > 0.5:                                             # sliding in over the inbox: an opaque view with a soft edge
        c.drawRect(skia.Rect.MakeXYWH(x - 30, y, 30, WH), paint(BLACK, 0.25, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12)))
        c.drawRect(skia.Rect.MakeXYWH(x, y, w, WH), paint(UI))
    icon(c, "chevron-left", x + 34, y + 56, 30, WHITE, 0.9, 2.0)
    avatar(c, x + 92, y + 56, 30, "user", tone=0)
    text(c, "Mijoz", x + 136, y + 52, 28, WHITE, 1, 600)
    text(c, "Instagram", x + 136, y + 80, 19, WHITE, SEC, 400)
    draw_image(c, "instagram", x + w - 82, y + 32, 48, 48)
    c.drawLine(x, y + 108, x + w, y + 108, stroke(WHITE, 1.2, 0.09))
    c.drawRRect(rrect(x + 30, y + WH - 88, w - 60, 60, 30), stroke(WHITE, 1.4, 0.16))
    text(c, "Xabar yozing…", x + 62, y + WH - 49, 24, WHITE, 0.35, 400)
    items = thread_items(t)
    gap = 20
    total = 0.0
    for t0, kind, payload, h in items:
        total += (h + gap) * ease_io(prog(t, t0 - 0.1, 0.45))
    scroll = max(0.0, BODY_TOP + 24 + total - BODY_BOT)
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x, BODY_TOP, w, BODY_BOT - BODY_TOP))
    yy = BODY_TOP + 24 - scroll
    for t0, kind, payload, h in items:
        k = pop(t, t0, 0.45)
        if k > 0:
            if kind == "in":
                bw, bh = bubble_size(payload)
                with FX(c, k, x + 60, yy + bh / 2, s0=0.8, blur=4, rise=16, bounds=skia.Rect.MakeXYWH(x, yy - 40, w, bh + 80)):
                    c.drawRRect(rrect(x + 34, yy, bw, bh, 28), paint(CHIP))
                    for i, s in enumerate(payload):
                        text(c, s, x + 60, yy + 39 + i * 40, 29, WHITE, 1, 400)
            elif kind == "out" and payload is None:             # the AI types, then the first reply
                ka = pop(t, B_DOTS)
                icon(c, "sparkles", x + w - 34 - 118, yy + 4, 22, BLUE, ka, 1.9)
                text(c, "AI", x + w - 34 - 100, yy + 12, 21, BLUE, ka, 700)
                by = yy + 30
                if t < B_R1:
                    with FX(c, k, x + w - 90, by + 30, s0=0.75, blur=4, bounds=skia.Rect.MakeXYWH(x + w - 230, by - 30, 230, 120)):
                        c.drawRRect(rrect(x + w - 34 - 112, by, 112, 60, 28), paint((55, 151, 240)))
                        for i in range(3):
                            ph = (t * 1.6 - i * 0.18) % 1.0
                            c.drawCircle(x + w - 34 - 112 + 32 + i * 24, by + 30 - 5 * math.sin(math.pi * clamp(ph * 2)), 6, paint(WHITE, 0.9))
                else:
                    kr = pop(t, B_R1, 0.4)
                    bw, bh = bubble_size(R_TEXT[0])
                    bx = x + w - 34 - bw
                    with FX(c, kr, bx + bw, by + bh / 2, s0=0.85, blur=3, bounds=skia.Rect.MakeXYWH(bx - 30, by - 30, bw + 60, bh + 60)):
                        c.drawRRect(rrect(bx, by, bw, bh, 28), paint((55, 151, 240)))
                        for i, s in enumerate(R_TEXT[0]):
                            text(c, s, bx + 26, by + 39 + i * 40, 29, WHITE, 1, 400)
            elif kind == "out":
                bw, bh = bubble_size(payload)
                bx = x + w - 34 - bw
                with FX(c, k, bx + bw, yy + bh / 2, s0=0.85, blur=3, rise=16, bounds=skia.Rect.MakeXYWH(bx - 30, yy - 30, bw + 60, bh + 60)):
                    c.drawRRect(rrect(bx, yy, bw, bh, 28), paint((55, 151, 240)))
                    for i, s in enumerate(payload):
                        text(c, s, bx + 26, yy + 39 + i * 40, 29, WHITE, 1, 400)
            else:
                bx = x + w - 34 - 320
                with FX(c, k, bx + 320, yy + 118, s0=0.85, blur=3, rise=16, bounds=skia.Rect.MakeXYWH(bx - 30, yy - 30, 380, 300)):
                    location_card(c, bx, yy)
        yy += h + gap
    c.restore()


def pb(c, t):
    k = pop(t, B_WIN)
    if k <= 0:
        return
    lit = prog(t, B_LINK + 0.4, 0.3)
    ax, ay = 1480, 340
    ka = pop(t, B_AI)
    ox = lerp(960 - WW / 2 - WX, 0.0, move(t, B_AI - 0.45, 0.85))      # centred while alone; steps left as the AI arrives
    if ka > 0:
        dotted(c, curve_path((ax - 104, ay), (WX + WW + 14 + ox, 640)), ease_out(prog(t, B_LINK, 0.45)), t, flow=prog(t, B_LINK + 0.3, 0.3))
    c.save()
    c.translate(ox, 0)
    pb_window(c, t, k, lit)
    c.restore()
    if ka > 0:
        with FX(c, ka, ax, ay, bounds=B(ax, ay, 180, m=120)):
            dark_tile(c, "sparkles", ax, ay, 180, label="AI", lit=lit)


def pb_window(c, t, k, lit):
    with FX(c, k, WX + WW / 2, WY + WH / 2, s0=0.94, rise=30, bounds=skia.Rect.MakeXYWH(WX - 60, WY - 60, WW + 120, WH + 120)):
        window(c, WX, WY, WW, WH, 34)
        if lit > 0:
            c.drawRRect(rrect(WX - 6, WY - 6, WW + 12, WH + 12, 40), stroke(BLUE, 3, lit))
        sl = ease_io(prog(t, B_SLIDE, 0.6))
        c.save()
        c.clipRRect(rrect(WX, WY, WW, WH, 34), True)
        if sl < 1:
            inbox(c, t, -WW * 0.35 * sl) if sl < 0.001 else soft_slide(c, inbox, t, -WW * 0.35 * sl, 1 - 0.6 * sl)
        if sl > 0:
            thread(c, t, WW * (1 - sl))
        c.restore()


def soft_slide(c, fn, t, dx, a):
    """a view of the DM window sliding (in-app navigation), faded"""
    if a <= 0.003:
        return
    if a >= 0.999:
        fn(c, t, dx)
        return
    c.saveLayer(skia.Rect.MakeXYWH(WX, WY, WW, WH), skia.Paint(Alphaf=clamp(a)))
    fn(c, t, dx)
    c.restore()


PAGES += [(PA[0], PA[1], pa, False), (PB[0], PB[1], pb, False)]


# ================================================================ the frame (from cldinst1)
def face_overlays(c, t):
    for cap in CAPS:
        cap.draw(c, t)
    fo_ai(c, t)


def face_dim(t):
    d = 0.18 * smooth(prog(t, F1_TILE - 0.2, 0.5)) * (1 - smooth(prog(t, F1_OUT, 0.5)))
    d = max(d, 0.18 * smooth(prog(t, F2_TILE - 0.2, 0.5)))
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
    """his footage into out: blurred and darkened around the pages (dy in 1080p units)"""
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
    if any(cap.t_in - 0.45 <= t < cap.t_out + 0.45 for cap in CAPS):
        return False
    return not (F1_TILE - 0.3 <= t < F1_OUT + 0.6 or t >= F2_TILE - 0.3)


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
    fi = min(NFRAMES - 1, int(round(t * FPS)))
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
