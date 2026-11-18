"""3clvid (sources/clvid/3clvid.mp4, 14.48 s, 3840x2160 29.97 fps). "How it's made: Claude writes it as code, watches it in the browser, fixes it."

He asks on camera beside 2clvid's video card; then one B-roll on 1clvid's stage from 2.94 to the end: the card flips into the code
window, the camera whips to the browser, a critter checks the frames, two problems get marked, the camera pulls back and a ring
closes between the windows, ready for 4clvid's "looping". No use of the real monitor (the user's call on 2clvid).

Plays the user's reels from 1clvid (sources/clvid/shorts/, muted): mid on the card and in the browser, left and right fanned behind it
at the start. The browser's bad frame is staged from mid at 11.6 s in prep.py: caption pushed off the frame, critter gone grey.
render_v1.py is the first version, with the drawn sunrise. CRITTERS=0 renders the version without the pixel critters.

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4
"""
import math
import os
import re
import subprocess
import sys

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/clvid/3clvid.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 3840, 2160
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 434
END = NFRAMES / FPS
SHUTTER = 0.5
CRITTERS = os.environ.get("CRITTERS", "1") != "0"

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
CARD_IN = 0.38         # "video"        the card rises right of his head
QM = 0.93              # "yaratiladi"   orange "?" on it
PUSH = 2.92            # silent gap after "beraman": footage out left, stage in, card glides to centre
PUSH_LEN = 0.38
FLIP = 3.85            # "kod"          the card flips to its code side
FLIP_LEN = 0.50
WIDEN = 4.28           # the code side opens into the full window
WIDEN_LEN = 0.40
LAPTOP = 4.57          # "yozadi"       the laptop critter
TYPE_KEYS = [(4.40, 0.0), (4.98, 0.30), (5.36, 0.34), (6.28, 1.0)]   # share of the code typed: slow on the words, fast on "yozganidan"
CODE_OK = 6.30         # "yozganidan"   done: tick
WHIP = 6.72            # "brauzerga"    whip-pan right to the browser
WHIP_LEN = 0.32
URL_TYPE = (6.94, 7.27)
LOAD = 7.30            # "oʻtib"        enter: progress line, the page appears
PLAY = 7.81            # "videoni"      the video starts
DETECT = 8.19          # "koʻradi"      the detective critter
CAPS = [8.96, 9.30, 9.62, 9.94, 10.26]   # "videoni koʻrgandan soʻng" frames drop into the strip
STOP = 10.58           # the critter walks back to the player
ZOOM = 10.50           # the camera pushes onto the player
ZOOM_LEN = 0.38
XATO = 10.87           # "xatolari"     red mark
YOQ = 11.89            # "yoqmidigan"   amber mark
SHAKE = 11.92          # the critter shakes its head
PULL = 13.03           # "boʻlsa"       pull back to both windows
PULL_LEN = 0.50
WIZ_IN = 13.25         # the wizard, as the camera settles
ZAP = 13.40            # "ana"          spark from the wand to the code
ZAP_LEN = 0.35
ROW_FIX = 13.77        # "ustida"       the two code lines turn green
RING_IN = 13.59        # "oʻshani"      the arrow leaves the code window over the top
FIX = 14.04            # "ishlaydi"     it reaches the browser: the video snaps right
RING_DONE = 14.40      # the ring closes back at the code window

MOVES = [
    (CARD_IN, CARD_IN + 0.5, 8), (QM, QM + 0.3, 4), (PUSH, PUSH + PUSH_LEN, 14), (FLIP, FLIP + FLIP_LEN, 8),
    (WIDEN, WIDEN + WIDEN_LEN, 8), (LAPTOP, LAPTOP + 0.3, 4), (WHIP, WHIP + WHIP_LEN, 24), (LOAD, LOAD + 0.3, 4), (DETECT, DETECT + 0.3, 4),
    *[(t, t + 0.3, 5) for t in CAPS], (ZOOM, ZOOM + ZOOM_LEN, 10), (PULL, PULL + PULL_LEN, 14), (WIZ_IN, WIZ_IN + 0.3, 4), (FIX, FIX + 0.36, 5),
]
SFX = [  # (time, kind, peak dB, pan)
    (CARD_IN + 0.04, "pop", -28, 0.5), (QM + 0.03, "pop", -28, 0.5), (PUSH + 0.05, "swish", -28, 0.0), (FLIP + 0.1, "swish", -30, 0.0),
    (CODE_OK, "tick", -28, 0.0), (WHIP + 0.06, "swish", -28, 0.3), (LOAD, "click", -26, 0.0), (DETECT + 0.03, "pop", -28, 0.3),
    (XATO + 0.03, "thump", -26, -0.2), (YOQ + 0.03, "pop", -28, -0.2), (PULL + 0.05, "swish", -30, 0.0), (FIX, "ding", -28, 0.4),
]

# ---------------------------------------------------------------- palette (Claude's own paper, ink and accent)
CREAM, CREAM_2, WHITE = (250, 249, 245), (240, 238, 230), (255, 255, 255)
INK, GREY, HAIR = (20, 20, 19), (115, 112, 104), (222, 219, 210)
ACCENT = (217, 119, 87)
RED, GREEN, AMBER = (222, 52, 44), (34, 158, 88), (232, 150, 30)
TERM, TERM_RIM, TERM_TXT, TERM_DIM, TERM_STR = (34, 31, 28), (98, 92, 84), (236, 232, 224), (140, 134, 124), (150, 205, 150)
PIX_YEL = (250, 200, 64)

