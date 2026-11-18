"""The clusag kit: Claude's own paper, ink and orange; the claude.ai page, threads, composer, cursor; the recurring objects
(limit card, token counter, 8-lifehack navigator). Extracted from _work/clusag1/render.py by extract.py, then grown for clusag2+.
Each part's render.py does `from kit import *` after putting this folder on sys.path, and sets kit.SP to its own folder
(fonts/ and assets/ are read from there)."""
import math
import os

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
_FONTS, _IMGS, _SVG = {}, {}, {}
TF = {}


def use(folder):
    """read fonts/ assets/ src/lucide/ from this part's folder"""
    global SP
    SP = folder
    TF.clear()
    TF.update({k: skia.Typeface.MakeFromFile(f"{SP}/fonts/{v}.ttf") for k, v in {
        "ui": "Inter-Regular", "uisb": "Inter-SemiBold", "bold": "InterDisplay-Bold", "xb": "InterDisplay-ExtraBold",
        "serif": "SourceSerif4-Display", "rb": "Roboto-Regular", "rbm": "Roboto-Medium"}.items()})


W, H = 3840, 2160

FPS_STR, FPS = "30000/1001", 30000 / 1001

SHUTTER = 0.5

PAGE = (245, 244, 237)                        # claude.ai background

CREAM, CREAM_2, WHITE = (250, 249, 245), (240, 238, 230), (255, 255, 255)

INK, GREY, MUTED, HAIR = (20, 20, 19), (115, 112, 104), (160, 156, 148), (222, 219, 210)

ACCENT = (217, 119, 87)

PEACH = (247, 224, 214)

RED, GREEN = (222, 52, 44), (34, 158, 88)

BAR_GREY = (214, 210, 200)

SKEL = (226, 222, 212)

TINTS = [(248, 220, 205), (240, 228, 198), (216, 230, 208), (213, 227, 240), (244, 214, 210), (245, 234, 196)]   # token chunks

RGT_X, RGT_W = 2540, 1180        # right zone (head + sway ends near x 2400; his right hand comes up below y 1880)

LFT_X, LFT_W = 160, 1200         # left zone (the head starts near x 1390 on the closest shot)

RAIL_W = 150                     # claude.ai's collapsed sidebar

CX = RAIL_W + (W - RAIL_W) / 2   # centre of the page's content area

COL_X, COL_W = CX - 850, 1700    # the chat column

_FONTS, _IMGS, _SVG = {}, {}, {}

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


def ease_out_quart(x):
    return 1 - (1 - clamp(x)) ** 4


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
    return skia.ColorSetARGB(int(255 * clamp(a)), *(int(v) for v in rgb))


def mix(a, b, k):
    return tuple(int(lerp(x, y, clamp(k))) for x, y in zip(a, b))


def paint(rgb, a=1.0, **kw):
    return skia.Paint(Color=col(rgb, a), AntiAlias=True, **kw)


def stroke(rgb, w, a=1.0, **kw):
    kw.setdefault("StrokeCap", skia.Paint.kRound_Cap)
    kw.setdefault("StrokeJoin", skia.Paint.kRound_Join)
    return paint(rgb, a, Style=skia.Paint.kStroke_Style, StrokeWidth=w, **kw)


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


def soft_shadow(c, x, y, w, h, r, a=0.22, sigma=46, dy=22):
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
    if a > 0.002:
        c.drawString(s, x, base, font(kind, size), paint(rgb, a))


def ctext(c, s, cx, base, kind, size, rgb=INK, a=1.0):
    text(c, s, cx - tw(s, kind, size) / 2, base, kind, size, rgb, a)


def rtext(c, s, x, base, kind, size, rgb=INK, a=1.0):
    text(c, s, x - tw(s, kind, size), base, kind, size, rgb, a)


def fmt(n):
    return f"{int(round(n)):,}".replace(",", " ")


def image(name):
    if name not in _IMGS:
        arr = np.array(Image.open(f"{SP}/assets/{name}.png").convert("RGBA"))
        _IMGS[name] = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).withDefaultMipmaps()
    return _IMGS[name]


SAMPLE = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)

def draw_sprite(c, name, cx, cy, size, a=1.0, shadow=True):
    im = image(name)
    k = size / max(im.width(), im.height())
    w, h = im.width() * k, im.height() * k
    p = skia.Paint(AntiAlias=True, Alphaf=clamp(a))
    if shadow:
        p.setImageFilter(skia.ImageFilters.DropShadow(0, size * 0.025, size * 0.035, size * 0.035, col((0, 0, 0), 0.32)))
    c.drawImageRect(im, skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), SAMPLE, p)


