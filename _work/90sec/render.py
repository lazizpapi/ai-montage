"""90sec v3 (sources/90sec/90sec.mp4, 90.76 s, 3840x2160 29.97 fps): "learn to write the right prompt in 90 seconds: FIKR".

v3 look (the user's notes on v2: flat colours + black type "childish", emojis wrong, motion "fast and slow, not smooth";
they asked for glassmorphism, gradients, grey type): slowly drifting gradients (a light frost for the problem and the result,
a vivid blue for the four letter pages), frosted glass panels with real backdrop blur, Inter in white / grey, Lucide line
icons instead of emoji, one warm accent for highlights, and long soft easing with continuous drift. The ideas and word
timings are v2's (render_v2.py); FIKR now first appears on the left of his face, each letter grows on its sound, then the
gradient flows in. v1 (hand-drawn) and v2 (flat B + C mix) are kept as render_v1.py / render_v2.py.

usage: render.py preview t1 t2 ...  |  render.py sheet NAME t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4 [f0 f1]
"""
import math
import os
import subprocess
import sys

import numpy as np
import skia
from PIL import Image

from glass import (ACC, BLUE, GLASS, GREEN, GREY, GREY_2, ICE, INK, PALETTES, RED, WARM, WARM_2, WHITE, clamp, col, ctext,
                   draw_gradient, draw_grain, ease_in, ease_in_out, ease_io_cubic, ease_out, fit, float_y, font, glass,
                   glass_path, glyph_path, icon, icon_tile, keys, lerp, mixc, paint, presence, prog, rrect, smooth, stroke,
                   text, text_w, typed)

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/90sec/90sec.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 3840, 2160
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 2720
END = NFRAMES / FPS
SHUTTER = 0.5

# ---------------------------------------------------------------- timeline (seconds; words from transcript.txt)
# hook, on his face
H_90 = 0.62            # "toʻqson"        the 90-second glass disc, right of the head
H_PILL = 2.62          # "toʻgʻri"        a glass pill types "toʻgʻri prompt", left of the head
H_PILL_WORDS = [("toʻgʻri", 2.70, 2.96), ("prompt", 3.00, 3.24)]
H_OK = 4.26            # "olasiz"         ✓
H_OUT = 4.30
# the problem, frost
P_IN = 141 / FPS       # jump cut 4.705: his video shrinks to a window and fades away
P_GRID = 4.95          # "Sunʼiy intellektni"   the 10 x 10 grid
P_90 = 5.56            # "toʻqson"        90 squares fill, the counter rolls
P_90_LAND = 5.88       # "foiz"
P_ODAM = 6.18          # "odam"
P_GOOGLE = 6.54        # "xuddi"          Google + its search bar
P_TYPE = (6.94, 7.24)  # "Google'ni"      "kofe post" types
P_MORPH = 7.30         # "ishlatganday"   the bar becomes an AI chat box
P_SEND = 7.86          # "ishlatadi"      sent
P_REPLY = 8.54         # "Va u sizga"     the bland reply
P_NO = 10.48           # "bermaydi"       ✗
P_WHY = 333 / FPS      # jump cut 11.11: the chat drifts out, the bottleneck drifts in
P_BOX = 11.56          # "siz bergan koʻrsatma": the small "kofe post" box, big at first
P_HEAD = 12.88         # "undan"          it settles between the two cards
P_ITEMS = [13.34, 13.72, 14.06, 14.40]   # "aniq" "nimani" "xohlayotganingizni" (+)
P_FLY = 14.92          # "toʻliq"         the details fly at the small box
P_HIT = 15.22          # "ochib"          and bounce off it
P_GOT = 15.46          # "bermasligi"     the AI gets a blurred cup and a "?"
P_BACK = 15.62         # his video comes back as a window and opens to full
FACE2 = 483 / FPS      # jump cut 16.116
# "one word", on his face
H2_PILL = 16.44        # "koʻrsatma"
H2_WORDS = [("koʻrsatma", 16.50, 16.96), ("=", 17.16, 17.22), ("prompt", 17.32, 17.56)]
H2_ONE = 18.74         # "bitta"
H2_OUT = 20.02         # "boʻladi"
H2_ONE_OUT = 20.80
# FIKR: on the left of his face first, then the gradient comes
T_PANEL = 20.50        # "Bu soʻz esa"    a glass panel rises on the left
T_LETTERS = 21.00      # "FIKR" 21.06
T_HOPS = [21.88, 22.34, 22.66, 22.96]    # "F" "I" "K" "R": each letter grows on its sound
T_OPEN = 23.40         # "Keling": the panel opens to the whole frame, the letters move to the centre
T_OPEN_END = 24.20
T_DIM = 24.26          # "oxirgi harfidan": F I K fade, a warm bar slides under R
T_DIVE = 25.04         # "boshlaymiz": the camera dives into the R
T_DIVE_END = 25.50
# R: Rol
R_TITLE = 25.72        # "R" 25.76
R_REST = (26.50, 26.70)   # "rol"
R_Q = [("Sunʼiy", 26.96, 27.22), ("intellekt", 27.22, 27.54), ("sizga", 27.54, 27.76), ("kim", 27.84, 27.98),
       ("boʻlib", 28.02, 28.22), ("javob", 28.26, 28.46), ("bersin?", 28.50, 28.84)]
R_DOCK = 27.40
R_REEL = 27.80         # "kim": the role reel
R_STOPS = [28.92, 29.58, 30.30, 32.33]   # "Doktormi" "oʻqituvchimi" "SMM" "oʻrtogʻingizmi"
R_OUT = 987 / FPS      # jump cut 32.93: his video opens back up
# tone, on his face
TONE_IN = 34.30        # "aynan"
TONE_KEYS = [(34.30, 0.14), (34.78, 0.14), (35.27, 0.88), (35.88, 0.32), (36.34, 0.66)]
TONE_OUT = 36.55
# R example: his video as a tile + the prompt box
RS_IN = 1107 / FPS     # jump cut 36.94
RS_COMP = 37.05        # "Misol"
RS_WORDS = [("Sen", 38.97, 39.21), ("tajribali", 39.29, 39.81), ("SMM", 39.93, 40.27), ("mutaxassisisan.", 40.31, 41.01)]
RS_ICON = 39.90        # "SMM": the megaphone
RS_OK = 41.25          # "yozdim"
# K: Kontekst
K_WIPE = 41.62         # "Keyingi": R drifts out, K drifts in
K_TITLE = 42.60        # "K" 42.67
K_REST = (43.07, 43.57)   # "kontekst"
K_DOCK = 43.80
K_WHO = 44.46          # "kimligingizni"
K_WHY = 45.42          # "nimaga"
K_COMP = 46.70
K_INTO = 47.12         # "yozasiz": the chips glide into the K row
K_OUT = 1427 / FPS     # jump cut 47.61
# more information, on his face
B_IN = 47.78           # "joyda"
B_CHIPS = [48.06, 48.74, 49.16]          # "koʻpincha" "koʻproq" "maʼlumot"
B_ON = 52.25           # "yaxshiroq tushunib"
B_OUT = 52.80
# K example: the pull-back
KE_IN = 1597 / FPS     # jump cut 53.29: tight on the cup
KE_COMP = 54.10
KE_MAP = 54.47         # "Toshkentda"
KE_CAFE = 55.31        # "kofexonam"
KE_STUD = 56.86        # "talabalar"
KE_WORDS = [("Toshkentda", 54.47, 54.91), ("kichik", 54.97, 55.23), ("kofexonam", 55.31, 55.85), ("bor", 55.89, 56.09),
            ("va", 56.15, 56.21), ("mijozlarim", 56.27, 56.85), ("talabalar.", 56.91, 57.43)]
KE_OK = 57.79          # "yozdim"
# I: Instruksiya
I_WIPE = 1744 / FPS    # jump cut 58.19
I_CURSOR = 59.10       # "I" 59.21: a giant text cursor blinks
I_REST = (59.53, 60.09)   # "instruksiya"
I_DOCK = 60.40
I_TASK = 61.55         # "vazifangiz"
I_OUT = 1866 / FPS     # jump cut 62.26
# write / draw / build, on his face
Q_IN = 63.47           # "nima qilib bersin?"
TOOLS = [("pencil", 64.24, (840, 560)), ("paintbrush", 64.94, (3000, 520)), ("hammer", 65.90, (3260, 1010))]
PILL_IN = 67.12        # "mana shu joyda"
TOOLS_INTO = 67.32
# I example: the pill opens into the prompt box
IE_IN = 2046 / FPS     # jump cut 68.27
IE_WORDS = [("Yangi", 69.65, 69.93), ("kofe", 69.99, 70.25), ("taʼmi", 70.29, 70.51), ("uchun", 70.57, 70.79), ("Instagram", 70.93, 71.39),
            ("post", 71.43, 71.65), ("yozib", 71.69, 71.93), ("ber.", 71.95, 72.05)]
IE_IG = 70.90
IE_OK = 72.39
# F: Format
F_WIPE = 2182 / FPS    # jump cut 72.81
F_TITLE = 73.78        # "F" 73.83
F_REST = (74.31, 74.71)   # "format"
F_MORPH = 75.05        # "AI beradigan": the F's strokes become a page layout
F_FORMS = [(75.83, "para"), (76.11, "list"), (76.47, "table"), (76.95, "post")]
F_SWITCH = 77.05       # "va qancha"
F_SHORT = 77.57        # "uzunlikda"
F_COMP = 2351 / FPS    # jump cut 78.45: the prompt box rises
F_ROW = [("Post shaklida,", 78.60, 79.10), ("5 qatordan oshmasin,", 79.15, 79.85), ("uslubi — referensdagidek.", 80.80, 81.50)]
F_REF = 79.86          # "referens"
F_ATTACH = 81.08       # "joylaysiz"
# payoff, frost
PY_IN = 2445 / FPS     # jump cut 81.58
PY_SEND = 81.85        # "intellekt": the cursor clicks send
PY_POST = 82.33        # "xohlagan"
PY_IMG = 82.71         # "natijani"
PY_LIKES = 83.21       # "chiqarib"
PY_OK = 83.55          # "beradi"
PY_OUT = 2516 / FPS    # jump cut 83.95
# "you don't need a smart model", on his face
M_IN = 86.90           # "aqlli model"
M_STRIKE = 87.83       # "emas"
M_OUT = 88.10
# the end card
E_IN = 88.27           # "balki"
E_FILL = [88.82, 88.98, 89.14, 89.30]    # the words fill in: R, K, I, F
E_SUB = [("=", 89.00, 89.06), ("toʻgʻri", 89.07, 89.35), ("koʻrsatma", 89.39, 89.83)]
E_OK = 90.28           # "kerak"

# transitions (all soft, all overlapping)
TR_OUT = 0.78          # his video shrinking away
TR_BACK = 0.52         # his video opening back up
TR_PAGE = 0.80         # one letter page drifting into the next

MOVES = [(P_IN, P_IN + TR_OUT, 10), (P_GRID, P_GRID + 0.6, 4), (P_GOOGLE, P_GOOGLE + 0.6, 4), (P_MORPH, P_MORPH + 0.55, 8),
         (P_SEND, P_SEND + 0.5, 6), (P_REPLY, P_REPLY + 0.5, 4), (P_NO, P_NO + 0.5, 4), (P_WHY, P_WHY + 0.85, 10),
         (P_BOX, P_BOX + 0.5, 4), (P_HEAD, P_HEAD + 0.6, 6), (P_FLY, P_GOT + 0.6, 8), (P_BACK, FACE2, 12),
         (H2_PILL, H2_PILL + 0.6, 4), (H2_ONE, H2_ONE + 0.6, 4), (H2_OUT, H2_ONE_OUT + 0.5, 4),
         (T_PANEL, T_PANEL + 0.6, 4), (T_LETTERS, T_LETTERS + 0.7, 4)] + [(h, h + 0.6, 4) for h in T_HOPS] + [
         (T_OPEN, T_OPEN_END, 10), (T_DIM, T_DIM + 0.6, 4), (T_DIVE, T_DIVE_END + 0.2, 12),
         (R_TITLE, R_TITLE + 0.5, 4), (R_DOCK, R_DOCK + 0.7, 8), (R_REEL, R_STOPS[-1] + 0.5, 6), (R_OUT, R_OUT + TR_BACK, 12),
         (TONE_IN, TONE_IN + 0.6, 4), (TONE_KEYS[1][0], TONE_KEYS[-1][0] + 0.4, 4), (TONE_OUT, TONE_OUT + 0.5, 4),
         (RS_IN, RS_IN + TR_OUT, 10), (RS_COMP, RS_COMP + 0.7, 6), (RS_ICON, RS_ICON + 0.5, 4), (K_WIPE, K_WIPE + TR_PAGE, 10),
         (K_TITLE, K_TITLE + 0.5, 4), (K_DOCK, K_DOCK + 0.7, 8), (K_WHO, K_WHO + 0.6, 4), (K_WHY, K_WHY + 0.6, 4),
         (K_COMP, K_INTO + 0.6, 8), (K_OUT, K_OUT + TR_BACK, 12), (B_IN, B_IN + 0.6, 4)] + [(b, b + 0.5, 4) for b in B_CHIPS] + [
         (B_ON, B_ON + 0.5, 4), (B_OUT, B_OUT + 0.5, 4), (KE_IN, KE_IN + TR_OUT, 10), (KE_COMP, KE_COMP + 0.6, 6),
         (KE_MAP, KE_MAP + 0.9, 8), (KE_CAFE, KE_CAFE + 0.6, 6), (KE_STUD, KE_STUD + 0.6, 4), (I_WIPE, I_WIPE + TR_PAGE, 10),
         (I_DOCK, I_DOCK + 0.7, 8), (I_TASK, I_TASK + 0.6, 4), (I_OUT, I_OUT + TR_BACK, 12), (Q_IN, Q_IN + 0.6, 4)] + [
         (tt, tt + 0.6, 4) for _, tt, _ in TOOLS] + [
         (PILL_IN, TOOLS_INTO + 0.7, 8), (IE_IN, IE_IN + 0.85, 12), (IE_IG, IE_IG + 0.5, 4), (F_WIPE, F_WIPE + TR_PAGE, 10),
         (F_TITLE, F_TITLE + 0.5, 4), (F_MORPH, F_MORPH + 0.7, 8)] + [(ft, ft + 0.32, 6) for ft, _ in F_FORMS] + [
         (F_SWITCH, F_SHORT + 0.4, 6), (F_COMP, F_COMP + 0.7, 10), (F_REF, F_REF + 0.6, 6), (F_ATTACH, F_ATTACH + 0.55, 8),
         (PY_IN, PY_IN + TR_PAGE, 10), (PY_SEND - 0.35, PY_POST + 0.6, 8), (PY_IMG, PY_IMG + 0.4, 4), (PY_LIKES, PY_OK + 0.5, 4),
         (PY_OUT, PY_OUT + TR_BACK, 12), (M_IN, M_IN + 0.6, 4), (M_STRIKE, M_STRIKE + 0.3, 6), (M_OUT, M_OUT + 0.4, 4),
         (E_IN, E_IN + 0.7, 12), (E_FILL[0], E_FILL[-1] + 0.5, 4), (E_OK, E_OK + 0.4, 4)]

