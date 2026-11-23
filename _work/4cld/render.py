"""4cld (sources/Claude-Course/4cld.mp4, 17.68 s, 3840x2160 29.97 fps): the Claude course, "why do you need Projects?".

The clusag look on the clusag kit (../clusag_kit/kit.py), as 1cld: Claude's cream page, ink, one orange; Source Serif 4 + Inter;
soft entrances, his video shrinking into a window to open the page. One continuous take (no jump cut), so one face stretch.

  F1  0.00-2.10   left of the head: the question card "Project'lar / nima uchun kerak?", an orange "?" on "kerak"
  B1  2.10-end    Siz -> a subject slot -> "Fan" -> "Biologiya"; the book, then four PDFs dropping in ("darsliklar tushadi"),
                  "5 ta darslik"; push to four chats: 1-chat "Biologiya" with the book + files, three "Yangi chat" from
                  New chat; the book and file light in 1-chat and show as dashed empty slots in the new ones; "?" by Claude.
                  Held to the end (5cld can open on it)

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
SRC = f"{ROOT}/sources/Claude-Course/4cld.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 530
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
TIN, TOUT = 0.78, 0.55          # his video shrinks into a window and dissolves (no way back: the page is held to the end)
B1 = (2.10, 999.0)              # 0.5 s before "sizda"; held to the end

# "Xoʻp, Project'lar oʻzi sizga nima uchun kerak?"
F1_IN = 0.04                    # "Xoʻp"
Q_WORDS = [("nima", 1.00), ("uchun", 1.18), ("kerak?", 1.40)]
PROJ = 0.22                     # "Project'lar"
KERAK = 1.44                    # "kerak"   the "?" disc
# "Misol uchun, deylik, sizda qanaqadir bitta fan bor, oʻqiysiz, va sizda, deylik, biologiya fani bor,"
MISOL = 2.40                    # (the page opening; "Misol uchun" was said at 1.74)
SIZ = 2.62                      # "sizda"
SLOT = 3.04                     # "qanaqadir"
FAN = 3.71                      # "fan"
READ = 4.25                     # "oʻqiysiz"
BIO = 5.81                      # "biologiya"
# "va oʻshani siz oʻqishingiz kerak, va oʻsha haqida sizga koʻproq darsliklar tushadi."
OUT1 = 6.71                     # "va"      Siz and the arrow leave
GLIDE = 6.81                    # "oʻshani" Biologiya glides left
BOOK = 7.61                     # "oʻqishingiz"
LINK = 8.69                     # "oʻsha haqida"
FILES = [9.41, 9.60, 9.79, 9.98]    # "koʻproq darsliklar tushadi": four PDFs drop in
DROP = 0.45
# "Siz har doim yangi chat ochsangiz, siz berayotgan oldingi kitobni, faylni Claude sunʼiy intellekti, sunʼiy intellekti"
PUSH = 10.70                    # (the pause after "tushadi")
CUR_IN = 11.10
CLICKS = [11.66, 12.22, 12.74]  # "har", "yangi", "ochsangiz": New chat, three times
OLD = 14.08                     # "oldingi"
KITOB = 14.48                   # "kitobni"
FAYL = 15.12                    # "faylni"
QCL = 15.80                     # "Claude"  a "?" by Claude in each new chat
QSTEP = 0.15

MOVES = [(B1[0], B1[0] + TIN, 8), (GLIDE, GLIDE + 0.7, 6), (PUSH, PUSH + 0.6, 8), (FILES[0], FILES[-1] + DROP, 4),
         (CUR_IN, CLICKS[0], 4)]
ACTIVE_FROM = 0.0

SFX = [  # (time, kind, peak dB, pan)
    (F1_IN, "swish", -33, -0.5), (PROJ, "pop", -30, -0.5), (KERAK, "pop", -29, -0.4),
    (B1[0] + 0.05, "swish", -30, 0.0), (SIZ, "pop", -30, -0.4), (SLOT, "tick", -32, 0.4), (FAN, "pop", -30, 0.4),
    (BIO, "thump", -28, 0.4), (GLIDE, "swish", -32, 0.0), (BOOK, "pop", -30, 0.0),
    (FILES[0] + DROP * 0.8, "tick", -33, 0.4), (FILES[-1] + DROP * 0.8, "tick", -33, 0.6),
    (PUSH, "swish", -31, 0.0)] + [
    (tc, "click", -26, -0.1) for tc in CLICKS] + [
    (KITOB, "pop", -30, -0.7), (KITOB + 0.15, "tick", -33, 0.3), (FAYL, "pop", -30, -0.7), (FAYL + 0.15, "tick", -33, 0.3),
    (QCL, "pop", -31, 0.2)]


# ---------------------------------------------------------------- small pieces (1cld's put / dashed_rrect / role_tile, clusag2's cursor)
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


def dashed_rrect(c, x, y, w, h, r, rgb=MUTED, sw=6, a=1.0, on=30, off=22):
    p = stroke(rgb, sw, a)
    p.setPathEffect(skia.DashPathEffect.Make([on, off], 0))
    c.drawRRect(rrect(x, y, w, h, r), p)


def role_tile(c, s, label, icon_name):
    """a white tile centred on (0, 0): a Lucide icon and its name"""
    w, h = s, s * 1.14
    r = s * 0.16
    x, y = -w / 2, -h / 2
    soft_shadow(c, x, y, w, h, r, a=0.16, sigma=s * 0.07, dy=s * 0.035)
    c.drawRRect(rrect(x, y, w, h, r), paint(WHITE))
    c.drawRRect(rrect(x, y, w, h, r), stroke(HAIR, max(3, s * 0.008)))
    icon(c, icon_name, 0, y + h * 0.40, s * 0.42, INK, sw=1.7)
    ctext(c, label, 0, y + h * 0.82, "uisb", max(s * 0.15, 52), INK)


def cursor_path(t, pts):
    """pts = [(t, x, y)]: the cursor glides between points (ease in-out), holds between them"""
    if t <= pts[0][0]:
        return pts[0][1], pts[0][2]
    for (t0, x0, y0), (t1, x1, y1) in zip(pts, pts[1:]):
        if t < t1:
            e = ease_in_out((t - t0) / (t1 - t0))
            return lerp(x0, x1, e), lerp(y0, y1, e)
    return pts[-1][1], pts[-1][2]


def press_at(t, clicks):
    return 1 - 0.15 * sum(bump(t, tc, 1, 0.16) for tc in clicks)


def new_chat_pill(c, cx, cy, s=1.0, a=1.0, press=1.0, ring=0.0):
    """claude.ai's New chat: the orange plus disc and the label (clusag2)"""
    w, h = 640 * s, 170 * s
    c.save()
    c.translate(cx, cy)
    c.scale(press, press)
    soft_shadow(c, -w / 2, -h / 2, w, h, h / 2, a=0.16 * a, sigma=30 * s, dy=12 * s)
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), paint(WHITE, a))
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), stroke(mix(HAIR, ACCENT, ring), 4 * s, a))
    c.drawCircle(-w / 2 + 95 * s, 0, 52 * s, paint(ACCENT, a))
    c.drawLine(-w / 2 + 73 * s, 0, -w / 2 + 117 * s, 0, stroke(WHITE, 9 * s, a))
    c.drawLine(-w / 2 + 95 * s, -22 * s, -w / 2 + 95 * s, 22 * s, stroke(WHITE, 9 * s, a))
    text(c, "New chat", -w / 2 + 180 * s, 26 * s, "uisb", 74 * s, INK, a)
    c.restore()


