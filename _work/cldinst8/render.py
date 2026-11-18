"""cldinst8 (sources/cld+inst/cld+inst8.mp4, 29.53 s, 3840x2160 29.97 fps): putting the bot online with Claude.

sam-styling (skills/sam-styling) on cldinst1's kit (sam.py) and frame code, at cldinst1 v2's pace. Railway as in cldinst6, the Claude
tile and the cursor tagged "Claude" as in cldinst7. Plan and word times: motion_scenario.md, transcript.txt.

  FO   0.00-3.48    face: the AI agent tile beside his head; a tick on "tayyor"
  P1   3.48-15.62   Claude's chat: his question types and is sent; the prompt file joins it; Claude answers in three steps
  C    15.62-18.00  face, punched in: "Agar siz nimadir qiyinchilik boʻladigan boʻlsa"
  P2   18.00-28.40  Claude + his message; a browser on Railway; Claude's cursor creates the project; the browser becomes his computer;
                    logs; "Online"
  C    28.40-end    face: "Hech qanaqa muammosi boʻlmaydi"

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
sam.FAMS.update({"inter": "Inter-VF.ttf"})
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/cld+inst/cld+inst8.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 885
END = NFRAMES / FPS

# ================================================================ timeline (seconds; words from transcript.txt)
PAGES = []                      # (t_in, t_out, draw fn, from_black) filled below

# ---- face: "Xoʻp, botga keladigan boʻlsak, bizning botimiz oʻzi toʻliq tayyor."
BOT, READY, BOT_OUT = 1.38, 2.50, 3.10            # "botimiz", "tayyor"; leaves on "Prosto"

# ---- P1 "Prosto siz Claude'ga yozasiz: mening botim tayyor, uni online qilishni qanaqa qilsa boʻladi, deysiz.
#          Bizning promptimizni berganligimiz sababli, prompt sizga qadam-baqadam oʻzi tushuntirib beradi, qanaqa online
#          qilishingiz mumkin, nimalarni bosishingiz kerak."
P1 = (3.48, 15.62)
CLAUDE1 = 3.60                  # "Claude'ga"          the chat window
FOCUS = 3.94                    # "yozasiz"            the composer focuses
ASK = "Mening botim tayyor. Uni online qilishni qanaqa qilsa boʻladi?"     # his words, typed
ASK_T = (4.48, 7.70)            # "mening ... boʻladi"
SEND = 7.80                     # "deysiz"
PROMPT = 8.66                   # "promptimizni"       the file tile
GIVEN = 9.20                    # "berganligimiz"      it flies into the thread
PROMPT_LIT = 10.64              # "prompt"
STEP_N = [11.22, 11.42, 11.62]  # "qa-dam-ba-qa-dam"   the step numbers
STEP_T = [(11.98, 12.55), (12.62, 13.40), (13.42, 14.20)]   # "tushuntirib beradi ... online qilishingiz mumkin"
STEPS = [("railway.com saytiga kiring", None), ("Yangi loyiha oching", "+ New Project"), ("Botni ishga tushiring", "Deploy")]
PRESS = [14.53, 14.95]          # "nimalarni", "bosishingiz"   the button chips light

# ---- face: "Agar siz nimadir qiyinchilik boʻladigan boʻlsa,"
CAP1 = Caption([("Agar", 15.82, 0), ("siz", 16.12, 0), ("nimadir", 16.30, 0), ("qiyinchilik", 16.66, 1), ("boʻladigan", 17.15, 0),
                ("boʻlsa", 17.59, 0)], t_out=17.84)
# ---- face: "Hech qanaqa muammosi boʻlmaydi." (MMS prefers "muammosi" to "muammo")
CAP2 = Caption([("Hech", 28.35, 0), ("qanaqa", 28.47, 0), ("muammosi", 28.75, 1), ("boʻlmaydi", 29.13, 1)], t_out=END + 1)
CAPS = [CAP1, CAP2]
PUNCH = [(P1[1], 18.0)]
PUNCH_S, PUNCH_AT = 1.15, (0.47, 0.34)

# ---- P2 "Claude'ning oʻziga aytasiz, brauzer funksiyasidan foydalanib, [oʻzingiz oʻsha ishniyam bajara olasizmi,] oʻzi sizning
#          kompyuteringizni bemalol boshqarib, oʻtib, online ham qilib beradi."
P2 = (18.00, 28.40)
CLAUDE2 = 18.09                 # "Claude'ning"
TELL = 18.69                    # "aytasiz"            his message under the tile
REQ = "Brauzer funksiyasidan foydalanib…"             # his words, typed (what follows is unsure, so it stops here)
REQ_T = (19.55, 21.11)
BROWSER = 19.55                 # "brauzer"
USE = 20.49                     # "foydalanib"         line Claude -> browser
CUR_GO = 21.50                  # "oʻzingiz"           the tagged cursor sets off
NEWPROJ = 22.30                 # "ishniyam"           click "+ New Project"
DEPLOY = 23.20                  # "bajara olasizmi"    click "Deploy from GitHub repo"
CARD = 23.50                    #                      the service card, "Building…"
PC = 24.73                      # "kompyuteringizni"   the browser becomes his computer
CTRL = 25.85                    # "boshqarib"          the cursor clicks the card; logs
LOGS = [26.05, 26.35, 26.75, 27.15]
ONLINE = 27.57                  # "online"
DONE = 27.91                    # "qilib beradi"

# face <-> page, cldinst1 v2's slower version
T_PRE, T_BG, T_IN, T_OUT, T_BGOUT, T_BACK = 9 * FR, 8 * FR, 20 * FR, 10 * FR, 8 * FR, 18 * FR
FACE_BLUR, FACE_DIM, FACE_DRIFT = 26, 0.5, -18

# Claude's dark theme (rebuilt), Railway (as in cldinst6)
CL_BG, CL_BOX, CL_EDGE, CL_BUB, CL_TXT = (38, 38, 36), (48, 48, 46), (70, 70, 66), (22, 22, 21), (240, 238, 232)
RW_BG, RW_LINE, RW_GREY = (19, 17, 28), (33, 31, 45), (135, 133, 147)

# geometry (1080p units)
FT = (1560, 310)                                # the AI agent tile on the face
WX, WY, WW, WH = 410, 110, 1100, 870            # the Claude window
CPX, CPY, CPW, CPH = WX + 50, WY + WH - 170, WW - 100, 130    # its composer
BUB_Y = WY + 196                                # his message in the thread
FILE_Y = WY + 108                               # the attachment card above it
REP_Y = WY + 312                                # Claude's reply
PF = (215, 470)                                 # the prompt tile before it is given
TC = (330, 300)                                 # P2: the Claude tile
BX, BY, BW, BH = 690, 150, 1090, 740            # P2: the browser


# ---- sound (sam-styling §9): whoosh into every page change, small pops / clicks / ticks on arrivals. (time, kind, peak dB, pan)
def _pan(x):
    return round((x / 960 - 1) * 0.6, 2)


def _typing(t0, t1, x, db=-34, step=0.075):
    n = max(2, int((t1 - t0) / step))
    return [(round(t0 + (t1 - t0) * i / n + 0.012 * ((i * 7) % 3 - 1), 3), "key", db, _pan(x)) for i in range(n)]


SFX = [(P1[0], "whoosh", -27, 0.0), (P1[1], "whoosh", -29, 0.0), (P2[0], "whoosh", -27, 0.0), (P2[1], "whoosh", -29, 0.0),
       (GIVEN + 0.45, "whoosh", -33, 0.0), (PC + 0.4, "whoosh", -32, 0.0)]
SFX += [(BOT, "pop", -30, _pan(FT[0])), (READY, "tick", -29, _pan(FT[0])), (CLAUDE1, "pop", -31, 0.0), (SEND, "click", -27, _pan(1400)),
        (PROMPT, "pop", -30, _pan(PF[0])), (GIVEN + 0.8, "tick", -31, _pan(1300)), (STEP_N[0], "tick", -32, _pan(520)),
        (STEP_N[1], "tick", -32, _pan(520)), (STEP_N[2], "tick", -32, _pan(520)), (PRESS[0], "tick", -30, _pan(1100)),
        (PRESS[1], "tick", -30, _pan(1100)), (CLAUDE2, "pop", -30, _pan(TC[0])), (TELL, "pop", -31, _pan(TC[0])),
        (BROWSER, "pop", -31, _pan(1235)), (NEWPROJ, "click", -27, _pan(1235)), (DEPLOY, "click", -27, _pan(1150)),
        (CARD, "pop", -31, _pan(1100)), (CTRL, "click", -28, _pan(1100)), (ONLINE, "tick", -28, _pan(1100)),
        (DONE, "pop", -31, _pan(1100))]
SFX += _typing(ASK_T[0], ASK_T[1], 900, step=0.09) + _typing(REQ_T[0], REQ_T[1], 330, step=0.09)
SFX += _typing(STEP_T[0][0], STEP_T[0][1], 800, -36, 0.1) + _typing(STEP_T[1][0], STEP_T[1][1], 800, -36, 0.1) + _typing(STEP_T[2][0], STEP_T[2][1], 800, -36, 0.1)
SFX += [(tl, "tick", -35, _pan(1400)) for tl in LOGS]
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


def mini_tile(c, name, cx, cy, size, k):
    if k > 0:
        with FX(c, k, cx, cy, s0=0.5, blur=4, bounds=B(cx, cy, size, m=30)):
            x, y = cx - size / 2, cy - size / 2
            c.drawRRect(rrect(x - 2.5, y - 2.5, size + 5, size + 5, size * 0.26 + 2.5), paint((14, 15, 20)))
            draw_image(c, name, x, y, size, size)


def shadow_label(c, s, cx, base, size, a, rgb=WHITE, wght=600):
    ctext(c, s, cx, base + 2, size, BLACK, 0.75 * a, wght, blur=7)
    ctext(c, s, cx, base, size, rgb, a, wght)


def track(t, pts):
    """a position: eased moves between (time, point) keys"""
    if t <= pts[0][0]:
        return pts[0][1]
    for (t0, p0), (t1, p1) in zip(pts, pts[1:]):
        if t < t1:
            k = ease_io((t - t0) / (t1 - t0))
            return lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k)
    return pts[-1][1]


def caret(c, x, y0, y1, t, a=1.0):
    if int(t * 2.2) % 2 == 0:
        c.drawLine(x, y0, x, y1, stroke(WHITE, 2.2, 0.85 * a))


def button_chip(c, s, x, cy, lit=0.0, size=21, a=1.0):
    """a Railway-style button named in Claude's answer: [+ New Project], [Deploy]"""
    w = text_w(s, size, 500, "inter") + 34
    h = size * 1.9
    c.drawRRect(rrect(x, cy - h / 2, w, h, 9), paint((46, 44, 58), a))
    c.drawRRect(rrect(x, cy - h / 2, w, h, 9), stroke((80, 78, 96), 1.3, a))
    text(c, s, x + 17, cy + size * 0.36, size, WHITE, a, 500, fam="inter")
    if lit > 0.003:
        c.drawRRect(rrect(x - 5, cy - h / 2 - 5, w + 10, h + 10, 13), stroke(BLUE, 3, lit * a))
    return w


