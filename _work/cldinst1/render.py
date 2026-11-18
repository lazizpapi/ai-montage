"""cldinst1 (sources/cld+inst/cld+inst1.mp4, 89.99 s, 3840x2160 29.97 fps): the intro of "connect Claude / GPT / Gemini to Instagram".

sam-styling (skills/sam-styling) on the kit in sam.py: he keeps handing the screen to dark pages where each thing appears on the
word that names it. Plan and word times: motion_scenario.md, transcript.txt.

  C1   0.00-1.12    face, punched in: "Bu video oʻzi kim uchun?"
  P1   1.12-10.74   frilanser -> AI bot -> Instagram (sold); "yoki": his blog + a company account -> sunʼiy intellekt
  F    10.74-13.72  face
  P2   13.72-19.50  Claude, ChatGPT, Gemini -> steps 1 2 3 -> Instagram
  FO   19.50-24.70  face: ChatPlace and ManyChat beside the head, grey, crumble
  P3   24.70-32.25  the agent answers an Instagram DM; price card: $0
  FO   32.25-36.20  face: like and subscribe, clicked; dip to black on "boshladik"
  P4   36.30-49.10  the previous video (real thumbnail, 19:33); Claude -> Telegram profile; then many people
  C    49.10-50.78  face, punched in: "... qiyinroq ..."
  P5a  50.78-56.15  Instagram ... Meta (locked) ... AI; "ruxsat kerak"
  F    56.15-59.35  face
  P5b  59.35-70.25  the Meta checklist: his cursor clicks row by row and gives up; ChatGPT / Claude + Remote control do it
  C    70.25-72.38  face, punched in: "Remote control funksiyasi oʻzi nima?"
  P6   72.38-88.95  Remote Control -> Claude -> computer, browser, apps; macro on the switch, click, flash; Claude works alone
  F    88.95-end    face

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
SRC = f"{ROOT}/sources/cld+inst/cld+inst1.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 2697
END = NFRAMES / FPS

# ================================================================ timeline (seconds; words from transcript.txt)
PAGES = []                      # (t_in, t_out, draw fn, from_black) filled below
PUNCH = [(0.0, 1.12), (49.10, 50.78), (70.25, 72.38)]      # face segments framed closer (question / hard word captions)
PUNCH_S, PUNCH_AT = 1.15, (0.47, 0.34)
DIP = (35.78, 36.16, 36.30, 36.72)                         # "boshladik": out, black, in

# "Bu video oʻzi kim uchun?"
CAP1 = Caption([("Bu", 0.10, 0), ("video", 0.24, 0), ("oʻzi", 0.48, 0), ("kim", 0.64, 1), ("uchun?", 0.80, 1)], t_out=0.98)
# "Lekin bu video sal qiyinroq boʻladi"
CAP2 = Caption([("Lekin", 49.20, 0), ("bu", 49.45, 0), ("video", 49.59, 0), ("sal", 49.84, 0), ("qiyinroq", 50.10, 1), ("boʻladi", 50.43, 0)], t_out=50.62)
# "Remote control funksiyasi oʻzi nima desangiz"
CAP3 = Caption([("Remote", 70.31, 1), ("control", 70.59, 1), ("funksiyasi", 70.93, 0), ("oʻzi", 71.45, 0), ("nima?", 71.77, 0)], t_out=72.20)
# v2: captions where he is on screen with nothing else ("add captions when there is no animation")
# "mana bu video aynan siz uchun."
CAP4 = Caption([("mana", 10.78, 0), ("bu", 10.96, 0), ("video", 11.12, 0), ("aynan", 11.36, 1), ("siz", 11.64, 1), ("uchun", 11.82, 1)], t_out=12.30)
# "... va biz boshladik."
CAP5 = Caption([("va", 35.22, 0), ("biz", 35.34, 0), ("boshladik", 35.68, 1)], t_out=36.02)
# "U ruxsat olish sal-pal qiyin ... boʻladi." (the words after "qiyin" are unclear, so the caption stops there)
CAP6 = Caption([("U", 56.39, 0), ("ruxsat", 56.49, 0), ("olish", 56.81, 0), ("sal-pal", 57.87, 1), ("qiyin", 58.29, 1)], t_out=59.05)
# "... oʻziga qoʻyib beramiz."
CAP7 = Caption([("oʻziga", 89.07, 0), ("qoʻyib", 89.35, 1), ("beramiz", 89.57, 1)], t_out=END + 1)
CAPS = [CAP1, CAP2, CAP3, CAP4, CAP5, CAP6, CAP7]
LOCK_IN, LOCK_OUT = 56.45, 58.95        # face: Meta with its lock beside his head on "ruxsat"

# ---- P1 "Agar siz frilanser boʻlib, Instagramda AI botlar qurib berib sotmoqchi boʻlsangiz,"
P1 = (1.12, 10.74)
FRIL = 1.30                     # "frilanser"
INSTA = 2.44                    # "Instagramda"
BOT = 3.42                      # "AI botlar"       the bot's outline
BUILD = 3.98                    # "qurib"           parts fly in, it becomes solid
GIVE = 4.26                     # "berib"           handed over to the Instagram account
SELL = 4.44                     # "sotmoqchi"       the $ comes back
# "yoki oʻzingizni blogingizni, kompaniyangizni Instagram akkauntini sunʼiy intellektga ulab qoʻymoqchi boʻlsangiz,"
YOKI = 5.30                     # "yoki"            the first row shrinks up
BLOG = 6.32                     # "blogingizni"
COMP = 7.04                     # "kompaniyangizni"
ACC = 7.66                      # "Instagram akkauntini"   the Instagram badge on both
AI2 = 8.88                      # "sunʼiy intellektga"
ULAB = 9.60                     # "ulab"            lines run

# ---- P2 "... qanaqa qilib Claude, GPT yoki Gemini, boshqa sunʼiy intellektlarni Instagramga qadam-baqadam ulashni koʻrsatib beraman."
P2 = (13.72, 19.50)
T_CLAUDE, T_GPT, T_GEMINI = 14.04, 14.44, 15.36
P2_LINES = 16.10                # "sunʼiy intellektlarni"
P2_IG = 17.18                   # "Instagramga"
P2_STEPS = [17.84, 18.04, 18.24]    # "qadam-ba-qadam"
P2_FLOW = 18.42                 # "ulashni"

# ---- face: "... hech qanaqa ChatPlace, ManyChat yoki boshqa shunaqa platformalar kerak boʻlmaydi."
FO1 = (21.10, 24.78)
T_CP, T_MC = 21.36, 22.00
T_GREY = 23.84                  # "kerak"
T_FALL = 24.14                  # "boʻlmaydi"

# ---- P3 "Chunki ular qiladigan ishni endi bizning AI agent botimiz Instagramda bemalol qila oladi. Va bu sizga toʻliq tekinga tushadi."
P3 = (24.70, 32.25)
MSG1, MSG2 = 25.25, 25.80       # "ular qiladigan ishni"   the customer writes
AGENT = 26.84                   # "AI agent botimiz"
AG_LINE = 27.25
AG_DOTS = 27.75
REPLY = (28.40, 29.85)          # "Instagramda bemalol qila oladi"   the reply types
PRICE = 30.36                   # "Va bu sizga"
STRIKE = 30.86                  # "toʻliq"
ZERO = 31.32                    # "tekinga"
DM_IN = ["Assalomu alaykum!", "Narxi qancha?"]                       # my wording
DM_OUT = ["Va alaykum assalom!", "Narxlar roʻyxatini yuboryapman."]   # my wording

# ---- face: "Videoni boshlashdan oldin videoga layk va menga obuna boʻlishni unutmang va biz boshladik."
ROW_IN = 32.85
T_LIKE = 33.56                  # "layk"
T_SUB = 34.24                   # "obuna"
ROW_OUT = 35.40

# ---- P4 "Men bundan oldingi videoda qanaqa qilib Claude sunʼiy intellektini Telegramdagi oʻzingizni shaxsiy profilingizga ulashni
#          koʻrsatib bergandim va koʻpchilik oʻsha 20 minutlik darsni koʻrib, oʻzlarining Telegram akkauntiga Claude ... ulab, bemalol ishlatishyapti."
P4 = (36.30, 49.10)
CARD_IN = 36.40                 # "oldingi videoda"
CARD_SLIDE = 37.20
P4_CLAUDE = 37.90               # "Claude"
P4_TG = 39.06                   # "Telegramdagi"
P4_PROF = 40.12                 # "shaxsiy profilingizga"
P4_LINK = 41.42                 # "ulashni"
MANY = 43.00                    # "koʻpchilik"
T_DUR = 43.73                   # "20 minutlik"     the real length, 19:33, lights up
WATCH = 44.63                   # "koʻrib"          the progress bar runs
TG_BADGE = 45.42                # "Telegram akkauntiga"
CL_BADGE = 46.42                # "Claude"
USING = 48.00                   # "bemalol ishlatishyapti"
VIDEO_TITLE = "Telegramda 1000 dollarlik — AI Agent Yasaymiz"
VIDEO_LEN = "19:33"

# ---- P5a "chunki Instagram akkauntni sunʼiy intellektga ulash uchun biz Meta platformasidan ruxsat olishimiz kerak."
P5A = (50.78, 56.15)
A_IG = 50.90                    # "Instagram akkauntni"
A_AI = 52.13                    # "sunʼiy intellektga"
A_LINE = 52.85                  # "ulash uchun"
A_META = 53.85                  # "Meta"
A_LOCK = 54.25
A_NOTE = 54.89                  # "ruxsat"

# ---- P5b "Lekin u ruxsatni biz bittama-bitta knopkalarni bosib chiqib oʻtirmaymiz, va ularni hammasini bizning ChatGPT yoki Claude
#           sunʼiy intellektimiz remote control degan funksiyasi orqali qiladi."
P5B = (59.35, 70.25)
USER_CLICKS = [60.62, 61.38, 62.05, 62.50]      # "bittama-bitta knopkalarni bosib chiqib"
GIVE_UP = 62.90                 # "oʻtirmaymiz"     the cursor greys, then falls apart
ALL = 64.25                     # "hammasini"
B_GPT, B_CLAUDE = 65.55, 66.41
B_RC = 67.89                    # "remote control"
AUTO = [69.35, 69.62, 69.89]    # "funksiyasi orqali qiladi"   the machine ticks rows
STEPS = ["Meta akkaunt yaratish", "Developer rejimini yoqish", "Yangi ilova ochish", "Instagram akkauntni ulash",
         "Ruxsatlarni yoqish", "Token olish", "Webhook sozlash"]      # my wording: the user said to draw the steps

# ---- P6 "remote control funksiyasi orqali sizning sunʼiy intellektingiz bemalol kompyuteringizni, brauzeringizni, lyuboy bitta
#          ilovalaringizni boshqara oladi. Shuning uchun biz remote control funksiyasini yoqamiz va sunʼiy intellektga oʻzi toʻliq
#          Meta akkaunt yaratishni, Instagramni ulashni oʻziga qoʻyib beramiz."
P6 = (72.38, 88.95)
C_AI = 74.11                    # "sunʼiy intellektingiz"
C_PC = 76.17                    # "kompyuteringizni"
C_BR = 77.11                    # "brauzeringizni"
C_APPS = [77.85, 78.15, 79.32, 79.50]   # "lyuboy bitta" ... "ilovalaringizni"
C_CTRL = [80.37, 80.74, 81.10]  # "boshqara oladi"  the tagged cursor clicks in each
MACRO = 81.45                   # "Shuning uchun"   macro on the switch
ON = 83.31                      # "yoqamiz"         click
FLASH = 83.52                   # into the machine working alone (the pause before "sunʼiy intellektga")
WORK = FLASH + 15 * FR
W_FILL = (85.75, 86.60)         # "oʻzi toʻliq"
W_CREATE = 87.30                # "Meta akkaunt yaratishni"
W_TICKS = [87.46, 87.70, 87.92] # rows 1-3
W_LINK = 88.36                  # "Instagramni ulashni"
W_TICK4 = 88.54

# face <-> page, in v2's slower version (v1: 5 / 4 / 13 frames in, 7 / 4 / 12 out, which the user found too fast)
T_PRE, T_BG, T_IN, T_OUT, T_BGOUT, T_BACK = 9 * FR, 8 * FR, 20 * FR, 10 * FR, 8 * FR, 18 * FR
FACE_BLUR, FACE_DIM, FACE_DRIFT = 26, 0.5, -18

# ---- sound (sam-styling §9): a soft wide whoosh that swells into every page change and peaks on it, small clicks on cursor
#      clicks, ticks under typed text and self-ticking rows, nothing during continuous motion. (time, kind, peak dB, pan)
def _pan(x):
    return round((x / 960 - 1) * 0.6, 2)


def _typing(t0, t1, x, db=-34, step=0.075):
    n = max(2, int((t1 - t0) / step))
    return [(round(t0 + (t1 - t0) * i / n + 0.012 * ((i * 7) % 3 - 1), 3), "key", db, _pan(x)) for i in range(n)]


SFX = [(a, "whoosh", -27, 0.0) for a in (P1[0], P2[0], P3[0], P5A[0], P5B[0], P6[0])]
SFX += [(b, "whoosh", -29, 0.0) for b in (P1[1], P2[1], P3[1], P4[1], P5A[1], P5B[1], P6[1])]
SFX += [(P4[0] + 0.15, "whoosh", -30, 0.0), (YOKI + 0.25, "whoosh", -32, 0.0), (CARD_SLIDE + 0.25, "whoosh", -32, 0.0),
        (MANY + 0.1, "whoosh", -32, 0.3), (ALL + 0.85, "whoosh", -33, 0.0), (C_AI - 0.25, "whoosh", -33, 0.0),
        (MACRO + 0.3, "whoosh", -30, 0.0), (FLASH + 14 * FR, "whoosh", -21, 0.0)]
SFX += [(T_LIKE, "click", -27, _pan(560)), (T_SUB, "click", -27, _pan(1290)), (ON, "click", -25, _pan(1250)),
        (W_CREATE, "click", -28, _pan(1385)), (W_LINK, "click", -28, _pan(1385))]
SFX += [(tc, "click", -28, _pan(1250)) for tc in USER_CLICKS]
SFX += [(tc, "click", -29, _pan(x)) for tc, x in zip(C_CTRL, (350, 880, 1450))]
SFX += [(tc, "tick", -30, _pan(900)) for tc in AUTO] + [(tc, "tick", -30, _pan(290)) for tc in W_TICKS + [W_TICK4]]
SFX += [(T_FALL + 0.04, "crumble", -28, _pan(400)), (T_FALL + 0.08, "crumble", -28, _pan(1545)), (GIVE_UP + 0.26, "crumble", -31, _pan(1250))]
SFX += [(MSG1, "pop", -30, _pan(480)), (MSG2, "pop", -30, _pan(460)), (ZERO, "pop", -28, _pan(1350)), (A_LOCK, "pop", -29, _pan(1030))]
SFX += _typing(REPLY[0], REPLY[1], 720) + _typing(C_CTRL[1] + 0.04, C_CTRL[1] + 0.32, 900) + _typing(W_FILL[0], W_FILL[1], 1300)
SFX.sort()


# ================================================================ small shared pieces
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


def popped(c, t, t0, cx, cy, size, **kw):
    """FX for something that pops at t0, or None before it"""
    k = pop(t, t0)
    return FX(c, k, cx, cy, bounds=B(cx, cy, size, m=size * 0.6), **kw) if k > 0 else None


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


# ================================================================ P1: who it is for
X1, X2, X3, YA = 420, 960, 1500, 500


def p1_row_a(c, t):
    k = pop(t, FRIL)
    if k > 0:
        with FX(c, k, X1, YA, bounds=B(X1, YA, 170, m=110)):
            dark_tile(c, "laptop", X1, YA, 170, label="Frilanser", label_rgb=WHITE)
    k = pop(t, INSTA)
    if k > 0:
        with FX(c, k, X3, YA, bounds=B(X3, YA, 170, m=110)):
            tile(c, "instagram", X3, YA, 170, label="Instagram", lit=prog(t, GIVE + 0.5, 0.25))
    dotted(c, line_path((X1 + 105, YA), (X2 - 105, YA)), ease_out(prog(t, BOT + 0.05, 0.35)), t, flow=prog(t, BUILD, 0.2) * (1 - prog(t, BUILD + 0.5, 0.3)))
    path2 = line_path((X2 + 105, YA), (X3 - 105, YA))
    dotted(c, path2, ease_out(prog(t, GIVE, 0.4)), t, flow=prog(t, GIVE + 0.3, 0.3))
    k = pop(t, BOT)
    if k > 0:
        built = ease_out(prog(t, BUILD + 0.22, 0.22))
        with FX(c, k, X2, YA, bounds=B(X2, YA, 170, m=110)):
            dark_tile(c, "bot", X2, YA, 170, label="AI bot", dashed=1 - built, fill=built, lit=built * (1 - prog(t, GIVE + 0.2, 0.3)))
    for i, g in enumerate(("message-circle", "sparkles", "wrench")):       # "qurib": parts fly from the freelancer into the bot
        kk = prog(t, BUILD + i * 0.06, 0.3)
        if 0 < kk < 1:
            e = ease_io(kk)
            x, y = lerp(X1 + 60, X2, e), YA + (i - 1) * 46 * (1 - e) - 70 * math.sin(math.pi * e)
            a = clamp(kk * 5) * clamp((1 - kk) * 4)
            c.drawCircle(x, y, 25, paint((44, 45, 52), a))
            c.drawCircle(x, y, 25, stroke(WHITE, 1.3, 0.3 * a))
            icon(c, g, x, y, 28, WHITE, a)
    kk = prog(t, GIVE, 0.5)                                                  # "berib": a small bot docks on the account
    if kk > 0:
        e = ease_io(kk)
        bx, by = lerp(X2 + 60, X3 + 66, e), lerp(YA, YA - 66, e)
        with FX(c, clamp(kk * 4), bx, by, s0=0.6, blur=3, bounds=B(bx, by, 60, m=30)):
            dark_tile(c, "bot", bx, by, 58)
    kk = prog(t, SELL, 0.75)                                                 # "sotmoqchi": the money comes back
    if kk > 0:
        e = ease_io(clamp((kk - 0.2) / 0.8))
        mx, my = lerp(X3, X1, e), YA - 150 - 60 * math.sin(math.pi * e)
        with FX(c, pop(t, SELL), mx, my, s0=0.5, blur=4, bounds=B(mx, my, 64, m=30)):
            c.drawCircle(mx, my, 31, paint(BLUE_BTN))
            icon(c, "dollar-sign", mx, my, 38, (8, 20, 34), 1.0, 2.2)


def p1(c, t):
    m = move(t, YOKI, 0.85)
    with FX(c, 1.0, VW / 2, YA, s=lerp(1.0, 0.56, m), dy=lerp(0, -300, m), a=lerp(1.0, 0.42, m), blur=0,
            blur_abs=2.2 * m, bounds=skia.Rect.MakeXYWH(200, 200, 1520, 480)):
        p1_row_a(c, t)
    if t < YOKI:
        return
    cy1, cy2, cxc, ax, ay = 552, 812, 610, 1420, 682
    lit = prog(t, ULAB + 0.45, 0.3)
    for (t0, cy, who) in ((BLOG, cy1, "me"), (COMP, cy2, "ustoz")):
        k = pop(t, t0)
        if k > 0:
            with FX(c, k, cxc, cy, s0=0.92, rise=30, bounds=B(cxc, cy, 520, 232)):
                profile_card(c, cxc, cy, who, lit=lit, badge=pop(t, ACC + (0.12 if cy == cy2 else 0)))
    k = pop(t, AI2)
    if k > 0:
        with FX(c, k, ax, ay, bounds=B(ax, ay, 180, m=120)):
            dark_tile(c, "sparkles", ax, ay, 180, label="Sunʼiy intellekt", lit=lit)
    for cy in (cy1, cy2):
        dotted(c, curve_path((cxc + 272, cy), (ax - 108, ay)), ease_out(prog(t, ULAB, 0.45)), t, flow=prog(t, ULAB + 0.3, 0.3))


# ================================================================ P2: Claude, GPT, Gemini -> Instagram, step by step
def p2(c, t):
    xs, ys, mx, my, ix = 440, (250, 540, 830), 800, 540, 1470
    for name, label, t0, y in (("claude", "Claude", T_CLAUDE, ys[0]), ("chatgpt", "ChatGPT", T_GPT, ys[1]), ("gemini", "Gemini", T_GEMINI, ys[2])):
        dotted(c, curve_path((xs + 92, y), (mx, my)), ease_out(prog(t, P2_LINES + 0.08 * ys.index(y), 0.4)), t, flow=prog(t, P2_FLOW, 0.3))
        k = pop(t, t0)
        if k > 0:
            with FX(c, k, xs, y, bounds=B(xs, y, 150, m=110)):
                tile(c, name, xs, y, 150, label=label)
    dotted(c, line_path((mx, my), (ix - 122, my)), ease_out(prog(t, P2_IG, 0.45)), t, flow=prog(t, P2_FLOW, 0.3))
    for i, t0 in enumerate(P2_STEPS):
        x = 930 + i * 135
        k = pop(t, P2_IG + 0.12 + i * 0.07)
        if k > 0:
            with FX(c, k, x, my, bounds=B(x, my, 60, m=30)):
                c.drawCircle(x, my, 40, paint(mix(BG_TOP, BG_BOT, 0.1)))
                num_chip(c, x, my, i + 1, prog(t, t0, 0.15))
    k = pop(t, P2_IG)
    if k > 0:
        with FX(c, k, ix, my, bounds=B(ix, my, 200, m=120)):
            tile(c, "instagram", ix, my, 200, label="Instagram", lit=prog(t, P2_FLOW + 0.35, 0.3))


# ================================================================ face: ChatPlace, ManyChat: not needed
def shadow_label(c, s, cx, base, size, a, grey=0.0):
    ctext(c, s, cx, base + 2, size, BLACK, 0.75 * a, 600, blur=7)
    ctext(c, s, cx, base, size, mix(WHITE, (170, 170, 175), grey), a, 600)


def fo_platforms(c, t):
    for name, label, t0, cx, cy in (("chatplace", "ChatPlace", T_CP, 400, 380), ("manychat", "ManyChat", T_MC, 1545, 395)):
        k = pop(t, t0)
        if k <= 0:
            continue
        g = prog(t, T_GREY, 10 * FR)
        tt = t - T_FALL
        if tt <= 0:
            with FX(c, k, cx, cy, bounds=B(cx, cy, 190, m=120)):
                tile(c, name, cx, cy, 190, grey=g)
                shadow_label(c, label, cx, cy + 142, 30, 1.0, g)
        else:
            crumble(c, name, cx, cy, 190, tt)
            shadow_label(c, label, cx, cy + 142 + 300 * tt * tt, 30, 1 - prog(tt, 0.05, 0.3), 1.0)


# ================================================================ P3: the agent answers on Instagram; free
def bubble(c, s, x, y, size=30, mine=False, a=1.0, h=66, w=None, right=None):
    w = w or text_w(s, size, 400) + 56
    if right is not None:
        x = right - w
    c.drawRRect(rrect(x, y, w, h, 30), paint((55, 151, 240) if mine else CHIP, a))
    return x, w


def p3(c, t):
    x, y, w, h = 300, 180, 700, 720
    window(c, x, y, w, h, 34)
    avatar(c, x + 66, y + 54, 30, "user", tone=1)
    text(c, "Mijoz", x + 114, y + 50, 28, WHITE, 1, 600)
    text(c, "Instagram", x + 114, y + 80, 19, WHITE, SEC, 400)
    draw_image(c, "instagram", x + w - 84, y + 30, 48, 48)
    c.drawLine(x, y + 108, x + w, y + 108, stroke(WHITE, 1.2, 0.09))
    for i, (s, t0) in enumerate(zip(DM_IN, (MSG1, MSG2))):
        k = pop(t, t0)
        if k > 0:
            by = y + 150 + i * 84
            with FX(c, k, x + 60, by + 33, s0=0.7, blur=4, rise=16, bounds=skia.Rect.MakeXYWH(x, by - 40, w, 150)):
                bubble(c, s, x + 34, by)
                text(c, s, x + 62, by + 43, 30, WHITE, 1, 400)
    ry = y + 150 + 2 * 84 + 54
    kd = pop(t, AG_DOTS)
    if kd > 0 and t < REPLY[0]:
        with FX(c, kd, x + w - 90, ry + 33, s0=0.7, blur=4, bounds=skia.Rect.MakeXYWH(x + w - 220, ry - 30, 220, 130)):
            bubble(c, "", 0, ry, mine=True, w=112, right=x + w - 34)
            for i in range(3):
                ph = (t * 1.6 - i * 0.18) % 1.0
                c.drawCircle(x + w - 34 - 112 + 32 + i * 24, ry + 33 - 5 * math.sin(math.pi * clamp(ph * 2)), 6, paint(WHITE, 0.9))
    if t >= REPLY[0]:
        full = DM_OUT[0] + "\n" + DM_OUT[1]
        shown = typed(full, t, REPLY[0], REPLY[1]).split("\n")
        bw = max(text_w(s, 30, 400) for s in DM_OUT) + 56
        bh = 66 + (len(shown) - 1) * 42
        bx = x + w - 34 - bw
        c.drawRRect(rrect(bx, ry, bw, bh, 30), paint((55, 151, 240)))
        for i, s in enumerate(shown):
            text(c, s, bx + 28, ry + 43 + i * 42, 30, WHITE, 1, 400)
        ka = pop(t, REPLY[0])
        icon(c, "bot", bx + 18, ry - 20, 24, BLUE, ka)
        text(c, "AI agent", bx + 36, ry - 12, 20, BLUE, ka, 600)
    c.drawRRect(rrect(x + 30, y + h - 96, w - 60, 62, 31), stroke(WHITE, 1.4, 0.16))
    text(c, "Xabar yozing…", x + 62, y + h - 56, 24, WHITE, 0.35, 400)
    ax, ay = 1440, 320                                                       # the agent
    k = pop(t, AGENT)
    if k > 0:
        dotted(c, curve_path((ax - 104, ay), (x + w + 14, ry + 40)), ease_out(prog(t, AG_LINE, 0.4)), t, flow=prog(t, AG_DOTS, 0.3))
        with FX(c, k, ax, ay, bounds=B(ax, ay, 180, m=120)):
            dark_tile(c, "bot", ax, ay, 180, label="AI agent", lit=prog(t, AG_DOTS, 0.3))
    k = pop(t, PRICE)                                                        # "toʻliq tekinga"
    if k > 0:
        px, py, pw, ph_ = 1210, 590, 460, 340
        with FX(c, k, px + pw / 2, py + ph_ / 2, s0=0.88, rise=30, bounds=skia.Rect.MakeXYWH(px - 80, py - 80, pw + 160, ph_ + 190)):
            window(c, px, py, pw, ph_, 30, fill=GLASS)
            for i, n in enumerate(("chatplace", "manychat")):
                draw_image(c, n, px + 38 + i * 78, py + 40, 62, 62, 0.9, grey=1.0)
            text(c, "oylik toʻlov", px + 206, py + 82, 27, WHITE, SEC, 400)
            draw_on(c, line_path((px + 28, py + 73), (px + pw - 108, py + 69)), stroke(RED, 4.5), ease_out(prog(t, STRIKE, 10 * FR)))
            kz = pop(t, ZERO, 9 * FR)
            if kz > 0:
                with FX(c, kz, px + 130, py + 220, s0=0.7, blur=10, bounds=skia.Rect.MakeXYWH(px, py + 110, pw, 240)):
                    text(c, "$0", px + 36, py + 268, 150, BLUE, 1, 700)
                    text(c, "toʻliq tekin", px + 236, py + 262, 30, WHITE, 0.85, 400)


# ================================================================ face: like and subscribe
YT_INK, YT_GREY, YT_CHIP = (15, 15, 15), (96, 96, 96), (242, 242, 242)
YT_LIKES = 20                   # the count in creatives/yt-subs-section.png; it goes to 21 on the click


def fo_like_sub(c, t):
    """YouTube's own row under a video (light theme, the layout of creatives/yt-subs-section.png): picture, name, subscribers,
    Subscribe, like | dislike. The cursor clicks like on "layk" and Subscribe on "obuna"."""
    kin, kout = ease_soft(prog(t, ROW_IN, 0.55)), smooth(prog(t, ROW_OUT, 12 * FR))
    a = kin * (1 - kout)
    if a <= 0:
        return
    w, h = 1010, 100
    x, y = VW / 2 - w / 2, 650
    liked, subbed = smooth(prog(t, T_LIKE, 0.14)), smooth(prog(t, T_SUB, 0.16))
    sx, sw_ = x + 436, 240                       # Subscribe pill
    lx, lw_ = x + w - 276, 252                   # like | dislike pill
    like_pt, sub_pt = (lx + 46, y + 54), (sx + sw_ / 2, y + 54)
    with FX(c, kin, VW / 2, y + h / 2, s0=0.95, rise=36, blur=8, a=a, blur_abs=8 * kout, dy=-14 * kout, bounds=skia.Rect.MakeXYWH(x - 90, y - 110, w + 180, h + 240)):
        soft_shadow(c, x, y, w, h, h / 2, 0.45, 26, 14)
        c.drawRRect(rrect(x, y, w, h, h / 2), paint(WHITE))
        avatar(c, x + 56, y + h / 2, 34)
        text(c, "Xondamir Xolmurodov", x + 104, y + 46, 27, YT_INK, 1, 600)
        text(c, "6,99 ming obunachi", x + 104, y + 74, 19, YT_GREY, 1, 400)
        pk = 1 - 0.05 * press_k(t, T_SUB)
        c.save()
        c.translate(sub_pt[0], y + 50); c.scale(pk, pk); c.translate(-sub_pt[0], -(y + 50))
        c.drawRRect(rrect(sx, y + 22, sw_, 56, 28), paint(mix(YT_INK, YT_CHIP, subbed)))
        if subbed < 0.5:
            ctext(c, "Obuna boʻlish", sx + sw_ / 2, y + 58, 23, WHITE, 1 - subbed * 2, 600)
        else:
            icon(c, "bell", sx + 34, y + 50, 24, YT_INK, subbed * 2 - 1, 2.0)
            text(c, "Obuna boʻlingan", sx + 56, y + 58, 21, YT_INK, subbed * 2 - 1, 500)
        c.restore()
        pk = 1 - 0.05 * press_k(t, T_LIKE)
        c.save()
        c.translate(lx + lw_ / 2, y + 50); c.scale(pk, pk); c.translate(-(lx + lw_ / 2), -(y + 50))
        c.drawRRect(rrect(lx, y + 22, lw_, 56, 28), paint(YT_CHIP))
        icon(c, "thumbs-up", lx + 46, y + 49, 30, YT_INK, 1 - liked, 2.0)
        icon(c, "thumbs-up-filled", lx + 46, y + 49, 30, YT_INK, liked, 2.0)
        text(c, str(YT_LIKES + (1 if liked > 0.5 else 0)), lx + 76, y + 58, 23, YT_INK, 1, 500)
        c.drawLine(lx + 152, y + 34, lx + 152, y + 66, stroke((200, 200, 200), 1.6))
        icon(c, "thumbs-down", lx + 200, y + 52, 30, YT_INK, 1, 2.0)
        c.restore()
    pts = [(ROW_IN + 0.15, (1500, 990)), (T_LIKE - 0.04, like_pt), (T_LIKE + 0.14, like_pt), (T_SUB - 0.04, sub_pt), (T_SUB + 0.22, sub_pt),
           (ROW_OUT + 0.1, (sub_pt[0] + 70, sub_pt[1] + 120))]
    cx_, cy_ = track(t, pts)
    click_ring(c, like_pt[0], like_pt[1], t, T_LIKE, YT_INK)
    click_ring(c, sub_pt[0], sub_pt[1], t, T_SUB, YT_INK)
    cursor(c, cx_, cy_, 2.4, a * smooth(prog(t, ROW_IN + 0.15, 0.25)), max(press_k(t, T_LIKE), press_k(t, T_SUB)))


def fo_meta_lock(c, t):
    """a little on his face while he says the permission is hard: the Meta tile with its lock, right of the head"""
    kin, kout = pop(t, LOCK_IN), smooth(prog(t, LOCK_OUT, 12 * FR))
    if kin <= 0 or kout >= 1:
        return
    cx, cy = 1560, 300
    with FX(c, kin, cx, cy, a=kin * (1 - kout), blur_abs=8 * kout, dy=-14 * kout, bounds=B(cx, cy, 190, m=130)):
        tile(c, "meta", cx, cy, 180)
        shadow_label(c, "Meta", cx, cy + 136, 30, 1.0)
        kl = pop(t, LOCK_IN + 0.35)
        if kl > 0:
            lx, ly = cx + 70, cy + 70
            with FX(c, kl, lx, ly, s0=0.5, blur=4, bounds=B(lx, ly, 70, m=30)):
                c.drawCircle(lx, ly, 36, paint(WHITE))
                c.drawCircle(lx, ly, 31, paint(RED))
                icon(c, "lock", lx, ly, 33, WHITE, 1, 2.2)


def track(t, pts):
    """the cursor's position: eased moves between (time, point) keys"""
    if t <= pts[0][0]:
        return pts[0][1]
    for (t0, p0), (t1, p1) in zip(pts, pts[1:]):
        if t < t1:
            k = ease_io((t - t0) / (t1 - t0))
            return lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k)
    return pts[-1][1]


