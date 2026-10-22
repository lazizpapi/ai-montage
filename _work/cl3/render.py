"""cl3 montage (sources/clauds/cl3.mp4, 7.67 s, 3840x2160 29.97 fps): the plan of the video, on green paper.

"Bugungi videoda Jev AI oʻzi bu nima, u bilan yaratgan uch xil proyektim va siz oʻzingiz qanaqa qilib Jev AI'dan
 foydalanishingizni koʻrsatib beraman."

P00   0.84-1.20  push: the footage slides out to the left, the green paper comes in from the right.
P01   1.14-2.22  page 1: the Jev AI icon pops on the left; "Jev AI, / Bu nima?" is hand-written on the right
                 (Excalifont, yellow) with the yellow arrow to the icon ("Jev AI oʻzi bu nima").
P02   2.22-3.60  everything goes up; three blurred 16:9 video cards pop up in a row, numbered 1 2 3, the third
                 by "xil" ("u bilan yaratgan uch xil proyektim").
P03   3.60-end   everything goes up again; the 🫵 emoji pops middle-left on "siz" and pokes on "oʻzingiz";
                 "Jev AI ni / ishlatish yo’li" is hand-written beside it, big. Holds to the last frame.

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
SRC = f"{ROOT}/sources/clauds/cl3.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 3840, 2160
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 230
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds)
# words (MMS_FA): Bugungi 0.08 · videoda 0.42 · Jev AI 0.82–1.26 · oʻzi 1.34 · bu 1.52 · nima 1.70–1.91 ·
#        u 2.10 · bilan 2.17 · yaratgan 2.39 · uch 2.85 · xil 2.99 · proyektim 3.15–3.61 · va 3.71 · siz 3.97–4.15 ·
#        oʻzingiz 4.35 · qanaqa 4.63 · qilib 4.91 · Jev AI'dan 5.13–5.66 · foydalanishingizni 5.70–6.40 ·
#        koʻrsatib 6.76 · beraman 7.22–7.58
PUSH = (0.84, 1.20)              # footage out to the left, paper in from the right
# P01
JEV_POP = 1.14                   # end of "Jev AI", as the paper lands
HAND1 = [  # (line, [(word, start, end)]); the user's words: "Jev AI, Bu nema" (STT for "bu nima")
    ("Jev AI,", [("Jev AI,", 1.22, 1.50)]),
    ("Bu nima?", [("Bu", 1.52, 1.64), ("nima?", 1.68, 1.94)]),
]
ARROW1 = (1.58, 1.90)            # the arrow draws on towards the icon
# P02
SCROLL = [(2.20, 2.58), (3.60, 4.00)]   # the page goes up by one screen: "u bilan", "va siz"
CARD_POP = [2.44, 2.70, 2.96]    # "yaratgan", "uch", "xil"
# P03
EMOJI_POP = 3.90                 # "siz"
EMOJI_POKE = 4.33                # "oʻzingiz": a little jab at the viewer
HAND3 = [  # the user's words, verbatim but for the typo "ishlatihs"
    ("Jev AI ni", [("Jev AI ni", 4.62, 5.36)]),            # "qanaqa qilib Jev AI'dan"
    ("ishlatish yo’li", [("ishlatish", 5.42, 5.96), ("yo’li", 6.00, 6.34)]),   # "foydalanishingizni"
]

# sounds (sfx.py): (time, kind, peak dB, pan -1..1)
SFX = [
    (PUSH[0] + 0.02, "swish", -30, 0.3),
    (JEV_POP + 0.06, "pop", -27, -0.45),
    (CARD_POP[0] + 0.05, "tick", -31, -0.5),
    (CARD_POP[1] + 0.05, "tick", -31, 0.0),
    (CARD_POP[2] + 0.05, "tick", -31, 0.5),
    (EMOJI_POP + 0.06, "pop", -27, -0.4),
]

# ---------------------------------------------------------------- look
WHITE = (255, 255, 255)
YELLOW = (255, 212, 59)          # #ffd43b, as cl1: handwriting, arrow
# page 1
JEV_C, JEV_SIZE = (1220.0, 1170.0), 960.0
HAND1_X, HAND1_BASE, HAND1_LEAD, HAND1_SIZE = 2260.0, 800.0, 270.0, 250.0
ARROW1_TAIL, ARROW1_TIP = (2400.0, 1240.0), (1820.0, 1400.0)
# page 2
CARD_W, CARD_GAP, CARD_R = 1060.0, 110.0, 44.0
CARD_H = CARD_W * 9 / 16
CARD_CY = 1080.0
NUM_SIZE = 380.0
# page 3
EMOJI_C, EMOJI_H = (1060.0, 1090.0), 1050.0
HAND3_X, HAND3_BASE, HAND3_LEAD, HAND3_SIZE = 1800.0, 1000.0, 300.0, 270.0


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


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


TF = {
    "U900": skia.Typeface.MakeFromFile(f"{SP}/fonts/Urbanist-900.ttf"),
    "EX": skia.Typeface.MakeFromFile(f"{SP}/fonts/Excalifont-Regular.ttf"),
}


def font(name, size):
    f = skia.Font(TF[name], size)
    f.setSubpixel(True)
    f.setHinting(skia.FontHinting.kNone)
    f.setLinearMetrics(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


F_HAND1 = font("EX", HAND1_SIZE)
F_HAND3 = font("EX", HAND3_SIZE)
F_NUM = font("U900", NUM_SIZE)

SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())


def to_skia(arr):
    arr = np.ascontiguousarray(arr)
    return skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)


def load(name):
    return to_skia(np.array(Image.open(f"{SP}/assets/{name}").convert("RGBA"))).withDefaultMipmaps()


BG = load("bg_paper.png")                  # 4224x2376, centred
BG_X, BG_Y = (W - BG.width()) / 2, (H - BG.height()) / 2
IMG_ARROW = load("arrow.png")
IMG_JEV = load("jev.png")
IMG_EMOJI = load("emoji.png")
ARROW_TAIL_SRC, ARROW_TIP_SRC = (292.0, 5.0), (2.0, 250.0)   # in arrow.png px (as cl1)
CARDS = [np.load(f"{SP}/assets/card{k}.npy") for k in (1, 2, 3)]
_card_cache = {}


def card_image(k, t):
    """the blurred card video k at time t (it starts playing when the card pops)"""
    clip = CARDS[k]
    i = int(clamp((t - CARD_POP[k] + 0.2) * FPS, 0, len(clip) - 1))
    key = (k, i)
    if key not in _card_cache:
        if len(_card_cache) > 12:
            _card_cache.clear()
        f = clip[i]
        _card_cache[key] = to_skia(np.dstack([f, np.full(f.shape[:2], 255, np.uint8)]))
    return _card_cache[key]


# ---------------------------------------------------------------- B-roll pieces (page coordinates)
def scroll_y(t):
    """how far the content has gone up, px"""
    return sum(H * ease_in_out_cubic(prog(t, s)) for s in SCROLL)


def hand_reveal_x(t, words, line, f):
    """x (from the line start) written so far"""
    x = 0.0
    for w_txt, t0, t1 in words:
        idx = line.find(w_txt)
        xa = f.measureText(line[:idx])
        xb = f.measureText(line[:idx + len(w_txt)])
        if t >= t1:
            x = xb
        elif t > t0:
            x = lerp(xa, xb, (t - t0) / (t1 - t0))
    return x


def draw_hand(c, t, lines, x0, base0, lead, f, size):
    for k, (line, words) in enumerate(lines):
        xr = hand_reveal_x(t, words, line, f)
        if xr <= 0:
            continue
        base = base0 + k * lead
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x0 - 40, base - size * 1.2, x0 + xr + 2, base + size * 0.6))
        c.drawString(line, x0 + 2, base + 5, f, shadow_paint(0.22, 6))
        c.drawString(line, x0, base, f, paint(YELLOW))
        c.restore()


def draw_arrow(c, t, span, tail, tip):
    """arrow.png placed so its tail and tip land on these points, drawn on from the tail"""
    k = ease_in_out_cubic(prog(t, span))
    if k <= 0:
        return
    vx, vy = tip[0] - tail[0], tip[1] - tail[1]
    sx, sy = ARROW_TIP_SRC[0] - ARROW_TAIL_SRC[0], ARROW_TIP_SRC[1] - ARROW_TAIL_SRC[1]
    s = math.hypot(vx, vy) / math.hypot(sx, sy)
    rot = math.degrees(math.atan2(vy, vx) - math.atan2(sy, sx))
    c.save()
    if k < 1:
        # draw-on: a half-plane that sweeps from the tail to the tip
        L = math.hypot(vx, vy)
        ux, uy = vx / L, vy / L
        reach = (L + 60) * k
        cxp, cyp = tail[0] + ux * reach, tail[1] + uy * reach
        nxp, nyp = -uy, ux
        big = 3000
        clip = skia.Path()
        clip.moveTo(tail[0] - ux * 400 + nxp * big, tail[1] - uy * 400 + nyp * big)
        clip.lineTo(cxp + nxp * big, cyp + nyp * big)
        clip.lineTo(cxp - nxp * big, cyp - nyp * big)
        clip.lineTo(tail[0] - ux * 400 - nxp * big, tail[1] - uy * 400 - nyp * big)
        clip.close()
        c.clipPath(clip, skia.ClipOp.kIntersect, True)
    c.translate(*tail)
    c.rotate(rot)
    c.scale(s, s)
    c.translate(-ARROW_TAIL_SRC[0], -ARROW_TAIL_SRC[1])
    p = skia.Paint(AntiAlias=True)
    p.setImageFilter(skia.ImageFilters.DropShadow(0, 4 / s, 5 / s, 5 / s, skia.Color4f(0, 0, 0, 0.22)))
    c.drawImage(IMG_ARROW, 0, 0, SMP, p)
    c.restore()


def draw_pop_image(c, img, t, t0, center, w, h, bob_amp=7.0, tilt=-16.0, extra_scale=1.0):
    """twist-pop (as cl1's Jev icon) then a slow bob"""
    if t < t0:
        return
    u = (t - t0) / 0.34
    s = (0.35 + 0.65 * ease_out_back(u, 2.2)) * extra_scale
    rot = tilt * (1 - ease_out_cubic(u))
    a = smooth(u / 0.25)
    bob = bob_amp * math.sin(2 * math.pi * (t - t0) / 2.2)
    c.save()
    c.translate(center[0], center[1] + bob)
    c.rotate(rot)
    c.scale(s, s)
    p = skia.Paint(AntiAlias=True, Alphaf=a)
    sz = max(w, h)
    p.setImageFilter(skia.ImageFilters.DropShadow(0, sz * 0.03, sz * 0.04, sz * 0.04, skia.Color4f(0, 0, 0, 0.30)))
    c.drawImageRect(img, skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), CUBIC, p)
    c.restore()


