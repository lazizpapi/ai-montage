"""2.5 (sourses/claude-course/2.5.mp4, 40.87 s, 3840x2160 29.97 fps): the Claude course, lesson 2: what a Connector is.

The clusag look on the clusag kit (../clusag_kit/kit.py); 2.1cc's helpers and frame code copied in. Jump cuts at 3.60 (hidden in
the first window-in) and 22.96 (the face returns on it).

  F0  0.00-3.30    right: the name card: "Nomi" + a dashed slot, "?" on "nima", "Connector" on its word, ✓ on "ataladi"
  B1  3.30-22.96   the manual way: a Notion window ("Ssenariy" types, lines write in) and a claude.ai window, a dashed arrow +
                   "Copy"; "99 % odam"; your black cursor selects, copies, carries the paper over, opens Claude's chat, New chat,
                   pastes ("Pasted" card), sends; "Siz: N qadam" 1 -> 5
  F1  22.96-25.25  left: "Siz" = a parcel + "Dostavshik"
  B2  25.25-end    the courier: Notion <-> Claude, you carry a parcel three times ("N marta"); then 2.1's hub (six apps round
                   Claude), straight lines, orange, a plug on every line on "Connector'lar" ("N ta Connector" 1 -> 6), ✓; held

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
SRC = f"{ROOT}/sourses/claude-course/2.5.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 1225
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
TIN, TOUT = 0.78, 0.55
B1 = (3.30, 22.96)              # the 3.60 jump cut falls inside the window-in; the window-out ends on the 22.96 cut
B2 = (25.25, 999.0)             # held to the end

# "Xoʻp, bu narsaning nomi oʻzi nima? Bu narsaning nomi Connector deb ataladi."
F0_IN = 0.24                    # "bu narsaning"
F0_SLOT = 0.78                  # "nomi"          the dashed name slot
F0_Q = 1.18                     # "nima"          an orange "?" wobbles in
F0_NAME = 2.30                  # "Connector"     the slot fills: plug + "Connector"
F0_OK = 3.06                    # "ataladi"
# "Misol uchun olaylik, bizda qanaqadir bitta Notion'imiz bor, va oʻsha Notion'imizda biz ssenariy yozganmiz-da."
P1_PILL = 3.80                  # "Misol"         the "Connector" pill at the top of the page
P1_NWIN = 4.66                  # "bizda"         the Notion window
P1_NOTION = 5.62                # "Notion'imiz"   its mark pops in the title bar
P1_PAGE = 6.70                  # "oʻsha Notion'imizda"  the page row lights
P1_TITLE = (8.40, 8.80)         # "ssenariy"      the title types
P1_LINES = 8.80                 # "yozganmiz-da"  seven lines write in
# "Oʻsha ssenariyni qaytatdan Claude'ga berish uchun copy qiladi-da."
P1_CLAUDE = 10.78               # "Claude'ga"     the claude.ai window
P1_ARROW = 11.20                # "berish"        a dashed arrow Notion -> Claude
P1_COPY1 = 11.72                # "copy"          a "Copy" chip on the arrow
# "99 % odam oʻsha Notion'dagi hamma ssenariyni oʻzi copy qiladi-da, yaʼni nusxa qilib olib, qaytib kelib Claude'ning chatini
#  ochib, chat ochib, unga oʻshani paste qiladi, yaʼni qaytib yuklaydi-da."
P1_99 = 12.48                   # "toʻqson toʻqqiz foiz odam"
P1_CUR = 14.00                  # your cursor comes in
P1_DRAG = (14.95, 16.39)        # "hamma ssenariyni"   the selection sweeps
P1_COPY = 16.73                 # "copy"          Copy tooltip, 1 qadam
P1_LIFT = 17.83                 # "nusxa qilib olib"   a paper copy lifts to the cursor
P1_CARRY = (18.75, 19.35)       # "qaytib kelib"  cursor + paper over to Claude
P1_OPEN = 19.69                 # "chatini ochib" click: the window lights, 2 qadam
P1_NEW = 20.62                  # "chat ochib"    New chat, 3 qadam
P1_COMP = 21.10                 # "unga"          click in the composer
P1_PASTE = 21.61                # "paste"         Paste tooltip, the paper drops in as "Pasted", 4 qadam
P1_SEND = 22.25                 # "qaytib yuklaydi-da"  Send, 5 qadam
STEPS_AT = [P1_COPY, P1_OPEN, P1_NEW, P1_PASTE, P1_SEND]
# "Va shunaqa qilib oʻzi xuddi bir dostavshikka oʻxshab qoladi,"
F1_IN = 23.15                   # "Va shunaqa"
F1_SIZ = 23.71                  # "oʻzi"
F1_EQ = 24.55                   # "dostavshikka"
# "yaʼni kuryerga oʻxshab bu app'dan bu app'ga, yaʼni bu dasturdan Claude'ga, sunʼiy intellektga qaytib olib kelib beradi."
P2_KUR = 25.87                  # "kuryerga"      the courier + "Kuryer"
P2_A = 27.35                    # "app'dan"       Notion lands left
P2_B = 28.09                    # "app'ga"        Claude lands right
P2_NRING = 28.85                # "dasturdan"     Notion rings
P2_CRING = 30.05                # "Claude'ga"     Claude rings
DROPS = [28.42, 30.60, 32.40]   # parcels delivered: "app'ga", "intellektga", "beradi" ("N marta")
PICKS = [27.78, 29.02, 31.70]   # picked up at Notion ("olib")
# the courier's x along the road (t, x): mid -> Notion -> Claude, three round trips, back to the middle
N_X, C_X, ROAD_Y = 640, 3200, 980
NS, CS = N_X + 620, C_X - 620   # where the courier stops beside each app
COUR_PATH = [(25.87, 1920), (27.35, 1920), (27.74, NS), (27.86, NS), (28.40, CS),
             (28.52, CS), (28.98, NS), (29.48, NS), (30.05, CS),
             (31.10, CS), (31.62, NS), (31.82, NS), (32.36, CS),
             (32.70, CS), (33.30, 1920)]
# "Va biz xuddi oʻshanaqa narsalarni, bitta Notion'imiz, balki boshqa hamma platformalarni toʻgʻridan-toʻgʻri bir-biriga ulab
#  qoʻysa boʻladi. Connector'lar yordamida."
P2_NOTION = 34.91               # "Notion'imiz"   Notion rings
P2_HUB = 35.80                  # "balki"         the page glides into the hub
APP_T = [36.13, 36.33, 36.55, 36.80, 37.05]      # "boshqa hamma platformalarni"  Drive, Google, Excel, Instagram, YouTube
P2_LINES = 37.70                # "toʻgʻridan-toʻgʻri"   straight dashed lines; the courier leaves
P2_ORANGE = 38.27               # "bir-biriga"    the lines go orange
P2_ULAB = 38.65                 # "ulab"          a ring round Claude
P2_PLUGS = 39.83                # "Connector'lar" a plug on every line, "N ta Connector"
P2_OK = 40.33                   # "yordamida"     ✓ wave, the chip turns green

MOVES = [(B1[0], B1[0] + TIN, 8), (B1[1] - TOUT, B1[1], 8), (B2[0], B2[0] + TIN, 8),
         (P1_CUR, P1_DRAG[1] + 0.1, 4), (P1_LIFT, P1_CARRY[1] + 0.05, 4), (P1_OPEN + 0.4, P1_SEND + 0.1, 4),
         (P2_A, 33.30, 4), (P2_HUB, P2_HUB + 0.85, 6)]
ACTIVE_FROM = F0_IN

SFX = [  # (time, kind, peak dB, pan)   ~1 per second
    (F0_IN + 0.04, "pop", -31, 0.5), (F0_Q, "pop", -31, 0.5), (F0_NAME + 0.04, "thump", -29, 0.5), (F0_OK, "ding", -30, 0.5),
    (B1[0] + 0.05, "swish", -30, 0.0), (P1_NWIN, "pop", -31, -0.5), (P1_NOTION, "pop", -31, -0.6),
    (P1_LINES + 0.05, "tick", -34, -0.5), (P1_CLAUDE, "pop", -31, 0.5), (P1_COPY1, "pop", -32, 0.0), (P1_99, "tick", -33, -0.4),
    (P1_COPY, "click", -27, -0.3), (P1_COPY + 0.06, "tick", -34, 0.4), (P1_LIFT + 0.05, "pop", -32, -0.3),
    (P1_OPEN, "click", -27, 0.4), (P1_NEW, "click", -27, 0.3), (P1_NEW + 0.06, "tick", -34, 0.4),
    (P1_COMP, "click", -28, 0.4), (P1_PASTE + 0.12, "pop", -31, 0.4), (P1_SEND, "click", -27, 0.5),
    (B1[1] - TOUT, "swish", -31, 0.0),
    (F1_IN, "swish", -32, -0.5), (F1_SIZ, "pop", -31, -0.5), (F1_EQ + 0.04, "thump", -29, -0.5),
    (B2[0] + 0.05, "swish", -30, 0.0), (P2_KUR, "pop", -31, 0.0), (P2_A, "pop", -31, -0.6), (P2_B, "pop", -31, 0.6)] + [
    (td + 0.02, "pop", -31, 0.6) for td in DROPS] + [
    (P2_CRING, "tick", -34, 0.6), (P2_NOTION, "tick", -34, -0.6),
    (P2_HUB, "swish", -31, 0.0)] + [(ta, "pop", -32, -0.5 if i < 2 else 0.5) for i, ta in enumerate(APP_T) if i in (0, 2, 4)] + [
    (P2_LINES + 0.05, "tick", -34, 0.0), (P2_ULAB, "click", -28, 0.0), (P2_PLUGS + 0.04, "thump", -29, 0.0),
    (P2_PLUGS + 0.3, "tick", -34, 0.0), (P2_OK + 0.1, "ding", -29, 0.0)]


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


def tooltip(c, x, y, label, draw_icon, k):
    """a dark tooltip (Copy / Paste) whose left end sits at (x, y)"""
    if k <= 0.002:
        return
    size = 56
    w = tw(label, "uisb", size) + 170
    h = 120
    c.save()
    c.translate(x, y + (1 - ease_out_quart(k)) * 24)
    if k < 0.999:
        c.saveLayerAlpha(None, int(255 * smooth(k * 1.5)))
    soft_shadow(c, 0, -h / 2, w, h, 26, a=0.2, sigma=20, dy=8)
    c.drawRRect(rrect(0, -h / 2, w, h, 26), paint(INK))
    draw_icon(c, 66, 0, 70, WHITE)
    text(c, label, 120, size * 0.36, "uisb", size, WHITE)
    if k < 0.999:
        c.restore()
    c.restore()


def topic_pill(c, cx, cy, lit=0.0, a=1.0):
    """the page's top pill: (plug) Connector; lit when the plugs land"""
    size, h, pad = 66, 150, 60
    lw = tw("Connector", "uisb", size)
    w = pad + 96 + lw + pad
    x = cx - w / 2
    soft_shadow(c, x, cy - h / 2, w, h, h / 2, a=0.12 * a, sigma=26, dy=10)
    c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), paint(mix(WHITE, PEACH, lit * 0.7), a))
    c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), stroke(mix(HAIR, ACCENT, lit), 3 + 3 * lit, a))
    plug_icon(c, x + pad + 38, cy - 4, 86, ACCENT, a)
    text(c, "Connector", x + pad + 96, cy + size * 0.36, "uisb", size, INK, a)


