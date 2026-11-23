"""2.1 (sourses/claude-course/2.1.mp4, 27.83 s, 3840x2160 29.97 fps): the Claude course, lesson 2 opens: connecting apps to Claude.

The clusag look on the clusag kit (../clusag_kit/kit.py); the pieces of _work/1.1cc/render.py copied (Claude's tagged cursor, the
monitor, the Fayllar window, the dock, Premiere's editor, the frame code). One take, no jump cuts: the face returns in the 8.25-8.70
pause.

  F0  0.00-1.80    right: "Oʻtgan dars · Computer Use" ✓
  B1  1.80-8.66    recap: 1.1's opening page retimed (Claude's cursor: folder -> dock -> Premiere -> three buttons; Fayllar /
                   Ilovalar / Tugmalar tick)
  F1  8.66-10.93   right: the card again, + "Bugungi dars" with a dashed "?"
  B2  10.15-end    the hub: six dashed slots, straight lines, Claude in the middle, the lines go orange on "ulashni", the "?"
                   becomes "Ilovalarni ulash"; the roll call fills the slots (Notion, Drive, Google + three of its apps, Excel,
                   Instagram, YouTube), "N ta ilova" 1 -> 6, ✓ wave -> push: the apps panel -> Claude -> the "Analitika" card
                   (bars, the tallest found, three "Tahlil" rows ✓), held to the end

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
SRC = f"{ROOT}/sourses/claude-course/2.1.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 834
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
TIN, TOUT = 0.78, 0.55
B1 = (1.80, 8.66)               # the window-out ends in the 8.25-8.70 pause, before "Lekin"
B2 = (10.15, 999.0)             # held to the end

# "Biz oʻtgan darsimizda oʻrganib oldik, shto …"
F0_IN = 0.18                    # "oʻtgan"
F0_NAME = 0.46                  # "darsimizda"
F0_OK = 1.30                    # "oldik"
# "… bizning Claude'imiz kompyuterimizni toʻliq boshqarib, fayllarni ochishi, hattoki app'larni, oʻzi knopkalarini bosishi ham
#  mumkinligini."
P1_CL = 2.32                    # "Claude'imiz"
P1_PC = 2.88                    # "kompyuterimizni"
P1_GO = 3.64                    # "toʻliq"        Claude's cursor leaves the tile
P1_FRAME = 3.94                 # "boshqarib"     the orange frame + "Claude boshqaryapti"
P1_FILES = 4.46                 # "fayllarni"     double-click on the folder
P1_OPENF = 4.92                 # "ochishi"       the Fayllar window opens
P1_FILES_OK = 5.24
P1_APPS = 5.36                  # "hattoki"       the dock, one tile at a time
P1_HOVER = [5.62, 5.82, 6.02]
P1_OPEN = 6.10                  # "app'larni"     Premiere opens
P1_BTNS = 6.84                  # "knopkalarini"
P1_CLICKS = [6.94, 7.20, 7.46]  # "knopkalarini bosishi"
P1_OK = 7.74                    # "mumkinligini"
# "Lekin bugungi darsimizda man sizga …"
F1_IN = 8.80                    # "bugungi"
F1_ROW = 9.22                   # "darsimizda"
F1_Q = 9.84                     # "man sizga"
# "… har bitta ilovani toʻgʻridan-toʻgʻri man shu Claude'ga ulashni koʻrsatib beraman."
P2_PILL = 10.40
P2_SLOTS = 10.64                # "har bitta ilovani"   six dashed slots, a wave
P2_LINES = 11.66                # "toʻgʻridan-toʻgʻri"  straight dashed lines to an empty ring
P2_CL = 13.52                   # "Claude'ga"
P2_CONNECT = 14.04              # "ulashni"             the lines fill orange; "?" -> "Ilovalarni ulash"
# "Va misol uchun ilovalardan Notion'ni ulashimiz mumkin, Google Drive, Google'ning har qanaqasini, Excel'ini ulashimiz mumkin,
#  Instagram, YouTube,"
LOGO_T = [16.57, 17.80, 18.92, 20.19, 21.41, 21.91]   # Notion, Drive, Google, Excel, Instagram, YouTube (on their names)
P2_FAN = 19.48                  # "har qanaqasini"      Gmail · Calendar · Sheets behind the G
# "ularni sizning Claude'ingizga ulab, oʻshatdan analitikalarni topib, uni analiz qilishlarni ham sizga koʻrsatib beraman."
P2_CHECK = 23.08                # "Claude'ingizga"      the ✓ wave
P2_DONE = 23.53                 # "ulab"                the counter turns green
P3_PUSH = 23.86                 # (before "oʻshatdan")
P3_DATA = 24.46                 # "oʻshatdan"           a chart chip leaves each app for Claude
P3_CARD = 24.70                 # "analitikalarni"
P3_BARS = 24.95
P3_FIND = 25.36                 # "topib"
P3_ANAL = 25.90                 # "analiz"
P3_ROWS = [26.00, 26.18, 26.36]
P3_OK = [26.34, 26.52, 26.70]   # "qilishlarni"

MOVES = [(B1[0], B1[0] + TIN, 8), (B1[1] - TOUT, B1[1], 8), (B2[0], B2[0] + TIN, 8), (P3_PUSH, P3_PUSH + 0.6, 8),
         (P1_GO, P1_GO + 0.75, 4), (P1_FILES_OK - 0.1, P1_OPEN, 4), (P1_OPEN, P1_CLICKS[-1], 4), (P2_FAN, P2_FAN + 0.5, 4),
         (P3_DATA, P3_DATA + 0.8, 4)]
ACTIVE_FROM = F0_IN

SFX = [  # (time, kind, peak dB, pan)   ~1.2 per second
    (F0_IN + 0.05, "pop", -31, 0.5), (F0_OK, "ding", -30, 0.5),
    (B1[0] + 0.05, "swish", -30, 0.0), (P1_CL, "pop", -30, -0.6), (P1_PC, "pop", -31, 0.3),
    (P1_FRAME + 0.2, "pop", -32, 0.3), (P1_FILES, "click", -27, -0.2), (P1_FILES + 0.14, "click", -28, -0.2),
    (P1_OPEN, "click", -27, 0.3)] + [
    (tc, "click", -27, 0.35) for tc in P1_CLICKS] + [
    (P1_OK, "ding", -29, 0.3), (B1[1] - TOUT, "swish", -31, 0.0),
    (F1_IN, "swish", -32, 0.5), (F1_ROW, "pop", -31, 0.5), (F1_Q, "pop", -30, 0.5),
    (B2[0] + 0.05, "swish", -30, 0.0), (P2_SLOTS + 0.1, "tick", -34, 0.0),
    (P2_CL, "thump", -29, 0.0), (P2_CONNECT, "click", -27, 0.0)] + [
    (tl, "pop", -30, -0.5 if i < 3 else 0.5) for i, tl in enumerate(LOGO_T)] + [
    (P2_DONE, "ding", -29, 0.0),
    (P3_PUSH, "swish", -31, 0.0), (P3_CARD, "pop", -30, 0.4), (P3_FIND, "pop", -31, 0.4),
    (P3_ROWS[1], "tick", -34, 0.4), (P3_OK[2], "ding", -30, 0.4)]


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


# ---------------------------------------------------------------- drawn things (1.1cc): a computer, Premiere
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

PR_BG, PR_BAR, PR_PANEL, PR_DEEP = (30, 30, 33), (20, 20, 22), (42, 42, 46), (16, 16, 18)
PR_VID, PR_AUD, PR_HEAD = (128, 150, 222), (86, 168, 122), (72, 140, 255)


def pr_buttons(w, h):
    """the three toolbar buttons of the Premiere window (local centres)"""
    tb = h * 0.11
    bs = tb * 0.72
    return [(w - 60 - bs / 2 - i * (bs + 26), tb / 2) for i in (2, 1, 0)], bs


def pr_editor(c, w, h, ph=0.12, pressed=(), t=0.0):
    """Premiere's own dark editor (local coords): title bar with the Pr mark, source + program monitors, a timeline of clips"""
    win_shadow(c, w, h)
    c.drawRRect(rrect(0, 0, w, h, 26), paint(PR_BG))
    c.save()
    c.clipRRect(rrect(0, 0, w, h, 26), True)
    tb = h * 0.11
    c.drawRect(skia.Rect.MakeXYWH(0, 0, w, tb), paint(PR_BAR))
    draw_sprite(c, "premiere", 30 + tb * 0.36, tb / 2, tb * 0.66, shadow=False)
    text(c, "Premiere Pro", 50 + tb * 0.72, tb / 2 + tb * 0.18, "uisb", tb * 0.5, (214, 214, 220))
    (b_xy, bs) = pr_buttons(w, h)
    for (bx, by_), ic, tp in zip(b_xy, ("scissors", "pencil", "send"), list(pressed) + [None] * 3):
        lit = smooth((t - tp) / 0.15) if tp is not None else 0.0
        c.drawRRect(rrect(bx - bs / 2, by_ - bs / 2, bs, bs, bs * 0.24), paint(mix((52, 52, 58), ACCENT, lit)))
        icon(c, ic, bx, by_, bs * 0.58, mix((210, 210, 216), WHITE, lit), sw=2.0)
    g = w * 0.014
    pw = (w - 3 * g) / 2
    py, phh = tb + g, h * 0.45
    c.drawRRect(rrect(g, py, pw, phh, 12), paint(PR_PANEL))
    for i, lw in enumerate([0.5, 0.8, 0.65, 0.72]):
        c.drawRRect(rrect(g + pw * 0.08, py + phh * (0.2 + i * 0.17), pw * 0.8 * lw, phh * 0.07, phh * 0.035), paint((66, 66, 72)))
    mx = 2 * g + pw
    c.drawRRect(rrect(mx, py, pw, phh, 12), paint(PR_DEEP))
    fw, fh = pw * 0.8, pw * 0.8 * 9 / 16
    fh = min(fh, phh * 0.82)
    fx, fy = mx + (pw - fw) / 2, py + (phh - fh) / 2
    c.drawRRect(rrect(fx, fy, fw, fh, 6), paint((70, 76, 92)))
    c.drawRRect(rrect(fx, fy + fh * 0.62, fw, fh * 0.38, 6), paint((88, 98, 84)))
    c.drawCircle(fx + fw * 0.72, fy + fh * 0.3, fh * 0.12, paint((214, 186, 120)))
    ty = py + phh + g
    th = h - ty - g
    c.drawRRect(rrect(g, ty, w - 2 * g, th, 12), paint(PR_PANEL))
    rx0, rx1 = g + w * 0.08, w - 2 * g
    c.drawRect(skia.Rect.MakeXYWH(rx0, ty + th * 0.04, rx1 - rx0, th * 0.1), paint((52, 52, 58)))
    for i in range(16):
        x = lerp(rx0, rx1, i / 16)
        c.drawLine(x, ty + th * 0.08, x, ty + th * 0.14, stroke((110, 110, 118), 2))
    tracks = [(PR_VID, [(0.0, 0.22), (0.24, 0.3), (0.56, 0.18)]), (PR_VID, [(0.1, 0.16), (0.62, 0.24)]),
              (PR_AUD, [(0.0, 0.5), (0.52, 0.4)]), (PR_AUD, [(0.18, 0.34)])]
    for j, (rgb, clips) in enumerate(tracks):
        yy = ty + th * (0.2 + j * 0.19)
        c.drawRRect(rrect(g + w * 0.012, yy, w * 0.05, th * 0.15, 6), paint((60, 60, 66)))
        for s0, ln in clips:
            c.drawRRect(rrect(lerp(rx0, rx1, s0), yy, (rx1 - rx0) * ln - 6, th * 0.15, 6), paint(rgb))
    hx = lerp(rx0, rx1, ph)
    c.drawLine(hx, ty + th * 0.04, hx, ty + th * 0.97, stroke(PR_HEAD, 4))
    c.drawRRect(rrect(hx - 14, ty + th * 0.02, 28, th * 0.1, 6), paint(PR_HEAD))
    c.restore()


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


