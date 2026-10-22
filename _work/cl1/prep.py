"""cl1 asset prep -> assets/
- dock icons: every logo becomes the same 512 px squircle app icon (user: "they have to be kind square shape,
  all logos"; ChatGPT on white, not transparent). Order = dock order.
- jev.png: the Jev AI mark lifted off its pink frame and re-set on a pink squircle (the same icon shape).
- arrow.png: arrows/arrow1.png recoloured yellow (user: yellow for the background words and arrows), cropped.
- portrait.png: emojis/paper-portrait.png cropped to its alpha box.
- bg_paper.png: backgrounds/green-paper.png turned landscape, sized for 4K plus a push margin, fine grain added
  back (the photo is only 736 px wide, so the upscale is soft).
"""
import os

import numpy as np
from PIL import Image, ImageFilter

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
OUT = f"{SP}/assets"
N = 512                 # icon size
SS = 4                  # supersampling for the squircle edge
YELLOW = (255, 212, 59)  # #ffd43b, Excalidraw's yellow


def squircle_mask(n=N, ex=5.0):
    """Apple-like continuous-corner superellipse |x|^ex + |y|^ex <= 1, antialiased"""
    m = n * SS
    u = (np.arange(m) + 0.5) / m * 2 - 1
    x, y = np.meshgrid(u, u)
    inside = (np.abs(x) ** ex + np.abs(y) ** ex <= 1.0).astype(np.float32)
    im = Image.fromarray((inside * 255).astype(np.uint8)).resize((n, n), Image.LANCZOS)
    return im


MASK = squircle_mask()


def icon_from_tile(img):
    """a logo that is already a full-bleed square tile: fit to N and clip to the squircle"""
    tile = img.convert("RGBA").resize((N, N), Image.LANCZOS)
    a = np.minimum(np.array(tile)[..., 3], np.array(MASK))
    tile.putalpha(Image.fromarray(a))
    return tile


