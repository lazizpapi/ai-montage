"""clusag5 (sources/claude-usage/clusag5.mp4, 60.79 s, 3840x2160 29.97 fps). Part 5 of 5: lifehack 8 (peak hours) and the outro.

Look A on the clusag kit (../clusag_kit/kit.py, from part 1), the same as parts 2-4: every idea as full-frame B-roll (~73 %),
the chapter page of parts 1, 3 and 4 (the number lands big, the title builds, a small scene plays), tokens as coins you
can count, the limit card that gets bitten, the 8-lifehack navigator (here it finishes: 8 / 8).

  B1  0.00-9.62    chapter 8 "Pik soatlar" (a day's load curve with its peak), then the week and the day: some days and
                   some hours light up, the limit card is bitten fast and its coins fly off
  F1  9.62-17.10   his face: Claude's post on X (skeleton text, no invented quote), highlighted on "mana shu vaqtlarida";
                   the limit card bitten on "juda ham tez ketadi"
  B2  17.10-28.75  the week grid in Tashkent time: Du…Ju light up, 17:00, the band grows to 24:00, coins pop in the
                   peak cells and fly into the token counter, which runs fast
  B3  30.69-53.85  the 24-hour clock with the peak sector; a task in the peak eats the limit faster than usual
                   ("xato vaqt"), the hand moves out of the sector; the recap: eight lifehack cards ✓ one by one, the
                   limit stays green; "murakkabroq yoʻllar": CLAUDE.md, the skills folder, both into the next video card
  F2  53.85-end    a YouTube comment types itself and posts on "qoldiring"; the navigator 8 / 8 to the end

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
kit.FILE_COL["MD"] = ACCENT
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/claude-usage/clusag5.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 1822
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
TIN, TOUT = 0.78, 0.55          # his video shrinks into a window and dissolves / opens back out of one
B1 = (0.00, 9.62)
B2 = (17.10, 28.75)
B3 = (30.69, 53.85)

# "Va oxirgi lifehackimizda bu Claudeʼning pik soatlari."
CH_NUM = 0.62                   # "lifehackimizda"   the 8 lands
CH_LABEL = 1.36                 # "bu"
CH_TITLE = 2.24                 # "pik soatlari"
CH_CURVE = (1.70, 2.90)         # the day's load curve draws, its peak fills on "pik"
# "Xoʻp, Claude ayrim kunlarda va kunning ayrim soatlarida oʻzining limitini juda ham tez ketkazib yuboradi."
S_DAY = 3.22                    # "Xoʻp"
KUNLAR = 4.10                   # "ayrim kunlarda"   five days light up
SOATLAR = 5.64                  # "ayrim soatlarida" the evening hours light up
DAY_LIM = 7.04                  # "oʻzining limitini"
DAY_BITES = [7.98, 8.46, 8.72, 9.04]    # "juda ham tez ketkazib yuboradi"
# face: "Bu haqida Claude Twitterda oʻzi ofitsial post joylagan, yaʼni mana shu mana shu vaqtlarida … limiti juda ham tez ketadi."
NAV1_IN = 9.90
POST_IN = 10.28                 # "Claude"
POST_X = 10.72                  # "Twitterda"
POST_OFF = 11.56                # "ofitsial"
POST_TEXT = (12.06, 12.70)      # "post joylagan"    the skeleton lines write on
POST_HL = [(13.28, 0), (13.60, 1)]      # "mana shu, mana shu vaqtlarida": two lines marked
F1_LIM = 15.02                  # "limiti"
F1_BITES = [15.66, 16.08, 16.34]
F1_OUT = 16.62
# "Bu vaqtlar oʻzi qachon, agar biz Toshkent vaqti bilan … dushanba kunidan juma kunigacha, soat oʻn yettidan kechqurun soat
#  yigirma birgacha, sizning limitingiz ancha tezroq ketadi."
GRID_IN = 17.40
TOSHKENT = 18.64
DUSHANBA = 20.50
JUMA = (21.27, 21.70)           # "juma kunigacha"   the tint sweeps Du -> Ju
H17 = 22.57                     # "oʻn yettidan"
H_END = (24.02, 24.97)          # "kechqurun soat … gacha"   the band grows down to 24:00 (the user: the peak is 17:00-24:00)
G_COINS = 26.55                 # "limitingiz"       coins pop in the peak cells
G_FLY = (27.73, 28.50)          # "ancha tezroq ketadi"   and fly into the counter
# face: "Shuni siz esingizga olib qoʻying"
# "agar siz qanaqadir bunaqa vazifalarni bajarayotgan boʻlsangizda, Claudeʼingiz har doimgidan tezroq limitingizni yeb qoʻysa,
#  bu siz xato vaqtda ishlatayotganingizdan boʻlishi mumkin."
CLK_IN = 30.90
TASK_IN = 31.87                 # "vazifalarni"
HAND_IN = (32.27, 33.40)        # "bajarayotgan"     the hand moves into the peak
CLK_LIM = 33.85                 # "Claudeʼingiz"
USUAL = 35.27                   # "har doimgidan"    the usual drain marked on the bar
CLK_BITES = [35.73, 36.19, 36.59, 36.75]    # "tezroq limitingizni yeb qoʻysa"
XATO = 37.99                    # "xato vaqtda"
HAND_OUT = (39.40, 40.30)       # "boʻlishi mumkin"  the hand moves out of the peak
# "Oʻylaymanki endi siz mana shu sakkizta lifehackdan foydalanib, Claude limitingizni unchi-munchiga yeb qoʻymaysiz."
S_RECAP = 40.79                 # "Oʻylaymanki" (under the cut at 40.67)
RECAP_CHECK = 42.31             # "sakkizta lifehackdan"   ✓ in a wave
RECAP_LIM = 44.09               # "Claude limitingizni"
RECAP_OK = 46.05                # "qoʻymaysiz"
# "Toʻgʻri, oʻzi bundan ham murakkabroq yoʻllar bor, misol uchun Claude em di bilan ishlash, skilllar bilan ishlash,
#  men bu haqida ham video qilaman"
S_NEXT = 46.69                  # "Toʻgʻri"
MURAKKAB = 47.77                # "murakkabroq yoʻllar"
CLAUDE_MD = 49.59               # "Claude em di"
SKILLS = 51.01                  # "skilllar"
VIDEO = 52.95                   # "video qilaman"
# face: "agar sizga bu qiziq boʻlsa, kommentariyada yozib qoldiring." then thanks and goodbye, plain
NAV2_IN = 53.95
CMT_IN = 54.11                  # "sizga"
CMT_TYPE = (55.07, 56.00)       # "kommentariyada yozib"
CMT_POST = 56.09                # "qoldiring"
CMT_OUT = 56.30                 # gone before the cut at 56.56
COMMENT = "CLAUDE.md haqida video kerak!"    # my wording

TITLES = [["Ketma-ket", "xabarlar"], ["Yangi chat"], ["Bitta promptga", "koʻproq vazifa"], ["Fayllarni", "Projectsʼga"],
          ["Claudeʼga", "ertalab salom"], ["Connector va", "plaginlar"], ["Toʻgʻri modelni", "tanlash"], ["Pik soatlar"]]

MOVES = [(B1[0], B1[0] + TIN, 8), (B1[1] - TOUT, B1[1], 8), (B2[0], B2[0] + TIN, 8), (B2[1] - TOUT, B2[1], 8),
         (B3[0], B3[0] + TIN, 8), (B3[1] - TOUT, B3[1], 8), (S_DAY, S_DAY + 0.6, 8), (S_RECAP, S_RECAP + 0.6, 8),
         (S_NEXT, S_NEXT + 0.6, 8), (HAND_IN[0], HAND_IN[1], 4), (HAND_OUT[0], HAND_OUT[1], 4), (G_FLY[0], G_FLY[1] + 0.3, 4),
         (VIDEO - 0.05, VIDEO + 0.6, 6)]
ACTIVE_FROM = 0.0

SFX = [  # (time, kind, peak dB, pan)
    (B1[0] + 0.05, "swish", -30, 0.0), (CH_NUM, "thump", -27, -0.3), (CH_TITLE, "pop", -30, 0.2), (S_DAY, "swish", -31, 0.0)] + [
    (KUNLAR + i * 0.08, "tick", -33, -0.5 + i * 0.12) for i in range(5)] + [
    (SOATLAR, "pop", -30, 0.0), (DAY_LIM, "pop", -30, 0.5)] + [(b, "bite", -28, 0.5) for b in DAY_BITES] + [
    (B1[1] - TOUT, "swish", -30, 0.0), (POST_IN, "pop", -29, 0.5), (POST_OFF, "tick", -30, 0.5)] + [
    (t0, "scratch", -33, 0.5) for t0, _ in POST_HL] + [(F1_LIM, "pop", -30, -0.5)] + [(b, "bite", -28, -0.5) for b in F1_BITES] + [
    (B2[0], "swish", -29, 0.0), (TOSHKENT, "pop", -30, -0.4), (DUSHANBA, "tick", -30, -0.5), (JUMA[1], "tick", -30, 0.1),
    (H17, "pop", -29, -0.5), (H_END[1], "pop", -29, -0.5), (G_COINS, "tick", -30, 0.0), (G_FLY[0] + 0.25, "ding", -30, 0.5),
    (B2[1] - TOUT, "swish", -30, 0.0), (B3[0], "swish", -29, 0.0), (TASK_IN, "pop", -30, 0.4), (CLK_LIM, "pop", -30, 0.4)] + [
    (b, "bite", -28, 0.4) for b in CLK_BITES] + [
    (XATO, "thump", -28, -0.3), (HAND_OUT[1], "ding", -30, -0.3), (S_RECAP, "swish", -31, 0.0)] + [
    (RECAP_CHECK + i * 0.12, "tick", -32, -0.5 + i * 0.14) for i in range(8)] + [
    (RECAP_LIM, "pop", -30, 0.0), (RECAP_OK, "ding", -27, 0.0), (S_NEXT, "swish", -31, 0.0), (CLAUDE_MD, "pop", -29, -0.4),
    (SKILLS, "pop", -29, 0.4), (VIDEO, "swish", -30, 0.0), (VIDEO + 0.5, "ding", -30, 0.0), (B3[1] - TOUT, "swish", -30, 0.0),
    (CMT_IN, "swish", -32, 0.0), (CMT_POST, "click", -26, 0.3)]


# ---------------------------------------------------------------- shared pieces
def nav_face(c, t, t_in, t_out=None, all_done_at=None):
    """the navigator docked top-left over his face: 1-7 done, 8 current; all eight done from all_done_at"""
    if t < t_in or (t_out is not None and t >= t_out + 0.45):
        return
    out = 1 - smooth((t - t_out) / 0.45) if t_out is not None else 1.0
    for i in range(8):
        a, rise, _ = enter(t, t_in + i * 0.04, 0.6)
        cur, done = (0.0, 1.0) if i < 7 else (1.0, 0.0)
        if i == 7 and all_done_at is not None:
            done = clamp((t - all_done_at) / 0.35)
            cur = 1 - smooth((t - all_done_at) / 0.35)
        nav_tile(c, NAV_DOCK_XY[0] + i * (NAV_T + NAV_G) * NAV_DOCK_S, NAV_DOCK_XY[1] + rise * 0.5, NAV_DOCK_S, i, cur, done, a * out)


def draw_chapter_page(c, t, n, t_in, t_num, t_label, title, anim):
    """part 1's chapter page (as in parts 3 and 4): n = the lifehack's number; title = [(line, t)]; anim(c, t, x, y, w, h)"""
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))
    ns = 0.8
    nx0 = W / 2 - NAV_ROW * ns / 2
    for i in range(8):
        a, rise, _ = enter(t, t_in + 0.1 + i * 0.03, 0.5)
        cur = smooth((t - t_num) / 0.35) if i == n - 1 else 0.0
        nav_tile(c, nx0 + i * (NAV_T + NAV_G) * ns, 150 + rise * 0.6, ns, i, cur, 1.0 if i < n - 1 else 0.0, a)
    g = ease_in_out((t - t_label) / 0.6)
    size = lerp(1500, 1150, g)
    cx, cy = lerp(W / 2, 760, g), lerp(1180, 1200, g)
    a, rise, s = enter(t, t_num - 0.04, 0.6)
    s = lerp(0.85, 1.0, (s - 0.95) / 0.05)
    c.save()
    c.translate(cx, cy + rise)
    c.scale(s, s)
    ctext(c, str(n), 0, size * 0.35, "serif", size, ACCENT, a)
    c.restore()
    tx = CH_TX
    la, lr, _ = enter(t, t_label + 0.4, 0.5)
    text(c, "lifehack", tx, 700 + lr, "uisb", 100, ACCENT, la)
    for j, (line, t0) in enumerate(title):
        ta, tr, _ = enter(t, t0, 0.55)
        text(c, line, tx, 930 + j * 240 + tr, "serif", 220, INK, ta)
    ay = 1080 + 240 * (len(title) - 1)
    anim(c, t, tx, ay, W - 200 - tx, H - 160 - ay)


CH_TX = 1380


def load(h):
    """a day's load on Claude by hour (0..24): low at night, a hill in the day, the peak 17-24"""
    base = 0.18 + 0.32 * math.exp(-((h - 12.5) / 3.6) ** 2)
    return base + 0.5 * smooth((h - 16.2) / 1.6) * (1 - 0.35 * smooth((h - 22.6) / 1.4))