def steps_chip(c, cx, cy, n, t, a=1.0):
    """1.1cc's 'Siz: N qadam' (user icon); the number bumps when it changes"""
    sc = 1 + max([bump(t, tt, 0.08, 0.3) for tt in STEPS_AT] + [0])
    c.save()
    c.translate(cx, cy)
    c.scale(sc, sc)
    chip(c, 0, 0, f"Siz: {n} qadam", 72, INK, WHITE, "user", a=a)
    c.restore()


def paper(c, cx, cy, w, a=1.0):
    """a paper copy of the Notion page: white sheet, a dark title bar, five lines"""
    if a <= 0.002:
        return
    h = w * 0.74
    x, y = cx - w / 2, cy - h / 2
    soft_shadow(c, x, y, w, h, w * 0.06, a=0.22 * a, sigma=w * 0.08, dy=w * 0.04)
    c.drawRRect(rrect(x, y, w, h, w * 0.06), paint(WHITE, a))
    c.drawRRect(rrect(x, y, w, h, w * 0.06), stroke(HAIR, max(2.0, w * 0.01), a))
    c.drawRRect(rrect(x + w * 0.1, y + h * 0.14, w * 0.5, h * 0.12, h * 0.06), paint((70, 68, 62), a))
    for j, f in enumerate((0.8, 0.72, 0.78, 0.6, 0.7)):
        c.drawRRect(rrect(x + w * 0.1, y + h * (0.38 + j * 0.115), w * f * 0.85, h * 0.06, h * 0.03), paint(BAR_GREY, a))


