"""1.3 (sourses/claude-course/1.3.mp4, 8.71 s, 3840x2160 29.97 fps): the Claude course, the outro of lesson 1 (Computer Use).

The clusag look on the clusag kit (../clusag_kit/kit.py); the frame code and the small pieces are 1.1cc's (_work/1.1cc/render.py).
No jump cut in the take, so after "Xoʻp" one page runs to the end (held):

  B1  0.30-end   "Bugungi dars": the "Enable computer use" row (the user's screenshot, rebuilt) between Claude and the computer;
                 the black cursor turns it on, the line goes orange, Claude's cursor rides it onto the screen, "Oʻrganib chiqdik" ✓
                 -> (no push: one continuous page) "Keyingi dars": Claude glides to the centre, six slots round it, Notion /
                 Instagram / Google / YouTube drop in (two stay "?"), straight lines, orange with running dots, "Koʻrsatib beraman"

usage: render.py preview t1 t2 ...  |  render.py sheet NAME t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4 [f0 f1]
"""
import math
import os
import subprocess
import sys

SP = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(SP), "clusag_kit"))
import kit                      # noqa: E402
from kit import *               # noqa: E402,F401,F403

SP = os.path.dirname(os.path.abspath(__file__))     # `import *` brought the kit's own SP
kit.use(SP)
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sourses/claude-course/1.3.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 261
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
TIN, TOUT = 0.78, 0.55
B1 = (0.30, 999.0)              # held to the end (no jump cut in the take)

# "Xoʻp, bugungi darsimizda biz qanaqa qilib mana shu kompyuterimizni Claude'ga ulashni oʻrganib chiqdik."
A_HEAD = 0.42                   # "darsimizda"        "Bugungi dars"
A_ROW = 1.12                    # "qanaqa qilib"      the "Enable computer use" row, off
A_CUR = 1.64                    # "mana shu"          the black cursor glides in
A_PC = 2.02                     # "kompyuterimizni"   the monitor
A_CL = 2.76                     # "Claude'ga"         Claude's tile; dashed lines Claude -> row -> monitor
A_ON = 3.10                     # "ulashni"           click: the switch on, the line orange, Claude's cursor rides it in
A_LEARN = 3.38                  # "oʻrganib"          the "Oʻrganib chiqdik" chip
A_OK = 3.68                     # "chiqdik"           its ✓
# "Keyingi darsimizda esa biz aynan ilovalarni toʻgʻridan-toʻgʻri Claude'ga ulashni koʻrsatib beraman."
B_HEAD = 3.98                   # "Keyingi"           "Bugungi dars" lifts away, "Keyingi dars" rises in
B_GO = 4.28                     # "darsimizda"        the computer side leaves, Claude glides to the centre
B_GO_DUR = 0.72
B_SLOTS = 4.84                  # "esa biz"           six dashed slots, a wave
B_APPS = [6.00, 6.09, 6.18, 6.27]   # "ilovalarni"    Notion, Instagram, Google, YouTube drop in
B_LINES = 6.60                  # "toʻgʻridan-toʻgʻri" straight lines to Claude
B_CL = 7.17                     # "Claude'ga"         Claude bumps
B_LINK = 7.48                   # "ulashni"           the lines turn orange, dots run into Claude
B_SHOW = 7.86                   # "koʻrsatib beraman" ▶ "Koʻrsatib beraman"

STEPS_AT = []                   # (1.1cc's steps_chip is not used here)

MOVES = [(B1[0], B1[0] + TIN, 8), (B_GO, B_GO + B_GO_DUR, 6), (A_ON, A_ON + 0.6, 4), (A_CUR, A_ON, 4)]
ACTIVE_FROM = B1[0]

SFX = [  # (time, kind, peak dB, pan)
    (B1[0] + 0.02, "swish", -30, 0.0), (A_ROW, "pop", -30, -0.2), (A_PC, "pop", -31, 0.5), (A_CL, "pop", -30, -0.6),
    (A_ON, "click", -26, -0.15), (A_ON + 0.45, "tick", -33, 0.5), (A_OK, "ding", -29, 0.0),
    (B_GO, "swish", -32, 0.0), (B_APPS[0], "pop", -31, -0.5), (B_APPS[3], "pop", -31, 0.5),
    (B_LINK, "clunk", -30, 0.0), (B_SHOW, "pop", -30, 0.0)]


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


