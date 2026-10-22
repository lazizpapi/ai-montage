"""cl1 montage (sources/clauds/cl1.mp4, 10.68 s, 3840x2160 29.97 fps): the AI dock -> "who's the best?" -> Jev AI.

D01   0.00-3.20  a liquid-glass dock (macOS style) slides up at the bottom centre with 7 AI apps. The one he names
                 magnifies: ChatGPT 0.16, Claude 0.78, Gemini 1.24. On "va yana boshqa sun'iy intellektlar" the four
                 others (Kimi, Perplexity, Grok, DeepSeek) lift one by one on the words and light up with a halo in
                 their colour while a light sheen runs across the glass.
D02   3.20-5.30  "bir-biridan kim oʻzarga jang qilishayotganda": the dock turns into a white Spotlight bar from the
                 right (icons go right to left, white wipes in from the right), then "Eng zoʻr sunʼiy intellekt
                 qaysi?" is typed into it, finishing on "qilishayotganda".
B01   5.30-end   green crumpled paper slides up over everything. The portrait slides up from the bottom to the left
                 ("mana bu birodar"); "Mabu brat / tomonidan" is hand-written (Excalifont, yellow) with a
                 yellow arrow to him. Jev AI's icon pops on the right on "yangi" (7.00); bold white "Jev" "AI" above it
                 on "Jeff AI" (9.78 / 10.20). Holds to the last frame.

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4  |  render.py info
"""
import math
import os
import subprocess
import sys

import numpy as np
import skia
from PIL import Image, ImageDraw, ImageFilter

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
SRC = f"{ROOT}/sources/clauds/cl1.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 3840, 2160
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 320
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds)
# words: ChatGPT 0.04 · Claude 0.82 · Gemini 1.28 · va 1.76 · yana 1.88 · boshqa 2.10 · sunʼiy 2.38 ·
#        intellektlar 2.62–3.16 · bir-biridan 3.32 · kim 3.90 · oʻzarga 4.08 · jang 4.46 · qilishayotganda 4.64–5.26 ·
#        mana 5.80 · bu 5.98 · birodar 6.11 · tomonidan 6.37–6.95 · yangi 7.03 · sunʼiy 7.37 · intellekt 7.65 ·
#        taqdim 8.03 · qilindi 8.39 · va 9.09 · uning 9.25 · nomi 9.47 · Jeff 9.81 · AI 10.23–10.49
# D01 · dock
DOCK_IN = (0.0, 0.30)            # slides up from below the frame
FOCUS = [(0, 0.16), (1, 0.78), (2, 1.24)]   # (icon, time): that icon magnifies, the previous one settles back
FOCUS_END = 1.78                 # Gemini settles ("va")
MAG = 1.75                       # magnified size / normal size
WAVE = [(3, 1.86), (4, 2.08), (5, 2.36), (6, 2.60)]   # the others lift + light up: "yana boshqa sunʼiy intellektlar"
SHEEN = (1.86, 2.95)             # a light band sweeps across the glass
# D02 · Spotlight
MORPH = (3.20, 3.66)             # dock -> bar
ICON_OUT0, ICON_OUT_STEP, ICON_OUT_DUR = 3.20, 0.035, 0.16    # icons leave right to left
WIPE = (3.26, 3.60)              # the white comes in from the right
LENS_IN = 3.54                   # magnifier glyph
TYPE_IN, TYPE_END = 3.76, 5.06   # "Eng zoʻr sunʼiy intellekt qaysi?" is typed
QUERY = "Eng zoʻr sunʼiy intellekt qaysi?"
# B01 · paper B-roll
PAPER = (5.30, 5.76)             # green paper slides up over the frame
PORTRAIT_IN = (5.68, 6.10)       # the portrait slides up into place, lands on "birodar"
HAND = [  # (line, [(word, start, end)]) — written on as he says them; the user's wording, verbatim (render 2)
    ("Mabu brat", [("Mabu", 5.80, 6.07), ("brat", 6.11, 6.36)]),          # said: "mana bu birodar"
    ("tomonidan", [("tomonidan", 6.37, 6.90)]),
]
ARROW = (6.14, 6.44)             # the arrow draws on towards him
JEV_POP = 7.00                   # "yangi"
TITLE = [("Jev", 9.78), ("AI", 10.20)]      # "Jeff AI"
CAM_PUSH = 0.010                 # B-roll camera push per second, about the bottom centre

