"""3 (sourses/caludec/3.mp4, 10.01 s, 3840x2160 29.97 fps): the Claude Code course, clip 3: a Local session lives inside your own
computer; another computer or your phone can't control it unless Remote Control is on. The clusag look on the clusag kit
(../clusag_kit/kit.py); 1ccd's helpers and frame code copied in. No jump cut: one page to the end.

  B  0.00-end   (opens on clip 2's held Cloud page, assets/c2_last.png, pushed out on "Bunda"; without that file: a window-in
                from his face) the computer with Claude Code's terminal, "Kompyuteringiz"; a house draws round it, Kod / Agent /
                App drop into the terminal, "Local"; the home glides left; "Boshqa kompyuter" (a laptop) and "Telefon" land;
                dashed lines to the door, a dot runs down each and stops at a red ✗ on "olmaymiz"; a "Remote Control" row lands
                on the door, its switch off; a ring on "yoqilmasa"; held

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

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
TIN = 0.78
C2_LAST = f"{SP}/assets/c2_last.png"     # clip 2's last frame (prep.py c2last); clip 2 ends held on its Cloud page
OPEN_ON_C2 = os.path.exists(C2_LAST)
B = (0.0, 999.0) if OPEN_ON_C2 else (0.03, 999.0)   # one page to the end (no jump cut)
PUSH0 = 0.14                    # "Bunda"          clip 2's page slides out, the Local page in

# "Bunda biz agar desktop kompyuterdagisi, boya aytganim, oʻzimizning kompyuterimizning ichida yashaydi,"
P_MON = 0.56                    # "desktop"        the computer
P_TERM = 0.85                   # "kompyuterdagisi"  Claude Code's terminal on its screen
P_TYPE = (1.36, 1.80)           # "boya aytganim"  `claude` types
P_WELCOME = 1.92                # the welcome box
P_CHIP = 2.00                   # "oʻzimizning kompyuterimizning"  "Kompyuteringiz"
P_HOUSE = (2.98, 3.50)          # "ichida yashaydi"  a house draws round it
P_ITEMS = [3.05, 3.15, 3.25]    # Kod, Agent, App drop into the terminal (clip 2: "kodlar, agentlar, app'lar")
P_LOCAL = 3.26                  # "yashaydi"       the "Local" pill
# "va biz hech qanaqasiga boshqa kompyuter orqali, telefonimiz orqali, bu narsani boshqara olmaymiz,"
P_GLIDE = 3.60                  # "va biz"         the home glides left
GLIDE_DUR = 0.8
P_LAPTOP = 4.93                 # "boshqa kompyuter"
P_PHONE = 6.01                  # "telefonimiz"
P_LINES = (6.95, 7.40)          # "bu narsani"     dashed lines to the door
P_RUN = (7.45, 7.95)            # "boshqara"       a dot runs down each line
P_NO = [7.95, 8.05]             # "olmaymiz"       a red ✗ on each line; the devices dim
# "agar Remote Control yoqilmasa."
P_RC = 8.89                     # "Remote Control" a settings row on the door, its switch off
P_RING = 9.49                   # "yoqilmasa"      a ring on the switch (it stays off); held

MOVES = ([(PUSH0, PUSH0 + 0.6, 8)] if OPEN_ON_C2 else [(B[0], B[0] + TIN, 8)]) + [
    (P_GLIDE, P_GLIDE + GLIDE_DUR, 6), (P_RUN[0], P_RUN[1], 4)]
ACTIVE_FROM = 0.0 if OPEN_ON_C2 else B[0]

# levels 7 dB under clip 1's: this clip's voice peaks at -6.9 dB (clip 1: -1.3), as on clip 2
SFX = [  # (time, kind, peak dB, pan)   ~1 per second, only on arrivals
    ((PUSH0 if OPEN_ON_C2 else B[0]) + 0.05, "swish", -37, 0.0), (P_MON, "pop", -38, 0.0), (P_WELCOME, "tick", -41, 0.0),
    (P_CHIP, "pop", -39, 0.0), (P_LOCAL + 0.05, "thump", -36, 0.0), (P_GLIDE, "swish", -40, -0.3),
    (P_LAPTOP, "pop", -38, 0.5), (P_PHONE, "pop", -38, 0.5), (P_NO[0], "scratch", -37, 0.3), (P_NO[1] + 0.12, "tick", -41, 0.3),
    (P_RC, "pop", -38, 0.0), (P_RING, "tick", -40, 0.0)]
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



# ---------------------------------------------------------------- the opening: clip 2's held Cloud page (its last frame)
C2_IMG = skia.Image.open(C2_LAST) if OPEN_ON_C2 else None


def s_open(c, t):
    c.drawImage(C2_IMG, 0, 0)


# ---------------------------------------------------------------- the Local page: the home (computer in a house), the devices outside
HOME0 = (1920, 1080, 0.85)      # the home group's centre and scale before the glide
HOME1 = (1100, 1110, 0.76)      # after "va biz"
MON = (1020, 500, 1800, 1060)   # home coordinates (unit scale about (1920, 1080))
TWIN = (1110, 590, 1620, 880)   # Claude Code's terminal on its screen
HX0, HX1, EAVE, APEX, FLOOR = 760, 3080, 520, 120, 1980
DOOR = (1590, FLOOR)            # the door's top and foot on the right wall
CHIP_Y = 1862
LOCAL_XY = (1920, 362)
LAP = (2600, 380, 900, 560)     # the other computer's lid (page coordinates)
PHONE = (2870, 1240, 360, 660)
XF = 0.30                       # where along each line the dot stops and the ✗ lands


def home_xf(t):
    k = ease_in_out((t - P_GLIDE) / GLIDE_DUR)
    return lerp(HOME0[0], HOME1[0], k), lerp(HOME0[1], HOME1[1], k), lerp(HOME0[2], HOME1[2], k)


def to_page(x, y, xf=HOME1):
    return xf[0] + (x - 1920) * xf[2], xf[1] + (y - 1080) * xf[2]


DOOR_P = to_page(HX1, (DOOR[0] + DOOR[1]) / 2)       # the door on the page, after the glide
LINES = [((LAP[0] - 30, LAP[1] + LAP[3] + 40), DOOR_P), ((PHONE[0] - 24, PHONE[1] + PHONE[3] / 2), DOOR_P)]


def house_paths():
    walls = skia.Path()
    walls.moveTo(HX1, DOOR[0])
    walls.lineTo(HX1, EAVE)
    walls.moveTo(HX0, EAVE)
    walls.lineTo(HX0, FLOOR)
    walls.lineTo(HX1, FLOOR)
    roof = skia.Path()
    roof.moveTo(HX0 - 110, EAVE + 70)
    roof.lineTo(1920, APEX)
    roof.lineTo(HX1 + 110, EAVE + 70)
    body = skia.Path()
    body.moveTo(HX0, EAVE)
    body.lineTo(1920, APEX + 40)
    body.lineTo(HX1, EAVE)
    body.lineTo(HX1, FLOOR)
    body.lineTo(HX0, FLOOR)
    body.close()
    return walls, roof, body


WALLS, ROOF, BODY = house_paths()


def app_glyph(c, cx, cy, s, rgb, a=1.0):
    """a 2x2 app grid"""
    q = s * 0.3
    for i in range(2):
        for j in range(2):
            c.drawRRect(rrect(cx - s * 0.36 + i * (q + s * 0.12), cy - s * 0.36 + j * (q + s * 0.12), q, q, q * 0.28),
                        stroke(rgb, s * 0.075, a))


def phone_glyph(c, cx, cy, s, rgb, a=1.0):
    c.drawRRect(rrect(cx - s * 0.24, cy - s * 0.42, s * 0.48, s * 0.84, s * 0.1), stroke(rgb, s * 0.075, a))
    c.drawLine(cx - s * 0.06, cy + s * 0.27, cx + s * 0.06, cy + s * 0.27, stroke(rgb, s * 0.075, a))


ITEMS = [("Kod", code_glyph), ("Agent", lambda c, x, y, s, rgb, a=1.0: icon(c, "bot", x, y, s * 0.95, rgb, a, sw=2.0)),
         ("App", app_glyph)]


def terminal_on_screen(c, t):
    x, y, w, h = TWIN
    k = ease_out_quart((t - P_TERM) / 0.45)
    if k <= 0:
        return
    c.save()
    c.translate(x + w / 2, y + h / 2)
    sc = lerp(0.9, 1.0, k)
    c.scale(sc, sc)
    c.translate(-(x + w / 2), -(y + h / 2))
    c.saveLayerAlpha(None, int(255 * smooth(k * 1.8)))
    term_window(c, x, y, w, h)
    term_prompt(c, x + 70, y + 222, typed_at("claude", t, *P_TYPE), t, P_WELCOME, 74)
    wk = ease_out_quart((t - P_WELCOME) / 0.4)
    if wk > 0:
        c.save()
        c.translate(0, (1 - wk) * 30)
        c.saveLayerAlpha(None, int(255 * smooth(wk * 1.8)))
        c.drawRRect(rrect(x + 60, y + 290, w - 120, 230, 26), stroke(ACCENT, 6))
        text(c, "✻", x + 110, y + 432, "mono", 76, ACCENT)
        text(c, "Welcome to Claude Code!", x + 205, y + 428, "mono", 72, CREAM)
        c.restore()
        c.restore()
    # Kod · Agent · App drop in (what clip 2 said lives in the computer)
    ws = [tw(s, "uisb", 84) + 84 * 1.4 + 84 * 1.25 for s, _ in ITEMS]
    gap = 70
    x0 = x + w / 2 - (sum(ws) + gap * 2) / 2
    for i, (label, fn) in enumerate(ITEMS):
        cx = x0 + sum(ws[:i]) + gap * i + ws[i] / 2
        put(c, t, P_ITEMS[i] - 0.04, cx, y + 690, lambda cc, l=label, f=fn: icon_chip(cc, 0, 0, l, 84, f), dur=0.55)
    c.restore()
    c.restore()


def home(c, t):
    """the computer in its house, in home coordinates"""
    hk = clamp((t - P_HOUSE[0]) / (P_HOUSE[1] - P_HOUSE[0]))
    lit = smooth((t - P_LOCAL) / 0.35)
    if hk > 0:
        c.drawPath(BODY, paint(WHITE, 0.55 * smooth(hk * 1.5)))
    # the computer
    ma, mr, ms = enter(t, P_MON - 0.04, 0.65)
    if ma > 0.002:
        mcx, mcy = MON[0] + MON[2] / 2, MON[1] + MON[3] / 2
        c.save()
        c.translate(mcx, mcy + mr)
        c.scale(ms, ms)
        c.translate(-mcx, -mcy)
        if ma < 0.999:
            c.saveLayerAlpha(None, int(255 * ma))
        monitor(c, MON)
        sx, sy, sw, sh = screen_rect(MON)
        c.save()
        c.clipRRect(rrect(sx, sy, sw, sh, 18), True)
        terminal_on_screen(c, t)
        c.restore()
        if ma < 0.999:
            c.restore()
        c.restore()
    put(c, t, P_CHIP - 0.04, 1920, CHIP_Y, lambda cc: chip(cc, 0, 0, "Kompyuteringiz", 90, INK, WHITE, "monitor"), dur=0.6)
    # the house draws round it; it goes orange with "Local"
    if hk > 0:
        rgb = mix(GREY, ACCENT, lit)
        draw_on(c, WALLS, stroke(rgb, 14, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join), ease_in_out(hk))
        draw_on(c, ROOF, stroke(rgb, 14, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join), ease_in_out(hk))
        # the door: a dashed line in the gap of the right wall
        da = smooth((hk - 0.7) / 0.3)
        if da > 0:
            p = stroke(mix(MUTED, ACCENT, lit * 0.6), 8, da)
            p.setPathEffect(skia.DashPathEffect.Make([26, 20], 0))
            c.drawLine(HX1, DOOR[0], HX1, DOOR[1], p)
    put(c, t, P_LOCAL - 0.04, LOCAL_XY[0], LOCAL_XY[1], lambda cc: chip(cc, 0, 0, "Local", 104, WHITE, ACCENT, "laptop", border=None),
        dur=0.6)


def screen_ui(c, sx, sy, sw, sh, s):
    """a device's screen: skeleton lines and a small dark prompt bar (someone trying to send a command)"""
    for j, f in enumerate((0.72, 0.5, 0.62)):
        c.drawRRect(rrect(sx + sw * 0.1, sy + sh * (0.14 + j * 0.13), sw * 0.8 * f, 26 * s, 13 * s), paint(SKEL))
    bh = 86 * s
    bx, by, bw = sx + sw * 0.08, sy + sh - bh - sh * 0.1, sw * 0.84
    c.drawRRect(rrect(bx, by, bw, bh, bh / 2), paint(TERM_BG))
    text(c, ">", bx + bh * 0.42, by + bh * 0.7, "mono", bh * 0.62, ACCENT)
    c.drawRRect(rrect(bx + bh * 0.95, by + bh * 0.3, bw * 0.42, bh * 0.4, bh * 0.2), paint(TERM_LINE))


