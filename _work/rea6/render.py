"""REA 6 montage v2 (sources/REA/6rea.mp4, 24.56 s, 1920x1080 29.97 fps): install REA, build Ustoz AI, the Ustoz AI ad.

"Keling endi mana shu reverse engineer anything degan MCPni oʻzimizga oʻrnatib olamiz va qanaqadir bitta app yasab
 koʻramiz. Men bu videoda test tariqasida Ustoz AI platformasini yasab koʻrsataman. Agar bilmasangiz, Ustoz AI bu
 yetmishtadan ortiq har xil zamonaviy kasblarni oʻrgatadigan platforma. U yerdan siz sunʼiy intellekt, mobilografiya,
 montaj, grafik dizayn va yana boshqa har xil kasblarni topishingiz mumkin. Pastdagi havola orqali platformani
 oʻzingizga yuklab olsangiz boʻladi."

S00  0.00-0.75   pull back out of the monitor's starburst hub (rea5's dive, mirrored: _work/rea5/render.py)
S01  0.95-4.58   left: a big terminal pops; types `claude mcp add reverse-engineer-anything`; Enter (key bump) on
                 "oʻzimizga"; a progress bar fills; green "connected" + ✓ stamp on "oʻrnatib"; slides out
S02  5.05-15.70  B-roll takeover: the footage pushes up and the blue paper comes up from the bottom ("bitta app");
                 a big phone rises into the centre and stays still (only the paper drifts); empty app builds;
                 Ustoz AI splash at 8.00; the user's Ustoz AI recording plays from 8.65; on "Ustoz AI" (11.41) the
                 phone slides left and a Duolingo-style "70+" counts up on the right ("yetmishtadan ortiq");
                 on "U yerdan" the takeover pushes back down and the footage returns
S03  16.11-21.58 one profession per word, around the head (bigger, less grid-like): AI = fanned card stack (ChatGPT,
                 Gemini, Claude), camera, video edit, Photoshop; a wave on "kasblarni"; out
S04  21.72-end   the Ustoz AI app icon pops centred below the chin, chevrons point down to the link; on "yuklab
                 olsangiz" the icon fills with green (white logo); a bounce on "boʻladi"; holds to the end
v1 (side phone, ring download): render_v1.py

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4  |  render.py info
"""
import importlib.util
import math
import os
import subprocess
import sys

import numpy as np
import skia
from PIL import Image, ImageDraw

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
SRC = f"{ROOT}/sources/REA/6rea.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1920, 1080
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 736
END = NFRAMES / FPS

_spec = importlib.util.spec_from_file_location("rea5_render", f"{ROOT}/_work/rea5/render.py")
R5 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R5)          # the pull-back head (dive_zoom, render_dive, OUT6 ...)

# ---------------------------------------------------------------- timeline (seconds)
# words (MMS_FA): reverse 0.76 · engineer 1.08 · anything 1.54 · degan 1.92 · MCPni 2.26–2.68 · oʻzimizga 2.90 ·
#   oʻrnatib 3.36 · olamiz 3.70–4.02 · qanaqadir 4.78 · bitta 5.20 · app 5.42 · yasab 5.56 · koʻramiz 5.80–6.12 ·
#   Ustoz 8.21 · AI 8.71 · platformasini 8.87 · Agar 10.59 · Ustoz 11.41 · yetmishtadan 12.31–12.71 · ortiq 12.73 ·
#   platforma 14.83–15.29 · U yerdan 15.47 · sunʼiy intellekt 16.11 · mobilografiya 16.81 · montaj 17.61 ·
#   grafik dizayn 18.15 · kasblarni 20.31 · Pastdagi 21.69 · havola 22.09 · yuklab 23.68 · olsangiz 23.96 ·
#   boʻladi 24.20–24.48 · end 24.56
HEAD = R5.OUT6                  # (0, 0.75): pull back out of the hub
TERM_POP = 0.95
TYPE = (1.02, 2.62)             # the command types out ("reverse engineer anything degan MCPni")
ENTER = 2.90                    # "oʻzimizga": key bump, progress bar starts
DONE = 3.36                     # "oʻrnatib": green "connected"
TERM_STAMP = 3.42
TERM_OUT = (4.30, 4.58)
BROLL_IN = (5.05, 5.45)         # "bitta": footage pushes up, the paper comes up from the bottom
PHONE_IN = (5.30, 5.85)         # the big phone rises into the centre
SKEL_BUILD = 5.80               # "yasab koʻramiz": the empty app builds
SPLASH = 8.00                   # Ustoz AI splash (just before "Ustoz" 8.21)
APP_OPEN = 8.65                 # the recording starts
PHONE_SHIFT = (11.30, 11.80)    # "Ustoz AI": the phone slides left to make room
COUNT = (12.31, 12.71)          # "yetmishtadan": 0 -> 70
PLUS = 12.73                    # "ortiq"
BROLL_OUT = (15.30, 15.70)      # "U yerdan": the takeover pushes back down
PROF = [16.11, 16.81, 17.61, 18.15]   # sunʼiy intellekt · mobilografiya · montaj · grafik dizayn
DEAL = 0.07                     # the three AI cards deal out this far apart
WAVE = 20.31                    # "kasblarni": the four bounce in a wave
PROF_OUT = 21.18                # staggered exits, 0.06 apart
APP_POP = 21.72                 # "Pastdagi"
CHEV_IN = 21.84
DL = (23.68, 24.18)             # "yuklab olsangiz": the icon fills with green
DL_DONE = 24.20                 # "boʻladi": bounce