# ---------------------------------------------------------------- B1: the recap (1.1's opening page, retimed)
PC1 = (1380, 230, 2260, 1330)
FOLDER_XY = (1640, 430)
DOCK_X = [2300, 2510, 2720]
DOCK_Y = 1400
DOCK_APPS = ["meta", "youtube", "premiere"]
FILES_WIN = (1560, 420, 940, 600)
PR1_WIN = (2040, 330, 1420, 830)
PR1_BTN, PR1_BS = pr_buttons(PR1_WIN[2], PR1_WIN[3])
PR1_BTN = [(PR1_WIN[0] + bx, PR1_WIN[1] + by) for bx, by in PR1_BTN]
P1_PATH = [(P1_GO, 930, 870), (P1_GO + 0.72, FOLDER_XY[0] + 20, FOLDER_XY[1] + 20), (P1_FILES_OK - 0.04, FOLDER_XY[0] + 20, FOLDER_XY[1] + 20),
           (P1_HOVER[0], DOCK_X[0], DOCK_Y), (P1_HOVER[1], DOCK_X[1], DOCK_Y), (P1_HOVER[2], DOCK_X[2], DOCK_Y),
           (P1_OPEN + 0.05, DOCK_X[2], DOCK_Y)] + [
    (tc - 0.06, bx, by) for tc, (bx, by) in zip(P1_CLICKS, PR1_BTN)] + [(P1_CLICKS[-1] + 0.3, PR1_BTN[2][0] + 30, PR1_BTN[2][1] + 60)]
