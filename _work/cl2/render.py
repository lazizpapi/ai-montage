"""cl2 montage (sources/clauds/cl2.mp4, 8.24 s, 3840x2160 29.97 fps): Jev kicks the other AIs off the dock ->
200x faster (rocket) -> 200x cheaper (wallet + coins). All graphics end by 7 s (user); the rest is plain footage.

D01   0.00-2.64  cl1's liquid-glass dock slides up with the 7 AI apps. Jev's pink icon slides in from the right and
                 stops against DeepSeek (0.80), backs up, then rams left: the icons are pushed together and each
                 one is knocked off the dock's left end, tumbling away (1.0-1.85). The dock shrinks to Jev, which
                 glides to the centre and grows (1.92-2.30); the dock drops out (2.40-2.64).
F01   2.63-6.80  left: bold "200x" pops on "ikki yuz" (2.63); the rocket flies in on "tezroq" (3.33) with speed
                 streaks and hovers.
F02   4.02-6.80  right: the user's wallet pops on "ikki yuz" (4.02) with "200x" under it (4.12); coins drop into it
                 from above, the first lands on "arzonroq" (4.87); the wallet bounces on each one.
      6.52-6.80  everything shrinks out in the pause before "koʻpchilikning". 6.80-end: untouched footage.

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
SRC = f"{ROOT}/sources/clauds/cl2.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 3840, 2160
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 247


def on_frame(t):
    """first frame start at or after t (cuts land on whole frames)"""
    return math.ceil(t * FPS - 1e-6) / FPS


END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds)
# words: Jev AI 0.08 (Gemini wrote "DeepSeek"; whisper hears "Jaffa yai") · biz 0.72 · bilgan 0.94 · boshqa 1.24 · sunʼiy 1.52 · intellektlardan 1.78–2.52 ·
#        ikki 2.65 · yuz 2.83 · barobar 2.97 · tezroq 3.39 · va 3.89 · ikki 4.09 · yuz 4.31 · barobar 4.45 ·
#        arzonroq 4.87 · boʻlganligi 5.45 · sababli 5.95–6.35 · koʻpchilikning 6.79 · eʼtiborini 7.31 · tortdi 7.78
# D01 · dock + Jev
DOCK_IN = (0.0, 0.28)            # slides up from below the frame
JEV_IN = (0.48, 0.80)            # Jev slides in from the right and stops against DeepSeek
WINDUP = (0.82, 0.98)            # backs up a little
RAM = (0.98, 1.90)               # rams left: the icons are pushed together and knocked off the left end
RECENTER = (1.92, 2.26)          # the dock shrinks to Jev, which glides to the centre
JEV_GROW = (1.98, 2.32)          # ... and grows
JEV_MAG = 1.45
DOCK_OUT = (2.40, 2.64)          # the dock drops out
# F01 · 200x faster (left)
FAST_TXT = 2.63                  # "ikki yuz"
ROCKET_IN = (3.33, 3.75)         # "tezroq": the rocket flies in from the bottom left
# F02 · 200x cheaper (right)
WALLET_POP = 4.02                # "ikki yuz"
CHEAP_TXT = 4.12
COIN_FALL = 0.45                 # each coin falls this long
COIN_LAND = [4.87, 5.07, 5.27, 5.47, 5.67, 5.87, 6.07]   # first one on "arzonroq"
# exit
OUT_SPAN = (on_frame(6.52), on_frame(6.80))      # everything shrinks out before "koʻpchilikning"

# ---------------------------------------------------------------- look
WHITE = (255, 255, 255)

# dock geometry (px) — as cl1
ICON, GAP, PAD, SEP_GAP = 236.0, 36.0, 36.0, 78.0
DOCK_H = ICON + 2 * PAD
DOCK_R = 106.0
DOCK_BOTTOM = H - 44.0
SEP_AFTER = 2
G_C = 10.0                       # gap between pushed icons
GRAVITY = 9000.0                 # px/s², knocked-off icons
# glass — as cl1
GLASS_BLUR = 16
RIM = 64.0
REFRACT = 70.0
BAND_Y0 = 1560
# sides
ROCKET_C, ROCKET_H = (740.0, 800.0), 640.0
FAST_C = (740.0, 1560.0)         # "200x" centre x, baseline
WALLET_C, WALLET_H = (3120.0, 880.0), 700.0
CHEAP_C = (3120.0, 1560.0)
COIN_H = 190.0
POCKET = 0.40                    # the wallet's pocket line, fraction of its height from the top
TXT_SIZE = 300.0

# sounds (sfx.py): (time, kind, peak dB, pan -1..1)
SFX = [
    (JEV_IN[1] - 0.02, "tick", -29, 0.4),
    (RAM[0] + 0.30, "thud", -28, -0.2),
    (JEV_GROW[0] + 0.04, "pop", -28, 0.0),
    (FAST_TXT + 0.04, "pop", -28, -0.6),
    (ROCKET_IN[0], "swish", -29, -0.6),
    (WALLET_POP + 0.05, "pop", -28, 0.6),
    *[(t + 0.01, "clink", -33 + (k % 2), 0.6) for k, t in enumerate(COIN_LAND)],
]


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


def font(path, size):
    f = skia.Font(skia.Typeface.MakeFromFile(path), size)
    f.setSubpixel(True)
    f.setHinting(skia.FontHinting.kNone)
    f.setLinearMetrics(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


F_TXT = font(f"{SP}/fonts/Urbanist-900.ttf", TXT_SIZE)

SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())


def load(name):
    arr = np.ascontiguousarray(np.array(Image.open(f"{SP}/assets/{name}").convert("RGBA")))
    img = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    return img.withDefaultMipmaps()


ICONS = [load(f"ic_{n}.png") for n in ("chatgpt", "claude", "gemini", "kimi", "perplexity", "grok", "deepseek")]
N_IC = len(ICONS)
IMG_JEV = load("jev.png")
IMG_ROCKET = load("rocket.png")
IMG_WALLET = load("wallet.png")
IMG_COIN = load("coin.png")


# ---------------------------------------------------------------- D01 · dock + Jev (all derived from the constants)
def _rest():
    gaps = [SEP_GAP if i == SEP_AFTER else GAP for i in range(N_IC - 1)]
    inner = N_IC * ICON + sum(gaps)
    x = W / 2 - inner / 2
    xs = []
    for i in range(N_IC):
        xs.append(x + ICON / 2)
        x += ICON + (gaps[i] if i < N_IC - 1 else 0)
    return xs, W / 2 - inner / 2 - PAD, W / 2 + inner / 2 + PAD


REST_X, PANEL_L0, PANEL_R0 = _rest()
L_CONTACT = REST_X[-1] + ICON / 2 + G_C          # Jev's left edge when it touches DeepSeek
REMOVE_X = REST_X[0] - 0.2 * ICON                # an icon pushed past this falls off
L_END = REMOVE_X + ICON / 2 + G_C                # Jev's left edge when the last one goes
L_OFF = W + 80.0
WIND = 52.0
OVERSHOOT = 80.0                 # Jev ends a little past the last removal, so DeepSeek is kicked too


def jev_left(t):
    if t < JEV_IN[0]:
        return L_OFF
    if t < JEV_IN[1]:
        return lerp(L_OFF, L_CONTACT, ease_out_cubic(prog(t, JEV_IN)))
    if t < RAM[0]:
        return L_CONTACT + WIND * smooth(prog(t, WINDUP))
    return lerp(L_CONTACT + WIND, L_END - OVERSHOOT, smooth(prog(t, RAM)))


def packed_x(i, t):
    """icon i's centre while the chain is pushed (min of rest and packed against Jev)"""
    return min(REST_X[i], jev_left(t) - G_C - ICON / 2 - (N_IC - 1 - i) * (ICON + G_C))


