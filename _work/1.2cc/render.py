"""1.2 (sourses/claude-course/1.2.mp4, 26.66 s, 3840x2160 29.97 fps): the Claude course, Computer Use: the privacy warning.

The clusag look on the clusag kit (../clusag_kit/kit.py); 1.1cc's pieces and frame code. One jump cut at 4.14 (frame 124).

  F0  0.40-4.12    right: the "D I Q Q A T" card: "Yana bitta narsa", "!", Claude'ning oʻzi ham, "aytib oʻtgan"
  B1  4.12-end     P1 the three kinds (Tibbiy / Parol / Bank, the eyes open on "koʻrinadigan") and the three forms (Fayllar /
                   Papkalar / Rasmlar) -> an arrow to Claude, struck red: "Berib koʻrmang"
                   P2 the stack goes into Claude, six copies fly out to "?" slots: "Tarqalib ketishi mumkin", "Hech kim bilmaydi"
                   P3 Anthropic + a skeleton "ofitsial" notice; two rows struck red: "Bermanglar" (-> Anthropic), "Joylamanglar"
                   (-> an upload tray)
                   P4 "Ehtiyot boʻling": padlocks on the three kinds, the "Enable computer use" row on, ✓; held to the end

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
SRC = f"{ROOT}/sourses/claude-course/1.2.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 799
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
TIN, TOUT = 0.78, 0.55
B1 = (4.12, 999.0)              # from the jump cut (frame 124, 4.137) to the end, held: no later cut to bring the face back on

F0_IN = 0.40                    # "yana bitta narsaga"
F0_YANA = 0.50
F0_ATT = 1.22                   # "eʼtibor"
F0_CL = 1.94                    # "Claude'ning oʻzi ham"
F0_SAY = 3.38                   # "aytib oʻtgan"

S1_MED = 4.90                   # "meditsinaga bogʻliq"
S1_KEY = 7.55                   # "parolingiz"
S1_SEE1 = 8.01                  # "koʻrinadigan"        the eye opens
S1_BANK = 9.37                  # "bank schyotlaringiz"
S1_SEE2 = 10.35                 # "koʻrinadigan"
S1_UP = 11.15                   #                       the cards glide up to make room for the forms
S1_FILE = 11.61                 # "fayllarni"
S1_DIR = 12.17                  # "papkalarni"
S1_IMG = 12.77                  # "rasmlarni"
S1_CL = 13.27                   # "bunga"               Claude
S1_GLIDE = 13.00                #                       the rows glide left and shrink to make room (clear before Claude lands)
S1_GIVE = 13.93                 # "berib"               the arrow to Claude, the items lean in
S1_NO = 14.15                   # "koʻrmang"            red ✗, "Berib koʻrmang"

P2_PUSH = 14.80                 # "chunki"
S2_STACK = 15.20                # "buni"
S2_CL = 15.95                   # "oʻzi"
S2_INTO = (16.35, 16.95)        #                       the stack slides into Claude
S2_SLOTS = 16.75
S2_SPREAD = 17.15               # "tarqatvorishi"       six copies fly out
S2_MAY = 17.73                  # "mumkin"
S2_Q = 18.41                    # "hech kim"            a "?" in every slot
S2_NOBODY = 18.65               # "bilib boʻlmaydi"

P3_PUSH = 19.30                 # "Hattoki"
S3_ANT = 19.84                  # "Anthropic'ning"
S3_SAID = 20.57                 # "aytib oʻtgan"        the notice (skeleton lines, no quote)
S3_R1 = 21.08                   # "unaqa narsalarni"
S3_US = 21.78                   # "bizga"
S3_NO1 = 22.38                  # "bermanglar"
S3_R2 = 23.14                   # "unaqa narsalarni"
S3_NO2 = 23.70                  # "joylamanglar"

P4_PUSH = 24.30                 # "Shuning uchun"
S4_TITLE = 24.84                # "ehtiyot boʻlib"
S4_LOCKS = [25.10, 25.22, 25.34]
S4_ROW = 25.55                  # "bu funksiyadan"
S4_OK = 26.06                   # "foydalaning"

MOVES = [(B1[0], B1[0] + TIN, 8), (P2_PUSH, P2_PUSH + 0.6, 8), (P3_PUSH, P3_PUSH + 0.6, 8), (P4_PUSH, P4_PUSH + 0.6, 8),
         (S1_UP, S1_UP + 0.6, 6), (S1_GLIDE, S1_GLIDE + 0.6, 6), (S1_GIVE, S1_NO + 0.6, 4), (S2_INTO[0], S2_INTO[1], 6), (S2_SPREAD, S2_SPREAD + 0.95, 4)]
ACTIVE_FROM = F0_IN

SFX = [  # (time, kind, peak dB, pan)
    (F0_IN, "swish", -32, 0.5), (F0_YANA + 0.05, "pop", -31, 0.5), (F0_ATT, "pop", -30, 0.6), (F0_CL, "pop", -30, 0.5),
    (B1[0] + 0.05, "swish", -30, 0.0),
    (S1_MED, "pop", -30, -0.6), (S1_KEY, "pop", -30, -0.1), (S1_SEE1, "tick", -32, 0.0), (S1_BANK, "pop", -30, 0.3),
    (S1_SEE2, "tick", -32, 0.4), (S1_FILE, "pop", -32, -0.6), (S1_DIR, "pop", -32, -0.1), (S1_IMG, "pop", -32, 0.3),
    (S1_CL, "pop", -29, 0.6), (S1_NO, "thump", -28, 0.45),
    (P2_PUSH, "swish", -31, 0.0), (S2_STACK, "pop", -31, -0.6), (S2_CL, "pop", -29, -0.2), (S2_SPREAD, "swish", -33, 0.4),
    (S2_Q, "tick", -33, 0.5), (S2_NOBODY, "thump", -30, -0.2),
    (P3_PUSH, "swish", -31, 0.0), (S3_ANT, "pop", -29, -0.5), (S3_SAID, "pop", -31, -0.5), (S3_US, "pop", -31, 0.6),
    (S3_NO1, "thump", -28, 0.4), (S3_NO2, "thump", -28, 0.4),
    (P4_PUSH, "swish", -31, 0.0), (S4_TITLE, "thump", -29, 0.0), (S4_LOCKS[0], "click", -29, -0.3), (S4_LOCKS[2], "click", -30, 0.3),
    (S4_ROW, "pop", -30, 0.0), (S4_OK, "ding", -28, 0.3)]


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


# ---------------------------------------------------------------- drawn pieces: an eye, a bank card, a photo, a shield, an upload tray
CARD_INK = (46, 46, 52)
D_BG, D_TXT, D_SUB, D_OFF, D_BLUE = (31, 31, 31), (238, 238, 236), (165, 164, 160), (84, 84, 84), (44, 122, 226)   # 1.1cc's dark settings
KINDS = [("med", "Tibbiy"), ("key", "Parol"), ("bank", "Bank")]


def eye(c, cx, cy, s, k, bg=WHITE, a=1.0):
    """an eye: struck through (closed) at k = 0; open and Claude orange at k = 1"""
    rgb = mix(GREY, ACCENT, smooth(k))
    sw = s * 0.085
    p = skia.Path()
    p.moveTo(cx - s * 0.5, cy)
    p.quadTo(cx, cy - s * 0.62, cx + s * 0.5, cy)
    p.quadTo(cx, cy + s * 0.62, cx - s * 0.5, cy)
    p.close()
    c.drawPath(p, stroke(rgb, sw, a))
    c.drawCircle(cx, cy, s * 0.15, paint(rgb, a))
    sl = 1 - smooth(k)
    if sl > 0.01:
        x0, y0, x1, y1 = cx - s * 0.44, cy - s * 0.44, cx + s * 0.44, cy + s * 0.44
        xe, ye = lerp(x0, x1, sl), lerp(y0, y1, sl)
        c.drawLine(x0, y0, xe, ye, stroke(bg, sw * 2.8, a))
        c.drawLine(x0, y0, xe, ye, stroke(rgb, sw, a))


def dots(c, x, cy, n, r, gap, rgb=INK, a=1.0):
    for j in range(n):
        c.drawCircle(x + r + j * gap, cy, r, paint(rgb, a))


def bank_card(c, x, y, w, a=1.0, shadow=True):
    """a flat bank card: dark, a chip, the number as dots only"""
    h = w * 0.63
    if shadow:
        soft_shadow(c, x, y, w, h, w * 0.07, a=0.18 * a, sigma=w * 0.05, dy=w * 0.025)
    c.drawRRect(rrect(x, y, w, h, w * 0.07), paint(CARD_INK, a))
    c.drawRRect(rrect(x + w * 0.1, y + h * 0.26, w * 0.18, h * 0.22, w * 0.025), paint(COIN_FACE, a))
    for g in range(2):
        dots(c, x + w * 0.1 + g * w * 0.3, y + h * 0.74, 4, w * 0.018, w * 0.055, WHITE, a)


def photo(c, cx, cy, w, h, a=1.0):
    """a photo: a white edge round a little landscape"""
    x, y = cx - w / 2, cy - h / 2
    soft_shadow(c, x, y, w, h, 24, a=0.18 * a, sigma=30, dy=14)
    c.drawRRect(rrect(x, y, w, h, 24), paint(WHITE, a))
    c.drawRRect(rrect(x, y, w, h, 24), stroke(HAIR, 3, a))
    ix, iy, iw, ih = x + 24, y + 24, w - 48, h - 48
    c.save()
    c.clipRRect(rrect(ix, iy, iw, ih, 12), True)
    c.drawRect(skia.Rect.MakeXYWH(ix, iy, iw, ih), paint((232, 228, 218), a))
    c.drawCircle(ix + iw * 0.74, iy + ih * 0.3, ih * 0.13, paint(COIN_FACE, a))
    for pts, rgb in (([(0, 1), (0.34, 0.4), (0.66, 1)], (176, 170, 158)), ([(0.38, 1), (0.7, 0.55), (1, 0.82), (1, 1)], (200, 194, 182))):
        p = skia.Path()
        p.moveTo(ix + iw * pts[0][0], iy + ih * pts[0][1])
        for u, v in pts[1:]:
            p.lineTo(ix + iw * u, iy + ih * v)
        p.close()
        c.drawPath(p, paint(rgb, a))
    c.restore()


def shield(c, cx, cy, s, k=1.0, fill=PEACH, edge=ACCENT, a=1.0):
    """a shield with a tick that draws on as k goes 0 -> 1"""
    p = skia.Path()
    p.moveTo(0, -0.5)
    p.cubicTo(0.16, -0.39, 0.3, -0.36, 0.42, -0.36)
    p.lineTo(0.42, 0.02)
    p.cubicTo(0.42, 0.28, 0.22, 0.44, 0, 0.52)
    p.cubicTo(-0.22, 0.44, -0.42, 0.28, -0.42, 0.02)
    p.lineTo(-0.42, -0.36)
    p.cubicTo(-0.3, -0.36, -0.16, -0.39, 0, -0.5)
    p.close()
    m = skia.Matrix()
    m.setScale(s, s)
    m.postTranslate(cx, cy)
    p.transform(m)
    c.drawPath(p, paint((0, 0, 0), 0.16 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s * 0.04)))
    c.drawPath(p, paint(fill, a))
    c.drawPath(p, stroke(edge, s * 0.045, a))
    tick(c, cx, cy + s * 0.02, s * 0.34, edge, k, w=s * 0.075)


def upload_tray(c, cx, cy, s, rgb=INK, a=1.0):
    sw = s * 0.08
    p = skia.Path()
    p.moveTo(cx - s * 0.42, cy + s * 0.05)
    p.lineTo(cx - s * 0.42, cy + s * 0.4)
    p.lineTo(cx + s * 0.42, cy + s * 0.4)
    p.lineTo(cx + s * 0.42, cy + s * 0.05)
    c.drawPath(p, stroke(rgb, sw, a))
    c.drawLine(cx, cy + s * 0.18, cx, cy - s * 0.42, stroke(rgb, sw, a))
    q = skia.Path()
    q.moveTo(cx - s * 0.22, cy - s * 0.2)
    q.lineTo(cx, cy - s * 0.42)
    q.lineTo(cx + s * 0.22, cy - s * 0.2)
    c.drawPath(q, stroke(rgb, sw, a))


def kind_glyph(c, kind, cx, cy, s, rgb=INK, a=1.0):
    if kind == "bank":
        bank_card(c, cx - s * 0.5, cy - s * 0.315, s, a, shadow=False)
    else:
        icon(c, "stethoscope" if kind == "med" else "key-round", cx, cy, s, rgb, a, sw=1.9)


def mini_tile(c, kind, cx, cy, s, a=1.0, lock=0.0, rot=0.0):
    """a white tile with the kind's glyph; a padlock disc settles on its corner as lock goes 0 -> 1"""
    if a <= 0.002:
        return
    c.save()
    c.translate(cx, cy)
    if rot:
        c.rotate(rot)
    r = s * 0.2
    soft_shadow(c, -s / 2, -s / 2, s, s, r, a=0.16 * a, sigma=s * 0.07, dy=s * 0.035)
    c.drawRRect(rrect(-s / 2, -s / 2, s, s, r), paint(WHITE, a))
    c.drawRRect(rrect(-s / 2, -s / 2, s, s, r), stroke(HAIR, max(3, s * 0.01), a))
    kind_glyph(c, kind, 0, 0, s * (0.6 if kind == "bank" else 0.5), INK, a)
    if lock > 0:
        k = clamp(lock)
        sc = lerp(1.25, 1.0, ease_out_quart(k))
        c.save()
        c.translate(s * 0.42, -s * 0.42)
        c.scale(sc, sc)
        c.drawCircle(0, 0, s * 0.2, paint(INK, smooth(k * 2) * a))
        icon(c, "lock", 0, -s * 0.01, s * 0.21, WHITE, smooth(k * 2) * a, sw=2.4)
        c.restore()
    c.restore()


