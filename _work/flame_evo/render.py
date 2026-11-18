"""Blue flame evolution, stage 1 -> 9. Every frame is a pure function of t.

python render.py preview 0.3 1.0 1.2 ...   # stills + prev/sheet.jpg
python render.py full out.mp4              # on the dark demo background
python render.py alpha out.mov             # ProRes 4444 with transparency, to drop over footage
python render.py check                     # hold frames must equal the PNG stages exactly
"""
import os, subprocess, sys
import numpy as np
import cv2
from PIL import Image
import imageio_ffmpeg

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
PREV = os.path.join(HERE, "prev")
FF = imageio_ffmpeg.get_ffmpeg_exe()

C = 1200
BASE_Y = 1140               # the line the flames sit on (prep.py)
FPS_NUM, FPS_DEN = 30000, 1001
FPS = FPS_NUM / FPS_DEN
BG = np.array([14, 18, 30], np.float32) / 255

# Timeline
INTRO = 0.34                # stage 1 springs in
HOLD_FIRST = 0.80           # includes INTRO
MORPH = 0.66                # one stage to the next
HOLD = 0.30                 # the exact picture rests here, breathing
HOLD_LAST = 1.60
ARRIVE = [HOLD_FIRST + MORPH]
for _ in range(7):
    ARRIVE.append(ARRIVE[-1] + HOLD + MORPH)
LEAVE = [HOLD_FIRST] + [a + HOLD for a in ARRIVE[:-1]]
DUR = ARRIVE[-1] + HOLD_LAST

# Wipe: which pixels change first. Base first, tips last, so the fire grows out of itself
# and the laurel climbs its branches, instead of two pictures ghosting through each other.
WIPE_SOFT = 0.24
WIPE_HEIGHT = 0.74          # the rest of the field is noise, the licking edge

# Life during holds: waves travelling up the flame, none at the base.
#            1    2    3    4    5    6    7    8    9
WOB_AMP =   [4.0, 8.0, 8.0, 8.0, 8.0, 8.0, 8.0, 6.5, 6.0]   # px
WOB_SIGMA = [240, 320, 320, 320, 320, 320, 300, 190, 150]   # width around the centre: laurel and shards stay still
WOB_BOTTOM = [0,  0,   0,   0,   0,   0,   0,   330, 200]   # px above BASE_Y where the wobble starts: the book stays still
WOB_RISE = 320
POP_DUR = 0.40
POP_AMT = 0.030

YY, XX = np.mgrid[0:C, 0:C].astype(np.float32)
CX = C / 2


def smooth(e0, e1, x):
    u = np.clip((x - e0) / (e1 - e0), 0, 1)
    return u * u * (3 - 2 * u)


def ease_io(x):
    return 2 * x * x if x < .5 else 1 - (-2 * x + 2) ** 2 / 2


def back_out(x, s=1.7):
    x = x - 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2


STAGES = [np.load(os.path.join(ASSETS, f"stage_{n}.npy")).astype(np.float32) / 255 for n in range(1, 10)]
FLOWS = []
for i in range(1, 9):
    z = np.load(os.path.join(ASSETS, f"flow_{i}.npz"))
    FLOWS.append((z["ab"].astype(np.float32), z["ba"].astype(np.float32)))


def wob_mask(i):
    up = BASE_Y - WOB_BOTTOM[i] - YY
    h = smooth(0, WOB_RISE, up)
    g = np.exp(-((XX - CX) / WOB_SIGMA[i]) ** 2)
    return WOB_AMP[i] * h * g


WOB = [wob_mask(i) for i in range(9)]


