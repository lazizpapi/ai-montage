"""8cld (sources/Claude-Course/8cld.mp4, 27.09 s, 3840x2160 29.97 fps): the Pro plan, its price and what it unlocks.

The clusag look on the clusag kit (../clusag_kit/kit.py, imported, never copied), built like 1cld:
Claude's cream page, ink, one orange; Source Serif 4 + Inter; soft entrances; his video shrinking into a window to open
each full-page B-roll (~83 %), one small object on his face between.

  B1  0.00-6.15    the Pro card: $20; the toggle to Yillik shows $17; back to Oylik, $20; three months "-$20" drop out
  F1  6.15-8.40    right of the head: "Bundan nima olasiz?" word by word, an orange "?"
  B2  7.62-24.10   claude.ai: the model menu -> Fable; a week strip, 1 then 3 uses, ✓ ->
                   push: the Pro container with three locked tiles (Claude Code, Connectors, Funksiyalar 90 -> 99 %);
                   "Pro planni olish" clicked, the locks spring open, ✓
  F2  24.10-end    left of the head: the Limit card (Pro ✓, Claude + "Limit", the meter fills on "beradi"), held for 9cld

No jump cuts in this source (scdet peaks 0.44 are hand moves), so the face returns are plain window-outs in his pauses.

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
kit.TF["mono"] = skia.Typeface.MakeFromFile("C:/Windows/Fonts/consola.ttf")   # the Claude Code terminal only
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/Claude-Course/8cld.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 812
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
TIN, TOUT = 0.78, 0.55          # his video shrinks into a window and dissolves / opens back out of one
B1 = (0.00, 6.15)               # from frame 0; the window-out ends in his pause before "Va" (6.16)
B2 = (7.62, 24.10)              # the window-out ends in the pause between his two "Pro planni" (24.10-24.40)

# "Bu 20 dollar turadi, hozir mana bu yerda 17 dollar koʻrsatib turibdi, lekin oylik turadi, siz 20 dollar sizdan yechib oladi."
P_IN = 0.24                     # "20 dollar"          $20 lands
CUR1_IN = 1.30                  # "hozir mana"          the cursor comes in
T_YIL = 1.94                    # "17"                  toggle -> Yillik, the price rolls 20 -> 17
U_LINE = 2.56                   # "koʻrsatib turibdi"   an orange underline under $17
T_OY = 3.62                     # "oylik"               toggle -> Oylik, the price rolls back to 20
P2 = 4.28                       # "20 dollar"           the price bumps
MONTHS = [4.90, 5.04, 5.18]     # "sizdan yechib oladi" three months "-$20" drop out of the card
# "Va bundan siz nima olasiz, shu mumkin."
F1_IN = 6.20
F1_WORDS = [("Bundan", 6.30), ("nima", 6.84), ("olasiz?", 7.08)]
F1_Q = 7.12                     # "olasiz"              the "?" disc
# "Bu yerda siz Fable modelini haftalik, yuzichini, bir martalik, uch martalik ishlatib koʻrsangiz boʻladi,"
PRO_CHIP = 7.95                 # "Bu yerda"            a "Pro" chip on top of the page
FAB = 8.62                      # "Fable"               the model menu opens, the Fable row lights
FAB_SEL = 8.98                  # "modelini"            ✓ on Fable, the chip reads Fable
MENU_OUT = 9.30
HAFTA = 9.58                    # "haftalik"            the week strip lands
DAYS = [(0, 10.69), (2, 11.29), (4, 11.41)]   # "bir martalik", "uch martalik" (doubtful words: once / three times a week)
WK_OK = 11.80                   # "ishlatib koʻrsangiz" ✓
# "va uning ichida har qanaqa, boya aytib oʻtganimdek, Claude Code, Connector, va Claude'ning 90 foizi, 99 foizi tarzi
#  funksiyalarini, mana shu Pro planni olish orqali ochsangiz boʻladi."
PUSH = 13.10                    # (the pause before "va")
BOX_IN = 13.62                  # "uning ichida"        the Pro container opens
SLOTS = [13.96, 14.08, 14.20]   # "har qanaqa"           three dashed slots wait in the container
TILES = [15.28, 15.86, 16.88]   # "Claude Code", "Connector", "Claude'ning"
TYPE = (15.45, 15.80)           # `claude` types in the terminal
SWITCH = [16.02, 16.14, 16.26]  # the connectors' switches flick on
P90 = 17.42                     # "90"                  the gauge rolls to 90 %
P99 = 18.26                     # "99"                  on to 99 %
CUR2_IN = 20.55                 # "mana shu"            the cursor comes in
PRO_LIT = 21.17                 # "Pro planni"          the header's "Pro" lights
CLICK = 21.79                   # "olish"               the button is clicked
UNLOCK = [22.39, 22.51, 22.63]  # "ochsangiz"           the locks spring open
DONE = [22.70, 22.82, 22.94]    # "boʻladi"             ✓
# "Pro planni, Pro planni ochganingizdan soʻng, sizga Claude limit beradi."
F2_IN = 24.38                   # "Pro planni"          the card with a green "Pro ✓"
F2_SONG = 25.42                 # "soʻng"               "ochilgach"
F2_GROW = 25.90
F2_CL = 26.17                   # "Claude"
F2_LIM = 26.50                  # "limit"
F2_FILL = (26.64, 27.02)        # "beradi"              the meter fills to full (the last frame is 27.06)

MOVES = [(B1[0], B1[0] + TIN, 8), (B1[1] - TOUT, B1[1], 8), (B2[0], B2[0] + TIN, 8), (B2[1] - TOUT, B2[1], 8),
         (PUSH, PUSH + 0.6, 8), (T_YIL, T_YIL + 0.35, 4), (T_OY, T_OY + 0.35, 4),
         (CUR1_IN, T_YIL - 0.05, 4), (3.28, T_OY - 0.05, 4), (CUR2_IN, CLICK - 0.2, 4)]
ACTIVE_FROM = 0.0

SFX = [  # (time, kind, peak dB, pan)
    (B1[0] + 0.05, "swish", -30, 0.0), (P_IN + 0.04, "pop", -30, -0.2), (T_YIL, "click", -27, 0.3), (U_LINE, "tick", -33, -0.2),
    (T_OY, "click", -27, 0.2)] + [
    (t0 + 0.08, "tick", -32, -0.4 + i * 0.4) for i, t0 in enumerate(MONTHS)] + [
    (B1[1] - TOUT, "swish", -31, 0.0),
    (F1_IN, "swish", -32, 0.5), (F1_Q, "pop", -29, 0.5),
    (B2[0] + 0.05, "swish", -30, 0.0), (FAB, "tick", -32, 0.3), (FAB_SEL, "pop", -31, 0.3), (HAFTA, "pop", -31, 0.0)] + [
    (t0, "tick", -31, -0.5 + d * 0.17) for d, t0 in DAYS[:2]] + [
    (WK_OK, "ding", -29, 0.3),
    (PUSH, "swish", -31, 0.0), (BOX_IN, "pop", -31, 0.0)] + [
    (t0 + 0.04, "pop", -30, (-0.5, 0.0, 0.5)[i]) for i, t0 in enumerate(TILES)] + [
    (SWITCH[0], "tick", -34, 0.0), (SWITCH[2], "tick", -34, 0.0), (P99, "tick", -32, 0.5),
    (CLICK, "click", -26, 0.4), (UNLOCK[0], "thump", -29, 0.0), (DONE[0] + 0.1, "ding", -29, 0.0),
    (B2[1] - TOUT, "swish", -31, 0.0),
    (F2_IN, "swish", -32, -0.5), (F2_CL, "pop", -30, -0.5), (F2_FILL[0] + 0.05, "tick", -33, -0.5)]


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


def mid(t, t0, t1, p0, p1):
    """a point gliding p0 -> p1 between t0 and t1 (ease in-out)"""
    k = ease_in_out((t - t0) / (t1 - t0))
    return lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k)


def toggle(c, x, y, h, on, a=1.0):
    """a switch (clusag3's), x/y = its left/top; on in 0..1"""
    w = h * 1.75
    c.drawRRect(rrect(x, y, w, h, h / 2), paint(mix(BAR_GREY, ACCENT, on), a))
    c.drawCircle(x + lerp(h / 2, w - h / 2, smooth(on)), y + h / 2, h * 0.4, paint(WHITE, a))


def padlock(c, cx, cy, r, open_k=0.0, rgb=INK, a=1.0):
    """a padlock centred on (cx, cy), r = its half height; open_k lifts the shackle and swings it open"""
    if a <= 0.002:
        return
    bw, bh = r * 1.2, r * 0.95
    by = cy - bh * 0.15
    c.drawRRect(rrect(cx - bw / 2, by, bw, bh, r * 0.18), paint(rgb, a))
    c.drawCircle(cx, by + bh * 0.45, r * 0.12, paint(WHITE, a))
    e = ease_out_quart(open_k)
    sw = r * 0.2
    lx, rx = cx - bw * 0.3, cx + bw * 0.3
    top = by - r * 0.85
    c.save()
    c.translate(0, -r * 0.28 * e)
    c.rotate(-32 * e, rx, by)        # the left leg swings out about the right one
    p = skia.Path()
    p.moveTo(lx, by + sw * 0.3)
    p.lineTo(lx, top + (rx - lx) / 2)
    p.arcTo(skia.Rect.MakeLTRB(lx, top, rx, top + (rx - lx)), 180, 180, False)
    p.lineTo(rx, by + sw * 0.3)
    c.drawPath(p, stroke(rgb, sw, a))
    c.restore()


def lock_badge(c, cx, cy, r, open_k, done_k, a=1.0):
    """a white disc with a padlock; when it opens it turns into the green ✓"""
    if a <= 0.002:
        return
    c.save()
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    soft_shadow(c, cx - r, cy - r, 2 * r, 2 * r, r, a=0.16, sigma=r * 0.3, dy=r * 0.12)
    c.drawCircle(cx, cy, r, paint(WHITE))
    c.drawCircle(cx, cy, r, stroke(HAIR, 3))
    la = 1 - smooth(done_k * 1.6)
    padlock(c, cx, cy + r * 0.08, r * 0.58, open_k, mix(GREY, INK, 0.5), la)
    done_disc(c, cx, cy, r, done_k)
    if a < 0.999:
        c.restore()
    c.restore()


def my_composer(c, x, y, w, h, t, model, lit=0.0, a=1.0):
    """the kit's composer with its model chip named `model` (the kit's says "Opus 5.5") and a chevron"""
    soft_shadow(c, x, y, w, h, 48, a=0.10 * a, sigma=40, dy=18)
    c.drawRRect(rrect(x, y, w, h, 48), paint(WHITE, a))
    c.drawRRect(rrect(x, y, w, h, 48), stroke(HAIR, 3, a))
    text(c, "Claudeʼga yozing", x + 70, y + 120, "ui", 88, (172, 168, 160), a)
    by = y + h - 76
    cw = tw(model, "uisb", 54) + 140
    cx0 = x + w - cw - 190
    c.drawRRect(rrect(cx0, by - 46, cw, 92, 30), paint(mix(CREAM_2, PEACH, lit), a))
    if lit > 0:
        c.drawRRect(rrect(cx0, by - 46, cw, 92, 30), stroke(ACCENT, 4, a * lit))
    text(c, model, cx0 + 40, by + 19, "uisb", 54, INK, a)
    icon(c, "chevron-down", cx0 + cw - 50, by, 44, GREY, a, sw=2.4)
    send_button(c, x + w - 96, by, 1.0, a)
    return cx0, by, cw


# ---------------------------------------------------------------- B1: the Pro card, $20 / $17 / $20, the months
PC_W, PC_H = 1560, 1120          # card coords; drawn PCS x about its top centre
PCS = 1.3
PC_X, PC_Y = (W - PC_W * PCS) / 2, 190
TG_W, TG_H = 700, 132
TG_X, TG_Y = PC_W - 90 - TG_W, 92          # the toggle, in card coords
MO_W, MO_H, MO_GAP, MO_Y = 660, 200, 80, 1780


def yil(t):
    """0 = Oylik, 1 = Yillik"""
    return ease_in_out((t - T_YIL) / 0.32) * (1 - ease_in_out((t - T_OY) / 0.32))


def tog_pt(seg):
    """screen point on the toggle's segment (0 Oylik, 1 Yillik), for the cursor's tip"""
    return PC_X + (TG_X + TG_W * (0.25 + 0.5 * seg)) * PCS + 95, PC_Y + (TG_Y + TG_H / 2) * PCS + 30


def s_price(c, t):
    page(c)
    c.save()
    c.translate(PC_X, PC_Y)
    c.scale(PCS, PCS)
    card(c, PC_W, PC_H, r=60)
    draw_sprite(c, "claude", 140, 158, 150, shadow=False)
    text(c, "Pro", 245, 226, "serif", 200, INK)
    # the Oylik · Yillik toggle
    k = yil(t)
    c.drawRRect(rrect(TG_X, TG_Y, TG_W, TG_H, TG_H / 2), paint(CREAM_2))
    kx = TG_X + 10 + (TG_W / 2 - 10) * k
    soft_shadow(c, kx, TG_Y + 10, TG_W / 2 - 10, TG_H - 20, (TG_H - 20) / 2, a=0.12, sigma=14, dy=5)
    c.drawRRect(rrect(kx, TG_Y + 10, TG_W / 2 - 10, TG_H - 20, (TG_H - 20) / 2), paint(WHITE))
    ctext(c, "Oylik", TG_X + TG_W * 0.25, TG_Y + TG_H / 2 + 24, "uisb", 66, mix(INK, GREY, k))
    ctext(c, "Yillik", TG_X + TG_W * 0.75, TG_Y + TG_H / 2 + 24, "uisb", 66, mix(GREY, INK, k))
    c.drawLine(0, 330, PC_W, 330, stroke(HAIR, 3))
    # the price: $20, rolls to 17 on Yillik and back to 20 on Oylik
    a, rise, _ = enter(t, P_IN, 0.6)
    if a > 0:
        v = 20 - 3 * ease_out_quart((t - T_YIL) / 0.45) + 3 * ease_out_quart((t - T_OY) / 0.45)
        s = f"${int(round(v))}"
        bump_s = 1 + bump(t, P2, 0.05, 0.32)
        c.save()
        c.translate(120, 860 + rise)
        c.scale(bump_s, bump_s)
        text(c, s, 0, 0, "serif", 500, INK, a)
        pw = tw("$20", "serif", 500)
        text(c, "/ oy", pw + 50, 0, "uisb", 96, GREY, a)
        # the underline on "koʻrsatib turibdi", gone again on "oylik"
        u = clamp((t - U_LINE) / 0.3) * (1 - smooth((t - T_OY) / 0.25))
        if u > 0:
            uw = tw(s, "serif", 500)
            pth = skia.Path()
            pth.moveTo(6, 60)
            pth.lineTo(uw - 6, 60)
            draw_on(c, pth, stroke(ACCENT, 16, a), u)
        c.restore()
        # the grey line under it: "har oy" on Oylik, "yillik toʻlovda" on Yillik
        text(c, "har oy", 125, 1040 + rise, "uisb", 74, GREY, a * (1 - k))
        text(c, "yillik toʻlovda", 125, 1040 + rise, "uisb", 74, GREY, a * k)
    c.restore()
    # three months drop out of the card, "-$20" each
    x0 = W / 2 - (3 * MO_W + 2 * MO_GAP) / 2
    for i, t0 in enumerate(MONTHS):
        ma, _, _ = enter(t, t0, 0.5)
        if ma <= 0:
            continue
        dy = -(1 - ease_out_quart((t - t0) / 0.5)) * 160
        x, y = x0 + i * (MO_W + MO_GAP), MO_Y + dy
        c.save()
        c.saveLayerAlpha(None, int(255 * ma))
        soft_shadow(c, x, y, MO_W, MO_H, MO_H / 2, a=0.13, sigma=30, dy=12)
        c.drawRRect(rrect(x, y, MO_W, MO_H, MO_H / 2), paint(WHITE))
        c.drawRRect(rrect(x, y, MO_W, MO_H, MO_H / 2), stroke(HAIR, 3))
        icon(c, "calendar", x + 105, y + MO_H / 2, 82, GREY, sw=2.0)
        text(c, f"{i + 1}-oy", x + 180, y + MO_H / 2 + 27, "uisb", 76, GREY)
        rtext(c, "−$20", x + MO_W - 75, y + MO_H / 2 + 31, "uisb", 88, INK)
        c.restore()
        c.restore()
    # the cursor: onto Yillik on "17", over the price, back onto Oylik on "oylik"
    if t >= CUR1_IN:
        start = (3400, 2300)
        p_y, p_o = tog_pt(1), tog_pt(0)
        rest = (PC_X + 1250 * PCS, PC_Y + 760 * PCS)
        if t < T_YIL + 0.3:
            x, y = mid(t, CUR1_IN, T_YIL - 0.05, start, p_y)
        elif t < 3.28:
            x, y = mid(t, T_YIL + 0.3, 2.75, p_y, rest)
        elif t < T_OY + 0.3:
            x, y = mid(t, 3.28, T_OY - 0.05, rest, p_o)
        else:
            x, y = mid(t, T_OY + 0.3, 4.6, p_o, rest)
        press = 1 - 0.14 * bump(t, T_YIL - 0.04, 1, 0.18) - 0.14 * bump(t, T_OY - 0.04, 1, 0.18)
        draw_cursor(c, x, y, 8.6, smooth((t - CUR1_IN) / 0.2), press)


# ---------------------------------------------------------------- F1: what do you get (right of the head)
F1_X, F1_Y, F1_W, F1_H = 2600, 400, 1120, 600


def f1_card(c, t):
    if not (F1_IN <= t < B2[0] + TIN):
        return

    def fn(cc):
        card(cc, F1_W, F1_H)
        draw_sprite(cc, "claude", 125, 130, 120, shadow=False)
        text(cc, "Pro", 215, 152, "uisb", 62, GREY)
        lines = [F1_WORDS[:2], F1_WORDS[2:]]
        for j, ln in enumerate(lines):
            x = 70
            for wd, t0 in ln:
                a, r, _ = enter(t, t0 - 0.04, 0.4)
                text(cc, wd, x, 350 + j * 175 + r * 0.6, "serif", 150, INK, a)
                x += tw(wd + " ", "serif", 150)
        k = clamp((t - F1_Q) / 0.35)
        if k > 0:
            cc.save()
            cc.translate(F1_W - 125, 125)
            s = lerp(0.6, 1.0, ease_out_back(k, 1.4))
            cc.rotate(14 * math.sin((t - F1_Q) * 9) * math.exp(-(t - F1_Q) * 2.6))
            cc.scale(s, s)
            cc.drawCircle(0, 0, 86, paint(ACCENT, smooth(k * 2)))
            ctext(cc, "?", 0, 44, "serif", 130, WHITE, smooth(k * 2))
            cc.restore()
    shown(c, t, F1_IN, None, F1_X, F1_Y, F1_W, F1_H, fn)


# ---------------------------------------------------------------- B2a: claude.ai, the model menu -> Fable, the week
FZ, FPIV = 1.3, (CX, 1080)      # the column is drawn 1.3x about this point (1cld's agent page: 1.22)
CMP_Y, CMP_H = 1500, 250
MENU_ROWS = ["Fable", "Opus", "Sonnet", "Haiku"]
MENU_W, MENU_ROW = 880, 150
MENU_H = 130 + len(MENU_ROWS) * MENU_ROW + 30
WK_X, WK_Y, WK_W, WK_H = COL_X, 500, COL_W, 640
DAY_NAMES = ["Du", "Se", "Ch", "Pa", "Ju", "Sh", "Ya"]


def s_fable(c, t):
    draw_page_base(c)
    c.save()
    c.translate(*FPIV)
    c.scale(FZ, FZ)
    c.translate(-FPIV[0], -FPIV[1])
    put(c, t, PRO_CHIP, CX, 385, lambda cc: chip(cc, 0, 0, "Pro", 70, ACCENT, PEACH, "sparkles", border=None, icon_rgb=ACCENT), 0.5)
    # the composer; its model chip opens the menu on "Fable" and reads Fable from "modelini"
    open_ = smooth((t - FAB + 0.06) / 0.25) * (1 - smooth((t - MENU_OUT) / 0.3))
    model = "Fable" if t >= FAB_SEL + 0.08 else "Sonnet"
    cx0, by, cw = my_composer(c, COL_X, CMP_Y, COL_W, CMP_H, t, model, lit=open_)
    if t >= FAB - 0.06 and t < MENU_OUT + 0.45:
        a, rise, s = enter(t, FAB - 0.06, 0.45)
        if t > MENU_OUT:
            k = clamp((t - MENU_OUT) / 0.4)
            a *= 1 - smooth(k)
            rise += ease_in(k) * 40
        mx = cx0 + cw + 20 - MENU_W
        my = CMP_Y - 40 - MENU_H
        c.save()
        c.translate(mx + MENU_W, my + MENU_H + rise)
        c.scale(s, s)
        c.translate(-MENU_W, -MENU_H)
        c.saveLayerAlpha(None, int(255 * a))
        card(c, MENU_W, MENU_H, r=50, fill=WHITE)
        text(c, "Model", 70, 95, "uisb", 56, GREY)
        for i, name in enumerate(MENU_ROWS):
            y = 130 + i * MENU_ROW
            if i == 0:
                lit = smooth((t - FAB - 0.1) / 0.25)
                c.drawRRect(rrect(30, y + 10, MENU_W - 60, MENU_ROW - 20, 34), paint(PEACH, lit))
                draw_sprite(c, "claude", 110, y + MENU_ROW / 2, 70, shadow=False)
                text(c, name, 175, y + MENU_ROW / 2 + 24, "uisb", 68, INK)
                tag_w = tw("Pro", "uisb", 46) + 50
                c.drawRRect(rrect(175 + tw(name, "uisb", 68) + 30, y + MENU_ROW / 2 - 32, tag_w, 64, 32), paint(ACCENT))
                ctext(c, "Pro", 175 + tw(name, "uisb", 68) + 30 + tag_w / 2, y + MENU_ROW / 2 + 16, "uisb", 46, WHITE)
                sk = clamp((t - FAB_SEL) / 0.3)
                if sk > 0:
                    tick(c, MENU_W - 110, y + MENU_ROW / 2, 44, ACCENT, sk)
            else:
                text(c, name, 175, y + MENU_ROW / 2 + 24, "uisb", 68, mix(INK, GREY, 0.35))
        c.restore()
        c.restore()
    # the week: "Haftalik", 7 days; Fable used once, then three times; ✓
    wa, wr, ws = enter(t, HAFTA, 0.6)
    if wa > 0:
        c.save()
        c.translate(WK_X + WK_W / 2, WK_Y + WK_H / 2 + wr)
        c.scale(ws, ws)
        c.translate(-WK_W / 2, -WK_H / 2)
        c.saveLayerAlpha(None, int(255 * wa))
        card(c, WK_W, WK_H, r=56, fill=WHITE)
        icon(c, "calendar", 115, 112, 80, ACCENT, sw=2.0)
        text(c, "Haftalik", 185, 138, "uisb", 76, INK)
        n = sum(1 for _, t0 in DAYS if t >= t0)
        if n:
            ca = smooth((t - DAYS[0][1]) / 0.25)
            s_ = f"{1 if n < 2 else 3} marta"
            pw = tw(s_, "uisb", 66) + 90
            px = WK_W - 200 - pw
            c.drawRRect(rrect(px, 62, pw, 104, 52), paint(PEACH, ca))
            ctext(c, s_, px + pw / 2, 137, "uisb", 66, ACCENT, ca)
        if t >= WK_OK:
            badge(c, WK_W - 110, 114, 58, t, WK_OK)
        gap = 24
        dw = (WK_W - 140 - 6 * gap) / 7
        for d in range(7):
            x = 70 + d * (dw + gap)
            y = 220
            t_lit = next((t0 for dd, t0 in DAYS if dd == d), None)
            lk = smooth((t - t_lit) / 0.3) if t_lit is not None else 0.0
            c.drawRRect(rrect(x, y, dw, 360, 40), paint(mix(CREAM, PEACH, lk)))
            c.drawRRect(rrect(x, y, dw, 360, 40), stroke(mix(HAIR, ACCENT, lk), 3 + 3 * lk))
            if lk > 0:
                s = lerp(0.6, 1.0, ease_out_back(clamp((t - t_lit) / 0.35), 1.6))
                draw_sprite(c, "claude", x + dw / 2, y + 150, 104 * s, lk, shadow=False)
            ctext(c, DAY_NAMES[d], x + dw / 2, y + 320, "uisb", 58, mix(GREY, ACCENT, lk))
        c.restore()
        c.restore()
    c.restore()


# ---------------------------------------------------------------- B2b: inside Pro: Claude Code, Connectors, 99 %; the locks open
CT_X, CT_Y, CT_W, CT_H = 220, 170, 3400, 1820
TL_W, TL_H, TL_Y = 980, 1300, 410
TL_X = [110 + i * (TL_W + 120) for i in range(3)]
BTN = "Pro planni olish"        # his words
BTN_H = 160
CONN = [("notion", "Notion"), ("calendly", "Calendly"), ("github", "GitHub")]


def btn_rect():
    bw = tw(BTN, "uisb", 88) + 190
    return CT_W - 90 - bw, 90, bw, BTN_H


def tile_claude_code(c, t):
    c.drawRRect(rrect(70, 100, TL_W - 140, 860, 44), paint(INK))
    for j in range(3):
        c.drawCircle(140 + j * 58, 170, 17, paint((78, 76, 70)))
    draw_sprite(c, "claude", 150, 300, 84, shadow=False)
    text(c, "Claude Code", 215, 324, "uisb", 66, ACCENT)
    c.drawLine(110, 390, TL_W - 110, 390, stroke((58, 57, 53), 3))
    text(c, ">", 125, 500, "mono", 76, ACCENT)
    typed = typed_at("claude", t, *TYPE)
    text(c, typed, 185, 500, "mono", 76, CREAM)
    if t < TYPE[1] + 0.5 and int(t * 2.4) % 2 == 0:
        c.drawRect(skia.Rect.MakeXYWH(185 + tw(typed, "mono", 76) + 6, 500 - 60, 34, 74), paint(ACCENT))
    for j, (lw, t0) in enumerate([(0.78, TYPE[1] + 0.12), (0.56, TYPE[1] + 0.24), (0.68, TYPE[1] + 0.36)]):
        k = smooth((t - t0) / 0.25)
        if k > 0:
            c.drawRRect(rrect(125, 600 + j * 95, (TL_W - 250) * lw * lerp(0.6, 1, k), 40, 20), paint((62, 61, 57), k))


def tile_connectors(c, t):
    for j, (logo, name) in enumerate(CONN):
        y = 120 + j * 285
        c.drawRRect(rrect(70, y, TL_W - 140, 235, 46), paint(CREAM))
        c.drawRRect(rrect(70, y, TL_W - 140, 235, 46), stroke(HAIR, 3))
        if logo == "github":
            icon(c, "github", 180, y + 118, 104, INK, sw=2.0)
        else:
            draw_sprite(c, logo, 180, y + 118, 112, shadow=False)
        text(c, name, 270, y + 142, "uisb", 70, INK)
        toggle(c, TL_W - 70 - 60 - 175, y + 68, 100, smooth((t - SWITCH[j]) / 0.22))


def tile_functions(c, t):
    v = 90 * ease_out_quart((t - P90) / 0.55) + 9 * ease_out_quart((t - P99) / 0.45)
    cx, cy, r = TL_W / 2, 520, 330
    c.drawCircle(cx, cy, r, stroke(CREAM_2, 70))
    if v > 0.2:
        p = skia.Path()
        p.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), -90, 360 * v / 100)
        c.drawPath(p, stroke(ACCENT, 70))
    s = f"{int(round(v))} %"
    ctext(c, s, cx, cy + 72, "xb", 200, INK)


