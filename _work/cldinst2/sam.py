"""sam.py: the sam-styling kit (skills/sam-styling), first built for cldinst1.

Everything is drawn in 1080p units (VW x VH); the 4K canvas is scaled by S, so the sizes measured on the 1080p references apply as
they are. Dark page with streaks, app tiles, dark glyph tiles with a blue label, windows, captions laid out before they appear,
handwriting + arrow, dotted connectors with travelling dots, cursors (plain = the person, coral tag = the machine), toggle, tick,
crumble, blur as both the transition and the out-of-focus state.

A render.py does `from sam import *` and `sam.use(folder)` (fonts/, assets/, src/lucide/ are read from there)."""
import math
import os

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
W, H = 3840, 2160
VW, VH = 1920, 1080
S = W / VW
FPS_STR, FPS = "30000/1001", 30000 / 1001
FR = 1 / 30.0                    # the references' frame, in seconds: "4 frames" = 4 * FR

BG_TOP, BG_BOT = (1, 1, 9), (40, 41, 47)
UI, CHIP, GLASS = (28, 29, 34), (52, 53, 58), (37, 36, 38)
BLUE, BLUE_BTN = (94, 183, 244), (63, 177, 252)
WHITE, BLACK = (255, 255, 255), (0, 0, 0)
RED, CORAL = (236, 78, 70), (217, 119, 87)
SEC = 0.6                        # secondary text alpha

_TF, _FONTS, _IMGS, _SVG = {}, {}, {}, {}
SAMPLE = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def use(folder):
    global SP
    SP = folder
    _TF.clear(), _FONTS.clear(), _IMGS.clear(), _SVG.clear()


# ---------------------------------------------------------------- maths
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, k):
    return a + (b - a) * k


def mix(a, b, k):
    return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))


def ease_out(x):                 # fast start, long settle
    x = clamp(x)
    return 1 - (1 - x) ** 4


def ease_in(x):
    x = clamp(x)
    return x * x * x


def ease_io(x):
    x = clamp(x)
    return 0.5 - 0.5 * math.cos(math.pi * x)


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def prog(t, t0, dur):
    return clamp((t - t0) / dur) if dur > 0 else float(t >= t0)


def ease_soft(x):                # a gentler ease-out: no snap at the start
    x = clamp(x)
    return 1 - (1 - x) ** 3


def pop(t, t0, dur=0.5):
    """0..1 for a tile or card arriving. v2: half a second starting 0.1 s before t0, a soft ease-out and no overshoot.
    v1's 7 frames read as "fast, not smooth" to the user."""
    return ease_soft(prog(t, t0 - 0.1, dur))


def move(t, t0, dur=0.5):
    return ease_io(prog(t, t0, dur))


# ---------------------------------------------------------------- paint
def col(rgb, a=1.0):
    return skia.Color(int(round(rgb[0])), int(round(rgb[1])), int(round(rgb[2])), int(round(255 * clamp(a))))


def paint(rgb, a=1.0, **kw):
    return skia.Paint(AntiAlias=True, Color=col(rgb, a), **kw)


def stroke(rgb, w, a=1.0, **kw):
    return skia.Paint(AntiAlias=True, Color=col(rgb, a), Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                      StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join, **kw)


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


def grey_dim(grey=0.0, dim=0.0):
    s, b = 1 - grey, 1 - dim
    lr, lg, lb = 0.2126, 0.7152, 0.0722
    return skia.ColorFilters.Matrix([
        (lr * (1 - s) + s) * b, lg * (1 - s) * b, lb * (1 - s) * b, 0, 0,
        lr * (1 - s) * b, (lg * (1 - s) + s) * b, lb * (1 - s) * b, 0, 0,
        lr * (1 - s) * b, lg * (1 - s) * b, (lb * (1 - s) + s) * b, 0, 0,
        0, 0, 0, 1, 0])