def steps_chip(c, cx, cy, n, t, strike=0.0, a=1.0):
    """'Siz: N qadam' with the user icon; the number bumps when it changes"""
    s = f"Siz: {n} qadam"
    sc = 1 + max([bump(t, tt, 0.08, 0.3) for tt in STEPS_AT] + [0])
    c.save()
    c.translate(cx, cy)
    c.scale(sc, sc)
    dim = 0.45 * smooth((strike - 0.6) / 0.4) if strike > 0 else 0.0
    if dim > 0:
        c.saveLayerAlpha(None, int(255 * (1 - dim)))
    w = chip(c, 0, 0, s, 72, INK, WHITE, "user", a=a)
    if dim > 0:
        c.restore()
    if strike > 0:
        k = clamp(strike / 0.5)
        c.drawLine(-w / 2 - 20, 10, -w / 2 - 20 + (w + 40) * ease_out(k), -10, stroke(RED, 14, a))
    c.restore()


def steps_now(t):
    return sum(1 for tt in STEPS_AT if t >= tt)


# ---------------------------------------------------------------- drawn things: a computer, a generic app, Premiere, Meta, an error
BEZEL = (38, 38, 40)
STAND = (206, 201, 191)
DESK = (236, 233, 224)          # the desktop on the screen
DARK_SCR = (58, 58, 60)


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


def screen_frame(c, m, k, a=1.0):
    """the orange frame round the whole monitor while Claude is at the controls"""
    if k <= 0:
        return
    x, y, w, h = m
    p = skia.Path()
    p.addRRect(rrect(x - 26, y - 26, w + 52, h + 52, 70))
    draw_on(c, p, stroke(ACCENT, 16, a), ease_in_out(k))


def win_shadow(c, w, h, r=26):
    soft_shadow(c, 0, 0, w, h, r, a=0.22, sigma=34, dy=14)

# ---------------------------------------------------------------- the page: "Bugungi dars" -> "Keyingi dars" (one continuous page)
D_BG, D_TXT, D_SUB, D_OFF, D_BLUE, D_SKEL = (31, 31, 31), (238, 238, 236), (165, 164, 160), (84, 84, 84), (44, 122, 226), (58, 58, 58)

HEAD_XY = (1920, 330)
CL_A = (520, 960, 400)          # Claude's tile in "Bugungi dars": x, y, size
CL_B = (1920, 1060, 520)        # ... and in the middle of the hub
ROW = (960, 810, 1060, 300)     # the "Enable computer use" row (the user's dark settings UI)
ROW_TOG = (ROW[2] - 60 - 105 * 1.75, 98, 105)      # local: the switch's left, top, height
PC = (2220, 560, 1300, 800)     # the monitor
L1 = ((CL_A[0] + CL_A[2] / 2, 960), (ROW[0], 960))           # Claude -> the row
L2 = ((ROW[0] + ROW[2], 960), (PC[0], 960))                  # the row -> the computer
SCR_FOLDER = (2400, 730)
DOCK_X = [2700, 2870, 3040]
DOCK_Y = 1215
DOCK_APPS = ["meta", "youtube", "premiere"]

SLOT = 300
SLOTS = [(760, 620), (3080, 620), (760, 1060), (3080, 1060), (760, 1500), (3080, 1500)]
APPS = ["app_notion", "app_instagram", "app_google", "app_youtube", None, None]     # None: a dashed "?" (no logo yet)
SHOW_XY = (1920, 1880)


def heading(label):
    def fn(cc):
        w = tw(label, "serif", 150)
        iw = 130
        x0 = -(iw + 44 + w) / 2
        icon(cc, "book-open", x0 + iw / 2, -8, iw, ACCENT, sw=2.0)
        text(cc, label, x0 + iw + 44, 52, "serif", 150, INK)
    return fn


def gone(t, t0, dur=0.45):
    return 1 - smooth((t - t0) / dur)


