SHW, SHH = 860, 330              # a code sheet
SHEETS = [(1960, 770, -3.0), (2000, 1180, 2.0), (1955, 1590, -1.5)]
SHEET_NAMES = ["Ilova", "Agent", "Istalgan"]
# the code Claude writes on the screen; each pair of lines becomes one sheet (real code, so it reads)
ORG, GRN, DIM_ = ACCENT, (150, 186, 120), (128, 124, 116)
CODE_LINES = [
    [("<h1>", ORG), ("Salom!", CREAM), ("</h1>", ORG)],
    [("<button>", ORG), ("Boshlash", CREAM), ("</button>", ORG)],
    [("agent", CREAM), (" = ", DIM_), ("Agent", ORG), ("(", DIM_), ('"Yordamchi"', GRN), (")", DIM_)],
    [("agent", CREAM), (".run(", DIM_), ('"Vazifa"', GRN), (")", DIM_)],
    [("# istalgan kod", DIM_)],
    [("print", ORG), ("(", DIM_), ('"Tayyor"', GRN), (")", DIM_)],
]
LIGHT = {ORG: ACCENT, CREAM: INK, DIM_: GREY, GRN: GREEN}     # the same code on a white sheet
CODE_CHARS = [sum(len(s) for s, _ in ln) for ln in CODE_LINES]
MONO = 54
_CW = {}


def mono_w(size):
    if size not in _CW:
        _CW[size] = tw("M" * 20, "mono", size) / 20
    return _CW[size]


def drift1(t):
    return 1 + 0.015 * clamp((t - B1[0] - TIN) / (END - B1[0] - TIN))


def step_chip1(c, t):
    a, dy, s = ent(t, ST1, 0.55)
    if a <= 0.002:
        return
    size = 64
    w = 150 + 90 + tw("This computer", "uisb", size) + 70
    h = 150
    c.save()
    c.translate(C1[0], C1[1] + dy)
    c.scale(s, s)
    lay = layer(c, a)
    shadow2(c, -w / 2, -h / 2, w, h, h / 2, 0.0, 1.0, 0.7)
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), paint(WHITE))
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), stroke(GREEN, 4))
    c5.done_disc(c, -w / 2 + 80, 0, 46, seg(t, ST1 + 0.15, ST1 + 0.5))
    icon(c, "laptop", -w / 2 + 180, 2, 70, INK, sw=1.9)
    text(c, "This computer", -w / 2 + 240, 23, "uisb", size, INK)
    if lay:
        c.restore()
    c.restore()


def step_chip2(c, t):
    a, dy, s = ent(t, ST2, 0.55)
    if a <= 0.002:
        return
    w, h = C2_W, 150
    lit = smooth(seg(t, ST2, ST2 + 0.3))
    fill = smooth(seg(t, ST2_FILL, ST2_FILL + 0.3))
    ok = seg(t, FINAL, FINAL + 0.35)
    press = 1 - 0.08 * bump(t, CLICK1 - 0.02, 1.0, 0.22)
    c.save()
    c.translate(C2[0], C2[1] + dy)
    c.scale(s * press, s * press)
    lay = layer(c, a)
    if fill > 0:
        shadow2(c, -w / 2, -h / 2, w, h, h / 2, 0.0, fill, 0.7)
        c.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), paint(WHITE, fill))
    if fill < 1:
        dashed_rrect(c, -w / 2, -h / 2, w, h, h / 2, mix(MUTED, ACCENT, lit), 5, 1 - fill, 26, 18)
    if fill > 0:
        c.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), stroke(mix(ACCENT, GREEN, ok), 4, fill))
    c.drawCircle(-w / 2 + 80, 0, 46, paint(mix(MUTED, ACCENT, lit)))
    ctext(c, "2", -w / 2 + 80, 22, "uisb", 62, WHITE)
    c5.done_disc(c, -w / 2 + 80, 0, 46, ok)
    if fill < 1:
        ctext(c, "?", 40, 34, "serif", 100, mix(MUTED, ACCENT, lit), 1 - fill)
    if fill > 0:
        icon(c, "folder", -w / 2 + 182, 2, 70, INK, fill, sw=1.9)
        reveal(c, "Papka", -w / 2 + 242, 23, "uisb", 64, INK, fill)
    if lay:
        c.restore()
    c.restore()


