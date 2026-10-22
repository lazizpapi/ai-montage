"""REA 1 montage (sources/REA/1rea.mp4, 8.81 s, 1920x1080 29.97 fps): plug REA into Claude -> one prompt -> Duolingo.

"Mana shu sunʼiy intellektga xuddi mana shu texnikani ulaganimdan keyin, Claude sunʼiy intellekti bor-yoʻgʻi
 bittagina prompt orqali Duolingo ilovasini noldan toʻliq yasab berdi."
 (Once I plugged this exact technique into this AI, Claude built the Duolingo app from scratch with one prompt.)

S01  0.25        Claude tile pops over the monitor (left zone).
S02  1.30-2.86   "texnikani": the tile turns into a 3D slab, tilting back so its underside shows a port. As his hands
                 land on the desk (~2.27) the REA cartridge (our own design: grey cartridge, magnifier + "REA" label)
                 pops up on the desk between them, flies up and plugs into the port (click + orange ring, ~2.86).
S03  3.00-3.40   the slab eases to a gentler 3D pose; "Claude": a bump.
S04  4.06-5.86   a chat bar rises low centre; an orange "1" badge stamps on "bittagina"; a prompt types itself;
                 send is pressed on "orqali". Logo, cartridge and bar leave; the camera pushes in 15 % anchored
                 on the top-right corner, so the speaker moves left and the right side opens up.
S05  5.53-5.83   "Duolingo": the owl (1.5x) leaps up from below the frame on the right and lands (squash).
S06  7.02-8.81   "noldan": a phone pops in the right zone, the welcome screen's pieces drop in one by one, the owl
                 hops into its place on the screen on "toʻliq" and waves its wing to the end.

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
SRC = f"{ROOT}/sources/REA/1rea.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1920, 1080
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 264
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds)
# words (MMS_FA): Mana 0.04 · shu 0.24 · sunʼiy 0.32 · intellektga 0.44–0.96 · xuddi 1.04 · mana 1.30 · shu 1.48 ·
#   texnikani 1.58–2.02 · ulaganimdan 2.04–2.52 · keyin 2.56–2.88 · Claude 3.16–3.40 · sunʼiy 3.40 ·
#   intellekti 3.60–4.04 · bor-yoʻgʻi 4.11–4.46 · bittagina 4.53–4.95 · prompt 5.01–5.27 · orqali 5.33–5.69 ·
#   Duolingo 5.83–6.29 · ilovasini 6.35–6.83 · noldan 7.03–7.45 · toʻliq 7.77–8.07 · yasab 8.11 · berdi 8.37–8.65
CLAUDE_POP = 0.25                 # "sunʼiy intellektga"
TURN_3D = (1.30, 1.80)            # "texnikani": the tile turns into a 3D slab, underside + port showing
CHIP_POP = 2.25                   # his hands land on the desk (~2.27): the cartridge pops up between them
CHIP_FLY = (3.25, 3.58)           # sits on the desk a full second, then flies up to just under the port
CHIP_PLUG = (3.58, 3.68)          # slides in; click at the end ("intellekti")
SETTLE_3D = (3.80, 4.20)          # the slab eases to a gentler pose
NOTCH = 3.14                      # "Claude": a bump (the chip is still on the desk)
ZOOM = (5.40, 5.90)               # camera push-in, anchored top-right
BAR_IN = (4.06, 4.40)             # chat bar rises
BADGE = 4.50                      # "bittagina": the "1" stamps
TYPE = (4.62, 5.28)               # prompt types
SEND = 5.40                       # "orqali": send pressed
LEFT_OUT = (5.50, 5.82)           # logo + cartridge slide out left
BAR_OUT = (5.56, 5.86)            # bar drops out
OWL_UP = (5.53, 5.83)             # owl leaps up from below, lands on "Duolingo"
PHONE_POP = 7.02                  # "noldan"
PIECES_AT = [7.12, 7.24, 7.36, 7.48]   # wordmark, tagline, GET STARTED, I ALREADY HAVE AN ACCOUNT drop in
HOP = (7.10, 7.77)                # owl hops from the desk into its place on the screen, lands on "toʻliq"
WAVE = 7.98                       # the owl waves (to the end)

# sounds (sfx.py): (time, kind, peak dB, pan -1..1)
SFX = [
    (CLAUDE_POP + 0.03, "pop", -23, -0.6),
    (CHIP_POP + 0.03, "pop", -25, 0.1),
    (CHIP_PLUG[1], "clunk", -22, -0.6),
    (BADGE + 0.02, "pop", -25, -0.3),
    (SEND + 0.01, "tick", -26, 0.2),
    (OWL_UP[1], "pop", -22, 0.6),
    (HOP[1], "tick", -25, 0.6),
]

PROMPT = "Duolingo ilovasini noldan yasab ber"

# ---------------------------------------------------------------- look / layout
WHITE = (255, 255, 255)
INK = (40, 40, 38)
ORANGE = (217, 119, 87)          # Claude
NAVY = (31, 53, 80)
CART_GREY = (112, 118, 128)
CART_DARK = (84, 90, 100)
GOLD = (212, 169, 74)
LABEL = (243, 237, 224)
FLOOR = (229, 229, 229)

LOGO_C, LOGO_SIZE = (430.0, 410.0), 340.0   # tile centre and edge (object units = px at depth 0)
SLAB_D = 0.30 * LOGO_SIZE                   # slab thickness
FOCAL = 1400.0                              # perspective camera distance
POSE_3D = (-40.0, -24.0)                    # (tilt back, yaw) in degrees: the underside faces the viewer
POSE_SETTLED = (-22.0, -16.0)
PORT_W = 0.60 * LOGO_SIZE                   # the port on the underside, centred, spanning z 0.22-0.78 of the depth
CART_W, CART_H, CART_TAB = 190.0, 220.0, 30.0   # cartridge local px: body 0..W x 0..H, tab -TAB..0
CART_S3 = PORT_W * 0.9 / CART_W              # cartridge local px -> object units when plugged
CART_IN_DEPTH = CART_TAB + 34.0              # local px that disappear into the port
CHIP_DESK = (1090.0, 995.0)                  # between his hands on the desk: bottom-centre of the cartridge
CHIP_DESK_S = 1.15                           # its size on the desk (x CART)

BAR_CX, BAR_CY, BAR_W, BAR_H, BAR_R = 960.0, 912.0, 860.0, 96.0, 30.0
BADGE_C, BADGE_R = (BAR_CX - BAR_W / 2 + 6, BAR_CY - BAR_H / 2 - 4), 40.0

ZOOM_S, ZOOM_ANCHOR = 1.15, (1920.0, 0.0)

OWL_SCALE = 0.75                             # of the @2x sprites = 1.5x the sheet's size
OWL_STAND = (1712.0, 1000.0)                 # owl standing: centre x, feet y
OWL_START_Y = 1500.0

S_SCR = 0.74                                 # welcome screen (520x924 px) scale inside the phone
SCR_W, SCR_H = 520 * S_SCR, 924 * S_SCR
BEZEL = 13.0
PH_CX, PH_TOP = 1625.0, 140.0
PH_W, PH_H = SCR_W + 2 * BEZEL, SCR_H + 2 * BEZEL
SCR_X0, SCR_Y0 = PH_CX - SCR_W / 2, PH_TOP + BEZEL
# piece origins in screen px (prep.py boxes minus its 2 px pad)
PIECES = [("scr_word.png", 140, 466), ("scr_tag.png", 62, 549), ("scr_btn1.png", 19, 744), ("scr_btn2.png", 18, 831)]
SCR_OWL_O = (174, 186)
SCR_FLOOR = (176, 410, 339, 424)
# the wave: wing split from the body along the joint line, rotated about the shoulder (scr_owl.png px)
WING_P1, WING_P2 = (70.0, 48.0), (42.0, 108.0)
WING_PIVOT = (52.0, 96.0)
WING_OVERLAP = 12.0
WAVE_AMP, WAVE_HZ = 16.0, 2.6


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
F_BADGE = font("Urbanist-900.ttf", 50)
F_PROMPT = font("Roboto-Regular.ttf", 33)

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
IMG_JUMP = load("owl_jump@2x.png")
IMG_HAPPY = load("owl_happy@2x.png")


def silhouette(img_arr, size):
    """the tile's alpha at the size it is drawn, as a white image (tinted per layer for the slab's sides)"""
    im = Image.fromarray(img_arr).resize((size, size), Image.LANCZOS)
    a = np.array(im)
    a[..., :3] = 255
    return to_skia(a)


CLAUDE_ARR = load_arr("claude.png")
IMG_CLAUDE_SIL = silhouette(CLAUDE_ARR, 320)
IMG_PIECES = [(load(n), x, y) for n, x, y in PIECES]


def split_wing():
    """scr_owl.png -> (body, wing): the half-planes either side of the wing joint; the wing keeps a 12 px strip
    past the cut, painted wing-green, so rotating it never opens a gap (it is drawn behind the body)"""
    a = load_arr("scr_owl.png").astype(np.float32)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32) + 0.5
    (x1, y1), (x2, y2) = WING_P1, WING_P2
    L = math.hypot(x2 - x1, y2 - y1)
    d = ((x2 - x1) * (yy - y1) - (y2 - y1) * (xx - x1)) / L      # > 0 on the wing side
    body = a.copy()
    body[..., 3] *= np.clip(0.5 - d, 0, 1)
    wing = a.copy()
    green = a[20, 22, :3]
    strip = (d < 0) & (d > -WING_OVERLAP)
    wing[strip, :3] = green
    wing[..., 3] *= np.clip(d + WING_OVERLAP, 0, 1)
    return to_skia(body.round().astype(np.uint8)).withDefaultMipmaps(), \
        to_skia(wing.round().astype(np.uint8)).withDefaultMipmaps(), (w, h)


IMG_OWL_BODY, IMG_OWL_WING, SCR_OWL_WH = split_wing()


def draw_img(c, img, cx, cy, w, h, alpha=1.0, shadow=0.0, rot=0.0, sx=1.0, sy=1.0, anchor_bottom=False):
    """image centred on (cx, cy) (or with its bottom edge on cy), with optional drop shadow"""
    c.save()
    c.translate(cx, cy)
    c.rotate(rot)
    c.scale(sx, sy)
    p = skia.Paint(AntiAlias=True, Alphaf=alpha)
    if shadow > 0:
        sz = max(w, h)
        p.setImageFilter(skia.ImageFilters.DropShadow(0, sz * 0.035, sz * 0.04, sz * 0.04,
                                                      skia.Color4f(0, 0, 0, shadow)))
    top = -h if anchor_bottom else -h / 2
    c.drawImageRect(img, skia.Rect.MakeXYWH(-w / 2, top, w, h), CUBIC, p)
    c.restore()


def bezier_y(u, y0, yc, y1):
    return (1 - u) ** 2 * y0 + 2 * u * (1 - u) * yc + u * u * y1


# ---------------------------------------------------------------- S01-S03: Claude 3D slab + REA cartridge
def left_out_dx(t):
    return -780 * ease_in_cubic(prog(t, LEFT_OUT))


def draw_cartridge(c):
    """the cartridge in its local px: body 0..CART_W x 0..CART_H, connector tab above it (y -CART_TAB..0)"""
    c.drawRRect(rrect(4, 16, CART_W, CART_H, 18), shadow_paint(0.35, 14))
    c.drawRRect(rrect(22, -CART_TAB, CART_W - 44, CART_TAB + 10, 6), paint(CART_DARK))
    for i in range(9):
        x = 34 + i * (CART_W - 68 - 8) / 8
        c.drawRect(skia.Rect.MakeXYWH(x, -CART_TAB + 6, 8, CART_TAB - 8), paint(GOLD))
    c.drawRRect(rrect(0, 0, CART_W, CART_H, 18), paint(CART_GREY))
    # label
    c.drawRRect(rrect(18, 20, CART_W - 36, 146, 10), paint(LABEL))
    gx, gy, gr = CART_W / 2 - 6, 70, 25
    c.drawCircle(gx, gy, gr, paint(NAVY, Style=skia.Paint.kStroke_Style, StrokeWidth=9))
    c.drawLine(gx + gr * 0.72, gy + gr * 0.72, gx + gr * 1.55, gy + gr * 1.55,
               paint(NAVY, Style=skia.Paint.kStroke_Style, StrokeWidth=11, StrokeCap=skia.Paint.kRound_Cap))
    tw = F_REA.measureText("REA")
    c.drawString("REA", CART_W / 2 - tw / 2, 152, F_REA, paint(NAVY))
    # grip ridges
    for y in (182, 194, 206):
        c.drawRRect(rrect(40, y, CART_W - 80, 5, 2.5), paint(CART_DARK))


CART_SRC = (0.0, -CART_TAB, CART_W, CART_H)


class Proj:
    """object space (x right, y down, z away from the viewer; the tile's front face at z = 0) -> screen,
    rotated by tilt rx about x and yaw ry about y, seen by a perspective camera FOCAL px away"""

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
    """(tilt, yaw) of the Claude slab in degrees"""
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
    s *= 1 + 0.12 * math.sin(math.pi * prog(t, (NOTCH, NOTCH + 0.22)))                  # "Claude"
    bob = 6 * math.sin(2 * math.pi * (t - CLAUDE_POP) / 2.4)
    rx, ry = slab_pose(t)
    return Proj(LOGO_C[0] + left_out_dx(t), LOGO_C[1] + bob, rx, ry, s), smooth(u / 0.25), u


def draw_slab(c, pr, rx, ry):
    h = LOGO_SIZE / 2

    def face(z):
        return [pr(-h, -h, z), pr(h, -h, z), pr(h, h, z), pr(-h, h, z)]

    if abs(rx) + abs(ry) > 0.3:
        # the sides: the tile's silhouette stacked back to front, darker towards the back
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
        # the port on the underside
        if rx < -2:
            pw = PORT_W / 2
            z0, z1 = SLAB_D * 0.22, SLAB_D * 0.78
            port = skia.Path()
            for j, (x, z) in enumerate(((-pw, z0), (pw, z0), (pw, z1), (-pw, z1))):
                pt = pr(x, h, z)
                port.moveTo(pt) if j == 0 else port.lineTo(pt)
            port.close()
            c.drawPath(port, paint((46, 24, 18)))
            c.drawLine(pr(-pw, h, z1), pr(pw, h, z1),
                       paint((232, 150, 115), 0.8, Style=skia.Paint.kStroke_Style, StrokeWidth=2))
    m = quad_matrix((0, 0, IMG_CLAUDE.width(), IMG_CLAUDE.height()), face(0))
    if m is not None:
        c.save()
        c.concat(m)
        c.drawImage(IMG_CLAUDE, 0, 0, CUBIC, skia.Paint(AntiAlias=True))
        c.restore()


def cart_plugged_quad(pr, depth):
    """the cartridge standing in the port's mid-plane, `depth` local px pushed in"""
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
        # while it waits on the desk it bobs gently
        bob = -8 * math.sin(2 * math.pi * max(0.0, t - CHIP_POP - 0.26) / 1.1)
        bob *= 1 - smooth(prog(t, (CHIP_FLY[0] - 0.25, CHIP_FLY[0])))
        quad = [skia.Point(q.x(), q.y() + bob) for q in cart_desk_quad(CHIP_DESK_S * (0.2 + 0.8 * ease_out_back(u, 2.0)))]
        clip = None
    elif t < CHIP_FLY[1]:
        k = ease_in_out_cubic(prog(t, CHIP_FLY))
        q0, q1 = cart_desk_quad(CHIP_DESK_S), cart_plugged_quad(pr, 0.0)
        lift = -150 * math.sin(math.pi * k)
        quad = [skia.Point(lerp(p.x(), q.x(), k), lerp(p.y(), q.y(), k) + lift) for p, q in zip(q0, q1)]
        clip = None
    else:
        depth = CART_IN_DEPTH * ease_out_cubic(prog(t, CHIP_PLUG))
        quad = cart_plugged_quad(pr, depth)
        # hide what is inside the slab: keep the side of the port's mid-line away from the tile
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


def draw_left(c, t):
    if t < CLAUDE_POP or t > LEFT_OUT[1]:
        return
    pr, a, u = slab_proj(t)
    rx, ry = slab_pose(t)
    # 2D twist on the pop and a wiggle on "Claude", about the tile's centre
    kn = prog(t, (NOTCH, NOTCH + 0.40))
    rot = -24 * (1 - ease_out_cubic(u)) + 9 * math.sin(3 * math.pi * kn) * (1 - kn)
    c.save()
    c.translate(pr.cx, pr.cy)
    c.rotate(rot)
    c.translate(-pr.cx, -pr.cy)
    p = skia.Paint(AntiAlias=True, Alphaf=a)
    p.setImageFilter(skia.ImageFilters.DropShadow(0, 10, 12, 12, skia.Color4f(0, 0, 0, 0.30)))
    c.saveLayer(None, p)
    draw_slab(c, pr, rx, ry)
    c.restore()
    draw_chip(c, t, pr)
    c.restore()
    # orange ring on the click
    k = prog(t, (CHIP_PLUG[1], CHIP_PLUG[1] + 0.45))
    if 0 < k < 1:
        o = pr(0, 0, 0)
        r = LOGO_SIZE * (0.55 + 0.32 * ease_out_cubic(k))
        c.drawCircle(o.x(), o.y(), r, paint(ORANGE, 1 - smooth(k), Style=skia.Paint.kStroke_Style,
                                             StrokeWidth=12 * (1 - k) + 2))


# ---------------------------------------------------------------- S04: chat bar
def draw_bar(c, t):
    if t < BAR_IN[0] or t > BAR_OUT[1]:
        return
    dy = 240 * (1 - ease_out_back(prog(t, BAR_IN), 1.2)) + 260 * ease_in_cubic(prog(t, BAR_OUT))
    a = smooth(prog(t, (BAR_IN[0], BAR_IN[0] + 0.12)))
    c.save()
    c.translate(0, dy)
    if a < 0.998:
        c.saveLayer(None, skia.Paint(Alphaf=a))
    x, y = BAR_CX - BAR_W / 2, BAR_CY - BAR_H / 2
    c.drawRRect(rrect(x, y + 10, BAR_W, BAR_H, BAR_R), shadow_paint(0.32, 18))
    c.drawRRect(rrect(x, y, BAR_W, BAR_H, BAR_R), paint(WHITE))
    c.drawRRect(rrect(x, y, BAR_W, BAR_H, BAR_R), paint((222, 220, 214), Style=skia.Paint.kStroke_Style,
                                                          StrokeWidth=2))
    # typed text (cleared once sent), with a caret
    n = int(len(PROMPT) * prog(t, TYPE) + 0.5) if t < SEND + 0.06 else 0
    tx, ty = x + 64, BAR_CY + 12
    txt = PROMPT[:n]
    c.drawString(txt, tx, ty, F_PROMPT, paint(INK))
    typing = TYPE[0] <= t <= TYPE[1]
    if typing or (t % 0.6) < 0.36:
        cx = tx + F_PROMPT.measureText(txt) + 3
        c.drawRect(skia.Rect.MakeXYWH(cx, BAR_CY - 20, 3, 40), paint(ORANGE))
    # send button
    bx, by, br = x + BAR_W - 60, BAR_CY, 30.0
    press = 1 - 0.16 * math.sin(math.pi * prog(t, (SEND - 0.06, SEND + 0.12)))
    ready = smooth(prog(t, (TYPE[1] - 0.15, TYPE[1])))
    col = tuple(lerp(g, o, ready) for g, o in zip((214, 210, 202), ORANGE))
    c.save()
    c.translate(bx, by)
    c.scale(press, press)
    c.drawCircle(0, 0, br, paint(col))
    ap = paint(WHITE, Style=skia.Paint.kStroke_Style, StrokeWidth=5, StrokeCap=skia.Paint.kRound_Cap,
               StrokeJoin=skia.Paint.kRound_Join)
    c.drawLine(0, 12, 0, -12, ap)
    p = skia.Path()
    p.moveTo(-10, -2)
    p.lineTo(0, -12)
    p.lineTo(10, -2)
    c.drawPath(p, ap)
    c.restore()
    # the "1" badge stamps onto the bar's top-left corner
    if t >= BADGE:
        u = (t - BADGE) / 0.22
        s = lerp(1.7, 1.0, ease_out_cubic(u)) * (1 + 0.06 * math.sin(math.pi * prog(t, (BADGE + 0.2, BADGE + 0.36))))
        rot = -12 * (1 - ease_out_cubic(u))
        ba = smooth(u / 0.4)
        c.save()
        c.translate(*BADGE_C)
        c.rotate(rot)
        c.scale(s, s)
        c.drawCircle(0, 5, BADGE_R, shadow_paint(0.30 * ba, 8))
        c.drawCircle(0, 0, BADGE_R, paint(ORANGE, ba))
        w1 = F_BADGE.measureText("1")
        c.drawString("1", -w1 / 2, 18, F_BADGE, paint(WHITE, ba))
        c.restore()
    if a < 0.998:
        c.restore()
    c.restore()


# ---------------------------------------------------------------- S05-S06: owl + phone
SCR_OWL_W, SCR_OWL_H = SCR_OWL_WH[0] * S_SCR, SCR_OWL_WH[1] * S_SCR
SLOT_CX = SCR_X0 + (SCR_OWL_O[0] + SCR_OWL_WH[0] / 2) * S_SCR
SLOT_BOTTOM = SCR_Y0 + (SCR_OWL_O[1] + SCR_OWL_WH[1]) * S_SCR
HAPPY_W, HAPPY_H = IMG_HAPPY.width() * OWL_SCALE, IMG_HAPPY.height() * OWL_SCALE
JUMP_W, JUMP_H = IMG_JUMP.width() * OWL_SCALE, IMG_JUMP.height() * OWL_SCALE


def draw_owl_free(c, t):
    """the owl on the footage: leap up from below -> stand on the desk -> hop into the phone"""
    if t < OWL_UP[0] or t >= HOP[1]:
        return
    if t < OWL_UP[1]:
        u = prog(t, OWL_UP)
        y = bezier_y(u, OWL_START_Y, 420.0, OWL_STAND[1])
        draw_img(c, IMG_JUMP, OWL_STAND[0], y, JUMP_W, JUMP_H, 1.0, 0.30, -8 + 8 * u, anchor_bottom=True)
        return
    if t < HOP[0]:
        # landed: squash, settle, small idle bounce; a crouch just before the hop
        k = (t - OWL_UP[1]) / 0.30
        sq = 0.22 * math.exp(-4.0 * k) * math.cos(9.0 * k) if k < 1.6 else 0.0
        crouch = 0.12 * math.sin(math.pi * prog(t, (HOP[0] - 0.14, HOP[0] + 0.02)))
        sy = 1 - sq - crouch
        sx = 1 + sq * 0.7 + crouch * 0.6
        draw_img(c, IMG_HAPPY, OWL_STAND[0], OWL_STAND[1], HAPPY_W, HAPPY_H, 1.0, 0.30, 0, sx, sy, True)
        return
    # the hop into the phone: a parabola from the desk to the slot, shrinking to the screen owl's size
    u = prog(t, HOP)
    x = lerp(OWL_STAND[0], SLOT_CX, u)
    y = bezier_y(u, OWL_STAND[1], SLOT_BOTTOM - 420, SLOT_BOTTOM)
    s = lerp(1.0, SCR_OWL_W / JUMP_W * 1.05, ease_in_out_cubic(u))
    draw_img(c, IMG_JUMP, x, y, JUMP_W * s, JUMP_H * s, 1.0, 0.30, 10 * math.sin(math.pi * u), anchor_bottom=True)


def draw_phone(c, t):
    if t < PHONE_POP:
        return
    u = (t - PHONE_POP) / 0.36
    s = 0.55 + 0.45 * ease_out_back(u, 1.8)
    a = smooth(u / 0.3)
    rot = 7 * (1 - ease_out_cubic(u))
    cx, cy = PH_CX, PH_TOP + PH_H / 2
    c.save()
    c.translate(cx, cy)
    c.rotate(rot)
    c.scale(s, s)
    c.translate(-cx, -cy)
    if a < 0.998:
        c.saveLayer(None, skia.Paint(Alphaf=a))
    x0 = PH_CX - PH_W / 2
    c.drawRRect(rrect(x0, PH_TOP + 22, PH_W, PH_H, 58), shadow_paint(0.40, 28))
    c.drawRRect(rrect(x0, PH_TOP, PH_W, PH_H, 58), paint((22, 22, 24)))
    scr = rrect(SCR_X0, SCR_Y0, SCR_W, SCR_H, 46)
    c.drawRRect(scr, paint(WHITE))
    c.save()
    c.clipRRect(scr, skia.ClipOp.kIntersect, True)
    # dynamic island
    c.drawRRect(rrect(PH_CX - 52, SCR_Y0 + 12, 104, 28, 14), paint((22, 22, 24)))
    # the welcome screen's pieces drop in from above, one by one
    for (img, ox, oy), t0 in zip(IMG_PIECES, PIECES_AT):
        if t < t0:
            continue
        k = (t - t0) / 0.30
        dy = -300 * (1 - ease_out_back(k, 1.5))
        pa = smooth(k / 0.3)
        c.drawImageRect(img, skia.Rect.MakeXYWH(SCR_X0 + ox * S_SCR, SCR_Y0 + oy * S_SCR + dy,
                                                img.width() * S_SCR, img.height() * S_SCR),
                        CUBIC, skia.Paint(AntiAlias=True, Alphaf=pa))
    # the owl's floor line grows from the middle as the owl lands
    k = ease_out_cubic(prog(t, (HOP[1] - 0.06, HOP[1] + 0.22)))
    if k > 0:
        fx0, fy0, fx1, fy1 = SCR_FLOOR
        fcx = SCR_X0 + (fx0 + fx1) / 2 * S_SCR
        fw = (fx1 - fx0) * S_SCR * k
        c.drawRRect(rrect(fcx - fw / 2, SCR_Y0 + fy0 * S_SCR, fw, (fy1 - fy0) * S_SCR, 6), paint(FLOOR))
    if t >= HOP[1]:
        draw_screen_owl(c, t)
    c.restore()
    if a < 0.998:
        c.restore()
    c.restore()


def draw_screen_owl(c, t):
    """the waving owl in its place on the screen: lands with a squash, then waves its wing"""
    k = (t - HOP[1]) / 0.30
    sq = 0.20 * math.exp(-4.0 * k) * math.cos(9.0 * k) if k < 1.6 else 0.0
    sy, sx = 1 - sq, 1 + sq * 0.7
    w = clamp((t - WAVE) / 0.15) * WAVE_AMP * math.sin(2 * math.pi * WAVE_HZ * max(0.0, t - WAVE))
    c.save()
    c.translate(SLOT_CX, SLOT_BOTTOM)
    c.scale(sx * S_SCR, sy * S_SCR)
    c.translate(-SCR_OWL_WH[0] / 2, -SCR_OWL_WH[1])
    p = skia.Paint(AntiAlias=True)
    c.save()
    c.translate(*WING_PIVOT)
    c.rotate(-w)
    c.translate(-WING_PIVOT[0], -WING_PIVOT[1])
    c.drawImage(IMG_OWL_WING, 0, 0, SMP, p)
    c.restore()
    c.drawImage(IMG_OWL_BODY, 0, 0, SMP, p)
    c.restore()


# ---------------------------------------------------------------- frame
def zoom(t):
    return lerp(1.0, ZOOM_S, ease_in_out_cubic(prog(t, ZOOM)))


def compose(frame, t, out):
    z = zoom(t)
    if z > 1.0001:
        vid = skia.Image.fromarray(np.ascontiguousarray(frame), colorType=skia.kRGBA_8888_ColorType,
                                   alphaType=skia.kPremul_AlphaType)
        surf = skia.Surface(out)
        c = surf.getCanvas()
        c.save()
        c.translate(*ZOOM_ANCHOR)
        c.scale(z, z)
        c.translate(-ZOOM_ANCHOR[0], -ZOOM_ANCHOR[1])
        c.drawImage(vid, 0, 0, CUBIC)
        c.restore()
    else:
        out[:] = frame
        surf = skia.Surface(out)
        c = surf.getCanvas()
    draw_left(c, t)
    draw_bar(c, t)
    draw_phone(c, t)
    draw_owl_free(c, t)
    return out


MOVES = [  # (start, end, samples): windows where something moves fast enough to need motion blur
    (CLAUDE_POP, CLAUDE_POP + 0.3, 8), (TURN_3D[0], TURN_3D[1], 8), (CHIP_POP, CHIP_POP + 0.2, 8),
    (CHIP_FLY[0], CHIP_PLUG[1] + 0.1, 12),
    (BAR_IN[0], BAR_IN[1], 8), (LEFT_OUT[0], BAR_OUT[1], 10), (OWL_UP[0], OWL_UP[1] + 0.1, 12),
    (PHONE_POP, PHONE_POP + 0.3, 8), (PIECES_AT[0], PIECES_AT[-1] + 0.25, 8), (HOP[0], HOP[1] + 0.05, 12),
]
SHUTTER = 0.5


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b:
            n = max(n, k)
    return n


def render_frame(frame, t, out):
    if t < CLAUDE_POP:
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
        print(dict(END=END, phone=(PH_CX - PH_W / 2, PH_TOP, PH_CX + PH_W / 2, PH_TOP + PH_H),
                   slot=(round(SLOT_CX), round(SLOT_BOTTOM)), scr_owl=(round(SCR_OWL_W), round(SCR_OWL_H))))
