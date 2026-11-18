"""2clvid (sources/clvid/2clvid.mp4, 56.19 s, 3840x2160 29.97 fps). "These videos weren't made by video models: Claude wrote them."

The video card from 1clvid stands beside him, the video models get struck, the card flips to show Claude writing the code.
At the end the prompt fills with rules and the same video goes from blurry to sharp. No use of the real monitor (the user's call).

v2: the real shorts from 1clvid (sources/clvid/shorts/), the user's Veo and Seedance logos, the white ChatGPT icon, the Claude icon goes
green on the download, more going on at 15-20 s and 34-43 s. render_v1.py is the previous version.

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4
"""
import math
import os
import re
import subprocess
import sys

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/clvid/2clvid.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 3840, 2160
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 1684
END = NFRAMES / FPS
SHUTTER = 0.5

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
CARD_IN = 0.71         # "bunaqa"       the video card rises on the left
CARD_BEAT = 1.01       # "videolarni"
VEO = 2.13             # "Veo"
SEED = 2.55            # "Seedance"
STRIKE1 = 4.79         # "yaratmagan"   red scribbles
STRIKE2 = 4.92
MARKS_OUT = 7.22       # just before "agentlar"
FLIP = 7.30            # "AI agentlar"  the card flips to its code side
FLIP_LEN = 0.66
CLAUDE1 = 8.61         # "Claude"
GPT1 = 9.37            # "ChatGPT"
OPEN_OUT = 10.30       # everything is off by the cut at 10.54
CUT1 = 10.54
RECEIPT = 14.52        # "Eng qizigʻi"  a bill comes in: what a video usually costs
ROW1 = 14.70
ROW2 = 15.08
TOTAL = 15.48          # "sizga"
PUNCH = 15.73          # "toʻliq"       hard cut to x1.22
STAMP = 16.09          # "tekinga"      BEPUL slams on
PUNCH_END = 17.07      # hard cut back before "Chunki"
SKEL = 17.45           # "narsani"      three empty video cards
CLAUDE2 = 18.09        # "Claude"
CL_SPIN = 18.41        # "yordamida"
SCAN = (18.50, 19.01)  # ... "yaratamiz"  a scan line fills them with the real shorts
REELS_OUT = 19.82
CROWD = 20.11          # "videolar"     the other tools fill in around him
CL_BEAT1 = 21.22       # "Claude"
CL_BEAT2 = 23.08       # "Claudeʼning"
XOLOS = 24.49          # "xolos"        the others are thrown off, only Claude stays
PICK_IN = 25.20        # "Agar"         Claude flies into the header of its own model menu
PRO = 25.70            # "Pro"
OPUS = 28.46           # "Opus"
QUALITY = 31.12        # "yaxshiroq"
QUALITY_END = 32.05    # "sifatli"
PICK_OUT = 32.64       # off by the cut at 32.90
CUT3 = 32.90
STEP1 = 32.93          # "Birinchidan"
ICON = 34.28           # "Claude"
CURSOR = 34.52         # the cursor slides in and clicks on the verb
DL = 34.98             # "yuklab"       click: the icon fills green from the bottom
DL_DONE = 35.60        # "olamiz"
BROWSER_IN = 36.00     # "buni"         a browser window comes in, the address types
ADDR = (36.25, 37.05)
BROWSER = 37.12        # "brauzer"
BROWSER_X = 37.94      # "yaratmaymiz"
THROW = 38.22          # the struck browser falls away
STEP_OUT = 38.30
BEAT_CL = 39.20        # "Claude"       the green icon pulses
BEAT_DL = 39.92        # "yuklab"
APP = 40.42            # "olganimizdan soʻng"  the icon opens into the app
FAN = (42.14, 42.33, 42.50)  # "oʻshanaqa videolarni": the real shorts fan in on the right
COMP_IN = 43.22        # "uchun"        the composer lifts out of the app, glides low centre, and types
TYPE = (43.40, 45.20)
ZOR = 45.22            # "zoʻr"
PROMPT_TAG = 45.52     # "prompt"
TAKE = 46.55           # the stage comes up over him before "Oʻzi prompt"
TAKE_LEN = 0.44
PREVIEW_IN = 46.95
SHARP = 55.42          # "yaxshi"       the video goes fully sharp
ITEMS = [  # (time, text, is a rule with a tick)
    (50.12, "Format: 9:16, 45 soniya", False),    # "detalli"
    (50.56, "Uslub: low-poly 3D, iliq yorugʻlik", False),  # "boʻlsa"
    (51.88, "Har sahna: 3 soniya", False),        # "har bitta"
    (52.90, None, False),                         # "qoidalari": the heading
    (53.20, "Subtitrlar oʻrtada", True),
    (53.47, "Harakat yumshoq", True),             # "toʻliq"
    (53.75, "Ortiqcha effekt yoʻq", True),        # "koʻrsatilgan"
    (54.29, "Oxirida logotip", True),             # "boʻlsa"
]
PROMPT_TXT = "Claude va Codex haqida 3D multfilm yarat"

