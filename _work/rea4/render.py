"""REA 4 montage (sources/REA/4rea.mp4, 7.57 s, 1920x1080 29.97 fps): teach Claude REA -> any site -> a 1:1 copy.

"Sababi bu texnikani siz sunʼiy intellektga oʻrgatish orqali har qanday veb-sayt yoki veb-dastur ilovalarni
 birga-bir nusxasini koʻchirsangiz boʻladi."
 (Because by teaching this technique to an AI, you can make a one-to-one copy of any website or web app.)

S01  0.58        "texnikani": the REA cartridge (rea1's design) pops up standing on the laptop's top edge, left.
S02  1.32-2.80   "sunʼiy intellektga": the Claude tile pops above it and turns into rea1's 3D slab (port showing);
                 the cartridge flies up and plugs in (click on "oʻrgatish"); an orange progress ring fills round the
                 tile ("orqali") and pulses out when full.
S03  2.75-3.42   "har qanday veb-sayt": a browser window pops in the right zone showing Netflix; the page slides up
                 to Spotify, Airbnb, then lands on the YouTube channel on "veb-sayt" (each site readable ~5 frames).
S04  3.95        "veb-dastur": a phone with the Duolingo welcome screen pops over the window's lower-right corner.
S05  4.70-5.05   the Claude group slides out left.
S06  5.45-5.62   "birga-bir": an empty copy of the window + phone (skeleton pages, "localhost:3000") pops on the left;
                 an orange "1:1" badge stamps on its corner.
S07  6.07-6.95   "nusxasini koʻchirsangiz": an orange scan line sweeps the original left to right while the copy fills
                 in behind a matching line.
S08  7.17        "boʻladi": a green ✓ stamps on the copy. Holds to the end.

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
SRC = f"{ROOT}/sources/REA/4rea.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1920, 1080
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 227
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds)
# words (MMS_FA): Sababi 0.04 · bu 0.44 · texnikani 0.58–1.08 · siz 1.14 · sunʼiy 1.32 · intellektga 1.54–1.92 ·
#   oʻrgatish 2.02–2.26 · orqali 2.30–2.65 · har 2.75 · qanday 2.95–3.21 · veb-sayt 3.25–3.65 · yoki 3.69 ·
#   veb-dastur 3.95–4.51 · ilovalarni 4.61–5.11 · birga-bir 5.49–5.99 · nusxasini 6.07–6.57 ·
#   koʻchirsangiz 6.63–7.09 · boʻladi 7.15–7.49
CHIP_POP = 0.58                   # "texnikani": the cartridge pops on the laptop
CLAUDE_POP = 1.32                 # "sunʼiy intellektga"
TURN_3D = (1.42, 1.80)            # the tile turns into the 3D slab, underside + port showing
CHIP_FLY = (1.84, 2.12)           # the cartridge flies up to the port
CHIP_PLUG = (2.12, 2.22)          # pushed in; click on "oʻrgatish"
RING = (2.24, 2.70)               # progress ring fills ("orqali"); pulse when full
SETTLE_3D = (2.40, 2.80)          # the slab eases to a gentler pose
WIN_POP = 2.75                    # "har": the browser window
FLIPS = [2.93, 3.11, 3.28]        # the page slides up to the next site: Netflix -> Spotify -> Airbnb -> YouTube
FLIP_DUR, LAND_DUR = 0.09, 0.14   # each slide; the last one lands with a small overshoot ("veb-sayt" 3.25)
FLIP = (FLIPS[0], FLIPS[-1] + LAND_DUR)
PHONE_POP = 3.95                  # "veb-dastur"
LEFT_OUT = (4.70, 5.05)           # the Claude group slides out left ("ilovalarni")
COPY_POP = 5.45                   # "birga-bir": the empty copy
BADGE = 5.62                      # the "1:1" badge stamps
SCAN = (6.07, 6.95)               # "nusxasini koʻchirsangiz": scan the original, fill the copy
CHECK = 7.17                      # "boʻladi": ✓

SFX = [  # (time, kind, peak dB, pan -1..1)
    (CHIP_POP + 0.03, "pop", -25, -0.6),
    (CLAUDE_POP + 0.03, "pop", -23, -0.6),
    (CHIP_PLUG[1], "clunk", -22, -0.6),
    (WIN_POP + 0.03, "pop", -24, 0.6),
    (FLIPS[-1] + 0.08, "tick", -25, 0.6),
    (PHONE_POP + 0.03, "pop", -25, 0.7),
    (COPY_POP + 0.03, "pop", -24, -0.6),
    (CHECK + 0.02, "tick", -24, -0.6),
]

# ---------------------------------------------------------------- look / layout
WHITE = (255, 255, 255)
INK = (40, 40, 38)
ORANGE = (217, 119, 87)           # Claude
GREEN = (67, 160, 71)
NAVY = (31, 53, 80)
CART_GREY = (112, 118, 128)
CART_DARK = (84, 90, 100)
GOLD = (212, 169, 74)
LABEL = (243, 237, 224)
CHROME = (236, 236, 236)
SKEL_BG, SKEL = (246, 246, 246), (226, 226, 226)

LOGO_C, LOGO_SIZE = (290.0, 300.0), 250.0   # tile centre and edge (object units = px at depth 0)
SLAB_D = 0.30 * LOGO_SIZE
FOCAL = 1400.0
POSE_3D = (-40.0, -24.0)                    # (tilt back, yaw) in degrees
POSE_SETTLED = (-22.0, -16.0)
PORT_W = 0.60 * LOGO_SIZE
CART_W, CART_H, CART_TAB = 190.0, 220.0, 30.0
CART_S3 = PORT_W * 0.9 / CART_W
CART_IN_DEPTH = CART_TAB + 34.0
CHIP_DESK = (290.0, 752.0)                  # standing on the laptop's top edge: bottom-centre of the cartridge
CHIP_DESK_S = 0.85
RING_R = LOGO_SIZE * 0.80

PAGE_W, PAGE_H = 540.0, 540.0 / 1.85        # page area of a browser window (page_*.png are 2x this)
CHROME_H = 34.0
WIN_W, WIN_H = PAGE_W, PAGE_H + CHROME_H
WIN_R = 14.0
WIN_X, WIN_Y = 1320.0, 140.0                # the original, right zone
COPY_X, COPY_Y = 30.0, 140.0                 # the copy, left zone

S_SCR = 0.36                                # Duolingo screen (520x924) inside the phone
SCR_W, SCR_H = 520 * S_SCR, 924 * S_SCR
BEZEL = 8.0
PH_W, PH_H = SCR_W + 2 * BEZEL, SCR_H + 2 * BEZEL
PH_DX, PH_TOP = 470.0, 380.0                # phone centre x relative to its window's left edge; phone top

REEL = ["netflix", "spotify", "airbnb", "youtube", "netflix"]   # last entry only peeks on the overshoot
DOMAIN = {"youtube": "youtube.com", "airbnb": "airbnb.com", "spotify": "open.spotify.com", "netflix": "netflix.com"}
COPY_URL = "localhost:3000"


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


def ease_in_cubic(x):
    x = clamp(x)
    return x ** 3


def ease_in_out_cubic(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_out_back(x, s=1.70158):
    x = clamp(x)
    return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2


def paint(rgb, alpha=1.0, **kw):
    return skia.Paint(AntiAlias=True, Color4f=skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, alpha), **kw)


def stroke(rgb, width, alpha=1.0, **kw):
    return paint(rgb, alpha, Style=skia.Paint.kStroke_Style, StrokeWidth=width, **kw)


def shadow_paint(alpha, blur, rgb=(0, 0, 0)):
    return paint(rgb, alpha, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


def font(file, size):
    f = skia.Font(skia.Typeface.MakeFromFile(f"{SP}/fonts/{file}"), size)
    f.setSubpixel(True)
    f.setHinting(skia.FontHinting.kNone)
    f.setLinearMetrics(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


F_REA = font("Urbanist-900.ttf", 46)
F_BADGE = font("Urbanist-900.ttf", 30)
F_URL = font("Roboto-Regular.ttf", 14)

CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())
SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def to_skia(arr):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.kRGBA_8888_ColorType,
                                alphaType=skia.kUnpremul_AlphaType)


def load_arr(name):
    return np.array(Image.open(f"{SP}/assets/{name}").convert("RGBA"))


def load(name):
    return to_skia(load_arr(name)).withDefaultMipmaps()


IMG_CLAUDE = load("claude.png")
PAGES = {n: load(f"page_{n}.png") for n in DOMAIN}
IMG_DUO = load("duo_screen.png")


def silhouette(img_arr, size):
    im = Image.fromarray(img_arr).resize((size, size), Image.LANCZOS)
    a = np.array(im)
    a[..., :3] = 255
    return to_skia(a)


IMG_CLAUDE_SIL = silhouette(load_arr("claude.png"), 260)


def pop_scale(t, t0, dur=0.36, s0=0.55, back=1.8):
    u = (t - t0) / dur
    return s0 + (1 - s0) * ease_out_back(u, back), smooth(u / 0.3), u


# ---------------------------------------------------------------- S01-S02: Claude slab + REA cartridge (from rea1)
def left_out_dx(t):
    return -760 * ease_in_cubic(prog(t, LEFT_OUT))


def draw_cartridge(c):
    """the cartridge in its local px: body 0..CART_W x 0..CART_H, connector tab above it (y -CART_TAB..0)"""
    c.drawRRect(rrect(4, 16, CART_W, CART_H, 18), shadow_paint(0.35, 14))
    c.drawRRect(rrect(22, -CART_TAB, CART_W - 44, CART_TAB + 10, 6), paint(CART_DARK))
    for i in range(9):
        x = 34 + i * (CART_W - 68 - 8) / 8
        c.drawRect(skia.Rect.MakeXYWH(x, -CART_TAB + 6, 8, CART_TAB - 8), paint(GOLD))
    c.drawRRect(rrect(0, 0, CART_W, CART_H, 18), paint(CART_GREY))
    c.drawRRect(rrect(18, 20, CART_W - 36, 146, 10), paint(LABEL))
    gx, gy, gr = CART_W / 2 - 6, 70, 25
    c.drawCircle(gx, gy, gr, stroke(NAVY, 9))
    c.drawLine(gx + gr * 0.72, gy + gr * 0.72, gx + gr * 1.55, gy + gr * 1.55,
               stroke(NAVY, 11, StrokeCap=skia.Paint.kRound_Cap))
    tw = F_REA.measureText("REA")
    c.drawString("REA", CART_W / 2 - tw / 2, 152, F_REA, paint(NAVY))
    for y in (182, 194, 206):
        c.drawRRect(rrect(40, y, CART_W - 80, 5, 2.5), paint(CART_DARK))


CART_SRC = (0.0, -CART_TAB, CART_W, CART_H)


class Proj:
    """object space (x right, y down, z away from the viewer; the tile's front face at z = 0) -> screen"""

    def __init__(self, cx, cy, rx, ry, s):
        self.cx, self.cy, self.s = cx, cy, s
        self.cx_, self.sx_ = math.cos(math.radians(rx)), math.sin(math.radians(rx))
        self.cy_, self.sy_ = math.cos(math.radians(ry)), math.sin(math.radians(ry))

    def __call__(self, x, y, z):
        x, y, z = x * self.s, y * self.s, z * self.s
        x1 = x * self.cy_ + z * self.sy_
        z1 = -x * self.sy_ + z * self.cy_
        y2 = y * self.cx_ - z1 * self.sx_
        z2 = y * self.sx_ + z1 * self.cx_
        k = FOCAL / (FOCAL + z2)
        return skia.Point(self.cx + x1 * k, self.cy + y2 * k)


def quad_matrix(src, quad):
    x0, y0, x1, y1 = src
    m = skia.Matrix()
    ok = m.setPolyToPoly([skia.Point(x0, y0), skia.Point(x1, y0), skia.Point(x1, y1), skia.Point(x0, y1)], quad)
    return m if ok else None


def slab_pose(t):
    k = ease_out_back(prog(t, TURN_3D), 1.3)
    k2 = ease_in_out_cubic(prog(t, SETTLE_3D))
    rx = lerp(lerp(0, POSE_3D[0], k), POSE_SETTLED[0], k2)
    ry = lerp(lerp(0, POSE_3D[1], k), POSE_SETTLED[1], k2)
    ry += smooth(prog(t, TURN_3D)) * 3.0 * math.sin(2 * math.pi * (t - TURN_3D[1]) / 2.6)
    return rx, ry


def slab_proj(t):
    u = (t - CLAUDE_POP) / 0.36
    s = 0.3 + 0.7 * ease_out_back(u, 2.2)
    s *= 1 + 0.08 * math.sin(math.pi * prog(t, (CHIP_PLUG[1], CHIP_PLUG[1] + 0.20)))     # the click
    s *= 1 + 0.07 * math.sin(math.pi * prog(t, (RING[1], RING[1] + 0.22)))              # ring full
    bob = 6 * math.sin(2 * math.pi * (t - CLAUDE_POP) / 2.4)
    rx, ry = slab_pose(t)
    return Proj(LOGO_C[0] + left_out_dx(t), LOGO_C[1] + bob, rx, ry, s), smooth(u / 0.25), u


def draw_slab(c, pr, rx, ry):
    h = LOGO_SIZE / 2

    def face(z):
        return [pr(-h, -h, z), pr(h, -h, z), pr(h, h, z), pr(-h, h, z)]

    if abs(rx) + abs(ry) > 0.3:
        sw = IMG_CLAUDE_SIL.width()
        n = int(SLAB_D * pr.s / 1.6) + 2
        for i in range(n, 0, -1):
            f = i / n
            col = tuple(int(lerp(a, b, f)) for a, b in zip((196, 100, 70), (150, 70, 48)))
            m = quad_matrix((0, 0, sw, sw), face(SLAB_D * f))
            if m is None:
                continue
            p = skia.Paint(AntiAlias=True, ColorFilter=skia.ColorFilters.Blend(
                skia.Color(*col), skia.BlendMode.kModulate))
            c.save()
            c.concat(m)
            c.drawImage(IMG_CLAUDE_SIL, 0, 0, SMP, p)
            c.restore()
        if rx < -2:
            pw = PORT_W / 2
            z0, z1 = SLAB_D * 0.22, SLAB_D * 0.78
            port = skia.Path()
            for j, (x, z) in enumerate(((-pw, z0), (pw, z0), (pw, z1), (-pw, z1))):
                pt = pr(x, h, z)
                port.moveTo(pt) if j == 0 else port.lineTo(pt)
            port.close()
            c.drawPath(port, paint((46, 24, 18)))
            c.drawLine(pr(-pw, h, z1), pr(pw, h, z1), stroke((232, 150, 115), 2, 0.8))
    m = quad_matrix((0, 0, IMG_CLAUDE.width(), IMG_CLAUDE.height()), face(0))
    if m is not None:
        c.save()
        c.concat(m)
        c.drawImage(IMG_CLAUDE, 0, 0, CUBIC, skia.Paint(AntiAlias=True))
        c.restore()


def cart_plugged_quad(pr, depth):
    k, h, zc = CART_S3, LOGO_SIZE / 2, SLAB_D / 2
    x0, x1 = -CART_W * k / 2, CART_W * k / 2
    y0 = h - depth * k
    y1 = y0 + (CART_H + CART_TAB) * k
    return [pr(x0, y0, zc), pr(x1, y0, zc), pr(x1, y1, zc), pr(x0, y1, zc)]


def cart_desk_quad(s):
    bx, by = CHIP_DESK
    w, hh = CART_W * s, (CART_H + CART_TAB) * s
    return [skia.Point(bx - w / 2, by - hh), skia.Point(bx + w / 2, by - hh), skia.Point(bx + w / 2, by),
            skia.Point(bx - w / 2, by)]


def draw_chip(c, t, pr):
    if t < CHIP_POP:
        return
    u = (t - CHIP_POP) / 0.26
    a = smooth(u / 0.2)
    if t < CHIP_FLY[0]:
        bob = -8 * math.sin(2 * math.pi * max(0.0, t - CHIP_POP - 0.26) / 1.1)
        bob *= 1 - smooth(prog(t, (CHIP_FLY[0] - 0.25, CHIP_FLY[0])))
        quad = [skia.Point(q.x(), q.y() + bob) for q in cart_desk_quad(CHIP_DESK_S * (0.2 + 0.8 * ease_out_back(u, 2.0)))]
        clip = None
    elif t < CHIP_FLY[1]:
        k = ease_in_out_cubic(prog(t, CHIP_FLY))
        q0, q1 = cart_desk_quad(CHIP_DESK_S), cart_plugged_quad(pr, 0.0)
        lift = -90 * math.sin(math.pi * k)
        quad = [skia.Point(lerp(p.x(), q.x(), k), lerp(p.y(), q.y(), k) + lift) for p, q in zip(q0, q1)]
        clip = None
    else:
        depth = CART_IN_DEPTH * ease_out_cubic(prog(t, CHIP_PLUG))
        quad = cart_plugged_quad(pr, depth)
        h, zc = LOGO_SIZE / 2, SLAB_D / 2
        A, B, O = pr(-2 * h, h, zc), pr(2 * h, h, zc), pr(0, 0, zc)
        dx, dy = B.x() - A.x(), B.y() - A.y()
        L = math.hypot(dx, dy)
        nx, ny = -dy / L, dx / L
        if (O.x() - A.x()) * nx + (O.y() - A.y()) * ny > 0:
            nx, ny = -nx, -ny
        big = 3000
        clip = skia.Path()
        clip.moveTo(A.x() - dx / L * big, A.y() - dy / L * big)
        clip.lineTo(B.x() + dx / L * big, B.y() + dy / L * big)
        clip.lineTo(B.x() + dx / L * big + nx * big, B.y() + dy / L * big + ny * big)
        clip.lineTo(A.x() - dx / L * big + nx * big, A.y() - dy / L * big + ny * big)
        clip.close()
    m = quad_matrix(CART_SRC, quad)
    if m is None:
        return
    c.save()
    if clip is not None:
        c.clipPath(clip, skia.ClipOp.kIntersect, True)
    if a < 0.998:
        c.saveLayer(None, skia.Paint(Alphaf=a))
    c.concat(m)
    draw_cartridge(c)
    if a < 0.998:
        c.restore()
    c.restore()


def draw_ring(c, t, o):
    """the progress ring round the tile: a faint track + an orange arc filling clockwise from 12 o'clock;
    when full it holds a moment, pulses out and fades"""
    if t < RING[0] - 0.12 or t > RING[1] + 0.55:
        return
    a = smooth(prog(t, (RING[0] - 0.12, RING[0]))) * (1 - smooth(prog(t, (RING[1] + 0.20, RING[1] + 0.50))))
    r = RING_R * (0.9 + 0.1 * ease_out_cubic(prog(t, (RING[0] - 0.12, RING[0] + 0.1))))
    c.drawCircle(o.x(), o.y(), r, stroke(WHITE, 10, 0.35 * a))
    sweep = 360 * ease_in_out_cubic(prog(t, RING))
    if sweep > 0.5:
        p = skia.Path()
        p.addArc(skia.Rect.MakeLTRB(o.x() - r, o.y() - r, o.x() + r, o.y() + r), -90, sweep)
        c.drawPath(p, stroke(ORANGE, 10, a, StrokeCap=skia.Paint.kRound_Cap))
    k = prog(t, (RING[1], RING[1] + 0.45))
    if 0 < k < 1:
        c.drawCircle(o.x(), o.y(), r * (1 + 0.28 * ease_out_cubic(k)), stroke(ORANGE, 10 * (1 - k) + 2, 1 - smooth(k)))


def draw_left(c, t):
    if t < CHIP_POP or t > LEFT_OUT[1]:
        return
    if t < CLAUDE_POP:
        draw_chip(c, t, None)
        return
    pr, a, u = slab_proj(t)
    rx, ry = slab_pose(t)
    draw_ring(c, t, pr(0, 0, 0))
    rot = -24 * (1 - ease_out_cubic(u))
    c.save()
    c.translate(pr.cx, pr.cy)
    c.rotate(rot)
    c.translate(-pr.cx, -pr.cy)
    p = skia.Paint(AntiAlias=True, Alphaf=a)
    p.setImageFilter(skia.ImageFilters.DropShadow(0, 10, 12, 12, skia.Color4f(0, 0, 0, 0.30)))
    c.saveLayer(None, p)
    draw_slab(c, pr, rx, ry)
    c.restore()
    c.restore()
    draw_chip(c, t, pr)
    k = prog(t, (CHIP_PLUG[1], CHIP_PLUG[1] + 0.45))
    if 0 < k < 1:
        o = pr(0, 0, 0)
        c.drawCircle(o.x(), o.y(), LOGO_SIZE * (0.55 + 0.25 * ease_out_cubic(k)),
                     stroke(ORANGE, 12 * (1 - k) + 2, 1 - smooth(k)))


# ---------------------------------------------------------------- browser window + phone
def draw_window(c, x, y, url, page_fn):
    """a light browser window: chrome bar (traffic lights + URL pill) over a page area that page_fn fills
    (called with the canvas clipped to the page rect and the rect)"""
    c.drawRRect(rrect(x, y + 14, WIN_W, WIN_H, WIN_R), shadow_paint(0.38, 22))
    win = rrect(x, y, WIN_W, WIN_H, WIN_R)
    c.drawRRect(win, paint(WHITE))
    c.save()
    c.clipRRect(win, skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, WIN_W, CHROME_H), paint(CHROME))
    for i, col in enumerate(((255, 95, 87), (254, 188, 46), (40, 200, 64))):
        c.drawCircle(x + 18 + i * 17, y + CHROME_H / 2, 5.5, paint(col))
    ux, uw = x + 80, WIN_W - 100
    c.drawRRect(rrect(ux, y + 6, uw, CHROME_H - 12, (CHROME_H - 12) / 2), paint(WHITE))
    tw = F_URL.measureText(url)
    c.drawString(url, ux + uw / 2 - tw / 2, y + CHROME_H / 2 + 5, F_URL, paint((95, 95, 95)))
    page = skia.Rect.MakeXYWH(x, y + CHROME_H, PAGE_W, PAGE_H)
    c.clipRect(page, skia.ClipOp.kIntersect, True)
    page_fn(c, page)
    c.restore()
    c.drawRRect(win, stroke((210, 210, 210), 1.2))