# ---------------------------------------------------------------- F0: the "D I Q Q A T" card (right of the head)
F0_X, F0_Y, F0_W, F0_H = 2560, 380, 1160, 800


def f0_card(c, t):
    if not (F0_IN <= t < B1[0] + TIN):
        return

    def fn(cc):
        card(cc, F0_W, F0_H)
        text(cc, "D I Q Q A T", 70, 130, "uisb", 54, ACCENT)
        a, r, _ = enter(t, F0_YANA, 0.6)
        if a > 0:
            size = 128
            while tw("Yana bitta narsa", "serif", size) > F0_W - 140:
                size -= 2
            text(cc, "Yana bitta narsa", 70, 340 + r, "serif", size, INK, a)
        k = clamp((t - F0_ATT) / 0.35)
        if k > 0:
            cc.save()
            cc.translate(F0_W - 125, 125)
            s = lerp(0.6, 1.0, ease_out_back(k, 1.4))
            cc.rotate(14 * math.sin((t - F0_ATT) * 9) * math.exp(-(t - F0_ATT) * 2.6))
            cc.scale(s, s)
            cc.drawCircle(0, 0, 86, paint(ACCENT, smooth(k * 2)))
            ctext(cc, "!", 0, 46, "serif", 130, WHITE, smooth(k * 2))
            cc.restore()
        a, r, _ = enter(t, F0_CL, 0.6)
        if a > 0:
            cc.drawLine(70, 440, F0_W - 70, 440, stroke(HAIR, 3, a))
            draw_sprite(cc, "claude", 135, 560 + r, 130, a, shadow=False)
            text(cc, "Claudeʼning oʻzi ham", 230, 585 + r, "uisb", 68, INK, a)
        a, r, _ = enter(t, F0_SAY, 0.5)
        if a > 0:
            w = tw("aytib oʻtgan", "uisb", 58) + 58 * 1.4 + 58 * 1.25
            chip(cc, 230 + w / 2, 700 + r, "aytib oʻtgan", 58, INK, WHITE, "message-square-text", a)
    shown(c, t, F0_IN, None, F0_X, F0_Y, F0_W, F0_H, fn)