class FX:
    """with FX(c, k, cx, cy): ... draws the block arriving: alpha k, scale s0 -> 1 about (cx, cy), blur fading, an optional rise.
    Also the out-of-focus state: FX(c, 1, blur_abs=10, dim=0.5)."""

    def __init__(self, c, k=1.0, cx=VW / 2, cy=VH / 2, s0=0.9, blur=6.0, rise=0.0, a=None, grey=0.0, dim=0.0, s=None,
                 blur_abs=0.0, bounds=None, dx=0.0, dy=0.0):
        self.c, self.k, self.cx, self.cy, self.s0, self.blur, self.rise = c, clamp(k), cx, cy, s0, blur, rise
        self.a, self.grey, self.dim, self.s, self.blur_abs, self.bounds, self.dx, self.dy = a, grey, dim, s, blur_abs, bounds, dx, dy

    def __enter__(self):
        c, k = self.c, self.k
        c.save()
        sc = self.s if self.s is not None else lerp(self.s0, 1.0, k)
        if self.rise or self.dx or self.dy:
            c.translate(self.dx, self.dy + self.rise * (1 - k))
        if abs(sc - 1) > 1e-4:
            c.translate(self.cx, self.cy)
            c.scale(sc, sc)
            c.translate(-self.cx, -self.cy)
        a = k if self.a is None else clamp(self.a)
        b = self.blur * (1 - k) + self.blur_abs
        self.layer = a < 0.999 or b > 0.05 or self.grey > 0.001 or self.dim > 0.001
        if self.layer:
            p = skia.Paint(Alphaf=a)
            if b > 0.05:
                p.setImageFilter(skia.ImageFilters.Blur(b, b))
            if self.grey > 0.001 or self.dim > 0.001:
                p.setColorFilter(grey_dim(self.grey, self.dim))
            c.saveLayer(self.bounds, p)
        return self

    def __exit__(self, *a):
        if self.layer:
            self.c.restore()
        self.c.restore()


def soft_shadow(c, x, y, w, h, r, a=0.4, sigma=18, dy=10):
    if a <= 0:
        return
    c.drawRRect(rrect(x, y + dy, w, h, r), paint(BLACK, a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sigma)))


# ---------------------------------------------------------------- type: Urbanist (thin running text, 600-700 emphasis), Caveat (notes)
FAMS = {"sans": "Urbanist-VF.ttf", "hand": "Caveat[wght].ttf"}


def _tag(s):
    return (ord(s[0]) << 24) | (ord(s[1]) << 16) | (ord(s[2]) << 8) | ord(s[3])


def typeface(fam, wght):
    key = (fam, wght)
    if key not in _TF:
        base = skia.Typeface.MakeFromFile(f"{SP}/fonts/{FAMS[fam]}")
        C = skia.FontArguments.VariationPosition.Coordinate
        coords = skia.FontArguments.VariationPosition.Coordinates([C(_tag("wght"), float(wght))])
        fa = skia.FontArguments()
        fa.setVariationDesignPosition(skia.FontArguments.VariationPosition(coords))
        _TF[key] = base.makeClone(fa)
    return _TF[key]


def font(size, wght=300, fam="sans"):
    key = (round(size, 2), wght, fam)
    if key not in _FONTS:
        f = skia.Font(typeface(fam, wght), size)
        f.setSubpixel(True)
        f.setHinting(skia.FontHinting.kNone)
        f.setLinearMetrics(True)
        f.setEdging(skia.Font.Edging.kAntiAlias)
        _FONTS[key] = f
    return _FONTS[key]


def _fix(s, fam):
    return s.replace("ʻ", "‘").replace("ʼ", "’") if fam == "hand" else s      # Caveat has no U+02BB


def text_w(s, size, wght=300, fam="sans"):
    return font(size, wght, fam).measureText(_fix(s, fam))


def text(c, s, x, base, size, rgb=WHITE, a=1.0, wght=300, fam="sans", blur=0.0):
    if not s or a <= 0.003:
        return
    p = paint(rgb, a)
    if blur > 0.05:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    c.drawString(_fix(s, fam), x, base, font(size, wght, fam), p)


def ctext(c, s, cx, base, size, rgb=WHITE, a=1.0, wght=300, fam="sans", blur=0.0):
    text(c, s, cx - text_w(s, size, wght, fam) / 2, base, size, rgb, a, wght, fam, blur)