def draw_phone(c, cx, top, screen_fn):
    x0 = cx - PH_W / 2
    c.drawRRect(rrect(x0, top + 14, PH_W, PH_H, 34), shadow_paint(0.40, 20))
    c.drawRRect(rrect(x0, top, PH_W, PH_H, 34), paint((22, 22, 24)))
    scr = rrect(cx - SCR_W / 2, top + BEZEL, SCR_W, SCR_H, 27)
    c.drawRRect(scr, paint(WHITE))
    c.save()
    c.clipRRect(scr, skia.ClipOp.kIntersect, True)
    screen_fn(c, skia.Rect.MakeXYWH(cx - SCR_W / 2, top + BEZEL, SCR_W, SCR_H))
    c.drawRRect(rrect(cx - 23, top + BEZEL + 7, 46, 13, 6.5), paint((22, 22, 24)))
    c.restore()


def page_img(img):
    def fn(c, r):
        c.drawImageRect(img, r, SMP, skia.Paint(AntiAlias=True))
    return fn


def skeleton_page(c, r):
    """an unbuilt page: grey header bar, a sidebar and a grid of cards"""
    x, y, w, h = r.x(), r.y(), r.width(), r.height()
    c.drawRect(r, paint(SKEL_BG))
    c.drawRRect(rrect(x + 14, y + 12, w * 0.18, 16, 8), paint(SKEL))
    c.drawRRect(rrect(x + w * 0.30, y + 10, w * 0.42, 20, 10), paint(SKEL))
    for i in range(5):
        c.drawRRect(rrect(x + 14, y + 52 + i * 26, w * 0.15, 12, 6), paint(SKEL))
    cw, ch = w * 0.225, h * 0.30
    for j in range(2):
        for i in range(3):
            cx0 = x + w * 0.22 + i * (cw + w * 0.03)
            cy0 = y + 48 + j * (ch + 26)
            c.drawRRect(rrect(cx0, cy0, cw, ch, 8), paint(SKEL))
            c.drawRRect(rrect(cx0, cy0 + ch + 7, cw * 0.8, 8, 4), paint(SKEL))