TILE_DRAW = [("Claude Code", tile_claude_code), ("Connectors", tile_connectors), ("Funksiyalar", tile_functions)]


def s_inside(c, t):
    page(c)
    a, rise, s = enter(t, BOX_IN, 0.65)
    if a <= 0:
        return
    c.save()
    c.translate(CT_X + CT_W / 2, CT_Y + CT_H / 2 + rise)
    c.scale(s, s)
    c.translate(-CT_W / 2, -CT_H / 2)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    card(c, CT_W, CT_H, r=70)
    # the header: Claude, "Pro", "$20 / oy", the button
    lit = smooth((t - PRO_LIT) / 0.3)
    ps = 1 + bump(t, PRO_LIT, 0.06, 0.32)
    draw_sprite(c, "claude", 165, 170, 170, shadow=False)
    c.save()
    c.translate(285, 238)
    c.scale(ps, ps)
    text(c, "Pro", 0, 0, "serif", 190, mix(INK, ACCENT, lit))
    c.restore()
    text(c, "$20 / oy", 285 + tw("Pro", "serif", 190) + 70, 230, "uisb", 80, GREY)
    bx, by, bw, bh = btn_rect()
    press = 1 - 0.07 * bump(t, CLICK - 0.04, 1, 0.22)
    c.save()
    c.translate(bx + bw / 2, by + bh / 2)
    c.scale(press, press)
    soft_shadow(c, -bw / 2, -bh / 2, bw, bh, bh / 2, a=0.16, sigma=24, dy=10)
    c.drawRRect(rrect(-bw / 2, -bh / 2, bw, bh, bh / 2), paint(ACCENT))
    ctext(c, BTN, 0, 31, "uisb", 88, WHITE)
    c.restore()
    ring_burst(c, bx + bw / 2, by + bh / 2, t, CLICK, 90, 330)
    c.drawLine(0, 330, CT_W, 330, stroke(HAIR, 3))
    # three dashed slots on "har qanaqa", then the tiles, each on its word, locked until "ochsangiz"
    for i in range(3):
        sa = enter(t, SLOTS[i], 0.5)[0] * (1 - smooth((t - TILES[i] + 0.04) / 0.16))
        if sa > 0:
            p = stroke(MUTED, 6, sa)
            p.setPathEffect(skia.DashPathEffect.Make([30, 22], 0))
            c.drawRRect(rrect(TL_X[i], TL_Y, TL_W, TL_H, 60), p)
            ctext(c, "?", TL_X[i] + TL_W / 2, TL_Y + 640, "serif", 300, MUTED, sa)
    for i, (title, draw) in enumerate(TILE_DRAW):
        ta, tr, ts = enter(t, TILES[i], 0.6)
        if ta <= 0:
            continue
        done = clamp((t - DONE[i]) / 0.3)
        c.save()
        c.translate(TL_X[i] + TL_W / 2, TL_Y + TL_H / 2 + tr)
        c.scale(ts, ts)
        c.translate(-TL_W / 2, -TL_H / 2)
        c.saveLayerAlpha(None, int(255 * ta))
        soft_shadow(c, 0, 0, TL_W, TL_H, 60, a=0.14, sigma=46, dy=18)
        c.drawRRect(rrect(0, 0, TL_W, TL_H, 60), paint(mix(WHITE, (236, 246, 239), done * 0.6)))
        c.drawRRect(rrect(0, 0, TL_W, TL_H, 60), stroke(mix(HAIR, GREEN, done), 3 + 4 * done))
        draw(c, t)
        ctext(c, title, TL_W / 2, 1170, "uisb", 92, INK)
        lock_badge(c, TL_W - 30, 30, 82, clamp((t - UNLOCK[i]) / 0.24), done)
        c.restore()
        c.restore()
    if a < 0.999:
        c.restore()
    c.restore()
    # the cursor onto the button, clicked on "olish"
    if t >= CUR2_IN:
        tgt = (CT_X + bx + bw * 0.62, CT_Y + by + bh * 0.6)
        if t < CLICK + 0.35:
            x, y = mid(t, CUR2_IN, CLICK - 0.2, (3560, 2300), tgt)
        else:                       # it moves off the button after the click
            x, y = mid(t, CLICK + 0.35, CLICK + 1.0, tgt, (tgt[0] + 120, tgt[1] + 260))
        pr = 1 - 0.14 * bump(t, CLICK - 0.06, 1, 0.2)
        draw_cursor(c, x, y, 8.6, smooth((t - CUR2_IN) / 0.2), pr)


