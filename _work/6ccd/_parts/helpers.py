# ---------------------------------------------------------------- small pieces (1cld's)
def page(c):
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))


def put(c, t, t0, cx, cy, fn, dur=0.6, out=None, outdur=0.45, scale=1.0):
    """fn(c) draws centred on (0, 0); the soft entrance at t0, a soft exit at `out`"""
    if t < t0 or (out is not None and t >= out + outdur):
        return
    a, rise, s = enter(t, t0, dur)
    if out is not None and t > out:
        k = clamp((t - out) / outdur)
        a *= 1 - smooth(k)
        rise -= ease_in(k) * 40
    if a <= 0.002:
        return
    c.save()
    c.translate(cx, cy + rise)
    c.scale(s * scale, s * scale)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    fn(c)
    if a < 0.999:
        c.restore()
    c.restore()


def put_abs(c, t, t0, cx, cy, fn, dur=0.6, out=None, outdur=0.45):
    """put() for a fn that draws in page coordinates; (cx, cy) is the point it grows about"""
    def g(cc):
        cc.translate(-cx, -cy)
        fn(cc)
    put(c, t, t0, cx, cy, g, dur, out, outdur)


def at(c, x, y, s, fn, a=1.0):
    """fn(c) drawn in local coordinates, its origin at (x, y), scaled s"""
    if a <= 0.002:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    fn(c)
    if a < 0.999:
        c.restore()
    c.restore()


def dashed_rrect(c, x, y, w, h, r, rgb=MUTED, sw=6, a=1.0, on=30, off=22):
    p = stroke(rgb, sw, a)
    p.setPathEffect(skia.DashPathEffect.Make([on, off], 0))
    c.drawRRect(rrect(x, y, w, h, r), p)


def done_disc(c, cx, cy, r, k, a=1.0, rgb=GREEN):
    """a disc with a ✓ that draws on as k goes 0 -> 1"""
    if k <= 0:
        return
    s = lerp(1.25, 1.0, ease_out_quart(k))
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.drawCircle(0, 0, r, paint(rgb, smooth(k * 2) * a))
    tick(c, 0, 0, r, WHITE, clamp(k * 1.5 - 0.3))
    c.restore()


def x_disc(c, cx, cy, r, k, a=1.0):
    """a red disc with a white ✗"""
    if k <= 0:
        return
    s = lerp(1.25, 1.0, ease_out_quart(k))
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.drawCircle(0, 0, r, paint(RED, smooth(k * 2) * a))
    for i, (p0, p1) in enumerate((((-1, -1), (1, 1)), ((1, -1), (-1, 1)))):
        p = skia.Path()
        p.moveTo(p0[0] * r * 0.36, p0[1] * r * 0.36)
        p.lineTo(p1[0] * r * 0.36, p1[1] * r * 0.36)
        draw_on(c, p, stroke(WHITE, r * 0.2, a), clamp(k * 2.5 - 0.4 - i * 0.5))
    c.restore()


def sprite_at(name, size, shadow=True):
    return lambda cc: draw_sprite(cc, name, 0, 0, size, shadow=shadow)


def toggle(c, x, y, h, on, a=1.0, on_rgb=ACCENT, off_rgb=BAR_GREY):
    """a switch, x/y = its left/top; on in 0..1"""
    w = h * 1.75
    c.drawRRect(rrect(x, y, w, h, h / 2), paint(mix(off_rgb, on_rgb, on), a))
    c.drawCircle(x + lerp(h / 2, w - h / 2, smooth(on)), y + h / 2, h * 0.4, paint(WHITE, a))


def glide(t, pts, arc=0.14):
    """(t, x, y) keys -> (x, y): eased between keys on a small upward arc, held at both ends"""
    if t <= pts[0][0]:
        return pts[0][1], pts[0][2]
    for (t0, x0, y0), (t1, x1, y1) in zip(pts, pts[1:]):
        if t < t1:
            e = ease_in_out((t - t0) / (t1 - t0))
            d = math.hypot(x1 - x0, y1 - y0)
            return lerp(x0, x1, e), lerp(y0, y1, e) - math.sin(math.pi * e) * d * arc
    return pts[-1][1], pts[-1][2]


def press_at(t, clicks, dur=0.16):
    return 1 - 0.16 * max([bump(t, tc, 1, dur) for tc in clicks] + [0])


