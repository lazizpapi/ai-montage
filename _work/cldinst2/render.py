"""cldinst2 (sources/cld+inst/cld+inst2.mp4, 10.18 s, 3840x2160 29.97 fps): someone writes to our Instagram, the AI answers.

sam-styling (skills/sam-styling) on the kit in sam.py, at cldinst1 v2's slower pace. Plan and word times: motion_scenario.md,
transcript.txt. The frame code (soft, compose, base_face, ...) is cldinst1's.

  F    0.00-0.45   face
  P1   0.45-7.55   his Instagram profile; a DM thread grows out of it; someone writes; "biz" -> his avatar types, greys and falls
                   apart ("oʻzimiz emas"); the Sunʼiy intellekt tile takes its place and the reply types
  C    7.42-end    face punched in: "Oʻsha sunʼiy intellekt / qanaqa sunʼiy intellekt?", the AI tile with a "?" right of the head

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
SRC = f"{ROOT}/sources/cld+inst/cld+inst2.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 305
END = NFRAMES / FPS

# ================================================================ timeline (seconds; words from transcript.txt)
# "…ganda shaxsiy profilimizdagi kimdir yozganda, biz unga javob berishimiz uchun, yaʼni oʻzimiz emas, sunʼiy intellekt javob beradi."
P1 = (0.45, 7.55)
PROF = 0.40                     # "shaxsiy"
PROF_IG = 1.06                  # "profilimizdagi"  the Instagram badge
WHO = 1.86                      # "kimdir"          the thread grows out of the profile, the sender in its header
MSG1, MSG2 = 2.18, 2.42         # "yozganda"
SLIDE = 2.72                    # (pause)           profile + thread slide left to make room
BIZ = 3.00                      # "biz"             his avatar
B_LINE = 3.25                   # "unga"
B_TYPE = 3.61                   # "javob"           his typing dots
NOT_US = 4.95                   # "oʻzimiz"         grey
FALL = 5.23                     # "emas"            falls apart
AI = 5.39                       # "sunʼiy intellekt"
AI_LINE = 5.55
AI_DOTS = 5.62
REPLY = (5.87, 6.75)            # "javob beradi"    the reply types
DM_IN = ["Assalomu alaykum!", "Narxi qancha?"]                       # cldinst1's customer and wording
DM_OUT = ["Va alaykum assalom!", "Narxlar roʻyxatini yuboryapman."]

# "Iya, agar oʻsha sunʼiy intellekt qanaqa sunʼiy intellekt boʻlishini soʻra…" (the last word is cut by the edit)
PUNCH = [(7.42, 99.0)]          # from the moment the page starts to leave, so the framing does not jump under it
PUNCH_S, PUNCH_AT = 1.15, (0.47, 0.34)
CAP1 = Caption([("Oʻsha", 7.85, 0), ("sunʼiy", 8.07, 0), ("intellekt", 8.25, 0), ("\n", 0, 0),
                ("qanaqa", 8.63, 1), ("sunʼiy", 8.91, 0), ("intellekt?", 9.07, 0)], t_out=END + 1)
CAPS = [CAP1]
Q_TILE, Q_MARK = 7.85, 8.63     # "oʻsha sunʼiy intellekt": the tile returns beside his head; "qanaqa": the "?"

# face <-> page, cldinst1 v2's slower version
T_PRE, T_BG, T_IN, T_OUT, T_BGOUT, T_BACK = 9 * FR, 8 * FR, 20 * FR, 10 * FR, 8 * FR, 18 * FR
FACE_BLUR, FACE_DIM, FACE_DRIFT = 26, 0.5, -18
PAGES = []                      # (t_in, t_out, draw fn, from_black) filled below
DIP = (-1, -1, -1, -1)          # no dip to black here


# ---- sound (sam-styling §9): a whoosh that swells into each page change, pops on arrivals, keys under typed text
def _pan(x):
    return round((x / 960 - 1) * 0.6, 2)


def _typing(t0, t1, x, db=-34, step=0.075):
    n = max(2, int((t1 - t0) / step))
    return [(round(t0 + (t1 - t0) * i / n + 0.012 * ((i * 7) % 3 - 1), 3), "key", db, _pan(x)) for i in range(n)]


SFX = [(P1[0], "whoosh", -27, 0.0), (P1[1], "whoosh", -29, 0.0), (SLIDE + 0.3, "whoosh", -33, 0.0)]
SFX += [(MSG1, "pop", -30, _pan(860)), (MSG2, "pop", -30, _pan(820)), (AI, "pop", -30, _pan(1440)), (Q_MARK, "pop", -30, _pan(1620))]
SFX += [(FALL + 0.04, "crumble", -28, _pan(1440))]
SFX += _typing(REPLY[0], REPLY[1], 820)
SFX.sort()


# ================================================================ small shared pieces (cldinst1)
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


def mini_tile(c, name, cx, cy, size, k):
    if k > 0:
        with FX(c, k, cx, cy, s0=0.5, blur=4, bounds=B(cx, cy, size, m=30)):
            x, y = cx - size / 2, cy - size / 2
            c.drawRRect(rrect(x - 2.5, y - 2.5, size + 5, size + 5, size * 0.26 + 2.5), paint((14, 15, 20)))
            draw_image(c, name, x, y, size, size)


def avatar(c, cx, cy, r, kind="me", a=1.0, tone=0):
    if kind in ("me", "ustoz"):
        draw_image(c, "avatar" if kind == "me" else "ustoz", cx - r, cy - r, 2 * r, 2 * r, a)
    else:
        tones = [(70, 78, 92), (84, 76, 70), (64, 84, 80), (88, 80, 96), (78, 86, 70)]
        c.drawCircle(cx, cy, r, paint(tones[tone % len(tones)], a))
        icon(c, kind, cx, cy, r * 1.05, WHITE, 0.85 * a, 1.6)


PROFILES = {      # from the user's screenshots (creatives/insta-xondamir-profile.png, insta-ustozai-profile.webp), 2026-11-12
    "me": ("xondamir.ai", True, "Xondamir Xolmurodov", ("48", "17,1K", "17")),
    "ustoz": ("ustozai", False, "Ustoz AI", ("465", "70,7K", "16")),
}


def profile_card(c, cx, cy, who, a=1.0, lit=0.0, badge=0.0, w=520, h=232):
    """an Instagram profile header rebuilt from the real one: handle (+ verified), picture, name, posts / followers / following"""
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
    mini_tile(c, "instagram", x + w - 46, y + 46, 48, badge)


def shadow_label(c, s, cx, base, size, a, grey=0.0, rgb=WHITE):
    ctext(c, s, cx, base + 2, size, BLACK, 0.75 * a, 600, blur=7)
    ctext(c, s, cx, base, size, mix(rgb, (170, 170, 175), grey), a, 600)


def track(t, pts):
    """the cursor's position: eased moves between (time, point) keys"""
    if t <= pts[0][0]:
        return pts[0][1]
    for (t0, p0), (t1, p1) in zip(pts, pts[1:]):
        if t < t1:
            k = ease_io((t - t0) / (t1 - t0))
            return lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k)
    return pts[-1][1]