# sounds (sfx.py): (time, kind, peak dB, pan -1..1)
SFX = [
    (FOCUS[0][1] + 0.04, "tick", -29, -0.25),
    (FOCUS[1][1] + 0.04, "tick", -29, -0.15),
    (FOCUS[2][1] + 0.04, "tick", -29, -0.05),
    (WAVE[0][1] + 0.02, "shimmer", -31, 0.25),
    (MORPH[0] + 0.10, "click", -30, 0.2),
    (PAPER[0] + 0.02, "swish", -30, 0.0),
    (JEV_POP + 0.06, "pop", -27, 0.6),
]

# ---------------------------------------------------------------- look
WHITE = (255, 255, 255)
YELLOW = (255, 212, 59)          # #ffd43b, Excalidraw yellow: handwriting, arrow
INK = (29, 29, 31)               # #1d1d1f, macOS text
LENS_GREY = (110, 110, 118)
CARET = (10, 132, 255)           # #0a84ff, macOS accent
GLOW = [None, None, None, (23, 131, 255), (40, 190, 180), (235, 240, 255), (77, 107, 254)]   # halo per icon

# dock geometry (px)
ICON, GAP, PAD, SEP_GAP = 236.0, 36.0, 36.0, 78.0
DOCK_H = ICON + 2 * PAD
DOCK_R = 106.0
DOCK_BOTTOM = H - 44.0
DOCK_CX = W / 2
SEP_AFTER = 2                    # separator between Gemini and the others
# Spotlight bar
BAR_W, BAR_H = 2640.0, 300.0
BAR_R = 110.0
BAR_CY = 1850.0
# glass
GLASS_BLUR = 16                  # px of frosting (4K)
RIM = 64.0                       # refraction band inside the edge
REFRACT = 70.0                   # max sample shift at the edge
BAND_Y0 = 1560                   # the glass only ever reads the frame below this line
# B-roll layout
PORT_H = 1500.0
PORT_CX = 860.0
PORT_BOTTOM = H + 34.0           # its bottom edge is ragged: tuck it under the frame
HAND_X, HAND_BASE, HAND_LEAD, HAND_SIZE = 1690.0, 540.0, 170.0, 150.0
ARROW_TAIL, ARROW_S = (1830.0, 780.0), 1.72
JEV_C, JEV_SIZE = (3200.0, 1460.0), 820.0
TITLE_BASE, TITLE_SIZE = 960.0, 300.0


# ---------------------------------------------------------------- helpers
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, t):
    return a + (b - a) * t


def prog(t, span):
    return clamp((t - span[0]) / (span[1] - span[0]))


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease_out_cubic(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_in_cubic(x):
    x = clamp(x)
    return x ** 3


def ease_in_out_cubic(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_out_back(x, s=1.70158):
    x = clamp(x)
    return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2


def paint(rgb, alpha=1.0, **kw):
    return skia.Paint(AntiAlias=True, Color4f=skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, alpha), **kw)


def shadow_paint(alpha, blur, rgb=(0, 0, 0)):
    return paint(rgb, alpha, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))