def icon(c, name, cx, cy, size, rgb=INK, a=1.0, sw=1.8):
    """a Lucide line icon centred at (cx, cy), size = its 24-unit box in px (from 90sec's glass.py)"""
    if a <= 0:
        return
    key = (name, tuple(int(v) for v in rgb), round(sw, 2))
    if key not in _SVG:
        svg = open(f"{SP}/src/lucide/{name}.svg").read()
        svg = svg.replace("currentColor", "#%02x%02x%02x" % key[1]).replace('stroke-width="2"', f'stroke-width="{sw}"')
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
        c.saveLayer(None, skia.Paint(Alphaf=a))
        _SVG[key][0].render(c)
        c.restore()
    else:
        _SVG[key][0].render(c)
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
    p = skia.Path()
    p.moveTo(cx - r * 0.5, cy + r * 0.02)
    p.lineTo(cx - r * 0.12, cy + r * 0.4)
    p.lineTo(cx + r * 0.55, cy - r * 0.38)
    draw_on(c, p, stroke(rgb, w or r * 0.24), k)


def badge(c, x, y, r, t, t0, rgb=GREEN, cross=False):
    """a disc with a white ✓ or ✗ that settles in softly (no overshoot)"""
    k = clamp((t - t0) / 0.3)
    if k <= 0:
        return
    s = lerp(1.25, 1.0, ease_out_quart(k))
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.saveLayerAlpha(None, int(255 * smooth(k * 2)))
    c.drawCircle(0, 6, r, paint((0, 0, 0), 0.22, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * 0.2)))
    c.drawCircle(0, 0, r, paint(rgb))
    d = clamp((t - t0 - 0.08) / 0.2)
    if cross:
        for i, (a, b) in enumerate((((-1, -1), (1, 1)), ((1, -1), (-1, 1)))):
            p = skia.Path()
            p.moveTo(a[0] * r * 0.38, a[1] * r * 0.38)
            p.lineTo(b[0] * r * 0.38, b[1] * r * 0.38)
            draw_on(c, p, stroke(WHITE, r * 0.2), clamp(d * 2 - i))
    else:
        tick(c, 0, 0, r, WHITE, d)
    c.restore()
    c.restore()


def enter(t, t0, dur=0.7):
    """the one soft entrance (90sec): -> (alpha, rise px, scale)"""
    k = clamp((t - t0) / dur)
    e = ease_out_quart(k)
    return clamp(k / 0.45), (1 - e) * 50, lerp(0.95, 1.0, e)


def shown(c, t, t0, t1, x, y, w, h, fn, dur=0.7, out=0.45):
    """draw fn(c) in a w x h box at (x, y) with the soft entrance at t0 and a soft exit at t1"""
    if t < t0 or (t1 is not None and t >= t1 + out):
        return
    a, rise, s = enter(t, t0, dur)
    if t1 is not None and t > t1:
        k = clamp((t - t1) / out)
        a *= 1 - smooth(k)
        rise -= ease_in(k) * 40
        s *= lerp(1.0, 0.97, smooth(k))
    if a <= 0.002:
        return
    c.save()
    c.translate(x + w / 2, y + h / 2 + rise)
    c.scale(s, s)
    c.translate(-w / 2, -h / 2)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    fn(c)
    if a < 0.999:
        c.restore()
    c.restore()


def card(c, w, h, r=54, fill=CREAM):
    soft_shadow(c, 0, 0, w, h, r)
    c.drawRRect(rrect(0, 0, w, h, r), paint(fill))
    c.drawRRect(rrect(0, 0, w, h, r), stroke(HAIR, 3))


def card_head(c, title, size=88, x=56):
    draw_sprite(c, "claude", x + 40, 96, 96, shadow=False)
    text(c, title, x + 110, 126, "serif", size, INK)


def coin(c, cx, cy, r, rgb=ACCENT):
    """the token mark: two stacked coins, drawn as lines"""
    for dy in (r * 0.28, -r * 0.28):
        c.drawOval(skia.Rect.MakeXYWH(cx - r, cy + dy - r * 0.42, 2 * r, r * 0.84), paint(WHITE))
        c.drawOval(skia.Rect.MakeXYWH(cx - r, cy + dy - r * 0.42, 2 * r, r * 0.84), stroke(rgb, r * 0.16))


def pill(c, cx, cy, s, kind, size, fg, bg, pad=60, h=None, a=1.0, border=None):
    h = h or size * 1.75
    w = tw(s, kind, size) + 2 * pad
    c.drawRRect(rrect(cx - w / 2, cy - h / 2, w, h, h / 2), paint(bg, a))
    if border:
        c.drawRRect(rrect(cx - w / 2, cy - h / 2, w, h, h / 2), stroke(border, 3, a))
    ctext(c, s, cx, cy + size * 0.36, kind, size, fg, a)
    return w


