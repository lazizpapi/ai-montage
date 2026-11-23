

# ======== this clip's objects (drawn in layers, clip 5's craft) ========
def land(t, t0, dur=0.6, h=170):
    """a drop onto the page: (alpha, dy, lift); the shadow tightens as it lands"""
    k = spring(t, t0, dur)
    return clamp(k * 2.6), -h * (1 - k), (1 - k) * 1.4


def drift_page(t, t0, t1, amt=0.02):
    return 1 + amt * clamp((t - t0) / max(0.1, t1 - t0))


def about(c, cx, cy, s):
    c.translate(cx, cy)
    c.scale(s, s)
    c.translate(-cx, -cy)


def creveal(c, s, cx, base, kind, size, rgb, k, a=1.0):
    reveal(c, s, cx - tw(s, kind, size) / 2, base, kind, size, rgb, k, a)


# ---------------------------------------------------------------- the Cloud: a layered cloud with its picker tag
PUFFS = ((-0.06, -0.12, 0.25), (-0.28, 0.02, 0.165), (0.21, -0.03, 0.20))


def _cloud_unit():
    u = skia.Path()
    u.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-0.46, -0.02, 0.46, 0.20), 0.11, 0.11))
    for cx, cy, r in PUFFS:
        p = skia.Path()
        p.addCircle(cx, cy, r)
        u = skia.Op(u, p, skia.PathOp.kUnion_PathOp)
    return u


CLOUD_U = _cloud_unit()
CL_BODY, CL_FOOT, CL_SEAM = (253, 252, 249), (237, 234, 226), (233, 230, 222)


def cloud2(c, cx, cy, w, a=1.0, lift=0.0, lit=0.0):
    """the Cloud centred on (cx, cy), w wide (x ±0.46 w, y -0.37 w .. +0.20 w): a ground shadow, a soft body shadow, the
    white body, the seams where its puffs meet, a darker foot, a hairline (orange when lit)"""
    if a <= 0.002:
        return
    lay = layer(c, a)
    u = w / 1500
    m = 1 + 1.3 * lift
    c.drawOval(skia.Rect.MakeLTRB(cx - 0.40 * w, cy + 0.165 * w + 34 * u * lift, cx + 0.40 * w, cy + 0.235 * w + 56 * u * lift),
               paint(SH, 0.24 / (1 + 0.5 * lift), MaskFilter=blur(w * 0.028 * m)))
    c.save()
    c.translate(cx, cy + 34 * u * m)
    c.scale(w, w)
    c.drawPath(CLOUD_U, paint(SH, 0.13 / (1 + 0.4 * lift), MaskFilter=blur(50 * u * m / w)))
    c.restore()
    c.save()
    c.translate(cx, cy)
    c.scale(w, w)
    c.drawPath(CLOUD_U, paint(CL_BODY))
    c.save()
    c.clipPath(CLOUD_U, skia.ClipOp.kIntersect, True)
    for px, py, r in PUFFS:                         # the seams: each puff's upper arc where it overlaps another
        p = skia.Path()
        p.addArc(skia.Rect.MakeLTRB(px - r, py - r + 0.012, px + r, py + r + 0.012), 195, 150)
        c.drawPath(p, stroke(CL_SEAM, 6 / w))
    c.drawRect(skia.Rect.MakeLTRB(-0.5, 0.152, 0.5, 0.21), paint(CL_FOOT))
    c.drawRect(skia.Rect.MakeLTRB(-0.5, 0.150, 0.5, 0.150 + 4 / w), paint(CL_SEAM))
    c.restore()
    c.drawPath(CLOUD_U, stroke(mix(HAIR, ACCENT, lit), (3 + 8 * lit) / w))
    c.restore()
    if lay:
        c.restore()


def cloud_glyph(c, cx, cy, s, rgb, a=1.0, sw=None):
    """the cloud as a line icon, s wide"""
    if a <= 0.002:
        return
    c.save()
    c.translate(cx, cy + s * 0.08)
    c.scale(s, s)
    c.drawPath(CLOUD_U, stroke(rgb, (sw or s * 0.09) / s, a))
    c.restore()


def picker_cloud_w():
    return 142 + tw("Cloud", "uisb", 76) + 118


def picker_cloud(c, a=1.0, lift=0.0, lit=0.0):
    """clip 5's environment picker set to Cloud: a dark pill, a cloud, "Cloud", a chevron; 150 px high at scale 1"""
    if a <= 0.002:
        return
    w, h = picker_cloud_w(), PK_H
    x = -w / 2
    shadow2(c, x, -h / 2, w, h, 44, lift, a, k=0.8)
    c.drawRRect(rrect(x, -h / 2, w, h, 44), paint(PK_BG, a))
    c.drawRRect(rrect(x, -h / 2, w, h, 44), stroke(mix(PK_EDGE, ACCENT, lit), 3 + 3 * lit, a))
    cloud_glyph(c, x + 44 + 37, 0, 78, PK_FG, a, 6.5)
    text(c, "Cloud", x + 142, 27, "uisb", 76, PK_FG, a)
    icon(c, "chevron-down", x + w - 62, 4, 50, PK_DIM, a, sw=2.2)


def cloud_tag_xy(cx, cy, w):
    """where the picker sits on a cloud (its right puff), and its scale"""
    return cx + w * 0.325, cy + w * 0.135, w / 1500 * 0.8


def cloud_with_tag(c, cx, cy, w, a=1.0, lift=0.0, lit=0.0, tag=1.0, tag_lit=0.0):
    cloud2(c, cx, cy, w, a, lift, lit)
    if tag > 0.002:
        tx, ty, ts = cloud_tag_xy(cx, cy, w)
        c.save()
        c.translate(tx, ty)
        c.scale(ts, ts)
        picker_cloud(c, tag * a, 0.0, tag_lit)
        c.restore()


# ---------------------------------------------------------------- Claude Code's panel: real code, typed behind Claude's cursor
KW = {"def", "if", "not", "return", "from", "import", "class", "True", "False", "None"}
CODE = ["from flask import Flask",
        "app = Flask(__name__)",
        "",
        "@app.route('/login')",
        "def login(user):",
        "    if not user.ok:",
        "        return False",
        "    session.start(user)",
        "    return True",
        "",
        "def logout(user):",
        "    session.end(user)",
        "    return True",
        "",
        "@app.route('/home')",
        "def home():",
        "    return page('home')"]
CODE_CHARS = sum(len(s) + 4 for s in CODE)


def code_runs(line):
    """(text, colour) runs: keywords orange, strings green, the rest cream"""
    out, i = [], 0
    import re as _re
    for m in _re.finditer(r"'[^']*'|\w+|\s+|[^\w\s']+", line):
        tok = m.group(0)
        if tok.startswith("'"):
            out.append((tok, (150, 186, 120)))
        elif tok in KW:
            out.append((tok, ACCENT))
        elif tok.startswith("@"):
            out.append((tok, (214, 160, 110)))
        else:
            out.append((tok, (226, 222, 212)))
    return out


