"""REA 6 montage (sources/REA/6rea.mp4, 24.56 s, 1920x1080 29.97 fps): install REA, build Ustoz AI, the Ustoz AI ad.

"Keling endi mana shu reverse engineer anything degan MCPni oʻzimizga oʻrnatib olamiz va qanaqadir bitta app yasab
 koʻramiz. Men bu videoda test tariqasida Ustoz AI platformasini yasab koʻrsataman. Agar bilmasangiz, Ustoz AI bu
 yetmishtadan ortiq har xil zamonaviy kasblarni oʻrgatadigan platforma. U yerdan siz sunʼiy intellekt, mobilografiya,
 montaj, grafik dizayn va yana boshqa har xil kasblarni topishingiz mumkin. Pastdagi havola orqali platformani
 oʻzingizga yuklab olsangiz boʻladi."

S00  0.00-0.75   pull back out of the monitor's starburst hub (rea5's dive, mirrored: _work/rea5/render.py)
S01  0.95-4.58   left: a terminal pops; types `claude mcp add reverse-engineer-anything` ("reverse engineer anything
                 degan MCPni"); Enter on "oʻzimizga"; spinner; green "connected" + ✓ stamp on "oʻrnatib"; slides out
S02  5.10-8.21   right: an empty phone (skeleton screen) rises on "bitta app" and floats
S03  8.21-15.62  "Ustoz AI": the screen flashes to the white splash with the Ustoz AI logo; on "platformasini" the app
                 opens (the user's screen recording of Ustoz AI plays); the phone slides out right on "U yerdan"
S04  12.31-15.55 left: "70+" counts up on "yetmishtadan", the orange "+" lands on "ortiq"
S05  16.11-21.45 one profession per word, alternating sides: AI = fanned card stack (ChatGPT, Gemini, Claude) left-top,
                 camera right-top, video edit left-bottom, Photoshop right-bottom; a wave on "kasblarni"; out
S06  21.72-end   right: the Ustoz AI app icon pops, chevrons point down to the link ("Pastdagi havola"); a green
                 download ring fills on "yuklab olsangiz", ✓ on "boʻladi"; holds to the end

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
ENTER = 2.90                    # "oʻzimizga"
DONE = 3.36                     # "oʻrnatib": green "connected"
TERM_STAMP = 3.42
TERM_OUT = (4.30, 4.58)
PHONE_IN = (5.08, 5.62)         # rises on "bitta app"
SKEL_BUILD = 5.40               # skeleton blocks drop in, staggered
SPLASH = 8.21                   # "Ustoz": white splash + logo
APP_OPEN = 8.87                 # "platformasini": the recording starts
PHONE_OUT = (15.30, 15.62)      # "U yerdan"
COUNT = (12.31, 12.71)          # "yetmishtadan": 0 -> 70
PLUS = 12.73                    # "ortiq"
COUNT_OUT = (15.30, 15.55)
PROF = [16.11, 16.81, 17.61, 18.15]   # sunʼiy intellekt · mobilografiya · montaj · grafik dizayn
DEAL = 0.07                     # the three AI cards deal out this far apart
WAVE = 20.31                    # "kasblarni": the four bounce in a wave
PROF_OUT = 21.18                # staggered exits, 0.06 apart
APP_POP = 21.72                 # "Pastdagi"
CHEV_IN = 21.84
DL = (23.68, 24.18)             # "yuklab olsangiz": download ring fills
DL_CHECK = 24.20                # "boʻladi"

SFX = [  # (time, kind, peak dB, pan -1..1): voice peaks ~-2.5 dB here, so everything sits low
    (TERM_STAMP + 0.02, "tick", -28, -0.6),
    (PHONE_IN[1] - 0.18, "pop", -29, 0.7),
    (SPLASH + 0.02, "pop", -28, 0.7),
    (PLUS + 0.02, "tick", -29, -0.6),
    (PROF[0] + 0.02, "pop", -28, -0.6),
    (PROF[1] + 0.02, "pop", -28, 0.7),
    (PROF[2] + 0.02, "pop", -28, -0.6),
    (PROF[3] + 0.02, "pop", -28, 0.7),
    (DL_CHECK + 0.02, "tick", -28, 0.7),
]

# ---------------------------------------------------------------- look / layout
WHITE = (255, 255, 255)
ORANGE = (217, 119, 87)         # Claude orange, the series accent
GREEN = (52, 199, 89)
SKEL = (226, 228, 232)
TERM_BG, TERM_BAR = (28, 28, 32), (46, 46, 52)
T_TEXT, T_GREY, T_GREEN, T_PROMPT = (236, 236, 236), (140, 140, 150), (98, 214, 128), (120, 200, 255)
TX, TY, TW, TH = 34.0, 180.0, 574.0, 214.0       # terminal window (left zone, above the laptop)
CMD = "claude mcp add reverse-engineer-anything"
# phone (rea2's design, smaller: the right zone is ~300 px wide)
BODY, RIM = (44, 44, 48), (138, 138, 146)
SCR_W, SCR_H = 290.0, 290.0 * 912 / 420
BEZEL = 12.0
PH_W, PH_H = SCR_W + 2 * BEZEL, SCR_H + 2 * BEZEL
R_BODY = 56.0
R_SCR = R_BODY - BEZEL + 2
PCX, PCY = 1742.0, 420.0
# professions
SLOT = {"ai": (300.0, 250.0), "cam": (1748.0, 250.0), "edit": (300.0, 548.0), "ps": (1748.0, 548.0)}
CARD = 160.0                    # AI card size
FAN = [("ai_chatgpt", -124.0, 16.0, -12.0), ("ai_gemini", 0.0, -12.0, 0.0), ("ai_claude", 124.0, 16.0, 12.0)]
ICON_SIZE = {"cam": 250.0, "edit": 222.0, "ps": 212.0}
APP_C, APP_S = (1748.0, 330.0), 188.0
COUNT_X, COUNT_BASE = 300.0, 330.0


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
F_MONO = font_tf(TF_MONO, 20)
F_COUNT = font_tf(skia.Typeface.MakeFromFile(f"{SP}/fonts/Urbanist-900.ttf"), 214)
F_PLUS = font_tf(skia.Typeface.MakeFromFile(f"{SP}/fonts/Urbanist-900.ttf"), 170)
MONO_ADV = F_MONO.measureText("M")

CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())
SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def to_skia(arr, alpha=skia.kUnpremul_AlphaType):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.kRGBA_8888_ColorType, alphaType=alpha)


def load(name):
    return to_skia(np.array(Image.open(f"{SP}/assets/{name}.png").convert("RGBA"))).withDefaultMipmaps()


IMG = {n: load(n) for n in ("ai_claude", "ai_gemini", "ai_chatgpt", "camera", "video_edit", "photoshop",
                            "ustoz_logo", "ustoz_mark")}
SCR = np.load(f"{SP}/assets/scr_ustoz.npy", mmap_mode="r")


def draw_fit(c, img, cx, cy, box, alpha=1.0):
    """draw img centred at (cx, cy), fitted inside a box x box square"""
    k = box / max(img.width(), img.height())
    w, h = img.width() * k, img.height() * k
    c.drawImageRect(img, skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), CUBIC, skia.Paint(Alphaf=alpha))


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


def stamp(c, t, t0, cx, cy, rgb, r=34.0):
    """rea4's stamp with a ✓"""
    if t < t0:
        return
    u = (t - t0) / 0.22
    s = lerp(1.7, 1.0, ease_out_cubic(u)) * (1 + 0.06 * math.sin(math.pi * prog(t, (t0 + 0.2, t0 + 0.36))))
    a = smooth(u / 0.4)
    c.save()
    c.translate(cx, cy)
    c.rotate(-12 * (1 - ease_out_cubic(u)))
    c.scale(s, s)
    c.drawCircle(0, 5, r, shadow_paint(0.30 * a, 8))
    c.drawCircle(0, 0, r, paint(rgb, a))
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
def draw_terminal(c, t):
    dx = -720 * ease_in_cubic(prog(t, TERM_OUT))

    def body():
        c.save()
        c.translate(dx, 0)
        win = rrect(TX, TY, TW, TH, 16)
        c.drawRRect(rrect(TX + 6, TY + 22, TW - 12, TH - 6, 16), shadow_paint(0.45, 24))
        c.drawRRect(win, paint(TERM_BG))
        c.save()
        c.clipRRect(win, True)
        c.drawRect(skia.Rect.MakeXYWH(TX, TY, TW, 42), paint(TERM_BAR))
        c.restore()
        for i, col in enumerate(((255, 95, 87), (254, 188, 46), (40, 200, 64))):
            c.drawCircle(TX + 24 + i * 22, TY + 21, 7, paint(col))
        x0, y = TX + 22, TY + 42 + 46
        lh = 38
        # line 1: prompt + typed command
        n = int(len(CMD) * clamp((t - TYPE[0]) / (TYPE[1] - TYPE[0]) * (1 + 0.04 * math.sin(t * 23))))
        n = len(CMD) if t >= TYPE[1] else max(0, min(len(CMD), n))
        c.drawString("$", x0, y, F_MONO, paint(T_PROMPT))
        typed = CMD[:n]
        c.drawString(typed, x0 + 2 * MONO_ADV, y, F_MONO, paint(T_TEXT))
        blink = (t < TYPE[1] + 0.05) or (int((t - TYPE[1]) / 0.27) % 2 == 0)
        if t < ENTER and blink:
            cx = x0 + (2 + n) * MONO_ADV
            c.drawRect(skia.Rect.MakeXYWH(cx + 1, y - 18, MONO_ADV - 1, 23), paint(T_TEXT, 0.85))
        # line 2: spinner, then connected
        if t >= ENTER:
            y2 = y + lh
            if t < DONE:
                spin = "|/-\\"[int((t - ENTER) * 14) % 4]
                c.drawString(spin, x0, y2, F_MONO, paint(T_GREY))
                c.drawString("Installing MCP server...", x0 + 2 * MONO_ADV, y2, F_MONO, paint(T_GREY))
            else:
                a = smooth((t - DONE) / 0.08)
                c.drawPath(check_path(x0 + 1, y2 - 16, 16),
                           stroke(T_GREEN, 3.2, a, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))
                c.drawString("reverse-engineer-anything: connected", x0 + 2 * MONO_ADV, y2, F_MONO, paint(T_GREEN, a))
                # line 3: a fresh prompt
                if t > DONE + 0.18:
                    y3 = y2 + lh
                    c.drawString("$", x0, y3, F_MONO, paint(T_PROMPT))
                    if int((t - DONE) / 0.27) % 2 == 0:
                        c.drawRect(skia.Rect.MakeXYWH(x0 + 2 * MONO_ADV + 1, y3 - 18, MONO_ADV - 1, 23),
                                   paint(T_TEXT, 0.85))
        stamp(c, t, TERM_STAMP, TX + TW - 18, TY + 6, GREEN)
        c.restore()

    popped(c, t, TERM_POP, TX + TW / 2, TY + TH / 2, body, rot0=-4.0)