def counter_pill(c, xr, y, n, a=1.0, size=76):
    """the token counter: a white pill with the coin mark, right-aligned at xr"""
    s = f"{fmt(n)} token"
    pw = tw(s, "uisb", size) + size * 3.1
    hh = size * 2
    x = xr - pw
    soft_shadow(c, x, y, pw, hh, hh / 2, a=0.12 * a, sigma=30, dy=12)
    c.drawRRect(rrect(x, y, pw, hh, hh / 2), paint(WHITE, a))
    c.drawRRect(rrect(x, y, pw, hh, hh / 2), stroke(HAIR, 3, a))
    if a > 0.99:
        coin(c, x + size * 1.32, y + hh / 2, size * 0.48)
    text(c, s, x + size * 2.2, y + hh / 2 + size * 0.36, "uisb", size, INK, a)


LIM_W, LIM_H = 1180, 520

_RNG = np.random.default_rng(3)

CRUMBS = [(_RNG.uniform(-1, 1), _RNG.uniform(-1, 1), _RNG.uniform(0.7, 1.3)) for _ in range(9)]

def bite_table(t_in, start, bites, ends):
    """(time, % left) keys: hold `start`, then one step down per bite"""
    tab = [(t_in, start)]
    for b, v in zip(bites, ends):
        tab += [(b, tab[-1][1]), (b + 0.08, v)]
    return tab


def draw_limit(c, t, table, bites=(), red_at=None, tag=None):
    """Claude's limit as a card in local coords (LIM_W x LIM_H): logo + "Limit" + "5 soat" pill, a meter of what's left, "N % qoldi".
    tag: (time, kind) with kind "out" (red "Limit tugadi") or "ok" (green ✓ "Tejaldi") or "ok_plain" (✓ only)"""
    card(c, LIM_W, LIM_H)
    card_head(c, "Limit")
    pw = tw("5 soat", "uisb", 56) + 150
    c.drawRRect(rrect(LIM_W - 56 - pw, 50, pw, 96, 48), paint(INK))
    ox = LIM_W - 56 - pw + 52
    c.drawCircle(ox, 98, 24, stroke(WHITE, 7))
    c.drawLine(ox, 98, ox, 84, stroke(WHITE, 6))
    c.drawLine(ox, 98, ox + 10, 104, stroke(WHITE, 6))
    text(c, "5 soat", ox + 44, 118, "uisb", 56, WHITE)
    bx, by, bw, bh = 56, 196, LIM_W - 112, 150
    p = keys(t, table) / 100
    red = smooth((t - red_at) / 0.2) if red_at is not None else 0.0
    c.drawRRect(rrect(bx, by, bw, bh, 40), paint(CREAM_2))
    if p > 0.004:
        fw = max(bh * 0.6, bw * p)
        c.save()
        edge = bx + fw
        for b in bites:      # each bite leaves a scalloped edge that heals
            depth = 1 - smooth((t - b - 0.1) / 0.5)
            if b <= t and depth > 0:
                clip = skia.Path()
                for dy, rr in ((0.16, 0.34), (0.54, 0.38), (0.90, 0.30)):
                    clip.addCircle(edge + 4, by + bh * dy, bh * rr * depth)
                c.clipPath(clip, skia.ClipOp.kDifference, True)
        c.drawRRect(rrect(bx, by, fw, bh, 40), paint(mix(ACCENT, RED, red)))
        c.restore()
    for b in bites:
        dt = t - b
        if 0 <= dt < 0.42:
            x0 = bx + bw * keys(b + 0.1, table) / 100
            for ux, uy, s in CRUMBS:
                x = x0 + ux * 140 * dt / 0.42 + 40
                y = by + bh / 2 + uy * 55 - 150 * dt * s + 1500 * dt * dt
                c.drawCircle(x, y, 12 * s * (1 - dt / 0.42), paint(mix(ACCENT, RED, red)))
    rgb = mix(INK, RED, red)
    text(c, f"{int(round(p * 100))} %", bx, by + bh + 120, "xb", 104, rgb)
    text(c, "qoldi", bx + tw(f"{int(round(p * 100))} %", "xb", 104) + 34, by + bh + 120, "ui", 76, GREY)
    if tag:
        t0, kind = tag
        k = enter(t, t0, 0.3)[0]
        if k > 0 and kind == "out":
            pill(c, LIM_W - 56 - (tw("Limit tugadi", "uisb", 58) + 120) / 2, by + bh + 88, "Limit tugadi", "uisb", 58, WHITE, RED, a=k)
        elif kind in ("ok", "ok_plain"):
            if kind == "ok":
                text(c, "Tejaldi", LIM_W - 200 - tw("Tejaldi", "uisb", 66), by + bh + 112, "uisb", 66, GREEN, k)
            badge(c, LIM_W - 120, by + bh + 88, 60, t, t0)