def skeleton_screen(c, r):
    x, y, w, h = r.x(), r.y(), r.width(), r.height()
    c.drawRect(r, paint(WHITE))
    c.drawCircle(x + w / 2, y + h * 0.33, w * 0.24, paint(SKEL))
    c.drawRRect(rrect(x + w * 0.25, y + h * 0.53, w * 0.50, 16, 8), paint(SKEL))
    c.drawRRect(rrect(x + w * 0.15, y + h * 0.61, w * 0.70, 10, 5), paint(SKEL))
    c.drawRRect(rrect(x + w * 0.08, y + h * 0.81, w * 0.84, 24, 10), paint(SKEL))
    c.drawRRect(rrect(x + w * 0.08, y + h * 0.90, w * 0.84, 24, 10), paint(SKEL))


def float_dy(t, phase):
    return 5 * math.sin(2 * math.pi * t / 2.8 + phase)


def popped(c, t, t0, cx, cy, draw, rot0=6.0):
    """draw() under an overshoot pop about (cx, cy)"""
    if t < t0:
        return
    s, a, u = pop_scale(t, t0)
    c.save()
    c.translate(cx, cy)
    c.rotate(rot0 * (1 - ease_out_cubic(u)))
    c.scale(s, s)
    c.translate(-cx, -cy)
    if a < 0.998:
        c.saveLayer(None, skia.Paint(Alphaf=a))
    draw()
    if a < 0.998:
        c.restore()
    c.restore()