# ---------------------------------------------------------------- S02-S03: phone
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
        c.drawRRect(rrect(x + bx * w, y + by * h + 14 * (1 - k), bw * w, bh * h, rr), paint(SKEL, k))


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


def phone_pose(t):
    p = prog(t, PHONE_IN)
    y_in = (H - PCY + PH_H * 0.6) * (1 - ease_out_back(p, 1.25))
    rot_in = 14.0 * (1 - ease_out_cubic(p))
    q = prog(t, PHONE_OUT)
    x_out = 560 * ease_in_back(q, 1.4)
    rot_out = 10 * ease_in_cubic(q)
    a = 2 * math.pi * t / 2.8
    k = smooth(prog(t, (PHONE_IN[1] - 0.1, PHONE_IN[1] + 0.4)))
    x = PCX + x_out + k * 7 * math.sin(a)
    y = PCY + y_in + k * 11 * math.cos(a)
    rot = rot_in + rot_out + k * 1.8 * math.sin(a + 0.8)
    bump = 1 + 0.05 * keyframes(t - SPLASH, [(0, 0), (0.08, 1), (0.25, 0)])
    return x, y, rot, bump


def draw_phone(c, t):
    if t < PHONE_IN[0] or t >= PHONE_OUT[1]:
        return
    x, y, rot, s = phone_pose(t)
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    bx, by = -PH_W / 2, -PH_H / 2
    body = rrect(bx, by, PH_W, PH_H, R_BODY)
    c.drawRRect(rrect(bx + 10, by + 24, PH_W - 20, PH_H - 10, R_BODY), shadow_paint(0.45, 24))
    btn = paint((70, 70, 76))
    for yy, hh in ((-PH_H * 0.30, 30), (-PH_H * 0.21, 54), (-PH_H * 0.12, 54)):
        c.drawRRect(rrect(bx - 4, yy, 8, hh, 3), btn)
    c.drawRRect(rrect(bx + PH_W - 4, -PH_H * 0.19, 8, 84, 3), btn)
    c.drawRRect(body, paint(BODY))
    c.drawRRect(rrect(bx + 1.5, by + 1.5, PH_W - 3, PH_H - 3, R_BODY - 1.5), stroke(RIM, 2.5, 0.9))
    c.drawRRect(rrect(bx + 5, by + 5, PH_W - 10, PH_H - 10, R_BODY - 5), paint((8, 8, 10)))
    sr = rrect(-SCR_W / 2, -SCR_H / 2, SCR_W, SCR_H, R_SCR)
    c.save()
    c.clipRRect(sr, True)
    draw_screen(c, t, -SCR_W / 2, -SCR_H / 2, SCR_W, SCR_H)
    if t < APP_OPEN:   # dynamic island (the recording has its own)
        c.drawRRect(rrect(-44, -SCR_H / 2 + 10, 88, 25, 12.5), paint((8, 8, 10)))
    c.restore()
    c.restore()


