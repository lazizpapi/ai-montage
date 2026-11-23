"""5 (sourses/caludec/5.mp4, 23.76 s, 3840x2160 29.97 fps, no jump cut): the Claude Code course, clip 5: what the Local
environment is ("like a folder for your app": what is said in it, its variables, the style it talks to you in; the environment
keeps them). The clusag look on the clusag kit (../clusag_kit/kit.py), drawn and moved BETTER (the user, 2026-11-23: "drawing
and animations, a bit improving, not just changing but improving"; then "everything has to be better … more natural, more motion
animation style … not like AI slop type"). v1 is render_v1.py; this is v2 (patch_v2.py): real words in place of grey bars,
drawn glyphs in place of boxed line icons, bigger heroes. Still no overshoot.

  drawing   objects built in layers instead of line icons in boxes (a folder with a back, an inside, papers and a front flap that
            really tilts open; paper sheets; an app assembling in a window); warm two-part shadows (a tight contact shadow + a wide
            soft one) that spread as a thing lifts off the page; the product's own control (the app's dark "Local" picker)
  motion    critically damped springs (a long soft settle, no overshoot) instead of fixed eases; one continuous camera (a zoom
            into the folder instead of a sideways push); things come OUT of and go INTO other things (the picker becomes the
            folder's tag, the app's mark its label, the sheets rise out of the folder and slide back in); text rises from behind
            its baseline; a slow drift + a few px of float so a held page never freezes

  F0  0.44-3.45   right: the app's environment picker "Local" + "environment", "Nima foydasi bor" + an orange "?"
  B   3.45-end    Local = a folder; your cursor drags out an app and builds it, the app's mark flies onto the folder ("app");
                  the camera goes to the folder, it opens: Suhbatlar / Variable'lar / Uslub rise out of it (N / 3); they slide
                  back in, it closes: Saqlandi; your cursor comes to it; held

usage: render.py sheet NAME t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4 [f0 f1]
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
kit.TF["mono"] = skia.Typeface.MakeFromFile("C:/Windows/Fonts/consola.ttf")
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sourses/caludec/5.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 712
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds; words from transcript.txt, MMS_FA)
TIN = 0.78
B = (3.45, 999.0)               # the page; no jump cut in the take, so it is held to the end

F0_IN = 0.44                    # "Local" 0.52
F0_ENV = 1.08                   # "environment" 1.14
F0_Q = [2.50, 2.70, 3.08]       # "nima" 2.56, "foydasi" 2.74, "bor" 3.14
F0_MARK = 3.12                  # the "?" disc

A_PICK = 3.60                   # "Bu" 3.60            the picker, big
A_EQ = 3.80                     # "xuddi" 3.72         =
A_FOLDER = 4.06                 # "papkaday" 4.14      the folder drops in
A_EQ_PULSE = 5.14               # "desayam"
A_TAG = (5.50, 6.22)            # "boʻladi" 5.56       the picker flies onto the folder: its tag
A_CUR = 6.50                    # "siz" 6.68           your cursor comes in
A_DRAG = (6.92, 7.62)           # "qanaqadir bitta"    it drags out a window
A_WIN = 7.70                    # "app" 7.73           the window
A_BLOCKS = 7.90                 # "yasayotsiz" 7.91-8.45   the app assembles, block by block
BLOCK_STEP = 0.085
A_DROP = 8.42                   # the last piece, placed by your click
A_CHIP = (8.90, 9.60)           # "oʻsha app'ni oʻzining" 8.65-9.67   the app's mark flies onto the folder
A_LINE = 9.30                   # a line app -> folder
A_MINE = 9.81                   # "papkasi" 9.81       the folder rings
CAM = (10.58, 11.56)            # "Va bu papka" 10.83-11.57   the camera goes to the folder
B_OPEN = 11.60                  # "qanaqa" 11.63       it opens
B_SLOTS = 11.93                 # "boʻladi" 11.97      three "?" slots
B_S = [13.20, 14.90, 17.90]     # the sheets rise: "nima gaplar" 13.31, "variable'larni" 15.01, "stilda" 18.05
RISE = 0.80
S1_TITLE, S1_USER, S1_REPLY = 13.52, 13.66, 13.86      # "gaplar" 13.55, "ketvotti" 13.83
S2_TITLE, S2_ROWS = 15.04, [15.42, 15.74, 16.06]       # "siz ishlatvotsiz" 15.57-16.55
S3_Q = 17.09                    # "qanaqa" 17.09       the third slot's "?" lights
S3_TITLE, S3_BUBBLE, S3_PICK = 18.06, 18.36, 18.67     # "stilda", "u sizga", "gapirishi"
B_ALL = 19.71                   # "oʻshani"            an orange outline round each sheet
B_ENV = 20.25                   # "environment"        the Local tag rings
B_DIVE = [20.95, 21.07, 21.19]  # "saqlab" 21.09       the sheets slide back into the folder
DIVE = 0.55
B_CLOSE = 21.46                 # "qoladi" 21.39-21.70 the flap closes
B_OK = 21.66                    # ✓ after the verb
B_UP = (21.86, 22.76)           # the folder glides to the middle
E_CUR = (22.26, 23.04)          # "siz mana bu yoqdan" 22.50-23.64   your cursor comes to the folder
E_HOVER = 23.04                 # it lifts under the cursor

MOVES = [(B[0], B[0] + TIN, 8), (A_FOLDER, A_FOLDER + 0.4, 4), (A_TAG[0], A_TAG[1], 10), (A_CUR, A_DRAG[1] + 0.06, 4),
         (A_BLOCKS, A_DROP + 0.2, 4), (A_CHIP[0], A_CHIP[1] + 0.05, 10), (CAM[0], CAM[1], 8), (B_OPEN, B_OPEN + 0.35, 4),
         (B_S[0], B_S[0] + 0.6, 8), (B_S[1], B_S[1] + 0.6, 8), (B_S[2], B_S[2] + 0.6, 8), (S3_PICK, S3_PICK + 0.3, 4),
         (B_DIVE[0], B_DIVE[2] + DIVE, 8), (B_CLOSE, B_CLOSE + 0.3, 4), (B_UP[0], B_UP[1], 6), (E_CUR[0], E_CUR[1], 4)]
ACTIVE_FROM = F0_IN

SFX = [  # (time, kind, peak dB, pan); sfx.py lowers them all by the same amount (this clip's voice is ~6 dB quieter)
    (F0_IN + 0.04, "pop", -30, 0.45), (F0_MARK + 0.04, "pop", -29, 0.5),
    (B[0] + 0.05, "swish", -30, 0.0),
    (A_FOLDER + 0.16, "thump", -27, 0.3),
    (A_TAG[0] + 0.05, "swish", -32, 0.1), (A_TAG[1] - 0.02, "click", -28, 0.4),
    (A_WIN, "pop", -30, -0.35), (A_BLOCKS + 0.05, "tick", -33, -0.4), (A_DROP, "click", -27, -0.2),
    (A_CHIP[0] + 0.05, "swish", -32, 0.0), (A_CHIP[1] - 0.02, "pop", -29, 0.4), (A_MINE, "ding", -30, 0.4),
    (CAM[0] + 0.08, "swish", -30, 0.0), (B_OPEN + 0.1, "clunk", -28, 0.0), (B_SLOTS + 0.05, "tick", -33, 0.0),
    (B_S[0] + 0.62, "pop", -29, -0.45),
    (B_S[1] + 0.62, "pop", -29, 0.0), (S2_ROWS[0], "tick", -33, 0.0), (S2_ROWS[1], "tick", -33, 0.0), (S2_ROWS[2], "tick", -33, 0.0),
    (B_S[2] + 0.62, "pop", -29, 0.45), (S3_PICK + 0.02, "click", -27, 0.45),
    (B_ALL + 0.05, "tick", -32, 0.0), (B_ENV + 0.02, "pop", -29, 0.2),
    (B_DIVE[0] + 0.1, "swish", -31, 0.0), (B_CLOSE + 0.2, "thump", -27, 0.0), (B_OK + 0.03, "ding", -28, 0.15),
]


# ---------------------------------------------------------------- motion: springs, drift
def spring(t, t0, dur=0.7):
    """a critically damped settle 0 -> 1: quick off the mark, a long soft tail, no overshoot (98 % at t0 + dur)"""
    x = (t - t0) / dur
    if x <= 0:
        return 0.0
    return 1 - (1 + 5.83 * x) * math.exp(-5.83 * x)


def seg(t, t0, t1):
    return clamp((t - t0) / (t1 - t0))


def drift(t):
    """the page's slow push-in while it is held (1.0 -> 1.022 over the page)"""
    return 1 + 0.022 * clamp((t - (B[0] + TIN)) / (END - B[0] - TIN))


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


