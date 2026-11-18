"""1clvid B-roll (sources/clvid/1clvid.mp4, 5.04 s + 2 s of lead-in in front = 7.04 s, 3840x2160 29.97 fps). No face at all.

"Hozir sila koʻrib turgan videola Instagram va YouTubeʼda juda koʻp prosmotrlani yigʻib oldi."

Three 9:16 short-form cards on a studio stage, playing the user's videos (sources/clvid/shorts/: mid, left, right; muted, the
voice runs on top). VIEWS and the two logos are still stand-ins.

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4     (THEME=light for the light stage)
"""
import math
import os
import subprocess
import sys

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 3840, 2160
FPS_STR, FPS = "30000/1001", 30000 / 1001
LEAD_FRAMES = 60              # silent lead-in put in front of the voice
LEAD = LEAD_FRAMES / FPS
NFRAMES = LEAD_FRAMES + 151   # the source is 151 frames
END = NFRAMES / FPS
SHUTTER = 0.5
THEME = os.environ.get("THEME", "dark")


def v(s):
    """a word's time in the source -> time in this clip"""
    return LEAD + s


# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
IN_MID = 0.03              # the middle card rises, right on the cut
IN_SIDES = 0.30            # left and right slide out from behind it
BEAT_VIDEOS = v(1.04) - 0.07   # "videola"      the three cards bump, left to right
POP_IG = v(1.73) - 0.07    # "Instagram"
POP_YT = v(2.47) - 0.07    # "YouTubeʼda"
PULL = v(3.39) - 0.10      # "koʻp"            camera pulls back, a wall of videos fills in behind
ROLL = v(3.63)             # "prosmotrlani"    counters start rolling
LAND = v(4.41)             # "yigʻib"          counters land, left to right
LAND_STEP = 0.08

VIEWS = [1_000_000, 1_000_000, 1_000_000]   # PLACEHOLDER: the real view counts go here (left, middle, right)

SFX = [  # (time, kind, peak dB, pan)
    (IN_MID, "swish", -30, 0.0),
    (IN_SIDES + 0.03, "swish", -32, 0.0),
    (BEAT_VIDEOS, "tick", -32, 0.0),
    (POP_IG + 0.03, "pop", -27, -0.45),
    (POP_YT + 0.03, "pop", -27, 0.45),
    (PULL + 0.04, "swish", -29, 0.0),
    (LAND, "tick", -27, -0.4),
    (LAND + LAND_STEP, "tick", -27, 0.0),
    (LAND + 2 * LAND_STEP, "tick", -27, 0.4),
]
MOVES = [(IN_MID, IN_MID + 0.5, 8), (IN_SIDES, IN_SIDES + 0.5, 8), (POP_IG, POP_IG + 0.28, 4), (POP_YT, POP_YT + 0.28, 4),
         (PULL, PULL + 0.75, 8)]

# ---------------------------------------------------------------- layout (px)
CX, FLOOR = W / 2, 1880
CARD_H, CARD_W, RADIUS = 1560, 1560 * 9 / 16, 60
SIDE_S, SIDE_X = 0.86, 925
PULL_CAM = 0.82
COLORS = {
    "dark": dict(card=(242, 239, 234), wall_card=(46, 42, 37), refl=0.17),
    "light": dict(card=(38, 35, 31), wall_card=(217, 210, 199), refl=0.13),
}[THEME]
BG = skia.Image.fromarray(np.array(Image.open(f"{SP}/assets/bg_{THEME}.png").convert("RGBA")), colorType=skia.kRGBA_8888_ColorType)
TF_BOLD = skia.Typeface.MakeFromFile(f"{SP}/fonts/InterDisplay-Bold.ttf")
FACE_W, FACE_H = 878, 1560
WALL_THUMBS = [skia.Image.fromarray(np.array(Image.open(f"{SP}/assets/{f}").convert("RGBA")), colorType=skia.kRGBA_8888_ColorType)
               for f in sorted(os.listdir(f"{SP}/assets")) if f.startswith("wall_")]
SAMPLING = skia.SamplingOptions(skia.FilterMode.kLinear)


class Clip:
    """one short playing from its first frame; frames are read in order, a jump (preview) restarts the decoder"""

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

    def get(self, t):
        idx = int(t * FPS + 1e-6)
        if idx != self.idx:
            if self.proc is None or idx < self.idx or idx > self.idx + 30:
                self.start(idx)
            while self.idx < idx:
                raw = self.proc.stdout.read(FACE_W * FACE_H * 4)
                self.idx += 1
            self.img = skia.Image.fromarray(np.frombuffer(raw, np.uint8).reshape(FACE_H, FACE_W, 4).copy(), colorType=skia.kRGBA_8888_ColorType)
        return self.img