def card_rect(k):
    x0 = W / 2 - (3 * CARD_W + 2 * CARD_GAP) / 2
    return x0 + k * (CARD_W + CARD_GAP), CARD_CY - CARD_H / 2


def draw_cards(c, t, y0):
    for k in range(3):
        t0 = CARD_POP[k]
        if t < t0:
            continue
        u = (t - t0) / 0.32
        s = 0.62 + 0.38 * ease_out_back(u, 1.9)
        a = smooth(u / 0.2)
        rise = 70 * (1 - ease_out_cubic(u))
        x, y = card_rect(k)
        y += y0 + rise
        cx, cy = x + CARD_W / 2, y + CARD_H / 2
        c.save()
        c.translate(cx, cy)
        c.scale(s, s)
        c.translate(-cx, -cy)
        if a < 0.998:
            c.saveLayer(None, skia.Paint(Alphaf=a))
        c.drawRRect(rrect(x, y + 22, CARD_W, CARD_H, CARD_R), shadow_paint(0.34, 34))
        c.save()
        c.clipRRect(rrect(x, y, CARD_W, CARD_H, CARD_R), skia.ClipOp.kIntersect, True)
        c.drawImageRect(card_image(k, t), skia.Rect.MakeXYWH(x, y, CARD_W, CARD_H), CUBIC)
        c.restore()
        # the number, a beat after its card
        un = (t - t0 - 0.06) / 0.26
        if un > 0:
            ns = 0.5 + 0.5 * ease_out_back(un, 2.4)
            na = smooth(un / 0.2)
            txt = str(k + 1)
            tw = F_NUM.measureText(txt)
            cap = F_NUM.getMetrics().fCapHeight
            c.save()
            c.translate(cx, cy)
            c.scale(ns, ns)
            c.drawString(txt, -tw / 2, cap / 2 + 12, F_NUM, shadow_paint(0.40 * na, 22))
            c.drawString(txt, -tw / 2, cap / 2, F_NUM, paint(WHITE, na))
            c.restore()
        if a < 0.998:
            c.restore()
        c.restore()