# ---------------------------------------------------------------- P1: the three kinds, the three forms -> Claude, struck red
KX = [880, 1920, 2960]          # the rows start centred and big; on "bunga" they glide left and shrink as Claude lands
KW, KH, KS, KY = 720, 560, 1.2, 330     # a kind card is drawn 720 x 560 and scaled KS
FY, FS = 1390, 1.15             # the forms row
GROUP = (400, 290, 3040, 1500)  # the dashed group frame (in the rows' unscaled coordinates)
G_C, G_TO, G_S = (1920, 1040), (1330, 1040), 0.82
CL1 = (3360, 1065)
AR1 = (2640, 1065, 3120, 1065)


def kind_card(cc, i, t):
    kind, label = KINDS[i]
    t0 = (S1_MED, S1_KEY, S1_BANK)[i]
    card(cc, KW, KH, fill=WHITE)
    cc.drawCircle(125, 125, 74, paint(PEACH))
    kind_glyph(cc, kind, 125, 125, 104 if kind == "bank" else 88)
    text(cc, label, 230, 160, "serif", 104, INK)
    if kind == "med":
        k = clamp((t - t0 - 0.15) / 0.7)
        p = skia.Path()
        pts = [(60, 330), (250, 330), (290, 262), (335, 410), (380, 300), (410, 330), (660, 330)]
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        draw_on(cc, p, stroke(GREY, 9), k)
        cc.drawRRect(rrect(60, 410, 520, 30, 15), paint(SKEL))
        cc.drawRRect(rrect(60, 470, 360, 30, 15), paint(SKEL))
    elif kind == "key":
        k = clamp((t - S1_SEE1) / 0.35)
        cc.drawRRect(rrect(50, 280, 620, 150, 36), paint(CREAM))
        cc.drawRRect(rrect(50, 280, 620, 150, 36), stroke(mix(HAIR, ACCENT, smooth(k)), 3 + 3 * smooth(k)))
        dots(cc, 95, 355, 8, 13, 46, INK)
        eye(cc, 600, 355, 88, k, CREAM)
        cc.drawRRect(rrect(50, 472, 260, 28, 14), paint(SKEL))
    else:
        k = clamp((t - S1_SEE2) / 0.35)
        bank_card(cc, 60, 255, 380)
        eye(cc, 580, 375, 96, k, WHITE)


