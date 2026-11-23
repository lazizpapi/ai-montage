

# ---------------------------------------------------------------- this clip's small pieces (clip 5's look)
GREEN_BG = (236, 246, 239)
MANILA = ((178, 140, 92), (150, 114, 70), (214, 178, 124), (232, 206, 160), (196, 160, 108))   # back, inside, front, lit edge, foot
PK_BG, PK_EDGE, PK_FG, PK_DIM = c5.PK_BG, c5.PK_EDGE, c5.PK_FG, c5.PK_DIM


def show_lit(t, t0, t1):
    return smooth(seg(t, t0, t0 + 0.3)) * (1 - smooth(seg(t, t1, t1 + 0.3)))


def soft_pill(c, cx, cy, label, size, fg, bg, edge, icon_name=None, a=1.0, s=1.0, h=None):
    """clip 5's pill: a two-part warm shadow, a fill, an edge; an optional Lucide icon before the label"""
    if a <= 0.002:
        return 0
    h = h or size * 1.9
    iw = size * 1.15 if icon_name else 0
    w = tw(label, "uisb", size) + size * 1.6 + iw
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    lay = layer(c, a)
    shadow2(c, -w / 2, -h / 2, w, h, h / 2, 0.0, 1.0, 0.7)
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), paint(bg))
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), stroke(edge, 4))
    x = -w / 2 + size * 0.8
    if icon_name:
        icon(c, icon_name, x + size * 0.45, 2, size * 0.95, fg, sw=2.2)
        x += iw
    text(c, label, x, size * 0.36, "uisb", size, fg)
    if lay:
        c.restore()
    c.restore()
    return w


def ent(t, t0, dur=0.6, out=None, outdur=0.45):
    """(alpha, dy, scale) of a spring entrance at t0 and a soft exit at `out`"""
    k = spring(t, t0, dur)
    a, dy, s = clamp(k * 2.4), 60 * (1 - k), lerp(0.94, 1.0, k)
    if out is not None:
        ko = seg(t, out, out + outdur)
        a *= 1 - smooth(ko)
        dy += 40 * ease_in(ko)
        s *= 1 - 0.03 * ko
    return a, dy, s


def cloud_glyph(c, cx, cy, s, rgb, a=1.0):
    sw = s * 0.09
    p = skia.Path()
    p.moveTo(cx - s * 0.38, cy + s * 0.22)
    p.lineTo(cx + s * 0.32, cy + s * 0.22)
    p.arcTo(skia.Rect.MakeLTRB(cx + s * 0.1, cy - s * 0.1, cx + s * 0.54, cy + s * 0.22 + 0.01), 90, -180, False)
    p.arcTo(skia.Rect.MakeLTRB(cx - s * 0.26, cy - s * 0.4, cx + s * 0.24, cy + s * 0.1), -10, -150, False)
    p.arcTo(skia.Rect.MakeLTRB(cx - s * 0.56, cy - s * 0.14, cx - s * 0.2, cy + s * 0.22), -90, -180, False)
    p.close()
    c.drawPath(p, stroke(rgb, sw, a, StrokeJoin=skia.Paint.kRound_Join))


def level_glyph(c, x, base, k=1.0, bump_=0.0):
    """three rising bars, the first lit: the beginner level"""
    for j, hh in enumerate((64, 100, 136)):
        kk = clamp(k * 3 - j * 0.5)
        if kk <= 0:
            continue
        hj = hh * ease_out_quart(kk) * (1 + (0.12 * bump_ if j == 0 else 0))
        c.drawRRect(rrect(x + j * 54, base - hj, 38, hj, 12), paint(ACCENT if j == 0 else BAR_GREY, clamp(kk * 2)))


def app_tile(c, cx, cy, s, name, a=1.0):
    """an app: an ink squircle with a cream Lucide icon"""
    c.drawRRect(rrect(cx - s / 2, cy - s / 2, s, s, s * 0.26), paint(INK, a))
    icon(c, name, cx, cy, s * 0.56, CREAM, a, sw=1.9)


