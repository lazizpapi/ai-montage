"""3 (sourses/caludec/3.mp4, 10.01 s, 3840x2160 29.97 fps, no jump cut): the Claude Code course, clip 3: a Local session lives
inside your own computer; another computer or your phone can't control it unless Remote Control is on. The clusag look on the
clusag kit (../clusag_kit/kit.py), drawn and moved with 5ccd's craft (the skill's "Drawing and motion craft", 2026-11-23): objects
in layers with real contents, two-part warm shadows, critically damped springs, one camera, things out of / into things, drift.
The craft pieces (spring, seg, shadow2, round_poly, reveal, layer, picker, app_icon ...) are 5ccd's; cc_mark, the glyphs, x_disc,
toggle, put are 1ccd's; the frame code is 5ccd's with clip 2's page as the opening.

  B  0.00-end   (opens on clip 2's held Cloud page, assets/c2_last.png, pushed out on "Bunda"; without that file: a window-in from
                his face) a desk computer drops in, Claude Code wakes on its screen, `claude` types, the welcome box; a house builds
                round it (facade + window, roof, door), the camera settles on the house; Kod / Agent / App drop into the screen; the
                app's dark "Local" picker flies onto the roof; the camera pulls back; the other computer slides in (its lid opens),
                the phone rises; dashed lines to the door, packets run, "Ulanmoqda…" -> a red ✗ on each line, "Ulanmadi"; a dark
                "Remote Control" plate drops onto the door, its switch off; a ring on "yoqilmasa"; held, drifting

usage: render.py sheet NAME t1 t2 ...  |  render.py strip NAME t0 t1 n  |  render.py still t  |  render.py full OUT.mp4 [f0 f1]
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
kit.TF["mono"] = skia.Typeface.MakeFromFile("C:/Windows/Fonts/consola.ttf")   # terminals only
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sourses/caludec/3.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 300
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt, MMS_FA)
TIN = 0.78
C2_LAST = f"{SP}/assets/c2_last.png"     # clip 2's last frame (prep.py c2last); clip 2 ends held on its Cloud page
OPEN_ON_C2 = os.path.exists(C2_LAST)
B = (0.0, 999.0) if OPEN_ON_C2 else (0.03, 999.0)   # one page to the end (no jump cut)
PUSH0 = 0.14                    # "Bunda" 0.02     clip 2's page slides out, this one in

# "Bunda biz agar desktop kompyuterdagisi, boya aytganim, oʻzimizning kompyuterimizning ichida yashaydi,"
P_MON = 0.52                    # "desktop" 0.62   the desk computer drops in
P_WAKE = 0.85                   # "kompyuterdagisi" 0.80   Claude Code wakes on its screen
P_TYPE = (1.36, 1.80)           # "boya aytganim"  `claude` types
P_WELCOME = 1.90                # the welcome box
P_HOUSE = 2.00                  # "oʻzimizning" 2.00   the house builds round it: facade + window
P_ROOF = 2.20                   # the roof drops on
P_DOOR = 2.40                   # "kompyuterimizning" 2.40   the door
CAM1 = (2.00, 2.75)             # the camera settles on the house
P_ITEMS = [3.00, 3.10, 3.20]    # "ichida" 3.02    Kod, Agent, App drop into the screen (clip 2: "kodlar, agentlar, app'lar")
P_LOCAL = (3.24, 3.86)          # "yashaydi" 3.28  the app's "Local" picker flies onto the roof
# "va biz hech qanaqasiga boshqa kompyuter orqali, telefonimiz orqali, bu narsani boshqara olmaymiz,"
CAM2 = (3.58, 4.45)             # "va biz" 3.58    the camera pulls back
P_LAPTOP = 4.90                 # "boshqa kompyuter" 4.99   the other computer slides in, its lid opens
P_PHONE = 6.00                  # "telefonimiz" 6.07   the phone rises
P_LINES = (6.95, 7.40)          # "bu narsani" 6.97    dashed lines to the door
P_RUN = (7.42, 7.95)            # "boshqara" 7.45      packets run, "Ulanmoqda…"
P_NO = [7.95, 8.05]             # "olmaymiz" 7.95      a red ✗ on each line, "Ulanmadi"; the devices dim
# "agar Remote Control yoqilmasa."
P_RC = 8.86                     # "Remote Control" 8.95   a dark Remote Control plate drops onto the door, its switch off
P_RING = 9.49                   # "yoqilmasa" 9.49    a ring on the switch (it stays off); held

MOVES = ([(PUSH0, PUSH0 + 0.6, 8)] if OPEN_ON_C2 else [(B[0], B[0] + TIN, 8)]) + [
    (P_MON, P_MON + 0.35, 4), (CAM1[0], CAM1[1], 6), (P_ROOF, P_ROOF + 0.35, 4), (P_LOCAL[0], P_LOCAL[1], 8),
    (CAM2[0], CAM2[1], 8), (P_LAPTOP, P_LAPTOP + 0.5, 6), (P_PHONE, P_PHONE + 0.5, 6), (P_RUN[0], P_RUN[1], 4),
    (P_RC, P_RC + 0.4, 6)]
ACTIVE_FROM = 0.0 if OPEN_ON_C2 else B[0]

SFX = [  # (time, kind, peak dB, pan) at clip 1's levels; sfx.py lowers them all by GAIN_DB (this clip's voice is 7.7 dB quieter)
    ((PUSH0 if OPEN_ON_C2 else B[0]) + 0.05, "swish", -30, 0.0), (P_MON + 0.14, "thump", -29, -0.2),
    (P_ROOF + 0.16, "thump", -29, 0.0),
    (P_ITEMS[1] + 0.12, "pop", -32, -0.2), (P_LOCAL[1] - 0.02, "click", -28, -0.1), (CAM2[0] + 0.05, "swish", -32, 0.0),
    (P_LAPTOP + 0.2, "pop", -31, 0.5), (P_PHONE + 0.2, "pop", -31, 0.45), (P_NO[0], "scratch", -30, 0.3),
    (P_RC + 0.22, "clunk", -28, 0.0), (P_RING, "tick", -33, 0.0)]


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



# ---------------------------------------------------------------- shared pieces (2.1cc's plug; a parcel; small chips)
KRAFT, KRAFT_LID, KRAFT_EDGE = (232, 203, 168), (221, 186, 148), (178, 140, 102)


def win_shadow(c, w, h, r=30):
    soft_shadow(c, 0, 0, w, h, r, a=0.22, sigma=34, dy=14)


def plug_icon(c, cx, cy, s, rgb, a=1.0):
    """clusag3's plug"""
    sw = s * 0.09
    c.drawRRect(rrect(cx - s * 0.26, cy - s * 0.1, s * 0.52, s * 0.34, s * 0.1), stroke(rgb, sw, a))
    for dx in (-0.12, 0.12):
        c.drawLine(cx + s * dx, cy - s * 0.1, cx + s * dx, cy - s * 0.34, stroke(rgb, sw, a))
    c.drawLine(cx, cy + s * 0.24, cx, cy + s * 0.44, stroke(rgb, sw, a))


