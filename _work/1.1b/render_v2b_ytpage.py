"""1.1b montage ("1.1 (1).mp4", 8.2 s hook), v2 after the user's brief:
"start with B-roll on the blue paper; the people I count pop in one by one with a zoom, 5 of them on a
diagonal left to right; when I talk about money, a line comes from each of them to the money."

BROLL 0.00-6.67  full-screen blue crumpled paper (user's photo). 5 role emojis (user's art, no outline, no text)
                 pop on their words in one row, left -> right; the camera zooms in on each one as it pops, then
                 pulls back to show all 5; on "pul" the money pops at the bottom centre and a white line draws
                 from under each person down into it (v2b, after the user's 2nd brief).
B04    6.67-end  footage becomes the player of a rebuilt YouTube page; push, snap zoom on "aynan".
v1 (tiles over footage + paper glyphs + coins) is kept as render_v1.py.

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4  |  render.py info
"""
import math
import os
import subprocess
import sys

import numpy as np
import skia
from PIL import Image, ImageDraw

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
SRC = f"{ROOT}/1.1 (1).mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1920, 1080
FPS_STR, FPS = "24000/1001", 24000 / 1001


def on_frame(t):
    """first frame start at or after t (cuts land on whole frames)"""
    return math.ceil(t * FPS - 1e-6) / FPS


# ---------------------------------------------------------------- timeline (seconds)
# words: Agar 0.00 · siz 0.28 · dasturchi 0.40 · SMM-chi 1.14 · Telegram 1.96 · menejer 2.45 · biznes 2.92 ·
#        egasi 3.36 · frilans 4.04 · pul 4.72 · topish 4.90 · istagida 5.36 · mana 6.70 · aynan 7.40 · end 8.22
CUT4 = on_frame(6.66)          # B-roll -> YouTube page, on "mana"
END = 197 / FPS

# the five roles: (sticker, label, pop time = 2 frames before the word, canvas centre)
ROLES = [
    ("dasturchi", "Dasturchi", 0.32, (250.0, 360.0)),      # one row, left -> right (user, 2026-10-09)
    ("smm", "SMM-chi", 1.06, (605.0, 360.0)),
    ("telegram", "Telegram menejer", 1.88, (960.0, 360.0)),
    ("biznes", "Biznes egasi", 2.84, (1315.0, 360.0)),
    ("frilans", "Frilans", 3.96, (1670.0, 360.0)),
]
ROLE_BOX = (325.0, 315.0)      # each sticker fits this box on the canvas (wide art like the freelancer's desk stays in scale)
GLIDE = (0.12, 0.12)           # camera glide to the next role: starts this long before its pop, ends this long after
ZOOM_IN = 1.38                 # camera zoom while the roles are introduced
PULLBACK = (4.40, 4.72)        # camera pulls back to show all five, landing on "pul"
MONEY_POP = 4.64               # 2 frames before "pul"
MONEY_C, MONEY_H = (960.0, 860.0), 220.0          # bottom centre; it pops in place, the lines come down to it
LINES_T0, LINES_STEP, LINES_DUR = 4.86, 0.07, 0.34   # lines draw from each person down to the money on "topish"
LINE_ORDER = [2, 1, 3, 0, 4]                         # centre first, then outward
PUSH_HOLD = 0.025              # slow push per second while everything holds

SNAP4 = 7.36                   # "aynan"

# sounds (sfx.py): (time, kind, peak dB, pan -1..1)
SFX = [(r[2] + 0.06, "pop", -31, (r[3][0] - 960) / 1500) for r in ROLES] + [
    (MONEY_POP + 0.07, "coin", -28, 0.5),
]

# ---------------------------------------------------------------- look
WHITE = (255, 255, 255)
GLYPH = (243, 245, 248)
PILL_BLUE = (27, 144, 206)          # #1b90ce
INK_DARK = (43, 47, 54)             # #2b2f36
SCREEN_BLUE = (23, 143, 204)        # #178fcc
ORANGE = (217, 119, 87)             # #d97757
COIN_FACE, COIN_RIM, COIN_LINE = (242, 193, 78), (217, 162, 39), (196, 140, 26)

