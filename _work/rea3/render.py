"""REA 3 montage (sources/REA/3rea.mp4, 8.94 s, 1920x1080 29.97 fps): "no difference" + what reverse engineering is.

"Ikkalasida deyarli umuman farqi yoʻq. Hammaga assalomu alaykum, mening ismim Xondamir. Bugungi videoda biz
 reverse engineering bilan tanishamiz, yaʼni oʻzbekchasiga aytganda qayta muhandislik."
 (There's almost no difference between the two. Hi everyone, I'm Xondamir. Today we get to know reverse
 engineering, that is, in Uzbek, "qayta muhandislik".)

S01  0.00-2.12   the two phones carry over from rea2 exactly as it ended (left dimmed, right lit orange, still
                 floating, screens still playing). "Ikkalasida": the left lights green again, so both are lit.
                 "umuman": they glide toward each other; "farqi": a white "=" pops between them; "yoʻq": both
                 drop out of the bottom with the "=", before "Hammaga".
S02  2.12-4.88   the introduction: footage only.
S03  4.88-6.10   "reverse": a white card pops over the monitor (INGLIZCHA / Reverse), "engineering" adds the
                 second word. On the right an upright phone pops in; on "engineering" it tilts back into 3D and
                 explodes into its layers (glass, display, logic board, battery, frame) with dashed guide lines.
S04  6.88-7.22   "oʻzbekchasiga": the card flips (OʻZBEKCHA on the back); "qayta" (7.92) and "muhandislik" (8.34)
                 pop onto it as he says them.
S05  7.92-8.60   "qayta": the layers snap back together into one phone (click) and it stands upright again.

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4
"""
import importlib.util
import math
import os
import subprocess
import sys

import numpy as np
import skia
from PIL import Image, ImageDraw

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
SRC = f"{ROOT}/sources/REA/3rea.mp4"
_spec = importlib.util.spec_from_file_location("r2", f"{ROOT}/_work/rea2/render.py")
r2 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(r2)   # rea2's phones: geometry, pose at its last frame, screen clips
FFMPEG = r2.FFMPEG
W, H = 1920, 1080
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 268
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds)
# words (MMS_FA): Ikkalasida 0.12–0.62 · deyarli 0.68–1.00 · umuman 1.10–1.42 · farqi 1.44–1.76 · yoʻq 1.76–1.98 ·
#   Hammaga 2.02 · assalomu 2.33 · alaykum 2.65 · mening 2.97 · ismim 3.13 · Xondamir 3.35–3.75 ·
#   Bugungi 3.87 · videoda 4.21 · biz 4.63 · reverse 4.91–5.27 · engineering 5.29–5.73 · bilan 5.75 ·
#   tanishamiz 5.95–6.45 · yaʼni 6.58 · oʻzbekchasiga 6.88–7.40 · aytganda 7.44–7.80 · qayta 7.92–8.24 ·
#   muhandislik 8.34–8.92
T2 = r2.END                       # rea3 frame 0 continues rea2's timeline here
BOTH = (0.12, 0.36)               # "Ikkalasida": the left relights green
GLIDE = (1.00, 1.45)              # "umuman": the phones glide toward each other
EQ = 1.44                         # "farqi": "=" pops
OUT = (1.68, 1.98)                # "yoʻq": everything drops out, gone before the camera cut at 2.00 ("Hammaga")
CARD_POP = 4.88                   # "reverse"
WORD2 = 5.29                      # "engineering"
FLIP1 = (7.84, 8.10)              # "qayta": the first tile flips to green "Qayta"
FLIP2 = (8.26, 8.52)              # "muhandislik": the second tile flips
PH_POP = (4.88, 5.20)             # the 3D phone pops in upright
TILT = (5.25, 5.80)               # "engineering": tilts back into 3D
EXPLODE = (5.38, 6.15)            # layers fly apart (staggered)
SNAP = (7.92, 8.16)               # "qayta": layers slam back together
UPRIGHT = (8.16, 8.62)            # stands up again

