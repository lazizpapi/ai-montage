# Source stills at given times -> prev/src_<t>.jpg and a contact sheet prev/src_sheet.jpg (960 px tiles)
import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
SRC = "../../sources/Claude-Course/8cld.mp4"
ts = [float(a) for a in sys.argv[2:]]
name = sys.argv[1]
tiles = []
for t in ts:
    p = f"prev/src_{t:.2f}.jpg"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{t:.3f}", "-i", SRC, "-frames:v", "1", "-q:v", "2", p], check=True)
    im = Image.open(p).resize((960, 540))
    ImageDraw.Draw(im).text((12, 8), f"{t:.2f}", fill=(255, 255, 0), font=ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 36))
    tiles.append(im)
cols = 4
rows = -(-len(tiles) // cols)
sheet = Image.new("RGB", (cols * 960, rows * 540))
for i, im in enumerate(tiles):
    sheet.paste(im, ((i % cols) * 960, (i // cols) * 540))
sheet.save(f"prev/{name}.jpg", quality=85)