# ---------------------------------------------------------------- layout (world px; at zoom 1 on the code window, world = frame)
CARD_W, CARD_H = 697, 1240          # 2clvid's card
CARD_X, CARD_Y = 3140, 720          # beside his head
WW, WH = 2720, 1560                 # both windows
CY = 1000
CODE_X, BROWSER_X = 1920, 5420
CARD2_W = WH * 9 / 16               # the card on the stage is exactly as tall as the window it opens into
BAR = 130
PL_X, PL_Y, PL_W, PL_H = 120, 205, 720, 1280      # player, inside the browser window
TH_W, TH_H, TH_Y = 290, 516, 205                  # filmstrip
TH_X = [970 + i * 337.5 for i in range(5)]
FEET_Y = 1530
BOB_H = 600
BOB_REST = 1300                     # after the walk: back beside the player, looking at it
RING_RX, RING_RY = 1750, 1150
MID_X = (CODE_X + BROWSER_X) / 2
ZOOM_Z, ZOOM_X = 1.24, 5250
PULL_Z = 0.54
WIZ_H, WIZ_X, WIZ_FEET = 660, MID_X, 1420
WAND_TIP = (0.899, 0.354)           # the star on the wand, as a fraction of the sprite
FACE_W, FACE_H = 720, 1280          # the reels
CAP_T = [1.5, 4.0, 5.5, 9.7, 11.6]  # where in the reel each grab lands; the last is the bad frame (prep.py)
CAPTION_XY = (207, 134)             # its caption, where the reel has it
CAPTION_BAD_X = 530                 # pushed off the right edge
FAN_DX, FAN_ROT, FAN_S = 225, 9.0, 0.88
FAN_T = {"left": 8.0, "right": 12.0}      # bright moments of the two reels

TF = {k: skia.Typeface.MakeFromFile(f"{SP}/fonts/{v}.ttf") for k, v in {
    "ui": "Inter-Regular", "uisb": "Inter-SemiBold", "bold": "InterDisplay-Bold", "xb": "InterDisplay-ExtraBold",
    "serif": "SourceSerif4-Display"}.items()}
TF["mono"] = skia.Typeface.MakeFromFile("/System/Library/Fonts/SFNSMono.ttf")
NEAREST = skia.SamplingOptions(skia.FilterMode.kNearest)
LINEAR = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
_FONTS, _IMGS, _SURF = {}, {}, {}


# ---------------------------------------------------------------- easing + paint
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lerp(a, b, k):
    return a + (b - a) * k


def mix(a, b, k):
    return tuple(int(lerp(x, y, k)) for x, y in zip(a, b))


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease_in_out(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_out(x):
    return 1 - (1 - clamp(x)) ** 3


def ease_in(x):
    return clamp(x) ** 3


def ease_out_back(x, back=1.7):
    x = clamp(x)
    return 1 + (back + 1) * (x - 1) ** 3 + back * (x - 1) ** 2


def bump(t, t0, amp, dur=0.26):
    x = (t - t0) / dur
    return amp * math.sin(math.pi * x) if 0 <= x <= 1 else 0.0


def keys(t, pts):
    if t <= pts[0][0]:
        return pts[0][1]
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        if t < b:
            return lerp(va, vb, (t - a) / (b - a))
    return pts[-1][1]


def col(rgb, a=1.0):
    return skia.ColorSetARGB(int(255 * clamp(a)), *rgb)


def paint(rgb, a=1.0, **kw):
    return skia.Paint(Color=col(rgb, a), AntiAlias=True, **kw)


def stroke(rgb, w, a=1.0, **kw):
    kw.setdefault("StrokeCap", skia.Paint.kRound_Cap)
    kw.setdefault("StrokeJoin", skia.Paint.kRound_Join)
    return paint(rgb, a, Style=skia.Paint.kStroke_Style, StrokeWidth=w, **kw)


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


def soft_shadow(c, x, y, w, h, r, a=0.30, sigma=46, dy=22):
    p = paint((0, 0, 0), a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sigma))
    c.drawRRect(rrect(x, y + dy, w, h, r), p)


def font(kind, size):
    key = (kind, round(size, 2))
    if key not in _FONTS:
        f = skia.Font(TF[kind], size)
        f.setSubpixel(True)
        f.setHinting(skia.FontHinting.kNone)
        f.setLinearMetrics(True)
        _FONTS[key] = f
    return _FONTS[key]


def tw(s, kind, size):
    return font(kind, size).measureText(s)


def text(c, s, x, base, kind, size, rgb=INK, a=1.0):
    c.drawString(s, x, base, font(kind, size), paint(rgb, a))


def ctext(c, s, cx, base, kind, size, rgb=INK, a=1.0):
    text(c, s, cx - tw(s, kind, size) / 2, base, kind, size, rgb, a)


def image(name):
    if name not in _IMGS:
        arr = np.array(Image.open(f"{SP}/assets/{name}.png").convert("RGBA"))
        _IMGS[name] = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return _IMGS[name]


def draw_sprite(c, name, cx, cy, size, a=1.0, shadow=True):
    im = image(name)
    k = size / max(im.width(), im.height())
    w, h = im.width() * k, im.height() * k
    p = skia.Paint(AntiAlias=True, Alphaf=clamp(a))
    if shadow:
        p.setImageFilter(skia.ImageFilters.DropShadow(0, size * 0.025, size * 0.035, size * 0.035, col((0, 0, 0), 0.32)))
    c.drawImageRect(im, skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), LINEAR, p)


