"""cl5 montage (sources/clauds/cl5.mp4, 6.01 s, 3840x2160 29.97 fps): the three project cards drop in under his face.

"Keling hozir men sizga oʻzim Jev bilan yaratgan uch xil proyektni koʻrsatib beraman.
 Shu orqali siz Jevni koʻproq tushunib olasiz."

C01   1.98-end   over the footage (no B-roll): cl3's three blurred 16:9 video cards, numbered 1 2 3, fall in from
                 the top of the frame one after another, left / middle / right, and stick in a row below his face,
                 the first landing on "uch". They stay put to the last frame.

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4  |  render.py info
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
SRC = f"{ROOT}/sources/clauds/cl5.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 3840, 2160
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 180
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds)
# words (MMS_FA): Keling 0.08 · hozir 0.30 · men 0.50 · sizga 0.68 · oʻzim 1.12 · Jev 1.38 · bilan 1.58 ·
#        yaratgan 1.78 · uch 2.27 · xil 2.39 · proyektni 2.53–2.83 · koʻrsatib 2.85 · beraman 3.13–3.45 ·
#        Shu 3.77 · orqali 3.93 · siz 4.33 · Jevni 4.63 · koʻproq 5.01 · tushunib 5.39 · olasiz 5.62–5.98
DROP = [1.98, 2.10, 2.22]        # each card starts falling from above the frame
DROP_DUR = 0.36                  # lands at 2.34 ("uch"), 2.46 ("xil"), 2.58 ("proyektni")
TILT = [-3.0, 2.5, -2.5]         # degrees while falling, 0 once landed

# sounds (sfx.py): (time, kind, peak dB, pan -1..1)
SFX = [(t0 + DROP_DUR - 0.02, "tick", -31, pan) for t0, pan in zip(DROP, (-0.5, 0.0, 0.5))]

# ---------------------------------------------------------------- look (cl3's cards)
WHITE = (255, 255, 255)
CARD_W, CARD_GAP, CARD_R = 1080.0, 90.0, 44.0
CARD_H = CARD_W * 9 / 16
CARD_BOTTOM = H - 100.0          # row sits under his chin (≈ y 1200) on the sweater
NUM_SIZE = 380.0


# ---------------------------------------------------------------- helpers
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def ease_out_cubic(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_out_back(x, s=1.70158):
    x = clamp(x)
    return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2


def paint(rgb, alpha=1.0, **kw):
    return skia.Paint(AntiAlias=True, Color4f=skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, alpha), **kw)


def shadow_paint(alpha, blur, rgb=(0, 0, 0)):
    return paint(rgb, alpha, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


def font(path, size):
    f = skia.Font(skia.Typeface.MakeFromFile(path), size)
    f.setSubpixel(True)
    f.setHinting(skia.FontHinting.kNone)
    f.setLinearMetrics(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


F_NUM = font(f"{SP}/fonts/Urbanist-900.ttf", NUM_SIZE)
CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())

CARDS = [np.load(f"{SP}/assets/card{k}.npy") for k in (1, 2, 3)]   # cl3's blurred clips (cl7 moments)
_card_cache = {}


def card_image(k, t):
    """the blurred card video k at time t (it plays from the moment its card starts falling)"""
    clip = CARDS[k]
    i = int(clamp((t - DROP[k]) * FPS, 0, len(clip) - 1))
    key = (k, i)
    if key not in _card_cache:
        if len(_card_cache) > 12:
            _card_cache.clear()
        f = clip[i]
        arr = np.ascontiguousarray(np.dstack([f, np.full(f.shape[:2], 255, np.uint8)]))
        _card_cache[key] = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType,
                                                alphaType=skia.kUnpremul_AlphaType)
    return _card_cache[key]


def card_rest(k):
    x0 = W / 2 - (3 * CARD_W + 2 * CARD_GAP) / 2
    return x0 + k * (CARD_W + CARD_GAP), CARD_BOTTOM - CARD_H


# ---------------------------------------------------------------- draw
def draw_card(c, t, k):
    u = (t - DROP[k]) / DROP_DUR
    if u <= 0:
        return
    x, y_rest = card_rest(k)
    y_start = -CARD_H - 80
    e = ease_out_back(u, 1.25)                  # fast fall, a small dip past the spot, sticks
    y = y_start + (y_rest - y_start) * e
    rot = TILT[k] * (1 - ease_out_cubic(u))
    cx, cy = x + CARD_W / 2, y + CARD_H / 2
    c.save()
    c.translate(cx, cy)
    c.rotate(rot)
    c.translate(-cx, -cy)
    c.drawRRect(rrect(x, y + 24, CARD_W, CARD_H, CARD_R), shadow_paint(0.42, 36))
    c.save()
    c.clipRRect(rrect(x, y, CARD_W, CARD_H, CARD_R), skia.ClipOp.kIntersect, True)
    c.drawImageRect(card_image(k, t), skia.Rect.MakeXYWH(x, y, CARD_W, CARD_H), CUBIC)
    c.restore()
    txt = str(k + 1)
    tw = F_NUM.measureText(txt)
    cap = F_NUM.getMetrics().fCapHeight
    c.drawString(txt, cx - tw / 2, cy + cap / 2 + 12, F_NUM, shadow_paint(0.40, 22))
    c.drawString(txt, cx - tw / 2, cy + cap / 2, F_NUM, paint(WHITE))
    c.restore()


def compose(frame, t, out):
    out[:] = frame
    surf = skia.Surface(out)
    c = surf.getCanvas()
    for k in range(3):
        draw_card(c, t, k)
    return out


MOVES = [(t0, t0 + DROP_DUR, 12) for t0 in DROP]   # (start, end, samples): motion-blur windows
SHUTTER = 0.5


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b:
            n = max(n, k)
    return n


def render_frame(frame, t, out):
    if t < DROP[0] - 0.5 / FPS:
        out[:] = frame                          # untouched before the first card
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
        print(dict(END=END, cards=[tuple(round(v) for v in card_rest(k)) for k in range(3)],
                   card_wh=(CARD_W, round(CARD_H)), lands=[round(t + DROP_DUR, 2) for t in DROP]))
