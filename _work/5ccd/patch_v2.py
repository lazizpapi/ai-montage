"""render_v1.py -> render.py (v2, 2026-11-23): the user's clarification relayed while v1 was building ("the elements, the drawings,
everything has to be better … more natural, more motion animation style … not like AI slop type"). v2 closes what v1 left:
real words in place of grey bars (the chat, the style sample, the app's heading and button), drawn glyphs in place of boxed line
icons (the sheet heads, the app's cards), bigger heroes (the picker, the folder, the window, the sheets). No overshoot is added
(a settle past the mark was offered to the user and not answered). Run once: python patch_v2.py"""
import os

SP = os.path.dirname(os.path.abspath(__file__))
s = open(f"{SP}/render_v1.py", encoding="utf-8").read()


def cut(a, b, new):
    global s
    assert s.count(a) == 1, (a[:50], s.count(a))
    i, j = s.index(a), s.index(b)
    assert i < j
    s = s[:i] + new + s[j:]


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a))
    s = s.replace(a, b)


# ---------------------------------------------------------------- the app's window
cut("WIN = (470, 590, 1500, 1020)", "def block_k(t, i):", '''WIN_X, WIN_Y, WS = 300, 550, 1.07      # the app's window on the page: its top-left corner, and the scale of its 1500 x 1020 layout
WIN_W, WIN_H = 1500, 1020
BAR_H = 112
PEACH_D = (240, 190, 168)        # a deeper peach for small drawn parts


def win_pt(lx, ly):
    return WIN_X + lx * WS, WIN_Y + ly * WS


TAB_C = win_pt(330, 64)          # where the app's mark sits in the title bar
BTN_L = (820 + 170, 606 + 56)    # the button's centre in the window's own layout


''')

cut("def app_window(c, t, a=1.0):", "def cursor_a(t):", '''def app_window(c, t, a=1.0):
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


''')
rep("    x0, y0 = WIN[0], WIN[1]\n    x1, y1 = WIN[0] + WIN[2], WIN[1] + WIN[3]\n", "    x0, y0 = WIN_X, WIN_Y\n    x1, y1 = win_pt(WIN_W, WIN_H)\n")
rep("    x0, y0 = WIN[0], WIN[1]\n", "    x0, y0 = WIN_X, WIN_Y\n")
rep("lx0, lx1, ly = WIN[0] + WIN[2] + 26, FW[0] - FW_W / 2 - 26, FW[1] + 30",
    "lx0, lx1, ly = WIN_X + WIN_W * WS + 26, FW[0] - FW_W / 2 - 26, FW[1] + 30")
assert "WIN[" not in s

# ---------------------------------------------------------------- bigger heroes
rep("FW, FW_W = (2830, 1130), 860     # its centre and width on the page in scene A",
    "FW, FW_W = (2760, 1130), 1150    # its centre and width on the page in scene A")
rep("FB, FB_W = (1920, 1545), 1300", "FB, FB_W = (1920, 1550), 1340")
rep("FE, FE_W = (1920, 1230), 1480", "FE, FE_W = (1920, 1200), 1560")
rep("PICK_XY, PICK_S = (1130, 1100), 2.0\nEQ_XY = (1930, 1100)", "PICK_XY, PICK_S = (1050, 1130), 2.5\nEQ_XY = (1900, 1130)")
rep("        sc = lerp(0.7, 1, ke) * (1 + bump(t, A_EQ_PULSE, 0.16, 0.34))",
    "        sc = lerp(0.7, 1, ke) * 1.25 * (1 + bump(t, A_EQ_PULSE, 0.16, 0.34))")