def form(c, i):
    if i == 0:
        file_icon(c, 0, 0, 330, "PDF")
    elif i == 1:
        folder(c, 0, 10, 400)
    else:
        photo(c, 0, 0, 400, 300)
    ctext(c, ("Fayllar", "Papkalar", "Rasmlar")[i], 0, 300, "uisb", 70, INK)


def s_p1(c, t):
    page(c)
    # the six items lean toward Claude on "berib" and settle back on "koʻrmang"
    lean = 60 * smooth((t - S1_GIVE) / 0.3) * (1 - smooth((t - S1_NO - 0.05) / 0.45))
    g = ease_in_out((t - S1_GLIDE) / 0.6)
    c.save()
    c.translate(lerp(G_C[0], G_TO[0], g) + lean, lerp(G_C[1], G_TO[1], g))
    c.scale(lerp(1, G_S, g), lerp(1, G_S, g))
    c.translate(-G_C[0], -G_C[1])
    up = 340 * (1 - ease_in_out((t - S1_UP) / 0.6))     # the cards sit in the middle until the forms come
    # three dashed slots wait for the three kinds (the page is never one lonely card)
    for i, t0 in enumerate((S1_MED, S1_KEY, S1_BANK)):
        sa = 1 - smooth((t - t0 - 0.2) / 0.3)
        if sa > 0:
            dashed_rrect(c, KX[i] - KW * KS / 2, KY + up, KW * KS, KH * KS, 54 * KS, MUTED, 6, sa * 0.8, 30, 22)
    for i, t0 in enumerate((S1_MED, S1_KEY, S1_BANK)):
        put(c, t, t0, KX[i], KY + KH * KS / 2 + up, lambda cc, i=i: (cc.scale(KS, KS), cc.translate(-KW / 2, -KH / 2), kind_card(cc, i, t)), 0.6)
    for i, t0 in enumerate((S1_FILE, S1_DIR, S1_IMG)):
        put(c, t, t0, KX[i], FY, lambda cc, i=i: (cc.scale(FS, FS), form(cc, i)), 0.55)
    # the group (dashed) on "berib"
    ga = smooth((t - S1_GIVE) / 0.3)
    if ga > 0:
        dashed_rrect(c, *GROUP, 70, MUTED, 7, ga, 34, 24)
    c.restore()
    # the arrow to Claude, the red ✗
    put(c, t, S1_CL, CL1[0], CL1[1], sprite_at("claude", 400), 0.6)
    x0, y0, x1, y1 = AR1
    arrow(c, x0, y0, x1, y1, clamp((t - S1_GIVE) / 0.35), mix(ACCENT, RED, smooth((t - S1_NO) / 0.2)), 14, head=42)
    x_disc(c, (x0 + x1) / 2, y0, 84, clamp((t - S1_NO) / 0.3))
    put(c, t, S1_NO + 0.06, CL1[0], 1420, lambda cc: pill(cc, 0, 0, "Berib koʻrmang", "uisb", 72, WHITE, RED, pad=56), 0.5)


