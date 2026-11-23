"""2.1 (claude-course) prep: fonts, logos and Lucide icons into this folder.
python prep.py
- The user's Google Drive and Excel logos (logos/google-drive.png 167x148, logos/excel.png 159x148, sent in chat 2026-11-18) are
  small, opaque and Drive's is cut at both sides, so both are redrawn here as vectors in their own colours (sampled from the files:
  Drive #0066DA #00AC47 #EA4335 #00832D #2684FC #FFBA00; Excel #21A366 #33C481 #107C41 #185C37, the front tile #18884F -> #0B6631)
  and rendered at 1024 px. The files themselves are the colour / shape reference.
- Google G: logos/google-g.svg (vector) at 1024 px. Instagram: logos/instagram.webp (real alpha). Notion: logos/notion.png.
- Claude, Premiere, Meta, YouTube: 1.1cc's prepared copies."""
import glob
import os
import shutil

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
ROOT = os.path.dirname(WORK)
for d in ("fonts", "assets", "src/lucide", "prev"):
    os.makedirs(f"{SP}/{d}", exist_ok=True)

for f in glob.glob(f"{WORK}/1.1cc/fonts/*.ttf"):
    shutil.copy(f, f"{SP}/fonts/")
for n in ("claude", "premiere", "meta", "youtube"):
    shutil.copy(f"{WORK}/1.1cc/assets/{n}.png", f"{SP}/assets/{n}.png")


def crop_alpha(im, dst, size=1024, pad=6):
    a = np.asarray(im)[..., 3]
    ys, xs = np.where(a > 8)
    im = im.crop((max(0, xs.min() - pad), max(0, ys.min() - pad), min(im.width, xs.max() + pad + 1), min(im.height, ys.max() + pad + 1)))
    k = size / max(im.size)
    if k < 1:
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    im.save(dst)
    print(os.path.basename(dst), im.size)