SFX = [  # (time, kind, dB peak, pan -1..1)
    (EQ + 0.02, "tick", -26, 0.0),
    (CARD_POP + 0.03, "pop", -25, -0.5),
    (EXPLODE[0] + 0.05, "swish", -30, 0.6),
    (FLIP1[0] + 0.12, "tick", -28, -0.5),
    (SNAP[1], "clunk", -25, 0.6),
]

# ---------------------------------------------------------------- look
INK = (34, 34, 38)
ORANGE = (217, 119, 87)
GREY = (150, 150, 156)
WHITE = (255, 255, 255)
GLIDE_TO = {"left": 545.0, "right": 1395.0}
EQ_C = (970.0, 640.0)             # on his chest, between the phones
EQ_W, EQ_BAR, EQ_GAP = 150.0, 30.0, 30.0

TILE_CX = 385.0                   # over the monitor
TILE_ROWS = (420.0, 556.0)
TILE_H, TILE_LIP, TILE_R, TILE_PAD = 108.0, 9.0, 22.0, 36.0
DUO_INK = (75, 75, 75)            # Duolingo #4B4B4B
DUO_GREY = (229, 229, 229)        # tile border + lip #E5E5E5
DUO_GREEN = (88, 204, 2)          # #58CC02, the "correct" state
DUO_GREEN_LIP = (88, 167, 0)      # #58A700
P3_C = (1662.0, 540.0)            # the exploded phone (centre of the assembled stack)
P3_SHIFT = 52.0
P3_SCALE = 1.10                   # of rea2's phone size
POSE_3D = (66.0, -9.0)           # pitch (top away), in-plane yaw
FOCAL = 3600.0
GAP_OPEN = 138.0                  # layer spacing when exploded (phone px)
GAP_SHUT = 4.0


def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, t):
    return a + (b - a) * t


prog, smooth, ease_out_cubic, ease_out_back = r2.prog, r2.smooth, r2.ease_out_cubic, r2.ease_out_back
paint, blur_paint, rrect, SMP = r2.paint, r2.blur_paint, r2.rrect, r2.SMP


def ease_in_cubic(x):
    x = clamp(x)
    return x ** 3


def font(file, size):
    f = skia.Font(skia.Typeface.MakeFromFile(f"{SP}/fonts/{file}"), size)
    f.setSubpixel(True)
    f.setHinting(skia.FontHinting.kNone)
    f.setLinearMetrics(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


F_WORD = font("Nunito-800.ttf", 72)


def to_img(arr):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.kRGBA_8888_ColorType,
                                alphaType=skia.kPremul_AlphaType)


