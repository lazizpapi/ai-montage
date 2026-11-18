"""cldinst4 (sources/cld+inst/cld+inst4.mp4, 9.68 s, 3840x2160 29.97 fps): testing the bot from a test account.

sam-styling (skills/sam-styling) on cldinst1's kit (sam.py) and frame code, at cldinst1 v2's pace. Plan and word times:
motion_scenario.md, transcript.txt.

  F    0.00-0.92   face
  P    0.92-7.62   "oʻsha botni tekshirib koʻrish uchun": the AI agent tile, a lens over it; test account -> main account (the bot
                   docks on it) and a message along the line. "Misol uchun Salom deymiz": the DM thread between them, "Salom" typed
                   and sent. "javob qaytaradimi yoʻqmi": a dashed reply slot with the AI agent tag, a tick, a cross, the lens again
  FO   7.62-end    face: both accounts beside his head on "ikkalasiniyam"; they leave as he turns to the laptop

usage: render.py preview t1 t2 ...  |  render.py sheet NAME t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4 [f0 f1]
"""
import math
import os
import subprocess
import sys

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SP)
import sam                      # noqa: E402
from sam import *               # noqa: E402,F401,F403

SP = os.path.dirname(os.path.abspath(__file__))
sam.use(SP)
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/cld+inst/cld+inst4.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 290
END = NFRAMES / FPS

# ================================================================ timeline (seconds; words from transcript.txt)
PAGES = []                      # (t_in, t_out, draw fn, from_black) filled below
CAPS = []                       # no caption: sentence 3 is unclear (motion_scenario.md)

# ---- P "Biz birinchi marta oʻsha botni tekshirib koʻrish uchun testoviy akkauntdan asosiy akkauntga yozib koʻramiz.
#         Misol uchun, Salom deymiz, va javob qaytaradimi yoʻqmi, shuni bilish uchun."
P = (0.92, 7.62)
BOT = 1.04                      # "botni"               the AI agent tile
LENS = 1.38                     # "tekshirib koʻrish"   a lens glides over it
TEST = 2.20                     # "testoviy akkauntdan"
MAIN = 3.25                     # "asosiy akkauntga"
DOCK = 3.55                     # "akkauntga"           the bot flies onto the main account
WRITE = 3.93                    # "yozib koʻramiz"      line test -> main, a message travels
SPLIT = 4.50                    # (pause)               the headers slide to the sides (0.7 s)
DM = 4.95                       # "Misol uchun"         the DM thread, once they have made room
TYPE = (5.13, 5.39)             # "Salom"               typed in the composer
SEND = 5.43                     # "deymiz"              sent
REPLY = 5.95                    # "javob"               the dashed reply slot
YES = 6.30                      # "qaytaradimi"         a tick
NO = 6.59                       # "yoʻqmi"              a cross
LENS2 = 6.75                    # "shuni bilish uchun"  the lens again, on the reply slot

# ---- face: "Va bizdagi oʻsha ikkalasiniyam ... boʻladi." (unclear; nothing of it is written on screen)
FO_L, FO_R, FO_OUT = 8.09, 8.30, 9.38     # "ikkalasiniyam": both accounts beside his head; out as he turns to the laptop

# face <-> page, cldinst1 v2's slower version
T_PRE, T_BG, T_IN, T_OUT, T_BGOUT, T_BACK = 9 * FR, 8 * FR, 20 * FR, 10 * FR, 8 * FR, 18 * FR
FACE_BLUR, FACE_DIM, FACE_DRIFT = 26, 0.5, -18

# geometry (1080p units)
LA, RA = (520, 660), (1400, 660)          # the two headers, phase A
LB, RB, SB = (300, 520), (1620, 520), 0.72  # phase B: at the sides, smaller
BOT_C, BOT_S = (960, 285), 170
DX, DY, DW, DH = 600, 250, 720, 540       # the DM thread
FL, FR_ = (380, 330), (1560, 320)          # the face chips


# ---- sound (sam-styling §9): whoosh into every page change, small pops / clicks / ticks on arrivals. (time, kind, peak dB, pan)
def _pan(x):
    return round((x / 960 - 1) * 0.6, 2)