# ---------------------------------------------------------------- the sheets: bigger, real words, drawn glyphs
cut("SW_, SH_ = 900, 650", "def sheet(c, i, t, lift=0.0, lit=0.0, lit_a=1.0):", '''SW_, SH_ = 980, 700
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


''')
rep("    paper(c, -SW_ / 2, -SH_ / 2, SW_, SH_, 50, lift)", "    paper(c, -SW_ / 2, -SH_ / 2, SW_, SH_, 54, lift)")
rep("    lit_ring(c, -SW_ / 2 - 5, -SH_ / 2 - 5, SW_ + 10, SH_ + 10, 54, lit, lit_a, 10)",
    "    lit_ring(c, -SW_ / 2 - 5, -SH_ / 2 - 5, SW_ + 10, SH_ + 10, 58, lit, lit_a, 10)")
rep("        dashed_rrect(c, -SW_ / 2, -SH_ / 2, SW_, SH_, 50, mix(MUTED, ACCENT, lit), 6 + 2 * lit, a, 34, 26)",
    "        dashed_rrect(c, -SW_ / 2, -SH_ / 2, SW_, SH_, 54, mix(MUTED, ACCENT, lit), 6 + 2 * lit, a, 34, 26)")
rep('        ctext(c, "?", 0, 78, "serif", 240, mix(MUTED, ACCENT, lit), a * 0.9)',
    '        ctext(c, "?", 0, 86, "serif", 264, mix(MUTED, ACCENT, lit), a * 0.9)')

# ---------------------------------------------------------------- the page: sizes that followed the old folder width
rep("    z = fw / FW_W\n    fh = fw * 0.72\n", "    z = fw / FW_W                   # the zoom of scene A's page\n    u2 = fw / 860                   # the folder's own unit\n    fh = fw * 0.72\n")
rep("    dy = -170 * (1 - kd) - 16 * z * hover", "    dy = -170 * (1 - kd) - 16 * u2 * hover")
rep("    sc = 1 + 0.035 * bump(t, A_MINE, 1.0, 0.5) + 0.02 * bump(t, B_CLOSE + 0.3, 1.0, 0.35)",
    "    sc = (1 + 0.035 * bump(t, A_MINE, 1.0, 0.5) + 0.02 * bump(t, B_CLOSE + 0.3, 1.0, 0.35)\n"
    "          + 0.012 * sum(bump(t, td + DIVE * 0.8, 1.0, 0.3) for td in B_DIVE))       # it takes each sheet with a small gulp")
rep("ring_burst(c, fx + tx, fy + ty + fh * 0.15 * open_, t, B_ENV, 120 * z, 240 * z, ACCENT, 0.5)",
    "ring_burst(c, fx + tx, fy + ty + fh * 0.15 * open_, t, B_ENV, 90 * u2, 150 * u2, ACCENT, 0.5)")
rep("        done_disc(c, fx + fw * 0.5 - 20 * z, fy - fh * 0.5 + fh * 0.13 + dy, 62 * z, seg(t, B_OK, B_OK + 0.35))",
    "        done_disc(c, fx + fw * 0.48, fy - fh * 0.5 + fh * 0.13 + dy, fw * 0.064, seg(t, B_OK, B_OK + 0.35))")
rep("            py = fy + fh / 2 + 190 * z / 1.72 + sr", "            py = fy + fh / 2 + fw * 0.115 + sr")

rep('''keeps them). The clusag look on the clusag kit (../clusag_kit/kit.py), plus this clip's try at BETTER drawing and motion
(the user, 2026-11-23: "drawing and animations, a bit improving, not just changing but improving"):''',
    '''keeps them). The clusag look on the clusag kit (../clusag_kit/kit.py), drawn and moved BETTER (the user, 2026-11-23: "drawing
and animations, a bit improving, not just changing but improving"; then "everything has to be better … more natural, more motion
animation style … not like AI slop type"). v1 is render_v1.py; this is v2 (patch_v2.py): real words in place of grey bars,
drawn glyphs in place of boxed line icons, bigger heroes. Still no overshoot.''')
open(f"{SP}/render.py", "w", encoding="utf-8").write(s)
print("render.py written (v2)")
