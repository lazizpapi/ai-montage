"""1.2 montage: "Claude -> Telegram bot -> server -> your profile" process flow on white grid paper.

python render.py preview 0.7 2.3 4.0 7.7   # stills -> prev/t_*.png + prev/sheet.jpg
python render.py still 4.0                 # one full-res still -> prev/still_4.00.png
python render.py info                      # derived geometry
python render.py full video_noaudio.mp4    # full render, video only

Every frame is a pure function of t. Times come from transcript.json (MMS_FA forced alignment).
Canvas coordinates = frame pixels at the final full view (zoom 1.0); the camera moves over the canvas.
"""
import math
import os
import subprocess
import sys

import imageio_ffmpeg
import numpy as np
import skia
from PIL import Image, ImageDraw, ImageFont

ROOT = "/Users/smartbook/Documents/ai-montage"
JOB = os.path.join(ROOT, "_work/1.2")
SRC = os.path.join(ROOT, "1.2.mp4")
FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H = 1920, 1080
FPS_NUM, FPS_DEN = 24000, 1001
FPS = FPS_NUM / FPS_DEN
NFRAMES = 194

# ---------------------------------------------------------------- timeline (from motion_scenario.md)
SCENES = [
    # id, anchor, start, end, template
    ("B01", "Sababi,", 0.00, 0.56, "plain"),
    ("B02", "bu videoda … koʻrsatib beraman", 0.56, 8.10, "T20+T11 process flow"),
]
CUT = 0.56                                 # hard cut to the grid, on "bu"

HEAD_T = [(0.60, "Bu "), (0.74, "videoda:")]  # typed header, on "bu" / "videoda"

POP_CLAUDE = 1.18                          # "Claude" 1.26
LBL_CLAUDE = 1.26
ARR1 = (1.60, 0.32)                        # "yordamida"
POP_BOT = 1.96                             # "Telegram" 2.04
LBL_BOT = 2.04
VERB1 = 2.60                               # "yaratib"
BOT_ALIVE = 2.80

PAN1 = (3.10, 3.40)
POP_SERVER = 3.30                          # "serverga" 3.38
LBL_SERVER = 3.38
ARR2 = (3.40, 0.22)
DEPLOY = (3.86, 4.14)                      # "joylab" 3.86
LEDS = (4.14, 4.18, 4.22)
VERB2 = 3.86

PAN2 = (4.22, 4.46)
POP_PROFILE = 4.40                         # "shaxsiy" 4.46
POP_TG_BADGE = 5.22                        # "Telegram" 5.30
LBL_PROFILE = 5.71                         # "profilingizga"
ARR3 = (6.62, 0.26)                        # "ulashni" 6.62
VERB3 = 6.62
DONE = 6.88

PULL = (6.92, 7.28)                        # "ham koʻrsatib"
STEPS = (7.24, 7.34, 7.44)                 # "koʻrsatib" 7.15

# camera keys: (t, cx, cy, zoom, easing of the segment that ENDS at this key)
CAM = [
    (CUT, 470, 510, 1.6, None),
    (PAN1[0], 530, 510, 1.6, "lin"),
    (PAN1[1], 975, 510, 1.6, "io"),
    (PAN2[0], 1005, 510, 1.6, "lin"),
    (PAN2[1], 1455, 510, 1.6, "io"),
    (PULL[0], 1495, 510, 1.6, "lin"),
    (PULL[1], 978, 510, 1.05, "io"),
    (8.10, 978, 510, 1.066, "lin"),
]
MOVES = [PAN1, PAN2, PULL]                 # motion-blurred windows (12 sub-frames)

# ---------------------------------------------------------------- design
INK = 0xFF178FCC
GRID = 0xFFE5E5E5
TG = 0xFF039BE5                            # sampled from telegram.png
ORANGE = 0xFFD97757
SLATE, SLATE2, SLATE3 = 0xFF2B3440, 0xFF4A5868, 0xFF6B7A8C
LED_OFF, GREEN = 0xFF8A96A3, 0xFF3CCF6E
WHITE = 0xFFFFFFFF