# ================================================================ face: the AI agent is ready
def fo_bot(c, t):
    kout = smooth(prog(t, BOT_OUT, 12 * FR))
    k = pop(t, BOT)
    if k <= 0 or kout >= 1:
        return
    cx, cy = FT
    with FX(c, k, cx, cy, a=k * (1 - kout), blur_abs=8 * kout, dy=-14 * kout, bounds=B(cx, cy, 200, m=140)):
        dark_tile(c, "bot", cx, cy, 180, lit=prog(t, READY + 0.1, 0.3))
        shadow_label(c, "AI agent", cx, cy + 136, 30, 1.0)
        mini_tile(c, "instagram", cx - 66, cy - 66, 50, pop(t, BOT + 0.2))
        kt = pop(t, READY)
        if kt > 0:
            tx, ty = cx + 72, cy + 70
            with FX(c, kt, tx, ty, s0=0.5, blur=4, bounds=B(tx, ty, 70, m=30)):
                c.drawCircle(tx, ty, 31, paint(BG_TOP))
                checkbox(c, tx, ty, 27, prog(t, READY, 0.3))


# ================================================================ P1: ask Claude; the prompt; three steps
def claude_window(c, t):
    x, y, w, h = WX, WY, WW, WH
    soft_shadow(c, x, y, w, h, 28, 0.55, 34, 18)
    c.drawRRect(rrect(x, y, w, h, 28), paint(CL_BG))
    c.drawRRect(rrect(x + 0.7, y + 0.7, w - 1.4, h - 1.4, 28), stroke(WHITE, 1.4, 0.12))
    draw_image(c, "claude", x + 36, y + 22, 40, 40)
    text(c, "Claude", x + 90, y + 52, 27, CL_TXT, 1, 600)
    c.drawLine(x, y + 84, x + w, y + 84, stroke(WHITE, 1.2, 0.08))