# ---------------------------------------------------------------- P2: into Claude, and out to six unknown places
STACK = (520, 1080)
CL2 = (1350, 1080)
SLOT_ANG = [-55, -33, -11, 11, 33, 55]
SLOT_S = 250
CHIP_X = 1150


def slot_xy(i):
    a = math.radians(SLOT_ANG[i])
    return CL2[0] + 1800 * math.cos(a), CL2[1] + 780 * math.sin(a)


def stack(c, cx, cy, s, a=1.0):
    for j, (dx, dy, rot) in enumerate(((-0.24, -0.17, -8), (0, 0, 0), (0.24, 0.17, 8))):
        mini_tile(c, KINDS[j][0], cx + dx * s, cy + dy * s, s, a, rot=rot)


def s_p2(c, t):
    page(c)
    # the slots (dashed), then the dashed lines + copies flying out
    for i in range(6):
        sx, sy = slot_xy(i)
        sa = smooth((t - S2_SLOTS - i * 0.05) / 0.35)
        if sa > 0:
            dashed_rrect(c, sx - SLOT_S / 2, sy - SLOT_S / 2, SLOT_S, SLOT_S, 50, MUTED, 6, sa, 22, 16)
    for i in range(6):
        sx, sy = slot_xy(i)
        t0 = S2_SPREAD + i * 0.08
        k = clamp((t - t0) / 0.55)
        if k <= 0:
            continue
        e = ease_in_out(k)
        d = math.hypot(sx - CL2[0], sy - CL2[1])
        ux, uy = (sx - CL2[0]) / d, (sy - CL2[1]) / d
        p0 = (CL2[0] + ux * 230, CL2[1] + uy * 230)
        p1 = (sx - ux * (SLOT_S * 0.62), sy - uy * (SLOT_S * 0.62))
        lp = stroke(MUTED, 6)
        lp.setPathEffect(skia.DashPathEffect.Make([22, 18], 0))
        c.drawLine(p0[0], p0[1], lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e), lp)
        x, y = lerp(CL2[0], sx, e), lerp(CL2[1], sy, e)
        fade = 1 - smooth((t - S2_Q - i * 0.04) / 0.3)     # the copy is gone: only the "?" is left
        mini_tile(c, KINDS[i % 3][0], x, y, lerp(130, 180, e), smooth(k * 3) * fade)
        qa = smooth((t - S2_Q - i * 0.04) / 0.3)
        if qa > 0:
            ctext(c, "?", sx, sy + 56 + (1 - qa) * 30, "serif", 170, GREY, qa)
    # the stack lands, then slides into Claude
    ki = clamp((t - S2_INTO[0]) / (S2_INTO[1] - S2_INTO[0]))
    if ki < 1:
        e = ease_in_out(ki)
        put(c, t, S2_STACK, lerp(STACK[0], CL2[0], e), STACK[1], lambda cc: stack(cc, 0, 0, lerp(300, 120, e), 1 - smooth((ki - 0.6) / 0.4)), 0.55)
    bump_s = 1 + bump(t, S2_INTO[1] - 0.05, 0.06, 0.3)
    put(c, t, S2_CL, CL2[0], CL2[1], sprite_at("claude", 380), 0.6, scale=bump_s)
    put(c, t, S2_MAY, CHIP_X, 1480, lambda cc: chip(cc, 0, 0, "Tarqalib ketishi mumkin", 72, INK, WHITE), 0.5)

    def nobody(cc):
        w = tw("Hech kim bilmaydi", "uisb", 72) + 120 + 110
        h = 136
        cc.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), paint(INK))
        eye(cc, -w / 2 + 60 + 50, 0, 86, 0.0, INK)
        text(cc, "Hech kim bilmaydi", -w / 2 + 60 + 120, 26, "uisb", 72, WHITE)
    put(c, t, S2_NOBODY, CHIP_X, 1690, nobody, 0.5)


