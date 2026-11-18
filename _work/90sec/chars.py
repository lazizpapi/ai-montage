"""The AI character ("the bubble") and its costumes, drawn with the kit's pen.

The bubble is a speech bubble with a face, two stick arms and two short legs. All sizes are for scale 1
(body 560 px wide); draw_buddy scales around the feet so it can hop.
"""
from kit import *
from kit import _rng

BODY_W, BODY_H = 560, 470


def bubble_body(seed=0):
    """speech-bubble outline, tail at the bottom left; centred on (0, 0)"""
    w, h, r = BODY_W, BODY_H, 190
    x0, y0 = -w / 2, -h / 2
    p = skia.Path()
    p.moveTo(x0 + r, y0)
    p.lineTo(x0 + w - r, y0)
    p.quadTo(x0 + w, y0, x0 + w, y0 + r)
    p.lineTo(x0 + w, y0 + h - r)
    p.quadTo(x0 + w, y0 + h, x0 + w - r, y0 + h)
    p.lineTo(x0 + 205, y0 + h)
    # the tail
    p.quadTo(x0 + 150, y0 + h + 40, x0 + 70, y0 + h + 95)
    p.quadTo(x0 + 105, y0 + h + 30, x0 + 95, y0 + h - 8)
    p.quadTo(x0, y0 + h - 30, x0, y0 + h - r)
    p.lineTo(x0, y0 + r)
    p.quadTo(x0, y0, x0 + r, y0)
    p.close()
    pts = path_points(p, 6.0)[0]
    k = len(pts) // 25
    return pts, np.concatenate([pts, pts[1:k]])


def draw_buddy(c, x, y, s=1.0, t=0.0, k=1.0, look=(0.0, 0.0), mood="happy", costume=None, arms="down",
               blink=False, seed=0, squash=0.0, rot=0.0, hold=None):
    """x, y = between the feet. k draws the outline on (0..1), then the face appears."""
    if k <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s * (1 + squash * 0.18), s * (1 - squash * 0.22))
    c.translate(0, -BODY_H / 2 - 150)       # body centre above the feet
    lw = 13
    fill_pts, line_pts = bubble_body()
    # legs and feet first (behind the body)
    if k > 0.6:
        kk = clamp((k - 0.6) / 0.25)
        for side in (-1, 1):
            hip = (side * 95, BODY_H / 2 - 20)
            foot = (side * 110, BODY_H / 2 + 135)
            draw_ink(c, seg(hip, foot, 10), lw, kk, seed + 3 + side, t=t)
            if kk >= 1:
                fp = ellipse(foot[0] + side * 24, foot[1] + 6, 46, 20, n=40)
                c.drawPath(poly_path(fp), paint(WHITE))
                draw_ink(c, fp, lw * 0.9, 1, seed + 9 + side, t=t)
    # body
    if k >= 0.999:
        c.drawPath(poly_path(fill_pts), paint(WHITE))
    draw_ink(c, line_pts, lw, clamp(k / 0.6), seed + 1, t=t, amp=4)
    if k < 0.75:
        c.restore()
        return
    # arms
    POSES = {  # hand offset from the shoulder, (left, right), x outward
        "down": ((70, 150), (70, 150)),
        "up": ((110, -170), (110, -170)),
        "wave": ((70, 150), (120, -170)),
        "hold": ((70, 150), (150, -60)),
        "hips": ((-10, 120), (-10, 120)),
    }
    for side in (-1, 1):
        sh = (side * (BODY_W / 2 - 8), 40)
        off = POSES.get(arms, POSES["down"])[0 if side == -1 else 1]
        hand = (sh[0] + side * off[0], sh[1] + off[1])
        elbow = ((sh[0] + hand[0]) / 2 + side * 30, (sh[1] + hand[1]) / 2 + 12)
        draw_ink(c, quad(sh, elbow, hand, 16), lw, 1, seed + 20 + side, t=t)
        hp = ellipse(hand[0], hand[1], 30, 30, n=36)
        c.drawPath(poly_path(hp), paint(WHITE))
        draw_ink(c, hp, lw * 0.85, 1, seed + 24 + side, t=t)
        if side == 1 and hold is not None:
            hold(c, hand)
    # face
    lx, ly = look[0] * 26, look[1] * 18
    for side in (-1, 1):
        ex, ey = side * 92 + lx, -30 + ly
        if blink:
            draw_ink(c, seg((ex - 26, ey), (ex + 26, ey), 6), 12, 1, seed + 30 + side, t=t)
        else:
            e = ellipse(ex, ey, 26, 40, n=40)
            c.drawPath(poly_path(e), paint(INK))
            c.drawCircle(ex + 8, ey - 14, 9, paint(WHITE))
    for side in (-1, 1):
        bp = paint(C_R, 0.35)
        bp.setBlendMode(skia.BlendMode.kMultiply)
        c.drawOval(skia.Rect.MakeXYWH(side * 170 - 38 + lx * 0.5, 40 + ly * 0.5, 76, 40), bp)
    mx, my = lx * 0.8, 70 + ly * 0.7
    if mood == "happy":
        draw_ink(c, quad((mx - 60, my - 6), (mx, my + 52), (mx + 60, my - 6), 20), 12, 1, seed + 40, t=t)
    elif mood == "meh":
        draw_ink(c, quad((mx - 48, my + 14), (mx, my + 4), (mx + 48, my + 16), 16), 12, 1, seed + 41, t=t)
    elif mood == "o":
        e = ellipse(mx, my + 14, 22, 28, n=30)
        c.drawPath(poly_path(e), paint(INK))
    elif mood == "big":
        mp = chain(quad((mx - 75, my - 10), (mx, my + 90), (mx + 75, my - 10), 24), seg((mx + 75, my - 10), (mx - 75, my - 10), 6))
        c.drawPath(poly_path(mp), paint(INK))
        c.drawPath(poly_path(ellipse(mx, my + 38, 30, 14, n=20)), paint(C_R))
    if costume:
        COSTUMES[costume](c, t, seed)
    c.restore()


