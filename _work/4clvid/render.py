"""4clvid (sources/clvid/4clvid.mp4, 41.81 s, 3840x2160 29.97 fps). "Looping: tell Claude the flaws, again and again, but it eats your limit."

One object carries the clip: a loop track around one video card, on the left. Each lap the card gets sharper and the counter goes up.
The three stations are his three "yana": eye (koʻrasiz), pin (kamchilik), send (prompt). Then every lap bites the limit bar; when the
limit runs out the video freezes, and Max brings it back.

The video is the user's real short (sources/clvid/shorts/mid.mp4, muted). "Worse" versions are the same video blurred and desaturated.

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4
"""
import math
import os
import subprocess
import sys

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/clvid/4clvid.mp4"
SHORT = f"{ROOT}/sources/clvid/shorts/mid.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 3840, 2160
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 1253
END = NFRAMES / FPS
SHUTTER = 0.5

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
WORD_IN = 0.49         # "looping"
WORD_OUT = 6.26        # off before the cut at 6.57
RING_IN = 1.71         # "yaʼni"        the card rises, the track draws around it
CL_IN = 2.61           # "AI"           Claude's logo
LOOK = 3.65            # "koʻrib"       scan line over the card
LOOK_END = 4.14
MARK = 4.61            # "yoqmagan"     red circle on one spot
FIX = 5.79             # "ustida"       the spot is fixed
FIRST = 8.01           # "birinchi"     blur comes back, counter "1"
BAD = 9.29             # "yoqib"        thumbs-down, the card dims
BAD_OUT = 10.72
LOOP = 10.75           # "looping"      the arrow runs one lap
COMP_IN = 12.87        # "Claudeʼga"    the composer
PIN1 = 14.37           # "kamchiligi"   two red pins
PIN2 = 14.53
TAG1 = 16.65           # "prompt"
SEND1 = 16.92          # "berasiz"      send, counter 2, sharper
YANA1 = 17.58          # "yana videoni koʻrasiz"
YANA2 = 18.78          # "yana kamchiligini"
PIN3 = 18.96           # "kamchiligini"
YANA3 = 20.12          # "yana prompt"
TAG2 = 20.32           # "prompt"
SEND2 = 20.56          # "berasiz"      send, counter 3
COMP_OUT = 20.92       # "Va shunaqa"
TORT = 21.56           # "toʻrt"        counter 4
BESH = 21.84           # "besh"         counter 5, fully sharp
TK_IN = 22.90          # "oʻzingiz"     stage rises, the card grows to full height
TK_LEN = 0.42
OK = 24.27             # "darajaga"     ✓
TK_OUT = 24.84         # back to him by "Toʻgʻri"
TK_OUT_LEN = 0.38
BAR_IN = 26.80         # "limitingizni"
BITE = [28.06, 28.26, 28.42]   # "tez" "yeb" "qoʻyadi"
ROW_IN = 29.26         # "video"
HOURS = 30.52          # "besh soatlik"
RUN = (31.30, 32.15)   # "balkim yetishi"
RUN_OK = 32.16         # "mumkin"
RESET = 33.12          # "videongizning"
HARD = 33.52           # "qiyinligiga"
DRAIN = 34.68          # "yetmasligi"
FREEZE = 35.22         # "mumkin"       the limit is out: ✗, the video freezes and greys
BAR_OUT = 35.72
REVIVE = 38.31         # the jump cut before "xuddi": the video comes back
MAX_IN = 38.48         # "Claude"
STRETCH = 39.84        # "koʻp limit"
BETTER = 40.60         # "yaxshiroq"
BETTER_OK = 40.98      # "video"

PROMPT1 = [("Mana", 13.68, 13.80), ("shunaqa", 13.84, 14.06), ("shunaqa", 14.10, 14.35), ("kamchiligi", 14.40, 14.85), ("bor,", 14.88, 15.06),
           ("uni", 15.35, 15.46), ("ustida", 15.51, 15.80), ("yana", 15.87, 16.00), ("ishla", 16.09, 16.32)]
PROMPT2 = [("Yana", 18.81, 18.95), ("kamchiligi", 18.99, 19.40), ("bor,", 19.42, 19.57), ("ishla", 19.60, 19.83)]

# where the arrow is on the track, in laps: 0 = eye (top), 1/3 = pin, 2/3 = send
LAPS = [(CL_IN, -1 / 3), (LOOK, 0.0), (MARK, 1 / 3), (FIX, 2 / 3), (6.35, 1.0), (LOOP, 1.0), (11.85, 2.0), (PIN1, 2 + 1 / 3), (SEND1, 2 + 2 / 3),
        (YANA1, 3.0), (YANA2, 3 + 1 / 3), (YANA3, 3 + 2 / 3), (21.20, 4.0), (TORT, 5.0), (BESH, 6.0), (22.40, 6.0), (27.86, 6.0), (BITE[0], 7.0),
        (BITE[1], 8.0), (BITE[2], 9.0), (REVIVE, 9.0), (39.0, 10.0), (END, 10.0 + (END - 39.0) * 0.35)]
BLUR = [(RING_IN, 16), (FIX - 0.03, 16), (FIX + 0.2, 8), (FIRST - 0.02, 8), (FIRST + 0.2, 30), (SEND1, 30), (SEND1 + 0.22, 20), (SEND2, 20), (SEND2 + 0.2, 11),
        (TORT, 11), (TORT + 0.12, 5), (BESH, 5), (BESH + 0.3, 0)]
LEFT = [(BAR_IN, 100), (BITE[0], 100), (BITE[0] + 0.07, 72), (BITE[1], 72), (BITE[1] + 0.07, 46), (BITE[2], 46), (BITE[2] + 0.07, 24), (28.96, 24), (29.40, 100),
        (RUN[0], 100), (RUN[1], 28), (RESET, 28), (RESET + 0.36, 100), (DRAIN, 100), (FREEZE, 0)]
PROG = [(RUN[0], 0), (RUN[1], 100), (RESET, 100), (RESET + 0.12, 0), (DRAIN, 0), (FREEZE, 62)]