# ================================================================ P1: someone writes; not us, the AI answers
PW, PH = 600, 232               # the profile header
TY, TW, TH = 404, 600, 528      # the DM thread under it
RX, RY = 1440, 640              # who answers: him, then the AI
DM_BLUE = (55, 151, 240)


def typing_bubble(c, t, right, y, a=1.0):
    w, h = 108, 58
    c.drawRRect(rrect(right - w, y, w, h, 29), paint(DM_BLUE, a))
    for i in range(3):
        ph = (t * 1.6 - i * 0.18) % 1.0
        c.drawCircle(right - w + 31 + i * 23, y + h / 2 - 5 * math.sin(math.pi * clamp(ph * 2)), 6, paint(WHITE, 0.9 * a))


def ai_tag(c, x, y, a):
    icon(c, "sparkles", x + 10, y - 7, 22, BLUE, a, 1.8)
    text(c, "Sunʼiy intellekt", x + 28, y, 19, BLUE, a, 600)


def thread(c, t, gx):
    x, y = gx - TW / 2, TY
    window(c, x, y, TW, TH, 30)
    avatar(c, x + 58, y + 50, 28, "user", tone=1)
    text(c, "Mijoz", x + 100, y + 46, 26, WHITE, 1, 600)
    text(c, "Instagram", x + 100, y + 73, 18, WHITE, SEC, 400)
    c.drawLine(x, y + 98, x + TW, y + 98, stroke(WHITE, 1.2, 0.09))
    for i, (s, t0) in enumerate(zip(DM_IN, (MSG1, MSG2))):                  # "yozganda": the messages arrive
        k = pop(t, t0)
        if k > 0:
            by = y + 124 + i * 72
            with FX(c, k, x + 60, by + 29, s0=0.7, blur=4, rise=16, bounds=skia.Rect.MakeXYWH(x, by - 40, TW, 140)):
                c.drawRRect(rrect(x + 26, by, text_w(s, 27, 400) + 52, 58, 29), paint(CHIP))
                text(c, s, x + 52, by + 39, 27, WHITE, 1, 400)
    right, ry = x + TW - 26, y + 290
    # his own typing dots on "javob", gone on "oʻzimiz emas"
    kb = pop(t, B_TYPE) * (1 - smooth(prog(t, NOT_US, 0.3)))
    if kb > 0:
        with FX(c, kb, right - 54, ry + 29, s0=0.7, blur=4, bounds=skia.Rect.MakeXYWH(right - 200, ry - 40, 220, 140)):
            typing_bubble(c, t, right, ry)
    # the AI: its typing dots, then the reply under its tag
    ka = pop(t, AI_DOTS)
    if ka > 0 and t < REPLY[0]:
        with FX(c, ka, right - 54, ry + 29, s0=0.7, blur=4, bounds=skia.Rect.MakeXYWH(right - 260, ry - 60, 280, 160)):
            typing_bubble(c, t, right, ry)
            ai_tag(c, right - 182, ry - 14, 1.0)
    if t >= REPLY[0]:
        full = DM_OUT[0] + "\n" + DM_OUT[1]
        shown = typed(full, t, REPLY[0], REPLY[1]).split("\n")
        bw = max(text_w(s, 27, 400) for s in DM_OUT) + 52
        bh = 58 + (len(shown) - 1) * 38
        bx = right - bw
        c.drawRRect(rrect(bx, ry, bw, bh, 29), paint(DM_BLUE))
        for i, s in enumerate(shown):
            text(c, s, bx + 26, ry + 39 + i * 38, 27, WHITE, 1, 400)
        ai_tag(c, bx + 4, ry - 14, 1.0)
    c.drawRRect(rrect(x + 26, y + TH - 82, TW - 52, 56, 28), stroke(WHITE, 1.4, 0.16))
    text(c, "Xabar yozing…", x + 56, y + TH - 46, 22, WHITE, 0.35, 400)