# ================================================================ P4: the previous video, then many people
_GRID = [(i, j) for j in range(3) for i in range(5)]
_ORDER = [7, 2, 11, 5, 13, 0, 9, 3, 14, 6, 1, 12, 8, 4, 10]


def p4(c, t):
    m = move(t, CARD_SLIDE, 0.85)
    tw_ = lerp(900, 700, m)
    th_ = tw_ * 9 / 16
    cx, cy = lerp(960, 510, m), lerp(450, 470, m)
    x, y = cx - tw_ / 2, cy - th_ / 2
    k = ease_out(prog(t, CARD_IN, 0.4))
    with FX(c, k, cx, cy, s0=0.9, blur=12, rise=40, bounds=skia.Rect.MakeXYWH(x - 60, y - 60, tw_ + 120, th_ + 240)):
        card_frame(c, x, y, tw_, th_, 22)
        draw_image(c, "thumb", x, y, tw_, th_, r=22)
        wk = ease_io(prog(t, WATCH, 0.9))                                    # "koʻrib"
        if wk > 0:
            c.save()
            c.clipRRect(rrect(x, y, tw_, th_, 22), True)
            c.drawRect(skia.Rect.MakeXYWH(x, y + th_ - 9, tw_, 9), paint(WHITE, 0.3))
            c.drawRect(skia.Rect.MakeXYWH(x, y + th_ - 9, tw_ * wk, 9), paint((255, 0, 0)))
            c.restore()
        dk = ease_out(prog(t, T_DUR, 0.3))                                   # "20 minutlik": the real length
        ds = lerp(1.0, 1.45, dk)
        dw, dh = 92 * ds, 42 * ds
        dx, dy = x + tw_ - 18 - dw, y + th_ - 24 - dh
        c.drawRRect(rrect(dx, dy, dw, dh, 9 * ds), paint(BLACK, 0.82))
        if dk > 0:
            c.drawRRect(rrect(dx - 4, dy - 4, dw + 8, dh + 8, 9 * ds + 4), stroke(BLUE, 3, dk))
        ctext(c, VIDEO_LEN, dx + dw / 2, dy + dh * 0.72, 26 * ds, mix(WHITE, BLUE, dk), 1, 600)
        ts = lerp(34, 28, m)
        text(c, VIDEO_TITLE, x + 4, y + th_ + 26 + ts, ts, WHITE, 1, 600)
        avatar(c, x + 26, y + th_ + 58 + ts + 26, 22)
        text(c, "Xondamir Xolmurodov", x + 62, y + th_ + 58 + ts + 34, 22, WHITE, SEC, 400)
    rx = 1400
    many = smooth(prog(t, MANY - 0.2, 0.55))
    k = pop(t, P4_CLAUDE)
    if k > 0:
        with FX(c, k, rx, 290, bounds=B(rx, 290, 150, m=110)):
            tile(c, "claude", rx, 290, 150, label="Claude")
    lk = ease_out(prog(t, P4_LINK, 0.4))
    dotted(c, line_path((rx, 420), (rx, lerp(606, 496, many))), lk, t, flow=prog(t, P4_LINK + 0.3, 0.3))
    k = pop(t, P4_TG)                                                         # his own Telegram profile
    if k > 0 and many < 1:
        pw, ph_, py = 560, 160, 700
        with FX(c, k, rx, py, a=k * (1 - many), blur_abs=10 * many, s0=0.86, rise=24, bounds=B(rx, py, pw, ph_)):
            window(c, rx - pw / 2, py - ph_ / 2, pw, ph_, 28)
            avatar(c, rx - pw / 2 + 80, py, 48)
            text(c, "Xondamir Xolmurodov", rx - pw / 2 + 148, py - 4, 29, WHITE, 1, 600)
            text(c, "shaxsiy profil", rx - pw / 2 + 148, py + 32, 23, WHITE, SEC * prog(t, P4_PROF, 0.15), 400)
            draw_image(c, "telegram", rx + pw / 2 - 86, py - 26, 52, 52)
            lit = prog(t, P4_LINK + 0.35, 0.3)
            if lit > 0:
                c.drawRRect(rrect(rx - pw / 2 - 5, py - ph_ / 2 - 5, pw + 10, ph_ + 10, 33), stroke(BLUE, 3, lit))
    if t >= MANY - 0.05:                                                      # "koʻpchilik": one profile becomes many
        for n, (i, j) in enumerate(_GRID):
            o = _ORDER.index(n)
            gx, gy = 1130 + i * 135, 570 + j * 138
            k = pop(t, MANY + o * 0.075)
            if k <= 0:
                continue
            with FX(c, k, gx, gy, s0=0.6, blur=5, bounds=B(gx, gy, 96, m=40)):
                avatar(c, gx, gy, 44, "me" if n == 7 else "user", tone=n)
                u = prog(t, USING + o * 0.045, 0.2)
                if u > 0:
                    c.drawCircle(gx, gy, 49, stroke(BLUE, 3, u))
                mini_tile(c, "telegram", gx + 32, gy + 32, 32, pop(t, TG_BADGE + o * 0.05))
                mini_tile(c, "claude", gx + 32, gy - 32, 32, pop(t, CL_BADGE + o * 0.05))