MOVES = [(WORD_IN, WORD_IN + 0.3, 4), (WORD_OUT, WORD_OUT + 0.24, 6), (RING_IN, RING_IN + 0.5, 8), (CL_IN, CL_IN + 0.3, 4), (LOOP, 11.85, 6), (COMP_IN, COMP_IN + 0.4, 6),
         (SEND1, YANA1, 4), (YANA1 - 0.3, YANA1, 4), (YANA2 - 0.3, YANA2, 4), (YANA3 - 0.3, YANA3, 4), (COMP_OUT, COMP_OUT + 0.3, 6), (21.0, 22.3, 12),
         (TK_IN, TK_IN + TK_LEN, 10), (TK_OUT, TK_OUT + TK_OUT_LEN, 10), (BAR_IN, BAR_IN + 0.4, 6), (27.86, BITE[2] + 0.1, 10), (BAR_OUT, BAR_OUT + 0.3, 6),
         (REVIVE, 39.0, 6), (MAX_IN, MAX_IN + 0.4, 6), (STRETCH, STRETCH + 0.34, 6)]
ACTIVE_FROM = WORD_IN

SFX = [  # (time, kind, peak dB, pan)
    (WORD_IN + 0.03, "pop", -28, 0.45), (RING_IN, "swish", -30, -0.5), (CL_IN + 0.03, "pop", -28, 0.45),
    (MARK, "scratch", -31, -0.5), (FIX, "ding", -32, -0.5), (BAD + 0.03, "pop", -28, -0.5), (LOOP, "swish", -31, -0.5),
    (COMP_IN + 0.03, "swish", -31, 0.45), (PIN1, "tick", -30, -0.5), (PIN2, "tick", -30, -0.5), (SEND1, "click", -26, 0.45),
    (YANA1, "tick", -29, -0.5), (YANA2, "tick", -29, -0.5), (YANA3, "tick", -29, -0.5), (SEND2, "click", -26, 0.45),
    (TORT, "tick", -29, -0.5), (BESH, "tick", -28, -0.5), (TK_IN, "swish", -29, 0.0), (OK, "ding", -28, 0.2), (TK_OUT, "swish", -30, 0.0),
    (BAR_IN + 0.03, "pop", -28, 0.45)] + [(b, "bite", -27, 0.45) for b in BITE] + [
    (HOURS + 0.03, "pop", -29, 0.45), (RUN_OK, "ding", -30, 0.45), (FREEZE, "thump", -27, 0.45),
    (REVIVE, "swish", -30, -0.5), (MAX_IN + 0.03, "pop", -27, 0.45), (STRETCH, "swish", -29, 0.45), (BETTER_OK, "ding", -28, 0.45)]

# ---------------------------------------------------------------- palette (Claude's own paper, ink and accent)
CREAM, CREAM_2, WHITE = (250, 249, 245), (240, 238, 230), (255, 255, 255)
INK, GREY, HAIR = (20, 20, 19), (115, 112, 104), (222, 219, 210)
ACCENT = (217, 119, 87)
RED, GREEN = (222, 52, 44), (34, 158, 88)

# ---------------------------------------------------------------- layout (px)
RX, RY = 720, 850                  # centre of the track and the card
TRACK_W, TRACK_H, TRACK_R = 900, 1440, 450
TRACK_STROKE = 34
CW, CH, CR = 620, 1102, 50         # the card at home
FULL_H = 1880                      # the card on the takeover
PINS = [(170, 330), (440, 690), (260, 900)]   # on the card, card pixels
SPOT = (330, 520)                  # the circled spot in the opening
RGT_X, RGT_W = 2690, 1060          # right zone
COMP_Y, COMP_H = 520, 660
BAR_Y, BAR_H, BAR_H_SHORT = 410, 760, 530

TF = {k: skia.Typeface.MakeFromFile(f"{SP}/fonts/{v}.ttf") for k, v in {
    "ui": "Inter-Regular", "uisb": "Inter-SemiBold", "bold": "InterDisplay-Bold", "xb": "InterDisplay-ExtraBold",
    "serif": "SourceSerif4-Display"}.items()}
_FONTS, _IMGS = {}, {}


# ---------------------------------------------------------------- easing + paint
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lerp(a, b, k):
    return a + (b - a) * k


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease_in_out(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_out(x):
    return 1 - (1 - clamp(x)) ** 3


def ease_in(x):
    return clamp(x) ** 3


def ease_out_back(x, back=1.7):
    x = clamp(x)
    return 1 + (back + 1) * (x - 1) ** 3 + back * (x - 1) ** 2


def bump(t, t0, amp, dur=0.26):
    x = (t - t0) / dur
    return amp * math.sin(math.pi * x) if 0 <= x <= 1 else 0.0


def keys(t, table):
    """piecewise smooth through (time, value) pairs, held at both ends"""
    if t <= table[0][0]:
        return table[0][1]
    for (t0, v0), (t1, v1) in zip(table, table[1:]):
        if t < t1:
            return lerp(v0, v1, smooth((t - t0) / (t1 - t0)))
    return table[-1][1]


def col(rgb, a=1.0):
    return skia.ColorSetARGB(int(255 * clamp(a)), *rgb)


def mix(a, b, k):
    return tuple(int(lerp(x, y, k)) for x, y in zip(a, b))


def paint(rgb, a=1.0, **kw):
    return skia.Paint(Color=col(rgb, a), AntiAlias=True, **kw)


def stroke(rgb, w, a=1.0, **kw):
    kw.setdefault("StrokeCap", skia.Paint.kRound_Cap)
    kw.setdefault("StrokeJoin", skia.Paint.kRound_Join)
    return paint(rgb, a, Style=skia.Paint.kStroke_Style, StrokeWidth=w, **kw)


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


def soft_shadow(c, x, y, w, h, r, a=0.30, sigma=46, dy=22):
    p = paint((0, 0, 0), a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sigma))
    c.drawRRect(rrect(x, y + dy, w, h, r), p)


def font(kind, size):
    key = (kind, round(size, 2))
    if key not in _FONTS:
        f = skia.Font(TF[kind], size)
        f.setSubpixel(True)
        f.setHinting(skia.FontHinting.kNone)
        f.setLinearMetrics(True)
        _FONTS[key] = f
    return _FONTS[key]


def tw(s, kind, size):
    return font(kind, size).measureText(s)


def text(c, s, x, base, kind, size, rgb=INK, a=1.0):
    c.drawString(s, x, base, font(kind, size), paint(rgb, a))


def ctext(c, s, cx, base, kind, size, rgb=INK, a=1.0):
    text(c, s, cx - tw(s, kind, size) / 2, base, kind, size, rgb, a)


def rtext(c, s, x, base, kind, size, rgb=INK, a=1.0):
    text(c, s, x - tw(s, kind, size), base, kind, size, rgb, a)


def image(name):
    if name not in _IMGS:
        arr = np.array(Image.open(f"{SP}/assets/{name}.png").convert("RGBA"))
        _IMGS[name] = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return _IMGS[name]


