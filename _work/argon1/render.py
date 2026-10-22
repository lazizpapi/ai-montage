"""argon1 montage (sources/argon/1argon.mp4, 41.21 s, 1920x1080 29.97 fps): the Gemini 4 Argon intro.

"Nihoyat hammamiz kutgan Gemini 4 Argon sunʼiy intellekt modeli taqdim qilindi. U bilan hozir odamlar Garri
 Potterdagi xuddi mana shunaqa shaxmat oʻyinini yoki mana bunaqa arkad stildagi oʻyinlarni yoki boʻlmasa mana bunaqa
 3D obyektlarni ham yaratishyapti. Bugungi videoda bizlar Gemini 4 Argon … narxi va uni tezligini … Opus 5.5 va
 GPT 6 Astraga taqqoslashtirib koʻramiz. Nimaga Opus Fable emas … tanlaganman. Siz esa bemalol … boshladik."

Series look (argon): Google's own language. Google Sans Flex, white + Google blue, Material pills/cards, the Gemini
app's off-white page as the B-roll surface, the Gemini sparkle (vector, its own colours).

B01  1.10-4.50   hook lockup on the left wall: sparkle spins in, "Gemini" "4" blur in, "Argon" pops big, blue pill
                 "Yangi model" on "taqdim"
B02  4.44-14.04  the white Gemini page comes up; the lockup flies into its header ("✦ Gemini [4 Argon ▾]");
                 carousel of the three game recordings (placeholders until assets/game1-3.npy exist), one slide
                 per "mana"; Material page indicator; the page goes back down before "Bugungi"
B03  15.00-24.9  small lockup left + "Narx" / "Tezlik" chips; Claude (Opus 5.5) and ChatGPT (GPT-6 Astra) right;
                 on "taqqoslashtirib" everything flies into a comparison card low centre (skeleton cells)
B04  24.56-36.4  Claude model picker on the left wall: rows flash on their names, "?" badge, Opus lifts + "Yangi",
                 Fable dims, ✓, a cursor clicks Opus on "tanlaganman" (Material ripple)
B05  37.57-end   🥤 left, 🍿 right; on "boshladik" the white page covers the frame and the sparkle spins in
                 (2argon pulls the page back down)

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4
"""
import math
import os
import subprocess
import sys

import numpy as np
import skia
from PIL import Image, ImageDraw

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
SRC = f"{ROOT}/sources/argon/1argon.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1920, 1080
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 1235
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds)
# words (MMS_FA): Gemini 1.18 · toʻrt 1.62 · Argon 2.04 · taqdim 3.50 · U bilan 4.46 · Garri 5.52 · mana 6.70 ·
#   shaxmat 7.30 · mana 8.46 · arkad 9.22 · mana 11.50 · uch de 12.03 · yaratishyapti 13.22–13.90 · Bugungi 14.06 ·
#   Gemini 15.05 · toʻrt 15.47 · Argon 15.85 · narxi 17.15 · tezligini 18.21 · Opus 20.79 · GPT 21.81 ·
#   Astraga 22.57 · taqqoslashtirib 23.35 · koʻramiz 24.07–24.49 · Nimaga 24.63 · Opus 24.99 · Fable 25.35 ·
#   savol 26.31 · Opus 27.55 · Fable 29.37 · yaxshiroq 30.87 · yangiroq 31.69 · Opus 33.97 · tanlaganman 35.45 ·
#   ichadigan 37.63 · yeydigan 38.26 · boshladik 40.60–41.06 · end 41.21
HOOK_ZOOM, ZOOM_C = 0.045, (960.0, 430.0)   # 0 -> PAGE_IN: a slow push-in on his face under the hook
SPARK = 1.10                    # "Gemini": the sparkle spins in
W_GEMINI = 1.16
W_FOUR = 1.58                   # "toʻrt"
W_ARGON = 2.00                  # "Argon": pops big
PILL = 3.46                     # "taqdim qilindi": "Yangi model"
PILL_OUT = 4.24
PAGE_IN = (4.44, 4.90)          # "U bilan": the page comes up, the lockup flies into its header
CARD_IN = 5.46                  # "Garri": the carousel lands, card 1 (chess) centred
SLIDES = [(8.38, 8.80), (11.42, 11.84)]   # "mana" 8.46 -> arcade, "mana" 11.50 -> 3D
PAGE_OUT = (13.64, 14.04)       # back to him before "Bugungi"
L_SPARK = 14.98                 # "Gemini": small lockup on the left wall
L_WORDS = [15.03, 15.44, 15.80] # Gemini · 4 · Argon
CHIP_NARX = 17.11               # "narxi"
CHIP_TEZ = 18.17                # "tezligini"
LOGO_OPUS = 20.73               # "Opus 5.5"
LOGO_GPT = 21.75                # "GPT 6 Astra"
TABLE = 23.28                   # "taqqoslashtirib": the card rises, everything flies into it
TABLE_FLY = 0.46
TABLE_OUT = 24.56
PICK_POP = 24.60                # "Nimaga": the Claude model picker
FLASH = [24.95, 25.31]          # "Opus", "Fable"
QMARK = 26.25                   # "savol"
OPUS_UP = 27.50                 # "Opus 5.5": ? spins out, Opus row selected + "Yangi"
FABLE_DIM = 29.33               # "Fable 5.1"
CHECK = 30.83                   # "yaxshiroq"
NEWER = 31.66                   # "yangiroq": the "Yangi" pill pulses
CUR_IN = (34.55, 35.30)         # the cursor glides onto the Opus row
CLICK = 35.40                   # "tanlaganman"
PICK_OUT = 36.10
DRINK = 37.57                   # "ichadigan": 🥤
POPCORN = 38.20                 # "yeydigan"
END_PAGE = (40.48, 40.90)       # "boshladik": the page covers the frame
END_SPARK = 40.70