# ---------------------------------------------------------------- S04: 70+
COUNT_STEPS = [0, 9, 18, 27, 36, 45, 54, 63, 70]
W70 = F_COUNT.measureText("70")
WPLUS = F_PLUS.measureText("+")
GAP = 6.0
X_RIGHT = COUNT_X - (W70 + GAP + WPLUS) / 2 + W70      # digits are right-aligned here


def draw_count(c, t):
    if t < COUNT[0] or t >= COUNT_OUT[1]:
        return
    k = prog(t, COUNT)
    i = min(int(k * (len(COUNT_STEPS) - 1) + 1e-6), len(COUNT_STEPS) - 1)
    val = str(COUNT_STEPS[i])
    t_step = COUNT[0] + i * (COUNT[1] - COUNT[0]) / (len(COUNT_STEPS) - 1)
    rise = 22 * (1 - ease_out_cubic((t - t_step) / 0.06))
    s_in, a_in, _ = pop_scale(t, COUNT[0], dur=0.30, s0=0.7)
    q = prog(t, COUNT_OUT)
    s = s_in * (1 - 0.35 * ease_in_cubic(q))
    a = a_in * (1 - smooth(q))
    cy = COUNT_BASE - 75
    c.save()
    c.translate(COUNT_X, cy)
    c.scale(s, s)
    c.translate(-COUNT_X, -cy)
    wv = F_COUNT.measureText(val)
    c.drawString(val, X_RIGHT - wv, COUNT_BASE + 8 + rise, F_COUNT, shadow_paint(0.40 * a, 16))
    c.drawString(val, X_RIGHT - wv, COUNT_BASE + rise, F_COUNT, paint(WHITE, a))
    if t >= PLUS:
        ps, pa, pu = pop_scale(t, PLUS, dur=0.30, s0=0.3, back=2.4)
        px, py = X_RIGHT + GAP + WPLUS / 2, COUNT_BASE - 72
        c.save()
        c.translate(px, py)
        c.rotate(-30 * (1 - ease_out_cubic(pu)))
        c.scale(ps, ps)
        c.drawString("+", -WPLUS / 2, 60 + 6, F_PLUS, shadow_paint(0.35 * a * pa, 12))
        c.drawString("+", -WPLUS / 2, 60, F_PLUS, paint(ORANGE, a * pa))
        c.restore()
    c.restore()


