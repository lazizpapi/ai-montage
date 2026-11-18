"""Blue flame evolution: the user's 9 PNGs -> stages on one canvas + morph flow between neighbours.

python prep.py            # assets/stage_<n>.npy (premultiplied RGBA uint8) + assets/flow_<n>.npz
python prep.py compare    # prev/flow_compare.jpg: 50% midpoints, DIS vs Farneback
"""
import os, sys
import numpy as np
import cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "src")
ASSETS = os.path.join(HERE, "assets")
PREV = os.path.join(HERE, "prev")

C = 1200            # square canvas
BASE_Y = 1140       # every flame sits on this line, like in the PNGs
UP = 2.0            # PNGs are about 410 px wide, the canvas works at twice that
# Later PNGs are drawn smaller inside the same width (526 -> 378 tall); this keeps the fire growing.
SCALE = [0.92, 1.00, 1.00, 1.02, 1.05, 1.08, 1.11, 1.14, 1.16]
FLOW_DIV = 2        # flow is computed at half canvas: smoother and far quicker
FLOW_BLUR = 9.0     # sigma at flow resolution; keeps the warp from tearing small shapes


def load_stage(n):
    a = np.asarray(Image.open(os.path.join(SRC, f"{n}.png")).convert("RGBA"), np.float32) / 255
    a[..., :3] *= a[..., 3:]
    s = UP * SCALE[n - 1]
    w, h = round(a.shape[1] * s), round(a.shape[0] * s)
    big = np.clip(cv2.resize(a, (w, h), interpolation=cv2.INTER_LANCZOS4), 0, 1)
    big[..., :3] = np.minimum(big[..., :3], big[..., 3:])
    out = np.zeros((C, C, 4), np.float32)
    x0, y0 = (C - w) // 2, BASE_Y - h
    out[y0:y0 + h, x0:x0 + w] = big
    return out


def guide(st):
    """Single channel the flow tracks: silhouette plus the inner flame's brightness."""
    small = cv2.resize(st, (C // FLOW_DIV, C // FLOW_DIV), interpolation=cv2.INTER_AREA)
    luma = small[..., 0] * .3 + small[..., 1] * .5 + small[..., 2] * .2
    return np.uint8(np.clip(small[..., 3] * .45 + luma * .55, 0, 1) * 255)


def flow_dis(a, b):
    d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    d.setFinestScale(1)
    return d.calc(a, b, None)


def flow_fb(a, b):
    return cv2.calcOpticalFlowFarneback(a, b, None, 0.6, 6, 41, 5, 7, 1.5, cv2.OPTFLOW_FARNEBACK_GAUSSIAN)


def full_flow(a, b, engine):
    f = engine(guide(a), guide(b))
    f = cv2.GaussianBlur(f, (0, 0), FLOW_BLUR)
    f = cv2.resize(f, (C, C), interpolation=cv2.INTER_CUBIC) * FLOW_DIV
    return f


YY, XX = np.mgrid[0:C, 0:C].astype(np.float32)


def warp(img, f, k):
    return cv2.remap(img, XX - k * f[..., 0], YY - k * f[..., 1], cv2.INTER_CUBIC,
                     borderMode=cv2.BORDER_CONSTANT, borderValue=0)


def compare():
    pairs = [(1, 2), (2, 3), (5, 6), (6, 7), (7, 8), (8, 9)]
    rows = []
    for name, engine in (("dis", flow_dis), ("farneback", flow_fb)):
        row = []
        for i, j in pairs:
            a, b = load_stage(i), load_stage(j)
            fab, fba = full_flow(a, b, engine), full_flow(b, a, engine)
            m = warp(a, fab, .5) * .5 + warp(b, fba, .5) * .5
            bg = np.array([14, 18, 30, 255], np.float32) / 255
            rgb = m[..., :3] + bg[:3] * (1 - m[..., 3:])
            row.append(cv2.resize(np.clip(rgb, 0, 1), (400, 400), interpolation=cv2.INTER_AREA))
        rows.append(np.hstack(row))
    Image.fromarray(np.uint8(np.vstack(rows) * 255)).save(os.path.join(PREV, "flow_compare.jpg"), quality=90)


def main():
    os.makedirs(ASSETS, exist_ok=True)
    stages = [load_stage(n) for n in range(1, 10)]
    for n, st in enumerate(stages, 1):
        np.save(os.path.join(ASSETS, f"stage_{n}.npy"), np.uint8(np.round(st * 255)))
    for i in range(8):
        fab = full_flow(stages[i], stages[i + 1], flow_fb)
        fba = full_flow(stages[i + 1], stages[i], flow_fb)
        np.savez_compressed(os.path.join(ASSETS, f"flow_{i + 1}.npz"),
                            ab=fab.astype(np.float16), ba=fba.astype(np.float16))
        print("flow", i + 1, "->", i + 2, "max px", round(float(np.abs(fab).max()), 1), flush=True)


if __name__ == "__main__":
    os.makedirs(PREV, exist_ok=True)
    compare() if sys.argv[1:] == ["compare"] else main()