# ---------------------------------------------------------------- costumes (drawn in body coordinates)
def cos_doctor(c, t, seed):
    # head mirror on a band
    draw_ink(c, quad((-BODY_W / 2 + 30, -130), (0, -175), (BODY_W / 2 - 30, -130), 24), 12, 1, seed + 50, t=t)
    m = ellipse(-40, -215, 78, 78, n=50)
    c.drawPath(poly_path(m), paint((222, 226, 228)))
    draw_ink(c, m, 12, 1, seed + 51, t=t)
    m2 = ellipse(-40, -215, 34, 34, n=30)
    c.drawPath(poly_path(m2), paint(INK))
    # stethoscope dangling from the right hand: tube loop, chest piece
    hx, hy = BODY_W / 2 - 8 + 150, 40 - 60
    draw_ink(c, bez((hx, hy), (hx + 90, hy + 60), (hx + 70, hy + 210), (hx + 10, hy + 250), 30), 10, 1, seed + 52, t=t)
    draw_ink(c, bez((hx, hy), (hx - 40, hy - 70), (hx + 60, hy - 120), (hx + 70, hy - 40), 24), 10, 1, seed + 53, t=t)
    d = ellipse(hx + 10, hy + 280, 36, 32, n=30)
    c.drawPath(poly_path(d), paint((205, 208, 210)))
    draw_ink(c, d, 10, 1, seed + 54, t=t)
    # a small red cross on the chest
    cp = paint(RED)
    c.drawRect(skia.Rect.MakeXYWH(150, 120, 60, 18), cp)
    c.drawRect(skia.Rect.MakeXYWH(171, 99, 18, 60), cp)


def cos_teacher(c, t, seed):
    for side in (-1, 1):
        g = ellipse(side * 92, -30, 62, 62, n=50)
        p = paint((255, 255, 255), 0.25)
        c.drawPath(poly_path(g), p)
        draw_ink(c, g, 11, 1, seed + 60 + side, t=t)
    draw_ink(c, quad((-30, -36), (0, -52), (30, -36), 10), 10, 1, seed + 63, t=t)
    # a book in the left hand, a pointer stick in the right
    bk = rrect_pts(-BODY_W / 2 - 90, 60, 120, 160, 10)
    marker_fill(c, bk[:-4], C_F, off=(6, 6), seed=seed + 64, t=t)
    draw_ink(c, bk, 10, 1, seed + 65, t=t)
    hx, hy = BODY_W / 2 - 8 + 150, 40 - 60
    draw_ink(c, seg((hx - 20, hy + 30), (hx + 170, hy - 260), 10), 13, 1, seed + 66, t=t, rgb=(120, 84, 52), taper=False)
    draw_ink(c, seg((hx + 150, hy - 228), (hx + 172, hy - 262), 4), 15, 1, seed + 67, t=t, taper=False)


