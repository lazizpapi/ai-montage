"""REA 1 asset prep: cut the Duolingo owls and the welcome-screen pieces out of the user's images into assets/.

creatives/duolingo.png         8 owl poses on cream (#fffdf5); we take the jumping one (top-left) and the excited one
creatives/duolingo-screen.png  the welcome screen (520x924, white); cut into owl / wordmark / tagline / 2 buttons

Keying: alpha from the colour distance to the background, then a flood fill from the crop border; anything the
fill can't reach (eye whites, button text) is made opaque, as the claude logo fix."""
import os
from collections import deque

import numpy as np
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"


def key(rgb, bg, soft=60.0, floor=None, min_area=600, choke=0):
    """floor: drop the light-grey floor shadow in rows >= this; min_area: drop specks (sparkles, noise);
    choke: shrink the edge by this many px (the pose sheet has a pale rim around each owl)"""
    a = rgb.astype(np.float32)
    d = np.sqrt(((a - np.array(bg, np.float32)) ** 2).sum(2))
    alpha = np.clip((d - 10) / soft, 0, 1)
    if floor is not None:
        mx, sat = a.max(2), a.max(2) - a.min(2)
        shadow = (sat < 24) & (mx > 140)
        shadow[:floor] = False
        alpha[shadow] = 0
    H, W = alpha.shape
    outside = np.zeros((H, W), bool)
    q = deque()
    for y in range(H):
        for x in (0, W - 1):
            q.append((y, x))
    for x in range(W):
        for y in (0, H - 1):
            q.append((y, x))
    while q:
        y, x = q.popleft()
        if outside[y, x] or alpha[y, x] >= 0.5:
            continue
        outside[y, x] = True
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < H and 0 <= nx < W and not outside[ny, nx]:
                q.append((ny, nx))
    # pixels outside keep their soft alpha only if they touch the shape (anti-aliased rim); the rest go clear
    alpha = np.where(outside, alpha, 1.0)
    alpha[~big_components(alpha >= 0.5, min_area, outside)] = 0
    for _ in range(choke):
        e = alpha.copy()
        e[1:] = np.minimum(e[1:], alpha[:-1]); e[:-1] = np.minimum(e[:-1], alpha[1:])
        e[:, 1:] = np.minimum(e[:, 1:], alpha[:, :-1]); e[:, :-1] = np.minimum(e[:, :-1], alpha[:, 1:])
        alpha = e
    # un-mix the background out of the rim pixels
    k = np.clip(alpha, 1e-3, 1)[..., None]
    col = np.clip((a - (1 - k) * np.array(bg, np.float32)) / k, 0, 255)
    col = np.where(outside[..., None] & (alpha[..., None] < 1), col, a)
    out = np.dstack([col, alpha * 255]).round().astype(np.uint8)
    return out


def big_components(solid, min_area, outside):
    """mask of every pixel belonging to a solid component of at least min_area px, plus its soft rim"""
    H, W = solid.shape
    lab = np.zeros((H, W), np.int32)
    keep = np.zeros((H, W), bool)
    n = 0
    for y0, x0 in zip(*np.where(solid)):
        if lab[y0, x0]:
            continue
        n += 1
        pts = [(y0, x0)]
        lab[y0, x0] = n
        i = 0
        while i < len(pts):
            y, x = pts[i]
            i += 1
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ny, nx = y + dy, x + dx
                if 0 <= ny < H and 0 <= nx < W and solid[ny, nx] and not lab[ny, nx]:
                    lab[ny, nx] = n
                    pts.append((ny, nx))
        if len(pts) >= min_area:
            ys, xs = zip(*pts)
            keep[list(ys), list(xs)] = True
    # grow by 2 px so the anti-aliased rim stays
    g = keep.copy()
    for _ in range(2):
        g[1:] |= g[:-1]; g[:-1] |= g[1:]; g[:, 1:] |= g[:, :-1]; g[:, :-1] |= g[:, 1:]
    return g


def crop_alpha(rgba, pad=2):
    ys, xs = np.where(rgba[..., 3] > 8)
    return rgba[max(ys.min() - pad, 0):ys.max() + pad + 1, max(xs.min() - pad, 0):xs.max() + pad + 1]


def save(rgba, name):
    Image.fromarray(rgba).save(f"{SP}/assets/{name}")
    print(name, rgba.shape[1], "x", rgba.shape[0])


sheet = np.array(Image.open(f"{ROOT}/creatives/duolingo.png").convert("RGB"))
CREAM = (255, 253, 245)
# boxes from a component scan of the sheet: body + feet, stopping above the floor shadow
save(crop_alpha(key(sheet[88:330, 118:434], CREAM, floor=225, choke=2)), "owl_jump.png")       # wings out, mouth open, feet up
save(crop_alpha(key(sheet[117:375, 510:750], CREAM, floor=225, choke=2)), "owl_happy.png")      # hands on cheeks (sparkles left out)

scr = np.array(Image.open(f"{ROOT}/creatives/duolingo-screen.png").convert("RGB"))
WHITE = (255, 255, 255)
# rows from a scan of non-white rows: owl 188-424 (its floor shadow is the last ~14 rows), wordmark 468-524,
# tagline 551-575, GET STARTED 746-813, I ALREADY HAVE AN ACCOUNT 833-902
PIECES = {
    "scr_owl.png": (186, 428),
    "scr_word.png": (466, 527),
    "scr_tag.png": (549, 578),
    "scr_btn1.png": (744, 816),
    "scr_btn2.png": (831, 905),
}
for name, (y0, y1) in PIECES.items():
    rgba = key(scr[y0:y1], WHITE, soft=40.0, floor=210 if name == "scr_owl.png" else None, min_area=30 if name == "scr_owl.png" else 3)
    ys, xs = np.where(rgba[..., 3] > 8)
    x0, x1 = xs.min(), xs.max()
    print("  ", name, "screen box", (int(x0), y0 + int(ys.min()), int(x1), y0 + int(ys.max())))
    save(crop_alpha(rgba), name)


def upscale2(name):
    """2x of a keyed sprite for the bigger desk owl: Lanczos on premultiplied colour, then the alpha edge
    re-tightened so the flat-vector look stays crisp instead of soft"""
    a = np.array(Image.open(f"{SP}/assets/{name}")).astype(np.float32) / 255
    pre = a.copy()
    pre[..., :3] *= pre[..., 3:]
    size = (a.shape[1] * 2, a.shape[0] * 2)
    up = np.dstack([np.asarray(Image.fromarray(pre[..., i]).resize(size, Image.LANCZOS)) for i in range(4)])
    up = np.clip(up, 0, 1)
    al = up[..., 3:]
    col = np.where(al > 1e-3, up[..., :3] / np.maximum(al, 1e-3), 0)
    al = np.clip((al - 0.5) * 1.5 + 0.5, 0, 1)
    out = (np.dstack([np.clip(col, 0, 1), al]) * 255).round().astype(np.uint8)
    save(out, name.replace(".png", "@2x.png"))


upscale2("owl_jump.png")
upscale2("owl_happy.png")