def cl_cursor(c, x, y, a=1.0, press=1.0, tag=True, rgb=ACCENT, s=8.6):
    """Claude's cursor: the arrow in Claude orange with a "Claude" name tag"""
    if a <= 0.002:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * press, s * press)
    c.save()
    c.translate(0.35, 0.9)
    c.drawPath(CUR_PATH, paint((0, 0, 0), 0.32 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.9)))
    c.restore()
    c.drawPath(CUR_PATH, paint(WHITE, a, Style=skia.Paint.kStroke_Style, StrokeWidth=2.4, StrokeJoin=skia.Paint.kRound_Join))
    c.drawPath(CUR_PATH, paint(rgb, a))
    c.restore()
    if tag:
        tw_ = tw("Claude", "uisb", 54) + 70
        x0, y0 = x + 110 * s / 8.6, y + 150 * s / 8.6
        c.drawRRect(rrect(x0, y0, tw_, 92, 46), paint(rgb, a))
        text(c, "Claude", x0 + 35, y0 + 66, "uisb", 54, WHITE, a)


def click_rings(c, x, y, t, clicks, rgb=ACCENT):
    for tc in clicks:
        ring_burst(c, x, y, t, tc, 26, 120, rgb, 0.4)


def arrow(c, x0, y0, x1, y1, k, rgb=MUTED, sw=10, a=1.0, head=34):
    """a straight arrow drawn on from (x0, y0)"""
    if k <= 0:
        return
    e = ease_out(k)
    xe, ye = lerp(x0, x1, e), lerp(y0, y1, e)
    c.drawLine(x0, y0, xe, ye, stroke(rgb, sw, a))
    d = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    ha = a * smooth((k - 0.5) * 3)
    if ha > 0:
        p = skia.Path()
        p.moveTo(xe, ye)
        p.lineTo(xe - ux * head - uy * head * 0.7, ye - uy * head + ux * head * 0.7)
        p.moveTo(xe, ye)
        p.lineTo(xe - ux * head + uy * head * 0.7, ye - uy * head - ux * head * 0.7)
        c.drawPath(p, stroke(rgb, sw, ha))


def path_arrow(c, pts, k, rgb=ACCENT, sw=12, a=1.0, head=40, r=80):
    """an arrow along a polyline with rounded corners, drawn on by k"""
    if k <= 0:
        return
    p = skia.Path()
    p.moveTo(*pts[0])
    for (xa, ya), (xb, yb), (xc, yc) in zip(pts, pts[1:], pts[2:]):
        d1, d2 = math.hypot(xb - xa, yb - ya), math.hypot(xc - xb, yc - yb)
        rr = min(r, d1 / 2, d2 / 2)
        p.lineTo(xb - (xb - xa) / d1 * rr, yb - (yb - ya) / d1 * rr)
        p.quadTo(xb, yb, xb + (xc - xb) / d2 * rr, yb + (yc - yb) / d2 * rr)
    p.lineTo(*pts[-1])
    draw_on(c, p, stroke(rgb, sw, a), ease_in_out(k))
    if k > 0.96:
        (xa, ya), (xb, yb) = pts[-2], pts[-1]
        d = math.hypot(xb - xa, yb - ya)
        ux, uy = (xb - xa) / d, (yb - ya) / d
        q = skia.Path()
        q.moveTo(xb - ux * head - uy * head * 0.7, yb - uy * head + ux * head * 0.7)
        q.lineTo(xb, yb)
        q.lineTo(xb - ux * head + uy * head * 0.7, yb - uy * head - ux * head * 0.7)
        c.drawPath(q, stroke(rgb, sw, a * smooth((k - 0.96) / 0.04)))


def role_tile(c, s, label, icon_name, dim=0.0, done=0.0, lit=0.0):
    """1cld's profession tile centred on (0, 0)"""
    w, h = s, s * 1.14
    r = s * 0.16
    x, y = -w / 2, -h / 2
    soft_shadow(c, x, y, w, h, r, a=0.16, sigma=s * 0.07, dy=s * 0.035)
    c.drawRRect(rrect(x, y, w, h, r), paint(mix(mix(WHITE, PEACH, lit * 0.5), (236, 246, 239), done * 0.6)))
    c.drawRRect(rrect(x, y, w, h, r), stroke(mix(mix(HAIR, ACCENT, lit), GREEN, done * 0.8), max(3, s * 0.008 + 3 * lit)))
    rgb = mix(INK, MUTED, dim)
    icon(c, icon_name, 0, y + h * 0.40, s * 0.42, mix(rgb, ACCENT, lit), sw=1.7)
    size = max(s * 0.15, 52)
    while tw(label, "uisb", size) > w * 0.9 and size > 8:
        size *= 0.94
    ctext(c, label, 0, y + h * 0.82, "uisb", size, mix(INK, GREY, dim))
    if done > 0:
        done_disc(c, x + w - s * 0.02, y + s * 0.02, s * 0.11, done)