SFX = [  # (time, kind, peak dB, pan -1..1); voice peaks ~-1.5 dB
    (SPARK + 0.02, "pop", -28, -0.5),
    (PAGE_IN[0] + 0.02, "swish", -31, 0.0),
    (CARD_IN + 0.04, "tick", -29, 0.0),
    (SLIDES[0][1] - 0.06, "tick", -30, 0.0),
    (SLIDES[1][1] - 0.06, "tick", -30, 0.0),
    (PAGE_OUT[0] + 0.02, "swish", -32, 0.0),
    (LOGO_OPUS + 0.02, "pop", -28, 0.5),
    (LOGO_GPT + 0.02, "pop", -28, 0.6),
    (TABLE + TABLE_FLY, "clunk", -27, 0.0),
    (CLICK, "click", -26, -0.5),
    (DRINK + 0.02, "pop", -28, -0.5),
    (POPCORN + 0.02, "pop", -28, 0.5),
    (END_PAGE[0] + 0.02, "swish", -31, 0.0),
]

# ---------------------------------------------------------------- look
WHITE = (255, 255, 255)
INK = (31, 31, 31)              # Gemini app text
INK2 = (68, 71, 70)             # secondary icons
GREY_TXT = (95, 99, 104)
BLUE = (11, 87, 208)            # Google primary
BLUE_SOFT = (211, 227, 253)     # tonal blue (selected)
SURFACE = (240, 244, 249)       # Gemini chips
SKEL = (226, 231, 238)
DIVIDER = (225, 227, 225)
DOT = (196, 199, 197)
PAGE = (248, 250, 253)

# hook lockup (screen px, left blue wall, above the orange monitor)
SPK_H = (151.0, 191.0, 118.0)   # sparkle centre + tip-to-tip size
GEM_H = (232.0, 236.0, 100.0)   # "Gemini 4": x, baseline, size
ARG_H = (84.0, 410.0, 184.0)    # "Argon"
PILL_XY = (96.0, 472.0, 64.0)
# the page header (Gemini app top bar)
SPK_P = (91.0, 79.0, 54.0)
GEM_P = (136.0, 96.0, 44.0)
CHIP_P = (290.0, 56.0, 50.0)    # x, y, h
CHIPTXT_P = (312.0, 92.0, 30.0)
# carousel
CARD_W, CARD_H, CARD_R = 1280.0, 720.0, 36.0
CAR_Y = 560.0
CAR_STEP = 1340.0
GAMES = ["Garri Potter shaxmati", "Arkada oʻyini", "3D obyektlar"]
# B03
SMALL = (84.0, 130.0, 0.6)      # the hook lockup, scaled about (x, y)
CHIP_Y, CHIP_HH = 360.0, 72.0
LOGO_C = {"claude": (1440.0, 250.0), "chatgpt": (1712.0, 250.0)}
LOGO_S = 170.0
TB = (400.0, 726.0, 1120.0, 300.0)   # comparison card x, y, w, h
TB_LABEL_W = 240.0
TB_HEAD_H = 112.0
# B04 picker
PK = (84.0, 146.0, 540.0, 318.0)     # card x, y, w, h
ROW_H = 92.0
# B05
EMO = {"drink": (330.0, 300.0, 250.0), "popcorn": (1610.0, 300.0, 240.0)}


# ---------------------------------------------------------------- helpers (rea6)
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, t):
    return a + (b - a) * t


def lerp3(a, b, t):
    return tuple(lerp(x, y, t) for x, y in zip(a, b))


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


TF = {w: skia.Typeface.MakeFromFile(f"{SP}/fonts/GoogleSansFlex-{w}.ttf") for w in (400, 500, 700)}
_FONTS = {}


def font(size, w=500):
    key = (round(size, 2), w)
    if key not in _FONTS:
        f = skia.Font(TF[w], size)
        f.setSubpixel(True)
        f.setHinting(skia.FontHinting.kNone)
        f.setLinearMetrics(True)
        f.setEdging(skia.Font.Edging.kAntiAlias)
        _FONTS[key] = f
    return _FONTS[key]


def tw(s, size, w=500):
    return font(size, w).measureText(s)


def text(c, s, x, base, size, w=500, rgb=WHITE, a=1.0, sh=0.0):
    """Google Sans text; sh > 0 adds the house soft shadow (for white text on the footage)"""
    if a <= 0.002:
        return
    f = font(size, w)
    if sh > 0:
        c.drawString(s, x, base + size * 0.06, f, shadow_paint(sh * a, size * 0.07))
    c.drawString(s, x, base, f, paint(rgb, a))


CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())
SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def to_skia(arr, alpha=skia.kUnpremul_AlphaType):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.kRGBA_8888_ColorType, alphaType=alpha)


def load(name):
    return to_skia(np.array(Image.open(f"{SP}/assets/{name}.png").convert("RGBA"))).withDefaultMipmaps()


IMG = {n: load(n) for n in ("claude", "chatgpt", "drink", "popcorn")}


def sprite(c, img, cx, cy, box, alpha=1.0, sh=True):
    """a bare cut-out fitted in a box, with the house drop shadow (y 3.2 %, blur 4.3 %, 0.31)"""
    k = box / max(img.width(), img.height())
    w, h = img.width() * k, img.height() * k
    r = skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h)
    if sh:
        f = skia.ImageFilters.DropShadowOnly(0, box * 0.032, box * 0.043 / 2, box * 0.043 / 2,
                                             skia.Color4f(0, 0, 0, 0.31 * alpha).toColor())
        c.drawImageRect(img, r, CUBIC, skia.Paint(ImageFilter=f))
    c.drawImageRect(img, r, CUBIC, skia.Paint(Alphaf=alpha))


def pop_scale(t, t0, dur=0.36, s0=0.55, back=1.8):
    u = (t - t0) / dur
    return s0 + (1 - s0) * ease_out_back(u, back), smooth(u / 0.3), u


def popped(c, t, t0, cx, cy, draw, rot0=6.0, out=None, out_dur=0.22, s0=0.55, dur=0.36):
    """draw() under an overshoot pop about (cx, cy); optional ease-in-back exit at `out`"""
    if t < t0 or (out is not None and t >= out + out_dur):
        return
    s, a, u = pop_scale(t, t0, dur, s0)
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


def blur_in(c, t, t0, cx, cy, draw, dur=0.20):
    """seq01's word blur-in: opacity 0 -> 1, blur 12 -> 0 px, scale 1.04 -> 1"""
    if t < t0:
        return
    k = clamp((t - t0) / dur)
    if k >= 1:
        draw()
        return
    s = lerp(1.04, 1.0, ease_out_cubic(k))
    sig = 6.0 * (1 - k)
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.translate(-cx, -cy)
    lp = skia.Paint(Alphaf=smooth(k))
    if sig > 0.05:
        lp.setImageFilter(skia.ImageFilters.Blur(sig, sig))
    c.saveLayer(None, lp)
    draw()
    c.restore()
    c.restore()