# ---------------------------------------------------------------- P3: Anthropic said it too: don't give, don't upload
NOTE = (200, 380, 1520, 1300)
NOTE_LINES = [0.92, 0.84, 0.88, 0.62, 0.86, 0.5]
NOTE_HL = [(S3_R1, 0), (S3_R1 + 0.1, 1), (S3_R2, 3), (S3_R2 + 0.1, 4)]
ROW_Y = [860, 1440]
TILE_X = [2020, 2265, 2510]
AR3 = (2680, 3050)
TGT_X = 3290


def notice(cc, t):
    w, h = NOTE[2], NOTE[3]
    card(cc, w, h, fill=WHITE)
    draw_sprite(cc, "anthropic", 160, 160, 180, shadow=False)
    text(cc, "Anthropic", 290, 192, "serif", 110, INK)
    oa = enter(t, S3_SAID, 0.45)[0]
    if oa > 0:
        cw = tw("ofitsial", "uisb", 50) + 50 * 1.4 + 50 * 1.25
        chip(cc, 290 + tw("Anthropic", "serif", 110) + 50 + cw / 2, 158, "ofitsial", size=50, fg=ACCENT, bg=PEACH,
             icon_name="badge-check", a=oa, border=None, icon_rgb=ACCENT)
    cc.drawLine(70, 310, w - 70, 310, stroke(HAIR, 3))
    for i, lw in enumerate(NOTE_LINES):
        k = ease_out((t - S3_SAID - 0.1 - i * 0.08) / 0.35)
        if k <= 0:
            continue
        y = 420 + i * 135
        full = (w - 160) * lw
        hl = max([smooth((t - t0) / 0.3) for t0, j in NOTE_HL if j == i] + [0])
        if hl > 0:
            cc.drawRRect(rrect(68, y - 24, (full + 24) * hl, 88, 22), paint(PEACH))
        cc.drawRRect(rrect(80, y, full * k, 40, 20), paint(mix(SKEL, ACCENT, 0.55 * hl)))