def connector(c, t):
    a = smooth(seg(t, ST2, ST2 + 0.3))
    if a <= 0.002:
        return
    w1 = 150 + 90 + tw("This computer", "uisb", 64) + 70
    x0, x1 = C1[0] + w1 / 2 + 36, C2[0] - C2_W / 2 - 36
    p = stroke(ACCENT, 8, a)
    p.setPathEffect(skia.DashPathEffect.Make([4, 26], -t * 60))
    c.drawLine(x0, ST_Y, x1, ST_Y, p)
    c.drawCircle(x1, ST_Y, 13, paint(ACCENT, a))


def folder_xf(t):
    """the folder's (cx, cy, w, lift) or None before it drops"""
    if t < DROP[0]:
        return None
    k = seg(t, DROP[0], DROP[1])
    e = ease_in_out(k)
    if k < 1:
        x = lerp(C2[0], SLOT_C[0], e)
        y = lerp(C2[1] + 40, SLOT_C[1], e) - math.sin(math.pi * e) * 120
        w = math.exp(lerp(math.log(110), math.log(SLOT_W), ease_out_quart(k)))
        return x, y, w, 1.2 * (1 - e)
    g = ease_in_out(seg(t, GLIDE_R[0], GLIDE_R[1]))
    x, y = lerp(SLOT_C[0], FR[0], g), lerp(SLOT_C[1], FR[1], g)
    w = math.exp(lerp(math.log(SLOT_W), math.log(FR_W), g))
    return x, y, w, 0.5 * math.sin(math.pi * g) + 0.25 * bump(t, DROP[1], 1.0, 0.4)


# ---- the screen: Claude writes the code
def screen_code_xy(j):
    """the left end of code line j's baseline on the screen"""
    sx, sy, sw, sh = screen_rect(MON)
    return sx + 26 + 60, sy + 26 + 92 + 76 + j * 88