def float_dy(t, phase):
    return 6 * math.sin(2 * math.pi * t / 2.8 + phase)


# ---------------------------------------------------------------- the Gemini sparkle (vector, the logo's own colours)
def _sparkle_tex():
    """logos/gemini.png keyed off white, colours pushed outward so the vector edge never picks up the white fringe"""
    a = np.asarray(Image.open(f"{ROOT}/logos/gemini.png").convert("RGB")).astype(np.float32)
    al = np.clip((255 - a.min(2) - 60) / 120.0, 0, 1)
    def gblur(x, r=14):   # three box passes ≈ gaussian
        for _ in range(3):
            for ax in (0, 1):
                p = np.pad(x, [(r + 1, r) if a == ax else (0, 0) for a in (0, 1)], mode="edge")
                cs = np.cumsum(p, axis=ax)
                x = (np.take(cs, range(2 * r + 1, p.shape[ax]), axis=ax)
                     - np.take(cs, range(0, p.shape[ax] - 2 * r - 1), axis=ax)) / (2 * r + 1)
        return x
    num = [gblur(a[..., i] * al) for i in range(3)]
    den = gblur(al)
    ext = np.stack(num, -1) / np.maximum(den[..., None], 1e-4)
    rgb = np.where(al[..., None] > 0.98, a, ext)
    out = np.dstack([np.clip(rgb, 0, 255), np.full(al.shape, 255)]).astype(np.uint8)
    return to_skia(out, skia.kOpaque_AlphaType)


SPK_TEX = _sparkle_tex()
SPK_N = SPK_TEX.width()          # 554, centre 276, radius 276
SPK_PATH = skia.Path()
_k, _R, _C = 0.68, 270.0, 277.0
SPK_PATH.moveTo(_C, _C - _R)
for (ax, ay), (bx, by) in [((0, -1), (1, 0)), ((1, 0), (0, 1)), ((0, 1), (-1, 0)), ((-1, 0), (0, -1))]:
    # cubic from tip a to tip b, controls pulled along each tip's axis toward the centre
    SPK_PATH.cubicTo(_C + _R * ax * _k, _C + _R * ay * _k, _C + _R * bx * _k, _C + _R * by * _k,
                     _C + _R * bx, _C + _R * by)
SPK_PATH.close()
SPK_SHADOW = skia.Path(SPK_PATH)
SPK_SHADOW.offset(0, 18)
SPK_SHADER = SPK_TEX.makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, SMP)


def sparkle(c, cx, cy, size, rot=0.0, alpha=1.0, sh=True):
    if alpha <= 0.002 or size < 1:
        return
    k = size / (2 * _R + 12)
    c.save()
    c.translate(cx, cy)
    c.rotate(rot)
    c.scale(k, k)
    c.translate(-_C, -_C)
    if sh:
        c.drawPath(SPK_SHADOW, shadow_paint(0.28 * alpha, 22))
    c.drawPath(SPK_PATH, skia.Paint(AntiAlias=True, Shader=SPK_SHADER, Alphaf=alpha))
    c.drawPath(SPK_PATH, skia.Paint(AntiAlias=True, Shader=SPK_SHADER, Alphaf=alpha, Style=skia.Paint.kStroke_Style,
                                    StrokeWidth=12, StrokeJoin=skia.Paint.kRound_Join))
    c.restore()


def sparkle_in(t, t0, dur=0.42):
    """(scale, rotation, alpha): spins in 90° -> 0 with an overshoot"""
    u = (t - t0) / dur
    return lerp(0.3, 1.0, ease_out_back(u, 1.6)), 90 * (1 - ease_out_cubic(u)), smooth(u / 0.35)


# ---------------------------------------------------------------- B01/B02 hook lockup -> page header
X_FOUR_H = GEM_H[0] + tw("Gemini ", GEM_H[2])
X_FOUR_P = GEM_P[0] + tw("Gemini ", GEM_P[2])     # (unused: in the header the 4 sits in the chip)
X_ARG_P = CHIPTXT_P[0] + tw("4 ", CHIPTXT_P[2])
CHIP_W = tw("4 Argon", CHIPTXT_P[2]) + 76


def draw_lockup_hook(c, t, sh=0.32):
    """the hook state (also drawn scaled for B03), with its word-timed entrances"""
    if t >= SPARK:
        s, r, a = sparkle_in(t, SPARK)
        sparkle(c, SPK_H[0], SPK_H[1], SPK_H[2] * s, r, a)
    gy = GEM_H[1] - GEM_H[2] * 0.36
    blur_in(c, t, W_GEMINI, GEM_H[0] + 150, gy,
            lambda: text(c, "Gemini", GEM_H[0], GEM_H[1], GEM_H[2], 500, WHITE, 1, sh))
    blur_in(c, t, W_FOUR, X_FOUR_H + 25, gy,
            lambda: text(c, "4", X_FOUR_H, GEM_H[1], GEM_H[2], 500, WHITE, 1, sh))

    def argon():
        text(c, "Argon", ARG_H[0], ARG_H[1], ARG_H[2], 700, WHITE, 1, sh)
    popped(c, t, W_ARGON, ARG_H[0] + 60, ARG_H[1] - 60, argon, rot0=-4.0, s0=0.6)


def draw_pill(c, t):
    x, y, h = PILL_XY
    label = "Yangi model"
    w = tw(label, 36) + 96

    def body():
        r = rrect(x, y, w, h, h / 2)
        c.drawRRect(rrect(x, y + 6, w, h, h / 2), shadow_paint(0.28, 8))
        c.drawRRect(r, paint(BLUE))
        c.drawCircle(x + 36, y + h / 2, 9, paint(WHITE))
        text(c, label, x + 62, y + h / 2 + 13, 36, 500, WHITE)
    if t < PILL:
        return
    # slides out from under "Argon": a left-to-right reveal + a small drop
    k = ease_out_cubic(prog(t, (PILL, PILL + 0.32)))
    if t > PILL_OUT:
        popped(c, t, -10, x + w / 2, y + h / 2, body, rot0=0, out=PILL_OUT, out_dur=0.18)
        return
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x - 20, y - 40, (w + 40) * k + 1, h + 80))
    c.translate(0, -18 * (1 - k))
    c.saveLayer(None, skia.Paint(Alphaf=smooth(k / 0.5)))
    body()
    c.restore()
    c.restore()