WIN_X, WIN_Y, WS = 300, 550, 1.07      # the app's window on the page: its top-left corner, and the scale of its 1500 x 1020 layout
WIN_W, WIN_H = 1500, 1020
BAR_H = 112
PEACH_D = (240, 190, 168)        # a deeper peach for small drawn parts


def win_pt(lx, ly):
    return WIN_X + lx * WS, WIN_Y + ly * WS


TAB_C = win_pt(330, 64)          # where the app's mark sits in the title bar
BTN_L = (820 + 170, 606 + 56)    # the button's centre in the window's own layout


def block_k(t, i):
    return spring(t, A_BLOCKS + i * BLOCK_STEP, 0.5)


def app_window(c, t, a=1.0):
    w, h = WIN_W, WIN_H
    k = spring(t, A_WIN, 0.45)
    if k <= 0 or a <= 0.002:
        return
    c.save()
    c.translate(WIN_X + w * WS / 2, WIN_Y + h * WS / 2)
    s = lerp(0.985, 1.0, k) * WS
    c.scale(s, s)
    c.translate(-w / 2, -h / 2)
    lay = layer(c, a * clamp(k * 2.5))
    shadow2(c, 0, 0, w, h, 46, 0.25)
    c.drawRRect(rrect(0, 0, w, h, 46), paint(WHITE))
    c.save()
    c.clipRRect(rrect(0, 0, w, h, 46), True)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, w, BAR_H), paint(CREAM_2))
    c.drawRect(skia.Rect.MakeXYWH(0, BAR_H - 3, w, 3), paint(HAIR))
    for i in range(3):
        c.drawCircle(58 + i * 44, BAR_H / 2, 15, paint((208, 203, 192)))
    tab = round_poly([(196, BAR_H), (196, 22), (480, 22), (480, BAR_H)], [0, 26, 26, 0])     # the app's tab
    c.drawPath(tab, paint(WHITE))
    app_mark(c, 330, 64, 58)
    # ---- the blocks, in the order they arrive
    px = 56
    k0 = block_k(t, 0)                                   # nav: slides down (the mark, three links, an avatar)
    if k0 > 0:
        c.save()
        c.translate(0, -50 * (1 - k0))
        la = layer(c, clamp(k0 * 2.2))
        app_icon(c, px + 30, BAR_H + 78, 60)
        for j in range(3):
            c.drawRRect(rrect(px + 118 + j * 150, BAR_H + 62, 112, 32, 16), paint(CREAM_2))
        ax, ay = w - px - 36, BAR_H + 78
        c.save()
        c.clipPath(skia.Path().addCircle(ax, ay, 36), True)
        c.drawCircle(ax, ay, 36, paint(PEACH))
        c.drawCircle(ax, ay - 9, 13, paint(PEACH_D))
        c.drawCircle(ax, ay + 37, 27, paint(PEACH_D))
        c.restore()
        if la:
            c.restore()
        c.restore()
    k1 = block_k(t, 1)                                   # the picture: grows from its middle
    if k1 > 0:
        hx, hy, hw, hh = px, 270, 690, 410
        c.save()
        c.translate(hx + hw / 2, hy + hh / 2)
        sc = lerp(0.88, 1.0, k1)
        c.scale(sc, sc)
        la = layer(c, clamp(k1 * 2.2))
        c.drawRRect(rrect(-hw / 2, -hh / 2, hw, hh, 38), paint(PEACH))
        c.save()
        c.clipRRect(rrect(-hw / 2, -hh / 2, hw, hh, 38), True)
        c.drawCircle(hw / 2 - 150, -hh / 2 + 120, 50, paint(PEACH_D))
        hill = round_poly([(-hw / 2 - 40, hh / 2 + 40), (-hw / 2 + 180, -10), (-hw / 2 + 330, hh / 2 - 90),
                           (-hw / 2 + 470, 40), (hw / 2 + 60, hh / 2 + 40)], 46)
        c.drawPath(hill, paint((233, 164, 136)))
        hill2 = round_poly([(-hw / 2 + 200, hh / 2 + 40), (-hw / 2 + 470, 60), (hw / 2 + 80, hh / 2 + 40)], 40)
        c.drawPath(hill2, paint(ACCENT))
        c.restore()
        if la:
            c.restore()
        c.restore()
    for j, wd in enumerate(("Mening", "ilovam")):          # the heading, in words: slides in from the right
        kk = spring(t, A_BLOCKS + 2 * BLOCK_STEP + j * 0.05, 0.5)
        if kk > 0:
            text(c, wd, 820 + 90 * (1 - kk), 362 + j * 108, "bold", 104, INK, clamp(kk * 2.2))
    for j, bw in enumerate((540, 400)):                  # two lines of small print
        kk = spring(t, A_BLOCKS + 3 * BLOCK_STEP + j * 0.04, 0.5)
        if kk > 0:
            c.drawRRect(rrect(820 + 90 * (1 - kk), 514 + j * 42, bw, 20, 10), paint(SKEL, clamp(kk * 2.2)))
    for j in range(3):                                   # three cards with a small drawn widget each: rise from below
        tj = A_BLOCKS + 4 * BLOCK_STEP + j * 0.07
        kk = spring(t, tj, 0.5)
        if kk > 0:
            cw = (w - 2 * px - 2 * 36) / 3
            cx0, cy0 = px + j * (cw + 36), 746 + 70 * (1 - kk)
            aa = clamp(kk * 2.2)
            mx = cx0 + cw / 2
            c.drawRRect(rrect(cx0, cy0, cw, 218, 30), paint(CREAM, aa))
            c.drawRRect(rrect(cx0, cy0, cw, 218, 30), stroke(HAIR, 3, aa))
            if j == 0:                                   # bars that grow
                for b, bh in enumerate((64, 112, 86, 142)):
                    g = ease_out_quart(seg(t, tj + 0.2 + b * 0.06, tj + 0.6 + b * 0.06))
                    if g > 0:
                        c.drawRRect(rrect(mx - 124 + b * 66, cy0 + 184 - bh * g, 48, bh * g, 12), paint(ACCENT if b == 3 else PEACH_D, aa))
            elif j == 1:                                 # a ring that fills
                g = ease_out_quart(seg(t, tj + 0.2, tj + 0.75))
                c.drawCircle(mx, cy0 + 109, 62, stroke(PEACH, 26, aa))
                if g > 0:
                    arc = skia.Path()
                    arc.addArc(skia.Rect.MakeLTRB(mx - 62, cy0 + 47, mx + 62, cy0 + 171), -90, 250 * g)
                    c.drawPath(arc, stroke(ACCENT, 26, aa))
            else:                                        # two switches, one flicks on
                for r_ in range(2):
                    yy = cy0 + 72 + r_ * 76
                    on = ease_in_out(seg(t, tj + 0.35, tj + 0.6)) if r_ == 0 else 0.0
                    c.drawCircle(mx - 96, yy, 16, paint(mix(BAR_GREY, INK, on), aa))
                    c.drawRRect(rrect(mx - 30, yy - 27, 104, 54, 27), paint(mix(BAR_GREY, ACCENT, on), aa))
                    c.drawCircle(mx - 30 + lerp(27, 77, on), yy, 20, paint(WHITE, aa))
    kb = spring(t, A_DROP, 0.4)                           # the button: placed by your click
    if kb > 0:
        c.save()
        c.translate(*BTN_L)
        sc = lerp(1.18, 1.0, kb)
        c.scale(sc, sc)
        c.drawRRect(rrect(-170, -56 + 9, 340, 112, 56), paint(SH, 0.22 * clamp(kb * 2), MaskFilter=blur(13)))
        c.drawRRect(rrect(-170, -56, 340, 112, 56), paint(ACCENT, clamp(kb * 2.5)))
        ctext(c, "Boshlash", 0, 20, "uisb", 56, WHITE, clamp(kb * 2.5))
        c.restore()
    c.restore()
    c.drawRRect(rrect(0, 0, w, h, 46), stroke(HAIR, 3))
    if lay:
        c.restore()
    c.restore()