def peak_band(c, x, y, w, h, t, t_draw, t_fill, a=1.0, labels=True):
    """the day as a curve over 24 h; the 17-24 part fills orange"""
    k = ease_in_out((t - t_draw[0]) / (t_draw[1] - t_draw[0]))
    if k <= 0:
        return
    c.drawLine(x, y + h, x + w, y + h, stroke(HAIR, 5, a))
    if labels:
        for hh in (0, 6, 12, 18, 24):
            ctext(c, f"{hh:02d}:00", x + w * hh / 24, y + h + 90, "uisb", 50, GREY, a * smooth(k * 2))
    pts = [(x + w * i / 240 * 1.0, y + h - h * load(24 * i / 240)) for i in range(241)]
    n = int(240 * k)
    if n < 2:
        return
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:n + 1]:
        p.lineTo(*q)
    fk = smooth((t - t_fill) / 0.5)
    if fk > 0 and n >= 240:
        area = skia.Path()
        i0, i1 = 170, 240
        area.moveTo(pts[i0][0], y + h)
        for q in pts[i0:i1 + 1]:
            area.lineTo(*q)
        area.lineTo(pts[i1][0], y + h)
        area.close()
        c.drawPath(area, paint(PEACH, a * fk))
        c.drawLine(pts[i0][0], y + h, pts[i0][0], pts[i0][1], stroke(ACCENT, 5, a * fk))
        c.drawLine(pts[i1][0], y + h, pts[i1][0], pts[i1][1], stroke(ACCENT, 5, a * fk))
    c.drawPath(p, stroke(ACCENT, 12, a))