def _removal():
    ts = np.arange(RAM[0], RAM[1] + 1e-4, 0.0005)
    out = []
    for i in range(N_IC):
        tr = next((t for t in ts if packed_x(i, t) <= REMOVE_X), RAM[1])
        v = (jev_left(tr + 0.004) - jev_left(tr - 0.004)) / 0.008
        out.append((float(tr), float(v)))
    return out


REMOVAL = _removal()             # (time, Jev's velocity then) per icon


def dock_dy(t):
    k_in = ease_out_cubic(prog(t, DOCK_IN))
    k_out = ease_in_cubic(prog(t, DOCK_OUT))
    return (1 - k_in) * (DOCK_H + 120) + k_out * (DOCK_H + 420)


def jev_state(t):
    """(centre x, bottom, size, rotation deg)"""
    bottom = DOCK_BOTTOM + dock_dy(t) - PAD
    cx = jev_left(t) + ICON / 2
    k = ease_in_out_cubic(prog(t, RECENTER))
    cx = lerp(cx, W / 2, k)
    m = 1 + (JEV_MAG - 1) * ease_out_back(prog(t, JEV_GROW), 1.6)
    s = ICON * m
    bottom -= (m - 1) * 44
    # lean into the motion
    v = (jev_left(t + 0.01) - jev_left(t - 0.01)) / 0.02 * (1 - k)
    rot = clamp(v / 3200, -1, 1) * 11
    return cx, bottom, s, rot