def code_file(c, cx, cy, h, a=1.0, rot=0.0):
    """a code file: a white page with a folded corner and an orange </>"""
    if a <= 0.002:
        return
    c.save()
    c.translate(cx, cy)
    c.rotate(rot)
    w = h * 0.78
    f = h * 0.24
    p = skia.Path()
    p.moveTo(-w / 2 + h * 0.06, -h / 2)
    p.lineTo(w / 2 - f, -h / 2)
    p.lineTo(w / 2, -h / 2 + f)
    p.lineTo(w / 2, h / 2 - h * 0.06)
    p.quadTo(w / 2, h / 2, w / 2 - h * 0.06, h / 2)
    p.lineTo(-w / 2 + h * 0.06, h / 2)
    p.quadTo(-w / 2, h / 2, -w / 2, h / 2 - h * 0.06)
    p.lineTo(-w / 2, -h / 2 + h * 0.06)
    p.quadTo(-w / 2, -h / 2, -w / 2 + h * 0.06, -h / 2)
    p.close()
    c.save()
    c.translate(0, h * 0.04)
    c.drawPath(p, paint(SH, 0.22 * a, MaskFilter=c5.blur(h * 0.06)))
    c.restore()
    c.drawPath(p, paint(WHITE, a))
    c.drawPath(p, stroke(HAIR, max(2, h * 0.014), a))
    fold = skia.Path()
    fold.moveTo(w / 2 - f, -h / 2)
    fold.lineTo(w / 2 - f, -h / 2 + f)
    fold.lineTo(w / 2, -h / 2 + f)
    c.drawPath(fold, stroke(HAIR, max(2, h * 0.014), a))
    code_glyph(c, 0, h * 0.06, h * 0.42, ACCENT, a)
    for j, lw in enumerate((0.5, 0.34)):
        c.drawRRect(rrect(-w * 0.3, h * 0.28 + j * h * 0.09, w * lw, h * 0.045, h * 0.022), paint(SKEL, a))
    c.restore()


def manila_folder(c, w, **kw):
    """clip 5's folder in a neutral manila colour (this is a real folder on disk, not the environment)"""
    saved = (c5.F_BACK, c5.F_IN, c5.F_FRONT, c5.F_HI, c5.F_LOW)
    c5.F_BACK, c5.F_IN, c5.F_FRONT, c5.F_HI, c5.F_LOW = MANILA
    try:
        c5.folder2(c, w, **kw)
    finally:
        c5.F_BACK, c5.F_IN, c5.F_FRONT, c5.F_HI, c5.F_LOW = saved


# ---------------------------------------------------------------- B0: clip 5's last page, then "koʻp holatda", then "Foydasi"
FE, FE_W = c5.FE, c5.FE_W       # clip 5's last hold: the folder at (1920, 1230), 1480 wide
FX2, FY2, FW2 = 840, 1160, 1000  # aside, from "Lekin"
HOVER5 = spring(T5, c5.E_HOVER, 0.6)
DRIFT_RATE = 0.022 / (c5.END - c5.B[0] - c5.TIN)     # clip 5's push-in, carried on


def drift0(t):
    return c5.drift(T5) + DRIFT_RATE * t


DECK = [(2010, 1010, -7.0, 0), (2420, 930, -3.0, 1), (2830, 1000, 1.5, 2), (3240, 940, 5.0, 3), (2620, 1460, -1.5, 4)]
DW, DH = 800, 560                # each app window
TBAR = 96