# ---------------------------------------------------------------- helpers
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, t):
    return a + (b - a) * t


def prog(t, span):
    return clamp((t - span[0]) / (span[1] - span[0]))


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease_out_cubic(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_in_out_cubic(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_out_back(x, s=1.70158):
    x = clamp(x)
    return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2


def paint(rgb, alpha=1.0, **kw):
    return skia.Paint(AntiAlias=True, Color4f=skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, alpha), **kw)


def shadow_paint(alpha, blur):
    return paint((0, 0, 0), alpha, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


def font(name, size):
    f = skia.Font(TF[name], size)
    f.setSubpixel(True)
    f.setHinting(skia.FontHinting.kNone)
    f.setLinearMetrics(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


def text_w(f, s):
    return f.measureText(s)


SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())


def load(path):
    arr = np.ascontiguousarray(np.array(Image.open(path).convert("RGBA")))
    img = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return img.withDefaultMipmaps()



TF = {
    "U900": skia.Typeface.MakeFromFile(f"{SP}/fonts/Urbanist-900.ttf"),
    "U800": skia.Typeface.MakeFromFile(f"{SP}/fonts/Urbanist-800.ttf"),
    "R500": skia.Typeface.MakeFromFile(f"{SP}/fonts/Roboto-Medium.ttf"),
    "R700": skia.Typeface.MakeFromFile(f"{SP}/fonts/Roboto-Bold.ttf"),
}
F_YT = font("R500", 19)
F_YT_LOGO = font("R700", 25)

BG = load(f"{SP}/assets/bg_paper.png")      # 2400x1350, canvas origin offset below
BG_X, BG_Y = -240.0, -135.0
STICKER = {n: load(f"{SP}/assets/st_{n}.png") for n in ("dasturchi", "smm", "telegram", "biznes", "frilans", "money")}
YT_ICON = {n: load(f"{ROOT}/_work/4.1/assets/{n}.png") for n in ("like", "dislike", "share", "more")}


# ---------------------------------------------------------------- shared components
def pop_state(t, t0, dur=0.22, rot0=25.0, s0=0.5, back=2.4):
    """twist pop: (scale, rotation deg, alpha) or None before t0"""
    if t < t0:
        return None
    k = (t - t0) / dur
    return s0 + (1 - s0) * ease_out_back(k, back), rot0 * (1 - ease_out_cubic(k)), smooth(k / 0.25)


def bob(t, amp=4.0, period=1.6, phase=0.0):
    return amp * math.sin(2 * math.pi * (t / period + phase))


def with_alpha(c, alpha, fn):
    if alpha <= 0.002:
        return
    if alpha < 0.998:
        c.saveLayer(None, skia.Paint(Alphaf=alpha))
        fn()
        c.restore()
    else:
        fn()



def stroke(rgb, w, alpha=1.0):
    return paint(rgb, alpha, Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                 StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)


def polyline(pts, s):
    p = skia.Path()
    p.moveTo(pts[0][0] * s, pts[0][1] * s)
    for x, y in pts[1:]:
        p.lineTo(x * s, y * s)
    return p



# ---------------------------------------------------------------- BROLL · roles on the diagonal -> money
def camera(t):
    """canvas point at the screen centre + zoom. Zoomed in, it follows each new role (clamped so the view
    never leaves the paper); then it pulls back to the whole diagonal and pushes in slowly."""
    pts = [r[3] for r in ROLES]
    cx, cy = pts[0]
    for (_, _, tp, p) in ROLES[1:]:
        k = ease_in_out_cubic(prog(t, (tp - GLIDE[0], tp + GLIDE[1])))
        cx, cy = lerp(cx, p[0], k), lerp(cy, p[1], k)
    z = ZOOM_IN * (1 + 0.012 * t)                        # tiny creep while zoomed in
    k = ease_in_out_cubic(prog(t, PULLBACK))
    z = lerp(z, 1.0, k) * (1 + PUSH_HOLD * max(0.0, t - PULLBACK[1]))
    cx, cy = lerp(cx, W / 2, k), lerp(cy, H / 2, k)
    hw, hh = W / 2 / z, H / 2 / z                         # keep the view inside the paper
    cx = clamp(cx, BG_X + hw, BG_X + 2400 - hw)
    cy = clamp(cy, BG_Y + hh, BG_Y + 1350 - hh)
    return cx, cy, z


def sticker_size(name, box):
    img = STICKER[name]
    k = min(box[0] / img.width(), box[1] / img.height())
    return img.width() * k, img.height() * k


def draw_sticker(c, name, cx, cy, box, st):
    if st is None:
        return
    s, rot, a = st
    img = STICKER[name]
    w, h = sticker_size(name, box)

    def body():
        c.save()
        c.translate(cx, cy)
        c.rotate(rot)
        c.scale(s, s)
        rect = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h)
        c.save()
        c.translate(0, h * 0.035)
        c.drawImageRect(img, rect, SMP, skia.Paint(ImageFilter=skia.ImageFilters.Blur(h * 0.03, h * 0.03),
                                                   ColorFilter=skia.ColorFilters.Blend(skia.Color4f(0.02, 0.1, 0.25, 0.35), skia.BlendMode.kSrcIn)))
        c.restore()
        c.drawImageRect(img, rect, SMP, None)
        c.restore()
    with_alpha(c, a, body)


def arrow_path(p0, p1, bend):
    """quadratic curve from p0 to p1, bulging `bend` px to the left of the direction of travel"""
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    n = math.hypot(dx, dy) or 1
    ctrl = (mx + dy / n * bend, my - dx / n * bend)
    p = skia.Path()
    p.moveTo(*p0)
    p.quadTo(*ctrl, *p1)
    return p, ctrl


def edge_point(c0, toward, rx, ry):
    """point on the ellipse (rx, ry) around c0 in the direction of `toward`"""
    dx, dy = toward[0] - c0[0], toward[1] - c0[1]
    ang = math.atan2(dy, dx)
    return c0[0] + rx * math.cos(ang), c0[1] + ry * math.sin(ang)


def draw_arrows(c, t):
    pen = stroke(WHITE, 7)
    shadow = paint((0, 0, 0), 0.22, Style=skia.Paint.kStroke_Style, StrokeWidth=7, StrokeCap=skia.Paint.kRound_Cap,
                   MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4))
    mw, mh = sticker_size("money", (MONEY_H * 1.6, MONEY_H))
    for order, i in enumerate(LINE_ORDER):
        name, _, _, p = ROLES[i]
        t0 = LINES_T0 + order * LINES_STEP
        k = ease_in_out_cubic((t - t0) / LINES_DUR)
        if k <= 0:
            continue
        _, h = sticker_size(name, ROLE_BOX)
        a = (p[0], p[1] + h / 2 + 18)                                      # just under the person
        b = edge_point(MONEY_C, a, mw * 0.46, mh * 0.50)                   # on the money's rim, facing the person
        ctrl = (a[0], lerp(a[1], b[1], 0.75))                              # drop straight down, then curve in
        path = skia.Path()
        path.moveTo(*a)
        path.quadTo(*ctrl, *b)
        meas = skia.PathMeasure(path, False)
        L = meas.getLength()
        seg = skia.Path()
        meas.getSegment(0, L * k, seg, True)
        for pnt in (shadow, pen):
            c.save()
            if pnt is shadow:
                c.translate(0, 4)
            c.drawPath(seg, pnt)
            c.restore()
        if k > 0.96:                                                       # arrowhead once the line arrives
            pos, tan = meas.getPosTan(L)
            ang = math.atan2(tan.y(), tan.x())
            head = skia.Path()
            for da in (2.55, -2.55):
                head.moveTo(pos.x(), pos.y())
                head.lineTo(pos.x() + 26 * math.cos(ang + da), pos.y() + 26 * math.sin(ang + da))
            c.drawPath(head, stroke(WHITE, 7, smooth((k - 0.96) / 0.04)))


