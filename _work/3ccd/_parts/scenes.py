

def drift(t):
    """the page's slow push-in while it is held (1.0 -> 1.022 from the pull-back to the end)"""
    return 1 + 0.022 * clamp((t - CAM2[1]) / (END - CAM2[1]))


# ---------------------------------------------------------------- the opening: clip 2's held Cloud page (its last frame)
C2_IMG = skia.Image.open(C2_LAST) if OPEN_ON_C2 else None


def s_open(c, t):
    c.drawImage(C2_IMG, 0, 0)


# ---------------------------------------------------------------- geometry (page coordinates at the final camera, z = 1)
FAC_X0, FAC_X1, FAC_TOP, FAC_BOT = 230, 2050, 930, 1830      # the facade (its top = where the gable starts)
APEX = (1140, 400)                                          # the gable's apex (under the roof)
WIN = (330, 965, 1280, 770)                                 # the window opening (x, y, w, h)
DOOR = (1690, 1190, 300, 640)                               # the front door
WIN_C = (WIN[0] + WIN[2] / 2, WIN[1] + WIN[3] / 2)
MON = (470, 1012, 1000, 562)                                # the monitor's bezel (x, y, w, h)
SCR = (MON[0] + 24, MON[1] + 24, MON[2] - 48, MON[3] - 48)  # its screen
DESK_Y = 1640                                               # the desk's top
PICK_XY = (1140, 700)                                       # the Local picker on the gable
LAP = (2480, 340, 860, 540)                                 # the other computer's lid
PHONE_C, PHONE_WH, PHONE_ROT = (2900, 1560), (420, 820), -4.0
DOOR_C = (DOOR[0] + DOOR[2] / 2, DOOR[1] + DOOR[3] * 0.44)  # where the lines end and the plate sits
LINES = [((2420, 925), DOOR_C), ((2676, 1590), DOOR_C)]
XF = 0.40                                                   # where along each line the packet stops and the ✗ lands

WALL, WALL_FOOT, INSIDE = WHITE, (237, 233, 224), (232, 227, 216)
ROOF, ROOF_HI, ROOF_LOW = ACCENT, (233, 150, 121), (188, 96, 67)
DOOR_RGB, DOOR_HI = (188, 96, 67), (201, 105, 74)
WOOD, WOOD_HI, WOOD_LOW = (214, 205, 190), (228, 221, 209), (190, 180, 163)
BEZ, BEZ_HI = (36, 36, 38), (70, 69, 66)
ALU, ALU_HI, ALU_LOW = (214, 210, 202), (232, 229, 222), (186, 181, 171)


def cam(t):
    """(focus x, focus y, zoom): on the computer, then the house, then the whole page"""
    k1 = ease_in_out(seg(t, CAM1[0], CAM1[1]))
    k2 = ease_in_out(seg(t, CAM2[0], CAM2[1]))
    f0 = (MON[0] + MON[2] / 2, MON[1] + MON[3] / 2 + 60, 1.42)
    f1 = (1140, 1105, 1.22)
    f2 = (W / 2, H / 2, 1.0)
    fx = lerp(lerp(f0[0], f1[0], k1), f2[0], k2)
    fy = lerp(lerp(f0[1], f1[1], k1), f2[1], k2)
    z = math.exp(lerp(lerp(math.log(f0[2]), math.log(f1[2]), k1), math.log(f2[2]), k2))
    return fx, fy, z