def mini_app(c, v, slot_k=0.0, ok_k=0.0):
    """a small app window centred on (0, 0): title bar with its tab and mark, then a wireframe of the app (variant v);
    an empty dashed slot where a Local tag would go; a ✓"""
    x, y = -DW / 2, -DH / 2
    c5.paper(c, x, y, DW, DH, 36)
    c.save()
    c.clipRRect(rrect(x, y, DW, DH, 36), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, DW, TBAR), paint(CREAM_2))
    c.drawRect(skia.Rect.MakeXYWH(x, y + TBAR - 3, DW, 3), paint(HAIR))
    for i in range(3):
        c.drawCircle(x + 44 + i * 34, y + TBAR / 2, 11, paint((208, 203, 192)))
    tab = c5.round_poly([(x + 160, y + TBAR), (x + 160, y + 16), (x + 330, y + 16), (x + 330, y + TBAR)], [0, 20, 20, 0])
    c.drawPath(tab, paint(WHITE))
    c5.app_icon(c, x + 202, y + 58, 44)
    c.drawRRect(rrect(x + 238, y + 50, 70, 18, 9), paint(SKEL))
    px, py, pw, ph = x + 40, y + TBAR + 36, DW - 80, DH - TBAR - 72
    if v == 0:                                            # a site: a picture, a heading, a button
        c.drawRRect(rrect(px, py, pw * 0.48, ph, 26), paint(PEACH))
        c.save()
        c.clipRRect(rrect(px, py, pw * 0.48, ph, 26), True)
        hill = c5.round_poly([(px - 20, py + ph + 20), (px + 90, py + ph * 0.45), (px + 190, py + ph * 0.8), (px + 260, py + ph * 0.5),
                              (px + pw * 0.48 + 30, py + ph + 20)], 30)
        c.drawPath(hill, paint(ACCENT))
        c.restore()
        c.drawRRect(rrect(px + pw * 0.54, py + 10, pw * 0.4, 40, 14), paint(mix(INK, WHITE, 0.08)))
        for j, lw in enumerate((0.42, 0.34, 0.38)):
            c.drawRRect(rrect(px + pw * 0.54, py + 84 + j * 38, pw * lw, 20, 10), paint(SKEL))
        c.drawRRect(rrect(px + pw * 0.54, py + ph - 70, 190, 70, 35), paint(ACCENT))
    elif v == 1:                                          # a chat: bubbles
        c.drawRRect(rrect(px + pw * 0.38, py + 6, pw * 0.62, 70, 30), paint(CREAM_2))
        draw_sprite(c, "claude", px + 30, py + 130, 52, shadow=False)
        for j, lw in enumerate((0.78, 0.66, 0.4)):
            c.drawRRect(rrect(px + 80, py + 110 + j * 40, pw * lw * 0.9, 20, 10), paint(SKEL))
        c.drawRRect(rrect(px + pw * 0.48, py + ph - 70, pw * 0.52, 70, 30), paint(CREAM_2))
    elif v == 2:                                          # a table
        for r in range(5):
            yy = py + r * (ph / 5)
            c.drawRect(skia.Rect.MakeXYWH(px, yy + ph / 5 - 2, pw, 2), paint(HAIR))
            for k, (cx0, cw) in enumerate(((0, 0.3), (0.36, 0.26), (0.68, 0.22))):
                c.drawRRect(rrect(px + pw * cx0, yy + 22, pw * cw * (0.6 + 0.4 * ((r + k) % 2)), 22, 11),
                            paint(ACCENT if (r == 0) else SKEL, 0.55 if r == 0 else 1.0))
    elif v == 3:                                          # a dashboard: columns
        for k, hk in enumerate((0.45, 0.7, 0.55, 0.9, 0.62, 0.8)):
            bw_ = pw / 6 * 0.62
            bx_ = px + k * pw / 6 + pw / 6 * 0.19
            c.drawRRect(rrect(bx_, py + ph * (1 - hk), bw_, ph * hk, 12), paint(ACCENT if k == 3 else BAR_GREY))
    else:                                                 # a form: fields and a button
        for j in range(3):
            c.drawRRect(rrect(px, py + j * 82, pw, 62, 18), stroke(HAIR, 4))
            c.drawRRect(rrect(px + 24, py + j * 82 + 22, pw * (0.3 + 0.1 * j), 18, 9), paint(SKEL))
        c.drawRRect(rrect(px + pw - 220, py + ph - 64, 220, 64, 32), paint(ACCENT))
    c.restore()
    c.drawRRect(rrect(x, y, DW, DH, 36), stroke(HAIR, 3))
    if slot_k > 0:                                        # where the Local tag would sit: empty
        sw_, sh_ = 230, 70
        sx = x + DW - 30 - sw_
        c.save()
        c.translate(sx + sw_ / 2, y + TBAR / 2)
        c.scale(lerp(0.85, 1, slot_k), lerp(0.85, 1, slot_k))
        sa = clamp(slot_k * 2.4)
        dashed_rrect(c, -sw_ / 2, -sh_ / 2, sw_, sh_, sh_ / 2, MUTED, 4, sa, 16, 12)
        icon(c, "laptop", -sw_ / 2 + 46, 1, 40, MUTED, 0.65 * sa, sw=2.0)
        text(c, "Local", -sw_ / 2 + 80, 14, "uisb", 40, MUTED, 0.65 * sa)
        c.restore()
    c5.done_disc(c, DW / 2 - 10, -DH / 2 + 10, 54, ok_k)