def draw_sprite(c, name, cx, cy, size, a=1.0, shadow=True):
    im = image(name)
    k = size / max(im.width(), im.height())
    w, h = im.width() * k, im.height() * k
    p = skia.Paint(AntiAlias=True, Alphaf=clamp(a))
    if shadow:
        p.setImageFilter(skia.ImageFilters.DropShadow(0, size * 0.025, size * 0.035, size * 0.035, col((0, 0, 0), 0.32)))
    c.drawImageRect(im, skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), p)


def popped(c, x, y, t, t0, fn, twist=-8.0, dur=0.30, t_out=None, out=0.22):
    """a pop with a settling twist and an optional shrink-out; fn draws around the origin"""
    k = (t - t0) / dur
    if k <= 0 or (t_out is not None and t >= t_out + out):
        return
    s = lerp(0.45, 1.0, ease_out_back(k, 2.0))
    a = clamp(k / 0.28)
    if t_out is not None and t > t_out:
        ko = (t - t_out) / out
        s *= 1 - ease_in(ko)
        a *= 1 - clamp((ko - 0.5) * 2)
    c.save()
    c.translate(x, y)
    c.rotate(twist * (1 - ease_out(k)))
    c.scale(s, s)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    fn(c)
    if a < 0.999:
        c.restore()
    c.restore()


def draw_on(c, path, pnt, k):
    if k <= 0:
        return
    if k < 1:
        total = 0.0
        m = skia.PathMeasure(path, False)
        while True:
            total += m.getLength()
            if not m.nextContour():
                break
        pnt.setPathEffect(skia.DashPathEffect.Make([total * k, total + 10], 0))
    c.drawPath(path, pnt)


def tick(c, cx, cy, r, rgb, k=1.0, w=None):
    """a check mark drawn on over k"""
    p = skia.Path()
    p.moveTo(cx - r * 0.5, cy + r * 0.02)
    p.lineTo(cx - r * 0.12, cy + r * 0.4)
    p.lineTo(cx + r * 0.55, cy - r * 0.38)
    draw_on(c, p, stroke(rgb, w or r * 0.24), k)


def badge(c, x, y, r, t, t0, rgb=GREEN, cross=False):
    """a stamp: disc with a white tick or ✗, 1.7 -> 1 then a small pulse"""
    k = clamp((t - t0) / 0.14)
    if k <= 0:
        return
    s = lerp(1.7, 1.0, ease_in(k)) + bump(t, t0 + 0.14, 0.06, 0.2)
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.saveLayerAlpha(None, int(255 * smooth(k * 2)))
    c.drawCircle(0, 6, r, paint((0, 0, 0), 0.25, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * 0.2)))
    c.drawCircle(0, 0, r, paint(rgb))
    d = clamp((t - t0 - 0.06) / 0.14)
    if cross:
        for i, (a, b) in enumerate((((-1, -1), (1, 1)), ((1, -1), (-1, 1)))):
            p = skia.Path()
            p.moveTo(a[0] * r * 0.4, a[1] * r * 0.4)
            p.lineTo(b[0] * r * 0.4, b[1] * r * 0.4)
            draw_on(c, p, stroke(WHITE, r * 0.22), clamp(d * 2 - i))
    else:
        tick(c, 0, 0, r, WHITE, d)
    c.restore()
    c.restore()


# ---------------------------------------------------------------- the video: the user's short, one continuous playthrough
FACE_H = FULL_H
FACE_W = int(round(FACE_H * 9 / 16 / 2)) * 2


class Clip:
    """frames are read in order; a jump (preview) restarts the decoder"""

    def __init__(self, path):
        self.path, self.proc, self.idx, self.img = path, None, -1, None

    def start(self, idx):
        if self.proc:
            self.proc.kill()
        self.proc = subprocess.Popen(
            [FFMPEG, "-v", "error", "-ss", f"{idx / FPS:.4f}", "-i", self.path, "-an",
             "-vf", f"fps={FPS_STR},scale={FACE_W}:{FACE_H}:flags=lanczos,format=rgba",
             "-f", "rawvideo", "-pix_fmt", "rgba", "-"], stdout=subprocess.PIPE, bufsize=FACE_W * FACE_H * 4)
        self.idx = idx - 1

    def get(self, t):
        idx = int(t * FPS + 1e-6)
        if idx != self.idx or self.img is None:
            if self.proc is None or idx < self.idx or idx > self.idx + 30:
                self.start(idx)
            raw = None
            while self.idx < idx:
                raw = self.proc.stdout.read(FACE_W * FACE_H * 4)
                self.idx += 1
            self.img = skia.Image.fromarray(np.frombuffer(raw, np.uint8).reshape(FACE_H, FACE_W, 4).copy(), colorType=skia.kRGBA_8888_ColorType)
        return self.img


VIDEO = Clip(SHORT)
SAMPLE = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def video_time(t):
    """the frozen stretch doesn't advance the video"""
    if t < FREEZE:
        return t
    if t < REVIVE:
        return FREEZE
    return t - (REVIVE - FREEZE)


def frozen(t):
    """1 while the limit is out"""
    return smooth((t - FREEZE) / 0.2) * (1 - smooth((t - REVIVE) / 0.24))


def card_home(t):
    return RX, RY, CW / FACE_W


def card_pose(t):
    """-> centre x, y, scale from face pixels"""
    x, y, s = card_home(t)
    g = ease_in_out((t - TK_IN) / TK_LEN) * (1 - ease_in_out((t - TK_OUT) / TK_OUT_LEN))
    x, y, s = lerp(x, W / 2, g), lerp(y, H / 2, g), lerp(s, 1.0, g)
    lift = (1 - ease_out_back((t - RING_IN) / 0.50, 1.1)) * 1700
    return x, y + lift, s


