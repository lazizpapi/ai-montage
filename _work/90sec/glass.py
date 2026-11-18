"""90sec v3 style kit: living gradients, frosted glass, refined type, Lucide line icons, smooth motion.

The user's notes on v2 (2026-11-03): the flat colours and black fonts read "childish", the white "90 sekund" card was bad,
emojis were the wrong pick, the motion went "fast and slow". So: slow-drifting mesh gradients per section, glass panels
(real backdrop blur where something sits behind), white / grey type in Inter, drawn line icons, long soft easing.
"""
import math
import os

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
W, H = 3840, 2160

# ---------------------------------------------------------------- colour
WHITE = (255, 255, 255)
INK = (29, 29, 31)          # Apple-ish near-black for text on light glass
GREY = (110, 110, 115)      # secondary text on light glass
GREY_2 = (142, 142, 147)
RED = (229, 72, 77)
GREEN = (48, 164, 108)

# one colour world instead of four toy hues (v2's blue/green/yellow/red F-I-K-R read as the Google logo):
# a vivid blue for the method pages, a light frost for the problem and the result, one warm accent for highlights
WARM = (255, 138, 101)         # the single highlight: caret, active chip, the picked item
WARM_2 = (244, 102, 84)
BLUE = (52, 104, 232)
ICE = (176, 206, 255)
ACC = {"R": WARM, "K": WARM, "I": WARM, "F": WARM}

# living gradients: base + four drifting blobs. The four letter pages share the blue and differ only in the bloom
# that drifts through one corner (peach, gold, aqua, ice), so a new letter reads as a new page, not a new colour scheme
PALETTES = {
    # blooms stay in the blue-cyan family: a warm bloom over blue mixes to lavender (the purple "AI" look)
    "frost": [(232, 237, 246), (184, 208, 255), (204, 236, 244), (224, 230, 250), (196, 222, 252)],
    "R": [(44, 92, 214), (112, 162, 255), (22, 52, 156), (150, 200, 255), (80, 132, 246)],
    "K": [(36, 96, 206), (96, 176, 250), (18, 58, 150), (110, 214, 236), (64, 140, 236)],
    "I": [(28, 102, 200), (80, 186, 236), (14, 64, 142), (96, 222, 220), (52, 150, 226)],
    "F": [(42, 88, 216), (128, 176, 255), (20, 46, 150), (190, 220, 255), (76, 128, 248)],
    "mix": [(232, 237, 246), (176, 204, 255), (198, 236, 244), (222, 228, 252), (160, 192, 250)],
}


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lerp(a, b, k):
    return a + (b - a) * k


def mixc(a, b, k):
    return tuple(int(round(lerp(x, y, k))) for x, y in zip(a, b))


def col(rgb, a=1.0):
    return skia.ColorSetARGB(int(round(255 * clamp(a))), *[int(v) for v in rgb])


def paint(rgb, a=1.0, **kw):
    p = skia.Paint(Color=col(rgb, a), AntiAlias=True, **kw)
    return p


def stroke(rgb, w, a=1.0, **kw):
    kw.setdefault("StrokeCap", skia.Paint.kRound_Cap)
    kw.setdefault("StrokeJoin", skia.Paint.kRound_Join)
    return paint(rgb, a, Style=skia.Paint.kStroke_Style, StrokeWidth=w, **kw)


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


# ---------------------------------------------------------------- easing: long and soft
def ease_out(x):          # expo-ish out
    x = clamp(x)
    return 1 - (1 - x) ** 4


def ease_in(x):
    return clamp(x) ** 3


def ease_in_out(x):       # sine in-out, no snap
    x = clamp(x)
    return 0.5 - 0.5 * math.cos(math.pi * x)