def deck(c, t):
    """five apps land one by one, fanned and overlapping; each has an empty Local slot; all five ✓ anyway"""
    for n, (cx, cy, rot, v) in enumerate(DECK):
        t0 = GRID_IN + n * GRID_STEP * 1.6
        k = spring(t, t0, 0.62)
        if k <= 0:
            continue
        ko = seg(t, GRID_OUT + n * 0.035, GRID_OUT + n * 0.035 + 0.45)
        a = clamp(k * 2.6) * (1 - smooth(ko))
        if a <= 0.002:
            continue
        ph = 2 * math.pi * (0.19 * t + n / 5)
        fl = smooth(seg(t, t0 + 0.6, t0 + 1.4)) * 4 * math.sin(ph)        # a few px of float once settled
        c.save()
        c.translate(cx + 80 * (1 - k), cy - 260 * (1 - k) + fl + 40 * ease_in(ko))
        c.rotate(rot + 4 * (1 - k))
        sc = lerp(1.06, 1.0, k) * (1 - 0.03 * ko)
        c.scale(sc, sc)
        lay = layer(c, a)
        mini_app(c, v, spring(t, SLOT_T + n * 0.05, 0.45), seg(t, NOT_T + n * 0.07, NOT_T + n * 0.07 + 0.35))
        if lay:
            c.restore()
        c.restore()


PC = (1560, 400, 2120, 1320)    # the "Foydasi" card (x, y, w, h)
BX0, BW = PC[0] + 110, PC[2] - 220 - 150
BAR_Y = [PC[1] + 545, PC[1] + 995]
BAR_H = 150
NSEG, SEG_GAP = 10, 24
CARD_IN = 6.45                  # the card lands as the apps leave
ROW1_SEGS = [8.05, 8.30]        # "judayam kamroq": two segments light, then it stops
SEG2 = [BAR2_FILL[0] + j * (BAR2_FILL[1] - BAR2_FILL[0]) / NSEG for j in range(NSEG)]


def meter(c, x, y, lit_k, rgb):
    """a segmented meter; lit_k[j] = 0..1 for segment j"""
    sw_ = (BW - (NSEG - 1) * SEG_GAP) / NSEG
    for j in range(NSEG):
        sx = x + j * (sw_ + SEG_GAP)
        k = lit_k[j]
        c.drawRRect(rrect(sx, y, sw_, BAR_H, 30), paint(CREAM_2))
        c.drawRRect(rrect(sx, y, sw_, BAR_H, 30), stroke(HAIR, 3))
        if k > 0:
            s = lerp(1.12, 1.0, ease_out_quart(k))
            c.save()
            c.translate(sx + sw_ / 2, y + BAR_H / 2)
            c.scale(s, s)
            c.drawRRect(rrect(-sw_ / 2, -BAR_H / 2, sw_, BAR_H, 30), paint(rgb, clamp(k * 2.5)))
            c.restore()
    return sw_


def bars(c, t):
    k = spring(t, CARD_IN, 0.65)
    if k <= 0:
        return
    x, y, w, h = PC
    c.save()
    c.translate(x + w / 2, y + h / 2 + 120 * (1 - k))
    sc = lerp(0.95, 1.0, k)
    c.scale(sc, sc)
    c.translate(-(x + w / 2), -(y + h / 2))
    lay = layer(c, clamp(k * 2.5))
    c5.paper(c, x, y, w, h, 56, 0.6 * (1 - k))
    # the header: "Foydasi" and the Local picker it is about
    reveal(c, "Foydasi", BX0, y + 250, "serif", 180, INK, seg(t, HEAD, HEAD + 0.5))
    kp = spring(t, CARD_IN + 0.15, 0.5)
    if kp > 0:
        c.save()
        c.translate(x + w - 110 - c5.picker_w() / 2, y + 190)
        c5.picker(c, clamp(kp * 2.5), 0.0, show_lit(t, BAR2_OK, BAR2_OK + 0.8))
        c.restore()
    c.drawRect(skia.Rect.MakeXYWH(x + 80, y + 330, w - 160, 3), paint(HAIR))
    for r in range(2):
        t0 = (BAR1, BAR2)[r]
        ka = spring(t, t0, 0.55)
        if ka <= 0:
            continue
        yy = BAR_Y[r]
        ok = seg(t, BAR2_OK, BAR2_OK + 0.3) if r == 1 else 0.0
        reveal(c, ("Notoʻgʻri", "Toʻgʻri")[r], BX0, yy - 46, "uisb", 92, mix((GREY, INK)[r], GREEN, ok), seg(t, t0, t0 + 0.45))
        la = layer(c, clamp(ka * 2.5))
        if r == 0:
            lit = [seg(t, ROW1_SEGS[j], ROW1_SEGS[j] + 0.3) if j < 2 else 0.0 for j in range(NSEG)]
            sw_ = meter(c, BX0, yy, lit, MUTED)
            kk = spring(t, KAM, 0.45)
            if kk > 0:
                kw = tw("Kam", "uisb", 70) + 70 * 1.6
                soft_pill(c, BX0 + tw("Notoʻgʻri", "uisb", 92) + 50 + kw / 2, yy - 78, "Kam", 70, GREY, WHITE, HAIR, None,
                          clamp(kk * 2.4), lerp(0.85, 1, kk))
        else:
            lit = [seg(t, SEG2[j], SEG2[j] + 0.3) for j in range(NSEG)]
            meter(c, BX0, yy, lit, mix(ACCENT, GREEN, ok))
            c5.done_disc(c, BX0 + BW + 120, yy + BAR_H / 2, 74, seg(t, BAR2_OK, BAR2_OK + 0.35))
        if la:
            c.restore()
    if lay:
        c.restore()
    c.restore()