def p1(c, t):
    gx = lerp(960, 640, move(t, SLIDE, 0.85))
    reply_pt = (gx + TW / 2 + 12, TY + 290 + 29)
    # who answers: the lines first, so the tiles sit on top of them
    gone = smooth(prog(t, NOT_US, 0.3))
    dotted(c, curve_path((RX - 98, RY), reply_pt), ease_out(prog(t, B_LINE, 0.4)), t, a=0.55 * (1 - gone), flow=prog(t, B_TYPE, 0.3) * (1 - gone))
    dotted(c, curve_path((RX - 112, RY), reply_pt), ease_out(prog(t, AI_LINE, 0.4)), t, flow=prog(t, AI_DOTS, 0.3))
    k = pop(t, PROF)
    if k > 0:
        with FX(c, k, gx, 258, s0=0.92, rise=30, bounds=B(gx, 258, PW, PH)):
            profile_card(c, gx, 258, "me", badge=pop(t, PROF_IG), w=PW, h=PH)
    k = pop(t, WHO)                                                          # "kimdir": the thread grows out of the profile
    if k > 0:
        with FX(c, k, gx, TY, s0=0.9, blur=8, rise=-24, bounds=skia.Rect.MakeXYWH(gx - TW / 2 - 90, TY - 90, TW + 180, TH + 180)):
            thread(c, t, gx)
    # the AI arrives behind his falling picture, so the pieces drop in front of it; its name comes once the shards are gone
    k = pop(t, AI)
    if k > 0:
        with FX(c, k, RX, RY, bounds=B(RX, RY, 190, m=120)):
            dark_tile(c, "sparkles", RX, RY, 190, label="Sunʼiy intellekt", lit=prog(t, REPLY[0], 0.3), la=pop(t, AI + 0.2))
    # "biz": his own picture; "oʻzimiz" grey; "emas" it falls apart
    k = pop(t, BIZ)
    tt = t - FALL
    if k > 0 and tt <= 0:
        g = prog(t, NOT_US, 10 * FR)
        with FX(c, k, RX, RY, bounds=B(RX, RY, 170, m=110)):
            soft_shadow(c, RX - 80, RY - 80, 160, 160, 80, 0.4, 18, 10)
            draw_image(c, "avatar", RX - 80, RY - 80, 160, 160, grey=g)
            shadow_label(c, "Biz", RX, RY + 128, 30, 1.0, g)
    elif tt > 0:
        crumble(c, "avatar", RX, RY, 160, tt)
        shadow_label(c, "Biz", RX, RY + 128 + 300 * tt * tt, 30, 1 - prog(tt, 0.0, 0.14), 1.0)