ACTIVE = [(CARD_IN, CUT1), (RECEIPT, PUNCH_END), (SKEL, CUT3), (STEP1, END + 1)]
MOVES = [
    (CARD_IN, CARD_IN + 0.5, 8), (VEO, VEO + 0.3, 4), (SEED, SEED + 0.3, 4), (MARKS_OUT, FLIP + FLIP_LEN, 8),
    (CLAUDE1, CLAUDE1 + 0.3, 4), (GPT1, GPT1 + 0.3, 4), (OPEN_OUT, CUT1, 6), (STAMP, STAMP + 0.26, 6),
    (RECEIPT, RECEIPT + 0.3, 6), (SKEL, SKEL + 0.45, 4), (REELS_OUT, REELS_OUT + 0.36, 6),
    (CLAUDE2, CLAUDE2 + 0.3, 4), (CROWD, CROWD + 0.7, 4), (XOLOS, XOLOS + 0.7, 8), (PICK_IN, PICK_IN + 0.5, 8),
    (PICK_OUT, CUT3, 6), (ICON, ICON + 0.3, 4), (CURSOR, DL, 4), (BROWSER_IN, BROWSER_IN + 0.3, 4), (BROWSER, BROWSER + 0.26, 4),
    (THROW, THROW + 0.9, 6), (STEP_OUT, STEP_OUT + 0.24, 6), (APP, APP + 0.45, 8), (FAN[0], FAN[2] + 0.32, 6),
    (COMP_IN, COMP_IN + 0.45, 8), (TAKE, TAKE + TAKE_LEN, 12), (PREVIEW_IN, PREVIEW_IN + 0.45, 8),
]
SFX = [  # (time, kind, peak dB, pan)
    (CARD_IN, "swish", -30, -0.4), (RECEIPT + 0.03, "pop", -28, -0.45), (VEO + 0.03, "pop", -28, 0.45), (SEED + 0.03, "pop", -28, 0.45),
    (STRIKE1, "scratch", -30, 0.45), (FLIP + 0.1, "swish", -29, -0.4),
    (CLAUDE1 + 0.03, "pop", -27, 0.45), (GPT1 + 0.03, "pop", -27, 0.45), (STAMP + 0.1, "thump", -26, 0.0),
    (SCAN[0], "swish", -31, -0.45), (SCAN[1], "ding", -31, -0.45), (CLAUDE2 + 0.03, "pop", -27, 0.45), (XOLOS, "swish", -28, 0.0),
    (OPUS, "click", -26, 0.45), (QUALITY_END, "ding", -30, 0.45), (DL, "click", -26, -0.4), (DL_DONE, "ding", -30, -0.4),
    (BROWSER_IN + 0.03, "pop", -28, 0.45), (APP, "swish", -30, -0.4), (FAN[2] + 0.03, "pop", -28, 0.45), (BROWSER_X, "thump", -28, 0.45),
    (PROMPT_TAG, "pop", -28, 0.0), (TAKE, "swish", -28, 0.0),
    (SHARP, "ding", -28, 0.3),
] + [(t, "tick", -32, -0.3) for t, _, rule in ITEMS if rule]

# ---------------------------------------------------------------- palette (Claude's own paper, ink and accent)
CREAM, CREAM_2, WHITE = (250, 249, 245), (240, 238, 230), (255, 255, 255)
INK, GREY, HAIR = (20, 20, 19), (115, 112, 104), (222, 219, 210)
ACCENT, ACCENT_T = (217, 119, 87), (250, 233, 225)
RED, GREEN, GREEN_T = (222, 52, 44), (34, 158, 88), (226, 246, 234)
TERM, TERM_TXT, TERM_DIM, TERM_STR = (28, 26, 24), (236, 232, 224), (140, 134, 124), (150, 205, 150)

# ---------------------------------------------------------------- layout (px)
CARD_W, CARD_H = 697, 1240
CARD_X, CARD_Y = 820, 800          # card centre
SLOT = [(3190, 540), (3190, 1160)]
HEAD = (2000, 620)
PUNCH_Z = 1.22
PK_X, PK_Y, PK_W = 2690, 360, 1060
ICON_X, ICON_Y, ICON_S = 820, 660, 560
COMP = (960, 1450, 1920, 380)      # composer rect on the footage
PROMPT_X, PROMPT_W = 300, 1800     # the same card on the stage; it grows with its lines, centred
PV_X, PV_Y, PV_W, PV_H = 2900, 1080, 799, 1420
RCPT = (130, 340, 1200, 800)       # the bill: x, y, w, h
REEL_X, REEL_Y, REEL_W, REEL_H = (130, 560, 990), 430, 400, 711
REEL_NAMES = ("left", "mid", "right")
APP_RECT = (110, 270, 1420, 900)
APP_COMP = (410, 830, 1060, 210)   # the composer's place inside the app, in frame px
FAN_AT = {"left": (2980, 680, -7), "right": (3500, 680, 7), "mid": (3240, 640, 0)}
FAN_W, FAN_H = 470, 836
CROWD_AT = [  # (icon, x, y, size)
    ("ic_chatgpt", 420, 400, 330), ("ic_gemini", 1040, 300, 290), ("ic_grok", 760, 820, 350),
    ("ic_kimi", 270, 1230, 300), ("ic_perplexity", 1170, 1200, 290),
    ("ic_deepseek", 2830, 300, 270), ("photoshop", 3600, 260, 280),
]

TF = {k: skia.Typeface.MakeFromFile(f"{SP}/fonts/{v}.ttf") for k, v in {
    "ui": "Inter-Regular", "uisb": "Inter-SemiBold", "bold": "InterDisplay-Bold", "xb": "InterDisplay-ExtraBold",
    "serif": "SourceSerif4-Display"}.items()}
TF["mono"] = skia.Typeface.MakeFromFile("/System/Library/Fonts/SFNSMono.ttf")
_FONTS, _IMGS = {}, {}
SHORT_W, SHORT_H = 799, 1420
SAMPLING = skia.SamplingOptions(skia.FilterMode.kLinear)


class Short:
    """one of the user's shorts (sources/clvid/shorts/); frames are read in order, a jump restarts the decoder. Muted."""

    def __init__(self, name, seconds):
        self.path = f"{ROOT}/sources/clvid/shorts/{name}.mp4"
        self.seconds = seconds
        self.proc, self.idx, self.img = None, -1, None

    def start(self, idx):
        if self.proc:
            self.proc.kill()
        self.proc = subprocess.Popen(
            [FFMPEG, "-v", "error", "-ss", f"{idx / FPS:.4f}", "-i", self.path, "-an",
             "-vf", f"fps={FPS_STR},scale={SHORT_W}:{SHORT_H}:flags=lanczos,format=rgba",
             "-f", "rawvideo", "-pix_fmt", "rgba", "-"], stdout=subprocess.PIPE, bufsize=SHORT_W * SHORT_H * 4)
        self.idx = idx - 1

    def get(self, t):
        idx = int((t % self.seconds) * FPS + 1e-6)
        if idx != self.idx or self.img is None:
            if self.proc is None or idx < self.idx or idx > self.idx + 30:
                self.start(idx)
            raw = None
            while self.idx < idx:
                raw = self.proc.stdout.read(SHORT_W * SHORT_H * 4)
                self.idx += 1
            if raw is not None and len(raw) == SHORT_W * SHORT_H * 4:
                self.img = skia.Image.fromarray(np.frombuffer(raw, np.uint8).reshape(SHORT_H, SHORT_W, 4).copy(), colorType=skia.kRGBA_8888_ColorType)
        return self.img