def panel_at(t):
    """(cx, cy, w, h, r) of the glass"""
    dy = dock_dy(t)
    cy = DOCK_BOTTOM + dy - DOCK_H / 2
    left = PANEL_L0
    right = PANEL_R0 + (ICON + G_C) * ease_out_cubic(prog(t, JEV_IN))
    if t >= RAM[0]:
        right = min(right, jev_left(t) + ICON + PAD)
    k = ease_in_out_cubic(prog(t, RECENTER))
    if k > 0:
        _, _, s, _ = jev_state(t)
        left = lerp(left, W / 2 - s / 2 - PAD, k)
        right = lerp(right, W / 2 + s / 2 + PAD, k)
        if k >= 1:
            left, right = W / 2 - s / 2 - PAD, W / 2 + s / 2 + PAD
    return ((left + right) / 2, cy, right - left, DOCK_H, DOCK_R)


def icon_state(i, t):
    """(cx, cy, size, rotation deg, in_dock) of AI icon i"""
    cy0 = DOCK_BOTTOM + dock_dy(t) - PAD - ICON / 2
    tr, v = REMOVAL[i]
    if t < tr:
        return packed_x(i, t), cy0, ICON, 0.0, True
    dt = t - tr
    vx = min(v, 0) * 0.9 - 900
    x = REMOVE_X + vx * dt
    y = cy0 - 2100 * dt + 0.5 * GRAVITY * dt * dt
    return x, y, ICON, -560 * dt, False


# ---------------------------------------------------------------- liquid glass (numpy) — as cl1, without sheen/wipe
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


def glass_patch(band, panel):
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
    corner = (qx > 0) & (qy > 0)
    inv = 1 / np.maximum(outside_len, 1e-3)
    nx = np.where(corner, np.sign(dx) * mqx * inv, np.where(qx > qy, np.sign(dx), 0.0))
    ny = np.where(corner, np.sign(dy) * mqy * inv, np.where(qx > qy, 0.0, np.sign(dy)))
    u = np.maximum(-d, 0)
    rim = min(RIM, ph * 0.42)
    off = REFRACT * np.clip(1 - u / rim, 0, 1) ** 2.2
    sx = px + nx * off
    sy = py + ny * off - BAND_Y0
    col = bilinear(band, np.broadcast_to(sx, alpha.shape), np.broadcast_to(sy, alpha.shape))
    g = col.mean(axis=2, keepdims=True)
    col = g + (col - g) * 1.18
    col = col * 0.86 + 255 * 0.14
    lx, ly = -0.42, -0.91
    spec = np.clip(nx * lx + ny * ly, 0, 1)
    spec2 = np.clip(-(nx * lx + ny * ly), 0, 1)
    rim_a = np.exp(-u / 3.6) * (0.30 + 0.62 * spec + 0.32 * spec2)
    inner = np.exp(-u / 26) * 0.10 * (0.4 + spec)
    top = np.clip(1 - (py - (cy - ph / 2)) / (ph * 0.5), 0, 1) ** 2 * 0.07
    light = np.clip(rim_a + inner + top, 0, 1)
    col = col + (255 - col) * light[..., None]
    a = alpha[..., None]
    out = np.empty(alpha.shape + (4,), np.uint8)
    out[..., :3] = np.clip(col * a + 0.5, 0, 255)
    out[..., 3] = np.clip(alpha * 255 + 0.5, 0, 255)
    return out, x0, y0


