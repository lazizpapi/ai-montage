
# ---------------------------------------------------------------- clip 1's held page, as sprites (c1_sprites.py)
C1_POS = json.load(open(f"{SP}/c1_sprites.json"))
_SPR = {}


def spr(name):
    if name not in _SPR:
        arr = np.array(Image.open(f"{SP}/assets/{name}.png").convert("RGBA"))
        _SPR[name] = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return _SPR[name]


def c1_centre(name):
    im = spr(name)
    x, y = C1_POS[name]
    return x + im.width() / 2, y + im.height() / 2


def c1_sprite(c, name, cx1=None, cy1=None, s=1.0, a=1.0, rot=0.0):
    """clip 1's sprite at its own page place, or with its centre moved to (cx1, cy1), scaled s and turned rot degrees"""
    if a <= 0.002:
        return
    im = spr(name)
    w, h = im.width(), im.height()
    cx0, cy0 = c1_centre(name)
    cx1 = cx0 if cx1 is None else cx1
    cy1 = cy0 if cy1 is None else cy1
    c.save()
    c.translate(cx1, cy1)
    if rot:
        c.rotate(rot)
    c.drawImageRect(im, skia.Rect.MakeXYWH(-w * s / 2, -h * s / 2, w * s, h * s), SAMPLE, skia.Paint(AntiAlias=True, Alphaf=clamp(a)))
    c.restore()


# ---------------------------------------------------------------- this clip's pieces
LED_OFF, LED_ON = (72, 70, 65), (86, 204, 128)
ROOF, ROOF_HI, ROOF_LOW = (64, 61, 56), (98, 94, 87), (44, 42, 39)       # a modern house: white walls, a dark roof
WALL, INSIDE, FLOOR = (232, 226, 214), (250, 248, 242), (238, 233, 222)
KW, FN, STR_, PL, DIMC = ACCENT, (214, 160, 110), (150, 186, 120), (226, 222, 212), (128, 124, 116)
CODE = [[("def ", KW), ("salom", FN), ("(ism):", PL)],
        [("    return ", KW), ('f"Salom, {ism}!"', STR_)],
        [],
        [("agent", PL), (" = ", DIMC), ("Agent", FN), ("(salom)", PL)],
        [("agent", PL), (".run()", PL)]]
CODE_CHARS = sum(len(s) for ln in CODE for s, _ in ln) + len(CODE)


def draw_code(c, x, y, size, step, n=None, lines=CODE, nums=True):
    """real code in Consolas, coloured; n = characters typed so far (None = all); returns the caret (x, baseline)"""
    left = CODE_CHARS if n is None else n
    caret = (x + (tw("99 ", "mono", size) if nums else 0), y)
    for i, ln in enumerate(lines):
        base = y + i * step
        if left <= 0:
            break
        lx = x
        if nums:
            text(c, f"{i + 1:>2}", lx, base, "mono", size, TERM_DIM)
            lx += tw("99 ", "mono", size)
        caret = (lx, base)
        for s, rgb in ln:
            if left <= 0:
                break
            part = s[:int(left)]
            text(c, part, lx, base, "mono", size, rgb)
            lx += tw(part, "mono", size)
            left -= len(s)
            caret = (lx, base)
        left -= 1
    return caret


def picker2(c, label, kind, a=1.0, lift=0.0, lit=0.0):
    """the Claude app's dark environment picker (5ccd's): a laptop or a cloud, the name, a chevron; centred on (0, 0)"""
    if a <= 0.002:
        return
    w, h = 142 + tw(label, "uisb", 76) + 118, PK_H
    x = -w / 2
    shadow2(c, x, -h / 2, w, h, 44, lift, a, k=0.8)
    c.drawRRect(rrect(x, -h / 2, w, h, 44), paint(PK_BG, a))
    c.drawRRect(rrect(x, -h / 2, w, h, 44), stroke(mix(PK_EDGE, ACCENT, lit), 3 + 3 * lit, a))
    if kind == "laptop":
        icon(c, "laptop", x + 79, 2, 70, PK_FG, a, sw=1.9)
    else:
        cloud_glyph(c, x + 79, 2, 74, PK_FG, a, 6.5)
    text(c, label, x + 142, 27, "uisb", 76, PK_FG, a)
    icon(c, "chevron-down", x + w - 62, 4, 50, PK_DIM, a, sw=2.2)


PK_BG, PK_EDGE, PK_FG, PK_DIM = (42, 42, 42), (70, 70, 70), (242, 242, 242), (160, 160, 160)
PK_H = 150


def _cloud_unit():
    """a cloud in a 1000 x 560 box: a rounded base and three lobes, unioned"""
    p = skia.Path()
    p.addRRect(rrect(40, 300, 920, 260, 130))
    for cx, cy, r in ((270, 330, 180), (500, 250, 250), (740, 350, 170)):
        q = skia.Path()
        q.addCircle(cx, cy, r)
        p = skia.Op(p, q, skia.PathOp.kUnion_PathOp)
    return p


CLOUD_P = _cloud_unit()


def cloud_path(cx, cy, w):
    m = skia.Matrix()
    m.setScale(w / 1000, w / 1000)
    m.postTranslate(cx - w / 2, cy - w * 0.28)
    p = skia.Path()
    CLOUD_P.transform(m, p)
    return p


def cloud_glyph(c, cx, cy, s, rgb, a=1.0, sw=None):
    """the cloud as a line glyph, s = its width"""
    c.drawPath(cloud_path(cx, cy + s * 0.02, s), stroke(rgb, sw or s * 0.065, a))


def cloud_obj(c, cx, cy, w, a=1.0, lift=0.0, edge=HAIR, sw=5):
    """the cloud as an object: a warm two-part shadow, a white body, a cream underside, a lit top"""
    if a <= 0.002:
        return
    p = cloud_path(cx, cy, w)
    lay = layer(c, a)
    m = 1 + 1.4 * lift
    for dy, bl, al in ((w * 0.006 * m, w * 0.006 * m, 0.13), (w * 0.03 * m, w * 0.03 * m, 0.15)):
        c.save()
        c.translate(0, dy)
        c.drawPath(p, paint(SH, al / (1 + 0.5 * lift), MaskFilter=blur(bl)))
        c.restore()
    c.drawPath(p, paint(WHITE))
    c.save()
    c.clipPath(p, True)
    c.drawRect(skia.Rect.MakeLTRB(cx - w, cy + w * 0.17, cx + w, cy + w), paint(CREAM_2))     # the underside
    c.restore()
    c.drawPath(p, stroke(edge, sw))
    if lay:
        c.restore()