# ================================================================ P5a: Meta's permission stands in the way
def p5a(c, t):
    y, x1, x2, x3 = 450, 420, 960, 1500
    k = pop(t, A_IG)
    if k > 0:
        with FX(c, k, x1, y, bounds=B(x1, y, 180, m=120)):
            tile(c, "instagram", x1, y, 180, label="Instagram")
    k = pop(t, A_AI)
    if k > 0:
        with FX(c, k, x3, y, bounds=B(x3, y, 180, m=120)):
            dark_tile(c, "sparkles", x3, y, 180, label="Sunʼiy intellekt")
    dotted(c, line_path((x1 + 112, y), (x2 - 122, y)), ease_out(prog(t, A_LINE, 0.5)), t, flow=prog(t, A_LINE + 0.2, 0.3) * (1 - prog(t, A_LOCK, 0.3)))
    dotted(c, line_path((x2 + 122, y), (x3 - 112, y)), 1.0, t, a=0.2 * prog(t, A_META + 0.1, 0.3))
    k = pop(t, A_META)
    if k > 0:
        with FX(c, k, x2, y, bounds=B(x2, y, 190, m=120)):
            tile(c, "meta", x2, y, 190, label="Meta")
    k = pop(t, A_LOCK)
    if k > 0:
        lx, ly = x2 + 74, y + 74
        with FX(c, k, lx, ly, s0=0.4, blur=4, bounds=B(lx, ly, 70, m=30)):
            c.drawCircle(lx, ly, 37, paint((14, 15, 20)))
            c.drawCircle(lx, ly, 32, paint(RED))
            icon(c, "lock", lx, ly, 34, WHITE, 1, 2.2)
    ak = prog(t, A_NOTE, 0.32)
    arrow(c, (1196, 770), (x2 + 96, y + 120), 0.22, ak, w=3.4)
    hand(c, "ruxsat kerak", 1210, 800, 78, prog(t, A_NOTE + 0.28, 0.5))