def row_card(c, t):
    w, h = ROW[2], ROW[3]
    win_shadow(c, w, h, 40)
    c.drawRRect(rrect(0, 0, w, h, 40), paint(D_BG))
    text(c, "Computer use", 64, 104, "uisb", 52, D_SUB)
    text(c, "Enable computer use", 64, 188, "uisb", 64, D_TXT)
    c.drawRRect(rrect(64, 222, 470, 26, 13), paint(D_SKEL))
    tx, ty, th = ROW_TOG
    toggle(c, tx, ty, th, smooth((t - A_ON) / 0.25), on_rgb=D_BLUE, off_rgb=D_OFF)


def cable(c, p0, p1, t, a):
    """dashed grey once both ends are there; orange drawn on from p0 after the click; dots running p0 -> p1"""
    (x0, y0), (x1, y1) = p0, p1
    k_on = clamp((t - A_ON - (0.0 if p0 == L1[0] else 0.18)) / 0.22)
    if k_on < 1:
        p = stroke(MUTED, 10, a)
        p.setPathEffect(skia.DashPathEffect.Make([26, 20], 0))
        c.drawLine(x0, y0, x1, y1, p)
    if k_on > 0:
        c.drawLine(x0, y0, lerp(x0, x1, ease_out(k_on)), lerp(y0, y1, ease_out(k_on)), stroke(ACCENT, 14, a))
    for x, y, on in ((x0, y0, k_on > 0), (x1, y1, k_on >= 1)):
        c.drawCircle(x, y, 17, paint(ACCENT if on else MUTED, a))
    if k_on >= 1:
        for j in range(3):
            ph = ((t - A_ON) / 0.7 + j / 3) % 1.0
            c.drawCircle(lerp(x0, x1, ph), lerp(y0, y1, ph), 9, paint(WHITE, a * math.sin(math.pi * ph)))


def screen_content(c, t):
    sx, sy, sw, sh = screen_rect(PC)
    c.save()
    c.clipRRect(rrect(sx, sy, sw, sh, 18), True)
    folder(c, SCR_FOLDER[0], SCR_FOLDER[1], 150)
    file_icon(c, SCR_FOLDER[0], SCR_FOLDER[1] + 230, 150, "PDF")
    c.drawRRect(rrect(DOCK_X[0] - 130, DOCK_Y - 82, DOCK_X[-1] - DOCK_X[0] + 260, 164, 46), paint(WHITE, 0.92))
    c.drawRRect(rrect(DOCK_X[0] - 130, DOCK_Y - 82, DOCK_X[-1] - DOCK_X[0] + 260, 164, 46), stroke(HAIR, 3))
    for dx, name in zip(DOCK_X, DOCK_APPS):
        draw_sprite(c, name, dx, DOCK_Y, 110)
    c.restore()


def claude_tile(c, t):
    a, rise, s0 = enter(t, A_CL, 0.6)
    if a <= 0.002:
        return
    g = ease_in_out(clamp((t - B_GO) / B_GO_DUR))
    x = lerp(CL_A[0], CL_B[0], g)
    y = lerp(CL_A[1], CL_B[1], g) - math.sin(math.pi * g) * 90 + rise
    size = lerp(CL_A[2], CL_B[2], g) * s0 * (1 + bump(t, B_CL, 0.06, 0.32))
    draw_sprite(c, "claude", x, y, size, a)
    la = a * gone(t, B_GO, 0.35)
    if la > 0.002:
        ctext(c, "Claude", x, y + size / 2 + 150, "serif", 110, INK, la)
    ring_burst(c, CL_B[0], CL_B[1], t, B_CL, 270, 400, ACCENT, 0.45)


def hub_line(i):
    (sx_, sy_), (cx, cy) = SLOTS[i], CL_B[:2]
    dx, dy = sx_ - cx, sy_ - cy
    d = math.hypot(dx, dy)
    ux, uy = dx / d, dy / d
    return (sx_ - ux * (SLOT / 2 + 40), sy_ - uy * (SLOT / 2 + 40)), (cx + ux * 310, cy + uy * 310)


