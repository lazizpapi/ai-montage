"""reel5 prep: python prep.py matte [n] | fonts | plate | assets | all

matte   Robust Video Matting (ONNX, models/rvm_mobilenetv3_fp32.onnx, run by onnxruntime) over sources/REELS/03.11/2.mp4
        (2160x3840, decoded at 1080x1920).
        Saves the alpha of the head band only (source rows 0..MATTE_ROWS) as matte/NNNN.png, which is all the
        split layout's pop-out uses, and head.json: per frame, the hair top (first row with alpha > 0.5)
        and the head's centre x (alpha centroid of the 260 rows under the top) for the framing.
fonts   Inter (OFL, variable) -> static Inter Display cuts with fontTools' instancer; DM Serif Display Italic copied;
        checks the Uzbek letters (ʻ U+02BB, ʼ U+02BC) in every font.
plate   the split layout's background: cool light paper with a fine grain and soft palm-leaf shadows in the top
        corners (the reference uses a stock leaf-shadow overlay; this one is drawn here).
assets  Claude logo (1.2's fixed copy), Telegram logo (1.2's crop).
"""
import json
import math
import os
import shutil
import subprocess
import sys

import numpy as np
from PIL import Image, ImageFilter

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(SP, "..", ".."))
SRC = f"{ROOT}/sources/REELS/03.11/2.mp4"
W, H = 1080, 1920
NFRAMES = 1076
MATTE_ROWS = 720
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"


def matte(limit=None):
    import onnxruntime as ort
    os.makedirs(f"{SP}/matte", exist_ok=True)
    sess = ort.InferenceSession(f"{SP}/models/rvm_mobilenetv3_fp32.onnx", providers=["CPUExecutionProvider"])
    rec = [np.zeros([1, 1, 1, 1], np.float32)] * 4
    ratio = np.array([0.25], np.float32)
    cmd = [FFMPEG, "-v", "error", "-i", SRC, "-vf", f"scale={W}:{H}:flags=lanczos:in_color_matrix=bt709:in_range=tv,format=rgb24",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    dec = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=W * H * 3)
    head = []
    i = 0
    import time
    t0 = time.time()
    while limit is None or i < limit:
        raw = dec.stdout.read(W * H * 3)
        if len(raw) < W * H * 3:
            break
        fr = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
        src = (fr.astype(np.float32) / 255).transpose(2, 0, 1)[None]
        fgr, pha, *rec = sess.run(None, {"src": src, "r1i": rec[0], "r2i": rec[1], "r3i": rec[2], "r4i": rec[3],
                                         "downsample_ratio": ratio})
        a = pha[0, 0]
        band = (np.clip(a[:MATTE_ROWS], 0, 1) * 255 + 0.5).astype(np.uint8)
        Image.fromarray(band).save(f"{SP}/matte/{i:04d}.png", optimize=False, compress_level=3)
        cols = a[:, 240:840] > 0.5
        rows = np.where(cols.any(1))[0]
        top = int(rows[0]) if len(rows) else -1
        if top >= 0:
            blk = a[top:top + 260]
            xs = np.arange(W)[None, :]
            m = blk.sum()
            cx = float((blk * xs).sum() / m) if m > 0 else W / 2
        else:
            cx = W / 2
        head.append({"top": top, "cx": round(cx, 1)})
        i += 1
        if i % 100 == 0:
            print(f"  {i} frames, {(time.time() - t0) / i * 1000:.0f} ms/frame", flush=True)
    dec.stdout.close()
    dec.wait()
    if limit is None:
        json.dump(head, open(f"{SP}/head.json", "w"))
    tops = [h["top"] for h in head if h["top"] >= 0]
    cxs = [h["cx"] for h in head]
    print(f"matte: {i} frames in {time.time() - t0:.0f} s; hair top {min(tops)}..{max(tops)} "
          f"(median {int(np.median(tops))}); head cx {min(cxs):.0f}..{max(cxs):.0f} (median {np.median(cxs):.0f})")


