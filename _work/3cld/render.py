"""3cld (sources/Claude-Course/3cld.mp4, 21.15 s, 3840x2160 29.97 fps): Claude course, part 3: "many of these are paid;
which ones open depends on your plan; the plans come later; first, these one by one".

The clusag look on the clusag kit (../clusag_kit/kit.py, imported, never copied), as 1cld: Claude's cream page, ink, one orange;
Source Serif 4 + Inter; soft entrances; his video shrinking into a window to open the B-roll (~74 %), one small card on his face.
The source is one take with no jump cut, so the face comes back in the pause before "Claude" (15.61-15.77).

  B1  0.00-15.70   the claude.ai page: six feature tiles; three fade to ghosts ("koʻrinmasligi"), get a lock ("platniy") and a
                   "Pullik" tag ("pullik"); the Free · Pro · Max switch glides to Max and the locks open ("ochiladi");
                   push to "Claude rejalari": Free, Pro, Max, Ultra land one by one with their prices, rows draw in ("tushuntirib")
  v2 (2026-11-18, the user): Ultra as a 4th plan; no prices on any card ("no nither of them shold show price"): "$ ?" on all four
  F1  15.74-19.62  left of the head: "Rejalar" card: "Qancha pul?" + coins, "Sizga qaysi biri?", "Keyinroq" stamp
  F2  19.97-end    same place: "Imkoniyatlar" card, the six icons land one by one, tile 1 (Loyihalar) lights; held to the end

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
SRC = f"{ROOT}/sources/Claude-Course/3cld.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 634
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
TIN, TOUT = 0.78, 0.55          # his video shrinks into a window / opens back out of one (no jump cut here: the pause before "Claude")
B1 = (0.00, 15.70)

# "Lekin bularning sizga koʻpi koʻrinmasligi mumkin, aynan sizda, Claude sunʼiy intellektingizda."
HEAD_IN = 0.40                  # the heading, under the dissolving window
TILES_IN = 0.44                 # "bularning" (0.48)   the six tiles, 0.07 apart
GHOST = 1.94                    # "koʻrinmasligi"      three fade to ghosts, 0.1 apart
ACC_IN = 3.30                   # "sizda" (3.38)       the account chip
ACC_CL = 3.62                   # "Claude" (3.66)      its Claude tile pops, the "Free" tag lands
# "Sababi, bu yoʻldagi koʻp narsalar platniy, yaʼni pullik, va siz qaysi pullik rejada boʻlayotganingizga qarab,
#  oʻsha narsalar ochiladi."
LIT = 6.48                      # "koʻp narsalar" (6.52)   the ghosts' dashed outlines turn orange
LOCKS = 7.26                    # "platniy" (7.30)     a lock on each ghost, 0.12 apart
TAGS = 8.11                     # "pullik" (8.15)      "Pullik" + a coin under each lock, 0.08 apart
SW_IN = 9.15                    # "qaysi" (9.21)       the plan switch rises
SW_PAID = 9.55                  # "pullik" (9.59)      a coin by Pro and by Max
SW_PRO = 10.17                  # "boʻlayotganingizga" knob Free -> Pro
SW_MAX = 10.95                  # "qarab"              knob Pro -> Max
SW_ULTRA = 11.45                # "oʻsha" (11.49)      knob Max -> Ultra (v2)
KNOB = 0.45
OPEN = 11.97                    # "ochiladi" (12.01)   the locks open, 0.12 apart
# "Hozir men bittama-bitta rejalarni ham tushuntirib beraman,"
PLANS = 12.60                   # push (before "Hozir" 12.69)
PL_HEAD = 12.70
PL_CARDS = [12.95, 13.17, 13.39, 13.61]    # "bittama-bitta"   Free, Pro, Max, Ultra
PL_PRICE = 13.75                # "rejalarni"          "$ ?" slots, 0.1 apart (no prices: the user's call)
PL_ROWS = 13.95                 # (after the prices) the rows draw in
PL_TICK = 14.93                 # "tushuntirib" (14.97) their ✓ turn green in a wave
# "Claude sunʼiy intellektiga qancha pul toʻlashingiz kerak, qaysi biri sizga toʻgʻri kelishini."
F1_IN = 15.74                   # "Claude" (15.77)
F1_Q1 = [("Qancha", 16.59), ("pul?", 16.87)]     # "qancha pul"
F1_COINS = [16.89, 17.03]       # "pul", "toʻlashingiz"
F1_Q2 = 17.75                   # "qaysi biri sizga" (17.79)
# "Lekin ungacha keling, bularni bittama-bitta koʻrib chiqamiz."
F1_LATER = 19.33                # "ungacha" (19.37)   "Keyinroq"
F1_OUT = 19.62                  # "keling" (19.65)    the card leaves
F2_IN = 19.97                   # "bularni" (20.01)
F2_TILES = 20.05                # "bittama-bitta"     one by one, 0.085 apart
F2_LIT = 20.61                  # "koʻrib chiqamiz"   tile 1 lights, "1 · Loyihalar"

MOVES = [(B1[0], B1[0] + TIN, 8), (B1[1] - TOUT, B1[1], 8), (PLANS, PLANS + 0.6, 8),
         (SW_PRO, SW_PRO + KNOB, 6), (SW_MAX, SW_MAX + KNOB, 6), (SW_ULTRA, SW_ULTRA + KNOB, 6)]
ACTIVE_FROM = 0.0

# ---------------------------------------------------------------- the features ("bularning"): my default set, the user may correct
FEATS = [("Loyihalar", "folder", False), ("Research", "search", True), ("Inkognito chat", "ghost", False),
         ("Opus modeli", "sparkles", True), ("Veb-qidiruv", "globe", False), ("Claude Code", "square-terminal", True)]
LOCKED = [i for i, f in enumerate(FEATS) if f[2]]
TILE_W, TILE_H, GAP_X, GAP_Y = 980, 520, 110, 100
GRID_X0 = CX - (3 * TILE_W + 2 * GAP_X) / 2
GRID_Y0 = 580
TILE_C = [(GRID_X0 + TILE_W / 2 + (i % 3) * (TILE_W + GAP_X), GRID_Y0 + TILE_H / 2 + (i // 3) * (TILE_H + GAP_Y)) for i in range(6)]
GRID_R = GRID_X0 + 3 * TILE_W + 2 * GAP_X
PLANS_N = ["Free", "Pro", "Max", "Ultra"]       # v2: Ultra added by the user
PRICES = ["$0", "$20", "$100", "$200"]          # not shown: the user wants no price on any card
SHOW_PRICES = False                             # True would print PRICES; False = "$ ?" on all four (v2 as delivered)
SW_CY, SEG_W, SW_H = 1915, 420, 170

SFX = [  # (time, kind, peak dB, pan); ~1.1 per second
    (B1[0] + 0.05, "swish", -30, 0.0), (TILES_IN + 0.04, "pop", -31, 0.0), (ACC_IN, "pop", -31, 0.5)] + [
    (LOCKS + j * 0.12, "tick", -31, (TILE_C[i][0] - W / 2) / W * 1.2) for j, i in enumerate(LOCKED)] + [
    (TAGS + 0.05, "pop", -31, 0.0), (SW_IN, "pop", -31, 0.0), (SW_PRO, "click", -27, 0.0), (SW_MAX, "click", -27, 0.2), (SW_ULTRA, "click", -27, 0.4),
    (OPEN + 0.5, "ding", -29, 0.0), (PLANS, "swish", -31, 0.0)] + [
    (t0, "pop", -31, -0.6 + j * 0.4) for j, t0 in enumerate(PL_CARDS)] + [
    (B1[1] - TOUT, "swish", -31, 0.0), (F1_IN, "swish", -32, -0.5), (F1_COINS[0] + 0.25, "tick", -31, -0.4),
    (F1_Q2, "pop", -31, -0.5), (F1_LATER, "pop", -30, -0.4),
    (F2_IN, "swish", -32, -0.5), (F2_TILES + 0.2, "tick", -34, -0.5), (F2_LIT, "ding", -30, -0.5)]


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


def dashed_rrect(c, x, y, w, h, r, rgb=MUTED, sw=6, a=1.0, on=30, off=22):
    p = stroke(rgb, sw, a)
    p.setPathEffect(skia.DashPathEffect.Make([on, off], 0))
    c.drawRRect(rrect(x, y, w, h, r), p)


def done_disc(c, cx, cy, r, k, a=1.0):
    """a green disc with a ✓ that draws on as k goes 0 -> 1"""
    if k <= 0:
        return
    s = lerp(1.25, 1.0, ease_out_quart(k))
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.drawCircle(0, 0, r, paint(GREEN, smooth(k * 2) * a))
    tick(c, 0, 0, r, WHITE, clamp(k * 1.5 - 0.3))
    c.restore()


def settle(t, t0, dur=0.3):
    """badge-like arrival: (alpha, scale 1.3 -> 1)"""
    k = clamp((t - t0) / dur)
    return smooth(k * 2), lerp(1.3, 1.0, ease_out_quart(k))


def coin_tag(c, xr, cy, a=1.0, coin_k=1.0):
    """the orange "Pullik" tag with a coin, right-aligned at xr; the coin drops in as coin_k goes 0 -> 1"""
    size = 60
    w = tw("Pullik", "uisb", size) + 190
    h = 112
    x = xr - w
    c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), paint(PEACH, a))
    text(c, "Pullik", x + 130, cy + size * 0.36, "uisb", size, ACCENT, a)
    if coin_k > 0:
        coin_disc(c, x + 66, cy - 8 - (1 - ease_out_quart(coin_k)) * 120, 30, a * smooth(coin_k * 2.5))


def plan_of(t):
    """the switch: 0 Free, 1 Pro, 2 Max, 3 Ultra (fractional while gliding)"""
    return ease_in_out((t - SW_PRO) / KNOB) + ease_in_out((t - SW_MAX) / KNOB) + ease_in_out((t - SW_ULTRA) / KNOB)


PLAN_LOOK = [(CREAM_2, GREY), (PEACH, ACCENT), (ACCENT, WHITE), (INK, WHITE)]     # tag colours per plan (bg, fg)


# ---------------------------------------------------------------- B1a: the features, the locks, the plan switch
def feat_tile(c, t, i):
    """tile i centred on (0, 0)"""
    label, ic, locked = FEATS[i]
    w, h, r = TILE_W, TILE_H, 56
    x, y = -w / 2, -h / 2
    j = LOCKED.index(i) if locked else 0
    g = smooth((t - GHOST - j * 0.1) / 0.45) if locked else 0.0
    o = clamp((t - OPEN - j * 0.12) / 0.5) if locked else 0.0
    vis = g * (1 - smooth(o * 1.6))                  # how much of a ghost it is
    lit = smooth((t - LIT) / 0.3) * (1 - smooth(o * 2)) if locked else 0.0
    sc = 1 + bump(t, LIT + j * 0.06, 0.03, 0.3) if locked else 1.0
    c.save()
    c.scale(sc, sc)
    soft_shadow(c, x, y, w, h, r, a=0.16 * (1 - vis), sigma=40, dy=16)
    c.drawRRect(rrect(x, y, w, h, r), paint(mix(WHITE, PAGE, vis)))
    c.drawRRect(rrect(x, y, w, h, r), stroke(HAIR, 3, 1 - vis))
    if vis > 0.01:
        dashed_rrect(c, x, y, w, h, r, mix(MUTED, ACCENT, lit), 6, vis)
    ca = lerp(1.0, 0.25, vis)
    c.drawCircle(x + 190, 0, 112, paint(CREAM_2, ca))
    icon(c, ic, x + 190, 0, 130, INK, ca, sw=1.8)
    size = 80
    while tw(label, "uisb", size) > w - 340 - 70 and size > 40:
        size *= 0.95
    text(c, label, x + 340, size * 0.36, "uisb", size, INK, ca)
    if locked:
        # the lock on "platniy"; on "ochiladi" it turns open and gives way to a green ✓
        la, ls = settle(t, LOCKS + j * 0.12)
        if la > 0:
            fade = 1 - smooth((o - 0.35) / 0.4)
            if fade > 0.002:
                lx, ly = x + w - 120, y + 120
                c.save()
                c.translate(lx, ly - 18 * smooth(o / 0.35))
                c.scale(ls, ls)
                c.drawCircle(0, 8, 78, paint((0, 0, 0), 0.12 * la * fade, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)))
                c.drawCircle(0, 0, 78, paint(WHITE, la * fade))
                c.drawCircle(0, 0, 78, stroke(mix(HAIR, ACCENT, lit), 4, la * fade))
                sw_ = smooth(o / 0.3)
                icon(c, "lock", 0, 0, 92, INK, la * fade * (1 - sw_), sw=2.0)
                icon(c, "lock-open", 0, 0, 92, GREEN, la * fade * sw_, sw=2.0)
                c.restore()
            done_disc(c, x + w - 120, y + 120, 66, clamp((o - 0.3) / 0.35))
        ta = smooth((t - TAGS - j * 0.08) / 0.3)
        if ta > 0:
            coin_tag(c, x + w - 56, y + h - 96, ta, clamp((t - TAGS - j * 0.08) / 0.4))
    c.restore()


def account_chip(c, t):
    """top right: Claude tile, "Sizning Claude'ingiz", the plan tag that follows the switch"""
    a, rise, s = enter(t, ACC_IN, 0.6)
    if a <= 0.002:
        return
    p = plan_of(t)
    names = PLANS_N
    size = 66
    h = 150
    tag_w = max(tw(n, "uisb", 58) for n in names) + 90
    w = 70 + 92 + 40 + tw("Sizning Claude'ingiz", "uisb", size) + 40 + tag_w + 28
    x, cy = GRID_R - w, 350 + rise
    c.save()
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    soft_shadow(c, x, cy - h / 2, w, h, h / 2, a=0.12, sigma=30, dy=12)
    c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), paint(WHITE))
    c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), stroke(HAIR, 3))
    cs = 1 + bump(t, ACC_CL, 0.18, 0.3)
    draw_sprite(c, "claude", x + 70 + 46, cy, 92 * cs, shadow=False)
    text(c, "Sizning Claude'ingiz", x + 70 + 92 + 40, cy + size * 0.36, "uisb", size, INK)
    ta, tr, _ = enter(t, ACC_CL + 0.08, 0.45)
    if ta > 0:
        tx = x + w - 28 - tag_w
        n0 = min(int(p), len(names) - 2)    # between plan n0 and n0 + 1
        bg = mix(PLAN_LOOK[n0][0], PLAN_LOOK[n0 + 1][0], p - n0)
        c.drawRRect(rrect(tx, cy - 50 + tr * 0.4, tag_w, 100, 50), paint(bg, ta))
        for n in range(len(names)):
            na = ta * clamp(1 - abs(p - n) * 2)
            if na > 0.01:
                ctext(c, names[n], tx + tag_w / 2, cy + 21 + tr * 0.4, "uisb", 58, PLAN_LOOK[n][1], na)
    if a < 0.999:
        c.restore()
    c.restore()


def plan_switch(c, t):
    """low centre: "Reja" + the Free · Pro · Max segmented switch; coins by the paid two; the ink knob glides to Max"""
    a, rise, _ = enter(t, SW_IN, 0.6)
    if a <= 0.002:
        return
    w = len(PLANS_N) * SEG_W + 24
    x, y = CX - w / 2 + 120, SW_CY - SW_H / 2 + rise
    c.save()
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    rtext(c, "Reja", x - 50, SW_CY + 25 + rise, "uisb", 70, GREY)
    soft_shadow(c, x, y, w, SW_H, SW_H / 2, a=0.12, sigma=30, dy=12)
    c.drawRRect(rrect(x, y, w, SW_H, SW_H / 2), paint(WHITE))
    c.drawRRect(rrect(x, y, w, SW_H, SW_H / 2), stroke(HAIR, 3))
    p = plan_of(t)
    kx = x + 12 + p * SEG_W
    c.drawRRect(rrect(kx, y + 12, SEG_W, SW_H - 24, (SW_H - 24) / 2), paint(INK))
    ca = smooth((t - SW_PAID) / 0.3)
    for n, name in enumerate(PLANS_N):
        sel = clamp(1 - abs(p - n))
        cxn = x + 12 + n * SEG_W + SEG_W / 2
        lw = tw(name, "uisb", 76)
        off = 40 if n else 0                 # the paid two make room for their coin
        ctext(c, name, cxn - off * ca, SW_CY + 27 + rise, "uisb", 76, mix(GREY, WHITE, sel))
        if n and ca > 0:
            k = clamp((t - SW_PAID - (n - 1) * 0.08) / 0.4)
            coin_disc(c, cxn - off * ca + lw / 2 + 60, SW_CY - 6 + rise - (1 - ease_out_quart(k)) * 90, 28, smooth(k * 2.5))
    if a < 0.999:
        c.restore()
    c.restore()


def s_feats(c, t):
    draw_page_base(c)
    put(c, t, HEAD_IN, GRID_X0, 400, lambda cc: text(cc, "Imkoniyatlar", 0, 0, "serif", 150, INK), 0.6)
    for i in range(6):
        put(c, t, TILES_IN + i * 0.07, *TILE_C[i], lambda cc, i=i: feat_tile(cc, t, i), 0.6)
    account_chip(c, t)
    plan_switch(c, t)


# ---------------------------------------------------------------- B1b: the plans, one by one (no prices: he gives none)
PL_W, PL_H, PL_GAP, PL_Y = 780, 1300, 90, 540
PL_X = [CX - (4 * PL_W + 3 * PL_GAP) / 2 + i * (PL_W + PL_GAP) for i in range(4)]
ROW_W = [0.74, 0.58, 0.66]


def plan_card(c, t, n):
    """plan n's card, its top-left at (0, 0)"""
    card(c, PL_W, PL_H, r=60, fill=WHITE)
    text(c, PLANS_N[n], 80, 230, "serif", 170, INK)
    if n:                                   # one coin = "paid" (as on the switch and the Pullik tags); the same on every paid plan, no ranking
        coin_disc(c, PL_W - 110, 160, 40)
    pa, pr, _ = enter(t, PL_PRICE + n * 0.1, 0.5)
    if pa > 0:
        c.save()
        c.translate(0, pr * 0.5)
        c.drawRRect(rrect(80, 330, PL_W - 160, 230, 46), paint(CREAM, pa))
        known = SHOW_PRICES
        if known:
            c.drawRRect(rrect(80, 330, PL_W - 160, 230, 46), stroke(HAIR, 3, pa))
            pr_s, per = PRICES[n], (" / oy" if n else "")
            pw = tw(pr_s, "serif", 140) + tw(per, "uisb", 58)
            x0 = PL_W / 2 - pw / 2
            text(c, pr_s, x0, 495, "serif", 140, INK, pa)
            if per:
                text(c, per, x0 + tw(pr_s, "serif", 140), 495, "uisb", 58, GREY, pa)
        else:
            dashed_rrect(c, 80, 330, PL_W - 160, 230, 46, MUTED, 6, pa)
            ctext(c, "$ ?", PL_W / 2, 490, "serif", 140, MUTED, pa)
        c.restore()
    for k in range(3):
        rk = ease_out_quart((t - PL_ROWS - n * 0.1 - k * 0.07) / 0.45)
        if rk <= 0:
            continue
        y = 680 + k * 150
        gk = smooth((t - PL_TICK - n * 0.08 - k * 0.04) / 0.3)
        c.drawCircle(130, y, 34, paint(mix(CREAM_2, GREEN, gk), smooth(rk * 2)))
        tick(c, 130, y, 34, mix(MUTED, WHITE, gk), rk)
        bw = (PL_W - 300) * ROW_W[(k + n) % 3]
        c.drawRRect(rrect(200, y - 22, bw * rk, 44, 22), paint(SKEL))
    ba = smooth((t - PL_ROWS - n * 0.1 - 0.25) / 0.4)
    if ba > 0:
        c.drawRRect(rrect(80, PL_H - 200, PL_W - 160, 130, 65), paint(INK if n else CREAM_2, ba))


