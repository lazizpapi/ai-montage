"""4 (sourses/caludec/4.mp4, 32.73 s, 3840x2160 29.97 fps): the Claude Code course, clip 4: the Cloud environment by example.
The clusag look on the clusag kit (../clusag_kit/kit.py); clip 1's helpers (../1ccd/render.py) copied in. No jump cut.

  B1  0.00-6.20    window-in from frame 0: the Cloud; the project folder plugs into it, its files fly in, Claude writes code there, ✓
  F1  6.20-8.70    right: Cloud -> "Qulay" (thumbs-up)
  B2  8.70-end     Men: the Windows PC, "Koʻchada" with the Mac (the user's Apple logo); an "Ish" card flies up into the Cloud;
                   a dive into the cloud: the Anthropic mark, the server rack, "Kodlar" fill (8 ta fayl), "Hammasi shu yerda";
                   push: you walk out, the PC goes dark, the Cloud keeps writing ("N qator", "Davom etyapti");
                   push: Cloud — GitHub (the user's logo) linked, GitHub into "Keyingi darslar"; Hozircha, ✓ Yetarli; held to the end
                   (the user: "it doesn't open my face again")

usage: render.py preview t1 t2 ...  |  render.py sheet NAME t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4 [f0 f1]
"""
import math
import os
import subprocess
import sys

SP = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(SP), "clusag_kit"))
import kit                      # noqa: E402
from kit import *               # noqa: E402,F401,F403

SP = os.path.dirname(os.path.abspath(__file__))     # `import *` brought the kit's own SP
kit.use(SP)
kit.TF["mono"] = skia.Typeface.MakeFromFile("C:/Windows/Fonts/consola.ttf")   # terminals only
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sourses/caludec/4.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 981
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
TIN, TOUT = 0.78, 0.55
B1 = (0.00, 6.20)               # window-in from frame 0; the window-out ends after the 5.65-6.00 pause ("Va bu" 6.04)
B2 = (8.70, 999.0)              # window-in in the 8.30-8.70 pause; held to the end (the user: no face at the end)

# "Bu esa, misol uchun, Cloud'da boʻlsa, qachonki mana shu proyektni ulab qoʻysangiz, u mana shu Cloud'da bemalol ishlashi mumkin."
P1_CLOUD = 0.40                 # "misol uchun"    the cloud drops in (in by "Cloud'da" 0.88)
P1_PICK = 0.84                  # "Cloud'da"       the picker, big, set to Cloud; the word "Cloud" rises on the cloud
P1_TAGFLY = (1.62, 2.22)        # "qachonki"       the picker flies onto the cloud: its tag
P1_PROJ = 2.40                  # "proyektni"      the project folder drops in
P1_LINE = (2.92, 3.40)          # "ulab qoʻysangiz"  the cable runs out of the folder and plugs into the cloud
P1_PLUG = 3.40
P1_SHEETS = [4.12, 4.24, 4.36]  # "u mana shu Cloud'da"  three code sheets rise out of the folder, along the cable, into the cloud
P1_PANEL = 4.62                 # Claude Code's panel opens in the cloud
P1_WRITE = (4.80, 6.40)         # "bemalol ishlashi"  Claude writes code there
P1_OK = 5.40                    # "mumkin"         ✓
# "Va bu shunisi bilan qulay. Misol uchun, siz, misol uchun,"
F1_IN = 6.30                    # "Va bu shunisi"  the Cloud picker on a card
F1_QULAY = 7.42                 # "qulay"
# "menda ham Windows bor, va koʻchada Mac'im bilan yuraman."
P2_WIN = 9.50                   # "Windows" 9.72   the PC drops in
P2_KOCHA = 10.72                # "koʻchada"       the street: ground, trees, the pin
P2_MAC = 11.18                  # "Mac'im"         the MacBook drops in
P2_WALK = (11.77, 12.40)        # "yuraman"        it is carried along the street
# "Va asosan agar oʻsha Windows'da, Mac'imda qanaqadir bitta ish qilishim kerak boʻladigan boʻlsa, uni Cloud'da ishlataman,"
P2_CAM = (14.40, 15.20)         # "qanaqadir"      the camera pulls back and down, room for the Ish sheet
P2_RING_WIN = 13.58             # "Windows'da"
P2_RING_MAC = 14.10             # "Mac'imda"
P2_TASK = 14.75                 # "qanaqadir bitta ish"  the Ish sheet drops in
P2_TYPE = (15.15, 16.60)        # "qilishim kerak boʻladigan boʻlsa"  its prompt types
TASK_TEXT = "ilovaga login qoʻsh"
P2_CLOUD = 17.00                # "Cloud'da"       the cloud drops in at the top
P2_TFLY = (17.10, 17.75)        # the Ish sheet flies up into it
P2_LINES = (17.12, 17.50)       # cables from both computers
P2_RUN = 17.55                  # "ishlataman"     the cables carry, a spinner
DIVE = (17.95, 18.55)           # the camera dives into the cloud
# "yaʼni Anthropic'ning oʻzini serverida ishlaydi, hamma kodlar oʻshatta yashaydi."
P3_ANTH = 18.36                 # "Anthropic'ning" the mark, big
P3_SERVER = 19.12               # "serverida"      the rack drops in; the mark flies onto its plate
P3_WORKS = 19.62                # "ishlaydi"       LEDs light in a wave
P3_FILES = [20.28, 20.42, 20.56, 20.70]   # "hamma kodlar" four code sheets fall into the rack's top
P3_LIVE = 21.12                 # "yashaydi"       ✓ Hammasi shu yerda
# "Men oʻzim koʻchaga chiqib, oʻshatdagi kodni yozdirib ketaveraman."
PUSH4 = 21.62                   # the pause 21.60-21.85
P4_LID = (22.38, 22.85)         # "koʻchaga"       the laptop shuts
P4_CARRY = (22.90, 23.55)       # "chiqib"         carried out onto the street
P4_WRITE = (21.90, 25.40)       # "oʻshatdagi kodni yozdirib"  the cloud keeps writing
P4_GO = 24.35                   # "ketaveraman"    "Davom etyapti"
# "Bu xuddi shunaqa narsa. Bu koʻproq GitHub bilan bogʻliq, u haqida keyingi darslarimizda tanishib chiqamiz."
PUSH5 = 25.05                   # the pause 24.85-25.25
P5_CLOUD = 25.42                # "Bu xuddi"
P5_GLIDE = (26.80, 27.45)       # "Bu koʻproq"     the cloud glides aside
P5_GH = 27.22                   # "GitHub"         the user's GitHub mark drops in
P5_LINK = 27.78                 # "bogʻliq"        a cable with a chain-link joint
P5_NEXT = 28.56                 # "keyingi darslarimizda"  the card rises
P5_FLY = (29.45, 30.10)         # "tanishib chiqamiz"  GitHub into the card
# "GitHub boʻyicha esa hozircha mana shu narsa yetadi."
P5_GHRING = 30.52               # "GitHub boʻyicha"
P5_NOW = 31.45                  # "hozircha"
P5_THIS = 31.95                 # "mana shu narsa" the cloud lights
P5_OK = 32.40                   # "yetadi"         ✓ Yetarli