CELL = 130
ROW_Y = 540
TILE = 230                                 # tile glyphs are drawn in 200-unit local space, scaled by K
K = TILE / 200
XS = [255, 735, 1215, 1695]                # Claude, bot, server, profile
LABELS = ["Claude", "Telegram bot", "Server", "Profilingiz"]
LBL_Y = 725
ARROWS = [(XS[i] + TILE / 2 + 18, XS[i + 1] - TILE / 2 - 18) for i in range(3)]
VERBS = ["yaratish", "joylash", "ulash"]
VERB_Y = 492
HEAD_X, HEAD_Y = 140, 330
CHAR_T = 0.04                              # typing: seconds per character
CHAR_ANIM = 0.12

FONTS = os.path.join(JOB, "fonts")
TF_BOLD = skia.Typeface.MakeFromFile(os.path.join(FONTS, "Urbanist-Bold.ttf"))
TF_XBOLD = skia.Typeface.MakeFromFile(os.path.join(FONTS, "Urbanist-ExtraBold.ttf"))
TF_BITAL = skia.Typeface.MakeFromFile(os.path.join(FONTS, "Urbanist-BoldItalic.ttf"))
F_HEAD = skia.Font(TF_BITAL, 70)
F_LBL = skia.Font(TF_BOLD, 52)
F_VERB = skia.Font(TF_BITAL, 39)
F_STEP = skia.Font(TF_XBOLD, 32)
for f in (F_HEAD, F_LBL, F_VERB, F_STEP):
    f.setEdging(skia.Font.Edging.kAntiAlias)
    f.setSubpixel(True)

IMG_CLAUDE = skia.Image.open(os.path.join(JOB, "assets/claude.png")).withDefaultMipmaps()
IMG_TG = skia.Image.open(os.path.join(JOB, "assets/telegram.png")).withDefaultMipmaps()
SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


# ---------------------------------------------------------------- easing
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def ease_io(p):
    return 4 * p ** 3 if p < 0.5 else 1 - (-2 * p + 2) ** 3 / 2


def ease_out(p):
    return 1 - (1 - p) ** 3


def out_back(p, s=2.2):
    u = p - 1
    return 1 + (s + 1) * u ** 3 + s * u ** 2


def pop(t, t0, dur=0.22, rot0=25.0, s0=0.5):
    """twist pop: (scale, angle, alpha) or None before t0"""
    if t < t0:
        return None
    p = clamp((t - t0) / dur)
    return s0 + (1 - s0) * out_back(p), rot0 * (1 - ease_out(p)), clamp(p / 0.3)


def camera(t):
    if t <= CAM[0][0]:
        return CAM[0][1:4]
    for (t0, x0, y0, z0, _), (t1, x1, y1, z1, e) in zip(CAM, CAM[1:]):
        if t <= t1:
            p = (t - t0) / (t1 - t0)
            p = ease_io(p) if e == "io" else p
            z = math.exp(math.log(z0) + (math.log(z1) - math.log(z0)) * p)
            return x0 + (x1 - x0) * p, y0 + (y1 - y0) * p, z
    return CAM[-1][1:4]


# ---------------------------------------------------------------- primitives
def paint(color, alpha=1.0, stroke=0.0, blur=0.0):
    p = skia.Paint(AntiAlias=True, Color=color)
    if alpha < 1:
        p.setAlphaf(p.getAlphaf() * alpha)
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(stroke)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur > 0.15:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def typed(c, t, t0, text, font, x, y, color=INK, align="left"):
    """letter typing: each char fades in, un-blurs and rises 6 px; 0.04 s per char"""
    if t < t0:
        return
    full = font.measureText(text)
    x0 = x - full / 2 if align == "center" else x
    for i, ch in enumerate(text):
        if ch == " ":
            continue
        p = clamp((t - t0 - i * CHAR_T) / CHAR_ANIM)
        if p <= 0:
            break
        e = ease_out(p)
        c.drawString(ch, x0 + font.measureText(text[:i]), y + 6 * (1 - e), font, paint(color, e, blur=3.5 * (1 - e)))


def keycap(c, alpha=1.0):
    r = skia.RRect.MakeRectXY(skia.Rect(-100, -100, 100, 100), 44, 44)
    c.save()
    c.translate(0, 14)
    c.drawRRect(r, paint(0xFF000000, 0.16 * alpha, blur=18))
    c.restore()
    c.save()
    c.translate(0, 2)
    c.drawRRect(r, paint(0xFF000000, 0.10 * alpha, blur=2.5))
    c.restore()
    c.drawRRect(r, paint(WHITE, alpha))
    c.drawRRect(r, paint(0xFFE3E3E3, alpha, stroke=1.5))