def _typing(t0, t1, x, db=-34, step=0.075):
    n = max(2, int((t1 - t0) / step))
    return [(round(t0 + (t1 - t0) * i / n + 0.012 * ((i * 7) % 3 - 1), 3), "key", db, _pan(x)) for i in range(n)]


SFX = [(P[0], "whoosh", -27, 0.0), (SPLIT + 0.35, "whoosh", -32, 0.0), (P[1], "whoosh", -29, 0.0)]
SFX += [(BOT, "pop", -30, 0.0), (TEST, "pop", -31, _pan(LA[0])), (MAIN, "pop", -31, _pan(RA[0])), (DOCK + 0.7, "tick", -30, _pan(1640)),
        (WRITE + 0.62, "pop", -32, _pan(RA[0])), (SEND, "click", -27, _pan(1270)), (SEND + 0.06, "pop", -31, _pan(1200)),
        (REPLY, "pop", -32, _pan(700)), (YES, "tick", -30, _pan(980)), (NO, "tick", -31, _pan(1050)), (LENS2, "pop", -34, _pan(760)),
        (FO_L, "pop", -30, _pan(FL[0])), (FO_R, "pop", -30, _pan(FR_[0]))]
SFX += _typing(TYPE[0], TYPE[1], 900)
SFX.sort()


# ================================================================ small shared pieces (from cldinst1)
LIN = skia.SamplingOptions(skia.FilterMode.kLinear)


def soft(c, fn, t, a=1.0, blur=0.0, dy=0.0, s=1.0):
    """fn(c, t) drawn with an alpha, a blur, a vertical offset and a scale about the frame centre (c in 1080p units).
    A blurred full-frame layer at 4K costs 3-4 s, so the blurred states are drawn into a half- or quarter-size surface,
    blurred there and scaled up; the sharp state is drawn straight."""
    if a <= 0.003:
        return
    c.save()
    c.translate(0, dy)
    if abs(s - 1) > 1e-4:
        c.translate(VW / 2, VH / 2); c.scale(s, s); c.translate(-VW / 2, -VH / 2)
    if blur < 1.3 and a > 0.999:
        fn(c, t)
    else:
        f = 4 if blur >= 5 else 2
        surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(W // f, H // f, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))
        cc = surf.getCanvas()
        cc.clear(0)
        cc.scale(S / f, S / f)
        if blur > 0.3:
            cc.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(blur, blur)))
            fn(cc, t)
            cc.restore()
        else:
            fn(cc, t)
        c.scale(f / S, f / S)
        c.drawImage(surf.makeImageSnapshot(), 0, 0, LIN, skia.Paint(Alphaf=clamp(a)))
    c.restore()


def B(cx, cy, w, h=None, m=90):
    h = w if h is None else h
    return skia.Rect.MakeXYWH(cx - w / 2 - m, cy - h / 2 - m, w + 2 * m, h + 2 * m)


def avatar(c, cx, cy, r, kind="me", a=1.0):
    """his real picture (cut from his Instagram screenshot), or the test account's empty grey picture"""
    if kind == "me":
        draw_image(c, "avatar", cx - r, cy - r, 2 * r, 2 * r, a)
    else:
        c.drawCircle(cx, cy, r, paint((74, 76, 84), a))
        icon(c, "user", cx, cy + r * 0.04, r * 1.05, (200, 202, 208), 0.9 * a, 1.6)


PROFILES = {      # his from creatives/insta-xondamir-profile.png (2026-11-12); the test account is a stand-in
    "me": ("xondamir.ai", True, "Xondamir Xolmurodov", ("48", "17,1K", "17")),
    "test": ("test_akkaunt", False, "Test", ("0", "0", "0")),
}


