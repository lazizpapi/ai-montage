"""90sec drawing kit: one sheet of paper, ink lines that draw themselves, marker fills, handwriting.

Everything is drawn in world pixels (his photo is 3840x2160 at the origin) and seen through a camera.
Lines wobble like a real pen and "boil" (re-jitter at 10 fps) so held drawings stay alive.
"""
import math
import os

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
W, H = 3840, 2160
FPS = 30000 / 1001

# ---------------------------------------------------------------- palette
PAPER = (243, 238, 228)
INK = (33, 30, 28)
PENCIL = (150, 143, 133)
WHITE = (255, 253, 248)
C_R = (236, 104, 74)     # Rol          coral
C_K = (232, 176, 58)     # Kontekst     mustard
C_I = (38, 152, 138)     # Instruksiya  teal
C_F = (52, 96, 176)      # Format       cobalt
RED = (214, 46, 40)      # the teacher's red pen
LETTER = {"R": C_R, "K": C_K, "I": C_I, "F": C_F}

BOIL_FPS = 10.0


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lerp(a, b, k):
    return a + (b - a) * k


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease_out(x):
    return 1 - (1 - clamp(x)) ** 3


def ease_in(x):
    return clamp(x) ** 3


def ease_in_out(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_out_back(x, back=1.7):
    x = clamp(x)
    return 1 + (back + 1) * (x - 1) ** 3 + back * (x - 1) ** 2


def col(rgb, a=1.0):
    return skia.ColorSetARGB(int(255 * clamp(a)), *rgb)


def paint(rgb, a=1.0, **kw):
    return skia.Paint(Color=col(rgb, a), AntiAlias=True, **kw)


def boil_frame(t):
    return int(math.floor(t * BOIL_FPS))


# ---------------------------------------------------------------- geometry helpers
def bez(p0, p1, p2, p3, n=40):
    u = np.linspace(0, 1, n)[:, None]
    p0, p1, p2, p3 = (np.asarray(p, float) for p in (p0, p1, p2, p3))
    return (1 - u) ** 3 * p0 + 3 * (1 - u) ** 2 * u * p1 + 3 * (1 - u) * u ** 2 * p2 + u ** 3 * p3


def quad(p0, p1, p2, n=30):
    u = np.linspace(0, 1, n)[:, None]
    p0, p1, p2 = (np.asarray(p, float) for p in (p0, p1, p2))
    return (1 - u) ** 2 * p0 + 2 * (1 - u) * u * p1 + u ** 2 * p2


def seg(p0, p1, n=12):
    u = np.linspace(0, 1, n)[:, None]
    return (1 - u) * np.asarray(p0, float) + u * np.asarray(p1, float)


def chain(*parts):
    out = [np.asarray(parts[0], float)]
    for p in parts[1:]:
        out.append(np.asarray(p, float)[1:])
    return np.concatenate(out)


def ellipse(cx, cy, rx, ry, a0=-100.0, sweep=372.0, n=90, rot=0.0):
    """an open hand-drawn ellipse: starts at a0 (deg), runs a bit past a full turn so the ends overlap"""
    a = np.radians(np.linspace(a0, a0 + sweep, n))
    x, y = rx * np.cos(a), ry * np.sin(a)
    # the hand drifts: the end of the loop lands slightly inside the start
    drift = np.linspace(0, 1, n)
    x *= 1 - 0.035 * drift
    y *= 1 - 0.035 * drift
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return np.stack([cx + x * c - y * s, cy + x * s + y * c], 1)


def rrect_pts(x, y, w, h, r, overlap=0.04):
    """a rounded rectangle as one pen stroke, clockwise from the top-left, overlapping its start a little"""
    r = min(r, w / 2, h / 2)
    p = skia.Path()
    p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r))
    pts = path_points(p, 8.0)[0]
    k = max(2, int(len(pts) * overlap))
    return np.concatenate([pts, pts[1:k]])


def path_points(path, step=6.0):
    """sample every contour of a skia path into point arrays"""
    out = []
    pm = skia.PathMeasure(path, False)
    while True:
        L = pm.getLength()
        if L > 0:
            n = max(2, int(L / step) + 1)
            pts = []
            for i in range(n):
                pos, _ = pm.getPosTan(L * i / (n - 1))
                pts.append((pos.x(), pos.y()))
            out.append(np.array(pts))
        if not pm.nextContour():
            break
    return out