def stage0(c, t):
    # ---- the folder: clip 5's last hold, then aside
    g = ease_in_out(seg(t, LEKIN[0], LEKIN[1]))
    fx, fy = lerp(FE[0], FX2, g), lerp(FE[1], FY2, g)
    fw = FE_W * math.exp(lerp(0, math.log(FW2 / FE_W), g))
    z = fw / c5.FW_W
    fh = fw * 0.72
    hover = HOVER5 * (1 - ease_in_out(seg(t, CUR_OUT[0], CUR_OUT[1])))
    lift = 0.35 * hover + 0.55 * math.sin(math.pi * g)
    dy = -16 * (fw / 860) * hover            # clip 5 v2: the folder's own unit
    dim = smooth(seg(t, NOT_T, NOT_T + 0.4)) * (1 - smooth(seg(t, GRID_OUT, GRID_OUT + 0.45)))
    tag_lit = show_lit(t, ENV_RING, ENV_RING + 0.7) + show_lit(t, BAR2_OK, BAR2_OK + 0.8)
    tag_bump = bump(t, ENV_RING, 1.0, 0.4) + bump(t, BAR2_OK, 1.0, 0.4)
    c.save()
    c.translate(fx, fy + dy)
    c5.folder2(c, fw, 0.0, 1 - 0.55 * dim, lift, 1.0, 1.0, 1.0, tag_lit, tag_bump, None)
    c.restore()
    tx, ty, ts = c5.tag_local(fw)
    ring_burst(c, fx + tx, fy + ty + dy, t, ENV_RING, 110 * z, 250 * z, ACCENT, 0.5)
    ring_burst(c, fx + tx, fy + ty + dy, t, BAR2_OK, 110 * z, 250 * z, ACCENT, 0.5)
    # ---- clip 5's ✓, "Saqlandi" and your cursor, as they were on its last frame; they leave
    ga = 1 - smooth(seg(t, LEKIN[0], LEKIN[0] + 0.35))
    if ga > 0.002:
        c5.done_disc(c, fx + fw * 0.48, fy - fh * 0.5 + fh * 0.13 + dy, fw * 0.064, 1.0, ga)
        py = fy + fh / 2 + fw * 0.115
        s = "Saqlandi"
        pw = tw(s, "uisb", 92) + 150
        c.save()
        c.translate(fx, py)
        lay = layer(c, ga)
        shadow2(c, -pw / 2, -88, pw, 176, 88, 0.0, 1.0, 0.7)
        c.drawRRect(rrect(-pw / 2, -88, pw, 176, 88), paint(GREEN_BG))
        c.drawRRect(rrect(-pw / 2, -88, pw, 176, 88), stroke(GREEN, 4))
        ctext(c, s, 0, 32, "uisb", 92, GREEN)
        if lay:
            c.restore()
        c.restore()
    if t < CUR_OUT[1]:
        e = ease_in_out(seg(t, CUR_OUT[0], CUR_OUT[1]))
        x = FE[0] + FE_W * 0.24 + 520 * e
        y = FE[1] + FE_W * 0.72 * 0.2 - 16 * HOVER5 + 700 * e - math.sin(math.pi * e) * 60
        c5.your_cursor(c, x, y, 1 - smooth(seg(t, CUR_OUT[0] + 0.25, CUR_OUT[1])), 1.0, 1.0)
    # ---- "Qulay"
    a, dy_, s_ = ent(t, QULAY, 0.6, LEKIN[0])
    soft_pill(c, FE[0], 470 + dy_, "Qulay", 96, GREEN, GREEN_BG, GREEN, "thumbs-up", a, s_)
    # ---- "Koʻp holatda": six apps, an empty Local slot on each, all ✓ anyway
    la = 1 - smooth(seg(t, GRID_OUT, GRID_OUT + 0.4))
    reveal(c, "Koʻp holatda", 1630, 470, "uisb", 96, GREY, seg(t, GRID_LABEL, GRID_LABEL + 0.45), la)
    deck(c, t)
    a, dy_, s_ = ent(t, NOT_T + 0.04, 0.6, GRID_OUT)
    soft_pill(c, FX2, 1720 + dy_, "Unchalik kerak emas", 80, GREY, WHITE, HAIR, None, a, s_)
    # ---- "Foydasi": wrong use stops short, right use fills
    bars(c, t)