# ================================================================ the Meta checklist (P5b and the work view of P6)
def checklist(c, x, y, w, ticks, a=1.0, rh=88, lit_all=0.0, press=None, size=28, buttons=1.0):
    """ticks: per row 0..1 (and its colour); press: (row, 0..1) for a button being clicked. Returns the button centres"""
    h = 92 + len(STEPS) * rh + 20
    window(c, x, y, w, h, 28, a)
    draw_image(c, "meta", x + 30, y + 24, 46, 46, a)
    text(c, "Meta", x + 92, y + 58, 28, WHITE, a, 600)
    text(c, "·  ruxsat olish", x + 92 + text_w("Meta", 28, 600) + 12, y + 58, 26, WHITE, SEC * a, 400)
    c.drawLine(x, y + 92, x + w, y + 92, stroke(WHITE, 1.2, 0.09 * a))
    pts = []
    for i, s in enumerate(STEPS):
        ry = y + 92 + 10 + i * rh + rh / 2
        k, rgb = ticks[i]
        checkbox(c, x + 54, ry, 17, k, rgb, a)
        text(c, s, x + 96, ry + size * 0.36, size, WHITE, a * lerp(1.0, 0.6, k), 400)
        bx, bw, bh = x + w - 158, 128, 46
        pr = press[1] if press and press[0] == i else 0.0
        if buttons > 0.003:
            c.save()
            c.translate(bx + bw / 2, ry); c.scale(1 - 0.07 * pr, 1 - 0.07 * pr); c.translate(-(bx + bw / 2), -ry)
            c.drawRRect(rrect(bx, ry - bh / 2, bw, bh, bh / 2), paint(mix((46, 47, 54), BLUE_BTN, pr), a * buttons * lerp(1.0, 0.45, k)))
            ctext(c, "Keyingi", bx + bw / 2, ry + 7, 20, WHITE, a * buttons * lerp(0.9, 0.4, k), 500)
            c.restore()
        pts.append((bx + bw / 2, ry))
    if lit_all > 0.003:
        c.drawRRect(rrect(x - 6, y - 6, w + 12, h + 12, 34), stroke(BLUE, 3.2, lit_all * a))
    return pts