def no_row(c, t, r):
    y = ROW_Y[r]
    t_in, t_arrow, t_no = ((S3_R1, S3_US, S3_NO1), (S3_R2, S3_R2 + 0.22, S3_NO2))[r]
    for j in range(3):
        put(c, t, t_in + j * 0.06, TILE_X[j], y, lambda cc, j=j: mini_tile(cc, KINDS[j][0], 0, 0, 210), 0.5)
    if r == 0:
        put(c, t, t_arrow, TGT_X, y, sprite_at("anthropic", 300, shadow=False), 0.5)
    else:
        put(c, t, t_arrow, TGT_X, y, lambda cc: upload_tray(cc, 0, 0, 250), 0.5)
    arrow(c, AR3[0], y, AR3[1], y, clamp((t - t_arrow) / 0.35), mix(ACCENT, RED, smooth((t - t_no) / 0.2)), 14, head=40)
    x_disc(c, (AR3[0] + AR3[1]) / 2, y, 72, clamp((t - t_no) / 0.3))
    put(c, t, t_no + 0.06, (TILE_X[0] + TGT_X) / 2, y + 225,
        lambda cc: pill(cc, 0, 0, ("Bermanglar", "Joylamanglar")[r], "uisb", 70, WHITE, RED, pad=54), 0.5)