def emoji_poke(t):
    """a quick jab towards the viewer on 'oʻzingiz'"""
    u = (t - EMOJI_POKE) / 0.30
    if u <= 0 or u >= 1:
        return 1.0
    return 1 + 0.09 * math.sin(math.pi * u) ** 2


def draw_broll(c, t):
    k = ease_in_out_cubic(prog(t, PUSH))
    if k <= 0:
        return
    left = W * (1 - k)
    if k < 1:
        # the sheet's leading edge casts a soft shadow on the footage to its left
        sh = skia.Paint(Shader=skia.GradientShader.MakeLinear(
            [skia.Point(left - 150, 0), skia.Point(left, 0)],
            [skia.ColorSetARGB(0, 0, 0, 0), skia.ColorSetARGB(82, 0, 0, 0)]))
        c.drawRect(skia.Rect.MakeLTRB(left - 150, 0, left, H), sh)
    c.save()
    c.translate(left, 0)
    c.clipRect(skia.Rect.MakeXYWH(0, 0, W, H))
    c.drawImage(BG, BG_X, BG_Y, CUBIC)
    sy = scroll_y(t)
    # page 1
    if sy < H:
        c.save()
        c.translate(0, -sy)
        draw_pop_image(c, IMG_JEV, t, JEV_POP, JEV_C, JEV_SIZE, JEV_SIZE)
        draw_hand(c, t, HAND1, HAND1_X, HAND1_BASE, HAND1_LEAD, F_HAND1, HAND1_SIZE)
        draw_arrow(c, t, ARROW1, ARROW1_TAIL, ARROW1_TIP)
        c.restore()
    # page 2
    if 0 < sy < 2 * H:
        draw_cards(c, t, H - sy)
    # page 3
    if sy > H:
        c.save()
        c.translate(0, 2 * H - sy)
        ew = EMOJI_H * IMG_EMOJI.width() / IMG_EMOJI.height()
        draw_pop_image(c, IMG_EMOJI, t, EMOJI_POP, EMOJI_C, ew, EMOJI_H, bob_amp=9.0, tilt=14.0,
                       extra_scale=emoji_poke(t))
        draw_hand(c, t, HAND3, HAND3_X, HAND3_BASE, HAND3_LEAD, F_HAND3, HAND3_SIZE)
        c.restore()
    c.restore()