P1_DOWN = [P1_FILES, P1_FILES + 0.14, P1_OPEN] + P1_CLICKS
P1_CHIPS = [(1880, "Fayllar", "folder", P1_FILES, P1_FILES_OK), (2510, "Ilovalar", "layout-template", P1_APPS, P1_OPEN + 0.12),
            (3140, "Tugmalar", "mouse-pointer-2", P1_BTNS, P1_CLICKS[-1] + 0.12)]


def files_window(c, t):
    x, y, w, h = FILES_WIN
    c.save()
    c.translate(x, y)
    win_shadow(c, w, h)
    c.drawRRect(rrect(0, 0, w, h, 26), paint(WHITE))
    c.drawRRect(rrect(0, 0, w, 100, 26), paint(CREAM_2))
    c.drawRect(skia.Rect.MakeXYWH(0, 60, w, 40), paint(CREAM_2))
    folder(c, 80, 50, 64)
    text(c, "Fayllar", 135, 72, "uisb", 58, INK)
    c.drawRRect(rrect(0, 0, w, h, 26), stroke(HAIR, 3))
    for i, ext in enumerate(["PDF", "DOCX", "XLSX", "TXT"]):
        k = show_k(t, P1_OPENF + 0.1 + i * 0.08, None, 0.3)
        pop_in(c, 135 + i * 223, 330, k, lambda cc, ext=ext: file_icon(cc, 0, 0, 230, ext))
    c.restore()