def profile_card(c, cx, cy, who, a=1.0, lit=0.0, w=520, h=232):
    """an Instagram profile header rebuilt: handle (+ verified), picture, name, posts / followers / following"""
    handle, verified, name, stats = PROFILES[who]
    x, y = cx - w / 2, cy - h / 2
    window(c, x, y, w, h, 28, a)
    text(c, handle, x + 34, y + 52, 29, WHITE, a, 600)
    if verified:
        vx = x + 34 + text_w(handle, 29, 600) + 20
        c.drawCircle(vx, y + 42, 12, paint((0, 149, 246), a))
        draw_on(c, tick_path(vx, y + 42, 12), stroke(WHITE, 2.6, a), 1.0)
    avatar(c, x + 88, y + 146, 54, who, a)
    text(c, name, x + 170, y + 116, 23, WHITE, a, 600)
    for i, (num, lab) in enumerate(zip(stats, ("posts", "followers", "following"))):
        sx = x + 170 + i * 112
        text(c, num, sx, y + 160, 27, WHITE, a, 600)
        text(c, lab, sx, y + 186, 18, WHITE, SEC * a, 400)
    if lit > 0.003:
        c.drawRRect(rrect(x - 5, y - 5, w + 10, h + 10, 33), stroke(BLUE, 3, lit * a))


def shadow_label(c, s, cx, base, size, a, rgb=WHITE, wght=600):
    ctext(c, s, cx, base + 2, size, BLACK, 0.75 * a, wght, blur=7)
    ctext(c, s, cx, base, size, rgb, a, wght)


def lens(c, cx, cy, r, a=1.0):
    """a magnifying lens: "tekshirib koʻrish", "bilish" """
    if a <= 0.003:
        return
    d = r * 0.72
    c.drawLine(cx + d, cy + d, cx + r * 1.55, cy + r * 1.55, stroke(BLACK, 14, 0.35 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4)))
    c.drawCircle(cx, cy, r, paint(WHITE, 0.08 * a))
    c.drawCircle(cx, cy, r, stroke(WHITE, 5, a))
    c.drawLine(cx + d, cy + d, cx + r * 1.55, cy + r * 1.55, stroke(WHITE, 10, a))
    arc = skia.Path()
    arc.addArc(skia.Rect.MakeXYWH(cx - r * 0.7, cy - r * 0.7, r * 1.4, r * 1.4), 200, 60)
    c.drawPath(arc, stroke(WHITE, 3.5, 0.55 * a))


def track(t, pts):
    """a position: eased moves between (time, point) keys"""
    if t <= pts[0][0]:
        return pts[0][1]
    for (t0, p0), (t1, p1) in zip(pts, pts[1:]):
        if t < t1:
            k = ease_io((t - t0) / (t1 - t0))
            return lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k)
    return pts[-1][1]


# ================================================================ P: the test, set up
def card_pose(t, a_pos, b_pos):
    m = move(t, SPLIT, 0.7)
    return lerp(a_pos[0], b_pos[0], m), lerp(a_pos[1], b_pos[1], m), lerp(1.0, SB, m), m


def dock_pose(t):
    """where the docked bot sits: the main account's top-right corner, following the header"""
    cx, cy, s, _ = card_pose(t, RA, RB)
    return cx + 246 * s, cy - 104 * s, 70 * s


def account(c, t, who, t0, a_pos, b_pos, label, label_rgb, lit=0.0):
    k = pop(t, t0)
    if k <= 0:
        return
    cx, cy, s, _ = card_pose(t, a_pos, b_pos)
    with FX(c, k, cx, cy, s0=0.92, rise=34, bounds=B(cx, cy, 560 * s, 330 * s)):
        c.save()
        c.translate(cx, cy); c.scale(s, s); c.translate(-cx, -cy)
        ctext(c, label, cx, cy - 116 - 28, 27, label_rgb, 1.0, 600)
        profile_card(c, cx, cy, who, lit=lit)
        c.restore()