SHORTS = {"mid": Short("mid", 47.0), "left": Short("left", 49.0), "right": Short("right", 45.5)}
MID_OPEN, MID_END = 7.0, -32.0     # where "the video" (mid) is playing: at the opening, and for the fan + the end card


def draw_short(c, name, offset, t, x, y, w, h):
    img = SHORTS[name].get(t + offset)
    if img is not None:
        c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, w, h), SAMPLING)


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


def col(rgb, a=1.0):
    return skia.ColorSetARGB(int(255 * clamp(a)), *rgb)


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


def popped(c, x, y, t, t0, fn, twist=-8.0, dur=0.30, t_out=None, out=0.22, extra=1.0):
    """a pop with a settling twist and an optional shrink-out; fn draws around the origin"""
    k = (t - t0) / dur
    if k <= 0 or (t_out is not None and t >= t_out + out):
        return
    s = lerp(0.45, 1.0, ease_out_back(k, 2.0)) * extra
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


def tick(c, cx, cy, r, rgb, k=1.0, w=None):
    """a check mark drawn on over k"""
    p = skia.Path()
    p.moveTo(cx - r * 0.5, cy + r * 0.02)
    p.lineTo(cx - r * 0.12, cy + r * 0.4)
    p.lineTo(cx + r * 0.55, cy - r * 0.38)
    draw_on(c, p, stroke(rgb, w or r * 0.24), k)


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


def badge(c, x, y, r, t, t0, rgb=GREEN, tick_rgb=WHITE):
    """a stamp: disc with a tick, 1.7 -> 1 then a small pulse"""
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
    tick(c, 0, 0, r, tick_rgb, clamp((t - t0 - 0.06) / 0.14))
    c.restore()
    c.restore()


# ---------------------------------------------------------------- the video
def draw_video(c, w, h, t):
    """the user's short, fitted to (0, 0, w, h)"""
    draw_short(c, "mid", MID_OPEN if t < 30 else MID_END, t, 0, 0, w, h)


def draw_eye(c, s):
    p = skia.Path()
    p.moveTo(-s, 0)
    p.quadTo(0, -s * 1.15, s, 0)
    p.quadTo(0, s * 1.15, -s, 0)
    p.close()
    c.drawPath(p, stroke(WHITE, s * 0.19))
    c.drawCircle(0, 0, s * 0.3, paint(WHITE))


def view_pill(c, cx, cy):
    """1clvid's view counter, held at its landed value (a PLACEHOLDER like the views there)"""
    pw, ph = 330, 110
    c.drawRRect(rrect(cx - pw / 2, cy - ph / 2, pw, ph, ph / 2), paint((14, 13, 12), 0.88))
    c.save()
    c.translate(cx - pw / 2 + 62, cy)
    draw_eye(c, 28)
    c.restore()
    text(c, "1.0M", cx - pw / 2 + 112, cy + 25, "bold", 72, WHITE)


# ---------------------------------------------------------------- the code side of the card
CODE = ['<canvas id="video"/>', "", "function scene(t) {", "  room(t)", "  claude(t)", "  codex(t * 0.4)", '  title("Salom", t)', "}", "",
        "render(scene, 30)"]
TOKEN = re.compile(r'("[^"]*"|\bfunction\b|\brender\b)')


def draw_code(c, w, h, t):
    c.drawRect(skia.Rect.MakeWH(w, h), paint(TERM))
    draw_sprite(c, "claude", 76, 76, 62, shadow=False)
    text(c, "Claude", 122, 96, "serif", 54, TERM_TXT)
    c.drawLine(0, 146, w, 146, stroke((62, 58, 53), 3))
    total = sum(len(s) for s in CODE)
    n = int(total * clamp((t - (FLIP + FLIP_LEN - 0.1)) / (OPEN_OUT - 0.2 - FLIP - FLIP_LEN + 0.1)))
    y = 236
    size = 44
    for s in CODE:
        shown = s[:max(0, n)]
        n -= len(s)
        x = 44
        for part in TOKEN.split(shown):
            if not part:
                continue
            rgb = TERM_STR if part.startswith('"') else ACCENT if TOKEN.fullmatch(part) else TERM_TXT
            text(c, part, x, y, "mono", size, rgb)
            x += tw(part, "mono", size)
        if 0 < len(shown) < len(s) or (n <= 0 and len(shown) == len(s) and len(s) > 0 and n + len(s) >= 0 and n == 0):
            c.drawRect(skia.Rect.MakeXYWH(x + 3, y - 36, 24, 46), paint(ACCENT))
        y += 96


# ---------------------------------------------------------------- the card: drawn flat, then placed by a homography
_SURF = {}


def card_surface(key, w, h, draw):
    if key not in _SURF:
        _SURF[key] = skia.Surface(int(w), int(h))
    s = _SURF[key]
    cc = s.getCanvas()
    cc.clear(skia.ColorTRANSPARENT)
    cc.save()
    cc.clipRRect(rrect(0, 0, w, h, 54), True)
    draw(cc)
    cc.restore()
    return s.makeImageSnapshot()


def flip_quad(cx, cy, w, h, theta, focal=3200.0):
    pts = []
    for x, y in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)):
        xr, z = x * math.cos(theta), x * math.sin(theta)
        s = focal / (focal + z)
        pts.append(skia.Point(cx + xr * s, cy + y * s))
    return pts


def draw_open_card(c, t):
    k = (t - CARD_IN) / 0.50
    if k <= 0:
        return
    lift = (1 - ease_out_back(k, 1.1)) * 1700
    s = 1 + bump(t, CARD_BEAT, 0.035)
    if t > OPEN_OUT:
        lift += ease_in((t - OPEN_OUT) / 0.22) * 1800
    cx, cy = CARD_X, CARD_Y + lift
    theta = math.pi * ease_in_out((t - FLIP) / FLIP_LEN)
    w, h = CARD_W * s, CARD_H * s
    quad = flip_quad(cx, cy, w, h, theta)
    back = math.cos(theta) < 0
    ww = abs(quad[1].x() - quad[0].x())
    soft_shadow(c, cx - ww / 2, cy - h / 2, ww, h, 54 * ww / w)
    if back:
        img = card_surface("back", CARD_W, CARD_H, lambda cc: draw_code(cc, CARD_W, CARD_H, t))
        quad = [quad[1], quad[0], quad[3], quad[2]]
    else:
        def front(cc):
            draw_video(cc, CARD_W, CARD_H, t)
            view_pill(cc, CARD_W / 2, CARD_H - 110)
        img = card_surface("front", CARD_W, CARD_H, front)
    m = skia.Matrix()
    src = [skia.Point(0, 0), skia.Point(CARD_W, 0), skia.Point(CARD_W, CARD_H), skia.Point(0, CARD_H)]
    if m.setPolyToPoly(src, quad):
        c.save()
        c.concat(m)
        c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True))
        c.restore()