# ---------------------------------------------------------------- B1: chapter 8, then the week and the day
def ch8(c, t):
    def anim(cc, tt, x, y, w, h):
        peak_band(cc, x + 40, y + 120, w - 120, h - 300, tt, CH_CURVE, CH_TITLE)
        fk = enter(tt, CH_TITLE + 0.2, 0.5)[0]
        if fk > 0:
            px = x + 40 + (w - 120) * 20.5 / 24
            pill(cc, px, y + 60, "pik", "uisb", 66, WHITE, ACCENT, pad=50, a=fk)
    draw_chapter_page(c, t, 8, B1[0], CH_NUM, CH_LABEL, [("Pik soatlar", CH_TITLE)], anim)


DAYS = ["Du", "Se", "Ch", "Pa", "Ju", "Sh", "Ya"]


def s_day(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))
    # the week: seven day tiles, five of them light up on "ayrim kunlarda"
    x0, y0, dw, gap = 300, 560, 250, 34
    for i, d in enumerate(DAYS):
        a, rise, _ = enter(t, S_DAY + 0.1 + i * 0.04, 0.5)
        lit = smooth((t - KUNLAR - i * 0.08) / 0.3) if i < 5 else 0.0
        x = x0 + i * (dw + gap)
        soft_shadow(c, x, y0 + rise, dw, dw, 50, a=0.10 * a, sigma=30, dy=12)
        c.drawRRect(rrect(x, y0 + rise, dw, dw, 50), paint(mix(WHITE, ACCENT, lit), a))
        c.drawRRect(rrect(x, y0 + rise, dw, dw, 50), stroke(mix(HAIR, ACCENT, lit), 3, a))
        ctext(c, d, x + dw / 2, y0 + rise + dw / 2 + 34, "uisb", 96, mix(INK, WHITE, lit), a)
    # the day: a 24-hour track; 17-24 fills on "ayrim soatlarida"
    tx, ty, tw_, th = 300, 1260, 7 * dw + 6 * gap, 150
    a, rise, _ = enter(t, S_DAY + 0.4, 0.5)
    c.drawRRect(rrect(tx, ty + rise, tw_, th, th / 2), paint(CREAM_2, a))
    for hh in (0, 6, 12, 18, 24):
        ctext(c, f"{hh:02d}:00", tx + tw_ * hh / 24, ty + th + 100 + rise, "uisb", 56, GREY, a)
    g = ease_in_out((t - SOATLAR) / 0.5)
    if g > 0:
        sx = tx + tw_ * 17 / 24
        sw = tw_ * 7 / 24 * g
        c.drawRRect(rrect(sx, ty, sw, th, th / 2), paint(ACCENT))
        pill(c, sx + tw_ * 3.5 / 24, ty - 110, "pik", "uisb", 66, WHITE, INK, pad=50, a=smooth(g * 2))
    # the limit card: bitten fast; each bite throws its coins off the bar
    def lim(cc):
        draw_limit(cc, t, bite_table(DAY_LIM, 82, DAY_BITES, [58, 38, 20, 6]), DAY_BITES, DAY_BITES[-1] + 0.05, (DAY_BITES[-1] + 0.1, "out"))
    shown(c, t, DAY_LIM - 0.3, None, 2520, 820, LIM_W, LIM_H, lim, 0.6)
    for b in DAY_BITES:
        for j in range(3):
            k = (t - b - j * 0.05) / 0.6
            x_from = 2520 + 56 + (LIM_W - 112) * keys(b, bite_table(DAY_LIM, 82, DAY_BITES, [58, 38, 20, 6])) / 100
            coin_fly(c, (x_from, 820 + 270), (x_from + 300 + j * 140, 820 + 1300), k, 60, arc=380)