def laptop(c):
    x, y, w, h = LAP
    soft_shadow(c, x - 70, y, w + 140, h + 60, 34, a=0.2)
    c.drawRRect(rrect(x, y, w, h, 34), paint(BEZEL))
    sx, sy, sw, sh = x + 26, y + 26, w - 52, h - 52
    c.drawRRect(rrect(sx, sy, sw, sh, 12), paint(DESK))
    screen_ui(c, sx, sy, sw, sh, 1.0)
    p = skia.Path()
    p.moveTo(x - 80, y + h + 6)
    p.lineTo(x + w + 80, y + h + 6)
    p.lineTo(x + w + 30, y + h + 56)
    p.lineTo(x - 30, y + h + 56)
    p.close()
    c.drawPath(p, paint(STAND))
    c.drawRRect(rrect(x + w / 2 - 90, y + h + 6, 180, 16, 8), paint(mix(STAND, INK, 0.12)))


def phone(c):
    x, y, w, h = PHONE
    soft_shadow(c, x, y, w, h, 60, a=0.2)
    c.drawRRect(rrect(x, y, w, h, 60), paint(BEZEL))
    sx, sy, sw, sh = x + 16, y + 16, w - 32, h - 32
    c.drawRRect(rrect(sx, sy, sw, sh, 46), paint(DESK))
    c.drawRRect(rrect(x + w / 2 - 50, y + 34, 100, 26, 13), paint(BEZEL))
    screen_ui(c, sx, sy + 40, sw, sh - 40, 0.7)


