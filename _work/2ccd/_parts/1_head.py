"""2 (sourses/caludec/2.mp4, 48.72 s, 3840x2160 29.97 fps): the Claude Code course, clip 2: where the code lives, Local vs Cloud.
The clusag look on the clusag kit (../clusag_kit/kit.py); clip 1's helpers and frame code (../1ccd/render.py) copied in.
Jump cuts 13.48 and 29.10 (his face comes back on both).

  B1  0.00-13.48   opens on clip 1's held page (frame 0 = clip 1's last frame); the row flies into a laptop: Kod / Agent / App
                   into its screen, "Kompyuteringiz"; the laptop glides into a house, Siz walks out ("Koʻchada"), another
                   computer with Claude on it
  F1  13.48-17.15  right: "Boshqa kompyuterda": App'ni oʻzgartirish, Funksiya qoʻshish, both struck
  B2  17.15-29.10  the house again: everything in laptop 1, laptop 2 empty "?", "Local"; 1 Local / 2 Cloud cards, "?";
                   the cards into a navigator, the Cloud card's cloud grows: Claude writes code in it
  F2  29.10-32.95  right: Cloud'da, Misol uchun, Siz + a Kod window typing
  B3  32.95-end    Siz + Kod / App / Agent fly into Anthropic's server inside the cloud ("Serverda 3"), the LEDs run,
                   "Cloud", "Sizga foydasi ?"; held

usage: render.py preview t1 t2 ...  |  render.py sheet NAME t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4 [f0 f1]
"""
import json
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
SRC = f"{ROOT}/sourses/caludec/2.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 1460
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
TIN, TOUT = 0.78, 0.55
B1 = (0.0, 13.48)               # opens on clip 1's held page (no window-in); the window-out ends on the 13.48 cut
B2 = (17.15, 29.10)             # the window-out ends on the 29.10 cut
B3 = (32.95, 999.0)             # held to the end

# B1a: clip 1's page -> the laptop
O_OUT = 0.12                    # clip 1's "Keyingi dars" card leaves
O_FLY = (0.22, 1.02)            # the "Claude ilovasi" row flies into the laptop's screen
O_LAP = 0.26                    # "Biz" (0.32)    the laptop lands
O_SCREEN = 0.72                 # its screen turns into Claude Code
O_ITEMS = [1.02, 3.30, 4.20]    # "kodlar", "agentlar", "app'lar"
O_ALL = 4.58                    # "hammasi"       the three fly into the screen
O_CHIP = 5.64                   # "kompyuterimizning"  "Kompyuteringiz"
O_RING = 6.46                   # "ichida"        an orange ring round the laptop
# B1b: the house; Siz goes out; another computer
H_GO = 7.22                     # "Va"            the laptop glides into a house (pause 7.50-7.75)
H_SIZ = 8.14                    # "men"
H_WALK = (8.60, 9.95)           # "koʻchaga chiqib ketsam"
H_STREET = 9.06                 # "koʻchaga"      "Koʻchada"
H_PC2 = 10.18                   # "boshqa kompyuterim"
H_CLAUDE = 11.84                # "Claude'im"
H_RING2 = 12.72                 # "kompyuterim" (the second time)
# F1
F1_IN = 13.52                   # "app'da oʻzgartirmoqchi"
F1_FUNK = 15.00                 # "funksiya qoʻshmoqchi"
F1_NO = 16.66                   # "oʻzgartirolmayman"   both struck
# B2a: the house again
L_KOD = 17.80                   # "hamma kodlar"
L_ALL = 18.25                   # "hamma narsa"
L_MINE = 19.10                  # "mening kompyuterimning"
L_EMPTY = 20.15                 # "ichida"        laptop 2: an empty slot, "?"
L_LOCAL = 20.70                 # "local'da"      "Local"
# B2b: 1 Local / 2 Cloud
PUSH3 = 21.62                   # the pause 21.60-21.90
E_TWO = 21.98                   # "ikkinchisi"
E_CLOUD = 23.72                 # "Cloud"
E_Q = 25.22                     # "nima"
E_GO = 25.70                    # "Bu"            the cards into the navigator, the cloud grows
E_CLAUDE = 26.33                # "Claude'ning"
E_WRITE = (26.95, 28.50)        # "oʻzini cloud'ida yozadi"
# F2
F2_IN = 29.20                   # "Cloud'da yozadigan"
F2_MISOL = 30.18                # "misol uchun"
F2_SIZ = 31.06                  # "siz"
F2_KOD = 31.80                  # "kod"
F2_TYPE = (31.95, 32.45)        # "yozasiz"
# B3: Anthropic's server in the cloud
S_ANTH = 33.76                  # "Anthropic'ning"
S_RACK = 34.72                  # "serverida"
S_PUT = 35.28                   # "joylangan"     Kod flies in
S_APP = 36.86                   # "app"
S_AGENT = 38.22                 # "agentlar"
S_ALL = [39.74, 39.88]          # "hammasi"       App, Agent fly in
S_ANTH2 = 40.18                 # "Anthropic'ning" (2nd)  the mark rings
S_LIVE = 43.66                  # "yashayotgan"   the LEDs run
S_CLOUD = 45.32                 # "Cloud"
S_FOYDA = 46.60                 # "foydasi"
S_Q = 47.04                     # "nima"
S_END = 47.98                   # "Cloud'da"      the cloud pulses
FLY = 0.6                       # a thing's flight to its unit
INSERT = 0.25                   # then down into the unit's slit

