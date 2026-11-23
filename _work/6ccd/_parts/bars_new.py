PC = (1560, 400, 2120, 1320)    # the "Foydasi" card (x, y, w, h)
BX0, BW = PC[0] + 110, PC[2] - 220 - 150
BAR_Y = [PC[1] + 470, PC[1] + 930]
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
    kp = spring(t, HEAD + 0.12, 0.5)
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
                soft_pill(c, BX0 + 2 * (sw_ + SEG_GAP) + 150, yy + BAR_H / 2, "Kam", 76, GREY, WHITE, HAIR, None,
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