def cc_panel(c, x, y, w, h, t, p, size=40, rows=None, cursor=True, spin=0.0):
    """Claude Code's dark panel: a title bar (Claude's tile, "Claude Code", a spinner while it works), line numbers, the code
    typed up to p (0..1 of CODE) behind Claude's orange cursor; it scrolls to keep the last line in view"""
    soft_ = shadow2
    soft_(c, x, y, w, h, 34, 0.25)
    c.drawRRect(rrect(x, y, w, h, 34), paint(TERM_BG))
    c.save()
    c.clipRRect(rrect(x, y, w, h, 34), True)
    bar = size * 2.1
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, bar), paint(TERM_BAR))
    c.drawRect(skia.Rect.MakeXYWH(x, y + bar - 3, w, 3), paint((52, 51, 47)))
    for j in range(3):
        c.drawCircle(x + size * 1.1 + j * size * 0.95, y + bar / 2, size * 0.24, paint((78, 76, 70)))
    draw_sprite(c, "claude", x + size * 4.6, y + bar / 2, size * 1.15, shadow=False)
    text(c, "Claude Code", x + size * 5.5, y + bar / 2 + size * 0.38, "uisb", size * 1.05, ACCENT)
    if spin > 0.002:
        spinner(c, x + w - size * 1.3, y + bar / 2, size * 0.42, t, ACCENT, spin, size * 0.12)
    step = size * 1.42
    rows = rows or int((h - bar - size) // step)
    left = p * CODE_CHARS
    done_lines, cur = [], None
    for i, ln in enumerate(CODE):
        n = len(ln) + 4
        if left <= 0:
            break
        shown_ = ln[:int(min(len(ln), left))]
        done_lines.append((i, shown_))
        if left < n:
            cur = (i, shown_)
        left -= n
    first = max(0, len(done_lines) - rows)
    y0 = y + bar + size * 1.45
    tx_end = None
    for r_, (i, s) in enumerate(done_lines[first:]):
        yy = y0 + r_ * step
        rtext(c, str(i + 1), x + size * 2.0, yy, "mono", size * 0.9, (110, 106, 98))
        xx = x + size * 2.7
        for tok, col_ in code_runs(s):
            text(c, tok, xx, yy, "mono", size, col_)
            xx += tw(tok, "mono", size)
        tx_end = (xx, yy)
    c.restore()
    if cursor and tx_end is not None and p < 1:
        cl_cursor(c, tx_end[0] + size * 0.2, tx_end[1] - size * 0.7, 1.0, 1.0, True, ACCENT, size * 0.15)


def spinner(c, cx, cy, r, t, rgb=ACCENT, a=1.0, sw=None):
    if a <= 0.002:
        return
    p = skia.Path()
    p.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), (t * 420) % 360, 270)
    c.drawPath(p, stroke(rgb, sw or r * 0.24, a))


# ---------------------------------------------------------------- code sheets (paper with real code on it)
FILES = [("index.html", ["<html>", "  <body>", "    <h1>Salom</h1>", "  </body>", "</html>"]),
         ("app.py", ["from flask import *", "app = Flask(__name__)", "", "def home():", "    return 'Salom'"]),
         ("style.css", ["body {", "  margin: 0;", "  color: #141413;", "}", ""]),
         ("README.md", ["# Mening ilovam", "", "Ishga tushirish:", "  python app.py", ""])]
SHW, SHH = 640, 780


def code_sheet(c, i, lift=0.0, a=1.0, lit=0.0):
    """sheet i centred on (0, 0): a peach </> square, the file name, a hairline, five lines of its code"""
    if a <= 0.002:
        return
    lay = layer(c, a)
    paper(c, -SHW / 2, -SHH / 2, SHW, SHH, 42, lift)
    x, y = -SHW / 2 + 46, -SHH / 2 + 44
    c.drawRRect(rrect(x, y, 100, 100, 28), paint(PEACH))
    code_glyph(c, x + 50, y + 50, 64, ACCENT)
    name, lines = FILES[i]
    text(c, name, x + 128, y + 68, "uisb", 58, INK)
    c.drawRect(skia.Rect.MakeXYWH(-SHW / 2 + 46, y + 140, SHW - 92, 3), paint(HAIR))
    for j, ln in enumerate(lines):
        col_ = ACCENT if j == 0 else (GREY if ln.strip().startswith(("#", "<", "}")) and j > 0 else INK)
        text(c, ln, x, y + 222 + j * 84, "mono", 46, col_)
    if lit > 0.002:
        lit_ring(c, -SHW / 2 - 6, -SHH / 2 - 6, SHW + 12, SHH + 12, 46, lit, 1.0, 10)
    if lay:
        c.restore()


# ---------------------------------------------------------------- the project folder (clip 5's folder) with a "Proyekt" label
def proj_label(c, cx, cy, s, a=1.0):
    size = s * 0.7
    wt = tw("Proyekt", "uisb", size)
    w = s * 0.95 + s * 0.3 + wt
    code_glyph(c, cx - w / 2 + s * 0.47, cy, s * 0.95, ACCENT, a)
    text(c, "Proyekt", cx - w / 2 + s * 1.25, cy + size * 0.35, "uisb", size, INK, a)


FOLDER_LABEL, FOLDER_TAG, FOLDER_TAG_W = proj_label, picker_cloud, picker_cloud_w


# ---------------------------------------------------------------- computers: a Windows PC, a MacBook
BEZEL2, BEZEL_HI, STAND2, STAND_LOW = (34, 34, 36), (62, 62, 66), (212, 208, 199), (188, 183, 172)
WIN_BLUE = (0, 120, 212)
WIN_WALL = (222, 232, 244)


def windows_logo(c, cx, cy, s, a=1.0, rgb=WIN_BLUE):
    g = s * 0.06
    q = (s - g) / 2
    for i in range(2):
        for j in range(2):
            c.drawRRect(rrect(cx - s / 2 + i * (q + g), cy - s / 2 + j * (q + g), q, q, s * 0.02), paint(rgb, a))


def windows_pc(c, cx, cy, w, a=1.0, lift=0.0, on=1.0, lit=0.0):
    """a desktop monitor centred on its screen (cx, cy), w wide: stand (base, neck), bezel with a lit top edge, the Windows
    desktop (light wallpaper, the logo, a taskbar)"""
    if a <= 0.002:
        return
    lay = layer(c, a)
    h = w * 0.6
    x, y = cx - w / 2, cy - h / 2
    u = w / 1250
    # the stand: a base plate and a neck, with a contact shadow
    by = y + h + 150 * u
    c.drawOval(skia.Rect.MakeLTRB(cx - 330 * u, by + 10 * u + 30 * u * lift, cx + 330 * u, by + 70 * u + 50 * u * lift),
               paint(SH, 0.28 / (1 + 0.5 * lift), MaskFilter=blur(22 * u * (1 + lift))))
    c.drawRRect(rrect(cx - 300 * u, by, 600 * u, 46 * u, 23 * u), paint(STAND2))
    c.drawRRect(rrect(cx - 300 * u, by + 26 * u, 600 * u, 20 * u, 10 * u), paint(STAND_LOW))
    c.drawRect(skia.Rect.MakeXYWH(cx - 70 * u, y + h - 20 * u, 140 * u, 175 * u), paint(STAND2))
    c.drawRect(skia.Rect.MakeXYWH(cx + 30 * u, y + h - 20 * u, 40 * u, 175 * u), paint(STAND_LOW))
    shadow2(c, x, y, w, h, 36 * u, 0.4 + lift)
    c.drawRRect(rrect(x, y, w, h, 36 * u), paint(BEZEL2))
    c.save()
    c.clipRRect(rrect(x, y, w, h, 36 * u), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 7 * u), paint(BEZEL_HI))
    c.restore()
    i = 30 * u
    sx, sy, sw, sh = x + i, y + i, w - 2 * i, h - 2 * i - 26 * u
    c.drawRRect(rrect(sx, sy, sw, sh, 10 * u), paint(mix((26, 26, 28), WIN_WALL, on)))
    if on > 0.002:
        c.save()
        c.clipRRect(rrect(sx, sy, sw, sh, 10 * u), True)
        windows_logo(c, sx + sw / 2, sy + sh * 0.45, sh * 0.34, on)
        tb = 74 * u                                             # the taskbar: centred icons
        c.drawRect(skia.Rect.MakeXYWH(sx, sy + sh - tb, sw, tb), paint(WHITE, 0.82 * on))
        ix = sx + sw / 2 - 2.5 * 70 * u
        for k in range(5):
            if k == 0:
                windows_logo(c, ix + 35 * u, sy + sh - tb / 2, 38 * u, on)
            else:
                c.drawRRect(rrect(ix + k * 70 * u + 16 * u, sy + sh - tb / 2 - 19 * u, 38 * u, 38 * u, 9 * u),
                            paint((ACCENT, (120, 160, 210), (160, 156, 148), (90, 150, 110))[k - 1], 0.9 * on))
        c.restore()
    c.drawCircle(cx, y + h - 13 * u, 5 * u, paint((80, 80, 84)))
    if lit > 0.002:
        lit_ring(c, x - 14 * u, y - 14 * u, w + 28 * u, h + 28 * u, 46 * u, lit, 1.0, 10)
    if lay:
        c.restore()