def rtext(c, s, xr, base, size, rgb=WHITE, a=1.0, wght=300, fam="sans"):
    text(c, s, xr - text_w(s, size, wght, fam), base, size, rgb, a, wght, fam)


def typed(s, t, t0, t1):
    """the part of s typed by time t (at the pace of the voice)"""
    if t <= t0:
        return ""
    return s[:max(1, int(math.ceil(len(s) * clamp((t - t0) / max(0.01, t1 - t0)))))]


# ---------------------------------------------------------------- images and icons
def image(name):
    if name not in _IMGS:
        arr = np.asarray(Image.open(f"{SP}/assets/{name}.png").convert("RGBA"))
        _IMGS[name] = skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return _IMGS[name]


def draw_image(c, name, x, y, w, h=None, a=1.0, r=0.0, grey=0.0, src=None):
    if a <= 0.003:
        return
    im = image(name) if isinstance(name, str) else name
    h = w * im.height() / im.width() if h is None else h
    p = skia.Paint(AntiAlias=True, Alphaf=clamp(a))
    if grey > 0.001:
        p.setColorFilter(grey_dim(grey, 0.25 * grey))
    c.save()
    if r > 0:
        c.clipRRect(rrect(x, y, w, h, r), True)
    c.drawImageRect(im, src or skia.Rect.MakeWH(im.width(), im.height()), skia.Rect.MakeXYWH(x, y, w, h), SAMPLE, p)
    c.restore()


def icon(c, name, cx, cy, size, rgb=WHITE, a=1.0, sw=1.7):
    """a Lucide line icon centred at (cx, cy); size = its 24-unit box"""
    if a <= 0.003:
        return
    key = (name, tuple(int(v) for v in rgb), round(sw, 2))
    if key not in _SVG:
        svg = open(f"{SP}/src/lucide/{name}.svg").read()
        svg = svg.replace("currentColor", "#%02x%02x%02x" % key[1]).replace('stroke-width="2"', f'stroke-width="{sw}"')
        data = skia.Data.MakeWithCopy(svg.encode())
        stream = skia.MemoryStream(data)
        dom = skia.SVGDOM.MakeFromStream(stream)
        if dom is None:
            raise RuntimeError(f"svg failed: {name}")
        dom.setContainerSize(skia.Size(24, 24))
        _SVG[key] = (dom, data, stream)
    c.save()
    c.translate(cx - size / 2, cy - size / 2)
    c.scale(size / 24, size / 24)
    if a < 0.999:
        c.saveLayer(skia.Rect.MakeWH(24, 24), skia.Paint(Alphaf=a))
        _SVG[key][0].render(c)
        c.restore()
    else:
        _SVG[key][0].render(c)
    c.restore()


# ---------------------------------------------------------------- the dark page: near-black, lighter at the bottom, still streaks
_PAGE = []


def page_image():
    if not _PAGE:
        surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))
        c = surf.getCanvas()
        c.scale(S, S)
        g = skia.Paint()
        g.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, VH)],
                                                   [col(BG_TOP), col(BG_TOP), col(mix(BG_TOP, BG_BOT, 0.45)), col(BG_BOT)], [0, 0.42, 0.8, 1.0]))
        c.drawRect(skia.Rect.MakeWH(VW, VH), g)
        rng = np.random.default_rng(11)
        x = 24.0
        while x < VW:
            top = rng.uniform(470, 640)
            a = rng.uniform(0.05, 0.1)
            wd = rng.choice([1.2, 1.6, 2.2])
            for width, k in ((wd * 5, 0.22), (wd, 1.0)):
                p = skia.Paint(AntiAlias=True)
                p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, VH), skia.Point(0, top)], [col(WHITE, a * k), col(WHITE, 0)]))
                c.drawRect(skia.Rect.MakeXYWH(x - width / 2, top, width, VH - top), p)
            x += rng.uniform(50, 90)
        _PAGE.append(surf.makeImageSnapshot())
    return _PAGE[0]


def draw_page(c, a=1.0):
    """call with the canvas in device (4K) space"""
    if a > 0.003:
        if a >= 0.999:
            c.drawImage(page_image(), 0, 0)
        else:
            c.drawImage(page_image(), 0, 0, skia.SamplingOptions(), skia.Paint(Alphaf=clamp(a)))