NAV_T, NAV_G = 150, 26

NAV_ROW = 8 * NAV_T + 7 * NAV_G

NAV_DOCK_XY, NAV_DOCK_S = (150, 110), 0.6

def nav_tile(c, x, y, s, i, cur=0.0, done=0.0, a=1.0):
    ts = NAV_T * s
    c.save()
    c.translate(x, y)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    grow = 1 + 0.08 * cur
    c.translate(ts / 2, ts / 2)
    c.scale(grow, grow)
    c.translate(-ts / 2, -ts / 2)
    soft_shadow(c, 0, 0, ts, ts, ts * 0.28, a=0.2, sigma=ts * 0.18, dy=ts * 0.08)
    c.drawRRect(rrect(0, 0, ts, ts, ts * 0.28), paint(mix(WHITE, ACCENT, cur)))
    c.drawRRect(rrect(0, 0, ts, ts, ts * 0.28), stroke(mix(HAIR, ACCENT, cur), 3 * s))
    ctext(c, str(i + 1), ts / 2, ts / 2 + ts * 0.2, "uisb", ts * 0.52, mix(GREY, WHITE, cur))
    if done > 0:
        c.save()
        c.translate(ts * 0.86, ts * 0.12)
        k = ease_out_quart(done)
        c.scale(lerp(1.3, 1.0, k), lerp(1.3, 1.0, k))
        c.drawCircle(0, 0, ts * 0.22, paint(GREEN, smooth(done * 2)))
        tick(c, 0, 0, ts * 0.22, WHITE, clamp(done * 1.5 - 0.3))
        c.restore()
    if a < 0.999:
        c.restore()
    c.restore()


class Msg:
    def __init__(self, kind, t0, text=None, lines=None, red=None, words=None, swap=None):
        self.kind, self.t0, self.text, self.lines, self.red, self.words = kind, t0, text, lines, red, words
        self.swap = swap              # (t, new lines, new red): a reply that regenerates


def msg_h(m, k):
    if m.kind == "u":
        return 130 * k
    return (40 + len(m.lines) * 56 + 20) * k


MSG_GAP = 44

def thread_layout(msgs, t, k):
    """-> [(msg, y, grow)], total height; each message grows in as it appears"""
    out, y = [], 0.0
    for m in msgs:
        g = ease_out_quart((t - m.t0) / 0.45)
        if g <= 0:
            continue
        out.append((m, y, g))
        y += (msg_h(m, k) + MSG_GAP * k) * g
    return out, y


def draw_msg(c, m, x, y, w, t, k, lit=0.0, size=64):
    a = smooth((t - m.t0) / 0.3)
    if a <= 0.002:
        return
    if m.kind == "u":
        hh = 130 * k
        if m.text is not None or m.words is not None:
            s = m.text if m.text is not None else " ".join(wd for wd, _ in m.words)
            bw = tw(s, "ui", size * k) + 90 * k
        else:
            bw = w * 0.85 * m.lines[0] + 90 * k
        bw = min(bw, w)
        bx = x + w - bw
        c.drawRRect(rrect(bx, y, bw, hh - 18 * k, 36 * k), paint(mix(CREAM_2, PEACH, lit), a))
        if m.words is not None:
            xx = bx + 45 * k
            for wd, t0 in m.words:
                wa = smooth((t - t0 + 0.04) / 0.16) * a
                text(c, wd, xx, y + 76 * k, "ui", size * k, INK, wa)
                xx += tw(wd + " ", "ui", size * k)
        elif m.text is not None:
            text(c, m.text, bx + 45 * k, y + 76 * k, "ui", size * k, INK, a)
        else:
            c.drawRRect(rrect(bx + 45 * k, y + 38 * k, bw - 90 * k, 34 * k, 17 * k), paint(BAR_GREY, a))
    else:
        lines, red = m.lines, m.red
        rega = 1.0
        if m.swap is not None and t >= m.swap[0]:
            g = (t - m.swap[0]) / 0.5
            if g < 0.5:
                rega = 1 - smooth(g * 2)
            else:
                lines, red = m.swap[1], m.swap[2]
                rega = smooth((g - 0.5) * 2)
        hh = msg_h(m, k)
        if lit > 0:
            c.drawRRect(rrect(x - 26 * k, y - 10 * k, w * 0.98, hh - 12 * k, 30 * k), paint(PEACH, 0.9 * lit * a))
        draw_sprite(c, "claude", x + 30 * k, y + 50 * k, 56 * k, a=a, shadow=False)
        for i, lw in enumerate(lines):
            rgb = (240, 190, 182) if i == red else SKEL
            c.drawRRect(rrect(x + 100 * k, y + (30 + i * 56) * k, (w - 140 * k) * lw, 32 * k, 16 * k), paint(rgb, a * rega))