def dna(c, cx, cy, size, rgb=INK, a=1.0, sw=1.8):
    """a DNA helix in Lucide's line style (no Lucide dna icon in the workspace): two strands on a diagonal, 1.25 turns, rungs"""
    if a <= 0.002:
        return
    L, A = size * 1.22, size * 0.22
    turns = 2.5 * math.pi
    pen = stroke(rgb, size * sw / 24, a)
    c.save()
    c.translate(cx, cy)
    c.rotate(-45)
    n = 90
    for ph in (0.0, math.pi):
        p = skia.Path()
        for i in range(n + 1):
            u = i / n
            x, y = (u - 0.5) * L, A * math.sin(ph + u * turns)
            p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
        c.drawPath(p, pen)
    rung = stroke(rgb, size * sw / 24 * 0.8, a)
    for j in range(1, 10):
        u = j / 10
        s = math.sin(u * turns)
        if abs(s) < 0.55:
            continue
        x = (u - 0.5) * L
        c.drawLine(x, -A * abs(s) + size * 0.07, x, A * abs(s) - size * 0.07, rung)
    c.restore()


def book(c, cx, cy, w, h, a=1.0, title="Biologiya", lit=0.0):
    """a closed textbook: Claude-orange cover, a darker spine, cream page edge, the DNA and a serif title"""
    if a <= 0.002:
        return
    x, y = cx - w / 2, cy - h / 2
    r = w * 0.06
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    soft_shadow(c, x, y, w, h, r, a=0.22, sigma=w * 0.06, dy=w * 0.035)
    c.drawRRect(rrect(x + w * 0.04, y + h * 0.03, w * 0.96, h * 0.97, r), paint(CREAM_2))     # page edge
    c.drawRRect(rrect(x, y, w * 0.97, h * 0.965, r), paint(ACCENT))
    c.drawRRect(rrect(x, y, w * 0.13, h * 0.965, r), paint(mix(ACCENT, (0, 0, 0), 0.16)))
    c.drawRect(skia.Rect.MakeXYWH(x + w * 0.13, y, w * 0.02, h * 0.965), paint(mix(ACCENT, (0, 0, 0), 0.08)))
    mid = x + w * 0.13 + (w * 0.84) / 2
    dna(c, mid, y + h * 0.35, w * 0.5, WHITE, 1.0, sw=2.0)
    size = w * 0.17
    while tw(title, "serif", size) > w * 0.72 and size > 8:
        size *= 0.95
    ctext(c, title, mid, y + h * 0.74, "serif", size, WHITE)
    c.drawRRect(rrect(mid - w * 0.2, y + h * 0.82, w * 0.4, h * 0.012, h * 0.006), paint(WHITE, 0.6))
    if lit > 0:
        c.drawRRect(rrect(x - w * 0.06, y - w * 0.06, w * 1.08, h + w * 0.1, r * 1.6), stroke(ACCENT, max(5, w * 0.02), lit))
    if a < 0.999:
        c.restore()