def avatar(c, cx, cy, r, a=1.0, lit=0.0, tag=1.0, tag_above=True):
    """Siz: an account avatar (a cream disc, an ink head and shoulders), a white ring, the "Siz" tag"""
    if a <= 0.002:
        return
    lay = layer(c, a)
    c.drawCircle(cx + 2, cy + r * 0.12, r, paint(SH, 0.2, MaskFilter=blur(r * 0.12)))
    c.drawCircle(cx, cy + r * 0.3, r * 1.02, paint(SH, 0.12, MaskFilter=blur(r * 0.4)))
    c.drawCircle(cx, cy, r, paint(mix(CREAM_2, PEACH, lit)))
    c.save()
    c.clipPath(skia.Path.Circle(cx, cy, r * 0.96), True)
    c.drawCircle(cx, cy - r * 0.2, r * 0.33, paint(INK))
    c.drawOval(skia.Rect.MakeXYWH(cx - r * 0.62, cy + r * 0.28, r * 1.24, r * 1.0), paint(INK))
    c.restore()
    c.drawCircle(cx, cy, r, stroke(mix(WHITE, ACCENT, lit), r * 0.07 + 4 * lit))
    if tag > 0.01:
        wt = tw("Siz", "uisb", 58) + 70
        ty = cy - r - 96 if tag_above else cy + r + 30
        c.drawRRect(rrect(cx - wt / 2 + 2, ty + 8, wt - 4, 96, 48), paint(SH, 0.2 * tag, MaskFilter=blur(10)))
        c.drawRRect(rrect(cx - wt / 2, ty, wt, 96, 48), paint(INK, tag))
        ctext(c, "Siz", cx, ty + 68, "uisb", 58, WHITE, tag)
    if lay:
        c.restore()


def bot_glyph(c, cx, cy, s, a=1.0):
    """an agent: an ink head with cream eyes, an orange antenna, a small body"""
    c.drawLine(cx, cy - s * 0.42, cx, cy - s * 0.28, stroke(INK, s * 0.05, a))
    c.drawCircle(cx, cy - s * 0.46, s * 0.07, paint(ACCENT, a))
    c.drawRRect(rrect(cx - s * 0.4, cy - s * 0.3, s * 0.8, s * 0.56, s * 0.18), paint(INK, a))
    for dx in (-0.16, 0.16):
        c.drawRRect(rrect(cx + s * dx - s * 0.06, cy - s * 0.12, s * 0.12, s * 0.16, s * 0.06), paint(CREAM, a))
    c.drawRRect(rrect(cx - s * 0.14, cy + s * 0.1, s * 0.28, s * 0.05, s * 0.025), paint(ACCENT, a))
    c.drawRRect(rrect(cx - s * 0.26, cy + s * 0.3, s * 0.52, s * 0.18, s * 0.08), paint(INK, a))


THING_W, THING_H = 520, 340
THINGS = ["kod", "agent", "app"]
THING_NAME = {"kod": "Kod", "agent": "Agent", "app": "App"}


def thing(c, kind, t=999.0, n=None, a=1.0, lift=0.0, lit=0.0):
    """Kod / Agent / App centred on (0, 0) at full size (520 x 340): Kod is a dark editor card with real code, Agent a white
    card with a drawn bot, App a white card with the app mark (5ccd's)"""
    if a <= 0.002:
        return
    w, h = THING_W, THING_H
    x, y = -w / 2, -h / 2
    lay = layer(c, a)
    shadow2(c, x, y, w, h, 40, lift, 1.0, 0.8)
    if kind == "kod":
        c.drawRRect(rrect(x, y, w, h, 40), paint(TERM_BG))
        c.save()
        c.clipRRect(rrect(x, y, w, h, 40), True)
        c.drawRect(skia.Rect.MakeXYWH(x, y, w, 84), paint(TERM_BAR))
        c.restore()
        code_glyph(c, x + 62, y + 42, 54, ACCENT)
        text(c, "Kod", x + 112, y + 62, "uisb", 54, CREAM)
        draw_code(c, x + 36, y + 150, 31, 50, n, CODE[:2] + [[]] + CODE[3:4], nums=False)
    else:
        c.drawRRect(rrect(x, y, w, h, 40), paint(mix(WHITE, PEACH, lit * 0.5)))
        if kind == "agent":
            bot_glyph(c, x + 150, y + h / 2 + 18, 190)
        else:
            app_icon(c, x + 150, y + h / 2, 170)
        text(c, THING_NAME[kind], x + 270, y + h / 2 + 34, "serif", 100, INK)
    c.drawRRect(rrect(x, y, w, h, 40), stroke(mix(HAIR if kind != "kod" else (70, 68, 63), ACCENT, lit), 3 + 5 * lit))
    if lay:
        c.restore()


def laptop(c, cx, cy, w, screen=None, a=1.0, lift=0.0):
    """a laptop in layers (ground shadow, lid with a lit edge, the screen, a base with a darker lip), centred on the lid;
    screen(c, sx, sy, sw, sh) draws what is on it"""
    if a <= 0.002:
        return
    h = w * 0.62
    x, y = cx - w / 2, cy - h / 2
    b = w * 0.034
    u = w / 700
    lay = layer(c, a)
    bw = w * 1.16
    m = 1 + 1.4 * lift
    c.drawOval(skia.Rect.MakeLTRB(cx - bw * 0.48, y + h + 12 * u * m, cx + bw * 0.48, y + h + 60 * u * m), paint(SH, 0.28 / (1 + lift), MaskFilter=blur(18 * u * m)))
    shadow2(c, x, y, w, h, w * 0.04, lift, 0.8)
    c.drawRRect(rrect(x, y, w, h, w * 0.04), paint(BEZEL))
    c.drawRRect(rrect(x + 2 * u, y + 2 * u, w - 4 * u, h * 0.5, w * 0.04), stroke((70, 69, 66), 3 * u))      # a lit top edge
    sx, sy, sw, sh = x + b, y + b, w - 2 * b, h - 2 * b
    c.drawRRect(rrect(sx, sy, sw, sh, w * 0.012), paint(DESK))
    if screen:
        c.save()
        c.clipRRect(rrect(sx, sy, sw, sh, w * 0.012), True)
        screen(c, sx, sy, sw, sh)
        c.restore()
    c.drawRRect(rrect(cx - bw / 2, y + h - 2 * u, bw, w * 0.05, w * 0.022), paint(STAND))
    c.drawRRect(rrect(cx - bw / 2, y + h - 2 * u + w * 0.034, bw, w * 0.016, w * 0.008), paint((190, 184, 172)))     # the darker lip
    c.drawRRect(rrect(cx - w * 0.1, y + h - 2 * u, w * 0.2, w * 0.016, w * 0.008), paint((176, 170, 158)))
    if lay:
        c.restore()


def lid_rect(cx, cy, w):
    h = w * 0.62
    return cx - w / 2, cy - h / 2, w, h


def screen_rect(cx, cy, w):
    x, y, w_, h = lid_rect(cx, cy, w)
    b = w * 0.034
    return x + b, y + b, w_ - 2 * b, h - 2 * b