def composer(c, t):
    x, y, w, h = CPX, CPY, CPW, CPH
    focus = smooth(prog(t, FOCUS, 0.3))
    c.drawRRect(rrect(x, y, w, h, 24), paint(CL_BOX))
    c.drawRRect(rrect(x, y, w, h, 24), stroke(mix(CL_EDGE, BLUE, focus), 1.6 + 0.8 * focus))
    sent = t >= SEND
    s = "" if sent else typed(ASK, t, ASK_T[0], ASK_T[1])
    if s:
        text(c, s, x + 30, y + 54, 28, CL_TXT, 1, 400)
        caret(c, x + 34 + text_w(s, 28, 400), y + 30, y + 62, t)
    else:
        text(c, "Claude'ga yozing…", x + 30, y + 54, 28, CL_TXT, 0.38, 400)
        if focus > 0 and not sent:
            caret(c, x + 30, y + 30, y + 62, t)
    icon(c, "plus", x + 42, y + 100, 26, CL_TXT, 0.55, 1.8)
    bx, by = x + w - 62, y + 100
    on = (1.0 if s else 0.35) * (1 - 0.1 * press_k(t, SEND))
    pk = 1 - 0.1 * press_k(t, SEND)
    c.drawRRect(rrect(bx - 22 * pk, by - 22 * pk, 44 * pk, 44 * pk, 11 * pk), paint(mix((90, 70, 62), CORAL, on)))
    icon(c, "arrow-up", bx, by, 24 * pk, WHITE, 1, 2.2)
    click_ring(c, bx, by, t, SEND)