def page(c, t):
    ms = move(t, SPLIT, 0.7)
    # -- the two accounts
    account(c, t, "test", TEST, LA, LB, "Test akkaunt", (170, 172, 180))
    account(c, t, "me", MAIN, RA, RB, "Asosiy akkaunt", BLUE, lit=prog(t, WRITE + 0.55, 0.25) * (1 - ms))
    # -- "yozib koʻramiz": a line test -> main and a message along it (phase A only)
    if t >= WRITE and ms < 1:
        p = line_path((LA[0] + 272, LA[1]), (RA[0] - 272, RA[1]))
        dotted(c, p, ease_out(prog(t, WRITE, 0.35)), t, a=0.55 * (1 - ms), flow=prog(t, WRITE + 0.3, 0.3) * (1 - ms))
        km = prog(t, WRITE + 0.08, 0.55)
        if 0 < km < 1:
            e = ease_io(km)
            mx, my = lerp(LA[0] + 272, RA[0] - 272, e), LA[1] - 26 * math.sin(math.pi * e)
            a = clamp(km * 6) * clamp((1 - km) * 6)
            c.drawCircle(mx, my, 28, paint(BLUE_BTN, a))
            icon(c, "message-circle", mx, my, 30, (8, 20, 34), a, 2.2)
    # -- the DM thread, seen from the test account
    kd = pop(t, DM)
    if kd > 0:
        x, y, w, h = DX, DY, DW, DH
        # lines: test -> thread (on "Misol uchun"), thread -> main account (on "deymiz")
        lcx, lcy, ls, _ = card_pose(t, LA, LB)
        dotted(c, line_path((lcx + 260 * ls + 12, lcy), (x - 12, lcy)), ease_out(prog(t, DM + 0.25, 0.35)), t,
               flow=prog(t, TYPE[0], 0.3) * (1 - prog(t, SEND + 0.5, 0.3)))
        rcx, rcy, rs, _ = card_pose(t, RA, RB)
        dotted(c, line_path((x + w + 12, rcy), (rcx - 260 * rs - 12, rcy)), ease_out(prog(t, SEND + 0.1, 0.35)), t, flow=prog(t, SEND + 0.3, 0.3))
        with FX(c, kd, 960, y + h / 2, s0=0.92, rise=40, bounds=skia.Rect.MakeXYWH(x - 90, y - 90, w + 180, h + 200)):
            window(c, x, y, w, h, 34)
            avatar(c, x + 66, y + 54, 30, "me")
            text(c, "xondamir.ai", x + 114, y + 50, 28, WHITE, 1, 600)
            vx = x + 114 + text_w("xondamir.ai", 28, 600) + 18
            c.drawCircle(vx, y + 41, 11, paint((0, 149, 246)))
            draw_on(c, tick_path(vx, y + 41, 11), stroke(WHITE, 2.4), 1.0)
            text(c, "Instagram", x + 114, y + 80, 19, WHITE, SEC, 400)
            draw_image(c, "instagram", x + w - 84, y + 30, 48, 48)
            c.drawLine(x, y + 108, x + w, y + 108, stroke(WHITE, 1.2, 0.09))
            # composer: "Salom" types, then it is sent
            cy0 = y + h - 96
            c.drawRRect(rrect(x + 30, cy0, w - 60, 62, 31), stroke(WHITE, 1.4, 0.16))
            sent = t >= SEND
            typed_s = "" if sent else typed("Salom", t, TYPE[0], TYPE[1])
            if typed_s:
                text(c, typed_s, x + 62, cy0 + 41, 26, WHITE, 1, 400)
                if int(t * 2.2) % 2 == 0:
                    c.drawLine(x + 66 + text_w(typed_s, 26, 400), cy0 + 17, x + 66 + text_w(typed_s, 26, 400), cy0 + 45, stroke(WHITE, 2, 0.8))
            else:
                text(c, "Xabar yozing…", x + 62, cy0 + 41, 24, WHITE, 0.35, 400)
            sx, sy = x + w - 74, cy0 + 31
            on = clamp(len(typed_s) / 2) if not sent else 1 - prog(t, SEND + 0.1, 0.2)
            pk = 1 - 0.12 * press_k(t, SEND)
            c.drawCircle(sx, sy, 22 * pk, paint(mix(CHIP, (55, 151, 240), on)))
            icon(c, "send", sx - 1, sy + 1, 24 * pk, WHITE, lerp(0.5, 1.0, on), 2.0)
            click_ring(c, sx, sy, t, SEND)
            # the sent "Salom": rises from the composer to the top of the thread, on the right (mine)
            if sent:
                kb = ease_soft(prog(t, SEND, 0.45))
                by = lerp(cy0, y + 150, kb)
                bw = text_w("Salom", 30, 400) + 56
                with FX(c, clamp(kb * 2.5), x + w - 34 - bw / 2, by + 33, s0=0.8, blur=3, bounds=skia.Rect.MakeXYWH(x + w - 300, by - 40, 300, 150)):
                    c.drawRRect(rrect(x + w - 34 - bw, by, bw, 66, 30), paint((55, 151, 240)))
                    text(c, "Salom", x + w - 34 - bw + 28, by + 43, 30, WHITE, 1, 400)
            # "javob qaytaradimi yoʻqmi": a dashed reply slot with the AI agent tag, then the two outcomes
            ry = y + 150 + 100
            kr = pop(t, REPLY)
            if kr > 0:
                rw = 150
                with FX(c, kr, x + 34 + rw / 2, ry + 33, s0=0.8, blur=4, rise=14, bounds=skia.Rect.MakeXYWH(x, ry - 60, 380, 170)):
                    c.drawRRect(rrect(x + 34, ry, rw, 66, 30), stroke(WHITE, 2.0, 0.5, PathEffect=skia.DashPathEffect.Make([8, 8], 0)))
                    for i in range(3):
                        ph = (t * 1.6 - i * 0.18) % 1.0
                        c.drawCircle(x + 34 + 51 + i * 24, ry + 33 - 5 * math.sin(math.pi * clamp(ph * 2)), 6, paint(WHITE, 0.75))
                    icon(c, "bot", x + 46, ry - 20, 24, BLUE, 1, 2.0)
                    text(c, "AI agent", x + 64, ry - 12, 20, BLUE, 1, 600)
                for i, (t0, good) in enumerate(((YES, True), (NO, False))):
                    kk = pop(t, t0)
                    if kk <= 0:
                        continue
                    ox, oy = x + 34 + rw + 52 + i * 70, ry + 33
                    with FX(c, kk, ox, oy, s0=0.6, blur=4, bounds=B(ox, oy, 60, m=30)):
                        if good:
                            checkbox(c, ox, oy, 25, 1.0)
                        else:
                            c.drawCircle(ox, oy, 25, paint((96, 98, 106)))
                            icon(c, "x", ox, oy, 26, WHITE, 1, 2.6)
            # "shuni bilish uchun": the lens comes back over the reply slot
            kl = pop(t, LENS2)
            if kl > 0:
                lx, ly = x + 34 + 75 + 14 * math.sin((t - LENS2) * 2.2), ry + 42 - 5 * math.cos((t - LENS2) * 1.7)
                with FX(c, kl, lx, ly, s0=0.7, blur=5, bounds=B(lx, ly, 150, m=60)):
                    lens(c, lx, ly, 44)
    # -- the AI agent: top centre; checked by the lens; then it flies onto the main account
    kb = pop(t, BOT)
    if kb > 0:
        kf = ease_io(prog(t, DOCK, 0.7))
        dx_, dy_, ds = dock_pose(t)
        bx, by_, bs = lerp(BOT_C[0], dx_, kf), lerp(BOT_C[1], dy_, kf), lerp(BOT_S, ds, kf)
        lit = prog(t, LENS + 0.1, 0.25) * (1 - prog(t, LENS + 1.0, 0.3))
        with FX(c, kb, bx, by_, bounds=B(bx, by_, bs, m=bs * 0.7)):
            dark_tile(c, "bot", bx, by_, bs, label="AI agent" if kf < 0.3 else None, la=1 - kf / 0.3, lit=lit)
        kl = pop(t, LENS) * (1 - smooth(prog(t, LENS + 0.75, 0.3)))
        if kl > 0:
            lx, ly = track(t, [(LENS - 0.1, (868, 337)), (LENS + 0.75, (1018, 247))])
            with FX(c, kl, lx, ly, s0=0.7, blur=5, a=kl, bounds=B(lx, ly, 170, m=60)):
                lens(c, lx, ly, 56)