def popped(c, x, y, t, t0, fn, twist=-8.0, dur=0.30, t_out=None, out=0.22, spin_out=0.0):
    """a pop with a settling twist and an optional shrink-out; fn draws around the origin"""
    k = (t - t0) / dur
    if k <= 0 or (t_out is not None and t >= t_out + out):
        return
    s = lerp(0.45, 1.0, ease_out_back(k, 2.0))
    a = clamp(k / 0.28)
    rot = twist * (1 - ease_out(k))
    if t_out is not None and t > t_out:
        ko = (t - t_out) / out
        s *= 1 - ease_in(ko)
        a *= 1 - clamp((ko - 0.5) * 2)
        rot += spin_out * ease_in(ko)
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    fn(c)
    if a < 0.999:
        c.restore()
    c.restore()


def draw_on(c, path, pnt, k):
    if k <= 0:
        return
    if k < 1:
        total = 0.0
        m = skia.PathMeasure(path, False)
        while True:
            total += m.getLength()
            if not m.nextContour():
                break
        pnt.setPathEffect(skia.DashPathEffect.Make([total * k, total + 10], 0))
    c.drawPath(path, pnt)


def tick(c, cx, cy, r, rgb, k=1.0, w=None):
    p = skia.Path()
    p.moveTo(cx - r * 0.5, cy + r * 0.02)
    p.lineTo(cx - r * 0.12, cy + r * 0.4)
    p.lineTo(cx + r * 0.55, cy - r * 0.38)
    draw_on(c, p, stroke(rgb, w or r * 0.24), k)


def badge(c, x, y, r, t, t0, rgb=GREEN):
    """a stamp: disc with a white tick, 1.7 -> 1 then a small pulse"""
    k = clamp((t - t0) / 0.14)
    if k <= 0:
        return
    s = lerp(1.7, 1.0, ease_in(k)) + bump(t, t0 + 0.14, 0.06, 0.2)
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.saveLayerAlpha(None, int(255 * smooth(k * 2)))
    c.drawCircle(0, 6, r, paint((0, 0, 0), 0.25, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * 0.2)))
    c.drawCircle(0, 0, r, paint(rgb))
    tick(c, 0, 0, r, WHITE, clamp((t - t0 - 0.06) / 0.14))
    c.restore()
    c.restore()


# ---------------------------------------------------------------- the video (STAND-IN until the user's real video arrives)
def fix_k(t):
    return ease_in_out((t - FIX) / 0.34)


class Clip:
    """one reel; frames are read in order, a jump restarts the decoder (1clvid's)"""

    def __init__(self, name):
        self.path = f"{ROOT}/sources/clvid/shorts/{name}.mp4"
        self.proc, self.idx, self.img = None, -1, None

    def start(self, idx):
        if self.proc:
            self.proc.kill()
        self.proc = subprocess.Popen(
            [FFMPEG, "-v", "error", "-ss", f"{idx / FPS:.4f}", "-i", self.path, "-an",
             "-vf", f"fps={FPS_STR},scale={FACE_W}:{FACE_H}:flags=lanczos,format=rgba",
             "-f", "rawvideo", "-pix_fmt", "rgba", "-"], stdout=subprocess.PIPE, bufsize=FACE_W * FACE_H * 4)
        self.idx = idx - 1

    def get(self, tau):
        idx = int(max(0.0, tau) * FPS + 1e-6)
        if idx != self.idx:
            if self.proc is None or idx < self.idx or idx > self.idx + 30:
                self.start(idx)
            while self.idx < idx:
                raw = self.proc.stdout.read(FACE_W * FACE_H * 4)
                self.idx += 1
            self.img = skia.Image.fromarray(np.frombuffer(raw, np.uint8).reshape(FACE_H, FACE_W, 4).copy(), colorType=skia.kRGBA_8888_ColorType)
        return self.img


CLIPS = {name: Clip(name) for name in ("mid", "left", "right")}
REEL_SAMPLING = skia.SamplingOptions(skia.FilterMode.kLinear)


def draw_reel(c, img, w, h):
    c.drawImageRect(img, skia.Rect.MakeWH(w, h), REEL_SAMPLING, skia.Paint(AntiAlias=True))


def draw_player(c, t):
    """what the browser's player shows: the reel, then the bad frame until it's fixed, then the reel again"""
    if t < CAPS[-1]:
        draw_reel(c, CLIPS["mid"].get(tau_at(t)), PL_W, PL_H)
        return
    k = fix_k(t)
    if k >= 1:
        draw_reel(c, CLIPS["mid"].get(CAP_T[-1] + t - FIX - 0.34), PL_W, PL_H)
        return
    draw_reel(c, image("bad_plate"), PL_W, PL_H)
    if k < 1:
        c.drawImageRect(image("bad_grey"), skia.Rect.MakeWH(PL_W, PL_H), REEL_SAMPLING, skia.Paint(Alphaf=1 - k, AntiAlias=True))
    cap = image("bad_caption")
    c.drawImage(cap, lerp(CAPTION_BAD_X, CAPTION_XY[0], k), CAPTION_XY[1], REEL_SAMPLING)


def draw_eye(c, s):
    p = skia.Path()
    p.moveTo(-s, 0)
    p.quadTo(0, -s * 1.15, s, 0)
    p.quadTo(0, s * 1.15, -s, 0)
    p.close()
    c.drawPath(p, stroke(WHITE, s * 0.19))
    c.drawCircle(0, 0, s * 0.3, paint(WHITE))