def s_hook(c, t):
    page(c)
    put(c, t, B1[0] + 0.35, 700, 520, lambda cc: chip(cc, 0, 0, "Oʻtgan dars", 64, GREY, WHITE, "history"), 0.5)
    put(c, t, P1_CL, 700, 960, sprite_at("claude", 520), 0.6)
    put(c, t, P1_CL + 0.1, 700, 1420, lambda cc: ctext(cc, "Claude", 0, 0, "serif", 150, INK), 0.6)
    m = PC1
    sx, sy, sw, sh = screen_rect(m)
    frame_k = clamp((t - P1_FRAME) / 0.7)

    def mon(cc):
        monitor(cc, m)
        cc.save()
        cc.clipRRect(rrect(sx, sy, sw, sh, 18), True)
        lit = smooth((t - P1_FILES) / 0.15)
        fx, fy = FOLDER_XY
        cc.drawRRect(rrect(fx - 110, fy - 100, 220, 250, 30), paint(PEACH, 0.8 * lit))
        folder(cc, fx, fy, 150)
        ctext(cc, "Fayllar", fx, fy + 125, "uisb", 52, INK)
        cc.drawRRect(rrect(2150, DOCK_Y - 90, 720, 180, 46), paint(WHITE, 0.92))
        cc.drawRRect(rrect(2150, DOCK_Y - 90, 720, 180, 46), stroke(HAIR, 3))
        for i, (dx, name) in enumerate(zip(DOCK_X, DOCK_APPS)):
            h0 = P1_HOVER[i]
            up = smooth((t - h0) / 0.12) * (1 - smooth((t - h0 - 0.22) / 0.15)) if i < 2 else smooth((t - h0) / 0.12)
            draw_sprite(cc, name, dx, DOCK_Y - 22 * up, 120)
            cc.drawCircle(dx, DOCK_Y + 74, 8, paint(ACCENT, smooth((t - h0) / 0.15)))
        k = show_k(t, P1_OPENF, None, 0.3)
        fcx, fcy = FILES_WIN[0] + FILES_WIN[2] / 2, FILES_WIN[1] + FILES_WIN[3] / 2
        pop_in(cc, fcx, fcy, k, lambda c2: (c2.translate(-fcx, -fcy), files_window(c2, t)))
        k = show_k(t, P1_OPEN + 0.08, None, 0.3)
        if k > 0:
            x, y, w, h = PR1_WIN
            pop_in(cc, x + w / 2, y + h / 2, k, lambda c2: (c2.translate(-w / 2, -h / 2), pr_editor(c2, w, h, 0.3, P1_CLICKS, t)))
        cc.restore()
        for tc, (bx, by) in zip(P1_CLICKS, PR1_BTN):
            ring_burst(cc, bx, by, t, tc, 40, 130, ACCENT, 0.4)
        ring_burst(cc, FOLDER_XY[0], FOLDER_XY[1], t, P1_FILES, 40, 150, ACCENT, 0.4)
        ring_burst(cc, DOCK_X[2], DOCK_Y, t, P1_OPEN, 40, 130, ACCENT, 0.4)
        screen_frame(cc, m, frame_k)
    put_abs(c, t, P1_PC, m[0] + m[2] / 2, m[1] + m[3] / 2, mon, 0.6)

    def ctrl(cc):
        w = pill(cc, 0, 0, "Claude boshqaryapti", "uisb", 70, WHITE, ACCENT, pad=64)
        done_disc(cc, w / 2 + 30, -50, 52, clamp((t - P1_OK) / 0.3))
    put(c, t, P1_FRAME + 0.2, m[0] + m[2] / 2, m[1], ctrl, 0.5)
    for cx_, label, ic, t0, tdone in P1_CHIPS:
        put(c, t, t0, cx_, 1960, lambda cc, label=label, ic=ic, tdone=tdone: check_chip(cc, 0, 0, label, ic, clamp((t - tdone) / 0.3)), 0.5)
    if t >= P1_GO:
        x, y = glide(t, P1_PATH)
        cl_cursor(c, x, y, smooth((t - P1_GO) / 0.2), press_at(t, P1_DOWN))