SFX = [  # (time, kind, peak dB, pan): one small sound per key arrival
    (H_90 + 0.03, "pop", -29, 0.45), (H_OK, "ding", -30, -0.45),
    (P_IN, "swish", -31, -0.3), (P_SEND, "click", -27, 0.2), (P_NO, "thump", -28, 0.0), (P_BOX + 0.03, "pop", -30, 0.0),
    (P_BACK, "swish", -31, 0.0), (H2_ONE + 0.03, "pop", -29, 0.45),
    (T_LETTERS + 0.06, "pop", -29, -0.45)] + [(h, "tick", -31, -0.45) for h in T_HOPS] + [
    (T_OPEN, "swish", -30, -0.2), (T_DIVE + 0.1, "swish", -30, 0.3)] + [(s, "clunk", -29, 0.2) for s in R_STOPS] + [
    (TONE_IN + 0.03, "pop", -30, 0.45), (RS_IN, "swish", -31, -0.4), (RS_OK, "ding", -30, 0.3),
    (K_WIPE, "swish", -30, 0.4), (K_WHO + 0.03, "pop", -30, -0.3), (K_WHY + 0.03, "pop", -30, 0.3),
    (B_ON, "ding", -30, 0.45), (KE_CAFE + 0.03, "pop", -30, 0.2), (KE_OK, "ding", -30, 0.0),
    (I_WIPE, "swish", -30, 0.0), (I_TASK + 0.03, "pop", -30, 0.0)] + [
    (tt + 0.03, "pop", -29, -0.45 if p[0] < 1920 else 0.45) for _, tt, p in TOOLS] + [
    (IE_IN + 0.05, "swish", -30, 0.0), (IE_OK, "ding", -30, 0.3),
    (F_WIPE, "swish", -30, -0.4), (F_SHORT, "click", -29, 0.0), (F_ATTACH + 0.35, "clunk", -30, -0.2),
    (PY_SEND, "click", -27, -0.3), (PY_LIKES, "pop", -31, 0.4), (PY_OK, "ding", -29, 0.4),
    (M_STRIKE, "scratch", -31, -0.45), (E_IN, "swish", -30, 0.0), (E_OK, "ding", -29, 0.0)]

WORDS = {"R": "Rol", "K": "Kontekst", "I": "Instruksiya", "F": "Format"}
GOOGLE = [(66, 133, 244), (234, 67, 53), (251, 188, 5), (66, 133, 244), (52, 168, 83), (234, 67, 53)]
BLUE_L = (104, 156, 255)
SAMPLING = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
FULL = (0, 0, W, H)


# ---------------------------------------------------------------- small helpers
def placed(c, x, y, k, rise=50.0, s0=0.95):
    """save + move into place for an entrance of progress k (the caller multiplies its own alpha by k)"""
    c.save()
    c.translate(x, y + rise * (1 - k))
    s = lerp(s0, 1.0, k)
    c.scale(s, s)


def soft_layer(c, a, blur=0.0):
    """an alpha (and optional blur) layer for groups that hold no glass"""
    p = skia.Paint(Alphaf=clamp(a))
    if blur > 0.5:
        p.setImageFilter(skia.ImageFilters.Blur(blur, blur))
    c.saveLayer(None, p)
    return p


def blue_paint(x0, y0, x1, y1, a=1.0, c0=BLUE_L, c1=BLUE):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], [col(c0, a), col(c1, a)]))
    return p


def warm_paint(x0, y0, x1, y1, a=1.0):
    return blue_paint(x0, y0, x1, y1, a, WARM, WARM_2)


def caret_alpha(t):
    return 0.5 + 0.5 * math.cos(t * math.pi * 2.2)


def badge(c, x, y, r, t, t0, ok=True, a=1.0):
    """a soft ✓ / ✗ badge: scales in without a bounce, the mark draws on"""
    k = ease_out(prog(t, t0, 0.4))
    if k <= 0:
        return
    c.save()
    c.translate(x, y)
    s = lerp(0.6, 1.0, k)
    c.scale(s, s)
    c.drawCircle(0, r * 0.12, r, paint((0, 0, 0), 0.18 * k * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * 0.3)))
    c.drawCircle(0, 0, r, paint(GREEN if ok else RED, k * a))
    d = ease_out(prog(t, t0 + 0.08, 0.35))
    p = skia.Path()
    if ok:
        p.moveTo(-r * 0.40, r * 0.02)
        p.lineTo(-r * 0.12, r * 0.30)
        p.lineTo(r * 0.44, -r * 0.28)
    else:
        p.moveTo(-r * 0.32, -r * 0.32)
        p.lineTo(r * 0.32, r * 0.32)
        p.moveTo(r * 0.32, -r * 0.32)
        p.lineTo(-r * 0.32, r * 0.32)
    pm = stroke(WHITE, r * 0.18, k * a)
    if d < 1:
        pm.setPathEffect(skia.DashPathEffect.Make([r * 3 * d, r * 4], 0))
    c.drawPath(p, pm)
    c.restore()


# ---------------------------------------------------------------- his video
def draw_video(c, src, dst=FULL, crop=FULL, r=0.0, a=1.0, rim=True, blur=0.0):
    x, y, w, h = dst
    if a <= 0:
        return
    rr = rrect(x, y, w, h, r)
    if r > 0.5:
        sh = skia.RRect(rr)
        sh.offset(0, 30)
        c.drawRRect(sh, paint((0, 0, 0), 0.24 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60)))
    c.save()
    if r > 0.5:
        c.clipRRect(rr, skia.ClipOp.kIntersect, True)
    p = None
    if a < 0.999 or blur > 0.5:
        p = skia.Paint(Alphaf=clamp(a))
        if blur > 0.5:
            p.setImageFilter(skia.ImageFilters.Blur(blur, blur))
    c.drawImageRect(src, skia.Rect.MakeLTRB(*crop), skia.Rect.MakeXYWH(x, y, w, h), SAMPLING, p)
    c.restore()
    if r > 0.5 and rim:
        c.drawRRect(rr, stroke(WHITE, 4, 0.5 * a))


def window_rect(k, target):
    tx, ty, tw_, th_ = target
    return (lerp(0, tx, k), lerp(0, ty, k), lerp(W, tw_, k), lerp(H, th_, k))


WIN = (1170, 640, 1500, 844)       # his video as a small window, centred


def video_away(c, src, t, t0):
    """his video shrinks into a window and dissolves (fade + blur) as the page takes over"""
    k = prog(t, t0, TR_OUT)
    if k >= 1:
        return
    ks = ease_in_out(clamp(k / 0.7))
    x, y, w, h = window_rect(ks, WIN)
    fade = 1 - smooth(clamp((k - 0.45) / 0.55))
    draw_video(c, src, (x, y - 60 * smooth(clamp((k - 0.4) / 0.6)), w, h), r=70 * ks, a=fade, blur=18 * (1 - fade))


def video_back(c, src, t, t0, t1):
    """his video appears as a window and opens to the full frame exactly at t1"""
    k = prog(t, t0, t1 - t0)
    if k <= 0:
        return
    kg = ease_in_out(k)
    x, y, w, h = window_rect(1 - kg, WIN)
    a = smooth(clamp(k / 0.25))
    draw_video(c, src, (x, y, w, h), r=70 * (1 - kg), a=a, blur=14 * (1 - a))


# ---------------------------------------------------------------- the page: gradient, giant glass letter, navigator
PAGE_PAL = [(0.0, "frost"), (T_DIVE, "frost"), (T_DIVE_END, "R"), (K_WIPE, "R"), (K_WIPE + TR_PAGE, "K"), (I_WIPE, "K"),
            (I_WIPE + TR_PAGE, "I"), (F_WIPE, "I"), (F_WIPE + TR_PAGE, "F"), (PY_IN, "F"), (PY_IN + TR_PAGE, "frost"),
            (E_IN - 0.01, "frost"), (E_IN, "mix")]


def pal_at(t):
    """the page gradient at t: palettes cross-fade inside each transition (blob positions are shared)"""
    if t <= PAGE_PAL[0][0]:
        return list(PALETTES[PAGE_PAL[0][1]])
    for (t0, a), (t1, b) in zip(PAGE_PAL, PAGE_PAL[1:]):
        if t < t1:
            if a == b:
                return list(PALETTES[a])
            k = ease_in_out((t - t0) / (t1 - t0))
            return [mixc(x, y, k) for x, y in zip(PALETTES[a], PALETTES[b])]
    return list(PALETTES[PAGE_PAL[-1][1]])


def page_bg(c, t):
    draw_gradient(c, t, pal_at(t), seed=3)


GIANT = {"R": (2640, 2360), "K": (2700, 2360), "I": (3120, 2360), "F": (2760, 2360)}


def giant_letter(c, t, ch, a=1.0, dx=0.0):
    """the section's letter as a huge sheet of glass, low right, drifting slowly"""
    if a <= 0.01:
        return
    x, y = GIANT[ch]
    gp = glyph_path(ch, 2300, 650)
    gp.offset(x + dx + 26 * math.sin(t / 6.5), y + 18 * math.sin(t / 8.0 + 1.0))
    glass_path(c, gp, "clear", 0.8 * a, blur=False, rim_w=5)


NAV_X = 250


def navigator(c, active_pos, a=1.0, light=False, all_lit=False):
    """four small glass tiles F I K R; a white tile slides to the active letter (active_pos 0..3, fractional while moving)"""
    if a <= 0.01:
        return
    for i, ch in enumerate("FIKR"):
        x = NAV_X + i * 140
        glass(c, x, 150, 118, 118, 36, "milk" if light else "clear", a, blur=False)
    if all_lit:
        for i, ch in enumerate("FIKR"):
            x = NAV_X + i * 140
            c.drawRRect(rrect(x, 150, 118, 118, 36), blue_paint(x, 150, x + 118, 268, a))
            ctext(c, ch, x + 59, 234, 70, WHITE, a, wght=650)
        return
    hx = NAV_X + active_pos * 140
    c.drawRRect(rrect(hx, 150, 118, 118, 36), paint(WHITE, 0.96 * a))
    for i, ch in enumerate("FIKR"):
        x = NAV_X + i * 140
        on = clamp(1 - abs(active_pos - i))
        ctext(c, ch, x + 59, 234, 70, mixc(INK if light else WHITE, BLUE, on), a * lerp(0.55, 1.0, on), wght=620)


NAV_POS = {"F": 0, "I": 1, "K": 2, "R": 3}


