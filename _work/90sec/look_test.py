import numpy as np, skia
from PIL import Image
from kit import *

if not os.path.exists(f"{SP}/assets/paper.png"):
    make_paper(f"{SP}/assets/paper.png")
out = np.zeros((H, W, 4), np.uint8)
s = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
c = s.getCanvas()
draw_paper(c, skia.Rect.MakeWH(W, H), f"{SP}/assets/paper.png")
# cloud
cl = cloud_pts(1920, 1000, 3000, 1500, bumps=12, seed=3)
marker_fill(c, cl, WHITE, a=0.0)
p = poly_path(cl[:-12]); c.drawPath(p, paint(WHITE, 0.55))
draw_ink(c, cl, 13, seed=11)
for i, (ch, x) in enumerate(zip("FIKR", (1080, 1620, 2160, 2760))):
    draw_letter(c, ch, x, 980, 620, seed=i * 17)
    # blank line under each
    draw_ink(c, seg((x - 210, 1460), (x + 210, 1460)), 7, seed=40 + i, rgb=PENCIL)
hand_text(c, "Rol", 2600, 1440, 120, seed=2)
for k, (x, y) in enumerate(((1700, 1900), (1560, 2040))):
    pts = ellipse(x, y, 70 - k * 25, 50 - k * 18, n=60)
    draw_ink(c, pts, 10, seed=60 + k)
sh, h1, h2 = arrow_pts((1080, 380), (2760, 420), bend=-0.18, head=70)
for j, q in enumerate((sh, h1, h2)):
    draw_ink(c, q, 11, seed=80 + j, rgb=INK)
hand_text(c, "to‘g‘ri prompt", 300, 300, 130, path=MARKER, seed=5)
Image.fromarray(out[:, :, :3]).save("prev/look_test.jpg", quality=90)
Image.fromarray(out[:, :, :3]).resize((1920, 1080), Image.LANCZOS).save("prev/look_test_s.jpg", quality=90)
print("ok")
