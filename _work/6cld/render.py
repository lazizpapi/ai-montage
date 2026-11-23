"""6cld (sources/Claude-Course/6cld.mp4, 10.51 s, 3840x2160 29.97 fps): Claude course, Claude's "doska" (Whiteboard, Beta).

"Yoki, bu yerda hattoki mana bunaqa doska degan funksiyasi bor. Xuddi misol uchun, agar Miro yoki Figma'ni ishlatib
 koʻrganmisiz, u yerda biz chizib, qanaqadir Excalidraw'lab qoʻyamiz-ku, xuddi oʻshanaqa funksiyasi ham mana shu yerda bor."

The clusag look on the clusag kit (../clusag_kit/kit.py, imported): Claude's cream page, ink, one orange; Source Serif 4 + Inter.
  F   1.22-3.63  right of the head: a card with Claude's Whiteboard tile (rebuilt from the user's screenshot), "Doska", "Whiteboard"
  B   2.85-end   Miro and Figma land on their names -> they glide into the tag row of a whiteboard: the pen draws a loop on
                 "chizib", stickies on "qanaqadir", Excalidraw joins + a sketched box and arrows, a third sticky -> on
                 "xuddi oʻshanaqa" the board shrinks into Claude's Whiteboard tile on the claude.ai page, the three tools
                 stack beside it with "=", ring on "mana shu yerda", ✓ + "Claude'da ham bor" on "bor"; held to the end
There is no jump cut in this clip, so the page is held to the last frame (7cld opens on his face).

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
SRC = f"{ROOT}/sources/Claude-Course/6cld.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 315
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
TIN, TOUT = 0.78, 0.55
B1 = (2.85, 999.0)              # "misol" -> held to the end (no jump cut to come back on)

# "Yoki, bu yerda hattoki mana bunaqa doska degan funksiyasi bor."
F_IN = 1.22                     # "doska" (1.30)
# "Xuddi misol uchun, agar Miro yoki Figma'ni ishlatib koʻrganmisiz,"
MIRO = 3.54                     # "Miro" (3.60)
YOKI = 3.90                     # "yoki" (3.94)
FIGMA = 4.16                    # "Figma'ni" (4.22)
# "u yerda biz chizib, qanaqadir Excalidraw'lab qoʻyamiz-ku,"
BOARD = 5.40                    # "u yerda" (5.53)   the logos glide into the board's tag row, the board grows behind them
CHIZ = 5.95                     # "chizib" (5.99)    the pen draws a loop
ST_A = 6.43                     # "qanaqadir" (6.47) two stickies
ST_B = 6.58
EXC = 6.85                      # "Excalidraw'lab" (6.89)  its logo joins; a sketched box, then two arrows
BOX = (6.90, 7.30)
ARR = (7.10, 7.50)
ST_D = 7.67                     # "qoʻyamiz-ku" (7.71)     the third sticky + its arrow
# "xuddi oʻshanaqa funksiyasi ham mana shu yerda bor."
MORPH = 8.40                    # "xuddi oʻshanaqa" (8.45) the board shrinks into Claude's Whiteboard tile
MORPH_D = 0.85
WB_LABEL = 9.05                 # "funksiyasi" (8.99-9.35), once the tile has settled
HERE = 9.80                     # "mana shu yerda" (9.83)
BOR = 10.17                     # "bor" (10.27)

MOVES = [(B1[0], B1[0] + TIN, 8), (BOARD, BOARD + 0.6, 6), (MORPH, MORPH + MORPH_D + 0.1, 12)]
ACTIVE_FROM = F_IN - 0.02       # frames before this are the source, copied

SFX = [  # (time, kind, peak dB, pan)
    (F_IN, "pop", -30, 0.5), (B1[0] + 0.05, "swish", -30, 0.0),
    (MIRO, "pop", -30, -0.35), (FIGMA, "pop", -30, 0.35),
    (BOARD, "swish", -32, 0.0), (CHIZ, "scratch", -35, -0.3),
    (ST_A, "pop", -31, -0.4), (EXC, "pop", -31, -0.6), (BOX[0] + 0.05, "scratch", -36, 0.0),
    (ST_D, "pop", -31, 0.5), (MORPH, "swish", -31, 0.1), (HERE, "tick", -32, 0.25), (BOR, "ding", -29, 0.25)]

# ---------------------------------------------------------------- Claude's Whiteboard tile (the user's screenshot, rebuilt)
WINE = (101, 24, 56)            # the tile
WB_PINK = (244, 168, 198)       # its circle + square icon
WB_DOODLE = (124, 40, 74)       # the faint sketch behind the icon
BETA_BG, BETA_FG = (37, 37, 37), (178, 168, 152)


def wb_deco(c, x, y, w, h, a=1.0):
    """everything on the tile but its fill, in fractions of the tile (measured on the 131 x 92 px screenshot)"""
    if a <= 0.002:
        return
    c.save()
    c.clipRRect(rrect(x, y, w, h, w * 0.107), True)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    # the faint sketch: a box low left, an arrow rising to the right
    sk = stroke(WB_DOODLE, w * 0.02)
    c.drawRRect(rrect(x - w * 0.04, y + h * 0.58, w * 0.30, h * 0.50, w * 0.05), sk)
    p = skia.Path()
    p.moveTo(x + w * 0.26, y + h * 0.84)
    p.quadTo(x + w * 0.62, y + h * 0.70, x + w * 0.90, y + h * 0.20)
    c.drawPath(p, sk)
    c.drawLine(x + w * 0.90, y + h * 0.20, x + w * 0.84, y + h * 0.27, sk)
    c.drawLine(x + w * 0.90, y + h * 0.20, x + w * 0.905, y + h * 0.32, sk)
    # the icon: a circle behind a rounded square
    sw = w * 0.0275
    c.drawCircle(x + w * 0.446, y + h * 0.42, w * 0.099, stroke(WB_PINK, sw))
    sx0, sy0, sx1, sy1 = x + w * 0.463 + sw / 2, y + h * 0.439 + sw / 2, x + w * 0.664 - sw / 2, y + h * 0.733 - sw / 2
    c.drawRRect(rrect(sx0, sy0, sx1 - sx0, sy1 - sy0, w * 0.038), paint(WINE))
    c.drawRRect(rrect(sx0, sy0, sx1 - sx0, sy1 - sy0, w * 0.038), stroke(WB_PINK, sw))
    # "Beta"
    ph = h * 0.185
    c.drawRRect(rrect(x + w * 0.03, y + h * 0.054, w * 0.237, ph, ph / 2), paint(BETA_BG, 0.92))
    ctext(c, "Beta", x + w * 0.1485, y + h * 0.054 + ph * 0.69, "uisb", h * 0.115, BETA_FG)
    if a < 0.999:
        c.restore()
    c.restore()


def wb_tile(c, x, y, w, h, a=1.0, shadow=True):
    if shadow:
        soft_shadow(c, x, y, w, h, w * 0.107, a=0.2 * a, sigma=w * 0.05, dy=w * 0.025)
    c.drawRRect(rrect(x, y, w, h, w * 0.107), paint(WINE, a))
    wb_deco(c, x, y, w, h, a)


# ---------------------------------------------------------------- small pieces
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


def sprite_at(name, size, shadow=True):
    return lambda cc: draw_sprite(cc, name, 0, 0, size, shadow=shadow)


# ---------------------------------------------------------------- F: the "Doska" card (right of the head)
F_X, F_Y, F_W, F_H = 2560, 400, 1160, 520
F_TW, F_TH = 400, 281           # the tile, 131:92


def f_card(c, t):
    if not (F_IN <= t < B1[0] + TIN):
        return

    def fn(cc):
        card(cc, F_W, F_H)
        wb_tile(cc, 70, (F_H - F_TH) / 2, F_TW, F_TH, shadow=False)
        text(cc, "Doska", 540, 290, "serif", 180, INK)
        text(cc, "Whiteboard", 546, 400, "uisb", 70, GREY)
    shown(c, t, F_IN, None, F_X, F_Y, F_W, F_H, fn)


# ---------------------------------------------------------------- B: Miro, Figma -> the board -> Claude's Whiteboard
LOGO_A = {"miro": ((1300, 960), 540), "figma": ((2540, 960), 560)}       # scene A: where they land
BX, BY, BW, BH = 280, 180, 3280, 1800                                    # the board
HEAD_H = 200
TAG_S = 140
TAG_XY = [(BX + 150 + i * 190, BY + HEAD_H / 2) for i in range(3)]        # the tag row: Miro, Figma, Excalidraw
TOOLS = ["mouse-pointer-2", "pencil", "square", "sticky", "arrow-right", "text"]
TB_X, TB_Y, TB_W = BX + 60, BY + 380, 150

# board-local (0..BW, 0..BH) contents
ST = {"A": ((900, 760), TINTS[5], ST_A), "B": ((900, 1380), TINTS[3], ST_B), "D": ((2850, 1070), TINTS[2], ST_D)}
ST_S = 400
BOX_C, BOX_W, BOX_H = (1900, 1070), 640, 400
ARROWS = [((1115, 800), (1565, 1000), (1380, 820), ARR),
          ((1115, 1340), (1565, 1140), (1380, 1320), (ARR[0] + 0.1, ARR[1] + 0.1)),
          ((2235, 1070), (2630, 1070), (2430, 1035), (ST_D - 0.05, ST_D + 0.25))]
LOOP_C, LOOP_R = (900, 760), (335, 300)

# scene C (absolute)
TILE_W, TILE_H = 1300, 913
TILE_X, TILE_Y = 2450 - TILE_W / 2, 1010 - TILE_H / 2
STACK = [(820, 700), (820, 1010), (820, 1320)]
STACK_S = 230
TAGS = ["miro", "figma", "excalidraw"]


def active_tool(t):
    for t0, t1, i in [(CHIZ - 0.05, ST_A - 0.03, 1), (ST_A - 0.03, EXC, 3), (EXC, ARR[0], 2), (ARR[0], ST_D - 0.08, 4),
                      (ST_D - 0.08, ST_D + 0.4, 3)]:
        if t0 <= t < t1:
            return i
    return 0


def tool_icon(c, name, cx, cy, s, rgb):
    if name == "square":
        c.drawRRect(rrect(cx - s * 0.36, cy - s * 0.36, s * 0.72, s * 0.72, s * 0.12), stroke(rgb, s * 0.075))
    elif name == "sticky":
        p = skia.Path()
        x0, y0, x1, y1, f = cx - s * 0.36, cy - s * 0.36, cx + s * 0.36, cy + s * 0.36, s * 0.24
        p.moveTo(x0, y0)
        p.lineTo(x1, y0)
        p.lineTo(x1, y1 - f)
        p.lineTo(x1 - f, y1)
        p.lineTo(x0, y1)
        p.close()
        c.drawPath(p, stroke(rgb, s * 0.075))
        c.drawLine(x1 - f, y1, x1 - f, y1 - f, stroke(rgb, s * 0.075))
        c.drawLine(x1 - f, y1 - f, x1, y1 - f, stroke(rgb, s * 0.075))
    else:
        icon(c, name, cx, cy, s, rgb, sw=2.0)


def sticky(c, cx, cy, s, rgb):
    x, y = cx - s / 2, cy - s / 2
    soft_shadow(c, x, y, s, s, 16, a=0.14, sigma=22, dy=12)
    c.drawRRect(rrect(x, y, s, s, 16), paint(rgb))
    ln = mix(rgb, INK, 0.13)
    for j, lw in enumerate([0.72, 0.56, 0.64]):
        c.drawRRect(rrect(x + s * 0.13, y + s * 0.2 + j * s * 0.2, s * lw, s * 0.085, s * 0.0425), paint(ln))


def rough_rect(cx, cy, w, h, seed):
    """an Excalidraw-ish rectangle: one contour, slightly bowed sides, ending past its start"""
    rng = np.random.default_rng(seed)
    j = lambda: rng.uniform(-9, 9)          # noqa: E731
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    pts = [(x0 + j(), y0 + j()), (x1 + j(), y0 + j()), (x1 + j(), y1 + j()), (x0 + j(), y1 + j()), (x0 + 14 + j(), y0 + 6 + j())]
    p = skia.Path()
    p.moveTo(*pts[0])
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        mx, my = (ax + bx) / 2 + rng.uniform(-7, 7), (ay + by) / 2 + rng.uniform(-7, 7)
        p.quadTo(mx, my, bx, by)
    return p


def rough_arrow(c, p0, p1, ctrl, k, a=1.0):
    if k <= 0:
        return
    pen = stroke(INK, 9, a)
    p = skia.Path()
    p.moveTo(*p0)
    p.quadTo(*ctrl, *p1)
    draw_on(c, p, pen, k)
    hk = clamp((k - 0.8) / 0.2)
    if hk > 0:
        ang = math.atan2(p1[1] - ctrl[1], p1[0] - ctrl[0])
        for d in (-0.5, 0.5):
            ex, ey = p1[0] - math.cos(ang + d) * 62 * hk, p1[1] - math.sin(ang + d) * 62 * hk
            c.drawLine(p1[0], p1[1], ex, ey, stroke(INK, 9, a))


def loop_path():
    p = skia.Path()
    n = 120
    for i in range(n + 1):
        u = i / n
        th = math.radians(-160 + u * 412)
        r = 1 + 0.035 * math.sin(3 * th + 0.6) + 0.07 * u
        x, y = LOOP_C[0] + LOOP_R[0] * r * math.cos(th), LOOP_C[1] + LOOP_R[1] * r * math.sin(th)
        if i == 0:
            p.moveTo(x, y)
        else:
            p.lineTo(x, y)
    return p


LOOP = loop_path()
BOX_P = [rough_rect(*BOX_C, BOX_W, BOX_H, 11), rough_rect(*BOX_C, BOX_W + 8, BOX_H - 6, 23)]


def board_content(c, t):
    """the board's inside in board-local coordinates: header, dots, toolbar, the drawing"""
    c.drawLine(0, HEAD_H, BW, HEAD_H, stroke(HAIR, 3))
    for sx, sw_ in [(BW - 520, 140), (BW - 340, 220)]:
        c.drawRRect(rrect(sx, HEAD_H / 2 - 30, sw_, 60, 30), paint(CREAM_2))
    dot = paint((226, 222, 212))
    for gy in range(HEAD_H + 90, BH - 40, 90):
        for gx in range(90, BW - 40, 90):
            c.drawCircle(gx, gy, 5, dot)
    # the toolbar
    tx, ty = TB_X - BX, TB_Y - BY
    th = 100 + len(TOOLS) * 160
    soft_shadow(c, tx, ty, TB_W, th, TB_W / 2, a=0.12, sigma=26, dy=10)
    c.drawRRect(rrect(tx, ty, TB_W, th, TB_W / 2), paint(WHITE))
    c.drawRRect(rrect(tx, ty, TB_W, th, TB_W / 2), stroke(HAIR, 3))
    cur = active_tool(t)
    for i, name in enumerate(TOOLS):
        cy = ty + 130 + i * 160
        if i == cur:
            c.drawRRect(rrect(tx + 18, cy - 57, TB_W - 36, 114, 36), paint(PEACH))
        tool_icon(c, name, tx + TB_W / 2, cy, 74, ACCENT if i == cur else GREY)
    # the orange loop on "chizib"
    k = ease_out((t - CHIZ) / 0.45)
    if k > 0:
        draw_on(c, LOOP, stroke(ACCENT, 14), k)
    # the sketched box (Excalidraw)
    kb = ease_in_out((t - BOX[0]) / (BOX[1] - BOX[0]))
    if kb > 0:
        pen = stroke(INK, 8)
        draw_on(c, BOX_P[0], pen, clamp(kb * 1.5))
        draw_on(c, BOX_P[1], stroke(INK, 6, 0.8), clamp(kb * 1.5 - 0.5))
        la = smooth((kb - 0.5) / 0.5)
        for j, lw in enumerate([0.62, 0.44]):
            c.drawRRect(rrect(BOX_C[0] - BOX_W * 0.34, BOX_C[1] - 40 + j * 90, BOX_W * lw, 40, 20), paint(SKEL, la))
    # arrows
    for p0, p1, ctrl, (a0, a1) in ARROWS:
        rough_arrow(c, p0, p1, ctrl, ease_in_out((t - a0) / (a1 - a0)))
    # stickies
    for key, ((sx, sy), rgb, t0) in ST.items():
        put(c, t, t0, sx, sy, lambda cc, rgb=rgb: sticky(cc, 0, 0, ST_S, rgb), 0.55)