def draw_glass(c, band, panel, shadow=0.28):
    cx, cy, pw, ph, r = panel
    r = min(r, ph / 2, pw / 2)
    if cy - ph / 2 >= H:
        return
    c.drawRRect(rrect(cx - pw / 2, cy - ph / 2 + 16, pw, ph, r), shadow_paint(shadow, 30))
    res = glass_patch(band, panel)
    if res is None:
        return
    patch, x0, y0 = res
    img = skia.Image.fromarray(np.ascontiguousarray(patch), colorType=skia.kRGBA_8888_ColorType,
                               alphaType=skia.kPremul_AlphaType)
    c.drawImage(img, x0, y0)
    c.drawRRect(rrect(cx - pw / 2 - 1.5, cy - ph / 2 - 1.5, pw + 3, ph + 3, r + 1.5), stroke((0, 0, 0), 2.0, 0.10))


def draw_icon(c, img, cx, cy, size, rot=0.0, alpha=1.0, pivot_bottom=False):
    if size < 1 or alpha <= 0.002:
        return
    p = skia.Paint(AntiAlias=True, Alphaf=alpha)
    p.setImageFilter(skia.ImageFilters.DropShadow(0, size * 0.04, size * 0.05, size * 0.05,
                                                  skia.Color4f(0, 0, 0, 0.30)))
    c.save()
    py = cy + size / 2 if pivot_bottom else cy
    c.translate(cx, py)
    c.rotate(rot)
    c.translate(-cx, -py)
    c.drawImageRect(img, skia.Rect.MakeXYWH(cx - size / 2, cy - size / 2, size, size), SMP, p)
    c.restore()


def draw_dock(c, t, band):
    if t >= DOCK_OUT[1]:
        return
    draw_glass(c, band, panel_at(t))
    flying = []
    # separator: fades as the push starts
    ka = 1 - smooth(prog(t, (RAM[0], RAM[0] + 0.14)))
    if ka > 0:
        sx = (REST_X[SEP_AFTER] + REST_X[SEP_AFTER + 1]) / 2
        _, pcy, _, ph, _ = panel_at(t)
        c.drawLine(sx, pcy - ph * 0.27, sx, pcy + ph * 0.27, stroke(WHITE, 4, 0.42 * ka))
    for i in range(N_IC):
        x, y, s, rot, in_dock = icon_state(i, t)
        if in_dock:
            draw_icon(c, ICONS[i], x, y, s)
        else:
            flying.append((i, x, y, s, rot))
    jx, jb, js, jrot = jev_state(t)
    if t >= JEV_IN[0]:
        draw_icon(c, IMG_JEV, jx, jb - js / 2, js, jrot, pivot_bottom=True)
    for i, x, y, s, rot in flying:          # the knocked-off ones fly over everything
        if y - s < H and x + s > 0:
            draw_icon(c, ICONS[i], x, y, s, rot)


# ---------------------------------------------------------------- F01 / F02 · the sides
def out_k(t, delay=0.0):
    return ease_in_cubic(prog(t, (OUT_SPAN[0] + delay, OUT_SPAN[1])))


def pop(t, t0, dur=0.30, s0=0.35, rot0=-14.0, back=2.2):
    """(scale, rotation, alpha) of a twist pop, or None before t0"""
    if t < t0:
        return None
    u = (t - t0) / dur
    return s0 + (1 - s0) * ease_out_back(u, back), rot0 * (1 - ease_out_cubic(u)), smooth(u / 0.3)


def draw_word(c, t, txt, cx, base, t0, delay=0.0):
    st = pop(t, t0, 0.26, 0.5, 0.0, 2.0)
    if st is None:
        return
    s, _, a = st
    ko = out_k(t, delay)
    s *= 1 - 0.7 * ko
    a *= 1 - ko
    if a <= 0.002:
        return
    w = F_TXT.measureText(txt)
    blur = 14 * (1 - ease_out_cubic((t - t0) / 0.26))
    pivot_y = base - TXT_SIZE * 0.35
    c.save()
    c.translate(cx, pivot_y)
    c.scale(s, s)
    c.translate(-cx, -pivot_y)
    c.drawString(txt, cx - w / 2, base + 10, F_TXT, shadow_paint(0.38 * a, 18))
    p = paint(WHITE, a)
    if blur > 0.3:
        p.setImageFilter(skia.ImageFilters.Blur(blur, blur))
    c.drawString(txt, cx - w / 2, base, F_TXT, p)
    c.restore()


