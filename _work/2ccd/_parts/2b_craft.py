

# ---------------------------------------------------------------- motion: springs, drift
def spring(t, t0, dur=0.7):
    """a critically damped settle 0 -> 1: quick off the mark, a long soft tail, no overshoot (98 % at t0 + dur)"""
    x = (t - t0) / dur
    if x <= 0:
        return 0.0
    return 1 - (1 + 5.83 * x) * math.exp(-5.83 * x)


def seg(t, t0, t1):
    return clamp((t - t0) / (t1 - t0))


def drift(t):
    """the page's slow push-in while it is held (1.0 -> 1.022 over the page)"""
    return 1 + 0.022 * clamp((t - (B[0] + TIN)) / (END - B[0] - TIN))


# ---------------------------------------------------------------- drawing: shadows, shapes, text
SH = (70, 46, 28)               # a warm shadow colour (the page is cream, a black shadow reads grey)


def blur(s):
    return skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(0.5, s))


def shadow2(c, x, y, w, h, r, lift=0.0, a=1.0, k=1.0):
    """a contact shadow + a wide soft one; `lift` (0 on the page .. 1+ carried) spreads and softens both"""
    if a <= 0.002:
        return
    m = (1 + 1.4 * lift) * k
    c.drawRRect(rrect(x + 3, y + 6 * m, w - 6, h, r), paint(SH, 0.15 * a / (1 + lift), MaskFilter=blur(8 * m)))
    c.drawRRect(rrect(x + 12 * k, y + 30 * m, w - 24 * k, h, r), paint(SH, 0.17 * a / (1 + 0.4 * lift), MaskFilter=blur(44 * m)))


def paper(c, x, y, w, h, r=48, lift=0.0, a=1.0, fill=WHITE, edge=HAIR):
    shadow2(c, x, y, w, h, r, lift, a)
    c.drawRRect(rrect(x, y, w, h, r), paint(fill, a))
    c.drawRRect(rrect(x, y, w, h, r), stroke(edge, 3, a))


def round_poly(pts, r):
    """a closed polygon with rounded corners (one radius, or one per corner)"""
    n = len(pts)
    rs = r if isinstance(r, (list, tuple)) else [r] * n
    p = skia.Path()
    for i in range(n):
        (xa, ya), (xb, yb), (xc, yc) = pts[i - 1], pts[i], pts[(i + 1) % n]
        d1, d2 = math.hypot(xb - xa, yb - ya), math.hypot(xc - xb, yc - yb)
        rr = min(rs[i], d1 / 2, d2 / 2)
        p1 = (xb - (xb - xa) / d1 * rr, yb - (yb - ya) / d1 * rr)
        p2 = (xb + (xc - xb) / d2 * rr, yb + (yc - yb) / d2 * rr)
        if i == 0:
            p.moveTo(*p1)
        else:
            p.lineTo(*p1)
        p.conicTo(xb, yb, p2[0], p2[1], 0.75)
    p.close()
    return p


def reveal(c, s, x, base, kind, size, rgb, k, a=1.0):
    """text rising from behind its own baseline"""
    if k <= 0:
        return
    if k >= 1:
        text(c, s, x, base, kind, size, rgb, a)
        return
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(x - size * 0.2, base - size * 1.1, x + tw(s, kind, size) + size * 0.3, base + size * 0.3))
    text(c, s, x, base + (1 - ease_out_quart(k)) * size * 0.95, kind, size, rgb, a * clamp(k * 3))
    c.restore()


def page(c):
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))


def layer(c, a):
    """saveLayer only when it is needed; returns whether one was opened"""
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * clamp(a)))
        return True
    return False


def dashed_rrect(c, x, y, w, h, r, rgb=MUTED, sw=6, a=1.0, on=30, off=22, phase=0.0):
    p = stroke(rgb, sw, a)
    p.setPathEffect(skia.DashPathEffect.Make([on, off], phase))
    c.drawRRect(rrect(x, y, w, h, r), p)


def lit_ring(c, x, y, w, h, r, k, a=1.0, sw=10, rgb=ACCENT):
    if k <= 0 or a <= 0.002:
        return
    p = skia.Path()
    p.addRRect(rrect(x, y, w, h, r))
    draw_on(c, p, stroke(rgb, sw, a), ease_in_out(k))


def done_disc(c, cx, cy, r, k, a=1.0, rgb=GREEN):
    if k <= 0:
        return
    s = lerp(1.3, 1.0, ease_out_quart(k))
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.drawCircle(0, 5, r, paint(SH, 0.25 * smooth(k * 2) * a, MaskFilter=blur(r * 0.18)))
    c.drawCircle(0, 0, r, paint(rgb, smooth(k * 2) * a))
    tick(c, 0, 0, r, WHITE, clamp(k * 1.5 - 0.3))
    c.restore()


def your_cursor(c, x, y, a=1.0, press=1.0, tag=1.0):
    """the viewer's cursor: the kit's black arrow with a small "Siz" tag"""
    if a <= 0.002:
        return
    if tag > 0.01:
        wt = tw("Siz", "uisb", 54) + 64
        x0, y0 = x + 96, y + 150
        c.drawRRect(rrect(x0 + 2, y0 + 8, wt - 4, 92, 46), paint(SH, 0.22 * a * tag, MaskFilter=blur(10)))
        c.drawRRect(rrect(x0, y0, wt, 92, 46), paint(INK, a * tag))
        text(c, "Siz", x0 + 32, y0 + 66, "uisb", 54, WHITE, a * tag)

# ---------------------------------------------------------------- some app: its mark, its window
def app_icon(c, cx, cy, s, a=1.0):
    """a generic app mark: an ink squircle with a 2 x 2 grid, one cell in Claude orange"""
    if a <= 0.002:
        return
    c.drawRRect(rrect(cx - s / 2, cy - s / 2, s, s, s * 0.26), paint(INK, a))
    q, g = s * 0.23, s * 0.09
    for i, (ix, iy) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
        x = cx - q - g / 2 + ix * (q + g)
        y = cy - q - g / 2 + iy * (q + g)
        c.drawRRect(rrect(x, y, q, q, q * 0.3), paint(ACCENT if i == 1 else CREAM, a))


def app_mark(c, cx, cy, s, a=1.0):
    """the mark + "app" as one group centred on (cx, cy); s = the icon's size"""
    size = s * 0.92
    wt = tw("app", "uisb", size)
    w = s + s * 0.34 + wt
    app_icon(c, cx - w / 2 + s / 2, cy, s, a)
    text(c, "app", cx - w / 2 + s * 1.34, cy + size * 0.34, "uisb", size, INK, a)