def hub_lines(c, t):
    for i, app in enumerate(APPS):
        k = clamp((t - B_LINES - i * 0.05) / 0.35)
        if k <= 0:
            continue
        (x0, y0), (x1, y1) = hub_line(i)
        xe, ye = lerp(x0, x1, ease_out(k)), lerp(y0, y1, ease_out(k))
        if app is None:
            p = stroke(MUTED, 8)
            p.setPathEffect(skia.DashPathEffect.Make([24, 20], 0))
            c.drawLine(x0, y0, xe, ye, p)
            continue
        lk = smooth((t - B_LINK - i * 0.06) / 0.25)
        rgb = mix(MUTED, ACCENT, lk)
        c.drawLine(x0, y0, xe, ye, stroke(rgb, lerp(10, 14, lk)))
        c.drawCircle(x0, y0, 15, paint(rgb))
        if k >= 1:
            c.drawCircle(x1, y1, 15, paint(rgb))
        if lk > 0:
            for j in range(3):
                ph = ((t - B_LINK - i * 0.06) / 0.8 + j / 3) % 1.0
                c.drawCircle(lerp(x0, x1, ph), lerp(y0, y1, ph), 10, paint(WHITE, lk * math.sin(math.pi * ph)))


def hub_slot(c, t, i):
    x, y = SLOTS[i]
    a, rise, s = enter(t, B_SLOTS + i * 0.06, 0.5)
    if a <= 0.002:
        return
    app = APPS[i]
    da = a if app is None else a * (1 - smooth((t - B_APPS[i] - 0.1) / 0.25))
    if da > 0.002:
        dashed_rrect(c, x - SLOT / 2, y - SLOT / 2 + rise, SLOT, SLOT, 70, MUTED, 6, da)
        if app is None:
            ctext(c, "?", x, y + rise + 50, "serif", 150, MUTED, da)
    if app is not None:
        put(c, t, B_APPS[i], x, y, sprite_at(app, SLOT), 0.5)


def show_pill(cc):
    size = 76
    w = tw("Koʻrsatib beraman", "uisb", size) + 140 + 120
    h = 150
    soft_shadow(cc, -w / 2, -h / 2, w, h, h / 2, a=0.14, sigma=24, dy=10)
    cc.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), paint(WHITE))
    cc.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), stroke(HAIR, 3))
    px = -w / 2 + 34 + 46
    cc.drawCircle(px, 0, 46, paint(ACCENT))
    p = skia.Path()
    p.moveTo(px - 13, -21)
    p.lineTo(px + 22, 0)
    p.lineTo(px - 13, 21)
    p.close()
    cc.drawPath(p, paint(WHITE))
    text(cc, "Koʻrsatib beraman", px + 46 + 34, size * 0.36, "uisb", size, INK)


def s_main(c, t):
    page(c)
    put(c, t, A_HEAD, *HEAD_XY, heading("Bugungi dars"), 0.6, out=B_HEAD - 0.06, outdur=0.4)
    put(c, t, B_HEAD + 0.06, *HEAD_XY, heading("Keyingi dars"), 0.6)

    # "Bugungi dars": Claude -> the switch -> the computer
    if t < B_GO + 0.5:
        la = clamp((t - A_CL - 0.1) / 0.25) * gone(t, B_GO)
        if la > 0.002:
            cable(c, *L1, t, la)
            cable(c, *L2, t, la)
        put_abs(c, t, A_ROW, ROW[0] + ROW[2] / 2, ROW[1] + ROW[3] / 2, lambda cc: at(cc, ROW[0], ROW[1], 1.0, lambda c2: row_card(c2, t)),
                0.6, out=B_GO)

        def mon(cc):
            monitor(cc, PC)
            screen_content(cc, t)
            screen_frame(cc, PC, clamp((t - A_ON - 0.3) / 0.5))
        put_abs(c, t, A_PC, PC[0] + PC[2] / 2, PC[1] + PC[3] / 2, mon, 0.6, out=B_GO)
        put(c, t, A_LEARN, 1920, 1800, lambda cc: check_chip(cc, 0, 0, "Oʻrganib chiqdik", "check", clamp((t - A_OK) / 0.3), 80),
            0.5, out=B_GO)
        tx, ty, th = ROW_TOG
        ring_burst(c, ROW[0] + tx + th * 0.875, ROW[1] + ty + th / 2, t, A_ON, 60, 170, D_BLUE, 0.4)

    # "Keyingi dars": the apps round Claude
    if t >= B_LINES:
        hub_lines(c, t)
    for i in range(len(SLOTS)):
        hub_slot(c, t, i)
    claude_tile(c, t)
    put(c, t, B_SHOW, *SHOW_XY, show_pill, 0.5)

    # the cursors: yours turns the switch on; Claude's rides the line onto the screen
    if A_CUR <= t < B_GO + 0.5:
        tx, ty, th = ROW_TOG
        sx_, sy_ = ROW[0] + tx + th * 1.75 * 0.32, ROW[1] + ty + th * 0.62
        x, y = glide(t, [(A_CUR, 1760, 1760), (A_ON - 0.1, sx_, sy_), (A_ON + 0.08, sx_, sy_), (A_ON + 0.7, sx_ + 120, sy_ + 300)])
        draw_cursor(c, x, y, 7.2, smooth((t - A_CUR) / 0.2) * gone(t, A_ON + 0.5, 0.5), press_at(t, [A_ON]))
    if A_ON <= t < B_GO + 0.5:
        x, y = glide(t, [(A_ON + 0.02, L1[0][0] - 40, 930), (A_ON + 0.6, PC[0] + 300, 930), (A_ON + 1.0, SCR_FOLDER[0] + 50, SCR_FOLDER[1] + 40)],
                     arc=0.04)
        cl_cursor(c, x, y, smooth((t - A_ON) / 0.15) * gone(t, B_GO, 0.4), 1.0, True, s=7.4)