def section_title(c, t, letter, t_in, rest, t_dock, a=1.0, big=None, base_big=1180, on_light=False, initial_a=1.0):
    """the section word big in the centre (the initial first, the rest typing), then it docks under the navigator"""
    word = WORDS[letter]
    if big is None:
        big = min(640, 3000 / (text_w(word, 100, 620) / 100))
    k_in = ease_out(prog(t, t_in, 0.6))
    if k_in <= 0 or a <= 0:
        return
    kd = ease_in_out(prog(t, t_dock, 0.7))
    size = lerp(big, 240, kd)
    wbig = text_w(word, big, 620)
    x = lerp(1920 - wbig / 2, 250, kd)
    base = lerp(base_big, 560, kd)
    n_rest = int(math.ceil((len(word) - 1) * prog(t, rest[0], max(0.12, rest[1] - rest[0]))))
    rgb = INK if on_light else WHITE
    c.save()
    c.translate(0, 40 * (1 - k_in))
    sh = 0.0 if on_light else 0.10
    if initial_a >= 0.999:
        text(c, word[0] + word[1:1 + n_rest], x, base, size, rgb, a * k_in, wght=620, shadow=sh)
    else:
        text(c, word[0], x, base, size, rgb, a * k_in * initial_a, wght=620, shadow=sh * initial_a)
        text(c, word[1:1 + n_rest], x + text_w(word[0], size, 620) + tracking_gap(size), base, size, rgb, a * k_in, wght=620, shadow=sh)
    c.restore()


def tracking_gap(size):
    from glass import tracking_for
    return tracking_for(size) * size


# ---------------------------------------------------------------- the prompt box
def chip(c, letter, x, y, s, state, a=1.0, light=False):
    """written: white tile with a blue letter (blue tile on light glass); live: warm; empty: dashed"""
    if a <= 0:
        return
    r = s * 0.3
    if state == "live":
        c.drawRRect(rrect(x, y, s, s, r), warm_paint(x, y, x + s, y + s, a))
        ctext(c, letter, x + s / 2, y + s * 0.72, s * 0.6, WHITE, a, wght=650)
    elif state == "done":
        if light:
            c.drawRRect(rrect(x, y, s, s, r), blue_paint(x, y, x + s, y + s, a))
            ctext(c, letter, x + s / 2, y + s * 0.72, s * 0.6, WHITE, a, wght=650)
        else:
            c.drawRRect(rrect(x, y, s, s, r), paint(WHITE, 0.94 * a))
            ctext(c, letter, x + s / 2, y + s * 0.72, s * 0.6, BLUE, a, wght=650)
    else:
        c.drawRRect(rrect(x, y, s, s, r), stroke(INK if light else WHITE, 3, 0.30 * a, PathEffect=skia.DashPathEffect.Make([14, 12], 0)))
        ctext(c, letter, x + s / 2, y + s * 0.72, s * 0.56, INK if light else WHITE, 0.35 * a, wght=600)


def composer(c, t, x, y, w, rows, size=76, oks=None, attach=None, send_press=0.0, a=1.0, light=False, blur=True):
    """the prompt box. rows: (letter, kind, payload) with kind 'dashed' (placeholder), 'full' (text) or 'typing' (word list).
    oks: {letter: t_ok}. attach: (k, label). Returns its height."""
    oks = oks or {}
    tc = INK if light else WHITE
    row_h = int(size * 1.66)
    pad_bot = 130 if attach is None else 250
    hgt = 74 + len(rows) * row_h + pad_bot - 30
    glass(c, x, y, w, hgt, 64, "milk" if light else "clear", a, blur=blur)
    if a <= 0.01:
        return hgt
    ry = y + 70
    s = size * 1.32
    tx = x + 64 + s + 44
    max_w = w - (tx - x) - 220
    for lt, kind, payload in rows:
        if kind == "dashed":
            chip(c, lt, x + 64, ry, s, "empty", a, light)
            text(c, payload + " …", tx, ry + s * 0.70, size * 0.9, tc, 0.38 * a, wght=500)
        else:
            if kind == "typing":
                st, done = typed(payload, t)
                live = not (lt in oks and t >= oks[lt])
                chip(c, lt, x + 64, ry, s, "live" if live else "done", a, light)
                sf = fit(st, size, max_w)
                text(c, sf, tx, ry + s * 0.72, size, tc, a, wght=500)
                if live and st:
                    cx = tx + text_w(sf, size) + 14
                    c.drawRRect(rrect(cx, ry + s * 0.12, 7, s * 0.76, 3.5), paint(WARM, a * caret_alpha(t)))
            else:
                chip(c, lt, x + 64, ry, s, "done", a, light)
                text(c, fit(payload, size, max_w), tx, ry + s * 0.72, size, tc, a, wght=500)
        if lt in oks:
            badge(c, x + w - 110, ry + s / 2, s * 0.36, t, oks[lt], True, a)
        ry += row_h
    if attach is not None and attach[0] > 0:
        k, label = attach
        ka = ease_out(k)
        aw = text_w(label, size * 0.78, 550) + 190
        c.save()
        c.translate(x + 64, ry + 20 + 20 * (1 - ka))
        glass(c, 0, 0, aw, 116, 58, "milk", a * ka, blur=False)
        icon(c, "paperclip", 66, 58, 64, INK, a * ka, sw=2.0)
        text(c, label, 120, 58 + size * 0.27, size * 0.78, INK, a * ka, wght=550)
        c.restore()
    # send
    bx, by = x + w - 130, y + hgt - 120
    sp = 1 - 0.12 * send_press
    c.save()
    c.translate(bx, by)
    c.scale(sp, sp)
    c.drawCircle(0, 0, 70, paint(INK if light else WHITE, a))
    ap = skia.Path()
    ap.moveTo(0, 34)
    ap.lineTo(0, -32)
    ap.moveTo(-30, -4)
    ap.lineTo(0, -34)
    ap.lineTo(30, -4)
    c.drawPath(ap, stroke(WHITE if light else INK, 12, a))
    c.restore()
    return hgt


def cursor(c, x, y, s=1.0, press=0.0, a=1.0):
    p = skia.Path()
    pts = [(0, 0), (0, 92), (24, 70), (40, 110), (58, 102), (42, 64), (74, 64)]
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    c.save()
    c.translate(x, y)
    k = s * (1 - 0.1 * press) * 1.6
    c.scale(k, k)
    c.drawPath(p, paint((0, 0, 0), 0.25 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4)))
    c.drawPath(p, paint(INK, a))
    c.drawPath(p, stroke(WHITE, 6, a))
    c.restore()


# ---------------------------------------------------------------- the hook (face)
def draw_hook(c, t):
    # the 90-second disc: frosted glass with a ring that starts running down
    k = presence(t, H_90, H_OUT, 0.8, 0.45)
    if k > 0:
        cx, cy, R = 3060, 600 + float_y(t, 0.3), 300
        placed(c, cx, cy, k)
        glass(c, -R, -R, 2 * R, 2 * R, R, "milk", k)
        c.drawCircle(0, 0, R - 70, stroke(INK, 14, 0.08 * k))
        ring = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=14, StrokeCap=skia.Paint.kRound_Cap)
        ring.setShader(skia.GradientShader.MakeSweep(0, 0, [col(BLUE_L, k), col(BLUE, k), col(WARM, k), col(BLUE_L, k)]))
        pth = skia.Path()
        pth.addArc(skia.Rect.MakeXYWH(-R + 70, -R + 70, 2 * R - 140, 2 * R - 140), -90, 360 * (1 - t / END) * ease_out(prog(t, H_90, 1.2)))
        c.drawPath(pth, ring)
        ctext(c, "90", 0, 60, 210, INK, k, wght=600)
        ctext(c, "sekund", 0, 150, 60, GREY, k, wght=500)
        c.restore()
    # the promise, typed in a glass pill
    k = presence(t, H_PILL, H_OUT, 0.7, 0.45)
    if k > 0:
        placed(c, 830, 820 + float_y(t, 1.2), k)
        glass(c, -530, -90, 1060, 180, 90, "milk", k)
        icon(c, "sparkles", -430, 0, 84, INK, k, sw=1.7)
        st, done = typed(H_PILL_WORDS, t)
        text(c, st, -355, 30, 84, INK, k, wght=550)
        if t < H_OK:
            c.drawRRect(rrect(-355 + text_w(st, 84, 550) + 14, -45, 7, 90, 3.5), paint(BLUE, k * caret_alpha(t)))
        badge(c, 438, 0, 52, t, H_OK, True, k)
        c.restore()


# ---------------------------------------------------------------- the problem (frost)
GRID = (330, 340, 62, 18)          # x, y, square, gap


def draw_grid(c, t, a=1.0):
    if a <= 0.01:
        return
    x0, y0, sq, gap = GRID
    fill_k = prog(t, P_90, P_90_LAND - P_90)
    for i in range(100):
        r_, c_ = divmod(i, 10)
        kb = ease_out(prog(t, P_GRID + (r_ + c_) * 0.025, 0.5))
        if kb <= 0:
            continue
        x, y = x0 + c_ * (sq + gap), y0 + r_ * (sq + gap)
        s = lerp(0.6, 1.0, kb)
        cx, cy = x + sq / 2, y + sq / 2
        rect = rrect(cx - sq * s / 2, cy - sq * s / 2, sq * s, sq * s, 18 * s)
        f = 0.0
        if i < 90:
            f = ease_out(clamp((fill_k * 90 - i) / 6))
        c.drawRRect(rect, paint(WHITE, 0.72 * kb * a))
        if f > 0:
            c.drawRRect(rect, blue_paint(x0, y0, x0 + 800, y0 + 800, f * kb * a))
        else:
            c.drawRRect(rect, stroke(INK, 2, 0.08 * kb * a))
    k = ease_out(prog(t, P_90 - 0.1, 0.6))
    if k > 0:
        n = int(round(90 * ease_out(fill_k)))
        text(c, f"{n}%", 1200, 740 + 40 * (1 - k), 440, INK, k * a, wght=600)
    k = ease_out(prog(t, P_ODAM, 0.6))
    if k > 0:
        text(c, "odam", 1216, 900 + 30 * (1 - k), 110, GREY, k * a, wght=500)


BLAND = ["Kofe — hayotimizning bir qismi.", "Har kuni kofe iching! #kofe"]


def draw_chat(c, t, dx=0.0, a=1.0):
    """Google bar -> AI chat box -> sent -> bland reply -> ✗"""
    if a <= 0.01:
        return
    c.save()
    c.translate(dx, 0)
    kg = ease_out(prog(t, P_GOOGLE, 0.7))
    km = ease_in_out(prog(t, P_MORPH, 0.55))
    if kg > 0 and km < 1:
        aa = kg * (1 - km) * a
        gf = skia.Font(skia.Typeface.MakeFromFile(f"{SP}/fonts/GoogleSansFlex-500.ttf"), 230)
        word = "Google"
        x = 2650 - gf.measureText(word) / 2
        for ch, rgb in zip(word, GOOGLE):
            c.drawString(ch, x, 1300 + 60 * (1 - kg) - 120 * km, gf, paint(rgb, aa))
            x += gf.measureText(ch)
    if kg <= 0:
        c.restore()
        return
    b0 = (1650, 1400, 2000, 210, 105)
    b1 = (920, 1700, 2000, 240, 120)
    bx, by, bw, bh, br = (lerp(p, q, km) for p, q in zip(b0, b1))
    by += 60 * (1 - kg)
    ab = kg * a
    glass(c, bx, by, bw, bh, br, "milk", ab, blur=False)
    my = by + bh / 2
    icon(c, "search", bx + 115, my, 80, GREY, ab * (1 - km), sw=2.0)
    icon(c, "sparkles", bx + 115, my, 80, BLUE, ab * km, sw=1.8)
    q = "kofe post"
    n = int(round(len(q) * prog(t, P_TYPE[0], P_TYPE[1] - P_TYPE[0])))
    ks = ease_in_out(prog(t, P_SEND, 0.5))
    if ks < 1 and n > 0:
        text(c, q[:n], bx + 200, my + 34, 92, INK, ab * (1 - ks), wght=500)
        if t < P_SEND:
            c.drawRRect(rrect(bx + 200 + text_w(q[:n], 92) + 14, my - 50, 7, 100, 3.5), paint(BLUE, ab * caret_alpha(t)))
    if km > 0:
        sp = 1 - 0.12 * math.sin(math.pi * prog(t, P_SEND, 0.25))
        c.save()
        c.translate(bx + bw - 120, my)
        c.scale(sp, sp)
        c.drawCircle(0, 0, 72, paint(INK, ab * km))
        ap = skia.Path()
        ap.moveTo(0, 32)
        ap.lineTo(0, -30)
        ap.moveTo(-28, -4)
        ap.lineTo(0, -32)
        ap.lineTo(28, -4)
        c.drawPath(ap, stroke(WHITE, 11, ab * km))
        c.restore()
    if ks > 0:   # the user message, a blue bubble at the top right
        uw = text_w(q, 104, 500) + 170
        ux, uy = 2920 - uw, lerp(my - 80, 300, ks)
        c.drawRRect(rrect(ux, uy, uw, 170, 85), blue_paint(ux, uy, ux + uw, uy + 170, a * ks))
        text(c, q, ux + 85, uy + 118, 104, WHITE, a * ks, wght=500)
    kr = ease_out(prog(t, P_REPLY, 0.6))
    if kr > 0:
        dim = ease_in_out(prog(t, P_NO, 0.4))
        shake = 16 * math.sin((t - P_NO) * 34) * math.exp(-max(0.0, t - P_NO) * 6) if t > P_NO else 0.0
        ar = a * kr * lerp(1, 0.6, dim)
        c.save()
        c.translate(shake, 50 * (1 - kr))
        glass(c, 920, 540, 1600, 1030, 64, "milk", ar, blur=False)
        c.drawCircle(1040, 660, 62, paint(INK, ar))
        icon(c, "bot", 1040, 660, 70, WHITE, ar, sw=1.8)
        total = sum(len(l) for l in BLAND)
        shown = int(total * prog(t, P_REPLY + 0.1, 0.9))
        y = 690
        for l in BLAND:
            kk = max(0, min(len(l), shown))
            text(c, l[:kk], 1140, y, 84, INK, ar, wght=500)
            shown -= len(l)
            y += 118
        kp = ease_out(prog(t, P_REPLY + 0.55, 0.5))
        if kp > 0:
            c.drawRRect(rrect(1140, 940, 880, 520, 40), paint((228, 230, 236), ar * kp))
            icon(c, "image", 1580, 1200, 170, GREY_2, ar * kp, sw=1.4)
        c.restore()
        badge(c, 2520, 560, 92, t, P_NO, False, a)
    c.restore()