def thread(c, t):
    # his message: rises from the composer into the thread
    if t >= SEND:
        k = ease_soft(prog(t, SEND, 0.45))
        bw = text_w(ASK, 28, 400) + 60
        bx = WX + WW - 50 - bw
        by = lerp(CPY + 10, BUB_Y, k)
        with FX(c, clamp(k * 2.5), bx + bw / 2, by + 33, s0=0.9, blur=3, bounds=skia.Rect.MakeXYWH(bx - 30, by - 40, bw + 60, 140)):
            c.drawRRect(rrect(bx, by, bw, 66, 20), paint(CL_BUB))
            text(c, ASK, bx + 30, by + 43, 28, CL_TXT, 1, 400)
    # the prompt: a tile left of the window, then an attachment card above his message
    kp = pop(t, PROMPT)
    if kp > 0:
        kf = ease_io(prog(t, GIVEN, 0.8))
        fw, fh = 300, 74
        fx1, fy1 = WX + WW - 50 - fw, FILE_Y
        if kf < 1:                                                       # the tile, flying
            cx, cy = lerp(PF[0], fx1 + 40, kf), lerp(PF[1], fy1 + fh / 2, kf)
            size = lerp(150, 50, kf)
            with FX(c, kp, cx, cy, a=kp * (1 - smooth(prog(kf, 0.75, 0.25))), bounds=B(cx, cy, size, m=size * 0.8)):
                dark_tile(c, "file-text", cx, cy, size, label="Prompt" if kf < 0.2 else None, la=1 - kf / 0.2)
        kc = smooth(prog(kf, 0.7, 0.3))
        if kc > 0:                                                       # the card it becomes
            lit = prog(t, PROMPT_LIT, 0.3)
            with FX(c, kc, fx1 + fw / 2, fy1 + fh / 2, s0=0.9, blur=4, bounds=skia.Rect.MakeXYWH(fx1 - 40, fy1 - 40, fw + 80, fh + 80)):
                c.drawRRect(rrect(fx1, fy1, fw, fh, 16), paint(CL_BOX))
                c.drawRRect(rrect(fx1, fy1, fw, fh, 16), stroke(mix(CL_EDGE, BLUE, lit), 1.5 + 1.5 * lit))
                c.drawRRect(rrect(fx1 + 14, fy1 + 13, 48, 48, 11), paint((22, 46, 70)))
                icon(c, "file-text", fx1 + 38, fy1 + 37, 28, BLUE, 1, 1.8)
                text(c, "prompt.md", fx1 + 78, fy1 + 33, 24, CL_TXT, 1, 600)
                text(c, "Prompt", fx1 + 78, fy1 + 59, 19, CL_TXT, 0.55, 400)
    # Claude's answer: logo, three step numbers on "qa-dam-ba-qa-dam", the steps typing, the two buttons lit
    kr = pop(t, STEP_N[0] - 0.15)
    if kr > 0:
        x0, y0 = WX + 60, REP_Y
        with FX(c, kr, x0 + 20, y0, s0=0.7, blur=4, bounds=B(x0 + 20, y0, 60, m=30)):
            draw_image(c, "claude", x0, y0 - 20, 40, 40)
        for i, t0 in enumerate(STEP_N):
            ry = y0 + 82 + i * 88
            k = pop(t, t0)
            if k <= 0:
                continue
            with FX(c, k, x0 + 22, ry, s0=0.6, blur=4, bounds=B(x0 + 22, ry, 60, m=30)):
                num_chip(c, x0 + 22, ry, i + 1, prog(t, STEP_T[i][0], 0.2), size=46)
            s, btn = STEPS[i]
            sh = typed(s, t, STEP_T[i][0], STEP_T[i][1] - (0.25 if btn else 0))
            if sh:
                text(c, sh, x0 + 70, ry + 10, 28, CL_TXT, 1, 400)
            if btn and t >= STEP_T[i][1] - 0.25:
                kb = pop(t, STEP_T[i][1] - 0.15)
                bx = x0 + 70 + text_w(s, 28, 400) + 22
                with FX(c, kb, bx + 80, ry, s0=0.8, blur=4, bounds=skia.Rect.MakeXYWH(bx - 30, ry - 50, 300, 100)):
                    button_chip(c, btn, bx, ry, lit=prog(t, PRESS[i - 1], 0.25))