def draw_broll(c, t):
    cx, cy, z = camera(t)
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(z, z)
    c.translate(-cx, -cy)
    c.drawImage(BG, BG_X, BG_Y, CUBIC)
    draw_arrows(c, t)                                      # under the stickers
    for i, (name, label, tp, p) in enumerate(ROLES):
        st = pop_state(t, tp, dur=0.26, rot0=-18 if i % 2 else 18, s0=0.2, back=2.6)
        if st is not None:
            s, rot, a = st
            st = (s * (1 + 0.02 * math.sin(2 * math.pi * (t / 1.8 + i * 0.21))), rot, a)   # gentle breathing
        draw_sticker(c, name, p[0], p[1], ROLE_BOX, st)
    mst = pop_state(t, MONEY_POP, dur=0.28, rot0=-20, s0=0.2, back=2.8)
    if mst is not None:
        s, rot, a = mst
        pulse = 1 + 0.07 * math.exp(-((t - (LINES_T0 + 4 * LINES_STEP + LINES_DUR)) / 0.08) ** 2)  # thump as the last line lands
        mst = (s * pulse, rot, a)
    draw_sticker(c, "money", *MONEY_C, (MONEY_H * 1.6, MONEY_H), mst)
    c.restore()


# ---------------------------------------------------------------- B04 · YouTube page
PLAYER = (269.0, 86.0, 1382.0, 1382.0 * 9 / 16)
PLAYER_R = 20.0
PIVOT = (PLAYER[0] + PLAYER[2] / 2, PLAYER[1] + PLAYER[3] / 2)
YT_INK, SKEL, SKEL2, PILLG = (15, 15, 15), (226, 226, 226), (236, 236, 236), (242, 242, 242)