SFX = [  # (time, kind, peak dB, pan -1..1): voice peaks ~-2.5 dB here, so everything sits low
    (TERM_STAMP + 0.02, "tick", -28, -0.6),
    (BROLL_IN[0] + 0.02, "swish", -31, 0.0),
    (PHONE_IN[1] - 0.15, "pop", -29, 0.0),
    (SPLASH + 0.02, "pop", -28, 0.0),
    (PLUS + 0.02, "tick", -29, 0.4),
    (PROF[0] + 0.02, "pop", -28, -0.5),
    (PROF[1] + 0.02, "pop", -28, 0.5),
    (PROF[2] + 0.02, "pop", -28, -0.5),
    (PROF[3] + 0.02, "pop", -28, 0.5),
    (DL_DONE + 0.02, "tick", -28, 0.0),
]

# ---------------------------------------------------------------- look / layout
WHITE = (255, 255, 255)
GREEN = (52, 199, 89)
SKEL = (226, 228, 232)
TERM_BG, TERM_BAR = (28, 28, 32), (46, 46, 52)
T_TEXT, T_GREY, T_GREEN, T_PROMPT = (236, 236, 236), (150, 150, 160), (98, 214, 128), (120, 200, 255)
TX, TY, TW, TH = 34.0, 140.0, 740.0, 250.0       # terminal window (left zone; corner just reaches his shoulder)
CMD = "claude mcp add reverse-engineer-anything"
# the big B-roll phone (rea2's design)
BODY, RIM = (44, 44, 48), (138, 138, 146)
SCR_W, SCR_H = 378.0, 378.0 * 912 / 420
BEZEL = 15.0
PH_W, PH_H = SCR_W + 2 * BEZEL, SCR_H + 2 * BEZEL
R_BODY = 74.0
R_SCR = R_BODY - BEZEL + 2
PCX0, PCX1, PCY = 960.0, 640.0, 540.0            # centred, then left of centre for the 70+
# 70+ (Duolingo style: Nunito Black, white face + a darker lip, green "+")
COUNT_C = (1335.0, 540.0)
DUO_FACE, DUO_LIP = WHITE, (18, 56, 126)
PLUS_FACE, PLUS_LIP = (88, 204, 2), (70, 150, 0)
LIP = 15.0
# professions (around the head, bigger, each a little different)
SLOT = {"ai": (410.0, 262.0), "cam": (1630.0, 245.0), "edit": (380.0, 600.0), "ps": (1660.0, 610.0)}
TILT = {"cam": 5.0, "edit": -4.0, "ps": 4.0}
CARD = 190.0
FAN = [("ai_chatgpt", -140.0, 18.0, -12.0), ("ai_gemini", 0.0, -14.0, 0.0), ("ai_claude", 140.0, 18.0, 12.0)]
ICON_SIZE = {"cam": 300.0, "edit": 268.0, "ps": 252.0}
# end card: app icon centred just below the chin (chin ~y 450, head x 870-1200)
APP_C, APP_S, APP_R = (1012.0, 735.0), 280.0, 64.0


# ---------------------------------------------------------------- helpers
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, t):
    return a + (b - a) * t