MAC_SILVER, MAC_LOW, MAC_EDGE = (216, 216, 220), (190, 190, 196), (170, 170, 176)
MAC_WALL = (236, 232, 244)


def macbook(c, cx, hy, w, a=1.0, lift=0.0, lid=1.0, on=1.0, lit=0.0, screen=None):
    """a MacBook from the front, hy = the hinge: the base (silver, a darker foot, the notch) and the lid; lid 1 = open, 0 = shut
    (the screen face folds down onto the base under a perspective); the user's Apple logo on the screen; screen(c, x, y, w, h)
    may draw something else on it"""
    if a <= 0.002:
        return
    lay = layer(c, a)
    u = w / 1150
    sw_, sh_ = w * 0.80, w * 0.53
    x0 = cx - sw_ / 2
    m = 1 + 1.2 * lift
    c.drawOval(skia.Rect.MakeLTRB(cx - w * 0.47, hy + 18 * u + 30 * u * lift, cx + w * 0.47, hy + 78 * u + 50 * u * lift),
               paint(SH, 0.30 / (1 + 0.5 * lift), MaskFilter=blur(24 * u * m)))
    # the lid: its four corners, folding down about the hinge
    e = clamp(lid)
    top = hy - sh_ * e
    spread = sw_ * 0.03 * (1 - e)
    mtx = skia.Matrix()
    mtx.setPolyToPoly([skia.Point(x0, hy - sh_), skia.Point(x0 + sw_, hy - sh_), skia.Point(x0 + sw_, hy), skia.Point(x0, hy)],
                      [skia.Point(x0 - spread, top), skia.Point(x0 + sw_ + spread, top), skia.Point(x0 + sw_, hy), skia.Point(x0, hy)])
    if e > 0.02:
        c.save()
        c.concat(mtx)
        shadow2(c, x0, hy - sh_, sw_, sh_, 26 * u, 0.3 + lift, 1.0, 0.8)
        c.drawRRect(rrect(x0, hy - sh_, sw_, sh_, 26 * u), paint(BEZEL2))
        i = 22 * u
        bx, by_, bw, bh = x0 + i, hy - sh_ + i, sw_ - 2 * i, sh_ - 2 * i - 10 * u
        dim = mix((26, 26, 28), MAC_WALL, on * smooth(e * 1.4))
        c.drawRRect(rrect(bx, by_, bw, bh, 8 * u), paint(dim))
        if on * e > 0.05:
            c.save()
            c.clipRRect(rrect(bx, by_, bw, bh, 8 * u), True)
            if screen:
                screen(c, bx, by_, bw, bh)
            else:
                c.drawRect(skia.Rect.MakeXYWH(bx, by_, bw, 34 * u), paint(WHITE, 0.7 * on))      # the menu bar
                draw_sprite(c, "apple", bx + 40 * u, by_ + 17 * u, 24 * u, on, shadow=False)
                draw_sprite(c, "apple", bx + bw / 2, by_ + bh * 0.52, bh * 0.36, on, shadow=False)
            c.restore()
        c.restore()
    else:
        pass
    if e < 0.3:                                               # shut: the lid's back, seen from a little above, on the base
        k = smooth((0.3 - e) / 0.3)
        lh = w * 0.15 * k
        top = round_poly([(cx - w * 0.43, hy - lh), (cx + w * 0.43, hy - lh), (cx + w * 0.49, hy + 2 * u), (cx - w * 0.49, hy + 2 * u)],
                         [14 * u, 14 * u, 8 * u, 8 * u])
        c.drawPath(top, paint(MAC_SILVER))
        c.drawPath(top, stroke(MAC_EDGE, 3 * u))
        c.drawRect(skia.Rect.MakeLTRB(cx - w * 0.43 + 10 * u, hy - lh + 2 * u, cx + w * 0.43 - 10 * u, hy - lh + 6 * u), paint(WHITE, 0.6 * k))
        if lh > 30 * u:
            c.save()
            c.translate(cx, hy - lh / 2)
            c.scale(1.0, 0.42)                                # the logo lies flat on the lid
            draw_sprite(c, "apple", 0, 0, lh * 1.25, 0.22 * k, shadow=False)
            c.restore()
    # the base
    c.drawRRect(rrect(cx - w / 2, hy - 4 * u, w, 48 * u, 22 * u), paint(MAC_SILVER))
    c.drawRRect(rrect(cx - w / 2, hy + 22 * u, w, 22 * u, 11 * u), paint(MAC_LOW))
    c.drawRRect(rrect(cx - w * 0.09, hy - 4 * u, w * 0.18, 16 * u, 8 * u), paint(MAC_EDGE))
    if lit > 0.002:
        lit_ring(c, x0 - 16 * u, hy - sh_ - 16 * u, sw_ + 32 * u, sh_ + 32 * u, 36 * u, lit, 1.0, 10)
    if lay:
        c.restore()


TRUNK, LEAF, LEAF_D = (168, 128, 92), (186, 206, 160), (168, 190, 142)


def tree(c, cx, ground, s, k=1.0):
    """a flat tree that grows up from the ground with k"""
    if k <= 0.002:
        return
    e = spring(k, 0, 1)
    c.save()
    c.translate(cx, ground)
    c.scale(lerp(0.6, 1, e), e)
    c.drawOval(skia.Rect.MakeLTRB(-s * 0.3, -s * 0.03, s * 0.3, s * 0.05), paint(SH, 0.18, MaskFilter=blur(s * 0.03)))
    c.drawRRect(rrect(-s * 0.05, -s * 0.5, s * 0.1, s * 0.5, s * 0.03), paint(TRUNK))
    c.drawCircle(-s * 0.18, -s * 0.56, s * 0.22, paint(LEAF_D))
    c.drawCircle(s * 0.2, -s * 0.58, s * 0.24, paint(LEAF_D))
    c.drawCircle(0, -s * 0.74, s * 0.32, paint(LEAF))
    c.drawCircle(-s * 0.1, -s * 0.84, s * 0.14, paint((200, 218, 176)))
    c.restore()


# ---------------------------------------------------------------- Anthropic's server: a rack of three units with an open top
SRV_BG, SRV_HI, SRV_LOW, SRV_SLOT = (46, 45, 42), (70, 68, 63), (36, 35, 33), (64, 62, 58)
LED_OFF, LED_ON = (88, 86, 80), (70, 196, 116)


def rack_geo(w):
    uh, gap = w * 0.2, w * 0.03
    return uh, gap, 3 * uh + 2 * gap