# ---------------------------------------------------------------- components
def tile(c, name, cx, cy, size, a=1.0, label=None, label_rgb=WHITE, lit=0.0, grey=0.0, la=None, lsize=None, lw=400):
    """an app tile (a prepared squircle image) with its name under it; lit = the blue outline of the active item"""
    if a <= 0.003:
        return
    x, y = cx - size / 2, cy - size / 2
    soft_shadow(c, x, y, size, size, size * 0.225, 0.42 * a, size * 0.11, size * 0.06)
    draw_image(c, name, x, y, size, size, a, grey=grey)
    if lit > 0.003:
        o = size * 0.055
        c.drawRRect(rrect(x - o, y - o, size + 2 * o, size + 2 * o, size * 0.225 + o), stroke(BLUE, max(2.5, size * 0.018), lit * a))
    if label:
        ls = lsize or max(20, size * 0.15)
        ctext(c, label, cx, cy + size / 2 + ls * 1.45, ls, mix(label_rgb, (150, 150, 155), grey), (a if la is None else la), lw)


def dark_tile(c, glyph, cx, cy, size, a=1.0, label=None, label_rgb=BLUE, lit=0.0, dashed=0.0, la=None, lsize=None, fill=1.0):
    """the dark tile with a white glyph and a blue name: a skill, a model, "the AI", a bot. dashed = not built yet"""
    if a <= 0.003:
        return
    x, y, r = cx - size / 2, cy - size / 2, size * 0.225
    if fill > 0.003:
        soft_shadow(c, x, y, size, size, r, 0.45 * a * fill, size * 0.11, size * 0.06)
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y), skia.Point(0, y + size)], [col((48, 49, 56), a * fill), col((24, 25, 30), a * fill)]))
        c.drawRRect(rrect(x, y, size, size, r), g)
        e = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.5)
        e.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y), skia.Point(0, y + size)], [col(WHITE, 0.32 * a * fill), col(WHITE, 0.06 * a * fill)]))
        c.drawRRect(rrect(x + 0.75, y + 0.75, size - 1.5, size - 1.5, r), e)
    if dashed > 0.003:
        c.drawRRect(rrect(x, y, size, size, r), stroke(WHITE, 2.2, 0.45 * a * dashed, PathEffect=skia.DashPathEffect.Make([9, 9], 0)))
    if glyph:
        icon(c, glyph, cx, cy, size * 0.5, WHITE, a * lerp(0.35, 1.0, fill), 1.5)
    if lit > 0.003:
        o = size * 0.055
        c.drawRRect(rrect(x - o, y - o, size + 2 * o, size + 2 * o, r + o), stroke(BLUE, max(2.5, size * 0.018), lit * a))
    if label:
        ls = lsize or max(20, size * 0.15)
        ctext(c, label, cx, cy + size / 2 + ls * 1.45, ls, label_rgb, (a if la is None else la), 600)


def window(c, x, y, w, h, r=26, a=1.0, fill=UI, shadow=True):
    """a rebuilt UI surface: dark fill, hairline that is lighter on its top edge"""
    if a <= 0.003:
        return
    if shadow:
        soft_shadow(c, x, y, w, h, r, 0.5 * a, 30, 18)
    c.drawRRect(rrect(x, y, w, h, r), paint(fill, a))
    e = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.4)
    e.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y), skia.Point(0, y + h)], [col(WHITE, 0.26 * a), col(WHITE, 0.07 * a)]))
    c.drawRRect(rrect(x + 0.7, y + 0.7, w - 1.4, h - 1.4, r), e)


def card_frame(c, x, y, w, h, r=20, pad=8, a=1.0):
    """the translucent frame a picture card sits in (lighter on its top edge); draw the picture at (x, y, w, h) after it"""
    if a <= 0.003:
        return
    X, Y, Wd, Hd, R = x - pad, y - pad, w + 2 * pad, h + 2 * pad, r + pad
    soft_shadow(c, X, Y, Wd, Hd, R, 0.5 * a, 28, 16)
    c.drawRRect(rrect(X, Y, Wd, Hd, R), paint(WHITE, 0.1 * a))
    e = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.4)
    e.setShader(skia.GradientShader.MakeLinear([skia.Point(0, Y), skia.Point(0, Y + Hd)], [col(WHITE, 0.45 * a), col(WHITE, 0.08 * a)]))
    c.drawRRect(rrect(X + 0.7, Y + 0.7, Wd - 1.4, Hd - 1.4, R), e)