def prog(t, span):
    return clamp((t - span[0]) / (span[1] - span[0]))


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease_out_cubic(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_in_cubic(x):
    x = clamp(x)
    return x ** 3


def ease_in_out_cubic(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_in_back(x, s=1.70158):
    x = clamp(x)
    return (s + 1) * x ** 3 - s * x ** 2


def ease_out_back(x, s=1.70158):
    x = clamp(x)
    return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2


def keyframes(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            k = (t - t0) / (t1 - t0)
            return lerp(v0, v1, (1 - math.cos(math.pi * k)) / 2)
    return keys[-1][1]


def paint(rgb, alpha=1.0, **kw):
    return skia.Paint(AntiAlias=True, Color4f=skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, alpha), **kw)


def stroke(rgb, width, alpha=1.0, **kw):
    return paint(rgb, alpha, Style=skia.Paint.kStroke_Style, StrokeWidth=width, **kw)


def shadow_paint(alpha, blur, rgb=(0, 0, 0)):
    return paint(rgb, alpha, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


def font_tf(tf, size):
    f = skia.Font(tf, size)
    f.setSubpixel(True)
    f.setHinting(skia.FontHinting.kNone)
    f.setLinearMetrics(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


TF_MONO = skia.Typeface.MakeFromFile("/System/Library/Fonts/Menlo.ttc", 0)
TF_DUO = skia.Typeface.MakeFromFile(f"{SP}/fonts/Nunito-900.ttf")
F_MONO = font_tf(TF_MONO, 26)
F_DUO = font_tf(TF_DUO, 300)
F_DUO_PLUS = font_tf(TF_DUO, 250)
MONO_ADV = F_MONO.measureText("M")

CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())
SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
WHITE_TINT = skia.ColorFilters.Blend(skia.ColorWHITE, skia.BlendMode.kSrcIn)


def to_skia(arr, alpha=skia.kUnpremul_AlphaType):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.kRGBA_8888_ColorType, alphaType=alpha)


def load(name):
    return to_skia(np.array(Image.open(f"{SP}/assets/{name}.png").convert("RGBA"))).withDefaultMipmaps()


IMG = {n: load(n) for n in ("ai_claude", "ai_gemini", "ai_chatgpt", "camera", "video_edit", "photoshop",
                            "ustoz_logo", "ustoz_mark", "bg_paper")}
SCR = np.load(f"{SP}/assets/scr_ustoz.npy", mmap_mode="r")


def draw_fit(c, img, cx, cy, box, alpha=1.0, **kw):
    """draw img centred at (cx, cy), fitted inside a box x box square"""
    k = box / max(img.width(), img.height())
    w, h = img.width() * k, img.height() * k
    c.drawImageRect(img, skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), CUBIC, skia.Paint(Alphaf=alpha, **kw))


def pop_scale(t, t0, dur=0.36, s0=0.55, back=1.8):
    u = (t - t0) / dur
    return s0 + (1 - s0) * ease_out_back(u, back), smooth(u / 0.3), u


def popped(c, t, t0, cx, cy, draw, rot0=6.0, out=None, out_dur=0.22):
    """draw() under an overshoot pop about (cx, cy); optional ease-in-back exit at `out`"""
    if t < t0 or (out is not None and t >= out + out_dur):
        return
    s, a, u = pop_scale(t, t0)
    if out is not None and t > out:
        k = prog(t, (out, out + out_dur))
        s *= 1 - ease_in_back(k, 2.0)
        a *= 1 - smooth((k - 0.5) / 0.5)
    if s <= 0.01:
        return
    c.save()
    c.translate(cx, cy)
    c.rotate(rot0 * (1 - ease_out_cubic(u)))
    c.scale(s, s)
    c.translate(-cx, -cy)
    if a < 0.998:
        c.saveLayer(None, skia.Paint(Alphaf=a))
    draw()
    if a < 0.998:
        c.restore()
    c.restore()


def float_dy(t, phase):
    return 6 * math.sin(2 * math.pi * t / 2.8 + phase)


def stamp(c, t, t0, cx, cy, rgb, r=40.0):
    """rea4's stamp with a ✓"""
    if t < t0:
        return
    u = (t - t0) / 0.22
    s = lerp(1.7, 1.0, ease_out_cubic(u)) * (1 + 0.06 * math.sin(math.pi * prog(t, (t0 + 0.2, t0 + 0.36))))
    a = smooth(u / 0.4)
    c.save()
    c.translate(cx, cy)
    c.rotate(-12 * (1 - ease_out_cubic(u)))
    c.scale(s * r / 34, s * r / 34)
    c.drawCircle(0, 5, 34, shadow_paint(0.30 * a, 8))
    c.drawCircle(0, 0, 34, paint(rgb, a))
    p = skia.Path()
    p.moveTo(-14, 1)
    p.lineTo(-4.5, 11)
    p.lineTo(15, -10)
    c.drawPath(p, stroke(WHITE, 7, a, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))
    c.restore()


def check_path(x, y, k):
    p = skia.Path()
    p.moveTo(x, y + 0.5 * k)
    p.lineTo(x + 0.35 * k, y + 0.85 * k)
    p.lineTo(x + k, y + 0.1 * k)
    return p


# ---------------------------------------------------------------- S01: terminal
def install_k(t):
    return keyframes(t, [(ENTER + 0.04, 0.0), (ENTER + 0.13, 0.38), (ENTER + 0.24, 0.52), (DONE - 0.03, 1.0)])


def draw_terminal(c, t):
    dx = -900 * ease_in_cubic(prog(t, TERM_OUT))
    press = 1 - 0.018 * keyframes(t - ENTER, [(0, 0), (0.05, 1), (0.16, 0)])

    def body():
        c.save()
        c.translate(dx, 0)
        cx, cy = TX + TW / 2, TY + TH / 2
        c.translate(cx, cy)
        c.scale(press, press)
        c.translate(-cx, -cy)
        win = rrect(TX, TY, TW, TH, 18)
        c.drawRRect(rrect(TX + 8, TY + 26, TW - 16, TH - 8, 18), shadow_paint(0.50, 28))
        c.drawRRect(win, paint(TERM_BG))
        c.save()
        c.clipRRect(win, True)
        c.drawRect(skia.Rect.MakeXYWH(TX, TY, TW, 50), paint(TERM_BAR))
        c.restore()
        for i, col in enumerate(((255, 95, 87), (254, 188, 46), (40, 200, 64))):
            c.drawCircle(TX + 28 + i * 26, TY + 25, 8.5, paint(col))
        x0, y = TX + 28, TY + 50 + 56
        lh = 50
        # line 1: prompt + typed command
        n = int(len(CMD) * clamp((t - TYPE[0]) / (TYPE[1] - TYPE[0]) * (1 + 0.04 * math.sin(t * 23))))
        n = len(CMD) if t >= TYPE[1] else max(0, min(len(CMD), n))
        c.drawString("$", x0, y, F_MONO, paint(T_PROMPT))
        c.drawString(CMD[:n], x0 + 2 * MONO_ADV, y, F_MONO, paint(T_TEXT))
        blink = (t < TYPE[1] + 0.05) or (int((t - TYPE[1]) / 0.27) % 2 == 0)
        if t < ENTER and blink:
            c.drawRect(skia.Rect.MakeXYWH(x0 + (2 + n) * MONO_ADV + 1, y - 23, MONO_ADV - 1, 30), paint(T_TEXT, 0.85))
        # line 2: progress bar, then connected
        if t >= ENTER:
            y2 = y + lh
            if t < DONE:
                k = install_k(t)
                c.drawString("Installing", x0, y2, F_MONO, paint(T_GREY))
                bx, bw = x0 + 11.5 * MONO_ADV, 15 * MONO_ADV
                c.drawRRect(rrect(bx, y2 - 20, bw, 22, 11), paint((60, 60, 68)))
                if k > 0.01:
                    c.drawRRect(rrect(bx, y2 - 20, max(22, bw * k), 22, 11), paint(T_PROMPT))
                c.drawString(f"{int(round(k * 100))}%", bx + bw + 0.8 * MONO_ADV, y2, F_MONO, paint(T_GREY))
            else:
                a = smooth((t - DONE) / 0.08)
                c.drawPath(check_path(x0 + 1, y2 - 21, 21),
                           stroke(T_GREEN, 4.0, a, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))
                c.drawString("reverse-engineer-anything: connected", x0 + 2 * MONO_ADV, y2, F_MONO, paint(T_GREEN, a))
                if t > DONE + 0.18:   # line 3: a fresh prompt
                    y3 = y2 + lh
                    c.drawString("$", x0, y3, F_MONO, paint(T_PROMPT))
                    if int((t - DONE) / 0.27) % 2 == 0:
                        c.drawRect(skia.Rect.MakeXYWH(x0 + 2 * MONO_ADV + 1, y3 - 23, MONO_ADV - 1, 30),
                                   paint(T_TEXT, 0.85))
        stamp(c, t, TERM_STAMP, TX + TW - 20, TY + 8, GREEN)
        c.restore()

    popped(c, t, TERM_POP, TX + TW / 2, TY + TH / 2, body, rot0=-4.0)


# ---------------------------------------------------------------- S02: B-roll (paper, big phone, 70+)
def broll_push(t):
    """0 = footage, 1 = the takeover fills the frame"""
    return ease_in_out_cubic(prog(t, BROLL_IN)) - ease_in_out_cubic(prog(t, BROLL_OUT))


def skeleton(c, x, y, w, h, t):
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), paint(WHITE))
    blocks = [  # (x, y, w, h, r) as fractions of the screen
        (0.07, 0.07, 0.14, 0.065, 0.5), (0.25, 0.08, 0.40, 0.022, 0.5), (0.25, 0.115, 0.26, 0.016, 0.5),
        (0.05, 0.17, 0.90, 0.15, 0.06),
        (0.05, 0.35, 0.40, 0.020, 0.5),
        (0.05, 0.39, 0.43, 0.13, 0.06), (0.52, 0.39, 0.43, 0.13, 0.06),
        (0.05, 0.54, 0.30, 0.016, 0.5), (0.52, 0.54, 0.30, 0.016, 0.5),
        (0.05, 0.60, 0.40, 0.020, 0.5),
        (0.05, 0.64, 0.43, 0.13, 0.06), (0.52, 0.64, 0.43, 0.13, 0.06),
        (0.0, 0.92, 1.0, 0.08, 0.0),
    ]
    for i, (bx, by, bw, bh, br) in enumerate(blocks):
        k = ease_out_cubic(prog(t, (SKEL_BUILD + 0.035 * i, SKEL_BUILD + 0.035 * i + 0.22)))
        if k <= 0:
            continue
        rr = min(bw * w, bh * h) * br
        c.drawRRect(rrect(x + bx * w, y + by * h + 18 * (1 - k), bw * w, bh * h, rr), paint(SKEL, k))