def view_pill(c, cx, cy):
    """1clvid's view counter, held at its landed value (a PLACEHOLDER like the views there)"""
    pw, ph = 330, 110
    c.drawRRect(rrect(cx - pw / 2, cy - ph / 2, pw, ph, ph / 2), paint((14, 13, 12), 0.88))
    c.save()
    c.translate(cx - pw / 2 + 62, cy)
    draw_eye(c, 28)
    c.restore()
    text(c, "1.0M", cx - pw / 2 + 112, cy + 25, "bold", 72, WHITE)


# ---------------------------------------------------------------- the code window
CODE = ['<canvas id="video"/>', "<script>", "function room(t) {", "  rain(t)", "  desk(t)", "}", "function claude(t) {", '  critter("claude", t)', "}",
        "function codex(t) {", '  critter("codex", t)', "}", "", "function scene(t) {", "  room(t)", "  claude(t)", "  codex(t)",
        '  caption("See, I would...", 530, 134)', '  claude.color = "#9a9fa8"', "}", "render(scene, 30)", "</script>"]
FIXED = {17: '  caption("See, I would...", 207, 134)', 18: '  claude.color = "#d97757"'}
TOKEN = re.compile(r'("[^"]*"|\bfunction\b|\brender\b)')
CODE_TOTAL = sum(len(s) for s in CODE)
CODE_SIZE, CODE_LH, CODE_TOP = 84, 124, 276
CODE_ROWS = 11


def code_scroll(t):
    n = CODE_TOTAL * keys(t, TYPE_KEYS)
    ln = 0.0
    for s in CODE:
        if n <= len(s):
            ln += n / max(1, len(s))
            break
        n -= len(s)
        ln += 1
    return max(0.0, ln - (CODE_ROWS - 1)), ln


def row_y(i, t):
    return CODE_TOP + (i - code_scroll(t)[0]) * CODE_LH


def draw_code(c, w, h, t, wide=1.0):
    c.drawRect(skia.Rect.MakeWH(w, h), paint(TERM))
    draw_sprite(c, "claude", 84, 76, 70, shadow=False)
    text(c, "Claude", 138, 98, "serif", 60, TERM_TXT)
    if wide > 0:
        s = "video.html"
        cw = tw(s, "mono", 46) + 70
        c.drawRRect(rrect(400, 36, cw, 80, 22), paint((52, 48, 44), wide))
        text(c, s, 435, 92, "mono", 46, TERM_TXT, wide)
    c.drawLine(0, 152, w, 152, stroke((62, 58, 53), 3))
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(0, 154, w, h - 154))
    n = int(CODE_TOTAL * keys(t, TYPE_KEYS))
    scroll, _ = code_scroll(t)
    caret = None
    for i, s in enumerate(CODE):
        y = CODE_TOP + (i - scroll) * CODE_LH
        shown = s[:max(0, n)]
        n -= len(s)
        if y < 100 or y > h + 80:
            continue
        # the two lines Claude goes back to: red when the camera pulls back, green once fixed
        if i in FIXED and t >= PULL:
            on = clamp((t - PULL - 0.2) / 0.2)
            g = smooth((t - ROW_FIX - (i - 17) * 0.09) / 0.12)
            c.drawRect(skia.Rect.MakeXYWH(0, y - 90, w, CODE_LH), paint(mix((120, 34, 30), (24, 92, 56), g), on))
            if g >= 0.5:
                shown = FIXED[i]
        x = 70
        for part in TOKEN.split(shown):
            if not part:
                continue
            rgb = TERM_STR if part.startswith('"') else ACCENT if TOKEN.fullmatch(part) else TERM_TXT
            text(c, part, x, y, "mono", CODE_SIZE, rgb)
            x += tw(part, "mono", CODE_SIZE)
        if shown and n <= 0 and caret is None:
            caret = (x, y)
    if caret is None:
        caret = (70, CODE_TOP)
    if t < CODE_OK:
        c.drawRect(skia.Rect.MakeXYWH(caret[0] + 6, caret[1] - 68, 42, 86), paint(ACCENT))
    c.restore()


# ---------------------------------------------------------------- the card: drawn flat, then placed by a homography
def card_surface(key, w, h, draw):
    if key not in _SURF:
        _SURF[key] = skia.Surface(int(w), int(h))
    s = _SURF[key]
    cc = s.getCanvas()
    cc.clear(skia.ColorTRANSPARENT)
    cc.save()
    cc.clipRRect(rrect(0, 0, w, h, 54), True)
    draw(cc)
    cc.restore()
    return s.makeImageSnapshot()


def flip_quad(cx, cy, w, h, theta, focal=3600.0):
    pts = []
    for x, y in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)):
        xr, z = x * math.cos(theta), x * math.sin(theta)
        s = focal / (focal + z)
        pts.append(skia.Point(cx + xr * s, cy + y * s))
    return pts


