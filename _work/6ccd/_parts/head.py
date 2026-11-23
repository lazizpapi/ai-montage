"""6 (sourses/caludec/6.mp4, 29.96 s, 3840x2160 29.97 fps): the Claude Code course, clip 6: the environment is handy but often not
needed; for now pick "This computer"; then choose one folder, where every code you write is kept. The clusag look on the clusag
kit (../clusag_kit/kit.py) + 1ccd's helpers, and clip 5's pieces (c5_render.py, a read-only snapshot of _work/5ccd/render.py:
the layered folder, the dark Local picker, warm two-part shadows, springs, the slow drift), because clip 6 opens on clip 5's
held last page and finishes its sentence. One jump cut, 12.78 (between "hozircha" and "beginner").

  B0  0.00-12.78   clip 5's last page (folder + Local tag, Saqlandi, your cursor): Qulay; the folder aside, "Koʻp holatda":
                   six apps with an empty Local slot, all ✓, "Unchalik kerak emas"; "Foydasi": Notoʻgʻri stops short (Kam),
                   Toʻgʻri fills ✓
  F1  12.78-17.70  left: Beginner; the Local picker opens, your cursor clicks "This computer"; = Oʻz kompyuterimiz; ✓ Qulay
  B1  17.70-end    steps 1 This computer ✓ -> 2 Papka; a folder drops from step 2 into its slot; a computer, Claude writes code;
                   the code becomes Ilova / Agent / Istalgan files; all three fly into the one folder, it closes ✓; held

usage: render.py sheet NAME t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4 [f0 f1]
"""
import math
import os
import subprocess
import sys

SP = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(SP), "clusag_kit"))
sys.path.insert(0, SP)
import kit                      # noqa: E402
from kit import *               # noqa: E402,F401,F403

SP = os.path.dirname(os.path.abspath(__file__))     # `import *` brought the kit's own SP
kit.use(SP)
kit.TF["mono"] = skia.Typeface.MakeFromFile("C:/Windows/Fonts/consola.ttf")   # terminals only
import c5_render as c5          # noqa: E402   clip 5's pieces (a snapshot; never edit _work/5ccd)
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sourses/caludec/6.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 898
END = NFRAMES / FPS
spring, seg, shadow2, layer, reveal, SH = c5.spring, c5.seg, c5.shadow2, c5.layer, c5.reveal, c5.SH

# ---------------------------------------------------------------- timeline (seconds; words from transcript.txt, MMS_FA)
TIN, TOUT = 0.78, 0.55
CUT = 383 / FPS                 # 12.779: the jump cut ("hozircha | beginner")
B0 = (0.0, CUT)                 # opens on clip 5's last page (no window-in); the window-out ends on the cut
B1 = (17.70, 999.0)             # window-in after "qulay" (17.49-17.69); held to the end
T5 = (c5.NFRAMES - 1) / c5.FPS  # clip 5's last frame

CUR_OUT = (0.32, 0.95)          # "Shuning uchun" 0.32   your cursor glides off the folder
ENV_RING = 0.90                 # "environment" 0.90     the Local tag rings
QULAY = 2.18                    # "qulayligi" 2.22       a green "Qulay" pill
LEKIN = (3.16, 3.96)            # "Lekin" 3.16           the folder glides left, Qulay / Saqlandi / ✓ go
GRID_LABEL = 4.00               # "koʻp holatda" 4.04    "Koʻp holatda"
GRID_IN = 4.06                  # six apps, a wave
GRID_STEP = 0.07
SLOT_T = 4.96                   # "environment" 5.00     an empty dashed Local slot on each
NOT_T = 5.86                    # "kerak emas" 5.83      all six ✓ anyway, the folder dims, "Unchalik kerak emas"
GRID_OUT = 6.34                 # "Buni" 6.34
BAR1 = 6.88                     # "toʻgʻri ishlatmaganda" 6.91   row 1: Notoʻgʻri
HEAD = 7.58                     # "foydasi" 7.61         "Foydasi"
BAR1_FILL = (8.02, 8.50)        # "judayam kamroq" 8.05-8.87   creeps and stops short
KAM = 8.39                      # "kamroq" 8.39
BAR2 = 9.28                     # "toʻgʻri ishlata" 9.31  row 2: Toʻgʻri
BAR2_FILL = (10.42, 11.02)      # "foydasi tegadi" 10.45-11.17
BAR2_OK = 11.04                 # ✓, the Local tag rings, "Foydasi tegadi"