# ---------------------------------------------------------------- S05: professions
def wave(t, i):
    return 1 + 0.12 * keyframes(t - (WAVE + 0.07 * i), [(0, 0), (0.10, 1), (0.26, -0.25), (0.38, 0)])


def draw_ai(c, t):
    cx, cy = SLOT["ai"]
    cy += float_dy(t, 0.0)
    out = PROF_OUT
    for j, (name, ox, oy, rot) in enumerate(FAN):
        t0 = PROF[0] + DEAL * j
        if t < t0:
            continue
        k = ease_out_back(prog(t, (t0, t0 + 0.34)), 1.5)

        def card(name=name, ox=ox, oy=oy, rot=rot, k=k):
            x, y = cx + ox * k, cy + oy * k
            c.save()
            c.translate(x, y)
            c.rotate(rot * k)
            c.drawRRect(rrect(-CARD / 2 + 4, -CARD / 2 + 14, CARD - 8, CARD - 4, 36), shadow_paint(0.40, 16))
            if name == "ai_claude":      # already an app-icon card
                draw_fit(c, IMG[name], 0, 0, CARD)
            else:
                c.drawRRect(rrect(-CARD / 2, -CARD / 2, CARD, CARD, 36), paint(WHITE))
                draw_fit(c, IMG[name], 0, 0, CARD * 0.56)
            c.restore()

        sw = wave(t, 0)
        c.save()
        c.translate(cx, cy)
        c.scale(sw, sw)
        c.translate(-cx, -cy)
        popped(c, t, t0, cx, cy, card, rot0=0.0, out=out + 0.02 * j)
        c.restore()


def draw_icon(c, t, key, img, i, phase):
    cx, cy = SLOT[key]
    cy += float_dy(t, phase)
    sw = wave(t, i)

    def body():
        sz = ICON_SIZE[key]
        c.drawOval(skia.Rect.MakeXYWH(cx - sz * 0.38, cy + sz * 0.40, sz * 0.76, sz * 0.14), shadow_paint(0.30, 14))
        draw_fit(c, IMG[img], cx, cy, sz)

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


