"""reel3 montage (sources/REELS/3.mp4, 46.27 s, 1080x1920 29.97 fps): "which Claude model to use when".

"Claudeda qachon qaysi modelni ishlatishni bilmayotgan boʻlsangiz, mana bu video siz uchun. Videoni yoʻqotib
 qoʻymaslik uchun buni saqlab qoʻying. Sonnet modeli har kuni ishlatadigan kundalik modelimiz, … juda ham tez va
 umumiy mavzularda yaxshi javob bera oladi. Oddiy savollarmi yoki … bagni tekshirish kerakmi, bu model juda ham zoʻr
 eplaydi. Lekin qachonki Claude bilan ishimiz sal jiddiyroq boʻlsa, Opus modelini ishlatishni tavsiya qilaman. …
 bag, errorlarni topishda yoki … qiyin masala yoki dizaynlarni yaratishda ishlataman. Keyingisi esa bu Fable, …
 eng kuchli va eng qimmat boʻlgan sunʼiy intellekt modeli. … katta-katta proyektlarni arxitekturasini … Men oʻzim
 esa har doim plan tuzayotganda Fabledan foydalanaman. Claude uchun shunaqa qiziq videolar uchun menga obuna boʻlib
 qoʻying."

Third reel in the REELS style (files/REELS_reference_learnings.md, kit from _work/reel1). Accent = Claude orange
(the product's colour). One model card (Claude logo, serif name + version, role, Tezlik / Kuch / Narx meters) runs
through the three chapters; the hook rebuilds the claude.ai model picker; the save beat and the CTA use the wizard
critter (emojis/claude-mascot3.png) and its wand; the CTA is an Instagram follow chip (@xondamir.ai).

usage: render.py preview t1 t2 ...  |  render.py still t  |  render.py full OUT.mp4
"""
import json
import math
import os
import re
import subprocess
import sys

import numpy as np
import skia
from PIL import Image, ImageDraw

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/smartbook/Documents/ai-montage"
SRC = f"{ROOT}/sources/REELS/3.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
W, H = 1080, 1920
FPS_STR, FPS = "30000/1001", 30000 / 1001
NFRAMES = 1387
END = NFRAMES / FPS


def cut(t_word):
    """layout cuts land 2 frames before the clause's first word"""
    return round((t_word - 2 / FPS) * FPS) / FPS


# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
C_SAVE = cut(4.32)       # "Videoni"              hard cut to his full video, dressed as a Reel
C_CH1 = cut(6.52)        # "Sonnet modeli"        white chapter 1
C_TK1 = cut(7.54)        # "ishlatadigan"         takeover: the Sonnet card glides up, the week row opens
C_SP1 = cut(9.20)        # "bu model juda ham tez" split: chat streams fast, topic chips
C_TK2 = cut(12.60)       # "Oddiy savollarmi"     takeover: simple chat -> push -> buggy code
C_CU1 = cut(16.36)       # "bu model juda ham zoʻr eplaydi"  his full shot
C_SP2 = cut(18.07)       # "Lekin qachonki"       split: difficulty gauge
C_CH2 = cut(20.67)       # "Opus modelini"        white chapter 2 (+ Tavsiya stamp)
C_TK3 = cut(22.47)       # "Bu modelni"           takeover: Opus card -> errors -> thinking -> design
C_CH3 = cut(28.65)       # "Keyingisi esa bu Fable"  white chapter 3
C_TK4 = cut(30.07)       # "bugungi kundagi"      takeover: Fable card -> leaderboard
C_SP3 = cut(33.77)       # "Qachonki siz"         split: big project -> architecture
C_SP4 = cut(39.83)       # "Men oʻzim"            split (push): Claude Code plan mode
C_CTA = cut(43.33)       # "Claude uchun"         his full shot: Instagram follow + wizard

SEGS = [(0.0, C_SAVE, "split", "hook"), (C_SAVE, C_CH1, "full", "save"), (C_CH1, C_TK1, "white", "ch1"), (C_TK1, C_SP1, "take", "tk1"),
        (C_SP1, C_TK2, "split", "sp1"), (C_TK2, C_CU1, "take", "tk2"), (C_CU1, C_SP2, "full", "cu1"),
        (C_SP2, C_CH2, "split", "sp2"), (C_CH2, C_TK3, "white", "ch2"), (C_TK3, C_CH3, "take", "tk3"),
        (C_CH3, C_TK4, "white", "ch3"), (C_TK4, C_SP3, "take", "tk4"), (C_SP3, C_SP4, "split", "sp3"),
        (C_SP4, C_CTA, "split", "sp4"), (C_CTA, END + 1, "full", "cta")]