def p5b(c, t):
    x, y, w = lerp(580, 850, move(t, ALL + 0.3, 0.9)), 132, 760      # centred until the machines arrive on its left
    rh = 88
    btn = [(x + w - 158 + 64, y + 92 + 10 + i * rh + rh / 2) for i in range(len(STEPS))]
    undo = prog(t, GIVE_UP + 0.15, 0.4)
    ticks = []
    for i in range(len(STEPS)):
        ku = prog(t, USER_CLICKS[i] + 0.03, 0.2) * (1 - undo) if i < len(USER_CLICKS) else 0.0
        km = prog(t, AUTO[i], 0.2) if i < len(AUTO) else 0.0
        ticks.append((max(ku, km), BLUE if km > 0 else WHITE))
    press = None
    for i, tc in enumerate(USER_CLICKS):
        if press_k(t, tc) > 0:
            press = (i, press_k(t, tc))
    checklist(c, x, y, w, ticks, lit_all=prog(t, ALL, 0.25), press=press)
    # his own cursor: row by row, faster, then it gives up
    if t < GIVE_UP + 0.9:
        keys_ = [(P5B[0] + 0.45, (1500, 1010))]
        for i, tc in enumerate(USER_CLICKS):
            keys_ += [(tc - 0.03, btn[i]), (tc + 0.12, btn[i])]
        px, py = track(t, keys_)
        for i, tc in enumerate(USER_CLICKS):
            click_ring(c, btn[i][0], btn[i][1], t, tc)
        g = prog(t, GIVE_UP, 8 * FR)
        tt = t - (GIVE_UP + 0.22)
        if tt <= 0:
            cursor(c, px, py, 2.6, prog(t, P5B[0] + 0.5, 0.15), max(press_k(t, tc) for tc in USER_CLICKS), grey=g)
        else:
            a = 1 - prog(tt, 0.12, 0.4)
            c.save()
            c.translate(px + 40 * tt, py + 1300 * tt * tt)
            c.rotate(160 * tt)
            cursor(c, 0, 0, 2.6, a, grey=1.0)
            c.restore()
            for i in range(7):
                rx, rd, rr = sam._SHARDS[i]
                c.drawRect(skia.Rect.MakeXYWH(px + 10 + rx * 150 * tt, py + 20 + (900 + 700 * rd) * tt * tt - 80 * rd * tt, 7, 7), paint((120, 120, 126), a))
    # the machines and the function they use
    gx, gy1, gy2, rcx, rcy = 290, 330, 660, 590, 512
    for name, label, t0, gy in (("chatgpt", "ChatGPT", B_GPT, gy1), ("claude", "Claude", B_CLAUDE, gy2)):
        k = pop(t, t0)
        if k > 0:
            dotted(c, curve_path((gx + 92, gy), (rcx - 150, rcy)), ease_out(prog(t, B_RC + 0.05, 0.4)), t, flow=prog(t, B_RC + 0.4, 0.3))
            with FX(c, k, gx, gy, bounds=B(gx, gy, 150, m=110)):
                tile(c, name, gx, gy, 150, label=label)
    k = pop(t, B_RC)
    if k > 0:
        dotted(c, line_path((rcx + 150, rcy), (x - 12, rcy)), ease_out(prog(t, B_RC + 0.35, 0.35)), t, flow=prog(t, B_RC + 0.6, 0.3))
        with FX(c, k, rcx, rcy, bounds=B(rcx, rcy, 300, 70)):
            pill(c, rcx, rcy, "Remote control", 27, BLUE, (20, 34, 48), 1, 600, pad=26, h=64, border=BLUE, icon_name="monitor")
    if t >= AUTO[0] - 0.5:
        keys_ = [(AUTO[0] - 0.5, (rcx + 120, rcy + 10))]
        for i, tc in enumerate(AUTO):
            cb = (x + 54, y + 92 + 10 + i * rh + rh / 2)
            keys_ += [(tc - 0.02, cb), (tc + 0.1, cb)]
        px, py = track(t, keys_)
        cursor(c, px + 6, py + 6, 2.4, prog(t, AUTO[0] - 0.5, 0.15), max(press_k(t, tc) for tc in AUTO), tag="Claude")