def page_scale(t):
    base = 1 + 0.08 * (min(t, SNAP4) - CUT4) + 0.03 * max(0.0, t - SNAP4)
    return base * (1 + 0.2 * smooth((t - SNAP4) / (3 / FPS)))


def yt_icon(c, name, x, y, h, alpha=1.0):
    img = YT_ICON[name]
    w = h * img.width() / img.height()
    c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, w, h), SMP, skia.Paint(Alphaf=alpha))
    return w


def draw_page_chrome(c):
    # top bar
    for i in range(3):
        c.drawRRect(rrect(34, 30 + i * 8, 24, 3, 1.5), paint(YT_INK))
    c.drawRRect(rrect(84, 25, 40, 28, 7), paint((255, 0, 0)))
    tri = skia.Path()
    tri.moveTo(99, 32)
    tri.lineTo(99, 46)
    tri.lineTo(111, 39)
    tri.close()
    c.drawPath(tri, paint(WHITE))
    c.drawString("YouTube", 130, 48, F_YT_LOGO, paint(YT_INK))
    c.drawRRect(rrect(640, 21, 560, 38, 19), paint((211, 211, 211), Style=skia.Paint.kStroke_Style, StrokeWidth=1.5))
    c.drawRRect(rrect(668, 35, 150, 10, 5), paint(SKEL2))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(1140, 21, 60, 38), 19, 19), paint((248, 248, 248)))
    c.drawCircle(1166, 38, 8, stroke((40, 40, 40), 2.2))
    c.drawLine(1172, 44, 1178, 50, stroke((40, 40, 40), 2.2))
    c.drawCircle(1236, 40, 19, paint(PILLG))
    c.drawRRect(rrect(1231, 30, 10, 15, 5), paint((40, 40, 40)))
    c.drawRRect(rrect(1700, 23, 104, 34, 17), paint(PILLG))
    c.drawCircle(1830, 40, 11, stroke((40, 40, 40), 2.0))
    c.drawCircle(1876, 40, 17, paint((200, 205, 212)))

    # under the player: title skeleton, channel row, action pills
    x0, y0 = PLAYER[0], PLAYER[1] + PLAYER[3]
    c.drawRRect(rrect(x0, y0 + 22, 700, 24, 12), paint(SKEL))
    ry = y0 + 64
    c.drawCircle(x0 + 26, ry + 26, 26, paint((214, 216, 220)))
    c.drawRRect(rrect(x0 + 66, ry + 8, 170, 16, 8), paint(SKEL))
    c.drawRRect(rrect(x0 + 66, ry + 33, 110, 12, 6), paint(SKEL2))
    sx = x0 + 262
    c.drawRRect(rrect(sx, ry + 4, 132, 44, 22), paint(YT_INK))
    c.drawString("Subscribe", sx + (132 - text_w(F_YT, "Subscribe")) / 2, ry + 33, F_YT, paint(WHITE))

    right = x0 + PLAYER[2]
    c.drawCircle(right - 22, ry + 26, 22, paint(PILLG))
    yt_icon(c, "more", right - 32, ry + 23, 6)
    dl0 = right - 54 - 118
    c.drawRRect(rrect(dl0, ry + 4, 118, 44, 22), paint(PILLG))
    c.drawLine(dl0 + 28, ry + 16, dl0 + 28, ry + 32, stroke(YT_INK, 2.2))
    c.drawPath(polyline([(dl0 + 21, ry + 26), (dl0 + 28, ry + 33), (dl0 + 35, ry + 26)], 1), stroke(YT_INK, 2.2))
    c.drawLine(dl0 + 19, ry + 37, dl0 + 37, ry + 37, stroke(YT_INK, 2.2))
    c.drawString("Download", dl0 + 46, ry + 33, F_YT, paint(YT_INK))
    sh0 = dl0 - 10 - 100
    c.drawRRect(rrect(sh0, ry + 4, 100, 44, 22), paint(PILLG))
    yt_icon(c, "share", sh0 + 16, ry + 15, 22)
    c.drawString("Share", sh0 + 46, ry + 33, F_YT, paint(YT_INK))
    lk0 = sh0 - 10 - 150
    c.drawRRect(rrect(lk0, ry + 4, 150, 44, 22), paint(PILLG))
    yt_icon(c, "like", lk0 + 16, ry + 14, 23)
    c.drawString("12K", lk0 + 46, ry + 33, F_YT, paint(YT_INK))
    c.drawRect(skia.Rect.MakeXYWH(lk0 + 92, ry + 14, 1.5, 24), paint((206, 206, 206)))
    yt_icon(c, "dislike", lk0 + 106, ry + 15, 23)