# ---------------------------------------------------------------- F0 / F1: the lesson card (right of the head)
FC_X, FC_Y, FC_W = 2560, 400, 1160


def f0_card(c, t):
    if not (F0_IN <= t < B1[0] + TIN):
        return

    def fn(cc):
        card(cc, FC_W, 430)
        text(cc, "Oʻtgan dars", 70, 125, "uisb", 60, ACCENT)
        a, r, _ = enter(t, F0_NAME, 0.6)
        if a > 0:
            draw_sprite(cc, "claude", 140, 285 + r, 140, a, shadow=False)
            text(cc, "Computer Use", 240, 330 + r, "serif", 124, INK, a)
        done_disc(cc, FC_W - 95, 105, 56, clamp((t - F0_OK) / 0.3))
    shown(c, t, F0_IN, None, FC_X, FC_Y, FC_W, 430, fn)


def f1_card(c, t):
    if not (F1_IN <= t < B2[0] + TIN):
        return
    h = 700

    def fn(cc):
        card(cc, FC_W, h)
        text(cc, "Oʻtgan dars", 70, 112, "uisb", 54, GREY)
        draw_sprite(cc, "claude", 128, 232, 110, 0.7, shadow=False)
        text(cc, "Computer Use", 210, 270, "serif", 104, GREY)
        done_disc(cc, FC_W - 95, 232, 50, 1.0)
        cc.drawLine(70, 350, FC_W - 70, 350, stroke(HAIR, 3))
        a, r, _ = enter(t, F1_ROW - 0.04, 0.6)
        if a > 0:
            cc.drawRRect(rrect(36, 382 + r, FC_W - 72, 282, 40), paint(PEACH, a))
            cc.drawCircle(100, 448 + r, 14, paint(ACCENT, a))
            text(cc, "Bugungi dars", 136, 470 + r, "uisb", 64, ACCENT, a)
        a2, r2, _ = enter(t, F1_Q - 0.04, 0.5)
        if a2 > 0:
            dashed_rrect(cc, 80, 506 + r2, FC_W - 160, 134, 38, ACCENT, 6, a2)
            ctext(cc, "?", FC_W / 2, 606 + r2, "serif", 100, ACCENT, a2)
    shown(c, t, F1_IN, None, FC_X, FC_Y, FC_W, h, fn)


# ---------------------------------------------------------------- B2a: the hub: every app straight into Claude
HUB = (1920, 1040)
SLOTS_XY = [(620, 540), (620, 1060), (620, 1580), (3220, 540), (3220, 1060), (3220, 1580)]
LOGOS = ["notion", "drive", "google", "excel", "instagram", "youtube"]
LOGO_SZ = [300, 330, 300, 320, 320, 340]
SLOT = 380
GMAIL, GCAL, GSHEETS = (234, 67, 53), (26, 115, 232), (15, 157, 88)
FAN = [(GMAIL, "mail"), (GCAL, "calendar"), (GSHEETS, "table")]
COUNT_XY = (1920, 1430)


def mail_icon(c, cx, cy, s, rgb, a=1.0):
    """clusag3's envelope"""
    sw = s * 0.08
    c.drawRRect(rrect(cx - s * 0.42, cy - s * 0.3, s * 0.84, s * 0.6, s * 0.08), stroke(rgb, sw, a))
    p = skia.Path()
    p.moveTo(cx - s * 0.4, cy - s * 0.26)
    p.lineTo(cx, cy + s * 0.04)
    p.lineTo(cx + s * 0.4, cy - s * 0.26)
    c.drawPath(p, stroke(rgb, sw, a))


def plug_icon(c, cx, cy, s, rgb, a=1.0):
    """clusag3's plug"""
    sw = s * 0.09
    c.drawRRect(rrect(cx - s * 0.26, cy - s * 0.1, s * 0.52, s * 0.34, s * 0.1), stroke(rgb, sw, a))
    for dx in (-0.12, 0.12):
        c.drawLine(cx + s * dx, cy - s * 0.1, cx + s * dx, cy - s * 0.34, stroke(rgb, sw, a))
    c.drawLine(cx, cy + s * 0.24, cx, cy + s * 0.44, stroke(rgb, sw, a))