def server_rack(c, cx, cy, w, t, a=1.0, lift=0.0, leds_from=None, flashes=(), plate=None, count=None, count_bump=0.0):
    """three dark units centred on (cx, cy); LEDs light in a wave from leds_from, flash at each time in flashes; plate(c, x, y,
    w, h) draws on the top unit's label plate; count = the "N ta fayl" on its right"""
    if a <= 0.002:
        return
    lay = layer(c, a)
    uh, gap, tot = rack_geo(w)
    y0 = cy - tot / 2
    u = w / 1400
    m = 1 + 1.2 * lift
    c.drawOval(skia.Rect.MakeLTRB(cx - w * 0.47, cy + tot / 2 - 10 * u + 30 * u * lift, cx + w * 0.47, cy + tot / 2 + 60 * u + 50 * u * lift),
               paint(SH, 0.3 / (1 + 0.5 * lift), MaskFilter=blur(26 * u * m)))
    shadow2(c, cx - w / 2, y0, w, tot, 30 * u, 0.4 + lift)
    # the open top: a dark slot the files go into
    c.drawRRect(rrect(cx - w / 2 + 40 * u, y0 - 26 * u, w - 80 * u, 40 * u, 14 * u), paint((28, 27, 25)))
    for k in range(3):
        y = y0 + k * (uh + gap)
        c.drawRRect(rrect(cx - w / 2, y, w, uh, 30 * u), paint(SRV_BG))
        c.save()
        c.clipRRect(rrect(cx - w / 2, y, w, uh, 30 * u), True)
        c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, y, w, 7 * u), paint(SRV_HI))
        c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, y + uh * 0.82, w, uh * 0.18), paint(SRV_LOW))
        c.restore()
        for v in range(8):
            vx = cx + w * 0.06 + v * w * 0.028
            c.drawRRect(rrect(vx, y + uh * 0.24, w * 0.012, uh * 0.46, w * 0.006), paint(SRV_SLOT))
        for l in range(3):
            lx = cx + w * 0.37 + l * w * 0.04
            on = 0.0
            if leds_from is not None:
                kk = smooth((t - leds_from - k * 0.08 - l * 0.05) / 0.2)
                if kk >= 1:
                    kk = 0.6 + 0.4 * (0.5 + 0.5 * math.sin((t - leds_from) * 8 + k * 1.7 + l * 2.3))
                kk = max([kk] + [bump(t, tf + k * 0.04, 1.0, 0.25) for tf in flashes])
                on = clamp(kk)
            c.drawCircle(lx, y + uh * 0.47, w * 0.013, paint(mix(LED_OFF, LED_ON, on)))
        if k == 0 and plate:
            plate(c, cx - w / 2 + 50 * u, y + uh * 0.16, w * 0.4, uh * 0.62)
    if lay:
        c.restore()


# ---------------------------------------------------------------- B1: the Cloud; the picker becomes its tag; the project plugs in
CA = (2540, 1210, 1700)                     # the cloud: centre, width
PICK_A, PICK_A_S = (1060, 1200), 2.0        # the picker, big, before it flies onto the cloud
FA, FA_W = (930, 1420), 900                # the project folder
SOCK = (CA[0] - CA[2] * 0.46 + 6, CA[1] + CA[2] * 0.09)       # the socket on the cloud's left side
PANEL_A = (CA[0] - CA[2] * 0.08 - 450, CA[1] - CA[2] * 0.205, 900, 560)


def cable_pts():
    h, x0, y0, x1, y1, ft = folder_geo(FA_W)
    a_ = (FA[0] + x1 - 30, FA[1] + y1 - 120)
    b_ = (SOCK[0] - 46, SOCK[1])
    ctrl = ((a_[0] + b_[0]) / 2, max(a_[1], b_[1]) + 220)
    return a_, ctrl, b_


def qpt(p0, p1, p2, k):
    return ((1 - k) ** 2 * p0[0] + 2 * (1 - k) * k * p1[0] + k ** 2 * p2[0],
            (1 - k) ** 2 * p0[1] + 2 * (1 - k) * k * p1[1] + k ** 2 * p2[1])


