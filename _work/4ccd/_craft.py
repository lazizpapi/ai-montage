

# ======== clip 5's craft pieces (_work/5ccd/render.py), copied as they are ========
# ---------------------------------------------------------------- motion: springs, drift
def spring(t, t0, dur=0.7):
    """a critically damped settle 0 -> 1: quick off the mark, a long soft tail, no overshoot (98 % at t0 + dur)"""
    x = (t - t0) / dur
    if x <= 0:
        return 0.0
    return 1 - (1 + 5.83 * x) * math.exp(-5.83 * x)


def seg(t, t0, t1):
    return clamp((t - t0) / (t1 - t0))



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
    draw_cursor(c, x, y, 8.6, a, press)



# ---------------------------------------------------------------- the app's environment picker
PK_BG, PK_EDGE, PK_FG, PK_DIM = (42, 42, 42), (70, 70, 70), (242, 242, 242), (160, 160, 160)   # the Claude app's dark UI (the user's screenshot)
PK_H = 150


def picker_w():
    return 142 + tw("Local", "uisb", 76) + 118


def picker(c, a=1.0, lift=0.0, lit=0.0):
    """centred on (0, 0): a dark pill, a laptop, "Local", a chevron; 150 px high at scale 1"""
    if a <= 0.002:
        return
    w, h = picker_w(), PK_H
    x = -w / 2
    shadow2(c, x, -h / 2, w, h, 44, lift, a, k=0.8)
    c.drawRRect(rrect(x, -h / 2, w, h, 44), paint(PK_BG, a))
    c.drawRRect(rrect(x, -h / 2, w, h, 44), stroke(mix(PK_EDGE, ACCENT, lit), 3 + 3 * lit, a))
    icon(c, "laptop", x + 44 + 35, 2, 70, PK_FG, a, sw=1.9)
    text(c, "Local", x + 142, 27, "uisb", 76, PK_FG, a)
    icon(c, "chevron-down", x + w - 62, 4, 50, PK_DIM, a, sw=2.2)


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
    return w



# ---------------------------------------------------------------- the folder
F_BACK, F_IN, F_FRONT, F_HI, F_LOW = (188, 96, 67), (150, 72, 49), ACCENT, (233, 150, 121), (201, 105, 74)
FW, FW_W = (2760, 1130), 1150    # its centre and width on the page in scene A
FB, FB_W = (1920, 1550), 1340    # scene B (after the camera move)
FE, FE_W = (1920, 1200), 1560    # the last hold


def folder_geo(w):
    h = w * 0.72
    return h, -w / 2, -h / 2, w / 2, h / 2, -h / 2 + h * 0.24      # h, x0, y0, x1, y1, the closed front's top


def tag_local(w):
    """the Local tag on the front plate: (cx, cy, scale) in the closed front's coordinates"""
    h, x0, y0, x1, y1, ft = folder_geo(w)
    s = w / 860 * 0.72
    return x1 - w * 0.065 - FOLDER_TAG_W() * s / 2, ft + h * 0.15, s


def label_local(w):
    """the app's label on the front plate: (cx, cy, icon size)"""
    h, x0, y0, x1, y1, ft = folder_geo(w)
    return x0 + w * 0.07 + w * 0.2, ft + h * 0.47, w * 0.105


