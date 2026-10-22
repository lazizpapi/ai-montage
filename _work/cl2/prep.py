"""cl2 asset prep -> assets/
- ic_*.png, jev.png: copied from _work/cl1/assets (the dock icons and Jev's pink squircle).
- wallet.png: emojis/wallet.png cropped to its alpha box.
- rocket.png, coin.png: Fluent Emoji "Color" SVGs (Microsoft, MIT licence; src/*.svg) rendered large with Skia,
  so they stay sharp at 4K. The 3D set is only 256 px; the Color SVGs look the same and scale.
"""
import os

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
OUT = f"{SP}/assets"


def render_svg(path, size):
    dom = skia.SVGDOM.MakeFromStream(skia.Stream.MakeFromFile(path))
    sz = dom.containerSize()
    surf = skia.Surface(size, size)
    c = surf.getCanvas()
    c.clear(skia.ColorTRANSPARENT)
    c.scale(size / sz.width(), size / sz.height())
    dom.render(c)
    arr = surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    im = Image.fromarray(arr)
    return im.crop(im.getbbox())


def main():
    os.makedirs(OUT, exist_ok=True)
    w = Image.open(f"{ROOT}/emojis/wallet.png").convert("RGBA")
    w.crop(w.getbbox()).save(f"{OUT}/wallet.png")
    render_svg(f"{SP}/src/rocket_color.svg", 1400).save(f"{OUT}/rocket.png")
    render_svg(f"{SP}/src/coin_color.svg", 600).save(f"{OUT}/coin.png")
    for n in ("wallet", "rocket", "coin"):
        im = Image.open(f"{OUT}/{n}.png")
        print(n, im.size)


if __name__ == "__main__":
    main()
