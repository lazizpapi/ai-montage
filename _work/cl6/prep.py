"""cl6 asset prep -> assets/
- jev.png, arrow.png, bg_paper.png: copied from _work/cl1/assets (pink Jev squircle, yellow arrow, 4K green paper;
  cl1's prep.py makes them).
- brain.png: src/brain.png = the user's robotic brain (from seq01), cropped to its alpha box.
- telegram.png: src/telegram.png = logos/telegram.png (blue circle + plane), cropped to its alpha box.
"""
import os
import shutil

from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
OUT = f"{SP}/assets"


def crop(name):
    im = Image.open(f"{SP}/src/{name}").convert("RGBA")
    im = im.crop(im.getbbox())
    im.save(f"{OUT}/{name}")
    print(name, im.size)


def main():
    os.makedirs(OUT, exist_ok=True)
    for n in ("jev.png", "arrow.png", "bg_paper.png"):
        shutil.copy(f"{ROOT}/_work/cl1/assets/{n}", f"{OUT}/{n}")
    crop("brain.png")
    crop("telegram.png")


if __name__ == "__main__":
    main()