def cos_smm(c, t, seed):
    # a phone in the right hand with a heart popping out of it
    px, py = BODY_W / 2 + 150, -120
    ph = rrect_pts(px - 70, py - 130, 140, 250, 26)
    c.drawPath(poly_path(ph[:-6]), paint((60, 62, 66)))
    draw_ink(c, ph, 11, 1, seed + 70, t=t)
    hp = heart_pts(px + 70, py - 250, 80)
    marker_fill(c, hp, C_R, off=(5, 5), seed=seed + 71, t=t)
    draw_ink(c, hp, 10, 1, seed + 72, t=t)
    # a beret
    b = ellipse(-30, -BODY_H / 2 - 20, 170, 60, n=60, rot=-8)
    marker_fill(c, b, INK, off=(0, 0), a=0.9, seed=seed + 73, t=t)
    draw_ink(c, b, 11, 1, seed + 74, t=t)
    draw_ink(c, seg((-40, -BODY_H / 2 - 78), (-30, -BODY_H / 2 - 110), 6), 12, 1, seed + 75, t=t)


def cos_friend(c, t, seed):
    # a backwards cap
    cap = chain(bez((-210, -BODY_H / 2 + 40), (-200, -BODY_H / 2 - 150), (200, -BODY_H / 2 - 150), (210, -BODY_H / 2 + 40), 40),
                seg((210, -BODY_H / 2 + 40), (-210, -BODY_H / 2 + 40), 8))
    marker_fill(c, cap, C_I, off=(8, 6), seed=seed + 80, t=t)
    draw_ink(c, cap, 12, 1, seed + 81, t=t)
    brim = chain(quad((150, -BODY_H / 2 + 30), (300, -BODY_H / 2 + 10), (330, -BODY_H / 2 + 55), 16),
                 quad((330, -BODY_H / 2 + 55), (250, -BODY_H / 2 + 75), (170, -BODY_H / 2 + 60), 12))
    marker_fill(c, brim, C_I, off=(6, 5), seed=seed + 82, t=t)
    draw_ink(c, brim, 11, 1, seed + 83, t=t)


def heart_pts(cx, cy, s):
    a = np.linspace(0, 2 * math.pi, 80)
    x = 16 * np.sin(a) ** 3
    y = -(13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a))
    return np.stack([cx + x * s / 34, cy + y * s / 34], 1)


COSTUMES = {"doctor": cos_doctor, "teacher": cos_teacher, "smm": cos_smm, "friend": cos_friend}


def poof(c, x, y, r, k, seed=0, t=0.0):
    """a cartoon puff that hides a costume change: round puffs swell, then thin out"""
    if k <= 0 or k >= 1:
        return
    rr = _rng(seed)
    grow = ease_out(k / 0.5)
    fade = 1 - clamp((k - 0.55) / 0.45)
    for i in range(7):
        ang = i / 7 * 2 * math.pi + rr.uniform(-0.3, 0.3)
        d = r * 0.55 * grow
        px, py = x + d * math.cos(ang), y + d * math.sin(ang) * 0.8
        pr = r * rr.uniform(0.35, 0.5) * (0.6 + 0.4 * grow)
        e = ellipse(px, py, pr, pr * 0.9, n=40)
        c.drawPath(poly_path(e), paint(WHITE, fade))
        draw_ink(c, e, 11, 1, seed + i, t=t, a=fade)
    for i in range(6):
        ang = i / 6 * 2 * math.pi + 0.4
        r0, r1 = r * (0.95 + 0.5 * grow), r * (1.2 + 0.6 * grow)
        draw_ink(c, seg((x + r0 * math.cos(ang), y + r0 * math.sin(ang)), (x + r1 * math.cos(ang), y + r1 * math.sin(ang)), 6),
                 10, 1, seed + 20 + i, t=t, a=fade)