# ================================================================ P6: remote control
def rc_row(c, cx, cy, on=0.0, a=1.0, w=470, h=88):
    """the real control, rebuilt: [monitor] Remote Control [switch]"""
    x, y = cx - w / 2, cy - h / 2
    window(c, x, y, w, h, 24, a, fill=(33, 33, 35))
    icon(c, "monitor", x + 46, cy, 34, WHITE, 0.9 * a, 1.6)
    text(c, "Remote Control", x + 84, cy + 10, 29, WHITE, a, 400)
    toggle(c, x + w - 96, cy - 18, 66, 36, on, a)
    return x + w - 96 + 33, cy


def draw_computer(c, cx, cy, t, a=1.0, lit=0.0):
    w, h = 400, 250
    x, y = cx - w / 2, cy - h / 2 - 20
    c.drawRRect(rrect(cx - 60, y + h, 120, 16, 4), paint((60, 61, 68), a))
    c.drawRect(skia.Rect.MakeXYWH(cx - 14, y + h - 4, 28, 26), paint((46, 47, 54), a))
    window(c, x, y, w, h, 18, a, fill=(16, 17, 22))
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeLinear([skia.Point(x, y), skia.Point(x + w, y + h)], [col((26, 44, 70), a), col((14, 20, 34), a)]))
    c.drawRRect(rrect(x + 10, y + 10, w - 20, h - 20, 10), g)
    mk = ease_io(prog(t, C_CTRL[0], 0.45))                                   # the machine drags a window across the desktop
    wx = lerp(x + 40, x + 170, mk)
    c.drawRRect(rrect(wx, y + 46, 180, 120, 10), paint((34, 35, 42), a))
    c.drawRRect(rrect(wx, y + 46, 180, 120, 10), stroke(BLUE if mk > 0 else WHITE, 1.4, (0.9 if mk > 0 else 0.2) * a))
    for i in range(3):
        c.drawCircle(wx + 16 + i * 14, y + 60, 4, paint(WHITE, 0.3 * a))
        skel(c, wx + 16, y + 84 + i * 22, 150 - i * 34, 8, a)
    for i in range(5):
        c.drawRRect(rrect(cx - 78 + i * 33, y + h - 44, 24, 24, 7), paint(WHITE, 0.18 * a))
    if lit > 0.003:
        c.drawRRect(rrect(x - 6, y - 6, w + 12, h + 12, 23), stroke(BLUE, 3, lit * a))