# ---------------------------------------------------------------- the desk computer and its screen
def cc_screen_ui(c, x, y, w, h, t, items=True):
    """Claude Code full screen: the bar, `claude` typed, the welcome box, Kod / Agent / App dropping in"""
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), paint(TERM_BG))
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 70), paint(TERM_BAR))
    for j in range(3):
        c.drawCircle(x + 40 + j * 34, y + 35, 10, paint((78, 76, 70)))
    draw_sprite(c, "claude", x + 190, y + 35, 40, shadow=False)
    text(c, "Claude Code", x + 222, y + 50, "uisb", 40, ACCENT)
    term_prompt(c, x + 44, y + 160, typed_at("claude", t, *P_TYPE), t, P_WELCOME, 54)
    wk = spring(t, P_WELCOME, 0.5)
    if wk > 0:
        c.save()
        lay = layer(c, clamp(wk * 2.2))
        c.drawRRect(rrect(x + 36, y + 196, w - 72, 132, 20), stroke(ACCENT, 4))
        reveal(c, "✻", x + 70, y + 280, "mono", 56, ACCENT, wk)
        reveal(c, "Welcome to Claude Code!", x + 132, y + 278, "mono", 52, CREAM, wk)
        if lay:
            c.restore()
        c.restore()
    if not items:
        return
    size = 50
    ws = [tw(s, "uisb", size) + size * 1.4 + size * 1.25 for s, _ in ITEMS]
    gap = 34
    x0 = x + w / 2 - (sum(ws) + gap * 2) / 2
    for i, (label, fn) in enumerate(ITEMS):
        k = spring(t, P_ITEMS[i], 0.5)
        if k <= 0:
            continue
        cx = x0 + sum(ws[:i]) + gap * i + ws[i] / 2
        cy = y + 412 - (1 - k) * 260
        c.save()
        c.translate(cx, cy)
        c.rotate((1 - k) * (8 if i % 2 else -8))
        lay = layer(c, clamp(k * 3))
        icon_chip(c, 0, 0, label, size, fn, bg=CREAM, border=None)
        if lay:
            c.restore()
        c.restore()


def code_icon(c, x, y, s, rgb, a=1.0):
    code_glyph(c, x, y, s, ACCENT, a)


def bot_icon(c, x, y, s, rgb, a=1.0):
    icon(c, "bot", x, y, s * 0.95, rgb, a, sw=2.0)


def app_glyph(c, x, y, s, rgb, a=1.0):
    app_icon(c, x, y, s * 0.9, a)


ITEMS = [("Kod", code_icon), ("Agent", bot_icon), ("App", app_glyph)]


def desk(c):
    x0, x1 = MON[0] - 70, MON[0] + MON[2] + 70
    for lx in (x0 + 60, x1 - 90):
        c.drawRect(skia.Rect.MakeXYWH(lx, DESK_Y + 40, 30, 260), paint(WOOD_LOW))
    c.drawRRect(rrect(x0, DESK_Y, x1 - x0, 44, 10), paint(WOOD))
    c.drawRect(skia.Rect.MakeXYWH(x0 + 6, DESK_Y, x1 - x0 - 12, 8), paint(WOOD_HI))
    c.drawRect(skia.Rect.MakeXYWH(x0 + 6, DESK_Y + 30, x1 - x0 - 12, 14), paint(WOOD_LOW))


def monitor2(c, t):
    """the desk computer in layers: stand, foot, bezel with a lit top edge and a darker chin, Claude Code on its screen"""
    x, y, w, h = MON
    cx = x + w / 2
    c.drawRRect(rrect(cx - 46, y + h - 10, 92, DESK_Y - (y + h) + 14, 10), paint(ALU_LOW))
    c.drawRRect(rrect(cx - 170, DESK_Y - 22, 340, 26, 12), paint(ALU))
    c.drawRect(skia.Rect.MakeXYWH(cx - 160, DESK_Y - 22, 320, 6), paint(ALU_HI))
    shadow2(c, x, y, w, h, 30, 0.0, 1.0, 0.9)
    c.drawRRect(rrect(x, y, w, h, 30), paint(BEZ))
    c.save()
    c.clipRRect(rrect(x, y, w, h, 30), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 7), paint(BEZ_HI))
    c.restore()
    sx, sy, sw, sh = SCR
    c.drawRRect(rrect(sx, sy, sw, sh, 10), paint((28, 28, 27)))
    wk = spring(t, P_WAKE, 0.55)
    if wk > 0:
        c.save()
        c.clipRRect(rrect(sx, sy, sw, sh, 10), True)
        c.translate(sx + sw / 2, sy + sh / 2)
        s = lerp(0.92, 1.0, wk)
        c.scale(s, s)
        c.translate(-(sx + sw / 2), -(sy + sh / 2))
        lay = layer(c, clamp(wk * 2.0))
        cc_screen_ui(c, sx, sy, sw, sh, t)
        if lay:
            c.restore()
        c.restore()


# ---------------------------------------------------------------- the house: facade with a window, the roof, the door
def facade_path():
    p = skia.Path()
    p.moveTo(FAC_X0, FAC_BOT)
    p.lineTo(FAC_X0, FAC_TOP)
    p.lineTo(*APEX)
    p.lineTo(FAC_X1, FAC_TOP)
    p.lineTo(FAC_X1, FAC_BOT)
    p.close()
    p.addRRect(rrect(*WIN, 22))
    p.setFillType(skia.PathFillType.kEvenOdd)
    return p