# ---------------------------------------------------------------- frame
def compose(frame, t, out):
    surf = skia.Surface(out)
    c = surf.getCanvas()
    k = ease_in_out_cubic(prog(t, PUSH))
    if k < 1:
        vid = skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
        c.clear(skia.ColorBLACK)
        c.drawImage(vid, -W * k, 0)
    draw_broll(c, t)
    return out


MOVES = [  # (start, end, samples): windows where something moves fast enough to need motion blur
    (*PUSH, 14), (JEV_POP, JEV_POP + 0.36, 10), *[(a, b, 12) for a, b in SCROLL],
    *[(t0, t0 + 0.34, 6) for t0 in CARD_POP], (EMOJI_POP, EMOJI_POP + 0.36, 10), (EMOJI_POKE, EMOJI_POKE + 0.3, 4),
]
SHUTTER = 0.5


def blur_samples(t):
    n = 1
    for a, b, k in MOVES:
        if a - 0.5 / FPS < t < b:
            n = max(n, k)
    return n


def render_frame(frame, t, out):
    if t < PUSH[0] - 0.5 / FPS:
        out[:] = frame                          # untouched before the push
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
        print(dict(END=END, hand1_w=[F_HAND1.measureText(l) for l, _ in HAND1],
                   hand3_w=[F_HAND3.measureText(l) for l, _ in HAND3],
                   cards=[tuple(round(v) for v in card_rect(k)) for k in range(3)], card_wh=(CARD_W, round(CARD_H)),
                   emoji_wh=(round(EMOJI_H * IMG_EMOJI.width() / IMG_EMOJI.height()), EMOJI_H)))