def check_chip(c, cx, cy, s, icon_name, done, size=64):
    """a white chip that turns green-edged with a ✓ when done"""
    w = chip(c, cx, cy, s, size, INK, mix(WHITE, (236, 246, 239), done), icon_name, border=mix(HAIR, GREEN, done))
    done_disc(c, cx + w / 2 - 6, cy - size * 0.95 + 6, size * 0.48, done)
    return w

def show_k(t, t0, t1=None, dur=0.35, out=0.35):
    k = smooth((t - t0) / dur)
    if t1 is not None:
        k *= 1 - smooth((t - t1) / out)
    return k


def pop_in(c, cx, cy, k, fn):
    """fn(c) centred on (cx, cy), fading + scaling in with k"""
    if k <= 0.002:
        return
    c.save()
    c.translate(cx, cy + (1 - ease_out_quart(k)) * 40)
    s = lerp(0.94, 1.0, ease_out_quart(k))
    c.scale(s, s)
    if k < 0.999:
        c.saveLayerAlpha(None, int(255 * smooth(k * 1.5)))
    fn(c)
    if k < 0.999:
        c.restore()
    c.restore()


def fly(c, t, t0, dur, p0, p1, w0, w1, fn, arc=180):
    """fn(c, cx, cy, w) carried from p0 to p1 on an arc; returns True once it has landed"""
    k = (t - t0) / dur
    if k <= 0:
        return False
    if k >= 1:
        return True
    e = ease_in_out(k)
    x, y = lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e) - math.sin(math.pi * e) * arc
    fn(c, x, y, lerp(w0, w1, e))
    return False



# ---------------------------------------------------------------- shared pieces (2.1cc's plug; a parcel; small chips)
KRAFT, KRAFT_LID, KRAFT_EDGE = (232, 203, 168), (221, 186, 148), (178, 140, 102)


def win_shadow(c, w, h, r=30):
    soft_shadow(c, 0, 0, w, h, r, a=0.22, sigma=34, dy=14)


def plug_icon(c, cx, cy, s, rgb, a=1.0):
    """clusag3's plug"""
    sw = s * 0.09
    c.drawRRect(rrect(cx - s * 0.26, cy - s * 0.1, s * 0.52, s * 0.34, s * 0.1), stroke(rgb, sw, a))
    for dx in (-0.12, 0.12):
        c.drawLine(cx + s * dx, cy - s * 0.1, cx + s * dx, cy - s * 0.34, stroke(rgb, sw, a))
    c.drawLine(cx, cy + s * 0.24, cx, cy + s * 0.44, stroke(rgb, sw, a))


def parcel(c, cx, cy, s, a=1.0):
    """a drawn parcel: a kraft box, its lid band, Claude-orange tape; s = its width"""
    if a <= 0.002 or s <= 1:
        return
    w, h = s, s * 0.78
    x, y = cx - w / 2, cy - h / 2
    r = s * 0.07
    soft_shadow(c, x, y, w, h, r, a=0.18 * a, sigma=s * 0.08, dy=s * 0.04)
    c.drawRRect(rrect(x, y, w, h, r), paint(KRAFT, a))
    c.save()
    c.clipRRect(rrect(x, y, w, h, r), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h * 0.27), paint(KRAFT_LID, a))
    c.drawRect(skia.Rect.MakeXYWH(cx - s * 0.075, y, s * 0.15, h), paint(ACCENT, a))
    c.restore()
    c.drawLine(x, y + h * 0.27, x + w, y + h * 0.27, stroke(KRAFT_EDGE, max(2.0, s * 0.014), a))
    c.drawRRect(rrect(x, y, w, h, r), stroke(KRAFT_EDGE, max(2.0, s * 0.018), a))


def clip_icon(c, cx, cy, s, rgb, a=1.0):
    """a clipboard (paste)"""
    sw = s * 0.075
    c.drawRRect(rrect(cx - s * 0.3, cy - s * 0.3, s * 0.6, s * 0.7, s * 0.08), stroke(rgb, sw, a))
    c.drawRRect(rrect(cx - s * 0.15, cy - s * 0.4, s * 0.3, s * 0.18, s * 0.05), paint(rgb, a))