def ease_io_cubic(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def prog(t, t0, dur):
    return clamp((t - t0) / dur)


def keys(t, table, ease=ease_in_out):
    if t <= table[0][0]:
        return table[0][1]
    for (t0, v0), (t1, v1) in zip(table, table[1:]):
        if t < t1:
            return lerp(v0, v1, ease((t - t0) / (t1 - t0)))
    return table[-1][1]


def float_y(t, phase=0.0, amp=7.0, period=5.0):
    return amp * math.sin(2 * math.pi * t / period + phase)


def presence(t, t_in, t_out=None, dur_in=0.7, dur_out=0.5):
    """0..1 in, 1..0 out: everything enters and leaves on soft curves"""
    k = ease_out(prog(t, t_in, dur_in))
    if t_out is not None:
        k *= 1 - ease_in_out(prog(t, t_out, dur_out))
    return k


class Enter:
    """fade + rise + slight scale + blur-in, the one entrance used everywhere (no overshoot, no twist)"""

    def __init__(self, c, x, y, k, rise=60.0, s0=0.94, blur=16.0, drift=0.0):
        self.c, self.k = c, k
        self.x, self.y = x, y + rise * (1 - k) + drift
        self.s = lerp(s0, 1.0, k)
        self.blur = blur * (1 - k)

    def __enter__(self):
        c = self.c
        c.save()
        c.translate(self.x, self.y)
        c.scale(self.s, self.s)
        if self.k < 0.999:
            p = skia.Paint(Alphaf=clamp(self.k))
            if self.blur > 0.5:
                p.setImageFilter(skia.ImageFilters.Blur(self.blur, self.blur))
            self._keep = p
            c.saveLayer(None, p)
        return c

    def __exit__(self, *a):
        if self.k < 0.999:
            self.c.restore()
        self.c.restore()


# ---------------------------------------------------------------- type (Inter variable: weight + optical size)
_TF, _FONTS = {}, {}
VAR = f"{SP}/fonts/Inter[opsz,wght].ttf"


def _tag(s):
    return (ord(s[0]) << 24) | (ord(s[1]) << 16) | (ord(s[2]) << 8) | ord(s[3])


def typeface(wght, opsz=32):
    key = (wght, opsz)
    if key not in _TF:
        base = skia.Typeface.MakeFromFile(VAR)
        C = skia.FontArguments.VariationPosition.Coordinate
        coords = skia.FontArguments.VariationPosition.Coordinates([C(_tag("wght"), float(wght)), C(_tag("opsz"), float(opsz))])
        fa = skia.FontArguments()
        fa.setVariationDesignPosition(skia.FontArguments.VariationPosition(coords))
        _TF[key] = base.makeClone(fa)
    return _TF[key]


def font(size, wght=500, opsz=None):
    opsz = opsz if opsz is not None else (32 if size >= 90 else 14 + 18 * clamp((size - 30) / 60))
    key = (round(size, 1), wght, round(opsz))
    if key not in _FONTS:
        f = skia.Font(typeface(wght, round(opsz)), size)
        f.setSubpixel(True)
        f.setHinting(skia.FontHinting.kNone)
        f.setLinearMetrics(True)
        f.setEdging(skia.Font.Edging.kAntiAlias)
        _FONTS[key] = f
    return _FONTS[key]


def tracking_for(size):
    """display sizes get tighter, like Apple's type: -2.5 % at 300 px+, 0 at 60 px"""
    return -0.025 * clamp((size - 60) / 240)


def text_w(s, size, wght=500, track=None):
    f = font(size, wght)
    track = tracking_for(size) if track is None else track
    return f.measureText(s) + track * size * max(0, len(s) - 1)


def text(c, s, x, base, size, rgb=WHITE, a=1.0, wght=500, track=None, shadow=0.0):
    if not s or a <= 0:
        return
    f = font(size, wght)
    track = tracking_for(size) if track is None else track
    pm = paint(rgb, a)
    if shadow > 0:
        sp = paint((0, 0, 0), shadow * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, size * 0.06))
    if abs(track) < 1e-4:
        if shadow > 0:
            c.drawString(s, x, base + size * 0.03, f, sp)
        c.drawString(s, x, base, f, pm)
        return
    glyphs = f.textToGlyphs(s)
    xs = f.getXPos(glyphs)
    pos = [skia.Point(x + gx + i * track * size, base) for i, gx in enumerate(xs)]
    blob = skia.TextBlob.MakeFromPosText(s, pos, f) if hasattr(skia.TextBlob, "MakeFromPosText") else None
    if blob is None:
        for i, ch in enumerate(s):
            c.drawString(ch, pos[i].x(), base, f, pm)
        return
    if shadow > 0:
        c.drawTextBlob(blob, 0, size * 0.03, sp)
    c.drawTextBlob(blob, 0, 0, pm)


def ctext(c, s, cx, base, size, rgb=WHITE, a=1.0, wght=500, track=None, shadow=0.0):
    text(c, s, cx - text_w(s, size, wght, track) / 2, base, size, rgb, a, wght, track, shadow)


def typed(words, t, speed=0.9):
    """the visible part of a line typed word by word on the spoken words; (string, done, last-char fade 0..1)"""
    out = []
    for w, t0, t1 in words:
        if t < t0:
            break
        span = max(0.05, (t1 - t0) * speed)
        n = len(w) if t >= t0 + span else int(math.ceil(len(w) * (t - t0) / span))
        out.append(w[:max(1, n)])
        if n < len(w):
            return " ".join(out), False
    return " ".join(out), t >= words[-1][1]