# ---------------------------------------------------------------- F1: Claude's post on X, the limit on his face
def x_mark(c, cx, cy, s, rgb=INK, a=1.0):
    """X's mark as two strokes: a thin one and a thick one"""
    c.drawLine(cx - s * 0.42, cy - s * 0.5, cx + s * 0.42, cy + s * 0.5, stroke(rgb, s * 0.16, a, StrokeCap=skia.Paint.kButt_Cap))
    c.drawLine(cx + s * 0.42, cy - s * 0.5, cx - s * 0.42, cy + s * 0.5, stroke(rgb, s * 0.07, a, StrokeCap=skia.Paint.kButt_Cap))


def draw_post(c, t):
    w, h = RGT_W, 900

    def fn(cc):
        card(cc, w, h, fill=WHITE)
        cc.drawCircle(130, 140, 74, paint((217, 119, 87)))
        draw_sprite(cc, "claude", 130, 140, 150, shadow=False)
        text(cc, "Claude", 240, 128, "uisb", 70, INK)
        text(cc, "@claudeai", 240, 200, "ui", 56, GREY)
        xa = enter(t, POST_X, 0.4)[0]
        x_mark(cc, w - 110, 130, 74, INK, xa)
        oa = enter(t, POST_OFF, 0.45)[0]
        if oa > 0:
            chip(cc, 240 + tw("Claude", "uisb", 70) + 170, 106, "ofitsial", size=44, fg=ACCENT, bg=PEACH, icon_name="badge-check",
                 a=oa, border=None, icon_rgb=ACCENT)
        lines = [0.92, 0.84, 0.88, 0.55]
        for i, lw in enumerate(lines):
            k = ease_out((t - POST_TEXT[0] - i * 0.12) / 0.35)
            if k <= 0:
                continue
            y = 330 + i * 110
            full = (w - 160) * lw
            hl = [smooth((t - t0) / 0.3) for t0, j in POST_HL if j == i]
            if hl and hl[0] > 0:
                cc.drawRRect(rrect(68, y - 22, (full + 24) * hl[0], 80, 20), paint(PEACH))
            cc.drawRRect(rrect(80, y, full * k, 36, 18), paint(mix(SKEL, ACCENT, 0.55 * (hl[0] if hl else 0))))
        # the post's footer: time and counts as skeleton, the way X lays it out
        fa = enter(t, POST_TEXT[1], 0.5)[0]
        cc.drawLine(60, h - 190, w - 60, h - 190, stroke(HAIR, 3, fa))
        for i, ic in enumerate(("message-circle", "heart", "send")):
            icon(cc, ic, 120 + i * 300, h - 100, 64, GREY, fa)
            cc.drawRRect(rrect(170 + i * 300, h - 116, 110, 32, 16), paint(SKEL, fa))
    shown(c, t, POST_IN, F1_OUT, RGT_X, 420, w, h, fn)