def on_line(i, f):
    (x0, y0), (x1, y1) = LINES[i]
    return lerp(x0, x1, f), lerp(y0, y1, f)


def devices(c, t):
    dim = 1 - 0.45 * smooth((t - P_NO[1] - 0.1) / 0.35)
    # the lines from each device toward the door
    lk = clamp((t - P_LINES[0]) / (P_LINES[1] - P_LINES[0]))
    if lk > 0:
        for i in range(2):
            (x0, y0), (x1, y1) = LINES[i]
            bad = smooth((t - P_NO[i]) / 0.3)
            p = stroke(mix(MUTED, RED, 0.55 * bad), 9, lerp(1.0, 0.6, bad), StrokeCap=skia.Paint.kRound_Cap)
            p.setPathEffect(skia.DashPathEffect.Make([30, 24], 0))
            path = skia.Path()
            path.moveTo(x0, y0)
            path.lineTo(x1, y1)
            draw_on(c, path, p, ease_in_out(lk))
    # the other computer and the phone
    for t0, fn, lab, lx, ly, ic in ((P_LAPTOP, laptop, "Boshqa kompyuter", LAP[0] + LAP[2] / 2, LAP[1] + LAP[3] + 165, "laptop"),
                                    (P_PHONE, phone, "Telefon", PHONE[0] + PHONE[2] + 330, PHONE[1] + PHONE[3] / 2 + 60, None)):
        a, r, s = enter(t, t0 - 0.04, 0.6)
        if a <= 0.002:
            continue
        a *= dim
        c.save()
        c.translate(0, r)
        c.saveLayerAlpha(None, int(255 * a))
        fn(c)
        if ic:
            chip(c, lx, ly, lab, 76, INK, WHITE, ic)
        else:
            icon_chip(c, lx, ly, lab, 76, phone_glyph)
        c.restore()
        c.restore()
    # a dot runs down each line and stops; a red ✗ there
    for i in range(2):
        k = (t - P_RUN[0] - i * 0.06) / (P_NO[i] - P_RUN[0] - i * 0.06)
        if 0 < k:
            da = 1 - smooth((t - P_NO[i]) / 0.18)
            if da > 0.002:
                dx, dy = on_line(i, XF * ease_in_out(min(k, 1.0)))
                c.drawCircle(dx, dy, 26, paint(WHITE, da))
                c.drawCircle(dx, dy, 19, paint(ACCENT, da))
        xk = clamp((t - P_NO[i]) / 0.3)
        if xk > 0:
            x_disc(c, *on_line(i, XF), 54, xk)


