"""5clvid (sources/clvid/5clvid.mp4, 24.26 s, 3840x2160 29.97 fps). The outro: "I gave you the skill: it writes the prompt, the prompt gets you the video."

Video cards trend, the SKILL.md file knocks them off and gets stamped, it types a prompt with no hands, then one takeover shows
skill -> prompt -> video. Back to him on his own jump cut (18.65) for like + subscribe, then a clean goodbye with one wave.

The videos are the user's real shorts, 1clvid's three (sources/clvid/shorts), muted. STAND-INS: the view counts come from 1clvid's
placeholder, the file is called SKILL.md until the skill has a real name, and PROMPT_TXT/ROWS describe mid.mp4, which plays on the stage.

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4
"""
import math
import os
import subprocess
import sys

import numpy as np
import skia
from PIL import Image

import ytcard

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/clvid/5clvid.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 3840, 2160
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 727
END = NFRAMES / FPS
SHUTTER = 0.5

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
CARDS_IN = 2.47        # "koʻpchilik"   three video cards rise on the right, counters start rolling
ROLL = 2.54
TREND = 3.41           # "trendda"      counters land, the green line draws on
LAND_STEP = 0.08
KNOCK = 5.47           # "skillni"      the file arrives and knocks the cards off
FILE_IN = 5.50
SETTLE = 5.93          # "berdim"
SKILL = 7.27           # "skill"        the file pulses
STAMP = 8.56           # "kerakli"      ENG KERAKLI slams on
SHRINK = 10.58         # "u"            the file moves up, the composer rises under it
COMP_IN = 10.58
TYPE = (10.87, 12.30)  # "oʻzi sizga prompt yozib beradi": it types itself
TAG = 11.36            # "prompt"
TAKE = 12.42           # the stage comes up over him before "U prompt"
TAKE_LEN = 0.44
GLIDE = 12.62          # the file and composer cross only once the stage has covered his head
GLIDE_LEN = 0.40
PROMPT2 = 12.74        # "prompt"       the tag pulses
ARROW1 = 12.96         # "sizni"        as they arrive
ROWS_T = (13.36, 13.52, 13.68, 13.84)   # "toʻliq"
BAR = (13.83, 14.37)   # "oxirigacha"
ARROW2 = 14.60         # "oʻzi"
VIDEO_IN = 15.18       # "xohlagan"
VIDEO_PLAY = 15.52     # mid.mp4 starts, held on frame 0 while it rises: its wide shot runs 3.14 s, so it lasts to the cut
VIDEO_OK = 15.88       # "chiqarishga"
ONLY = 17.88           # "yagona"       everything but the prompt steps back
CUT = 559 / FPS        # his own jump cut: hard back to the footage
WAVE = 23.23           # "xayr"

PROMPT_TXT = "Claude va Codex haqida 47 soniyalik 3D multfilm yarat"
ROWS = ["Format: 9:16, 47 soniya", "Uslub: low-poly 3D, yomgʻirli kecha", "Qahramonlar: Claude va Codex", "Subtitr: qisqa, tepada"]
VIEWS = [1_000_000, 1_000_000, 1_000_000]   # PLACEHOLDER, as in 1clvid

ACTIVE = [(CARDS_IN, CUT), (ytcard.BAR_IN[0], ytcard.BAR_OUT[1]), (WAVE, END + 1)]
MOVES = [
    (CARDS_IN, CARDS_IN + 0.62, 8), (KNOCK, KNOCK + 0.7, 8), (FILE_IN, FILE_IN + 0.34, 6), (STAMP, STAMP + 0.2, 6),
    (SHRINK, SHRINK + 0.5, 8), (TAKE, GLIDE + GLIDE_LEN, 12), (VIDEO_IN, VIDEO_IN + 0.46, 8), (ONLY, ONLY + 0.26, 4),
    (ytcard.BAR_IN[0], ytcard.BAR_IN[1], 6), (ytcard.BAR_OUT[0], ytcard.BAR_OUT[1], 6), (WAVE, WAVE + 0.32, 4),
]
SFX = [  # (time, kind, peak dB, pan)
    (CARDS_IN, "swish", -30, 0.45), (TREND, "tick", -29, 0.45), (KNOCK, "swish", -29, 0.5), (FILE_IN + 0.03, "pop", -27, 0.45),
    (STAMP + 0.1, "thump", -26, 0.45), (TAG, "pop", -29, 0.4), (TAKE, "swish", -28, 0.0),
    (ROWS_T[0], "tick", -32, 0.0), (ROWS_T[2], "tick", -32, 0.0), (VIDEO_OK, "ding", -29, 0.4), (ONLY, "tick", -30, 0.0),
    (ytcard.LIKE_CLICK, "click", -26, 0.3), (ytcard.SUB_CLICK, "click", -26, -0.05), (WAVE + 0.03, "pop", -28, 0.45),
]