def mini_app(c, cx, cy, s, rgb, kind, a=1.0):
    """one of Google's other apps as a brand-colour squircle with a white line icon (a stand-in, as clusag3's connectors)"""
    soft_shadow(c, cx - s / 2, cy - s / 2, s, s, s * 0.26, a=0.16 * a, sigma=s * 0.08, dy=s * 0.04)
    c.drawRRect(rrect(cx - s / 2, cy - s / 2, s, s, s * 0.26), paint(rgb, a))
    if kind == "mail":
        mail_icon(c, cx, cy, s * 0.62, WHITE, a)
    else:
        icon(c, kind, cx, cy, s * 0.56, WHITE, a, sw=2.2)


def line_ends(i):
    sx, sy = SLOTS_XY[i]
    hx, hy = HUB
    d = math.hypot(hx - sx, hy - sy)
    ux, uy = (hx - sx) / d, (hy - sy) / d
    return (sx + ux * 220, sy + uy * 220), (hx - ux * 285, hy - uy * 285)


def part_line(c, p0, p1, k, pnt):
    if k <= 0:
        return
    e = ease_in_out(k)
    c.drawLine(p0[0], p0[1], lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e), pnt)


def today_pill(c, t, cx, cy, a=1.0):
    """'Bugungi dars | ?' -> 'Bugungi dars | (plug) Ilovalarni ulash' on "ulashni" """
    k = ease_in_out((t - P2_CONNECT) / 0.45)
    size, h, pad, gap = 66, 150, 64, 70
    lw = tw("Bugungi dars", "uisb", size)
    aw = tw("Ilovalarni ulash", "uisb", size) + 100
    rw = lerp(190, aw, k)
    w = pad + lw + gap + rw + pad
    x = cx - w / 2
    soft_shadow(c, x, cy - h / 2, w, h, h / 2, a=0.12 * a, sigma=26, dy=10)
    c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), paint(WHITE, a))
    c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), stroke(mix(HAIR, ACCENT, k), 3 + 2 * k, a))
    text(c, "Bugungi dars", x + pad, cy + size * 0.36, "uisb", size, GREY, a)
    c.drawLine(x + pad + lw + gap / 2, cy - 40, x + pad + lw + gap / 2, cy + 40, stroke(HAIR, 4, a))
    rx = x + pad + lw + gap
    if k < 1:
        qa = a * (1 - smooth(k * 2))
        dashed_rrect(c, rx, cy - 46, 190, 92, 46, ACCENT, 5, qa, 18, 14)
        ctext(c, "?", rx + 95, cy + 30, "serif", 88, ACCENT, qa)
    if k > 0:
        ka = a * smooth((k - 0.3) / 0.7)
        plug_icon(c, rx + 38, cy - 4, 80, ACCENT, ka)
        text(c, "Ilovalarni ulash", rx + 100, cy + size * 0.36, "uisb", size, ACCENT, ka)


def count_chip(c, t, a=1.0):
    n = sum(1 for tl in LOGO_T if t >= tl)
    done = clamp((t - P2_DONE) / 0.3)
    sc = 1 + max([bump(t, tl, 0.08, 0.3) for tl in LOGO_T] + [0])
    c.save()
    c.translate(*COUNT_XY)
    c.scale(sc, sc)
    w = chip(c, 0, 0, f"{n} ta ilova", 84, mix(INK, GREEN, done), mix(WHITE, (236, 246, 239), done), "link", a,
             border=mix(HAIR, GREEN, done))
    done_disc(c, w / 2 - 4, -78, 44, done, a)
    c.restore()


def dot_on_line(c, t, i, p0, p1):
    """a dot that runs down the line into Claude every 1.4 s once the app is there"""
    ph = (t - LOGO_T[i] - 0.1) / 1.4
    if ph < 0:
        return
    f = ph % 1.0
    if f > 0.6:
        return
    e = ease_in_out(f / 0.6)
    x, y = lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e)
    da = smooth(f / 0.08) * (1 - smooth((f - 0.5) / 0.1))
    c.drawCircle(x, y, 20, paint(WHITE, da))
    c.drawCircle(x, y, 20, stroke(ACCENT, 8, da))