def render_svg(svg, vw, vh, dst, size=1024):
    """an SVG string (viewBox 0 0 vw vh) rendered so its longer side is `size`, cropped to its alpha"""
    k = size / max(vw, vh)
    w, h = round(vw * k), round(vh * k)
    arr = np.zeros((h, w, 4), np.uint8)
    surf = skia.Surface(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    c = surf.getCanvas()
    c.scale(k, k)
    dom = skia.SVGDOM.MakeFromStream(skia.MemoryStream(skia.Data.MakeWithCopy(svg.encode())))
    dom.setContainerSize(skia.Size(vw, vh))
    dom.render(c)
    crop_alpha(Image.fromarray(arr.copy(), "RGBA"), dst, size, pad=2)


# Google Drive (the 2020 mark): six pieces, viewBox 87.3 x 78
DRIVE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 87.3 78">
<path d="m6.6 66.85 3.85 6.65c.8 1.4 1.95 2.5 3.3 3.3l13.75-23.8h-27.5c0 1.55.4 3.1 1.2 4.5z" fill="#0066da"/>
<path d="m43.65 25-13.75-23.8c-1.35.8-2.5 1.9-3.3 3.3l-25.4 44a9.06 9.06 0 0 0 -1.2 4.5h27.5z" fill="#00ac47"/>
<path d="m73.55 76.8c1.35-.8 2.5-1.9 3.3-3.3l1.6-2.75 7.65-13.25c.8-1.4 1.2-2.95 1.2-4.5h-27.502l5.852 11.5z" fill="#ea4335"/>
<path d="m43.65 25 13.75-23.8c-1.35-.8-2.9-1.2-4.5-1.2h-18.5c-1.6 0-3.15.45-4.5 1.2z" fill="#00832d"/>
<path d="m59.8 53h-32.3l-13.75 23.8c1.35.8 2.9 1.2 4.5 1.2h50.8c1.6 0 3.15-.45 4.5-1.2z" fill="#2684fc"/>
<path d="m73.4 26.5-12.7-22c-.8-1.4-1.95-2.5-3.3-3.3l-13.75 23.8 16.15 28h27.45c0-1.55-.4-3.1-1.2-4.5z" fill="#ffba00"/>
</svg>"""


def excel_svg():
    """Excel's 2019 mark as in the user's file (its pixels, x 35-140, y 25-123): a sheet of four bands, two columns, and the
    front tile with the white X"""
    sx, sy, sw, sh = 60, 25, 80.4, 98      # the sheet
    bh = sh / 4
    mid = 101
    bands = [("#21A366", "#33C481"), ("#107C41", "#21A366"), ("#185C37", "#107C41"), ("#185C37", "#185C37")]
    parts = [f'<clipPath id="s"><rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="3.2"/></clipPath><g clip-path="url(#s)">']
    for i, (l, r) in enumerate(bands):
        y = sy + i * bh
        parts.append(f'<rect x="{sx}" y="{y}" width="{mid - sx}" height="{bh + 0.4}" fill="{l}"/>')
        parts.append(f'<rect x="{mid}" y="{y}" width="{sx + sw - mid}" height="{bh + 0.4}" fill="{r}"/>')
    # the front tile's shadow on the sheet
    parts.append(f'<rect x="{sx}" y="49" width="{93 - sx}" height="56" rx="3" fill="#000" opacity="0.28"/>')
    parts.append('</g>')
    tx, ty, ts = 35, 47, 55
    parts.append('<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#18884F"/>'
                 '<stop offset="0.5" stop-color="#117E43"/><stop offset="1" stop-color="#0B6631"/></linearGradient>')
    parts.append(f'<rect x="{tx}" y="{ty}" width="{ts}" height="{ts - 1}" rx="3.2" fill="url(#g)"/>')
    # the X: 26.4 x 30.4 centred on the tile, strokes ~7.6 wide
    w, h, a, d = 26.4, 30.4, 7.8, 3.3
    y1 = (w / 2 - a) * (h / 2) / (w / 2 - d)
    pts = [(0, 0), (a, 0), (w / 2, y1), (w - a, 0), (w, 0), (w / 2 + d, h / 2), (w, h), (w - a, h), (w / 2, h - y1), (a, h), (0, h),
           (w / 2 - d, h / 2)]
    ox, oy = tx + ts / 2 - w / 2, ty + (ts - 1) / 2 - h / 2
    parts.append('<polygon fill="#FFFFFF" points="' + " ".join(f"{ox + x:.2f},{oy + y:.2f}" for x, y in pts) + '"/>')
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="30 20 115 108">' + "".join(parts) + "</svg>"


def render_svg_vb(svg, x0, y0, vw, vh, dst, size=1024):
    k = size / max(vw, vh)
    w, h = round(vw * k), round(vh * k)
    arr = np.zeros((h, w, 4), np.uint8)
    surf = skia.Surface(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    c = surf.getCanvas()
    c.scale(k, k)
    c.translate(-x0, -y0)
    svg = svg.replace(f'viewBox="{x0} {y0} {vw} {vh}"', "")
    dom = skia.SVGDOM.MakeFromStream(skia.MemoryStream(skia.Data.MakeWithCopy(svg.encode())))
    dom.setContainerSize(skia.Size(x0 + vw, y0 + vh))
    dom.render(c)
    crop_alpha(Image.fromarray(arr.copy(), "RGBA"), dst, size, pad=2)


render_svg(DRIVE, 87.3, 78, f"{SP}/assets/drive.png")
render_svg_vb(excel_svg(), 30, 20, 115, 108, f"{SP}/assets/excel.png")
render_svg(open(f"{ROOT}/logos/google-g.svg", encoding="utf-8").read(), 48, 48, f"{SP}/assets/google.png")
crop_alpha(Image.open(f"{ROOT}/logos/instagram.webp").convert("RGBA"), f"{SP}/assets/instagram.png")
crop_alpha(Image.open(f"{ROOT}/logos/notion.png").convert("RGBA"), f"{SP}/assets/notion.png")

NEED = ["user", "monitor", "folder", "file-text", "mouse-pointer-2", "layout-template", "check", "x", "search", "send", "plus",
        "pencil", "scissors", "sparkles", "calendar", "table", "history", "link", "users", "heart", "image", "arrow-up",
        "message-square-text", "zap"]
for n in NEED:
    hits = glob.glob(f"{WORK}/*/src/lucide/{n}.svg")
    if not hits:
        print("missing icon", n)
        continue
    shutil.copy(hits[0], f"{SP}/src/lucide/{n}.svg")
print(len(os.listdir(f"{SP}/src/lucide")), "icons")