def screen_frame(t):
    i = min(max(int((t - APP_OPEN) * FPS + 1e-6), 0), len(SCR) - 1)
    rgba = np.empty(SCR.shape[1:3] + (4,), np.uint8)
    rgba[..., :3] = SCR[i]
    rgba[..., 3] = 255
    return to_skia(rgba, skia.kOpaque_AlphaType)


def draw_screen(c, t, x, y, w, h):
    if t < SPLASH:
        skeleton(c, x, y, w, h, t)
        return
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), paint(WHITE))
    if t < APP_OPEN + 0.3:   # splash: the logo pops in, then shrinks away as the app opens
        s, a, u = pop_scale(t, SPLASH + 0.03, dur=0.42, s0=0.4, back=2.2)
        k_out = smooth(prog(t, (APP_OPEN, APP_OPEN + 0.25)))
        c.save()
        c.translate(x + w / 2, y + h * 0.46)
        c.scale(s * (1 - 0.25 * k_out), s * (1 - 0.25 * k_out))
        draw_fit(c, IMG["ustoz_logo"], 0, 0, w * 0.58, a * (1 - k_out))
        c.restore()
    if t >= APP_OPEN:        # the app opens: the recording zooms in from 1.08 while fading up
        k = ease_out_cubic(prog(t, (APP_OPEN, APP_OPEN + 0.28)))
        s = lerp(1.08, 1.0, k)
        c.save()
        c.translate(x + w / 2, y + h / 2)
        c.scale(s, s)
        c.translate(-(x + w / 2), -(y + h / 2))
        c.drawImageRect(screen_frame(t), skia.Rect.MakeXYWH(x, y, w, h), SMP, skia.Paint(Alphaf=k))
        c.restore()