def inner_rrect(size=156):
    return skia.RRect.MakeRectXY(skia.Rect(-size / 2, -size / 2, size / 2, size / 2), size * 0.22, size * 0.22)


def tg_badge(c, x, y, r):
    c.drawCircle(x, y, r + 5, paint(WHITE))
    c.drawImageRect(IMG_TG, skia.Rect(x - r, y - r, x + r, y + r), SAMP)


def robot(c, t):
    """white flat robot head, tile-local; eyes closed until BOT_ALIVE, then blink open; antenna tip turns orange"""
    w = paint(WHITE)
    c.drawRoundRect(skia.Rect(-46, -27, 46, 43), 20, 20, w)
    c.drawRoundRect(skia.Rect(-56, -5, -44, 21), 4, 4, w)
    c.drawRoundRect(skia.Rect(44, -5, 56, 21), 4, 4, w)
    c.drawLine(0, -27, 0, -42, paint(WHITE, stroke=6))
    alive = clamp((t - BOT_ALIVE) / 0.06)
    c.drawCircle(0, -47, 9, paint(ORANGE if alive >= 1 else WHITE))
    # eyes: closed line -> open circle with a small overshoot
    o = 0.0 if t < BOT_ALIVE else clamp(out_back(clamp((t - BOT_ALIVE) / 0.12), 2.5), 0, 1.25)
    for ex in (-20, 20):
        c.save()
        c.translate(ex, 5)
        c.scale(1, max(0.22, o))
        c.drawRoundRect(skia.Rect(-10, -10, 10, 10), 10, 10, paint(TG))
        c.restore()
    c.drawRoundRect(skia.Rect(-15, 24, 15, 30), 3, 3, paint(TG))


def draw_claude(c, t):
    c.drawImageRect(IMG_CLAUDE, skia.Rect(-78, -78, 78, 78), SAMP)


def draw_bot(c, t):
    c.drawRRect(inner_rrect(), paint(TG))
    robot(c, t)
    tg_badge(c, 68, 68, 24)


def draw_server(c, t):
    c.drawRRect(inner_rrect(), paint(SLATE))
    for k, uy in enumerate((-38, 0, 38)):
        c.drawRoundRect(skia.Rect(-56, uy - 15, 56, uy + 15), 7, 7, paint(SLATE2))
        on = clamp((t - LEDS[k]) / 0.06)
        if on > 0:
            s = 1 + 0.5 * math.sin(math.pi * on)
            c.drawCircle(-38, uy, 6 * s, paint(GREEN))
        else:
            c.drawCircle(-38, uy, 6, paint(LED_OFF))
        for vx in (16, 28, 40):
            c.drawLine(vx, uy - 7, vx, uy + 7, paint(SLATE3, stroke=3))


def draw_profile(c, t):
    c.save()
    path = skia.Path()
    path.addCircle(0, -4, 62)
    c.drawPath(path, paint(TG))
    c.clipPath(path, doAntiAlias=True)
    c.drawCircle(0, -24, 21, paint(WHITE))
    c.drawOval(skia.Rect(-40, 8, 40, 72), paint(WHITE))
    c.restore()
    b = pop(t, POP_TG_BADGE, 0.18, 30)
    if b:
        s, a, al = b
        c.save()
        c.translate(64, 64)
        c.rotate(a)
        c.scale(s, s)
        tg_badge(c, 0, 0, 29)
        c.restore()
    d = pop(t, DONE, 0.16, 0, 0.3)
    if d:
        s, _, al = d
        c.save()
        c.translate(72, -72)
        c.scale(s, s)
        c.drawCircle(0, 0, 34, paint(WHITE, al))
        c.drawCircle(0, 0, 30, paint(GREEN, al))
        chk = skia.Path()
        chk.moveTo(-13, 1)
        chk.lineTo(-4, 10)
        chk.lineTo(13, -9)
        c.drawPath(chk, paint(WHITE, al, stroke=7))
        c.restore()


TILES = [(POP_CLAUDE, LBL_CLAUDE, draw_claude, 25), (POP_BOT, LBL_BOT, draw_bot, -25),
         (POP_SERVER, LBL_SERVER, draw_server, 25), (POP_PROFILE, LBL_PROFILE, draw_profile, -25)]


