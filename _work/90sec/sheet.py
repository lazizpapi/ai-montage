"""python sheet.py STEP COLS ROWS TW OUTPREFIX  -- contact sheets from thumbs/ (2 fps), every STEP-th frame, time on each tile."""
import sys, glob, numpy as np
from PIL import Image, ImageDraw, ImageFont
step, cols, rows, tw, pre = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
fs = sorted(glob.glob("thumbs/f_*.jpg"))[::step]
th = int(tw * 9 / 16)
font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 22)
per = cols * rows
for k in range(0, len(fs), per):
    sh = Image.new("RGB", (cols * tw, rows * th), "black")
    d = ImageDraw.Draw(sh)
    for i, f in enumerate(fs[k:k + per]):
        n = int(f.split("_")[-1].split(".")[0])
        t = (n - 1) / 2
        im = Image.open(f).resize((tw, th))
        x, y = (i % cols) * tw, (i // cols) * th
        sh.paste(im, (x, y))
        lab = f"{int(t//60)}:{t%60:04.1f}"
        d.rectangle([x, y, x + 86, y + 28], fill="black")
        d.text((x + 4, y + 2), lab, fill="yellow", font=font)
    sh.save(f"{pre}_{k//per:02d}.jpg", quality=85)
    print(f"{pre}_{k//per:02d}.jpg")