def draw_header(c, a=1.0):
    """the Gemini app top bar on the page (final state)"""
    sparkle(c, SPK_P[0], SPK_P[1], SPK_P[2], 0, a, sh=False)
    text(c, "Gemini", GEM_P[0], GEM_P[1], GEM_P[2], 500, INK, a)
    draw_chip_bg(c, a)
    text(c, "4 Argon", CHIPTXT_P[0], CHIPTXT_P[1], CHIPTXT_P[2], 500, INK, a)


def draw_chip_bg(c, a):
    x, y, h = CHIP_P
    c.drawRRect(rrect(x, y, CHIP_W, h, h / 2), paint(SURFACE, a))
    ax = x + CHIP_W - 36
    p = skia.Path()
    p.moveTo(ax, y + 20)
    p.lineTo(ax + 16, y + 20)
    p.lineTo(ax + 8, y + 30)
    p.close()
    c.drawPath(p, paint(INK2, a))


def draw_lockup_fly(c, t):
    """PAGE_IN: the hook lockup glides and shrinks into the header while the page comes up under it"""
    k = ease_in_out_cubic(prog(t, PAGE_IN))
    oy = page_offset(t)

    def col(y):   # white over the footage, ink once the page is under it (the edge passes each word)
        u = smooth((y - oy + 30) / 60)
        return lerp3(WHITE, INK, u), 0.32 * (1 - u)
    sparkle(c, lerp(SPK_H[0], SPK_P[0], k), lerp(SPK_H[1], SPK_P[1], k), lerp(SPK_H[2], SPK_P[2], k), 0, 1,
            sh=k < 0.5)
    gy = lerp(GEM_H[1], GEM_P[1], k)
    rgb, sh = col(gy - 20)
    text(c, "Gemini", lerp(GEM_H[0], GEM_P[0], k), gy, lerp(GEM_H[2], GEM_P[2], k), 500, rgb, 1, sh)
    fa = 1 - smooth((k - 0.72) / 0.28)            # the flying "4" and "Argon" hand over to the chip text
    fy = lerp(GEM_H[1], CHIPTXT_P[1], k)
    rgb, sh = col(fy - 20)
    text(c, "4", lerp(X_FOUR_H, CHIPTXT_P[0], k), fy, lerp(GEM_H[2], CHIPTXT_P[2], k), 500, rgb, fa, sh)
    ay = lerp(ARG_H[1], CHIPTXT_P[1], k)
    rgb, sh = col(ay - 40 * (1 - k))
    text(c, "Argon", lerp(ARG_H[0], X_ARG_P, k), ay, lerp(ARG_H[2], CHIPTXT_P[2], k), 700, rgb, fa, sh)
    ca = smooth((k - 0.72) / 0.28)
    if ca > 0:
        draw_chip_bg(c, ca)
        text(c, "4 Argon", CHIPTXT_P[0], CHIPTXT_P[1], CHIPTXT_P[2], 500, INK, ca)


# ---------------------------------------------------------------- B02 page + carousel
def _load_games():
    g = {}
    for i in (1, 2, 3):
        p = f"{SP}/assets/game{i}.npy"
        if os.path.exists(p):
            g[i] = np.load(p, mmap_mode="r")
    return g


GAME_FR = _load_games()
GAME_T0 = [CARD_IN - 0.2, SLIDES[0][0] - 0.6, SLIDES[1][0] - 0.2]   # each recording starts as its card nears centre


def game_image(i, t):
    arr = GAME_FR[i]
    j = min(max(int((t - GAME_T0[i - 1]) * FPS), 0), len(arr) - 1)
    rgba = np.empty(arr.shape[1:3] + (4,), np.uint8)
    rgba[..., :3] = arr[j]
    rgba[..., 3] = 255
    return to_skia(rgba, skia.kOpaque_AlphaType)


def card_zoom(i, t):
    """slow push inside a card: the arcade cabinet's screen is small in its recording, so card 2 pushes in to 1.4x
    while it's centred, about a point that keeps the player's ship in frame"""
    if i != 2:
        return 1.0, (0.5, 0.5)
    return 1 + 0.4 * ease_in_out_cubic(prog(t, (SLIDES[0][1] + 0.3, SLIDES[1][0] - 0.2))), (0.505, 0.95)


def draw_placeholder(c, i, x, y, w, h):
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), paint((232, 237, 245)))
    cx, cy = x + w / 2, y + h / 2 - 30
    c.drawCircle(cx, cy, 64, paint(BLUE))
    p = skia.Path()
    p.moveTo(cx - 20, cy - 30)
    p.lineTo(cx + 32, cy)
    p.lineTo(cx - 20, cy + 30)
    p.close()
    c.drawPath(p, paint(WHITE, StrokeJoin=skia.Paint.kRound_Join))
    label = f"Video {i}  ·  {GAMES[i - 1]}"
    text(c, label, cx - tw(label, 36) / 2, cy + 130, 36, 500, GREY_TXT)


def car_pos(t):
    return sum(ease_in_out_cubic(prog(t, s)) for s in SLIDES)