def draw_card(c, t):
    """the card -> the code window, one object from 0.38 to the end"""
    k = (t - CARD_IN) / 0.50
    if k <= 0:
        return
    g = ease_in_out((t - PUSH) / PUSH_LEN)
    cx = lerp(CARD_X, CODE_X, g)
    cy = lerp(CARD_Y, CY, g) + (1 - ease_out_back(k, 0.8)) * 1700
    h = lerp(CARD_H, WH, g)
    w = h * 9 / 16
    if t < FLIP + FLIP_LEN:
        theta = math.pi * ease_in_out((t - FLIP) / FLIP_LEN)
        quad = flip_quad(cx, cy, w, h, theta)
        ww = abs(quad[1].x() - quad[0].x())
        soft_shadow(c, cx - ww / 2, cy - h / 2, ww, h, 54 * ww / w, a=0.42, sigma=70, dy=30)
        if math.cos(theta) < 0:
            sw, sh = CARD2_W, WH

            def back(cc):
                draw_code(cc, sw, sh, t, 0.0)
                cc.drawRRect(rrect(0, 0, sw, sh, 54), stroke(TERM_RIM, 5))
            img = card_surface("back", sw, sh, back)
            quad = [quad[1], quad[0], quad[3], quad[2]]
        else:
            sw, sh = CARD_W, CARD_H

            def front(cc):
                draw_reel(cc, CLIPS["mid"].get(t - CARD_IN), CARD_W, CARD_H)
                view_pill(cc, CARD_W / 2, CARD_H - 110)
                cc.drawRRect(rrect(0, 0, CARD_W, CARD_H, 54), stroke(WHITE, 4, 0.16))
            img = card_surface("front", sw, sh, front)
        m = skia.Matrix()
        if m.setPolyToPoly([skia.Point(0, 0), skia.Point(sw, 0), skia.Point(sw, sh), skia.Point(0, sh)], quad):
            c.save()
            c.concat(m)
            c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True))
            c.restore()
        popped(c, cx, cy - h * 0.03, t, QM, lambda cc: draw_qm(cc, h / CARD_H), twist=-22, t_out=PUSH, out=0.24, spin_out=140)
        return
    wk = ease_in_out((t - WIDEN) / WIDEN_LEN)
    w = lerp(CARD2_W, WW, wk)
    x, y = CODE_X - w / 2, CY - WH / 2
    soft_shadow(c, x, y, w, WH, 54, a=0.42, sigma=70, dy=30)
    c.save()
    c.translate(x, y)
    c.save()
    c.clipRRect(rrect(0, 0, w, WH, 54), True)
    draw_code(c, w, WH, t, clamp((wk - 0.5) * 2))
    c.restore()
    c.drawRRect(rrect(0, 0, w, WH, 54), stroke(TERM_RIM, 5))
    badge(c, w - 26, 26, 112, t, CODE_OK)
    c.restore()


def draw_fan(c, t):
    """the other two reels, fanned behind the card; they tuck in behind it as the stage comes up"""
    k = (t - CARD_IN - 0.08) / 0.50
    if k <= 0 or t > PUSH + 0.22:
        return
    g = ease_in_out((t - PUSH) / PUSH_LEN)
    out = ease_in((t - PUSH) / 0.22)
    cx = lerp(CARD_X, CODE_X, g)
    cy = lerp(CARD_Y, CY, g) + (1 - ease_out_back(k, 0.8)) * 1700
    for name, side in (("left", -1), ("right", 1)):
        c.save()
        c.translate(cx + side * FAN_DX * (1 - out), cy + 24)
        c.rotate(side * FAN_ROT * (1 - out))
        c.scale(FAN_S, FAN_S)
        c.translate(-CARD_W / 2, -CARD_H / 2)
        c.saveLayerAlpha(None, int(255 * (1 - out)))
        soft_shadow(c, 0, 0, CARD_W, CARD_H, 54, a=0.40, sigma=60, dy=26)
        c.save()
        c.clipRRect(rrect(0, 0, CARD_W, CARD_H, 54), True)
        draw_reel(c, CLIPS[name].get(FAN_T[name] + t - CARD_IN), CARD_W, CARD_H)
        c.drawRect(skia.Rect.MakeWH(CARD_W, CARD_H), paint((8, 7, 6), 0.10))
        c.restore()
        c.drawRRect(rrect(0, 0, CARD_W, CARD_H, 54), stroke(WHITE, 4, 0.16))
        c.restore()
        c.restore()


def draw_qm(c, s):
    r = 190 * s
    c.drawCircle(0, 14, r, paint((0, 0, 0), 0.25, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 34)))
    c.drawCircle(0, 0, r, paint(ACCENT))
    ctext(c, "?", 0, 104 * s, "xb", 290 * s, WHITE)


# ---------------------------------------------------------------- critters
def critter(c, name, x, feet, h, flip=1.0, rot=0.0, sq=1.0):
    img = image(name)
    w = h * img.width() / img.height()
    c.save()
    c.translate(x, feet)
    c.rotate(rot)
    c.scale(flip * (2 - sq), sq)
    c.drawImageRect(img, skia.Rect.MakeXYWH(-w / 2, -h, w, h), NEAREST,
                    skia.Paint(ImageFilter=skia.ImageFilters.DropShadow(0, 14, 18, 18, col((0, 0, 0), 0.40))))
    c.restore()


def draw_laptop(c, t):
    if not CRITTERS or t < LAPTOP or t > WHIP + WHIP_LEN:
        return
    s = ease_out_back((t - LAPTOP) / 0.30, 2.0)
    typing = 6 * math.sin(t * 34) if t < CODE_OK else 0.0
    critter(c, "laptop", CODE_X + WW / 2 + 90, 1880 + (1 - s) * 460 + typing * 0.4, 400, sq=1 + bump(t, CODE_OK, 0.06))


def pix_star(c, x, y, s, rgb, a=1.0):
    x, y = round(x / s) * s, round(y / s) * s
    for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)):
        c.drawRect(skia.Rect.MakeXYWH(x + dx * s - s / 2, y + dy * s - s / 2, s, s), paint(rgb, a))


def wand_point():
    img = image("wizard")
    w = WIZ_H * img.width() / img.height()
    return WIZ_X - w * (WAND_TIP[0] - 0.5), WIZ_FEET - WIZ_H * (1 - WAND_TIP[1])


