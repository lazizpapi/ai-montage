"""1.1b asset prep: procedural blue crumpled paper -> assets/paper.png (4200x1140).

The paper is a heightfield of many short V-creases (each a clipped |distance| to a line, faded
along the line), lit from the top-left, mapped onto the Claude-theme blues, plus fine grain.
Deterministic (fixed seed)."""
import os

import numpy as np
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
PW, PH = 4200, 1140
rng = np.random.default_rng(7)


def blur(a, r):
    """separable box blur x3 ~ gaussian (float64: float32 cumsums leave row/column streaks)"""
    a = a.astype(np.float64)
    for _ in range(3):
        for ax in (0, 1):
            c = np.cumsum(np.pad(a, [(r + 1, r) if i == ax else (0, 0) for i in range(2)], mode="edge"), axis=ax)
            a = (np.take(c, range(2 * r + 1, c.shape[ax]), axis=ax) - np.take(c, range(0, c.shape[ax] - 2 * r - 1), axis=ax)) / (2 * r + 1)
    return a


h = np.zeros((PH, PW), np.float32)
for scale, n in ((1.0, 420), (0.5, 900), (0.25, 600)):
    for _ in range(n):
        cx, cy = rng.uniform(-200, PW + 200), rng.uniform(-200, PH + 200)
        ang = rng.uniform(-0.55, 0.55) + (np.pi / 2 if rng.random() < 0.25 else 0)   # mostly near-horizontal creases
        L = rng.uniform(220, 620) * scale          # length along the crease
        wd = rng.uniform(50, 170) * scale          # how far the V reaches
        amp = rng.uniform(0.25, 1.0) * rng.choice([-1, 1])
        ux, uy = np.cos(ang), np.sin(ang)
        ext = int(abs(ux) * L + abs(uy) * wd + 4), int(abs(uy) * L + abs(ux) * wd + 4)
        x0, x1 = max(0, int(cx - ext[0])), min(PW, int(cx + ext[0]))
        y0, y1 = max(0, int(cy - ext[1])), min(PH, int(cy + ext[1]))
        if x1 <= x0 or y1 <= y0:
            continue
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        dx, dy = xx - cx, yy - cy
        s = dx * ux + dy * uy                       # along
        d = -dx * uy + dy * ux                      # across
        # tent across the crease, smooth window along it; both reach 0 inside the box (no box-edge steps)
        h[y0:y1, x0:x1] += amp * np.maximum(0, wd - np.abs(d)) * np.maximum(0, 1 - (s / L) ** 2) ** 2
h = blur(h, 1)

gy, gx = np.gradient(h)
k = 0.9
nx, ny, nz = -gx * k, -gy * k, np.ones_like(h)
nl = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2)
lx, ly, lz = -0.55, -0.6, 0.58                    # light from the top-left
ll = np.sqrt(lx ** 2 + ly ** 2 + lz ** 2)
shade = (nx * lx + ny * ly + nz * lz) / (nl * ll)
shade = (shade - np.median(shade)) / (np.percentile(shade, 97) - np.percentile(shade, 3))   # ~-0.5..0.5

# colour: dark crease #3f82c4 .. base #67a4d8 .. lit #8dbde7
base = np.array([0x67, 0xA4, 0xD8], np.float32)
dark = np.array([0x3B, 0x7C, 0xC0], np.float32)
lite = np.array([0x8F, 0xBF, 0xE8], np.float32)
s3 = np.clip(shade * 1.35, -1, 1)[..., None]
col = np.where(s3 < 0, base + (dark - base) * -s3, base + (lite - base) * s3)

# soft top-left light falloff + slight bottom-right darkening
yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
fall = 1.0 + 0.05 * (0.5 - yy / PH) + 0.02 * np.cos(2 * np.pi * xx / 1920.0)   # brighter top, no seams
col *= fall[..., None]

# paper grain + sparse specks
grain = blur(rng.normal(0, 1, (PH, PW)).astype(np.float32), 1) * 5.0
col += grain[..., None]
speck = rng.random((PH, PW)) < 0.0012
col[speck] *= 0.88
img = np.clip(col, 0, 255).astype(np.uint8)
os.makedirs(f"{SP}/assets", exist_ok=True)
Image.fromarray(img).save(f"{SP}/assets/paper.png")
Image.fromarray(img).crop((600, 0, 2520, 1080)).resize((960, 540)).save(f"{SP}/assets/paper_preview.jpg", quality=88)
print("paper", img.shape, img.reshape(-1, 3).mean(0).round())