def tag_xy(i, t):
    """Miro, Figma, Excalidraw: (x, y, size) on the board's tag row, then on the stack beside Claude's tile"""
    g = ease_in_out((t - MORPH - (2 - i) * 0.07) / MORPH_D)    # staggered (Excalidraw first), so they never bunch up
    hx, hy = TAG_XY[i]
    if i < 2:
        g1 = ease_in_out((t - BOARD) / 0.6)
        (ax, ay), asz = LOGO_A[TAGS[i]]
        hx, hy, hs = lerp(ax, hx, g1), lerp(ay, hy, g1), lerp(asz, TAG_S, g1)
    else:
        hs = TAG_S
    sx, sy = STACK[i]
    return lerp(hx, sx, g), lerp(hy, sy, g), lerp(hs, STACK_S, g)


def s_board(c, t):
    page(c)
    g = ease_in_out((t - MORPH) / MORPH_D)
    # the rail slides in as we arrive in claude.ai
    if t >= MORPH:
        c.save()
        c.translate(lerp(-RAIL_W - 10, 0, g), 0)
        draw_rail(c)
        c.restore()
    # scene A: the names under the two logos, "yoki" between them
    put(c, t, MIRO + 0.08, 1300, 1420, lambda cc: ctext(cc, "Miro", 0, 0, "serif", 130, INK), 0.55, out=BOARD, outdur=0.35)
    put(c, t, FIGMA + 0.08, 2540, 1420, lambda cc: ctext(cc, "Figma", 0, 0, "serif", 130, INK), 0.55, out=BOARD, outdur=0.35)
    put(c, t, YOKI - 0.04, 1920, 990, lambda cc: ctext(cc, "yoki", 0, 0, "uisb", 90, GREY), 0.45, out=BOARD, outdur=0.35)
    # the board -> the tile
    if t >= BOARD - 0.05:
        ea, er, es = enter(t, BOARD - 0.05, 0.6)
        rx, ry, rw, rh = lerp(BX, TILE_X, g), lerp(BY, TILE_Y, g), lerp(BW, TILE_W, g), lerp(BH, TILE_H, g)
        r = lerp(60, TILE_W * 0.107, g)
        c.save()
        c.translate(rx + rw / 2, ry + rh / 2 + er)
        c.scale(es, es)
        c.translate(-(rx + rw / 2), -(ry + rh / 2))
        if ea < 0.999:
            c.saveLayerAlpha(None, int(255 * ea))
        fill = smooth((g - 0.38) / 0.4)      # stays white while its drawing fades, then turns the tile's wine
        soft_shadow(c, rx, ry, rw, rh, r, a=lerp(0.14, 0.2, g), sigma=lerp(46, 64, g), dy=lerp(20, 30, g))
        c.drawRRect(rrect(rx, ry, rw, rh, r), paint(mix(WHITE, WINE, fill)))
        ca = 1 - smooth(g / 0.4)
        if ca > 0.002:
            s = rw / BW
            c.save()
            c.clipRRect(rrect(rx, ry, rw, rh, r), True)
            c.translate(rx, ry + (rh - BH * s) / 2)
            c.scale(s, s)
            if ca < 0.999:
                c.saveLayerAlpha(None, int(255 * ca))
            board_content(c, t)
            if ca < 0.999:
                c.restore()
            c.restore()
            c.drawRRect(rrect(rx, ry, rw, rh, r), stroke(HAIR, 3, ca))
        wb_deco(c, rx, ry, rw, rh, smooth((g - 0.6) / 0.4))
        if ea < 0.999:
            c.restore()
        c.restore()
    # Miro, Figma (landing in scene A, gliding into the tag row), Excalidraw (joins on its word), then the stack
    for i, (name, t0) in enumerate(zip(TAGS, (MIRO, FIGMA, EXC))):
        x, y, s = tag_xy(i, t)
        put(c, t, t0, x, y, lambda cc, name=name, s=s: draw_sprite(cc, name, 0, 0, s, shadow=s > 200), 0.6 if i < 2 else 0.5)
    # scene C: "=", Claude over the tile, "Whiteboard", the ring, ✓ and the verdict
    if t >= MORPH:
        a = enter(t, MORPH + 0.45, 0.5)[0]
        for dy in (-26, 26):
            c.drawRRect(rrect(1330 - 46, 1010 + dy - 11, 92, 22, 11), paint(ACCENT, a))

        def head(cc):
            w = tw("Claude", "serif", 130) + 170
            draw_sprite(cc, "claude", -w / 2 + 60, -45, 120, shadow=False)
            text(cc, "Claude", -w / 2 + 170, 0, "serif", 130, INK)
        put(c, t, MORPH + 0.5, TILE_X + TILE_W / 2, 400, head, 0.6)
        put(c, t, WB_LABEL - 0.04, TILE_X + TILE_W / 2, TILE_Y + TILE_H + 170,
            lambda cc: ctext(cc, "Whiteboard", 0, 0, "uisb", 100, INK), 0.55)
        k = ease_out((t - HERE) / 0.45)
        if k > 0:
            m = 44
            p = skia.Path()
            p.addRRect(rrect(TILE_X - m, TILE_Y - m, TILE_W + 2 * m, TILE_H + 2 * m, TILE_W * 0.107 + m))
            draw_on(c, p, stroke(ACCENT, 12), k)
        badge(c, TILE_X + TILE_W - 10, TILE_Y + 10, 88, t, BOR)
        put(c, t, BOR, TILE_X + TILE_W / 2, 1900,
            lambda cc: chip(cc, 0, 0, "Claude'da ham bor", 84, WHITE, GREEN, "check", border=None, icon_rgb=WHITE), 0.45)


# ---------------------------------------------------------------- frame
STRETCHES = [(B1, [(B1[0], s_board)])]


def face_overlays(c, t):
    f_card(c, t)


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
        if i % 60 == 0:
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