PAGES += [(P1[0], P1[1], p1, False)]


# ================================================================ face: which AI?
def fo_question(c, t):
    """the Sunʼiy intellekt tile comes back beside his head on "oʻsha sunʼiy intellekt"; a blue "?" lands on "qanaqa" """
    k = pop(t, Q_TILE)
    if k <= 0:
        return
    cx, cy = 1560, 300
    with FX(c, k, cx, cy, bounds=B(cx, cy, 190, m=130)):
        dark_tile(c, "sparkles", cx, cy, 180)
        shadow_label(c, "Sunʼiy intellekt", cx, cy + 136, 30, 1.0)
        kq = pop(t, Q_MARK)
        if kq > 0:
            qx, qy = cx + 72, cy - 72
            with FX(c, kq, qx, qy, s0=0.5, blur=4, bounds=B(qx, qy, 80, m=30)):
                c.drawCircle(qx, qy, 37, paint((14, 15, 20)))
                c.drawCircle(qx, qy, 32, paint(BLUE_BTN))
                ctext(c, "?", qx, qy + 15, 42, (8, 20, 34), 1, 700)


# ================================================================ the frame (cldinst1)
def face_overlays(c, t):
    for cap in CAPS:
        cap.draw(c, t)
    fo_question(c, t)


def face_dim(t):
    d = 0.0
    for a, b in PUNCH:
        if a <= t < b:
            d = 0.2
    return d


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
    """his footage into out: punched in on caption segments, blurred and darkened around the pages (dy in 1080p units)"""
    punch = any(a <= t < b for a, b in PUNCH)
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
    if punch or abs(dy) > 0.01 or f > 1:
        kd = 1 + 2.2 * abs(dy) / VH              # drifting: grow a touch so no edge shows
        kp = PUNCH_S if punch else 1.0
        px, py = PUNCH_AT[0] * W, PUNCH_AT[1] * H
        k = kd * kp
        bx = (W / 2) * (1 - kd) + kd * px * (1 - kp)
        by = dy * S + (H / 2) * (1 - kd) + kd * py * (1 - kp)
        box = (-bx / k / f, -by / k / f, (W - bx) / k / f, (H - by) / k / f)
        im = Image.frombuffer("RGBX", (src.shape[1], src.shape[0]), src, "raw", "RGBX", 0, 1)
        out[:] = np.asarray(im.resize((W, H), Image.BILINEAR, box=box))
    else:
        out[:] = frame
    d = 1 - (1 - dim) * (1 - face_dim(t))
    if d > 0.003:
        lut = (np.arange(256) * (1 - d)).astype(np.uint8)
        np.take(lut, out, out=out)
    np_lower_dim(out, max(cap.alpha(t) for cap in CAPS))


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
    if any(a <= t < b for a, b in PUNCH) or any(cap.t_in - 0.45 <= t < cap.t_out + 0.45 for cap in CAPS):
        return False
    return True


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