def draw_item(c, name, x, y, size, a=1.0, rot=0.0, scale=1.0, blurred=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(scale, scale)
    if blurred > 0:
        soft_layer(c, a, blurred)
        a = 1.0
    if name == "chip":
        w_ = text_w("Yangi taʼm", 80, 600) + 150
        c.drawRRect(rrect(-w_ / 2, -70, w_, 140, 70), warm_paint(-w_ / 2, -70, w_ / 2, 70, a))
        icon(c, "sparkles", -w_ / 2 + 70, 0, 60, WHITE, a, sw=2.0)
        text(c, "Yangi taʼm", -w_ / 2 + 115, 28, 80, WHITE, a, wght=600)
    else:
        r = size * 0.3
        c.drawRRect(rrect(-size / 2, -size / 2, size, size, r), blue_paint(-size / 2, -size / 2, size / 2, size / 2, a))
        icon(c, name, 0, 0, size * 0.52, WHITE, a, sw=1.5)
    if blurred > 0:
        c.restore()
    c.restore()


WHY_ITEMS = [("coffee", 700, 960, 420), ("graduation-cap", 1190, 760, 260), ("chip", 1040, 1340, 0), ("instagram", 540, 1460, 200)]


def draw_why(c, t, dx=0.0, a=1.0):
    """the instruction you gave (a tiny box) between what you want and what the AI got"""
    if a <= 0.01:
        return
    c.save()
    c.translate(dx, 0)
    lx, ly, lw, lh = 250, 430, 1300, 1280
    rx = 2290
    kc = ease_out(prog(t, P_HEAD, 0.7))
    if kc > 0:
        off = 200 * (1 - kc)
        ak = kc * a
        text(c, "Siz xohlagan", lx + 10 - off, 360, 80, GREY, ak, wght=550)
        text(c, "AI tushungan", rx + 10 + off, 360, 80, GREY, ak, wght=550)
        glass(c, lx - off, ly, lw, lh, 64, "milk", ak, blur=False)
        glass(c, rx + off, ly, lw, lh, 64, "milk", ak, blur=False)
        if t < P_GOT + 0.3:
            ctext(c, "?", rx + off + lw / 2, ly + lh / 2 + 130, 380, INK, 0.08 * ak * (1 - smooth(prog(t, P_GOT, 0.3))), wght=600)
    kb = ease_out(prog(t, P_BOX, 0.6))
    if kb > 0:
        kset = ease_in_out(prog(t, P_HEAD, 0.7))
        s = lerp(1.6, 1.0, kset)
        bx, by, bw, bh = 1640, 995, 560, 150
        c.save()
        c.translate(bx + bw / 2, by + bh / 2 + 40 * (1 - kb))
        c.scale(s, s)
        glass(c, -bw / 2, -bh / 2, bw, bh, 75, "milk", kb * a, blur=False)
        text(c, "kofe post", -bw / 2 + 64, 30, 76, INK, kb * a, wght=500)
        c.restore()
        ka = ease_out(prog(t, P_HEAD + 0.25, 0.5))
        if ka > 0:
            for x0, x1 in ((lx + lw + 18, bx - 22), (bx + bw + 22, rx - 18)):
                ln = skia.Path()
                ln.moveTo(x0, by + bh / 2)
                ln.lineTo(lerp(x0, x1, ka), by + bh / 2)
                c.drawPath(ln, stroke(INK, 7, 0.45 * a))
            if ka >= 0.98:
                for x1 in (bx - 22, rx - 18):
                    hp = skia.Path()
                    hp.moveTo(x1 - 22, by + bh / 2 - 18)
                    hp.lineTo(x1, by + bh / 2)
                    hp.lineTo(x1 - 22, by + bh / 2 + 18)
                    c.drawPath(hp, stroke(INK, 7, 0.45 * a))
    for i, ((name, x, y, size), t0) in enumerate(zip(WHY_ITEMS, P_ITEMS)):
        kp = ease_out(prog(t, t0, 0.55))
        if kp <= 0:
            continue
        t_go = P_FLY + 0.05 * i
        if t < t_go:
            draw_item(c, name, x, y + 40 * (1 - kp), size, kp * a, scale=lerp(0.9, 1.0, kp))
            continue
        hit_t = P_HIT + 0.03 * i
        ix, iy = 1600, 1070 + (i - 1.5) * 70
        if t < hit_t:
            k = ease_in((t - t_go) / (hit_t - t_go))
            draw_item(c, name, lerp(x, ix, k), lerp(y, iy, k), size, a, scale=lerp(1, 0.7, k))
        else:
            u = t - hit_t
            vx, vy = -650 - 150 * i, -1000 + 110 * i
            px, py = ix + vx * u, iy + vy * u + 0.5 * 8000 * u * u
            if py < H + 400:
                draw_item(c, name, px, py, size, a * (1 - smooth(clamp(u / 0.7))), rot=(-1) ** i * 300 * u, scale=0.7)
    kc2 = prog(t, P_HIT + 0.02, P_GOT - P_HIT)
    if 0 < kc2 < 1:
        draw_item(c, "coffee", lerp(1720, 2940, ease_in_out(kc2)), 1070, 90, 0.7 * a)
    kg = ease_out(prog(t, P_GOT, 0.6))
    if kg > 0:
        draw_item(c, "coffee", 2940, 1020, lerp(90, 380, kg), 0.55 * a, blurred=20)
    kq = ease_out(prog(t, P_GOT + 0.12, 0.5))
    if kq > 0:
        c.save()
        c.translate(3340, 700)
        s = lerp(0.6, 1.0, kq)
        c.scale(s, s)
        c.drawCircle(0, 0, 110, paint(INK, kq * a))
        ctext(c, "?", 0, 58, 170, WHITE, kq * a, wght=600)
        c.restore()
    c.restore()


def draw_problem(c, src, t):
    page_bg(c, t)
    km = ease_in_out(prog(t, P_MORPH, 0.6))
    kw = ease_in_out(prog(t, P_WHY, 0.8))
    kb = ease_in_out(prog(t, P_BACK - 0.05, 0.4))
    if km < 1:
        c.save()
        c.translate(-260 * km, 0)
        soft_layer(c, 1 - km, 16 * km)
        draw_grid(c, t)
        c.restore()
        c.restore()
    if kw < 1:
        draw_chat(c, t, -500 * kw, 1 - kw)
    if kw > 0:
        draw_why(c, t, 600 * (1 - kw), kw * (1 - kb))
    draw_grain(c, 0.05)
    video_away(c, src, t, P_IN)
    video_back(c, src, t, P_BACK, FACE2)


# ---------------------------------------------------------------- "one word" (face)
def draw_h2(c, t):
    k = presence(t, H2_PILL, H2_OUT, 0.7, 0.45)
    if k > 0:
        placed(c, 830, 820 + float_y(t, 0.7), k)
        glass(c, -560, -90, 1120, 180, 90, "milk", k)
        st, done = typed(H2_WORDS, t)
        x = -480
        for p in st.split(" "):
            isp = p.startswith("prompt") or p.startswith("pro")
            wg = 620 if isp else 500
            if isp:
                f = font(88, wg)
                c.drawString(p, x, 30, f, blue_paint(x, -40, x + text_w(p, 88, wg), 30, k))
            else:
                text(c, p, x, 30, 88, INK, k, wght=wg)
            x += text_w(p + " ", 88, wg)
        if not done:
            c.drawRRect(rrect(x - text_w(" ", 88) + 12, -45, 7, 90, 3.5), paint(BLUE, k * caret_alpha(t)))
        c.restore()
    k = presence(t, H2_ONE, H2_ONE_OUT, 0.7, 0.45)
    if k > 0:
        placed(c, 3060, 640 + float_y(t, 2.0), k)
        glass(c, -280, -330, 560, 660, 70, "milk", k)
        c.save()
        f = font(420, 600)
        wch = f.measureText("1")
        c.drawString("1", -wch / 2, 100, f, blue_paint(-100, -200, 100, 100, k))
        c.restore()
        ctext(c, "ta soʻz", 0, 245, 84, GREY, k, wght=550)
        c.restore()


# ---------------------------------------------------------------- FIKR: on his face, then the gradient comes
PANEL = (230, 380, 1130, 700)
L_BIG = 760                         # letter size once centred on the page
L_BASE_BIG = 1290


def word_centres(size, gap, cx):
    """letter centres for F I K R set as a spaced word (by real glyph widths, so K and R don't crowd)"""
    f = font(size, 640)
    ws = [f.measureText(ch) for ch in "FIKR"]
    x = cx - (sum(ws) + gap * 3) / 2
    out = {}
    for ch, w_ in zip("FIKR", ws):
        out[ch] = x + w_ / 2
        x += w_ + gap
    return out


LX_BIG = word_centres(L_BIG, 300, 1920)
LX_PANEL = word_centres(250, 95, PANEL[0] + PANEL[2] / 2)


def letter_growth(t, i):
    """each letter grows on its own sound, then settles a little bigger than it started"""
    h = T_HOPS[i]
    up = ease_out(prog(t, h - 0.04, 0.32))
    down = ease_in_out(prog(t, h + 0.30, 0.45))
    return 1 + 0.34 * up - 0.20 * down, up


def fikr_layout(t):
    """(open k, per-letter (cx, baseline, size, blue k)) from the panel layout to the centred page layout"""
    ko = ease_in_out(prog(t, T_OPEN, T_OPEN_END - T_OPEN))
    px, py, pw, ph = PANEL
    out = []
    for i, ch in enumerate("FIKR"):
        g, blue = letter_growth(t, i)
        x0, b0, s0 = LX_PANEL[ch], py + 480, 250 * g
        x1, b1, s1 = LX_BIG[ch], L_BASE_BIG, L_BIG
        out.append((lerp(x0, x1, ko), lerp(b0, b1, ko), lerp(s0, s1, ko), blue))
    return ko, out


def draw_fikr_letters(c, t, layout, a=1.0, dim=0.0):
    for i, (ch, (cx, base, size, blue)) in enumerate(zip("FIKR", layout)):
        k_in = ease_out(prog(t, T_LETTERS + 0.07 * i, 0.6))
        if k_in <= 0:
            continue
        aa = a * k_in * (lerp(1.0, 0.28, dim) if ch != "R" else 1.0)
        f = font(size, 640)
        wch = f.measureText(ch)
        y = base + 40 * (1 - k_in)
        if blue < 1:
            c.drawString(ch, cx - wch / 2, y, f, paint(INK, aa * (1 - blue)))
        if blue > 0:
            c.drawString(ch, cx - wch / 2, y, f, blue_paint(cx - wch / 2, y - size * 0.72, cx + wch / 2, y, aa * blue))


def draw_fikr_face(c, src, t):
    """his face with the FIKR panel on the left; from T_OPEN the panel opens to the whole frame"""
    draw_video(c, src)
    draw_h2(c, t)
    ko, layout = fikr_layout(t)
    k_in = ease_out(prog(t, T_PANEL, 0.7))
    if k_in <= 0:
        return
    px, py, pw, ph = PANEL
    x, y, w, h = (lerp(p, q, ko) for p, q in zip((px, py + 40 * (1 - k_in), pw, ph), FULL))
    r = lerp(70, 0, ko)
    # the panel: frosted glass over his face, turning into the frost page as it opens
    glass(c, x, y, w, h, r, "milk", k_in * (1 - smooth(clamp((ko - 0.55) / 0.45))))
    if ko > 0:
        c.save()
        c.clipRRect(rrect(x, y, w, h, r), skia.ClipOp.kIntersect, True)
        soft_layer(c, smooth(ko))
        page_bg(c, t)
        draw_grain(c, 0.05)
        c.restore()
        c.restore()
    ctext(c, "Bitta soʻz", px + 240, py + 130, 64, GREY, k_in * (1 - smooth(ko * 2)), wght=550)
    draw_fikr_letters(c, t, layout, k_in)


def draw_fikr_page(c, t):
    """the centred letters on the frost page: F I K fade, a warm bar slides under R, the camera dives into the R"""
    ko, layout = fikr_layout(t)
    zoom = 1.0
    if t > T_DIVE:
        u = prog(t, T_DIVE, T_DIVE_END - T_DIVE)
        zoom = math.exp(math.log(9) * ease_in(u))
    rx = LX_BIG["R"]
    fx, fy = rx - L_BIG * 0.20, L_BASE_BIG - L_BIG * 0.38
    page_bg(c, t)
    c.save()
    c.translate(fx, fy)
    c.scale(zoom, zoom)
    c.translate(-fx, -fy)
    dim = ease_in_out(prog(t, T_DIM, 0.5))
    draw_fikr_letters(c, t, layout, 1.0, dim)
    kb = ease_in_out(prog(t, T_DIM + 0.1, 0.6))
    if kb > 0:
        bw = 320
        x0 = lerp(LX_BIG["F"], rx, kb) - bw / 2
        c.drawRRect(rrect(x0, L_BASE_BIG + 70, bw, 22, 11), warm_paint(x0, 0, x0 + bw, 0, smooth(kb * 2)))
    c.restore()
    draw_grain(c, 0.05)


# ---------------------------------------------------------------- R: Rol
REEL = [("stethoscope", "Doktor"), ("laptop", "Dasturchi"), ("school", "Oʻqituvchi"), ("backpack", "Talaba"),
        ("megaphone", "SMM mutaxassis"), ("palette", "Dizayner"), ("handshake", "Doʻst"), ("store", "Sotuvchi")]
REEL_KEYS = [(R_REEL, -6.0), (R_STOPS[0], 0.0), (R_STOPS[1], 2.0), (R_STOPS[2], 4.0), (R_STOPS[3], 6.0)]


def reel_pos(t):
    if t <= REEL_KEYS[0][0]:
        return REEL_KEYS[0][1]
    for (t0, v0), (t1, v1) in zip(REEL_KEYS, REEL_KEYS[1:]):
        if t < t1:
            lead = min(0.55, t1 - t0)
            if t < t1 - lead:
                return v0
            return lerp(v0, v1, ease_io_cubic((t - (t1 - lead)) / lead))
    return REEL_KEYS[-1][1]


def draw_reel(c, t, cx, cy, a=1.0):
    k = ease_out(prog(t, R_REEL, 0.7))
    if k <= 0 or a <= 0:
        return
    a *= k
    ww, wh, pitch = 1100, 1060, 720
    c.save()
    c.translate(cx, cy + 50 * (1 - k))
    glass(c, -ww / 2, -wh / 2, ww, wh, 90, "clear", a, blur=True)
    c.save()
    c.clipRRect(rrect(-ww / 2, -wh / 2, ww, wh, 90), skia.ClipOp.kIntersect, True)
    lay = skia.Paint()
    c.saveLayer(skia.Rect.MakeXYWH(-ww / 2, -wh / 2, ww, wh), lay)
    pos = reel_pos(t)
    base = int(math.floor(pos))
    for j in range(base - 1, base + 3):
        d = j - pos
        if abs(d) > 1.3:
            continue
        name, label = REEL[j % len(REEL)]
        y = d * pitch
        s = 1 - 0.15 * min(1, abs(d))
        c.drawCircle(0, y - 70, 230 * s, paint(WHITE, 0.95 * a))
        icon(c, name, 0, y - 70, 250 * s, BLUE, a, sw=1.5)
        ctext(c, label, 0, y + 300 * s, 80 * s, WHITE, a, wght=560)
    mask = skia.Paint()
    mask.setBlendMode(skia.BlendMode.kDstIn)
    mask.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -wh / 2), skia.Point(0, wh / 2)],
                                                  [col(WHITE, 0), col(WHITE, 1), col(WHITE, 1), col(WHITE, 0)], [0.0, 0.22, 0.78, 1.0]))
    c.drawRect(skia.Rect.MakeXYWH(-ww / 2, -wh / 2, ww, wh), mask)
    c.restore()
    c.restore()
    for side in (-1, 1):
        p = skia.Path()
        p.moveTo(side * (ww / 2 + 12), -36)
        p.lineTo(side * (ww / 2 - 34), 0)
        p.lineTo(side * (ww / 2 + 12), 36)
        p.close()
        c.drawPath(p, paint(WHITE, 0.9 * a))
    c.restore()