def stroke(rgb, w, alpha=1.0):
    return paint(rgb, alpha, Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                 StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


TF = {
    "U900": skia.Typeface.MakeFromFile(f"{SP}/fonts/Urbanist-900.ttf"),
    "SF": skia.Typeface.MakeFromFile("/System/Library/Fonts/SFNS.ttf"),
    "EX": skia.Typeface.MakeFromFile(f"{SP}/fonts/Excalifont-Regular.ttf"),
}


def font(name, size):
    f = skia.Font(TF[name], size)
    f.setSubpixel(True)
    f.setHinting(skia.FontHinting.kNone)
    f.setLinearMetrics(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


F_QUERY = font("SF", 150)
F_HAND = font("EX", HAND_SIZE)
F_TITLE = font("U900", TITLE_SIZE)

SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())


def load(name):
    arr = np.ascontiguousarray(np.array(Image.open(f"{SP}/assets/{name}").convert("RGBA")))
    img = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return img.withDefaultMipmaps()


ICONS = [load(f"ic_{n}.png") for n in ("chatgpt", "claude", "gemini", "kimi", "perplexity", "grok", "deepseek")]
BG = load("bg_paper.png")                  # 4224x2376: centred, margin for the push
BG_X, BG_Y = (W - BG.width()) / 2, (H - BG.height()) / 2
IMG_PORT = load("portrait.png")
IMG_ARROW = load("arrow.png")
IMG_JEV = load("jev.png")
ARROW_TAIL_SRC, ARROW_TIP_SRC = (292.0, 5.0), (2.0, 250.0)   # in arrow.png px


def with_alpha(c, alpha, fn):
    if alpha <= 0.002:
        return
    if alpha < 0.998:
        c.saveLayer(None, skia.Paint(Alphaf=alpha))
        fn()
        c.restore()
    else:
        fn()


# ---------------------------------------------------------------- D01 · dock state
def focus_amount(t, i):
    """0..1 magnification of icon i from the spoken-name focus"""
    amt = 0.0
    for k, (j, t0) in enumerate(FOCUS):
        t1 = FOCUS[k + 1][1] if k + 1 < len(FOCUS) else FOCUS_END
        if j != i or t < t0:
            continue
        up = ease_out_back((t - t0) / 0.26, 1.5)
        down = ease_in_out_cubic((t - t1) / 0.22)
        amt = max(amt, up * (1 - down))
    return amt


def wave_amount(t, i):
    """(lift 0..1, glow 0..1) for the 'other AI' icons"""
    for j, t0 in WAVE:
        if j != i or t < t0:
            continue
        u = t - t0
        lift = ease_out_back(u / 0.20, 2.0) * (1 - ease_in_out_cubic((u - 0.30) / 0.30))
        glow = smooth(u / 0.16) * (1 - 0.45 * smooth((u - 0.30) / 0.40))
        return lift, glow
    return 0.0, 0.0


def icon_out(t, i):
    """0..1 how far icon i has left during the morph (right to left)"""
    t0 = ICON_OUT0 + (len(ICONS) - 1 - i) * ICON_OUT_STEP
    return ease_in_cubic((t - t0) / ICON_OUT_DUR)


def dock_layout(t):
    """icons: list of (cx, bottom, size, alpha, glow, i); panel: (cx, cy, w, h, r)"""
    sizes, glows = [], []
    for i in range(len(ICONS)):
        m = 1 + (MAG - 1) * focus_amount(t, i)
        lift, glow = wave_amount(t, i)
        m += 0.24 * lift
        sizes.append(ICON * m)
        glows.append(glow)
    gaps = [SEP_GAP if i == SEP_AFTER else GAP for i in range(len(ICONS) - 1)]
    inner = sum(sizes) + sum(gaps)
    pw = inner + 2 * PAD
    k_in = ease_out_cubic(prog(t, DOCK_IN))
    dy = (1 - k_in) * (DOCK_H + 120)
    bottom = DOCK_BOTTOM + dy
    x = DOCK_CX - inner / 2
    icons = []
    for i, s in enumerate(sizes):
        lift_px = (s / ICON - 1) * 44
        icons.append((x + s / 2, bottom - PAD - lift_px, s, 1.0, glows[i], i))
        x += s + (gaps[i] if i < len(gaps) else 0)
    panel = (DOCK_CX, bottom - DOCK_H / 2, pw, DOCK_H, DOCK_R)
    return icons, panel, x


def sep_x(icons):
    a, b = icons[SEP_AFTER], icons[SEP_AFTER + 1]
    return (a[0] + a[2] / 2 + b[0] - b[2] / 2) / 2


def panel_at(t):
    """the glass shape: dock, morphing into the Spotlight bar"""
    _, dock, _ = dock_layout(min(t, MORPH[0]))
    k = ease_in_out_cubic(prog(t, MORPH))
    bar = (W / 2, BAR_CY, BAR_W, BAR_H, BAR_R)
    return tuple(lerp(a, b, k) for a, b in zip(dock, bar))


# ---------------------------------------------------------------- liquid glass (numpy)
def blurred_band(frame):
    band = Image.fromarray(np.ascontiguousarray(frame[BAND_Y0:, :, :3]))
    return np.asarray(band.filter(ImageFilter.GaussianBlur(GLASS_BLUR)), np.float32)


def bilinear(img, sx, sy):
    h, w = img.shape[:2]
    sx = np.clip(sx, 0, w - 1.001)
    sy = np.clip(sy, 0, h - 1.001)
    x0 = sx.astype(np.int32)
    y0 = sy.astype(np.int32)
    fx = (sx - x0)[..., None]
    fy = (sy - y0)[..., None]
    a = img[y0, x0]
    b = img[y0, x0 + 1]
    c = img[y0 + 1, x0]
    d = img[y0 + 1, x0 + 1]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def glass_patch(band, panel, t):
    """RGBA (premultiplied uint8) patch of the glass + its top-left, or None"""
    cx, cy, pw, ph, r = panel
    r = min(r, ph / 2, pw / 2)
    x0, x1 = int(math.floor(cx - pw / 2)) - 2, int(math.ceil(cx + pw / 2)) + 2
    y0, y1 = int(math.floor(cy - ph / 2)) - 2, int(math.ceil(cy + ph / 2)) + 2
    x0, x1 = max(x0, 0), min(x1, W)
    y0, y1 = max(y0, BAND_Y0), min(y1, H)
    if x1 <= x0 or y1 <= y0:
        return None
    px = np.arange(x0, x1, dtype=np.float32)[None, :] + 0.5
    py = np.arange(y0, y1, dtype=np.float32)[:, None] + 0.5
    dx, dy = px - cx, py - cy
    qx = np.abs(dx) - (pw / 2 - r)
    qy = np.abs(dy) - (ph / 2 - r)
    mqx, mqy = np.maximum(qx, 0), np.maximum(qy, 0)
    outside_len = np.sqrt(mqx ** 2 + mqy ** 2)
    d = outside_len + np.minimum(np.maximum(qx, qy), 0) - r          # signed distance, <0 inside
    alpha = np.clip(0.5 - d, 0, 1)
    # outward normal
    corner = (qx > 0) & (qy > 0)
    inv = 1 / np.maximum(outside_len, 1e-3)
    nx = np.where(corner, np.sign(dx) * mqx * inv, np.where(qx > qy, np.sign(dx), 0.0))
    ny = np.where(corner, np.sign(dy) * mqy * inv, np.where(qx > qy, 0.0, np.sign(dy)))
    u = np.maximum(-d, 0)                                              # depth inside
    rim = min(RIM, ph * 0.42)
    off = REFRACT * np.clip(1 - u / rim, 0, 1) ** 2.2
    sx = px + nx * off
    sy = py + ny * off - BAND_Y0
    col = bilinear(band, np.broadcast_to(sx, alpha.shape), np.broadcast_to(sy, alpha.shape))
    # glass body: a touch brighter and more saturated than what's behind it
    g = col.mean(axis=2, keepdims=True)
    col = g + (col - g) * 1.18
    col = col * 0.86 + 255 * 0.14
    # light: top-left key on the rim, a weaker kick on the opposite edge, a soft inner band, a top sheen
    lx, ly = -0.42, -0.91
    spec = np.clip(nx * lx + ny * ly, 0, 1)
    spec2 = np.clip(-(nx * lx + ny * ly), 0, 1)
    rim_a = np.exp(-u / 3.6) * (0.30 + 0.62 * spec + 0.32 * spec2)
    inner = np.exp(-u / 26) * 0.10 * (0.4 + spec)
    top = np.clip(1 - (py - (cy - ph / 2)) / (ph * 0.5), 0, 1) ** 2 * 0.07
    light = np.clip(rim_a + inner + top, 0, 1)
    # the moving sheen over the 'other' icons
    ks = prog(t, SHEEN)
    if 0 < ks < 1:
        sxp = lerp(cx - pw * 0.1, cx + pw / 2 + 120, ease_in_out_cubic(ks))
        band_d = (px - sxp) + 0.55 * (py - cy)
        light = np.clip(light + 0.22 * math.sin(math.pi * ks) * np.exp(-band_d ** 2 / (2 * 70 ** 2)), 0, 1)
    col = col + (255 - col) * light[..., None]
    # the Spotlight white, wiping in from the right
    kw = prog(t, WIPE)
    if kw > 0:
        xw = lerp(cx + pw / 2 + 60, cx - pw / 2 - 160, ease_in_out_cubic(kw))
        wf = 0.955 * np.clip((px - xw) / 120 + 0.5, 0, 1)
        wf = np.broadcast_to(wf, alpha.shape)[..., None]
        col = col * (1 - wf) + np.array([250, 250, 252], np.float32) * wf
        # keep a thin glass rim visible on the white
        col = col * (1 - 0.35 * rim_a[..., None] * wf) + np.array([200, 200, 210], np.float32) * (0.35 * rim_a[..., None] * wf)
    a = alpha[..., None]
    out = np.empty(alpha.shape + (4,), np.uint8)
    out[..., :3] = np.clip(col * a + 0.5, 0, 255)
    out[..., 3] = np.clip(alpha * 255 + 0.5, 0, 255)
    return out, x0, y0


def draw_glass(c, band, panel, t, shadow=0.28):
    cx, cy, pw, ph, r = panel
    r = min(r, ph / 2, pw / 2)
    if cy - ph / 2 >= H:
        return
    kw = prog(t, WIPE)
    # soft shadow under the glass (stronger once it is a white bar)
    sh = shadow + 0.10 * kw
    c.drawRRect(rrect(cx - pw / 2, cy - ph / 2 + 16, pw, ph, r), shadow_paint(sh, 30))
    res = glass_patch(band, panel, t)
    if res is None:
        return
    patch, x0, y0 = res
    img = skia.Image.fromarray(np.ascontiguousarray(patch), colorType=skia.kRGBA_8888_ColorType,
                               alphaType=skia.kPremul_AlphaType)
    c.drawImage(img, x0, y0)
    c.drawRRect(rrect(cx - pw / 2 - 1.5, cy - ph / 2 - 1.5, pw + 3, ph + 3, r + 1.5), stroke((0, 0, 0), 2.0, 0.10))


# ---------------------------------------------------------------- D01/D02 · draw
def draw_icon(c, img, cx, bottom, size, alpha=1.0, glow=0.0, glow_rgb=None):
    if size < 1 or alpha <= 0.002:
        return
    x, y = cx - size / 2, bottom - size
    if glow > 0.002 and glow_rgb is not None:
        c.drawRRect(rrect(x - size * 0.06, y - size * 0.06, size * 1.12, size * 1.12, size * 0.3),
                    shadow_paint(0.85 * glow * alpha, size * 0.17, glow_rgb))
    p = skia.Paint(AntiAlias=True, Alphaf=alpha)
    p.setImageFilter(skia.ImageFilters.DropShadow(0, size * 0.04, size * 0.05, size * 0.05,
                                                  skia.Color4f(0, 0, 0, 0.30)))
    c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, size, size), SMP, p)