def draw_thread(c, msgs, t, x, y0, w, avail, k=1.0, sweep=None, size=64):
    """the column, scrolled so the newest message stays in view; sweep = (t0, t1): an orange read line runs it top to bottom"""
    lay, total = thread_layout(msgs, t, k)
    scroll = max(0.0, total - avail)
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x - 60 * k, y0 - 20, w + 120 * k, avail + 40))
    sy = None
    if sweep is not None and t >= sweep[0]:
        lay0, tot0 = thread_layout(msgs, sweep[0], k)
        p = clamp((t - sweep[0]) / (sweep[1] - sweep[0]))
        sy = p * tot0
    for m, y, g in lay:
        lit = 0.0
        if sy is not None:
            mid = y + msg_h(m, k) / 2
            if sy >= mid:
                t_pass = sweep[0] + mid / max(1.0, thread_layout(msgs, sweep[0], k)[1]) * (sweep[1] - sweep[0])
                lit = lerp(0.35, 1.0, math.exp(-(t - t_pass) / 0.35))
                lit *= 1 - smooth((t - sweep[1] - 1.2) / 0.6)
        draw_msg(c, m, x, y0 + y - scroll, w, t, k, lit, size)
    if sy is not None and t < sweep[1] + 0.25:
        la = 1 - smooth((t - sweep[1]) / 0.25)
        yy = y0 + sy - scroll
        grad = skia.GradientShader.MakeLinear([skia.Point(0, yy - 160 * k), skia.Point(0, yy)], [col(ACCENT, 0), col(ACCENT, 0.16 * la)])
        c.drawRect(skia.Rect.MakeXYWH(x - 40 * k, yy - 160 * k, w + 80 * k, 160 * k), skia.Paint(Shader=grad))
        c.drawRRect(rrect(x - 40 * k, yy - 4 * k, w + 80 * k, 8 * k, 4 * k), paint(ACCENT, la))
    c.restore()


def mini_thread_card(c, t, msgs, sweep, tokens, size=64):
    """left zone: the thread as a cream card with the token counter in its header"""
    w, h, k = LFT_W, 1150, 0.85
    card(c, w, h)
    card_head(c, "Claude")
    counter_pill(c, w - 50, 46, tokens, size=50)
    c.drawLine(0, 190, w, 190, stroke(HAIR, 3))
    draw_thread(c, msgs, t, 90, 240, w - 180, h - 300, k, sweep, size)


def draw_rail(c):
    """claude.ai's collapsed sidebar: logo, new chat, chats, projects; the avatar at the bottom"""
    c.drawRect(skia.Rect.MakeXYWH(0, 0, RAIL_W, H), paint((240, 238, 230)))
    c.drawLine(RAIL_W, 0, RAIL_W, H, stroke(HAIR, 3))
    draw_sprite(c, "claude", RAIL_W / 2, 110, 70, shadow=False)
    c.drawCircle(RAIL_W / 2, 270, 44, paint(ACCENT))
    c.drawLine(RAIL_W / 2 - 18, 270, RAIL_W / 2 + 18, 270, stroke(WHITE, 7))
    c.drawLine(RAIL_W / 2, 252, RAIL_W / 2, 288, stroke(WHITE, 7))
    icon(c, "message-circle", RAIL_W / 2, 400, 64, GREY)
    icon(c, "layout-template", RAIL_W / 2, 510, 64, GREY)
    c.drawCircle(RAIL_W / 2, H - 110, 46, paint(INK))
    ctext(c, "X", RAIL_W / 2, H - 92, "uisb", 50, WHITE)


def draw_page_base(c):
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))
    draw_rail(c)