def draw_wizard(c, t):
    if not CRITTERS or t < WIZ_IN:
        return
    s = ease_out_back((t - WIZ_IN) / 0.28, 2.0)
    c.save()
    c.translate(WIZ_X, WIZ_FEET)
    c.scale(s, s)
    c.translate(-WIZ_X, -WIZ_FEET)
    rot = keys(t, [(ZAP - 0.08, 0), (ZAP, 6), (ZAP + 0.08, -7), (ZAP + 0.26, 0)])
    hop = 46 * math.sin(math.pi * clamp((t - FIX) / 0.3))
    critter(c, "wizard", WIZ_X, WIZ_FEET - hop, WIZ_H, flip=-1.0, rot=rot)
    c.restore()


def draw_spark(c, t):
    p1 = (CODE_X + WW / 2 - 700, CY - WH / 2 + row_y(17.5, t) - 20)
    p0 = wand_point() if CRITTERS else (BROWSER_X - WW / 2 + PL_X + PL_W * 0.75, CY - WH / 2 + PL_Y + 190)
    if t < ZAP:
        return
    mid = ((p0[0] + p1[0]) / 2, min(p0[1], p1[1]) - 240)
    if t < ZAP + ZAP_LEN:
        k = ease_in_out((t - ZAP) / ZAP_LEN)
        for j in range(7, -1, -1):
            u = clamp(k - j * 0.06)
            x = (1 - u) ** 2 * p0[0] + 2 * u * (1 - u) * mid[0] + u * u * p1[0]
            y = (1 - u) ** 2 * p0[1] + 2 * u * (1 - u) * mid[1] + u * u * p1[1]
            pix_star(c, x, y, 26 if j == 0 else 20, PIX_YEL, (1 - j / 8) * (1.0 if j == 0 else 0.6))
    u = (t - ZAP - ZAP_LEN) / 0.36
    if 0 <= u < 1:
        for j in range(10):
            ang = j * math.pi / 5 + 0.3
            d = 70 + 230 * ease_out(u)
            s = 22
            x, y = p1[0] + d * math.cos(ang), p1[1] + d * math.sin(ang)
            c.drawRect(skia.Rect.MakeXYWH(round(x / s) * s, round(y / s) * s, s, s), paint(PIX_YEL if j % 2 else WHITE, 1 - u))


# ---------------------------------------------------------------- the browser
URL = "localhost:3000/video.html"


def tau_at(t):
    """it plays from the top, then each grab seeks further into the reel"""
    if t < CAPS[0]:
        return max(0.0, t - PLAY)
    for i in range(len(CAPS) - 1):
        if t < CAPS[i + 1]:
            return CAP_T[i] + t - CAPS[i]
    return CAP_T[-1]


def thumb_slot(i):
    return TH_X[i], TH_Y


def bob_x(t):
    """the critter walks along the strip, one hop per frame"""
    x = TH_X[0] + TH_W / 2 + 40
    for i in range(1, 5):
        x = lerp(x, TH_X[i] + TH_W / 2, ease_in_out((t - CAPS[i]) / 0.22))
    return lerp(x, BOB_REST, ease_in_out((t - STOP) / 0.30))


def draw_lens(c, x, y, r):
    """the fallback for CRITTERS=0"""
    a = math.radians(45)
    c.drawLine(x + r * math.cos(a), y + r * math.sin(a), x + r * 2 * math.cos(a), y + r * 2 * math.sin(a), stroke(INK, r * 0.28))
    c.drawCircle(x, y, r, paint(WHITE, 0.25))
    c.drawCircle(x, y, r, stroke(INK, r * 0.16))


def draw_detective(c, t):
    if t < DETECT:
        return
    s = ease_out_back((t - DETECT) / 0.30, 2.0)
    x = bob_x(t)
    if not CRITTERS:
        c.save()
        c.translate(x, 900)
        c.scale(s, s)
        draw_lens(c, 0, 0, 120)
        c.restore()
        return
    hop = 0.0
    for i in range(1, 5):
        hop += 70 * math.sin(math.pi * clamp((t - CAPS[i]) / 0.22))
    hop += 90 * math.sin(math.pi * clamp((t - STOP) / 0.30))
    flip, rot = (1.0 if t < STOP + 0.15 else -1.0), 0.0
    u = (t - SHAKE) / 0.72
    if 0 <= u < 1:                       # "oʻziga yoqmidigan": it shakes its head
        flip = -1.0 if int(u * 6) % 2 == 0 else 1.0
    if t >= FIX:
        hop += 60 * math.sin(math.pi * clamp((t - FIX) / 0.3))
    c.save()
    c.translate(x, FEET_Y)
    c.scale(s, s)
    c.translate(-x, -FEET_Y)
    critter(c, "detective", x, FEET_Y - hop, BOB_H, flip=flip, rot=rot)
    c.restore()


def draw_mark(c, x, y, w, h, rgb, label, t, t0, dash=False):
    k = clamp((t - t0) / 0.14)
    if k <= 0:
        return
    out = smooth((t - FIX) / 0.26)
    if out >= 1:
        return
    s = lerp(1.3, 1.0, ease_in(k))
    cx, cy = x + w / 2, y + h / 2
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.translate(-cx, -cy)
    c.saveLayerAlpha(None, int(255 * smooth(k * 2) * (1 - out)))
    rgb2 = mix(rgb, GREEN, smooth((t - FIX) / 0.1))
    pnt = stroke(rgb2, 15)
    if dash:
        pnt.setPathEffect(skia.DashPathEffect.Make([44, 30], 0))
    c.drawRRect(rrect(x, y, w, h, 26), pnt)
    pw = tw(label, "bold", 62) + 66
    px = clamp(x, -20, PL_W + 40 - pw)
    c.drawRRect(rrect(px, y - 112, pw, 96, 30), paint(rgb2))
    ctext(c, label, px + pw / 2, y - 42, "bold", 62, WHITE)
    c.restore()
    c.restore()