# ---------------------------------------------------------------- S03-S04: the original (right)
def reel_pos(t):
    pos = sum(ease_in_out_cubic(prog(t, (f, f + FLIP_DUR))) for f in FLIPS[:-1])
    return pos + ease_out_back(prog(t, (FLIPS[-1], FLIPS[-1] + LAND_DUR)), 1.4)


def reel_page(c, r, pos):
    for i, name in enumerate(REEL):
        dy = (i - pos) * PAGE_H
        if abs(dy) < PAGE_H:
            c.drawImageRect(PAGES[name], skia.Rect.MakeXYWH(r.x(), r.y() + dy, PAGE_W, PAGE_H), SMP,
                            skia.Paint(AntiAlias=True))


def group_x(win_x):
    return win_x - 10, win_x + PH_DX + PH_W / 2 + 10


def scan_s(t):
    return ease_in_out_cubic(prog(t, SCAN))


def draw_scan_line(c, t, gx0, gx1, y0, y1):
    s = scan_s(t)
    if not (SCAN[0] < t < SCAN[1] + 0.12):
        return None
    a = smooth(prog(t, (SCAN[0], SCAN[0] + 0.08))) * (1 - smooth(prog(t, (SCAN[1], SCAN[1] + 0.12))))
    x = lerp(gx0, gx1, s)
    c.drawRect(skia.Rect.MakeLTRB(x - 40, y0, x, y1), paint(ORANGE, 0.10 * a))
    c.drawRRect(rrect(x - 2.5, y0, 5, y1 - y0, 2.5), paint(ORANGE, a))
    return x