def pill(c, cx, cy, s, size=24, fg=WHITE, bg=CHIP, a=1.0, wght=500, pad=22, h=None, border=None, icon_name=None, icon_rgb=None):
    if a <= 0.003:
        return 0
    tw_ = text_w(s, size, wght)
    iw = size * 1.35 if icon_name else 0
    h = h or size * 2.0
    w = tw_ + iw + 2 * pad
    x = cx - w / 2
    c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), paint(bg, a))
    if border:
        c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), stroke(border, 1.5, a))
    if icon_name:
        icon(c, icon_name, x + pad + size * 0.5, cy, size * 1.05, icon_rgb or fg, a)
    text(c, s, x + pad + iw, cy + size * 0.35, size, fg, a, wght)
    return w


def tick_path(cx, cy, r):
    p = skia.Path()
    p.moveTo(cx - r * 0.5, cy + r * 0.02)
    p.lineTo(cx - r * 0.12, cy + r * 0.4)
    p.lineTo(cx + r * 0.55, cy - r * 0.38)
    return p


def draw_on(c, path, pnt, k):
    """the path drawn from its start to fraction k"""
    if k <= 0.001:
        return
    if k >= 0.999:
        c.drawPath(path, pnt)
        return
    pm = skia.PathMeasure(path, False)
    seg = skia.Path()
    pm.getSegment(0, pm.getLength() * k, seg, True)
    c.drawPath(seg, pnt)


def checkbox(c, cx, cy, r, k, rgb=BLUE, a=1.0):
    """an empty ring that fills and gets its tick as k goes 0 -> 1"""
    c.drawCircle(cx, cy, r, stroke(WHITE, 2.0, 0.32 * a * (1 - k)))
    if k > 0.001:
        c.drawCircle(cx, cy, r * lerp(0.6, 1.0, ease_out(k)), paint(rgb, a * clamp(k * 2)))
        draw_on(c, tick_path(cx, cy, r), stroke((10, 14, 22), r * 0.24, a), clamp((k - 0.25) / 0.75))


def toggle(c, x, y, w, h, k, a=1.0):
    c.drawRRect(rrect(x, y, w, h, h / 2), paint(mix((74, 75, 82), BLUE_BTN, k), a))
    kr = h / 2 - h * 0.12
    c.drawCircle(lerp(x + h / 2, x + w - h / 2, k), y + h / 2, kr, paint(WHITE, a))


CUR = skia.Path()
for _i, (_x, _y) in enumerate([(0, 0), (0, 17.4), (4.0, 13.7), (6.9, 20.3), (9.4, 19.2), (6.6, 12.8), (11.6, 12.8)]):
    (CUR.moveTo if _i == 0 else CUR.lineTo)(_x, _y)
CUR.close()


def cursor(c, x, y, s=2.2, a=1.0, press=0.0, tag=None, grey=0.0):
    """the pointer, tip at (x, y). Plain white = the person; with a coral name tag = the machine. press 0..1 dips it"""
    if a <= 0.003:
        return
    c.save()
    c.translate(x, y)
    k = s * (1 - 0.14 * press)
    c.scale(k, k)
    c.drawPath(CUR, paint(BLACK, 0.35 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 1.6)))
    c.drawPath(CUR, paint(mix(WHITE, (120, 120, 126), grey) if tag is None else CORAL, a))
    c.drawPath(CUR, stroke((20, 20, 24) if tag is None else WHITE, 1.1, a))
    c.restore()
    if tag:
        size = 9.5 * s
        w = text_w(tag, size, 600) + size * 1.2
        c.drawRRect(rrect(x + 9 * s, y + 17 * s, w, size * 1.75, size * 0.55), paint(CORAL, a))
        text(c, tag, x + 9 * s + size * 0.6, y + 17 * s + size * 1.25, size, WHITE, a, 600)