def poly_path(pts, close=True):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(float(q[0]), float(q[1]))
    if close:
        p.close()
    return p


# ---------------------------------------------------------------- the pen
def _rng(seed):
    return np.random.default_rng(abs(int(seed)) % (2 ** 32))


def resample(pts, step):
    pts = np.asarray(pts, float)
    d = np.sqrt(((pts[1:] - pts[:-1]) ** 2).sum(1))
    s = np.concatenate([[0.0], np.cumsum(d)])
    L = float(s[-1])
    n = max(2, int(L / step) + 1)
    ss = np.linspace(0, L, n)
    return np.stack([np.interp(ss, s, pts[:, 0]), np.interp(ss, s, pts[:, 1])], 1), ss, L


def normals(pts):
    t = np.gradient(pts, axis=0)
    t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-9
    return t, np.stack([-t[:, 1], t[:, 0]], 1)


def wobble(pts, seed, amp, step=5.0):
    """resample + push the line sideways by two slow sine waves (a hand is never straight)"""
    p, ss, L = resample(pts, step)
    if amp > 0 and L > 0:
        r = _rng(seed)
        t, n = normals(p)
        l1, l2 = r.uniform(420, 900), r.uniform(140, 280)
        f1, f2 = r.uniform(0, 2 * math.pi, 2)
        d = amp * (0.65 * np.sin(2 * math.pi * ss / l1 + f1) + 0.35 * np.sin(2 * math.pi * ss / l2 + f2))
        p = p + n * d[:, None]
    return p, ss, L


def ink_stroke(pts, width, k=1.0, seed=0, amp=None, taper=True, step=5.0):
    """a pen line as a filled polygon: wobbled, pressure-shaped, drawn on up to fraction k"""
    if k <= 0:
        return None
    amp = width * 0.32 if amp is None else amp
    p, ss, L = wobble(pts, seed, amp, step)
    if L < 1:
        return None
    r = _rng(seed + 7)
    u = ss / L
    tin = min(0.3, 2.2 * width / L) if taper else 1e-3
    tout = min(0.3, 2.8 * width / L) if taper else 1e-3
    press = np.minimum(1, (u / tin) ** 0.55) * np.minimum(1, ((1 - u) / tout) ** 0.6)
    press = 0.42 + 0.58 * press
    press *= 1 + 0.10 * np.sin(2 * math.pi * ss / r.uniform(260, 520) + r.uniform(0, 6.3))
    w = width * press
    if k < 1:
        m = ss <= L * k
        m[0] = True
        p, w = p[m], w[m]
        if len(p) < 2:
            return None
    t, n = normals(p)
    left = p + n * (w / 2)[:, None]
    right = p - n * (w / 2)[:, None]
    th = np.linspace(0, math.pi, 9)[1:-1, None]
    cap_e = p[-1] + (w[-1] / 2) * (n[-1] * np.cos(th) + t[-1] * np.sin(th))
    cap_s = p[0] + (w[0] / 2) * (-n[0] * np.cos(th) - t[0] * np.sin(th))
    return poly_path(np.concatenate([left, cap_e, right[::-1], cap_s]))


def draw_ink(c, pts, width, k=1.0, seed=0, rgb=INK, a=1.0, amp=None, taper=True, t=0.0, boil=True):
    """draw one pen line; with boil the wobble re-seeds 10 times a second"""
    sd = seed + (boil_frame(t) % 3) * 9173 if boil else seed
    path = ink_stroke(pts, width, k, sd, amp, taper)
    if path is not None:
        c.drawPath(path, paint(rgb, a))