def draw_dock(c, t, band):
    if t >= PAPER[1]:
        return
    panel = panel_at(t)
    draw_glass(c, band, panel, t)
    icons, _, _ = dock_layout(min(t, MORPH[0]))
    if t < MORPH[0] + ICON_OUT_STEP * len(ICONS) + ICON_OUT_DUR:
        # separator
        k_out = smooth(prog(t, (MORPH[0], MORPH[0] + 0.2)))
        sx = sep_x(icons)
        _, pcy, _, ph, _ = panel
        c.drawLine(sx, pcy - ph * 0.27, sx, pcy + ph * 0.27, stroke(WHITE, 4, 0.42 * (1 - k_out)))
        for cx, bottom, s, a, glow, i in icons:
            k = icon_out(t, i)
            if k >= 1:
                continue
            sc = 1 - k
            # shrink towards the icon's centre
            cy_mid = bottom - s / 2
            draw_icon(c, ICONS[i], cx, cy_mid + s * sc / 2, s * sc, a * (1 - smooth(k * 1.4)), glow * (1 - k), GLOW[i])
    draw_spotlight(c, t, panel)


def lens_glyph(c, x, y, s, alpha):
    c.drawCircle(x - s * 0.08, y - s * 0.08, s * 0.30, stroke(LENS_GREY, s * 0.095, alpha))
    c.drawLine(x + s * 0.14, y + s * 0.14, x + s * 0.36, y + s * 0.36, stroke(LENS_GREY, s * 0.11, alpha))