ROCKET_DIR = (math.cos(math.radians(-45)), math.sin(math.radians(-45)))   # the emoji flies up and to the right


def draw_rocket(c, t):
    if t < ROCKET_IN[0]:
        return
    k = prog(t, ROCKET_IN)
    e = ease_out_back(k, 1.3)
    dist = 1700 * (1 - e)
    ko = out_k(t)
    hover = t - ROCKET_IN[1]
    jit = 0.0 if hover < 0 else 1.0
    jx = jit * (3.0 * math.sin(2 * math.pi * 17 * t) + 6 * math.sin(2 * math.pi * t / 1.7))
    jy = jit * (3.0 * math.cos(2 * math.pi * 13 * t) + 10 * math.sin(2 * math.pi * t / 1.9))
    cx = ROCKET_C[0] - ROCKET_DIR[0] * dist + jx
    cy = ROCKET_C[1] - ROCKET_DIR[1] * dist + jy
    s = 1 - 0.7 * ko
    a = smooth(k / 0.15) * (1 - ko)
    if a <= 0.002:
        return
    # speed streaks behind it (towards the bottom left): long while it flies in, then a gentle loop
    bx, by = -ROCKET_DIR[0], -ROCKET_DIR[1]
    nx, ny = -by, bx
    for j, (off, ln, ph) in enumerate(((-150, 300, 0.0), (-40, 420, 0.35), (80, 340, 0.7), (190, 240, 0.15))):
        fly = 1 - ease_out_cubic(k)
        u = ((t - ROCKET_IN[0]) / 0.55 + ph) % 1.0
        start = ROCKET_H * 0.42 + 60 + u * 260 + fly * 120
        length = ln * (0.55 + 0.9 * fly) * (1 - 0.6 * u)
        la = a * (0.65 * (1 - u) * smooth(u / 0.15) + 0.35 * fly)
        if la <= 0.01:
            continue
        x0 = cx + bx * start + nx * off * 0.8
        y0 = cy + by * start + ny * off * 0.8
        c.drawLine(x0, y0, x0 + bx * length, y0 + by * length, stroke(WHITE, 16, la))
    p = skia.Paint(AntiAlias=True, Alphaf=a)
    p.setImageFilter(skia.ImageFilters.DropShadow(0, 18, 24, 24, skia.Color4f(0, 0, 0, 0.30)))
    w = ROCKET_H * IMG_ROCKET.width() / IMG_ROCKET.height()
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.drawImageRect(IMG_ROCKET, skia.Rect.MakeXYWH(-w / 2, -ROCKET_H / 2, w, ROCKET_H), CUBIC, p)
    c.restore()


def wallet_squash(t):
    """(sx, sy) bounce when a coin lands"""
    sq = 0.0
    for tl in COIN_LAND:
        u = t - tl
        if 0 <= u < 0.36:
            sq += math.exp(-u / 0.07) * math.cos(2 * math.pi * u / 0.24)
    return 1 + 0.035 * sq, 1 - 0.06 * sq