def r_content(c, t, a=1.0, dx=0.0):
    c.save()
    c.translate(dx, 0)
    section_title(c, t, "R", R_TITLE, R_REST, R_DOCK, a)
    kd = ease_in_out(prog(t, R_DOCK, 0.7))
    st, _ = typed(R_Q, t)
    size = lerp(100, 84, kd)
    wq = text_w("Sunʼiy intellekt sizga kim boʻlib javob bersin?", size)
    x = lerp(1920 - wq / 2, 256, kd)
    base = lerp(1430, 720, kd)
    text(c, st, x, base, size, WHITE, 0.78 * a, wght=500)
    draw_reel(c, t, 2560, 1370, a)
    c.restore()


def draw_rsec(c, t):
    page_bg(c, t)
    ka = ease_out(prog(t, T_DIVE_END - 0.1, 0.8))
    giant_letter(c, t, "R", ka, 300 * (1 - ka))
    navigator(c, NAV_POS["R"], ease_out(prog(t, T_DIVE_END, 0.6)))
    r_content(c, t)
    draw_grain(c, 0.06)


def draw_rsec_out(c, src, t):
    """R page under his video opening back up at the jump cut"""
    draw_rsec(c, t)
    video_back(c, src, t, R_OUT, R_OUT + TR_BACK)


# ---------------------------------------------------------------- tone (face)
def draw_tone(c, t):
    k = presence(t, TONE_IN, TONE_OUT, 0.7, 0.45)
    if k <= 0:
        return
    placed(c, 3000, 640 + float_y(t, 0.9), k)
    c.scale(1.1, 1.1)
    knob = keys(t, TONE_KEYS)
    glass(c, -640, -330, 1280, 660, 64, "milk", k)
    kk = smooth((knob - 0.38) / 0.24)
    for s, aa in (("Assalomu alaykum, hurmatli mijoz.", 1 - kk), ("Salom! Qalaysiz?", kk)):
        if aa > 0.01:
            bw = text_w(s, 60) + 100
            c.drawRRect(rrect(-570, -260, bw, 130, 65), paint(WHITE, 0.85 * aa * k))
            text(c, s, -520, -176, 60, INK, aa * k, wght=500)
    tx0, tx1, ty = -520, 520, 100
    c.drawRRect(rrect(tx0, ty - 14, tx1 - tx0, 28, 14), paint(INK, 0.10 * k))
    kx = lerp(tx0, tx1, knob)
    c.drawRRect(rrect(tx0, ty - 14, kx - tx0, 28, 14), blue_paint(tx0, 0, tx1, 0, k))
    c.drawCircle(kx, ty + 8, 56, paint((0, 0, 0), 0.16 * k, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12)))
    c.drawCircle(kx, ty, 56, paint(WHITE, k))
    text(c, "Rasmiy", tx0, ty + 170, 62, GREY, k, wght=550)
    text(c, "Samimiy", tx1 - text_w("Samimiy", 62, 550), ty + 170, 62, GREY, k, wght=550)
    c.restore()


# ---------------------------------------------------------------- R example: his video tile + the prompt box
TILE = (250, 400, 1168, 1520)
TILE_CROP = (1010, 40, 2470, 1940)


def tile_pose(k):
    x, y, w, h = (lerp(p, q, k) for p, q in zip(FULL, TILE))
    ch_ = lerp(H, TILE_CROP[3] - TILE_CROP[1], k)
    cw_ = ch_ * w / h
    cxc = lerp(W / 2, (TILE_CROP[0] + TILE_CROP[2]) / 2, k)
    cyc = lerp(H / 2, (TILE_CROP[1] + TILE_CROP[3]) / 2, k)
    return (x, y, w, h), (cxc - cw_ / 2, cyc - ch_ / 2, cxc + cw_ / 2, cyc + ch_ / 2)


def rs_rows():
    return [("R", "typing", RS_WORDS), ("K", "dashed", "Kontekst"), ("I", "dashed", "Instruksiya"), ("F", "dashed", "Format")]


def rs_content(c, src, t, a=1.0, dx=0.0):
    k = ease_in_out(prog(t, RS_IN, TR_OUT))
    c.save()
    c.translate(dx, 0)
    kc = ease_out(prog(t, RS_COMP, 0.8))
    if kc > 0:
        aa = kc * a
        c.save()
        c.translate(0, 80 * (1 - kc))
        text(c, "Rol", 1720, 640, 300, WHITE, aa, wght=620, shadow=0.1)
        text(c, "Sunʼiy intellekt kim boʻlib javob bersin?", 1726, 760, 64, WHITE, 0.72 * aa, wght=500)
        composer(c, t, 1720, 860, 1870, rs_rows(), size=74, oks={"R": RS_OK}, a=aa)
        c.restore()
    ki = ease_out(prog(t, RS_ICON, 0.6))
    if ki > 0:
        icon_tile(c, "megaphone", 1720 + text_w("Rol", 300, 620) + 170, 540 + 30 * (1 - ki), 210, "clear", ki * a, accent=WHITE)
    dst, crop = tile_pose(k)
    draw_video(c, src, dst, crop, r=64 * k, a=a)
    c.restore()


def draw_rsplit(c, src, t):
    page_bg(c, t)
    giant_letter(c, t, "R")
    navigator(c, NAV_POS["R"])
    draw_grain(c, 0.06)
    # the page fades in around his video as it shrinks into the tile
    rs_content(c, src, t)


# ---------------------------------------------------------------- K: Kontekst
K_CHIPS = [("id-card", "Kimsiz?", K_WHO, (1180, 1020)), ("target", "Nimaga?", K_WHY, (2680, 1020))]


def k_chip(c, icon_name, label, a):
    w_ = text_w(label, 150, 600) + 470
    glass(c, -w_ / 2, -200, w_, 400, 200, "clear", a, blur=False)
    c.drawCircle(-w_ / 2 + 200, 0, 120, paint(WHITE, 0.95 * a))
    icon(c, icon_name, -w_ / 2 + 200, 0, 140, BLUE, a, sw=1.7)
    text(c, label, -w_ / 2 + 370, 54, 150, WHITE, a, wght=600)


def k_content(c, t, a=1.0, dx=0.0):
    c.save()
    c.translate(dx, 0)
    section_title(c, t, "K", K_TITLE, K_REST, K_DOCK, a)
    ki = ease_in_out(prog(t, K_INTO, 0.55))
    for icon_name, label, t0, (x, y) in K_CHIPS:
        k = ease_out(prog(t, t0, 0.6))
        if k <= 0:
            continue
        if ki <= 0:
            c.save()
            c.translate(x, y + 50 * (1 - k) + float_y(t, x / 900))
            k_chip(c, icon_name, label, k * a)
            c.restore()
        else:
            tx, ty = 600, 1772
            c.save()
            c.translate(lerp(x, tx, ki), lerp(y, ty, ki))
            s = lerp(1, 0.16, ki)
            c.scale(s, s)
            k_chip(c, icon_name, label, a * (1 - smooth(clamp((ki - 0.55) / 0.45))))
            c.restore()
    kc = ease_out(prog(t, K_COMP, 0.6))
    if kc > 0:
        c.save()
        c.translate(0, 200 * (1 - kc))
        rows = [("R", "full", "Sen tajribali SMM mutaxassisisan."), ("K", "dashed", "Kontekst")]
        composer(c, t, 250, 1480, W - 500, rows, size=72, a=kc * a)
        kk = ease_out(prog(t, K_INTO + 0.4, 0.4))
        if kk > 0:
            s = 72 * 1.32
            chip(c, "K", 250 + 64, 1480 + 70 + int(72 * 1.66), s, "live", kk * kc * a)
        c.restore()
    c.restore()


def page_change(c, t, t0, old_letter, new_letter, draw_old, draw_new):
    """one letter page drifts into the next: the gradient cross-fades, the giant letters glide past each other,
    the navigator's white tile slides, the old content leaves left with a blur, the new one arrives from the right"""
    k = ease_in_out(prog(t, t0, TR_PAGE))
    page_bg(c, t)
    if k < 1:
        giant_letter(c, t, old_letter, 1 - k, -900 * k)
    if k > 0:
        giant_letter(c, t, new_letter, k, 900 * (1 - k))
    navigator(c, lerp(NAV_POS[old_letter], NAV_POS[new_letter], k))
    draw_grain(c, 0.06)
    if k < 1:
        soft_layer(c, 1 - k, 18 * k)
        draw_old(c, -500 * k)
        c.restore()
    draw_new(c, 420 * (1 - ease_out(prog(t, t0 + 0.15, TR_PAGE))), ease_out(prog(t, t0 + 0.15, TR_PAGE)))


def draw_ksec(c, src, t):
    page_change(c, t, K_WIPE, "R", "K", lambda cc, dx: rs_content(cc, src, t, 1.0, dx), lambda cc, dx, a: k_content(cc, t, a, dx))