CLIPS = [Clip("left"), Clip("mid"), Clip("right")]


# ---------------------------------------------------------------- easing
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lerp(a, b, k):
    return a + (b - a) * k


def ease_in_out(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_out_back(x, back=1.7):
    x = clamp(x)
    return 1 + (back + 1) * (x - 1) ** 3 + back * (x - 1) ** 2


def ease_out(x):
    return 1 - (1 - clamp(x)) ** 3


def rgb(c, a=255):
    return skia.ColorSetARGB(int(a), *c)


# ---------------------------------------------------------------- state
def cam(t):
    k = ease_in_out((t - PULL) / 0.55)
    return lerp(1.0 + 0.007 * t, PULL_CAM + 0.006 * max(0, t - PULL), k)


def card_pose(i, t):
    """-> (x offset, scale, y lift) of card i (0 left, 1 middle, 2 right) in stage units"""
    if i == 1:
        return 0.0, 1.0, (1 - ease_out_back((t - IN_MID) / 0.46, 1.1)) * 1900
    side = -1 if i == 0 else 1
    k = ease_out_back((t - IN_SIDES) / 0.48, 1.25)
    return side * SIDE_X * k, lerp(0.74, SIDE_S, clamp(k)), 0.0


def bump(i, t):
    """the "videola" beat, plus the named card leaning in on its platform"""
    x = (t - BEAT_VIDEOS - i * 0.05) / 0.26
    s = 1 + 0.035 * math.sin(math.pi * clamp(x)) if 0 <= x <= 1 else 1.0
    for idx, start in ((0, POP_IG), (2, POP_YT)):
        if i == idx:
            end = POP_YT if idx == 0 else PULL
            s *= 1 + 0.05 * ease_out((t - start) / 0.22) * (1 - ease_in_out((t - end) / 0.25))
    return s


def dim(i, t):
    """the cards not being named step back while each platform is named"""
    on = {0: (POP_YT, PULL), 1: (POP_IG, PULL), 2: (POP_IG, POP_YT)}[i]
    k = ease_in_out((t - on[0]) / 0.2) * (1 - ease_in_out((t - on[1]) / 0.25))
    return 0.42 * k


def fmt_views(n):
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1000:
        return f"{int(n / 1000)}K"
    return str(int(n))


# ---------------------------------------------------------------- drawing
def draw_face(c, i, t):
    c.drawImageRect(CLIPS[i].get(t), skia.Rect.MakeLTRB(-CARD_W / 2, -CARD_H, CARD_W / 2, 0), SAMPLING)


def card_rrect():
    return skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-CARD_W / 2, -CARD_H, CARD_W / 2, 0), RADIUS, RADIUS)


def draw_card(c, i, t):
    """card with its bottom centre at the origin"""
    c.save()
    c.clipRRect(card_rrect(), True)
    draw_face(c, i, t)
    d = dim(i, t)
    if d > 0:
        c.drawPaint(skia.Paint(Color=rgb((8, 7, 6), 255 * d)))
    c.restore()
    c.drawRRect(card_rrect(), skia.Paint(Color=rgb((255, 255, 255), 34), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4))  # keeps dark videos off the dark stage


def draw_reflection(c, i, t):
    c.saveLayer(skia.Rect.MakeLTRB(-CARD_W / 2 - 4, 0, CARD_W / 2 + 4, 420), None)
    c.save()
    c.scale(1, -1)
    draw_card(c, i, t)
    c.restore()
    mask = skia.Paint(BlendMode=skia.BlendMode.kDstIn, Shader=skia.GradientShader.MakeLinear(
        [skia.Point(0, 0), skia.Point(0, 400)], [rgb((0, 0, 0), 255 * COLORS["refl"]), rgb((0, 0, 0), 0)]))
    c.drawRect(skia.Rect.MakeLTRB(-CARD_W / 2 - 4, 0, CARD_W / 2 + 4, 420), mask)
    c.restore()


def draw_shadow(c):
    sh = skia.Paint(Color=rgb((0, 0, 0), 120), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 70))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-CARD_W / 2 + 26, -CARD_H + 60, CARD_W / 2 - 26, 16), RADIUS, RADIUS), sh)
    floor = skia.Paint(Color=rgb((0, 0, 0), 150), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 24))
    c.drawOval(skia.Rect.MakeLTRB(-CARD_W / 2, -16, CARD_W / 2, 26), floor)