def fit(s, size, max_w, wght=500):
    if text_w(s, size, wght) <= max_w:
        return s
    while s and text_w(s + "…", size, wght) > max_w:
        s = s[:-1]
    return s.rstrip(" ,") + "…"


def glyph_path(ch, size, wght=600):
    f = font(size, wght)
    return f.getPath(f.textToGlyphs(ch)[0])


# ---------------------------------------------------------------- living gradient
def blob_pos(i, t, seed):
    r = np.random.default_rng(seed * 31 + i)
    cx, cy = r.uniform(0.1, 0.9) * W, r.uniform(0.1, 0.9) * H
    ax, ay = r.uniform(0.10, 0.22) * W, r.uniform(0.10, 0.22) * H
    px, py = r.uniform(18, 30), r.uniform(20, 34)
    fx, fy = r.uniform(0, 6.28), r.uniform(0, 6.28)
    return cx + ax * math.sin(2 * math.pi * t / px + fx), cy + ay * math.sin(2 * math.pi * t / py + fy)


def palette_mix(a, b, k):
    pa, pb = PALETTES[a], PALETTES[b]
    return [mixc(x, y, k) for x, y in zip(pa, pb)]


def draw_gradient(c, t, pal, seed=3, rect=None, alpha=1.0):
    """base colour + four soft radial blobs drifting slowly; dithered so it doesn't band"""
    rect = rect or skia.Rect.MakeWH(W, H)
    cols = pal if isinstance(pal, list) else PALETTES[pal]
    p = paint(cols[0], alpha)
    p.setDither(True)
    c.drawRect(rect, p)
    for i, rgb in enumerate(cols[1:]):
        x, y = blob_pos(i, t, seed)
        rad = W * (0.62 + 0.12 * (i % 2))
        g = skia.Paint(AntiAlias=True)
        g.setDither(True)
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), rad, [col(rgb, 0.92 * alpha), col(rgb, 0.0)], [0.0, 1.0]))
        c.drawRect(rect, g)


_GRAIN = {}


def draw_grain(c, a=0.05):
    """fine static grain over the gradients (it also hides 8-bit banding)"""
    if "img" not in _GRAIN:
        rng = np.random.default_rng(11)
        n = rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32)
        g = np.clip(128 + n * 40, 0, 255).astype(np.uint8)
        rgba = np.dstack([g, g, g, np.full_like(g, 255)])
        _GRAIN["img"] = skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kOpaque_AlphaType)
    p = skia.Paint(Alphaf=a)
    p.setBlendMode(skia.BlendMode.kOverlay)
    c.drawImageRect(_GRAIN["img"], skia.Rect.MakeWH(W, H), skia.SamplingOptions(skia.FilterMode.kNearest), p)


# ---------------------------------------------------------------- glass
GLASS = {
    # tint, tint alpha, border alpha (top, bottom), shadow alpha, blur
    "clear": (WHITE, 0.16, (0.62, 0.14), 0.16, 46),
    "milk": (WHITE, 0.58, (0.85, 0.35), 0.13, 50),    # light glass over his footage: dark text reads on it
    "deep": ((10, 12, 20), 0.18, (0.30, 0.06), 0.18, 46),
}


def glass(c, x, y, w, h, r, kind="clear", a=1.0, blur=True, tint=None):
    """a frosted glass panel: soft shadow, blurred backdrop, a white tint, a light rim brighter at the top"""
    tint_rgb, tint_a, (b_top, b_bot), sh_a, sigma = GLASS[kind]
    if tint is not None:
        tint_rgb = tint
    rr = rrect(x, y, w, h, r)
    if sh_a > 0 and a > 0:
        s2 = skia.RRect(rr)
        s2.offset(0, h * 0.04 + 14)
        c.drawRRect(s2, paint((0, 0, 0), sh_a * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 46 + h * 0.03)))
    c.save()
    c.clipRRect(rr, skia.ClipOp.kIntersect, True)
    if blur and a > 0.02:
        flt = skia.ImageFilters.Blur(sigma, sigma)
        lp = skia.Paint(Alphaf=clamp(a))
        rec = skia.Canvas.SaveLayerRec(rr.rect(), lp, flt, 0)
        c.saveLayer(rec)
        c.restore()
    fill = skia.Paint(AntiAlias=True)
    fill.setShader(skia.GradientShader.MakeLinear([skia.Point(x, y), skia.Point(x, y + h)],
                                                 [col(tint_rgb, tint_a * a * 1.25), col(tint_rgb, tint_a * a * 0.8)]))
    c.drawRRect(rr, fill)
    c.restore()
    rim = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3.2)
    rim.setShader(skia.GradientShader.MakeLinear([skia.Point(x, y), skia.Point(x + w * 0.3, y + h)],
                                                [col(WHITE, b_top * a), col(WHITE, b_bot * a)]))
    c.drawRRect(rr, rim)
    return rr