def draw_wallet(c, t):
    st = pop(t, WALLET_POP, 0.32, 0.35, 12.0, 2.2)
    if st is None:
        return
    s, rot, a = st
    ko = out_k(t, 0.04)
    s *= 1 - 0.7 * ko
    a *= 1 - ko
    if a <= 0.002:
        return
    wh = WALLET_H
    ww = wh * IMG_WALLET.width() / IMG_WALLET.height()
    bob = 8 * math.sin(2 * math.pi * (t - WALLET_POP) / 2.1)
    cx, cy = WALLET_C[0], WALLET_C[1] + bob
    bottom = cy + wh / 2
    sx, sy = wallet_squash(t)
    # coins first: they fall into the pocket (clipped at the pocket line, so they vanish into it)
    pocket_y = cy - wh / 2 + POCKET * wh
    c.save()
    c.translate(cx, bottom)
    c.rotate(rot)
    c.scale(s * sx, s * sy)
    c.translate(-cx, -bottom)
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(cx - ww, -2000, cx + ww, pocket_y + 6))
    for k, tl in enumerate(COIN_LAND):
        t0 = tl - COIN_FALL
        if not (t0 <= t < tl + 0.05):
            continue
        u = clamp((t - t0) / COIN_FALL)
        y_start = -COIN_H - 150 - cy * 0.0
        y = lerp(y_start, pocket_y + COIN_H * 0.55, u * u)
        x = cx + (-0.16, 0.10, -0.04, 0.17, -0.12, 0.05, -0.08)[k % 7] * ww
        spin = abs(math.cos(2 * math.pi * (t - t0) * 2.2 + k))
        cw = COIN_H * max(0.18, spin)
        p = skia.Paint(AntiAlias=True, Alphaf=a)
        c.drawImageRect(IMG_COIN, skia.Rect.MakeXYWH(x - cw / 2, y - COIN_H / 2, cw, COIN_H), SMP, p)
    c.restore()
    p = skia.Paint(AntiAlias=True, Alphaf=a)
    p.setImageFilter(skia.ImageFilters.DropShadow(0, 18, 26, 26, skia.Color4f(0, 0, 0, 0.32)))
    c.drawImageRect(IMG_WALLET, skia.Rect.MakeXYWH(cx - ww / 2, cy - wh / 2, ww, wh), CUBIC, p)
    c.restore()


def draw_sides(c, t):
    if t >= OUT_SPAN[1]:
        return
    draw_word(c, t, "200x", FAST_C[0], FAST_C[1], FAST_TXT)
    draw_rocket(c, t)
    draw_wallet(c, t)
    draw_word(c, t, "200x", CHEAP_C[0], CHEAP_C[1], CHEAP_TXT, 0.04)


# ---------------------------------------------------------------- frame
LAST_FX = OUT_SPAN[1]            # from here on the footage passes through untouched


def compose(frame, t, out, band):
    surf = skia.Surface(out)
    c = surf.getCanvas()
    vid = skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    c.drawImage(vid, 0, 0)
    if t < DOCK_OUT[1]:
        draw_dock(c, t, band)
    draw_sides(c, t)
    return out


MOVES = [  # (start, end, samples): windows where something moves fast enough to need motion blur
    (*DOCK_IN, 10), (JEV_IN[0], JEV_IN[1] + 0.04, 10), (RAM[0], max(r[0] for r in REMOVAL) + 0.45, 10),
    (RECENTER[0], JEV_GROW[1], 8), (*DOCK_OUT, 10),
    (FAST_TXT, FAST_TXT + 0.28, 6), (ROCKET_IN[0], ROCKET_IN[1] + 0.05, 12),
    (WALLET_POP, WALLET_POP + 0.32, 8), (CHEAP_TXT, CHEAP_TXT + 0.28, 6),
    (COIN_LAND[0] - COIN_FALL, COIN_LAND[-1] + 0.05, 6), (*OUT_SPAN, 8),
]
SHUTTER = 0.5


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b:
            n = max(n, k)
    return n


def render_frame(frame, t, out):
    if t >= LAST_FX:
        out[:] = frame
        return out
    band = blurred_band(frame) if t < DOCK_OUT[1] else None
    n = blur_samples(t)
    if n == 1:
        return compose(frame, t, out, band)
    acc = np.zeros(out.shape, np.float32)
    for k in range(n):
        ts = t + ((k + 0.5) / n - 0.5) * SHUTTER / FPS
        acc += compose(frame, clamp(ts, 0.0, LAST_FX - 1e-4), out, band)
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
        enc.stdin.write(raw if t >= LAST_FX else render_frame(frame, t, out).tobytes())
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
        print(dict(END=END, LAST_FX=LAST_FX, REST_X=[round(x) for x in REST_X], PANEL=(round(PANEL_L0), round(PANEL_R0)),
                   L_CONTACT=round(L_CONTACT), L_END=round(L_END),
                   removal=[(round(a, 3), round(v)) for a, v in REMOVAL], txt_w=F_TXT.measureText("200x")))