def draw_b04(c, t, vid):
    c.clear(skia.Color4f(1, 1, 1, 1))
    s = page_scale(t)
    c.save()
    c.translate(*PIVOT)
    c.scale(s, s)
    c.translate(-PIVOT[0], -PIVOT[1])
    draw_page_chrome(c)
    dst = skia.Rect.MakeXYWH(*PLAYER)
    c.save()
    c.clipRRect(skia.RRect.MakeRectXY(dst, PLAYER_R, PLAYER_R), skia.ClipOp.kIntersect, True)
    c.drawImageRect(vid, dst, CUBIC)
    c.restore()
    c.restore()


# ---------------------------------------------------------------- frame
SCENES = [(0.0, CUT4), (CUT4, END + 1)]


def scene_of(t):
    return 0 if t < CUT4 - 1e-6 else 1


def compose(frame, t, out, sc):
    surf = skia.Surface(out)
    c = surf.getCanvas()
    if sc == 0:
        draw_broll(c, t)
    else:
        vid = skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
        draw_b04(c, t, vid)
    return out


MOVES = [(r[2], r[2] + 0.28, 8) for r in ROLES] + \
        [(r[2] - GLIDE[0], r[2] + GLIDE[1], 12) for r in ROLES[1:]] + [
    (PULLBACK[0], PULLBACK[1] + 0.02, 12), (MONEY_POP, MONEY_POP + 0.3, 8),
    (LINES_T0, LINES_T0 + 4 * LINES_STEP + LINES_DUR, 6), (SNAP4, SNAP4 + 0.14, 10),
]
SHUTTER = 0.5


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b:
            n = max(n, k)
    return n


