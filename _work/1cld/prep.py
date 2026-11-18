"""1cld prep: fonts, logos and Lucide icons into this folder; the Anthropic mark cut out of the user's flat PNG.
python prep.py"""
import glob
import os
import shutil

import numpy as np
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(SP)
ROOT = os.path.dirname(WORK)

# fonts: the clusag set (Inter, Inter Display, Source Serif 4, Roboto)
for f in glob.glob(f"{WORK}/clusag5/fonts/*.ttf"):
    shutil.copy(f, f"{SP}/fonts/")

# logos: Claude's fixed copy (clusag), the matched squircle set (cl1's prep) for the AI shelf, lanes and timeline
shutil.copy(f"{WORK}/clusag5/assets/claude.png", f"{SP}/assets/claude.png")
for n in ["claude", "chatgpt", "gemini", "grok", "deepseek"]:
    shutil.copy(f"{WORK}/cl1/assets/ic_{n}.png", f"{SP}/assets/ic_{n}.png")

# the Anthropic mark (logos/anthropic.png: 512 px, ink A\ on opaque cream, no alpha).
# Ink coverage -> upscaled x6 -> a narrow threshold keeps the straight edges sharp -> 2x box down = anti-aliased 1536 px mask
L = np.asarray(Image.open(f"{ROOT}/logos/anthropic.png").convert("L")).astype(np.float32)
ink = np.clip((240 - L) / (240 - 20), 0, 1)
big = np.asarray(Image.fromarray((ink * 255).astype(np.uint8)).resize((512 * 6, 512 * 6), Image.BICUBIC)).astype(np.float32) / 255
m = np.clip((big - 0.5) / 0.08 + 0.5, 0, 1)
m = m.reshape(1536, 2, 1536, 2).mean((1, 3))
ys, xs = np.where(m > 0.01)
pad = 12
m = m[ys.min() - pad:ys.max() + pad, xs.min() - pad:xs.max() + pad]
rgba = np.zeros(m.shape + (4,), np.uint8)
rgba[..., :3] = (20, 20, 19)
rgba[..., 3] = (m * 255 + 0.5).astype(np.uint8)
Image.fromarray(rgba).save(f"{SP}/assets/anthropic.png")
print("anthropic", rgba.shape)

# Lucide icons used here, copied from whichever pipeline already has them
NEED = ["stethoscope", "graduation-cap", "target", "instagram", "ruler", "palette", "laptop", "store", "camera", "hammer",
        "scissors", "megaphone", "paintbrush", "wrench", "handshake", "heart", "user", "book-open", "message-circle",
        "message-square-text", "bot", "search", "table", "file-text", "send", "crown", "sparkles", "layout-template",
        "check", "users", "lightbulb", "zap", "school", "building-2"]
for n in NEED:
    hits = glob.glob(f"{WORK}/*/src/lucide/{n}.svg")
    if not hits:
        print("missing icon", n)
        continue
    shutil.copy(hits[0], f"{SP}/src/lucide/{n}.svg")
print(len(os.listdir(f"{SP}/src/lucide")), "icons")