# ---------------------------------------------------------------- veo / seedance marks + strikes
def draw_mark(c, name, dim):
    c.saveLayerAlpha(None, int(255 * (1 - 0.45 * dim)))
    draw_sprite(c, name, 0, 0, 500)
    c.restore()


def strike_path(x0, x1, yc, a=3.2):
    """1.3's hand-drawn scribble, scaled up for 4K"""
    L = x1 - x0
    p = skia.Path()
    p.moveTo(x0 - 20 * a, yc + 2 * a)
    p.cubicTo(x0 + L * 0.30, yc - 10 * a, x0 + L * 0.65, yc - 2 * a, x1 + 14 * a, yc - 16 * a)
    p.cubicTo(x1 + 44 * a, yc - 20 * a, x1 + 40 * a, yc + 8 * a, x1 + 6 * a, yc + 12 * a)
    p.cubicTo(x1 - L * 0.30, yc + 22 * a, x0 + L * 0.30, yc + 8 * a, x0 - 6 * a, yc + 20 * a)
    p.cubicTo(x0 - 34 * a, yc + 22 * a, x0 - 30 * a, yc + 2 * a, x0 + 6 * a, yc + 4 * a)
    return p


def draw_open_marks(c, t):
    for i, (name, t0, ts) in enumerate((("veo_ic", VEO, STRIKE1), ("seedance_ic", SEED, STRIKE2))):
        def fn(cc, name=name, ts=ts):
            draw_mark(cc, name, clamp((t - ts) / 0.2))
            draw_on(cc, strike_path(-235, 235, -10, 2.6), stroke(RED, 24), clamp((t - ts) / 0.26))
        popped(c, SLOT[i][0], SLOT[i][1], t, t0, fn, t_out=MARKS_OUT + 0.05 * i)
    popped(c, SLOT[0][0], SLOT[0][1], t, CLAUDE1, lambda cc: draw_sprite(cc, "claude", 0, 0, 500), t_out=OPEN_OUT)
    popped(c, SLOT[1][0], SLOT[1][1], t, GPT1, lambda cc: draw_sprite(cc, "ic_chatgpt", 0, 0, 500), t_out=OPEN_OUT + 0.04)


# ---------------------------------------------------------------- the bill: what it usually costs, then $0
def draw_receipt(c, t):
    x, y, w, h = RCPT

    def fn(cc):
        p = skia.Path()
        p.moveTo(-w / 2, -h / 2)
        p.lineTo(w / 2, -h / 2)
        p.lineTo(w / 2, h / 2)
        n = 15
        for i in range(n):      # the torn bottom edge
            p.lineTo(w / 2 - (i + 0.5) * w / n, h / 2 - 34)
            p.lineTo(w / 2 - (i + 1) * w / n, h / 2)
        p.close()
        cc.drawPath(p, paint((0, 0, 0), 0.30, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 46)))
        cc.drawPath(p, paint(CREAM))
        cc.translate(-w / 2, -h / 2)
        text(cc, "Video narxi", 70, 130, "serif", 92, INK)
        cc.drawLine(70, 180, w - 70, 180, stroke(HAIR, 4))
        for i, (icon, name, t0) in enumerate((("veo_ic", "Veo", ROW1), ("seedance_ic", "Seedance", ROW2))):
            k = (t - t0) / 0.2
            if k <= 0:
                continue
            ry = 298 + i * 170
            dim = 1 - 0.5 * clamp((t - STAMP) / 0.14)
            cc.saveLayerAlpha(None, int(255 * clamp(k * 2) * dim))
            dx = (1 - ease_out(k)) * 40
            draw_sprite(cc, icon, 130 + dx, ry, 124, shadow=False)
            text(cc, name, 220 + dx, ry + 26, "uisb", 76, INK)
            s = "$$$"
            text(cc, s, w - 70 - tw(s, "bold", 84) + dx, ry + 30, "bold", 84, GREY)
            cc.restore()
            p2 = skia.Path()
            p2.moveTo(64, ry + 4)
            p2.lineTo(w - 60, ry - 4)
            draw_on(cc, p2, stroke(RED, 14), clamp((t - STAMP - i * 0.05) / 0.14))
        k = (t - TOTAL) / 0.2
        if k > 0:
            ty = 660
            cc.drawLine(70, ty - 92, w - 70, ty - 92, stroke(INK, 5, clamp(k * 2)))
            text(cc, "Jami", 70, ty, "bold", 92, INK, clamp(k * 2))
            if t < STAMP:
                s = "$$$"
                text(cc, s, w - 70 - tw(s, "xb", 110), ty + 8, "xb", 110, INK, clamp(k * 2))
            else:
                s = "$0"
                sz = 124 * (1 + bump(t, STAMP, 0.24, 0.26))
                text(cc, s, w - 70 - tw(s, "xb", sz), ty + 12, "xb", sz, GREEN)
    popped(c, x + w / 2, y + h / 2, t, RECEIPT, fn, twist=-5)


