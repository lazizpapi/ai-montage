# Before/after stills around candidate jump cuts -> cuts/pairs.jpg
import subprocess, sys, io
from PIL import Image, ImageDraw
SRC = "../../sourses/caludec/1.mp4"
ts = [float(x) for x in sys.argv[1:]]
def grab(t):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", SRC, "-frames:v", "1",
                          "-vf", "scale=640:-1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    return Image.open(io.BytesIO(out)).convert("RGB")
rows = []
for t in ts:
    a, b = grab(t - 0.08), grab(t + 0.03)
    r = Image.new("RGB", (1280, 360), "white"); r.paste(a, (0, 0)); r.paste(b, (640, 0))
    ImageDraw.Draw(r).text((8, 8), f"{t}", fill="red"); rows.append(r)
sheet = Image.new("RGB", (1280, 360 * len(rows)))
for i, r in enumerate(rows): sheet.paste(r, (0, 360 * i))
sheet.save("cuts/pairs.jpg", quality=85)