def file_stack(c, cx, cy, h, a=1.0):
    """three PDFs in a loose stack, the back ones peeking out up-right"""
    for dx, dy, rot in ((0.16, -0.08, 8), (0.08, -0.04, 4), (-0.04, 0.03, 0)):
        c.save()
        c.translate(cx + dx * h, cy + dy * h)
        c.rotate(rot)
        file_icon(c, 0, 0, h, "PDF", a)
        c.restore()


def file_outline(c, cx, cy, h, a=1.0):
    """a dashed empty page with a folded corner: the file that isn't there"""
    w = h * 0.78
    x, y = cx - w / 2, cy - h / 2
    f = h * 0.24
    p = skia.Path()
    p.moveTo(x + h * 0.06, y)
    p.lineTo(x + w - f, y)
    p.lineTo(x + w, y + f)
    p.lineTo(x + w, y + h - h * 0.06)
    p.quadTo(x + w, y + h, x + w - h * 0.06, y + h)
    p.lineTo(x + h * 0.06, y + h)
    p.quadTo(x, y + h, x, y + h - h * 0.06)
    p.lineTo(x, y + h * 0.06)
    p.quadTo(x, y, x + h * 0.06, y)
    p.close()
    c.drawPath(p, paint(PAGE, a))
    pen = stroke(MUTED, 6, a)
    pen.setPathEffect(skia.DashPathEffect.Make([26, 20], 0))
    c.drawPath(p, pen)


# ---------------------------------------------------------------- F1: the viewer's question (left of the head)
F1_X, F1_Y, F1_W, F1_H = 160, 400, 1200, 600


def f1_card(c, t):
    if not (F1_IN <= t < B1[0] + TIN):
        return

    def fn(cc):
        card(cc, F1_W, F1_H)
        folder(cc, 125, 128, 110)
        text(cc, "Savol", 215, 152, "uisb", 62, GREY)
        a, r, _ = enter(t, PROJ - 0.04, 0.45)
        text(cc, "Project'lar", 70, 350 + r * 0.6, "serif", 150, ACCENT, a)
        size = 150
        line = " ".join(wd for wd, _ in Q_WORDS)
        while tw(line, "serif", size) > F1_W - 140:
            size *= 0.97
        x = 70
        for wd, t0 in Q_WORDS:
            a, r, _ = enter(t, t0 - 0.04, 0.4)
            text(cc, wd, x, 520 + r * 0.6, "serif", size, INK, a)
            x += tw(wd + " ", "serif", size)
        k = clamp((t - KERAK) / 0.35)          # the "?" on "kerak"
        if k > 0:
            cc.save()
            cc.translate(F1_W - 125, 125)
            s = lerp(0.6, 1.0, ease_out_back(k, 1.4))
            cc.rotate(14 * math.sin((t - KERAK) * 9) * math.exp(-(t - KERAK) * 2.6))
            cc.scale(s, s)
            cc.drawCircle(0, 0, 86, paint(ACCENT, smooth(k * 2)))
            ctext(cc, "?", 0, 44, "serif", 130, WHITE, smooth(k * 2))
            cc.restore()
    shown(c, t, F1_IN, None, F1_X, F1_Y, F1_W, F1_H, fn)