def icon_chip(c, cx, cy, s, size, draw_icon, fg=INK, bg=WHITE, border=HAIR, a=1.0):
    """kit.chip with a drawn icon instead of a Lucide one; draw_icon(c, x, y, s, rgb, a)"""
    if a <= 0.002:
        return 0
    h = size * 1.9
    iw = size * 1.25
    w = tw(s, "uisb", size) + size * 1.4 + iw
    x = cx - w / 2
    soft_shadow(c, x, cy - h / 2, w, h, h / 2, a=0.12 * a, sigma=size * 0.4, dy=size * 0.15)
    c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), paint(bg, a))
    if border:
        c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), stroke(border, 3, a))
    draw_icon(c, x + size * 0.7 + size * 0.45, cy, size * 1.05, fg, a)
    text(c, s, x + size * 0.7 + iw, cy + size * 0.36, "uisb", size, fg, a)
    return w



# ---------------------------------------------------------------- 1.1cc's computer
BEZEL = (38, 38, 40)
STAND = (206, 201, 191)
DESK = (236, 233, 224)          # the desktop on the screen


def screen_rect(m):
    x, y, w, h = m
    return x + 40, y + 40, w - 80, h - 80


def monitor(c, m, scr_rgb=DESK):
    x, y, w, h = m
    cx = x + w / 2
    c.drawRRect(rrect(cx - 110, y + h - 20, 220, 170, 20), paint(STAND))
    c.drawRRect(rrect(cx - 340, y + h + 130, 680, 50, 25), paint(STAND))
    soft_shadow(c, x, y, w, h, 50, a=0.22)
    c.drawRRect(rrect(x, y, w, h, 50), paint(BEZEL))
    sx, sy, sw, sh = screen_rect(m)
    c.drawRRect(rrect(sx, sy, sw, sh, 18), paint(scr_rgb))


# ---------------------------------------------------------------- this clip's pieces
TERM_BG, TERM_BAR, TERM_LINE, TERM_DIM = (38, 37, 34), (29, 28, 26), (66, 64, 59), (128, 124, 116)
SYN = [ACCENT, (226, 222, 212), (150, 186, 120), (214, 160, 110), (140, 168, 210), (120, 116, 108)]   # code colours on dark


def cc_mark(c, cx, cy, s, a=1.0, shadow=True, badge_=True):
    """Claude Code's mark: a dark terminal squircle with an orange `>` and a cream `_`; Claude's tile as a badge"""
    if a <= 0.002:
        return
    x, y = cx - s / 2, cy - s / 2
    r = s * 0.24
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    if shadow:
        soft_shadow(c, x, y, s, s, r, a=0.22, sigma=s * 0.06, dy=s * 0.03)
    c.drawRRect(rrect(x, y, s, s, r), paint(TERM_BG))
    p = skia.Path()
    p.moveTo(x + s * 0.22, y + s * 0.30)
    p.lineTo(x + s * 0.42, y + s * 0.47)
    p.lineTo(x + s * 0.22, y + s * 0.64)
    c.drawPath(p, stroke(ACCENT, s * 0.08))
    c.drawLine(x + s * 0.50, y + s * 0.66, x + s * 0.74, y + s * 0.66, stroke(CREAM, s * 0.08))
    if badge_:
        draw_sprite(c, "claude", x + s * 0.88, y + s * 0.88, s * 0.42, shadow=False)
    if a < 0.999:
        c.restore()


def play_glyph(c, cx, cy, s, rgb, a=1.0):
    p = skia.Path()
    p.moveTo(cx - s * 0.32, cy - s * 0.4)
    p.lineTo(cx + s * 0.42, cy)
    p.lineTo(cx - s * 0.32, cy + s * 0.4)
    p.close()
    c.drawPath(p, paint(rgb, a, StrokeJoin=skia.Paint.kRound_Join))


def pause_glyph(c, cx, cy, s, rgb, a=1.0):
    for dx in (-0.2, 0.2):
        c.drawRRect(rrect(cx + s * dx - s * 0.09, cy - s * 0.38, s * 0.18, s * 0.76, s * 0.05), paint(rgb, a))


def code_glyph(c, cx, cy, s, rgb, a=1.0):
    """</>"""
    sw = s * 0.11
    p = skia.Path()
    p.moveTo(cx - s * 0.22, cy - s * 0.28)
    p.lineTo(cx - s * 0.48, cy)
    p.lineTo(cx - s * 0.22, cy + s * 0.28)
    p.moveTo(cx + s * 0.22, cy - s * 0.28)
    p.lineTo(cx + s * 0.48, cy)
    p.lineTo(cx + s * 0.22, cy + s * 0.28)
    p.moveTo(cx + s * 0.09, cy - s * 0.38)
    p.lineTo(cx - s * 0.09, cy + s * 0.38)
    c.drawPath(p, stroke(rgb, sw, a))