def p1(c, t):
    k = pop(t, CLAUDE1, 0.55)
    if k <= 0:
        return
    with FX(c, k, 960, WY + WH / 2, s0=0.94, rise=40, bounds=skia.Rect.MakeXYWH(WX - 120, WY - 100, WW + 240, WH + 220)):
        claude_window(c, t)
        composer(c, t)
    thread(c, t)


# ================================================================ P2: Claude does it in the browser, on his computer
def browser_frame(c, t):
    x, y, w, h = BX, BY, BW, BH
    window(c, x, y, w, h, 24)
    c.save()
    c.clipRRect(rrect(x, y, w, h, 24), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y + 64, w, h - 64), paint(RW_BG))
    c.restore()
    for i in range(3):
        c.drawCircle(x + 30 + i * 20, y + 32, 6, paint(WHITE, 0.28))
    c.drawRRect(rrect(x + 110, y + 12, 560, 40, 20), paint(BLACK, 0.35))
    icon(c, "lock", x + 136, y + 32, 17, WHITE, 0.55)
    text(c, "railway.com/dashboard" if t < NEWPROJ + 0.3 else "railway.com/project/ai-agent", x + 156, y + 40, 21, WHITE, 0.85, 400)
    c.drawLine(x, y + 64, x + w, y + 64, stroke(WHITE, 1.2, 0.09))


NP = (BX + BW / 2, BY + 64 + 222 + 150)           # "+ New Project" box centre
MENU = (BX + BW / 2, BY + 380)                      # the New Project menu
DEP_ROW = (MENU[0] - 120, MENU[1] - 33)             # its "Deploy from GitHub repo" row
CARDC = (BX + 380, BY + 400)                        # the service card