def draw_card(c, t):
    if t < RING_IN:
        return
    x, y, s = card_pose(t)
    s *= 1 + bump(t, SEND1, 0.03) + bump(t, SEND2, 0.03) + bump(t, TORT, 0.03, 0.2) + bump(t, BESH, 0.03, 0.2) + bump(t, REVIVE, 0.03) + bump(t, BETTER, 0.045, 0.3)
    w, h = FACE_W * s, FACE_H * s
    k_home = CW / FACE_W
    r = CR * s / k_home * (k_home / s) ** 0.5 if s > 0 else CR
    soft_shadow(c, x - w / 2, y - h / 2, w, h, r, a=0.4, sigma=60, dy=26)
    sigma = keys(t, BLUR) if t < BESH + 0.3 else 0.0
    dim = 0.38 * smooth((t - BAD) / 0.18) * (1 - smooth((t - LOOP) / 0.2))
    fz = frozen(t)
    sat = lerp(1.0, 0.45, sigma / 30) * (1 - fz) + 0.0 * fz
    dark = dim + 0.42 * fz
    c.save()
    c.translate(x, y)
    c.clipRRect(rrect(-w / 2, -h / 2, w, h, r), True)
    img = VIDEO.get(video_time(t))
    grow = 1 + 0.10 * clamp(sigma / 10)   # blur pulls in transparent edges, so the blurred video runs past the clip
    dst = skia.Rect.MakeXYWH(-w * grow / 2, -h * grow / 2, w * grow, h * grow)
    lum = (0.2126, 0.7152, 0.0722)
    m = []
    d = 1 - dark
    for i in range(3):
        row = [lum[j] * (1 - sat) + (sat if i == j else 0) for j in range(3)]
        m += [v * d for v in row] + [0, 0]
    m += [0, 0, 0, 1, 0]
    p = skia.Paint(AntiAlias=True, ColorFilter=skia.ColorFilters.Matrix(m))
    if sigma > 0.3:
        p.setImageFilter(skia.ImageFilters.Blur(sigma * s / k_home, sigma * s / k_home))
        c.drawImageRect(img, dst, SAMPLE, p)
    else:
        c.drawImageRect(img, dst, SAMPLE, p)
    # "koʻrib": the scan line
    if LOOK <= t < LOOK_END:
        ky = lerp(-h / 2, h / 2, smooth((t - LOOK) / (LOOK_END - LOOK)))
        c.drawRect(skia.Rect.MakeLTRB(-w / 2, ky - 90, w / 2, ky), skia.Paint(Shader=skia.GradientShader.MakeLinear(
            [skia.Point(0, ky - 90), skia.Point(0, ky)], [col(WHITE, 0), col(WHITE, 0.45)])))
        c.drawRect(skia.Rect.MakeLTRB(-w / 2, ky - 5, w / 2, ky + 5), paint(WHITE))
    c.restore()
    c.drawRRect(rrect(x - w / 2, y - h / 2, w, h, r), stroke(WHITE, 4, 0.2))


def card_xy(t, px, py):
    """a card-pixel point (home size) in frame coordinates"""
    x, y, s = card_pose(t)
    k = s / (CW / FACE_W)
    return x + (px - CW / 2) * k, y + (py - CH / 2) * k


# ---------------------------------------------------------------- marks on the card
def draw_pin(c, s):
    r = s * 0.5
    cy = -s * 0.86
    p = skia.Path()
    p.moveTo(0, 0)
    p.cubicTo(-r * 0.4, -s * 0.34, -r, -s * 0.5, -r, cy)
    p.cubicTo(-r, cy - r * 1.32, r, cy - r * 1.32, r, cy)
    p.cubicTo(r, -s * 0.5, r * 0.4, -s * 0.34, 0, 0)
    p.close()
    c.drawPath(p, paint((0, 0, 0), 0.35, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s * 0.05)))
    c.drawPath(p, paint(RED))
    c.drawCircle(0, cy, r * 0.42, paint(WHITE))


def draw_thumb_down(c, r):
    c.drawCircle(0, 8, r, paint((0, 0, 0), 0.28, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * 0.14)))
    c.drawCircle(0, 0, r, paint(RED))
    c.drawRRect(rrect(-r * 0.46, -r * 0.46, r * 0.68, r * 0.60, r * 0.13), paint(WHITE))
    c.drawRRect(rrect(r * 0.30, -r * 0.46, r * 0.24, r * 0.60, r * 0.06), paint(WHITE))
    c.drawLine(-r * 0.16, r * 0.05, -r * 0.02, r * 0.52, stroke(WHITE, r * 0.24))


def draw_marks(c, t):
    if t < MARK or t > TK_IN:
        return
    # the opening: a red circle on one spot, fixed to a green ✓ on "ustida"
    if MARK <= t < WORD_OUT + 0.3:
        x, y = card_xy(t, *SPOT)
        p = skia.Path()
        rx, ry = 170, 130
        p.moveTo(x - rx * 0.1, y - ry * 1.02)
        p.cubicTo(x + rx * 0.9, y - ry * 1.15, x + rx * 1.15, y + ry * 0.7, x + rx * 0.1, y + ry)
        p.cubicTo(x - rx * 0.9, y + ry * 1.2, x - rx * 1.2, y - ry * 0.6, x + rx * 0.25, y - ry * 1.12)
        rgb = mix(RED, GREEN, smooth((t - FIX) / 0.14))
        a = 1 - clamp((t - WORD_OUT) / 0.24)
        draw_on(c, p, stroke(rgb, 22, a), clamp((t - MARK) / 0.26))
        if t >= FIX:
            tick(c, x, y, 96, GREEN, clamp((t - FIX) / 0.18), 26)
    for (px, py), t0, t1 in ((PINS[0], PIN1, SEND1), (PINS[1], PIN2, SEND1), (PINS[2], PIN3, SEND2)):
        if t0 <= t < t1 + 0.22:
            x, y = card_xy(t, px, py)
            popped(c, x, y, t, t0, lambda cc: draw_pin(cc, 170), twist=-14, t_out=t1)
    def thumb(cc):
        draw_thumb_down(cc, 128)
    x, y = card_xy(t, CW - 30, 60)
    popped(c, x, y, t, BAD, thumb, twist=-16, t_out=BAD_OUT)


# ---------------------------------------------------------------- the track
def track_path():
    hy = (TRACK_H - 2 * TRACK_R) / 2
    top = skia.Rect.MakeLTRB(RX - TRACK_R, RY - hy - TRACK_R, RX + TRACK_R, RY - hy + TRACK_R)
    bot = skia.Rect.MakeLTRB(RX - TRACK_R, RY + hy - TRACK_R, RX + TRACK_R, RY + hy + TRACK_R)
    p = skia.Path()
    p.moveTo(RX, RY - hy - TRACK_R)
    p.arcTo(top, -90, 90, False)
    p.lineTo(RX + TRACK_R, RY + hy)
    p.arcTo(bot, 0, 180, False)
    p.lineTo(RX - TRACK_R, RY - hy)
    p.arcTo(top, 180, 90, False)
    p.close()
    return p


TRACK = track_path()
_M = skia.PathMeasure(TRACK, False)
TRACK_LEN = _M.getLength()


def track_at(u):
    """a position along the track, u in laps -> (x, y, tangent x, tangent y)"""
    res = _M.getPosTan((u % 1.0) * TRACK_LEN)
    pos, tan = res[-2], res[-1]
    return pos.x(), pos.y(), tan.x(), tan.y()