def s_hub(c, t):
    page(c)
    put(c, t, P2_PILL, W / 2, 210, lambda cc: today_pill(cc, t, 0, 0), 0.5)
    # the straight lines: dashed grey on "toʻgʻridan-toʻgʻri", orange on "ulashni"
    dash = stroke(MUTED, 8)
    dash.setPathEffect(skia.DashPathEffect.Make([28, 22], 0))
    for i in range(6):
        p0, p1 = line_ends(i)
        part_line(c, p0, p1, clamp((t - P2_LINES - i * 0.05) / 0.5), dash)
        part_line(c, p0, p1, clamp((t - P2_CONNECT - i * 0.07) / 0.4), stroke(ACCENT, 12))
        if t >= P2_CONNECT + 0.6:
            dot_on_line(c, t, i, p0, p1)
    # the empty ring in the middle, then Claude
    ra = smooth((t - P2_LINES) / 0.4) * (1 - smooth((t - P2_CL) / 0.4))
    if ra > 0:
        c.drawCircle(HUB[0], HUB[1], 270, paint(CREAM, ra))
        ring = stroke(MUTED, 7, ra)
        ring.setPathEffect(skia.DashPathEffect.Make([30, 22], 0))
        c.drawCircle(HUB[0], HUB[1], 270, ring)
    put(c, t, P2_CL - 0.04, HUB[0], HUB[1], sprite_at("claude", 460), 0.6)
    ring_burst(c, HUB[0], HUB[1], t, P2_CONNECT + 0.35, 250, 380, ACCENT, 0.5)
    # Google's other apps fan out from behind the G
    gx, gy = SLOTS_XY[2]
    for j, (rgb, kind) in enumerate(FAN):
        k = clamp((t - P2_FAN - j * 0.08) / 0.45)
        if k > 0:
            e = ease_out_quart(k)
            tx_, ty_ = gx + (j - 1) * 170, 1895
            s = lerp(0.4, 1.0, e)
            mini_app(c, lerp(gx, tx_, e), lerp(gy, ty_, e), 130 * s, rgb, kind, smooth(k * 2))
    # the slots, then the logos on their names
    for i, ((sx, sy), name, size) in enumerate(zip(SLOTS_XY, LOGOS, LOGO_SZ)):
        sa = 1 - smooth((t - LOGO_T[i]) / 0.3)

        def slot(cc, sa=sa):
            if sa <= 0.002:
                return
            cc.drawRRect(rrect(-SLOT / 2, -SLOT / 2, SLOT, SLOT, 90), paint(CREAM, sa))
            dashed_rrect(cc, -SLOT / 2, -SLOT / 2, SLOT, SLOT, 90, MUTED, 6, sa)
            icon(cc, "layout-template", 0, 0, 130, MUTED, sa, sw=1.6)
        put(c, t, P2_SLOTS + i * 0.07, sx, sy, slot, 0.5)
        put(c, t, LOGO_T[i] - 0.04, sx, sy, sprite_at(name, size), 0.5)
        ring_burst(c, sx, sy, t, LOGO_T[i] + 0.05, 160, 260, ACCENT, 0.4)
        done_disc(c, sx + 170, sy - 160, 46, clamp((t - P2_CHECK - i * 0.06) / 0.3))
    if t >= LOGO_T[0]:
        a, r, _ = enter(t, LOGO_T[0] - 0.04, 0.5)
        c.save()
        c.translate(0, r)
        count_chip(c, t, a)
        c.restore()


# ---------------------------------------------------------------- B2b: the apps -> Claude -> the analytics, analysed
PANEL = (200, 400, 800, 1340)
GRID_XY = [(420, 780), (780, 780), (420, 1130), (780, 1130), (420, 1480), (780, 1480)]
GRID_LOGOS = ["notion", "drive", "google", "excel", "instagram", "youtube"]
GRID_SZ = [210, 230, 210, 220, 220, 240]
HUB2 = (1450, 1070)
CARD2 = (1900, 380, 1760, 1420)
BAR_H = [0.34, 0.5, 0.42, 0.63, 0.55, 0.92, 0.7]
TOP_BAR = 5
ROW_ICONS = ["users", "heart", "message-square-text"]
ROW_W = [1100, 900, 1000]


def mini_chart(c, cx, cy, w):
    """a data chip: a white rounded card with three little bars"""
    h = w * 0.74
    soft_shadow(c, cx - w / 2, cy - h / 2, w, h, w * 0.18, a=0.18, sigma=w * 0.1, dy=w * 0.05)
    c.drawRRect(rrect(cx - w / 2, cy - h / 2, w, h, w * 0.18), paint(WHITE))
    c.drawRRect(rrect(cx - w / 2, cy - h / 2, w, h, w * 0.18), stroke(HAIR, 3))
    bw = w * 0.16
    for j, f in enumerate((0.35, 0.6, 0.85)):
        bh = h * 0.6 * f
        c.drawRRect(rrect(cx - w * 0.3 + j * w * 0.22, cy + h * 0.3 - bh, bw, bh, bw * 0.25), paint(ACCENT if j == 2 else (200, 194, 182)))