def parcel(c, cx, cy, s, a=1.0):
    """a drawn parcel: a kraft box, its lid band, Claude-orange tape; s = its width"""
    if a <= 0.002 or s <= 1:
        return
    w, h = s, s * 0.78
    x, y = cx - w / 2, cy - h / 2
    r = s * 0.07
    soft_shadow(c, x, y, w, h, r, a=0.18 * a, sigma=s * 0.08, dy=s * 0.04)
    c.drawRRect(rrect(x, y, w, h, r), paint(KRAFT, a))
    c.save()
    c.clipRRect(rrect(x, y, w, h, r), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h * 0.27), paint(KRAFT_LID, a))
    c.drawRect(skia.Rect.MakeXYWH(cx - s * 0.075, y, s * 0.15, h), paint(ACCENT, a))
    c.restore()
    c.drawLine(x, y + h * 0.27, x + w, y + h * 0.27, stroke(KRAFT_EDGE, max(2.0, s * 0.014), a))
    c.drawRRect(rrect(x, y, w, h, r), stroke(KRAFT_EDGE, max(2.0, s * 0.018), a))


def clip_icon(c, cx, cy, s, rgb, a=1.0):
    """a clipboard (paste)"""
    sw = s * 0.075
    c.drawRRect(rrect(cx - s * 0.3, cy - s * 0.3, s * 0.6, s * 0.7, s * 0.08), stroke(rgb, sw, a))
    c.drawRRect(rrect(cx - s * 0.15, cy - s * 0.4, s * 0.3, s * 0.18, s * 0.05), paint(rgb, a))