# ---------------------------------------------------------------- B1a + B1b: you, a subject, biology; the textbooks drop in
ROW_Y = 1140
SIZ_X, SIZ_S = 1000, 620
SUB_X0, SUB_X1 = 2840, 900      # the subject card, then where it glides on "oʻshani"
SUB_W, SUB_H = 900, 980
BOOK_X, BOOK_W, BOOK_H = 2080, 560, 740
FILE_XY = [(2800, 860), (3300, 860), (2800, 1420), (3300, 1420)]
FILE_HH = 460
COUNT_XY = (2650, 1900)


def subject_card(c, t):
    """the dashed "?" slot, filled as "Fan" on "fan", turned into "Biologiya" on "biologiya"; centred on (0, 0)"""
    fill = smooth((t - FAN + 0.04) / 0.35)
    bio = smooth((t - BIO + 0.04) / 0.4)
    x, y, w, h, r = -SUB_W / 2, -SUB_H / 2, SUB_W, SUB_H, 70
    if fill < 1:
        c.drawRRect(rrect(x, y, w, h, r), paint(WHITE, 0.55 * (1 - fill)))
        dashed_rrect(c, x, y, w, h, r, MUTED, 7, 1 - fill)
        ctext(c, "?", 0, 120, "serif", 360, MUTED, 1 - fill)
    if fill > 0:
        s = 1 + bump(t, BIO, 0.05, 0.35)
        c.save()
        c.scale(s, s)
        c.saveLayerAlpha(None, int(255 * fill))
        soft_shadow(c, x, y, w, h, r, a=0.18, sigma=50, dy=22)
        c.drawRRect(rrect(x, y, w, h, r), paint(mix(WHITE, PEACH, 0.5 * bio)))
        c.drawRRect(rrect(x, y, w, h, r), stroke(mix(HAIR, ACCENT, bio), lerp(4, 7, bio)))
        icon(c, "book-open", 0, -120, 400, INK, 1 - bio, sw=1.6)
        dna(c, 0, -120, 400, ACCENT, bio, sw=1.6)
        ctext(c, "Fan", 0, 340, "serif", 150, INK, 1 - bio)
        ctext(c, "Biologiya", 0, 340, "serif", 150, INK, bio)
        c.restore()
        c.restore()