def draw_original(c, t):
    if t < WIN_POP:
        return
    dy = float_dy(t, 0.0)
    wy = WIN_Y + dy
    pos = reel_pos(t)
    url = DOMAIN[REEL[min(int(round(pos)), len(REEL) - 1)]]
    popped(c, t, WIN_POP, WIN_X + WIN_W / 2, wy + WIN_H / 2,
           lambda: draw_window(c, WIN_X, wy, url, lambda cc, r: reel_page(cc, r, pos)))
    popped(c, t, PHONE_POP, WIN_X + PH_DX, PH_TOP + dy + PH_H / 2,
           lambda: draw_phone(c, WIN_X + PH_DX, PH_TOP + dy, page_img(IMG_DUO)), rot0=-7.0)
    gx0, gx1 = group_x(WIN_X)
    draw_scan_line(c, t, gx0, gx1, WIN_Y - 16 + dy, PH_TOP + PH_H + 16 + dy)


# ---------------------------------------------------------------- S06-S08: the copy (left)
def revealed(full_fn, skel_fn, edge_x):
    """skeleton, with the real content showing left of edge_x"""
    def fn(c, r):
        skel_fn(c, r)
        if edge_x is None or edge_x <= r.left():
            return
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(r.left(), r.top(), min(edge_x, r.right()), r.bottom()), skia.ClipOp.kIntersect,
                   True)
        full_fn(c, r)
        c.restore()
    return fn