# ---------------------------------------------------------------- palette (Claude's own paper, ink and accent)
CREAM, CREAM_2, WHITE = (250, 249, 245), (240, 238, 230), (255, 255, 255)
INK, GREY, HAIR = (20, 20, 19), (115, 112, 104), (222, 219, 210)
ACCENT, ACCENT_T = (217, 119, 87), (250, 233, 225)
GREEN = (34, 158, 88)

# ---------------------------------------------------------------- layout (px)
CARD_W, CARD_H = 450, 800
CARDS_AT = [(2640, 0.87), (3100, 1.0), (3560, 0.87)]   # (x, scale), bottoms lined up
CARDS_FLOOR = 985
TREND_PTS = [(2520, 880), (2930, 610), (3170, 730), (3640, 300)]
FW, FH = 720, 900
FILE_R = (3090, 585, 1.0)      # beside him
FILE_UP = (3100, 400, 0.60)    # above the composer
FILE_ST = (660, 1080, 0.86)    # on the stage
COMP = (2500, 780, 1240, 470)  # composer rect on the footage
CARD_X, CARD_PW = 1290, 1320   # the same card on the stage; it grows with its rows, centred
PV_X, PV_Y, PV_W, PV_H = 3200, 1080, 697, 1240
WAVE_AT = (3080, 560, 600)
PROMPT_SIZE = 62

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


def badge(c, x, y, r, t, t0, rgb=GREEN):
    """a stamp: disc with a white tick, 1.7 -> 1 then a small pulse"""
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
    tick(c, 0, 0, r, WHITE, clamp((t - t0 - 0.06) / 0.14))
    c.restore()
    c.restore()


# ---------------------------------------------------------------- the user's real shorts (sources/clvid/shorts, 1clvid's three), muted
class Clip:
    """frames are read in order; a jump (preview) restarts the decoder"""

    def __init__(self, name, start=0.0):
        self.path, self.skip = f"{ROOT}/sources/clvid/shorts/{name}.mp4", start
        self.proc, self.idx, self.img = None, -1, None

    def begin(self, idx):
        if self.proc:
            self.proc.kill()
        self.proc = subprocess.Popen(
            [FFMPEG, "-v", "error", "-ss", f"{self.skip + idx / FPS:.4f}", "-i", self.path, "-an",
             "-vf", f"fps={FPS_STR},format=rgba", "-f", "rawvideo", "-pix_fmt", "rgba", "-"],
            stdout=subprocess.PIPE, bufsize=SHORT_W * SHORT_H * 4)
        self.idx = idx - 1

    def get(self, t):
        idx = int(max(0.0, t) * FPS + 1e-6)
        if idx != self.idx or self.img is None:
            if self.proc is None or idx < self.idx or idx > self.idx + 30:
                self.begin(idx)
            raw = None
            while self.idx < idx:
                raw = self.proc.stdout.read(SHORT_W * SHORT_H * 4)
                self.idx += 1
            self.img = skia.Image.fromarray(np.frombuffer(raw, np.uint8).reshape(SHORT_H, SHORT_W, 4).copy(),
                                            colorType=skia.kRGBA_8888_ColorType).withDefaultMipmaps()
        return self.img


SHORT_W, SHORT_H = 720, 1280
SHORTS = [Clip("left"), Clip("mid"), Clip("right", 0.7)]   # right.mp4 opens on black
STAGE_SHORT = Clip("mid")
SAMPLE = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def draw_short(c, clip, w, h, vt):
    """one frame of a short fitted to (0, 0, w, h)"""
    c.drawImageRect(clip.get(vt), skia.Rect.MakeWH(w, h), SAMPLE)


# ---------------------------------------------------------------- "trendda": 1clvid's cards with their counters
def draw_eye(c, s):
    p = skia.Path()
    p.moveTo(-s, 0)
    p.quadTo(0, -s * 1.15, s, 0)
    p.quadTo(0, s * 1.15, -s, 0)
    p.close()
    c.drawPath(p, stroke(WHITE, s * 0.19))
    c.drawCircle(0, 0, s * 0.3, paint(WHITE))