def draw_eye(c, s, rgb):
    p = skia.Path()
    p.moveTo(-s, 0)
    p.quadTo(0, -s * 1.1, s, 0)
    p.quadTo(0, s * 1.1, -s, 0)
    p.close()
    c.drawPath(p, stroke(rgb, s * 0.16))
    c.drawCircle(0, 0, s * 0.3, paint(rgb))


def draw_mini_pin(c, s, rgb):
    r = s * 0.62
    cy = -s * 0.15
    p = skia.Path()
    p.moveTo(0, s)
    p.cubicTo(-r * 0.4, s * 0.5, -r, s * 0.2, -r, cy)
    p.cubicTo(-r, cy - r * 1.32, r, cy - r * 1.32, r, cy)
    p.cubicTo(r, s * 0.2, r * 0.4, s * 0.5, 0, s)
    p.close()
    c.drawPath(p, paint(rgb))
    return cy, r


def draw_arrow_up(c, s, rgb):
    pen = stroke(rgb, s * 0.22)
    c.drawLine(0, s * 0.8, 0, -s * 0.72, pen)
    c.drawLine(-s * 0.62, -s * 0.1, 0, -s * 0.72, pen)
    c.drawLine(s * 0.62, -s * 0.1, 0, -s * 0.72, pen)


STATION_R = 86


def draw_station(c, i, lit):
    r = STATION_R * (1 + 0.14 * lit)
    c.drawCircle(0, 8, r, paint((0, 0, 0), 0.28, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16)))
    on = RED if i == 1 else ACCENT
    c.drawCircle(0, 0, r, paint(mix(CREAM, on, lit)))
    ink = mix(INK, WHITE, lit)
    if i == 0:
        draw_eye(c, 52, ink)
    elif i == 1:
        cy, rr = draw_mini_pin(c, 50, ink)
        c.drawCircle(0, cy, rr * 0.42, paint(mix(CREAM, on, lit)))
    else:
        draw_arrow_up(c, 48, ink)


def ring_alpha(t):
    a = 1 - clamp((t - TK_IN) / 0.14)
    if t >= TK_OUT:
        a = clamp((t - TK_OUT - TK_OUT_LEN + 0.16) / 0.16)
    return a


def draw_track(c, t):
    k = (t - RING_IN) / 0.56
    if k <= 0:
        return
    a = ring_alpha(t)
    if a <= 0:
        return
    grey = frozen(t)
    c.saveLayerAlpha(None, int(255 * a))
    draw_on(c, TRACK, stroke((0, 0, 0), TRACK_STROKE, 0.22, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)), smooth(k))
    draw_on(c, TRACK, stroke(CREAM, TRACK_STROKE), smooth(k))
    if t >= CL_IN - 0.2:
        u = keys(t, LAPS)
        tail = 0.30 * clamp((t - CL_IN + 0.2) / 0.3)
        arc = skia.Path()
        rgb = mix(ACCENT, (150, 146, 138), grey)
        # the tail may straddle the top of the track, so it's two segments
        u0, u1 = (u - tail) % 1.0, u % 1.0
        if u0 <= u1:
            _M.getSegment(u0 * TRACK_LEN, u1 * TRACK_LEN, arc, True)
        else:
            _M.getSegment(u0 * TRACK_LEN, TRACK_LEN, arc, True)
            _M.getSegment(0, u1 * TRACK_LEN, arc, True)
        c.drawPath(arc, stroke(rgb, TRACK_STROKE, StrokeCap=skia.Paint.kButt_Cap))
        x, y, tx, ty = track_at(u)
        ah = 74
        head = skia.Path()
        head.moveTo(x + tx * ah, y + ty * ah)
        head.lineTo(x - ty * ah * 0.82 - tx * ah * 0.35, y + tx * ah * 0.82 - ty * ah * 0.35)
        head.lineTo(x + ty * ah * 0.82 - tx * ah * 0.35, y - tx * ah * 0.82 - ty * ah * 0.35)
        head.close()
        c.drawPath(head, stroke(rgb, 14))
        c.drawPath(head, paint(rgb))
    else:
        u = -1.0
    for i in range(3):
        pos = i / 3
        sx, sy, _, _ = track_at(pos)
        d = abs(((u - pos + 0.5) % 1.0) - 0.5) if u > -1 else 1.0
        lit = (1 - smooth(d / 0.05)) * (1 - grey)
        popped(c, sx, sy, t, RING_IN + 0.18 + i * 0.09, lambda cc, i=i, lit=lit: draw_station(cc, i, lit), twist=-10)
    c.restore()


# ---------------------------------------------------------------- the lap counter
def lap_count(t):
    n = 1
    for t0 in (SEND1, SEND2, TORT, BESH):
        if t >= t0:
            n += 1
    return n


def draw_counter(c, t):
    if t < FIRST:
        return
    a = ring_alpha(t)
    if a <= 0:
        return
    pw, ph = 320, 150
    def pill(cc):
        cc.drawRRect(rrect(-pw / 2, -ph / 2 + 10, pw, ph, ph / 2), paint((0, 0, 0), 0.3, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16)))
        cc.drawRRect(rrect(-pw / 2, -ph / 2, pw, ph, ph / 2), paint((14, 13, 12), 0.92))
        # a little loop arrow
        ox, r = -pw / 2 + 92, 38
        arc = skia.Path()
        arc.addArc(skia.Rect.MakeLTRB(ox - r, -r, ox + r, r), -60, 300)
        cc.drawPath(arc, stroke(WHITE, 13))
        hx, hy = ox + r * math.cos(math.radians(-60)), r * math.sin(math.radians(-60))
        tip = skia.Path()
        tip.moveTo(hx + 24, hy + 2)
        tip.lineTo(hx - 12, hy - 20)
        tip.lineTo(hx - 8, hy + 22)
        tip.close()
        cc.drawPath(tip, paint(WHITE))
        n = lap_count(t)
        cc.save()
        cc.clipRect(skia.Rect.MakeLTRB(-20, -ph / 2, pw / 2, ph / 2))
        last = max((t0 for t0 in (SEND1, SEND2, TORT, BESH) if t >= t0), default=None)
        k = ease_out((t - last) / 0.16) if last else 1.0
        tx = 72
        text(cc, str(n), tx - tw(str(n), "xb", 112) / 2, 41 + (1 - k) * ph, "xb", 112, WHITE)
        if k < 1:
            text(cc, str(n - 1), tx - tw(str(n - 1), "xb", 112) / 2, 41 - k * ph, "xb", 112, WHITE)
        cc.restore()
    b = 1 + bump(t, SEND1, 0.12) + bump(t, SEND2, 0.12) + bump(t, TORT, 0.12, 0.2) + bump(t, BESH, 0.12, 0.2)
    c.saveLayerAlpha(None, int(255 * a))
    x, y = card_xy(t, CW / 2, CH + 2)
    c.save()
    c.translate(x, y)
    c.scale(b, b)
    c.translate(-x, -y)
    popped(c, x, y, t, FIRST, pill, twist=-6)
    c.restore()
    c.restore()