def apps_panel(c, t):
    x, y, w, h = PANEL
    c.save()
    c.translate(x, y)
    card(c, w, h)
    text(c, "6 ta ilova", 70, 150, "uisb", 80, GREEN)
    done_disc(c, w - 100, 122, 52, 1.0)
    c.drawLine(60, 230, w - 60, 230, stroke(HAIR, 3))
    c.restore()
    for (gx, gy), name, size in zip(GRID_XY, GRID_LOGOS, GRID_SZ):
        draw_sprite(c, name, gx, gy, size)


def analytics_card(c, t):
    x, y, w, h = CARD2
    c.save()
    c.translate(x, y)
    card(c, w, h, fill=WHITE)
    draw_sprite(c, "instagram", 135, 125, 120, shadow=False)
    draw_sprite(c, "youtube", 285, 125, 135, shadow=False)
    text(c, "Analitika", 395, 170, "serif", 130, INK)
    # the chart: three hairlines, seven bars rising, the tallest found
    bx0, base, maxh, bw = 140, 770, 470, 140
    gap = (w - 2 * bx0 - 7 * bw) / 6
    for j in range(3):
        c.drawLine(bx0 - 20, base - (j + 1) * 160, w - bx0 + 20, base - (j + 1) * 160, stroke(HAIR, 3))
    c.drawLine(bx0 - 20, base, w - bx0 + 20, base, stroke(BAR_GREY, 4))
    find = smooth((t - P3_FIND) / 0.3)
    for j, f in enumerate(BAR_H):
        k = ease_out_quart(clamp((t - P3_BARS - j * 0.07) / 0.45))
        if k <= 0:
            continue
        bh = maxh * f * k
        xx = bx0 + j * (bw + gap)
        rgb = mix((205, 199, 187), ACCENT, find) if j == TOP_BAR else mix((205, 199, 187), (222, 217, 206), find)
        c.drawRRect(rrect(xx, base - bh, bw, bh, 22), paint(rgb))
        if j == TOP_BAR and find > 0:
            p = skia.Path()
            p.addRRect(rrect(xx - 26, base - bh - 26, bw + 52, bh + 52, 44))
            draw_on(c, p, stroke(ACCENT, 10), ease_in_out(clamp((t - P3_FIND) / 0.45)))
            icon(c, "arrow-up", xx + bw / 2, base - bh - 110, 90, ACCENT, find, sw=2.6)
    # Tahlil: Claude's spark and three rows that tick
    c.drawLine(80, 880, w - 80, 880, stroke(HAIR, 3))
    a, r, _ = enter(t, P3_ANAL - 0.04, 0.5)
    if a > 0:
        draw_sprite(c, "claude", 165, 975 + r, 100, a, shadow=False)
        text(c, "Tahlil", 240, 1000 + r, "uisb", 70, INK, a)
    for j, (ic, lw) in enumerate(zip(ROW_ICONS, ROW_W)):
        a, r, _ = enter(t, P3_ROWS[j] - 0.04, 0.45)
        if a <= 0:
            continue
        yy = 1105 + j * 105 + r
        icon(c, ic, 165, yy, 64, GREY, a, sw=2.0)
        c.drawRRect(rrect(240, yy - 20, lw, 40, 20), paint(SKEL, a))
        done_disc(c, w - 130, yy, 36, clamp((t - P3_OK[j]) / 0.3), a)
    c.restore()


def s_pipe(c, t):
    page(c)
    today_pill(c, 999.0, W / 2, 210)
    apps_panel(c, t)
    arrow(c, PANEL[0] + PANEL[2] + 40, HUB2[1], HUB2[0] - 230, HUB2[1], 1.0, MUTED, 10)
    pulse = 1 + max([bump(t, P3_DATA + 0.5 + i * 0.06, 0.06, 0.3) for i in range(6)] + [0])
    draw_sprite(c, "claude", HUB2[0], HUB2[1], 380 * pulse)
    # a chart chip leaves every app for Claude
    for i, (gx, gy) in enumerate(GRID_XY):
        fly(c, t, P3_DATA + i * 0.06, 0.5, (gx, gy), HUB2, 120, 80, lambda cc, x, y, w: mini_chart(cc, x, y, w), arc=150)
    arrow(c, HUB2[0] + 230, HUB2[1], CARD2[0] - 40, HUB2[1], clamp((t - P3_CARD + 0.12) / 0.35), ACCENT, 12)
    cx, cy = CARD2[0] + CARD2[2] / 2, CARD2[1] + CARD2[3] / 2
    put_abs(c, t, P3_CARD, cx, cy, lambda cc: analytics_card(cc, t), 0.6)


# ---------------------------------------------------------------- frame
STRETCHES = [(B1, [(B1[0], s_hook)]),
             (B2, [(B2[0], s_hub), (P3_PUSH, s_pipe)])]


def face_overlays(c, t):
    f0_card(c, t)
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