# ---------------------------------------------------------------- F0: the name card (right of the head)
FC_X, FC_Y, FC_W, FC_H = 2560, 400, 1160, 500


def f0_card(c, t):
    if not (F0_IN <= t < B1[0] + TIN):
        return

    def fn(cc):
        card(cc, FC_W, FC_H)
        text(cc, "Nomi", 74, 132, "uisb", 64, GREY)
        sx, sy, sw, sh = 70, 196, FC_W - 140, 240
        fill = ease_in_out(clamp((t - F0_NAME) / 0.4))
        a, r, _ = enter(t, F0_SLOT - 0.04, 0.5)
        if a > 0:
            if fill < 1:
                dashed_rrect(cc, sx, sy + r, sw, sh, 60, ACCENT, 6, a * (1 - fill))
            if fill > 0:
                cc.drawRRect(rrect(sx, sy, sw, sh, 60), paint(WHITE, fill))
                cc.drawRRect(rrect(sx, sy, sw, sh, 60), stroke(ACCENT, 5, fill))
        qa = smooth((t - F0_Q) / 0.25) * (1 - fill)
        if qa > 0.002:
            dt = t - F0_Q
            cc.save()
            cc.translate(sx + sw / 2, sy + sh / 2)
            cc.rotate(math.sin(dt * 14) * 12 * math.exp(-dt * 4))
            s = lerp(1.3, 1.0, ease_out_quart(clamp(dt / 0.3)))
            cc.scale(s, s)
            cc.drawCircle(0, 0, 82, paint(ACCENT, qa))
            ctext(cc, "?", 0, 44, "serif", 124, WHITE, qa)
            cc.restore()
        na, nr, _ = enter(t, F0_NAME, 0.55)
        if na > 0:
            plug_icon(cc, sx + 140, sy + sh / 2 - 8 + nr, 130, ACCENT, na)
            text(cc, "Connector", sx + 250, sy + sh / 2 + 50 + nr, "serif", 140, INK, na)
        done_disc(cc, FC_W - 95, 108, 56, clamp((t - F0_OK) / 0.3))
    shown(c, t, F0_IN, None, FC_X, FC_Y, FC_W, FC_H, fn)


# ---------------------------------------------------------------- B1: the manual way (Notion -> you -> claude.ai)
NW = (200, 420, 1520, 1260)      # the Notion window (x, y, w, h)
CW = (2120, 420, 1520, 1260)     # the claude.ai window
N_SIDE = 400
N_GREY = (247, 247, 245)
N_INK = (55, 53, 47)
T_X, T_BASE, T_SIZE = N_SIDE + 80, 450, 104          # the page title (local)
LINE_W = [960, 900, 980, 760, 940, 880, 620]
LINE_Y0, LINE_DY, LINE_H = 560, 88, 34
SCRIPT_RING = 9.62               # "Oʻsha ssenariyni"   the page outlined in orange for a moment
C_RAIL = 150
COMP = (210, 830, 1250, 360)     # the composer (local)
TILE = (50, 40, 420, 260)        # the "PASTED" card inside the composer (local to it)
PILL_XY = (1920, 240)
CHIP99_XY = (960, 1900)
STEPS_XY = (2880, 1900)
ARROW = ((1745, 1050), (2095, 1050))