def plug_head(c, x, y, ang, a=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(math.degrees(ang))
    c.drawRRect(rrect(-70, -36, 82, 72, 18), paint((58, 56, 52), a))
    c.drawRRect(rrect(-70, -36, 82, 12, 6), paint((88, 85, 80), a))
    for dy in (-15, 15):
        c.drawRRect(rrect(10, dy - 6, 34, 12, 4), paint((196, 192, 184), a))
    c.restore()


def cable(c, t, k, plugged, flow):
    p0, p1, p2 = cable_pts()
    if k <= 0:
        return
    n = 40
    path = skia.Path()
    for i in range(int(n * k) + 1):
        x, y = qpt(p0, p1, p2, min(k, i / n))
        (path.moveTo if i == 0 else path.lineTo)(x, y)
    xe, ye = qpt(p0, p1, p2, k)
    path.lineTo(xe, ye)
    c.drawPath(path, stroke(SH, 30, 0.15, MaskFilter=blur(10)))
    c.drawPath(path, stroke((58, 56, 52), 24))
    c.drawPath(path, stroke((84, 81, 76), 6))
    if flow > 0.002:
        pf = stroke(ACCENT, 10, flow)
        pf.setPathEffect(skia.DashPathEffect.Make([4, 40], -t * 160))
        c.drawPath(path, pf)
    xa, ya = qpt(p0, p1, p2, max(0, k - 0.02))
    ang = math.atan2(ye - ya, xe - xa)
    plug_head(c, xe, ye, ang)


def socket(c, a=1.0, lit=0.0):
    x, y = SOCK
    c.drawRRect(rrect(x - 40, y - 52, 70, 104, 22), paint((52, 50, 46), a))
    c.drawRRect(rrect(x - 40, y - 52, 70, 104, 22), stroke(mix((52, 50, 46), ACCENT, lit), 5, a))


def sheet_a_xf(i, t):
    """a code sheet rising out of the folder and flying into the cloud's panel: (x, y, s, rot, lift, alpha) or None"""
    t0 = P1_SHEETS[i]
    k = seg(t, t0, t0 + 0.85)
    if k <= 0 or k >= 1:
        return None
    h, x0, y0, x1, y1, ft = folder_geo(FA_W)
    xs, ys = FA[0] + (i - 1) * 160, FA[1] + y0 + h * 0.3
    xm, ym = (FA[0] + SOCK[0]) / 2 + 80, CA[1] - 520
    px, py, pw, ph = PANEL_A
    xe, ye = px + pw * (0.3 + 0.2 * i), py + ph * 0.55
    kx = ease_in_out(k)
    ky = k
    x = (1 - kx) ** 2 * xs + 2 * (1 - kx) * kx * xm + kx ** 2 * xe
    y = (1 - ky) ** 2 * ys + 2 * (1 - ky) * ky * ym + ky ** 2 * ye
    s = lerp(0.42, 0.5, spring(t, t0, 0.3)) * lerp(1, 0.25, smooth(seg(t, t0 + 0.5, t0 + 0.85)))
    return x, y, s, (i - 1) * 5 * math.sin(math.pi * k), math.sin(math.pi * k) * 1.1, 1 - smooth(seg(t, t0 + 0.7, t0 + 0.85))


def p1_write(t):
    return clamp((t - P1_WRITE[0]) / (P1_WRITE[1] - P1_WRITE[0])) * 0.62


def s_cloud(c, t):
    page(c)
    c.save()
    about(c, W / 2, H / 2, drift_page(t, 0.5, B1[1]))
    cx, cy, cw = CA
    # the cloud drops in; the picker lands big, then flies onto the cloud and is its tag
    a, dy, lift = land(t, P1_CLOUD, 0.7, 200)
    ok_lit = show_k(t, P1_OK, None, 0.35)
    tag_on = 1.0 if t >= P1_TAGFLY[1] else 0.0
    sock_a = smooth(seg(t, P1_LINE[0] - 0.2, P1_LINE[0] + 0.1))
    if a > 0:
        c.save()
        c.translate(0, dy)
        cloud_with_tag(c, cx, cy, cw, a, lift, 0.5 * ok_lit, tag_on, show_k(t, P1_TAGFLY[1], P1_TAGFLY[1] + 0.5, 0.2, 0.4))
        if t >= P1_CLOUD + 0.2:
            creveal(c, "Cloud", cx - cw * 0.06, cy - cw * 0.215, "serif", 150, INK, seg(t, P1_PICK + 0.1, P1_PICK + 0.55))
        socket(c, sock_a, smooth(seg(t, P1_PLUG, P1_PLUG + 0.2)))
        c.restore()
    # Claude Code's panel inside the cloud: it opens out of the socket's side once the files arrive
    pk = spring(t, P1_PANEL, 0.55)
    if pk > 0.002:
        px, py, pw, ph = PANEL_A
        c.save()
        about(c, px + pw / 2, py + ph / 2, lerp(0.6, 1.0, pk))
        lay = layer(c, clamp(pk * 2.5))
        cc_panel(c, px, py, pw, ph, t, p1_write(t), 38, None, t >= P1_WRITE[0], smooth(seg(t, P1_WRITE[0], P1_WRITE[0] + 0.3)))
        if lay:
            c.restore()
        c.restore()
        ring_burst(c, px + pw / 2, py + ph / 2, t, P1_OK - 0.02, 240, 420, GREEN, 0.45)
    # the project folder: drops in; the sheets rise out of it and fly along the cable into the panel
    fa, fdy, flift = land(t, P1_PROJ, 0.6, 180)
    def draw_sheets(cc, inside):
        for i in range(3):
            xf = sheet_a_xf(i, t)
            if xf is None or (seg(t, P1_SHEETS[i], P1_SHEETS[i] + 0.85) < 0.22) != inside:
                continue
            x, y, s, rot, lf, al = xf
            cc.save()
            cc.translate(x, y)
            cc.rotate(rot)
            cc.scale(s, s)
            code_sheet(cc, i, lf, al)
            cc.restore()

    if fa > 0:
        def mid(cc):
            cc.save()
            cc.translate(-FA[0], -(FA[1] + fdy))
            draw_sheets(cc, True)
            cc.restore()
        c.save()
        c.translate(FA[0], FA[1] + fdy)
        left_ = sum(1 for i in range(3) if t >= P1_SHEETS[i])
        folder2(c, FA_W, 0.0, fa, flift, clamp(1 - left_ / 3), 1.0, 0.0, mid=mid)
        c.restore()
    draw_sheets(c, False)
    # the cable plugs into the cloud
    k = ease_in_out(seg(t, P1_LINE[0], P1_PLUG))
    cable(c, t, k, t >= P1_PLUG, smooth(seg(t, P1_SHEETS[0] - 0.2, P1_SHEETS[0] + 0.2)))
    ring_burst(c, SOCK[0], SOCK[1], t, P1_PLUG, 70, 200, ACCENT, 0.45)
    # the big picker, flying onto the cloud
    if t < P1_TAGFLY[1]:
        kp = spring(t, P1_PICK, 0.55)
        if kp > 0:
            e = ease_in_out(seg(t, P1_TAGFLY[0], P1_TAGFLY[1]))
            tx, ty, ts = cloud_tag_xy(cx, cy, cw)
            x = lerp(PICK_A[0], tx, e)
            y = lerp(PICK_A[1], ty, e) - math.sin(math.pi * e) * 260 + 60 * (1 - kp)
            s = lerp(PICK_A_S, ts, e) * lerp(0.92, 1, kp)
            c.save()
            c.translate(x, y)
            c.rotate(-5 * math.sin(math.pi * e))
            c.scale(s, s)
            picker_cloud(c, clamp(kp * 2.4), 0.2 + 1.3 * math.sin(math.pi * e))
            c.restore()
    done_disc(c, cx + cw * 0.33, cy - cw * 0.25, 84, seg(t, P1_OK, P1_OK + 0.35))
    c.restore()


# ---------------------------------------------------------------- F1: the Cloud picker -> "Qulay" (right of the head)
FC_X, FC_Y, FC_W = 2600, 420, 940


def f1_card(c, t):
    if not (F1_IN <= t < B2[0] + TIN):
        return
    k = spring(t, F1_IN, 0.6)
    grow = spring(t, F1_QULAY - 0.16, 0.55)
    h = lerp(300, 560, grow)
    c.save()
    c.translate(FC_X + FC_W / 2, FC_Y + 150 + 60 * (1 - k))
    sc = lerp(0.93, 1.0, k)
    c.scale(sc, sc)
    c.translate(-FC_W / 2, -150)
    lay = layer(c, clamp(k * 2.4))
    shadow2(c, 0, 0, FC_W, h, 56, 0.3)
    c.drawRRect(rrect(0, 0, FC_W, h, 56), paint(CREAM))
    c.drawRRect(rrect(0, 0, FC_W, h, 56), stroke(HAIR, 3))
    ps = 1.14
    pw = picker_cloud_w() * ps
    kp = spring(t, F1_IN + 0.06, 0.55)
    c.save()
    c.translate(64 + pw / 2, 150 + 24 * (1 - kp))
    c.scale(ps, ps)
    picker_cloud(c, clamp(kp * 2.5))
    c.restore()
    if grow > 0.02:
        c.drawRect(skia.Rect.MakeXYWH(64, 300, (FC_W - 128) * ease_out_quart(seg(t, F1_QULAY - 0.12, F1_QULAY + 0.4)), 3), paint(HAIR))
        reveal(c, "Qulay", 64, 466, "serif", 140, INK, seg(t, F1_QULAY, F1_QULAY + 0.45))
        km = seg(t, F1_QULAY + 0.05, F1_QULAY + 0.5)
        if km > 0:
            c.save()
            c.translate(64 + tw("Qulay", "serif", 140) + 110, 420)
            sc2 = lerp(0.6, 1.0, spring(t, F1_QULAY + 0.05, 0.45))
            c.rotate(10 * (1 - smooth(km)) * math.cos(km * 7))
            c.scale(sc2, sc2)
            c.drawCircle(0, 6, 72, paint(SH, 0.25 * clamp(km * 3), MaskFilter=blur(12)))
            c.drawCircle(0, 0, 72, paint(GREEN, clamp(km * 3)))
            icon(c, "thumbs-up", 0, -2, 78, WHITE, clamp(km * 3), sw=2.2)
            c.restore()
    if lay:
        c.restore()
    c.restore()


# ---------------------------------------------------------------- B2a: Windows; Koʻchada with the Mac; the camera pulls back; an Ish sheet into the Cloud
PCB, PCB_W = (1040, 1000), 1250             # the PC's screen centre and width (world)
MACB, MACB_W = (2880, 1430), 1100           # the Mac: hinge centre and width (world)
GROUND = 1560
CAM_P, CAM_Z = (1920, 2080), 0.70           # the pull-back: about this point, to this zoom
CB, CB_W = (1920, 420), 1020                # the cloud on screen
TASK_XY, TASK_WH = (1990, 860), (760, 420)


def camB(t):
    return lerp(1.0, CAM_Z, ease_in_out(seg(t, P2_CAM[0], P2_CAM[1])))


def to_screen(t, x, y):
    z = camB(t)
    return CAM_P[0] + (x - CAM_P[0]) * z, CAM_P[1] + (y - CAM_P[1]) * z


def mac_carry(t):
    """the Mac carried along the street on "yuraman": (dx, dy, lift)"""
    k = seg(t, P2_WALK[0], P2_WALK[1])
    if k <= 0 or k >= 1:
        return 0.0, 0.0, 0.0
    lift = math.sin(math.pi * k)
    return 220 * math.sin(math.pi * k) * 0.9, -60 * lift - 22 * abs(math.sin(k * math.pi * 3)) * lift, lift * 1.2


def task_sheet(c, t, a=1.0, lift=0.0):
    """the "Ish" sheet centred on (0, 0): a peach list square, "Ish", a Claude Code prompt row being typed"""
    w, h = TASK_WH
    paper(c, -w / 2, -h / 2, w, h, 44, lift, a)
    x, y = -w / 2 + 50, -h / 2 + 48
    c.drawRRect(rrect(x, y, 104, 104, 28), paint(PEACH, a))
    icon(c, "clipboard-list", x + 52, y + 52, 66, ACCENT, a, sw=2.2)
    reveal(c, "Ish", x + 136, y + 80, "serif", 104, INK, seg(t, P2_TASK + 0.1, P2_TASK + 0.5), a)
    ry = y + 190
    c.drawRRect(rrect(x, ry, w - 100, 150, 34), paint(TERM_BG, a))
    text(c, ">", x + 40, ry + 96, "mono", 66, ACCENT, a)
    typed = typed_at(TASK_TEXT, t, P2_TYPE[0], P2_TYPE[1])
    text(c, typed, x + 100, ry + 94, "mono", 48, CREAM, a)
    if P2_TYPE[0] - 0.3 < t < P2_TFLY[0] and int(t * 2.4) % 2 == 0:
        c.drawRect(skia.Rect.MakeXYWH(x + 104 + tw(typed, "mono", 48), ry + 50, 22, 54), paint(ACCENT, a))


def cable_line(c, t, p0, p2, k, flow, sag=160):
    if k <= 0:
        return
    p1 = ((p0[0] + p2[0]) / 2, (p0[1] + p2[1]) / 2 + sag)
    path = skia.Path()
    n = 36
    for i in range(int(n * k) + 1):
        x, y = qpt(p0, p1, p2, min(k, i / n))
        (path.moveTo if i == 0 else path.lineTo)(x, y)
    x, y = qpt(p0, p1, p2, k)
    path.lineTo(x, y)
    c.drawPath(path, stroke(SH, 24, 0.12, MaskFilter=blur(8)))
    c.drawPath(path, stroke((58, 56, 52), 18))
    if flow > 0.002:
        pf = stroke(ACCENT, 8, flow)
        pf.setPathEffect(skia.DashPathEffect.Make([4, 34], -t * 150))
        c.drawPath(path, pf)


def s_devices(c, t):
    page(c)
    z = camB(t)
    c.save()
    about(c, W / 2, H / 2, drift_page(t, B2[0] + TIN, P2_CAM[0], 0.015))
    c.save()
    c.translate(CAM_P[0], CAM_P[1])
    c.scale(z, z)
    c.translate(-CAM_P[0], -CAM_P[1])
    # the street (behind the Mac): ground, trees, the Koʻchada pin
    ga = smooth(seg(t, P2_KOCHA - 0.05, P2_KOCHA + 0.3))
    if ga > 0:
        c.drawRRect(rrect(2050, GROUND - 4, 1720 * ease_out_quart(seg(t, P2_KOCHA - 0.05, P2_KOCHA + 0.5)), 8, 4), paint(HAIR, ga))
        tree(c, 2190, GROUND, 470, seg(t, P2_KOCHA + 0.05, P2_KOCHA + 0.6))
        tree(c, 3600, GROUND, 400, seg(t, P2_KOCHA + 0.15, P2_KOCHA + 0.7))
        ka = spring(t, P2_KOCHA, 0.5)
        chip(c, MACB[0], 640 + 40 * (1 - ka), "Koʻchada", 74, INK, WHITE, "map-pin", clamp(ka * 2.4))
    # the Windows PC
    a, dy, lift = land(t, P2_WIN, 0.6, 180)
    lit_w = show_k(t, P2_RING_WIN, P2_RING_WIN + 0.6, 0.25, 0.35)
    if a > 0:
        windows_pc(c, PCB[0], PCB[1] + dy, PCB_W, a, lift, 1.0, lit_w)
        creveal(c, "Windows", PCB[0], PCB[1] + PCB_W * 0.3 + 330, "uisb", 88, INK, seg(t, P2_WIN + 0.2, P2_WIN + 0.6))
    # the Mac, carried along the street on "yuraman"
    a, dy, lift = land(t, P2_MAC, 0.6, 180)
    lit_m = show_k(t, P2_RING_MAC, P2_RING_MAC + 0.6, 0.25, 0.35)
    if a > 0:
        mx, my, ml = mac_carry(t)
        macbook(c, MACB[0] + mx, MACB[1] + dy + my, MACB_W, a, lift + ml, 1.0, 1.0, lit_m)
        creveal(c, "Mac", MACB[0], GROUND + 140, "uisb", 88, INK, seg(t, P2_MAC + 0.2, P2_MAC + 0.6))
    c.restore()
    c.restore()
    # screen space from here: the Ish sheet, the cloud, the cables
    sp = to_screen(t, PCB[0], PCB[1] - PCB_W * 0.3)
    sm = to_screen(t, MACB[0], MACB[1] - MACB_W * 0.53)
    ring_burst(c, *to_screen(t, *PCB), t, P2_RING_WIN, 260, 600, ACCENT, 0.5)
    ring_burst(c, *to_screen(t, MACB[0], MACB[1] - MACB_W * 0.27), t, P2_RING_MAC, 240, 560, ACCENT, 0.5)
    run = smooth(seg(t, P2_RUN, P2_RUN + 0.3))
    lk = ease_in_out(seg(t, P2_LINES[0], P2_LINES[1]))
    cable_line(c, t, (sp[0] + 120, sp[1] - 8), (CB[0] - CB_W * 0.25, CB[1] + CB_W * 0.19), lk, run, 120)
    cable_line(c, t, (sm[0] - 120, sm[1] - 8), (CB[0] + CB_W * 0.25, CB[1] + CB_W * 0.19), lk, run, 120)
    # the Ish sheet; it flies up into the cloud (behind it at the end)
    tk = ease_in_out(seg(t, P2_TFLY[0], P2_TFLY[1]))
    a, dy, lift = land(t, P2_TASK, 0.6, 160)

    def task_draw(cc):
        x = lerp(TASK_XY[0], CB[0], tk)
        y = lerp(TASK_XY[1] + dy, CB[1] + 40, tk ** 1.4) - math.sin(math.pi * tk) * 120
        s = lerp(1.0, 0.3, tk)
        cc.save()
        cc.translate(x, y)
        cc.rotate(-4 * math.sin(math.pi * tk))
        cc.scale(s, s)
        task_sheet(cc, t, a * (1 - smooth(seg(tk, 0.75, 1.0))), lift + 1.2 * math.sin(math.pi * tk))
        cc.restore()

    if a > 0 and tk < 0.62:
        task_draw(c)
    ka, kdy, klift = land(t, P2_CLOUD, 0.6, 220)
    if ka > 0:
        cloud_with_tag(c, CB[0], CB[1] + kdy, CB_W, ka, klift, 0.6 * run, 1.0, show_k(t, P2_RUN, None, 0.3))
        creveal(c, "Cloud", CB[0] - CB_W * 0.06, CB[1] + kdy - CB_W * 0.2, "serif", 120, INK, seg(t, P2_CLOUD + 0.1, P2_CLOUD + 0.5))
        spinner(c, CB[0] - CB_W * 0.06, CB[1] + kdy + CB_W * 0.06, 40, t, ACCENT, run * ka, 11)
    if a > 0 and 0.62 <= tk < 1:
        c.save()
        c.clipPath(cloud_path(CB[0], CB[1] + kdy, CB_W), skia.ClipOp.kDifference, True)
        task_draw(c)
        c.restore()


def cloud_path(cx, cy, w):
    p = skia.Path(CLOUD_U)
    p.transform(skia.Matrix.Scale(w, w).postTranslate(cx, cy))
    return p


# ---------------------------------------------------------------- B2b: inside the Cloud: Anthropic's server; the code goes into it
RK, RK_W = (1920, 1250), 1560
ANTH0, ANTH0_W = (1920, 760), 820          # the Anthropic mark, big, before it flies onto the rack's plate
FILE_X = [-0.30, -0.10, 0.10, 0.30]


def rack_plate_xy():
    uh, gap, tot = rack_geo(RK_W)
    y0 = RK[1] - tot / 2
    return RK[0] - RK_W / 2 + 50 + RK_W * 0.2, y0 + uh * 0.47


def file_drop(i, t):
    """(x, y, rot) of code sheet i falling into the rack's top, or None"""
    t0 = P3_FILES[i]
    k = seg(t, t0, t0 + 0.55)
    if k <= 0 or k >= 1:
        return None
    uh, gap, tot = rack_geo(RK_W)
    ytop = RK[1] - tot / 2
    x = RK[0] + FILE_X[i] * RK_W
    y = lerp(-360, ytop + 300, k ** 1.8)
    return x, y, (i - 1.5) * 3 * (1 - k)


def s_server(c, t):
    page(c)
    c.save()
    about(c, W / 2, H / 2, drift_page(t, DIVE[1], PUSH4, 0.02))
    kb = spring(t, DIVE[0] + 0.3, 0.5)
    if kb > 0:
        c.save()
        c.translate(330 + picker_cloud_w() * 0.36, 180 + 30 * (1 - kb))
        c.scale(0.72, 0.72)
        picker_cloud(c, clamp(kb * 2.4))
        c.restore()
    uh, gap, tot = rack_geo(RK_W)
    n = sum(1 for i in range(4) if t >= P3_FILES[i] + 0.45)
    flashes = [P3_FILES[i] + 0.45 for i in range(4)]
    # the files fall into the rack's open top (drawn before the rack, so its front hides them)
    for i in range(4):
        d = file_drop(i, t)
        if d is None:
            continue
        x, y, rot = d
        c.save()
        c.translate(x, y)
        c.rotate(rot)
        c.scale(0.5, 0.5)
        code_sheet(c, i, 0.6)
        c.restore()
    a, dy, lift = land(t, P3_SERVER, 0.65, 260)
    if a > 0:
        def plate(cc, x, y, w, h):
            cc.drawRRect(rrect(x, y, w, h, 20), paint((236, 233, 225)))
            cc.drawRRect(rrect(x, y, w, h, 20), stroke((210, 206, 196), 3))
        def count_draw():
            pass
        server_rack(c, RK[0], RK[1] + dy, RK_W, t, a, lift, P3_WORKS, flashes, plate)
        if n > 0:
            px_, py_ = RK[0] + RK_W * 0.36, RK[1] + dy - tot / 2 + uh * 0.47
        live = smooth(seg(t, P3_LIVE, P3_LIVE + 0.35))
        if live > 0:
            lit_ring(c, RK[0] - RK_W / 2 - 18, RK[1] - tot / 2 - 44, RK_W + 36, tot + 62, 46, seg(t, P3_LIVE, P3_LIVE + 0.45), 1.0, 10, GREEN)
    # the counter, on the right of the rack
    if n > 0:
        ka = spring(t, P3_FILES[0] + 0.45, 0.4)
        pulse = max(bump(t, f, 0.14, 0.22) for f in flashes)
        c.save()
        c.translate(RK[0] + RK_W / 2 + 330, RK[1] - tot / 2 + uh * 0.5)
        c.scale(1 + pulse, 1 + pulse)
        s = f"{n} ta fayl"
        pw = tw("4 ta fayl", "uisb", 76) + 120
        lay = layer(c, clamp(ka * 2.4))
        shadow2(c, -pw / 2, -76, pw, 152, 76, 0.0, 1.0, 0.7)
        c.drawRRect(rrect(-pw / 2, -76, pw, 152, 76), paint(WHITE))
        c.drawRRect(rrect(-pw / 2, -76, pw, 152, 76), stroke(HAIR, 3))
        ctext(c, s, 0, 27, "uisb", 76, INK)
        if lay:
            c.restore()
        c.restore()
    # the Anthropic mark: big, then onto the rack's plate
    ka = spring(t, P3_ANTH, 0.55)
    if ka > 0:
        e = ease_in_out(seg(t, P3_SERVER, P3_SERVER + 0.6))
        tx, ty = rack_plate_xy()
        x = lerp(ANTH0[0], tx, e)
        y = lerp(ANTH0[1] + 50 * (1 - ka), ty + dy, e) - math.sin(math.pi * e) * 120
        s = lerp(ANTH0_W, RK_W * 0.21, e) * lerp(0.9, 1, ka)
        draw_sprite(c, "anthropic", x, y, s, clamp(ka * 2.4), shadow=e < 0.9)
    # ✓ Hammasi shu yerda
    ok = seg(t, P3_LIVE, P3_LIVE + 0.35)
    done_disc(c, RK[0] + RK_W / 2 + 6, RK[1] - tot / 2 - 30, 80, ok)
    sa = spring(t, P3_LIVE + 0.1, 0.45)
    if sa > 0:
        chip(c, RK[0], RK[1] + tot / 2 + 190 + 30 * (1 - sa), "Hammasi shu yerda", 80, GREEN, (236, 246, 239), "check", clamp(sa * 2.4), border=GREEN)
    c.restore()


def s_dive(c, t):
    """the devices page until the dive, then the camera dives into the cloud and the server page comes up"""
    if t < DIVE[0]:
        s_devices(c, t)
        return
    k = ease_in_out(seg(t, DIVE[0], DIVE[1]))
    if k < 1:
        page(c)
        z = lerp(1.0, 8.0, ease_in(k))
        c.save()
        about(c, CB[0], CB[1] + CB_W * 0.05, z)
        lay = layer(c, 1 - smooth(seg(k, 0.45, 0.85)))
        s_devices(c, t)
        if lay:
            c.restore()
        c.restore()
    na = smooth(seg(k, 0.4, 1.0))
    if na > 0.002:
        c.save()
        about(c, W / 2, H / 2, lerp(1.12, 1.0, ease_out_quart(seg(k, 0.4, 1.0))))
        lay = layer(c, na)
        s_server(c, t)
        if lay:
            c.restore()
        c.restore()


# ---------------------------------------------------------------- B2c: you shut the laptop and go out; the Cloud keeps writing
MACD, MACD_W = (930, 1250), 1100
STREET_D = 1820
CD, CD_W = (2720, 1130), 1700
PANEL_D = (CD[0] - CD_W * 0.08 - 450, CD[1] - CD_W * 0.205, 900, 560)


def p4_write(t):
    return 0.42 + 0.58 * clamp((t - P4_WRITE[0]) / (P4_WRITE[1] - P4_WRITE[0]))


def mini_cc(c, x, y, w, h):
    """the laptop's screen while it is open: the same Claude Code panel, small"""
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), paint(TERM_BG))
    cc_panel(c, x, y, w, h, 0.0, 0.42, 24, None, False, 0.0)