def glass_path(c, path, kind="clear", a=1.0, blur=True, rim_w=4.0):
    """glass in the shape of any path (big letters): blurred backdrop, tint, rim"""
    tint_rgb, tint_a, (b_top, b_bot), sh_a, sigma = GLASS[kind]
    b = path.getBounds()
    if sh_a > 0:
        sp = skia.Path(path)
        sp.offset(0, b.height() * 0.025 + 10)
        c.drawPath(sp, paint((0, 0, 0), sh_a * 0.9 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40 + b.height() * 0.02)))
    c.save()
    c.clipPath(path, skia.ClipOp.kIntersect, True)
    if blur and a > 0.02:
        flt = skia.ImageFilters.Blur(sigma, sigma)
        lp = skia.Paint(Alphaf=clamp(a))
        rec = skia.Canvas.SaveLayerRec(b, lp, flt, 0)
        c.saveLayer(rec)
        c.restore()
    fill = skia.Paint(AntiAlias=True)
    fill.setShader(skia.GradientShader.MakeLinear([skia.Point(b.left(), b.top()), skia.Point(b.right(), b.bottom())],
                                                 [col(tint_rgb, tint_a * a * 1.5), col(tint_rgb, tint_a * a * 0.6)]))
    c.drawPath(path, fill)
    c.restore()
    rim = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=rim_w)
    rim.setShader(skia.GradientShader.MakeLinear([skia.Point(b.left(), b.top()), skia.Point(b.right(), b.bottom())],
                                                [col(WHITE, b_top * a), col(WHITE, b_bot * 0.6 * a)]))
    c.drawPath(path, rim)


def gradient_text_paint(x0, y0, x1, y1, c0, c1, a=1.0):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], [col(c0, a), col(c1, a)]))
    return p


# ---------------------------------------------------------------- Lucide icons (ISC), drawn as white strokes
_SVG = {}


def icon(c, name, cx, cy, size, rgb=WHITE, a=1.0, sw=1.6):
    """a Lucide line icon centred at (cx, cy), size = its 24-unit box in px"""
    if a <= 0:
        return
    key = (name, rgb, round(sw, 2))
    if key not in _SVG:
        svg = open(f"{SP}/src/lucide/{name}.svg").read()
        svg = svg.replace("currentColor", "#%02x%02x%02x" % tuple(int(v) for v in rgb)).replace('stroke-width="2"', f'stroke-width="{sw}"')
        data = skia.Data.MakeWithCopy(svg.encode())
        stream = skia.MemoryStream(data)        # keep both alive: the stream doesn't own the data
        dom = skia.SVGDOM.MakeFromStream(stream)
        if dom is None:
            raise RuntimeError(f"svg failed: {name}")
        dom.setContainerSize(skia.Size(24, 24))
        _SVG[key] = (dom, data, stream)
    c.save()
    c.translate(cx - size / 2, cy - size / 2)
    c.scale(size / 24, size / 24)
    if a < 0.999:
        lp = skia.Paint(Alphaf=a)
        c.saveLayer(None, lp)
        _SVG[key][0].render(c)
        c.restore()
    else:
        _SVG[key][0].render(c)
    c.restore()


def icon_tile(c, name, cx, cy, size, kind="clear", a=1.0, accent=None, blur=False, glyph=None):
    """a glass squircle with a line icon; an accent tints the tile from the top-left"""
    r = size * 0.3
    x, y = cx - size / 2, cy - size / 2
    glass(c, x, y, size, size, r, kind, a, blur)
    if accent is not None and a > 0:
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeLinear([skia.Point(x, y), skia.Point(x + size, y + size)], [col(accent, 0.55 * a), col(accent, 0.12 * a)]))
        c.drawRRect(rrect(x, y, size, size, r), g)
    icon(c, name, cx, cy, size * 0.5, glyph or (WHITE if kind != "milk" else INK), a, sw=1.5)
