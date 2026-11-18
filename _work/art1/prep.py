"""art1 prep: python prep.py matte | track | assets | fonts | all

matte   Robust Video Matting (ONNX, as reel1) over the clip at 1920x1080 -> matte/NNNN.png + head.json (per frame: hair top,
        head left/right in 4K px), for the colour ribbon that passes behind the head.
track   the two open palms over 15.5-20.6 s: template matching (normalised cross-correlation) outward from a seed frame,
        smoothed -> palms.json (4K px per frame).
assets  everything cut from the artist's sheet (sources/art-illustration/after_sheet.png): the character + a pencil version,
        the photo card in its blue gouache frame, sphere study, brush tabs, swatches. Also the Procreate logo with its baked
        fake-transparency checkerboard and watermark removed, gouache strokes and the grey paper.
fonts   Caveat Brush (fontsource, OFL) + Roboto (the UI, copied from cl6) + Urbanist (copied).
"""
import json
import os
import subprocess
import sys
import time
import urllib.request
from collections import deque

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
SRC = f"{ROOT}/sources/art-illustration/Art Intro.mp4"
SHEET = f"{ROOT}/sources/art-illustration/after_sheet.png"
W, H = 3840, 2160
FPS = 30000 / 1001
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"


# ---------------------------------------------------------------- matte
def matte():
    import onnxruntime as ort
    os.makedirs(f"{SP}/matte", exist_ok=True)
    w, h = 1920, 1080
    sess = ort.InferenceSession(f"{ROOT}/_work/reel1/models/rvm_mobilenetv3_fp32.onnx", providers=["CPUExecutionProvider"])
    rec = [np.zeros([1, 1, 1, 1], np.float32)] * 4
    ratio = np.array([0.375], np.float32)
    cmd = [FFMPEG, "-v", "error", "-i", SRC, "-vf", f"scale={w}:{h}:in_color_matrix=bt709:in_range=tv,format=rgb24",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    dec = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=w * h * 3)
    head, i, t0 = [], 0, time.time()
    while True:
        raw = dec.stdout.read(w * h * 3)
        if len(raw) < w * h * 3:
            break
        fr = np.frombuffer(raw, np.uint8).reshape(h, w, 3)
        src = (fr.astype(np.float32) / 255).transpose(2, 0, 1)[None]
        _, pha, *rec = sess.run(None, {"src": src, "r1i": rec[0], "r2i": rec[1], "r3i": rec[2], "r4i": rec[3],
                                       "downsample_ratio": ratio})
        a = np.clip(pha[0, 0], 0, 1)
        Image.fromarray((a * 255 + 0.5).astype(np.uint8)).save(f"{SP}/matte/{i:04d}.png", compress_level=3)
        rows = np.where((a > 0.5).any(1))[0]
        top = int(rows[0]) if len(rows) else 0
        cols = np.where((a[top:min(top + 330, 480)] > 0.5).any(0))[0]     # the head band only, above the shoulders
        head.append({"top": top * 2, "l": int(cols[0]) * 2 if len(cols) else 0, "r": int(cols[-1]) * 2 if len(cols) else 0})
        i += 1
        if i % 100 == 0:
            print(f"  {i} frames, {(time.time() - t0) / i * 1000:.0f} ms/frame", flush=True)
    dec.wait()
    json.dump(head, open(f"{SP}/head.json", "w"))
    print(f"matte: {i} frames; head x {min(h['l'] for h in head)}..{max(h['r'] for h in head)}, "
          f"top {min(h['top'] for h in head)}..{max(h['top'] for h in head)}")