BTN_XY = win_pt(*BTN_L)


def cursor_a(t):
    """your cursor in scene A: (x, y, alpha, pressed 0..1)"""
    x0, y0 = WIN_X, WIN_Y
    x1, y1 = win_pt(WIN_W, WIN_H)
    if t < A_DRAG[0]:
        k = ease_out_quart(seg(t, A_CUR, A_DRAG[0] - 0.04))
        return lerp(x0 - 330, x0, k), lerp(y0 + 760, y0, k) - math.sin(math.pi * k) * 90, smooth(seg(t, A_CUR, A_CUR + 0.18)), 0.0
    if t < A_DRAG[1]:
        k = ease_in_out(seg(t, A_DRAG[0], A_DRAG[1]))
        return lerp(x0, x1, k), lerp(y0, y1, k), 1.0, 1.0
    if t < A_DROP + 0.25:
        k = ease_in_out(seg(t, A_DRAG[1] + 0.12, A_DROP - 0.06))
        return (lerp(x1, BTN_XY[0] + 40, k), lerp(y1, BTN_XY[1] + 20, k) - math.sin(math.pi * k) * 70, 1.0,
                bump(t, A_DROP - 0.03, 1.0, 0.2))
    k = ease_in_out(seg(t, A_DROP + 0.25, A_DROP + 0.85))
    return BTN_XY[0] + 40 + 150 * k, BTN_XY[1] + 20 + 230 * k, 1 - smooth(seg(t, A_DROP + 0.45, A_DROP + 0.85)), 0.0


def drag_rect(c, t):
    """the rectangle your cursor drags out, with a design tool's corner handles"""
    if not (A_DRAG[0] <= t < A_WIN + 0.3):
        return
    x0, y0 = WIN_X, WIN_Y
    cx, cy, _, _ = cursor_a(min(t, A_DRAG[1]))
    a = 1 - smooth(seg(t, A_WIN, A_WIN + 0.25))
    w, h = max(cx - x0, 2), max(cy - y0, 2)
    c.drawRRect(rrect(x0, y0, w, h, min(46, w / 2, h / 2)), paint(PEACH, 0.35 * a))
    dashed_rrect(c, x0, y0, w, h, min(46, w / 2, h / 2), ACCENT, 6, a, 34, 22, -t * 90)
    for hx, hy in ((x0, y0), (x0 + w, y0), (x0, y0 + h), (x0 + w, y0 + h)):
        c.drawRect(skia.Rect.MakeXYWH(hx - 13, hy - 13, 26, 26), paint(WHITE, a))
        c.drawRect(skia.Rect.MakeXYWH(hx - 13, hy - 13, 26, 26), stroke(ACCENT, 5, a))