def fmt_views(n):
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1000:
        return f"{int(n / 1000)}K"
    return str(int(n))


def draw_small_card(c, i, t):
    """card with its bottom centre at the origin"""
    soft_shadow(c, -CARD_W / 2, -CARD_H, CARD_W, CARD_H, 44)
    c.save()
    c.clipRRect(rrect(-CARD_W / 2, -CARD_H, CARD_W, CARD_H, 44), True)
    c.translate(-CARD_W / 2, -CARD_H)
    draw_short(c, SHORTS[i], CARD_W, CARD_H, t - CARDS_IN)
    c.restore()
    c.drawRRect(rrect(-CARD_W / 2, -CARD_H, CARD_W, CARD_H, 44), stroke(WHITE, 3, 0.14))
    land = TREND + i * LAND_STEP
    roll = clamp((t - ROLL) / (land - ROLL))
    n = VIEWS[i] if roll >= 1 else VIEWS[i] * roll ** 2.2
    pulse = 1 + bump(t, land, 0.07, 0.22)
    pw, ph = 340, 112
    c.save()
    c.translate(0, -ph / 2 - 34)
    c.scale(pulse, pulse)
    c.drawRRect(rrect(-pw / 2, -ph / 2, pw, ph, ph / 2), paint((14, 13, 12), 0.88))
    c.save()
    c.translate(-pw / 2 + 62, 0)
    draw_eye(c, 28)
    c.restore()
    s = fmt_views(n)
    text(c, s, pw / 2 - 40 - tw(s, "bold", 72), 26, "bold", 72, WHITE)
    c.restore()


def draw_cards(c, t):
    if t < CARDS_IN or t > KNOCK + 0.8:
        return
    for i in (0, 2, 1):
        x, s = CARDS_AT[i]
        k = (t - CARDS_IN - abs(i - 1) * 0.07) / 0.5
        if k <= 0:
            continue
        lift = (1 - ease_out_back(k, 1.1)) * 1300
        rot = 0.0
        xx, yy = x, CARDS_FLOOR + lift
        dt = t - KNOCK - (2 - i) * 0.035
        if dt > 0:   # thrown off with gravity and spin, away from his head
            xx += 2300 * dt
            yy += -1300 * dt + 0.5 * 8200 * dt * dt
            rot = 300 * dt
        c.save()
        c.translate(xx, yy)
        c.rotate(rot)
        sc = s * (1 + bump(t, TREND + i * LAND_STEP, 0.03))
        c.scale(sc, sc)
        draw_small_card(c, i, t)
        c.restore()


def draw_trend(c, t):
    k = (t - TREND) / 0.34
    if k <= 0 or t > KNOCK + 0.2:
        return
    a = 1 - clamp((t - KNOCK + 0.04) / 0.14)
    p = skia.Path()
    p.moveTo(*TREND_PTS[0])
    for pt in TREND_PTS[1:]:
        p.lineTo(*pt)
    e = ease_in_out(k)
    c.saveLayerAlpha(None, int(255 * a))
    shadow = stroke((0, 0, 0), 40, 0.25, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16))
    draw_on(c, p, shadow, e)
    draw_on(c, p, stroke(WHITE, 52), e)
    draw_on(c, p, stroke(GREEN, 30), e)
    if e >= 1:
        hk = ease_out_back((t - TREND - 0.34) / 0.16, 2.0)
        (x0, y0), (x1, y1) = TREND_PTS[-2:]
        ang = math.atan2(y1 - y0, x1 - x0)
        for lw, rgb in ((52, WHITE), (30, GREEN)):
            for d in (2.55, -2.55):
                c.drawLine(x1, y1, x1 + 120 * hk * math.cos(ang + d), y1 + 120 * hk * math.sin(ang + d), stroke(rgb, lw))
    c.restore()