def typed_count(t):
    if t < TYPE_IN:
        return 0
    # uneven typing: a little hesitation at the word gaps, deterministic
    n = len(QUERY)
    weights = []
    rng = np.random.default_rng(11)
    for ch in QUERY:
        w = 1.0 + 0.35 * rng.random()
        if ch == " ":
            w += 0.9
        weights.append(w)
    cum = np.cumsum(weights) / sum(weights) * (TYPE_END - TYPE_IN) + TYPE_IN
    return int(np.searchsorted(cum, t, side="right"))


def draw_spotlight(c, t, panel):
    if t < LENS_IN:
        return
    cx, cy, pw, ph, r = panel
    x0 = cx - pw / 2
    a = smooth((t - LENS_IN) / 0.16)
    s = 0.85 + 0.15 * ease_out_back((t - LENS_IN) / 0.22, 2.0)
    lens_glyph(c, x0 + 165, cy, 152 * s, a)
    tx = x0 + 292
    base = cy + 54
    n = typed_count(t)
    txt = QUERY[:n]
    if txt:
        c.drawString(txt, tx, base, F_QUERY, paint(INK))
    # caret: solid while typing, blinking otherwise
    caret_x = tx + (F_QUERY.measureText(txt) if txt else 0) + 6
    typing = TYPE_IN <= t <= TYPE_END + 0.12
    blink_on = typing or ((t - LENS_IN) % 1.0) < 0.55
    if t > LENS_IN + 0.12 and blink_on:
        c.drawRRect(rrect(caret_x, cy - 82, 9, 164, 4.5), paint(CARET, a))