def stamp(c, t, t0, cx, cy, rgb, draw_mark, r=36.0):
    if t < t0:
        return
    u = (t - t0) / 0.22
    s = lerp(1.7, 1.0, ease_out_cubic(u)) * (1 + 0.06 * math.sin(math.pi * prog(t, (t0 + 0.2, t0 + 0.36))))
    a = smooth(u / 0.4)
    c.save()
    c.translate(cx, cy)
    c.rotate(-12 * (1 - ease_out_cubic(u)))
    c.scale(s, s)
    c.drawCircle(0, 5, r, shadow_paint(0.30 * a, 8))
    c.drawCircle(0, 0, r, paint(rgb, a))
    draw_mark(c, a)
    c.restore()


def mark_11(c, a):
    tw = F_BADGE.measureText("1:1")
    c.drawString("1:1", -tw / 2, 11, F_BADGE, paint(WHITE, a))


def mark_check(c, a):
    p = skia.Path()
    p.moveTo(-15, 1)
    p.lineTo(-5, 12)
    p.lineTo(16, -11)
    c.drawPath(p, stroke(WHITE, 7, a, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))


def draw_copy(c, t):
    if t < COPY_POP:
        return
    dy = float_dy(t, math.pi)
    wy = COPY_Y + dy
    gx0, gx1 = group_x(COPY_X)
    edge = lerp(gx0, gx1, scan_s(t)) if t > SCAN[0] else None
    if t >= SCAN[1] + 0.12:
        edge = 1e9
    popped(c, t, COPY_POP, COPY_X + WIN_W / 2, wy + WIN_H / 2,
           lambda: draw_window(c, COPY_X, wy, COPY_URL, revealed(page_img(PAGES["youtube"]), skeleton_page, edge)),
           rot0=-6.0)
    popped(c, t, COPY_POP + 0.08, COPY_X + PH_DX, PH_TOP + dy + PH_H / 2,
           lambda: draw_phone(c, COPY_X + PH_DX, PH_TOP + dy, revealed(page_img(IMG_DUO), skeleton_screen, edge)),
           rot0=7.0)
    draw_scan_line(c, t, gx0, gx1, COPY_Y - 16 + dy, PH_TOP + PH_H + 16 + dy)
    stamp(c, t, BADGE, COPY_X + 8, wy - 4, ORANGE, mark_11)
    stamp(c, t, CHECK, COPY_X + WIN_W - 8, wy - 4, GREEN, mark_check)


