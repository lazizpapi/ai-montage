"""1clvid backdrop -> assets/bg_dark.png, assets/bg_light.png. A studio built in code (not one of the paper photos): a seamless
wall and floor, one soft pool of light, and soft blind-shaped slats echoing the window in the speaker's room."""
import os

import numpy as np
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
W, H = 3840, 2160
FLOOR = 1880
THEMES = {
    "dark": dict(hi=(82, 71, 59), lo=(13, 11, 10), floor_hi=(46, 41, 36), floor_lo=(9, 8, 8), slat=0.42),
    "light": dict(hi=(247, 242, 234), lo=(201, 194, 184), floor_hi=(236, 230, 221), floor_lo=(196, 189, 179), slat=0.05),
}
rng = np.random.default_rng(11)
y, x = np.mgrid[0:H, 0:W].astype(np.float32)


def mix(a, b, k):
    return np.array(a, np.float32)[None, None] * (1 - k[..., None]) + np.array(b, np.float32)[None, None] * k[..., None]


for name, th in THEMES.items():
    pool = np.exp(-(((x - W * 0.5) / (W * 0.40)) ** 2 + ((y - H * 0.50) / (H * 0.58)) ** 2))
    wall = mix(th["lo"], th["hi"], pool)
    u = x * 0.88 + y * 0.47
    band = np.clip((np.sin(u * 2 * np.pi / 300) - 0.1) / 0.5, 0, 1)
    band = band * band * (3 - 2 * band)
    area = np.exp(-(((x - W * 0.34) / (W * 0.30)) ** 2 + ((y - H * 0.34) / (H * 0.42)) ** 2))
    wall *= 1 + th["slat"] * (band * area)[..., None]
    fall = np.clip((y - FLOOR) / (H - FLOOR), 0, 1) ** 0.7
    sheen = np.exp(-((x - W * 0.5) / (W * 0.42)) ** 2)
    floor = mix(th["floor_lo"], th["floor_hi"], (1 - fall) * sheen)
    k = np.clip((y - FLOOR + 14) / 28, 0, 1)[..., None]
    img = wall * (1 - k) + floor * k
    img += rng.normal(0, 1.1, (H, W, 1)).astype(np.float32)  # grain, so the dark gradient doesn't band after x264
    Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(f"{SP}/assets/bg_{name}.png", compress_level=1)
    print("bg", name)