def click_ring(c, x, y, t, t0, rgb=WHITE):
    k = prog(t, t0, 0.3)
    if 0 < k < 1:
        c.drawCircle(x, y, lerp(6, 34, ease_out(k)), stroke(rgb, 2.5, 0.7 * (1 - k)))


def press_k(t, t0):
    """0..1..0 around a click at t0"""
    return clamp(1 - abs(t - t0) / 0.09)


def line_path(*pts):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    return p


def curve_path(p0, p1, bend=0.5, vertical=False):
    """an S-curve from p0 to p1 that leaves and arrives horizontally (or vertically)"""
    p = skia.Path()
    p.moveTo(*p0)
    if vertical:
        my = lerp(p0[1], p1[1], bend)
        p.cubicTo(p0[0], my, p1[0], my, p1[0], p1[1])
    else:
        mx = lerp(p0[0], p1[0], bend)
        p.cubicTo(mx, p0[1], mx, p1[1], p1[0], p1[1])
    return p


def dotted(c, path, k, t, rgb=WHITE, a=0.55, flow=0.0, n=3, speed=0.55, w=3.2, gap=11.0, dot_rgb=None):
    """a dotted connector drawn to fraction k; flow 0..1 adds dots travelling along it ("feeds", "connects")"""
    if k <= 0.001 or a <= 0.003:
        return
    pm = skia.PathMeasure(path, False)
    L = pm.getLength()
    seg = skia.Path()
    pm.getSegment(0, L * clamp(k), seg, True)
    c.drawPath(seg, stroke(rgb, w, a, PathEffect=skia.DashPathEffect.Make([0.01, gap], 0)))
    if flow > 0.003:
        for i in range(n):
            d = ((t * speed + i / n) % 1.0) * L
            if d > L * k:
                continue
            pos, _ = pm.getPosTan(d)
            edge = clamp(min(d, L - d) / 26)
            c.drawCircle(pos.x(), pos.y(), w * 1.55, paint(dot_rgb or BLUE, flow * edge))


def arrow(c, p0, p1, bend, k, rgb=WHITE, a=1.0, w=3.0, head=14.0):
    """a hand-drawn curved arrow from p0 to p1, drawn on as k goes 0 -> 1"""
    if k <= 0.001:
        return
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    q = (mx - dy * bend, my + dx * bend)
    p = skia.Path()
    p.moveTo(*p0)
    p.quadTo(q[0], q[1], p1[0], p1[1])
    draw_on(c, p, stroke(rgb, w, a), clamp(k / 0.8))
    hk = clamp((k - 0.7) / 0.3)
    if hk > 0:
        ang = math.atan2(p1[1] - q[1], p1[0] - q[0])
        for sgn in (-1, 1):
            a2 = ang + math.pi + sgn * 0.5
            c.drawLine(p1[0], p1[1], p1[0] + math.cos(a2) * head * hk, p1[1] + math.sin(a2) * head * hk, stroke(rgb, w, a))


def hand(c, s, x, base, size, k, rgb=WHITE, a=1.0, wght=500):
    """a handwritten note that writes on left to right as k goes 0 -> 1"""
    if k <= 0.001:
        return
    w = text_w(s, size, wght, "hand")
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x - 6, base - size * 1.1, (w + 12) * clamp(k), size * 1.6))
    text(c, s, x, base, size, rgb, a, wght, "hand")
    c.restore()


_RNG = np.random.default_rng(5)
_SHARDS = [(_RNG.uniform(-1, 1), _RNG.uniform(0, 1), _RNG.uniform(-1, 1)) for _ in range(64)]


