"""REA 2 montage (sources/REA/2rea.mp4, 6.51 s, 1920x1080 29.97 fps): the real Duolingo vs Claude's copy, side by side.

"Koʻrishingiz mumkin chap tomonda Duolingoni haqiqiy versiyasi, a oʻng tomonda esa oʻsha Claude yaratib bergan
 birga-bir nusxasi."
 (You can see: on the left, the real version of Duolingo; on the right, the one-to-one copy Claude made.)

S01  0.08-0.80   two phones rise in from below the frame, one in each side zone, swinging upright as they land;
                 each plays a screen recording. Then both float: a small circle (up/down + side to side) with a
                 slight rock, the two in opposite phase.
S02  0.66        "chap": the left phone (real Duolingo) lights: Duolingo-green glow + outline, a ring pulses out,
                 it grows 7 %.
S03  3.26        "oʻng": the left one lets go and dims a little; the right phone (Claude's copy) lights in Claude
                 orange the same way and stays lit to the end.

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4
"""
import math
import os
import subprocess
import sys

import numpy as np
import skia
from PIL import Image, ImageDraw

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
SRC = f"{ROOT}/sources/REA/2rea.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1920, 1080
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 195
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds)
# words (MMS_FA): Koʻrishingiz 0.02–0.40 · mumkin 0.40–0.64 · chap 0.68–0.84 · tomonda 0.90–1.24 ·
#   Duolingoni 1.34–1.92 · haqiqiy 1.98–2.40 · versiyasi 2.44–2.90 · a 3.08 · oʻng 3.28–3.40 · tomonda 3.44–3.80 ·
#   esa 3.86 · oʻsha 4.10 · Claude 4.34–4.62 · yaratib 4.62–4.92 · bergan 4.95–5.30 · birga-bir 5.41–5.83 ·
#   nusxasi 5.91–6.37
RISE_L = (0.08, 0.72)             # left phone rises in
RISE_R = (0.20, 0.84)             # right phone, a beat later
LIGHT_L = (0.66, 0.90)            # "chap"
LIGHT_R = (3.26, 3.50)            # "oʻng"; the left one lets go over the same span
PULSE = 0.55                      # the ring that pulses out when a phone lights

SFX = [  # (time, kind, dB peak, pan -1..1)
    (0.22, "swish", -31, 0.0),    # both phones rise
    (LIGHT_L[0] + 0.02, "pop", -25, -0.6),
    (LIGHT_R[0] + 0.02, "pop", -25, 0.6),
]

# ---------------------------------------------------------------- look
GREEN = (88, 204, 2)              # Duolingo green: the real app
ORANGE = (217, 119, 87)           # Claude orange: Claude's copy
BODY = (44, 44, 48)               # titanium frame
RIM = (138, 138, 146)
SCR_W, SCR_H = 340.0, 340.0 * 921 / 420     # 340 x 745.6 on screen
BEZEL = 13.0
PH_W, PH_H = SCR_W + 2 * BEZEL, SCR_H + 2 * BEZEL
R_BODY = 64.0
R_SCR = R_BODY - BEZEL + 2
CY = 532.0                        # phone centre y (top ~146, bottom ~918)
CX_L, CX_R = 312.0, 1660.0
FLOAT_W = 2 * math.pi / 2.8       # one lap of the float circle per 2.8 s
FLOAT_RX, FLOAT_RY, FLOAT_ROT = 9.0, 15.0, 2.2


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


def ease_out_back(x, s=1.70158):
    x = clamp(x)
    return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2


def paint(rgb, alpha=1.0, **kw):
    return skia.Paint(AntiAlias=True, Color4f=skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, alpha), **kw)


def blur_paint(rgb, alpha, sigma, **kw):
    return paint(rgb, alpha, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sigma), **kw)


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
SCREENS = {k: np.load(f"{SP}/assets/scr_{k}.npy", mmap_mode="r") for k in ("left", "right")}


def screen_image(side, t):
    arr = SCREENS[side]
    i = min(int(t * FPS + 1e-6), len(arr) - 1)
    rgba = np.empty(arr.shape[1:3] + (4,), np.uint8)
    rgba[..., :3] = arr[i]
    rgba[..., 3] = 255
    return skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kOpaque_AlphaType)


# ---------------------------------------------------------------- state
def lit(side, t):
    if side == "left":
        return smooth(prog(t, LIGHT_L)) * (1 - smooth(prog(t, LIGHT_R)))
    return smooth(prog(t, LIGHT_R))


def pose(side, t):
    """centre x, y, rotation (deg), scale, dim (0..1 darkening)"""
    rise, cx, sign, phase = (RISE_L, CX_L, -1, 0.0) if side == "left" else (RISE_R, CX_R, 1, math.pi)
    p = prog(t, rise)
    y_in = lerp(H - CY + PH_H * 0.65, 0.0, ease_out_back(p, 1.25))         # from fully below the frame
    rot_in = sign * 14.0 * (1 - ease_out_cubic(p))                         # swings upright as it lands
    a = FLOAT_W * t + phase
    k = smooth(prog(t, (rise[0] + 0.3, rise[1] + 0.4)))                    # float fades in after the landing
    x = cx + k * FLOAT_RX * math.sin(a)
    y = CY + y_in + k * FLOAT_RY * math.cos(a)
    rot = rot_in + k * FLOAT_ROT * math.sin(a + 0.8)
    me = lit(side, t)
    other = lit("right" if side == "left" else "left", t)
    pop = ease_out_back(prog(t, LIGHT_L if side == "left" else LIGHT_R), 2.2) if me > 0 else 0.0
    scale = 1.0 + 0.07 * me * (pop if me > 0.999 else 1.0) - 0.04 * other * (1 - me)
    dim = 0.28 * other * (1 - me)
    return x, y, rot, scale, dim, me