FACADE = facade_path()
ROOF_PATH = round_poly([(APEX[0], APEX[1] - 112), (FAC_X1 + 150, FAC_TOP + 2), (FAC_X1 + 106, FAC_TOP + 74),
                        (APEX[0], APEX[1] - 2), (FAC_X0 - 106, FAC_TOP + 74), (FAC_X0 - 150, FAC_TOP + 2)], [26, 18, 18, 16, 18, 18])
ROOF_UNDER = round_poly([(APEX[0], APEX[1] - 30), (FAC_X1 + 120, FAC_TOP + 46), (FAC_X1 + 106, FAC_TOP + 74),
                         (APEX[0], APEX[1] - 2), (FAC_X0 - 106, FAC_TOP + 74), (FAC_X0 - 120, FAC_TOP + 46)], 12)


def inside(c, a):
    """the room behind the window: a darker back wall"""
    if a <= 0.002:
        return
    c.drawRRect(rrect(*WIN, 22), paint(INSIDE, a))
    c.drawRect(skia.Rect.MakeXYWH(WIN[0], WIN[1] + WIN[3] - 70, WIN[2], 70), paint((224, 218, 205), a))   # the floor


def facade(c, a):
    if a <= 0.002:
        return
    lay = layer(c, a)
    c.drawOval(skia.Rect.MakeLTRB(FAC_X0 - 40, FAC_BOT - 34, FAC_X1 + 40, FAC_BOT + 60), paint(SH, 0.22, MaskFilter=blur(30)))
    c.drawPath(FACADE, paint(WALL))
    c.save()
    c.clipPath(FACADE, True)
    c.drawRect(skia.Rect.MakeLTRB(FAC_X0, FAC_BOT - 74, FAC_X1, FAC_BOT), paint(WALL_FOOT))           # a darker foot
    c.restore()
    c.drawPath(FACADE, stroke(HAIR, 4))
    # the window's frame and sill; a soft shadow of the frame on the room
    x, y, w, h = WIN
    c.save()
    c.clipRRect(rrect(x, y, w, h, 22), True)
    c.drawRRect(rrect(x - 30, y - 30, w + 60, 64, 20), paint(SH, 0.16, MaskFilter=blur(14)))
    c.restore()
    c.drawRRect(rrect(x, y, w, h, 22), stroke((226, 221, 210), 18))
    c.drawRRect(rrect(x - 40, y + h - 6, w + 80, 46, 14), paint((241, 238, 230)))
    c.drawRect(skia.Rect.MakeXYWH(x - 34, y + h - 6, w + 68, 7), paint(WHITE))
    c.drawRRect(rrect(x - 40, y + h - 6, w + 80, 46, 14), stroke(HAIR, 3))
    if lay:
        c.restore()


def roof(c, a):
    if a <= 0.002:
        return
    lay = layer(c, a)
    c.drawPath(ROOF_PATH, paint(SH, 0.25, MaskFilter=blur(18)))
    c.drawPath(ROOF_PATH, paint(ROOF))
    c.drawPath(ROOF_UNDER, paint(ROOF_LOW))
    c.save()
    c.clipPath(ROOF_PATH, True)
    hi = skia.Path()
    hi.moveTo(FAC_X0 - 160, FAC_TOP + 6)
    hi.lineTo(APEX[0], APEX[1] - 108)
    hi.lineTo(FAC_X1 + 160, FAC_TOP + 6)
    c.drawPath(hi, stroke(ROOF_HI, 16))                                            # a lit top edge
    c.restore()
    if lay:
        c.restore()


def door(c, a):
    if a <= 0.002:
        return
    x, y, w, h = DOOR
    lay = layer(c, a)
    c.drawRRect(rrect(x - 14, y - 14, w + 28, h + 14, 26), paint((226, 221, 210)))   # the frame
    c.drawRRect(rrect(x, y, w, h, 18), paint(DOOR_RGB))
    c.save()
    c.clipRRect(rrect(x, y, w, h, 18), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 9), paint(ROOF_HI))
    for j in range(2):                                                             # two recessed panels
        c.drawRRect(rrect(x + 40, y + 54 + j * 300, w - 80, 236, 12), stroke(DOOR_HI, 6))
    c.restore()
    c.drawCircle(x + 44, y + h * 0.55, 15, paint(CREAM))
    c.drawRect(skia.Rect.MakeXYWH(x - 30, FAC_BOT - 6, w + 60, 14), paint((226, 221, 210)))   # the step
    if lay:
        c.restore()