def title_w():
    return tw("Ssenariy", "bold", T_SIZE)


def sel_rows():
    """(x, y_centre, width) of the title and the seven lines, page coords"""
    x0, y0 = NW[0] + T_X, NW[1]
    rows = [(x0, y0 + T_BASE - T_SIZE * 0.36, title_w())]
    for i, lw in enumerate(LINE_W):
        rows.append((x0, y0 + LINE_Y0 + i * LINE_DY + LINE_H / 2, lw))
    return rows


def sel_k(t):
    return clamp((t - P1_DRAG[0]) / (P1_DRAG[1] - P1_DRAG[0]))


def sel_head(s):
    rows = sel_rows()
    j = min(len(rows) - 1, int(s * len(rows)))
    f = clamp(s * len(rows) - j)
    x, y, w = rows[j]
    return x + w * f, y


C_CHAT = (CW[0] + 830, CW[1] + 620)                  # a click in Claude's chat
C_NEW = (CW[0] + C_RAIL / 2, CW[1] + 230)            # the rail's New chat (+)
C_COMP = (CW[0] + COMP[0] + 780, CW[1] + COMP[1] + 110)
C_SEND = (CW[0] + COMP[0] + COMP[2] - 96, CW[1] + COMP[1] + COMP[3] - 76)
TILE_C = (CW[0] + COMP[0] + TILE[0] + TILE[2] / 2, CW[1] + COMP[1] + TILE[1] + TILE[3] / 2)
PAPER_OFF = (170, 150)
PAPER_W = 300


def cursor_xy(t):
    if t < P1_DRAG[0]:
        return glide(t, [(P1_CUR, 1560, 1590), (P1_DRAG[0] - 0.02, *sel_head(0.0))], 0.06)
    if t < P1_DRAG[1]:
        return sel_head(sel_k(t))
    e = sel_head(1.0)
    return glide(t, [(P1_DRAG[1], *e), (P1_CARRY[0], *e), (P1_CARRY[1], *C_CHAT), (P1_NEW - 0.45, *C_CHAT),
                     (P1_NEW - 0.05, *C_NEW), (P1_COMP - 0.36, *C_NEW), (P1_COMP - 0.04, *C_COMP),
                     (P1_SEND - 0.38, *C_COMP), (P1_SEND - 0.04, *C_SEND)], 0.1)


def notion_window(c, t):
    x, y, w, h = NW
    c.save()
    c.translate(x, y)
    win_shadow(c, w, h)
    c.drawRRect(rrect(0, 0, w, h, 30), paint(WHITE))
    c.save()
    c.clipRRect(rrect(0, 0, w, h, 30), True)
    # the sidebar: the Notion mark, three pages
    c.drawRect(skia.Rect.MakeXYWH(0, 0, N_SIDE, h), paint(N_GREY))
    c.drawLine(N_SIDE, 0, N_SIDE, h, stroke(HAIR, 3))
    km = show_k(t, P1_NOTION - 0.04, None, 0.3)
    c.drawRRect(rrect(60, 70, 230, 40, 20), paint(SKEL, 1 - km))
    if km > 0:
        pop_in(c, 0, 0, km, lambda cc: (draw_sprite(cc, "notion", 92, 92, 84, shadow=False),
                                        text(cc, "Notion", 150, 114, "uisb", 58, N_INK)))
    typed = typed_at("Ssenariy", t, *P1_TITLE)
    lit = smooth((t - P1_PAGE) / 0.25)
    for j, ry in enumerate((250, 345, 440)):
        if j == 0:
            c.drawRRect(rrect(22, ry - 42, N_SIDE - 44, 84, 18), paint((234, 233, 229), lit))
        icon(c, "file-text", 70, ry, 50, mix(GREY, N_INK, lit if j == 0 else 0), sw=2.0)
        if j == 0 and typed:
            text(c, typed, 112, ry + 19, "ui", 52, N_INK)
        else:
            c.drawRRect(rrect(112, ry - 15, [180, 210, 160][j], 30, 15), paint(SKEL))
    # the page: the selection under the title and the lines, the page icon, the title typing, the lines writing in
    s = sel_k(t)
    if s > 0:
        rows = sel_rows()
        n = len(rows)
        for j, (rx, ry, rw) in enumerate(rows):
            f = clamp(s * n - j)
            if f <= 0:
                continue
            hh = 128 if j == 0 else 70
            c.drawRect(skia.Rect.MakeXYWH(rx - x - 12, ry - y - hh / 2, (rw + 24) * f, hh), paint(PEACH))
    icon(c, "file-text", T_X + 50, 250, 120, N_INK, sw=1.6)
    if typed:
        text(c, typed, T_X, T_BASE, "bold", T_SIZE, N_INK)
    if P1_PAGE <= t < P1_TITLE[1] + 0.5 and int((t - P1_PAGE) * 2.4) % 2 == 0:
        c.drawRect(skia.Rect.MakeXYWH(T_X + (tw(typed, "bold", T_SIZE) + 8 if typed else 0), T_BASE - T_SIZE * 0.8, 7, T_SIZE * 0.95),
                   paint(N_INK))
    for i, lw in enumerate(LINE_W):
        k = clamp((t - P1_LINES - i * 0.07) / 0.3)
        if k > 0:
            c.drawRRect(rrect(T_X, LINE_Y0 + i * LINE_DY, lw * ease_out(k), LINE_H, LINE_H / 2), paint(SKEL))
    c.restore()
    c.drawRRect(rrect(0, 0, w, h, 30), stroke(HAIR, 3))
    # "oʻsha ssenariyni": the page outlined for a moment
    rk = show_k(t, SCRIPT_RING, SCRIPT_RING + 1.1, 0.3, 0.4)
    if rk > 0:
        p = skia.Path()
        p.addRRect(rrect(T_X - 50, 150, w - T_X + 10, 1060, 36))
        draw_on(c, p, stroke(ACCENT, 9, rk), ease_in_out(clamp((t - SCRIPT_RING) / 0.45)))
    c.restore()
    ring_burst(c, x + 92, y + 92, t, P1_NOTION + 0.05, 60, 150, ACCENT, 0.4)