# ---------------------------------------------------------------- B01 · paper B-roll
def hand_reveal_x(t, words, line):
    """x (from the line start) written so far"""
    x = 0.0
    for w_txt, t0, t1 in words:
        idx = line.find(w_txt)
        xa = F_HAND.measureText(line[:idx])
        xb = F_HAND.measureText(line[:idx + len(w_txt)])
        if t >= t1:
            x = xb
        elif t > t0:
            x = lerp(xa, xb, (t - t0) / (t1 - t0))
    return x


def draw_hand(c, t):
    for k, (line, words) in enumerate(HAND):
        xr = hand_reveal_x(t, words, line)
        if xr <= 0:
            continue
        base = HAND_BASE + k * HAND_LEAD
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(HAND_X - 40, base - HAND_SIZE * 1.2, HAND_X + xr + 2, base + HAND_SIZE * 0.6))
        c.drawString(line, HAND_X + 2, base + 5, F_HAND, shadow_paint(0.22, 6))
        c.drawString(line, HAND_X, base, F_HAND, paint(YELLOW))
        c.restore()


def draw_arrow(c, t):
    k = ease_in_out_cubic(prog(t, ARROW))
    if k <= 0:
        return
    s = ARROW_S
    ax = ARROW_TAIL[0] - ARROW_TAIL_SRC[0] * s
    ay = ARROW_TAIL[1] - ARROW_TAIL_SRC[1] * s
    w, h = IMG_ARROW.width() * s, IMG_ARROW.height() * s
    c.save()
    if k < 1:
        # draw-on: reveal along the tail -> tip direction (a half-plane that sweeps)
        tx, ty = ARROW_TAIL
        px, py = ax + ARROW_TIP_SRC[0] * s, ay + ARROW_TIP_SRC[1] * s
        vx, vy = px - tx, py - ty
        L = math.hypot(vx, vy)
        ux, uy = vx / L, vy / L
        reach = (L + 60) * k
        cxp, cyp = tx + ux * reach, ty + uy * reach
        nxp, nyp = -uy, ux
        big = 3000
        clip = skia.Path()
        clip.moveTo(tx - ux * 400 + nxp * big, ty - uy * 400 + nyp * big)
        clip.lineTo(cxp + nxp * big, cyp + nyp * big)
        clip.lineTo(cxp - nxp * big, cyp - nyp * big)
        clip.lineTo(tx - ux * 400 - nxp * big, ty - uy * 400 - nyp * big)
        clip.close()
        c.clipPath(clip, skia.ClipOp.kIntersect, True)
    p = skia.Paint(AntiAlias=True)
    p.setImageFilter(skia.ImageFilters.DropShadow(0, 4, 5, 5, skia.Color4f(0, 0, 0, 0.22)))
    c.drawImageRect(IMG_ARROW, skia.Rect.MakeXYWH(ax, ay, w, h), SMP, p)
    c.restore()