def cc_screen(c, sx, sy, sw, sh, dark=1.0, welcome=1.0):
    """Claude Code on a screen: dark, a title bar (dots, Claude's tile, "Claude Code"), the welcome line, a prompt"""
    if dark <= 0.002:
        return
    u = sw / 1454
    c.drawRect(skia.Rect.MakeXYWH(sx, sy, sw, sh), paint(TERM_BG, dark))
    bh = 104 * u
    c.drawRect(skia.Rect.MakeXYWH(sx, sy, sw, bh), paint(TERM_BAR, dark))
    for j in range(3):
        c.drawCircle(sx + 58 * u + j * 46 * u, sy + bh / 2, 14 * u, paint((78, 76, 70), dark))
    draw_sprite(c, "claude", sx + 250 * u, sy + bh / 2, 58 * u, dark, shadow=False)
    text(c, "Claude Code", sx + 296 * u, sy + bh / 2 + 20 * u, "uisb", 56 * u, ACCENT, dark)
    if welcome > 0.002:
        a = dark * welcome
        c.drawRRect(rrect(sx + 56 * u, sy + 160 * u, 900 * u, 120 * u, 18 * u), stroke(ACCENT, 4 * u, a))
        text(c, "✻ Welcome to Claude Code!", sx + 96 * u, sy + 238 * u, "mono", 50 * u, CREAM, a)
        text(c, ">", sx + 64 * u, sy + sh - 60 * u, "mono", 54 * u, ACCENT, a)


def slot_xy(i, sx, sy, sw, sh):
    """where Kod / Agent / App sit on laptop 1's screen, and their scale"""
    u = sw / 1454
    return sx + sw * (0.2 + 0.3 * i), sy + sh * 0.6, 0.78 * u


def num_disc(c, cx, cy, r, n, lit=0.0, a=1.0):
    c.drawCircle(cx, cy, r, paint(mix(WHITE, ACCENT, lit), a))
    c.drawCircle(cx, cy, r, stroke(mix(MUTED, ACCENT, lit), 5, a))
    ctext(c, str(n), cx, cy + r * 0.46, "uisb", r * 1.3, mix(GREY, WHITE, lit), a)


def q_disc(c, cx, cy, r, t, t0):
    """an orange "?" disc that wobbles in and settles (5ccd's)"""
    km = seg(t, t0, t0 + 0.45)
    if km <= 0:
        return
    c.save()
    c.translate(cx, cy)
    c.rotate(10 * (1 - smooth(km)) * math.cos(km * 7))
    sc = lerp(0.6, 1.0, spring(t, t0, 0.45))
    c.scale(sc, sc)
    c.drawCircle(0, r * 0.09, r, paint(SH, 0.25 * clamp(km * 3), MaskFilter=blur(r * 0.17)))
    c.drawCircle(0, 0, r, paint(ACCENT, clamp(km * 3)))
    ctext(c, "?", 0, r * 0.51, "serif", r * 1.49, WHITE, clamp(km * 3))
    c.restore()


def exit_k(t, t0, dur=0.45):
    """the soft exit -> (alpha, sink px, scale)"""
    k = clamp((t - t0) / dur)
    return 1 - smooth(k), ease_in(k) * 40, lerp(1.0, 0.97, smooth(k))


def along(pts, k):
    segs = [(p, q, math.hypot(q[0] - p[0], q[1] - p[1])) for p, q in zip(pts, pts[1:])]
    s = sum(d for _, _, d in segs) * clamp(k)
    acc = 0.0
    for (x0, y0), (x1, y1), d in segs:
        if s <= acc + d:
            u = (s - acc) / d
            return lerp(x0, x1, u), lerp(y0, y1, u)
        acc += d
    return pts[-1]


def trail(c, pts, k, a=1.0, step=46, r=8):
    """the dotted path Siz leaves, up to k"""
    total = sum(math.hypot(q[0] - p[0], q[1] - p[1]) for p, q in zip(pts, pts[1:]))
    s = 0.0
    while s <= total * k:
        x, y = along(pts, s / total)
        c.drawCircle(x, y, r, paint(MUTED, a))
        s += step


# ---------------------------------------------------------------- B1 / B2: one world under one camera
# B1a looks at laptop 1 from close (z0), pulls back to the house and the street (z 1), B2 pans up to the sky, then dives into the cloud
LAP1 = (720, 1340, 700)
LAP2 = (3200, 1290, 700)
Z0 = 1560 / LAP1[2]
F0 = (LAP1[0], LAP1[1] - 70 / Z0)              # laptop 1 at (1920, 1150) on screen in B1a
F_SKY, Z_SKY = (1990, 430), 0.72
CL = (2750, -420, 1700)                         # the cloud in the sky (world)
Z_IN = 3000 / CL[2]
F_IN = (CL[0], CL[1] - 70 / Z_IN)
HOUSE = (180, 900, 1600, 880)                    # the walls; the floor at y 1780
DOOR = (1500, 1360, 210, 420)
WALK = [(1250, 1560), (1500, 1600), (1605, 1615), (1900, 1630), (2480, 1630)]
SIGN = (2070, 1790)                             # the street sign's foot
ITEM_XY = [(1240, 420, -3.0), (1920, 380, 0.0), (2600, 420, 3.0)]     # Kod / Agent / App above the laptop in B1a (screen)


def cam12(t):
    """(z, fx, fy): a world point p is drawn at (p - f) * z + (1920, 1080)"""
    k = ease_in_out(seg(t, H_GO, H_GO + 1.0))
    z = math.exp(lerp(math.log(Z0), 0.0, k))
    fx, fy = lerp(F0[0], 1920, k), lerp(F0[1], 1080, k)
    z *= 1 + 0.012 * smooth(seg(t, H_GO + 1.0, B1[1])) * (1 - smooth(seg(t, PUSH3, PUSH3 + 0.9)))      # a slow push-in on the hold
    k2 = ease_in_out(seg(t, PUSH3, PUSH3 + 0.9))
    z *= math.exp(lerp(0.0, math.log(Z_SKY), k2))
    fx, fy = lerp(fx, F_SKY[0], k2), lerp(fy, F_SKY[1], k2)
    k3 = ease_in_out(seg(t, E_GO, E_GO + 0.75))
    z *= math.exp(lerp(0.0, math.log(Z_IN / Z_SKY), k3))
    fx, fy = lerp(fx, F_IN[0], k3), lerp(fy, F_IN[1], k3)
    z *= 1 + 0.015 * smooth(seg(t, E_GO + 0.75, B2[1]))
    return z, fx, fy


def to_screen(t, x, y):
    z, fx, fy = cam12(t)
    return (x - fx) * z + W / 2, (y - fy) * z + H / 2, z