def send_button(c, x, y, press=1.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(press, press)
    c.drawRRect(rrect(-56, -56, 112, 112, 28), paint(ACCENT, a))
    pen = stroke(WHITE, 10, a)
    c.drawLine(0, 26, 0, -26, pen)
    c.drawLine(-22, -4, 0, -26, pen)
    c.drawLine(22, -4, 0, -26, pen)
    c.restore()


def composer(c, x, y, w, h, t, typed=None, caret=False, a=1.0, press=1.0, size=88):
    soft_shadow(c, x, y, w, h, 48, a=0.10 * a, sigma=40, dy=18)
    c.drawRRect(rrect(x, y, w, h, 48), paint(WHITE, a))
    c.drawRRect(rrect(x, y, w, h, 48), stroke(HAIR, 3, a))
    if typed:
        text(c, typed, x + 70, y + 120, "ui", size, INK, a)
        if caret and int(t * 2.4) % 2 == 0:
            c.drawRect(skia.Rect.MakeXYWH(x + 70 + tw(typed, "ui", size) + 8, y + 120 - size * 0.78, 7, size * 0.98), paint(ACCENT, a))
    else:
        text(c, "Claudeʼga yozing", x + 70, y + 120, "ui", size, (172, 168, 160), a)
    by = y + h - 76
    chip = "Opus 5.5"
    cw = tw(chip, "uisb", 46) + 70
    c.drawRRect(rrect(x + w - cw - 190, by - 40, cw, 80, 26), paint(CREAM_2, a))
    ctext(c, chip, x + w - cw / 2 - 190, by + 16, "uisb", 46, INK, a)
    send_button(c, x + w - 96, by, press, a)


def typed_at(s, t, t0, t1):
    n = int(round(len(s) * clamp((t - t0) / (t1 - t0))))
    return s[:n]


CUR_PTS = [(0, 0), (0, 17.4), (4.0, 13.7), (6.9, 20.3), (9.4, 19.2), (6.6, 12.8), (11.6, 12.8)]

CUR_PATH = skia.Path()

for _pt in CUR_PTS[1:]:
    CUR_PATH.lineTo(*_pt)

def draw_cursor(c, x, y, s=8.6, a=1.0, press=1.0):
    if a <= 0.002:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * press, s * press)
    c.save()
    c.translate(0.35, 0.9)
    c.drawPath(CUR_PATH, paint((0, 0, 0), 0.38 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.9)))
    c.restore()
    c.drawPath(CUR_PATH, paint(WHITE, a, Style=skia.Paint.kStroke_Style, StrokeWidth=2.1, StrokeJoin=skia.Paint.kRound_Join))
    c.drawPath(CUR_PATH, paint((0, 0, 0), a))
    c.restore()


def copy_icon(c, cx, cy, s, rgb, a=1.0):
    c.drawRRect(rrect(cx - s * 0.32, cy - s * 0.18, s * 0.5, s * 0.5, s * 0.08), stroke(rgb, s * 0.075, a))
    c.drawRRect(rrect(cx - s * 0.16, cy - s * 0.34, s * 0.5, s * 0.5, s * 0.08), stroke(rgb, s * 0.075, a))




# ================================================================ added for clusag2 (and part 1's chapter fix)
# ---------------------------------------------------------------- tokens as coins you can count
COIN_FACE, COIN_RIM, COIN_EDGE, COIN_DARK = (240, 164, 132), (204, 110, 78), (186, 92, 62), (160, 76, 50)


def coin_disc(c, cx, cy, r, a=1.0, tilt=0.42):
    """one token coin in a 3/4 view: (cx, cy) is the centre of its top face"""
    if a <= 0.002:
        return
    th, ry = r * 0.24, r * tilt
    c.drawRect(skia.Rect.MakeLTRB(cx - r, cy, cx + r, cy + th), paint(COIN_EDGE, a))
    c.drawOval(skia.Rect.MakeLTRB(cx - r, cy + th - ry, cx + r, cy + th + ry), paint(COIN_DARK, a))
    c.drawRect(skia.Rect.MakeLTRB(cx - r, cy, cx + r, cy + th * 0.5), paint(COIN_EDGE, a))
    c.drawOval(skia.Rect.MakeLTRB(cx - r, cy - ry, cx + r, cy + ry), paint(COIN_FACE, a))
    c.drawOval(skia.Rect.MakeLTRB(cx - r * 0.68, cy - ry * 0.68, cx + r * 0.68, cy + ry * 0.68), stroke(COIN_RIM, r * 0.08, a))
    c.drawOval(skia.Rect.MakeLTRB(cx - r * 0.8, cy - ry * 0.95, cx + r * 0.2, cy - ry * 0.35), paint(WHITE, 0.22 * a))


def coin_stack(c, cx, ground, n, r, a=1.0, drop=420.0):
    """a stack of n coins standing on y = ground; a fractional n drops the next coin in from above"""
    step = r * 0.27
    full = int(n + 1e-6)
    for i in range(full):
        coin_disc(c, cx, ground - r * 0.42 - r * 0.24 - i * step, r, a)
    f = n - full
    if f > 0.001:
        y_end = ground - r * 0.42 - r * 0.24 - full * step
        e = ease_in(f)
        coin_disc(c, cx, y_end - (1 - e) * drop, r, a * smooth(f * 3))


def coin_fly(c, p0, p1, k, r, arc=260.0, a=1.0):
    """a coin on an arc from p0 to p1 (k 0..1)"""
    if k <= 0 or k >= 1:
        return
    e = ease_in_out(k)
    x, y = lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e) - math.sin(math.pi * e) * arc
    coin_disc(c, x, y, r * lerp(1.0, 0.75, e), a)


def roll(v0, v1, t, t0, dur=0.6):
    return lerp(v0, v1, ease_out_quart((t - t0) / dur))


