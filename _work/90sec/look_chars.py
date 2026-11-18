import numpy as np, skia
from PIL import Image
from kit import *
from chars import *

out = np.zeros((H, W, 4), np.uint8)
s = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
c = s.getCanvas()
draw_paper(c, skia.Rect.MakeWH(W, H), f"{SP}/assets/paper.png")
xs = [480, 1380, 2280, 3180]
for i, (cos, arms, mood) in enumerate(((None, "down", "happy"), ("doctor", "down", "meh"), ("teacher", "hold", "happy"), ("smm", "hold", "big"))):
    draw_buddy(c, xs[i], 1500, 0.9, costume=cos, arms=arms, mood=mood, seed=i * 7)
draw_buddy(c, 1900, 2150, 0.5, costume="friend", arms="wave", mood="big", seed=99)
poof(c, 3300, 1900, 220, 0.4, seed=5)
Image.fromarray(out[:, :, :3]).resize((1920, 1080), Image.LANCZOS).save("prev/look_chars.jpg", quality=90)
print("ok")