# ---------------------------------------------------------------- the folder
F_BACK, F_IN, F_FRONT, F_HI, F_LOW = (188, 96, 67), (150, 72, 49), ACCENT, (233, 150, 121), (201, 105, 74)
FW, FW_W = (2760, 1130), 1150    # its centre and width on the page in scene A
FB, FB_W = (1920, 1550), 1340    # scene B (after the camera move)
FE, FE_W = (1920, 1200), 1560    # the last hold


def folder_geo(w):
    h = w * 0.72
    return h, -w / 2, -h / 2, w / 2, h / 2, -h / 2 + h * 0.24      # h, x0, y0, x1, y1, the closed front's top


def tag_local(w):
    """the Local tag on the front plate: (cx, cy, scale) in the closed front's coordinates"""
    h, x0, y0, x1, y1, ft = folder_geo(w)
    s = w / 860 * 0.72
    return x1 - w * 0.065 - picker_w() * s / 2, ft + h * 0.15, s


def label_local(w):
    """the app's label on the front plate: (cx, cy, icon size)"""
    h, x0, y0, x1, y1, ft = folder_geo(w)
    return x0 + w * 0.07 + w * 0.2, ft + h * 0.47, w * 0.105


def folder2(c, w, open_=0.0, a=1.0, lift=0.0, stuffed=0.0, label_k=0.0, tag_k=0.0, tag_lit=0.0, tag_bump=0.0, mid=None):
    """the folder centred on (0, 0): ground shadow, back plate + tab, the inside, mid(c) (whatever is in it), papers, the front
    plate tilting open by open_, the app's label and the Local tag on the front"""
    if a <= 0.002:
        return
    h, x0, y0, x1, y1, ft = folder_geo(w)
    r = w * 0.042
    u = w / 860
    lay = layer(c, a)
    # the ground shadow spreads as it lifts
    m = 1 + 1.2 * lift
    c.drawOval(skia.Rect.MakeLTRB(x0 + w * 0.05, y1 - h * 0.05 + 26 * u * lift, x1 - w * 0.05, y1 + h * 0.075 + 40 * u * lift),
               paint(SH, 0.30 / (1 + 0.5 * lift), MaskFilter=blur(w * 0.03 * m)))
    c.drawRRect(rrect(x0 + 14 * u, y0 + h * 0.2 + 34 * u * m, w - 28 * u, h * 0.8, r), paint(SH, 0.14, MaskFilter=blur(40 * u * m)))
    back = round_poly([(x0, y0), (x0 + w * 0.32, y0), (x0 + w * 0.405, y0 + h * 0.115), (x1, y0 + h * 0.115), (x1, y1), (x0, y1)],
                      [r, r * 0.8, r * 0.8, r, r, r])
    c.drawPath(back, paint(F_BACK))
    c.drawRRect(rrect(x0 + w * 0.028, y0 + h * 0.165, w * 0.944, h * 0.62, r * 0.7), paint(F_IN))      # the inside
    if mid:
        mid(c)
    if stuffed > 0.002:                                   # papers kept in it: three tops between the back and the front
        for j, (dx, top, rot) in enumerate(((-0.07, 0.165, -1.6), (0.05, 0.15, 1.2), (-0.01, 0.185, 0.0))):
            kk = clamp(stuffed * 3 - j * 0.6)
            if kk <= 0:
                continue
            c.save()
            c.translate(w * dx, y0 + h * top + h * 0.2 * (1 - smooth(kk)))
            c.rotate(rot)
            c.drawRRect(rrect(-w * 0.39, 6 * u, w * 0.78, h * 0.5, r * 0.6), paint(SH, 0.2, MaskFilter=blur(8 * u)))
            c.drawRRect(rrect(-w * 0.39, 0, w * 0.78, h * 0.5, r * 0.6), paint(WHITE if j == 2 else CREAM))
            c.drawRRect(rrect(-w * 0.39, 0, w * 0.78, h * 0.5, r * 0.6), stroke(HAIR, 2.5 * u))
            c.restore()
    # the front plate, drawn closed under a perspective that tilts its top edge forward
    drop, spread = h * 0.2 * open_, w * 0.052 * open_
    mtx = skia.Matrix()
    mtx.setPolyToPoly([skia.Point(x0, ft), skia.Point(x1, ft), skia.Point(x1, y1), skia.Point(x0, y1)],
                      [skia.Point(x0 - spread, ft + drop), skia.Point(x1 + spread, ft + drop), skia.Point(x1, y1), skia.Point(x0, y1)])
    c.save()
    c.concat(mtx)
    fh = y1 - ft
    c.drawRRect(rrect(x0 + 6 * u, ft - 16 * u, w - 12 * u, fh * 0.5, r), paint(SH, 0.34, MaskFilter=blur(16 * u)))   # its shadow on what is behind
    c.drawRRect(rrect(x0, ft, w, fh, r), paint(F_FRONT))
    c.save()
    c.clipRRect(rrect(x0, ft, w, fh, r), True)
    c.drawRect(skia.Rect.MakeXYWH(x0, ft, w, 9 * u), paint(F_HI))                    # a lit top edge
    c.drawRect(skia.Rect.MakeXYWH(x0, y1 - fh * 0.2, w, fh * 0.2), paint(F_LOW))     # a darker foot
    c.restore()
    c.restore()
    squash = lerp(1.0, 0.9, open_)                        # the labels follow the tilt without being stretched by it
    if label_k > 0.002:                                   # the app's label: a cream sticker with its mark
        lx, ly, ls = label_local(w)
        pt = mtx.mapXY(lx, ly)
        lw, lh = w * 0.44, h * 0.24
        e = spring(label_k, 0, 1)
        c.save()
        c.translate(pt.x(), pt.y())
        c.scale(lerp(0.9, 1, e), lerp(0.9, 1, e) * squash)
        c.drawRRect(rrect(-lw / 2 + 2, -lh / 2 + 7 * u, lw - 4, lh, lh * 0.2), paint(SH, 0.28 * clamp(label_k * 2), MaskFilter=blur(9 * u)))
        c.drawRRect(rrect(-lw / 2, -lh / 2, lw, lh, lh * 0.2), paint(CREAM, clamp(label_k * 2)))
        if label_k >= 1:
            app_mark(c, 0, 0, ls)
        c.restore()
    if tag_k > 0.002:                                     # the Local tag
        tx, ty, ts = tag_local(w)
        pt = mtx.mapXY(tx, ty)
        c.save()
        c.translate(pt.x(), pt.y())
        sc = ts * (1 + 0.12 * tag_bump)
        c.scale(sc, sc * squash)
        picker(c, tag_k, 0.0, tag_lit)
        c.restore()
    if lay:
        c.restore()