def draw_phone(c, t):
    """big, steady phone: rises once, slides left once, otherwise still"""
    if t < PHONE_IN[0]:
        return
    p = prog(t, PHONE_IN)
    x = lerp(PCX0, PCX1, ease_in_out_cubic(prog(t, PHONE_SHIFT)))
    y = PCY + (H / 2 + PH_H / 2 + 60) * (1 - ease_out_back(p, 1.1))
    s = 1 + 0.03 * keyframes(t - SPLASH, [(0, 0), (0.08, 1), (0.25, 0)])
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    bx, by = -PH_W / 2, -PH_H / 2
    body = rrect(bx, by, PH_W, PH_H, R_BODY)
    c.drawRRect(rrect(bx + 14, by + 34, PH_W - 28, PH_H - 14, R_BODY), shadow_paint(0.45, 32))
    btn = paint((70, 70, 76))
    for yy, hh in ((-PH_H * 0.30, 40), (-PH_H * 0.21, 72), (-PH_H * 0.12, 72)):
        c.drawRRect(rrect(bx - 5, yy, 10, hh, 4), btn)
    c.drawRRect(rrect(bx + PH_W - 5, -PH_H * 0.19, 10, 112, 4), btn)
    c.drawRRect(body, paint(BODY))
    c.drawRRect(rrect(bx + 2, by + 2, PH_W - 4, PH_H - 4, R_BODY - 2), stroke(RIM, 3.2, 0.9))
    c.drawRRect(rrect(bx + 6, by + 6, PH_W - 12, PH_H - 12, R_BODY - 6), paint((8, 8, 10)))
    sr = rrect(-SCR_W / 2, -SCR_H / 2, SCR_W, SCR_H, R_SCR)
    c.save()
    c.clipRRect(sr, True)
    draw_screen(c, t, -SCR_W / 2, -SCR_H / 2, SCR_W, SCR_H)
    if t < APP_OPEN:   # dynamic island (the recording has its own)
        c.drawRRect(rrect(-56, -SCR_H / 2 + 13, 112, 32, 16), paint((8, 8, 10)))
    c.restore()
    c.restore()


COUNT_STEPS = [0, 9, 18, 27, 36, 45, 54, 63, 70]
W70 = F_DUO.measureText("70")
WPLUS = F_DUO_PLUS.measureText("+")
GAP = 4.0
X_RIGHT = COUNT_C[0] - (W70 + GAP + WPLUS) / 2 + W70     # digits are right-aligned here
BASE = COUNT_C[1] + 105                                  # Nunito digits: cap ~0.7 em