# ---------------------------------------------------------------- S06: app icon + link + download
def draw_app(c, t):
    if t < APP_POP:
        return
    cx, cy = APP_C
    cy += float_dy(t, 0.5)

    def icon():
        c.drawRRect(rrect(cx - APP_S / 2 + 6, cy - APP_S / 2 + 16, APP_S - 12, APP_S - 6, 44), shadow_paint(0.45, 18))
        c.drawRRect(rrect(cx - APP_S / 2, cy - APP_S / 2, APP_S, APP_S, 44), paint(WHITE))
        draw_fit(c, IMG["ustoz_mark"], cx, cy, APP_S * 0.60)

    popped(c, t, APP_POP, cx, cy, icon)
    # chevrons pointing down to the link, cascading
    fade = 1 - smooth(prog(t, (DL[0] - 0.12, DL[0] + 0.06)))
    for i in range(3):
        t0 = CHEV_IN + 0.06 * i
        if t < t0 or fade <= 0:
            continue
        a_in = smooth((t - t0) / 0.15)
        pulse = 0.55 + 0.45 * max(0.0, math.sin(2 * math.pi * (1.4 * (t - CHEV_IN) - 0.22 * i)))
        y = cy + APP_S / 2 + 58 + 46 * i + 6 * math.sin(2 * math.pi * 1.4 * (t - CHEV_IN))
        p = skia.Path()
        p.moveTo(cx - 30, y - 14)
        p.lineTo(cx, y + 14)
        p.lineTo(cx + 30, y - 14)
        sp = stroke(WHITE, 11, a_in * fade * pulse, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
        c.drawPath(p, shadow_paint(0.30 * a_in * fade, 6))
        c.drawPath(p, sp)
    # download ring
    if t >= DL[0] - 0.08:
        r = APP_S / 2 + 26
        a = smooth((t - (DL[0] - 0.08)) / 0.12)
        c.drawCircle(cx, cy, r, stroke(WHITE, 9, 0.28 * a))
        k = ease_out_cubic(prog(t, DL)) if t < DL[1] else 1.0
        if k > 0:
            arc = skia.Path()
            arc.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), -90, 359.9 * k)
            c.drawPath(arc, stroke(GREEN, 9, a, StrokeCap=skia.Paint.kRound_Cap))
        stamp(c, t, DL_CHECK, cx + APP_S / 2 + 8, cy - APP_S / 2 - 8, GREEN)


# ---------------------------------------------------------------- frame
ACTIVE = [(TERM_POP, TERM_OUT[1] + 0.02), (PHONE_IN[0], PHONE_OUT[1] + 0.02), (PROF[0], PROF_OUT + 0.62),
          (APP_POP, END + 1)]


def active(t):
    return any(a <= t < b for a, b in ACTIVE)


def compose(vid, t, out):
    surf = skia.Surface(out)
    c = surf.getCanvas()
    c.drawImage(vid, 0, 0)
    draw_terminal(c, t)
    draw_phone(c, t)
    draw_count(c, t)
    draw_profs(c, t)
    draw_app(c, t)
    return out


MOVES = [(TERM_POP, TERM_POP + 0.36, 6), (TERM_STAMP, TERM_STAMP + 0.3, 4), (*TERM_OUT, 8), (*PHONE_IN, 8),
         (SPLASH, SPLASH + 0.4, 4), (APP_OPEN, APP_OPEN + 0.3, 4), (*PHONE_OUT, 8), (COUNT[0], PLUS + 0.32, 4),
         (COUNT_OUT[0], COUNT_OUT[1], 6), (PROF[0], PROF[0] + 0.5, 6), (PROF[1], PROF[1] + 0.36, 6),
         (PROF[2], PROF[2] + 0.36, 6), (PROF[3], PROF[3] + 0.36, 6), (WAVE, WAVE + 0.6, 4),
         (PROF_OUT, PROF_OUT + 0.45, 6), (APP_POP, APP_POP + 0.36, 6), (DL_CHECK, DL_CHECK + 0.3, 4)]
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
        print(dict(MONO_ADV=MONO_ADV, cmd_px=(len(CMD) + 2) * MONO_ADV, PH=(PH_W, PH_H), phone_x=(PCX - PH_W / 2, PCX + PH_W / 2),
                   phone_y=(PCY - PH_H / 2, PCY + PH_H / 2), X_RIGHT=X_RIGHT, scr_frames=len(SCR)))