# ---------------------------------------------------------------- the skill file
def draw_file_page(c, t):
    """the page, centred on the origin"""
    w, h, fold = FW, FH, 150
    x0, y0 = -w / 2, -h / 2
    p = skia.Path()
    p.moveTo(x0 + 48, y0)
    p.lineTo(x0 + w - fold, y0)
    p.lineTo(x0 + w, y0 + fold)
    p.lineTo(x0 + w, y0 + h - 48)
    p.quadTo(x0 + w, y0 + h, x0 + w - 48, y0 + h)
    p.lineTo(x0 + 48, y0 + h)
    p.quadTo(x0, y0 + h, x0, y0 + h - 48)
    p.lineTo(x0, y0 + 48)
    p.quadTo(x0, y0, x0 + 48, y0)
    p.close()
    c.save()
    c.translate(0, 24)
    c.drawPath(p, paint((0, 0, 0), 0.32, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 46)))
    c.restore()
    c.drawPath(p, paint(CREAM))
    c.drawPath(p, stroke(HAIR, 3))
    f = skia.Path()
    f.moveTo(x0 + w - fold, y0)
    f.lineTo(x0 + w - fold, y0 + fold - 26)
    f.quadTo(x0 + w - fold, y0 + fold, x0 + w - fold + 26, y0 + fold)
    f.lineTo(x0 + w, y0 + fold)
    f.close()
    c.drawPath(f, paint(HAIR))
    # the logo turns while it writes
    c.save()
    c.translate(x0 + 134, y0 + 134)
    c.rotate(170 * smooth((t - TYPE[0]) / (TYPE[1] - TYPE[0])))
    draw_sprite(c, "claude", 0, 0, 148, shadow=False)
    c.restore()
    text(c, "SKILL.md", x0 + 60, y0 + 356, "serif", 130, INK)
    for i, frac in enumerate((0.86, 0.72, 0.80, 0.58, 0.76)):
        c.drawRRect(rrect(x0 + 62, y0 + 426 + i * 76, (w - 124) * frac, 34, 17), paint(HAIR))


def draw_stamp(c, t):
    k = clamp((t - STAMP) / 0.13)
    if k <= 0:
        return
    s = lerp(1.7, 1.0, ease_in(k)) + bump(t, STAMP + 0.13, 0.05, 0.18)
    sw, sh = tw("ENG KERAKLI", "xb", 106) + 110, 206
    c.save()
    c.translate(0, 285)
    c.rotate(-7)
    c.scale(s, s)
    c.saveLayerAlpha(None, int(255 * smooth(k * 2)))
    soft_shadow(c, -sw / 2, -sh / 2, sw, sh, 40, a=0.26, sigma=26, dy=12)
    c.drawRRect(rrect(-sw / 2, -sh / 2, sw, sh, 40), paint(ACCENT_T))
    c.drawRRect(rrect(-sw / 2 + 12, -sh / 2 + 12, sw - 24, sh - 24, 30), stroke(ACCENT, 11))
    ctext(c, "ENG KERAKLI", 0, 38, "xb", 106, ACCENT)
    c.restore()
    c.restore()


def only_dim(t):
    """"yagona": the alpha of everything that isn't the prompt"""
    return 1 - 0.68 * smooth((t - ONLY) / 0.2)


def draw_file(c, t):
    if t < FILE_IN or t >= CUT:
        return
    g1 = ease_in_out((t - SHRINK) / 0.42)
    g2 = ease_in_out((t - GLIDE) / GLIDE_LEN)
    x, y, s = (lerp(lerp(a, b, g1), d, g2) for a, b, d in zip(FILE_R, FILE_UP, FILE_ST))
    y += 7 * math.sin(t * 2 * math.pi / 2.2) * (1 - g2)
    s *= 1 + bump(t, SKILL, 0.05) - bump(t, STAMP + 0.11, 0.035, 0.2) + bump(t, SETTLE, 0.035, 0.22)
    d = only_dim(t)

    def fn(cc):
        cc.scale(s, s)
        if d < 0.999:
            cc.saveLayerAlpha(None, int(255 * d))
        draw_file_page(cc, t)
        draw_stamp(cc, t)
        if d < 0.999:
            cc.restore()
    popped(c, x, y, t, FILE_IN, fn, twist=-14, dur=0.32)


# ---------------------------------------------------------------- composer -> prompt card
def wrap_prompt(width):
    lines, cur = [], ""
    for word in PROMPT_TXT.split(" "):
        probe = f"{cur} {word}".strip()
        if tw(probe, "ui", PROMPT_SIZE) > width and cur:
            lines.append(cur)
            cur = word
        else:
            cur = probe
    return lines + [cur]


LINES = wrap_prompt(COMP[2] - 132)


def card_height(t):
    rows = sum(ease_out_back((t - t0) / 0.22, 1.0) for t0 in ROWS_T) / len(ROWS_T)
    return 312 + rows * (4 * 112 + 150)