def icon_chip(c, cx, cy, s, size, draw_icon, fg=INK, bg=WHITE, border=HAIR, a=1.0):
    """kit.chip with a drawn icon instead of a Lucide one; draw_icon(c, x, y, s, rgb, a)"""
    if a <= 0.002:
        return 0
    h = size * 1.9
    iw = size * 1.25
    w = tw(s, "uisb", size) + size * 1.4 + iw
    x = cx - w / 2
    soft_shadow(c, x, cy - h / 2, w, h, h / 2, a=0.12 * a, sigma=size * 0.4, dy=size * 0.15)
    c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), paint(bg, a))
    if border:
        c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), stroke(border, 3, a))
    draw_icon(c, x + size * 0.7 + size * 0.45, cy, size * 1.05, fg, a)
    text(c, s, x + size * 0.7 + iw, cy + size * 0.36, "uisb", size, fg, a)
    return w



# ---------------------------------------------------------------- 1.1cc's computer
BEZEL = (38, 38, 40)
STAND = (206, 201, 191)
DESK = (236, 233, 224)          # the desktop on the screen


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


# ---------------------------------------------------------------- 1ccd's pieces (Claude Code mark, glyphs, terminal)
TERM_BG, TERM_BAR, TERM_LINE, TERM_DIM = (38, 37, 34), (29, 28, 26), (66, 64, 59), (128, 124, 116)
SYN = [ACCENT, (226, 222, 212), (150, 186, 120), (214, 160, 110), (140, 168, 210), (120, 116, 108)]   # code colours on dark


def cc_mark(c, cx, cy, s, a=1.0, shadow=True, badge_=True):
    """Claude Code's mark: a dark terminal squircle with an orange `>` and a cream `_`; Claude's tile as a badge"""
    if a <= 0.002:
        return
    x, y = cx - s / 2, cy - s / 2
    r = s * 0.24
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    if shadow:
        soft_shadow(c, x, y, s, s, r, a=0.22, sigma=s * 0.06, dy=s * 0.03)
    c.drawRRect(rrect(x, y, s, s, r), paint(TERM_BG))
    p = skia.Path()
    p.moveTo(x + s * 0.22, y + s * 0.30)
    p.lineTo(x + s * 0.42, y + s * 0.47)
    p.lineTo(x + s * 0.22, y + s * 0.64)
    c.drawPath(p, stroke(ACCENT, s * 0.08))
    c.drawLine(x + s * 0.50, y + s * 0.66, x + s * 0.74, y + s * 0.66, stroke(CREAM, s * 0.08))
    if badge_:
        draw_sprite(c, "claude", x + s * 0.88, y + s * 0.88, s * 0.42, shadow=False)
    if a < 0.999:
        c.restore()


def play_glyph(c, cx, cy, s, rgb, a=1.0):
    p = skia.Path()
    p.moveTo(cx - s * 0.32, cy - s * 0.4)
    p.lineTo(cx + s * 0.42, cy)
    p.lineTo(cx - s * 0.32, cy + s * 0.4)
    p.close()
    c.drawPath(p, paint(rgb, a, StrokeJoin=skia.Paint.kRound_Join))


def pause_glyph(c, cx, cy, s, rgb, a=1.0):
    for dx in (-0.2, 0.2):
        c.drawRRect(rrect(cx + s * dx - s * 0.09, cy - s * 0.38, s * 0.18, s * 0.76, s * 0.05), paint(rgb, a))


def code_glyph(c, cx, cy, s, rgb, a=1.0):
    """</>"""
    sw = s * 0.11
    p = skia.Path()
    p.moveTo(cx - s * 0.22, cy - s * 0.28)
    p.lineTo(cx - s * 0.48, cy)
    p.lineTo(cx - s * 0.22, cy + s * 0.28)
    p.moveTo(cx + s * 0.22, cy - s * 0.28)
    p.lineTo(cx + s * 0.48, cy)
    p.lineTo(cx + s * 0.22, cy + s * 0.28)
    p.moveTo(cx + s * 0.09, cy - s * 0.38)
    p.lineTo(cx - s * 0.09, cy + s * 0.38)
    c.drawPath(p, stroke(rgb, sw, a))