# ================================================================ S01: the phones from rea2
def draw_old_phone(c, side, t):
    x, y, rot, s, dim, me = r2.pose(side, T2 + t)
    col = r2.GREEN if side == "left" else r2.ORANGE
    if side == "left":                                   # relight: both lit
        k = smooth(prog(t, BOTH))
        me, dim, s = k, dim * (1 - k), lerp(s, 1.07, k)
    g = ease_out_cubic(prog(t, GLIDE))
    x = lerp(x, GLIDE_TO[side], g)
    rot += (4.0 if side == "left" else -4.0) * g          # lean in toward each other
    o = prog(t, OUT)
    y += 1100 * ease_in_cubic(o)
    rot += (-12.0 if side == "left" else 12.0) * ease_in_cubic(o)
    if y - r2.PH_H * s / 2 > H + 40:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    bx, by = -r2.PH_W / 2, -r2.PH_H / 2
    body = rrect(bx, by, r2.PH_W, r2.PH_H, r2.R_BODY)
    c.drawRRect(rrect(bx + 10, by + 26, r2.PH_W - 20, r2.PH_H - 10, r2.R_BODY), blur_paint((0, 0, 0), 0.42, 26))
    if me > 0.001:
        boost = 1.0 if side == "left" else 1.35
        gl = rrect(bx - 10, by - 10, r2.PH_W + 20, r2.PH_H + 20, r2.R_BODY + 10)
        c.drawRRect(gl, blur_paint(col, min(1.0, 0.85 * boost) * me, 30))
        c.drawRRect(gl, blur_paint(col, min(1.0, 0.55 * boost) * me, 10))
        if side == "right":
            c.drawRRect(gl, blur_paint((196, 92, 58), 0.45 * me, 16))
    if side == "left":
        q = (t - BOTH[0]) / r2.PULSE
        if 0 <= q <= 1:
            grow = 8 + 70 * ease_out_cubic(q)
            ring = rrect(bx - grow, by - grow, r2.PH_W + 2 * grow, r2.PH_H + 2 * grow, r2.R_BODY + grow)
            c.drawRRect(ring, paint(col, 0.9 * (1 - q) ** 1.5, Style=skia.Paint.kStroke_Style,
                                    StrokeWidth=7 * (1 - q) + 2))
    btn = paint((70, 70, 76))
    for yy, hh in ((-r2.PH_H * 0.30, 34), (-r2.PH_H * 0.21, 62), (-r2.PH_H * 0.12, 62)):
        c.drawRRect(rrect(bx - 4, yy, 8, hh, 3), btn)
    c.drawRRect(rrect(bx + r2.PH_W - 4, -r2.PH_H * 0.19, 8, 96, 3), btn)
    c.drawRRect(body, paint(r2.BODY))
    c.drawRRect(rrect(bx + 1.5, by + 1.5, r2.PH_W - 3, r2.PH_H - 3, r2.R_BODY - 1.5),
                paint(r2.RIM, 0.9, Style=skia.Paint.kStroke_Style, StrokeWidth=2.5))
    c.drawRRect(rrect(bx + 5, by + 5, r2.PH_W - 10, r2.PH_H - 10, r2.R_BODY - 5), paint((8, 8, 10)))
    sr = rrect(-r2.SCR_W / 2, -r2.SCR_H / 2, r2.SCR_W, r2.SCR_H, r2.R_SCR)
    c.save()
    c.clipRRect(sr, True)
    c.drawImageRect(r2.screen_image(side, T2 + t), skia.Rect.MakeXYWH(-r2.SCR_W / 2, -r2.SCR_H / 2, r2.SCR_W, r2.SCR_H), SMP)
    if dim > 0.001:
        c.drawRRect(sr, paint((0, 0, 0), dim))
    c.restore()
    if me > 0.001:
        c.drawRRect(rrect(bx - 1, by - 1, r2.PH_W + 2, r2.PH_H + 2, r2.R_BODY + 1),
                    paint(col, me, Style=skia.Paint.kStroke_Style, StrokeWidth=5))
    c.restore()


def draw_equals(c, t):
    if t < EQ:
        return
    p = prog(t, (EQ, EQ + 0.28))
    s = ease_out_back(p, 2.4)
    o = prog(t, OUT)
    x, y = EQ_C[0], EQ_C[1] + 1100 * ease_in_cubic(o)
    if s <= 0.001 or y > H + 200:
        return
    c.save()
    c.translate(x, y)
    c.rotate(8.0 * ease_in_cubic(o))
    c.scale(s, s)
    for dy in (-(EQ_GAP + EQ_BAR) / 2, (EQ_GAP + EQ_BAR) / 2):
        bar = rrect(-EQ_W / 2, dy - EQ_BAR / 2, EQ_W, EQ_BAR, EQ_BAR / 2)
        c.save()
        c.translate(0, 8)
        c.drawRRect(bar, blur_paint((0, 0, 0), 0.35, 10))
        c.restore()
        c.drawRRect(bar, paint(WHITE))
    c.restore()


# ================================================================ S03-S05: Duolingo word tiles
def tile_img(word, correct):
    """a Duolingo word-bank tile: white with a grey lip, or the green "correct" state. 2x supersampled."""
    k = 2
    tw = F_WORD.measureText(word) + 2 * TILE_PAD
    th = TILE_H + TILE_LIP
    surf = skia.Surface(int(tw * k) + 2, int(th * k) + 2)
    c = surf.getCanvas()
    c.clear(skia.ColorTRANSPARENT)
    c.scale(k, k)
    face, lip, ink = (DUO_GREEN, DUO_GREEN_LIP, WHITE) if correct else (WHITE, DUO_GREY, DUO_INK)
    c.drawRRect(rrect(0, TILE_LIP, tw, TILE_H, TILE_R), paint(lip))
    c.drawRRect(rrect(0, 0, tw, TILE_H, TILE_R), paint(face))
    if not correct:
        c.drawRRect(rrect(1.5, 1.5, tw - 3, TILE_H - 3, TILE_R - 1.5),
                    paint(DUO_GREY, Style=skia.Paint.kStroke_Style, StrokeWidth=3))
    c.drawString(word, TILE_PAD, TILE_H / 2 + 26, F_WORD, paint(ink))
    return surf.makeImageSnapshot(), tw, th


