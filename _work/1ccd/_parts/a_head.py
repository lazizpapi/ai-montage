"""1 (sourses/caludec/1.mp4, 127.36 s, 3840x2160 29.97 fps): the Claude Code course, lesson 1 intro: what Claude Code is, three
ways to run it. The clusag look on the clusag kit (../clusag_kit/kit.py); 2.5cc's helpers and frame code copied in.
Jump cuts 3.84 (plain face), 7.61 (inside B1's window-in), 27.29, 52.89, 76.68 (mid-sentence), 81.78 (inside B4's window-in).

  F0  0.08-7.20    right: Claude -> Claude Code (the thought line), "Claude'ni tanitgan" + a star
  B1  7.20-27.29   Claude Code = a calculator; the course: 0 -> Toʻliq, Funksiyalari / Ishlash yoʻllari / Yangiliklari, ✓ one by one;
                   a player, the "Garantiya" stamp, the playhead to the end
  F1  27.29-30.30  right: "Oʻtgan darslar": Claude ✓
  B2  30.30-52.89  inside Claude: Skills / Plugins / Connectors + Projects / Inkognito / Avtomatizatsiya, the lens, 6 / 6;
                   "Claude" + a slot, "Code" drops in; the staircase of lessons (Bugun -> Keyingi darslar)
  F2  52.89-60.10  left: "Code deganda": Dasturlash, IT; "Kursimizda": "Kod yozish" struck
  B3  60.10-76.68  Claude writes the code, you prompt it (Toʻgʻri, Oʻrganamiz); the code builds an Agent and a Shaxsiy assistent;
                   the code greys under a "?"
  F3  76.68-81.45  right: "Kodni tushunish" struck, Oddiy, Darslarni kuzating -> Hammasini tushunasiz ✓
  B4  81.45-end    the chapter move: 3 ways; the Claude app (download, the Code button in the top corner, Claude Code opens);
                   Terminal / CLI (install, Claude onto the computer, the terminal, a task); IDE extension (VS Code / Antigravity);
                   ways 2-3 into "Keyingi dars", way 1 = "Bugun"; held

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
SRC = f"{ROOT}/sourses/caludec/1.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 3817
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
TIN, TOUT = 0.78, 0.55
B1 = (7.20, 27.29)              # the 7.61 cut falls inside the window-in; the window-out ends on the 27.29 cut
B2 = (30.30, 52.89)
B3 = (60.10, 76.68)             # 76.68: "tushunishimiz ham | kerakmas"
B4 = (81.45, 999.0)             # the 81.78 cut inside the window-in; held to the end

# "Claude deganda judayam koʻpchilikning xayoliga Claude Code keladi. Chunki Claude sunʼiy intellektini tanitgan funksiyam xuddi
#  mana shu Claude Code."
F0_IN = 0.06                    # "Claude deganda"
F0_THINK = 1.90                 # "xayoliga"       a dotted line draws down
F0_CODE = 3.02                  # "Claude Code"
F0_TAN = 5.40                   # "tanitgan"       "Claude'ni tanitgan" + a star
F0_RING = 6.98                  # "Claude Code"    the mark rings
# "Bu videoni koʻrganingizdan soʻng, siz Claude Code bilan xuddi kalkulyatordan foydalanganday foydalanasiz."
P1_VID = 7.70                   # "Bu videoni"     the "Bu video" bar
P1_VID_FILL = (7.84, 8.70)      # "koʻrganingizdan soʻng"
P1_VID_OK = 8.72
P1_CC = 9.24                    # "Claude Code"    the terminal lands, `claude` types
P1_CALC = 10.50                 # "kalkulyatordan" the calculator
CALC_KEYS = [(10.62, "2"), (10.84, "+"), (11.04, "2"), (11.30, "=")]
P1_EQ = 11.20                   # "foydalanganday" an orange "=" between them
P1_REPLY = 11.40                # the terminal answers
P1_OK = 11.96                   # "foydalanasiz"   ✓ both
# "Chunki Claude Code'ni mana shu videoda toʻliq noldan oʻrganib chiqamiz, uning har bitta funksiyasini, ishlash yoʻllarini va
#  oxirgi kunlarda chiqaradigan har bitta yangiliklarini ham birma-bir koʻrib chiqamiz."
PUSH2 = 12.80                   # the pause 12.65-12.95
P2_HEAD = 13.44                 # "Claude Code'ni"
P2_FULL = 14.98                 # "toʻliq"         the track + the "Toʻliq" flag
P2_ZERO = 15.40                 # "noldan"         0
P2_FILL = (15.76, 16.40)        # "oʻrganib chiqamiz"
P2_COL1 = 17.42                 # "funksiyasini"
P2_COL2 = 18.02                 # "ishlash yoʻllarini"
P2_NEWS_IN = 19.08              # "oxirgi kunlarda"  the third card (calendar)
P2_NEWS_TAGS = 19.76            # "chiqaradigan"   "Yangi" tags drop in
P2_NEWS = 20.74                 # "yangiliklarini" its title
P2_TICKS = (21.82, 0.075)       # "birma-bir koʻrib chiqamiz"  ✓ row by row (start, step)
# "Bu video qiziq boʻlishiga men sizga garantiya beraman, shuning uchun videoni oxirigacha koʻring."
PUSH3 = 23.05
P3_PLAY = 23.64                 # "qiziq"          it plays
P3_STAMP = 24.68                # "garantiya"
P3_END = (26.00, 26.50)         # "videoni oxirigacha"  the playhead to the end
P3_OK = 26.55
# "Biz oʻtgan darslarimizda ham Claude'ni oʻzi toʻliq oʻrganib chiqdik."
F1_IN = 27.40                   # "Biz oʻtgan"
F1_CLAUDE = 28.96               # "Claude'ni"
F1_OK = 30.05                   # "oʻrganib chiqdik"
# "Uning ichida nimalar bor, uni qanaqa qilib foydalanish kerak, skill'i nima, plugin'i nima, connector'i nima, har bitta
#  funksiyasining ichiga birma-bir kirib, ularni oʻrganib chiqdik."
P4_BOX = 30.85                  # "ichida"
P4_SLOTS = 32.27                # "foydalanish"    three dashed slots
P4_TILES = [33.24, 33.95, 34.73]   # "skill'i", "plugin'i", "connector'i"
P4_Q = [33.65, 34.45, 35.25]    # "nima" x3
P4_ROW2 = 35.77                 # "har bitta funksiyasining"   Projects, Inkognito, Avtomatizatsiya
LENS_T = [36.77 + i * 0.24 for i in range(6)]   # "ichiga birma-bir kirib ... oʻrganib chiqdik": the lens, ✓ behind it
# "Endi, hozirgi darsimizda esa, oʻsha Claude degan sunʼiy intellektga yana bitta degan termin qoʻshiladi, va u termin Code."
PUSH5 = 38.95
P5_PILL = 39.83                 # "hozirgi darsimizda"  "Bugungi dars"
P5_CLAUDE = 41.15               # "Claude"
P5_SLOT = 42.85                 # "yana bitta"     a dashed slot with "+"
P5_PLUS = 44.21                 # "qoʻshiladi"
P5_CODE = 45.71                 # "Code"
# "Yaʼni, biz oʻzi bugun oʻrganadigan, va keyingi darslarimizda ham koʻproq ichiga kirib oʻrganadigan funksiyamiz bu Claude Code boʻladi."
P5_UP = 46.35                   # "Yaʼni"          the title glides up
P5_TODAY = 47.25                # "bugun"
P5_NEXT = 48.27                 # "keyingi darslarimizda"
P5_DEEP = (49.27, 49.95)        # "koʻproq ichiga kirib"  an arrow down the steps
P5_MARKS = 51.77                # "Claude Code"    the mark on every step
# "Xoʻp, Code deganda judayam koʻpchilikning xayoliga dasturlash, IT keladi, lekin biz kursimizda umuman hech qanaqa kod yozishni
#  oʻrganmaymiz,"
F2_IN = 53.02                   # "Xoʻp"
F2_HEAD = 53.25                 # "Code deganda"
F2_DEV = 55.35                  # "dasturlash"
F2_IT = 56.23                   # "IT"
F2_KURS = 57.89                 # "kursimizda"
F2_KOD = 59.05                  # "kod yozishni"
F2_NO = 59.59                   # "oʻrganmaymiz"   struck
# "balki oʻsha kodlarni Claude yozadi, va oʻsha kodlarni qanaqa qilib toʻgʻri yozdirishni biz oʻrganamiz desak ham boʻladi."
P6_WIN = 60.45                  # "balki"
P6_WRITE = (61.65, 63.40)       # "Claude yozadi"  the lines write
P6_SIZ = 62.75                  # "va oʻsha kodlarni"   "Siz"
P6_PROMPT = 63.71               # "toʻgʻri yozdirishni" a prompt flies in
P6_OK = 64.30                   # "Toʻgʻri"
P6_LEARN = 64.79                # "biz oʻrganamiz"
# "Chunki biz oʻsha kodlar orqali oʻzimizning agentlarimizni yarata olishimiz mumkin, oʻzimizning shaxsiy assistentlarimizni xuddi
#  shu kodlar orqali yasaymiz, lekin biz u kodlarni tushunishimiz ham"
PUSH7 = 66.40                   # the pause 66.30-66.55
P7_AGENT = 69.09                # "agentlarimizni"
P7_AGENT_OK = 69.75             # "olishimiz"
P7_ASSIST = 71.19               # "shaxsiy assistentlarimizni"
P7_ASSIST_OK = 73.99            # "yasaymiz"
P7_GREY = 75.61                 # "u kodlarni tushunishimiz"  the code greys under a "?"
# "kerakmas, va u narsalar judayam oddiy boʻladi, darslarni kuzatib borsangiz, hammasini tushunasiz."
F3_IN = 76.72
F3_STRIKE = 77.00               # "kerakmas"
F3_ODDIY = 78.61                # "oddiy"
F3_DARS = 79.47                 # "darslarni kuzatib"
F3_OK = 81.20                   # "hammasini tushunasiz"
# "Okey, oʻzi Claude Code'ni ishlatishning uch xil yoʻli bor. Birinchisi bu Claude'ning oʻzi ilovasi orqali."
P8_LABEL = 82.40                # "Claude Code'ni"
P8_NUM = 83.51                  # "uch"            the big 3
P8_GLIDE = 83.72                # it glides left
P8_ROWS = [83.80, 83.95, 84.10]  # "xil yoʻli bor"
P8_FIRST = 84.27                # "Birinchisi"
P8_APP = 85.77                  # "ilovasi"
# "Biz oʻtgan darslarimizda ham oʻsha Claude ilovasini yuklab olgandik, va oʻsha yerda, tepadagi burchak qismidagi Code degan
#  funksiyasini, oʻsha icon'ini bosish orqali biz Claude Code'imizni ochishimiz mumkin."
PUSH9 = 86.30
P9_DL = (88.13, 88.85)          # "ilovasini yuklab olgandik"  the download ring
P9_DL_OK = 88.95
P9_OPEN = 89.86                 # "oʻsha yerda"    the icon opens into the app window
P9_CORNER = 90.39               # "tepadagi burchak"
P9_CODEBTN = 91.81              # "Code degan"
P9_CUR = 92.38                  # the cursor travels
P9_CLICK = 93.83                # "bosish"
P9_OK = 96.22                   # "mumkin"         nav 1 ✓
# "Va yana ikki xil yoʻli bor. Birinchisi bu terminal orqali, yaʼni CLI deyiladi. Bu sizning kompyuteringizga toʻliq oʻrnatiladi,
#  va oʻsha Claude oʻzi sizning kompyuteringizga oʻrnatilib, oʻsha terminal orqali siz Claude Code'ni boshqarsangiz boʻladi."
PUSH10 = 96.65
P10_TWO = 97.38                 # "ikki xil"       nav 2, 3 pulse
P10_TERM = 98.82                # "terminal"
P10_CLI = 100.08                # "CLI"
P10_INSTALL = (101.76, 102.92)  # "kompyuteringizga toʻliq oʻrnatiladi"
P10_CLAUDE = (104.84, 105.60)   # "Claude oʻzi"    Claude flies onto the computer
P10_CLAUDE_OK = 106.14          # "oʻrnatilib"
P10_TERMWIN = 106.84            # "terminal orqali"
P10_TYPE = (107.86, 108.70)     # "siz Claude Code'ni boshqarsangiz"
P10_OK = 109.22                 # "boʻladi"
TASK = "Papkamdagi fayllarni tartiblab ber"
# "Va uchinchi yoʻli bu IDE'da extension orqali, u VS Code yoki Antigravity extension'i boʻlishi mumkin."
PUSH11 = 109.55                 # the pause 109.55-109.80
P11_IDE = 110.86                # "IDE"
P11_EXT = 111.62                # "extension"      the Extensions panel
P11_CUR = 111.72
P11_INSTALL = 112.36            # "orqali"         Install clicked
P11_DOCK = 112.62               # Claude Code's panel docks
P11_VS = 113.06                 # "VS Code"
P11_YOKI = 113.60               # "yoki"
P11_AG = 113.90                 # "Antigravity"
# "Unda biz qolgan ikki xil yoʻlini keyingi darsimizda koʻrib, ustanovka qilib, sizga koʻrsatib beraman, toʻliqroq. Lekin bugun
#  keling, biz Claude Code'ni oʻzi ilovasidan, yaʼni Claude ilovasidan ishlatib koʻramiz."
PUSH12 = 115.70
P12_RING = 116.70               # "qolgan ikki xil"
P12_NEXT = 118.00               # "keyingi darsimizda"   the card
P12_FLY = [118.30, 118.50]      # rows 2, 3 fly into it
P12_INST = 119.24               # "ustanovka"      a download mark on each
P12_BUGUN = 122.22              # "bugun"          way 1 to the centre, "Bugun"
P12_APP = 125.48                # "Claude ilovasidan"
P12_USE = 126.38                # "ishlatib koʻramiz"  the Code button on it

PUSHES = [PUSH2, PUSH3, PUSH5, PUSH7, PUSH9, PUSH10, PUSH11, PUSH12]
MOVES = ([(B1[0], B1[0] + TIN, 8), (B1[1] - TOUT, B1[1], 8), (B2[0], B2[0] + TIN, 8), (B2[1] - TOUT, B2[1], 8),
          (B3[0], B3[0] + TIN, 8), (B3[1] - TOUT, B3[1], 8), (B4[0], B4[0] + TIN, 8)] +
         [(p, p + 0.6, 8) for p in PUSHES] +
         [(P5_SLOT, P5_SLOT + 0.6, 6), (P5_UP, P5_UP + 0.8, 6), (P8_GLIDE, P8_GLIDE + 0.7, 6), (P9_OPEN, P9_OPEN + 0.75, 6),
          (P9_CUR, P9_CLICK, 4), (P9_CLICK + 0.1, P9_CLICK + 0.45, 4), (P10_CLAUDE[0], P10_CLAUDE[1], 4),
          (P10_TERMWIN, P10_TERMWIN + 0.5, 4), (P11_CUR, P11_INSTALL, 4), (P11_DOCK, P11_DOCK + 0.5, 4),
          (P12_FLY[0], P12_FLY[1] + 0.65, 6), (P12_BUGUN, P12_BUGUN + 0.8, 6), (P7_AGENT, P7_AGENT + 0.65, 4),
          (P7_ASSIST, P7_ASSIST + 0.65, 4), (P6_PROMPT, P6_PROMPT + 0.5, 4), (P3_END[0], P3_END[1], 4)])
ACTIVE_FROM = F0_IN