def draw_ksec_out(c, src, t):
    draw_ksec(c, src, t)
    video_back(c, src, t, K_OUT, K_OUT + TR_BACK)


# ---------------------------------------------------------------- more information (face)
B_LIST = [("map-pin", "Joy"), ("users", "Mijozlar"), ("target", "Maqsad")]


def draw_bulb(c, t):
    k = presence(t, B_IN, B_OUT, 0.7, 0.45)
    if k <= 0:
        return
    placed(c, 3000, 640 + float_y(t, 0.4), k)
    glass(c, -700, -420, 1400, 840, 70, "milk", k)
    fade = 1 - 0.5 * smooth(prog(t, B_ON + 0.25, 0.4))
    for j, ((icon_name, label), t0) in enumerate(zip(B_LIST, B_CHIPS)):
        kc = ease_out(prog(t, t0, 0.5))
        if kc <= 0:
            continue
        y = -250 + j * 240
        w_ = text_w(label, 74, 550) + 230
        c.save()
        c.translate(-380 - 40 * (1 - kc), y)
        c.drawRRect(rrect(-w_ / 2, -78, w_, 156, 78), paint(WHITE, 0.88 * kc * k * fade))
        icon(c, icon_name, -w_ / 2 + 92, 0, 74, BLUE, kc * k * fade, sw=1.9)
        text(c, label, -w_ / 2 + 160, 26, 74, INK, kc * k * fade, wght=550)
        c.restore()
    fill = sum(0.3 * ease_out(prog(t, t0, 0.5)) for t0 in B_CHIPS) + 0.1 * ease_out(prog(t, B_ON, 0.5))
    cx, cy, r = 330, 0, 250
    c.drawCircle(cx, cy, r, stroke(INK, 30, 0.08 * k))
    pth = skia.Path()
    pth.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), -90, 360 * fill)
    rp = stroke(BLUE, 30, k)
    rp.setShader(skia.GradientShader.MakeSweep(cx, cy, [col(BLUE_L, k), col(BLUE, k), col(BLUE_L, k)]))
    c.drawPath(pth, rp)
    on = ease_out(prog(t, B_ON, 0.5))
    if on > 0:
        c.drawCircle(cx, cy, 150 * lerp(0.7, 1.0, on), paint(WARM, 0.22 * on * k))
    icon(c, "lightbulb", cx, cy, 230, mixc(GREY_2, BLUE, on), k, sw=1.6)
    c.restore()


# ---------------------------------------------------------------- K example: the pull-back onto the map
MAP = (720, 650, 2400, 920)
PIN = (1920, 1130)


def draw_map(c, a):
    mx, my, mw, mh = MAP
    glass(c, mx, my, mw, mh, 60, "clear", a, blur=True)
    c.save()
    c.clipRRect(rrect(mx, my, mw, mh, 60), skia.ClipOp.kIntersect, True)
    rng = np.random.default_rng(3)
    for i in range(6):
        yy = my + 90 + i * 150 + rng.uniform(-20, 20)
        c.drawLine(mx, yy, mx + mw, yy + rng.uniform(-50, 50), stroke(WHITE, 7 if i % 3 else 14, 0.14 * a))
    for i in range(10):
        xx = mx + 90 + i * 240 + rng.uniform(-20, 20)
        c.drawLine(xx, my, xx + rng.uniform(-70, 70), my + mh, stroke(WHITE, 7 if i % 4 else 14, 0.14 * a))
    river = skia.Path()
    river.moveTo(mx - 50, my + mh * 0.78)
    river.cubicTo(mx + mw * 0.3, my + mh * 0.58, mx + mw * 0.55, my + mh * 1.02, mx + mw + 50, my + mh * 0.64)
    c.drawPath(river, stroke(WHITE, 64, 0.12 * a))
    c.restore()
    glass(c, mx + 60, my + 60, 430, 124, 62, "milk", a, blur=False)
    icon(c, "map-pin", mx + 128, my + 122, 66, BLUE, a, sw=1.9)
    text(c, "Toshkent", mx + 180, my + 144, 60, INK, a, wght=560)


def ke_content(c, t, a=1.0, dx=0.0):
    c.save()
    c.translate(dx, 0)
    km = ease_in_out(prog(t, KE_MAP, 0.9))
    zoom = lerp(3.0, 1.0, km)
    cx, cy = PIN
    c.save()
    c.translate(cx, cy)
    c.scale(zoom, zoom)
    c.translate(-cx, -cy)
    am = ease_out(prog(t, KE_MAP + 0.1, 0.6))
    if am > 0:
        draw_map(c, am * a)
    kcafe = ease_in_out(prog(t, KE_CAFE, 0.6))
    r_pin = lerp(190, 112, kcafe)
    c.drawCircle(cx, cy + 12, r_pin + 6, paint((0, 0, 0), 0.20 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22)))
    c.drawCircle(cx, cy, r_pin, paint(WHITE, a))
    icon(c, "coffee", cx, cy, r_pin * 1.08, BLUE, a, sw=1.8)
    kp = ease_out(prog(t, KE_CAFE + 0.15, 0.6))
    if kp > 0:
        c.save()
        c.translate(cx + 190 + 40 * (1 - kp), cy - 300)
        glass(c, 0, 0, 840, 270, 54, "milk", kp * a, blur=False)
        text(c, "Kichik kofexona", 70, 112, 66, INK, kp * a, wght=600)
        text(c, "★ 4,9  ·  Toshkent", 70, 200, 52, GREY, kp * a, wght=500)
        c.restore()
    for j, (name, ddx, ddy) in enumerate((("graduation-cap", -330, -90), ("backpack", -230, 230), ("laptop", 250, 240))):
        k = ease_out(prog(t, KE_STUD + 0.08 * j, 0.55))
        if k > 0:
            icon_tile(c, name, cx + ddx, cy + ddy + 30 * (1 - k), 200, "clear", k * a, accent=WHITE)
    c.restore()
    kc = ease_out(prog(t, KE_COMP, 0.6))
    if kc > 0:
        c.save()
        c.translate(0, 200 * (1 - kc))
        rows = [("R", "full", "Sen tajribali SMM mutaxassisisan."), ("K", "typing", KE_WORDS)]
        composer(c, t, 250, 1640, W - 500, rows, size=66, oks={"K": KE_OK}, a=kc * a)
        c.restore()
    text(c, "Kontekst", 250, 560, 240, WHITE, a, wght=620, shadow=0.1)
    c.restore()


def draw_kex(c, src, t):
    page_bg(c, t)
    giant_letter(c, t, "K")
    draw_grain(c, 0.06)
    ke_content(c, t, ease_out(prog(t, KE_IN, 0.6)))
    navigator(c, NAV_POS["K"])
    video_away(c, src, t, KE_IN)


# ---------------------------------------------------------------- I: Instruksiya
def i_content(c, t, a=1.0, dx=0.0):
    c.save()
    c.translate(dx, 0)
    word = WORDS["I"]
    big = min(640, 3000 / (text_w(word, 100, 620) / 100))
    if t < I_REST[0]:
        k = ease_out(prog(t, I_CURSOR, 0.4))
        if k > 0:
            wbig = text_w(word, big, 620)
            x = 1920 - wbig / 2 + text_w("I", big, 620) / 2
            hgt = big * 0.74
            blink = 0.35 + 0.65 * caret_alpha(t - I_CURSOR) if t < I_REST[0] - 0.15 else 1.0
            aa = a * k * blink
            c.drawRRect(rrect(x - 18, 1180 - hgt, 36, hgt, 18), paint(WHITE, aa))
            for yy in (1180 - hgt - 6, 1180 - 30):
                c.drawRRect(rrect(x - 96, yy, 192, 36, 18), paint(WHITE, aa))
    else:
        section_title(c, t, "I", I_REST[0] - 0.25, I_REST, I_DOCK, a)
    k = ease_out(prog(t, I_TASK, 0.6))
    if k > 0:
        c.save()
        c.translate(1920, 1250 + 50 * (1 - k) + float_y(t, 0.2))
        glass(c, -1100, -360, 2200, 720, 80, "clear", k * a, blur=False)
        c.drawCircle(-800, 0, 190, paint(WHITE, 0.95 * k * a))
        icon(c, "clipboard-list", -800, 0, 220, BLUE, k * a, sw=1.5)
        text(c, "Vazifa", -520, -40, 170, WHITE, k * a, wght=620)
        c.drawRRect(rrect(-520, 70, 130, 130, 34), stroke(WHITE, 8, 0.6 * k * a))
        c.drawRRect(rrect(-340, 116, 1100, 40, 20), paint(WHITE, 0.25 * k * a))
        c.restore()
    c.restore()


def draw_isec(c, t):
    page_change(c, t, I_WIPE, "K", "I", lambda cc, dx: ke_content(cc, t, 1.0, dx), lambda cc, dx, a: i_content(cc, t, a, dx))


def draw_isec_out(c, src, t):
    draw_isec(c, t)
    video_back(c, src, t, I_OUT, I_OUT + TR_BACK)


# ---------------------------------------------------------------- write / draw / build (face)
PILL = (1170, 1480, 1500, 220)


def draw_tools(c, t):
    k = presence(t, Q_IN, TOOLS[0][1], 0.6, 0.4)
    if k > 0:
        placed(c, 3020, 500, k)
        glass(c, -120, -120, 240, 240, 120, "milk", k)
        ctext(c, "?", 0, 60, 170, INK, k, wght=600)
        c.restore()
    for j, (name, t0, (x, y)) in enumerate(TOOLS):
        ki = ease_in_out(prog(t, TOOLS_INTO + 0.07 * j, 0.55))
        k = ease_out(prog(t, t0, 0.7))
        if k <= 0:
            continue
        if ki <= 0:
            c.save()
            c.translate(x, y + 50 * (1 - k) + float_y(t, j * 1.3))
            glass(c, -210, -210, 420, 420, 120, "milk", k)
            icon(c, name, 0, 0, 230, INK, k, sw=1.5)
            c.restore()
        elif ki < 1:
            tx, ty = PILL[0] + 130, PILL[1] + PILL[3] / 2
            s = lerp(1, 0.2, ki)
            c.save()
            c.translate(lerp(x, tx, ki), lerp(y, ty, ki))
            c.scale(s, s)
            aa = 1 - smooth(clamp((ki - 0.6) / 0.4))
            glass(c, -210, -210, 420, 420, 120, "milk", aa, blur=False)
            icon(c, name, 0, 0, 230, INK, aa, sw=1.5)
            c.restore()
    kp = ease_out(prog(t, PILL_IN, 0.6))
    if kp > 0:
        x, y, w, h = PILL
        c.save()
        c.translate(0, 120 * (1 - kp))
        glass(c, x, y, w, h, h / 2, "milk", kp)
        lit = ease_out(prog(t, TOOLS_INTO + 0.35, 0.3))
        s = 72 * 1.32
        chip(c, "I", x + 62, y + (h - s) / 2, s, "live" if lit > 0.5 else "empty", kp, light=True)
        text(c, "Instruksiya …", x + 62 + s + 40, y + h / 2 + 28, 80, INK, (0.4 + 0.3 * lit) * kp, wght=500)
        c.restore()


# ---------------------------------------------------------------- I example: the pill opens into the prompt box
IE_BOX = (300, 980, 3240)
IE_SIZE = 96


def ie_content(c, t, a=1.0, dx=0.0, grow=1.0):
    c.save()
    c.translate(dx, 0)
    text(c, "Instruksiya", 250, 560, 240, WHITE, a * smooth(grow), wght=620, shadow=0.1)
    rows = [("R", "full", "Sen tajribali SMM mutaxassisisan."), ("K", "full", "Toshkentda kichik kofexonam bor va mijozlarim talabalar."),
            ("I", "typing", IE_WORDS)]
    x, y, w = IE_BOX
    mid = 330
    s = lerp(PILL[2] / w, 1.0, grow)
    px, py = PILL[0] + PILL[2] / 2, PILL[1] + PILL[3] / 2
    cx, cy = lerp(px, x + w / 2, grow), lerp(py, y + mid, grow)
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.translate(-(x + w / 2), -(y + mid))
    composer(c, t, x, y, w, rows, size=IE_SIZE, oks={"I": IE_OK}, a=a)
    ki = ease_out(prog(t, IE_IG, 0.5))
    if ki > 0:
        row_y = y + 70 + 2 * int(IE_SIZE * 1.66) + IE_SIZE * 1.32 / 2
        icon(c, "instagram", x + w - 300, row_y, 110 * lerp(0.7, 1, ki), WHITE, ki * a, sw=1.8)
    c.restore()
    c.restore()


def draw_iex(c, src, t):
    k = ease_in_out(prog(t, IE_IN, 0.85))
    if k >= 1:
        page_bg(c, t)
        giant_letter(c, t, "I")
        navigator(c, NAV_POS["I"])
        draw_grain(c, 0.06)
        ie_content(c, t)
        return
    # the page opens as a circle from the pill under his chin; the pill becomes the box
    draw_video(c, src)
    draw_tools(c, t)
    px, py = PILL[0] + PILL[2] / 2, PILL[1] + PILL[3] / 2
    c.save()
    pth = skia.Path()
    pth.addCircle(px, py, lerp(0, 4300, k))
    c.clipPath(pth, skia.ClipOp.kIntersect, True)
    page_bg(c, t)
    giant_letter(c, t, "I", k)
    navigator(c, NAV_POS["I"], k)
    draw_grain(c, 0.06)
    ie_content(c, t, 1.0, 0.0, k)
    c.restore()