def wipe_field(i):
    a, b = STAGES[i], STAGES[i + 1]
    ys = np.where((a[..., 3] > .03) | (b[..., 3] > .03))[0]
    top = ys.min()
    h = np.clip((BASE_Y - YY) / (BASE_Y - top), 0, 1)
    rng = np.random.default_rng(100 + i)
    n = cv2.GaussianBlur(rng.random((C // 4, C // 4), np.float32), (0, 0), 7)
    n = cv2.resize(n, (C, C), interpolation=cv2.INTER_CUBIC)
    n = (n - n.min()) / (n.max() - n.min())
    return WIPE_HEIGHT * h + (1 - WIPE_HEIGHT) * n


FIELDS = [wipe_field(i) for i in range(8)]


def state(t):
    """-> (i, tau): between stage i and i+1 at eased tau; tau = 0 is exactly stage i."""
    if t >= ARRIVE[-1]:
        return 8, 0.0
    for i in range(8):
        if t < LEAVE[i]:
            return i, 0.0
        if t < ARRIVE[i]:
            return i, (t - LEAVE[i]) / MORPH
    return 8, 0.0


def scale_at(t):
    if t < INTRO:
        return max(back_out(t / INTRO), 1e-3)
    s = 1.0
    for a in ARRIVE:
        if a <= t < a + POP_DUR:
            x = (t - a) / POP_DUR
            s += POP_AMT * np.sin(np.pi * x) * (1 - x)
    return s


def wobble(t, amp):
    a = 2 * np.pi * (YY / 300 + 1.15 * t) + XX / 210
    b = 2 * np.pi * (YY / 165 + 1.95 * t) - XX / 130
    c = 2 * np.pi * (YY / 240 + 1.45 * t) + XX / 170
    return amp * (.62 * np.sin(a) + .38 * np.sin(b)), .38 * amp * np.sin(c)


def flame(t, alive=True):
    """Premultiplied RGBA float32, C x C."""
    i, raw = state(t)
    s = float(scale_at(t)) if alive else 1.0   # np.float64 would turn the remap maps into float64
    # one resample per frame: pop, wobble and morph all go in the same map
    mx = CX + (XX - CX) / s
    my = BASE_Y + (YY - BASE_Y) / s

    if raw == 0.0:
        dx, dy = wobble(t, WOB[i]) if alive else (0, 0)
        return cv2.remap(STAGES[i], mx - dx, my - dy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT).clip(0, 1)

    tau = ease_io(raw)
    amp = WOB[i] * (1 - tau) + WOB[i + 1] * tau
    dx, dy = wobble(t, amp) if alive else (0, 0)
    fab, fba = FLOWS[i]
    a = cv2.remap(STAGES[i], mx - dx - tau * fab[..., 0], my - dy - tau * fab[..., 1],
                  cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT)
    b = cv2.remap(STAGES[i + 1], mx - dx - (1 - tau) * fba[..., 0], my - dy - (1 - tau) * fba[..., 1],
                  cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT)
    w = smooth(0, 1, (tau * (1 + WIPE_SOFT) - FIELDS[i]) / WIPE_SOFT)[..., None]
    return (a * (1 - w) + b * w).clip(0, 1)


def on_bg(m):
    return np.uint8(np.round((m[..., :3] + BG * (1 - m[..., 3:])).clip(0, 1) * 255))


def straight(m):
    out = m.copy()
    al = np.maximum(m[..., 3:], 1e-4)
    out[..., :3] = (m[..., :3] / al).clip(0, 1)
    return np.uint8(np.round(out * 255))


def preview(ts):
    os.makedirs(PREV, exist_ok=True)
    cols = 6
    th = 400
    rows = (len(ts) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * th, rows * th), tuple(int(v * 255) for v in BG))
    for k, t in enumerate(ts):
        im = Image.fromarray(on_bg(flame(t))).resize((th, th), Image.LANCZOS)
        sheet.paste(im, (k % cols * th, k // cols * th))
    sheet.save(os.path.join(PREV, "sheet.jpg"), quality=90)
    print("sheet", len(ts), "frames")


def check():
    bad = 0
    times = [LEAVE[i] - 1e-3 for i in range(8)] + [DUR - 1e-3]
    for i, t in enumerate(times):
        d = np.abs(flame(t, alive=False) - STAGES[i]).max()
        print("stage", i + 1, "t=%.2f" % t, "max diff (0..255): %.3f" % (d * 255))
        bad += d * 255 > 0.5
    print("OK" if not bad else f"{bad} stages differ")


def encode(out, alpha):
    n = int(round(DUR * FPS))
    cmd = [FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba" if alpha else "rgb24",
           "-s", f"{C}x{C}", "-r", f"{FPS_NUM}/{FPS_DEN}", "-i", "-"]
    if alpha:
        cmd += ["-vf", "scale=out_color_matrix=bt709,format=yuva444p10le", "-c:v", "prores_ks", "-profile:v", "4",
                "-alpha_bits", "16", "-vendor", "apl0", "-colorspace", "bt709", "-color_primaries", "bt709",
                "-color_trc", "bt709", out]
    else:
        cmd += ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", "15",
                "-preset", "medium", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(n):
        m = flame(k / FPS)
        p.stdin.write((straight(m) if alpha else on_bg(m)).tobytes())
        if k % 60 == 0:
            print(k, "/", n, flush=True)
    p.stdin.close()
    p.wait()
    print("wrote", out, n, "frames", round(DUR, 2), "s")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "preview":
        preview([float(v) for v in sys.argv[2:]])
    elif cmd == "check":
        check()
    elif cmd == "full":
        encode(sys.argv[2], False)
    elif cmd == "alpha":
        encode(sys.argv[2], True)
