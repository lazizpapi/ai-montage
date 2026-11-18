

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