PAGES += [(P[0], P[1], page, False)]


# ================================================================ face: both accounts beside his head
def fo_accounts(c, t):
    kout = smooth(prog(t, FO_OUT, 12 * FR))
    if kout >= 1:
        return
    for who, t0, (cx, cy) in (("test", FO_L, FL), ("me", FO_R, FR_)):
        k = pop(t, t0)
        if k <= 0:
            continue
        handle = PROFILES[who][0]
        with FX(c, k, cx, cy, a=k * (1 - kout), blur_abs=8 * kout, dy=-14 * kout, bounds=B(cx, cy, 200, m=150)):
            soft_shadow(c, cx - 78, cy - 78, 156, 156, 78, 0.45, 18, 10)
            c.drawCircle(cx, cy, 80, paint(WHITE, 0.9))
            avatar(c, cx, cy, 74, who)
            shadow_label(c, handle, cx, cy + 128, 30, 1.0)
            if who == "me":
                dark_tile(c, "bot", cx + 62, cy + 58, 62)


# ================================================================ the frame (cldinst1's array-based frame code)
def face_overlays(c, t):
    for cap in CAPS:
        cap.draw(c, t)
    if FO_L - 0.2 <= t < FO_OUT + 0.6:
        fo_accounts(c, t)


def face_dim(t):
    return 0.22 * smooth(prog(t, FO_L - 0.1, 0.5)) * (1 - smooth(prog(t, FO_OUT, 0.5)))