def world0(c, t):
    page(c)
    d = drift0(t)
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(d, d)
    c.translate(-W / 2, -H / 2)
    stage0(c, t)
    c.restore()


# ---------------------------------------------------------------- F1: Beginner; the Local picker -> This computer; = Oʻz kompyuterimiz; ✓ Qulay (left)
FC_X, FC_Y, FC_W = 150, 380, 1180
MENU = (64, 486, 780, 296)      # in card coordinates
ROW_H = 132


def f1_cursor(t):
    """your cursor on the card: (x, y, alpha, press) in card coordinates"""
    rx, ry = MENU[0] + 470, MENU[1] + 16 + ROW_H / 2 + 20
    e = ease_out_quart(seg(t, F1_MENU + 0.05, F1_CLICK - 0.06))
    x = lerp(FC_W + 260, rx, e)
    y = lerp(1180, ry, e) - math.sin(math.pi * e) * 80
    a = smooth(seg(t, F1_MENU + 0.05, F1_MENU + 0.25)) * (1 - smooth(seg(t, F1_EQ - 0.2, F1_EQ + 0.15)))
    return x, y, a, bump(t, F1_CLICK - 0.03, 1.0, 0.2)


def f1_card(c, t):
    if not (F1_IN <= t < B1[0] + TIN):
        return
    k = spring(t, F1_IN, 0.6)
    h = lerp(lerp(290, 830, spring(t, F1_PICK - 0.12, 0.55)), 1190, spring(t, F1_EQ - 0.1, 0.55))
    c.save()
    c.translate(FC_X + FC_W / 2, FC_Y + 150 + 60 * (1 - k))
    sc = lerp(0.93, 1.0, k)
    c.scale(sc, sc)
    c.translate(-FC_W / 2, -150)
    lay = layer(c, clamp(k * 2.4))
    shadow2(c, 0, 0, FC_W, h, 56, 0.3)
    c.drawRRect(rrect(0, 0, FC_W, h, 56), paint(CREAM))
    c.drawRRect(rrect(0, 0, FC_W, h, 56), stroke(HAIR, 3))
    c.save()
    c.clipRRect(rrect(0, 0, FC_W, h, 56), True)
    # ---- Beginner
    level_glyph(c, 64, 214, seg(t, F1_IN + 0.04, F1_IN + 0.5), bump(t, F1_LEVEL, 1.0, 0.35))
    reveal(c, "Beginner", 64 + 3 * 54 + 40, 204, "uisb", 112, INK, seg(t, F1_IN + 0.1, F1_IN + 0.55))
    # ---- the Local picker and its menu
    kp = spring(t, F1_PICK, 0.55)
    if kp > 0:
        pw = c5.picker_w()
        c.save()
        c.translate(64 + pw / 2, 370 + 24 * (1 - kp))
        c5.picker(c, clamp(kp * 2.5), 0.0, show_lit(t, F1_MENU, 99))
        c.restore()
    km = spring(t, F1_MENU, 0.45)
    if km > 0:
        mx, my, mw, mh = MENU
        c.save()
        c.translate(mx, my)
        c.scale(1, lerp(0.86, 1, km))
        ma = clamp(km * 2.5)
        lay2 = layer(c, ma)
        shadow2(c, 0, 0, mw, mh, 36, 0.4)
        c.drawRRect(rrect(0, 0, mw, mh, 36), paint(PK_BG))
        c.drawRRect(rrect(0, 0, mw, mh, 36), stroke(PK_EDGE, 3))
        hov = smooth(seg(t, F1_CLICK - 0.3, F1_CLICK - 0.1))
        if hov > 0:
            c.drawRRect(rrect(16, 16, mw - 32, ROW_H, 24), paint((64, 64, 64), hov))
        for j, (lab, glyph) in enumerate((("This computer", "laptop"), ("Cloud", None))):
            ry = 16 + j * ROW_H + ROW_H / 2
            rgb = PK_FG if j == 0 else PK_DIM
            if glyph:
                icon(c, glyph, 76, ry + 2, 66, rgb, sw=1.9)
            else:
                cloud_glyph(c, 76, ry + 4, 72, rgb)
            text(c, lab, 140, ry + 23, "uisb", 64, rgb)
        kc = seg(t, F1_CLICK + 0.04, F1_CLICK + 0.3)
        if kc > 0:
            p = skia.Path()
            ry = 16 + ROW_H / 2
            p.moveTo(mw - 96, ry + 2)
            p.lineTo(mw - 76, ry + 22)
            p.lineTo(mw - 40, ry - 18)
            draw_on(c, p, stroke(ACCENT, 9, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join), ease_out(kc))
        if lay2:
            c.restore()
        c.restore()
    # ---- = Oʻz kompyuterimiz
    ke = spring(t, F1_EQ, 0.45)
    if ke > 0:
        c.save()
        c.translate(64 + 42, 900)
        c.scale(lerp(0.6, 1, ke), lerp(0.6, 1, ke))
        for d in (-22, 22):
            c.drawRRect(rrect(-42, d - 10, 84, 20, 10), paint(ACCENT, clamp(ke * 2.5)))
        c.restore()
    reveal(c, "Oʻz kompyuterimiz", 64 + 130, 930, "uisb", 92, INK, seg(t, F1_OWN, F1_OWN + 0.5))
    c.restore()
    # ---- ✓ Qulay
    a, dy_, s_ = ent(t, F1_OK, 0.55)
    soft_pill(c, 64 + 190, 1070 + dy_ * 0.5, "Qulay", 84, GREEN, GREEN_BG, GREEN, "check", a, s_)
    if lay:
        c.restore()
    x, y, a, pr = f1_cursor(t)
    c5.your_cursor(c, x, y, a, 1 - 0.14 * pr, 1.0)
    if a > 0:
        ring_burst(c, x, y, t, F1_CLICK, 26, 120, ACCENT, 0.4)
    c.restore()