def fonts():
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer
    os.makedirs(f"{SP}/fonts", exist_ok=True)
    src = f"{SP}/../reels_ref/fonts"
    cuts = {"InterDisplay-SemiBold": {"opsz": 32, "wght": 620}, "InterDisplay-Bold": {"opsz": 32, "wght": 720},
            "InterDisplay-ExtraBold": {"opsz": 32, "wght": 820},
            "Inter-Regular": {"opsz": 14, "wght": 400}, "Inter-Medium": {"opsz": 14, "wght": 500},
            "Inter-SemiBold": {"opsz": 14, "wght": 600}}
    for name, loc in cuts.items():
        f = TTFont(f"{src}/Inter[opsz,wght].ttf")
        instancer.instantiateVariableFont(f, loc, inplace=True)
        f.save(f"{SP}/fonts/{name}.ttf")
    shutil.copy(f"{src}/DMSerifDisplay-Italic.ttf", f"{SP}/fonts/DMSerifDisplay-Italic.ttf")
    for fn in sorted(os.listdir(f"{SP}/fonts")):
        cmap = TTFont(f"{SP}/fonts/{fn}").getBestCmap()
        print(f"  {fn:32s} ʻ U+02BB {'yes' if 0x02BB in cmap else 'NO'}   ʼ U+02BC {'yes' if 0x02BC in cmap else 'NO'}   "
              f"‘ U+2018 {'yes' if 0x2018 in cmap else 'NO'}   “ {'yes' if 0x201C in cmap else 'NO'}")


def leaf_frond(draw_list, x0, y0, ang, length, n=15, spread=1.0, seed=0):
    """a palm frond as polygons: a curved midrib with n leaflets each side (lanceolate quads)"""
    rng = np.random.default_rng(seed)
    a = math.radians(ang)
    pts = []
    for k in range(n + 1):
        s = k / n
        bend = 0.22 * s * s
        x = x0 + length * s * math.cos(a + bend)
        y = y0 + length * s * math.sin(a + bend)
        pts.append((x, y, a + bend))
    polys = []
    for k in range(1, n + 1):
        x, y, d = pts[k]
        s = k / n
        L = length * (0.42 - 0.26 * s) * spread * (0.85 + 0.3 * rng.random())
        wdt = L * 0.13
        for side in (-1, 1):
            la = d + side * math.radians(48 + 18 * s) + rng.normal(0, 0.05)
            tip = (x + L * math.cos(la), y + L * math.sin(la))
            mid = (x + 0.5 * L * math.cos(la), y + 0.5 * L * math.sin(la))
            nx, ny = -math.sin(la) * wdt, math.cos(la) * wdt
            polys.append([(x, y), (mid[0] + nx, mid[1] + ny), tip, (mid[0] - nx, mid[1] - ny)])
    stem = []
    for x, y, d in pts:
        stem.append((x - math.sin(d) * 5, y + math.cos(d) * 5))
    for x, y, d in reversed(pts):
        stem.append((x + math.sin(d) * 5, y - math.cos(d) * 5))
    polys.append(stem)
    draw_list.extend(polys)