def draw_f1_limit(c, t):
    tab = bite_table(F1_LIM, 70, F1_BITES, [48, 30, 14])
    shown(c, t, F1_LIM - 0.2, F1_OUT, LFT_X, 700, LIM_W, LIM_H,
          lambda cc: draw_limit(cc, t, tab, F1_BITES, F1_BITES[-1] + 0.05), 0.5, 0.4)


# ---------------------------------------------------------------- B2: the week in Tashkent time
GX0, GY0, GCW, GRH = 700, 560, 360, 88     # grid origin (top-left of the 10:00 row), column width, row height
HOURS = list(range(10, 24))                # rows 10:00 … 23:00 (the last ends at 24:00)


def cell_xy(col, hour):
    return GX0 + col * GCW, GY0 + (hour - HOURS[0]) * GRH


def s_grid(c, t):
    draw_page_base(c)
    gw, gh = 7 * GCW, len(HOURS) * GRH
    a0, r0, _ = enter(t, GRID_IN, 0.6)
    # header: Tashkent time
    ta, tr, _ = enter(t, TOSHKENT - 0.1, 0.5)
    if ta > 0:
        w_ = chip(c, GX0 + 330, 300 + tr, "Toshkent vaqti", size=64, fg=INK, bg=WHITE, icon_name="map-pin", a=ta, icon_rgb=ACCENT)
        text(c, "UTC+5", GX0 + 330 + w_ / 2 + 40, 324 + tr, "uisb", 58, GREY, ta)
    c.save()
    c.translate(0, r0)
    # columns: the weekday tint sweeps Du -> Ju
    sweep = keys(t, [(DUSHANBA - 0.05, 0.0), (DUSHANBA + 0.25, 1.0), (JUMA[0], 1.0), (JUMA[1], 5.0)])
    for i, d in enumerate(DAYS):
        x = GX0 + i * GCW
        tint = clamp(sweep - i) if t >= DUSHANBA - 0.05 else 0.0
        if tint > 0:
            c.drawRRect(rrect(x + 8, GY0 - 120, GCW - 16, gh + 130, 30), paint(PEACH, 0.75 * tint * a0))
        ctext(c, d, x + GCW / 2, GY0 - 40, "uisb", 70, mix(INK, ACCENT, tint), a0)
    # rows: hour lines and labels
    for j, hh in enumerate(HOURS + [24]):
        y = GY0 + j * GRH
        c.drawLine(GX0, y, GX0 + gw, y, stroke(HAIR, 3, a0 * 0.8))
        if hh % 2 == 1 or hh in (17, 24):
            continue
        rtext(c, f"{hh:02d}:00", GX0 - 40, y + 18, "uisb", 46, GREY, a0)
    for i in range(8):
        c.drawLine(GX0 + i * GCW, GY0, GX0 + i * GCW, GY0 + gh, stroke(HAIR, 3, a0 * 0.5))
    # the band: 17:00, then it grows down to 24:00 across Du-Ju
    y17 = GY0 + (17 - HOURS[0]) * GRH
    g = ease_in_out((t - H_END[0]) / (H_END[1] - H_END[0]))
    if t >= H17 - 0.1:
        la = smooth((t - H17 + 0.1) / 0.3)
        c.drawLine(GX0 - 10, y17, GX0 + 5 * GCW + 10, y17, stroke(ACCENT, 8, la))
        pill(c, GX0 - 150, y17, "17:00", "uisb", 54, WHITE, ACCENT, pad=34, a=la)
        bh = 7 * GRH * g
        if g > 0:
            c.drawRRect(rrect(GX0 + 14, y17, 5 * GCW - 28, bh, 26), paint((246, 200, 180)))
            c.drawRRect(rrect(GX0 + 14, y17, 5 * GCW - 28, bh, 26), stroke(ACCENT, 8))
        if g >= 1:
            pill(c, GX0 - 150, y17 + 7 * GRH, "24:00", "uisb", 54, WHITE, ACCENT, pad=34, a=smooth((t - H_END[1]) / 0.3))
    # the coins: one pops in each peak cell, then they all fly into the counter
    n_fly = 0
    cells = [(col, hh) for hh in range(17, 24) for col in range(5)]
    for k_, (col, hh) in enumerate(cells):
        x, y = cell_xy(col, hh)
        cx, cy = x + GCW / 2, y + GRH / 2
        t_pop = G_COINS + k_ * 0.018
        t_fly = G_FLY[0] + k_ * 0.018
        if t < t_pop:
            continue
        if t < t_fly:
            pa, prise, ps = enter(t, t_pop, 0.3)
            coin_disc(c, cx, cy - 6 + prise * 0.4, 40 * ps, pa)
        else:
            fk = (t - t_fly) / 0.5
            if fk < 1:
                coin_fly(c, (cx, cy - 6), (W - 380, 152 - r0), fk, 40, arc=320)
            else:
                n_fly += 1
    c.restore()
    total = 1200 + keys(t, [(G_FLY[0], 0), (G_FLY[1] + 0.3, 8400)])
    counter_pill(c, W - 120, 90, total, a0)
    if t >= G_FLY[0] + 0.25:
        ring_burst(c, W - 380, 152, t, G_FLY[0] + 0.25, 70, 200)