def s_fan(c, t):
    page(c)
    put(c, t, MISOL, W / 2, 400, lambda cc: ctext(cc, "M I S O L", 0, 0, "uisb", 76, ACCENT), 0.6)
    # you
    put(c, t, SIZ, SIZ_X, ROW_Y, lambda cc: role_tile(cc, SIZ_S, "Siz", "user"), 0.6, out=OUT1)
    # the arrow: you study it
    k = ease_in_out((t - READ) / 0.5)
    if k > 0:
        oa = 1 - smooth((t - OUT1) / 0.45)
        x0, x1 = SIZ_X + SIZ_S / 2 + 70, SUB_X0 - SUB_W / 2 - 70
        xe = lerp(x0, x1, k)
        p = stroke(ACCENT, 16, oa)
        c.drawLine(x0, ROW_Y, xe, ROW_Y, p)
        c.drawLine(xe, ROW_Y, xe - 50, ROW_Y - 44, p)
        c.drawLine(xe, ROW_Y, xe - 50, ROW_Y + 44, p)
    put(c, t, READ + 0.15, (SIZ_X + SIZ_S / 2 + SUB_X0 - SUB_W / 2) / 2, ROW_Y + 190,
        lambda cc: chip(cc, 0, 0, "oʻqiysiz", 70, INK, WHITE, "book-open"), 0.5, out=OUT1)
    # the line from the subject to its books, on "oʻsha haqida"
    g = ease_in_out((t - GLIDE) / 0.7)
    sx = lerp(SUB_X0, SUB_X1, g)
    lk = ease_in_out((t - LINK) / 0.45)
    if lk > 0:
        x0, x1 = SUB_X1 + SUB_W / 2 + 40, BOOK_X - BOOK_W / 2 - 40
        c.drawLine(x0, ROW_Y, lerp(x0, x1, lk), ROW_Y, stroke(mix(HAIR, ACCENT, 0.55), 9))
        c.drawCircle(x0, ROW_Y, 16, paint(ACCENT))
        if lk >= 1:
            c.drawCircle(x1, ROW_Y, 16, paint(ACCENT))
    # the subject card
    if t >= SLOT:
        put(c, t, SLOT, sx, ROW_Y, lambda cc: subject_card(cc, t), 0.6)
    # the book, then the files dropping in
    put(c, t, BOOK, BOOK_X, ROW_Y, lambda cc: book(cc, 0, 0, BOOK_W, BOOK_H), 0.6)
    landed = 0
    for i, (fx, fy) in enumerate(FILE_XY):
        k = (t - FILES[i]) / DROP
        if k <= 0:
            continue
        landed += k >= 0.8
        e = ease_out_quart(k)
        y = lerp(-FILE_HH, fy, e)
        rot = lerp([-10, 8, -6, 9][i], 0, e)
        c.save()
        c.translate(fx, y)
        c.rotate(rot)
        file_icon(c, 0, 0, FILE_HH, "PDF", smooth(k / 0.3))
        c.restore()
    # the count: the book is 1, each file adds one
    n = (1 if t >= BOOK + 0.2 else 0) + landed
    if n > 0:
        s = 1 + sum(bump(t, FILES[i] + DROP * 0.8, 0.06, 0.25) for i in range(4))
        put(c, t, BOOK + 0.2, *COUNT_XY, lambda cc: (cc.scale(s, s), chip(cc, 0, 0, f"{n} ta darslik", 76,
                                                                        ACCENT if n == 5 else INK, WHITE, "book-open")), 0.5)


# ---------------------------------------------------------------- B1c: every new chat starts empty
CW, CH, CY = 800, 1460, 420
CXS = [200 + i * 880 for i in range(4)]
PILL = (1920, 215)
ATT_Y = 455                      # attachments row inside a chat card
BOOK_AT, FILE_AT = 230, 545      # their x inside the card
SB_W, SB_H, SF_H = 230, 300, 290


def chat_frame(c, i, title, lit=0.0):
    soft_shadow(c, 0, 0, CW, CH, 54, a=0.16, sigma=44, dy=18)
    c.drawRRect(rrect(0, 0, CW, CH, 54), paint(WHITE))
    c.drawRRect(rrect(0, 0, CW, CH, 54), stroke(mix(HAIR, ACCENT, lit), lerp(3, 8, lit)))
    draw_sprite(c, "claude", 80, 92, 72, shadow=False)
    text(c, title, 140, 118, "serif", 76, INK)
    c.drawCircle(CW - 80, 92, 42, paint(INK))
    ctext(c, str(i + 1), CW - 80, 112, "uisb", 56, WHITE)
    c.drawLine(0, 180, CW, 180, stroke(HAIR, 3))
    # a small composer at the bottom
    c.drawRRect(rrect(50, CH - 190, CW - 100, 140, 40), paint(WHITE))
    c.drawRRect(rrect(50, CH - 190, CW - 100, 140, 40), stroke(HAIR, 3))
    text(c, "Claudeʼga yozing", 100, CH - 102, "ui", 52, (172, 168, 160))
    c.drawRRect(rrect(CW - 160, CH - 162, 84, 84, 22), paint(ACCENT))
    c.drawLine(CW - 118, CH - 100, CW - 118, CH - 140, stroke(WHITE, 7))
    c.drawLine(CW - 134, CH - 124, CW - 118, CH - 140, stroke(WHITE, 7))
    c.drawLine(CW - 102, CH - 124, CW - 118, CH - 140, stroke(WHITE, 7))