def draw_carousel(c, t):
    if t < CARD_IN:
        return
    pos = car_pos(t)
    for i in (1, 2, 3):
        d = (i - 1) - pos
        if abs(d) > 1.6:
            continue
        t0 = CARD_IN + 0.07 * max(0, i - 1)
        if t < t0:
            continue
        u = (t - t0) / 0.42
        enter = ease_out_back(u, 1.4)
        a = smooth(u / 0.3)
        s = lerp(1.0, 0.88, min(1.0, abs(d))) * lerp(0.9, 1.0, enter)
        cx = W / 2 + d * CAR_STEP
        cy = CAR_Y + 70 * (1 - ease_out_cubic(u))
        c.save()
        c.translate(cx, cy)
        c.scale(s, s)
        r = rrect(-CARD_W / 2, -CARD_H / 2, CARD_W, CARD_H, CARD_R)
        if a < 0.998:
            c.saveLayer(None, skia.Paint(Alphaf=a))
        c.drawRRect(rrect(-CARD_W / 2 + 20, -CARD_H / 2 + 34, CARD_W - 40, CARD_H - 10, CARD_R),
                    shadow_paint(0.20, 30))
        c.save()
        c.clipRRect(r, True)
        if i in GAME_FR:
            z, (fx, fy) = card_zoom(i, t)
            px, py = -CARD_W / 2 + fx * CARD_W, -CARD_H / 2 + fy * CARD_H
            c.save()
            c.translate(px, py)
            c.scale(z, z)
            c.translate(-px, -py)
            c.drawImageRect(game_image(i, t), skia.Rect.MakeXYWH(-CARD_W / 2, -CARD_H / 2, CARD_W, CARD_H), CUBIC)
            c.restore()
        else:
            draw_placeholder(c, i, -CARD_W / 2, -CARD_H / 2, CARD_W, CARD_H)
        c.restore()
        if a < 0.998:
            c.restore()
        c.restore()
    # Material page indicator: the active slot stretches into a blue pill
    a = smooth((t - CARD_IN - 0.15) / 0.25)
    widths = [18 + 38 * max(0.0, 1 - abs(i - pos)) for i in range(3)]
    gap = 18
    x = W / 2 - (sum(widths) + 2 * gap) / 2
    y = CAR_Y + CARD_H / 2 + 56
    for i, wd in enumerate(widths):
        on = max(0.0, 1 - abs(i - pos))
        c.drawRRect(rrect(x, y - 9, wd, 18, 9), paint(lerp3(DOT, BLUE, on), a))
        x += wd + gap


def page_edge(c, y):
    """soft shadow on the page's leading (top) edge"""
    g = skia.GradientShader.MakeLinear([skia.Point(0, y - 90), skia.Point(0, y)],
                                       [skia.Color4f(0, 0, 0, 0).toColor(), skia.Color4f(0, 0, 0, 0.26).toColor()])
    c.drawRect(skia.Rect.MakeLTRB(0, y - 90, W, y), skia.Paint(Shader=g))


def page_offset(t):
    """0 = the page fills the frame, H = below the frame"""
    if t < PAGE_OUT[0]:
        return H * (1 - ease_in_out_cubic(prog(t, PAGE_IN)))
    return H * ease_in_out_cubic(prog(t, PAGE_OUT))


def draw_page(c, t):
    oy = page_offset(t)
    if oy >= H - 0.5:
        return
    c.save()
    c.translate(0, oy)
    if oy > 0.5:
        page_edge(c, 0)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), paint(PAGE))
    if t >= PAGE_IN[1]:
        draw_header(c)
    draw_carousel(c, t)
    c.restore()


# ---------------------------------------------------------------- B03 lockup + chips + logos -> comparison card
def chip(c, cx, cy, kind, s=1.0, a=1.0, fill=WHITE, sh=1.0):
    """white pill with a blue icon disc: "$ Narx" / "⚡ Tezlik" (centred at cx, cy)"""
    label = "Narx" if kind == "narx" else "Tezlik"
    h = CHIP_HH
    w = 20 + 2 * 24 + 14 + tw(label, 34) + 28
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    x, y = -w / 2, -h / 2
    if sh > 0.01:
        c.drawRRect(rrect(x, y + 6, w, h, h / 2), shadow_paint(0.26 * a * sh, 9))
    c.drawRRect(rrect(x, y, w, h, h / 2), paint(fill, a))
    ix, iy = x + 20 + 24, 0
    c.drawCircle(ix, iy, 24, paint(BLUE, a))
    if kind == "narx":
        text(c, "$", ix - tw("$", 32, 700) / 2, iy + 11, 32, 700, WHITE, a)
    else:   # Material "bolt"
        p = skia.Path()
        for j, (px, py) in enumerate([(3, -15), (-9, 2), (-1, 2), (-4, 15), (9, -3), (1, -3)]):
            (p.moveTo if j == 0 else p.lineTo)(ix + px, iy + py)
        p.close()
        c.drawPath(p, paint(WHITE, a, StrokeJoin=skia.Paint.kRound_Join))
    text(c, label, ix + 24 + 14, iy + 12, 34, 500, INK, a)
    c.restore()
    return w


CHIP_W_NARX = 20 + 48 + 14 + tw("Narx", 34) + 28
CHIP_W_TEZ = 20 + 48 + 14 + tw("Tezlik", 34) + 28
CHIP_C = {"narx": (84 + CHIP_W_NARX / 2, CHIP_Y), "tezlik": (84 + CHIP_W_NARX + 16 + CHIP_W_TEZ / 2, CHIP_Y)}


def logo_tile(c, key, cx, cy, size, a=1.0, sh=True):
    if key == "claude":
        sprite(c, IMG["claude"], cx, cy, size, a, sh)
        return
    r = size * 0.225   # ChatGPT's own app icon: black knot on a white rounded square
    if sh:
        c.drawRRect(rrect(cx - size / 2, cy - size / 2 + size * 0.032, size, size, r), shadow_paint(0.31 * a, size * 0.043))
    c.drawRRect(rrect(cx - size / 2, cy - size / 2, size, size, r), paint(WHITE, a))
    sprite(c, IMG["chatgpt"], cx, cy, size * 0.64, a, sh=False)


NAMES = {"gemini": "Gemini 4 Argon", "claude": "Opus 5.5", "chatgpt": "GPT-6 Astra"}


def name_pill(c, cx, top, s, a):
    h = 60
    w = tw(s, 30) + 48
    c.drawRRect(rrect(cx - w / 2, top + 5, w, h, h / 2), shadow_paint(0.24 * a, 8))
    c.drawRRect(rrect(cx - w / 2, top, w, h, h / 2), paint(WHITE, a))
    text(c, s, cx - w / 2 + 24, top + h / 2 + 11, 30, 500, INK, a)