MOVES = [(B1[1] - TOUT, B1[1], 8), (B2[0], B2[0] + TIN, 8), (B2[1] - TOUT, B2[1], 8), (B3[0], B3[0] + TIN, 8),
         (O_FLY[0], O_FLY[1], 6), (O_LAP, O_LAP + 0.4, 4)] + [(ti - 0.06, ti + 0.3, 4) for ti in O_ITEMS] + [
         (O_ALL, O_ALL + 0.8, 8), (H_GO, H_GO + 1.0, 8), (H_WALK[0], H_WALK[1], 4), (H_PC2 - 0.06, H_PC2 + 0.3, 4),
         (L_LOCAL - 0.05, L_LOCAL + 0.3, 4), (PUSH3, PUSH3 + 0.9, 8), (E_CLOUD - 0.04, E_CLOUD + 0.5, 4), (E_GO, E_GO + 0.75, 8),
         (S_ANTH - 0.06, S_ANTH + 0.3, 4), (S_PUT, S_PUT + FLY + INSERT, 8), (S_APP - 0.06, S_APP + 0.3, 4),
         (S_AGENT - 0.06, S_AGENT + 0.3, 4), (S_ALL[0], S_ALL[1] + FLY + INSERT, 8)]
ACTIVE_FROM = 0.0

SFX_GAIN = -7.0                 # this clip's voice is 7 dB quieter than clip 1's: every sound 7 dB under clip 1's levels
SFX = [(tt, kind, db + SFX_GAIN, pan) for tt, kind, db, pan in [   # (time, kind, peak dB at clip 1's balance, pan)
    # B1a
    (O_OUT, "swish", -33, 0.5), (O_LAP + 0.05, "pop", -31, 0.0), (O_FLY[1] - 0.05, "tick", -34, 0.0),
    (O_ITEMS[0], "pop", -31, -0.3), (O_ITEMS[1], "pop", -31, 0.0), (O_ITEMS[2], "pop", -31, 0.3),
    (O_ALL + 0.62, "tick", -34, -0.2), (O_ALL + 0.78, "tick", -35, 0.2), (O_CHIP, "pop", -32, 0.0), (O_RING, "tick", -34, 0.0),
    # B1b
    (H_GO, "swish", -32, -0.3), (H_GO + 0.5, "thump", -31, -0.4), (H_SIZ, "pop", -32, -0.3), (H_STREET, "pop", -31, 0.1), (H_WALK[1] - 0.1, "tick", -35, 0.2),
    (H_PC2, "pop", -31, 0.6), (H_CLAUDE, "pop", -31, 0.6), (H_RING2, "tick", -34, 0.6), (B1[1] - TOUT, "swish", -31, 0.0),
    # F1
    (F1_IN + 0.04, "pop", -31, 0.5), (F1_FUNK, "pop", -32, 0.5), (F1_NO, "scratch", -30, 0.5), (F1_NO + 0.12, "tick", -34, 0.5),
    # B2a
    (B2[0] + 0.05, "swish", -30, 0.0), (L_KOD, "tick", -34, -0.5), (L_ALL, "tick", -35, -0.5), (L_MINE, "tick", -34, -0.5),
    (L_EMPTY, "pop", -32, 0.6), (L_LOCAL, "thump", -28, -0.4),
    # B2b
    (PUSH3, "swish", -31, 0.0), (E_TWO, "tick", -34, 0.4), (E_CLOUD, "pop", -31, 0.4), (E_CLOUD + 0.3, "click", -30, 0.4), (E_Q, "pop", -31, 0.5),
    (E_GO, "swish", -32, 0.0), (E_CLAUDE, "pop", -31, -0.4), (E_WRITE[0] + 0.1, "tick", -35, 0.2), (E_WRITE[1], "tick", -35, 0.3),
    (B2[1] - TOUT, "swish", -31, 0.0),
    # F2
    (F2_IN, "pop", -31, 0.5), (F2_MISOL, "tick", -34, 0.5), (F2_SIZ, "pop", -32, 0.5), (F2_KOD, "pop", -31, 0.5),
    # B3
    (B3[0] + 0.05, "swish", -30, 0.0), (S_ANTH, "thump", -29, 0.2), (S_RACK, "tick", -34, 0.2), (S_RACK + 0.24, "tick", -35, 0.2),
    (S_PUT + FLY + INSERT, "clunk", -28, 0.2), (S_APP, "pop", -31, -0.6), (S_AGENT, "pop", -31, -0.6),
    (S_ALL[0] + FLY + INSERT, "clunk", -29, 0.2), (S_ALL[1] + FLY + INSERT, "clunk", -29, 0.2), (S_ANTH2, "tick", -34, 0.2),
    (S_LIVE, "ding", -31, 0.2), (S_CLOUD, "thump", -28, 0.2), (S_FOYDA, "pop", -31, -0.5), (S_Q, "pop", -31, -0.5),
    (S_END, "tick", -34, 0.2)]]