def draw_portrait(c, t):
    k = prog(t, PORTRAIT_IN)
    if k <= 0:
        return
    e = ease_out_back(k, 1.2)
    dy = (1 - e) * (PORT_H + 200)
    w = PORT_H * IMG_PORT.width() / IMG_PORT.height()
    p = skia.Paint(AntiAlias=True)
    p.setImageFilter(skia.ImageFilters.DropShadow(-14, 10, 22, 22, skia.Color4f(0, 0, 0, 0.30)))
    c.drawImageRect(IMG_PORT, skia.Rect.MakeXYWH(PORT_CX - w / 2, PORT_BOTTOM - PORT_H + dy, w, PORT_H), CUBIC, p)


def draw_jev(c, t):
    if t < JEV_POP:
        return
    u = (t - JEV_POP) / 0.34
    s = 0.35 + 0.65 * ease_out_back(u, 2.2)
    rot = -16 * (1 - ease_out_cubic(u))
    a = smooth(u / 0.25)
    bob = 7 * math.sin(2 * math.pi * (t - JEV_POP) / 2.2)
    cx, cy = JEV_C[0], JEV_C[1] + bob
    sz = JEV_SIZE
    c.save()
    c.translate(cx, cy)
    c.rotate(rot)
    c.scale(s, s)
    p = skia.Paint(AntiAlias=True, Alphaf=a)
    p.setImageFilter(skia.ImageFilters.DropShadow(0, sz * 0.03, sz * 0.04, sz * 0.04, skia.Color4f(0, 0, 0, 0.32)))
    c.drawImageRect(IMG_JEV, skia.Rect.MakeXYWH(-sz / 2, -sz / 2, sz, sz), CUBIC, p)
    c.restore()


def draw_title(c, t):
    full = " ".join(w for w, _ in TITLE)
    x = JEV_C[0] - F_TITLE.measureText(full) / 2
    for k, (word, t0) in enumerate(TITLE):
        prefix = " ".join(w for w, _ in TITLE[:k]) + (" " if k else "")
        wx = x + F_TITLE.measureText(prefix)
        if t < t0:
            continue
        u = (t - t0) / 0.24
        s = 0.55 + 0.45 * ease_out_back(u, 2.0)
        a = smooth(u / 0.3)
        blur = 14 * (1 - ease_out_cubic(u))
        ww = F_TITLE.measureText(word)
        c.save()
        c.translate(wx + ww / 2, TITLE_BASE - TITLE_SIZE * 0.35)
        c.scale(s, s)
        c.translate(-(wx + ww / 2), -(TITLE_BASE - TITLE_SIZE * 0.35))
        c.drawString(word, wx, TITLE_BASE + 10, F_TITLE, shadow_paint(0.35 * a, 16))
        p = paint(WHITE, a)                     # render 2: white (user)
        if blur > 0.3:
            p.setImageFilter(skia.ImageFilters.Blur(blur, blur))
        c.drawString(word, wx, TITLE_BASE, F_TITLE, p)
        c.restore()