def crumble(c, name, cx, cy, size, tt, n=5, a=1.0):
    """a tile that has gone grey falling apart; tt = seconds since it started (about 15 frames in all)"""
    im = image(name)
    cell = size / n
    x0, y0 = cx - size / 2, cy - size / 2
    p = skia.Paint(AntiAlias=True)
    p.setColorFilter(grey_dim(1.0, 0.3))
    for j in range(n):
        for i in range(n):
            rx, rd, rr = _SHARDS[(j * n + i) % 64]
            d = tt - (0.02 * (n - 1 - j) + 0.07 * rd)
            if d <= 0:
                dx = dy = rot = 0.0
                al = 1.0
            else:
                dx = (i - (n - 1) / 2) * 34 * d + rx * 60 * d
                dy = 1500 * d * d - 60 * d
                rot = rr * 220 * d
                al = 1 - prog(d, 0.14, 0.3)
            if al <= 0:
                continue
            p.setAlphaf(al * a)
            c.save()
            c.translate(x0 + (i + 0.5) * cell + dx, y0 + (j + 0.5) * cell + dy)
            c.rotate(rot)
            c.translate(-(i + 0.5) * cell, -(j + 0.5) * cell)
            c.clipRect(skia.Rect.MakeXYWH(i * cell, j * cell, cell, cell), True)
            c.drawImageRect(im, skia.Rect.MakeWH(im.width(), im.height()), skia.Rect.MakeWH(size, size), SAMPLE, p)
            c.restore()


def num_chip(c, cx, cy, n, lit, a=1.0, size=58):
    """a step number: dim until its word, then the blue outline"""
    if a <= 0.003:
        return
    x, y = cx - size / 2, cy - size / 2
    c.drawRRect(rrect(x, y, size, size, size * 0.28), paint(mix((30, 31, 36), (22, 40, 58), lit), a))
    c.drawRRect(rrect(x, y, size, size, size * 0.28), stroke(mix((90, 91, 98), BLUE, lit), 1.8, a * lerp(0.6, 1.0, lit)))
    ctext(c, str(n), cx, cy + size * 0.2, size * 0.54, mix((150, 151, 158), WHITE, lit), a, 600)


def skel(c, x, y, w, h=10, a=1.0, rgb=WHITE, k=0.16):
    """a placeholder bar: a rebuilt UI shows only the control that matters"""
    c.drawRRect(rrect(x, y, w, h, h / 2), paint(rgb, k * a))


# ---------------------------------------------------------------- captions on the face
class Caption:
    """One or two centred lines whose words sit in fixed places and appear on their spoken times.
    words: [(text, time, emphasised)]; "\n" as a text starts the second line."""

    def __init__(self, words, t_out, size=54, cy=0.855 * VH, lead=1.22):
        self.t_out, self.size = t_out, size
        self.t_in = min(w[1] for w in words if w[0] != "\n")
        lines, cur = [], []
        for w in words:
            if w[0] == "\n":
                lines.append(cur)
                cur = []
            else:
                cur.append(w)
        lines.append(cur)
        sp = size * 0.27
        self.items = []
        y0 = cy - (len(lines) - 1) * size * lead / 2 + size * 0.34
        for li, ln in enumerate(lines):
            ws = [text_w(s, size, 700 if e else 300) for s, _, e in ln]
            x = VW / 2 - (sum(ws) + sp * (len(ln) - 1)) / 2
            for (s, tw_, e), wd in zip(ln, ws):
                self.items.append((s, tw_, e, x, y0 + li * size * lead))
                x += wd + sp

    def alpha(self, t):
        return smooth((t - self.t_in + 0.4) / 0.4) * (1 - smooth(prog(t, self.t_out, 12 * FR)))

    def draw(self, c, t):
        ko = smooth(prog(t, self.t_out, 12 * FR))
        if ko >= 1:
            return
        for s, t0, e, x, base in self.items:
            k = smooth(prog(t, t0 - 3 * FR, 7 * FR))
            if k <= 0:
                continue
            a = k * (1 - ko)
            bl = (1 - k) * 5 + ko * 9
            text(c, s, x, base + 1.5, self.size, BLACK, 0.5 * a, 700 if e else 300, blur=4 + bl)
            text(c, s, x, base, self.size, BLUE if e else WHITE, a, 700 if e else 300, blur=bl)


def lower_dim(c, a):
    """the lower part of the picture darkens a little while a caption is up"""
    if a <= 0.003:
        return
    p = skia.Paint()
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, VH * 0.52), skia.Point(0, VH)], [col(BLACK, 0), col(BLACK, 0.62 * a)]))
    c.drawRect(skia.Rect.MakeXYWH(0, VH * 0.52, VW, VH * 0.48), p)