def s_p3(c, t):
    page(c)
    put_abs(c, t, S3_ANT, NOTE[0] + NOTE[2] / 2, NOTE[1] + NOTE[3] / 2, lambda cc: at(cc, NOTE[0], NOTE[1], 1.0, lambda c2: notice(c2, t)), 0.6)
    no_row(c, t, 0)
    no_row(c, t, 1)


# ---------------------------------------------------------------- P4: be careful: locks on the three, the switch on, ✓ (held)
T4_X = [1370, 1920, 2470]
T4_Y = 1080
ROW4 = (W / 2 - 1050, 1500, 2100, 340)


def title4(cc, t):
    s = "Ehtiyot boʻling"
    w = 260 + 60 + tw(s, "serif", 180)
    shield(cc, -w / 2 + 130, -55, 260, clamp((t - S4_TITLE - 0.25) / 0.35))
    text(cc, s, -w / 2 + 320, 10, "serif", 180, INK)


def setting_row(cc, t):
    x, y, w, h = 0, 0, ROW4[2], ROW4[3]
    soft_shadow(cc, x, y, w, h, 44, a=0.22, sigma=34, dy=14)
    cc.drawRRect(rrect(x, y, w, h, 44), paint(D_BG))
    text(cc, "Enable computer use", 80, 125, "uisb", 70, D_TXT)
    for i, ln in enumerate(["Let Claude take control of your screen, mouse, and keyboard", "to work in the apps you allow."]):
        text(cc, ln, 80, 205 + i * 66, "ui", 50, D_SUB)
    th = 112
    toggle(cc, w - 80 - th * 1.75, (h - th) / 2, th, 1.0, on_rgb=D_BLUE, off_rgb=D_OFF)
    done_disc(cc, w - 20, 20, 66, clamp((t - S4_OK) / 0.3))


def s_p4(c, t):
    page(c)
    put(c, t, S4_TITLE, W / 2, 600, lambda cc: title4(cc, t), 0.6)
    for i in range(3):
        mini_tile(c, KINDS[i][0], T4_X[i], T4_Y, 300, lock=clamp((t - S4_LOCKS[i]) / 0.3))
        ctext(c, KINDS[i][1], T4_X[i], T4_Y + 245, "uisb", 64, GREY)
    put_abs(c, t, S4_ROW, ROW4[0] + ROW4[2] / 2, ROW4[1] + ROW4[3] / 2, lambda cc: at(cc, ROW4[0], ROW4[1], 1.0, lambda c2: setting_row(c2, t)), 0.6)


# ---------------------------------------------------------------- frame
STRETCHES = [(B1, [(B1[0], s_p1), (P2_PUSH, s_p2), (P3_PUSH, s_p3), (P4_PUSH, s_p4)])]


def face_overlays(c, t):
    f0_card(c, t)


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