# ---------------------------------------------------------------- "looping" + Claude's logo
def loop_glyph(c, cx, cy, r, ang, rgb):
    c.save()
    c.translate(cx, cy)
    c.rotate(ang)
    arc = skia.Path()
    arc.addArc(skia.Rect.MakeLTRB(-r, -r, r, r), 0, 305)
    c.drawPath(arc, stroke(rgb, r * 0.36, StrokeCap=skia.Paint.kButt_Cap))
    hx, hy = r * math.cos(math.radians(-55)), r * math.sin(math.radians(-55))
    # the head points along the direction of travel at the arc's end
    tx, ty = -math.sin(math.radians(-55)), math.cos(math.radians(-55))
    nx, ny = math.cos(math.radians(-55)), math.sin(math.radians(-55))
    s = r * 0.46
    p = skia.Path()
    p.moveTo(hx + tx * s * 1.2, hy + ty * s * 1.2)
    p.lineTo(hx + nx * s, hy + ny * s)
    p.lineTo(hx - nx * s, hy - ny * s)
    p.close()
    c.drawPath(p, paint(rgb))
    c.restore()


def draw_word(c, t):
    if t < WORD_IN or t > WORD_OUT + 0.24:
        return
    size = 268
    parts_w = tw("l", "serif", size) + 2 * tw("o", "serif", size) + tw("ping", "serif", size)
    pw, ph = parts_w + 170, 400
    def fn(cc):
        soft_shadow(cc, -pw / 2, -ph / 2, pw, ph, 96, a=0.35)
        cc.drawRRect(rrect(-pw / 2, -ph / 2, pw, ph, 96), paint(INK))
        x = -parts_w / 2
        base = 66
        text(cc, "l", x, base, "serif", size, WHITE)
        x += tw("l", "serif", size)
        adv = tw("o", "serif", size)
        k = t - WORD_IN
        ang = 720 * ease_out(k / 1.2) + 46 * k
        r = size * 0.205
        for _ in range(2):
            loop_glyph(cc, x + adv / 2, base - size * 0.235, r, ang, ACCENT)
            x += adv
        text(cc, "ping", x, base, "serif", size, WHITE)
    popped(c, 3220, 360, t, WORD_IN, fn, twist=-5, t_out=WORD_OUT)


def draw_logo(c, t):
    if t < CL_IN or t > WORD_OUT + 0.28:
        return
    s = 560 * (1 + bump(t, LOOK, 0.05) + bump(t, FIX, 0.05))
    popped(c, 3220, 1020, t, CL_IN, lambda cc: draw_sprite(cc, "claude", 0, 0, s), t_out=WORD_OUT + 0.04)


# ---------------------------------------------------------------- the composer
def layout_prompt(words, size, width):
    """-> list of (word, x, line) wrapped to width"""
    out, x, line = [], 0.0, 0
    sp = tw(" ", "ui", size)
    for w in words:
        ww = tw(w[0], "ui", size)
        if x > 0 and x + ww > width:
            x, line = 0.0, line + 1
        out.append((w, x, line))
        x += ww + sp
    return out


def draw_typed(c, words, t, x0, y0, size, lead, a=1.0):
    caret = None
    for (s, t0, t1), x, line in layout_prompt(words, size, RGT_W - 2 * x0):
        if t < t0:
            break
        n = max(1, int(round(len(s) * clamp((t - t0) / max(0.04, t1 - t0)))))
        rgb = RED if s.startswith("kamchilig") else INK
        shown = s[:n]
        text(c, shown, x0 + x, y0 + line * lead, "ui", size, rgb, a)
        caret = (x0 + x + tw(shown, "ui", size), y0 + line * lead)
    return caret


def draw_composer(c, t):
    if t < COMP_IN or t >= COMP_OUT + 0.34:
        return
    k = ease_out_back((t - COMP_IN) / 0.40, 1.2)
    al = clamp((t - COMP_IN) / 0.14)
    off = (1 - k) * 900 + ease_in((t - COMP_OUT) / 0.28) * 1200
    w, h = RGT_W, COMP_H
    size, lead = 80, 104
    c.save()
    c.translate(RGT_X + off, COMP_Y)
    c.saveLayerAlpha(None, int(255 * al))
    soft_shadow(c, 0, 0, w, h, 54)
    c.drawRRect(rrect(0, 0, w, h, 54), paint(CREAM))
    c.drawRRect(rrect(0, 0, w, h, 54), stroke(HAIR, 3))
    draw_sprite(c, "claude", 92, 94, 100, shadow=False)
    text(c, "Claude", 164, 120, "serif", 84, INK)
    tx, ty = 56, 262
    # the first prompt goes up and out as it's sent; then the second types in
    k1 = clamp((t - SEND1) / 0.18)
    k2 = clamp((t - SEND2) / 0.18)
    caret = None
    if k1 < 1:
        c.save()
        c.translate(0, -60 * ease_in(k1))
        caret = draw_typed(c, PROMPT1, t, tx, ty, size, lead, 1 - k1)
        c.restore()
    elif k2 < 1 and t >= PROMPT2[0][1]:
        c.save()
        c.translate(0, -60 * ease_in(k2))
        caret = draw_typed(c, PROMPT2, t, tx, ty, size, lead, 1 - k2)
        c.restore()
    typing = (PROMPT1[0][1] <= t < SEND1) or (PROMPT2[0][1] <= t < SEND2)
    if caret and typing:
        c.drawRect(skia.Rect.MakeXYWH(caret[0] + 6, caret[1] - 58, 7, 74), paint(ACCENT))
    if t < PROMPT1[0][1] or SEND1 + 0.18 <= t < PROMPT2[0][1] or t >= SEND2 + 0.18:
        text(c, "Claudeʼga yozing", tx, ty, "ui", size, (160, 156, 148))
    # the buttons
    by = h - 96
    chip_w = tw("Opus 5.5", "uisb", 50) + 80
    c.drawRRect(rrect(w - chip_w - 190, by - 44, chip_w, 88, 28), paint(CREAM_2))
    ctext(c, "Opus 5.5", w - chip_w / 2 - 190, by + 18, "uisb", 50, INK)
    press = 1 - bump(t, SEND1, 0.2, 0.2) - bump(t, SEND2, 0.2, 0.2)
    c.save()
    c.translate(w - 96, by)
    c.scale(press, press)
    c.drawRRect(rrect(-60, -60, 120, 120, 30), paint(ACCENT))
    pen = stroke(WHITE, 11)
    c.drawLine(0, 28, 0, -28, pen)
    c.drawLine(-24, -4, 0, -28, pen)
    c.drawLine(24, -4, 0, -28, pen)
    c.restore()
    for ts in (SEND1, SEND2):
        if ts <= t < ts + 0.34:
            rk = (t - ts) / 0.34
            c.drawCircle(w - 96, by, 60 + 90 * ease_out(rk), stroke(ACCENT, 10 * (1 - rk), 1 - rk))
    c.restore()
    c.restore()

    def tag(cc):
        w2 = tw("prompt", "bold", 92) + 110
        soft_shadow(cc, -w2 / 2, -74, w2, 148, 40, a=0.25)
        cc.drawRRect(rrect(-w2 / 2, -74, w2, 148, 40), paint(ACCENT))
        ctext(cc, "prompt", 0, 32, "bold", 92, WHITE)
    popped(c, RGT_X + off + w - 250, COMP_Y - 24, t, TAG1, tag, t_out=SEND1 + 0.24)
    popped(c, RGT_X + off + w - 250, COMP_Y - 24, t, TAG2, tag, t_out=COMP_OUT - 0.06)