def draw_broll(c, t):
    k = ease_in_out_cubic(prog(t, PAPER))
    if k <= 0:
        return
    top = H * (1 - k)
    if k < 1:
        # the sheet's leading edge casts a soft shadow on the footage above it
        sh = skia.Paint(Shader=skia.GradientShader.MakeLinear(
            [skia.Point(0, top - 150), skia.Point(0, top)],
            [skia.ColorSetARGB(0, 0, 0, 0), skia.ColorSetARGB(82, 0, 0, 0)]))
        c.drawRect(skia.Rect.MakeLTRB(0, top - 150, W, top), sh)
    z = 1 + CAM_PUSH * max(0.0, t - PAPER[0])
    c.save()
    c.translate(0, top)
    c.translate(W / 2, H)
    c.scale(z, z)
    c.translate(-W / 2, -H)
    c.drawImage(BG, BG_X, BG_Y, CUBIC)
    draw_portrait(c, t)
    draw_hand(c, t)
    draw_arrow(c, t)
    draw_jev(c, t)
    draw_title(c, t)
    c.restore()


# ---------------------------------------------------------------- frame
def compose(frame, t, out, band):
    surf = skia.Surface(out)
    c = surf.getCanvas()
    if t < PAPER[1]:
        vid = skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
        c.drawImage(vid, 0, 0)
        draw_dock(c, t, band)
    draw_broll(c, t)
    return out


MOVES = [  # (start, end, samples): windows where something moves fast enough to need motion blur
    (*DOCK_IN, 10), *[(t0, t0 + 0.28, 6) for _, t0 in FOCUS], (FOCUS_END, FOCUS_END + 0.24, 6),
    (WAVE[0][1], WAVE[-1][1] + 0.62, 4), (MORPH[0], MORPH[1] + 0.04, 8),
    (PAPER[0], PAPER[1], 14), (PORTRAIT_IN[0], PORTRAIT_IN[1] + 0.1, 10), (JEV_POP, JEV_POP + 0.36, 10),
    (TITLE[0][1], TITLE[0][1] + 0.26, 6), (TITLE[1][1], TITLE[1][1] + 0.26, 6),
]
SHUTTER = 0.5


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b:
            n = max(n, k)
    return n


def render_frame(frame, t, out):
    band = blurred_band(frame) if t < PAPER[1] else None
    n = blur_samples(t)
    if n == 1:
        return compose(frame, t, out, band)
    acc = np.zeros(out.shape, np.float32)
    for k in range(n):
        ts = t + ((k + 0.5) / n - 0.5) * SHUTTER / FPS
        acc += compose(frame, clamp(ts, 0.0, END - 1e-4), out, band)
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


def preview(times, scale=0.2, name="sheet"):
    tiles = []
    for t in times:
        t = snap(t)
        fr = grab(t)
        out = render_frame(fr, t, np.zeros_like(fr))
        im = Image.fromarray(out[..., :3])
        im.resize((W // 2, H // 2), Image.LANCZOS).save(f"{SP}/prev/full_{t:.2f}.jpg", quality=90)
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
        t = i / FPS
        enc.stdin.write(render_frame(frame, t, out).tobytes())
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
        fr = grab(t)
        Image.fromarray(render_frame(fr, t, np.zeros_like(fr))[..., :3]).save(f"{SP}/prev/still_{t:.2f}.png")
        print(f"{SP}/prev/still_{t:.2f}.png")
    elif sys.argv[1] == "full":
        full(sys.argv[2])
    elif sys.argv[1] == "info":
        icons, panel, _ = dock_layout(1.0)
        print(dict(END=END, dock_panel=[round(v) for v in panel],
                   icons=[(round(a), round(b), round(s)) for a, b, s, *_ in icons],
                   hand_w=[F_HAND.measureText(l) for l, _ in HAND], title_w=F_TITLE.measureText("Jev AI"),
                   query_w=F_QUERY.measureText(QUERY)))