def download_glyph(c, cx, cy, s, rgb, a=1.0):
    sw = s * 0.1
    c.drawLine(cx, cy - s * 0.42, cx, cy + s * 0.12, stroke(rgb, sw, a))
    p = skia.Path()
    p.moveTo(cx - s * 0.24, cy - s * 0.1)
    p.lineTo(cx, cy + s * 0.14)
    p.lineTo(cx + s * 0.24, cy - s * 0.1)
    c.drawPath(p, stroke(rgb, sw, a))
    p2 = skia.Path()
    p2.moveTo(cx - s * 0.42, cy + s * 0.08)
    p2.lineTo(cx - s * 0.42, cy + s * 0.4)
    p2.lineTo(cx + s * 0.42, cy + s * 0.4)
    p2.lineTo(cx + s * 0.42, cy + s * 0.08)
    c.drawPath(p2, stroke(rgb, sw, a))


def puzzle_glyph(c, cx, cy, s, rgb, a=1.0, sw=None):
    """a puzzle piece (Plugins): a square with a knob on top and on the right"""
    sw = sw or s * 0.075
    h = s * 0.62
    x, y = cx - h / 2 - s * 0.06, cy - h / 2 + s * 0.08
    kr = s * 0.12
    p = skia.Path()
    p.moveTo(x, y)
    p.lineTo(x + h * 0.34, y)
    p.arcTo(skia.Rect.MakeXYWH(x + h / 2 - kr, y - kr * 1.7, 2 * kr, 2 * kr), 120, 300, False)
    p.lineTo(x + h, y)
    p.lineTo(x + h, y + h * 0.34)
    p.arcTo(skia.Rect.MakeXYWH(x + h + kr * -0.3, y + h / 2 - kr, 2 * kr, 2 * kr), 210, 300, False)
    p.lineTo(x + h, y + h)
    p.lineTo(x, y + h)
    p.close()
    c.drawPath(p, stroke(rgb, sw, a))


def star_glyph(c, cx, cy, r, rgb, a=1.0):
    p = skia.Path()
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        (p.moveTo if i == 0 else p.lineTo)(cx + math.cos(ang) * rr, cy + math.sin(ang) * rr)
    p.close()
    c.drawPath(p, paint(rgb, a))


def lit_ring(c, x, y, w, h, r, k, a=1.0, sw=10):
    """an orange outline that draws round a rect"""
    if k <= 0:
        return
    p = skia.Path()
    p.addRRect(rrect(x, y, w, h, r))
    draw_on(c, p, stroke(ACCENT, sw, a), ease_in_out(k))


def strike(c, x0, x1, y, k, sw=12):
    if k <= 0:
        return
    c.drawLine(x0, y, lerp(x0, x1, ease_out(k)), y, stroke(RED, sw))


def term_window(c, x, y, w, h, label=True, r=40):
    soft_shadow(c, x, y, w, h, r, a=0.26, sigma=44, dy=20)
    c.drawRRect(rrect(x, y, w, h, r), paint(TERM_BG))
    c.save()
    c.clipRRect(rrect(x, y, w, h, r), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 110), paint(TERM_BAR))
    c.restore()
    for j in range(3):
        c.drawCircle(x + 70 + j * 56, y + 55, 16, paint((78, 76, 70)))
    if label:
        draw_sprite(c, "claude", x + 290, y + 55, 62, shadow=False)
        text(c, "Claude Code", x + 340, y + 76, "uisb", 58, ACCENT)


def term_prompt(c, x, base, typed, t, caret_until, size=66):
    text(c, ">", x, base, "mono", size, ACCENT)
    tx = x + tw("> ", "mono", size)
    text(c, typed, tx, base, "mono", size, CREAM)
    if t < caret_until and int(t * 2.4) % 2 == 0:
        c.drawRect(skia.Rect.MakeXYWH(tx + tw(typed, "mono", size) + 6, base - size * 0.78, size * 0.45, size * 0.95), paint(ACCENT))


def skel_lines(c, x, y, widths, t0, t, step=92, h=36, rgb=TERM_LINE, stagger=0.1):
    for j, lw in enumerate(widths):
        k = smooth((t - t0 - j * stagger) / 0.25)
        if k > 0:
            c.drawRRect(rrect(x, y + j * step, lw * lerp(0.6, 1, k), h, h / 2), paint(rgb, k))


def fit(s, kind, size, wmax):
    while tw(s, kind, size) > wmax and size > 8:
        size *= 0.95
    return size