# ---------------------------------------------------------------- palms
def track():
    t0, t1 = 15.5, 20.7
    w, h = 960, 540
    cmd = [FFMPEG, "-v", "error", "-ss", f"{t0}", "-t", f"{t1 - t0}", "-i", SRC, "-vf", f"scale={w}:{h},format=gray",
           "-f", "rawvideo", "-pix_fmt", "gray", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
    n = len(fr)
    seed_t = 17.9
    seed = int((seed_t - t0) * FPS)
    seeds = {"left": (265, 450), "right": (632, 420)}     # palm centres at 17.9 s, 960 px frame
    R, S = 26, 14
    out = {}

    def ncc_step(prev, cur, x, y, tpl):
        best, bx, by = -2, x, y
        for dy in range(-S, S + 1):
            for dx in range(-S, S + 1):
                X, Y = x + dx, y + dy
                if X - R < 0 or Y - R < 0 or X + R >= w or Y + R >= h:
                    continue
                p = cur[Y - R:Y + R, X - R:X + R]
                pm = p - p.mean()
                d = (pm * pm).sum() ** 0.5 * (tpl * tpl).sum() ** 0.5
                s = (pm * tpl).sum() / d if d > 0 else -1
                s -= 0.0008 * (dx * dx + dy * dy)
                if s > best:
                    best, bx, by = s, X, Y
        return bx, by, best

    for name, (x0, y0) in seeds.items():
        xs, ys, sc = np.zeros(n), np.zeros(n), np.zeros(n)
        xs[seed], ys[seed], sc[seed] = x0, y0, 1
        for rng in (range(seed + 1, n), range(seed - 1, -1, -1)):
            x, y = x0, y0
            step = 1 if rng.start > seed else -1
            for i in rng:
                p = fr[i - step][y - R:y + R, x - R:x + R]
                tpl = p - p.mean()
                x, y, s = ncc_step(fr[i - step], fr[i], x, y, tpl)
                xs[i], ys[i], sc[i] = x, y, s
        k = np.exp(-0.5 * (np.arange(-4, 5) / 1.8) ** 2)
        k /= k.sum()
        pad = lambda a: np.convolve(np.r_[[a[0]] * 4, a, [a[-1]] * 4], k, "valid")
        out[name] = {"x": (pad(xs) * 4).round(1).tolist(), "y": (pad(ys) * 4).round(1).tolist(), "score": sc.round(2).tolist()}
    out["t0"] = t0
    json.dump(out, open(f"{SP}/palms.json", "w"))
    for tt in np.arange(15.6, 20.7, 0.4):
        i = min(int((tt - t0) * FPS), n - 1)
        print(f"{tt:.1f}  L {out['left']['x'][i]:6.0f},{out['left']['y'][i]:6.0f} ({out['left']['score'][i]:.2f})"
              f"  R {out['right']['x'][i]:6.0f},{out['right']['y'][i]:6.0f} ({out['right']['score'][i]:.2f})")


# ---------------------------------------------------------------- helpers for assets
def flood(bg):
    """background mask: bg pixels reachable from the border"""
    h, w = bg.shape
    seen = np.zeros((h, w), bool)
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if bg[y, x]:
                seen[y, x] = True
                q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if bg[y, x] and not seen[y, x]:
                seen[y, x] = True
                q.append((y, x))
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            Y, X = y + dy, x + dx
            if 0 <= Y < h and 0 <= X < w and not seen[Y, X] and bg[Y, X]:
                seen[Y, X] = True
                q.append((Y, X))
    return seen


def biggest(mask):
    """keep the largest connected blob, dropping stray specks"""
    h, w = mask.shape
    lab = np.zeros((h, w), np.int32)
    best, best_n, cur = 0, 0, 0
    for sy in range(0, h, 2):
        for sx in range(0, w, 2):
            if mask[sy, sx] and not lab[sy, sx]:
                cur += 1
                lab[sy, sx] = cur
                q, n = deque([(sy, sx)]), 0
                while q:
                    y, x = q.popleft()
                    n += 1
                    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        Y, X = y + dy, x + dx
                        if 0 <= Y < h and 0 <= X < w and mask[Y, X] and not lab[Y, X]:
                            lab[Y, X] = cur
                            q.append((Y, X))
                if n > best_n:
                    best, best_n = cur, n
    return lab == best


def fnoise(h, w, seed, octaves=5, sx=1.0, sy=1.0):
    """fractal value noise, 0..1, stretched by (sx, sy)"""
    rng = np.random.default_rng(seed)
    out, amp, tot = np.zeros((h, w), np.float32), 1.0, 0.0
    for o in range(octaves):
        gh, gw = max(2, int(4 * 2 ** o / sy)), max(2, int(4 * 2 ** o / sx))
        g = (rng.random((gh, gw)) * 255).astype(np.uint8)
        out += np.asarray(Image.fromarray(g).resize((w, h), Image.BICUBIC), np.float32) / 255 * amp
        tot += amp
        amp *= 0.55
    out /= tot
    return (out - out.min()) / (out.max() - out.min())


def gouache_stroke(w, h, rgb, seed, name):
    """a dry gouache stroke, left to right: rough ends and edges, bristle streaks, drier towards the end"""
    rng = np.random.default_rng(seed)
    x = np.linspace(0, 1, w)[None, :]
    y = np.linspace(-1, 1, h)[:, None]
    edge_t = np.interp(np.arange(w), np.linspace(0, w, 40), rng.normal(0, 0.05, 40))[None, :]
    edge_b = np.interp(np.arange(w), np.linspace(0, w, 37), rng.normal(0, 0.05, 37))[None, :]
    bristle = fnoise(h, w, seed + 1, 5, sx=30.0, sy=0.25)
    body = np.minimum((y + 0.86 + edge_t) / 0.10, (0.86 + edge_b - y) / 0.10)
    ends = np.minimum((x - 0.012) / 0.03, (0.992 - x) / 0.05)
    dry = 0.20 + 0.34 * x ** 2.2 + 0.32 * np.abs(y) ** 3
    a = np.clip(np.minimum(body, ends), 0, 1) * np.clip((bristle - dry + 0.28) / 0.05, 0, 1)
    tone = 0.93 + 0.14 * fnoise(h, w, seed + 2, 4, sx=10.0, sy=0.5)
    out = np.dstack([np.clip(np.full((h, w), c, np.float32) * tone, 0, 255) for c in rgb] + [a * 255]).astype(np.uint8)
    Image.fromarray(out, "RGBA").save(f"{SP}/assets/{name}.png")


def rounded(im, r):
    m = Image.new("L", (im.width * 2, im.height * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, m.width - 1, m.height - 1], r * 2, fill=255)
    out = im.convert("RGBA")
    out.putalpha(m.resize(im.size, Image.LANCZOS))
    return out


# ---------------------------------------------------------------- assets
def assets():
    os.makedirs(f"{SP}/assets", exist_ok=True)
    sheet = Image.open(SHEET).convert("RGB")

    # the character: half-res flood from the border, across the grey page, the pencil lines and the blue gouache
    box = (860, 480, 2360, 3120)
    full = sheet.crop(box)
    half = full.resize((full.width // 2, full.height // 2), Image.LANCZOS)
    a = np.asarray(half).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    lum = r * .3 + g * .59 + b * .11
    bg = (lum > 112) & (b >= r - 14) & (np.abs(r - g) < 34) & ((b - r) < 150)
    seen = flood(bg)
    # the blue gouache that touches the coat's hem on the left, by hand (half-res px, measured from the crop)
    keep = biggest(~seen)
    m = Image.fromarray((keep * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    bb = m.getbbox()
    ox, oy = bb[0], bb[1]
    ImageDraw.Draw(m).polygon([(ox, oy + 740), (ox + 80, oy + 740), (ox + 62, oy + 862), (ox + 16, oy + 884), (ox, oy + 1010)], fill=0)
    mf = m.resize(full.size, Image.BICUBIC)
    chr_ = full.convert("RGBA")
    chr_.putalpha(mf)
    chr_ = chr_.crop((bb[0] * 2, bb[1] * 2, bb[2] * 2, bb[3] * 2))
    scale = 1700 / chr_.height
    chr_ = chr_.resize((round(chr_.width * scale), 1700), Image.LANCZOS)
    chr_.save(f"{SP}/assets/char.png")
    # the pencil version of the same drawing: dodge blend -> graphite lines on a warm white cut-out
    gray = np.asarray(chr_.convert("L"), np.float32) / 255
    inv = Image.fromarray(((1 - gray) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(7))
    dodge = np.clip(gray / np.maximum(1 - np.asarray(inv, np.float32) / 255, 0.02), 0, 1) ** 2.6
    white = np.array([250, 247, 240], np.float32)
    ink = np.array([62, 60, 66], np.float32)
    rgb = ink + (white - ink) * dodge[..., None]
    sk = np.dstack([rgb, np.asarray(chr_.getchannel("A"), np.float32)]).astype(np.uint8)
    Image.fromarray(sk, "RGBA").save(f"{SP}/assets/char_sketch.png")
    # the field that paints the colour in: a broad diagonal brush sweep with bristle streaks
    ch, cw = chr_.height, chr_.width
    yy, xx = np.mgrid[0:ch, 0:cw].astype(np.float32)
    sweep = (yy / ch * 0.72 + xx / cw * 0.28)
    field = sweep * 0.82 + fnoise(ch, cw, 21, 5, sx=9.0, sy=0.6) * 0.18
    np.save(f"{SP}/assets/char_field.npy", ((field - field.min()) / (field.max() - field.min())).astype(np.float32))

    # the photo in its blue gouache frame + paper clip, as on the artist's sheet
    crop = sheet.crop((60, 130, 830, 1070))
    a = np.asarray(crop).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    seen = flood((np.abs(r - g) < 9) & (np.abs(g - b) < 12) & (r > 205))
    card = crop.convert("RGBA")
    card.putalpha(Image.fromarray(((~seen) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7)))
    card = card.crop(card.getbbox())
    card = card.resize((card.width * 3 // 2, card.height * 3 // 2), Image.LANCZOS)
    card.save(f"{SP}/assets/card.png")

    # the sphere study
    crop = sheet.crop((180, 1160, 760, 1680))
    a = np.asarray(crop, np.float32)
    d = np.abs(a - np.array([228, 228, 228], np.float32)).max(2)
    al = np.clip((d - 9) / 14, 0, 1) * np.clip(1 - (a[..., 2] - a[..., 0] - 6) / 10, 0, 1)   # no blue gouache
    sph = crop.convert("RGBA")
    sph.putalpha(Image.fromarray((al * 255).astype(np.uint8)))
    sph = sph.crop(sph.getbbox())
    sph.resize((sph.width * 2, sph.height * 2), Image.LANCZOS).save(f"{SP}/assets/sphere.png")

    # the brush tabs (the artist's real Procreate brushes)
    for k, y0 in enumerate((1792, 2031, 2254, 2491)):
        tab = sheet.crop((199, y0, 675, y0 + 167))
        rounded(tab.resize((tab.width * 2, tab.height * 2), Image.LANCZOS), 18).save(f"{SP}/assets/tab{k}.png")

    # the swatches, each cut on its own (the pencil lines behind them are lighter than the threshold)
    arr = np.asarray(sheet, np.float32)
    d = np.abs(arr - np.array([228, 228, 228], np.float32)).max(2)
    boxes = [(2385, 1050, 2510, 1170), (2510, 1050, 2630, 1170), (2375, 1195, 2500, 1320), (2505, 1195, 2625, 1320),
             (2355, 1335, 2480, 1465), (2495, 1335, 2600, 1465), (2365, 1485, 2480, 1600), (2490, 1485, 2600, 1600),
             (2350, 1610, 2480, 1730), (2480, 1615, 2600, 1730)]
    for k, (x0, y0, x1, y1) in enumerate(boxes):
        c = sheet.crop((x0, y0, x1, y1)).convert("RGBA")
        al = np.clip((d[y0:y1, x0:x1] - 44) / 18, 0, 1)
        al = al * biggest(al > 0.5)
        c.putalpha(Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(3)))
        bb = c.getbbox()
        c = c.crop(bb)
        c.resize((c.width * 2, c.height * 2), Image.LANCZOS).save(f"{SP}/assets/sw{k}.png")

    # the Procreate logo: the PNG has a checkerboard + watermark baked in, so cut the squircle out of it
    lg = Image.open(f"{ROOT}/logos/procreate.png").convert("RGB").crop((300, 100, 1300, 1100))
    a = np.asarray(lg).astype(int)
    light = a.min(2) > 110
    seen = flood(light)
    logo = lg.convert("RGBA")
    logo.putalpha(Image.fromarray(((~seen) * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1)))
    logo.crop(logo.getbbox()).save(f"{SP}/assets/procreate.png")

    # gouache strokes + the paper
    orange = (245, 160, 60)
    gouache_stroke(1500, 330, orange, 3, "stroke1")
    gouache_stroke(1900, 360, orange, 7, "stroke2")
    gouache_stroke(2500, 420, orange, 11, "stroke3")
    paper(4224, 2376)
    print("assets:", sorted(os.listdir(f"{SP}/assets")))


def paper(w, h):
    """the sheet's grey page with its blue gouache patch"""
    base = np.full((h, w, 3), 228, np.float32)
    base += (fnoise(h, w, 31, 6) - 0.5)[..., None] * 7
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    # a big soft-edged patch low on the right, broken up by dry paper tooth
    d = np.hypot((xx - w * 0.74) / (w * 0.46), (yy - h * 0.92) / (h * 0.72))
    tooth = fnoise(h, w, 32, 6, sx=0.35, sy=0.35)
    fine = np.random.default_rng(33).random((h, w), np.float32)
    al = np.clip((1.0 - d + (tooth - 0.5) * 0.55) / 0.10, 0, 1) * np.clip((tooth * 0.25 + fine * 0.75 - 0.13) / 0.10, 0, 1)
    blue = np.array([146, 176, 232], np.float32)
    base = base * (1 - al[..., None]) + blue * al[..., None]
    base += (fine[..., None] - 0.5) * 4
    Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).save(f"{SP}/assets/bg_paper.png")


# ---------------------------------------------------------------- fonts
def fonts():
    from fontTools.ttLib import TTFont
    os.makedirs(f"{SP}/fonts", exist_ok=True)
    url = "https://cdn.jsdelivr.net/npm/@fontsource/caveat-brush@5.0.0/files/caveat-brush-latin-400-normal.woff2"
    p = f"{SP}/fonts/CaveatBrush.woff2"
    urllib.request.urlretrieve(url, p)
    f = TTFont(p)
    f.flavor = None
    f.save(f"{SP}/fonts/CaveatBrush-Regular.ttf")
    os.remove(p)
    for n in ("Roboto-Medium", "Roboto-Regular", "Urbanist-900"):
        with open(f"{ROOT}/_work/cl6/fonts/{n}.ttf", "rb") as a, open(f"{SP}/fonts/{n}.ttf", "wb") as b:
            b.write(a.read())
    print("fonts:", os.listdir(f"{SP}/fonts"))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    if cmd in ("fonts", "all"):
        fonts()
    if cmd in ("assets", "all"):
        assets()
    if cmd in ("track", "all"):
        track()
    if cmd in ("matte", "all"):
        matte()