def duo_text(c, s, x, base, f, face, lip, a, out_w=16.0):
    """Duolingo-style chunky type: a darker lip under the face, one outline round both"""
    if a <= 0.002:
        return
    c.drawString(s, x, base + LIP + 12, f, shadow_paint(0.28 * a, 14))
    rj = dict(StrokeJoin=skia.Paint.kRound_Join)
    c.drawString(s, x, base + LIP, f, stroke(lip, out_w, a, **rj))
    c.drawString(s, x, base + LIP, f, paint(lip, a))
    c.drawString(s, x, base, f, stroke(lip, out_w, a, **rj))
    c.drawString(s, x, base, f, paint(face, a))


def draw_count(c, t):
    if t < COUNT[0]:
        return
    k = prog(t, COUNT)
    n = len(COUNT_STEPS) - 1
    i = min(int(k * n + 1e-6), n)
    val = str(COUNT_STEPS[i])
    t_step = COUNT[0] + i * (COUNT[1] - COUNT[0]) / n
    s_in, a, _ = pop_scale(t, COUNT[0], dur=0.32, s0=0.5, back=2.0)
    beat = 0.07 if i < n else 0.14                      # every step pulses; the landing on 70 harder
    s = s_in * (1 + beat * keyframes(t - t_step, [(0, 1), (0.12, 0)]))
    cx, cy = COUNT_C
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.translate(-cx, -cy)
    duo_text(c, val, X_RIGHT - F_DUO.measureText(val), BASE, F_DUO, DUO_FACE, DUO_LIP, a)
    if t >= PLUS:
        ps, pa, pu = pop_scale(t, PLUS, dur=0.32, s0=0.3, back=2.4)
        px, py = X_RIGHT + GAP + WPLUS / 2, BASE - 95
        c.save()
        c.translate(px, py)
        c.rotate(-30 * (1 - ease_out_cubic(pu)))
        c.scale(ps, ps)
        duo_text(c, "+", -WPLUS / 2, 95, F_DUO_PLUS, PLUS_FACE, PLUS_LIP, a * pa, out_w=14.0)
        c.restore()
    c.restore()


def draw_broll(c, t):
    # the paper drifts slowly left (~1.8 % of the width per second); the phone and 70+ stay put
    pan = lerp(60, 420, prog(t, (BROLL_IN[0], BROLL_OUT[1])))
    c.drawImage(IMG["bg_paper"], -pan, -135, SMP)
    draw_phone(c, t)
    draw_count(c, t)


# ---------------------------------------------------------------- S03: professions
def wave(t, i):
    return 1 + 0.12 * keyframes(t - (WAVE + 0.07 * i), [(0, 0), (0.10, 1), (0.26, -0.25), (0.38, 0)])


def draw_ai(c, t):
    cx, cy = SLOT["ai"]
    cy += float_dy(t, 0.0)
    for j, (name, ox, oy, rot) in enumerate(FAN):
        t0 = PROF[0] + DEAL * j
        if t < t0:
            continue
        k = ease_out_back(prog(t, (t0, t0 + 0.34)), 1.5)

        def card(name=name, ox=ox, oy=oy, rot=rot, k=k):
            c.save()
            c.translate(cx + ox * k, cy + oy * k)
            c.rotate(rot * k)
            c.drawRRect(rrect(-CARD / 2 + 5, -CARD / 2 + 16, CARD - 10, CARD - 5, 42), shadow_paint(0.40, 18))
            if name == "ai_claude":      # already an app-icon card
                draw_fit(c, IMG[name], 0, 0, CARD)
            else:
                c.drawRRect(rrect(-CARD / 2, -CARD / 2, CARD, CARD, 42), paint(WHITE))
                draw_fit(c, IMG[name], 0, 0, CARD * 0.56)
            c.restore()

        sw = wave(t, 0)
        c.save()
        c.translate(cx, cy)
        c.scale(sw, sw)
        c.translate(-cx, -cy)
        popped(c, t, t0, cx, cy, card, rot0=0.0, out=PROF_OUT + 0.02 * j)
        c.restore()


def draw_icon(c, t, key, img, i, phase):
    cx, cy = SLOT[key]
    cy += float_dy(t, phase)
    sw = wave(t, i)

    def body():
        sz = ICON_SIZE[key]
        c.drawOval(skia.Rect.MakeXYWH(cx - sz * 0.38, cy + sz * 0.40, sz * 0.76, sz * 0.14), shadow_paint(0.30, 16))
        c.save()
        c.translate(cx, cy)
        c.rotate(TILT[key])
        draw_fit(c, IMG[img], 0, 0, sz)
        c.restore()

    c.save()
    c.translate(cx, cy)
    c.scale(sw, sw)
    c.translate(-cx, -cy)
    popped(c, t, PROF[i], cx, cy, body, rot0=(8.0 if i % 2 else -8.0), out=PROF_OUT + 0.06 * i)
    c.restore()