def s_away(c, t):
    page(c)
    c.save()
    about(c, W / 2, H / 2, drift_page(t, PUSH4 + 0.6, PUSH5, 0.02))
    # the street
    ga = smooth(seg(t, P4_LID[1] - 0.2, P4_LID[1] + 0.2))
    if ga > 0:
        c.drawRRect(rrect(240, STREET_D - 4, 1520 * ease_out_quart(seg(t, P4_LID[1] - 0.2, P4_LID[1] + 0.4)), 8, 4), paint(HAIR, ga))
        tree(c, 400, STREET_D, 420, seg(t, P4_LID[1] - 0.1, P4_LID[1] + 0.45))
        tree(c, 1640, STREET_D, 360, seg(t, P4_LID[1], P4_LID[1] + 0.55))
        ka = spring(t, P4_LID[1], 0.5)
        chip(c, 1020, STREET_D + 150 + 30 * (1 - ka), "Koʻchada", 70, INK, WHITE, "map-pin", clamp(ka * 2.4))
    # the laptop: lands open, shuts on "koʻchaga", then is carried out onto the street
    a, dy, lift = land(t, PUSH4 + 0.15, 0.6, 160)
    lid = 1 - ease_in_out(seg(t, P4_LID[0], P4_LID[1]))
    kc = ease_in_out(seg(t, P4_CARRY[0], P4_CARRY[1]))
    cl = math.sin(math.pi * kc)
    mx = lerp(MACD[0], 1020, kc)
    my = lerp(MACD[1], STREET_D - 30, kc) - cl * 180
    macbook(c, mx, my + dy, lerp(MACD_W, 900, kc), a, lift + cl * 1.3, lid, 1.0, 0.0, mini_cc)
    # the Cloud, still writing
    (cx, cy), cw = CD, CD_W
    a, dy, lift = land(t, PUSH4 + 0.2, 0.65, 200)
    cloud_with_tag(c, cx, cy + dy, cw, a, lift, 0.0, 1.0, 0.0)
    if a > 0:
        creveal(c, "Cloud", cx - cw * 0.06, cy + dy - cw * 0.215 - 40, "serif", 140, INK, seg(t, PUSH4 + 0.3, PUSH4 + 0.7))
        px, py, pw, ph = PANEL_D
        cc_panel(c, px, py + dy, pw, ph, t, p4_write(t), 40, None, True, a)
    # "N qator", "Davom etyapti"
    lines = sum(1 for i, ln in enumerate(CODE) if ln and p4_write(t) * CODE_CHARS >= sum(len(s) + 4 for s in CODE[:i + 1]))
    by = cy + cw * 0.2 + 190
    k1 = spring(t, P4_WRITE[0] + 0.05, 0.45)
    if k1 > 0:
        c.save()
        c.translate(cx - 420, by + 30 * (1 - k1))
        s = f"{lines} qator"
        pw = tw("15 qator", "uisb", 76) + 120
        lay = layer(c, clamp(k1 * 2.4))
        shadow2(c, -pw / 2, -76, pw, 152, 76, 0.0, 1.0, 0.7)
        c.drawRRect(rrect(-pw / 2, -76, pw, 152, 76), paint(WHITE))
        c.drawRRect(rrect(-pw / 2, -76, pw, 152, 76), stroke(HAIR, 3))
        ctext(c, s, 0, 27, "uisb", 76, INK)
        if lay:
            c.restore()
        c.restore()
    k2 = spring(t, P4_GO - 0.04, 0.45)
    if k2 > 0:
        c.save()
        c.translate(cx + 300, by + 30 * (1 - k2))
        s = "Davom etyapti"
        pw = tw(s, "uisb", 76) + 230
        lay = layer(c, clamp(k2 * 2.4))
        shadow2(c, -pw / 2, -76, pw, 152, 76, 0.0, 1.0, 0.7)
        c.drawRRect(rrect(-pw / 2, -76, pw, 152, 76), paint(ACCENT))
        spinner(c, -pw / 2 + 80, 0, 28, t, WHITE, 1.0, 9)
        text(c, s, -pw / 2 + 140, 27, "uisb", 76, WHITE)
        if lay:
            c.restore()
        c.restore()
    c.restore()