# hook: Claudeda 0.06 · qachon 0.58 · qaysi 1.02 · modelni 1.32 · ishlatishni 1.66 · bilmayotgan 2.10 ·
#   boʻlsangiz 2.58 · mana 3.04 · bu 3.24 · video 3.40 · siz 3.70 · uchun 3.90
TITLE_WORDS = [0.03, 0.10, 0.17]
BOX_GROW = (0.12, 0.29)
BOX_TEXT = (0.27, 0.45)
PICK_IN = 0.08                           # the claude.ai composer fades in under the title (reference split hook)
MENU_OPEN = (0.30, 0.50)                 # the model menu opens above it
HOPS = [(0.54, 2), (0.98, 0), (1.28, 1), (1.62, 2), (2.06, 0)]   # can't decide: Sonnet, Fable, Opus, Sonnet, Fable
CUR_SHOW = 0.44
QMARK = 2.10                             # "bilmayotgan": a "?" pops by the cursor
MENU_CLOSE = (3.02, 3.20)                # "mana"
ASK_TYPE = (3.06, 3.86)                  # "mana bu video siz uchun": the composer types the viewer's question
SEND = 3.98
REELS_IN = (C_SAVE, C_SAVE + 0.26)       # hard cut to his own video, which becomes a Reel
# save: Videoni 4.32 · yoʻqotib 4.60 · qoʻymaslik 4.90 · uchun 5.32 · buni 5.56 · saqlab 5.78 · qoʻying 6.14
WIZ_IN = (4.58, 4.94)                    # the wizard rises from below the frame beside the action column
WAND = 5.48                              # wind-up
SPARK = (5.58, 5.78)                     # a pixel spark flies from the wand to 🔖
SAVE_CLICK = 5.78                        # "saqlab": the bookmark fills
TOAST = 6.12                             # "qoʻying"
# chapter 1: Sonnet 6.52 · modeli 6.86 · har 7.18 · kuni 7.38
# take 1: ishlatadigan 7.54 · kundalik 8.16 · modelimiz 8.62
WEEK = (7.60, 7.86)                      # the card grows a week row
DAYS = [7.86 + 0.06 * i for i in range(7)]
WEEK_OK = 8.30                           # "kundalik": "7/7 kun"
# split 1: tez 10.02 · umumiy 10.54 · mavzularda 10.86 · yaxshi 11.42 · javob 11.72
ANSWER = (10.00, 10.34)                  # "tez": the answer streams in at once
TOPICS = [10.84 + 0.07 * i for i in range(6)]
TOPIC_OK = [11.40 + 0.06 * i for i in range(6)]
# take 2: Oddiy 12.60 · savollarmi 12.88 · yoki 13.52 · ilovadagi 14.52 · bagni 15.14 · tekshirish 15.50 · kerakmi 15.90
Q1_TYPE = (12.62, 13.08)
A1 = 13.14
PUSH_CODE = (13.48, 13.80)
BUG = 15.12
SCAN = (15.48, 15.88)
FIXED = 15.92
# full: bu 16.36 · model 16.52 · juda 16.86 · ham 17.07 · zoʻr 17.25 · eplaydi 17.52
# split 2: Lekin 18.07 · Claude 18.77 · ishimiz 19.19 · sal 19.53 · jiddiyroq 19.79 · boʻlsa 20.15
TASK_TYPE = (19.17, 19.64)
NEEDLE = 19.77
SONNET_OFF = 20.13
OPUS_Q = 20.32
# chapter 2: Opus 20.67 · tavsiya 21.81 · qilaman 22.11
STAMP = 21.80
# take 3: Bu 22.47 · bag 23.49 · errorlarni 23.87 · topishda 24.37 · qanaqadir 25.13 · qiyin 25.89 · masala 26.23 ·
#   yoki 26.73 · dizaynlarni 26.99 · yaratishda 27.59 · ishlataman 28.15
PUSH_ERR = (22.92, 23.24)
ERR_ROWS = [23.85, 23.97, 24.09]
ERR_FOUND = [24.35, 24.45, 24.55]
ERR_PILL = 24.70
PUSH_THINK = (25.06, 25.38)
STEPS = [25.90, 26.06, 26.22]
THINK_DONE = 26.36
PUSH_DES = (26.64, 26.96)
FILL = [26.98, 27.10, 27.22, 27.34, 27.46, 27.58, 27.66, 27.74]
DES_OK = 28.13
# chapter 3: Keyingisi 28.65 · Fable 29.53
# take 4: bugungi 30.07 · eng 30.97 · kuchli 31.21 · qimmat 32.17 · sunʼiy 32.77 · modeli 33.33
PUSH_LB = (30.30, 30.62)
BARS_GROW = [31.16, 31.24, 31.32]
NO1 = 31.70
PRICE = [32.13, 32.21, 32.29]
FABLE_RING = 33.30
# split 3: katta-katta 34.39 · proyektlarni 34.89 · arxitekturasini 35.57 · tuzmoqchi 36.45 · modeldan 37.91 ·
#   maslahat 38.97
FILES = (34.37, 35.40)
ARCH = (35.52, 35.92)
BOXES = [35.62, 35.72, 35.82, 35.92, 36.02]
LINKS = (36.43, 36.95)
FABLE_TAG = 37.89
TAVSIYA = 38.95
# split 4: Men 39.83 · oʻzim 40.07 · har 40.89 · plan 41.33 · tuzayotganda 41.55 · Fabledan 42.21
PUSH_PLAN = (C_SP4, C_SP4 + 0.32)
PROMPT_TYPE = (40.02, 40.70)
PLAN_MODE = 41.31
PLAN_ITEMS = [41.55, 41.76, 41.97]
MODEL_RING = 42.19
# CTA: Claude 43.33 · qiziq 44.19 · videolar 44.45 · menga 45.13 · obuna 45.43 · boʻlib 45.69 · qoʻying 45.93
IG_IN = (43.34, 43.66)
WIZ2_IN = (44.36, 44.62)                 # the wizard pops in on the wall right of his head
MENGA = 45.11
ZAP = (45.22, 45.41)
FOLLOW = 45.41                           # "obuna": the button flips to "Obunadasiz"