# ---------------------------------------------------------------- frame
def compose(frame, t, out):
    out[:] = frame
    surf = skia.Surface(out)
    c = surf.getCanvas()
    draw_left(c, t)
    draw_original(c, t)
    draw_copy(c, t)
    return out


MOVES = [  # (start, end, samples)
    (CHIP_POP, CHIP_POP + 0.26, 8), (CLAUDE_POP, CLAUDE_POP + 0.3, 8), (TURN_3D[0], TURN_3D[1], 8),
    (CHIP_FLY[0], CHIP_PLUG[1] + 0.1, 12), (WIN_POP, WIN_POP + 0.07, 8), *[(f, f + LAND_DUR, 10) for f in FLIPS],
    (PHONE_POP, PHONE_POP + 0.3, 8), (LEFT_OUT[0], LEFT_OUT[1], 10), (COPY_POP, COPY_POP + 0.38, 8),
    (BADGE, BADGE + 0.2, 6), (SCAN[0], SCAN[1], 6), (CHECK, CHECK + 0.2, 6),
]
SHUTTER = 0.5


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b:
            n = max(n, k)
    return n


def render_frame(frame, t, out):
    if t < CHIP_POP - 0.5 / FPS:
        out[:] = frame
        return out
    n = blur_samples(t)
    if n == 1:
        return compose(frame, t, out)
    acc = np.zeros(out.shape, np.float32)
    for k in range(n):
        ts = t + ((k + 0.5) / n - 0.5) * SHUTTER / FPS
        acc += compose(frame, clamp(ts, 0.0, END - 1e-4), out)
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
    return min(round(t * FPS), NFRAMES - 1) / FPS


def preview(times, scale=0.4, name="sheet"):
    tiles = []
    for t in times:
        t = snap(t)
        fr = grab(t)
        out = render_frame(fr, t, np.zeros_like(fr))
        im = Image.fromarray(out[..., :3])
        im.save(f"{SP}/prev/full_{t:.2f}.jpg", quality=90)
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
        if i % 30 == 0:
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
        Image.fromarray(render_frame(grab(t), t, np.zeros((H, W, 4), np.uint8))[..., :3]).save(
            f"{SP}/prev/still_{t:.2f}.png")
        print(f"{SP}/prev/still_{t:.2f}.png")
    elif sys.argv[1] == "full":
        full(sys.argv[2])
    elif sys.argv[1] == "info":
        print(dict(END=END, window=(WIN_X, WIN_Y, WIN_X + WIN_W, WIN_Y + WIN_H),
                   phone=(WIN_X + PH_DX - PH_W / 2, PH_TOP, WIN_X + PH_DX + PH_W / 2, PH_TOP + PH_H),
                   copy_group=group_x(COPY_X)))