def house(c, t):
    kw = spring(t, H_GO + 0.25, 0.7)            # the walls rise
    kr = spring(t, H_GO + 0.42, 0.75)           # the roof comes down onto them
    if kw <= 0:
        return
    x, y, w, h = HOUSE
    a = clamp(kw * 2.5)
    c.drawOval(skia.Rect.MakeLTRB(x - 60, y + h - 40, x + w + 60, y + h + 70), paint(SH, 0.2 * a, MaskFilter=blur(40)))
    c.save()
    c.translate(0, 70 * (1 - kw))
    lay = layer(c, a)
    shadow2(c, x, y, w, h, 26, 0.0)
    c.drawRRect(rrect(x, y, w, h, 26), paint(WALL))
    c.drawRRect(rrect(x + 30, y + 30, w - 60, h - 30, 14), paint(INSIDE))                 # a cut-away: the inside
    c.drawRect(skia.Rect.MakeXYWH(x + 30, y + h - 60, w - 60, 60), paint(FLOOR))
    c.drawRect(skia.Rect.MakeXYWH(x + 30, y + 30, w - 60, 14), paint((236, 231, 220)))     # the ceiling's shade
    # the door: an opening to the outside, the leaf swings open as Siz goes out
    dx, dy, dw, dh = DOOR
    c.drawRRect(rrect(dx, dy, dw, dh + 20, 20), paint(PAGE))
    c.drawRRect(rrect(dx, dy, dw, dh + 20, 20), stroke(WALL, 10))
    op = spring(t, H_WALK[0] - 0.2, 0.5) * (1 - spring(t, H_WALK[1] - 0.3, 0.6))
    lw = dw * lerp(1.0, 0.28, op)
    leaf = skia.Path()
    leaf.moveTo(dx + dw, dy)
    leaf.lineTo(dx + dw - lw, dy + 26 * op)
    leaf.lineTo(dx + dw - lw, dy + dh - 26 * op)
    leaf.lineTo(dx + dw, dy + dh)
    leaf.close()
    c.drawPath(leaf, paint(mix(WHITE, CREAM_2, op)))
    c.drawPath(leaf, stroke(HAIR, 4))
    c.drawCircle(dx + dw - lw + 34 * (1 - op) + 10, dy + dh / 2, 11, paint(MUTED))
    if lay:
        c.restore()
    c.restore()
    # the roof
    c.save()
    c.translate(0, -200 * (1 - kr))
    la = layer(c, clamp(kr * 2.5))
    roof = round_poly([(x - 120, y + 34), (x + w / 2, y - 470), (x + w + 120, y + 34)], [18, 40, 18])
    c.drawPath(roof, paint(SH, 0.25, MaskFilter=blur(22)))
    c.drawPath(roof, paint(ROOF))
    hi = round_poly([(x - 92, y + 6), (x + w / 2, y - 442), (x + w + 92, y + 6), (x + w + 60, y + 6), (x + w / 2, y - 398), (x - 60, y + 6)], 10)
    c.drawPath(hi, paint(ROOF_HI))
    c.drawRRect(rrect(x - 120, y + 10, w + 240, 30, 15), paint(ROOF_LOW))
    if la:
        c.restore()
    c.restore()


def desk(c, x, top, w, legs_to, a=1.0):
    c.drawRRect(rrect(x + 40, top + 30, 26, legs_to - top - 30, 10), paint((200, 194, 182), a))
    c.drawRRect(rrect(x + w - 66, top + 30, 26, legs_to - top - 30, 10), paint((200, 194, 182), a))
    c.drawRRect(rrect(x, top, w, 34, 14), paint(STAND, a))
    c.drawRRect(rrect(x, top + 24, w, 10, 5), paint((192, 186, 174), a))


def lap1_screen(t):
    def fn(c, sx, sy, sw, sh):
        on = smooth(seg(t, O_SCREEN, O_SCREEN + 0.4))
        cc_screen(c, sx, sy, sw, sh, on, 1 - smooth(seg(t, O_ALL + 0.4, O_ALL + 0.8)))
        for i, kind in enumerate(THINGS):
            if t < O_ALL + i * 0.08 + 0.62:
                continue
            x, y, s = slot_xy(i, sx, sy, sw, sh)
            lit = smooth(seg(t, L_KOD if i == 0 else L_ALL, (L_KOD if i == 0 else L_ALL) + 0.3)) * (1 - smooth(seg(t, PUSH3, PUSH3 + 0.4)))
            s *= 1 + bump(t, L_KOD if i == 0 else L_ALL, 0.08, 0.3) + bump(t, O_ALL + i * 0.08 + 0.62, 0.05, 0.25)
            c.save()
            c.translate(x, y)
            c.scale(s, s)
            thing(c, kind, t, None, 1.0, 0.0, lit)
            c.restore()
    return fn


def lap2_screen(t):
    def fn(c, sx, sy, sw, sh):
        cc_screen(c, sx, sy, sw, sh, 1.0, 0.0)
        u = sw / 1454
        k = spring(t, H_CLAUDE, 0.5)
        empty = spring(t, L_EMPTY, 0.5)
        if k > 0:
            cy = lerp(sy + sh * 0.56, sy + sh * 0.36, empty)
            draw_sprite(c, "claude", sx + sw / 2, cy, lerp(300, 200, empty) * u * lerp(0.6, 1.0, k), clamp(k * 2.5), shadow=False)
        if empty > 0.002:
            for i in range(3):
                x, y, s = slot_xy(i, sx, sy, sw, sh)
                y += 60 * u
                ww, hh = THING_W * s, THING_H * s
                dashed_rrect(c, x - ww / 2, y - hh / 2, ww, hh, 30 * u, (120, 116, 108), 5 * u, clamp(empty * 2), 22 * u, 16 * u)
                ctext(c, "?", x, y + 52 * u, "serif", 150 * u, (150, 146, 138), clamp(empty * 2))
    return fn


def sign(c, t):
    k = spring(t, H_STREET - 0.06, 0.6)
    if k <= 0:
        return
    x, foot = SIGN
    c.save()
    c.translate(x, foot)
    c.scale(1.0, lerp(0.2, 1.0, k))
    a = clamp(k * 3)
    c.drawOval(skia.Rect.MakeLTRB(-70, -16, 70, 22), paint(SH, 0.2 * a, MaskFilter=blur(10)))
    c.drawRRect(rrect(-13, -470, 26, 470, 12), paint((112, 108, 100), a))
    pw = 148 + tw("Koʻchada", "uisb", 70) + 64
    shadow2(c, -pw / 2, -560, pw, 150, 34, 0.0, a, 0.7)
    c.drawRRect(rrect(-pw / 2, -560, pw, 150, 34), paint(WHITE, a))
    c.drawRRect(rrect(-pw / 2, -560, pw, 150, 34), stroke(HAIR, 3, a))
    icon(c, "map-pin", -pw / 2 + 84, -485, 78, ACCENT, a, sw=2.1)
    text(c, "Koʻchada", -pw / 2 + 148, -460, "uisb", 70, INK, a)
    c.restore()


def siz_walk(t):
    """Siz's centre: inside by laptop 1, then out of the door along the street"""
    wk = ease_in_out(seg(t, H_WALK[0], H_WALK[1]))
    x, y = along(WALK, wk)
    step = math.sin(math.pi * ((wk * 7) % 1)) * 16 if 0 < wk < 1 else 0.0
    return x, y - step, wk