PUSHES = [PUSH4, PUSH5]
MOVES = ([(B1[0], B1[0] + TIN, 8), (B1[1] - TOUT, B1[1], 8), (B2[0], B2[0] + TIN, 8), (DIVE[0], DIVE[1], 8)] +
         [(p, p + 0.6, 8) for p in PUSHES] +
         [(P1_TAGFLY[0], P1_TAGFLY[1], 10), (P1_SHEETS[0], P1_SHEETS[-1] + 0.85, 8), (P2_WALK[0], P2_WALK[1], 6),
          (P2_CAM[0], P2_CAM[1], 6), (P2_TFLY[0], P2_TFLY[1], 8), (P3_SERVER, P3_SERVER + 0.6, 8),
          (P3_FILES[0], P3_FILES[-1] + 0.55, 8), (P4_LID[0], P4_LID[1], 6), (P4_CARRY[0], P4_CARRY[1], 8), (P5_FLY[0], P5_FLY[1], 10), (P5_GLIDE[0], P5_GLIDE[1], 6)])
ACTIVE_FROM = 0.0

SFX = [  # (time, kind, peak dB, pan)   ~1 per second, only on arrivals
    # B1: the Cloud
    (B1[0] + 0.05, "swish", -31, 0.0), (P1_CLOUD + 0.32, "thump", -29, 0.4), 
    (P1_TAGFLY[0] + 0.05, "swish", -33, 0.1), (P1_TAGFLY[1] - 0.02, "click", -28, 0.5),
    (P1_PROJ + 0.22, "thump", -29, -0.5), (P1_PLUG - 0.02, "clunk", -27, -0.1), 
    (P1_PANEL + 0.1, "pop", -31, 0.3), (P1_OK, "ding", -30, 0.4),
    (B1[1] - TOUT, "swish", -31, 0.0),
    # F1
    (F1_IN + 0.04, "pop", -31, 0.5), (F1_QULAY + 0.1, "ding", -31, 0.5),
    # B2: Windows, Koʻchada, the Mac carried
    (B2[0] + 0.05, "swish", -30, 0.0), (P2_WIN + 0.22, "thump", -29, -0.5), 
    (P2_MAC + 0.22, "thump", -30, 0.5), (P2_WALK[1] - 0.05, "pop", -33, 0.6),
    (P2_RING_WIN, "tick", -34, -0.5), (P2_RING_MAC, "tick", -34, 0.5),
    (P2_TASK + 0.2, "pop", -31, 0.0), 
    (P2_CLOUD + 0.25, "thump", -29, 0.0), (P2_RUN, "click", -30, 0.0),
    # the dive, the server
    (DIVE[0], "swish", -30, 0.0), (P3_ANTH + 0.1, "pop", -30, 0.0), (P3_SERVER + 0.3, "thump", -28, 0.0),
]  + [
    (f + 0.45, "tick", -35, -0.3 + 0.2 * i) for i, f in enumerate(P3_FILES) if i in (0, 3)] + [
    (P3_LIVE, "ding", -30, 0.2),
    # the laptop shuts and goes out; the cloud keeps writing
    (PUSH4, "swish", -31, 0.0), (P4_LID[1] - 0.04, "clunk", -29, -0.5), 
    (P4_GO, "pop", -31, 0.4),
    # Cloud — GitHub, the next lessons, ✓
    (PUSH5, "swish", -31, 0.0), (P5_CLOUD + 0.25, "thump", -30, -0.4), (P5_GH + 0.22, "thump", -30, 0.5),
    (P5_LINK + 0.32, "click", -29, 0.0), (P5_FLY[1] - 0.05, "pop", -31, 0.2),
    (P5_NOW + 0.05, "pop", -32, -0.4), (P5_OK, "ding", -29, -0.4)]