RC_H, RC_TOG = 190, 96
RC_W = 58 + tw("Remote Control", "uisb", 74) + 60 + RC_TOG * 1.75 + 58


def rc_card(c, t):
    """Remote Control: a settings row on the door, its switch off; a ring on "yoqilmasa" """
    x, y = -RC_W / 2, -RC_H / 2
    soft_shadow(c, x, y, RC_W, RC_H, 44, a=0.2, sigma=34, dy=14)
    c.drawRRect(rrect(x, y, RC_W, RC_H, 44), paint(WHITE))
    c.drawRRect(rrect(x, y, RC_W, RC_H, 44), stroke(HAIR, 3))
    text(c, "Remote Control", x + 58, 26, "uisb", 74, INK)
    tx, ty = x + RC_W - 58 - RC_TOG * 1.75, -RC_TOG / 2
    toggle(c, tx, ty, RC_TOG, 0.0)
    rk = clamp((t - P_RING) / 0.32)
    if rk > 0:
        pad = 18
        pulse = 1 + 0.06 * bump(t, P_RING + 0.32, 1, 0.3)
        c.save()
        c.translate(tx + RC_TOG * 0.875, 0)
        c.scale(pulse, pulse)
        lit_ring(c, -RC_TOG * 0.875 - pad, -RC_TOG / 2 - pad, RC_TOG * 1.75 + 2 * pad, RC_TOG + 2 * pad, RC_TOG / 2 + pad, rk, sw=9)
        c.restore()
        ring_burst(c, tx + RC_TOG * 0.875, 0, t, P_RING + 0.05, 90, 230, ACCENT, 0.45)


def s_local(c, t):
    page(c)
    cx, cy, s = home_xf(t)
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.translate(-1920, -1080)
    home(c, t)
    c.restore()
    devices(c, t)
    put(c, t, P_RC - 0.04, DOOR_P[0], DOOR_P[1], lambda cc: rc_card(cc, t), dur=0.6)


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