# ---------------------------------------------------------------- three empty cards, filled with the real shorts
def draw_reels(c, t):
    for i, name in enumerate(REEL_NAMES):
        k = (t - SKEL - i * 0.07) / 0.28
        if k <= 0:
            continue
        cx = REEL_X[i] + REEL_W / 2
        cy = REEL_Y + REEL_H / 2
        s = lerp(0.6, 1.0, ease_out_back(k, 1.8))
        dy = ease_in((t - REELS_OUT - i * 0.05) / 0.26) * 1700
        c.save()
        c.translate(cx, cy + dy)
        c.scale(s, s)
        c.saveLayerAlpha(None, int(255 * clamp(k * 3)))
        soft_shadow(c, -REEL_W / 2, -REEL_H / 2, REEL_W, REEL_H, 40, a=0.3, sigma=36, dy=16)
        c.clipRRect(rrect(-REEL_W / 2, -REEL_H / 2, REEL_W, REEL_H, 40), True)
        c.drawRect(skia.Rect.MakeXYWH(-REEL_W / 2, -REEL_H / 2, REEL_W, REEL_H), paint((236, 232, 224)))
        for j, bw in enumerate((250, 180)):
            c.drawRRect(rrect(-bw / 2, REEL_H / 2 - 170 + j * 52, bw, 28, 14), paint((214, 209, 198)))
        c.save()
        c.translate(0, -30)
        c.rotate((t * 160) % 360)
        draw_sprite(c, "claude", 0, 0, 120, shadow=False)
        c.restore()
        u = clamp((t - SCAN[0] - i * 0.05) / (SCAN[1] - SCAN[0] - 0.1))
        if u > 0:
            sy = -REEL_H / 2 + REEL_H * ease_in_out(u)
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(-REEL_W / 2, -REEL_H / 2, REEL_W / 2, sy))
            draw_short(c, name, MID_OPEN if name == "mid" else 0.0, t, -REEL_W / 2, -REEL_H / 2, REEL_W, REEL_H)
            c.restore()
            if u < 1:
                c.drawRect(skia.Rect.MakeXYWH(-REEL_W / 2, sy - 5, REEL_W, 10), paint(ACCENT))
        c.restore()
        c.restore()


# ---------------------------------------------------------------- BEPUL stamp
def draw_stamp(c, t):
    k = clamp((t - STAMP) / 0.13)
    if k <= 0:
        return
    s = lerp(1.7, 1.0, ease_in(k)) + bump(t, STAMP + 0.13, 0.05, 0.18)
    w, h = 1120, 340
    c.save()
    c.translate(2000, 1660)
    c.rotate(-7)
    c.scale(s, s)
    c.saveLayerAlpha(None, int(255 * smooth(k * 2)))
    soft_shadow(c, -w / 2, -h / 2, w, h, 56)
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, 56), paint(GREEN_T))
    c.drawRRect(rrect(-w / 2 + 16, -h / 2 + 16, w - 32, h - 32, 42), stroke(GREEN, 16))
    ctext(c, "BEPUL", 0, 78, "xb", 216, GREEN)
    c.restore()
    c.restore()


# ---------------------------------------------------------------- "only Claude"
CL_HOME = (3180, 860, 640)


def header_pos():
    return PK_X + 88, PK_Y + 92, 104


def draw_claude_alone(c, t):
    if t < CLAUDE2 or t > PICK_IN + 0.46:
        return
    x, y, size = CL_HOME
    kx = smooth((t - XOLOS) / 0.3)
    size *= 1 + 0.16 * kx + bump(t, CL_SPIN, 0.07) + bump(t, CL_BEAT1, 0.05) + bump(t, CL_BEAT2, 0.05) + bump(t, XOLOS, 0.07, 0.3)
    g = ease_in_out((t - PICK_IN) / 0.44)
    hx, hy, hs = header_pos()
    x, y, size = lerp(x, hx, g), lerp(y, hy, g), lerp(size, hs, g)
    popped(c, x, y, t, CLAUDE2, lambda cc: draw_sprite(cc, "claude", 0, 0, size))


def draw_crowd(c, t):
    if t < CROWD or t > XOLOS + 0.9:
        return
    for i, (name, x, y, size) in enumerate(CROWD_AT):
        t0 = CROWD + i * 0.07
        dt = t - XOLOS - 0.02 * (i % 3)
        if dt > 0:   # thrown off with gravity and spin, away from his head
            ux = x - HEAD[0]
            d = abs(ux) + 1
            xx = x + ux / d * 3300 * dt
            yy = y - 1500 * dt + 0.5 * 7600 * dt * dt
            rot = 620 * dt * (1 if ux > 0 else -1)
        else:
            xx, yy = x, y + 7 * math.sin(t * 2 * math.pi / 2.2 + i)
            rot = 0
        def fn(cc, name=name, size=size, rot=rot):
            cc.rotate(rot)
            draw_sprite(cc, name, 0, 0, size)
        popped(c, xx, yy, t, t0, fn, twist=-12)


# ---------------------------------------------------------------- the model menu
ROWS = [("Sonnet 5.5", "Har kunlik ishlar uchun"), ("Opus 5.5", "Murakkab vazifalar uchun")]


def draw_picker(c, t):
    if t < PICK_IN or t >= CUT3:
        return
    k = ease_out_back((t - PICK_IN) / 0.42, 1.2)
    a = clamp((t - PICK_IN) / 0.14)
    if t > PICK_OUT:
        a *= 1 - clamp((t - PICK_OUT) / 0.2)
    h = 900
    c.save()
    c.translate(PK_X + (1 - k) * 900 + ease_in((t - PICK_OUT) / 0.22) * 1100, PK_Y)
    c.saveLayerAlpha(None, int(255 * a))
    soft_shadow(c, 0, 0, PK_W, h, 54)
    c.drawRRect(rrect(0, 0, PK_W, h, 54), paint(CREAM))
    c.drawRRect(rrect(0, 0, PK_W, h, 54), stroke(HAIR, 3))
    text(c, "Claude", 164, 118, "serif", 86, INK)

    def pro(cc):
        cc.drawRRect(rrect(-92, -50, 184, 100, 34), paint(ACCENT))
        ctext(cc, "Pro", 0, 21, "bold", 60, WHITE)
    popped(c, PK_W - 146, 90, t, PRO, pro)

    sel = smooth((t - OPUS) / 0.16)
    for i, (name, desc) in enumerate(ROWS):
        ry = 200 + i * 196
        on = sel if i == 1 else 1 - sel
        c.drawRRect(rrect(36, ry, PK_W - 72, 178, 34), paint(WHITE))
        if on > 0:
            c.drawRRect(rrect(36, ry, PK_W - 72, 178, 34), paint(ACCENT_T, on))
            c.drawRRect(rrect(36, ry, PK_W - 72, 178, 34), stroke(ACCENT, 5, on))
        text(c, name, 84, ry + 78, "uisb", 66, INK)
        text(c, desc, 84, ry + 142, "ui", 46, GREY)
        if i == 0 and sel < 1:
            tick(c, PK_W - 112, ry + 88, 52, ACCENT, 1 - sel, 11)
        if i == 1:
            tick(c, PK_W - 112, ry + 88, 52, ACCENT, clamp((t - OPUS) / 0.18), 11)

    text(c, "Video sifati", 44, 680, "uisb", 50, INK)
    q = 3 + 7 * smooth((t - QUALITY) / (QUALITY_END - QUALITY))
    seg_w = (PK_W - 88 - 9 * 12) / 10
    for i in range(10):
        x = 44 + i * (seg_w + 12)
        c.drawRRect(rrect(x, 720, seg_w, 96, 16), paint(CREAM_2))
        f = clamp(q - i)
        if f > 0:
            c.drawRRect(rrect(x, 720, seg_w * f, 96, 16), paint(ACCENT))
    c.restore()
    c.restore()