# comparison card geometry
COL_W = (TB[2] - TB_LABEL_W) / 3
COL_X = [TB[0] + TB_LABEL_W + COL_W * (j + 0.5) for j in range(3)]
ROW_Y = [TB[1] + TB_HEAD_H + (TB[3] - TB_HEAD_H) * (j + 0.5) / 2 for j in range(2)]
TB_LOGO_Y, TB_LOGO_S = TB[1] + 46, 64.0
SMALL_SPK = (SMALL[0] + SMALL[2] * (SPK_H[0] - SMALL[0]), SMALL[1] + SMALL[2] * (SPK_H[1] - SMALL[1]),
             SMALL[2] * SPK_H[2])


def fly_k(t, i):
    return ease_in_out_cubic(prog(t, (TABLE + 0.05 * i, TABLE + 0.05 * i + TABLE_FLY - 0.1)))


def table_out_k(t):
    return ease_in_back(prog(t, (TABLE_OUT, TABLE_OUT + 0.30)), 1.6)


def draw_b03(c, t):
    if t < L_SPARK or t > TABLE_OUT + 0.4:
        return
    # the comparison card (behind what flies into it)
    if t >= TABLE:
        u = (t - TABLE) / 0.40
        ko = table_out_k(t)
        a = smooth(u / 0.3) * (1 - smooth((prog(t, (TABLE_OUT, TABLE_OUT + 0.30)) - 0.5) / 0.5))
        dy = 80 * (1 - ease_out_back(u, 1.3)) + 420 * ko
        c.save()
        c.translate(0, dy)
        c.saveLayer(None, skia.Paint(Alphaf=a))
        x, y, w, h = TB
        c.drawRRect(rrect(x + 10, y + 22, w - 20, h - 6, 32), shadow_paint(0.32, 26))
        c.drawRRect(rrect(x, y, w, h, 32), paint(WHITE))
        dv = stroke(DIVIDER, 2)
        c.drawLine(x + 28, y + TB_HEAD_H, x + w - 28, y + TB_HEAD_H, dv)
        c.drawLine(x + 28, ROW_Y[1] - (TB[3] - TB_HEAD_H) / 4, x + w - 28, ROW_Y[1] - (TB[3] - TB_HEAD_H) / 4, dv)
        na = smooth((t - TABLE - TABLE_FLY + 0.05) / 0.2)
        for j, key in enumerate(("gemini", "claude", "chatgpt")):
            s = NAMES[key]
            text(c, s, COL_X[j] - tw(s, 30) / 2, y + 102, 30, 500, INK, na)
            for r in range(2):   # skeleton cells: the numbers come later in the video
                pulse = 0.65 + 0.35 * math.sin(2 * math.pi * (t - TABLE) / 1.1 - 0.6 * j - 0.4 * r)
                bw = 150
                c.drawRRect(rrect(COL_X[j] - bw / 2, ROW_Y[r] - 12, bw, 24, 12), paint(SKEL, na * pulse))
        c.restore()
        c.restore()
    else:
        ko = 0.0
    dy_out = 420 * ko
    aout = 1 - smooth((prog(t, (TABLE_OUT, TABLE_OUT + 0.30)) - 0.5) / 0.5)

    # small lockup (the hook's, scaled): text fades as the sparkle flies off
    ta = 1 - smooth(prog(t, (TABLE, TABLE + 0.2)))
    if ta > 0:
        c.save()
        c.translate(SMALL[0], SMALL[1])
        c.scale(SMALL[2], SMALL[2])
        c.translate(-SMALL[0], -SMALL[1])
        if ta < 0.998:
            c.saveLayer(None, skia.Paint(Alphaf=ta))
        tt = t - L_WORDS[0] + W_GEMINI     # replay the hook's entrances on this beat
        tt4 = t - L_WORDS[1] + W_FOUR
        tta = t - L_WORDS[2] + W_ARGON
        blur_in(c, tt, W_GEMINI, GEM_H[0] + 150, GEM_H[1] - 36,
                lambda: text(c, "Gemini", GEM_H[0], GEM_H[1], GEM_H[2], 500, WHITE, 1, 0.34))
        blur_in(c, tt4, W_FOUR, X_FOUR_H + 25, GEM_H[1] - 36,
                lambda: text(c, "4", X_FOUR_H, GEM_H[1], GEM_H[2], 500, WHITE, 1, 0.34))
        popped(c, tta, W_ARGON, ARG_H[0] + 60, ARG_H[1] - 60,
               lambda: text(c, "Argon", ARG_H[0], ARG_H[1], ARG_H[2], 700, WHITE, 1, 0.34), rot0=-4.0, s0=0.6)
        if ta < 0.998:
            c.restore()
        c.restore()
    # flying members: sparkle, chips, logos
    k = fly_k(t, 0)
    s, r, a = sparkle_in(t, L_SPARK)
    sparkle(c, lerp(SMALL_SPK[0], COL_X[0], k), lerp(SMALL_SPK[1], TB_LOGO_Y, k) + dy_out,
            lerp(SMALL_SPK[2] * s, TB_LOGO_S * 1.05, k), r, a * aout, sh=k < 0.5)
    for i, (kind, t0) in enumerate((("narx", CHIP_NARX), ("tezlik", CHIP_TEZ))):
        if t < t0:
            continue
        k = fly_k(t, 1 + i)
        cx = lerp(CHIP_C[kind][0], TB[0] + 30 + 0.9 * (CHIP_W_NARX if kind == "narx" else CHIP_W_TEZ) / 2, k)
        cy = lerp(CHIP_C[kind][1], ROW_Y[i], k) + dy_out
        fill = lerp3(WHITE, SURFACE, k)
        popped(c, t, t0, cx, cy, lambda kind=kind, cx=cx, cy=cy, k=k, fill=fill:
               chip(c, cx, cy, kind, lerp(1.0, 0.9, k), aout, fill, 1 - k), rot0=-6.0)
    for j, (key, t0) in enumerate((("claude", LOGO_OPUS), ("chatgpt", LOGO_GPT))):
        if t < t0:
            continue
        k = fly_k(t, 3 + j)
        bx, by = LOGO_C[key]
        bob = float_dy(t, 1.3 * j) * (1 - k)
        cx, cy = lerp(bx, COL_X[1 + j], k), lerp(by + bob, TB_LOGO_Y, k) + dy_out
        sz = lerp(LOGO_S, TB_LOGO_S, k)
        pa = 1 - smooth(prog(t, (TABLE, TABLE + 0.18)))
        popped(c, t, t0, cx, cy, lambda key=key, cx=cx, cy=cy, sz=sz, pa=pa, bx=bx, by=by, bob=bob: (
            logo_tile(c, key, cx, cy, sz, aout, sh=True),
            pa > 0 and name_pill(c, bx, by + bob + LOGO_S / 2 + 24, NAMES[key], pa)), rot0=8.0)