def first_chat(c, t):
    lit = smooth((t - OLD) / 0.35)
    chat_frame(c, 0, "Biologiya", lit)
    # your message: the book and the files as attachments
    c.drawRRect(rrect(60, 230, CW - 120, 450, 40), paint(CREAM_2))
    kb = smooth((t - KITOB) / 0.3)
    kf = smooth((t - FAYL) / 0.3)
    for k, x, w_, h_ in ((kb, BOOK_AT, SB_W + 60, SB_H + 50), (kf, FILE_AT, 330, SF_H + 50)):
        if k > 0:
            c.drawRRect(rrect(x - w_ / 2, ATT_Y - h_ / 2, w_, h_, 30), paint(PEACH, k))
    sb = 1 + bump(t, KITOB, 0.07, 0.3)
    c.save()
    c.translate(BOOK_AT, ATT_Y)
    c.scale(sb, sb)
    book(c, 0, 0, SB_W, SB_H)
    c.restore()
    ring_burst(c, BOOK_AT, ATT_Y, t, KITOB, 120, 260)
    sf = 1 + bump(t, FAYL, 0.07, 0.3)
    c.save()
    c.translate(FILE_AT, ATT_Y)
    c.scale(sf, sf)
    file_stack(c, 0, 0, SF_H)
    c.restore()
    ring_burst(c, FILE_AT, ATT_Y, t, FAYL, 120, 260)
    # Claude's reply
    draw_sprite(c, "claude", 110, 800, 64, shadow=False)
    for j, lw in enumerate([0.92, 0.84, 0.7, 0.88, 0.55]):
        c.drawRRect(rrect(170, 778 + j * 66, (CW - 240) * lw, 32, 16), paint(SKEL))


def new_chat(c, t, i):
    chat_frame(c, i, "Yangi chat")
    draw_sprite(c, "claude", CW / 2, 960, 150, shadow=False)
    # the book and the files that aren't here
    for t0, fn in ((KITOB + 0.1 + i * 0.08, lambda cc: (cc.drawRRect(rrect(-SB_W / 2, -SB_H / 2, SB_W, SB_H, 18), paint(PAGE)),
                                                         dashed_rrect(cc, -SB_W / 2, -SB_H / 2, SB_W, SB_H, 18, MUTED, 6),
                                                         icon(cc, "book-open", 0, 0, 110, MUTED, sw=1.6))),
                   (FAYL + 0.1 + i * 0.08, lambda cc: (file_outline(cc, 0, 0, SF_H), icon(cc, "file-text", 0, 20, 100, MUTED, sw=1.6)))):
        x = BOOK_AT if t0 < FAYL else FILE_AT
        put(c, t, t0, x, ATT_Y, fn, 0.5)

    # "?" by Claude
    def q(cc):
        soft_shadow(cc, -78, -78, 156, 156, 78, a=0.14, sigma=20, dy=8)
        cc.drawCircle(0, 0, 78, paint(WHITE))
        cc.drawCircle(0, 0, 78, stroke(HAIR, 4))
        ctext(cc, "?", 0, 40, "serif", 120, GREY)
    put(c, t, QCL + (i - 1) * QSTEP, CW / 2 + 165, 790, q, 0.5)


def s_chats(c, t):
    page(c)
    ring = smooth((t - CLICKS[0] + 0.3) / 0.3) * (1 - smooth((t - CLICKS[-1] - 0.4) / 0.4))
    put(c, t, PUSH + 0.25, *PILL, lambda cc: new_chat_pill(cc, 0, 0, press=press_at(t, CLICKS), ring=ring), 0.5)
    for tc in CLICKS:
        ring_burst(c, PILL[0] - 320 + 95, PILL[1], t, tc, 50, 170)
    for i in range(4):
        t0 = PUSH + 0.15 if i == 0 else CLICKS[i - 1] + 0.04

        def fn(cc, i=i):
            cc.translate(-CW / 2, -CH / 2)
            first_chat(cc, t) if i == 0 else new_chat(cc, t, i)
        put(c, t, t0, CXS[i] + CW / 2, CY + CH / 2, fn, 0.6)
    # the cursor clicks New chat three times
    tip = (PILL[0] - 320 + 105, PILL[1] + 12)
    x, y = cursor_path(t, [(CUR_IN, 2700, 1500), (CLICKS[0] - 0.08, *tip), (CLICKS[-1] + 0.3, *tip), (CLICKS[-1] + 0.9, 2300, 900)])
    ca = smooth((t - CUR_IN) / 0.15) * (1 - smooth((t - CLICKS[-1] - 0.6) / 0.3))
    draw_cursor(c, x, y, 9.0, ca, press_at(t, CLICKS))


# ---------------------------------------------------------------- frame
STRETCHES = [(B1, [(B1[0], s_fan), (PUSH, s_chats)])]


def face_overlays(c, t):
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