def world12(c, t):
    """the house with laptop 1, the street, laptop 2, the sky with the cloud (world coordinates)"""
    house(c, t)
    desk(c, 330, 1592, 780, 1780, clamp(spring(t, H_GO + 0.3, 0.6) * 2.5))
    # laptop 1 (it lands in B1a and stays)
    kd = spring(t, O_LAP, 0.6)
    if kd > 0:
        lx, ly, lw = LAP1
        laptop(c, lx, ly - 170 / Z0 * (1 - kd), lw, lap1_screen(t), clamp(kd * 2.6), (1 - kd) * 1.4)
        x, y, w, h = lid_rect(*LAP1)
        lit_ring(c, x - 20, y - 20, w + 40, h + 40, 36, seg(t, L_MINE, L_MINE + 0.5), 1 - smooth(seg(t, PUSH3, PUSH3 + 0.4)), 9)
    sign(c, t)
    # Siz
    sa = spring(t, H_GO + 0.6, 0.6)
    if sa > 0:
        x, y, wk = siz_walk(t)
        trail(c, WALK, wk, clamp(sa * 2) * 0.9)
        lit = smooth(seg(t, H_SIZ, H_SIZ + 0.3)) * (1 - smooth(seg(t, H_WALK[1] + 0.3, H_WALK[1] + 0.7)))
        avatar(c, x, y + 50 * (1 - sa), 100, clamp(sa * 2.5), lit, 1.0)
        ring_burst(c, x, y, t, H_SIZ, 110, 240, ACCENT, 0.4)
    # laptop 2 on its desk, dropped in
    kp = spring(t, H_PC2 - 0.06, 0.6)
    if kp > 0:
        a = clamp(kp * 2.6)
        dy = -170 * (1 - kp)
        desk(c, 2840, 1542 + dy, 720, 1780 + dy, a)
        laptop(c, LAP2[0], LAP2[1] + dy, LAP2[2], lap2_screen(t), a, (1 - kp) * 1.4)
        ra = spring(t, H_PC2 + 0.1, 0.5)
        if ra > 0:
            w_ = 64 + 100 + tw("Boshqa kompyuter", "uisb", 70) + 50
            shadow2(c, LAP2[0] - w_ / 2, 1838, w_, 132, 66, 0.0, clamp(ra * 2), 0.6)
            c.drawRRect(rrect(LAP2[0] - w_ / 2, 1838, w_, 132, 66), paint(WHITE, clamp(ra * 2)))
            c.drawRRect(rrect(LAP2[0] - w_ / 2, 1838, w_, 132, 66), stroke(HAIR, 3, clamp(ra * 2)))
            icon(c, "laptop", LAP2[0] - w_ / 2 + 100, 1904, 76, INK, clamp(ra * 2), sw=1.9)
            reveal(c, "Boshqa kompyuter", LAP2[0] - w_ / 2 + 160, 1928, "uisb", 70, INK, seg(t, H_PC2 + 0.1, H_PC2 + 0.55))
        x, y, w, h = lid_rect(*LAP2)
        lit_ring(c, x - 20, y - 20 + dy, w + 40, h + 40, 36, seg(t, H_RING2, H_RING2 + 0.45), 1 - smooth(seg(t, H_RING2 + 1.4, H_RING2 + 1.8)), 9)
        ring_burst(c, LAP2[0], LAP2[1], t, H_RING2, 200, 460, ACCENT, 0.5)
    # the Local tag drops onto the roof
    kl = spring(t, L_LOCAL - 0.05, 0.6)
    if kl > 0:
        c.save()
        c.translate(980, 300 - 160 * (1 - kl))
        s = 1.5 * (1 + 0.1 * bump(t, L_LOCAL + 0.5, 1.0, 0.35))
        c.scale(s, s)
        picker2(c, "Local", "laptop", clamp(kl * 2.5), (1 - kl) * 1.4 + 0.15, show_k(t, L_LOCAL + 0.3, PUSH3 + 0.6, 0.3, 0.4))
        c.restore()
        ring_burst(c, 980, 300, t, L_LOCAL + 0.45, 180, 420, ACCENT, 0.45)
    # the sky: a dashed cloud on "ikkinchisi", the cloud on "Cloud", its tag, the "?"
    cx, cy, cw = CL
    kq = spring(t, E_TWO, 0.5) * (1 - smooth(seg(t, E_CLOUD, E_CLOUD + 0.3)))
    if kq > 0.002:
        p = cloud_path(cx, cy, cw * lerp(0.9, 1.0, kq))
        dp = stroke(MUTED, 9, clamp(kq * 2))
        dp.setPathEffect(skia.DashPathEffect.Make([40, 28], -t * 60))
        c.drawPath(p, dp)
        ctext(c, "?", cx, cy + 150, "serif", 380, MUTED, clamp(kq * 2) * 0.9)
    kc = spring(t, E_CLOUD - 0.04, 0.65)
    if kc > 0:
        c.save()
        c.translate(cx, cy + 90 * (1 - kc))
        s = lerp(0.9, 1.0, kc)
        c.scale(s, s)
        cloud_obj(c, 0, 0, cw, clamp(kc * 2.5), (1 - kc) * 1.2)
        c.restore()
        kt = spring(t, E_CLOUD + 0.16, 0.6)
        if kt > 0:
            c.save()
            c.translate(cx, cy + cw * 0.25 - 160 * (1 - kt))
            c.scale(1.5, 1.5)
            picker2(c, "Cloud", "cloud", clamp(kt * 2.5), (1 - kt) * 1.4 + 0.15, show_k(t, E_CLOUD + 0.4, E_GO + 0.2, 0.3, 0.4))
            c.restore()
    if t < E_GO + 0.4:
        c.save()
        lay = layer(c, 1 - smooth(seg(t, E_GO, E_GO + 0.3)))
        q_disc(c, cx + cw * 0.43, cy - cw * 0.2, 115, t, E_Q)
        if lay:
            c.restore()
        c.restore()


def inside_cloud(c, t):
    """after the dive: Claude in the cloud writing real code behind its cursor (cloud units: the cloud is 3000 wide)"""
    if t < E_GO + 0.45:
        return
    x0, y0, z = to_screen(t, CL[0], CL[1])
    u = CL[2] * z / 3000

    def P(rx, ry):
        return x0 + rx * u, y0 + ry * u
    k = spring(t, E_CLAUDE - 0.05, 0.6)
    if k > 0:
        x, y = P(-980, 80)
        draw_sprite(c, "claude", x, y + 80 * (1 - k) * u, 330 * u * lerp(0.8, 1, k), clamp(k * 2.5))
    kw = spring(t, E_CLAUDE + 0.15, 0.6)
    if kw > 0:
        x, y = P(-560, -300)
        w, h = 1180 * u, 680 * u
        c.save()
        c.translate(x + w / 2, y + h / 2 + 60 * (1 - kw) * u)
        c.scale(lerp(0.94, 1, kw), lerp(0.94, 1, kw))
        c.translate(-w / 2, -h / 2)
        lay = layer(c, clamp(kw * 2.5))
        shadow2(c, 0, 0, w, h, 36 * u, 0.2)
        c.drawRRect(rrect(0, 0, w, h, 36 * u), paint(TERM_BG))
        c.save()
        c.clipRRect(rrect(0, 0, w, h, 36 * u), True)
        c.drawRect(skia.Rect.MakeXYWH(0, 0, w, 100 * u), paint(TERM_BAR))
        c.restore()
        for j in range(3):
            c.drawCircle(56 * u + j * 46 * u, 50 * u, 14 * u, paint((78, 76, 70)))
        draw_sprite(c, "claude", 240 * u, 50 * u, 56 * u, shadow=False)
        text(c, "Claude Code", 286 * u, 70 * u, "uisb", 54 * u, ACCENT)
        p = seg(t, E_WRITE[0], E_WRITE[1])
        n = int(p * CODE_CHARS)
        cx_, cy_ = draw_code(c, 50 * u, 200 * u, 52 * u, 92 * u, n)
        if 0 < p:
            if int(t * 2.4) % 2 == 0 or p < 1:
                c.drawRect(skia.Rect.MakeXYWH(cx_ + 4 * u, cy_ - 44 * u, 24 * u, 54 * u), paint(ACCENT))
            ca = smooth(seg(t, E_WRITE[0] - 0.2, E_WRITE[0] + 0.1))
            cl_cursor(c, cx_ + 40 * u, cy_ - 10 * u, ca, 1.0, True, ACCENT, 6.4 * u)
        if lay:
            c.restore()
        c.restore()