def my_composer(c, x, y, w, h, t, pasted, press=1.0):
    soft_shadow(c, x, y, w, h, 44, a=0.10, sigma=40, dy=18)
    c.drawRRect(rrect(x, y, w, h, 44), paint(WHITE))
    c.drawRRect(rrect(x, y, w, h, 44), stroke(HAIR, 3))
    if pasted < 1:
        text(c, "Claudeʼga yozing", x + 60, y + 104, "ui", 64, (172, 168, 160), 1 - smooth(pasted * 2))
    if pasted > 0:
        tx, ty, tw_, th = TILE

        def tile(cc):
            cc.drawRRect(rrect(-tw_ / 2, -th / 2, tw_, th, 26), paint(CREAM_2))
            cc.drawRRect(rrect(-tw_ / 2, -th / 2, tw_, th, 26), stroke(HAIR, 3))
            for j, f in enumerate((0.78, 0.66, 0.72)):
                cc.drawRRect(rrect(-tw_ / 2 + 36, -th / 2 + 34 + j * 46, (tw_ - 72) * f, 22, 11), paint(BAR_GREY))
            cc.drawRRect(rrect(-tw_ / 2 + 30, th / 2 - 92, tw(("PASTED"), "uisb", 52) + 44, 70, 18), paint(WHITE))
            cc.drawRRect(rrect(-tw_ / 2 + 30, th / 2 - 92, tw(("PASTED"), "uisb", 52) + 44, 70, 18), stroke(HAIR, 2))
            text(cc, "PASTED", -tw_ / 2 + 52, th / 2 - 38, "uisb", 52, GREY)
        pop_in(c, x + tx + tw_ / 2, y + ty + th / 2, pasted, tile)
    by = y + h - 76
    label = "Opus 5.5"
    cw = tw(label, "uisb", 50) + 70
    c.drawRRect(rrect(x + w - cw - 190, by - 42, cw, 84, 26), paint(CREAM_2))
    ctext(c, label, x + w - cw / 2 - 190, by + 18, "uisb", 50, INK)
    send_button(c, x + w - 96, by, press)


def claude_window(c, t):
    x, y, w, h = CW
    c.save()
    c.translate(x, y)
    win_shadow(c, w, h)
    c.drawRRect(rrect(0, 0, w, h, 30), paint(PAGE))
    c.save()
    c.clipRRect(rrect(0, 0, w, h, 30), True)
    # the rail: logo, New chat, chats, projects
    c.drawRect(skia.Rect.MakeXYWH(0, 0, C_RAIL, h), paint(CREAM_2))
    c.drawLine(C_RAIL, 0, C_RAIL, h, stroke(HAIR, 3))
    draw_sprite(c, "claude", C_RAIL / 2, 100, 74, shadow=False)
    pr = press_at(t, [P1_NEW])
    c.save()
    c.translate(C_RAIL / 2, 230)
    c.scale(pr, pr)
    c.drawCircle(0, 0, 46, paint(ACCENT))
    c.drawLine(-19, 0, 19, 0, stroke(WHITE, 7))
    c.drawLine(0, -19, 0, 19, stroke(WHITE, 7))
    c.restore()
    icon(c, "message-circle", C_RAIL / 2, 360, 62, GREY)
    icon(c, "layout-template", C_RAIL / 2, 470, 62, GREY)
    # the chat: an old thread until New chat, then the empty greeting
    mx = C_RAIL + (w - C_RAIL) / 2
    old = 1 - smooth((t - P1_NEW) / 0.25)
    if old > 0:
        c.drawRRect(rrect(w - 640, 110, 560, 120, 40), paint(CREAM_2, old))
        c.drawRRect(rrect(w - 590, 155, 400, 30, 15), paint(BAR_GREY, old))
        draw_sprite(c, "claude", C_RAIL + 110, 320, 64, old, shadow=False)
        for j, lw in enumerate((980, 900, 1040, 640)):
            c.drawRRect(rrect(C_RAIL + 90, 390 + j * 70, lw, 30, 15), paint(SKEL, old))
    gk = show_k(t, P1_NEW + 0.08, None, 0.35)
    if gk > 0:
        pop_in(c, mx, 470, gk, lambda cc: (draw_sprite(cc, "claude", 0, -40, 130, shadow=False),
                                           cc.drawRRect(rrect(-300, 70, 600, 56, 28), paint(SKEL))))
    pasted = smooth((t - P1_PASTE - 0.3) / 0.2)
    cx_, cy_, cw_, ch_ = COMP
    my_composer(c, cx_, cy_, cw_, ch_, t, pasted, press_at(t, [P1_SEND]))
    c.restore()
    lit = smooth((t - P1_OPEN) / 0.25)
    c.drawRRect(rrect(0, 0, w, h, 30), stroke(mix(HAIR, ACCENT, lit), 3 + 7 * lit))
    c.restore()


