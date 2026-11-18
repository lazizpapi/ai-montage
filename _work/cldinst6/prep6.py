"""cldinst6 assets: the Railway mark and the Google G (both copied from railway.com/login on 2026-11-13, the user's OK) rendered from SVG
to 512 px PNGs in assets/; Inter (Railway's UI font) and Google Sans Flex (Google's account chooser) copied from _work/90sec/fonts."""
import os
import shutil

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(SP))


def svg_png(src, dst, nat, size=512, pad=0):
    """nat = the SVG's own width/height in px (its width/height attributes); the canvas scales it up to size"""
    data = skia.Data.MakeWithCopy(open(src, "rb").read())
    dom = skia.SVGDOM.MakeFromStream(skia.MemoryStream(data))
    inner = size - 2 * pad
    dom.setContainerSize(skia.Size(nat, nat))
    surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(size, size, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))
    c = surf.getCanvas()
    c.clear(0)
    c.translate(pad, pad)
    c.scale(inner / nat, inner / nat)
    dom.render(c)
    arr = np.ascontiguousarray(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType))
    im = Image.fromarray(arr, "RGBA")
    bb = im.getchannel("A").getbbox()
    print(os.path.basename(dst), "alpha bbox", bb)
    im.save(dst)


svg_png(f"{ROOT}/logos/railway.svg", f"{SP}/assets/railway.png", 144)
svg_png(f"{ROOT}/logos/google-g.svg", f"{SP}/assets/google_g.png", 48)
for f, g in (("Inter[opsz,wght].ttf", "Inter-VF.ttf"), ("GoogleSansFlex-400.ttf", "GoogleSansFlex-400.ttf"), ("GoogleSansFlex-500.ttf", "GoogleSansFlex-500.ttf")):
    shutil.copy(f"{ROOT}/_work/90sec/fonts/{f}", f"{SP}/fonts/{g}")
print("fonts copied")