# ---------------------------------------------------------------- the limit card
BAR_X, BAR_W = 56, RGT_W - 112
METER_Y, METER_H = 196, 170
_RNG = np.random.default_rng(3)
CRUMBS = [(_RNG.uniform(-1, 1), _RNG.uniform(-1, 1), _RNG.uniform(0.7, 1.3)) for _ in range(9)]


def draw_limit_meter(c, t):
    p = keys(t, LEFT) / 100
    c.drawRRect(rrect(BAR_X, METER_Y, BAR_W, METER_H, 44), paint(CREAM_2))
    if p <= 0.003:
        return
    fw = BAR_W * p
    red = clamp((t - DRAIN - 0.3) / 0.2) * (t < REVIVE)
    rgb = mix(ACCENT, RED, red)
    c.save()
    # the bites: on "tez yeb qoʻyadi" each one leaves a scalloped edge
    edge = BAR_X + fw
    depth = 1 - smooth((t - 28.96) / 0.3)
    if t >= BITE[0] and depth > 0:
        clip = skia.Path()
        for dy, rr in ((0.16, 0.34), (0.54, 0.38), (0.90, 0.30)):
            clip.addCircle(edge + 4, METER_Y + METER_H * dy, METER_H * rr * depth)
        c.clipPath(clip, skia.ClipOp.kDifference, True)
    c.drawRRect(rrect(BAR_X, METER_Y, fw, METER_H, 44), paint(rgb))
    c.restore()
    for b in BITE:
        dt = t - b
        if 0 <= dt < 0.42:
            for i, (ux, uy, s) in enumerate(CRUMBS):
                x0 = BAR_X + BAR_W * {BITE[0]: 0.72, BITE[1]: 0.46, BITE[2]: 0.24}[b]
                x = x0 + ux * 150 * dt / 0.42 + 40
                y = METER_Y + METER_H / 2 + uy * 60 - 160 * dt * s + 1500 * dt * dt
                c.drawCircle(x, y, 13 * s * (1 - dt / 0.42), paint(ACCENT))


def draw_limit_card(c, t):
    if t < BAR_IN or t >= BAR_OUT + 0.3:
        return
    k = ease_out_back((t - BAR_IN) / 0.40, 1.2)
    al = clamp((t - BAR_IN) / 0.14)
    off = (1 - k) * 900 + ease_in((t - BAR_OUT) / 0.28) * 1200
    w, h = RGT_W, lerp(BAR_H_SHORT, BAR_H, ease_out((t - ROW_IN + 0.04) / 0.26))   # grows when the video row arrives
    c.save()
    c.translate(RGT_X + off, BAR_Y)
    c.saveLayerAlpha(None, int(255 * al))
    soft_shadow(c, 0, 0, w, h, 54)
    c.drawRRect(rrect(0, 0, w, h, 54), paint(CREAM))
    c.drawRRect(rrect(0, 0, w, h, 54), stroke(HAIR, 3))
    draw_sprite(c, "claude", 92, 94, 100, shadow=False)
    text(c, "Limit", 164, 122, "serif", 92, INK)

    def hours(cc):
        pw = tw("5 soat", "bold", 66) + 170
        cc.drawRRect(rrect(-pw / 2, -58, pw, 116, 58), paint(INK))
        ox = -pw / 2 + 62
        cc.drawCircle(ox, 0, 28, stroke(WHITE, 8))
        cc.drawLine(ox, 0, ox, -15, stroke(WHITE, 7))
        cc.drawLine(ox, 0, ox + 12, 6, stroke(WHITE, 7))
        text(cc, "5 soat", ox + 50, 24, "bold", 66, WHITE)
    popped(c, w - 210, 94, t, HOURS, hours)

    draw_limit_meter(c, t)
    p = keys(t, LEFT)
    red = clamp((t - DRAIN - 0.3) / 0.2)
    rgb = mix(INK, RED, red)
    text(c, f"{int(round(p))} %", BAR_X, METER_Y + METER_H + 116, "xb", 104, rgb)
    text(c, "qoldi", BAR_X + tw("100 %", "xb", 104) + 36, METER_Y + METER_H + 116, "ui", 78, GREY)

    # the video row
    ry = METER_Y + METER_H + 170
    k2 = (t - ROW_IN) / 0.22
    if k2 > 0:
        a2 = clamp(k2 * 2)
        dx = (1 - ease_out(k2)) * 50
        hard = smooth((t - HARD) / 0.12)
        s = 1 + bump(t, HARD, 0.05)
        c.save()
        c.translate(BAR_X + dx, ry)
        c.scale(s, s)
        if hard < 0.5:
            text(c, "Bitta video", 0, 76, "uisb", 78, INK, a2)
        else:
            text(c, "Qiyin video", 0, 76, "uisb", 78, RED if t < REVIVE else INK, a2)
        c.restore()
        prog = keys(t, PROG) / 100
        c.drawRRect(rrect(BAR_X, ry + 110, BAR_W, 54, 27), paint(CREAM_2, a2))
        if prog > 0:
            pr = mix(GREEN, RED, clamp((t - DRAIN - 0.3) / 0.2))
            c.drawRRect(rrect(BAR_X, ry + 110, max(54, BAR_W * prog), 54, 27), paint(pr, a2))
        if t < RESET:
            badge(c, w - 130, ry + 42, 66, t, RUN_OK)
        badge(c, w - 130, ry + 42, 66, t, FREEZE, RED, cross=True)
    c.restore()
    c.restore()