TILES = [  # (front, back, pop-in time, flip span, row centre y)
    (tile_img("Reverse", False), tile_img("Qayta", True), CARD_POP + 0.03, FLIP1, TILE_ROWS[0]),
    (tile_img("Engineering", False), tile_img("muhandislik", True), WORD2, FLIP2, TILE_ROWS[1]),
]


def draw_tiles(c, t):
    for front, back, t0, flip, cy in TILES:
        p = prog(t, (t0, t0 + 0.30))
        if p <= 0:
            continue
        s = ease_out_back(p, 2.2)
        drop = -46 * (1 - ease_out_cubic(p))
        a = math.pi * smooth(prog(t, flip))         # flips over its horizontal axis, top edge first
        is_back = a > math.pi / 2
        (img, tw, th) = back if is_back else front
        ang = a - math.pi if is_back else a
        lift = 1.0 + 0.12 * math.sin(a)
        cx = TILE_CX
        y0 = cy + drop
        pts = []
        for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            y = sy * th / 2 * s * math.cos(ang)
            z = -sy * th / 2 * s * math.sin(ang)
            f = FOCAL / (FOCAL - z * 4) * lift      # stronger perspective for these small tiles
            pts.append(skia.Point(cx + sx * tw / 2 * s * f, y0 + y * f))
        c.save()
        c.translate(0, 10)
        sh = skia.Path()
        sh.addPoly(pts, True)
        c.drawPath(sh, blur_paint((0, 0, 0), 0.30 * clamp(p * 2), 12))
        c.restore()
        m = skia.Matrix()
        src = [skia.Point(0, 0), skia.Point(img.width(), 0), skia.Point(img.width(), img.height()),
               skia.Point(0, img.height())]
        if not m.setPolyToPoly(src, pts):
            continue
        c.save()
        c.concat(m)
        c.drawImage(img, 0, 0, SMP)
        c.restore()