def logo_shadow(c, s):
    p = skia.Paint(Color=rgb((0, 0, 0), 80), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s * 0.045))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-s / 2, -s / 2 + s * 0.035, s / 2, s / 2 + s * 0.035), s * 0.22, s * 0.22), p)


def draw_instagram(c, s):
    """STAND-IN drawn in code until the user uploads the logo; the brand gradient lives only inside the logo"""
    logo_shadow(c, s)
    shader = skia.GradientShader.MakeRadial(skia.Point(-s * 0.26, s * 0.56), s * 1.16,
                                            [rgb((254, 218, 117)), rgb((250, 126, 30)), rgb((214, 41, 118)), rgb((150, 47, 191)), rgb((79, 91, 213))],
                                            [0.0, 0.28, 0.55, 0.78, 1.0])
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-s / 2, -s / 2, s / 2, s / 2), s * 0.225, s * 0.225), skia.Paint(Shader=shader, AntiAlias=True))
    st = skia.Paint(Color=skia.ColorWHITE, AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=s * 0.068)
    r = s * 0.29
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-r, -r, r, r), s * 0.15, s * 0.15), st)
    c.drawCircle(0, 0, s * 0.135, st)
    c.drawCircle(s * 0.165, -s * 0.165, s * 0.038, skia.Paint(Color=skia.ColorWHITE, AntiAlias=True))


def draw_youtube(c, s):
    """STAND-IN drawn in code until the user uploads the logo"""
    w, h = s * 1.2, s * 0.84
    p = skia.Paint(Color=rgb((0, 0, 0), 80), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s * 0.045))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w / 2, -h / 2 + s * 0.035, w / 2, h / 2 + s * 0.035), s * 0.2, s * 0.2), p)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), s * 0.2, s * 0.2), skia.Paint(Color=rgb((255, 0, 0)), AntiAlias=True))
    tri = skia.Path()
    a = s * 0.19
    tri.moveTo(-a * 0.8, -a).lineTo(a * 1.05, 0).lineTo(-a * 0.8, a).close()
    c.drawPath(tri, skia.Paint(Color=skia.ColorWHITE, AntiAlias=True))


def draw_popped(c, x, y, s, start, t, fn, twist):
    k = (t - start) / 0.30
    if k <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(twist * (1 - ease_out(k)))
    sc = lerp(0.45, 1.0, ease_out_back(k, 2.0))
    c.scale(sc, sc)
    c.saveLayerAlpha(None, int(255 * clamp(k / 0.28)))
    fn(c, s)
    c.restore()
    c.restore()


def draw_eye(c, s):
    path = skia.Path()
    path.moveTo(-s, 0).quadTo(0, -s * 1.15, s, 0).quadTo(0, s * 1.15, -s, 0).close()
    c.drawPath(path, skia.Paint(Color=skia.ColorWHITE, AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=s * 0.19, StrokeJoin=skia.Paint.kRound_Join))
    c.drawCircle(0, 0, s * 0.3, skia.Paint(Color=skia.ColorWHITE, AntiAlias=True))


def draw_counter(c, i, t):
    k = (t - ROLL + 0.1) / 0.24
    if k <= 0:
        return
    land = LAND + i * LAND_STEP
    roll = clamp((int(t * FPS + 1e-6) / FPS - ROLL) / (land - ROLL))  # per frame, so digits don't ghost under motion blur
    n = VIEWS[i] * roll ** 2.2
    txt = fmt_views(n if roll < 1 else VIEWS[i])
    font = skia.Font(TF_BOLD, 196)
    tw = font.measureText("0.0M") + 40    # fixed width: the pill doesn't jitter while digits roll
    eye = 72
    pw, ph = tw + eye * 2 + 138, 300
    pulse = 1 + 0.07 * math.sin(math.pi * clamp((t - land) / 0.22)) if t >= land else 1.0
    c.save()
    c.translate(0, -180 - (1 - ease_out_back(k, 1.6)) * 60)
    c.scale(pulse, pulse)
    c.saveLayerAlpha(None, int(255 * clamp(k / 0.3)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-pw / 2, -ph / 2, pw / 2, ph / 2), ph / 2, ph / 2), skia.Paint(Color=rgb((14, 13, 12), 225), AntiAlias=True))
    c.save()
    c.translate(-pw / 2 + 56 + eye, 0)
    draw_eye(c, eye)
    c.restore()
    x = pw / 2 - 66 - font.measureText(txt)
    c.drawString(txt, x, 70, font, skia.Paint(Color=skia.ColorWHITE, AntiAlias=True))
    c.restore()
    c.restore()