# ---------------------------------------------------------------- step 1: the app, not the browser
def chevron(c, x, y, s, a):
    p = skia.Path()
    p.moveTo(x - s, y - s * 0.5)
    p.lineTo(x, y + s * 0.5)
    p.lineTo(x + s, y - s * 0.5)
    c.drawPath(p, stroke(INK, s * 0.32, a))


def draw_cursor(c, x, y, s, a=1.0):
    p = skia.Path()
    for i, (px, py) in enumerate(((0, 0), (0, 1.0), (0.26, 0.76), (0.45, 1.16), (0.62, 1.08), (0.43, 0.70), (0.76, 0.68))):
        (p.moveTo if i == 0 else p.lineTo)(x + px * s, y + py * s)
    p.close()
    c.drawPath(p, paint((0, 0, 0), 0.28 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s * 0.05)))
    c.drawPath(p, paint(WHITE, a))
    c.drawPath(p, stroke(INK, s * 0.055, a))


def draw_icon(c, t):
    """the app icon: terracotta, and on the click it fills green from the bottom"""
    u = ease_in_out((t - DL) / (DL_DONE - DL))
    s = 1 - bump(t, DL, 0.07, 0.18) + bump(t, DL_DONE, 0.09, 0.3) + bump(t, BEAT_CL, 0.06) + bump(t, BEAT_DL, 0.06)
    c.save()
    c.scale(s, s)
    if u < 1:
        draw_sprite(c, "ic_claude", 0, 0, ICON_S)
    if u > 0:
        c.save()
        if u < 1:
            c.clipRect(skia.Rect.MakeLTRB(-ICON_S, ICON_S / 2 - ICON_S * u, ICON_S, ICON_S))
        draw_sprite(c, "ic_claude_green", 0, 0, ICON_S)
        c.restore()
    c.restore()
    if DL <= t < DL_DONE + 0.1:
        ky = ICON_S / 2 + 110
        for i in range(3):
            ph = ((t - DL) * 2.2 - i * 0.28) % 1
            p = skia.Path()
            py = ky + i * 74
            p.moveTo(-52, py - 26)
            p.lineTo(0, py + 26)
            p.lineTo(52, py - 26)
            c.drawPath(p, stroke(INK, 18, smooth(ph) * (1 - ph) * 3))
    badge(c, ICON_S / 2 - 30, -ICON_S / 2 + 30, 92, t, DL_DONE, WHITE, GREEN)


def draw_step(c, t):
    def chip(cc):
        w = tw("1-qadam", "bold", 84) + 130
        soft_shadow(cc, -w / 2, -72, w, 144, 72, a=0.25)
        cc.drawRRect(rrect(-w / 2, -72, w, 144, 72), paint(INK))
        ctext(cc, "1-qadam", 0, 30, "bold", 84, WHITE)
    popped(c, ICON_X, 230, t, STEP1, chip, t_out=STEP_OUT)
    if t < APP + 0.14:
        k = 1 - clamp((t - APP) / 0.14)
        def icon(cc):
            cc.saveLayerAlpha(None, int(255 * k))
            draw_icon(cc, t)
            cc.restore()
        popped(c, ICON_X, ICON_Y, t, ICON, icon)

    # the cursor comes in and clicks on the verb, then leaves
    if CURSOR <= t < DL + 0.6:
        m = ease_in_out((t - CURSOR) / (DL - CURSOR))
        mo = ease_in_out((t - DL - 0.25) / 0.3)
        x = lerp(lerp(1560, ICON_X + 70, m), 1560, mo)
        y = lerp(lerp(1300, ICON_Y + 70, m), 1300, mo)
        if t >= DL:
            rk = clamp((t - DL) / 0.32)
            c.drawCircle(ICON_X + 70, ICON_Y + 70, 40 + 110 * rk, stroke(WHITE, 12 * (1 - rk), 1 - rk))
        draw_cursor(c, x, y, 150 * (1 - bump(t, DL, 0.12, 0.16)), clamp((t - CURSOR) / 0.08) * (1 - clamp((t - DL - 0.45) / 0.15)))

    def browser(cc):
        w, h = 1080, 720
        dt = t - THROW
        if dt > 0:
            cc.rotate(150 * dt)
        cc.scale(1 + bump(t, BROWSER, 0.06), 1 + bump(t, BROWSER, 0.06))
        dim = clamp((t - BROWSER_X) / 0.2)
        soft_shadow(cc, -w / 2, -h / 2, w, h, 36)
        cc.drawRRect(rrect(-w / 2, -h / 2, w, h, 36), paint(WHITE))
        cc.save()
        cc.clipRRect(rrect(-w / 2, -h / 2, w, h, 36), True)
        cc.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, 110), paint(CREAM_2))
        cc.restore()
        for i, rgb in enumerate(((236, 106, 94), (245, 191, 79), (98, 197, 84))):
            cc.drawCircle(-w / 2 + 52 + i * 46, -h / 2 + 55, 15, paint(rgb))
        cc.drawRRect(rrect(-w / 2 + 210, -h / 2 + 24, 640, 62, 31), paint(WHITE))
        addr = "claude.ai"
        n = int(len(addr) * clamp((t - ADDR[0]) / (ADDR[1] - ADDR[0])))
        text(cc, addr[:n], -w / 2 + 244, -h / 2 + 70, "ui", 38, INK)
        if t < BROWSER:
            cc.drawRect(skia.Rect.MakeXYWH(-w / 2 + 248 + tw(addr[:n], "ui", 38), -h / 2 + 38, 4, 40), paint(ACCENT))
        if t >= ADDR[1]:
            draw_sprite(cc, "claude", 0, -40, 150, clamp((t - ADDR[1]) / 0.12), shadow=False)
            cc.drawRRect(rrect(-300, 90, 600, 92, 30), stroke(HAIR, 4, clamp((t - ADDR[1]) / 0.12)))
        if dim > 0:
            cc.drawRRect(rrect(-w / 2, -h / 2, w, h, 36), paint((120, 120, 120), 0.45 * dim))
        for k0, (a, b) in enumerate((((-250, -250), (250, 250)), ((250, -250), (-250, 250)))):
            p = skia.Path()
            p.moveTo(*a)
            p.lineTo(*b)
            draw_on(cc, p, stroke(RED, 58), clamp((t - BROWSER_X - k0 * 0.09) / 0.12))
    dt = max(0.0, t - THROW)
    if dt < 0.95:
        popped(c, 3190 + 700 * dt, 720 - 700 * dt + 0.5 * 7400 * dt * dt, t, BROWSER_IN, browser)