def draw_phone(c, side, t):
    rise = RISE_L if side == "left" else RISE_R
    if t < rise[0]:
        return
    x, y, rot, s, dim, me = pose(side, t)
    col = GREEN if side == "left" else ORANGE
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    bx, by = -PH_W / 2, -PH_H / 2
    body = rrect(bx, by, PH_W, PH_H, R_BODY)
    # floor shadow
    c.drawRRect(rrect(bx + 10, by + 26, PH_W - 20, PH_H - 10, R_BODY), blur_paint((0, 0, 0), 0.42, 26))
    # glow: a soft halo in the app's colour, then a pulse ring when it lights
    if me > 0.001:
        g = rrect(bx - 10, by - 10, PH_W + 20, PH_H + 20, R_BODY + 10)
        boost = 1.0 if side == "left" else 1.35      # the right phone sits on the bright lamp and wall
        c.drawRRect(g, blur_paint(col, min(1.0, 0.85 * boost) * me, 30))
        c.drawRRect(g, blur_paint(col, min(1.0, 0.55 * boost) * me, 10))
        if side == "right":
            c.drawRRect(g, blur_paint((196, 92, 58), 0.45 * me, 16))
    t_on = LIGHT_L[0] if side == "left" else LIGHT_R[0]
    q = (t - t_on) / PULSE
    if 0 <= q <= 1:
        grow = 8 + 70 * ease_out_cubic(q)
        ring = rrect(bx - grow, by - grow, PH_W + 2 * grow, PH_H + 2 * grow, R_BODY + grow)
        c.drawRRect(ring, paint(col, 0.9 * (1 - q) ** 1.5, Style=skia.Paint.kStroke_Style, StrokeWidth=7 * (1 - q) + 2))
    # side buttons (left: action + volume, right: power)
    btn = paint((70, 70, 76))
    for yy, hh in ((-PH_H * 0.30, 34), (-PH_H * 0.21, 62), (-PH_H * 0.12, 62)):
        c.drawRRect(rrect(bx - 4, yy, 8, hh, 3), btn)
    c.drawRRect(rrect(bx + PH_W - 4, -PH_H * 0.19, 8, 96, 3), btn)
    # body, rim, bezel
    c.drawRRect(body, paint(BODY))
    c.drawRRect(rrect(bx + 1.5, by + 1.5, PH_W - 3, PH_H - 3, R_BODY - 1.5),
                paint(RIM, 0.9, Style=skia.Paint.kStroke_Style, StrokeWidth=2.5))
    c.drawRRect(rrect(bx + 5, by + 5, PH_W - 10, PH_H - 10, R_BODY - 5), paint((8, 8, 10)))
    # screen
    sr = rrect(-SCR_W / 2, -SCR_H / 2, SCR_W, SCR_H, R_SCR)
    c.save()
    c.clipRRect(sr, True)
    c.drawImageRect(screen_image(side, t), skia.Rect.MakeXYWH(-SCR_W / 2, -SCR_H / 2, SCR_W, SCR_H), SMP)
    if dim > 0.001:
        c.drawRRect(sr, paint((0, 0, 0), dim))
    c.restore()
    if dim > 0.001:
        c.drawRRect(body, paint((0, 0, 0), dim * 0.6))
    # lit outline on the frame
    if me > 0.001:
        c.drawRRect(rrect(bx - 1, by - 1, PH_W + 2, PH_H + 2, R_BODY + 1),
                    paint(col, me, Style=skia.Paint.kStroke_Style, StrokeWidth=5))
    c.restore()


def compose(frame, t, out):
    out[:] = frame
    c = skia.Surface(out).getCanvas()
    # the one further from being lit goes underneath (they never overlap, but keep it stable)
    draw_phone(c, "left", t)
    draw_phone(c, "right", t)
    return out


MOVES = [(RISE_L[0], RISE_R[1], 8), (LIGHT_L[0], LIGHT_L[1] + 0.1, 4), (LIGHT_R[0], LIGHT_R[1] + 0.1, 4)]
SHUTTER = 0.5


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b:
            n = max(n, k)
    return n


def render_frame(frame, t, out):
    if t < RISE_L[0] - 0.5 / FPS:
        out[:] = frame
        return out
    n = blur_samples(t)
    if n == 1:
        return compose(frame, t, out)
    acc = np.zeros(out.shape, np.float32)
    for k in range(n):
        ts = t + ((k + 0.5) / n - 0.5) * SHUTTER / FPS
        acc += compose(frame, clamp(ts, 0.0, END - 1e-4), out)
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


def preview(times, scale=0.4, name="sheet"):
    tiles = []
    for t in times:
        t = snap(t)
        fr = grab(t)
        out = render_frame(fr, t, np.zeros_like(fr))
        im = Image.fromarray(out[..., :3])
        im.save(f"{SP}/prev/full_{t:.2f}.jpg", quality=90)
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
        enc.stdin.write(render_frame(frame, i / FPS, out).tobytes())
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
        Image.fromarray(render_frame(grab(t), t, np.zeros((H, W, 4), np.uint8))[..., :3]).save(
            f"{SP}/prev/still_{t:.2f}.png")
        print(f"{SP}/prev/still_{t:.2f}.png")
    elif sys.argv[1] == "full":
        full(sys.argv[2])
