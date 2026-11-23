"""Clip 1's held last page (1ccd's s_next at its last frame) drawn with 1ccd's own render.py onto transparent surfaces:
  assets/c1_row.png   way 1's row ("1 Claude ilovasi" + the Code switch, ✓) and its "Bugun" pill
  assets/c1_card.png  the "Keyingi dars" card with rows 2 and 3 in it
c1_sprites.json gives each sprite's top-left in page pixels. Then the page + both sprites is checked against 1ccd's own frame.
Run by prep.py (its own process: importing 1ccd's render.py points the kit at 1ccd's fonts and assets)."""
import json
import os
import sys

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
sys.path.insert(0, f"{WORK}/1ccd")
import render as r1   # noqa: E402

T = (r1.NFRAMES - 1) / r1.FPS
W, H = r1.W, r1.H


def surface():
    arr = np.zeros((H, W, 4), np.uint8)
    return arr, skia.Surface(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)


def draw_rows(c, t, which):
    """the body of 1ccd's s_next loop for the rows in `which` (copied as it is)"""
    for i in which:
        a, r, _ = r1.enter(t, r1.PUSH12 + 0.1 + i * 0.08, 0.5)
        cx, cy, s = r1.row_rect_at(i, t)
        lit = r1.show_k(t, r1.P12_RING, r1.P12_NEXT + 0.2, 0.3, 0.3) if i > 0 else r1.smooth((t - r1.P12_BUGUN) / 0.4)
        c.save()
        c.translate(cx, cy + r)
        c.scale(s, s)
        r1.way_row(c, i, -r1.R_W / 2, -r1.R_H / 2, r1.R_W, r1.R_H, 1.0, lit, 1.0 if i == 0 else 0.0, lit, a)
        if i > 0:
            r1.ring_burst(c, -r1.R_W / 2 + 130, 0, t, r1.P12_RING + (i - 1) * 0.1, 80, 220, r1.ACCENT, 0.45)
            ia = r1.smooth((t - r1.P12_INST - (i - 1) * 0.15) / 0.3)
            if ia > 0:
                c.drawCircle(r1.R_W / 2 - 200, 0, 110, r1.paint(r1.PEACH, ia))
                r1.download_glyph(c, r1.R_W / 2 - 200, -5, 130, r1.ACCENT, ia)
        else:
            r1.ring_burst(c, -r1.R_W / 2 + 330, 0, t, r1.P12_APP, 120, 300, r1.ACCENT, 0.5)
            ka = r1.smooth((t - r1.P12_USE) / 0.35)
            if ka > 0:
                c.save()
                c.translate(r1.R_W / 2 - 470, -70 + (1 - r1.ease_out_quart(ka)) * 30)
                c.saveLayerAlpha(None, int(255 * ka))
                r1.mode_switch(c, 0, 0, 1.0, r1.smooth((t - r1.P12_USE - 0.2) / 0.3), 0.9)
                c.restore()
                c.restore()
        c.restore()


def bugun(c, t):
    ba, br, _ = r1.enter(t, r1.P12_BUGUN + 0.4, 0.5)
    if ba > 0:
        cx, cy, s = r1.row_rect_at(0, t)
        r1.pill(c, cx - r1.R_W * s / 2 + 230, cy - r1.R_H * s / 2 - 110 + br, "Bugun", "uisb", 80, r1.WHITE, r1.ACCENT, pad=70, h=150, a=ba)


def save(arr, surf, name):
    snap = surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    box = Image.fromarray(snap[..., 3]).getbbox()
    Image.fromarray(snap).crop(box).save(f"{SP}/assets/{name}.png")
    print(name, box)
    return box[:2]


arr, s = surface()
draw_rows(s.getCanvas(), T, [0])
bugun(s.getCanvas(), T)
pos = {"c1_row": save(arr, s, "c1_row")}
arr, s = surface()
r1.next_card2(s.getCanvas(), T)
draw_rows(s.getCanvas(), T, [1, 2])
pos["c1_card"] = save(arr, s, "c1_card")
json.dump(pos, open(f"{SP}/c1_sprites.json", "w"), indent=1)

# check: the page + both sprites against 1ccd's own last frame
ref = np.zeros((H, W, 4), np.uint8)
r1.render_frame(np.zeros((H, W, 4), np.uint8), T, ref)
out, s = surface()
c = s.getCanvas()
c.drawRect(skia.Rect.MakeWH(W, H), r1.paint(r1.PAGE))
for name in ("c1_card", "c1_row"):
    im = Image.open(f"{SP}/assets/{name}.png")
    sk = skia.Image.fromarray(np.array(im), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    c.drawImage(sk, *pos[name])
d = np.abs(out[..., :3].astype(int) - ref[..., :3].astype(int))
print("vs 1ccd's last frame: max diff", d.max(), "pixels > 2:", int((d.max(axis=2) > 2).sum()))
Image.fromarray(ref[..., :3]).save(f"{SP}/prev/c1_last_ref.png")