# ---------------------------------------------------------------- the three sheets that live in the folder
SW_, SH_ = 980, 700
S_POS = [(880, 606), (1920, 506), (2960, 606)]
S_ROT = [-4.0, 0.0, 4.0]
S_TITLES = ["Suhbatlar", "Variable'lar", "Uslub"]
VARS = ["API_KEY", "DB_URL", "PORT"]
STYLES = ["Rasmiy", "Doʻstona", "Qisqa"]
CHAT_YOU = "Tugmani kattaroq qil"                               # what is said in the app: about the button you just placed
CHAT_CLAUDE = [["Tayyor."], ["Tugma", "kattalashdi."]]          # the reply streams in word by word
STYLE_SAY = [("Assalomu alaykum.", "Vazifa bajarildi."), ("Salom!", "Hammasi tayyor.")]    # one answer, said in two styles
SX0, SY0 = -SW_ / 2 + 60, -SH_ / 2 + 52     # the head's corner
SG = 116                                    # the head glyph's size


def glyph_chat(c, x, y, s):
    """two speech bubbles, the front one in Claude orange with three dots"""
    c.drawRRect(rrect(x, y, s * 0.74, s * 0.56, s * 0.2), paint(PEACH_D))
    c.drawPath(round_poly([(x + s * 0.1, y + s * 0.44), (x + s * 0.32, y + s * 0.5), (x + s * 0.06, y + s * 0.72)], s * 0.04), paint(PEACH_D))
    c.drawRRect(rrect(x + s * 0.26, y + s * 0.34, s * 0.74, s * 0.56, s * 0.2), paint(ACCENT))
    c.drawPath(round_poly([(x + s * 0.9, y + s * 0.78), (x + s * 0.68, y + s * 0.84), (x + s * 0.94, y + s * 1.05)], s * 0.04), paint(ACCENT))
    for d in range(3):
        c.drawCircle(x + s * (0.47 + d * 0.16), y + s * 0.62, s * 0.05, paint(WHITE))


def sheet_head(c, i, t, t_title):
    x, y, g = SX0, SY0, SG
    if i == 0:
        glyph_chat(c, x, y + 4, g)
    elif i == 1:
        c.drawRRect(rrect(x, y, g, g, g * 0.28), paint(ACCENT))
        ctext(c, "{x}", x + g / 2, y + g * 0.66, "mono", g * 0.5, WHITE)
    else:
        text(c, "Aa", x - 4, y + g * 0.86, "serif", g * 1.04, ACCENT)
    reveal(c, S_TITLES[i], x + g + 36, y + 86, "uisb", 80, INK, seg(t, t_title, t_title + 0.45))
    c.drawRect(skia.Rect.MakeXYWH(SX0, -SH_ / 2 + 208, SW_ - 120, 3), paint(HAIR))


def sheet_chat(c, t):
    x0, x1, y = SX0, SW_ / 2 - 60, -SH_ / 2 + 244
    k = spring(t, S1_USER, 0.45)                          # your message: a cream bubble on the right, as on claude.ai
    if k > 0:
        bw = tw(CHAT_YOU, "ui", 56) + 96
        a = clamp(k * 2.5)
        c.save()
        c.translate(x1, y + 58)
        c.scale(lerp(0.8, 1, k), lerp(0.8, 1, k))
        c.drawRRect(rrect(-bw, -58, bw, 116, 48), paint(CREAM_2, a))
        text(c, CHAT_YOU, -bw + 48, 20, "ui", 56, INK, a)
        c.restore()
    yr = y + 116 + 50
    k = spring(t, S1_REPLY, 0.4)                          # Claude answers: its mark, then the words stream in
    if k > 0:
        draw_sprite(c, "claude", x0 + 48, yr + 48, 96 * lerp(0.7, 1, k), clamp(k * 2.5), shadow=False)
    n = 0
    for j, line in enumerate(CHAT_CLAUDE):
        x = x0 + 128
        for wd in line:
            ka = seg(t, S1_REPLY + 0.12 + n * 0.11, S1_REPLY + 0.3 + n * 0.11)
            if ka > 0:
                text(c, wd, x, yr + 68 + j * 78 + 14 * (1 - ease_out_quart(ka)), "ui", 58, INK, ka)
            x += tw(wd + " ", "ui", 58)
            n += 1


def sheet_vars(c, t):
    x0, y = SX0, -SH_ / 2 + 240
    for j, name in enumerate(VARS):
        k = spring(t, S2_ROWS[j], 0.45)
        if k <= 0:
            continue
        yy = y + j * 132 + 30 * (1 - k)
        a = clamp(k * 2.5)
        c.drawRRect(rrect(x0, yy, SW_ - 120, 110, 28), paint(CREAM, a))
        c.drawRRect(rrect(x0, yy, SW_ - 120, 110, 28), stroke(HAIR, 3, a))
        text(c, name, x0 + 40, yy + 76, "mono", 62, INK, a)
        ex = x0 + 40 + tw("API_KEY", "mono", 62) + 48
        text(c, "=", ex, yy + 76, "mono", 62, MUTED, a)
        for d in range(6):                                # the value stays hidden: dots, typed one by one
            kd = seg(t, S2_ROWS[j] + 0.1 + d * 0.05, S2_ROWS[j] + 0.2 + d * 0.05)
            if kd > 0:
                c.drawCircle(ex + 104 + d * 48, yy + 55, 13 * ease_out_quart(kd), paint(ACCENT))


def style_layout():
    ws = [tw(s_, "uisb", 56) + 68 for s_ in STYLES]
    total = sum(ws) + 2 * 16
    xs, x = [], -total / 2
    for w_ in ws:
        xs.append(x)
        x += w_ + 16
    return xs, ws