def bump(t, t0, amp=0.04, dur=0.16):
    return 1 + amp * math.sin(math.pi * clamp((t - t0) / dur)) if t >= t0 else 1


def arrow(c, t, t0, dur, x0, x1, y):
    if t < t0:
        return
    p = ease_out(clamp((t - t0) / dur))
    tip = x0 + p * (x1 - x0)
    hl = 24
    if tip - hl * 0.7 > x0:
        c.drawLine(x0, y, tip - hl * 0.7, y, paint(INK, stroke=7))
    head = skia.Path()
    head.moveTo(tip, y)
    head.lineTo(tip - hl, y - 12)
    head.lineTo(tip - hl, y + 12)
    head.close()
    hp = paint(INK)
    hp.setStrokeJoin(skia.Paint.kRound_Join)
    c.drawPath(head, hp)
    c.drawPath(head, paint(INK, stroke=4))


def grid(c, cx, cy, z):
    x0, x1 = cx - W / 2 / z - CELL, cx + W / 2 / z + CELL
    y0, y1 = cy - H / 2 / z - CELL, cy + H / 2 / z + CELL
    p = paint(GRID, stroke=1.2)
    p.setStrokeCap(skia.Paint.kButt_Cap)
    for gx in range(int(x0 // CELL) * CELL, int(x1) + 1, CELL):
        c.drawLine(gx, y0, gx, y1, p)
    for gy in range(int(y0 // CELL) * CELL, int(y1) + 1, CELL):
        c.drawLine(x0, gy, x1, gy, p)


def scene(c, t):
    cx, cy, z = camera(t)
    c.clear(WHITE)
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(z, z)
    c.translate(-cx, -cy)
    grid(c, cx, cy, z)
    # header
    x = HEAD_X
    for t0, s in HEAD_T:
        typed(c, t, t0, s, F_HEAD, x, HEAD_Y)
        x += F_HEAD.measureText(s)
    # arrows + verbs
    for (t0, dur), (ax0, ax1), vt, verb in zip((ARR1, ARR2, ARR3), ARROWS, (VERB1, VERB2, VERB3), VERBS):
        arrow(c, t, t0, dur, ax0, ax1, ROW_Y)
        typed(c, t, vt, verb, F_VERB, (ax0 + ax1) / 2, VERB_Y, align="center")
    # deploy: a mini bot travels from behind the bot tile to behind the server tile
    if DEPLOY[0] <= t <= DEPLOY[1] + 0.02:
        p = ease_io(clamp((t - DEPLOY[0]) / (DEPLOY[1] - DEPLOY[0])))
        c.save()
        c.translate(XS[1] + p * (XS[2] - XS[1]), ROW_Y)
        c.scale(0.42 * K, 0.42 * K)
        c.drawRRect(inner_rrect(), paint(0xFF000000, 0.18, blur=10))
        c.drawRRect(inner_rrect(), paint(TG))
        robot(c, t)
        c.restore()
    # tiles + labels
    for i, (pt, lt, fn, rot) in enumerate(TILES):
        st = pop(t, pt, 0.22, rot)
        if not st:
            continue
        s, a, al = st
        s *= bump(t, LEDS[0]) if i == 2 else bump(t, DONE) if i == 3 else 1
        c.save()
        c.translate(XS[i], ROW_Y)
        c.rotate(a)
        c.scale(s * K, s * K)
        if al < 1:
            c.saveLayerAlpha(None, int(255 * al))
        keycap(c)
        fn(c, t)
        if al < 1:
            c.restore()
        c.restore()
        typed(c, t, lt, LABELS[i], F_LBL, XS[i], LBL_Y, align="center")
    # step badges 1-2-3 on the arrows
    for k, (ax0, ax1) in enumerate(ARROWS):
        b = pop(t, STEPS[k], 0.14, 0, 0.0)
        if not b:
            continue
        s, _, al = b
        c.save()
        c.translate((ax0 + ax1) / 2, ROW_Y)
        c.scale(s, s)
        c.drawCircle(0, 0, 30, paint(WHITE, al))
        c.drawCircle(0, 0, 26, paint(INK, al))
        n = str(k + 1)
        c.drawString(n, -F_STEP.measureText(n) / 2, 11.5, F_STEP, paint(WHITE, al))
        c.restore()
    c.restore()


def samples(t):
    if any(a - 0.02 <= t <= b + 0.02 for a, b in MOVES):
        return 12
    if any(p <= t <= p + 0.24 for p in (POP_CLAUDE, POP_BOT, POP_SERVER, POP_PROFILE)):
        return 4
    return 1


def render_takeover(t):
    """RGBA uint8 frame; moving frames average sub-frames over a 180-degree shutter"""
    n = samples(t)
    acc = None
    for k in range(n):
        ts = t + ((k + 0.5) / n - 0.5) * 0.5 / FPS if n > 1 else t
        arr = np.zeros((H, W, 4), np.uint8)
        surf = skia.Surface(arr)
        with surf as c:
            scene(c, max(ts, CUT))
        acc = arr.astype(np.float32) if acc is None else acc + arr
    out = (acc / n + 0.5).astype(np.uint8)
    out[..., 3] = 255
    return out


def frame_t(n):
    return n * FPS_DEN / FPS_NUM


# ---------------------------------------------------------------- I/O
def src_frame(t):
    cmd = [FF, "-loglevel", "error", "-ss", f"{t:.4f}", "-i", SRC, "-frames:v", "1",
           "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba", "-f", "rawvideo", "-pix_fmt", "rgba", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8)[: W * H * 4].reshape(H, W, 4)


def compose(t, src=None):
    if t < CUT:
        return src if src is not None else src_frame(t)
    return render_takeover(t)


def preview(ts):
    os.makedirs(os.path.join(JOB, "prev"), exist_ok=True)
    tiles = []
    font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 28)
    for t in ts:
        n = round(t * FPS)
        tt = frame_t(n)
        im = Image.fromarray(compose(tt)).convert("RGB")
        im.save(os.path.join(JOB, "prev", f"t_{tt:05.2f}.png"))
        th = im.resize((640, 360))
        d = ImageDraw.Draw(th)
        d.rectangle([0, 0, 120, 34], fill="black")
        d.text((6, 2), f"{tt:.2f}", fill="yellow", font=font)
        tiles.append(th)
    cols = 4
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 640, rows * 360), "black")
    for i, th in enumerate(tiles):
        sheet.paste(th, ((i % cols) * 640, (i // cols) * 360))
    sheet.save(os.path.join(JOB, "prev", "sheet.jpg"), quality=88)
    print("prev/sheet.jpg", len(tiles))


def full(out):
    dec = subprocess.Popen([FF, "-loglevel", "error", "-i", SRC, "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba",
                            "-f", "rawvideo", "-pix_fmt", "rgba", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen([FF, "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
                            "-r", f"{FPS_NUM}/{FPS_DEN}", "-i", "-",
                            "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "16",
                            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                            "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    n = 0
    while True:
        raw = dec.stdout.read(W * H * 4)
        if len(raw) < W * H * 4:
            break
        fr = np.frombuffer(raw, np.uint8).reshape(H, W, 4)
        enc.stdin.write(np.ascontiguousarray(compose(frame_t(n), fr)).tobytes())
        n += 1
        if n % 24 == 0:
            print(n, "frames", flush=True)
    enc.stdin.close()
    enc.wait()
    dec.wait()
    print("done", n, "frames ->", out)


def info():
    print("arrows", ARROWS)
    for name, t in [("shot A", CUT), ("shot B", PAN1[1]), ("shot C", PAN2[1]), ("final", PULL[1])]:
        cx, cy, z = camera(t)
        print(f"{name} t={t:.2f} centre=({cx:.0f},{cy:.0f}) zoom={z:.2f}")
        for x, lbl in zip(XS, LABELS):
            fx = (x - cx) * z + W / 2
            print(f"   {lbl:13s} tile frame x {fx - TILE / 2 * z:7.0f} .. {fx + TILE / 2 * z:7.0f}")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "preview":
        preview([float(a) for a in sys.argv[2:]])
    elif cmd == "still":
        t = frame_t(round(float(sys.argv[2]) * FPS))
        Image.fromarray(compose(t)).convert("RGB").save(os.path.join(JOB, "prev", f"still_{t:.2f}.png"))
    elif cmd == "info":
        info()
    elif cmd == "full":
        full(sys.argv[2])