def draw_profs(c, t):
    if t < PROF[0] or t > PROF_OUT + 0.6:
        return
    draw_ai(c, t)
    draw_icon(c, t, "cam", "camera", 1, 1.3)
    draw_icon(c, t, "edit", "video_edit", 2, 2.6)
    draw_icon(c, t, "ps", "photoshop", 3, 3.9)


# ---------------------------------------------------------------- S04: app icon + link + green fill
def draw_app(c, t):
    if t < APP_POP:
        return
    cx, cy = APP_C
    S = APP_S
    bounce = 1 + 0.12 * keyframes(t - DL_DONE, [(0, 0), (0.09, 1), (0.22, -0.3), (0.34, 0)])

    def icon():
        c.save()
        c.translate(cx, cy)
        c.scale(bounce, bounce)
        c.drawRRect(rrect(-S / 2 + 8, -S / 2 + 22, S - 16, S - 8, APP_R), shadow_paint(0.45, 24))
        tile = rrect(-S / 2, -S / 2, S, S, APP_R)
        c.drawRRect(tile, paint(WHITE))
        draw_fit(c, IMG["ustoz_mark"], 0, 0, S * 0.60)
        k = ease_in_out_cubic(prog(t, DL))
        if k > 0:   # green rises from the bottom (a gentle wave on top); the logo turns white under it
            top = S / 2 - (S + 24) * k
            fill = skia.Path()
            fill.moveTo(-S / 2 - 2, S / 2 + 2)
            steps = 24
            for j in range(steps + 1):
                xx = -S / 2 - 2 + (S + 4) * j / steps
                amp = 7 * math.sin(math.pi * clamp(k * 1.15))
                fill.lineTo(xx, top + amp * math.sin(xx * 0.035 + t * 11))
            fill.lineTo(S / 2 + 2, S / 2 + 2)
            fill.close()
            c.save()
            c.clipRRect(tile, True)
            c.clipPath(fill, skia.ClipOp.kIntersect, True)
            c.drawRRect(tile, paint(GREEN))
            draw_fit(c, IMG["ustoz_mark"], 0, 0, S * 0.60, ColorFilter=WHITE_TINT)
            c.restore()
        c.restore()

    popped(c, t, APP_POP, cx, cy, icon)
    # chevrons pointing down to the link, cascading
    fade = 1 - smooth(prog(t, (DL[0] - 0.12, DL[0] + 0.06)))
    for i in range(3):
        t0 = CHEV_IN + 0.06 * i
        if t < t0 or fade <= 0:
            continue
        a_in = smooth((t - t0) / 0.15)
        pulse = 0.55 + 0.45 * max(0.0, math.sin(2 * math.pi * (1.4 * (t - CHEV_IN) - 0.22 * i)))
        y = cy + S / 2 + 54 + 44 * i + 6 * math.sin(2 * math.pi * 1.4 * (t - CHEV_IN))
        p = skia.Path()
        p.moveTo(cx - 34, y - 15)
        p.lineTo(cx, y + 15)
        p.lineTo(cx + 34, y - 15)
        c.drawPath(p, shadow_paint(0.30 * a_in * fade, 6))
        c.drawPath(p, stroke(WHITE, 12, a_in * fade * pulse, StrokeCap=skia.Paint.kRound_Cap,
                             StrokeJoin=skia.Paint.kRound_Join))


# ---------------------------------------------------------------- frame
ACTIVE = [(TERM_POP, TERM_OUT[1] + 0.02), (BROLL_IN[0], BROLL_OUT[1] + 0.02), (PROF[0], PROF_OUT + 0.62),
          (APP_POP, END + 1)]


def active(t):
    return any(a <= t < b for a, b in ACTIVE)


def compose(vid, t, out):
    surf = skia.Surface(out)
    c = surf.getCanvas()
    push = broll_push(t)
    if push < 0.999:
        c.save()
        c.translate(0, -H * push)
        c.drawImage(vid, 0, 0)
        draw_terminal(c, t)
        draw_profs(c, t)
        draw_app(c, t)
        c.restore()
    if push > 0.001:
        c.save()
        c.translate(0, H * (1 - push))
        draw_broll(c, t)
        c.restore()
    return out