def railway_dash(c, t, a=1.0):
    x0, y0 = BX, BY + 64
    draw_image(c, "railway", x0 + 36, y0 + 19, 36, 36, a)
    text(c, "Projects", x0 + 90, y0 + 46, 22, WHITE, a, 500, fam="inter")
    skel(c, x0 + 210, y0 + 33, 80, 10, a, k=0.14)
    skel(c, x0 + 314, y0 + 33, 70, 10, a, k=0.14)
    draw_image(c, "avatar", x0 + BW - 83, y0 + 16, 42, 42, a)
    c.drawLine(x0, y0 + 74, x0 + BW, y0 + 74, stroke(RW_LINE, 1.6, a))
    text(c, "Projects", x0 + 60, y0 + 170, 36, WHITE, a, 600, fam="inter")
    c.drawRRect(rrect(x0 + BW - 200, y0 + 132, 140, 50, 9), paint((46, 44, 58), a))
    ctext(c, "+ New", x0 + BW - 130, y0 + 165, 21, WHITE, a, 500, fam="inter")
    bx, by, bw, bh = x0 + 60, y0 + 222, BW - 120, 300
    hov = prog(t, NEWPROJ - 0.25, 0.2)
    c.drawRRect(rrect(bx, by, bw, bh, 16), paint((30, 28, 42), 0.8 * hov * a))
    c.drawRRect(rrect(bx, by, bw, bh, 16), stroke(mix((70, 68, 84), BLUE, hov), 2.0, a, PathEffect=skia.DashPathEffect.Make([10, 9], 0)))
    ctext(c, "+ New Project", x0 + BW / 2, by + bh / 2 + 10, 28, mix(RW_GREY, WHITE, hov), a, 500, fam="inter")


def deploy_menu(c, t, a=1.0):
    mx, my = MENU
    w, h = 520, 250
    x, y = mx - w / 2, my - h / 2
    soft_shadow(c, x, y, w, h, 14, 0.6 * a, 24, 12)
    c.drawRRect(rrect(x, y, w, h, 14), paint((28, 26, 38), a))
    c.drawRRect(rrect(x, y, w, h, 14), stroke((60, 58, 74), 1.4, a))
    text(c, "What can we help with?", x + 28, y + 48, 21, RW_GREY, a, 400, fam="inter")
    hov = prog(t, DEPLOY - 0.3, 0.2)
    rows = [("github", "Deploy from GitHub repo"), ("plus", "Empty project")]
    for i, (ic, s) in enumerate(rows):
        ry = y + 92 + i * 70
        if i == 0:
            c.drawRRect(rrect(x + 12, ry - 30, w - 24, 60, 9), paint((48, 46, 64), hov * a))
            if hov > 0:
                c.drawRRect(rrect(x + 12, ry - 30, w - 24, 60, 9), stroke(BLUE, 2.5, hov * a))
        icon(c, ic, x + 50, ry, 24, WHITE, 0.85 * a, 1.8)
        text(c, s, x + 80, ry + 8, 22, WHITE, a, 500, fam="inter")


def service_card(c, t, a=1.0):
    cx, cy = CARDC
    w, h = 420, 200
    x, y = cx - w / 2, cy - h / 2
    live = smooth(prog(t, ONLINE, 0.25))
    lit = prog(t, DONE, 0.3) + 0.6 * press_k(t, CTRL)
    c.drawRRect(rrect(x, y, w, h, 16), paint((28, 26, 38), a))
    c.drawRRect(rrect(x, y, w, h, 16), stroke(mix((60, 58, 74), BLUE, clamp(lit)), 1.5 + 1.5 * clamp(lit), a))
    dark_tile(c, "bot", x + 58, y + 62, 64, a)
    text(c, "AI agent", x + 108, y + 58, 27, WHITE, a, 600, fam="inter")
    text(c, "instagram-bot", x + 108, y + 86, 19, RW_GREY, a, 400, fam="inter")
    py = y + 150
    s = "Online" if live >= 0.5 else "Building…"
    pw = text_w(s, 20, 500, "inter") + 58
    c.drawRRect(rrect(x + 30, py - 19, pw, 38, 19), paint(mix((44, 42, 54), (18, 38, 58), live), a))
    if live >= 0.5:
        ph = (math.sin(t * 5.0) + 1) / 2
        c.drawCircle(x + 52, py, 7 + 4 * ph, paint(BLUE, 0.25 * a))
        c.drawCircle(x + 52, py, 6, paint(BLUE, a))
    else:                                                                # a small spinner while it builds
        arc = skia.Path()
        arc.addArc(skia.Rect.MakeXYWH(x + 44, py - 8, 16, 16), (t * 360 * 1.4) % 360, 260)
        c.drawPath(arc, stroke(RW_GREY, 2.4, a))
    text(c, s, x + 72, py + 7, 20, mix(RW_GREY, WHITE, live), a, 500, fam="inter")