def code_screen(c, t):
    sx, sy, sw, sh = screen_rect(MON)
    x, y, w, h = sx + 26, sy + 26, sw - 52, sh - 52
    c.drawRRect(rrect(x, y, w, h, 24), paint(TERM_BG))
    c.save()
    c.clipRRect(rrect(x, y, w, h, 24), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 92), paint(TERM_BAR))
    c.restore()
    for j in range(3):
        c.drawCircle(x + 50 + j * 40, y + 46, 12, paint((78, 76, 70)))
    draw_sprite(c, "claude", x + 220, y + 46, 54, shadow=False)
    text(c, "Claude Code", x + 262, y + 65, "uisb", 52, ACCENT)
    n = int(seg(t, WRITE[0], WRITE[1]) * sum(CODE_CHARS) + 0.5)
    cw = mono_w(MONO)
    cur = None
    for j, ln in enumerate(CODE_LINES):
        if n <= 0:
            break
        lx, base = screen_code_xy(j)
        lit = show_lit(t, CARD_T[j // 2] - 0.1, CARD_T[j // 2] + 0.5)
        if lit > 0:
            c.drawRRect(rrect(lx - 22, base - MONO * 0.95, CODE_CHARS[j] * cw + 44, MONO * 1.35, 14), paint((84, 58, 44), lit))
        for s, rgb in ln:
            if n <= 0:
                break
            part = s[:n]
            text(c, part, lx, base, "mono", MONO, rgb)
            lx += len(part) * cw
            n -= len(part)
        cur = (lx + 4, base - MONO * 0.9)
    ca = 1 - smooth(seg(t, WRITE[1] + 0.1, WRITE[1] + 0.45))
    if cur and t >= WRITE[0] and ca > 0:
        cl_cursor(c, cur[0], cur[1], ca, 1.0, True, ACCENT, 5.4)


def computer(c, t):
    k = spring(t, COMP, 0.6)
    if k <= 0:
        return
    cx, cy = MON[0] + MON[2] / 2, MON[1] + MON[3] / 2
    c.save()
    c.translate(cx, cy - 160 * (1 - k))
    sc = lerp(1.05, 1.0, k)
    c.scale(sc, sc)
    c.translate(-cx, -cy)
    lay = layer(c, clamp(k * 2.6))
    monitor(c, MON)
    code_screen(c, t)
    if lay:
        c.restore()
    c.restore()


# ---- the sheets: each pair of lines lifts off the screen as a sheet; then all three slide into the folder
def code_sheet(c, i, lift=0.0):
    """sheet i centred on (0, 0): its mark and name, a hairline, its two lines of code"""
    c5.paper(c, -SHW / 2, -SHH / 2, SHW, SHH, 40, lift)
    x0, y0 = -SHW / 2 + 48, -SHH / 2
    mx = x0 + 38
    if i == 0:
        c5.app_icon(c, mx, y0 + 70, 76)
    elif i == 1:
        app_tile(c, mx, y0 + 70, 76, "bot")
    else:
        c.drawCircle(mx, y0 + 70, 38, paint(ACCENT))
        ctext(c, "?", mx, y0 + 70 + 22, "serif", 62, WHITE)
    text(c, SHEET_NAMES[i], x0 + 100, y0 + 92, "uisb", 68, INK)
    code_glyph(c, SHW / 2 - 80, y0 + 70, 70, MUTED)
    c.drawRect(skia.Rect.MakeXYWH(-SHW / 2 + 40, y0 + 132, SHW - 80, 3), paint(HAIR))
    cw = mono_w(50)
    for j in range(2):
        lx = x0
        for s, rgb in CODE_LINES[2 * i + j]:
            text(c, s, lx, y0 + 208 + j * 74, "mono", 50, LIGHT[rgb])
            lx += len(s) * cw


def sheet_xf(i, t, fx, fy, fw):
    """(x, y, scale, rot, lift, behind) of sheet i, or None (before it lifts off the screen / once it is in the folder)"""
    t0 = CARD_T[i]
    if t < t0:
        return None
    lx, base = screen_code_xy(2 * i)
    sx0, sy0 = lx + 360, base + 30
    xt, yt, rt = SHEETS[i]
    ti = INTO[i]
    if t < ti:
        ky = spring(t, t0, 0.75)
        kx = ease_in_out(seg(t, t0 + 0.04, t0 + 0.7))
        ph = 2 * math.pi * (0.21 * t + i / 3)
        fl = smooth(seg(t, t0 + 0.8, t0 + 1.6))
        up = bump(t, UP + i * 0.05, 1.0, 0.36) * 30
        return (lerp(sx0, xt, kx), lerp(sy0, yt, ky) + fl * 4 * math.sin(ph) - up, lerp(0.55, 1.0, spring(t, t0 + 0.03, 0.7)),
                rt * ease_in_out(seg(t, t0 + 0.15, t0 + 0.8)) + fl * 0.2 * math.sin(ph + 1.3),
                math.sin(math.pi * seg(t, t0, t0 + 0.75)) * 0.9, False)
    k = seg(t, ti, ti + INTO_DUR)
    if k >= 1:
        return None
    fh = fw * 0.72
    ex, ey = fx + (i - 1) * fw * 0.12, fy + fh * 0.12
    e = ease_in_out(k)
    s_in = 0.62 * fw / SHW
    return (lerp(xt, ex, e), lerp(yt, ey, k ** 2.0) - math.sin(math.pi * k) * 260, lerp(1.0, s_in, k ** 1.4),
            rt * (1 - smooth(k * 1.6)), math.sin(math.pi * k) * 0.8, k > 0.6)


def landed(t):
    return sum(seg(t, ti + INTO_DUR - 0.12, ti + INTO_DUR + 0.12) for ti in INTO)


def draw_sheet(c, i, xf):
    x, y, s, rot, lf, _ = xf
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    code_sheet(c, i, lf)
    c.restore()


def folder1(c, t):
    xf = folder_xf(t)
    if xf is None:
        return
    fx, fy, fw, lift = xf
    fh = fw * 0.72
    z = fw / c5.FW_W
    open_ = spring(t, F_OPEN, 0.5) * (1 - ease_in_out(seg(t, CLOSE, CLOSE + 0.42)))
    sc = 1 + 0.03 * bump(t, INTO[-1] + INTO_DUR, 1.0, 0.45) + 0.02 * bump(t, CLOSE + 0.32, 1.0, 0.35)

    def mid(cc):
        cc.save()
        cc.scale(1 / sc, 1 / sc)
        cc.translate(-fx, -fy)
        for i in range(3):
            sx = sheet_xf(i, t, fx, fy, fw)
            if sx and sx[5]:
                draw_sheet(cc, i, sx)
        cc.restore()

    c.save()
    c.translate(fx, fy)
    c.scale(sc, sc)
    manila_folder(c, fw, open_=open_, a=clamp(seg(t, DROP[0], DROP[0] + 0.12)), lift=lift,
                  stuffed=0.75 * landed(t) / 3 + 0.25 * seg(t, CLOSE, CLOSE + 0.3), mid=mid)
    c.restore()
    ring_burst(c, fx, fy, t, DROP[1] - 0.02, fw * 0.45, fw * 0.7, ACCENT, 0.5)
    ring_burst(c, fx, fy, t, 28.74, fw * 0.45, fw * 0.7, ACCENT, 0.5)        # "papkada"
    # the count of the code kept in it
    n = sum(1 for ti in INTO if t >= ti + INTO_DUR - 0.05)
    kc = spring(t, INTO[0] + INTO_DUR - 0.05, 0.45)
    if kc > 0:
        bmp = max(bump(t, ti + INTO_DUR - 0.05, 0.16, 0.3) for ti in INTO)
        pw = 300
        c.save()
        c.translate(fx, fy - fh / 2 - 150)
        c.scale(lerp(0.85, 1, kc) * (1 + bmp), lerp(0.85, 1, kc) * (1 + bmp))
        lay = layer(c, clamp(kc * 2.4))
        shadow2(c, -pw / 2, -80, pw, 160, 80, 0.0, 1.0, 0.7)
        c.drawRRect(rrect(-pw / 2, -80, pw, 160, 80), paint(WHITE))
        c.drawRRect(rrect(-pw / 2, -80, pw, 160, 80), stroke(HAIR, 3))
        code_glyph(c, -58, 0, 92, ACCENT)
        ctext(c, str(n), 62, 34, "uisb", 96, INK)
        if lay:
            c.restore()
        c.restore()
    # ✓ and "Bitta papkada"
    c5.done_disc(c, fx + fw * 0.5 - 20 * z, fy - fh * 0.5 + fh * 0.13, 62 * z, seg(t, FINAL, FINAL + 0.35))
    a, dy_, s_ = ent(t, FINAL + 0.06, 0.55)
    soft_pill(c, fx, fy + fh / 2 + 170 + dy_ * 0.5, "Bitta papkada", 84, GREEN, GREEN_BG, GREEN, "folder", a, s_)


def folder_slot(c, t):
    a, dy, s = ent(t, SLOT, 0.55)
    a *= 1 - smooth(seg(t, DROP[1] - 0.25, DROP[1]))
    if a <= 0.002:
        return
    w, h = SLOT_W, SLOT_W * 0.72
    c.save()
    c.translate(SLOT_C[0], SLOT_C[1] + dy)
    c.scale(s, s)
    dashed_rrect(c, -w / 2, -h / 2, w, h, 60, MUTED, 6, a, 34, 26)
    ctext(c, "?", 0, 110, "serif", 320, MUTED, a * 0.9)
    c.restore()


def b1_cursor(c, t):
    if not (CUR1[0] <= t < CLICK1 + 0.75):
        return
    e = ease_out_quart(seg(t, CUR1[0], CUR1[1]))
    x = lerp(3400, C2[0] + 60, e)
    y = lerp(1900, C2[1] + 30, e) - math.sin(math.pi * e) * 120
    k2 = ease_in_out(seg(t, CLICK1 + 0.2, CLICK1 + 0.7))
    x += 300 * k2
    y += 420 * k2
    a = smooth(seg(t, CUR1[0], CUR1[0] + 0.15)) * (1 - smooth(seg(t, CLICK1 + 0.35, CLICK1 + 0.7)))
    c5.your_cursor(c, x, y, a, 1 - 0.14 * bump(t, CLICK1 - 0.03, 1.0, 0.2), 1.0)
    ring_burst(c, x, y, t, CLICK1, 26, 130, ACCENT, 0.4)


def stage1(c, t):
    step_chip1(c, t)
    connector(c, t)
    step_chip2(c, t)
    folder_slot(c, t)
    computer(c, t)
    folder1(c, t)
    xf = folder_xf(t) or (FR[0], FR[1], FR_W, 0)
    for i in (2, 1, 0):
        sx = sheet_xf(i, t, xf[0], xf[1], xf[2])
        if sx and not sx[5]:
            draw_sheet(c, i, sx)
    b1_cursor(c, t)