MOVES = [(TERM_POP, TERM_POP + 0.36, 6), (ENTER, ENTER + 0.18, 4), (TERM_STAMP, TERM_STAMP + 0.3, 4),
         (*TERM_OUT, 8), (*BROLL_IN, 12), (*PHONE_IN, 8), (SKEL_BUILD, SKEL_BUILD + 0.7, 4),
         (SPLASH, SPLASH + 0.4, 4), (APP_OPEN, APP_OPEN + 0.3, 4), (*PHONE_SHIFT, 8), (PLUS, PLUS + 0.34, 4),
         (*BROLL_OUT, 12), (PROF[0], PROF[0] + 0.5, 6), (PROF[1], PROF[1] + 0.36, 6),
         (PROF[2], PROF[2] + 0.36, 6), (PROF[3], PROF[3] + 0.36, 6), (WAVE, WAVE + 0.6, 4),
         (PROF_OUT, PROF_OUT + 0.45, 6), (APP_POP, APP_POP + 0.36, 6), (DL_DONE, DL_DONE + 0.36, 4)]
SHUTTER = 0.5


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b + 0.02:
            n = max(n, k)
    return n


def render_frame(frame, t, out):
    if t < HEAD[1]:
        return R5.render_frame(frame, t, out, 6)
    if not active(t):
        out[:] = frame
        return out
    vid = to_skia(frame, skia.kPremul_AlphaType)
    n = blur_samples(t)
    if n == 1:
        return compose(vid, t, out)
    acc = np.zeros(out.shape, np.float32)
    for k in range(n):
        ts = t + ((k + 0.5) / n - 0.5) * SHUTTER / FPS
        acc += compose(vid, ts, out)
    out[:] = np.round(acc / n).astype(np.uint8)
    return out


def is_raw(t):
    return t >= HEAD[1] and not active(t)


# ---------------------------------------------------------------- io
def decode_cmd(extra_in=(), extra_out=()):
    return [FFMPEG, "-v", "error", *extra_in, "-i", SRC, *extra_out,
            "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba",
            "-f", "rawvideo", "-pix_fmt", "rgba", "-"]


def grab(t):
    raw = subprocess.run(decode_cmd(("-ss", f"{t:.4f}"), ("-frames:v", "1")), capture_output=True, check=True).stdout
    return np.frombuffer(raw[:W * H * 4], np.uint8).reshape(H, W, 4).copy()


def snap(t):
    return min(round(t * FPS), NFRAMES - 1) / FPS


def preview(times, scale=0.25, name="sheet"):
    tiles = []
    for t in times:
        t = snap(t)
        fr = grab(t)
        out = render_frame(fr, t, np.zeros_like(fr))
        im = Image.fromarray(out[..., :3])
        im.save(f"{SP}/prev/full_{t:.2f}.jpg", quality=92)
        tiles.append((t, im.resize((int(W * scale), int(H * scale)), Image.LANCZOS)))
    cols = 4
    tw, th = tiles[0][1].size
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * (th + 26)), "white")
    d = ImageDraw.Draw(sheet)
    for i, (t, im) in enumerate(tiles):
        x, y = (i % cols) * tw, (i // cols) * (th + 26)
        sheet.paste(im, (x, y + 26))
        d.text((x + 6, y + 6), f"{t:.2f} s", fill="black")
    sheet.save(f"{SP}/prev/{name}.jpg", quality=88)
    print("sheet", f"{SP}/prev/{name}.jpg")


def full(out_path):
    dec = subprocess.Popen(decode_cmd(), stdout=subprocess.PIPE, bufsize=W * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
         "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "15",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    out = np.zeros((H, W, 4), np.uint8)
    i = 0
    while True:
        raw = dec.stdout.read(W * H * 4)
        if len(raw) < W * H * 4:
            break
        frame = np.frombuffer(raw, np.uint8).reshape(H, W, 4)
        t = i / FPS
        enc.stdin.write(raw if is_raw(t) else render_frame(frame, t, out).tobytes())
        i += 1
        if i % 60 == 0:
            print(f"  frame {i}  t={t:.2f}", flush=True)
    enc.stdin.close()
    enc.wait()
    dec.wait()
    print("frames", i, "->", out_path)


if __name__ == "__main__":
    os.makedirs(f"{SP}/prev", exist_ok=True)
    cmd = sys.argv[1]
    if cmd == "preview":
        preview([float(x) for x in sys.argv[2:]])
    elif cmd == "still":
        t = snap(float(sys.argv[2]))
        fr = grab(t)
        Image.fromarray(render_frame(fr, t, np.zeros_like(fr))[..., :3]).save(f"{SP}/prev/still_{t:.2f}.png")
        print(f"{SP}/prev/still_{t:.2f}.png")
    elif cmd == "full":
        full(sys.argv[2])
    elif cmd == "info":
        print(dict(MONO_ADV=MONO_ADV, cmd_px=(len(CMD) + 2) * MONO_ADV + 56, TW=TW, PH=(PH_W, PH_H),
                   W70=W70, WPLUS=WPLUS, X_RIGHT=X_RIGHT, count_span=(X_RIGHT - W70, X_RIGHT + GAP + WPLUS),
                   scr_frames=len(SCR), scr_needed=round((BROLL_OUT[1] - APP_OPEN) * FPS)))