def house_and_computer(c, t):
    kh = spring(t, P_HOUSE, 0.65)
    kr = spring(t, P_ROOF, 0.6)
    kd = spring(t, P_DOOR, 0.5)
    inside(c, clamp(kh * 2.2))
    # the desk computer drops in (a ground shadow that tightens as it lands)
    km = spring(t, P_MON, 0.6)
    if km > 0:
        dy = -160 * (1 - km)
        if kh < 0.02:
            c.drawOval(skia.Rect.MakeLTRB(MON[0] - 60, DESK_Y + 280, MON[0] + MON[2] + 60, DESK_Y + 340),
                       paint(SH, 0.22 * km, MaskFilter=blur(26 + 30 * (1 - km))))
        c.save()
        c.translate(0, dy)
        lay = layer(c, clamp(km * 2.6))
        desk(c)
        monitor2(c, t)
        if lay:
            c.restore()
        c.restore()
    # the facade grows in round the window (scaled about the window, so the computer stays framed)
    if kh > 0:
        c.save()
        s = lerp(1.07, 1.0, kh)
        c.translate(*WIN_C)
        c.scale(s, s)
        c.translate(-WIN_C[0], -WIN_C[1] - 40 * (1 - kh))
        facade(c, clamp(kh * 2.0))
        c.restore()
    if kd > 0:
        c.save()
        c.translate(0, 60 * (1 - kd))
        door(c, clamp(kd * 2.4))
        c.restore()
    if kr > 0:
        c.save()
        c.translate(0, -260 * (1 - kr))
        roof(c, clamp(kr * 3.0))
        c.restore()


def local_picker(c, t):
    """the app's dark "Local" picker flies in from the upper right on a bent path and lands on the gable"""
    t0, t1 = P_LOCAL
    if t < t0:
        return
    e = ease_in_out(seg(t, t0, t1))
    k = spring(t, t1 - 0.12, 0.5)
    x = lerp(PICK_XY[0] + 900, PICK_XY[0], e)
    y = lerp(PICK_XY[1] - 560, PICK_XY[1], e) - math.sin(math.pi * e) * 120 + 10 * (1 - k) * (t >= t1 - 0.12)
    c.save()
    c.translate(x, y)
    c.rotate(7 * (1 - e))
    s = lerp(1.15, 1.0, e)
    c.scale(s, s)
    picker(c, clamp(seg(t, t0, t0 + 0.15)), 1.2 * math.sin(math.pi * e))
    c.restore()


# ---------------------------------------------------------------- the other computer, the phone
def device_screen(c, x, y, w, h, t, mark, title_size, status_size):
    """Claude Code on another device: its mark, the name, then "Ulanmoqda…" -> "Ulanmadi" """
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), paint(TERM_BG))
    cy = y + h * 0.36
    cc_mark(c, x + w / 2, cy, mark, shadow=False)
    ctext(c, "Claude Code", x + w / 2, cy + mark * 0.5 + title_size * 1.35, "uisb", title_size, CREAM)
    ka = spring(t, P_RUN[0], 0.35)
    if ka <= 0:
        return
    fail = smooth(seg(t, P_NO[0], P_NO[0] + 0.25))
    label = "Ulanmadi" if fail > 0.5 else "Ulanmoqda…"
    sz = status_size
    iw = sz * 1.2
    pw = tw(label, "uisb", sz) + iw + sz * 1.3
    ph = sz * 1.8
    px, py = x + w / 2 - pw / 2, y + h * 0.80 - ph / 2
    lay = layer(c, clamp(ka * 2))
    c.drawRRect(rrect(px, py, pw, ph, ph / 2), paint(mix((52, 51, 48), (92, 40, 36), fail)))
    ix, iy = px + sz * 0.6 + iw * 0.4, py + ph / 2
    if fail > 0.5:
        for d in (1, -1):
            c.drawLine(ix - sz * 0.3, iy - sz * 0.3 * d, ix + sz * 0.3, iy + sz * 0.3 * d, stroke((255, 140, 128), sz * 0.11))
    else:
        r = sz * 0.34
        arc = skia.Path()
        arc.addArc(skia.Rect.MakeXYWH(ix - r, iy - r, 2 * r, 2 * r), (t * 420) % 360, 270)
        c.drawPath(arc, stroke(ACCENT, sz * 0.11, StrokeCap=skia.Paint.kRound_Cap))
    text(c, label, px + sz * 0.6 + iw, iy + sz * 0.36, "uisb", sz, mix(CREAM, (255, 160, 150), fail))
    if lay:
        c.restore()