def dashed_arrow(c, p0, p1, k, rgb=MUTED, sw=10, head=34):
    if k <= 0:
        return
    e = ease_out(k)
    (x0, y0), (x1, y1) = p0, p1
    xe, ye = lerp(x0, x1, e), lerp(y0, y1, e)
    pnt = stroke(rgb, sw)
    pnt.setPathEffect(skia.DashPathEffect.Make([30, 20], 0))
    c.drawLine(x0, y0, xe, ye, pnt)
    ha = smooth((k - 0.5) * 3)
    if ha > 0:
        d = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / d, (y1 - y0) / d
        p = skia.Path()
        p.moveTo(xe - ux * head - uy * head * 0.7, ye - uy * head + ux * head * 0.7)
        p.lineTo(xe, ye)
        p.lineTo(xe - ux * head + uy * head * 0.7, ye - uy * head - ux * head * 0.7)
        c.drawPath(p, stroke(rgb, sw, ha))


def s_manual(c, t):
    page(c)
    put(c, t, P1_PILL, *PILL_XY, lambda cc: topic_pill(cc, 0, 0), 0.5)
    nx, ny = NW[0] + NW[2] / 2, NW[1] + NW[3] / 2
    put_abs(c, t, P1_NWIN, nx, ny, lambda cc: notion_window(cc, t), 0.6)
    cx_, cy_ = CW[0] + CW[2] / 2, CW[1] + CW[3] / 2
    put_abs(c, t, P1_CLAUDE, cx_, cy_, lambda cc: claude_window(cc, t), 0.6)
    ring_burst(c, CW[0] + C_RAIL / 2, CW[1] + 100, t, P1_CLAUDE + 0.3, 50, 140, ACCENT, 0.4)
    dashed_arrow(c, *ARROW, clamp((t - P1_ARROW) / 0.4))
    put(c, t, P1_COPY1, 1920, 935, lambda cc: icon_chip(cc, 0, 0, "Copy", 56, copy_icon), 0.5)
    # 99 % odam (the number rolls)
    n99 = int(round(roll(0, 99, t, P1_99 + 0.1, 0.75)))
    put(c, t, P1_99, *CHIP99_XY, lambda cc: chip(cc, 0, 0, f"{n99} % odam", 72, INK, WHITE, "users"), 0.5)
    # Siz: N qadam
    n = sum(1 for tt in STEPS_AT if t >= tt)
    put(c, t, P1_COPY - 0.04, *STEPS_XY, lambda cc: steps_chip(cc, 0, 0, max(1, n), t), 0.5)
    # the cursor, the tooltips, the paper copy it carries
    if t < P1_CUR:
        return
    x, y = cursor_xy(t)
    ex, ey = sel_head(1.0)
    tooltip(c, ex + 70, ey - 150, "Copy", copy_icon, show_k(t, P1_COPY, P1_COPY + 0.85, 0.25, 0.3))
    tooltip(c, C_COMP[0] + 70, C_COMP[1] - 150, "Paste", clip_icon, show_k(t, P1_PASTE, P1_PASTE + 0.45, 0.25, 0.25))
    ring_burst(c, x, y, t, P1_COPY, 30, 120, ACCENT, 0.35)
    for tc in (P1_OPEN, P1_NEW, P1_COMP, P1_SEND):
        ring_burst(c, x, y, t, tc, 30, 120, ACCENT, 0.35)
    hand = (x + PAPER_OFF[0], y + PAPER_OFF[1])
    lift0 = (NW[0] + NW[2] * 0.6, NW[1] + NW[3] * 0.55)
    if P1_LIFT <= t < P1_LIFT + 0.45:
        e = ease_in_out((t - P1_LIFT) / 0.45)
        paper(c, lerp(lift0[0], hand[0], e), lerp(lift0[1], hand[1], e) - math.sin(math.pi * e) * 160, lerp(560, PAPER_W, e))
    elif P1_LIFT + 0.45 <= t < P1_PASTE:
        paper(c, *hand, PAPER_W)
    elif P1_PASTE <= t < P1_PASTE + 0.35:
        e = ease_in_out((t - P1_PASTE) / 0.35)
        paper(c, lerp(hand[0], TILE_C[0], e), lerp(hand[1], TILE_C[1], e) - math.sin(math.pi * e) * 90, lerp(PAPER_W, 420, e),
              1 - smooth((e - 0.75) / 0.25))
    down = [P1_DRAG[0]] + [P1_COPY, P1_OPEN, P1_NEW, P1_COMP, P1_SEND]
    pr = press_at(t, down)
    if P1_DRAG[0] <= t < P1_DRAG[1] + 0.05:
        pr = 0.9
    draw_cursor(c, x, y, 8.6, smooth((t - P1_CUR) / 0.25), pr)


# ---------------------------------------------------------------- F1: you become a delivery man (left of the head)
FL_X, FL_Y, FL_W, FL_H = 200, 400, 1180, 520


def siz_tile(c):
    soft_shadow(c, -150, -170, 300, 340, 50, a=0.14, sigma=26, dy=12)
    c.drawRRect(rrect(-150, -170, 300, 340, 50), paint(WHITE))
    c.drawRRect(rrect(-150, -170, 300, 340, 50), stroke(HAIR, 3))
    icon(c, "user", 0, -40, 160, INK, sw=1.8)
    ctext(c, "Siz", 0, 120, "uisb", 70, INK)