def draw_browser(c, cx, cy, t, a=1.0, lit=0.0, w=420, h=270):
    x, y = cx - w / 2, cy - h / 2
    window(c, x, y, w, h, 18, a)
    for i in range(3):
        c.drawCircle(x + 24 + i * 18, y + 24, 5.5, paint(WHITE, 0.28 * a))
    c.drawRRect(rrect(x + 92, y + 8, 130, 34, 10), paint(WHITE, 0.1 * a))
    skel(c, x + 108, y + 21, 80, 8, a, k=0.3)
    c.drawRRect(rrect(x + 18, y + 54, w - 36, 40, 20), paint(BLACK, 0.35 * a))
    icon(c, "globe", x + 42, y + 74, 20, WHITE, 0.6 * a)
    url = typed("instagram.com", t, C_CTRL[1] + 0.02, C_CTRL[1] + 0.32)
    if url:
        text(c, url, x + 62, y + 81, 20, WHITE, 0.9 * a, 400)
    else:
        skel(c, x + 62, y + 70, 120, 8, a)
    for i, ww in enumerate((0.8, 0.55, 0.7)):
        skel(c, x + 28, y + 122 + i * 30, (w - 56) * ww, 12, a)
    c.drawRRect(rrect(x + 28, y + 212, 120, 36, 10), paint(WHITE, 0.12 * a))
    if lit > 0.003:
        c.drawRRect(rrect(x - 6, y - 6, w + 12, h + 12, 23), stroke(BLUE, 3, lit * a))


APPS = [("telegram", -70, -70), ("instagram", 70, -70), ("notion", -70, 70), ("youtube", 70, 70)]


def p6_overview(c, t):
    ax, ay, oy = 960, 392, 790
    pcx, brx, apx = 410, 960, 1520
    ck = [prog(t, tc, 0.2) * (1 - prog(t, tc + 0.5, 0.3)) for tc in C_CTRL]
    k = pop(t, C_AI)
    dotted(c, line_path((960, 232), (960, ay - 84)), ease_out(prog(t, C_AI + 0.1, 0.3)), t, flow=prog(t, C_AI + 0.3, 0.3))
    for tx, t0 in ((pcx, C_PC), (brx, C_BR), (apx, C_APPS[0])):
        dotted(c, curve_path((ax, ay + 82), (tx, oy - 172), vertical=True), ease_out(prog(t, t0 - 0.05, 0.4)), t, flow=prog(t, t0 + 0.3, 0.3))
    if k > 0:
        with FX(c, k, ax, ay, bounds=B(ax, ay, 150, m=80)):
            tile(c, "claude", ax, ay, 150)
    k = pop(t, C_PC)
    if k > 0:
        with FX(c, k, pcx, oy, s0=0.86, rise=24, bounds=B(pcx, oy, 420, 320)):
            draw_computer(c, pcx, oy, t, lit=ck[0])
    k = pop(t, C_BR)
    if k > 0:
        with FX(c, k, brx, oy, s0=0.86, rise=24, bounds=B(brx, oy, 440, 290)):
            draw_browser(c, brx, oy, t, lit=ck[1])
    for (name, dx, dy), t0 in zip(APPS, C_APPS):
        k = pop(t, t0)
        if k > 0:
            cx, cy = apx + dx, oy + dy - 8
            with FX(c, k, cx, cy, bounds=B(cx, cy, 116, m=50)):
                pr = press_k(t, C_CTRL[2]) if name == "telegram" else 0
                tile(c, name, cx, cy, 116 * (1 - 0.06 * pr), lit=ck[2] if name == "telegram" else 0)
    if t >= C_CTRL[0] - 0.4:                                                  # "boshqara oladi"
        tg = (apx - 70, oy - 78)
        pts = [(C_CTRL[0] - 0.4, (ax + 40, ay + 50)), (C_CTRL[0] - 0.02, (pcx - 60, oy - 40)), (C_CTRL[0] + 0.42, (pcx + 70, oy - 40)),
               (C_CTRL[1] - 0.02, (brx - 80, oy - 60)), (C_CTRL[1] + 0.2, (brx - 80, oy - 60)), (C_CTRL[2] - 0.02, tg), (C_CTRL[2] + 0.3, tg)]
        px, py = track(t, pts)
        for tc, p in zip(C_CTRL, ((pcx - 60, oy - 40), (brx - 80, oy - 60), tg)):
            click_ring(c, p[0], p[1], t, tc, BLUE)
        cursor(c, px, py, 2.4, prog(t, C_CTRL[0] - 0.4, 0.15), max(press_k(t, tc) for tc in C_CTRL), tag="Claude")


def meta_page(c, x, y, w, h, t):
    """the browser's page while the machine works: first Meta's sign-up, then linking Instagram"""
    sw = smooth(prog(t, W_CREATE + 0.1, 0.45))
    cx = x + w / 2
    if sw < 1:
        with FX(c, 1.0, a=1 - sw, blur_abs=10 * sw, dy=-30 * sw, bounds=skia.Rect.MakeXYWH(x, y, w, h)):
            draw_image(c, "meta_logo", cx - 50, y + 46, 100)
            ctext(c, "Akkaunt yaratish", cx, y + 170, 36, WHITE, 1, 600)
            fk = prog(t, W_FILL[0], W_FILL[1] - W_FILL[0])
            for i in range(2):
                fy = y + 214 + i * 86
                c.drawRRect(rrect(cx - 230, fy, 460, 62, 14), paint(BLACK, 0.3))
                c.drawRRect(rrect(cx - 230, fy, 460, 62, 14), stroke(WHITE, 1.3, 0.18))
                n = int(round(clamp(fk * 2 - i) * (14 - i * 3)))
                for j in range(n):
                    c.drawCircle(cx - 204 + j * 22, fy + 31, 5.5, paint(WHITE, 0.85))
            pr = press_k(t, W_CREATE)
            c.drawRRect(rrect(cx - 230 + 6 * pr, y + 400 + 2 * pr, 460 - 12 * pr, 66 - 4 * pr, 33), paint(BLUE_BTN))
            ctext(c, "Yaratish", cx, y + 443, 26, (8, 20, 34), 1, 600)
    if sw > 0:
        with FX(c, sw, a=sw, blur=10, rise=40, s0=1.0, bounds=skia.Rect.MakeXYWH(x, y, w, h)):
            lk = prog(t, W_LINK + 0.1, 0.3)
            tile(c, "instagram", cx - 150, y + 150, 120, lit=lk)
            tile(c, "meta", cx + 150, y + 150, 120, lit=lk)
            dotted(c, line_path((cx - 78, y + 150), (cx + 78, y + 150)), 1.0, t, flow=lk)
            ctext(c, "Instagram akkauntni ulash", cx, y + 300, 34, WHITE, 1, 600)
            pr = press_k(t, W_LINK)
            c.drawRRect(rrect(cx - 230 + 6 * pr, y + 356 + 2 * pr, 460 - 12 * pr, 66 - 4 * pr, 33), paint(mix(BLUE_BTN, (70, 72, 80), lk)))
            ctext(c, "Ulash" if lk < 0.5 else "Ulandi", cx, y + 399, 26, mix((8, 20, 34), WHITE, lk), 1, 600)


def p6_work(c, t):
    k = ease_out(prog(t, WORK + 3 * FR, 13 * FR))
    soft(c, p6_work_body, t, clamp(k * 1.5), 16 * (1 - k), s=lerp(1.04, 1.0, k))