def marker_fill(c, pts, rgb, k=1.0, off=(10, 8), a=0.94, seed=0, angle=-28.0, t=0.0):
    """flat marker colour under the outline, slightly off-register, with faint stroke streaks; wipes in over k"""
    if k <= 0:
        return
    sd = seed + (boil_frame(t) % 3) * 31
    p, _, _ = wobble(pts, sd, 3.0, 8.0)
    path = poly_path(p + np.asarray(off, float))
    b = path.getBounds()
    c.save()
    c.clipPath(path, skia.ClipOp.kIntersect, True)
    if k < 1:
        # a diagonal wipe like one swipe of a marker
        c.rotate(angle, b.centerX(), b.centerY())
        span = math.hypot(b.width(), b.height())
        x0 = b.centerX() - span / 2
        c.clipRect(skia.Rect.MakeLTRB(x0, b.centerY() - span, x0 + span * k, b.centerY() + span))
        c.rotate(-angle, b.centerX(), b.centerY())
    pm = paint(rgb, a)
    pm.setBlendMode(skia.BlendMode.kMultiply)
    c.drawRect(b.makeOutset(40, 40), pm)
    # streaks: overlapping passes of the marker
    r = _rng(seed + 3)
    c.rotate(angle, b.centerX(), b.centerY())
    span = math.hypot(b.width(), b.height())
    gap = r.uniform(70, 110)
    y = b.centerY() - span / 2
    sp = paint(tuple(int(v * 0.86) for v in rgb), 0.10)
    sp.setBlendMode(skia.BlendMode.kMultiply)
    while y < b.centerY() + span / 2:
        hgt = gap * r.uniform(0.25, 0.5)
        c.drawRect(skia.Rect.MakeXYWH(b.centerX() - span, y, span * 2, hgt), sp)
        y += gap * r.uniform(0.8, 1.2)
    c.restore()


def highlight(c, x, y, w, h, rgb, k=1.0, a=0.55, seed=0, t=0.0):
    """a highlighter swipe behind text (a slightly crooked band that grows left to right)"""
    if k <= 0:
        return
    r = _rng(seed)
    ww = w * clamp(k)
    tilt = r.uniform(-0.012, 0.012) * w
    pts = np.array([(x - 14, y + 6 + tilt), (x + ww + 10, y - tilt), (x + ww + 16, y + h - 6 - tilt), (x - 10, y + h + tilt)])
    p = poly_path(pts)
    pm = paint(rgb, a)
    pm.setBlendMode(skia.BlendMode.kMultiply)
    c.drawPath(p, pm)


# ---------------------------------------------------------------- shapes drawn with the pen
def scribble_cross(cx, cy, w, h, seed=0):
    """the teacher's ✗: two quick hooked strokes"""
    r = _rng(seed)
    a = chain(quad((cx - w / 2, cy - h / 2), (cx + r.uniform(-30, 30), cy), (cx + w / 2, cy + h / 2), 24))
    b = chain(quad((cx + w / 2, cy - h / 2 + 10), (cx + r.uniform(-30, 30), cy + 10), (cx - w / 2 + 10, cy + h / 2), 24))
    return a, b


def check_pts(cx, cy, s):
    return chain(quad((cx - 0.5 * s, cy), (cx - 0.25 * s, cy + 0.2 * s), (cx - 0.12 * s, cy + 0.42 * s), 12),
                 quad((cx - 0.12 * s, cy + 0.42 * s), (cx + 0.15 * s, cy - 0.1 * s), (cx + 0.6 * s, cy - 0.5 * s), 18))