def icon_on_plate(mark, plate_rgb, frac):
    """a mark centred on a solid squircle plate; frac = mark's longer side / N"""
    mark = mark.convert("RGBA")
    mark = mark.crop(mark.getbbox())
    s = frac * N / max(mark.size)
    mark = mark.resize((max(1, round(mark.width * s)), max(1, round(mark.height * s))), Image.LANCZOS)
    plate = Image.new("RGBA", (N, N), plate_rgb + (255,))
    plate.alpha_composite(mark, ((N - mark.width) // 2, (N - mark.height) // 2))
    plate.putalpha(MASK)
    return plate


def bbox_where(mask):
    ys, xs = np.nonzero(mask)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def main():
    os.makedirs(OUT, exist_ok=True)

    # ChatGPT: the black knot on a white squircle
    gpt = Image.open(f"{SP}/src/chatgpt_cropped.png")
    icon_on_plate(gpt, (255, 255, 255), 0.66).save(f"{OUT}/ic_chatgpt.png")

    # Claude: the orange tile (hole already filled in 1.2's copy) clipped to the shared squircle
    cl = Image.open(f"{SP}/src/claude_fixed.png").convert("RGBA")
    a = np.array(cl)[..., 3]
    cl = cl.crop(bbox_where(a > 200))
    # the tile's own corners are rounder than the squircle: fill the corners with its orange first
    arr = np.array(cl).astype(np.float32)
    orange = np.median(arr[arr[..., 3] > 250][:, :3], axis=0)
    base = Image.new("RGBA", cl.size, tuple(int(v) for v in orange) + (255,))
    base.alpha_composite(cl)
    icon_from_tile(base).save(f"{OUT}/ic_claude.png")

    # Gemini: the gradient star on white
    gem = Image.open(f"{ROOT}/logos/gemini.png").convert("RGBA")      # opaque, white ground = the plate
    icon_on_plate(gem, (255, 255, 255), 0.74).save(f"{OUT}/ic_gemini.png")

    # Kimi: the black rounded square sits in the middle of a white 1200x630 card
    km = Image.open(f"{ROOT}/logos/kimi.png").convert("RGBA")
    k = np.array(km)
    dark = (k[..., :3].max(axis=2) < 40) & (k[..., 3] > 200)
    x0, y0, x1, y1 = bbox_where(dark)
    pad = 6                                                   # shave the anti-aliased rim
    icon_from_tile(km.crop((x0 + pad, y0 + pad, x1 - pad, y1 - pad))).save(f"{OUT}/ic_kimi.png")

    # Perplexity: teal tile with a baked drop shadow -> crop the teal square only
    px = Image.open(f"{ROOT}/logos/perplexity.png").convert("RGBA")
    p = np.array(px).astype(np.int16)
    teal = (p[..., 3] > 250) & (p[..., 2] > p[..., 0] + 40) & (p[..., 1] > p[..., 0] + 40)
    x0, y0, x1, y1 = bbox_where(teal)
    pad = 10
    icon_from_tile(px.crop((x0 + pad, y0 + pad, x1 - pad, y1 - pad))).save(f"{OUT}/ic_perplexity.png")

    # Grok: white mark on black, full-bleed square already; pull the mark in a little
    gk = Image.open(f"{ROOT}/logos/grok.png").convert("RGB")
    g = np.array(gk)
    mark = (g.min(axis=2) > 128)
    x0, y0, x1, y1 = bbox_where(mark)
    gm = Image.fromarray(np.dstack([g, np.clip(g.max(axis=2).astype(np.int16) * 1, 0, 255).astype(np.uint8)]), "RGBA")
    gm = gm.crop((x0, y0, x1, y1))
    gm = Image.merge("RGBA", (*[Image.new("L", gm.size, 255)] * 3, gm.split()[0]))
    icon_on_plate(gm, (0, 0, 0), 0.62).save(f"{OUT}/ic_grok.png")

    # DeepSeek: white rounded tile with the blue whale, transparent corners
    ds = Image.open(f"{ROOT}/logos/deepseak.png").convert("RGBA")
    d = np.array(ds)
    x0, y0, x1, y1 = bbox_where(d[..., 3] > 200)
    tile = ds.crop((x0, y0, x1, y1))
    base = Image.new("RGBA", tile.size, (255, 255, 255, 255))
    base.alpha_composite(tile)
    icon_from_tile(base).save(f"{OUT}/ic_deepseek.png")

    # Jev AI: the black mark lifted off the pink and set on a pink squircle (1024 px: it is shown big)
    jv = np.array(Image.open(f"{ROOT}/logos/jev-ai.png").convert("RGB")).astype(np.float32)
    pink = np.median(jv[:20].reshape(-1, 3), axis=0)
    lum = jv @ np.array([0.2126, 0.7152, 0.0722])
    pl = float(pink @ np.array([0.2126, 0.7152, 0.0722]))
    ink = np.percentile(lum, 2)
    a = np.clip((pl - lum) / (pl - ink), 0, 1)
    a[a < 0.06] = 0
    mark = Image.fromarray(np.dstack([np.full(a.shape + (3,), 26, np.float32), a * 255]).astype(np.uint8), "RGBA")
    global N, MASK
    N0, M0 = N, MASK
    N, MASK = 1024, squircle_mask(1024)
    icon_on_plate(mark, tuple(int(v) for v in pink), 0.64).save(f"{OUT}/jev.png")
    N, MASK = N0, M0
    print("jev pink", pink, "ink lum", ink)

    # arrow: recolour yellow, keep the alpha, crop
    ar = Image.open(f"{ROOT}/arrows/arrow1.png").convert("RGBA")
    ar = ar.crop(ar.getbbox())
    aa = np.array(ar)
    aa[..., :3] = YELLOW
    Image.fromarray(aa).save(f"{OUT}/arrow.png")

    # portrait
    pt = Image.open(f"{ROOT}/emojis/paper-portrait.png").convert("RGBA")
    pt.crop(pt.getbbox()).save(f"{OUT}/portrait.png")

    # green paper: landscape, 4K + 10 % margin for the camera push, grain back on top of the soft upscale
    bg = Image.open(f"{ROOT}/backgrounds/green-paper.png").convert("RGB").transpose(Image.ROTATE_90)
    W2, H2 = 4224, 2376
    bg = bg.resize((W2, H2), Image.LANCZOS)
    rng = np.random.default_rng(7)
    grain = rng.normal(0, 1, (H2 // 2, W2 // 2)).astype(np.float32)
    grain = np.array(Image.fromarray(grain).resize((W2, H2), Image.BILINEAR))
    fine = rng.normal(0, 1, (H2, W2)).astype(np.float32)
    b = np.array(bg).astype(np.float32)
    b += (grain * 2.2 + fine * 1.6)[..., None]
    Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)).save(f"{OUT}/bg_paper.png")

    print(sorted(os.listdir(OUT)))


if __name__ == "__main__":
    main()