# Full-frame work is done on the arrays (copy, LUT, PIL resize): in Skia's raster backend one full-frame blend at 4K costs
# 0.2-0.5 s, a colour filter 0.5 s, a scaled draw 1.3 s and a big blur 3.8 s. Skia draws only what sits on top.
_PAGE_ARR = []


def page_arr():
    if not _PAGE_ARR:
        _PAGE_ARR.append(np.ascontiguousarray(page_image().toarray(colorType=skia.kRGBA_8888_ColorType)))
    return _PAGE_ARR[0]


def np_blend(out, top, k):
    """out = out * (1 - k) + top * k; top is an array or a grey level"""
    k8 = int(round(clamp(k) * 256))
    if k8 <= 0:
        return
    if k8 >= 256:
        out[:] = top
        return
    acc = out.astype(np.uint16)
    acc *= 256 - k8
    acc += (top.astype(np.uint16) * k8) if isinstance(top, np.ndarray) else np.uint16(int(top) * k8)
    acc >>= 8
    out[:] = acc


def np_lower_dim(out, a):
    """the lower part of the picture darkens a little while a caption is up"""
    if a <= 0.003:
        return
    y0 = int(0.52 * H)
    fac = (256 * (1 - 0.62 * a * np.linspace(0, 1, H - y0))).astype(np.uint16)
    acc = out[y0:].astype(np.uint16)
    acc *= fac[:, None, None]
    acc >>= 8
    out[y0:] = acc