def card_rect(t):
    g = ease_in_out((t - GLIDE) / GLIDE_LEN)
    h = card_height(t)
    x, y, w, ph = (lerp(a, b, g) for a, b in zip(COMP, (CARD_X, (H - h) / 2, CARD_PW, h)))
    return x, y + (1 - ease_out_back((t - COMP_IN) / 0.36, 1.2)) * 700, w, ph, g


def draw_typed(c, t):
    n = int(len(PROMPT_TXT) * clamp((t - TYPE[0]) / (TYPE[1] - TYPE[0])))
    yy, cx, cy = 118, 66, 118
    for line in LINES:
        shown = line[:max(0, n)]
        n -= len(line) + 1
        if shown:
            text(c, shown, 66, yy, "ui", PROMPT_SIZE, INK)
            cx, cy = 66 + tw(shown, "ui", PROMPT_SIZE), yy
        yy += 86
    if t < TYPE[0]:
        text(c, "Qanday yordam bera olaman?", 66, 118, "ui", PROMPT_SIZE, (150, 146, 138))
    elif t < TYPE[1]:
        c.drawRect(skia.Rect.MakeXYWH(cx + 6, cy - 52, 6, 68), paint(ACCENT))


def draw_prompt(c, t):
    if t < COMP_IN or t >= CUT:
        return
    x, y, w, h, g = card_rect(t)
    a = clamp((t - COMP_IN) / 0.12)
    ks = smooth((t - ONLY) / 0.22)
    s = 1 + 0.05 * ks
    r = 54
    c.save()
    c.translate(x + w / 2, y + h / 2)
    c.scale(s, s)
    c.translate(-w / 2, -h / 2)
    c.saveLayerAlpha(None, int(255 * a))
    soft_shadow(c, 0, 0, w, h, r)
    c.drawRRect(rrect(0, 0, w, h, r), paint(CREAM))
    c.drawRRect(rrect(0, 0, w, h, r), stroke(HAIR, 3))
    draw_typed(c, t)
    # the composer's buttons fade out as it becomes a card
    ba = 1 - clamp(g * 2.5)
    if ba > 0:
        by = h - 92
        cw = tw("SKILL.md", "uisb", 48) + 76
        c.drawRRect(rrect(50, by - 44, cw, 88, 28), paint(ACCENT_T, ba))
        ctext(c, "SKILL.md", 50 + cw / 2, by + 17, "uisb", 48, ACCENT, ba)
        c.drawRRect(rrect(w - 136, by - 56, 112, 112, 30), paint(ACCENT, ba))
        pen = stroke(WHITE, 11, ba)
        c.drawLine(w - 80, by + 26, w - 80, by - 26, pen)
        c.drawLine(w - 102, by - 4, w - 80, by - 26, pen)
        c.drawLine(w - 58, by - 4, w - 80, by - 26, pen)
    # "toʻliq": the rule rows land with their ticks
    yy = 312
    for t0, label in zip(ROWS_T, ROWS):
        k = (t - t0) / 0.2
        if k > 0:
            text(c, label, 150 - (1 - ease_out(k)) * 40, yy, "ui", 62, INK, clamp(k * 2))
            tick(c, 98, yy - 20, 40, GREEN, clamp((t - t0) / 0.16), 11)
        yy += 112
    # "oxirigacha": a flat segmented bar runs to the end
    ka = clamp((t - BAR[0] + 0.06) / 0.12)
    if ka > 0:
        n = 12
        by, bh = yy - 26, 62
        seg = (w - 132 - (n - 1) * 10) / n
        q = n * ease_in_out((t - BAR[0]) / (BAR[1] - BAR[0]))
        for i in range(n):
            sx = 66 + i * (seg + 10)
            c.drawRRect(rrect(sx, by, seg, bh, 12), paint(CREAM_2, ka))
            f = clamp(q - i)
            if f > 0:
                c.drawRRect(rrect(sx, by, seg * f, bh, 12), paint(ACCENT, ka))
    # "yagona": a ring round the card
    if ONLY <= t < ONLY + 0.45:
        rk = (t - ONLY) / 0.45
        d = 34 * rk
        c.drawRRect(rrect(-d, -d, w + 2 * d, h + 2 * d, r + d), stroke(ACCENT, 14 * (1 - rk), 1 - rk))
    c.restore()

    def tag(cc):
        cc.scale(1 + bump(t, PROMPT2, 0.08), 1 + bump(t, PROMPT2, 0.08))
        w2 = tw("prompt", "bold", 84) + 100
        soft_shadow(cc, -w2 / 2, -68, w2, 136, 38, a=0.25, sigma=24, dy=10)
        cc.drawRRect(rrect(-w2 / 2, -68, w2, 136, 38), paint(ACCENT))
        ctext(cc, "prompt", 0, 30, "bold", 84, WHITE)
    popped(c, 170, -26, t, TAG, tag)
    c.restore()


