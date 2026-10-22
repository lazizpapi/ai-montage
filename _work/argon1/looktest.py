"""Look test for argon1: Google Sans Flex + white/blue on the footage.
python looktest.py  -> prev/look_hook.jpg, prev/look_games.jpg, prev/look.jpg"""
import subprocess
import numpy as np
import skia
import imageio_ffmpeg
from PIL import Image

ROOT = "/Users/smartbook/Documents/ai-montage"
SP = f"{ROOT}/_work/argon1"
SRC = f"{ROOT}/sources/argon/1argon.mp4"
W, H = 1920, 1080
FF = imageio_ffmpeg.get_ffmpeg_exe()

TF = {w: skia.Typeface.MakeFromFile(f"{SP}/fonts/GoogleSansFlex-{w}.ttf") for w in (400, 500, 700)}

WHITE = (255, 255, 255)
INK = (31, 31, 31)          # Gemini app text #1f1f1f
BLUE = (11, 87, 208)        # Google primary #0b57d0
BLUE_SOFT = (211, 227, 253) # tonal blue #d3e3fd
SURFACE = (240, 244, 249)   # Gemini app surface #f0f4f9
PAGE = (248, 250, 253)


def grab(t):
    cmd = [FF, "-v", "error", "-ss", f"{t:.3f}", "-i", SRC, "-frames:v", "1",
           "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba", "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy()


def to_skia(arr):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.kRGBA_8888_ColorType,
                                alphaType=skia.kUnpremul_AlphaType)


def paint(rgb, a=1.0):
    return skia.Paint(Color=skia.Color(*rgb, int(255 * a)), AntiAlias=True)


def shadow(a, blur, dy):
    p = skia.Paint(Color=skia.Color(0, 0, 0, int(255 * a)), AntiAlias=True)
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur / 2))
    return p, dy


def text(c, s, x, y, size, w=700, rgb=WHITE, sh=None, track=0.0):
    f = skia.Font(TF[w], size)
    f.setEdging(skia.Font.Edging.kSubpixelAntiAlias)
    blob = skia.TextBlob.MakeFromString(s, f)
    if sh:
        sp, dy = shadow(*sh)
        c.drawTextBlob(blob, x, y + dy, sp)
    c.drawTextBlob(blob, x, y, paint(rgb))
    return f.measureText(s)


def gemini_logo():
    """Key the white out of logos/gemini.png (stand-in; the build redraws the sparkle as a vector)."""
    a = np.asarray(Image.open(f"{ROOT}/logos/gemini.png").convert("RGB")).astype(np.float32)
    al = np.clip((255 - a.min(2)) / 50.0, 0, 1)
    rgb = np.where(al[..., None] > 0, (a - 255 * (1 - al[..., None])) / np.maximum(al[..., None], 1e-3), 0)
    out = np.dstack([np.clip(rgb, 0, 255), al * 255]).astype(np.uint8)
    ys, xs = np.nonzero(al > 0.02)
    return to_skia(out[ys.min():ys.max() + 1, xs.min():xs.max() + 1])


def draw_img(c, img, x, y, w, h, sh=(0.30, 18, 8)):
    if sh:
        sp, dy = shadow(*sh)
        sp.setImageFilter(skia.ImageFilters.DropShadowOnly(0, dy, sh[1] / 2, sh[1] / 2,
                                                           skia.Color(0, 0, 0, int(255 * sh[0]))))
        c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear), sp)
    c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear),
                    skia.Paint(AntiAlias=True))


def hook(t=3.75):
    fr = grab(t)
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    c.drawImage(to_skia(fr), 0, 0)
    logo = gemini_logo()
    draw_img(c, logo, 92, 132, 118, 118)
    text(c, "Gemini 4", 232, 236, 100, 500, WHITE, (0.32, 14, 6))
    text(c, "Argon", 84, 410, 184, 700, WHITE, (0.32, 16, 7))
    # "taqdim qilindi": Google-style filled pill
    f = skia.Font(TF[500], 36)
    label = "Yangi model"
    tw = f.measureText(label)
    x, y, h = 96, 472, 64
    sp, dy = shadow(0.28, 16, 6)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, tw + 96, h), h / 2, h / 2)
    c.drawRRect(r.makeOffset(0, dy), sp)
    c.drawRRect(r, paint(BLUE))
    c.drawCircle(x + 36, y + h / 2, 9, paint(WHITE))
    c.drawSimpleText(label, x + 62, y + h / 2 + 13, f, paint(WHITE))
    return surf.makeImageSnapshot().toarray()


def games(t=7.6):
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    c.clear(skia.Color(*PAGE))
    # Gemini app header, top left
    logo = gemini_logo()
    draw_img(c, logo, 64, 52, 54, 54, sh=None)
    text(c, "Gemini", 136, 96, 44, 500, INK)
    f = skia.Font(TF[500], 30)
    chip = "4 Argon"
    cw = f.measureText(chip) + 76
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(290, 56, cw, 50), 25, 25), paint(SURFACE))
    c.drawSimpleText(chip, 312, 92, f, paint(INK))
    pth = skia.Path()
    ax = 290 + cw - 36
    pth.moveTo(ax, 76); pth.lineTo(ax + 16, 76); pth.lineTo(ax + 8, 86); pth.close()
    c.drawPath(pth, paint((68, 71, 70)))
    # carousel: big card + neighbours peeking
    cw_, ch_ = 1280, 720
    cx, cy = W / 2, 560
    shot = Image.open("/Users/smartbook/Downloads/foxfire-run-playglow.png").convert("RGB").crop((160, 525, 920, 952))
    shot = to_skia(np.dstack([np.asarray(shot.resize((cw_, ch_), Image.LANCZOS)),
                              np.full((ch_, cw_), 255, np.uint8)]))
    for dx in (-1340, 1340):
        r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx - cw_ / 2 + dx, cy - ch_ / 2 + 40, cw_, ch_ - 80), 36, 36)
        c.drawRRect(r, paint((226, 232, 241)))
    rect = skia.Rect.MakeXYWH(cx - cw_ / 2, cy - ch_ / 2, cw_, ch_)
    rr = skia.RRect.MakeRectXY(rect, 36, 36)
    sp, dy = shadow(0.22, 60, 22)
    c.drawRRect(rr.makeOffset(0, dy), sp)
    c.save(); c.clipRRect(rr, True)
    c.drawImage(shot, rect.x(), rect.y())
    c.restore()
    # Material page indicator under the card
    y = cy + ch_ / 2 + 56
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(W / 2 - 64, y - 9, 56, 18), 9, 9), paint(BLUE))
    for i, x in enumerate((W / 2 + 22, W / 2 + 58)):
        c.drawCircle(x, y, 9, paint((196, 199, 197)))
    return surf.makeImageSnapshot().toarray()


if __name__ == "__main__":
    a, b = hook(), games()
    Image.fromarray(a[..., :3]).save(f"{SP}/prev/look_hook.jpg", quality=92)
    Image.fromarray(b[..., :3]).save(f"{SP}/prev/look_games.jpg", quality=92)
    sheet = Image.new("RGB", (1920, 540 + 8))
    sheet.paste(Image.fromarray(a[..., :3]).resize((956, 538), Image.LANCZOS), (0, 5))
    sheet.paste(Image.fromarray(b[..., :3]).resize((956, 538), Image.LANCZOS), (964, 5))
    sheet.save(f"{SP}/prev/look.jpg", quality=92)
    print("ok")