def download_glyph(c, cx, cy, s, rgb, a=1.0):
    sw = s * 0.1
    c.drawLine(cx, cy - s * 0.42, cx, cy + s * 0.12, stroke(rgb, sw, a))
    p = skia.Path()
    p.moveTo(cx - s * 0.24, cy - s * 0.1)
    p.lineTo(cx, cy + s * 0.14)
    p.lineTo(cx + s * 0.24, cy - s * 0.1)
    c.drawPath(p, stroke(rgb, sw, a))
    p2 = skia.Path()
    p2.moveTo(cx - s * 0.42, cy + s * 0.08)
    p2.lineTo(cx - s * 0.42, cy + s * 0.4)
    p2.lineTo(cx + s * 0.42, cy + s * 0.4)
    p2.lineTo(cx + s * 0.42, cy + s * 0.08)
    c.drawPath(p2, stroke(rgb, sw, a))


def puzzle_glyph(c, cx, cy, s, rgb, a=1.0, sw=None):
    """a puzzle piece (Plugins): a square with a knob on top and on the right"""
    sw = sw or s * 0.075
    h = s * 0.62
    x, y = cx - h / 2 - s * 0.06, cy - h / 2 + s * 0.08
    kr = s * 0.12
    p = skia.Path()
    p.moveTo(x, y)
    p.lineTo(x + h * 0.34, y)
    p.arcTo(skia.Rect.MakeXYWH(x + h / 2 - kr, y - kr * 1.7, 2 * kr, 2 * kr), 120, 300, False)
    p.lineTo(x + h, y)
    p.lineTo(x + h, y + h * 0.34)
    p.arcTo(skia.Rect.MakeXYWH(x + h + kr * -0.3, y + h / 2 - kr, 2 * kr, 2 * kr), 210, 300, False)
    p.lineTo(x + h, y + h)
    p.lineTo(x, y + h)
    p.close()
    c.drawPath(p, stroke(rgb, sw, a))


def star_glyph(c, cx, cy, r, rgb, a=1.0):
    p = skia.Path()
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        (p.moveTo if i == 0 else p.lineTo)(cx + math.cos(ang) * rr, cy + math.sin(ang) * rr)
    p.close()
    c.drawPath(p, paint(rgb, a))


def lit_ring(c, x, y, w, h, r, k, a=1.0, sw=10):
    """an orange outline that draws round a rect"""
    if k <= 0:
        return
    p = skia.Path()
    p.addRRect(rrect(x, y, w, h, r))
    draw_on(c, p, stroke(ACCENT, sw, a), ease_in_out(k))


def strike(c, x0, x1, y, k, sw=12):
    if k <= 0:
        return
    c.drawLine(x0, y, lerp(x0, x1, ease_out(k)), y, stroke(RED, sw))


def term_window(c, x, y, w, h, label=True, r=40):
    soft_shadow(c, x, y, w, h, r, a=0.26, sigma=44, dy=20)
    c.drawRRect(rrect(x, y, w, h, r), paint(TERM_BG))
    c.save()
    c.clipRRect(rrect(x, y, w, h, r), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 110), paint(TERM_BAR))
    c.restore()
    for j in range(3):
        c.drawCircle(x + 70 + j * 56, y + 55, 16, paint((78, 76, 70)))
    if label:
        draw_sprite(c, "claude", x + 290, y + 55, 62, shadow=False)
        text(c, "Claude Code", x + 340, y + 76, "uisb", 58, ACCENT)


def term_prompt(c, x, base, typed, t, caret_until, size=66):
    text(c, ">", x, base, "mono", size, ACCENT)
    tx = x + tw("> ", "mono", size)
    text(c, typed, tx, base, "mono", size, CREAM)
    if t < caret_until and int(t * 2.4) % 2 == 0:
        c.drawRect(skia.Rect.MakeXYWH(tx + tw(typed, "mono", size) + 6, base - size * 0.78, size * 0.45, size * 0.95), paint(ACCENT))