# ---------------------------------------------------------------- files and folders
FILE_COL = {"PDF": (214, 86, 72), "DOCX": (64, 116, 196), "XLSX": (46, 146, 88), "TXT": (115, 112, 104)}


def file_icon(c, cx, cy, h, ext="PDF", a=1.0, label=None):
    """a page with a folded corner, its type on a coloured band"""
    if a <= 0.002:
        return
    w = h * 0.78
    x, y = cx - w / 2, cy - h / 2
    f = h * 0.24
    p = skia.Path()
    p.moveTo(x + h * 0.06, y)
    p.lineTo(x + w - f, y)
    p.lineTo(x + w, y + f)
    p.lineTo(x + w, y + h - h * 0.06)
    p.quadTo(x + w, y + h, x + w - h * 0.06, y + h)
    p.lineTo(x + h * 0.06, y + h)
    p.quadTo(x, y + h, x, y + h - h * 0.06)
    p.lineTo(x, y + h * 0.06)
    p.quadTo(x, y, x + h * 0.06, y)
    p.close()
    c.save()
    c.translate(0, h * 0.03)
    c.drawPath(p, paint((0, 0, 0), 0.18 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, h * 0.05)))
    c.restore()
    c.drawPath(p, paint(WHITE, a))
    c.drawPath(p, stroke(HAIR, max(2, h * 0.012), a))
    fold = skia.Path()
    fold.moveTo(x + w - f, y)
    fold.lineTo(x + w - f, y + f * 0.86)
    fold.quadTo(x + w - f, y + f, x + w - f * 0.86, y + f)
    fold.lineTo(x + w, y + f)
    fold.close()
    c.drawPath(fold, paint(CREAM_2, a))
    for i in range(3):
        c.drawRRect(rrect(x + w * 0.16, y + h * (0.3 + i * 0.11), w * (0.62 if i < 2 else 0.4), h * 0.045, h * 0.02), paint(SKEL, a))
    col_ = FILE_COL.get(ext, GREY)
    bh = h * 0.2
    c.drawRRect(rrect(x - w * 0.08, y + h * 0.66, w * 0.86, bh, bh * 0.25), paint(col_, a))
    s = label or ext
    size = bh * 0.56
    while tw(s, "bold", size) > w * 0.74 and size > 8:
        size *= 0.92
    text(c, s, x - w * 0.08 + (w * 0.86 - tw(s, "bold", size)) / 2, y + h * 0.66 + bh * 0.7, "bold", size, WHITE, a)


def folder(c, cx, cy, w, a=1.0, fill=ACCENT, open_=0.0):
    """a flat folder: tab + back, then a front flap that tilts open"""
    if a <= 0.002:
        return
    h = w * 0.72
    x, y = cx - w / 2, cy - h / 2
    back = mix(fill, (0, 0, 0), 0.18)
    c.drawRRect(rrect(x, y, w * 0.42, h * 0.3, h * 0.06), paint(back, a))
    c.drawRRect(rrect(x, y + h * 0.12, w, h * 0.88, h * 0.07), paint(back, a))
    c.save()
    c.translate(0, y + h)
    c.skew(-0.35 * open_, 0)
    c.scale(1, 1 - 0.18 * open_)
    c.translate(0, -(y + h))
    c.save()
    c.translate(0, h * 0.03)
    c.drawRRect(rrect(x, y + h * 0.26, w, h * 0.74, h * 0.07), paint((0, 0, 0), 0.16 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, h * 0.04)))
    c.restore()
    c.drawRRect(rrect(x, y + h * 0.26, w, h * 0.74, h * 0.07), paint(fill, a))
    c.restore()


def kesh_box(c, cx, cy, s, a=1.0, lit=0.0, label="kesh"):
    """the cache: a cream box with stacked layers and its name"""
    if a <= 0.002:
        return
    w, h = s, s * 0.82
    soft_shadow(c, cx - w / 2, cy - h / 2, w, h, s * 0.16, a=0.2 * a, sigma=s * 0.08, dy=s * 0.04)
    c.drawRRect(rrect(cx - w / 2, cy - h / 2, w, h, s * 0.16), paint(mix(CREAM, PEACH, lit), a))
    c.drawRRect(rrect(cx - w / 2, cy - h / 2, w, h, s * 0.16), stroke(mix(HAIR, ACCENT, lit), max(3, s * 0.012), a))
    for i in range(3):
        yy = cy - h * 0.2 + i * h * 0.13
        c.drawRRect(rrect(cx - w * 0.3, yy, w * 0.6, h * 0.08, h * 0.04), paint(mix(BAR_GREY, ACCENT, lit if i == 0 else lit * 0.6), a))
    size = s * 0.15
    while tw(label, "uisb", size) > w * 0.86 and size > 10:
        size *= 0.93
    ctext(c, label, cx, cy + h * 0.38, "uisb", size, GREY, a)