# ---------------------------------------------------------------- B1: step 2 = a folder; the computer writes code; every code into the one folder
ST_Y = 250
C1, C2 = (1380, ST_Y), (2470, ST_Y)
C2_W = 620
SLOT_C, SLOT_W = (1920, 1260), 1300
FR, FR_W = (3110, 1230), 920    # the folder after it glides right
MON = (110, 610, 1300, 830)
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
        w = math.exp(lerp(math.log(110), math.log(SLOT_W), e))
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
    return (lerp(xt, ex, e), lerp(yt, ey, k ** 2.0) - math.sin(math.pi * k) * 150, lerp(1.0, s_in, k ** 1.4),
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
        cc.clipRect(skia.Rect.MakeLTRB(-fw / 2 + fw * 0.03, -fw * 3, fw / 2 - fw * 0.03, fh / 2))   # inside the folder only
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


def code_path(c, t):
    """once the code is in the folder: a dotted orange arrow from the computer to the folder"""
    k = seg(t, INTO[-1] + INTO_DUR - 0.2, INTO[-1] + INTO_DUR + 0.35)
    if k <= 0:
        return
    fx, fy, fw, _ = folder_xf(t)
    x0, x1, y = MON[0] + MON[2] + 70, fx - fw / 2 - 70, 1160
    xe = lerp(x0, x1, ease_in_out(k))
    p = stroke(ACCENT, 10)
    p.setPathEffect(skia.DashPathEffect.Make([4, 30], -t * 70))
    c.drawLine(x0, y, xe, y, p)
    c.drawCircle(x0, y, 16, paint(ACCENT))
    ha = smooth((k - 0.8) / 0.2)
    if ha > 0:
        q = skia.Path()
        q.moveTo(xe - 40, y - 32)
        q.lineTo(xe, y)
        q.lineTo(xe - 40, y + 32)
        c.drawPath(q, stroke(ACCENT, 10, ha, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))


def stage1(c, t):
    code_path(c, t)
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


def world1(c, t):
    page(c)
    d = drift1(t)
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(d, d)
    c.translate(-W / 2, -H / 2)
    stage1(c, t)
    c.restore()


# ---------------------------------------------------------------- frame
def face_overlays(c, t):
    f1_card(c, t)


def footage_window(c, src, s, a, t):
    """his video (with whatever is on it) as a rounded window scaled s about the frame centre"""
    if a <= 0.002:
        return
    w, h = W * s, H * s
    x, y = (W - w) / 2, (H - h) / 2
    r = lerp(0, 90, clamp((1 - s) / 0.5))
    c.save()
    c.saveLayerAlpha(None, int(255 * a))
    shadow2(c, x, y, w, h, r, 1.0)
    c.clipRRect(rrect(x, y, w, h, r), True)
    c.translate(x, y)
    c.scale(s, s)
    c.drawImage(src, 0, 0, SAMPLE, skia.Paint(AntiAlias=True))
    face_overlays(c, t)
    c.restore()
    c.restore()


def scene(c, src, t):
    if t < B0[1]:
        world0(c, t)
        if t >= B0[1] - TOUT:
            k = ease_in_out((t - (B0[1] - TOUT)) / TOUT)
            footage_window(c, src, lerp(0.5, 1.0, k), smooth(k / 0.5), t)
        return
    if t >= B1[0]:
        world1(c, t)
        if t < B1[0] + TIN:
            k = ease_in_out((t - B1[0]) / TIN)
            footage_window(c, src, lerp(1.0, 0.5, k), 1 - smooth((k - 0.35) / 0.65), t)
        return
    c.drawImage(src, 0, 0)
    face_overlays(c, t)


def blur_samples(t):
    return max([n for a, b, n in MOVES if a <= t < b], default=1)


def render_frame(frame, t, out):
    """frame: H x W x 4 uint8 source; out: same-shape array written in place"""
    if t < ACTIVE_FROM:
        out[:] = frame
        return
    src = skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kOpaque_AlphaType)
    surf = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    n = blur_samples(t)
    if n == 1:
        scene(surf.getCanvas(), src, t)
        return
    acc = np.zeros((H, W, 4), np.float32)
    for k in range(n):
        scene(surf.getCanvas(), src, t + (k + 0.5) / n * SHUTTER / FPS)
        acc += out
    out[:] = (acc / n + 0.5).astype(np.uint8)