def s_plans(c, t):
    draw_page_base(c)
    put(c, t, PL_HEAD, CX, 390, lambda cc: ctext(cc, "Claude rejalari", 0, 0, "serif", 160, INK), 0.6)
    for n in range(len(PLANS_N)):
        put(c, t, PL_CARDS[n], PL_X[n] + PL_W / 2, PL_Y + PL_H / 2,
            lambda cc, n=n: (cc.translate(-PL_W / 2, -PL_H / 2), plan_card(cc, t, n)), 0.6)


# ---------------------------------------------------------------- F1: how much, which one (left of the head)
F1_X, F1_Y, F1_W, F1_H = 160, 400, 1200, 640


def f1_card(c, t):
    if not (F1_IN <= t < F1_OUT + 0.5):
        return

    def fn(cc):
        card(cc, F1_W, F1_H)
        draw_sprite(cc, "claude", 125, 130, 120, shadow=False)
        text(cc, "Rejalar", 215, 152, "uisb", 62, GREY)
        x = 70
        for wd, t0 in F1_Q1:
            a, r, _ = enter(t, t0 - 0.04, 0.4)
            text(cc, wd, x, 360 + r * 0.6, "serif", 150, INK, a)
            x += tw(wd + " ", "serif", 150)
        n = sum(ease_in(clamp((t - t0) / 0.3)) for t0 in F1_COINS)
        if n > 0:
            coin_stack(cc, F1_W - 180, 370, n, 72, drop=300)
        a3, r3, _ = enter(t, F1_Q2 - 0.04, 0.5)
        if a3 > 0:
            cc.drawLine(70, 450, F1_W - 70, 450, stroke(HAIR, 3, a3))
            text(cc, "Sizga qaysi biri?", 70, 580 + r3 * 0.6, "serif", 112, INK, a3)
        la, ls = settle(t, F1_LATER)
        if la > 0:
            cc.save()
            cc.translate(F1_W - 70 - (tw("Keyinroq", "uisb", 64) + 64 * 2.65) / 2, 130)
            cc.rotate(lerp(-8, -3, ease_out_quart(clamp((t - F1_LATER) / 0.3))))
            cc.scale(ls, ls)
            chip(cc, 0, 0, "Keyinroq", 64, GREY, CREAM_2, "timer", a=la, border=None)
            cc.restore()
    shown(c, t, F1_IN, F1_OUT, F1_X, F1_Y, F1_W, F1_H, fn)