def p6_work_body(c, t):
    """the machine working alone: the checklist ticks itself while its cursor acts in the browser"""
    if True:
        lx, ly, lw_ = 220, 190, 650
        ticks = [(prog(t, tc, 0.2), BLUE) for tc in W_TICKS] + [(prog(t, W_TICK4, 0.2), BLUE)] + [(0.0, BLUE)] * 3
        checklist(c, lx, ly, lw_, ticks, rh=82, size=27, buttons=0.0)
        bx, by, bw, bh = 950, 190, 750, 686
        window(c, bx, by, bw, bh, 24)
        for i in range(3):
            c.drawCircle(bx + 28 + i * 20, by + 30, 6, paint(WHITE, 0.28))
        c.drawRRect(rrect(bx + 110, by + 12, bw - 140, 38, 19), paint(BLACK, 0.35))
        icon(c, "lock", bx + 134, by + 31, 17, WHITE, 0.55)
        text(c, "meta.com", bx + 152, by + 38, 20, WHITE, 0.8, 400)
        c.drawLine(bx, by + 62, bx + bw, by + 62, stroke(WHITE, 1.2, 0.09))
        meta_page(c, bx, by + 62, bw, bh - 62, t)
        pill(c, 960, 110, "Remote Control  ·  yoqilgan", 24, WHITE, (20, 34, 48), 1, 500, pad=26, h=56, border=BLUE, icon_name="monitor", icon_rgb=BLUE)
        cx = bx + bw / 2
        f1, f2, b1, b2 = (cx - 120, by + 62 + 246), (cx - 120, by + 62 + 332), (cx + 60, by + 62 + 436), (cx + 60, by + 62 + 392)
        pts = [(WORK + 0.5, (cx + 250, by + 600)), (W_FILL[0] - 0.05, f1), ((W_FILL[0] + W_FILL[1]) / 2, f1), ((W_FILL[0] + W_FILL[1]) / 2 + 0.2, f2),
               (W_FILL[1] + 0.1, f2), (W_CREATE - 0.03, b1), (W_CREATE + 0.25, b1), (W_LINK - 0.03, b2), (W_LINK + 0.6, b2)]
        px, py = track(t, pts)
        click_ring(c, b1[0], b1[1], t, W_CREATE, BLUE)
        click_ring(c, b2[0], b2[1], t, W_LINK, BLUE)
        cursor(c, px, py, 2.5, prog(t, WORK + 0.5, 0.2), max(press_k(t, W_CREATE), press_k(t, W_LINK)), tag="Claude")


def p6(c, t):
    if t >= WORK:
        p6_work(c, t)
        return
    m = move(t, MACRO, 0.9)
    soft(c, p6_overview, t, lerp(1.0, 0.3, m), 12 * m, s=lerp(1.0, 0.94, m))
    on = ease_io(prog(t, ON, 0.16))
    big = max(m, 1 - move(t, C_AI - 0.8, 0.85))            # the switch opens the page big, steps up for the overview, comes back for the click
    s = lerp(1.0, 2.3, big)
    cy = lerp(180, 520, big)
    c.save()
    c.translate(960, cy); c.scale(s, s); c.translate(-960, -cy)
    tx, ty = rc_row(c, 960, cy, on)
    c.restore()
    sx, sy = 960 + (tx - 960) * s, cy + (ty - cy) * s
    if t >= MACRO + 0.5:
        pts = [(MACRO + 0.5, (1500, 980)), (ON - 0.05, (sx, sy + 6)), (ON + 0.3, (sx, sy + 6))]
        px, py = track(t, pts)
        click_ring(c, sx, sy, t, ON)
        cursor(c, px, py, 3.2, prog(t, MACRO + 0.5, 0.15), press_k(t, ON))


PAGES += [(P1[0], P1[1], p1, False), (P2[0], P2[1], p2, False), (P3[0], P3[1], p3, False), (P4[0], P4[1], p4, True),
          (P5A[0], P5A[1], p5a, False), (P5B[0], P5B[1], p5b, False), (P6[0], P6[1], p6, False)]


# ================================================================ the frame
def face_overlays(c, t):
    for cap in CAPS:
        cap.draw(c, t)
    if FO1[0] <= t < FO1[1] + 1.0:
        fo_platforms(c, t)
    fo_like_sub(c, t)
    fo_meta_lock(c, t)


def face_dim(t):
    d = 0.0
    for a, b in PUNCH:
        if a <= t < b:
            d = 0.2
    d = max(d, 0.3 * smooth(prog(t, FO1[0], 0.5)) * (1 - smooth(prog(t, FO1[1] - 0.2, 0.5))))
    d = max(d, 0.14 * smooth(prog(t, ROW_IN, 0.5)) * (1 - smooth(prog(t, ROW_OUT, 0.5))))
    d = max(d, 0.22 * smooth(prog(t, LOCK_IN - 0.1, 0.5)) * (1 - smooth(prog(t, LOCK_OUT, 0.5))))
    return d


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
    np_lower_dim(out, max(cap.alpha(t) for cap in CAPS))


def flash_alpha(t):
    if t < FLASH:
        return 0.0
    up, hold, down = 13 * FR, 5 * FR, 13 * FR
    if t < FLASH + up:
        return ease_in(prog(t, FLASH, up)) ** 0.6
    if t < FLASH + up + hold:
        return 1.0
    return 1 - ease_out(prog(t, FLASH + up + hold, down))


def compose(frame, t, out):
    """the frame's full-size layers into out; returns what Skia then draws on top: (fn, alpha, blur, dy) or None, face overlays?, flash"""
    for a, b, fn, from_black in PAGES:
        if a - T_PRE <= t < b + T_BACK:
            if t < a:                                           # the face blurs, darkens and drifts up
                pre = 0.0 if from_black else smooth(prog(t, a - T_PRE, T_PRE))
                base_face(out, frame, t, FACE_BLUR * pre, FACE_DIM * pre, FACE_DRIFT * pre)
                return None, True, 0.0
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
                content = (fn, clamp(kin * 1.5) * (1 - kout), 12 * (1 - kin) + 14 * kout, 80 * (1 - kin) - 50 * ease_in(kout))
                return content, False, (flash_alpha(t) if fn is p6 else 0.0)
            ko = ease_soft(prog(t, b - T_BGOUT / 2, T_BACK))    # the page lifts away; the face comes out of blur
            base_face(out, frame, t, FACE_BLUR * (1 - ko), FACE_DIM * (1 - ko), FACE_DRIFT * (1 - ko))
            np_blend(out, page_arr(), 1 - smooth(leave))
            content = (fn, (1 - kout) * (1 - smooth(leave)), 14 * kout, -50 * ease_in(kout)) if kout < 1 else None
            return content, True, 0.0
    base_face(out, frame, t)
    return None, True, 0.0


def black_alpha(t):
    if t < DIP[0] or t >= DIP[3]:
        return 0.0
    if t < DIP[1]:
        return ease_io(prog(t, DIP[0], DIP[1] - DIP[0]))
    if t < DIP[2]:
        return 1.0
    return 1 - ease_io(prog(t, DIP[2], DIP[3] - DIP[2]))


def is_plain(t):
    """frames that pass through untouched"""
    if any(a - T_PRE - FR <= t < b + T_BACK + FR for a, b, _, _ in PAGES):
        return False
    if any(a <= t < b for a, b in PUNCH) or any(cap.t_in - 0.45 <= t < cap.t_out + 0.45 for cap in CAPS):
        return False
    if FO1[0] - 0.05 <= t < FO1[1] + 1.1 or ROW_IN - 0.05 <= t < ROW_OUT + 0.6 or LOCK_IN - 0.25 <= t < LOCK_OUT + 0.6:
        return False
    return not (DIP[0] <= t < DIP[3])


def render_frame(frame, t, out):
    """frame: H x W x 4 uint8 source; out: same-shape array written in place"""
    if is_plain(t):
        out[:] = frame
        return
    content, overlays, flash = compose(frame, t, out)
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
    if flash > 0:
        np_blend(out, 255, flash)
    np_blend(out, 0, black_alpha(t))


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