# ---------------------------------------------------------------- F: Format
CARD_F = (1240, 560, 1360)


def f_layout(form, long_):
    W_ = CARD_F[2]
    if form == "skel":
        return [(80, 90, 900, 70, "bar"), (80, 210, 700, 46, "line")]
    if form == "para":
        return [(80, 90, 900, 70, "bar")] + [(80, 220 + i * 80, (W_ - 160) * (0.72 if i == 5 else 1), 40, "line") for i in range(6)]
    if form == "list":
        els = [(80, 90, 900, 70, "bar")]
        for i in range(5):
            els += [(80, 230 + i * 110, 40, 40, "dot"), (150, 230 + i * 110, (W_ - 230) * (0.9 - 0.1 * (i % 2)), 40, "line")]
        return els
    if form == "table":
        els = [(80, 90, 900, 70, "bar")]
        cw = (W_ - 160 - 2 * 30) / 3
        for r_ in range(4):
            for c_ in range(3):
                els.append((80 + c_ * (cw + 30), 220 + r_ * 120, cw, 90, "cell"))
        return els
    n = 8 if long_ else 4
    return [(0, 0, W_, 760, "img")] + [(80, 820 + i * 70, (W_ - 160) * (0.6 if i == n - 1 else 1), 34, "line") for i in range(n)]


def f_height(form, long_):
    return {"skel": 340, "para": 760, "list": 860, "table": 760, "post": 820 + (8 if long_ else 4) * 70 + 40}[form]


def f_state(t):
    seq = [(F_MORPH, "skel")] + F_FORMS
    cur, t_cur, prev = "skel", F_MORPH, None
    for tt, form in seq:
        if t >= tt:
            prev, cur, t_cur = cur, form, tt
    k = ease_in_out(prog(t, t_cur, 0.3)) if prev else 1.0
    a_els, b_els = f_layout(prev or cur, True), f_layout(cur, True)
    if cur == "post":
        kl = ease_in_out(prog(t, F_SHORT, 0.4))
        b_short, b_long = f_layout("post", False), f_layout("post", True)
        b_els = [b_long[i] if i >= len(b_short) else tuple(lerp(p, q, kl) for p, q in zip(b_long[i][:4], b_short[i][:4])) + (b_long[i][4],)
                 for i in range(len(b_long))]
        b_els = [(e[0], e[1], e[2], e[3] * (1 - kl) if i >= len(b_short) else e[3], e[4]) for i, e in enumerate(b_els)]
    n = max(len(a_els), len(b_els))
    out = []
    eb_prev = b_els[0]
    for i in range(n):
        ea = a_els[i] if i < len(a_els) else (a_els[-1][0], a_els[-1][1], 0, 0, a_els[-1][4])
        eb = b_els[i] if i < len(b_els) else (eb_prev[0], eb_prev[1], 0, 0, eb_prev[4])
        eb_prev = eb
        out.append((tuple(lerp(p, q, k) for p, q in zip(ea[:4], eb[:4])), eb[4] if k > 0.5 else ea[4]))
    ha = f_height(prev or cur, True)
    hgt = lerp(ha, f_height(cur, True), k)
    if cur == "post":
        hgt = lerp(f_height("post", True), f_height("post", False), ease_in_out(prog(t, F_SHORT, 0.4)))
        if prev and t < t_cur + 0.3:
            hgt = lerp(ha, f_height("post", True), k)
    return out, hgt


def draw_answer_card(c, t, x, y, s=1.0, a=1.0):
    els, hgt = f_state(t)
    w_ = CARD_F[2]
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    glass(c, 0, 0, w_, hgt, 60, "clear", a, blur=False)
    c.save()
    c.clipRRect(rrect(0, 0, w_, hgt, 60), skia.ClipOp.kIntersect, True)
    for (ex, ey, ew, eh), kind in els:
        if ew < 2 or eh < 2:
            continue
        if kind == "img":
            c.drawRect(skia.Rect.MakeXYWH(ex, ey, ew, eh), warm_paint(ex, ey, ex + ew, ey + eh, 0.85 * a))
            icon(c, "coffee", ex + ew / 2, ey + eh / 2, min(ew, eh) * 0.5, WHITE, a, sw=1.4)
        elif kind == "bar":
            c.drawRRect(rrect(ex, ey, ew, eh, eh / 2), paint(WHITE, 0.92 * a))
        elif kind == "dot":
            c.drawCircle(ex + ew / 2, ey + eh / 2, ew / 2, paint(WARM, a))
        elif kind == "cell":
            c.drawRRect(rrect(ex, ey, ew, eh, 18), paint(WHITE, 0.22 * a))
        else:
            c.drawRRect(rrect(ex, ey, ew, eh, eh / 2), paint(WHITE, 0.42 * a))
    c.restore()
    c.restore()
    return hgt * s


def draw_switch(c, t, x, y, w, a=1.0):
    k = ease_out(prog(t, F_SWITCH, 0.5))
    if k <= 0:
        return
    a *= k
    seg_w = w / 3
    glass(c, x, y, w, 150, 75, "clear", a, blur=False)
    pos = lerp(2, 0, ease_in_out(prog(t, F_SHORT, 0.4)))
    kx = x + 10 + pos * seg_w
    c.drawRRect(rrect(kx, y + 10, seg_w - 20, 130, 65), paint(WHITE, 0.96 * a))
    for i, o in enumerate(["Qisqa", "Oʻrta", "Uzun"]):
        on = clamp(1 - abs(pos - i))
        ctext(c, o, x + seg_w * (i + 0.5), y + 98, 66, mixc(WHITE, BLUE, on), a, wght=600)


def f_strokes():
    word = WORDS["F"]
    size = min(640, 3000 / (text_w(word, 100, 620) / 100))
    x0 = 1920 - text_w(word, size, 620) / 2
    b = glyph_path("F", size, 620).getBounds()
    l, tp, r, bt = x0 + b.left(), 1180 + b.top(), x0 + b.right(), 1180 + b.bottom()
    w_, h_ = r - l, bt - tp
    return [(l, tp, w_ * 0.30, h_), (l, tp, w_, h_ * 0.17), (l, tp + h_ * 0.44, w_ * 0.88, h_ * 0.16)]


REF = (3150, 1690)


def draw_reference(c, cx, cy, s=1.0, a=1.0):
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    text(c, "Referens", -300, -440, 76, WHITE, a, wght=600)
    glass(c, -300, -390, 600, 760, 40, "milk", a, blur=False)
    c.drawRect(skia.Rect.MakeXYWH(-300, -330, 600, 480), warm_paint(-300, -330, 300, 150, a))
    icon(c, "coffee", 0, -90, 230, WHITE, a, sw=1.4)
    c.drawCircle(-250, -360, 16, paint(BLUE, a))
    c.drawRRect(rrect(-220, -372, 200, 24, 12), paint(INK, 0.15 * a))
    for i in range(3):
        c.drawRRect(rrect(-250, 190 + i * 52, 500 * (0.7 if i == 2 else 1), 26, 13), paint(INK, 0.14 * a))
    c.restore()


def f_rows():
    return [("R", "full", "Sen tajribali SMM mutaxassisisan."), ("K", "full", "Toshkentda kichik kofexonam bor va mijozlarim talabalar."),
            ("I", "full", "Yangi kofe taʼmi uchun Instagram post yozib ber."), ("F", "typing", F_ROW)]


def f_content(c, t, a=1.0, dx=0.0, comp=True):
    c.save()
    c.translate(dx, 0)
    km = ease_in_out(prog(t, F_MORPH, 0.7))
    # the title's own F hands over to the copy that becomes the layout, and comes back once docked
    section_title(c, t, "F", F_TITLE, F_REST, F_MORPH, a, initial_a=1 - math.sin(math.pi * km) if 0 < km < 1 else 1.0)
    kc = ease_in_out(prog(t, F_COMP, 0.7))
    if 0 < km < 1:
        cx, cy, cw = CARD_F
        targets = [(cx, cy, cw, 340), (cx + 80, cy + 90, 900, 70), (cx + 80, cy + 210, 700, 46)]
        for j, (src_r, dst_r) in enumerate(zip(f_strokes(), targets)):
            x, y, w_, h_ = (lerp(p, q, km) for p, q in zip(src_r, dst_r))
            aa = a * (lerp(1.0, 0.92, km) if j else lerp(1.0, 0.18, km))
            c.drawRRect(rrect(x, y, w_, h_, lerp(4, 60 if j == 0 else h_ / 2, km)), paint(WHITE, aa))
    if km >= 1:
        s = lerp(1.0, 0.62, kc)
        x = lerp(CARD_F[0], 2560, kc)
        y = lerp(CARD_F[1], 300, kc)
        hgt = draw_answer_card(c, t, x, y, s, a)
        draw_switch(c, t, x, y + hgt + 50 * s, CARD_F[2] * s, a)
    if kc > 0 and comp:
        c.save()
        c.translate(0, 800 * (1 - kc))
        composer(c, t, 250, 900, 2160, f_rows(), size=66, attach=(prog(t, F_ATTACH + 0.35, 0.4), "referens.jpg"), a=a)
        c.restore()
    kr = ease_out(prog(t, F_REF, 0.6))
    if kr > 0:
        ka = ease_in_out(prog(t, F_ATTACH, 0.5))
        if ka < 1:
            tx, ty = 250 + 64 + 120, 900 + 70 + 4 * int(66 * 1.66) + 80
            cx = lerp(REF[0] + 500 * (1 - kr), tx, ka)
            cy = lerp(REF[1], ty, ka)
            draw_reference(c, cx, cy, lerp(0.85, 0.12, ka), kr * a * (1 - smooth(clamp((ka - 0.7) / 0.3))))
    c.restore()


def draw_fsec(c, t):
    page_change(c, t, F_WIPE, "I", "F", lambda cc, dx: ie_content(cc, t, 1.0, dx), lambda cc, dx, a: f_content(cc, t, a, dx))


# ---------------------------------------------------------------- payoff (frost)
POST = (2280, 150, 1220)
PY_ROWS = [("R", "full", "Sen tajribali SMM mutaxassisisan."), ("K", "full", "Toshkentda kichik kofexonam bor va mijozlarim talabalar."),
           ("I", "full", "Yangi kofe taʼmi uchun Instagram post yozib ber."), ("F", "full", "Post shaklida, 5 qatordan oshmasin, uslubi — referensdagidek.")]


def heart(c, x, y, s, rgb, a):
    p = skia.Path()
    p.moveTo(x, y + s * 0.35)
    p.cubicTo(x - s * 0.9, y - s * 0.25, x - s * 0.35, y - s * 0.85, x, y - s * 0.35)
    p.cubicTo(x + s * 0.35, y - s * 0.85, x + s * 0.9, y - s * 0.25, x, y + s * 0.35)
    p.close()
    c.drawPath(p, paint(rgb, a))