# ---------------------------------------------------------------- frame
STRETCHES = [(B1, [(B1[0], s_main)])]


def face_overlays(c, t):
    pass                        # no card on his face: the only face moment is "Xoʻp" (0-0.30)


def footage_window(c, src, s, a, t):
    """his video (with whatever is on it) as a rounded window scaled s about the frame centre"""
    if a <= 0.002:
        return
    w, h = W * s, H * s
    x, y = (W - w) / 2, (H - h) / 2
    r = lerp(0, 90, clamp((1 - s) / 0.5))
    c.save()
    c.saveLayerAlpha(None, int(255 * a))
    soft_shadow(c, x, y, w, h, r, a=0.3, sigma=60, dy=30)
    c.clipRRect(rrect(x, y, w, h, r), True)
    c.translate(x, y)
    c.scale(s, s)
    c.drawImage(src, 0, 0, SAMPLE, skia.Paint(AntiAlias=True))
    face_overlays(c, t)
    c.restore()
    c.restore()


def scene(c, src, t):
    for (a, b), scenes in STRETCHES:
        if a <= t < b:
            page(c)                     # under push_scenes: the strip between sliding scenes is never stale
            push_scenes(c, t, scenes)
            if t < a + TIN:
                k = ease_in_out((t - a) / TIN)
                footage_window(c, src, lerp(1.0, 0.5, k), 1 - smooth((k - 0.35) / 0.65), t)
            elif t >= b - TOUT:
                k = ease_in_out((t - (b - TOUT)) / TOUT)
                footage_window(c, src, lerp(0.5, 1.0, k), smooth(k / 0.5), t)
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
    fi = int(round(t * FPS))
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
    sheet = Image.new("RGB", (cols * tw_, rows * th_))
    for i, t in enumerate(times):
        im = still(t)
        im.save(f"{SP}/prev/s_{t:.2f}.jpg", quality=90)
        sheet.paste(im.resize((tw_, th_), Image.LANCZOS), (i % cols * tw_, i // cols * th_))
    sheet.save(f"{SP}/prev/{name}.jpg", quality=90)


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
    print("frames", i - f0, "->", out_path, flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "preview":
        preview([float(x) for x in sys.argv[2:]])
    elif cmd == "sheet":
        preview([float(x) for x in sys.argv[3:]], sys.argv[2])
    elif cmd == "still":
        os.makedirs(f"{SP}/prev", exist_ok=True)
        still(float(sys.argv[2])).save(f"{SP}/prev/still_{sys.argv[2]}.jpg", quality=92)
    elif cmd == "full":
        full(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 0, int(sys.argv[4]) if len(sys.argv) > 4 else NFRAMES)