# ---------------------------------------------------------------- F2: the limit (left of the head), held to the end
F2_X, F2_Y, F2_W, F2_H0, F2_H1 = 160, 400, 1200, 300, 680


def f2_card(c, t):
    if t < F2_IN:
        return
    g = ease_in_out((t - F2_GROW) / 0.5)
    h, w_ = lerp(F2_H0, F2_H1, g), lerp(900, F2_W, g)

    def fn(cc):
        card(cc, w_, h)
        w = chip(cc, 70 + 175, 150, "Pro", 74, GREEN, (236, 246, 239), "check", border=None, icon_rgb=GREEN)
        a, r, _ = enter(t, F2_SONG, 0.45)
        text(cc, "ochilgach", 70 + 175 + w / 2 + 40, 176 + r * 0.5, "uisb", 72, GREY, a)
        a, r, _ = enter(t, F2_CL, 0.55)
        if a > 0:
            draw_sprite(cc, "claude", 140, 400 + r, 130, a, shadow=False)
        a2, r2, _ = enter(t, F2_LIM, 0.5)
        text(cc, "Limit", 240, 452 + r2, "serif", 150, INK, a2)
        if a2 > 0:
            bx, by, bw, bh = 70, 530 + r2, F2_W - 140, 96
            cc.drawRRect(rrect(bx, by, bw, bh, bh / 2), paint(CREAM_2, a2))
            k = ease_in_out((t - F2_FILL[0]) / (F2_FILL[1] - F2_FILL[0]))
            if k > 0:
                cc.drawRRect(rrect(bx, by, max(bh, bw * k), bh, bh / 2), paint(ACCENT, a2 * smooth(k * 4)))
    shown(c, t, F2_IN, None, F2_X, F2_Y, F2_W, F2_H1, lambda cc: fn(cc))


# ---------------------------------------------------------------- frame (1cld's, unchanged)
STRETCHES = [(B1, [(B1[0], s_price)]),
             (B2, [(B2[0], s_fable), (PUSH, s_inside)])]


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
            # push_scenes leaves the left edge unpainted late in a push (the old page has faded, the new one hasn't reached
            # x = 0): without this the surface's old pixels show there: black on a chunk's first frame (8cld v1, frames
            # 406-409), a ghost of the previous frame elsewhere
            c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))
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