def decode_cmd(extra_in=(), extra_out=()):
    return [FFMPEG, "-v", "error", *extra_in, "-i", SRC, *extra_out, "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba",
            "-f", "rawvideo", "-pix_fmt", "rgba", "-"]


def grab(t):
    fi = min(int(round(t * FPS)), NFRAMES - 1)
    cmd = decode_cmd(("-ss", f"{fi / FPS:.5f}"), ("-frames:v", "1"))
    raw = subprocess.run(cmd, stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy(), fi


def still(t):
    frame, fi = grab(t)
    out = np.zeros((H, W, 4), np.uint8)
    render_frame(frame, fi / FPS, out)
    return Image.fromarray(out).convert("RGB")


def preview(times, name="sheet"):
    os.makedirs(f"{SP}/prev", exist_ok=True)
    tw_, th_ = 960, 540
    cols = 4
    rows = math.ceil(len(times) / cols)
    sheet_ = Image.new("RGB", (cols * tw_, rows * th_))
    for i, t in enumerate(times):
        im = still(t)
        im.save(f"{SP}/prev/s_{t:.2f}.jpg", quality=90)
        sheet_.paste(im.resize((tw_, th_), Image.LANCZOS), (i % cols * tw_, i // cols * th_))
    sheet_.save(f"{SP}/prev/{name}.jpg", quality=90)


def full(out_path, f0=0, f_end=NFRAMES):
    """frames f0..f_end-1 (so the render can run in chunks joined with the concat demuxer)"""
    dec = subprocess.Popen(decode_cmd(("-ss", f"{f0 / FPS:.5f}") if f0 else (), ("-frames:v", str(f_end - f0))),
                           stdout=subprocess.PIPE, bufsize=W * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-threads", "4",
         "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    out = np.zeros((H, W, 4), np.uint8)
    i = f0
    while i < f_end:
        raw = dec.stdout.read(W * H * 4)
        if len(raw) < W * H * 4:
            break
        frame = np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy()
        render_frame(frame, i / FPS, out)
        enc.stdin.write(out.tobytes())
        if i % 30 == 0:
            print(f"  frame {i}/{f_end}", flush=True)
        i += 1
    enc.stdin.close()
    enc.wait()
    dec.kill()
    print("frames", i - f0, "->", out_path, flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "preview":
        preview([float(x) for x in sys.argv[2:]])
    elif cmd == "sheet":
        preview([float(x) for x in sys.argv[3:]], sys.argv[2])
    elif cmd == "strip":
        t0, t1, n = float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
        preview([round(t0 + (t1 - t0) * i / (n - 1), 3) for i in range(n)], sys.argv[2])
    elif cmd == "still":
        os.makedirs(f"{SP}/prev", exist_ok=True)
        still(float(sys.argv[2])).save(f"{SP}/prev/still_{sys.argv[2]}.jpg", quality=92)
    elif cmd == "full":
        full(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 0, int(sys.argv[4]) if len(sys.argv) > 4 else NFRAMES)