def s_local(c, t):
    """B1 and B2 share it: the world under the camera, plus what lives on the screen in B1a"""
    page(c)
    z, fx, fy = cam12(t)
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(z, z)
    c.translate(-fx, -fy)
    world12(c, t)
    c.restore()
    inside_cloud(c, t)
    if t >= H_GO + 0.5:
        return
    # ---- B1a, on the screen: clip 1's card leaves, the row flies into the laptop, Kod / Agent / App, "Kompyuteringiz"
    a, sink, s = exit_k(t, O_OUT)
    if a > 0.002:
        cx, cy = c1_centre("c1_card")
        c1_sprite(c, "c1_card", cx, cy + sink, s, a)
    k = seg(t, O_FLY[0], O_FLY[1])
    ra = 1 - smooth(seg(k, 0.5, 1.0))
    if ra > 0.002:
        cx0, cy0 = c1_centre("c1_row")
        e = ease_in_out(k)
        c1_sprite(c, "c1_row", lerp(cx0, 1920, e), lerp(cy0, 1130, spring(k, 0, 0.8)) - math.sin(math.pi * e) * 40,
                  lerp(1.0, 0.42, e), ra)
    lx, ly, lw = LAP1
    sx, sy, sw, sh = screen_rect(lx, ly, lw)
    for i, kind in enumerate(THINGS):
        k0 = spring(t, O_ITEMS[i] - 0.06, 0.6)
        if k0 <= 0:
            continue
        x0, y0, r0 = ITEM_XY[i]
        t0 = O_ALL + i * 0.08
        if t < t0:
            fl = smooth(seg(t, O_ITEMS[i] + 0.6, O_ITEMS[i] + 1.4)) * 4 * math.sin(2 * math.pi * (0.2 * t + i / 3))
            c.save()
            c.translate(x0, y0 - 150 * (1 - k0) + fl)
            c.rotate(r0)
            c.scale(lerp(0.92, 1.0, k0), lerp(0.92, 1.0, k0))
            thing(c, kind, t, None, clamp(k0 * 2.5), (1 - k0) * 1.4)
            c.restore()
        elif t < t0 + 0.62:
            ky = spring(t, t0, 0.62)
            kx = ease_in_out(seg(t, t0, t0 + 0.6))
            wx, wy, ws = slot_xy(i, sx, sy, sw, sh)
            px, py, zz = to_screen(t, wx, wy)
            c.save()
            c.translate(lerp(x0, px, kx), lerp(y0, py, ky))
            c.rotate(r0 * (1 - kx))
            sc = lerp(1.0, ws * zz, ky)
            c.scale(sc, sc)
            thing(c, kind, t, None, 1.0, math.sin(math.pi * kx) * 1.2)
            c.restore()
    ca = spring(t, O_CHIP - 0.05, 0.55) * (1 - smooth(seg(t, H_GO, H_GO + 0.35)))
    if ca > 0.002:
        w_ = 64 + 104 + tw("Kompyuteringiz", "uisb", 80) + 56
        c.save()
        c.translate(1920, 1880 + 40 * (1 - ca))
        lay = layer(c, clamp(ca * 2.5))
        shadow2(c, -w_ / 2, -72, w_, 144, 72, 0.0, 1.0, 0.6)
        c.drawRRect(rrect(-w_ / 2, -72, w_, 144, 72), paint(WHITE))
        c.drawRRect(rrect(-w_ / 2, -72, w_, 144, 72), stroke(HAIR, 3))
        icon(c, "laptop", -w_ / 2 + 104, 0, 86, ACCENT, sw=1.9)
        reveal(c, "Kompyuteringiz", -w_ / 2 + 168, 28, "uisb", 80, INK, seg(t, O_CHIP, O_CHIP + 0.45))
        if lay:
            c.restore()
        c.restore()
    x, y, w, h = lid_rect(1920, 1150, 1560)
    lit_ring(c, x - 26, y - 26, w + 52, h + 52, 70, seg(t, O_RING, O_RING + 0.5), 1 - smooth(seg(t, H_GO, H_GO + 0.3)), 12)


def show_k(t, t0, t1=None, dur=0.35, out=0.35):
    k = smooth((t - t0) / dur)
    if t1 is not None:
        k *= 1 - smooth((t - t1) / out)
    return k


# ---------------------------------------------------------------- B3: Anthropic's server inside the cloud
SIZ3 = (620, 540)
COL3 = {"kod": (640, 1020, -3.0), "app": (600, 1400, 2.0), "agent": (640, 1780, -2.0)}
CLOUD3 = (2420, 1240, 2400)
MARK3 = (2420, 905)
CAB = (1960, 1010, 920, 800)
UNIT_X, UNIT_W, UNIT_YS, UNIT_H = 1990, 860, [1046, 1290, 1534], 226
FLY3 = {"kod": S_PUT, "app": S_ALL[0], "agent": S_ALL[1]}
UNIT_OF = {"kod": 0, "app": 1, "agent": 2}
FOY = (170, 1000, 900, 640)


def landed_t(kd):
    return FLY3[kd] + FLY + INSERT


def drift3(t):
    return 1 + 0.022 * clamp((t - (B3[0] + TIN)) / (END - B3[0] - TIN))


def slit(u):
    return UNIT_X + 60, UNIT_YS[u] + 50, 520