def draw_wall(c, t):
    """"juda koʻp": the rest of the feed fills the wall behind the three, outward from the centre"""
    if t < PULL:
        return
    cw, ch, gap = 340, 604, 72
    p = skia.Paint(AntiAlias=True)
    for row in range(4):
        for col in range(-6, 7):
            x = col * (cw + gap)
            y = -70 - row * (ch + gap)
            d = math.hypot(x, y + 900) / 2900
            k = (t - PULL - 0.04 - d * 0.42) / 0.24
            if k <= 0:
                continue
            s = lerp(0.5, 1.0, ease_out_back(k, 1.5))
            p.setAlphaf(clamp(k / 0.4))
            r = skia.Rect.MakeXYWH(x - cw * s / 2, y - ch / 2 - ch * s / 2, cw * s, ch * s)
            c.save()
            c.clipRRect(skia.RRect.MakeRectXY(r, 24, 24), True)
            c.drawImageRect(WALL_THUMBS[(row * 5 + col * 7) % len(WALL_THUMBS)], r, SAMPLING, p)
            c.restore()


def scene(c, t):
    c.drawImage(BG, 0, 0)
    z = cam(t)
    c.save()
    c.translate(CX, FLOOR)
    c.scale(z, z)
    draw_wall(c, t)
    poses = [card_pose(i, t) for i in range(3)]
    shown = [i for i in (0, 2, 1) if i == 1 or t >= IN_SIDES]
    for i in shown:
        x, s, lift = poses[i]
        c.save()
        c.translate(x, 0)
        c.scale(s * bump(i, t), s * bump(i, t))
        if lift < 300:
            draw_reflection(c, i, t)
        c.restore()
    for i in shown:
        x, s, lift = poses[i]
        c.save()
        c.translate(x, lift)
        c.scale(s * bump(i, t), s * bump(i, t))
        draw_shadow(c)
        draw_card(c, i, t)
        draw_counter(c, i, t)
        if i == 0:
            draw_popped(c, -CARD_W / 2 + 70, -CARD_H + 70, 520, POP_IG, t, draw_instagram, -14)
        if i == 2:
            draw_popped(c, CARD_W / 2 - 70, -CARD_H + 40, 520, POP_YT, t, draw_youtube, 14)
        c.restore()
    c.restore()


def blur_samples(t):
    return max([n for a, b, n in MOVES if a <= t < b], default=1)


def render_frame(t):
    n = blur_samples(t)
    arr = np.zeros((H, W, 4), np.uint8)
    surf = skia.Surface(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    if n == 1:
        scene(surf.getCanvas(), t)
        return arr
    acc = np.zeros((H, W, 4), np.float32)
    for k in range(n):
        scene(surf.getCanvas(), t + (k + 0.5) / n * SHUTTER / FPS)
        acc += arr
    return (acc / n + 0.5).astype(np.uint8)


def preview(times):
    os.makedirs(f"{SP}/prev", exist_ok=True)
    tiles = []
    for t in times:
        im = Image.fromarray(render_frame(t)).convert("RGB").resize((960, 540), Image.LANCZOS)
        tiles.append(im)
    cols = 4
    rows = math.ceil(len(tiles) / cols)
    sheet = Image.new("RGB", (cols * 960, rows * 540))
    for i, im in enumerate(tiles):
        sheet.paste(im, (i % cols * 960, i // cols * 540))
    sheet.save(f"{SP}/prev/sheet_{THEME}.jpg", quality=90)


def full(out_path):
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    for i in range(NFRAMES):
        enc.stdin.write(render_frame(i / FPS).tobytes())
        if i % 30 == 0:
            print(f"  frame {i}/{NFRAMES}", flush=True)
    enc.stdin.close()
    enc.wait()
    print("frames", NFRAMES, "->", out_path)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "preview":
        preview([float(x) for x in sys.argv[2:]])
    elif cmd == "still":
        Image.fromarray(render_frame(float(sys.argv[2]))).convert("RGB").save(f"{SP}/prev/still_{THEME}_{sys.argv[2]}.jpg", quality=92)
    elif cmd == "full":
        full(sys.argv[2])
