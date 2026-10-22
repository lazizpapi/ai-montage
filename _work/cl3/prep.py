"""cl3 asset prep -> assets/
- jev.png, arrow.png, bg_paper.png: copied from _work/cl1/assets (pink Jev squircle, yellow arrow, 4K green paper;
  cl1's prep.py makes them).
- emoji.png: src/emoji_point_3d.png = Microsoft Fluent Emoji 3D "index pointing at the viewer" (U+1FAF5, MIT
  licence, github.com/microsoft/fluentui-emoji), cropped to its alpha box. It is only 256 px: upscaled 4x
  (Lanczos) here once so the render samples a smooth source.
- card{1,2,3}.npy: the three "projects" teaser cards. User: "blurred videos ... cut it from any kind of video ... put
  it in blur so it can't be seen". Three gesture moments of the same series (sources/clauds/cl7.mp4), 3.0 s each at
  480x270, Gaussian blur baked in. Shape (frames, 270, 480, 3) uint8.
"""
import os
import shutil
import subprocess

import numpy as np
from PIL import Image, ImageFilter

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
OUT = f"{SP}/assets"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"

CARD_SRC = f"{ROOT}/sources/clauds/cl7.mp4"
CARD_STARTS = (4.0, 8.0, 18.0)   # s into cl7: three different gestures
CARD_LEN = 3.0
CW, CH = 480, 270
CARD_BLUR = 12.0                 # px at 480 wide (~27 px on the 1060 px card in 4K)


def main():
    os.makedirs(OUT, exist_ok=True)
    for n in ("jev.png", "arrow.png", "bg_paper.png"):
        shutil.copy(f"{ROOT}/_work/cl1/assets/{n}", f"{OUT}/{n}")

    em = Image.open(f"{SP}/src/emoji_point_3d.png").convert("RGBA")
    em = em.crop(em.getbbox())
    em.resize((em.width * 4, em.height * 4), Image.LANCZOS).save(f"{OUT}/emoji.png")

    for k, t0 in enumerate(CARD_STARTS):
        raw = subprocess.run(
            [FFMPEG, "-v", "error", "-ss", f"{t0}", "-t", f"{CARD_LEN}", "-i", CARD_SRC,
             "-vf", f"scale={CW}:{CH}:flags=area:in_color_matrix=bt709:in_range=tv,format=rgb24",
             "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        frames = np.frombuffer(raw, np.uint8).reshape(-1, CH, CW, 3)
        out = np.stack([np.asarray(Image.fromarray(f).filter(ImageFilter.GaussianBlur(CARD_BLUR))) for f in frames])
        np.save(f"{OUT}/card{k + 1}.npy", out)
        print(f"card{k + 1}", out.shape)

    print(sorted(os.listdir(OUT)))


if __name__ == "__main__":
    main()