def draw_max_card(c, t):
    if t < MAX_IN:
        return
    k = ease_out_back((t - MAX_IN) / 0.40, 1.2)
    al = clamp((t - MAX_IN) / 0.14)
    w, h = RGT_W, lerp(436, 650, ease_out((t - BETTER + 0.04) / 0.26))
    c.save()
    c.translate(RGT_X + (1 - k) * 900, BAR_Y + 40)
    c.saveLayerAlpha(None, int(255 * al))
    soft_shadow(c, 0, 0, w, h, 54)
    c.drawRRect(rrect(0, 0, w, h, 54), paint(CREAM))
    c.drawRRect(rrect(0, 0, w, h, 54), stroke(HAIR, 3))
    draw_sprite(c, "claude", 92, 94, 100, shadow=False)
    text(c, "Claude", 164, 122, "serif", 92, INK)

    def pill(cc):
        cc.drawRRect(rrect(-120, -62, 240, 124, 40), paint(ACCENT))
        ctext(cc, "Max", 0, 27, "xb", 78, WHITE)
    popped(c, w - 190, 94, t, MAX_IN + 0.1, pill, twist=-10)

    # the bar: the old limit's width first, then it shoots across on "koʻp limit", leaving a tick where the old limit was
    old = BAR_W * 0.30
    e = ease_out_back((t - STRETCH) / 0.34, 0.8)
    fw = lerp(old, BAR_W, e)
    c.drawRRect(rrect(BAR_X, METER_Y, BAR_W, METER_H, 44), paint(CREAM_2))
    c.drawRRect(rrect(BAR_X, METER_Y, min(fw, BAR_W + 8), METER_H, 44), paint(ACCENT))
    if t >= STRETCH:
        a3 = clamp((t - STRETCH) / 0.14)
        c.drawLine(BAR_X + old, METER_Y + 22, BAR_X + old, METER_Y + METER_H - 22, stroke(WHITE, 8, 0.75 * a3))
        text(c, "koʻp limit", BAR_X + old + 40, METER_Y + METER_H / 2 + 29, "bold", 82, WHITE, a3)

    ry = METER_Y + METER_H + 60
    k2 = (t - BETTER) / 0.22
    if k2 > 0:
        a2 = clamp(k2 * 2)
        text(c, "Yaxshiroq video", BAR_X + (1 - ease_out(k2)) * 50, ry + 76, "uisb", 78, INK, a2)
        prog = smooth((t - BETTER) / (BETTER_OK - BETTER))
        c.drawRRect(rrect(BAR_X, ry + 110, BAR_W, 54, 27), paint(CREAM_2, a2))
        c.drawRRect(rrect(BAR_X, ry + 110, max(54, BAR_W * prog), 54, 27), paint(GREEN, a2))
        badge(c, w - 130, ry + 42, 66, t, BETTER_OK)
    c.restore()
    c.restore()


# ---------------------------------------------------------------- the takeover
def draw_stage(c, t):
    k = ease_in_out((t - TK_IN) / TK_LEN) * (1 - ease_in_out((t - TK_OUT) / TK_OUT_LEN))
    if k <= 0:
        return
    y = (1 - k) * H
    if y > 0:
        grad = skia.GradientShader.MakeLinear([skia.Point(0, y - 150), skia.Point(0, y)], [col((0, 0, 0), 0), col((0, 0, 0), 0.32)])
        c.drawRect(skia.Rect.MakeXYWH(0, y - 150, W, 150), skia.Paint(Shader=grad))
    c.drawImage(image("bg_dark"), 0, y)


def draw_take_ok(c, t):
    if OK <= t < TK_OUT + 0.1:
        a = 1 - clamp((t - TK_OUT) / 0.1)
        x, y, s = card_pose(t)
        c.saveLayerAlpha(None, int(255 * a))
        badge(c, x + FACE_W * s / 2 - 30, y - FACE_H * s / 2 + 110, 120, t, OK)
        c.restore()


# ---------------------------------------------------------------- frame
def overlays(c, t):
    draw_stage(c, t)
    draw_track(c, t)
    draw_card(c, t)
    draw_marks(c, t)
    draw_counter(c, t)
    draw_take_ok(c, t)
    draw_word(c, t)
    draw_logo(c, t)
    draw_composer(c, t)
    draw_limit_card(c, t)
    draw_max_card(c, t)


def scene(c, src, t):
    if not TK_IN + TK_LEN <= t < TK_OUT:
        c.drawImage(src, 0, 0)
    overlays(c, t)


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


def preview(times):
    os.makedirs(f"{SP}/prev", exist_ok=True)
    tw_, th_ = 960, 540
    cols = 4
    rows = math.ceil(len(times) / cols)
    sheet = Image.new("RGB", (cols * tw_, rows * th_))
    for i, t in enumerate(times):
        sheet.paste(still(t).resize((tw_, th_), Image.LANCZOS), (i % cols * tw_, i // cols * th_))
    sheet.save(f"{SP}/prev/sheet.jpg", quality=90)


def full(out_path):
    dec = subprocess.Popen(decode_cmd(), stdout=subprocess.PIPE, bufsize=W * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    out = np.zeros((H, W, 4), np.uint8)
    i = 0
    while True:
        raw = dec.stdout.read(W * H * 4)
        if len(raw) < W * H * 4:
            break
        frame = np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy()
        render_frame(frame, i / FPS, out)
        enc.stdin.write(out.tobytes())
        if i % 60 == 0:
            print(f"  frame {i}/{NFRAMES}", flush=True)
        i += 1
    enc.stdin.close()
    enc.wait()
    print("frames", i, "->", out_path)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "preview":
        preview([float(x) for x in sys.argv[2:]])
    elif cmd == "still":
        os.makedirs(f"{SP}/prev", exist_ok=True)
        still(float(sys.argv[2])).save(f"{SP}/prev/still_{sys.argv[2]}.jpg", quality=92)
    elif cmd == "full":
        full(sys.argv[2])