def plate():
    from PIL import ImageDraw
    os.makedirs(f"{SP}/assets", exist_ok=True)
    rng = np.random.default_rng(11)
    yy = np.linspace(0, 1, H)[:, None]
    base = np.array([226, 233, 239], np.float32)     # reference plate #DEE8EF..#E6EBEC, a touch lighter at the top
    img = np.ones((H, W, 3), np.float32) * base
    img += ((1 - yy) * 5.0)[..., None]
    # fine paper/plaster grain: two scales of noise
    g1 = rng.normal(0, 1, (H, W)).astype(np.float32)
    g2 = np.array(Image.fromarray(((rng.normal(0, 1, (H // 4, W // 4)) * 40 + 128).clip(0, 255)).astype(np.uint8))
                  .resize((W, H), Image.BICUBIC), np.float32) - 128
    img += g1[..., None] * 2.2 + g2[..., None] * 0.035
    # leaf shadows: fronds from beyond the top corners, drawn sharp then blurred hard
    sh = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(sh)
    polys = []
    leaf_frond(polys, -160, -120, 38, 760, seed=1)
    leaf_frond(polys, -60, -260, 62, 640, seed=2, spread=0.9)
    leaf_frond(polys, W + 150, -90, 148, 720, seed=3)
    leaf_frond(polys, W + 40, -240, 116, 600, seed=4, spread=0.85)
    for p in polys:
        d.polygon(p, fill=255)
    sh = sh.filter(ImageFilter.GaussianBlur(7)).filter(ImageFilter.GaussianBlur(5))
    s = np.array(sh, np.float32)[..., None] / 255
    fade = np.clip(1.15 - yy * 1.6, 0, 1)[..., None]                 # shadows live in the top ~60 %
    shadow_rgb = np.array([150, 166, 182], np.float32)               # cool, never black
    k = 0.14 * s * fade
    img = img * (1 - k) + shadow_rgb * k
    Image.fromarray(img.clip(0, 255).astype(np.uint8)).save(f"{SP}/assets/plate.png")
    print("plate", f"{SP}/assets/plate.png")


def assets():
    os.makedirs(f"{SP}/assets", exist_ok=True)
    for src, dst in ((f"{ROOT}/_work/1.2/assets/claude.png", "claude.png"),
                     (f"{ROOT}/emojis/claude-mascot2.png", "crit_l.png"),     # the laptop critter, left of the title box
                     (f"{ROOT}/emojis/claude-mascot3.png", "crit_r.png")):    # the wizard, right (mirrored in render)
        im = Image.open(src).convert("RGBA")
        im = im.crop(im.getchannel("A").getbbox())
        im.save(f"{SP}/assets/{dst}")
        print(dst, im.size)
    # the tutorial card's thumbnail: his own frame at 11.0 s, a 16:9 crop round the face (4K source)
    raw = subprocess.run([FFMPEG, "-v", "error", "-ss", "11.0", "-i", SRC, "-frames:v", "1",
                          "-vf", "crop=2160:1215:0:640,scale=1280:720:flags=lanczos:in_color_matrix=bt709:in_range=tv",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    Image.frombytes("RGB", (1280, 720), raw[:1280 * 720 * 3]).save(f"{SP}/assets/lesson.jpg", quality=92)
    print("lesson.jpg")


EX = f"{ROOT}/sources/REELS/03.11/examples"
# the user's own videos (720x1280, 30 fps): ex1 girl + Claude/Codex blobs, ex2 the Madina story (Uzbek), ex3 boy + cube
HOOK = [("ex1", 0.0, 1.10, 230), ("ex2", 12.0, 0.80, 300), ("ex3", 0.3, 1.12, 400), ("ex2", 43.3, 1.40, 390)]
BOARD = [3.0, 12.5, 14.3, 26.5, 33.0, 43.6]        # ex2 storyboard frames
FILM = ("ex2", 0.0, 4.4)                           # ex2's opening plays in the project window's preview


def styles():
    """the skill's 66 style stills (lemo-opuscar docs/frames/*.jpg, CC BY 4.0 by LemoLab, downloaded 2026-11-03 to
    creatives/lemo-opuscar-frames/) -> assets/styles/, re-encoded at most 960 wide"""
    src = f"{ROOT}/creatives/lemo-opuscar-frames"
    out = f"{SP}/assets/styles"
    os.makedirs(out, exist_ok=True)
    sizes = set()
    for fn in sorted(os.listdir(src)):
        if not fn.endswith(".jpg"):
            continue
        im = Image.open(f"{src}/{fn}")
        im.verify()
        im = Image.open(f"{src}/{fn}").convert("RGB")
        sizes.add(im.size)
        if im.width > 960:
            im = im.resize((960, round(im.height * 960 / im.width)), Image.LANCZOS)
        im.save(f"{out}/{fn}", quality=92)
    print(f"styles: {len(os.listdir(out))} stills, source sizes {sorted(sizes)}")


def frames_out(path, t0, dur, vf, outdir):
    os.makedirs(outdir, exist_ok=True)
    for f in os.listdir(outdir):
        os.remove(f"{outdir}/{f}")
    subprocess.run([FFMPEG, "-v", "error", "-ss", f"{t0}", "-t", f"{dur}", "-i", path, "-vf", vf, "-q:v", "3",
                    f"{outdir}/%03d.jpg"], check=True)
    return len(os.listdir(outdir))


def examples():
    for k, (name, t0, dur, top) in enumerate(HOOK):
        n = frames_out(f"{EX}/{name}.mp4", t0, dur, f"crop=720:426:0:{top}", f"{SP}/assets/hook{k}")
        print(f"hook{k}: {name} {t0}+{dur}s crop top {top}: {n} frames")
    for i, t in enumerate(BOARD):
        subprocess.run([FFMPEG, "-v", "error", "-y", "-ss", f"{t}", "-i", f"{EX}/ex2.mp4", "-frames:v", "1",
                        "-vf", "scale=360:640", "-q:v", "2", f"{SP}/assets/board{i}.jpg"], check=True)
    name, t0, dur = FILM
    n = frames_out(f"{EX}/{name}.mp4", t0, dur, "scale=360:640", f"{SP}/assets/film")
    print(f"boards: {len(BOARD)}; film: {n} frames")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd in ("matte", "all"):
        matte(int(sys.argv[2]) if cmd == "matte" and len(sys.argv) > 2 else None)
    if cmd in ("fonts", "all"):
        fonts()
    if cmd in ("plate", "all"):
        plate()
    if cmd in ("assets", "all"):
        assets()
    if cmd in ("examples", "all"):
        examples()
    if cmd in ("styles", "all"):
        styles()