def f1_card(c, t):
    if not (F1_IN <= t < B2[0] + TIN):
        return

    def fn(cc):
        card(cc, FL_W, FL_H)
        a, r, _ = enter(t, F1_SIZ - 0.04, 0.55)
        if a > 0:
            at(cc, 250, 260 + r, 1.0, siz_tile, a)
        ea, er, _ = enter(t, F1_EQ - 0.04, 0.55)
        if ea > 0:
            ctext(cc, "=", 515, 330 + er, "serif", 200, ACCENT, ea)
            parcel(cc, 860, 215 + er, 250, ea)
            ctext(cc, "Dostavshik", 860, 455 + er, "serif", 100, INK, ea)
    shown(c, t, F1_IN, None, FL_X, FL_Y, FL_W, FL_H, fn)


# ---------------------------------------------------------------- B2: the courier, then the Connector hub
HUB = (1920, 1040)
SLOTS_XY = [(620, 540), (620, 1060), (620, 1580), (3220, 540), (3220, 1060), (3220, 1580)]
LOGOS = ["notion", "drive", "google", "excel", "instagram", "youtube"]
LOGO_SZ = [300, 330, 300, 320, 320, 340]
N_SZ, C_SZ = 660, 680
MARTA_XY = (1920, 1640)
PILE_XY = [(C_X - 240, 1480), (C_X, 1480), (C_X + 240, 1480)]   # the delivered parcels, under Claude
CR = 225                         # the courier's radius
COUNT_XY = (1920, 1480)
COUR_END = (1920, 1690)


def hub_k(t):
    return ease_in_out(clamp((t - P2_HUB) / 0.85))


def courier_xy(t):
    x, y = glide(t, [(tt, xx, ROAD_Y) for tt, xx in COUR_PATH], 0.035)
    k = hub_k(t)
    return lerp(x, COUR_END[0], k), lerp(y, COUR_END[1], k)


def hand_xy(t):
    x, y = courier_xy(t)
    s = lerp(1.0, 0.75, hub_k(t))
    return x + CR * 0.82 * s, y + CR * 0.62 * s


def carrying(t):
    for tp, td in zip(PICKS, DROPS):
        if tp <= t < td - 0.05:
            return True
    return False


def courier(c, x, y, s, a, tag_a):
    if a <= 0.002:
        return
    r = CR * s
    soft_shadow(c, x - r, y - r, 2 * r, 2 * r, r, a=0.2 * a, sigma=34 * s, dy=16 * s)
    c.drawCircle(x, y, r, paint(WHITE, a))
    c.drawCircle(x, y, r, stroke(HAIR, 4, a))
    icon(c, "user", x, y - 8 * s, 230 * s, INK, a, sw=1.7)
    if tag_a > 0.002:
        w = tw("Kuryer", "uisb", 68) + 110
        c.drawRRect(rrect(x - w / 2, y + r + 34, w, 118, 59), paint(INK, tag_a * a))
        ctext(c, "Kuryer", x, y + r + 34 + 84, "uisb", 68, WHITE, tag_a * a)


def marta_chip(c, t, a=1.0):
    n = sum(1 for td in DROPS if t >= td + 0.25)
    sc = 1 + max([bump(t, td + 0.25, 0.08, 0.3) for td in DROPS] + [0])
    c.save()
    c.scale(sc, sc)
    icon_chip(c, 0, 0, f"{n} marta", 84, lambda cc, x, y, s, rgb, aa: parcel(cc, x, y, s * 0.9, aa), a=a)
    c.restore()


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


def dot_on_line(c, t, i, p0, p1):
    """a dot that runs down the line into Claude every 1.4 s"""
    ph = (t - P2_ORANGE - 0.45 - i * 0.2) / 1.4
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


def plug_joint(c, cx, cy, k, done):
    if k <= 0:
        return
    s = lerp(1.3, 1.0, ease_out_quart(k))
    a = smooth(k * 2)
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    soft_shadow(c, -66, -66, 132, 132, 66, a=0.16 * a, sigma=18, dy=8)
    c.drawCircle(0, 0, 66, paint(WHITE, a))
    c.drawCircle(0, 0, 66, stroke(ACCENT, 6, a))
    plug_icon(c, 0, -4, 86, ACCENT, a)
    c.restore()
    done_disc(c, cx + 58, cy - 58, 32, done)


def connector_chip(c, t, a=1.0):
    n = sum(1 for i in range(6) if t >= P2_PLUGS + i * 0.07)
    done = clamp((t - P2_OK - 0.1) / 0.3)
    sc = 1 + max([bump(t, P2_PLUGS + i * 0.07, 0.06, 0.3) for i in range(6)] + [0])
    c.save()
    c.scale(sc, sc)
    w = icon_chip(c, 0, 0, f"{n} ta Connector", 84, plug_icon, mix(INK, GREEN, done), mix(WHITE, (236, 246, 239), done),
                  mix(HAIR, GREEN, done), a)
    done_disc(c, w / 2 - 4, -78, 44, done, a)
    c.restore()