def laptop2(c, t, lid):
    """the other computer in layers: an aluminium base with a darker lip, the lid (opening by `lid`) with a lit edge"""
    x, y, w, h = LAP
    hinge = y + h
    bx0, bx1 = x - 80, x + w + 80
    c.drawOval(skia.Rect.MakeLTRB(bx0 + 30, hinge + 40, bx1 - 30, hinge + 110), paint(SH, 0.22, MaskFilter=blur(24)))
    base = round_poly([(x - 40, hinge), (x + w + 40, hinge), (bx1, hinge + 58), (bx0, hinge + 58)], [10, 10, 14, 14])
    c.drawPath(base, paint(ALU))
    c.drawRect(skia.Rect.MakeXYWH(bx0 + 20, hinge + 44, bx1 - bx0 - 40, 14), paint(ALU_LOW))
    c.drawRRect(rrect(x + w / 2 - 100, hinge + 2, 200, 14, 7), paint(ALU_LOW))
    if lid <= 0.01:
        return
    c.save()
    c.translate(0, hinge)
    c.scale(1, lid)
    c.translate(0, -hinge)
    shadow2(c, x, y, w, h, 30, 0.0, 1.0, 0.8)
    c.drawRRect(rrect(x, y, w, h, 30), paint(BEZ))
    c.save()
    c.clipRRect(rrect(x, y, w, h, 30), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 7), paint(BEZ_HI))
    sx, sy, sw, sh = x + 24, y + 24, w - 48, h - 48
    c.clipRRect(rrect(sx, sy, sw, sh, 10), True)
    device_screen(c, sx, sy, sw, sh, t, 150, 56, 54)
    c.restore()
    c.restore()


def phone2(c, t):
    w, h = PHONE_WH
    x, y = -w / 2, -h / 2
    shadow2(c, x, y, w, h, 64, 0.0, 1.0, 0.8)
    c.drawRRect(rrect(x, y, w, h, 64), paint(BEZ))
    c.save()
    c.clipRRect(rrect(x, y, w, h, 64), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 7), paint(BEZ_HI))
    sx, sy, sw, sh = x + 18, y + 18, w - 36, h - 36
    c.clipRRect(rrect(sx, sy, sw, sh, 48), True)
    device_screen(c, sx, sy, sw, sh, t, 130, 52, 50)
    c.drawRRect(rrect(-56, sy + 18, 112, 30, 15), paint((10, 10, 10)))                # the camera island
    c.restore()


def phone_glyph(c, cx, cy, s, rgb, a=1.0):
    c.drawRRect(rrect(cx - s * 0.24, cy - s * 0.42, s * 0.48, s * 0.84, s * 0.1), stroke(rgb, s * 0.075, a))
    c.drawLine(cx - s * 0.06, cy + s * 0.27, cx + s * 0.06, cy + s * 0.27, stroke(rgb, s * 0.075, a))


def on_line(i, f):
    (x0, y0), (x1, y1) = LINES[i]
    return lerp(x0, x1, f), lerp(y0, y1, f)


def float_y(t, t0, ph):
    return 4 * math.sin((t - t0) * 1.7 + ph) * smooth(seg(t, t0 + 0.6, t0 + 1.4))