def folder2(c, w, open_=0.0, a=1.0, lift=0.0, stuffed=0.0, label_k=0.0, tag_k=0.0, tag_lit=0.0, tag_bump=0.0, mid=None):
    """the folder centred on (0, 0): ground shadow, back plate + tab, the inside, mid(c) (whatever is in it), papers, the front
    plate tilting open by open_, the app's label and the Local tag on the front"""
    if a <= 0.002:
        return
    h, x0, y0, x1, y1, ft = folder_geo(w)
    r = w * 0.042
    u = w / 860
    lay = layer(c, a)
    # the ground shadow spreads as it lifts
    m = 1 + 1.2 * lift
    c.drawOval(skia.Rect.MakeLTRB(x0 + w * 0.05, y1 - h * 0.05 + 26 * u * lift, x1 - w * 0.05, y1 + h * 0.075 + 40 * u * lift),
               paint(SH, 0.30 / (1 + 0.5 * lift), MaskFilter=blur(w * 0.03 * m)))
    c.drawRRect(rrect(x0 + 14 * u, y0 + h * 0.2 + 34 * u * m, w - 28 * u, h * 0.8, r), paint(SH, 0.14, MaskFilter=blur(40 * u * m)))
    back = round_poly([(x0, y0), (x0 + w * 0.32, y0), (x0 + w * 0.405, y0 + h * 0.115), (x1, y0 + h * 0.115), (x1, y1), (x0, y1)],
                      [r, r * 0.8, r * 0.8, r, r, r])
    c.drawPath(back, paint(F_BACK))
    c.drawRRect(rrect(x0 + w * 0.028, y0 + h * 0.165, w * 0.944, h * 0.62, r * 0.7), paint(F_IN))      # the inside
    if mid:
        mid(c)
    if stuffed > 0.002:                                   # papers kept in it: three tops between the back and the front
        for j, (dx, top, rot) in enumerate(((-0.07, 0.165, -1.6), (0.05, 0.15, 1.2), (-0.01, 0.185, 0.0))):
            kk = clamp(stuffed * 3 - j * 0.6)
            if kk <= 0:
                continue
            c.save()
            c.translate(w * dx, y0 + h * top + h * 0.2 * (1 - smooth(kk)))
            c.rotate(rot)
            c.drawRRect(rrect(-w * 0.39, 6 * u, w * 0.78, h * 0.5, r * 0.6), paint(SH, 0.2, MaskFilter=blur(8 * u)))
            c.drawRRect(rrect(-w * 0.39, 0, w * 0.78, h * 0.5, r * 0.6), paint(WHITE if j == 2 else CREAM))
            c.drawRRect(rrect(-w * 0.39, 0, w * 0.78, h * 0.5, r * 0.6), stroke(HAIR, 2.5 * u))
            c.restore()
    # the front plate, drawn closed under a perspective that tilts its top edge forward
    drop, spread = h * 0.2 * open_, w * 0.052 * open_
    mtx = skia.Matrix()
    mtx.setPolyToPoly([skia.Point(x0, ft), skia.Point(x1, ft), skia.Point(x1, y1), skia.Point(x0, y1)],
                      [skia.Point(x0 - spread, ft + drop), skia.Point(x1 + spread, ft + drop), skia.Point(x1, y1), skia.Point(x0, y1)])
    c.save()
    c.concat(mtx)
    fh = y1 - ft
    c.drawRRect(rrect(x0 + 6 * u, ft - 16 * u, w - 12 * u, fh * 0.5, r), paint(SH, 0.34, MaskFilter=blur(16 * u)))   # its shadow on what is behind
    c.drawRRect(rrect(x0, ft, w, fh, r), paint(F_FRONT))
    c.save()
    c.clipRRect(rrect(x0, ft, w, fh, r), True)
    c.drawRect(skia.Rect.MakeXYWH(x0, ft, w, 9 * u), paint(F_HI))                    # a lit top edge
    c.drawRect(skia.Rect.MakeXYWH(x0, y1 - fh * 0.2, w, fh * 0.2), paint(F_LOW))     # a darker foot
    c.restore()
    c.restore()
    squash = lerp(1.0, 0.9, open_)                        # the labels follow the tilt without being stretched by it
    if label_k > 0.002:                                   # the app's label: a cream sticker with its mark
        lx, ly, ls = label_local(w)
        pt = mtx.mapXY(lx, ly)
        lw, lh = w * 0.44, h * 0.24
        e = spring(label_k, 0, 1)
        c.save()
        c.translate(pt.x(), pt.y())
        c.scale(lerp(0.9, 1, e), lerp(0.9, 1, e) * squash)
        c.drawRRect(rrect(-lw / 2 + 2, -lh / 2 + 7 * u, lw - 4, lh, lh * 0.2), paint(SH, 0.28 * clamp(label_k * 2), MaskFilter=blur(9 * u)))
        c.drawRRect(rrect(-lw / 2, -lh / 2, lw, lh, lh * 0.2), paint(CREAM, clamp(label_k * 2)))
        if label_k >= 1:
            FOLDER_LABEL(c, 0, 0, ls)
        c.restore()
    if tag_k > 0.002:                                     # the Local tag
        tx, ty, ts = tag_local(w)
        pt = mtx.mapXY(tx, ty)
        c.save()
        c.translate(pt.x(), pt.y())
        sc = ts * (1 + 0.12 * tag_bump)
        c.scale(sc, sc * squash)
        FOLDER_TAG(c, tag_k, 0.0, tag_lit)
        c.restore()
    if lay:
        c.restore()




FOLDER_LABEL, FOLDER_TAG, FOLDER_TAG_W = app_mark, picker, picker_w     # this clip sets its own below