def render_frame(frame, t, out):
    sc = scene_of(t)
    lo, hi = SCENES[sc]
    n = blur_samples(t)
    if n == 1:
        return compose(frame, t, out, sc)
    acc = np.zeros(out.shape, np.float32)
    for k in range(n):
        ts = t + ((k + 0.5) / n - 0.5) * SHUTTER / FPS
        acc += compose(frame, clamp(ts, lo, hi - 1e-4), out, sc)    # never blur across a cut
    out[:] = np.round(acc / n).astype(np.uint8)
    return out


# ---------------------------------------------------------------- io
def decode_cmd(extra_in=(), extra_out=()):
    return [FFMPEG, "-v", "error", *extra_in, "-i", SRC, *extra_out,
            "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba",
            "-f", "rawvideo", "-pix_fmt", "rgba", "-"]


def grab(t):
    raw = subprocess.run(decode_cmd(("-ss", f"{t:.4f}"), ("-frames:v", "1")), capture_output=True, check=True).stdout
    return np.frombuffer(raw[:W * H * 4], np.uint8).reshape(H, W, 4).copy()


def snap(t):
    return round(t * FPS) / FPS


def preview(times, scale=0.25, name="sheet"):
    tiles = []
    for t in times:
        t = snap(t)
        fr = grab(t)
        out = render_frame(fr, t, np.zeros_like(fr))
        im = Image.fromarray(out[..., :3])
        im.save(f"{SP}/prev/full_{t:.2f}.jpg", quality=92)
        tiles.append((t, im.resize((int(W * scale), int(H * scale)), Image.LANCZOS)))
    cols = 4
    tw, th = tiles[0][1].size
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * (th + 26)), "white")
    d = ImageDraw.Draw(sheet)
    for i, (t, im) in enumerate(tiles):
        x, y = (i % cols) * tw, (i // cols) * (th + 26)
        sheet.paste(im, (x, y + 26))
        d.text((x + 6, y + 6), f"{t:.2f} s", fill="black")
    sheet.save(f"{SP}/prev/{name}.jpg", quality=88)
    print("sheet", f"{SP}/prev/{name}.jpg")


def full(out_path):
    dec = subprocess.Popen(decode_cmd(), stdout=subprocess.PIPE, bufsize=W * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
         "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    out = np.zeros((H, W, 4), np.uint8)
    i = 0
    while True:
        raw = dec.stdout.read(W * H * 4)
        if len(raw) < W * H * 4:
            break
        frame = np.frombuffer(raw, np.uint8).reshape(H, W, 4)
        enc.stdin.write(render_frame(frame, i / FPS, out).tobytes())
        i += 1
        if i % 24 == 0:
            print(f"  frame {i}  t={i / FPS:.2f}", flush=True)
    enc.stdin.close()
    enc.wait()
    dec.wait()
    print("frames", i, "->", out_path)


if __name__ == "__main__":
    os.makedirs(f"{SP}/prev", exist_ok=True)
    if sys.argv[1] == "preview":
        preview([float(x) for x in sys.argv[2:]])
    elif sys.argv[1] == "still":
        t = snap(float(sys.argv[2]))
        fr = grab(t)
        Image.fromarray(render_frame(fr, t, np.zeros_like(fr))[..., :3]).save(f"{SP}/prev/still_{t:.2f}.png")
        print(f"{SP}/prev/still_{t:.2f}.png")
    elif sys.argv[1] == "full":
        full(sys.argv[2])
    elif sys.argv[1] == "info":
        print(dict(CUT4=CUT4, END=END, PLAYER=PLAYER, cams=[(t, [round(v, 1) for v in camera(t)]) for t in (0.5, 1.3, 2.2, 3.2, 4.2, 4.8, 6.6)]))