def sheet_style(c, t):
    x0, y = SX0, -SH_ / 2 + 240
    sel = ease_in_out(seg(t, S3_PICK, S3_PICK + 0.36))    # 0 = Rasmiy, 1 = Doʻstona
    k = spring(t, S3_BUBBLE, 0.45)
    if k > 0:
        a = clamp(k * 2.5)
        draw_sprite(c, "claude", x0 + 52, y + 96, 104, a, shadow=False)
        wa = max(tw(ln, "ui", 56) for ln in STYLE_SAY[0]) + 96
        wb = max(tw(ln, "ui", 56) for ln in STYLE_SAY[1]) + 96
        bw, bh = lerp(wa, wb, sel), 192                   # the bubble follows what is said in it
        c.save()
        c.translate(x0 + 140, y + 96)
        c.scale(lerp(0.85, 1, k), lerp(0.85, 1, k))
        c.drawPath(round_poly([(-22, 6), (10, -22), (10, 34)], 8), paint(PEACH, a))
        c.drawRRect(rrect(0, -bh / 2, bw, bh, 48), paint(PEACH, a))
        c.save()
        c.clipRRect(rrect(0, -bh / 2, max(wa, wb), bh, 48), True)
        out, inn = smooth(seg(sel, 0.0, 0.5)), ease_out_quart(seg(sel, 0.4, 1.0))
        for j in range(2):                                # the same answer rolls over into the other style
            if out < 1:
                text(c, STYLE_SAY[0][j], 48, -bh / 2 + 80 + j * 70 - 36 * out, "ui", 56, INK, a * (1 - out))
            if inn > 0:
                text(c, STYLE_SAY[1][j], 48, -bh / 2 + 80 + j * 70 + 36 * (1 - inn), "ui", 56, INK, a * inn)
        c.restore()
        c.restore()
    xs, ws = style_layout()
    cy = SH_ / 2 - 54 - 54
    for j, s_ in enumerate(STYLES):
        kk = spring(t, S3_BUBBLE + 0.1 + j * 0.06, 0.45)
        if kk <= 0:
            continue
        on = (1 - sel) if j == 0 else (sel if j == 1 else 0.0)
        a = clamp(kk * 2.5)
        yy = cy + 26 * (1 - kk)
        c.drawRRect(rrect(xs[j], yy - 54, ws[j], 108, 54), paint(mix(WHITE, INK, on), a))
        c.drawRRect(rrect(xs[j], yy - 54, ws[j], 108, 54), stroke(mix(HAIR, INK, on), 3, a))
        text(c, s_, xs[j] + 34, yy + 20, "uisb", 56, mix(INK, WHITE, on), a)


def sheet(c, i, t, lift=0.0, lit=0.0, lit_a=1.0):
    """sheet i centred on (0, 0)"""
    paper(c, -SW_ / 2, -SH_ / 2, SW_, SH_, 54, lift)
    sheet_head(c, i, t, (S1_TITLE, S2_TITLE, S3_TITLE)[i])
    (sheet_chat, sheet_vars, sheet_style)[i](c, t)
    lit_ring(c, -SW_ / 2 - 5, -SH_ / 2 - 5, SW_ + 10, SH_ + 10, 58, lit, lit_a, 10)


def sheet_xf(i, t, fx, fy, fw):
    """(x, y, scale, rotation, lift) of sheet i, or None while it is inside the folder"""
    fh = fw * 0.72
    xin, yin, sin_ = fx + (i - 1) * fw * 0.17, fy + fh * 0.16, 0.42
    xt, yt = S_POS[i]
    t0, t1 = B_S[i], B_DIVE[i]
    if t < t0 or t >= t1 + DIVE:
        return None
    if t < t1:
        ky = spring(t, t0, RISE)
        kx = ease_in_out(seg(t, t0 + 0.05, t0 + RISE * 0.95))
        kr = ease_in_out(seg(t, t0 + 0.2, t0 + RISE + 0.1))
        fl = smooth(seg(t, t0 + RISE, t0 + RISE + 1.0))             # a few px of float once it has settled
        ph = 2 * math.pi * (0.21 * t + i / 3)
        return (lerp(xin, xt, kx), lerp(yin, yt, ky) + fl * 4 * math.sin(ph), lerp(sin_, 1.0, spring(t, t0 + 0.04, RISE)),
                S_ROT[i] * kr + fl * 0.22 * math.sin(ph + 1.3), math.sin(math.pi * clamp(seg(t, t0, t0 + RISE))) * 0.9)
    k = seg(t, t1, t1 + DIVE)
    return (lerp(xt, xin, ease_in_out(k)), lerp(yt, yin, k ** 2.2), lerp(1.0, sin_, k ** 1.5),
            S_ROT[i] * (1 - smooth(k * 1.6)), math.sin(math.pi * k) * 0.7)


def slots(c, t):
    """the three "?" slots the sheets fill"""
    for i in range(3):
        a, rise, s = enter(t, B_SLOTS + i * 0.08, 0.55)
        a *= 1 - smooth(seg(t, B_S[i] + 0.25, B_S[i] + 0.6))
        if a <= 0.002:
            continue
        lit = show_lit(t, S3_Q, B_S[2]) if i == 2 else 0.0
        x, y = S_POS[i]
        c.save()
        c.translate(x, y + rise)
        c.rotate(S_ROT[i])
        c.scale(s, s)
        dashed_rrect(c, -SW_ / 2, -SH_ / 2, SW_, SH_, 54, mix(MUTED, ACCENT, lit), 6 + 2 * lit, a, 34, 26)
        ctext(c, "?", 0, 86, "serif", 264, mix(MUTED, ACCENT, lit), a * 0.9)
        c.restore()


def show_lit(t, t0, t1):
    return smooth(seg(t, t0, t0 + 0.3)) * (1 - smooth(seg(t, t1, t1 + 0.3)))


# ---------------------------------------------------------------- F0: the picker on his face (right of the head)
FC_X, FC_Y, FC_W = 2560, 420, 1160