# ================================================================ S03-S05: the exploded phone
def build_layers():
    """flat textures for each layer, in phone px (rea2 phone size x P3_SCALE). (image, w, h, thickness)"""
    s = P3_SCALE
    pw, ph = r2.PH_W * s, r2.PH_H * s
    sw, sh = r2.SCR_W * s, r2.SCR_H * s
    rb, rs = r2.R_BODY * s, r2.R_SCR * s
    k = 2

    def surf(w, h):
        su = skia.Surface(int(w * k), int(h * k))
        cc = su.getCanvas()
        cc.clear(skia.ColorTRANSPARENT)
        cc.scale(k, k)
        return su, cc

    layers = []
    # 0 frame: titanium tray with a camera cut-out
    su, cc = surf(pw, ph)
    cc.drawRRect(rrect(0, 0, pw, ph, rb), paint(r2.BODY))
    cc.drawRRect(rrect(1.5, 1.5, pw - 3, ph - 3, rb - 1.5), paint(r2.RIM, 0.9, Style=skia.Paint.kStroke_Style,
                                                                  StrokeWidth=2.5))
    cc.drawRRect(rrect(9, 9, pw - 18, ph - 18, rb - 9), paint((62, 62, 68)))
    for ux, uy in ((0.22, 0.10), (0.22, 0.20), (0.36, 0.15)):
        cc.drawCircle(pw * ux, ph * uy, 20, paint((24, 24, 28)))
        cc.drawCircle(pw * ux, ph * uy, 20, paint((110, 110, 118), Style=skia.Paint.kStroke_Style, StrokeWidth=3))
    layers.append((su.makeImageSnapshot(), pw, ph, 9.0))
    # 1 battery
    bw, bh = pw * 0.70, ph * 0.46
    su, cc = surf(bw, bh)
    cc.drawRRect(rrect(0, 0, bw, bh, 16), paint((52, 54, 60)))
    cc.drawRRect(rrect(14, 14, bw - 28, bh - 28, 10), paint((72, 75, 82)))
    cc.drawRRect(rrect(bw * 0.3, bh * 0.42, bw * 0.4, bh * 0.16, 6), paint((220, 220, 226)))
    layers.append((su.makeImageSnapshot(), bw, bh, 10.0))
    # 2 logic board
    gw, gh = pw * 0.84, ph * 0.38
    su, cc = surf(gw, gh)
    cc.drawRRect(rrect(0, 0, gw, gh, 14), paint((30, 108, 72)))
    for x0, y0, w0, h0 in ((0.10, 0.12, 0.34, 0.30), (0.54, 0.10, 0.36, 0.22), (0.56, 0.42, 0.22, 0.20),
                           (0.12, 0.56, 0.22, 0.28), (0.42, 0.66, 0.44, 0.18)):
        cc.drawRRect(rrect(gw * x0, gh * y0, gw * w0, gh * h0, 4), paint((26, 28, 32)))
    for i in range(14):
        cc.drawCircle(gw * (0.06 + 0.065 * i), gh * 0.94, 3.2, paint((212, 169, 74)))
    layers.append((su.makeImageSnapshot(), gw, gh, 6.0))
    # 3 display: the original Duolingo (the app being reverse-engineered), first frame of its path screen
    arr = r2.SCREENS["left"][0]
    rgba = np.dstack([arr, np.full(arr.shape[:2], 255, np.uint8)])
    scr = skia.Image.fromarray(np.ascontiguousarray(rgba), colorType=skia.kRGBA_8888_ColorType,
                               alphaType=skia.kOpaque_AlphaType)
    su, cc = surf(sw, sh)
    cc.save()
    cc.clipRRect(rrect(0, 0, sw, sh, rs), True)
    cc.drawImageRect(scr, skia.Rect.MakeWH(sw, sh), SMP)
    cc.restore()
    layers.append((su.makeImageSnapshot(), sw, sh, 6.0))
    # 4 glass: clear, with a rim and one soft highlight band
    su, cc = surf(pw, ph)
    cc.drawRRect(rrect(0, 0, pw, ph, rb), paint(WHITE, 0.14))
    cc.save()
    cc.clipRRect(rrect(0, 0, pw, ph, rb), True)
    hl = skia.Path()
    hl.addPoly([skia.Point(pw * 0.55, 0), skia.Point(pw * 0.85, 0), skia.Point(pw * 0.15, ph),
                skia.Point(-pw * 0.15, ph)], True)
    cc.drawPath(hl, paint(WHITE, 0.16))
    cc.restore()
    cc.drawRRect(rrect(1, 1, pw - 2, ph - 2, rb - 1), paint(WHITE, 0.85, Style=skia.Paint.kStroke_Style,
                                                            StrokeWidth=2.5))
    layers.append((su.makeImageSnapshot(), pw, ph, 3.0))
    return layers


LAYERS = build_layers()
EDGE = skia.ColorFilters.Blend(skia.Color(20, 20, 24, 150), skia.BlendMode.kSrcATop)


def proj(u, v, z, pitch, yaw, scale):
    ps, pc = math.sin(math.radians(pitch)), math.cos(math.radians(pitch))
    ys, yc = math.sin(math.radians(yaw)), math.cos(math.radians(yaw))
    x1, y1 = u * yc - v * ys, u * ys + v * yc
    y2, z2 = y1 * pc - z * ps, y1 * ps + z * pc
    f = FOCAL / (FOCAL - z2) * scale
    cx = P3_C[0] - P3_SHIFT * pitch / POSE_3D[0]   # slides left as it tilts, so the exploded stack stays in frame
    return skia.Point(cx + x1 * f, P3_C[1] + y2 * f)