def s_courier(c, t):
    page(c)
    put(c, t, B2[0] + 0.35, *PILL_XY, lambda cc: topic_pill(cc, 0, 0, smooth((t - P2_PLUGS) / 0.3)), 0.5)
    k = hub_k(t)
    # the road between the two apps (fades as the hub forms)
    ra = smooth((t - P2_A) / 0.4) * (1 - smooth(k * 1.6))
    if ra > 0:
        road = stroke(BAR_GREY, 10, ra)
        road.setPathEffect(skia.DashPathEffect.Make([34, 26], 0))
        c.drawLine(N_X + N_SZ / 2 + 40, ROAD_Y, C_X - C_SZ / 2 - 40, ROAD_Y, road)
    # the hub's straight lines: dashed on "toʻgʻridan-toʻgʻri", orange on "bir-biriga", dots running into Claude
    dash = stroke(MUTED, 8)
    dash.setPathEffect(skia.DashPathEffect.Make([28, 22], 0))
    ends = [line_ends(i) for i in range(6)]
    for i, (p0, p1) in enumerate(ends):
        part_line(c, p0, p1, clamp((t - P2_LINES - i * 0.05) / 0.5), dash)
        part_line(c, p0, p1, clamp((t - P2_ORANGE - i * 0.07) / 0.4), stroke(ACCENT, 12))
        if t >= P2_ORANGE + 0.45:
            dot_on_line(c, t, i, p0, p1)
    # Notion and Claude: the two ends of the road, then gliding into the hub
    nxy = (lerp(N_X, SLOTS_XY[0][0], k), lerp(ROAD_Y, SLOTS_XY[0][1], k))
    cxy = (lerp(C_X, HUB[0], k), lerp(ROAD_Y, HUB[1], k))
    put(c, t, P2_A - 0.04, *nxy, sprite_at("notion", lerp(N_SZ, LOGO_SZ[0], k)), 0.5)
    pulse = 1 + max([bump(t, td + 0.25, 0.07, 0.3) for td in DROPS] + [0])
    put(c, t, P2_B - 0.04, *cxy, sprite_at("claude", lerp(C_SZ, 460, k) * pulse), 0.5)
    for tr in (P2_A + 0.05, P2_NRING, P2_NOTION):
        ring_burst(c, nxy[0], nxy[1], t, tr, 170, 280, ACCENT, 0.4)
    for tr in [P2_B + 0.05, P2_CRING] + [td + 0.25 for td in DROPS]:
        ring_burst(c, cxy[0], cxy[1], t, tr, 190, 300, ACCENT, 0.4)
    ring_burst(c, HUB[0], HUB[1], t, P2_ULAB, 250, 380, ACCENT, 0.5)
    # the other platforms land in their slots
    for i, ta in enumerate(APP_T):
        sx, sy = SLOTS_XY[i + 1]
        put(c, t, ta - 0.04, sx, sy, sprite_at(LOGOS[i + 1], LOGO_SZ[i + 1]), 0.5)
        ring_burst(c, sx, sy, t, ta + 0.05, 160, 260, ACCENT, 0.4)
    # the plugs on "Connector'lar", the ✓ on "yordamida"
    for i, (p0, p1) in enumerate(ends):
        mx_, my_ = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
        plug_joint(c, mx_, my_, clamp((t - P2_PLUGS - i * 0.07) / 0.3), clamp((t - P2_OK - i * 0.05) / 0.3))
    # the courier: lands in the middle, three trips, steps down and leaves on "toʻgʻridan-toʻgʻri"
    if t >= P2_KUR:
        x, y = courier_xy(t)
        s = lerp(1.0, 0.75, k)
        a, rise, _ = enter(t, P2_KUR, 0.6)
        out = clamp((t - P2_LINES) / 0.45)
        a *= 1 - smooth(out)
        y += rise + ease_in(out) * 40
        courier(c, x, y, s, a, 1 - smooth(k * 1.5))
        if carrying(t):
            hx, hy = hand_xy(t)
            parcel(c, hx, hy + rise, 230 * s, a)
    # parcels: picked up at Notion, delivered into Claude
    for tp, td in zip(PICKS, DROPS):
        if tp - 0.28 <= t < tp:
            e = ease_in_out((t - tp + 0.28) / 0.28)
            hx, hy = hand_xy(t)
            parcel(c, lerp(N_X, hx, e), lerp(ROAD_Y, hy, e) - math.sin(math.pi * e) * 160, lerp(140, 230, e), smooth(e * 3))
    # delivered: each parcel goes over Claude into the pile under it (fades as the hub forms)
    pile_a = 1 - smooth(k * 1.6)
    for j, td in enumerate(DROPS):
        if t < td - 0.05:
            continue
        e = ease_in_out(clamp((t - td + 0.05) / 0.3))
        p0 = hand_xy(td - 0.05)
        px, py = PILE_XY[j]
        parcel(c, lerp(p0[0], px, e), lerp(p0[1], py, e) - math.sin(math.pi * e) * 260, lerp(230, 200, e), pile_a)
    # the counters
    if t >= DROPS[0]:
        ma, mr, _ = enter(t, DROPS[0] + 0.2, 0.5)
        ma *= 1 - smooth(k * 1.6)
        if ma > 0.002:
            c.save()
            c.translate(MARTA_XY[0], MARTA_XY[1] + mr)
            marta_chip(c, t, ma)
            c.restore()
    if t >= P2_PLUGS:
        ca, cr, _ = enter(t, P2_PLUGS - 0.04, 0.5)
        c.save()
        c.translate(COUNT_XY[0], COUNT_XY[1] + cr)
        connector_chip(c, t, ca)
        c.restore()


# ---------------------------------------------------------------- frame
STRETCHES = [(B1, [(B1[0], s_manual)]),
             (B2, [(B2[0], s_courier)])]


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