def draw_post(c, t, x, y, w):
    k = ease_out(prog(t, PY_POST, 0.6))
    if k <= 0:
        return
    c.save()
    c.translate(0, 120 * (1 - k))
    hdr, img = 170, w
    hgt = hdr + img + 520
    rr = rrect(x, y, w, hgt, 50)
    sh = skia.RRect(rr)
    sh.offset(0, 36)
    c.drawRRect(sh, paint((0, 0, 0), 0.16 * k, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 70)))
    c.drawRRect(rr, paint(WHITE, k))
    c.drawCircle(x + 90, y + 85, 54, warm_paint(x + 36, y + 31, x + 144, y + 139, k))
    icon(c, "coffee", x + 90, y + 87, 62, WHITE, k, sw=1.8)
    text(c, "kofexona_toshkent", x + 170, y + 80, 54, INK, k, wght=600)
    text(c, "Toshkent", x + 170, y + 136, 44, GREY, k, wght=500)
    for i in range(3):
        c.drawCircle(x + w - 120 + i * 30, y + 85, 8, paint(INK, k))
    ki = ease_out(prog(t, PY_IMG, 0.6))
    iy = y + hdr
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x, iy, w, img))
    c.drawRect(skia.Rect.MakeXYWH(x, iy, w, img), paint((238, 236, 242), k))
    if ki > 0:
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeLinear([skia.Point(x, iy), skia.Point(x + w, iy + img)],
                                                   [col((255, 196, 150), k * ki), col(WARM, k * ki), col(WARM_2, k * ki)]))
        c.drawRect(skia.Rect.MakeXYWH(x, iy, w, img), g)
        icon(c, "coffee", x + w / 2, iy + img / 2 - 40, lerp(460, 560, ki), WHITE, k * ki, sw=1.3)
        tag = "Yangi taʼm"
        tw_ = text_w(tag, 92, 650) + 110
        glass(c, x + 60, iy + img - 210, tw_, 140, 70, "clear", k * ki, blur=False)
        text(c, tag, x + 115, iy + img - 110, 92, WHITE, k * ki, wght=650)
    c.restore()
    ay = iy + img + 90
    kl = ease_out(prog(t, PY_LIKES, 0.6))
    hs = 46 * (1 + 0.25 * math.sin(math.pi * prog(t, PY_LIKES, 0.35)))
    if kl > 0:
        heart(c, x + 100, ay, hs, RED, k)
    else:
        icon(c, "heart", x + 100, ay, 96, INK, k, sw=2.0)
    icon(c, "message-circle", x + 230, ay, 96, INK, k, sw=2.0)
    icon(c, "send", x + 360, ay, 96, INK, k, sw=2.0)
    likes = int(round(1248 * kl))
    text(c, f"{likes:,}".replace(",", " ") + " ta yoqtirish", x + 60, ay + 130, 54, INK, k, wght=600)
    cap = "Yangi taʼm keldi! Darsdan keyin bir chashka — talabalarga −10%."
    shown = int(len(cap) * prog(t, PY_IMG + 0.05, 0.5))
    lines, cur = [], ""
    for word in cap[:shown].split(" "):
        if text_w(cur + " " + word, 50) > w - 140 and cur:
            lines.append(cur)
            cur = word
        else:
            cur = (cur + " " + word).strip()
    lines.append(cur)
    yy = ay + 215
    for ln in lines[:2]:
        text(c, ln, x + 60, yy, 50, INK, k, wght=450)
        yy += 66
    kh = ease_out(prog(t, PY_IMG + 0.45, 0.4))
    if kh > 0:
        text(c, "#kofe #toshkent #talabalar", x + 60, yy, 50, BLUE, k * kh, wght=500)
    for j in range(5):
        hk = prog(t, PY_LIKES + 0.07 * j, 0.9)
        if 0 < hk < 1:
            heart(c, x + 100 + (j - 2) * 34 + math.sin(hk * 6 + j) * 30, ay - 80 - hk * 520, 34 * (1 - 0.3 * hk), RED, (1 - hk) * k)
    badge(c, x + w - 30, y + 30, 86, t, PY_OK, True)
    c.restore()


def payoff_content(c, t, a=1.0, dx=0.0):
    c.save()
    c.translate(dx, 0)
    # the same prompt box carries over from the F page: it glides to the centre, is sent, then makes room for the post
    k1 = ease_in_out(prog(t, PY_IN, 0.55))
    kmove = ease_in_out(prog(t, PY_SEND + 0.12, 0.6))
    s = lerp(1.0, 0.82, kmove)
    x0 = lerp(lerp(250, 840, k1), 220, kmove)
    y0 = lerp(lerp(900, 640, k1), 760, kmove)
    press = math.sin(math.pi * prog(t, PY_SEND, 0.25))
    c.save()
    c.translate(x0, y0)
    c.scale(s, s)
    hgt = composer(c, t, 0, 0, 2160, PY_ROWS, size=66, attach=(1.0, "referens.jpg"), send_press=press, a=a, light=True, blur=False)
    c.restore()
    kcur = ease_out(prog(t, PY_SEND - 0.35, 0.35))
    if kcur > 0 and t < PY_SEND + 0.6:
        bx, by = x0 + (2160 - 130) * s, y0 + (hgt - 120) * s
        cursor(c, lerp(bx + 420, bx, kcur), lerp(by + 340, by, kcur), 1.0, press, a * (1 - smooth(prog(t, PY_SEND + 0.3, 0.3))))
    draw_post(c, t, *POST)
    c.restore()


def draw_payoff(c, t):
    k = ease_in_out(prog(t, PY_IN, TR_PAGE))
    page_bg(c, t)
    if k < 1:
        giant_letter(c, t, "F", 1 - k, -900 * k)
        navigator(c, NAV_POS["F"], 1 - k)
    navigator(c, 0, k, light=True, all_lit=True)
    draw_grain(c, 0.05)
    if k < 1:
        soft_layer(c, 1 - k, 10 * k)
        f_content(c, t, 1.0, 0.0, comp=False)
        c.restore()
    payoff_content(c, t, 1.0, 0.0)


def draw_payoff_out(c, src, t):
    draw_payoff(c, t)
    video_back(c, src, t, PY_OUT, PY_OUT + TR_BACK)


# ---------------------------------------------------------------- "you don't need a smart model" (face)
def draw_model(c, t):
    k = presence(t, M_IN, M_OUT, 0.7, 0.4)
    if k <= 0:
        return
    label = "Eng aqlli model"
    w_ = text_w(label, 80, 560) + 330
    dim = ease_in_out(prog(t, M_STRIKE + 0.1, 0.4))
    shake = 12 * math.sin((t - M_STRIKE) * 34) * math.exp(-max(0.0, t - M_STRIKE) * 6) if t > M_STRIKE else 0.0
    placed(c, 830 + shake, 820 + float_y(t, 0.5), k)
    aa = k * lerp(1, 0.6, dim)
    glass(c, -w_ / 2, -100, w_, 200, 100, "milk", k)
    icon(c, "crown", -w_ / 2 + 110, -4, 96, INK, aa, sw=1.7)
    text(c, label, -w_ / 2 + 200, 28, 80, INK, aa, wght=560)
    ch = skia.Path()
    ch.moveTo(w_ / 2 - 100, -14)
    ch.lineTo(w_ / 2 - 76, 12)
    ch.lineTo(w_ / 2 - 52, -14)
    c.drawPath(ch, stroke(INK, 9, aa))
    ks = ease_out(prog(t, M_STRIKE, 0.3))
    if ks > 0:
        x0, x1 = -w_ / 2 + 40, w_ / 2 - 40
        c.drawLine(x0, 4, lerp(x0, x1, ks), 4 - 8 * ks, stroke(RED, 16, k))
    c.restore()


# ---------------------------------------------------------------- the end card
def end_content(c, t, a=1.0):
    order = dict(zip("RKIF", E_FILL))
    for i, ch in enumerate("FIKR"):
        cx = LX_BIG[ch]
        f = font(L_BIG * 0.92, 640)
        wch = f.measureText(ch)
        base = L_BASE_BIG - 120
        c.drawString(ch, cx - wch / 2, base, f, blue_paint(cx - wch / 2, base - L_BIG * 0.66, cx + wch / 2, base, a))
        kw = ease_out(prog(t, order[ch], 0.6))
        if kw > 0:
            ctext(c, WORDS[ch], cx, base + 200 + 30 * (1 - kw), 110, INK, kw * a, wght=600)
        else:
            c.drawRRect(rrect(cx - 260, base + 100, 520, 130, 40), stroke(INK, 4, 0.18 * a, PathEffect=skia.DashPathEffect.Make([18, 14], 0)))
    st, _ = typed(E_SUB, t)
    if st:
        ctext(c, st, 1920 - 70, 1840, 116, INK, a, wght=600)
    badge(c, 1920 - 70 + text_w("= toʻgʻri koʻrsatma", 116, 600) / 2 + 150, 1800, 84, t, E_OK, True, a)


def draw_end(c, src, t):
    k = ease_in_out(prog(t, E_IN, 0.7))
    if k < 1:
        draw_video(c, src)
        draw_model(c, t)
    c.save()
    dy = H * (1 - k)
    if k < 1:
        c.drawRect(skia.Rect.MakeXYWH(0, dy - 40, W, 80), paint((0, 0, 0), 0.22, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60)))
    c.translate(0, dy)
    c.clipRect(skia.Rect.MakeWH(W, H))
    page_bg(c, t)
    draw_grain(c, 0.05)
    end_content(c, t)
    c.restore()


# ---------------------------------------------------------------- the frame
FACE_SPANS = [(0.0, P_IN), (FACE2, T_OPEN), (R_OUT + TR_BACK, RS_IN), (K_OUT + TR_BACK, KE_IN), (I_OUT + TR_BACK, IE_IN),
              (PY_OUT + TR_BACK, E_IN)]
OVERLAY_SPANS = [(H_90, H_OUT + 0.5), (H2_PILL, H2_ONE_OUT + 0.5), (T_PANEL, T_OPEN), (TONE_IN, TONE_OUT + 0.5), (B_IN, B_OUT + 0.5),
                 (Q_IN, IE_IN), (M_IN, M_OUT + 0.45)]


def is_face(t):
    return any(a <= t < b for a, b in FACE_SPANS)


def face_has_overlay(t):
    return any(a <= t < b for a, b in OVERLAY_SPANS)


def overlays_face(c, src, t):
    if t < P_IN:
        draw_hook(c, t)
    elif FACE2 <= t < T_OPEN:
        if t >= T_PANEL:
            draw_fikr_face(c, src, t)
        else:
            draw_h2(c, t)
    elif t < RS_IN:
        draw_tone(c, t)
    elif t < KE_IN:
        draw_bulb(c, t)
    elif t < IE_IN:
        draw_tools(c, t)
    else:
        draw_model(c, t)


def scene(c, src, t):
    if is_face(t):
        draw_video(c, src)
        overlays_face(c, src, t)
    elif t < FACE2:
        draw_problem(c, src, t)
    elif t < T_OPEN_END:
        draw_fikr_face(c, src, t)
    elif t < T_DIVE_END:
        draw_fikr_page(c, t)
    elif t < R_OUT:
        draw_rsec(c, t)
    elif t < R_OUT + TR_BACK:
        draw_rsec_out(c, src, t)
    elif t < K_WIPE:
        draw_rsplit(c, src, t)
    elif t < K_OUT:
        draw_ksec(c, src, t)
    elif t < K_OUT + TR_BACK:
        draw_ksec_out(c, src, t)
    elif t < I_WIPE:
        draw_kex(c, src, t)
    elif t < I_OUT:
        draw_isec(c, t)
    elif t < I_OUT + TR_BACK:
        draw_isec_out(c, src, t)
    elif t < F_WIPE:
        draw_iex(c, src, t)
    elif t < PY_IN:
        draw_fsec(c, t)
    elif t < PY_OUT:
        draw_payoff(c, t)
    elif t < PY_OUT + TR_BACK:
        draw_payoff_out(c, src, t)
    else:
        draw_end(c, src, t)


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a <= t < b:
            n = max(n, k)
    return n


SEG_EDGES = [P_IN, FACE2, T_OPEN, T_OPEN_END, T_DIVE_END, R_OUT, R_OUT + TR_BACK, RS_IN, K_WIPE, K_OUT, K_OUT + TR_BACK, KE_IN,
             I_WIPE, I_OUT, I_OUT + TR_BACK, IE_IN, F_WIPE, PY_IN, PY_OUT, PY_OUT + TR_BACK, E_IN]


def segment_of(t):
    return sum(1 for e in SEG_EDGES if t >= e)


def render_frame(frame, t, out):
    """frame: H x W x 4 uint8 source; out: same-shape array written in place"""
    if is_face(t) and not face_has_overlay(t):
        out[:] = frame
        return
    src = skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kOpaque_AlphaType)
    surf = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    n = blur_samples(t)
    if n == 1:
        scene(surf.getCanvas(), src, t)
        return
    seg = segment_of(t)
    ts = [t + (k + 0.5) / n * SHUTTER / FPS for k in range(n)]
    ts = [x for x in ts if segment_of(x) == seg] or [t]
    acc = np.zeros((H, W, 4), np.float32)
    for x in ts:
        c = surf.getCanvas()
        c.clear(skia.ColorBLACK)
        scene(c, src, x)
        acc += out
    out[:] = (acc / len(ts) + 0.5).astype(np.uint8)


# ---------------------------------------------------------------- io
def decode_cmd(extra_in=(), extra_out=()):
    # thread caps keep four parallel 4K chunks inside 16 GB (uncapped, the decoders and x264 pushed the Mac into swap)
    return [FFMPEG, "-v", "error", "-threads", "4", *extra_in, "-i", SRC, *extra_out, "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba",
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
    from PIL import ImageDraw, ImageFont
    d = ImageDraw.Draw(sheet)
    fnt = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 30)
    for i, t in enumerate(times):
        sheet.paste(still(t).resize((tw_, th_), Image.LANCZOS), (i % cols * tw_, i // cols * th_))
        x, y = i % cols * tw_, i // cols * th_
        d.rectangle([x, y, x + 110, y + 40], fill="black")
        d.text((x + 6, y + 4), f"{t:.2f}", fill="yellow", font=fnt)
    sheet.save(f"{SP}/prev/{name}.jpg", quality=88)


def full(out_path, f0=0, f1=NFRAMES):
    extra_in = ("-ss", f"{f0 / FPS:.6f}") if f0 > 0 else ()
    dec = subprocess.Popen(decode_cmd(extra_in, ("-frames:v", str(f1 - f0))), stdout=subprocess.PIPE, bufsize=W * H * 4)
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
        if (i - f0) % 60 == 0:
            print(f"  frame {i} ({f0}-{f1})", flush=True)
        i += 1
    enc.stdin.close()
    enc.wait()
    print("frames", i - f0, "->", out_path)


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
        if len(sys.argv) > 4:
            full(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
        else:
            full(sys.argv[2])