def devices(c, t):
    dim = 1 - 0.3 * smooth(seg(t, P_NO[1] + 0.15, P_NO[1] + 0.5))
    # the dashed lines toward the door; packets run while "boshqara"
    lk = seg(t, P_LINES[0], P_LINES[1])
    if lk > 0:
        for i in range(2):
            (x0, y0), (x1, y1) = LINES[i]
            bad = smooth(seg(t, P_NO[i], P_NO[i] + 0.3))
            run = seg(t, P_RUN[0], P_NO[i])
            p = stroke(mix(MUTED, RED, 0.5 * bad), 9, lerp(1.0, 0.55, bad), StrokeCap=skia.Paint.kRound_Cap)
            p.setPathEffect(skia.DashPathEffect.Make([30, 24], -min(t, P_NO[i]) * 140 * (run > 0)))
            path = skia.Path()
            path.moveTo(x0, y0)
            path.lineTo(x1, y1)
            draw_on(c, path, p, ease_in_out(lk))
    # the other computer slides in from the right, its lid opens
    kl = spring(t, P_LAPTOP, 0.7)
    if kl > 0:
        lid = spring(t, P_LAPTOP + 0.16, 0.55)
        c.save()
        c.translate(700 * (1 - kl), float_y(t, P_LAPTOP, 0.0))
        lay = layer(c, clamp(kl * 2.5) * dim)
        laptop2(c, t, lid)
        if lay:
            c.restore()
        c.restore()
        a, r, s = enter(t, P_LAPTOP + 0.22, 0.55)
        if a > 0.002:
            chip(c, LAP[0] + LAP[2] / 2, LAP[1] + LAP[3] + 185 + r, "Boshqa kompyuter", 76, INK, WHITE, "laptop", a * dim)
    # the phone rises from below, turned a little
    kp = spring(t, P_PHONE, 0.7)
    if kp > 0:
        c.save()
        c.translate(PHONE_C[0], PHONE_C[1] + 620 * (1 - kp) + float_y(t, P_PHONE, 1.3))
        c.rotate(PHONE_ROT - 6 * (1 - kp))
        lay = layer(c, clamp(kp * 2.5) * dim)
        phone2(c, t)
        if lay:
            c.restore()
        c.restore()
        a, r, s = enter(t, P_PHONE + 0.22, 0.55)
        if a > 0.002:
            icon_chip(c, PHONE_C[0] + 520, PHONE_C[1] + 40 + r, "Telefon", 76, phone_glyph, a=a * dim)
    # a packet runs down each line and stops; a red ✗ there
    for i in range(2):
        k = seg(t, P_RUN[0] + i * 0.06, P_NO[i])
        if k > 0:
            da = 1 - smooth(seg(t, P_NO[i], P_NO[i] + 0.16))
            if da > 0.002:
                dx, dy = on_line(i, XF * ease_in_out(k))
                c.drawCircle(dx, dy + 4, 26, paint(SH, 0.25 * da, MaskFilter=blur(6)))
                c.drawCircle(dx, dy, 26, paint(WHITE, da))
                c.drawCircle(dx, dy, 18, paint(ACCENT, da))
        xk = seg(t, P_NO[i], P_NO[i] + 0.3)
        if xk > 0:
            x_disc(c, *on_line(i, XF), 54, xk)


# ---------------------------------------------------------------- Remote Control: a dark plate on the door, its switch off
RC_W, RC_H, RC_TOG = 440, 330, 92


def rc_plate(c, t):
    k = spring(t, P_RC, 0.55)
    if k <= 0:
        return
    lift = 1.4 * (1 - k)
    c.save()
    c.translate(DOOR_C[0], DOOR_C[1] - 220 * (1 - k))
    c.rotate(-5 * (1 - k))
    lay = layer(c, clamp(k * 3))
    x, y = -RC_W / 2, -RC_H / 2
    shadow2(c, x, y, RC_W, RC_H, 46, lift, 1.0, 0.9)
    c.drawRRect(rrect(x, y, RC_W, RC_H, 46), paint(PK_BG))
    c.drawRRect(rrect(x, y, RC_W, RC_H, 46), stroke(PK_EDGE, 3))
    c.save()
    c.clipRRect(rrect(x, y, RC_W, RC_H, 46), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, RC_W, 6), paint((74, 74, 74)))
    c.restore()
    text(c, "Remote", x + 50, y + 104, "uisb", 70, PK_FG)
    text(c, "Control", x + 50, y + 186, "uisb", 70, PK_FG)
    tx, ty = x + 50, y + RC_H - 50 - RC_TOG
    toggle(c, tx, ty, RC_TOG, 0.0, off_rgb=(92, 92, 92))
    rk = seg(t, P_RING, P_RING + 0.32)
    if rk > 0:
        pad = 16
        tw_ = RC_TOG * 1.75
        lit_ring(c, tx - pad, ty - pad, tw_ + 2 * pad, RC_TOG + 2 * pad, RC_TOG / 2 + pad, rk, sw=9)
        ring_burst(c, tx + tw_ / 2, ty + RC_TOG / 2, t, P_RING + 0.05, 90, 230, ACCENT, 0.45)
    if lay:
        c.restore()
    c.restore()


# ---------------------------------------------------------------- the page
def s_local(c, t):
    page(c)
    fx, fy, z = cam(t)
    z *= drift(t)
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(z, z)
    c.translate(-fx, -fy)
    house_and_computer(c, t)
    local_picker(c, t)
    devices(c, t)
    rc_plate(c, t)
    c.restore()