# ---------------------------------------------------------------- B3a: the clock
CLK_C, CLK_R = (1220, 1170), 640


def hour_angle(hh):
    """24-hour dial, 00:00 at the top, clockwise"""
    return math.radians(-90 + 360 * hh / 24)


def s_clock(c, t):
    draw_page_base(c)
    cx, cy = CLK_C
    a0, r0, s0 = enter(t, CLK_IN, 0.7)
    c.save()
    c.translate(cx, cy + r0)
    c.scale(s0, s0)
    c.saveLayerAlpha(None, int(255 * a0))
    soft_shadow(c, -CLK_R, -CLK_R, 2 * CLK_R, 2 * CLK_R, CLK_R, a=0.14, sigma=50)
    c.drawCircle(0, 0, CLK_R, paint(WHITE))
    c.drawCircle(0, 0, CLK_R, stroke(HAIR, 4))
    # the peak sector 17-24; red on "xato"
    red = smooth((t - XATO) / 0.3) * (1 - smooth((t - HAND_OUT[1]) / 0.4))
    sec = skia.Path()
    sec.moveTo(0, 0)
    sec.arcTo(skia.Rect.MakeXYWH(-CLK_R + 30, -CLK_R + 30, 2 * CLK_R - 60, 2 * CLK_R - 60), -90 + 360 * 17 / 24, 360 * 7 / 24, False)
    sec.close()
    c.drawPath(sec, paint(mix(PEACH, (247, 200, 192), red)))
    for hh in range(24):
        ang = hour_angle(hh)
        r1 = CLK_R - 40
        r2 = r1 - (50 if hh % 6 == 0 else 24)
        c.drawLine(r1 * math.cos(ang), r1 * math.sin(ang), r2 * math.cos(ang), r2 * math.sin(ang), stroke(MUTED, 8 if hh % 6 == 0 else 5))
        if hh % 6 == 0:
            ctext(c, f"{hh:02d}", (CLK_R - 170) * math.cos(ang), (CLK_R - 170) * math.sin(ang) + 30, "uisb", 84, GREY)
    pk = hour_angle(20.5)
    pl = hour_angle(18.25)
    ctext(c, "pik", (CLK_R - 390) * math.cos(pl), (CLK_R - 390) * math.sin(pl) + 28, "uisb", 80, mix(ACCENT, RED, red))
    # the hand: from 14:00 into the peak (18:30) while he works, out of it (11:00) at the end
    hh = keys(t, [(HAND_IN[0], 14.0), (HAND_IN[1], 20.0)])
    if t >= HAND_OUT[0]:
        hh = lerp(20.0, 11.0 + 24, ease_in_out((t - HAND_OUT[0]) / (HAND_OUT[1] - HAND_OUT[0]))) % 24
    ang = hour_angle(hh)
    c.drawLine(0, 0, (CLK_R - 120) * math.cos(ang), (CLK_R - 120) * math.sin(ang), stroke(INK, 22))
    c.drawCircle(0, 0, 40, paint(INK))
    c.drawCircle(0, 0, 16, paint(ACCENT))
    c.restore()
    c.restore()
    # ✗ on the peak on "xato", ✓ when the hand is out
    ex = cx + (CLK_R + 30) * math.cos(pk)
    ey = cy + (CLK_R + 30) * math.sin(pk)
    if t < HAND_OUT[1]:
        badge(c, ex, ey, 80, t, XATO, RED, cross=True)
    else:
        badge(c, cx + (CLK_R + 30) * math.cos(hour_angle(11)), cy + (CLK_R + 30) * math.sin(hour_angle(11)), 80, t, HAND_OUT[1])

    # the task card on the right, then the limit card under it
    def task(cc):
        w, h = 1500, 380
        card(cc, w, h, fill=WHITE)
        icon(cc, "clipboard-list", 120, 120, 96, ACCENT, sw=2.0)
        text(cc, "Vazifa", 210, 150, "serif", 100, INK)
        p = clamp((t - TASK_IN - 0.3) / 6.0) if t < HAND_OUT[0] else lerp(clamp((HAND_OUT[0] - TASK_IN - 0.3) / 6.0), 1.0,
                                                                              ease_in_out((t - HAND_OUT[0]) / 0.9))
        cc.drawRRect(rrect(80, 240, w - 160, 56, 28), paint(CREAM_2))
        cc.drawRRect(rrect(80, 240, max(56, (w - 160) * p), 56, 28), paint(INK))
        if t >= HAND_OUT[1]:
            badge(cc, w - 110, 120, 60, t, HAND_OUT[1])
    shown(c, t, TASK_IN - 0.2, None, 2220, 420, 1500, 380, task, 0.6)
    tab = bite_table(CLK_LIM, 84, CLK_BITES, [62, 44, 26, 12])

    def lim(cc):
        draw_limit(cc, t, tab, CLK_BITES, CLK_BITES[-1] + 0.05)
        # the usual pace: where the limit would be on an ordinary hour
        ua = smooth((t - USUAL) / 0.3)
        if ua > 0:
            ux = 56 + (LIM_W - 112) * 0.72
            cc.drawLine(ux, 176, ux, 366, stroke(INK, 8, ua, PathEffect=skia.DashPathEffect.Make([18, 14], 0)))
            ctext(cc, "har doim", ux, 436, "uisb", 50, GREY, ua)
    c.save()
    c.translate(2220 + (1500 - LIM_W * 1.27) / 2, 940)
    c.scale(1.27, 1.27)
    shown(c, t, CLK_LIM - 0.2, None, 0, 0, LIM_W, LIM_H, lim, 0.5)
    c.restore()