# ---------------------------------------------------------------- F2: these, one by one; Projects first (held to the end)
F2_X, F2_Y, F2_W, F2_H = 160, 400, 1200, 520
MT_S, MT_G = 150, 30


def f2_card(c, t):
    if t < F2_IN:
        return

    def fn(cc):
        card(cc, F2_W, F2_H)
        draw_sprite(cc, "claude", 125, 120, 110, shadow=False)
        text(cc, "Imkoniyatlar", 215, 142, "uisb", 62, GREY)
        x0 = (F2_W - (6 * MT_S + 5 * MT_G)) / 2
        lit = smooth((t - F2_LIT) / 0.35)
        for i, (label, ic, locked) in enumerate(FEATS):
            a, rise, s = enter(t, F2_TILES + i * 0.085, 0.45)
            if a <= 0:
                continue
            cur = lit if i == 0 else 0.0
            x, y = x0 + i * (MT_S + MT_G), 220 + rise * 0.6
            cc.save()
            cc.translate(x + MT_S / 2, y + MT_S / 2)
            g = s * (1 + 0.08 * cur)
            cc.scale(g, g)
            cc.translate(-MT_S / 2, -MT_S / 2)
            cc.saveLayerAlpha(None, int(255 * a))
            soft_shadow(cc, 0, 0, MT_S, MT_S, MT_S * 0.28, a=0.16, sigma=20, dy=8)
            cc.drawRRect(rrect(0, 0, MT_S, MT_S, MT_S * 0.28), paint(mix(WHITE, ACCENT, cur)))
            cc.drawRRect(rrect(0, 0, MT_S, MT_S, MT_S * 0.28), stroke(mix(HAIR, ACCENT, cur), 3))
            icon(cc, ic, MT_S / 2, MT_S / 2, 80, mix(INK, WHITE, cur), sw=2.0)
            cc.restore()
            cc.restore()
        if lit > 0:
            a, r, _ = enter(t, F2_LIT + 0.05, 0.5)
            text(cc, "1", x0, 450 + r * 0.6, "uisb", 70, ACCENT, a)
            text(cc, "· Loyihalar", x0 + tw("1 ", "uisb", 70), 450 + r * 0.6, "uisb", 70, INK, a)
    shown(c, t, F2_IN, None, F2_X, F2_Y, F2_W, F2_H, fn)


# ---------------------------------------------------------------- frame
STRETCHES = [(B1, [(B1[0], s_feats), (PLANS, s_plans)])]


def face_overlays(c, t):
    f1_card(c, t)
    f2_card(c, t)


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
            page(c)                     # under the push, so nothing of the last frame shows through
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