# ---------------------------------------------------------------- B04 Claude model picker
ROWS = [("Opus 5.5", PK[1] + 104), ("Fable 5.1", PK[1] + 104 + ROW_H + 8)]
ROW_X0, ROW_X1 = PK[0] + 14, PK[0] + PK[2] - 14
TXT_X = PK[0] + 92
CUR_PTS = [(0, 0), (0, 17.4), (4.0, 13.7), (6.9, 20.3), (9.4, 19.2), (6.6, 12.8), (11.6, 12.8)]   # 1.4's arrow
CUR_PATH = skia.Path()
CUR_PATH.moveTo(*CUR_PTS[0])
for _pt in CUR_PTS[1:]:
    CUR_PATH.lineTo(*_pt)
CUR_PATH.close()
CUR_SCALE = 3.2
CUR_TIP = (ROW_X0 + 300.0, ROWS[0][1] + ROW_H * 0.58)
CUR_FROM = (420.0, 760.0)


def flash(t, t0):
    return keyframes(t - t0, [(0, 0), (0.08, 1), (0.30, 1), (0.55, 0)]) if t >= t0 else 0.0


def draw_cursor(c, t):
    if t < CUR_IN[0]:
        return
    k = ease_out_cubic(prog(t, CUR_IN))
    ctrl = (lerp(CUR_FROM[0], CUR_TIP[0], 0.2), lerp(CUR_FROM[1], CUR_TIP[1], 0.7))
    a1 = lerp(CUR_FROM[0], ctrl[0], k), lerp(CUR_FROM[1], ctrl[1], k)
    a2 = lerp(ctrl[0], CUR_TIP[0], k), lerp(ctrl[1], CUR_TIP[1], k)
    x, y = lerp(a1[0], a2[0], k), lerp(a1[1], a2[1], k)
    s = CUR_SCALE * (1 - 0.14 * keyframes(t - CLICK, [(0, 0), (0.06, 1), (0.18, 0)]))
    a = smooth(prog(t, (CUR_IN[0], CUR_IN[0] + 0.15)))
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.save()
    c.translate(0.35, 0.9)
    c.drawPath(CUR_PATH, paint((0, 0, 0), 0.38 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.9)))
    c.restore()
    c.drawPath(CUR_PATH, paint(WHITE, a, Style=skia.Paint.kStroke_Style, StrokeWidth=2.1,
                               StrokeJoin=skia.Paint.kRound_Join))
    c.drawPath(CUR_PATH, paint((0, 0, 0), a))
    c.restore()


def draw_picker(c, t):
    if t < PICK_POP or t > PICK_OUT + 0.3:
        return
    x, y, w, h = PK

    def body():
        c.drawRRect(rrect(x + 8, y + 18, w - 16, h - 6, 28), shadow_paint(0.34, 22))
        c.drawRRect(rrect(x, y, w, h, 28), paint(WHITE))
        sprite(c, IMG["claude"], x + 52, y + 50, 46, sh=False)
        text(c, "Claude", x + 88, y + 62, 34, 700, INK)
        c.drawLine(x + 24, y + 96, x + w - 24, y + 96, stroke(DIVIDER, 2))
        sel = ease_out_cubic(prog(t, (OPUS_UP, OPUS_UP + 0.25)))
        for j, (label, ry) in enumerate(ROWS):
            rr = rrect(ROW_X0, ry, ROW_X1 - ROW_X0, ROW_H, 22)
            dim = 1 - 0.65 * smooth(prog(t, (FABLE_DIM, FABLE_DIM + 0.25))) if j == 1 else 1.0
            lift = 1 + 0.035 * sel if j == 0 else 1.0
            fl = flash(t, FLASH[j])
            fill_a = max(fl * 0.85, sel if j == 0 else 0.0)
            cy = ry + ROW_H / 2
            c.save()
            c.translate((ROW_X0 + ROW_X1) / 2, cy)
            c.scale(lift, lift)
            c.translate(-(ROW_X0 + ROW_X1) / 2, -cy)
            if fill_a > 0.002:
                c.drawRRect(rr, paint(BLUE_SOFT, fill_a))
            if j == 0 and t >= CLICK:   # Material ripple from the click point
                u = prog(t, (CLICK, CLICK + 0.45))
                c.save()
                c.clipRRect(rr, True)
                c.drawCircle(CUR_TIP[0], CUR_TIP[1], lerp(20, 520, ease_out_cubic(u)), paint(BLUE, 0.22 * (1 - u)))
                c.restore()
            text(c, label, TXT_X, cy + 15, 42, 500, INK, dim)
            if j == 0 and t >= CHECK:   # ✓ in the leading slot draws on
                kk = ease_out_cubic(prog(t, (CHECK, CHECK + 0.28)))
                p = skia.Path()
                ox, oy = ROW_X0 + 26, cy - 2
                p.moveTo(ox, oy)
                p.lineTo(ox + 11, oy + 12)
                p.lineTo(ox + 34, oy - 14)
                me = skia.PathMeasure(p, False)
                seg = skia.Path()
                me_len = me.getLength()
                me.getSegment(0, me_len * kk, seg, True)
                pulse = 1 + 0.25 * keyframes(t - CLICK, [(0, 0), (0.08, 1), (0.24, 0)]) if t >= CLICK else 1.0
                c.save()
                c.translate(ox + 17, oy)
                c.scale(pulse, pulse)
                c.translate(-(ox + 17), -oy)
                c.drawPath(seg, stroke(BLUE, 7, 1, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))
                c.restore()
            if j == 0 and t >= OPUS_UP + 0.05:   # "Yangi" pill
                def yangi():
                    pw = tw("Yangi", 26) + 36
                    px = ROW_X1 - 22 - pw
                    ps = 1 + 0.18 * keyframes(t - NEWER, [(0, 0), (0.09, 1), (0.24, -0.15), (0.36, 0)])
                    c.translate(px + pw / 2, cy)
                    c.scale(ps, ps)
                    c.translate(-(px + pw / 2), -cy)
                    c.drawRRect(rrect(px, cy - 22, pw, 44, 22), paint(BLUE))
                    text(c, "Yangi", px + 18, cy + 9, 26, 500, WHITE)
                popped(c, t, OPUS_UP + 0.05, ROW_X1 - 70, cy, yangi, rot0=8.0)
            c.restore()
        # "?" badge on the top-right corner
        if t >= QMARK:
            qx, qy = x + w - 6, y + 4
            kq = prog(t, (OPUS_UP, OPUS_UP + 0.26))
            if kq < 1:
                def q():
                    c.drawCircle(qx, qy + 5, 46, shadow_paint(0.30, 8))
                    c.drawCircle(qx, qy, 46, paint(BLUE))
                    text(c, "?", qx - tw("?", 60, 700) / 2, qy + 21, 60, 700, WHITE)
                c.save()
                c.translate(qx, qy)
                c.rotate(200 * ease_in_cubic(kq))
                c.scale(1 - ease_in_back(kq, 1.6), 1 - ease_in_back(kq, 1.6))
                c.translate(-qx, -qy)
                popped(c, t, QMARK, qx, qy, q, rot0=24.0, s0=0.35)
                c.restore()

    popped(c, t, PICK_POP, x + w / 2, y + h / 2, body, rot0=-4.0, out=PICK_OUT)
    if t < PICK_OUT + 0.1:
        c.save()
        if t > PICK_OUT:
            c.saveLayer(None, skia.Paint(Alphaf=1 - smooth(prog(t, (PICK_OUT, PICK_OUT + 0.1)))))
        draw_cursor(c, t)
        if t > PICK_OUT:
            c.restore()
        c.restore()