def phone3d_state(t):
    pop = ease_out_back(prog(t, PH_POP), 1.8)
    tilt = smooth(prog(t, TILT)) * (1 - smooth(prog(t, UPRIGHT)))
    bounce = 0.05 * math.sin(math.pi * prog(t, UPRIGHT))
    pitch, yaw = POSE_3D[0] * tilt, POSE_3D[1] * tilt
    gaps = []
    for i in range(len(LAYERS)):
        d = 0.07 * (len(LAYERS) - 1 - i)          # top layers leave first
        o = ease_out_back(prog(t, (EXPLODE[0] + d, EXPLODE[1] - 0.28 + d)), 1.3)
        o *= 1 - ease_in_cubic(prog(t, SNAP))
        gaps.append(o)
    return pop * (1 + bounce), pitch, yaw, gaps


def draw_phone3d(c, t):
    if t < PH_POP[0]:
        return
    sc, pitch, yaw, gaps = phone3d_state(t)
    if sc <= 0.001:
        return
    n = len(LAYERS)
    zs = []
    for i, g in enumerate(gaps):
        bob = 7.0 * math.sin(2 * math.pi * t / 1.9 + i * 1.1) * g
        zs.append((i - (n - 1) / 2) * lerp(GAP_SHUT, GAP_OPEN, g) + bob)
    # floor shadow (under the stack)
    sh_w = r2.PH_W * P3_SCALE * sc * (0.9 + 0.3 * pitch / POSE_3D[0])
    c.drawOval(skia.Rect.MakeXYWH(P3_C[0] - sh_w / 2, P3_C[1] + 410 * sc, sh_w, 70 * sc),
               blur_paint((0, 0, 0), 0.30, 22))
    corners = []
    for i, (img, w, h, thk) in enumerate(LAYERS):
        for zz, edge in ((zs[i] - thk, True), (zs[i], False)):
            pts = [proj(u, v, zz, pitch, yaw, sc) for u, v in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2),
                                                                (-w / 2, h / 2))]
            m = skia.Matrix()
            src = [skia.Point(0, 0), skia.Point(img.width(), 0), skia.Point(img.width(), img.height()),
                   skia.Point(0, img.height())]
            if not m.setPolyToPoly(src, pts):
                continue
            c.save()
            c.concat(m)
            p = skia.Paint(AntiAlias=True)
            if edge:
                p.setColorFilter(EDGE)
            c.drawImage(img, 0, 0, SMP, p)
            c.restore()
        if i in (0, n - 1):
            corners.append([(u, v, zs[i]) for u, v in ((-w / 2 + 30, -h / 2 + 30), (w / 2 - 30, -h / 2 + 30),
                                                       (w / 2 - 30, h / 2 - 30), (-w / 2 + 30, h / 2 - 30))])
    # dashed guide lines frame -> glass while apart
    ga = clamp(min(gaps) * 1.6) if gaps else 0
    if ga > 0.02 and len(corners) == 2:
        dash = paint(WHITE, 0.75 * ga, Style=skia.Paint.kStroke_Style, StrokeWidth=2.2,
                     PathEffect=skia.DashPathEffect.Make([10, 9], 0))
        for (u, v, z0), (_, _, z1) in zip(corners[0], corners[1]):
            a, b = proj(u, v, z0, pitch, yaw, sc), proj(u, v, z1, pitch, yaw, sc)
            c.drawLine(a, b, dash)


# ================================================================ frame
def compose(frame, t, out):
    out[:] = frame
    c = skia.Surface(out).getCanvas()
    if t < OUT[1] + 0.05:
        draw_old_phone(c, "left", t)
        draw_old_phone(c, "right", t)
        draw_equals(c, t)
    if t >= CARD_POP:
        draw_tiles(c, t)
        draw_phone3d(c, t)
    return out


MOVES = [(0.0, 0.4, 3), (GLIDE[0], GLIDE[1], 6), (EQ, EQ + 0.25, 6), (OUT[0], OUT[1] + 0.05, 10),
         (CARD_POP, CARD_POP + 0.3, 6), (TILT[0], EXPLODE[1], 6), (FLIP1[0], FLIP2[1], 8), (SNAP[0], UPRIGHT[1], 8)]
SHUTTER = 0.5


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b:
            n = max(n, k)
    return n


def render_frame(frame, t, out):
    if OUT[1] + 0.05 < t < CARD_POP - 0.5 / FPS:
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