def lerp4(a, b, k):
    return tuple(lerp(p, q, k) for p, q in zip(a, b))


def draw_app(c, t):
    """the green icon opens into the Claude app; the composer in it is the one that lifts out and types"""
    if t < APP:
        return
    x, y, w, h = APP_RECT
    k = ease_out_back((t - APP) / 0.42, 1.1)
    s = lerp(0.3, 1.0, k)
    cx = lerp(ICON_X, x + w / 2, smooth((t - APP) / 0.3))
    cy = lerp(ICON_Y, y + h / 2, smooth((t - APP) / 0.3))
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.saveLayerAlpha(None, int(255 * clamp((t - APP) / 0.1)))
    c.translate(-w / 2, -h / 2)
    soft_shadow(c, 0, 0, w, h, 40)
    c.drawRRect(rrect(0, 0, w, h, 40), paint(CREAM))
    c.save()
    c.clipRRect(rrect(0, 0, w, h, 40), True)
    c.drawRect(skia.Rect.MakeWH(250, h), paint(CREAM_2))
    c.restore()
    for i, rgb in enumerate(((236, 106, 94), (245, 191, 79), (98, 197, 84))):
        c.drawCircle(50 + i * 44, 52, 14, paint(rgb))
    for j, bw in enumerate((150, 170, 120, 160)):
        c.drawRRect(rrect(40, 130 + j * 66, bw, 26, 13), paint((214, 209, 198)))
    mid = (250 + w) / 2
    draw_sprite(c, "claude", mid - 220, 330, 120, shadow=False)
    text(c, "Salom!", mid - 130, 366, "serif", 116, INK)
    ax, ay, aw, ah = APP_COMP
    if t < COMP_IN:
        c.drawRRect(rrect(ax - x, ay - y, aw, ah, 40), paint(WHITE))
        c.drawRRect(rrect(ax - x, ay - y, aw, ah, 40), stroke(HAIR, 3))
        text(c, "Qanday yordam bera olaman?", ax - x + 54, ay - y + 88, "ui", 54, (150, 146, 138))
    else:
        c.drawRRect(rrect(ax - x, ay - y, aw, ah, 40), stroke(HAIR, 3))
    c.restore()
    c.restore()


def draw_fan(c, t):
    for name, t0 in (("left", FAN[0]), ("right", FAN[1]), ("mid", FAN[2])):
        x, y, rot = FAN_AT[name]

        def fn(cc, name=name, rot=rot):
            cc.rotate(rot)
            soft_shadow(cc, -FAN_W / 2, -FAN_H / 2, FAN_W, FAN_H, 44, a=0.34)
            cc.save()
            cc.clipRRect(rrect(-FAN_W / 2, -FAN_H / 2, FAN_W, FAN_H, 44), True)
            draw_short(cc, name, MID_END if name == "mid" else 0.0, t, -FAN_W / 2, -FAN_H / 2, FAN_W, FAN_H)
            cc.restore()
        popped(c, x, y, t, t0, fn, twist=6)


# ---------------------------------------------------------------- composer -> prompt card
def typed_prompt(t):
    n = int(len(PROMPT_TXT) * clamp((t - TYPE[0]) / (TYPE[1] - TYPE[0])))
    return PROMPT_TXT[:n]