# sounds: (time, kind, peak dB, pan); the voice peaks at about -1.5 dB. Dense like the reference (reels only).
SFX = [  # 43 in 46 s (reel1: 36 in 45 s)
    (0.02, "whoosh", -27, 0.0), *[(h, "tick", -31, 0.0) for h, _ in HOPS[::2]], (QMARK, "pop", -28, 0.2),
    (C_SAVE, "whoosh", -27, 0.0), (WIZ_IN[1] - 0.06, "pop", -27, 0.45), (SPARK[0], "sweep", -30, 0.5),
    (SAVE_CLICK, "click", -25, 0.6),
    (C_CH1, "whoosh", -26, 0.0), (C_TK1, "whoosh", -27, 0.0), (DAYS[0], "ticks", -31, 0.0),
    (C_SP1, "whoosh", -27, 0.0), (ANSWER[0], "typing", -31, 0.0), (TOPIC_OK[0], "ticks", -31, 0.0),
    (C_TK2, "whoosh", -27, 0.0), (Q1_TYPE[0], "typing", -31, 0.0), (PUSH_CODE[0], "whoosh", -28, 0.0),
    (BUG, "error", -29, 0.0), (FIXED, "ding", -28, 0.0),
    (17.25, "pop", -27, 0.0),
    (C_SP2, "whoosh", -27, 0.0), (NEEDLE + 0.14, "thump", -26, 0.0),
    (C_CH2, "whoosh", -26, 0.0), (STAMP, "clunk", -25, 0.3),
    (C_TK3, "whoosh", -27, 0.0), (PUSH_ERR[0], "whoosh", -28, 0.0), (ERR_ROWS[0], "error", -30, 0.0),
    (ERR_PILL, "ding", -28, 0.0), (PUSH_THINK[0], "whoosh", -28, 0.0), (PUSH_DES[0], "whoosh", -28, 0.0),
    (DES_OK, "ding", -28, 0.0),
    (C_CH3, "whoosh", -26, 0.0), (C_TK4, "whoosh", -27, 0.0), (PUSH_LB[0], "whoosh", -28, 0.0),
    (PRICE[2], "kaching", -27, 0.3),
    (C_SP3, "whoosh", -27, 0.0), (BOXES[0], "pop", -29, 0.0), (FABLE_TAG, "clunk", -26, -0.2),
    (PUSH_PLAN[0], "whoosh", -28, 0.0), (PROMPT_TYPE[0], "typing", -31, 0.0), (MODEL_RING, "pop", -28, 0.3),
    (C_CTA, "whoosh", -27, 0.0), (WIZ2_IN[1] - 0.06, "pop", -27, -0.4), (ZAP[0], "sweep", -30, -0.2),
    (FOLLOW, "click", -25, 0.0)]