def f0_card(c, t):
    if not (F0_IN <= t < B[0] + TIN):
        return
    k = spring(t, F0_IN, 0.6)
    grow = spring(t, F0_Q[0] - 0.14, 0.55)
    h = lerp(300, 600, grow)
    c.save()
    c.translate(FC_X + FC_W / 2, FC_Y + 150 + 60 * (1 - k))
    sc = lerp(0.93, 1.0, k)
    c.scale(sc, sc)
    c.translate(-FC_W / 2, -150)
    lay = layer(c, clamp(k * 2.4))
    shadow2(c, 0, 0, FC_W, h, 56, 0.3)
    c.drawRRect(rrect(0, 0, FC_W, h, 56), paint(CREAM))
    c.drawRRect(rrect(0, 0, FC_W, h, 56), stroke(HAIR, 3))
    ps = 1.14
    pw = picker_w() * ps
    kp = spring(t, F0_IN + 0.06, 0.55)
    c.save()
    c.translate(64 + pw / 2, 150 + 24 * (1 - kp))
    c.scale(ps, ps)
    picker(c, clamp(kp * 2.5))
    c.restore()
    reveal(c, "environment", 64 + pw + 44, 174, "uisb", 70, GREY, seg(t, F0_ENV, F0_ENV + 0.45))
    if grow > 0.02:
        c.drawRect(skia.Rect.MakeXYWH(64, 300, (FC_W - 128) * ease_out_quart(seg(t, F0_Q[0] - 0.1, F0_Q[0] + 0.4)), 3), paint(HAIR))
        x = 64
        for j, wd in enumerate(("Nima", "foydasi", "bor")):          # his words, as he says them
            reveal(c, wd, x, 478, "serif", 128, INK, seg(t, F0_Q[j], F0_Q[j] + 0.42))
            x += tw(wd + " ", "serif", 128)
        km = seg(t, F0_MARK, F0_MARK + 0.45)
        if km > 0:
            c.save()
            c.translate(x + 62, 436)
            sc2 = lerp(0.6, 1.0, spring(t, F0_MARK, 0.45))
            c.rotate(10 * (1 - smooth(km)) * math.cos(km * 7))
            c.scale(sc2, sc2)
            c.drawCircle(0, 6, 70, paint(SH, 0.25 * clamp(km * 3), MaskFilter=blur(12)))
            c.drawCircle(0, 0, 70, paint(ACCENT, clamp(km * 3)))
            ctext(c, "?", 0, 36, "serif", 104, WHITE, clamp(km * 3))
            c.restore()
    if lay:
        c.restore()
    c.restore()


# ---------------------------------------------------------------- the page
PICK_XY, PICK_S = (1050, 1130), 2.5
EQ_XY = (1900, 1130)


def big_picker(c, t):
    """the picker, big, with "=" beside it; then it flies onto the folder and becomes its tag (page coordinates, scene A)"""
    if t >= A_TAG[1]:
        return
    kp = spring(t, A_PICK, 0.6)
    if kp <= 0:
        return
    kf = seg(t, A_TAG[0], A_TAG[1])
    e = ease_in_out(kf)
    tx, ty, ts = tag_local(FW_W)
    px = lerp(PICK_XY[0], FW[0] + tx, e)
    py = lerp(PICK_XY[1], FW[1] + ty, e) - math.sin(math.pi * e) * 230 + 60 * (1 - kp)
    ps = lerp(PICK_S, ts, e) * lerp(0.92, 1, kp)
    c.save()
    c.translate(px, py)
    c.rotate(-5 * math.sin(math.pi * e))
    c.scale(ps, ps)
    picker(c, clamp(kp * 2.4), 0.2 + 1.3 * math.sin(math.pi * e))
    c.restore()
    ke = spring(t, A_EQ, 0.5)
    ea = clamp(ke * 2.4) * (1 - smooth(seg(t, A_TAG[0] - 0.05, A_TAG[0] + 0.3)))
    if ea > 0.002:
        sc = lerp(0.7, 1, ke) * 1.25 * (1 + bump(t, A_EQ_PULSE, 0.16, 0.34))
        c.save()
        c.translate(*EQ_XY)
        c.scale(sc, sc)
        for dy in (-46, 46):
            c.drawRRect(rrect(-110, dy - 21, 220, 42, 21), paint(ACCENT, ea))
        c.restore()


def cam(t):
    """the folder's centre on screen and the zoom of everything that lives on scene A's page"""
    k = ease_in_out(seg(t, CAM[0], CAM[1]))
    u = ease_in_out(seg(t, B_UP[0], B_UP[1]))
    fx = lerp(lerp(FW[0], FB[0], k), FE[0], u)
    fy = lerp(lerp(FW[1], FB[1], k), FE[1], u)
    w = FW_W * math.exp(lerp(0, math.log(FB_W / FW_W), k)) * math.exp(lerp(0, math.log(FE_W / FB_W), u))
    return fx, fy, w