# ---------------------------------------------------------------- chips
def chip(c, cx, cy, s, size=64, fg=INK, bg=WHITE, icon_name=None, a=1.0, border=HAIR, icon_rgb=None):
    """a rounded chip with an optional Lucide icon; returns its width"""
    if a <= 0.002:
        return 0
    h = size * 1.9
    iw = size * 1.25 if icon_name else 0
    w = tw(s, "uisb", size) + size * 1.4 + iw
    x = cx - w / 2
    soft_shadow(c, x, cy - h / 2, w, h, h / 2, a=0.12 * a, sigma=size * 0.4, dy=size * 0.15)
    c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), paint(bg, a))
    if border:
        c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), stroke(border, 3, a))
    if icon_name:
        icon(c, icon_name, x + size * 0.7 + size * 0.45, cy, size * 0.95, icon_rgb or fg, a, sw=2.0)
    text(c, s, x + size * 0.7 + iw, cy + size * 0.36, "uisb", size, fg, a)
    return w


# ---------------------------------------------------------------- the chapter page: the number grows out of its tile, the title builds, then a little scene
CH_NUM_XY = (980, 1700)          # the big number's baseline centre
CH_TX = 1760                     # title column


def chapter_nav(c, t, n, t_in, done_at=None, y=110, s=0.8, a=1.0):
    """the eight tiles centred at the top of a chapter page; tiles < n done, tile n current"""
    ts = NAV_T * s
    row = 8 * ts + 7 * NAV_G * s
    x0 = W / 2 - row / 2
    for i in range(8):
        ea, rise, _ = enter(t, t_in + i * 0.03, 0.5)
        cur = 1.0 if i == n - 1 else 0.0
        done = 1.0 if i < n - 1 else (clamp((t - done_at) / 0.35) if (done_at is not None and i == n - 1) else 0.0)
        if i == n - 1 and done_at is not None:
            cur = 1 - smooth((t - done_at) / 0.35)
        nav_tile(c, x0 + i * (ts + NAV_G * s), y + rise * 0.4, s, i, cur, done, ea * a)
    return x0 + (n - 1) * (ts + NAV_G * s) + ts / 2, y + ts / 2


def chapter_page(c, t, t0, n, label, lines, anim=None):
    """lines = [(text, t_word)]; anim(c, t) draws in the area under the title (x CH_TX…3640, y 1450…2050)"""
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))
    tx, ty = chapter_nav(c, t, n, t0 - 0.35)
    k = ease_in_out((t - t0) / 0.75)
    size = lerp(NAV_T * 0.8 * 0.52, 1500, k)
    s = str(n)
    x = lerp(tx, CH_NUM_XY[0], k)
    base = lerp(ty + size * 0.36, CH_NUM_XY[1], k)
    if k > 0:
        text(c, s, x - tw(s, "serif", size) / 2, base, "serif", size, mix(WHITE, ACCENT, smooth(k * 2)))
    la, lr, _ = enter(t, t0 + 0.25, 0.55)
    text(c, label, CH_TX, 760 + lr, "uisb", 96, ACCENT, la)
    for j, (ln, tj) in enumerate(lines):
        ea, er, _ = enter(t, tj, 0.6)
        text(c, ln, CH_TX, 1000 + j * 250 + er, "serif", 240, INK, ea)
    if anim:
        anim(c, t)


# ---------------------------------------------------------------- moving between B-roll scenes: the old one slides left, the new one comes in from the right
def push_scenes(c, t, scenes, dur=0.6):
    """scenes = [(t_start, fn)], sorted; draws the current one, sliding in over the previous for `dur`"""
    cur = None
    for i, (ts, fn) in enumerate(scenes):
        if t >= ts:
            cur = i
    if cur is None:
        scenes[0][1](c, t)
        return
    ts, fn = scenes[cur]
    k = ease_in_out((t - ts) / dur)
    if cur > 0 and k < 1:
        c.save()
        c.translate(-W * 0.55 * k, 0)
        c.saveLayerAlpha(None, int(255 * (1 - smooth(k * 1.4))))
        scenes[cur - 1][1](c, t)
        c.restore()
        c.restore()
        c.save()
        c.translate(W * 0.55 * (1 - k), 0)
        c.saveLayerAlpha(None, int(255 * smooth(k * 1.6)))
        fn(c, t)
        c.restore()
        c.restore()
    else:
        fn(c, t)


def ring_burst(c, x, y, t, t0, r0=60, r1=170, rgb=ACCENT, dur=0.4):
    k = (t - t0) / dur
    if 0 <= k < 1:
        c.drawCircle(x, y, r0 + (r1 - r0) * ease_out(k), stroke(rgb, 10 * (1 - k), 1 - k))