def cloud_pts(cx, cy, w, h, bumps=11, seed=0, n=420):
    """a thought cloud outline: bumpy ellipse, the bumps uneven like a hand would make them"""
    r = _rng(seed)
    a = np.linspace(0, 2 * math.pi, n)
    sizes = r.uniform(0.75, 1.25, bumps)
    sizes /= sizes.sum()
    edges = np.concatenate([[0], np.cumsum(sizes)]) * 2 * math.pi
    pts = []
    for i in range(bumps):
        aa = np.linspace(edges[i], edges[i + 1], max(8, n // bumps))
        u = (aa - edges[i]) / (edges[i + 1] - edges[i])
        bulge = 1 + 0.16 * np.sin(math.pi * u) * (sizes[i] * bumps)
        pts.append(np.stack([cx + w / 2 * np.cos(aa) * bulge, cy + h / 2 * np.sin(aa) * bulge], 1))
    pts = np.concatenate(pts)
    k = len(pts) // 30
    return np.concatenate([pts, pts[1:k]])


def arrow_pts(p0, p1, bend=0.25, head=80):
    """a curved arrow from p0 to p1: shaft + two head strokes"""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    d = p1 - p0
    m = (p0 + p1) / 2 + np.array([-d[1], d[0]]) * bend
    shaft = quad(p0, m, p1, 40)
    tdir = shaft[-1] - shaft[-4]
    tdir /= np.linalg.norm(tdir) + 1e-9
    nrm = np.array([-tdir[1], tdir[0]])
    h1 = seg(p1, p1 - tdir * head + nrm * head * 0.6, 6)
    h2 = seg(p1, p1 - tdir * head - nrm * head * 0.6, 6)
    return shaft, h1, h2


# ---------------------------------------------------------------- handwriting
_TF, _FONTS = {}, {}
HAND = f"{SP}/fonts/Kalam-Bold.ttf"
HAND_LIGHT = f"{SP}/fonts/Kalam-Regular.ttf"
MARKER = f"{SP}/fonts/Mansalva-Regular.ttf"


def font(path, size):
    key = (path, round(size, 2))
    if key not in _FONTS:
        if path not in _TF:
            _TF[path] = skia.Typeface.MakeFromFile(path)
        f = skia.Font(_TF[path], size)
        f.setSubpixel(True)
        f.setHinting(skia.FontHinting.kNone)
        f.setLinearMetrics(True)
        _FONTS[key] = f
    return _FONTS[key]


def ufix(s, path):
    """most hand fonts lack ʻ (U+02BB); its twin ‘ (U+2018) looks the same"""
    return s if path == MARKER else s.replace("ʻ", "‘").replace("ʼ", "’")


def text_w(s, path, size):
    return font(path, size).measureText(ufix(s, path))


def hand_text(c, s, x, base, size, k=1.0, rgb=INK, a=1.0, path=HAND, seed=0, jitter=1.0, t=0.0):
    """handwriting that writes itself left to right: glyph by glyph, each a little off its neighbours"""
    s = ufix(s, path)
    f = font(path, size)
    glyphs = f.textToGlyphs(s)
    xs = f.getXPos(glyphs)
    n = len(glyphs)
    shown = k * n
    r = _rng(seed + (boil_frame(t) % 3) * 13 if jitter else seed)
    pm = paint(rgb, a)
    for i, (g, gx) in enumerate(zip(glyphs, xs)):
        if i >= shown:
            break
        dy = r.uniform(-1, 1) * size * 0.018 * jitter
        rot = r.uniform(-1, 1) * 2.2 * jitter
        gp = f.getPath(g)
        if gp is None:
            continue
        c.save()
        c.translate(x + gx, base + dy)
        c.rotate(rot)
        part = shown - i
        if part < 1:
            b = gp.getBounds()
            c.clipRect(skia.Rect.MakeLTRB(b.left() - 4, b.top() - 10, b.left() + (b.width() + 8) * part, b.bottom() + 10))
        c.drawPath(gp, pm)
        c.restore()


# ---------------------------------------------------------------- outlined block letters (F I K R)
LETTER_FONT = f"{SP}/fonts/Nunito-900.ttf"


def letter_outline(ch, size):
    f = font(LETTER_FONT, size)
    g = f.textToGlyphs(ch)[0]
    p = f.getPath(g)
    b = p.getBounds()
    p.offset(-b.centerX(), -b.centerY())
    return path_points(p, 7.0)


def draw_letter(c, ch, cx, cy, size, k_line=1.0, k_fill=1.0, rgb=None, seed=0, t=0.0, lw=None, a=1.0):
    """a fat doodled letter: marker body slightly off-register, ink outline drawn on top"""
    rgb = rgb or LETTER.get(ch, C_R)
    cons = letter_outline(ch, size)
    lw = lw or size * 0.034
    c.save()
    c.translate(cx, cy)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    # the body: the outer contour filled, the holes cut back to paper
    for i, ct in enumerate(cons):
        if len(ct) < 3:
            continue
    body = skia.Path()
    for ct in cons:
        body.addPoly([skia.Point(*q) for q in ct], True)
    body.setFillType(skia.PathFillType.kEvenOdd)
    if k_fill > 0:
        c.save()
        c.translate(size * 0.035, size * 0.03)
        c.clipPath(body, skia.ClipOp.kIntersect, True)
        b = body.getBounds()
        if k_fill < 1:
            c.clipRect(skia.Rect.MakeLTRB(b.left() - 20, b.bottom() - (b.height() + 40) * k_fill, b.right() + 20, b.bottom() + 20))
        pm = paint(rgb, 0.96)
        pm.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRect(b.makeOutset(30, 30), pm)
        r = _rng(seed + 5)
        sp = paint(tuple(int(v * 0.84) for v in rgb), 0.12)
        sp.setBlendMode(skia.BlendMode.kMultiply)
        c.rotate(-24, b.centerX(), b.centerY())
        y = b.top() - b.height()
        while y < b.bottom() + b.height():
            c.drawRect(skia.Rect.MakeXYWH(b.left() - b.width(), y, b.width() * 3, size * r.uniform(0.03, 0.06)), sp)
            y += size * r.uniform(0.08, 0.13)
        c.restore()
    # the outline, contour by contour, in writing order
    total = sum(len(ct) for ct in cons)
    done = 0
    for j, ct in enumerate(cons):
        kk = clamp((k_line * total - done) / len(ct))
        done += len(ct)
        if kk > 0:
            draw_ink(c, np.concatenate([ct, ct[1:6]]), lw, kk, seed + j * 101, t=t, amp=lw * 0.45)
    if a < 0.999:
        c.restore()
    c.restore()


# ---------------------------------------------------------------- paper
def make_paper(path, size=2048, seed=4):
    """a tileable sheet: warm base, soft mottling, fine tooth, a few fibres, faint dot grid every 128 px"""
    r = _rng(seed)

    def field(power):
        f = np.fft.fftfreq(size)
        fx, fy = np.meshgrid(f, f)
        k = np.sqrt(fx ** 2 + fy ** 2)
        k[0, 0] = 1
        spec = (r.normal(size=(size, size)) + 1j * r.normal(size=(size, size))) / k ** power
        spec[0, 0] = 0
        v = np.real(np.fft.ifft2(spec))
        return (v - v.mean()) / (v.std() + 1e-9)

    base = np.array(PAPER, np.float32)
    lum = 1 + 0.012 * field(1.6) + 0.006 * field(0.6)
    img = base[None, None, :] * lum[:, :, None]
    tooth = r.normal(size=(size, size)).astype(np.float32)
    img += tooth[:, :, None] * 1.6
    pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    arr = np.asarray(pil).copy()
    surf = skia.Surface(arr, colorType=skia.kRGB_888x_ColorType) if False else None
    # fibres + dots drawn with skia on an RGBA copy
    rgba = np.dstack([arr, np.full((size, size), 255, np.uint8)])
    s = skia.Surface(rgba, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    cc = s.getCanvas()
    for _ in range(260):
        x, y = r.uniform(0, size, 2)
        L = r.uniform(20, 70)
        ang = r.uniform(0, math.pi)
        pts = quad((x, y), (x + L / 2 * math.cos(ang) + r.uniform(-8, 8), y + L / 2 * math.sin(ang) + r.uniform(-8, 8)),
                   (x + L * math.cos(ang), y + L * math.sin(ang)), 10)
        tone = (196, 186, 170) if r.random() < 0.7 else (255, 255, 252)
        for ox in (-size, 0, size):
            for oy in (-size, 0, size):
                pp = poly_path(pts + (ox, oy), close=False)
                cc.drawPath(pp, paint(tone, r.uniform(0.10, 0.22), Style=skia.Paint.kStroke_Style, StrokeWidth=r.uniform(1.0, 1.8)))
    dot = paint((176, 166, 150), 0.32)
    step = 128
    for yy in range(step // 2, size, step):
        for xx in range(step // 2, size, step):
            cc.drawCircle(xx, yy, 3.2, dot)
    Image.fromarray(rgba[:, :, :3]).save(path)


_PAPER_IMG = {}


def paper_shader(path):
    if path not in _PAPER_IMG:
        arr = np.array(Image.open(path).convert("RGBA"))
        _PAPER_IMG[path] = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return _PAPER_IMG[path].makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat,
                                       skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))


def draw_paper(c, rect, path):
    p = skia.Paint(AntiAlias=True)
    p.setShader(paper_shader(path))
    c.drawRect(rect, p)


# ---------------------------------------------------------------- tape + photo
def tape(c, cx, cy, w, h, ang, seed=0):
    """a strip of masking tape: translucent, torn ends"""
    r = _rng(seed)
    c.save()
    c.translate(cx, cy)
    c.rotate(ang)
    n = 9
    top = [(-w / 2 + r.uniform(-6, 6), -h / 2)]
    left = [(-w / 2 + r.uniform(-10, 10), -h / 2 + h * i / n) for i in range(n + 1)]
    right = [(w / 2 + r.uniform(-10, 10), h / 2 - h * i / n) for i in range(n + 1)]
    pts = np.array(left + [(w / 2, h / 2)] + right)
    p = poly_path(pts)
    c.drawPath(p, paint((0, 0, 0), 0.10, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6)))
    c.drawPath(p, paint((236, 226, 198), 0.80))
    c.restore()