def skel_lines(c, x, y, widths, t0, t, step=92, h=36, rgb=TERM_LINE, stagger=0.1):
    for j, lw in enumerate(widths):
        k = smooth((t - t0 - j * stagger) / 0.25)
        if k > 0:
            c.drawRRect(rrect(x, y + j * step, lw * lerp(0.6, 1, k), h, h / 2), paint(rgb, k))


def fit(s, kind, size, wmax):
    while tw(s, kind, size) > wmax and size > 8:
        size *= 0.95
    return size


# ---------------------------------------------------------------- 5ccd's craft: springs, warm shadows, shapes, reveal, the picker, the app mark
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
MON = (500, 985, 940, 528)                                  # the monitor's bezel (x, y, w, h)
SCR = (MON[0] + 24, MON[1] + 24, MON[2] - 48, MON[3] - 48)  # its screen
DESK_Y = 1580                                               # the desk's top (its feet on the room's floor, y 1700)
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
    f0 = (MON[0] + MON[2] / 2, 1360, 1.5)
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
        spark(c, x + 88, y + 262, 24, ACCENT, clamp(wk * 2))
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


def spark(c, cx, cy, r, rgb, a=1.0):
    """the CLI's ✻ (not in Consolas): six strokes round a point"""
    for i in range(6):
        ang = i * math.pi / 3 + math.pi / 6
        c.drawLine(cx + math.cos(ang) * r * 0.25, cy + math.sin(ang) * r * 0.25, cx + math.cos(ang) * r, cy + math.sin(ang) * r,
                   stroke(rgb, r * 0.22, a, StrokeCap=skia.Paint.kRound_Cap))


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
        c.drawRect(skia.Rect.MakeXYWH(lx, DESK_Y + 40, 30, 1700 - DESK_Y - 40), paint(WOOD_LOW))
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
            c.drawOval(skia.Rect.MakeLTRB(MON[0] - 60, 1680, MON[0] + MON[2] + 60, 1730),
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
    dim = 1 - 0.22 * smooth(seg(t, P_NO[1] + 0.15, P_NO[1] + 0.5))
    # the dashed lines toward the door; packets run while "boshqara"
    lk = seg(t, P_LINES[0], P_LINES[1])
    if lk > 0:
        for i in range(2):
            (x0, y0), (x1, y1) = LINES[i]
            bad = smooth(seg(t, P_NO[i], P_NO[i] + 0.3))
            run = seg(t, P_RUN[0], P_NO[i])
            p = stroke(mix(MUTED, RED, 0.5 * bad), 9, lerp(1.0, 0.55, bad), StrokeCap=skia.Paint.kRound_Cap)
            p.setPathEffect(skia.DashPathEffect.Make([30, 24], -min(t, P_NO[i]) * 140 * (run > 0)))
            e = ease_in_out(lk)                     # drawn on by hand: kit.draw_on would replace the dash effect
            c.drawLine(x0, y0, lerp(x0, x1, e), lerp(y0, y1, e), p)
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
RC_W, RC_H, RC_TOG = 440, 380, 92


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
    tx, ty = x + 50, y + RC_H - 46 - RC_TOG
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


# ---------------------------------------------------------------- frame
STRETCHES = [(B, [(0.0, s_open), (PUSH0, s_local)] if OPEN_ON_C2 else [(B[0], s_local)])]


def face_overlays(c, t):
    pass                        # no face stretch in this clip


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
            if not OPEN_ON_C2 and t < a + TIN:
                k = ease_in_out((t - a) / TIN)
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
    fi = int(round(t * FPS))
    cmd = decode_cmd(("-ss", f"{fi / FPS:.5f}"), ("-frames:v", "1"))
    raw = subprocess.run(cmd, stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy(), fi


def still(t):
    frame, fi = grab(min(t, END - 0.04))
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
    if cmd == "sheet":
        preview([float(x) for x in sys.argv[3:]], sys.argv[2])
    elif cmd == "strip":
        t0, t1, n = float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
        preview([round(t0 + (t1 - t0) * i / (n - 1), 3) for i in range(n)], sys.argv[2])
    elif cmd == "still":
        os.makedirs(f"{SP}/prev", exist_ok=True)
        still(float(sys.argv[2])).save(f"{SP}/prev/still_{sys.argv[2]}.jpg", quality=92)
    elif cmd == "full":
        full(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 0, int(sys.argv[4]) if len(sys.argv) > 4 else NFRAMES)