def draw_prompt(c, t):
    if t < COMP_IN:
        return
    lift = ease_in_out((t - COMP_IN) / 0.42)
    g = ease_in_out((t - TAKE) / TAKE_LEN)
    ph = 230 + 130 * sum(ease_out_back((t - t0) / 0.22, 1.0) for t0, _, _ in ITEMS)
    x, y, w, h = lerp4(lerp4(APP_COMP, COMP, lift), (PROMPT_X, (H - ph) / 2, PROMPT_W, ph), g)
    size = lerp(54, 76, lift)
    base = lerp(88, 122, lift)
    r = lerp(40, 54, lift)
    tx = lerp(54, 70, lift)
    c.save()
    c.translate(x, y)
    soft_shadow(c, 0, 0, w, h, r)
    c.drawRRect(rrect(0, 0, w, h, r), paint(CREAM))
    c.drawRRect(rrect(0, 0, w, h, r), stroke(HAIR, 3))
    s = typed_prompt(t)
    if s:
        text(c, s, tx, base, "ui", size, INK)
    else:
        text(c, "Qanday yordam bera olaman?", tx, base, "ui", size, (150, 146, 138))
    if TYPE[0] <= t < TYPE[1] or (TYPE[1] <= t < TAKE and int(t * 3) % 2 == 0):
        c.drawRect(skia.Rect.MakeXYWH(tx + tw(s, "ui", size) + 6, base - 60, 6, 80), paint(ACCENT))
    # the composer's buttons appear as it lifts and fade out as it becomes a card
    ba = lift * (1 - clamp(g * 2.5))
    if ba > 0:
        by = h - 108
        chip_w = tw("Opus 5.5", "uisb", 50) + 80
        c.drawRRect(rrect(w - chip_w - 180, by - 44, chip_w, 88, 28), paint(CREAM_2, ba))
        ctext(c, "Opus 5.5", w - chip_w / 2 - 180, by + 18, "uisb", 50, INK, ba)
        c.drawRRect(rrect(w - 136, by - 60, 120, 120, 30), paint(ACCENT, ba))
        pen = stroke(WHITE, 11, ba)
        c.drawLine(w - 76, by + 28, w - 76, by - 28, pen)
        c.drawLine(w - 100, by - 4, w - 76, by - 28, pen)
        c.drawLine(w - 52, by - 4, w - 76, by - 28, pen)
    # "zoʻr": a ring round the composer
    if ZOR <= t < ZOR + 0.4:
        rk = (t - ZOR) / 0.4
        d = 26 * rk
        c.drawRRect(rrect(-d, -d, w + 2 * d, h + 2 * d, r + d), stroke(ACCENT, 12 * (1 - rk), 1 - rk))
    # the rule lines of the card
    if t >= ITEMS[0][0] - 0.02:
        yy = 300
        for t0, label, is_rule in ITEMS:
            k = (t - t0) / 0.2
            if label is None:
                if k > 0:
                    text(c, "Qoidalar:", 70 - (1 - ease_out(k)) * 40, yy, "bold", 76, INK, clamp(k * 2))
                yy += 130
                continue
            if k > 0:
                x0 = (150 if is_rule else 70) - (1 - ease_out(k)) * 40
                text(c, label, x0, yy, "ui", 72, INK if is_rule else (72, 70, 64), clamp(k * 2))
                if is_rule:
                    tick(c, 96, yy - 22, 42, GREEN, clamp((t - t0) / 0.16), 11)
            yy += 130
    c.restore()
    # "prompt": the word pops on the composer's top-left corner
    if t >= PROMPT_TAG and t < TAKE + 0.2:
        def tag(cc):
            w2 = tw("prompt", "bold", 92) + 110
            soft_shadow(cc, -w2 / 2, -74, w2, 148, 40, a=0.25)
            cc.drawRRect(rrect(-w2 / 2, -74, w2, 148, 40), paint(ACCENT))
            ctext(cc, "prompt", 0, 32, "bold", 92, WHITE)
        popped(c, COMP[0] + 240, COMP[1] - 84, t, PROMPT_TAG, tag, t_out=TAKE - 0.04)


def blur_now(t):
    """the video's blur: every line that lands sharpens it a step; "yaxshi" clears it"""
    n = sum(ease_out((t - t0) / 0.3) for t0, s, _ in ITEMS if s)
    sigma = lerp(70, 18, n / 7)
    return sigma * (1 - ease_in_out((t - SHARP) / 0.28))


def draw_preview(c, t):
    if t < PREVIEW_IN:
        return
    k = (t - PREVIEW_IN) / 0.44
    s = lerp(0.8, 1.0, ease_out_back(k, 1.3)) + bump(t, SHARP + 0.24, 0.035, 0.3)
    c.save()
    c.translate(PV_X, PV_Y + (1 - ease_out(k)) * 500)
    c.scale(s, s)
    c.saveLayerAlpha(None, int(255 * clamp(k * 3)))
    soft_shadow(c, -PV_W / 2, -PV_H / 2, PV_W, PV_H, 60, a=0.45, sigma=70, dy=30)
    c.save()
    c.clipRRect(rrect(-PV_W / 2, -PV_H / 2, PV_W, PV_H, 60), True)
    c.translate(-PV_W / 2, -PV_H / 2)
    sg = blur_now(t)
    if sg > 0.3:
        c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(sg, sg)))
        c.scale(1.0, 1.0)
        draw_video(c, PV_W, PV_H, t)
        c.restore()
    else:
        draw_video(c, PV_W, PV_H, t)
    c.restore()
    badge(c, PV_W / 2 - 40, -PV_H / 2 + 40, 104, t, SHARP + 0.2)
    c.restore()
    c.restore()


def draw_stage(c, t):
    k = ease_in_out((t - TAKE) / TAKE_LEN)
    if k <= 0:
        return
    y = (1 - k) * H
    if y > 0:
        grad = skia.GradientShader.MakeLinear([skia.Point(0, y - 150), skia.Point(0, y)], [col((0, 0, 0), 0), col((0, 0, 0), 0.32)])
        c.drawRect(skia.Rect.MakeXYWH(0, y - 150, W, 150), skia.Paint(Shader=grad))
    c.drawImage(image("bg_dark"), 0, y)


# ---------------------------------------------------------------- frame
def active(t):
    return any(a <= t < b for a, b in ACTIVE)


def overlays(c, t):
    if t < CUT1:
        draw_open_card(c, t)
        draw_open_marks(c, t)
    if RECEIPT <= t < PUNCH_END:
        draw_receipt(c, t)
    if PUNCH <= t < PUNCH_END:
        draw_stamp(c, t)
    if SKEL <= t < REELS_OUT + 0.4:
        draw_reels(c, t)
    if CLAUDE2 <= t < CUT3:
        draw_crowd(c, t)
        draw_picker(c, t)
        draw_claude_alone(c, t)
    if STEP1 <= t < TAKE + TAKE_LEN:
        draw_app(c, t)
        draw_step(c, t)
    if FAN[0] <= t < TAKE + TAKE_LEN:
        draw_fan(c, t)
    if t >= COMP_IN:
        draw_stage(c, t)
        draw_prompt(c, t)
        draw_preview(c, t)


def scene(c, src, t):
    covered = t >= TAKE + TAKE_LEN
    if not covered:
        if PUNCH <= t < PUNCH_END:
            c.save()
            c.translate(HEAD[0], HEAD[1])
            c.scale(PUNCH_Z, PUNCH_Z)
            c.translate(-HEAD[0], -HEAD[1])
            c.drawImage(src, 0, 0, skia.SamplingOptions(skia.CubicResampler.CatmullRom()))
            c.restore()
        else:
            c.drawImage(src, 0, 0)
    overlays(c, t)


def blur_samples(t):
    return max([n for a, b, n in MOVES if a <= t < b], default=1)


def render_frame(frame, t, out):
    """frame: H x W x 4 uint8 source; out: same-shape array written in place"""
    if not active(t):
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