def rack(c, t):
    kc = spring(t, S_RACK - 0.12, 0.6)
    if kc <= 0:
        return
    x, y, w, h = CAB
    a = clamp(kc * 2.5)
    c.save()
    c.translate(0, 90 * (1 - kc))
    lay = layer(c, a)
    shadow2(c, x, y, w, h, 40, 0.0)
    c.drawRRect(rrect(x, y, w, h, 40), paint((30, 29, 27)))
    c.drawRRect(rrect(x + 4, y + 4, w - 8, h * 0.4, 38), stroke((66, 64, 59), 4))
    for fx in (x + 70, x + w - 150):
        c.drawRRect(rrect(fx, y + h - 6, 80, 30, 10), paint((30, 29, 27)))
    if lay:
        c.restore()
    c.restore()
    for u, uy in enumerate(UNIT_YS):
        ku = spring(t, S_RACK + u * 0.12, 0.5)
        if ku <= 0:
            continue
        y_ = uy + 40 * (1 - ku)
        c.save()
        lay = layer(c, clamp(ku * 2.5))
        c.drawRRect(rrect(UNIT_X, y_, UNIT_W, UNIT_H, 24), paint(TERM_BG))
        c.save()
        c.clipRRect(rrect(UNIT_X, y_, UNIT_W, UNIT_H, 24), True)
        c.drawRect(skia.Rect.MakeXYWH(UNIT_X, y_, UNIT_W, 6), paint((70, 68, 63)))
        c.drawRect(skia.Rect.MakeXYWH(UNIT_X, y_ + UNIT_H - 20, UNIT_W, 20), paint((30, 29, 27)))
        c.restore()
        sx, sy, sw_ = slit(u)
        c.drawRRect(rrect(sx, sy + (y_ - uy), sw_, 16, 8), paint((14, 14, 13)))
        for j in range(4):
            c.drawRRect(rrect(UNIT_X + UNIT_W - 300 + j * 34, y_ + 50, 14, 110, 7), paint((52, 50, 46)))
        kd = [kk for kk, uu in UNIT_OF.items() if uu == u][0]
        on0 = smooth(seg(t, landed_t(kd), landed_t(kd) + 0.2))
        for j in range(3):
            on = on0 * (1.0 if j == 0 else 0.0)
            if t >= S_LIVE and on0 > 0:
                ph = (t - S_LIVE) * 1.6 - (u * 0.22 + j * 0.15)
                run = 0.3 + 0.7 * (0.5 + 0.5 * math.cos(2 * math.pi * ph))
                kl = smooth(seg(t, S_LIVE, S_LIVE + 0.3))
                on = lerp(on, run, kl)
            lx = UNIT_X + UNIT_W - 70
            c.drawCircle(lx, y_ + 62 + j * 52, 14, paint(mix(LED_OFF, LED_ON, on)))
        # the label it gets once its thing is in
        kl = spring(t, landed_t(kd), 0.45)
        if kl > 0:
            lw_, lh_ = 380, 96
            c.save()
            c.translate(UNIT_X + 60 + lw_ / 2, y_ + 118 + lh_ / 2)
            c.scale(lerp(0.88, 1, kl), lerp(0.88, 1, kl))
            c.drawRRect(rrect(-lw_ / 2, -lh_ / 2, lw_, lh_, 24), paint(CREAM, clamp(kl * 2.5)))
            if kd == "kod":
                code_glyph(c, -lw_ / 2 + 58, 0, 52, ACCENT, clamp(kl * 2.5))
            elif kd == "agent":
                bot_glyph(c, -lw_ / 2 + 58, 6, 64, clamp(kl * 2.5))
            else:
                app_icon(c, -lw_ / 2 + 58, 0, 58, clamp(kl * 2.5))
            text(c, THING_NAME[kd], -lw_ / 2 + 108, 20, "uisb", 58, INK, clamp(kl * 2.5))
            c.restore()
        if lay:
            c.restore()
        c.restore()


def thing_flight(c, t, kd):
    """Kod / App / Agent: from beside Siz into its unit's slit (a bent path, then down into the slit, clipped)"""
    x0, y0, r0 = COL3[kd]
    t0 = FLY3[kd]
    sx, sy, sw_ = slit(UNIT_OF[kd])
    tx, ty = sx + sw_ / 2, sy - THING_H * 0.5 * 0.62 + 4
    if t < t0 + FLY:
        ky = spring(t, t0, FLY)
        kx = ease_in_out(seg(t, t0, t0 + FLY * 0.95))
        c.save()
        c.translate(lerp(x0, tx, kx), lerp(y0, ty, ky) - math.sin(math.pi * kx) * 260)
        c.rotate(r0 * (1 - kx) + 4 * math.sin(math.pi * kx))
        sc = lerp(1.0, 0.62, kx)
        c.scale(sc, sc)
        thing(c, kd, t, None, 1.0, math.sin(math.pi * kx) * 1.4)
        c.restore()
    elif t < t0 + FLY + INSERT:
        k = ease_in(seg(t, t0 + FLY, t0 + FLY + INSERT))
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(0, 0, W, sy + 8))
        c.translate(tx, ty + k * THING_H * 0.62)
        c.scale(0.62, 0.62)
        thing(c, kd, t, None, 1.0, 0.0)
        c.restore()


def s_server(c, t):
    page(c)
    d = drift3(t)
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(d, d)
    c.translate(-W / 2, -H / 2)
    # the cloud, its title, Anthropic's mark
    edge = smooth(seg(t, S_CLOUD, S_CLOUD + 0.4))
    cloud_obj(c, CLOUD3[0], CLOUD3[1], CLOUD3[2], 1.0, 0.0, mix(HAIR, ACCENT, edge), lerp(5, 9, edge))
    pk = seg(t, S_END, S_END + 0.6)
    if 0 < pk < 1:
        p = cloud_path(CLOUD3[0], CLOUD3[1], CLOUD3[2] * lerp(1.0, 1.06, ease_out(pk)))
        c.drawPath(p, stroke(ACCENT, 10 * (1 - pk), 1 - pk))
    tk = seg(t, S_CLOUD, S_CLOUD + 0.5)
    if tk > 0:
        reveal(c, "Cloud", 2420 - tw("Cloud", "serif", 200) / 2, 780, "serif", 200, INK, tk)
    km = spring(t, S_ANTH - 0.06, 0.6)
    if km > 0:
        draw_sprite(c, "anthropic", MARK3[0], MARK3[1] - 140 * (1 - km), 300 * lerp(0.9, 1, km), clamp(km * 2.5))
        ring_burst(c, MARK3[0], MARK3[1], t, S_ANTH2, 170, 360, ACCENT, 0.45)
    rack(c, t)
    # Serverda N
    n = sum(1 for kd in FLY3 if t >= landed_t(kd))
    kn = spring(t, landed_t("kod") - 0.05, 0.5)
    if kn > 0:
        sc = 1 + max(bump(t, landed_t(kd), 0.12, 0.3) for kd in FLY3)
        c.save()
        c.translate(3170, 1690 + 40 * (1 - kn))
        c.scale(sc, sc)
        s_ = f"Serverda  {n}"
        w_ = 64 + 100 + tw(s_, "uisb", 76) + 50
        lay = layer(c, clamp(kn * 2.5))
        shadow2(c, -w_ / 2, -68, w_, 136, 68, 0.0, 1.0, 0.6)
        c.drawRRect(rrect(-w_ / 2, -68, w_, 136, 68), paint(WHITE))
        c.drawRRect(rrect(-w_ / 2, -68, w_, 136, 68), stroke(HAIR, 3))
        icon(c, "server", -w_ / 2 + 100, 0, 80, ACCENT, sw=1.9)
        text(c, s_, -w_ / 2 + 164, 27, "uisb", 76, INK)
        if lay:
            c.restore()
        c.restore()
    # Siz, and the things you make beside it
    avatar(c, SIZ3[0], SIZ3[1], 125, 1.0, smooth(seg(t, S_FOYDA - 0.1, S_FOYDA + 0.3)), 1.0)
    for kd, (x, y, r0) in COL3.items():
        t_in = {"kod": -1.0, "app": S_APP, "agent": S_AGENT}[kd]
        if t < FLY3[kd]:
            k = 1.0 if kd == "kod" else spring(t, t_in - 0.06, 0.6)
            if k <= 0:
                continue
            fl = 4 * math.sin(2 * math.pi * (0.2 * t + r0))
            c.save()
            c.translate(x, y - 150 * (1 - k) + fl)
            c.rotate(r0)
            c.scale(lerp(0.92, 1, k), lerp(0.92, 1, k))
            thing(c, kd, t, None, clamp(k * 2.5), (1 - k) * 1.4)
            c.restore()
    for kd in FLY3:
        thing_flight(c, t, kd)
    # Sizga foydasi ?
    kf = spring(t, S_FOYDA - 0.06, 0.6)
    if kf > 0:
        x, y, w, h = FOY
        c.save()
        c.translate(x + w / 2, y + h / 2 + 70 * (1 - kf))
        sc = lerp(0.93, 1, kf)
        c.scale(sc, sc)
        c.translate(-w / 2, -h / 2)
        lay = layer(c, clamp(kf * 2.4))
        shadow2(c, 0, 0, w, h, 54, 0.2)
        c.drawRRect(rrect(0, 0, w, h, 54), paint(CREAM))
        c.drawRRect(rrect(0, 0, w, h, 54), stroke(HAIR, 3))
        reveal(c, "Sizga foydasi", 70, 150, "uisb", 84, INK, seg(t, S_FOYDA, S_FOYDA + 0.45))
        q = smooth(seg(t, S_Q, S_Q + 0.3))
        dashed_rrect(c, 60, 230, w - 120, 340, 50, mix(MUTED, ACCENT, q), 6 + 2 * q, 1.0, 34, 24)
        ctext(c, "?", w / 2, 230 + 250, "serif", 220, MUTED, 1 - q)
        q_disc(c, w / 2, 230 + 170, 115, t, S_Q)
        if lay:
            c.restore()
        c.restore()
    c.restore()