# ---------------------------------------------------------------- B3b: the recap of all eight
RC_W, RC_H, RC_GX, RC_GY = 780, 470, 60, 60
RC_X0 = (W - (4 * RC_W + 3 * RC_GX)) / 2
RC_Y0 = 230


def s_recap(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))
    for i, lines in enumerate(TITLES):
        col, row = i % 4, i // 4
        x, y = RC_X0 + col * (RC_W + RC_GX), RC_Y0 + row * (RC_H + RC_GY)
        a, rise, s = enter(t, S_RECAP + 0.15 + i * 0.07, 0.6)
        done = clamp((t - RECAP_CHECK - i * 0.12) / 0.35)
        c.save()
        c.translate(x + RC_W / 2, y + RC_H / 2 + rise)
        c.scale(s * (1 + bump(t, RECAP_CHECK + i * 0.12, 0.04, 0.3)), s * (1 + bump(t, RECAP_CHECK + i * 0.12, 0.04, 0.3)))
        c.translate(-RC_W / 2, -RC_H / 2)
        if a < 0.999:
            c.saveLayerAlpha(None, int(255 * a))
        card(c, RC_W, RC_H, r=46, fill=mix(WHITE, (236, 246, 239), done))
        nav_tile(c, 50, 50, 0.72, i, 1.0 - done if i == 7 else 0.0, done)
        for j, ln in enumerate(lines):
            text(c, ln, 60, 290 + j * 96, "serif", 84, INK)
        if a < 0.999:
            c.restore()
        c.restore()
    # the limit stays green
    tab = [(RECAP_LIM, 92)]

    def lim(cc):
        draw_limit(cc, t, tab, tag=(RECAP_OK, "ok"))
    shown(c, t, RECAP_LIM - 0.15, None, (W - LIM_W * 1.2) / 2, 1430, LIM_W * 1.2, LIM_H * 1.2,
          lambda cc: (cc.scale(1.2, 1.2), lim(cc)), 0.6)


# ---------------------------------------------------------------- B3c: what comes next
def s_next(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))
    ta, tr, _ = enter(t, MURAKKAB - 0.1, 0.55)
    ctext(c, "Murakkabroq yoʻllar", W / 2, 380 + tr, "serif", 200, INK, ta)
    v = ease_in_out((t - VIDEO) / 0.6)
    # the video card the two go into
    vw, vh = 2000, 1125
    vx, vy = (W - vw) / 2, 620
    if v > 0:
        a = smooth(v * 2)
        c.save()
        c.translate(W / 2, vy + vh / 2)
        c.scale(lerp(0.9, 1.0, v), lerp(0.9, 1.0, v))
        c.translate(-W / 2, -(vy + vh / 2))
        soft_shadow(c, vx, vy, vw, vh, 60, a=0.25 * a, sigma=60)
        c.drawRRect(rrect(vx, vy, vw, vh, 60), paint(INK, a))
        c.drawRRect(rrect(vx, vy + vh - 14, vw, 14, 7), paint((60, 60, 58), a))
        pill(c, vx + 330, vy + 120, "Keyingi video", "uisb", 60, INK, WHITE, pad=46, a=a)
        c.drawCircle(W / 2, vy + vh / 2 + 40, 130, paint(ACCENT, a))
        pp = skia.Path()
        pp.moveTo(W / 2 - 40, vy + vh / 2 - 30)
        pp.lineTo(W / 2 - 40, vy + vh / 2 + 110)
        pp.lineTo(W / 2 + 70, vy + vh / 2 + 40)
        pp.close()
        c.drawPath(pp, paint(WHITE, a))
        c.restore()
    # CLAUDE.md on the left, the skills folder on the right; both fly into the video card
    p_md0, p_sk0 = (1150, 1250), (2690, 1250)
    p_md1, p_sk1 = (W / 2 - 520, vy + vh - 220), (W / 2 + 520, vy + vh - 220)
    ma, mr, ms = enter(t, CLAUDE_MD - 0.1, 0.6)
    if ma > 0:
        x, y = lerp(p_md0[0], p_md1[0], v), lerp(p_md0[1], p_md1[1], v) - math.sin(math.pi * v) * 200
        file_icon(c, x, y + mr, lerp(620, 300, v) * ms, "MD", ma, "CLAUDE.md")
    sa, sr, ss = enter(t, SKILLS - 0.1, 0.6)
    if sa > 0:
        x, y = lerp(p_sk0[0], p_sk1[0], v), lerp(p_sk0[1], p_sk1[1], v) - math.sin(math.pi * v) * 200
        fw = lerp(640, 320, v) * ss
        folder(c, x, y + sr, fw, sa, ACCENT, open_=smooth((t - SKILLS - 0.3) / 0.4) * (1 - v))
        for j in range(3):
            fk = enter(t, SKILLS + 0.35 + j * 0.1, 0.4)[0] * (1 - smooth(v * 3))
            if fk > 0:
                file_icon(c, x - fw * 0.28 + j * fw * 0.28, y + sr - fw * 0.5 - 40 * j, fw * 0.36, "MD", fk, "SKILL.md")
        ctext(c, "skills", x, y + sr + fw * 0.55 + 20, "uisb", 70, GREY, sa * (1 - smooth(v * 3)))
    ra = enter(t, VIDEO + 0.15, 0.4)[0]
    if ra > 0:
        ctext(c, "CLAUDE.md va skilllar", W / 2, vy + vh + 190, "serif", 120, INK, ra)