# ---------------------------------------------------------------- B05 snacks + the closing page
def draw_snacks(c, t):
    for i, (key, t0) in enumerate((("drink", DRINK), ("popcorn", POPCORN))):
        if t < t0:
            continue
        cx, cy, sz = EMO[key]
        cy += float_dy(t, 1.7 * i)
        popped(c, t, t0, cx, cy, lambda key=key, cx=cx, cy=cy, sz=sz: sprite(c, IMG[key], cx, cy, sz),
               rot0=(-14.0 if i == 0 else 14.0))


def draw_end_page(c, t):
    if t < END_PAGE[0]:
        return
    oy = H * (1 - ease_in_out_cubic(prog(t, END_PAGE)))
    c.save()
    c.translate(0, oy)
    if oy > 0.5:
        page_edge(c, 0)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), paint(PAGE))
    c.restore()
    if t >= END_SPARK:
        s, r, a = sparkle_in(t, END_SPARK, dur=0.46)
        sparkle(c, W / 2, H / 2 + oy, 300 * s, r, a, sh=False)


# ---------------------------------------------------------------- frame
ACTIVE = [(0.0, PAGE_OUT[1] + 0.02), (L_SPARK, TABLE_OUT + 0.42), (PICK_POP, PICK_OUT + 0.32), (DRINK, END + 1)]


def active(t):
    return any(a <= t < b for a, b in ACTIVE)


def compose(vid, t, out):
    surf = skia.Surface(out)
    c = surf.getCanvas()
    if page_offset(t) > 0.5 or not (PAGE_IN[0] <= t < PAGE_OUT[1]):
        z = 1 + HOOK_ZOOM * smooth(prog(t, (0.0, PAGE_IN[1]))) if t < PAGE_IN[1] else 1.0
        if z > 1.0001:
            c.save()
            c.translate(*ZOOM_C)
            c.scale(z, z)
            c.translate(-ZOOM_C[0], -ZOOM_C[1])
            c.drawImageRect(vid, skia.Rect.MakeWH(W, H), CUBIC)
            c.restore()
        else:
            c.drawImage(vid, 0, 0)
    if t < PAGE_IN[0]:
        draw_lockup_hook(c, t)
    if t < PAGE_IN[0] + 0.3:
        draw_pill(c, t)
    draw_b03(c, t)
    draw_picker(c, t)
    draw_snacks(c, t)
    if PAGE_IN[0] <= t < PAGE_OUT[1]:
        draw_page(c, t)
        if t < PAGE_IN[1]:
            draw_lockup_fly(c, t)
    draw_end_page(c, t)
    return out


MOVES = [(SPARK, SPARK + 0.42, 6), (W_ARGON, W_ARGON + 0.36, 6), (PILL, PILL + 0.32, 6), (PILL_OUT, PILL_OUT + 0.2, 6),
         (*PAGE_IN, 20), (CARD_IN, CARD_IN + 0.6, 10), (*SLIDES[0], 12), (*SLIDES[1], 12), (*PAGE_OUT, 20),
         (L_SPARK, L_SPARK + 0.42, 6), (L_WORDS[2], L_WORDS[2] + 0.36, 6), (CHIP_NARX, CHIP_NARX + 0.36, 6),
         (CHIP_TEZ, CHIP_TEZ + 0.36, 6), (LOGO_OPUS, LOGO_OPUS + 0.36, 6), (LOGO_GPT, LOGO_GPT + 0.36, 6),
         (TABLE, TABLE + 0.7, 10), (TABLE_OUT, TABLE_OUT + 0.32, 14), (PICK_POP, PICK_POP + 0.36, 6),
         (QMARK, QMARK + 0.36, 6), (OPUS_UP, OPUS_UP + 0.4, 6), (NEWER, NEWER + 0.36, 4), (*CUR_IN, 8), (PICK_OUT, PICK_OUT + 0.24, 6),
         (DRINK, DRINK + 0.36, 6), (POPCORN, POPCORN + 0.36, 6), (*END_PAGE, 20), (END_SPARK, END_SPARK + 0.46, 6)]
SHUTTER = 0.5


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b + 0.02:
            n = max(n, k)
    return n


def render_frame(frame, t, out):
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
    return not active(t)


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
    tw_, th = tiles[0][1].size
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw_, rows * (th + 26)), "white")
    d = ImageDraw.Draw(sheet)
    for i, (t, im) in enumerate(tiles):
        x, y = (i % cols) * tw_, (i // cols) * (th + 26)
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