# ---------------------------------------------------------------- the face cards (right of the head; 5ccd's card)
FC_X, FC_Y, FC_W = 2560, 400, 1160


def face_card(c, t, t_in, h, fn):
    k = spring(t, t_in, 0.6)
    if k <= 0:
        return
    c.save()
    c.translate(FC_X + FC_W / 2, FC_Y + 150 + 60 * (1 - k))
    sc = lerp(0.93, 1.0, k)
    c.scale(sc, sc)
    c.translate(-FC_W / 2, -150)
    lay = layer(c, clamp(k * 2.4))
    shadow2(c, 0, 0, FC_W, h, 56, 0.3)
    c.drawRRect(rrect(0, 0, FC_W, h, 56), paint(CREAM))
    c.drawRRect(rrect(0, 0, FC_W, h, 56), stroke(HAIR, 3))
    fn(c)
    if lay:
        c.restore()
    c.restore()


def f_row(c, y, label, icon_name, t, t0, strike_t):
    k = spring(t, t0 - 0.05, 0.5)
    if k <= 0:
        return
    sk = seg(t, strike_t, strike_t + 0.22)
    dim = smooth(seg(t, strike_t + 0.15, strike_t + 0.45)) * 0.45
    c.save()
    c.translate(0, 40 * (1 - k))
    lay = layer(c, clamp(k * 2.5))
    shadow2(c, 60, y, 1040, 170, 44, 0.0, 1.0, 0.5)
    c.drawRRect(rrect(60, y, 1040, 170, 44), paint(WHITE))
    c.drawRRect(rrect(60, y, 1040, 170, 44), stroke(HAIR, 3))
    icon(c, icon_name, 160, y + 85, 92, mix(INK, GREY, dim), sw=2.0)
    reveal(c, label, 240, y + 85 + 27, "uisb", 74, mix(INK, GREY, dim), seg(t, t0, t0 + 0.45))
    if sk > 0:
        c.drawLine(225, y + 85, lerp(225, 240 + tw(label, "uisb", 74) + 20, ease_out(sk)), y + 85, stroke(RED, 12))
    x_disc(c, 1000, y + 85, 52, seg(t, strike_t + 0.1, strike_t + 0.4))
    if lay:
        c.restore()
    c.restore()


def f1_card(c, t):
    if not (F1_IN <= t < B2[0] + TIN):
        return
    h = lerp(450, 660, spring(t, F1_FUNK - 0.12, 0.5))

    def fn(cc):
        icon(cc, "laptop", 130, 125, 100, GREY, sw=1.9)
        reveal(cc, "Boshqa kompyuterda", 210, 150, "uisb", 70, GREY, seg(t, F1_IN, F1_IN + 0.45))
        f_row(cc, 220, "App'ni oʻzgartirish", "pencil", t, F1_IN + 0.06, F1_NO)
        f_row(cc, 430, "Funksiya qoʻshish", "plus", t, F1_FUNK, F1_NO + 0.12)
    face_card(c, t, F1_IN, h, fn)


def f2_card(c, t):
    if not (F2_IN <= t < B3[0] + TIN):
        return
    h = lerp(420, 780, spring(t, F2_SIZ - 0.12, 0.55))

    def fn(cc):
        k = spring(t, F2_IN, 0.5)
        cloud_glyph(cc, 150, 150 + 20 * (1 - k), 170, ACCENT, clamp(k * 2.5), 13)
        reveal(cc, "Cloud'da", 270, 192, "serif", 124, INK, seg(t, F2_IN, F2_IN + 0.45))
        reveal(cc, "Misol uchun", 72, 340, "uisb", 64, GREY, seg(t, F2_MISOL, F2_MISOL + 0.45))
        if t >= F2_SIZ - 0.12:
            cc.drawRect(skia.Rect.MakeXYWH(60, 400, (FC_W - 120) * ease_out_quart(seg(t, F2_SIZ - 0.12, F2_SIZ + 0.3)), 3), paint(HAIR))
        ks = spring(t, F2_SIZ - 0.05, 0.5)
        if ks > 0:
            avatar(cc, 160, 600 + 30 * (1 - ks), 90, clamp(ks * 2.5), 0.0, 0.0)
            reveal(cc, "Siz", 70, 760, "uisb", 64, INK, seg(t, F2_SIZ, F2_SIZ + 0.4))
        kk = spring(t, F2_KOD - 0.06, 0.55)
        if kk > 0:
            n = int(seg(t, F2_TYPE[0], F2_TYPE[1] + 0.25) * sum(len(s) for ln in CODE[:2] for s, _ in ln))
            cc.save()
            cc.translate(720, 600 - 120 * (1 - kk))
            cc.rotate(-2.0 * kk)
            cc.scale(1.12, 1.12)
            thing(cc, "kod", t, n, clamp(kk * 2.5), (1 - kk) * 1.4)
            cc.restore()
    face_card(c, t, F2_IN, h, fn)


def x_disc(c, cx, cy, r, k, a=1.0):
    """a red disc with a white ✗"""
    if k <= 0:
        return
    s = lerp(1.25, 1.0, ease_out_quart(k))
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.drawCircle(0, 5, r, paint(SH, 0.25 * smooth(k * 2) * a, MaskFilter=blur(r * 0.18)))
    c.drawCircle(0, 0, r, paint(RED, smooth(k * 2) * a))
    for i, (p0, p1) in enumerate((((-1, -1), (1, 1)), ((1, -1), (-1, 1)))):
        p = skia.Path()
        p.moveTo(p0[0] * r * 0.36, p0[1] * r * 0.36)
        p.lineTo(p1[0] * r * 0.36, p1[1] * r * 0.36)
        draw_on(c, p, stroke(WHITE, r * 0.2, a), clamp(k * 2.5 - 0.4 - i * 0.5))
    c.restore()
