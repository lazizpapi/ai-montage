"""argon2 assets -> assets/, fonts -> fonts/
- claude.png (the fixed copy from _work/1.2), chatgpt.png (the knot, cropped): same as argon1
- chat.png, flask.png, code.png, padlock.png: the user's icons from emojis/, cropped to their alpha box
- yt/: rea5's YouTube card kit (like, like_filled, dislike, bell, chevron, avatar; 4x u PNGs, see rea5/assets/meta.json)
- fonts: Google Sans Flex 400/500/700 (argon1), Roboto (rea5, for the YouTube card)
usage: python prep.py"""
import os
import shutil

from PIL import Image

ROOT = "/Users/smartbook/Documents/ai-montage"
SP = os.path.dirname(os.path.abspath(__file__))
A = f"{SP}/assets"


def crop_alpha(im):
    return im.crop(im.split()[3].getbbox())


os.makedirs(f"{A}/yt", exist_ok=True)
os.makedirs(f"{SP}/fonts", exist_ok=True)
Image.open(f"{ROOT}/_work/1.2/assets/claude.png").convert("RGBA").save(f"{A}/claude.png")
crop_alpha(Image.open(f"{ROOT}/logos/chatgpt-logo-removebg-preview.png").convert("RGBA")).save(f"{A}/chatgpt.png")
for src, dst in (("chat-bubble", "chat"), ("flask", "flask"), ("code", "code"), ("padlock", "padlock")):
    crop_alpha(Image.open(f"{ROOT}/emojis/{src}.png").convert("RGBA")).save(f"{A}/{dst}.png")
for n in ("like", "like_filled", "dislike", "bell", "chevron", "avatar"):
    shutil.copy(f"{ROOT}/_work/rea5/assets/{n}.png", f"{A}/yt/{n}.png")
for w in (400, 500, 700):
    shutil.copy(f"{ROOT}/_work/argon1/fonts/GoogleSansFlex-{w}.ttf", f"{SP}/fonts/")
for w in ("Regular", "Medium", "Bold"):
    shutil.copy(f"{ROOT}/_work/rea5/fonts/Roboto-{w}.ttf", f"{SP}/fonts/")
print("ok:", sorted(os.listdir(A)), sorted(os.listdir(f"{SP}/fonts")))