LOG_LINES = ["Cloning repository…", "Installing packages…", "Starting bot…", "Deployed"]


def log_panel(c, t, a=1.0):
    k = ease_io(prog(t, CTRL + 0.05, 0.6))
    if k <= 0:
        return
    w, h = 430, 420
    x, y = BX + BW - 40 - w * k, BY + 110
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(BX, BY + 64, BW, BH - 64))
    c.drawRRect(rrect(x, y, w, h, 14), paint((24, 22, 34), a))
    c.drawRRect(rrect(x, y, w, h, 14), stroke((60, 58, 74), 1.4, a))
    text(c, "Deploy logs", x + 26, y + 46, 22, WHITE, a, 600, fam="inter")
    c.drawLine(x, y + 70, x + w, y + 70, stroke(WHITE, 1.0, 0.08 * a))
    for i, (tl, s) in enumerate(zip(LOGS, LOG_LINES)):
        kk = pop(t, tl, 0.3)
        if kk <= 0:
            continue
        ly = y + 116 + i * 52
        last = i == len(LOG_LINES) - 1
        text(c, s, x + 26, ly, 20, BLUE if last else (200, 198, 210), a * kk, 400, fam="inter")
    c.restore()


def p2(c, t):
    # the Claude tile and his message under it
    k = pop(t, CLAUDE2)
    ck = prog(t, CUR_GO, 0.3) * (1 - prog(t, DONE + 0.2, 0.3)) + prog(t, DONE, 0.3)
    if k > 0:
        with FX(c, k, TC[0], TC[1], bounds=B(TC[0], TC[1], 170, m=110)):
            tile(c, "claude", TC[0], TC[1], 170, label="Claude", lit=clamp(ck))
    km = pop(t, TELL)
    if km > 0:
        mx, my, mw, mh = 110, 470, 440, 112
        with FX(c, km, mx + mw / 2, my + mh / 2, s0=0.9, rise=20, bounds=skia.Rect.MakeXYWH(mx - 40, my - 40, mw + 80, mh + 80)):
            c.drawRRect(rrect(mx, my, mw, mh, 22), paint(CL_BUB))
            c.drawRRect(rrect(mx, my, mw, mh, 22), stroke(WHITE, 1.2, 0.12))
            s = typed(REQ, t, REQ_T[0], REQ_T[1])
            l1, l2 = "Brauzer funksiyasidan", "foydalanib…"
            a1, a2 = s[:len(l1)], s[len(l1) + 1:] if len(s) > len(l1) + 1 else ""
            text(c, a1, mx + 28, my + 47, 28, CL_TXT, 1, 400)
            text(c, a2, mx + 28, my + 87, 28, CL_TXT, 1, 400)
            if t < REQ_T[1] + 0.4:
                lx, ly = (mx + 32 + text_w(a1, 28, 400), my + 47) if not a2 else (mx + 32 + text_w(a2, 28, 400), my + 87)
                caret(c, lx, ly - 24, ly + 6, t)
    # the browser, on "brauzer"; it becomes his computer on "kompyuteringizni"
    kb = pop(t, BROWSER, 0.55)
    if kb > 0:
        mpc = move(t, PC, 0.85)
        cx, cy = BX + BW / 2, BY + BH / 2
        s = lerp(1.0, 0.86, mpc)
        dotted(c, line_path((TC[0] + 104, TC[1]), (lerp(BX, cx - (BW / 2) * 0.86 - 26, mpc) - 14, TC[1])), ease_out(prog(t, USE, 0.4)), t,
               flow=prog(t, USE + 0.3, 0.3))
        with FX(c, kb, cx, cy, s0=0.94, rise=40, bounds=skia.Rect.MakeXYWH(BX - 140, BY - 120, BW + 280, BH + 300)):
            c.save()
            c.translate(cx, cy); c.scale(s, s); c.translate(-cx, -cy)
            if mpc > 0:                                                  # the monitor around it: bezel and stand
                pad = 26
                c.drawRect(skia.Rect.MakeXYWH(cx - 40, BY + BH + pad - 4, 80, 92 * mpc), paint((44, 45, 52), mpc))
                c.drawRRect(rrect(cx - 190, BY + BH + pad + 84 * mpc, 380, 22, 8), paint((56, 57, 64), mpc))
                soft_shadow(c, BX - pad, BY - pad, BW + 2 * pad, BH + 2 * pad, 36, 0.5 * mpc, 30, 16)
                c.drawRRect(rrect(BX - pad, BY - pad, BW + 2 * pad, BH + 2 * pad, 36), paint((12, 12, 15), mpc))
                c.drawRRect(rrect(BX - pad + 0.7, BY - pad + 0.7, BW + 2 * pad - 1.4, BH + 2 * pad - 1.4, 36), stroke(WHITE, 1.4, 0.18 * mpc))
            browser_frame(c, t)
            c.save()
            c.clipRect(skia.Rect.MakeXYWH(BX, BY + 65, BW, BH - 65))
            sw = smooth(prog(t, NEWPROJ + 0.15, 0.35))
            if sw < 1:
                railway_dash(c, t, 1 - sw)
            km2 = pop(t, NEWPROJ + 0.12) * (1 - smooth(prog(t, DEPLOY + 0.1, 0.3)))
            if km2 > 0:
                with FX(c, km2, MENU[0], MENU[1], s0=0.94, blur=6, rise=16, bounds=B(MENU[0], MENU[1], 560, 300, m=60)):
                    deploy_menu(c, t)
            kc = pop(t, CARD)
            if kc > 0:
                with FX(c, kc, CARDC[0], CARDC[1], s0=0.9, blur=5, rise=20, bounds=B(CARDC[0], CARDC[1], 440, 220, m=60)):
                    service_card(c, t)
            log_panel(c, t)
            c.restore()
            # Claude's cursor: from the tile into the browser; "+ New Project", "Deploy from GitHub repo", the card
            if t >= CUR_GO - 0.1:
                src = (TC[0] + 40, TC[1] + 40)
                # the tile sits outside the scaled group; map it into this group's units
                src = (cx + (src[0] - cx) / s, cy + (src[1] - cy) / s)
                pts = [(CUR_GO - 0.1, src), (NEWPROJ - 0.05, (NP[0] - 40, NP[1] + 6)), (NEWPROJ + 0.35, (NP[0] - 40, NP[1] + 6)),
                       (DEPLOY - 0.05, (DEP_ROW[0], DEP_ROW[1] + 8)), (DEPLOY + 0.3, (DEP_ROW[0], DEP_ROW[1] + 8)),
                       (CTRL - 0.05, (CARDC[0] + 60, CARDC[1] - 20)), (CTRL + 0.5, (CARDC[0] + 60, CARDC[1] - 20)),
                       (ONLINE - 0.2, (CARDC[0] + 140, CARDC[1] + 90))]
                px, py = track(t, pts)
                for tc, p in ((NEWPROJ, (NP[0] - 46, NP[1])), (DEPLOY, (DEP_ROW[0] - 6, DEP_ROW[1])), (CTRL, (CARDC[0] + 54, CARDC[1] - 26))):
                    click_ring(c, p[0], p[1], t, tc, BLUE)
                ca = prog(t, CUR_GO - 0.1, 0.2) * (1 - prog(t, DONE + 0.1, 0.3))
                cursor(c, px, py, 2.4 / s, ca, max(press_k(t, NEWPROJ), press_k(t, DEPLOY), press_k(t, CTRL)), tag="Claude")
            c.restore()


PAGES += [(P1[0], P1[1], p1, False), (P2[0], P2[1], p2, False)]


# ================================================================ the frame (cldinst1's array-based frame code)
def face_overlays(c, t):
    for cap in CAPS:
        cap.draw(c, t)
    if t < BOT_OUT + 0.6:
        fo_bot(c, t)


def face_dim(t):
    d = 0.0
    for a, b in PUNCH:
        if a <= t < b:
            d = 0.2
    return max(d, 0.22 * smooth(prog(t, BOT - 0.1, 0.5)) * (1 - smooth(prog(t, BOT_OUT, 0.5))))


# Full-frame work is done on the arrays (copy, LUT, PIL resize): in Skia's raster backend one full-frame blend at 4K costs
# 0.2-0.5 s, a colour filter 0.5 s, a scaled draw 1.3 s and a big blur 3.8 s. Skia draws only what sits on top.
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
    np_lower_dim(out, max([cap.alpha(t) for cap in CAPS], default=0.0))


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
    return not (BOT - 0.25 <= t < BOT_OUT + 0.6)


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