# ---------------------------------------------------------------- B2d: Cloud — GitHub; GitHub into "Keyingi darslar"; Hozircha ✓ Yetarli; held
CE, CE_W = (1010, 860), 1400
GH, GH_W = (2880, 800), 640
NCE = (1240, 1520, 1360, 440)
NCE_SLOT = (NCE[0] + NCE[2] - 250, NCE[1] + NCE[3] / 2)


def gh_xf(t):
    k = seg(t, P5_FLY[0], P5_FLY[1])
    e = ease_in_out(k)
    x = lerp(GH[0], NCE_SLOT[0], e)
    y = lerp(GH[1], NCE_SLOT[1], k ** 1.5) - math.sin(math.pi * k) * 200
    return x, y, lerp(GH_W, 270, e), math.sin(math.pi * k)


def s_github(c, t):
    page(c)
    c.save()
    about(c, W / 2, H / 2, drift_page(t, PUSH5 + 0.6, END, 0.025))
    g = ease_in_out(seg(t, P5_GLIDE[0], P5_GLIDE[1]))           # big in the middle first, then aside for GitHub
    cx, cy, cw = lerp(1920, CE[0], g), lerp(980, CE[1], g), lerp(1750, CE_W, g)
    this = show_k(t, P5_THIS, None, 0.35)
    ok = seg(t, P5_OK, P5_OK + 0.35)
    a, dy, lift = land(t, P5_CLOUD, 0.6, 200)
    cloud_with_tag(c, cx, cy + dy, cw, a, lift, this, 1.0, 0.0)
    if a > 0:
        creveal(c, "Cloud", cx - cw * 0.06, cy + dy - cw * 0.04, "serif", cw * 0.121, INK, seg(t, P5_CLOUD + 0.1, P5_CLOUD + 0.55))
        cc_mark(c, cx - cw * 0.06, cy + dy + cw * 0.095, cw * 0.107, a, shadow=False)
    ring_burst(c, cx, cy - 120, t, P5_THIS, 440, 860, ACCENT, 0.5)
    # the link: a cable with a chain-link joint
    x0, x1, ly = cx + cw * 0.46 + 20, GH[0] - GH_W / 2 - 40, 860
    lk = ease_in_out(seg(t, P5_LINK, P5_LINK + 0.4))
    gx, gy, gs, gl = gh_xf(t)
    left = smooth(seg(t, P5_FLY[0], P5_FLY[0] + 0.4))
    if lk > 0:
        p = stroke((58, 56, 52), 18, 1 - 0.6 * left)
        if left > 0.5:
            p = stroke(MUTED, 10, 0.9)
            p.setPathEffect(skia.DashPathEffect.Make([26, 22], 0))
        c.drawLine(x0, ly, lerp(x0, x1, lk), ly, stroke(SH, 24, 0.12 * (1 - left), MaskFilter=blur(8)))
        c.drawLine(x0, ly, lerp(x0, x1, lk), ly, p)
        jk = spring(t, P5_LINK + 0.3, 0.45)
        if jk > 0:
            c.save()
            c.translate((x0 + x1) / 2, ly)
            c.scale(lerp(0.6, 1, jk), lerp(0.6, 1, jk))
            r = 92
            c.drawCircle(0, 6, r, paint(SH, 0.25 * clamp(jk * 2), MaskFilter=blur(14)))
            c.drawCircle(0, 0, r, paint(WHITE, clamp(jk * 2)))
            c.drawCircle(0, 0, r, stroke(mix(ACCENT, MUTED, left), 6, clamp(jk * 2)))
            icon(c, "link", 0, 0, 96, mix(ACCENT, MUTED, left), clamp(jk * 2), sw=2.2)
            c.restore()
    # the spot GitHub left
    if left > 0:
        dashed_rrect(c, GH[0] - GH_W / 2, GH[1] - GH_W / 2, GH_W, GH_W, GH_W / 2, MUTED, 7, left, 30, 24)
    ga = spring(t, P5_GH, 0.55)
    if ga > 0:
        creveal(c, "GitHub", GH[0], GH[1] + GH_W / 2 + 190, "serif", 150, mix(INK, MUTED, left * 0.7), seg(t, P5_GH + 0.1, P5_GH + 0.55))
    # the next-lessons card
    x, y, w, h = NCE
    na = spring(t, P5_NEXT, 0.6)
    if na > 0:
        c.save()
        c.translate(x, y + 200 * (1 - na))
        lay = layer(c, clamp(na * 2.4))
        paper(c, 0, 0, w, h, 54, (1 - na) * 1.2)
        c.drawRRect(rrect(60, h / 2 - 70, 140, 140, 36), paint(PEACH))
        icon(c, "book-open", 130, h / 2, 90, ACCENT, sw=2.2)
        reveal(c, "Keyingi darslar", 240, h / 2 + 34, "uisb", 92, INK, seg(t, P5_NEXT + 0.1, P5_NEXT + 0.55))
        sa = 1 - smooth(seg(t, P5_FLY[1] - 0.15, P5_FLY[1] + 0.1))
        if sa > 0.002:
            dashed_rrect(c, NCE_SLOT[0] - x - 165, h / 2 - 165, 330, 330, 165, MUTED, 6, sa)
        if lay:
            c.restore()
        c.restore()
    # GitHub (the user's logo): drops in, later flies into the card
    if ga > 0:
        dyg = -200 * (1 - ga)
        draw_sprite(c, "github", gx, gy + dyg * (1 - gl), gs * lerp(0.92, 1, ga) * (1 + 0.08 * gl), clamp(ga * 2.4))
        ring_burst(c, gx, gy, t, P5_GHRING, gs * 0.6, gs * 1.4, ACCENT, 0.45)
    # Hozircha, ✓ Yetarli
    by = cy + cw * 0.2 + 230
    k = spring(t, P5_NOW, 0.45)
    if k > 0:
        chip(c, cx - 300, by + 30 * (1 - k), "Hozircha", 76, GREY, WHITE, None, clamp(k * 2.4))
    k = spring(t, P5_OK, 0.45)
    if k > 0:
        chip(c, cx + 260, by + 30 * (1 - k), "Yetarli", 76, GREEN, (236, 246, 239), "check", clamp(k * 2.4), border=GREEN)
    done_disc(c, cx + cw * 0.33, cy - cw * 0.25, 90, ok)
    c.restore()