def stage(c, t):
    fx, fy, fw = cam(t)
    z = fw / FW_W                   # the zoom of scene A's page
    u2 = fw / 860                   # the folder's own unit
    fh = fw * 0.72
    # ---- scene A's page (everything but the folder), under the camera
    a_a = 1 - smooth(seg(t, CAM[0], CAM[0] + 0.55))
    if t < CAM[0] + 0.6:
        c.save()
        c.translate(fx, fy)
        c.scale(z, z)
        c.translate(-FW[0], -FW[1])
        lay = layer(c, a_a)
        drag_rect(c, t)
        app_window(c, t)
        # the line app -> folder, with dots running along it
        kl = ease_in_out(seg(t, A_LINE, A_LINE + 0.5))
        if kl > 0:
            lx0, lx1, ly = WIN_X + WIN_W * WS + 26, FW[0] - FW_W / 2 - 26, FW[1] + 30
            p = stroke(ACCENT, 8)
            p.setPathEffect(skia.DashPathEffect.Make([4, 30], -t * 70))
            c.drawLine(lx0, ly, lerp(lx0, lx1, kl), ly, p)
            for xx in (lx0, lx1):
                if xx == lx0 or kl > 0.97:
                    c.drawCircle(xx, ly, 15, paint(ACCENT))
        if lay:
            c.restore()
        c.restore()
    slots(c, t)
    # ---- the folder
    kd = spring(t, A_FOLDER, 0.6)
    if kd <= 0:
        big_picker(c, t)
        return
    open_ = spring(t, B_OPEN, 0.6) * (1 - ease_in_out(seg(t, B_CLOSE, B_CLOSE + 0.42)))
    hover = spring(t, E_HOVER, 0.6)
    lift = (1 - kd) * 1.4 + 0.35 * hover + 0.18 * bump(t, A_MINE, 1.0, 0.5)
    stuffed = seg(t, B_DIVE[0] + DIVE * 0.8, B_DIVE[2] + DIVE)
    label_k = seg(t, A_CHIP[1] - 0.16, A_CHIP[1])
    if t >= A_CHIP[1]:
        label_k = 1.0
    tag_k = 1.0 if t >= A_TAG[1] else 0.0
    tag_lit = show_lit(t, B_ENV, B_ENV + 0.7)
    tag_bump = bump(t, B_ENV, 1.0, 0.4) + bump(t, A_TAG[1], 0.6, 0.3)
    dy = -170 * (1 - kd) - 16 * u2 * hover
    sc = (1 + 0.035 * bump(t, A_MINE, 1.0, 0.5) + 0.02 * bump(t, B_CLOSE + 0.3, 1.0, 0.35)
          + 0.012 * sum(bump(t, td + DIVE * 0.8, 1.0, 0.3) for td in B_DIVE))       # it takes each sheet with a small gulp

    def mid(cc):
        cc.save()
        cc.scale(1 / sc, 1 / sc)
        cc.translate(-fx, -(fy + dy))
        for i in range(3):
            xf = sheet_xf(i, t, fx, fy, fw)
            if xf is None:
                continue
            x, y, s, rot, lf = xf
            lit = seg(t, B_ALL + i * 0.12, B_ALL + i * 0.12 + 0.45)
            lit_a = 1 - smooth(seg(t, B_DIVE[0] - 0.2, B_DIVE[0]))
            cc.save()
            cc.translate(x, y)
            cc.rotate(rot)
            cc.scale(s, s)
            sheet(cc, i, t, lf, lit, lit_a)
            cc.restore()
        cc.restore()

    c.save()
    c.translate(fx, fy + dy)
    c.scale(sc, sc)
    folder2(c, fw, open_, clamp(kd * 2.6), lift, stuffed, label_k, tag_k, tag_lit, tag_bump, mid)
    c.restore()
    big_picker(c, t)
    tx, ty, ts = tag_local(fw)
    ring_burst(c, fx + tx, fy + ty + fh * 0.15 * open_, t, B_ENV, 90 * u2, 150 * u2, ACCENT, 0.5)
    # ---- the app's mark flying from the window's tab onto the folder's label
    if A_CHIP[0] <= t < A_CHIP[1]:
        e = ease_in_out(seg(t, A_CHIP[0], A_CHIP[1]))
        lx, ly, ls = label_local(FW_W)
        x = lerp(TAB_C[0], FW[0] + lx, e)
        y = lerp(TAB_C[1] + 6, FW[1] + ly, e) - math.sin(math.pi * e) * 300
        s = lerp(58, ls, e)
        wm = s * 1.34 + tw("app", "uisb", s * 0.92)
        la = clamp(seg(t, A_CHIP[0], A_CHIP[0] + 0.12))
        pad = s * 0.36
        c.save()
        c.translate(x, y)
        c.rotate(6 * math.sin(math.pi * e))
        shadow2(c, -wm / 2 - pad, -s / 2 - pad * 0.7, wm + 2 * pad, s + pad * 1.4, s * 0.42, 1.2 * math.sin(math.pi * e), la, k=0.7)
        c.drawRRect(rrect(-wm / 2 - pad, -s / 2 - pad * 0.7, wm + 2 * pad, s + pad * 1.4, s * 0.42), paint(CREAM, la))
        app_mark(c, 0, 0, s, la)
        c.restore()
    # ---- N / 3, then ✓ Saqlandi
    n = sum(1 for i in range(3) if t >= B_S[i] + RISE * 0.75)
    ca, cr, cs = enter(t, B_SLOTS + 0.2, 0.55)
    ok = spring(t, B_OK, 0.45)
    ca *= 1 - smooth(seg(t, B_UP[0] - 0.05, B_UP[0] + 0.3))
    if ca > 0.002:
        bx, by = 3090, 1560 + cr
        sc2 = cs * (1 + max(bump(t, B_S[i] + RISE * 0.75, 0.14, 0.3) for i in range(3)))
        s = f"{n} / 3"
        pw = tw("3 / 3", "uisb", 96) + 150
        c.save()
        c.translate(bx, by)
        c.scale(sc2, sc2)
        lay = layer(c, ca)
        shadow2(c, -pw / 2, -95, pw, 190, 95, 0.0, 1.0, 0.7)
        c.drawRRect(rrect(-pw / 2, -95, pw, 190, 95), paint(mix(WHITE, (236, 246, 239), ok)))
        c.drawRRect(rrect(-pw / 2, -95, pw, 190, 95), stroke(mix(HAIR, GREEN, ok), 3 + 2 * ok))
        ctext(c, s, 0, 34, "uisb", 96, mix(INK, GREEN, ok))
        if lay:
            c.restore()
        c.restore()
    if ok > 0:
        done_disc(c, fx + fw * 0.48, fy - fh * 0.5 + fh * 0.13 + dy, fw * 0.064, seg(t, B_OK, B_OK + 0.35))
        sa, sr, ss = enter(t, B_UP[0] + 0.35, 0.6)
        if sa > 0.002:
            py = fy + fh / 2 + fw * 0.115 + sr
            s = "Saqlandi"
            pw = tw(s, "uisb", 92) + 150
            c.save()
            c.translate(fx, py)
            c.scale(ss, ss)
            lay = layer(c, sa)
            shadow2(c, -pw / 2, -88, pw, 176, 88, 0.0, 1.0, 0.7)
            c.drawRRect(rrect(-pw / 2, -88, pw, 176, 88), paint((236, 246, 239)))
            c.drawRRect(rrect(-pw / 2, -88, pw, 176, 88), stroke(GREEN, 4))
            ctext(c, s, 0, 32, "uisb", 92, GREEN)
            if lay:
                c.restore()
            c.restore()
    # ---- your cursor: building the app, then coming back to the folder
    if A_CUR <= t < A_DROP + 0.9:
        x, y, a, pr = cursor_a(t)
        your_cursor(c, x, y, a, 1 - 0.14 * pr, smooth(seg(t, A_CUR + 0.1, A_CUR + 0.4)))
        ring_burst(c, x, y, t, A_DROP, 26, 130, ACCENT, 0.4)
    if t >= E_CUR[0]:
        e = ease_out_quart(seg(t, E_CUR[0], E_CUR[1]))
        x = lerp(3250, FE[0] + FE_W * 0.24, e)
        y = lerp(2300, FE[1] + FE_W * 0.72 * 0.2, e) - math.sin(math.pi * e) * 120 - 16 * hover
        your_cursor(c, x, y, smooth(seg(t, E_CUR[0], E_CUR[0] + 0.15)), 1.0, 1.0)


def world(c, t):
    page(c)
    d = drift(t)
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(d, d)
    c.translate(-W / 2, -H / 2)
    stage(c, t)
    c.restore()


# ---------------------------------------------------------------- frame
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
    shadow2(c, x, y, w, h, r, 1.0)
    c.clipRRect(rrect(x, y, w, h, r), True)
    c.translate(x, y)
    c.scale(s, s)
    c.drawImage(src, 0, 0, SAMPLE, skia.Paint(AntiAlias=True))
    face_overlays(c, t)
    c.restore()
    c.restore()


def scene(c, src, t):
    if t >= B[0]:
        world(c, t)
        if t < B[0] + TIN:
            k = ease_in_out((t - B[0]) / TIN)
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