def base_face(out, frame, t, blur=0.0, dim=0.0, dy=0.0):
    """his footage into out, blurred and darkened around the page (dy in 1080p units)"""
    src, f = frame, 1
    if blur > 0.8:                               # box-average down, blur there
        f = 4 if blur >= 4 else 2
        acc = np.zeros((H // f, W // f, 4), np.uint16)
        for a in range(f):
            for b in range(f):
                acc += frame[a::f, b::f]
        small = np.ascontiguousarray((acc // (f * f)).astype(np.uint8))
        img = skia.Image.fromarray(small, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kOpaque_AlphaType)
        src = np.zeros_like(small)
        sg = blur * S / f
        skia.Surface(src, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType).getCanvas().drawImage(
            img, 0, 0, LIN, skia.Paint(ImageFilter=skia.ImageFilters.Blur(sg, sg, skia.TileMode.kClamp, None)))
    if abs(dy) > 0.01 or f > 1:
        kd = 1 + 2.2 * abs(dy) / VH              # drifting: grow a touch so no edge shows
        bx = (W / 2) * (1 - kd)
        by = dy * S + (H / 2) * (1 - kd)
        box = (-bx / kd / f, -by / kd / f, (W - bx) / kd / f, (H - by) / kd / f)
        im = Image.frombuffer("RGBX", (src.shape[1], src.shape[0]), src, "raw", "RGBX", 0, 1)
        out[:] = np.asarray(im.resize((W, H), Image.BILINEAR, box=box))
    else:
        out[:] = frame
    d = 1 - (1 - dim) * (1 - face_dim(t))
    if d > 0.003:
        lut = (np.arange(256) * (1 - d)).astype(np.uint8)
        np.take(lut, out, out=out)
    np_lower_dim(out, max([cap.alpha(t) for cap in CAPS], default=0.0))


def compose(frame, t, out):
    """the frame's full-size layers into out; returns what Skia then draws on top: (fn, alpha, blur, dy) or None, face overlays?"""
    for a, b, fn, from_black in PAGES:
        if a - T_PRE <= t < b + T_BACK:
            if t < a:                                           # the face blurs, darkens and drifts up
                pre = 0.0 if from_black else smooth(prog(t, a - T_PRE, T_PRE))
                base_face(out, frame, t, FACE_BLUR * pre, FACE_DIM * pre, FACE_DRIFT * pre)
                return None, True
            kin = ease_soft(prog(t, a - 2 * FR, T_IN))
            kout = smooth(prog(t, b - T_OUT, T_OUT))
            leave = prog(t, b - T_BGOUT / 2, T_BGOUT)           # the page background goes from b - 4 to b + 4 frames
            if leave <= 0:                                      # the page
                bg = 1.0 if from_black else smooth(prog(t, a, T_BG))
                if bg < 1:
                    base_face(out, frame, t, FACE_BLUR, FACE_DIM, FACE_DRIFT)
                    np_blend(out, page_arr(), bg)
                else:
                    out[:] = page_arr()
                return (fn, clamp(kin * 1.5) * (1 - kout), 12 * (1 - kin) + 14 * kout, 80 * (1 - kin) - 50 * ease_in(kout)), False
            ko = ease_soft(prog(t, b - T_BGOUT / 2, T_BACK))    # the page lifts away; the face comes out of blur
            base_face(out, frame, t, FACE_BLUR * (1 - ko), FACE_DIM * (1 - ko), FACE_DRIFT * (1 - ko))
            np_blend(out, page_arr(), 1 - smooth(leave))
            content = (fn, (1 - kout) * (1 - smooth(leave)), 14 * kout, -50 * ease_in(kout)) if kout < 1 else None
            return content, True
    base_face(out, frame, t)
    return None, True


def is_plain(t):
    """frames that pass through untouched"""
    if any(a - T_PRE - FR <= t < b + T_BACK + FR for a, b, _, _ in PAGES):
        return False
    if any(cap.t_in - 0.45 <= t < cap.t_out + 0.45 for cap in CAPS):
        return False
    return not (FO_L - 0.25 <= t < FO_OUT + 0.6)


def render_frame(frame, t, out):
    """frame: H x W x 4 uint8 source; out: same-shape array written in place"""
    if is_plain(t):
        out[:] = frame
        return
    content, overlays = compose(frame, t, out)
    surf = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    c = surf.getCanvas()
    c.save()
    c.scale(S, S)
    if content:
        soft(c, content[0], t, content[1], content[2], content[3])
    if overlays:
        face_overlays(c, t)
    c.restore()
    del c, surf


def decode_cmd(extra_in=(), extra_out=()):
    return [FFMPEG, "-v", "error", *extra_in, "-i", SRC, *extra_out, "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba",
            "-f", "rawvideo", "-pix_fmt", "rgba", "-"]


def grab(t):
    fi = int(round(t * FPS))
    raw = subprocess.run(decode_cmd(("-ss", f"{fi / FPS:.5f}"), ("-frames:v", "1")), stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy(), fi


def still(t):
    frame, fi = grab(t)
    out = np.zeros((H, W, 4), np.uint8)
    render_frame(frame, t, out)
    return Image.fromarray(out).convert("RGB")


def preview(times, name="sheet", cols=4, tw_=960):
    os.makedirs(f"{SP}/prev", exist_ok=True)
    th_ = tw_ * 9 // 16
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
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-threads", "6", "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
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