# ---------------------------------------------------------------- look
WHITE = (255, 255, 255)
INK = (20, 20, 19)                # Claude's ink #141413
GREY = (115, 112, 104)            # warm grey for the Claude UIs
LIGHT_GREY = (234, 231, 224)
CREAM = (250, 249, 245)           # claude.ai paper #FAF9F5
CREAM_2 = (240, 237, 229)
HAIR = (224, 220, 211)
ACCENT = (217, 119, 87)           # Claude orange #D97757: the product's colour runs the reel
ACCENT_DK = (240, 150, 118)       # the same orange lifted for dark surfaces
BEAM = (255, 205, 178)
SEL = (248, 218, 200)             # text selection
GREEN = (52, 168, 83)
RED = (224, 62, 52)
RED_DK = (255, 110, 100)
IG_BLUE = (0, 149, 246)
TEAL = (86, 182, 170)             # Claude Code's plan-mode line
CLAUDE_OR = ACCENT
TERM_BG = (21, 20, 19)
TERM_ROW = (33, 31, 29)
TERM_TXT = (236, 233, 227)
TERM_DIM = (146, 141, 132)
CHAPTER_BG = (253, 253, 252)
YEL_TOP, YEL = (255, 253, 223), (252, 237, 81)
PIX_YEL = (250, 200, 64)          # the wand's sparkle yellow (sampled from the sprite)

SPLIT_BOX = (117.0, 240.0, 846.0)          # x, top, width (heights come from each card)
HOOK_BOX = (138.0, 480.0, 804.0)           # hook (split): the claude.ai picker under the title, y 480-946
CH_SHIFT = 270.0                           # the chapter block is centred
CH_BOX = (117.0, 525.0 + CH_SHIFT, 846.0)
TAKE_CY = 900.0                            # takeover cards are centred on this line; the caption goes under
TAKE_X, TAKE_W = 90.0, 900.0
WIN = (78.0, 1300.0, 924.0)                # the rounded window his footage sits in (runs off the bottom)
WIN_R = 60.0
CAP_SPLIT = 1045.0

S_SPLIT = 1.0                              # his footage 1:1 (standing rule)
RAW_EDGE = 500.0                           # source row on the window's top edge (just above the brows)
OX_SPLIT = 540 - 561 * S_SPLIT             # reel3 head centre median x 561 (head.json)
OY_SPLIT = WIN[1] - RAW_EDGE * S_SPLIT
CAP_FULL = 1000.0                          # captions on his full video sit below the neck

MATTE_ROWS = 720

# per sentence: (n_words, accent word indices[, glitch word indices]); "SPECIAL" words are drawn by their own scene
PHRASE_PLAN = [
    [(2, [1]), (2, [1]), (1, []), (2, [], [0]), (3, [2]), (2, [0])],
    [(1, []), (2, [], [0]), (2, []), (2, [0])],
    [(4, [0]), (1, []), (2, [0]), (2, []), (3, [2]), (2, [1]), (1, []), (2, [0]), (2, [])],
    [(2, [0]), (2, []), (2, [1]), (1, [0], [0]), (2, [0]), (2, []), ("SPECIAL", 4)],
    [(2, [], [0]), (2, [0]), (1, []), (2, [1]), (1, []), (2, [0]), (1, []), (2, [0])],
    [(2, []), (1, []), (2, [1], [0]), (1, []), (2, []), (2, [1]), (1, []), (2, [1]), (1, []), (1, [])],
    [(2, []), (2, [1]), (2, []), (2, [1]), (3, [2]), (1, []), (2, []), (1, [])],
    [(2, []), (1, [0]), (1, []), (1, [0]), (2, []), (2, []), (1, []), (1, []), (2, [0])],
    [(2, []), (1, []), (3, [2]), (1, []), (1, [0]), (1, [])],
    [(2, [0]), (2, [1]), (2, []), ("SPECIAL", 4)],
]