F1_IN = 12.80                   # "beginner" 12.86
F1_LEVEL = 13.63                # "level'da"
F1_PICK = 14.17                 # "This computer" 14.21  the Local picker
F1_MENU = 14.36                 # its menu opens
F1_CLICK = 14.91                # "bosib" 14.91          your cursor clicks "This computer"
F1_EQ = 15.29                   # "yaʼni" 15.29          =
F1_OWN = 15.49                  # "oʻzimizning kompyuterimizda" 15.49-16.59
F1_OK = 17.44                   # "qulay" 17.49

ST1 = 18.06                     # "Undan" 18.09          step 1 This computer ✓
ST2 = 18.29                     # "keyingisi" 18.29      step 2 lights
SLOT = 18.94                    # "bitta" 18.98          a dashed folder slot
ST2_FILL = 19.36                # "papka" 19.36          step 2: Papka
CUR1 = (19.02, 19.64)           # your cursor to step 2
CLICK1 = 19.68                  # "tanlashimiz" 19.68
DROP = (19.72, 20.30)           # the folder drops from step 2 into the slot
GLIDE_R = (20.76, 21.50)        # "Yaʼni" 20.76          the folder glides right
COMP = 21.24                    # "kompyuterimizda" 21.28  a computer lands left
WRITE = (21.66, 22.86)          # "kodlar yozilyapti" 21.92-22.76
CARD_T = [23.40, 24.82, 25.98]  # "ilovaning" 23.42, "agentning" 24.84, "nimaning" 26.00
FILE_FLY = 0.56
UP = 27.80                      # "kodlar" 27.82         the three files lift
INTO = [27.96, 28.10, 28.24]    # into the folder ("bitta papkada" 28.52-29.10)
INTO_DUR = 0.62
F_OPEN = 27.84
CLOSE = 29.16                   # "saqlanishi" 29.16     the flap closes
FINAL = 29.30                   # ✓ on the folder and on step 2, "Bitta papkada"

MOVES = [(B0[1] - TOUT, B0[1], 8), (B1[0], B1[0] + TIN, 8), (CUR_OUT[0], CUR_OUT[1], 4), (LEKIN[0], LEKIN[1], 6),
         (GRID_OUT, GRID_OUT + 0.5, 4), (F1_MENU - 0.05, F1_CLICK + 0.05, 4), (CUR1[0], CUR1[1] + 0.1, 4), (DROP[0], DROP[1], 6),
         (GLIDE_R[0], GLIDE_R[1], 6), (COMP, COMP + 0.4, 4), (UP, INTO[-1] + INTO_DUR, 6), (CLOSE, CLOSE + 0.42, 4)] + \
        [(tc + 0.08, tc + 0.08 + FILE_FLY, 4) for tc in CARD_T]
ACTIVE_FROM = 0.0

G = -4.5                        # this clip's voice peaks at -5.5 dB (clip 1: -1.3): every sound 4.5 dB under 1ccd's levels
SFX = [(t_, k_, db + G, pan) for t_, k_, db, pan in [  # (time, kind, peak dB, pan)
    # B0
    (ENV_RING, "tick", -34, 0.2), (QULAY + 0.04, "pop", -31, 0.0), (QULAY + 0.2, "ding", -31, 0.0),
    (LEKIN[0] + 0.04, "swish", -32, -0.3), (GRID_IN + 0.04, "pop", -32, 0.2), (GRID_IN + 2 * GRID_STEP + 0.04, "pop", -32, 0.6),
    (SLOT_T, "tick", -34, 0.4), (NOT_T + 0.1, "ding", -31, 0.4),
    (GRID_OUT, "swish", -33, 0.3), (BAR1, "pop", -31, 0.3), (KAM, "tick", -34, 0.0),
    (BAR2, "pop", -31, 0.3), (BAR2_OK, "ding", -30, 0.4), (B0[1] - TOUT, "swish", -31, 0.0),
    # F1
    (F1_IN + 0.04, "pop", -31, -0.5), (F1_PICK + 0.04, "pop", -32, -0.5),
    (F1_CLICK, "click", -27, -0.5), (F1_OWN + 0.04, "pop", -32, -0.5), (F1_OK + 0.04, "ding", -30, -0.5),
    # B1
    (B1[0] + 0.05, "swish", -30, 0.0), (ST1 + 0.04, "pop", -32, -0.2), (SLOT, "tick", -34, 0.0),
    (CLICK1, "click", -27, 0.2), (DROP[1] - 0.06, "thump", -28, 0.0),
    (COMP + 0.04, "pop", -31, -0.5),] +
    [(tc + 0.04, "pop", -31, 0.0) for tc in CARD_T] +
    [(UP + 0.1, "swish", -32, 0.4)] + [(INTO[-1] + INTO_DUR - 0.04, "tick", -34, 0.5)] +
    [(CLOSE + 0.3, "thump", -28, 0.5), (FINAL + 0.05, "ding", -29, 0.5)]]