def draw_arrow(c, x0, x1, y, t, t0, dur=0.32):
    """a plain arrow on the stage, drawn on left to right"""
    k = ease_in_out((t - t0) / dur)
    if k <= 0:
        return
    a = only_dim(t)
    p = skia.Path()
    p.moveTo(x0, y)
    p.lineTo(x1, y)
    draw_on(c, p, stroke(CREAM, 20, a), k)
    hk = ease_out_back((t - t0 - dur + 0.04) / 0.14, 2.0)
    if hk > 0:
        for d in (1, -1):
            c.drawLine(x1, y, x1 - 62 * hk, y + d * 62 * hk, stroke(CREAM, 20, a))


# ---------------------------------------------------------------- the finished video, playing
def draw_preview(c, t):
    if t < VIDEO_IN or t >= CUT:
        return
    k = (t - VIDEO_IN) / 0.44
    s = lerp(0.8, 1.0, ease_out_back(k, 1.3)) + bump(t, VIDEO_OK + 0.1, 0.03, 0.3)
    c.save()
    c.translate(PV_X, PV_Y + (1 - ease_out(k)) * 500)
    c.scale(s, s)
    c.saveLayerAlpha(None, int(255 * clamp(k * 3) * only_dim(t)))
    soft_shadow(c, -PV_W / 2, -PV_H / 2, PV_W, PV_H, 60, a=0.45, sigma=70, dy=30)
    c.save()
    c.clipRRect(rrect(-PV_W / 2, -PV_H / 2, PV_W, PV_H, 60), True)
    c.translate(-PV_W / 2, -PV_H / 2)
    draw_short(c, STAGE_SHORT, PV_W, PV_H, t - VIDEO_PLAY)
    c.restore()
    c.drawRRect(rrect(-PV_W / 2, -PV_H / 2, PV_W, PV_H, 60), stroke(WHITE, 4, 0.14))
    badge(c, PV_W / 2 - 40, -PV_H / 2 + 40, 104, t, VIDEO_OK)
    c.restore()
    c.restore()


def draw_stage(c, t):
    k = ease_in_out((t - TAKE) / TAKE_LEN)
    if k <= 0 or t >= CUT:
        return
    y = (1 - k) * H
    if y > 0:
        grad = skia.GradientShader.MakeLinear([skia.Point(0, y - 150), skia.Point(0, y)], [col((0, 0, 0), 0), col((0, 0, 0), 0.32)])
        c.drawRect(skia.Rect.MakeXYWH(0, y - 150, W, 150), skia.Paint(Shader=grad))
    c.drawImage(image("bg_dark"), 0, y)


# ---------------------------------------------------------------- bye
def draw_wave(c, t):
    x, y, size = WAVE_AT

    def fn(cc):
        cc.translate(0, size * 0.35)
        cc.rotate(13 * math.sin(2 * math.pi * 2.3 * (t - WAVE)))
        cc.translate(0, -size * 0.35)
        draw_sprite(cc, "wave", 0, 0, size)
    popped(c, x, y, t, WAVE, fn, twist=-14)


# ---------------------------------------------------------------- frame
def active(t):
    return any(a <= t < b for a, b in ACTIVE)


def scene(c, src, t):
    if t < TAKE + TAKE_LEN or t >= CUT:
        c.drawImage(src, 0, 0)
    if t < CUT:
        z = 1 + 0.06 * ease_in_out((t - GLIDE) / GLIDE_LEN) + 0.006 * max(0, t - TAKE) + 0.025 * smooth((t - ONLY) / 0.5)   # bigger on the stage, and it never sits dead still
        c.save()
        c.translate(W / 2, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        draw_cards(c, t)
        draw_trend(c, t)
        draw_stage(c, t)
        if t >= TAKE:
            draw_arrow(c, 1010, 1240, 1080, t, ARROW1)
            draw_arrow(c, 2650, 2800, 1080, t, ARROW2)
        draw_file(c, t)
        draw_prompt(c, t)
        draw_preview(c, t)
        c.restore()
    if ytcard.BAR_IN[0] <= t < ytcard.BAR_OUT[1]:
        ytcard.draw_card(c, t)
        ytcard.draw_cursor(c, t)
    draw_wave(c, t)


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