# ---------------------------------------------------------------- F2: the YouTube comment
CMT_W, CMT_H = 2600, 400
CMT_X, CMT_Y = (W - CMT_W) / 2, H - 92 - CMT_H


def draw_comment(c, t):
    if t < CMT_IN or t >= CMT_OUT + 0.45:
        return
    hidden = H + 30 - CMT_Y
    dy = hidden * (1 - ease_out_quart((t - CMT_IN) / 0.5)) + hidden * ease_in((t - CMT_OUT) / 0.4)
    c.save()
    c.translate(CMT_X, CMT_Y + dy)
    soft_shadow(c, 0, 0, CMT_W, CMT_H, 80, a=0.30, sigma=36, dy=18)
    c.drawRRect(rrect(0, 0, CMT_W, CMT_H, 80), paint(WHITE))
    av = image("avatar")
    c.drawImageRect(av, skia.Rect.MakeXYWH(70, 70, 150, 150), skia.SamplingOptions(skia.CubicResampler.Mitchell()), skia.Paint(AntiAlias=True))
    s = typed_at(COMMENT, t, *CMT_TYPE)
    if s:
        text(c, s, 280, 165, "rb", 76, (15, 15, 15))
        if t < CMT_POST and int(t * 2.4) % 2 == 0:
            c.drawRect(skia.Rect.MakeXYWH(280 + tw(s, "rb", 76) + 6, 100, 5, 84), paint((15, 15, 15)))
    else:
        text(c, "Add a comment…", 280, 165, "rb", 76, (96, 96, 96))
    focus = smooth((t - CMT_TYPE[0] + 0.3) / 0.25)
    c.drawRect(skia.Rect.MakeXYWH(280, 200, CMT_W - 360, lerp(2, 5, focus)), paint(mix((204, 204, 204), (15, 15, 15), focus)))
    # Cancel / Comment
    bw, bh = 330, 110
    bx, by = CMT_W - 80 - bw, CMT_H - 70 - bh
    on = smooth((t - CMT_TYPE[0]) / 0.2)
    press = 1 - 0.08 * bump(t, CMT_POST, 1, 0.2)
    c.save()
    c.translate(bx + bw / 2, by + bh / 2)
    c.scale(press, press)
    c.drawRRect(rrect(-bw / 2, -bh / 2, bw, bh, bh / 2), paint(mix((242, 242, 242), (6, 95, 212), on)))
    ctext(c, "Comment", 0, 26, "rbm", 60, mix((144, 144, 144), WHITE, on))
    c.restore()
    ctext(c, "Cancel", bx - 200, by + bh / 2 + 22, "rbm", 60, (15, 15, 15))
    # posted: a short ✓
    if t >= CMT_POST + 0.08:
        badge(c, bx - 420, by + bh / 2, 50, t, CMT_POST + 0.08)
    c.restore()
    # the cursor clicks Comment
    if CMT_TYPE[1] - 0.6 <= t < CMT_OUT + 0.3:
        tip = (CMT_X + bx + bw * 0.55, CMT_Y + dy + by + bh * 0.6)
        e = ease_out((t - CMT_TYPE[1] + 0.6) / 0.5)
        x, y = lerp(W + 60, tip[0], e), lerp(H + 80, tip[1], e)
        draw_cursor(c, x, y, 8.6, smooth((t - CMT_TYPE[1] + 0.6) / 0.08), 1 - 0.15 * bump(t, CMT_POST, 1, 0.16))


# ---------------------------------------------------------------- frame
STRETCHES = [(B1, [(B1[0], ch8), (S_DAY, s_day)]),
             (B2, [(B2[0], s_grid)]),
             (B3, [(B3[0], s_clock), (S_RECAP, s_recap), (S_NEXT, s_next)])]


def face_overlays(c, t):
    nav_face(c, t, NAV1_IN, F1_OUT)
    draw_post(c, t)
    draw_f1_limit(c, t)
    nav_face(c, t, 28.95, B3[0] - 0.3)
    nav_face(c, t, NAV2_IN, None, all_done_at=-1.0)
    draw_comment(c, t)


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
        sheet.paste(still(t).resize((tw_, th_), Image.LANCZOS), (i % cols * tw_, i // cols * th_))
    sheet.save(f"{SP}/prev/{name}.jpg", quality=90)


def full(out_path, f0=0, f_end=NFRAMES):
    """frames f0..f_end-1 (so the render can run in chunks joined with the concat demuxer)"""
    dec = subprocess.Popen(decode_cmd(("-ss", f"{f0 / FPS:.5f}") if f0 else (), ("-frames:v", str(f_end - f0))),
                           stdout=subprocess.PIPE, bufsize=W * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-threads", "4",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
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