def draw_browser(c, t):
    if t < WHIP - 0.05:
        return
    x0, y0 = BROWSER_X - WW / 2, CY - WH / 2
    c.save()
    c.translate(x0, y0)
    soft_shadow(c, 0, 0, WW, WH, 54, a=0.42, sigma=70, dy=30)
    c.save()
    c.clipRRect(rrect(0, 0, WW, WH, 54), True)
    c.drawRect(skia.Rect.MakeWH(WW, WH), paint(CREAM))
    c.drawRect(skia.Rect.MakeWH(WW, BAR), paint(CREAM_2))
    for i, rgb in enumerate(((236, 106, 94), (245, 191, 79), (98, 197, 84))):
        c.drawCircle(70 + i * 62, BAR / 2, 21, paint(rgb))
    c.drawRRect(rrect(300, 26, WW - 600, 78, 39), paint(WHITE))
    n = int(len(URL) * clamp((t - URL_TYPE[0]) / (URL_TYPE[1] - URL_TYPE[0])))
    text(c, URL[:n], 346, 84, "ui", 50, INK)
    if t < LOAD and n < len(URL):
        c.drawRect(skia.Rect.MakeXYWH(350 + tw(URL[:n], "ui", 50), 40, 6, 52), paint(ACCENT))
    if LOAD <= t < LOAD + 0.46:
        p = ease_out((t - LOAD) / 0.30)
        c.drawRect(skia.Rect.MakeXYWH(0, BAR - 8, WW * p, 8), paint(ACCENT, 1 - clamp((t - LOAD - 0.30) / 0.16)))
    page = smooth((t - LOAD - 0.12) / 0.2)
    if page < 1:
        c.drawRRect(rrect(PL_X, PL_Y, PL_W, PL_H, 40), paint(CREAM_2))
    if page > 0:
        c.save()
        c.clipRRect(rrect(PL_X, PL_Y, PL_W, PL_H, 40), True)
        c.translate(PL_X, PL_Y)
        c.saveLayerAlpha(None, int(255 * page))
        draw_player(c, t)
        for t0 in CAPS:                  # each grab flashes the player
            fl = (t - t0) / 0.10
            if 0 <= fl < 1:
                c.drawRect(skia.Rect.MakeWH(PL_W, PL_H), paint(WHITE, 0.55 * (1 - fl)))
        q = (t - PLAY) / 0.40            # the play icon as it starts
        if 0 <= q < 1:
            r = lerp(110, 180, ease_out(q))
            c.drawCircle(PL_W / 2, PL_H / 2, r, paint((14, 13, 12), 0.6 * (1 - q)))
            tri = skia.Path()
            a = r * 0.42
            tri.moveTo(PL_W / 2 - a * 0.7, PL_H / 2 - a).lineTo(PL_W / 2 + a, PL_H / 2).lineTo(PL_W / 2 - a * 0.7, PL_H / 2 + a).close()
            c.drawPath(tri, paint(WHITE, 1 - q))
        c.drawRect(skia.Rect.MakeXYWH(0, PL_H - 14, PL_W, 14), paint((255, 255, 255), 0.45))
        c.drawRect(skia.Rect.MakeXYWH(0, PL_H - 14, PL_W * (clamp((t - PLAY) / (CAPS[-1] - PLAY)) * 0.8 + 0.2 * fix_k(t)), 14), paint(ACCENT))
        c.restore()
        c.restore()
    for i, t0 in enumerate(CAPS):        # empty slots, then the grabbed frames
        tx, ty = thumb_slot(i)
        if t >= LOAD + 0.3:
            c.drawRRect(rrect(tx, ty, TH_W, TH_H, 22), paint(CREAM_2, smooth((t - LOAD - 0.3) / 0.2)))
    for i, t0 in enumerate(CAPS):
        k = (t - t0) / 0.28
        if k <= 0:
            continue
        g = ease_out(k)
        tx, ty = thumb_slot(i)
        fx, fy, fw = lerp(PL_X, tx, g), lerp(PL_Y, ty, g), lerp(PL_W, TH_W, g)
        fh = fw * 16 / 9
        c.save()
        c.clipRRect(rrect(fx, fy, fw, fh, 22), True)
        c.translate(fx, fy)
        c.scale(fw / FACE_W, fw / FACE_W)
        draw_reel(c, image(f"thumb_{i}"), FACE_W, FACE_H)
        c.restore()
        if i == len(CAPS) - 1 and t >= XATO:
            c.drawRRect(rrect(tx, ty, TH_W, TH_H, 22), stroke(mix(RED, GREEN, smooth((t - FIX) / 0.1)), 12))
        elif t < CAPS[min(i + 1, 4)] and k >= 1:
            c.drawRRect(rrect(tx, ty, TH_W, TH_H, 22), stroke(ACCENT, 10))
    draw_detective(c, t)
    c.save()
    c.translate(PL_X, PL_Y)
    draw_mark(c, CAPTION_BAD_X - 22, CAPTION_XY[1] - 22, PL_W - CAPTION_BAD_X + 30, 116 + 44, RED, "xato", t, XATO)
    draw_mark(c, 112, 610, 496, 520, AMBER, "yoqmadi", t, YOQ, dash=True)
    c.restore()
    c.restore()
    if t >= FIX:
        badge(c, PL_X + PL_W, PL_Y, 120, t, FIX + 0.06)
    c.restore()


# ---------------------------------------------------------------- the ring
def ring_pt(u):
    """u: 0 at the code window's centre, clockwise (over the top first), 1 back at it"""
    a = math.pi + u * 2 * math.pi
    return MID_X + RING_RX * math.cos(a), CY + RING_RY * math.sin(a)


def ring_path(u0, u1, n=120):
    p = skia.Path()
    for i in range(n + 1):
        x, y = ring_pt(lerp(u0, u1, i / n))
        p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
    return p


def arrowhead(c, u, s, a=1.0):
    x, y = ring_pt(u)
    x2, y2 = ring_pt(u + 0.004)
    ang = math.degrees(math.atan2(y2 - y, x2 - x))
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    c.scale(s, s)
    p = skia.Path()
    p.moveTo(90, 0).lineTo(-60, -84).lineTo(-60, 84).close()
    c.drawPath(p, paint(ACCENT, a, StrokeJoin=skia.Paint.kRound_Join))
    c.restore()


def draw_ring(c, t):
    if t < RING_IN:
        return
    head = keys(t, [(RING_IN, 0.0), (FIX, 0.5), (RING_DONE, 1.0)])
    c.drawPath(ring_path(0.0, max(head, 0.001)), stroke(ACCENT, 42))
    for u0 in (0.25, 0.75):
        if head >= u0:
            arrowhead(c, u0, ease_out_back((head - u0) / 0.08, 2.0))
    if t >= FIX:                          # it keeps turning into 4clvid's "looping"
        for i in range(3):
            u = ((t - FIX) * 0.34 + i / 3) % 1
            if u <= head:
                c.drawCircle(*ring_pt(u), 15, paint(WHITE, 0.92))


# ---------------------------------------------------------------- frame
def cam(t):
    """-> zoom, world x at the frame's centre"""
    z, x = 1.0, CODE_X
    g = ease_in_out((t - WHIP) / WHIP_LEN)
    x = lerp(x, BROWSER_X, g)
    z *= 1 - 0.09 * math.sin(math.pi * clamp((t - WHIP) / WHIP_LEN))
    g = ease_in_out((t - ZOOM) / ZOOM_LEN)
    x, z = lerp(x, ZOOM_X, g), lerp(z, ZOOM_Z, g)
    g = ease_in_out((t - PULL) / PULL_LEN)
    x, z = lerp(x, MID_X, g), lerp(z, PULL_Z, g)
    return z * (1 + 0.005 * max(0.0, t - PUSH - PUSH_LEN)), x   # the stage never sits dead still


def scene(c, src, t):
    k = ease_in_out((t - PUSH) / PUSH_LEN)
    if k < 1:
        c.drawImage(src, -W * k, 0)
    if k > 0:
        c.drawImage(image("bg_dark"), W * (1 - k), 0)
    z, x = cam(t)
    c.save()
    c.translate(W / 2, CY)
    c.scale(z, z)
    c.translate(-x, -CY)
    draw_ring(c, t)
    draw_fan(c, t)
    draw_card(c, t)
    draw_laptop(c, t)
    draw_browser(c, t)
    draw_wizard(c, t)
    draw_spark(c, t)
    c.restore()


def blur_samples(t):
    return max([n for a, b, n in MOVES if a <= t < b], default=1)


def render_frame(frame, t, out):
    """frame: H x W x 4 uint8 source (None once the stage covers him); out: same-shape array written in place"""
    if t < CARD_IN:
        out[:] = frame
        return
    src = None
    if frame is not None:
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
    fi = int(round(t * FPS))
    frame = None
    if fi / FPS < PUSH + PUSH_LEN + 0.1:
        frame, fi = grab(t)
    out = np.zeros((H, W, 4), np.uint8)
    render_frame(frame, fi / FPS, out)
    return Image.fromarray(out).convert("RGB")


def preview(times):
    os.makedirs(f"{SP}/prev", exist_ok=True)
    tw_, th_ = 960, 540
    cols = 4
    rows = math.ceil(len(times) / cols)
    sheet = Image.new("RGB", (cols * tw_, rows * th_))
    for i, t in enumerate(times):
        sheet.paste(still(t).resize((tw_, th_), Image.LANCZOS), (i % cols * tw_, i // cols * th_))
    sheet.save(f"{SP}/prev/sheet{'' if CRITTERS else '_nocritters'}.jpg", quality=90)


def full(out_path):
    dec = subprocess.Popen(decode_cmd(), stdout=subprocess.PIPE, bufsize=W * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    out = np.zeros((H, W, 4), np.uint8)
    for i in range(NFRAMES):
        raw = dec.stdout.read(W * H * 4)
        if len(raw) < W * H * 4:
            print("source ended at frame", i)
            break
        frame = np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy()
        render_frame(frame, i / FPS, out)
        enc.stdin.write(out.tobytes())
        if i % 30 == 0:
            print(f"  frame {i}/{NFRAMES}", flush=True)
    dec.stdout.close()
    dec.wait()
    enc.stdin.close()
    enc.wait()
    print("frames", i + 1, "->", out_path)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "preview":
        preview([float(x) for x in sys.argv[2:]])
    elif cmd == "still":
        os.makedirs(f"{SP}/prev", exist_ok=True)
        still(float(sys.argv[2])).save(f"{SP}/prev/still_{sys.argv[2]}{'' if CRITTERS else '_nc'}.jpg", quality=92)
    elif cmd == "full":
        full(sys.argv[2])
