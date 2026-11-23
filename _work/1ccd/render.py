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
PUSH5 = 40.45                   # the 6 / 6 box holds after "oʻrganib chiqdik"
P5_PILL = 40.70                 # "darsimizda esa"  "Bugungi dars"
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
P7_SLOT1 = 68.09                # "oʻzimizning"    an empty dashed slot with "?"
P7_AGENT = 69.09                # "agentlarimizni"
P7_AGENT_OK = 69.75             # "olishimiz"
P7_SLOT2 = 70.49                # "oʻzimizning" (2nd)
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

SFX = [  # (time, kind, peak dB, pan)   ~1 per second, only on arrivals
    # F0
    (F0_IN + 0.04, "pop", -31, 0.5), (F0_THINK, "tick", -34, 0.5), (F0_CODE, "thump", -29, 0.5), (F0_TAN, "pop", -31, 0.5),
    (F0_RING, "tick", -34, 0.5),
    # B1: calculator
    (B1[0] + 0.05, "swish", -30, 0.0), (P1_VID, "pop", -31, 0.0), (P1_VID_OK, "ding", -31, 0.2), (P1_CC, "pop", -31, -0.5),
    (P1_CALC, "pop", -31, 0.5)] + [(tk, "click", -28, 0.5) for tk, _ in CALC_KEYS] + [
    (P1_EQ, "thump", -30, 0.0), (P1_OK, "ding", -29, 0.0),
    # B1: the course
    (PUSH2, "swish", -31, 0.0), (P2_HEAD, "pop", -31, -0.5), (P2_FULL, "tick", -34, 0.5), (P2_ZERO, "tick", -34, -0.5),
    (P2_FILL[1], "ding", -31, 0.4), (P2_COL1, "pop", -31, -0.5), (P2_COL2, "pop", -31, 0.0), (P2_NEWS_IN, "pop", -31, 0.5),
    (P2_NEWS_TAGS, "tick", -34, 0.5)] + [(P2_TICKS[0] + i * P2_TICKS[1], "tick", -35, -0.5 + i * 0.1) for i in (0, 3, 6, 9)] + [
    (P2_TICKS[0] + 10 * P2_TICKS[1] + 0.05, "ding", -30, 0.4),
    # B1: the player
    (PUSH3, "swish", -31, 0.0), (P3_PLAY, "click", -28, -0.4), (P3_STAMP + 0.2, "thump", -27, 0.5), (P3_OK, "ding", -30, 0.4),
    (B1[1] - TOUT, "swish", -31, 0.0),
    # F1
    (F1_IN, "pop", -31, 0.5), (F1_CLAUDE, "pop", -31, 0.5), (F1_OK, "ding", -30, 0.5),
    # B2: inside Claude
    (B2[0] + 0.05, "swish", -30, 0.0), (P4_BOX, "pop", -31, 0.0), (P4_SLOTS, "tick", -34, 0.0)] + [
    (tt, "pop", -31, (-0.5, 0.0, 0.5)[i]) for i, tt in enumerate(P4_TILES)] + [
    (tq, "tick", -34, (-0.5, 0.0, 0.5)[i]) for i, tq in enumerate(P4_Q)] + [
    (P4_ROW2, "pop", -32, -0.5), (P4_ROW2 + 0.36, "pop", -32, 0.5)] + [
    (LENS_T[i] + 0.12, "tick", -35, (-0.5, 0.0, 0.5)[i % 3]) for i in (0, 2, 4)] + [
    (LENS_T[-1] + 0.17, "ding", -30, 0.4),
    # B2: + Code, the staircase
    (PUSH5, "swish", -31, 0.0), (P5_PILL, "pop", -32, 0.0), (P5_CLAUDE, "thump", -30, -0.2), (P5_SLOT + 0.1, "pop", -31, 0.3),
    (P5_PLUS, "tick", -34, 0.3), (P5_CODE + 0.3, "thump", -27, 0.3), (P5_UP, "swish", -33, 0.0), (P5_TODAY, "pop", -31, -0.5),
    (P5_NEXT, "pop", -32, 0.0), (P5_DEEP[1], "tick", -34, 0.6), (P5_MARKS, "tick", -35, -0.4),
    (B2[1] - TOUT, "swish", -31, 0.0),
    # F2
    (F2_IN, "pop", -31, -0.5), (F2_DEV, "pop", -31, -0.5), (F2_IT, "pop", -31, -0.4), (F2_KURS, "tick", -34, -0.5),
    (F2_KOD, "pop", -31, -0.5), (F2_NO, "scratch", -30, -0.5),
    # B3: Claude writes
    (B3[0] + 0.05, "swish", -30, 0.0), (P6_WIN, "pop", -31, 0.4), (P6_WRITE[0], "tick", -35, 0.4), (P6_SIZ, "pop", -31, -0.5),
    (P6_PROMPT + 0.5, "pop", -31, 0.3), (P6_OK, "ding", -30, 0.4), (P6_LEARN, "pop", -32, -0.5),
    # B3: agents
    (PUSH7, "swish", -31, 0.0), (P7_SLOT1, "tick", -34, 0.5), (P7_AGENT_OK, "ding", -30, 0.5),
    (P7_SLOT2, "tick", -34, 0.5), (P7_ASSIST + 0.7, "pop", -31, 0.5), (P7_ASSIST_OK, "ding", -30, 0.5),
    (P7_GREY, "pop", -32, -0.5), (B3[1] - TOUT, "swish", -31, 0.0),
    # F3
    (F3_IN, "pop", -31, 0.5), (F3_STRIKE, "scratch", -30, 0.5), (F3_ODDIY, "pop", -31, 0.5), (F3_DARS, "pop", -32, 0.5),
    (F3_OK, "ding", -30, 0.5),
    # B4: 3 ways
    (B4[0] + 0.05, "swish", -30, 0.0), (P8_LABEL, "tick", -34, 0.0), (P8_NUM, "thump", -27, 0.0)] + [
    (tr, "tick", -35, 0.4) for tr in P8_ROWS] + [(P8_FIRST, "tick", -34, 0.3), (P8_APP, "pop", -31, 0.3),
    # B4: the app
    (PUSH9, "swish", -31, 0.0), (PUSH9 + 0.12, "pop", -31, 0.0), (P9_DL_OK, "ding", -30, 0.2), (P9_OPEN, "swish", -33, 0.0),
    (P9_CORNER, "tick", -34, -0.6), (P9_CODEBTN, "tick", -34, -0.6), (P9_CLICK, "click", -26, -0.6),
    (P9_CLICK + 0.2, "pop", -32, 0.0), (P9_OK, "ding", -30, -0.4),
    # B4: CLI
    (PUSH10, "swish", -31, 0.0), (P10_TWO, "tick", -35, 0.0), (P10_TERM, "pop", -31, 0.0),
    (P10_CLI, "pop", -31, 0.6), (P10_INSTALL[0] - 0.4, "pop", -32, 0.0), (P10_INSTALL[1], "ding", -30, 0.0),
    (P10_CLAUDE[1], "pop", -31, 0.0), (P10_CLAUDE_OK, "tick", -34, 0.0), (P10_TERMWIN, "pop", -31, 0.0),
    (P10_OK, "ding", -30, 0.2),
    # B4: IDE
    (PUSH11, "swish", -31, 0.0), (P11_IDE, "pop", -32, 0.3), (P11_EXT, "click", -28, -0.5), (P11_INSTALL, "click", -26, -0.4),
    (P11_DOCK, "pop", -31, 0.2), (P11_VS, "pop", -31, 0.6), (P11_AG, "pop", -31, 0.6),
    # B4: next lesson / today
    (PUSH12, "swish", -31, 0.0), (P12_RING, "tick", -35, -0.4), (P12_NEXT, "pop", -31, 0.5), (P12_FLY[0] + 0.6, "pop", -32, 0.5), (P12_FLY[1] + 0.6, "pop", -32, 0.5),
    (P12_INST, "tick", -35, 0.5), (P12_INST + 0.15, "tick", -35, 0.5), (P12_BUGUN, "swish", -33, -0.3),
    (P12_BUGUN + 0.4, "pop", -31, -0.4), (P12_APP, "tick", -34, -0.4), (P12_USE, "click", -28, -0.2),
    (P12_USE + 0.25, "ding", -30, -0.2)]
# ---------------------------------------------------------------- small pieces (1cld's)
def page(c):
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))


def put(c, t, t0, cx, cy, fn, dur=0.6, out=None, outdur=0.45, scale=1.0):
    """fn(c) draws centred on (0, 0); the soft entrance at t0, a soft exit at `out`"""
    if t < t0 or (out is not None and t >= out + outdur):
        return
    a, rise, s = enter(t, t0, dur)
    if out is not None and t > out:
        k = clamp((t - out) / outdur)
        a *= 1 - smooth(k)
        rise -= ease_in(k) * 40
    if a <= 0.002:
        return
    c.save()
    c.translate(cx, cy + rise)
    c.scale(s * scale, s * scale)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    fn(c)
    if a < 0.999:
        c.restore()
    c.restore()


def put_abs(c, t, t0, cx, cy, fn, dur=0.6, out=None, outdur=0.45):
    """put() for a fn that draws in page coordinates; (cx, cy) is the point it grows about"""
    def g(cc):
        cc.translate(-cx, -cy)
        fn(cc)
    put(c, t, t0, cx, cy, g, dur, out, outdur)


def at(c, x, y, s, fn, a=1.0):
    """fn(c) drawn in local coordinates, its origin at (x, y), scaled s"""
    if a <= 0.002:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    fn(c)
    if a < 0.999:
        c.restore()
    c.restore()


def dashed_rrect(c, x, y, w, h, r, rgb=MUTED, sw=6, a=1.0, on=30, off=22):
    p = stroke(rgb, sw, a)
    p.setPathEffect(skia.DashPathEffect.Make([on, off], 0))
    c.drawRRect(rrect(x, y, w, h, r), p)


def done_disc(c, cx, cy, r, k, a=1.0, rgb=GREEN):
    """a disc with a ✓ that draws on as k goes 0 -> 1"""
    if k <= 0:
        return
    s = lerp(1.25, 1.0, ease_out_quart(k))
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.drawCircle(0, 0, r, paint(rgb, smooth(k * 2) * a))
    tick(c, 0, 0, r, WHITE, clamp(k * 1.5 - 0.3))
    c.restore()


def x_disc(c, cx, cy, r, k, a=1.0):
    """a red disc with a white ✗"""
    if k <= 0:
        return
    s = lerp(1.25, 1.0, ease_out_quart(k))
    c.save()
    c.translate(cx, cy)
    c.scale(s, s)
    c.drawCircle(0, 0, r, paint(RED, smooth(k * 2) * a))
    for i, (p0, p1) in enumerate((((-1, -1), (1, 1)), ((1, -1), (-1, 1)))):
        p = skia.Path()
        p.moveTo(p0[0] * r * 0.36, p0[1] * r * 0.36)
        p.lineTo(p1[0] * r * 0.36, p1[1] * r * 0.36)
        draw_on(c, p, stroke(WHITE, r * 0.2, a), clamp(k * 2.5 - 0.4 - i * 0.5))
    c.restore()


def sprite_at(name, size, shadow=True):
    return lambda cc: draw_sprite(cc, name, 0, 0, size, shadow=shadow)


def toggle(c, x, y, h, on, a=1.0, on_rgb=ACCENT, off_rgb=BAR_GREY):
    """a switch, x/y = its left/top; on in 0..1"""
    w = h * 1.75
    c.drawRRect(rrect(x, y, w, h, h / 2), paint(mix(off_rgb, on_rgb, on), a))
    c.drawCircle(x + lerp(h / 2, w - h / 2, smooth(on)), y + h / 2, h * 0.4, paint(WHITE, a))


def glide(t, pts, arc=0.14):
    """(t, x, y) keys -> (x, y): eased between keys on a small upward arc, held at both ends"""
    if t <= pts[0][0]:
        return pts[0][1], pts[0][2]
    for (t0, x0, y0), (t1, x1, y1) in zip(pts, pts[1:]):
        if t < t1:
            e = ease_in_out((t - t0) / (t1 - t0))
            d = math.hypot(x1 - x0, y1 - y0)
            return lerp(x0, x1, e), lerp(y0, y1, e) - math.sin(math.pi * e) * d * arc
    return pts[-1][1], pts[-1][2]


def press_at(t, clicks, dur=0.16):
    return 1 - 0.16 * max([bump(t, tc, 1, dur) for tc in clicks] + [0])


def cl_cursor(c, x, y, a=1.0, press=1.0, tag=True, rgb=ACCENT, s=8.6):
    """Claude's cursor: the arrow in Claude orange with a "Claude" name tag"""
    if a <= 0.002:
        return
    c.save()
    c.translate(x, y)
    c.scale(s * press, s * press)
    c.save()
    c.translate(0.35, 0.9)
    c.drawPath(CUR_PATH, paint((0, 0, 0), 0.32 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.9)))
    c.restore()
    c.drawPath(CUR_PATH, paint(WHITE, a, Style=skia.Paint.kStroke_Style, StrokeWidth=2.4, StrokeJoin=skia.Paint.kRound_Join))
    c.drawPath(CUR_PATH, paint(rgb, a))
    c.restore()
    if tag:
        tw_ = tw("Claude", "uisb", 54) + 70
        x0, y0 = x + 110 * s / 8.6, y + 150 * s / 8.6
        c.drawRRect(rrect(x0, y0, tw_, 92, 46), paint(rgb, a))
        text(c, "Claude", x0 + 35, y0 + 66, "uisb", 54, WHITE, a)


def click_rings(c, x, y, t, clicks, rgb=ACCENT):
    for tc in clicks:
        ring_burst(c, x, y, t, tc, 26, 120, rgb, 0.4)


def arrow(c, x0, y0, x1, y1, k, rgb=MUTED, sw=10, a=1.0, head=34):
    """a straight arrow drawn on from (x0, y0)"""
    if k <= 0:
        return
    e = ease_out(k)
    xe, ye = lerp(x0, x1, e), lerp(y0, y1, e)
    c.drawLine(x0, y0, xe, ye, stroke(rgb, sw, a))
    d = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    ha = a * smooth((k - 0.5) * 3)
    if ha > 0:
        p = skia.Path()
        p.moveTo(xe, ye)
        p.lineTo(xe - ux * head - uy * head * 0.7, ye - uy * head + ux * head * 0.7)
        p.moveTo(xe, ye)
        p.lineTo(xe - ux * head + uy * head * 0.7, ye - uy * head - ux * head * 0.7)
        c.drawPath(p, stroke(rgb, sw, ha))


def path_arrow(c, pts, k, rgb=ACCENT, sw=12, a=1.0, head=40, r=80):
    """an arrow along a polyline with rounded corners, drawn on by k"""
    if k <= 0:
        return
    p = skia.Path()
    p.moveTo(*pts[0])
    for (xa, ya), (xb, yb), (xc, yc) in zip(pts, pts[1:], pts[2:]):
        d1, d2 = math.hypot(xb - xa, yb - ya), math.hypot(xc - xb, yc - yb)
        rr = min(r, d1 / 2, d2 / 2)
        p.lineTo(xb - (xb - xa) / d1 * rr, yb - (yb - ya) / d1 * rr)
        p.quadTo(xb, yb, xb + (xc - xb) / d2 * rr, yb + (yc - yb) / d2 * rr)
    p.lineTo(*pts[-1])
    draw_on(c, p, stroke(rgb, sw, a), ease_in_out(k))
    if k > 0.96:
        (xa, ya), (xb, yb) = pts[-2], pts[-1]
        d = math.hypot(xb - xa, yb - ya)
        ux, uy = (xb - xa) / d, (yb - ya) / d
        q = skia.Path()
        q.moveTo(xb - ux * head - uy * head * 0.7, yb - uy * head + ux * head * 0.7)
        q.lineTo(xb, yb)
        q.lineTo(xb - ux * head + uy * head * 0.7, yb - uy * head - ux * head * 0.7)
        c.drawPath(q, stroke(rgb, sw, a * smooth((k - 0.96) / 0.04)))


def role_tile(c, s, label, icon_name, dim=0.0, done=0.0, lit=0.0):
    """1cld's profession tile centred on (0, 0)"""
    w, h = s, s * 1.14
    r = s * 0.16
    x, y = -w / 2, -h / 2
    soft_shadow(c, x, y, w, h, r, a=0.16, sigma=s * 0.07, dy=s * 0.035)
    c.drawRRect(rrect(x, y, w, h, r), paint(mix(mix(WHITE, PEACH, lit * 0.5), (236, 246, 239), done * 0.6)))
    c.drawRRect(rrect(x, y, w, h, r), stroke(mix(mix(HAIR, ACCENT, lit), GREEN, done * 0.8), max(3, s * 0.008 + 3 * lit)))
    rgb = mix(INK, MUTED, dim)
    icon(c, icon_name, 0, y + h * 0.40, s * 0.42, mix(rgb, ACCENT, lit), sw=1.7)
    size = max(s * 0.15, 52)
    while tw(label, "uisb", size) > w * 0.9 and size > 8:
        size *= 0.94
    ctext(c, label, 0, y + h * 0.82, "uisb", size, mix(INK, GREY, dim))
    if done > 0:
        done_disc(c, x + w - s * 0.02, y + s * 0.02, s * 0.11, done)


def check_chip(c, cx, cy, s, icon_name, done, size=64):
    """a white chip that turns green-edged with a ✓ when done"""
    w = chip(c, cx, cy, s, size, INK, mix(WHITE, (236, 246, 239), done), icon_name, border=mix(HAIR, GREEN, done))
    done_disc(c, cx + w / 2 - 6, cy - size * 0.95 + 6, size * 0.48, done)
    return w

def show_k(t, t0, t1=None, dur=0.35, out=0.35):
    k = smooth((t - t0) / dur)
    if t1 is not None:
        k *= 1 - smooth((t - t1) / out)
    return k


def pop_in(c, cx, cy, k, fn):
    """fn(c) centred on (cx, cy), fading + scaling in with k"""
    if k <= 0.002:
        return
    c.save()
    c.translate(cx, cy + (1 - ease_out_quart(k)) * 40)
    s = lerp(0.94, 1.0, ease_out_quart(k))
    c.scale(s, s)
    if k < 0.999:
        c.saveLayerAlpha(None, int(255 * smooth(k * 1.5)))
    fn(c)
    if k < 0.999:
        c.restore()
    c.restore()


def fly(c, t, t0, dur, p0, p1, w0, w1, fn, arc=180):
    """fn(c, cx, cy, w) carried from p0 to p1 on an arc; returns True once it has landed"""
    k = (t - t0) / dur
    if k <= 0:
        return False
    if k >= 1:
        return True
    e = ease_in_out(k)
    x, y = lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e) - math.sin(math.pi * e) * arc
    fn(c, x, y, lerp(w0, w1, e))
    return False



# ---------------------------------------------------------------- shared pieces (2.1cc's plug; a parcel; small chips)
KRAFT, KRAFT_LID, KRAFT_EDGE = (232, 203, 168), (221, 186, 148), (178, 140, 102)


def win_shadow(c, w, h, r=30):
    soft_shadow(c, 0, 0, w, h, r, a=0.22, sigma=34, dy=14)


def plug_icon(c, cx, cy, s, rgb, a=1.0):
    """clusag3's plug"""
    sw = s * 0.09
    c.drawRRect(rrect(cx - s * 0.26, cy - s * 0.1, s * 0.52, s * 0.34, s * 0.1), stroke(rgb, sw, a))
    for dx in (-0.12, 0.12):
        c.drawLine(cx + s * dx, cy - s * 0.1, cx + s * dx, cy - s * 0.34, stroke(rgb, sw, a))
    c.drawLine(cx, cy + s * 0.24, cx, cy + s * 0.44, stroke(rgb, sw, a))


def parcel(c, cx, cy, s, a=1.0):
    """a drawn parcel: a kraft box, its lid band, Claude-orange tape; s = its width"""
    if a <= 0.002 or s <= 1:
        return
    w, h = s, s * 0.78
    x, y = cx - w / 2, cy - h / 2
    r = s * 0.07
    soft_shadow(c, x, y, w, h, r, a=0.18 * a, sigma=s * 0.08, dy=s * 0.04)
    c.drawRRect(rrect(x, y, w, h, r), paint(KRAFT, a))
    c.save()
    c.clipRRect(rrect(x, y, w, h, r), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h * 0.27), paint(KRAFT_LID, a))
    c.drawRect(skia.Rect.MakeXYWH(cx - s * 0.075, y, s * 0.15, h), paint(ACCENT, a))
    c.restore()
    c.drawLine(x, y + h * 0.27, x + w, y + h * 0.27, stroke(KRAFT_EDGE, max(2.0, s * 0.014), a))
    c.drawRRect(rrect(x, y, w, h, r), stroke(KRAFT_EDGE, max(2.0, s * 0.018), a))


def clip_icon(c, cx, cy, s, rgb, a=1.0):
    """a clipboard (paste)"""
    sw = s * 0.075
    c.drawRRect(rrect(cx - s * 0.3, cy - s * 0.3, s * 0.6, s * 0.7, s * 0.08), stroke(rgb, sw, a))
    c.drawRRect(rrect(cx - s * 0.15, cy - s * 0.4, s * 0.3, s * 0.18, s * 0.05), paint(rgb, a))


def icon_chip(c, cx, cy, s, size, draw_icon, fg=INK, bg=WHITE, border=HAIR, a=1.0):
    """kit.chip with a drawn icon instead of a Lucide one; draw_icon(c, x, y, s, rgb, a)"""
    if a <= 0.002:
        return 0
    h = size * 1.9
    iw = size * 1.25
    w = tw(s, "uisb", size) + size * 1.4 + iw
    x = cx - w / 2
    soft_shadow(c, x, cy - h / 2, w, h, h / 2, a=0.12 * a, sigma=size * 0.4, dy=size * 0.15)
    c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), paint(bg, a))
    if border:
        c.drawRRect(rrect(x, cy - h / 2, w, h, h / 2), stroke(border, 3, a))
    draw_icon(c, x + size * 0.7 + size * 0.45, cy, size * 1.05, fg, a)
    text(c, s, x + size * 0.7 + iw, cy + size * 0.36, "uisb", size, fg, a)
    return w



# ---------------------------------------------------------------- 1.1cc's computer
BEZEL = (38, 38, 40)
STAND = (206, 201, 191)
DESK = (236, 233, 224)          # the desktop on the screen


def screen_rect(m):
    x, y, w, h = m
    return x + 40, y + 40, w - 80, h - 80


def monitor(c, m, scr_rgb=DESK):
    x, y, w, h = m
    cx = x + w / 2
    c.drawRRect(rrect(cx - 110, y + h - 20, 220, 170, 20), paint(STAND))
    c.drawRRect(rrect(cx - 340, y + h + 130, 680, 50, 25), paint(STAND))
    soft_shadow(c, x, y, w, h, 50, a=0.22)
    c.drawRRect(rrect(x, y, w, h, 50), paint(BEZEL))
    sx, sy, sw, sh = screen_rect(m)
    c.drawRRect(rrect(sx, sy, sw, sh, 18), paint(scr_rgb))


# ---------------------------------------------------------------- this clip's pieces
TERM_BG, TERM_BAR, TERM_LINE, TERM_DIM = (38, 37, 34), (29, 28, 26), (66, 64, 59), (128, 124, 116)
SYN = [ACCENT, (226, 222, 212), (150, 186, 120), (214, 160, 110), (140, 168, 210), (120, 116, 108)]   # code colours on dark


def cc_mark(c, cx, cy, s, a=1.0, shadow=True, badge_=True):
    """Claude Code's mark: a dark terminal squircle with an orange `>` and a cream `_`; Claude's tile as a badge"""
    if a <= 0.002:
        return
    x, y = cx - s / 2, cy - s / 2
    r = s * 0.24
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    if shadow:
        soft_shadow(c, x, y, s, s, r, a=0.22, sigma=s * 0.06, dy=s * 0.03)
    c.drawRRect(rrect(x, y, s, s, r), paint(TERM_BG))
    p = skia.Path()
    p.moveTo(x + s * 0.22, y + s * 0.30)
    p.lineTo(x + s * 0.42, y + s * 0.47)
    p.lineTo(x + s * 0.22, y + s * 0.64)
    c.drawPath(p, stroke(ACCENT, s * 0.08))
    c.drawLine(x + s * 0.50, y + s * 0.66, x + s * 0.74, y + s * 0.66, stroke(CREAM, s * 0.08))
    if badge_:
        draw_sprite(c, "claude", x + s * 0.88, y + s * 0.88, s * 0.42, shadow=False)
    if a < 0.999:
        c.restore()


def play_glyph(c, cx, cy, s, rgb, a=1.0):
    p = skia.Path()
    p.moveTo(cx - s * 0.32, cy - s * 0.4)
    p.lineTo(cx + s * 0.42, cy)
    p.lineTo(cx - s * 0.32, cy + s * 0.4)
    p.close()
    c.drawPath(p, paint(rgb, a, StrokeJoin=skia.Paint.kRound_Join))


def pause_glyph(c, cx, cy, s, rgb, a=1.0):
    for dx in (-0.2, 0.2):
        c.drawRRect(rrect(cx + s * dx - s * 0.09, cy - s * 0.38, s * 0.18, s * 0.76, s * 0.05), paint(rgb, a))


def code_glyph(c, cx, cy, s, rgb, a=1.0):
    """</>"""
    sw = s * 0.11
    p = skia.Path()
    p.moveTo(cx - s * 0.22, cy - s * 0.28)
    p.lineTo(cx - s * 0.48, cy)
    p.lineTo(cx - s * 0.22, cy + s * 0.28)
    p.moveTo(cx + s * 0.22, cy - s * 0.28)
    p.lineTo(cx + s * 0.48, cy)
    p.lineTo(cx + s * 0.22, cy + s * 0.28)
    p.moveTo(cx + s * 0.09, cy - s * 0.38)
    p.lineTo(cx - s * 0.09, cy + s * 0.38)
    c.drawPath(p, stroke(rgb, sw, a))


def download_glyph(c, cx, cy, s, rgb, a=1.0):
    sw = s * 0.1
    c.drawLine(cx, cy - s * 0.42, cx, cy + s * 0.12, stroke(rgb, sw, a))
    p = skia.Path()
    p.moveTo(cx - s * 0.24, cy - s * 0.1)
    p.lineTo(cx, cy + s * 0.14)
    p.lineTo(cx + s * 0.24, cy - s * 0.1)
    c.drawPath(p, stroke(rgb, sw, a))
    p2 = skia.Path()
    p2.moveTo(cx - s * 0.42, cy + s * 0.08)
    p2.lineTo(cx - s * 0.42, cy + s * 0.4)
    p2.lineTo(cx + s * 0.42, cy + s * 0.4)
    p2.lineTo(cx + s * 0.42, cy + s * 0.08)
    c.drawPath(p2, stroke(rgb, sw, a))


def puzzle_glyph(c, cx, cy, s, rgb, a=1.0, sw=None):
    """a puzzle piece (Plugins): a square with a knob on top and on the right"""
    sw = sw or s * 0.075
    h = s * 0.62
    x, y = cx - h / 2 - s * 0.06, cy - h / 2 + s * 0.08
    kr = s * 0.12
    p = skia.Path()
    p.moveTo(x, y)
    p.lineTo(x + h * 0.34, y)
    p.arcTo(skia.Rect.MakeXYWH(x + h / 2 - kr, y - kr * 1.7, 2 * kr, 2 * kr), 120, 300, False)
    p.lineTo(x + h, y)
    p.lineTo(x + h, y + h * 0.34)
    p.arcTo(skia.Rect.MakeXYWH(x + h + kr * -0.3, y + h / 2 - kr, 2 * kr, 2 * kr), 210, 300, False)
    p.lineTo(x + h, y + h)
    p.lineTo(x, y + h)
    p.close()
    c.drawPath(p, stroke(rgb, sw, a))


def star_glyph(c, cx, cy, r, rgb, a=1.0):
    p = skia.Path()
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        (p.moveTo if i == 0 else p.lineTo)(cx + math.cos(ang) * rr, cy + math.sin(ang) * rr)
    p.close()
    c.drawPath(p, paint(rgb, a))


def lit_ring(c, x, y, w, h, r, k, a=1.0, sw=10):
    """an orange outline that draws round a rect"""
    if k <= 0:
        return
    p = skia.Path()
    p.addRRect(rrect(x, y, w, h, r))
    draw_on(c, p, stroke(ACCENT, sw, a), ease_in_out(k))


def strike(c, x0, x1, y, k, sw=12):
    if k <= 0:
        return
    c.drawLine(x0, y, lerp(x0, x1, ease_out(k)), y, stroke(RED, sw))


def term_window(c, x, y, w, h, label=True, r=40):
    soft_shadow(c, x, y, w, h, r, a=0.26, sigma=44, dy=20)
    c.drawRRect(rrect(x, y, w, h, r), paint(TERM_BG))
    c.save()
    c.clipRRect(rrect(x, y, w, h, r), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 110), paint(TERM_BAR))
    c.restore()
    for j in range(3):
        c.drawCircle(x + 70 + j * 56, y + 55, 16, paint((78, 76, 70)))
    if label:
        draw_sprite(c, "claude", x + 290, y + 55, 62, shadow=False)
        text(c, "Claude Code", x + 340, y + 76, "uisb", 58, ACCENT)


def term_prompt(c, x, base, typed, t, caret_until, size=66):
    text(c, ">", x, base, "mono", size, ACCENT)
    tx = x + tw("> ", "mono", size)
    text(c, typed, tx, base, "mono", size, CREAM)
    if t < caret_until and int(t * 2.4) % 2 == 0:
        c.drawRect(skia.Rect.MakeXYWH(tx + tw(typed, "mono", size) + 6, base - size * 0.78, size * 0.45, size * 0.95), paint(ACCENT))


def skel_lines(c, x, y, widths, t0, t, step=92, h=36, rgb=TERM_LINE, stagger=0.1):
    for j, lw in enumerate(widths):
        k = smooth((t - t0 - j * stagger) / 0.25)
        if k > 0:
            c.drawRRect(rrect(x, y + j * step, lw * lerp(0.6, 1, k), h, h / 2), paint(rgb, k))


def fit(s, kind, size, wmax):
    while tw(s, kind, size) > wmax and size > 8:
        size *= 0.95
    return size


# ---------------------------------------------------------------- F0: Claude -> Claude Code (right of the head)
FC_X, FC_Y, FC_W = 2560, 400, 1160


def f0_card(c, t):
    if not (F0_IN <= t < B1[0] + TIN):
        return
    h = lerp(640, 820, ease_in_out((t - F0_TAN + 0.1) / 0.45))

    def fn(cc):
        card(cc, FC_W, h)
        draw_sprite(cc, "claude", 150, 150, 150, shadow=False)
        text(cc, "Claude", 270, 198, "serif", 124, INK)
        # the thought line, dotted, down to Claude Code
        k = ease_in_out((t - F0_THINK) / 0.5)
        if k > 0:
            p = skia.Path()
            p.moveTo(150, 250)
            p.lineTo(150, 250 + 170 * k)
            pnt = stroke(MUTED, 12)
            pnt.setPathEffect(skia.DashPathEffect.Make([0.1, 30], 0))
            cc.drawPath(p, pnt)
        a, r, _ = enter(t, F0_CODE - 0.06, 0.6)
        if a > 0:
            cc_mark(cc, 150, 500 + r, 160, a)
            text(cc, "Claude Code", 270, 545 + r, "serif", 124, INK, a)
            ring_burst(cc, 150, 500, t, F0_RING, 90, 210, ACCENT, 0.45)
        a2, r2, s2 = enter(t, F0_TAN - 0.04, 0.55)
        if a2 > 0:
            lbl = "Claude'ni tanitgan"
            pw, ph = 56 + 72 + 26 + tw(lbl, "uisb", 62) + 60, 118
            py = 700 - ph / 2 + r2
            cc.drawRRect(rrect(70, py, pw, ph, ph / 2), paint(ACCENT, a2))
            star_glyph(cc, 70 + 56 + 36, py + ph / 2, 36, WHITE, a2)
            text(cc, lbl, 70 + 56 + 72 + 26, py + ph / 2 + 22, "uisb", 62, WHITE, a2)
    shown(c, t, F0_IN, None, FC_X, FC_Y, FC_W, h, fn)


# ---------------------------------------------------------------- B1a: after this video: Claude Code = a calculator
TW1 = (260, 560, 1500, 1150)
CALC = (2420, 470, 1000, 1330)
KEYS = [["7", "8", "9", "÷"], ["4", "5", "6", "×"], ["1", "2", "3", "−"], ["0", ".", "=", "+"]]
KEY_POS = {"2": (2, 1), "+": (3, 3), "=": (3, 2)}


def video_bar(c, t):
    a, r, _ = enter(t, P1_VID - 0.05, 0.55)
    if a <= 0:
        return
    w, h = 1560, 150
    x, y = 1920 - w / 2, 250 - h / 2 + r
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    soft_shadow(c, x, y, w, h, h / 2, a=0.12, sigma=26, dy=10)
    c.drawRRect(rrect(x, y, w, h, h / 2), paint(WHITE))
    c.drawRRect(rrect(x, y, w, h, h / 2), stroke(HAIR, 3))
    play_glyph(c, x + 100, y + h / 2, 64, INK)
    text(c, "Bu video", x + 165, y + h / 2 + 26, "uisb", 72, INK)
    tx0, tx1 = x + 520, x + w - 160
    ty = y + h / 2
    c.drawRRect(rrect(tx0, ty - 14, tx1 - tx0, 28, 14), paint(CREAM_2))
    k = ease_in_out((t - P1_VID_FILL[0]) / (P1_VID_FILL[1] - P1_VID_FILL[0]))
    if k > 0:
        c.drawRRect(rrect(tx0, ty - 14, max(28, (tx1 - tx0) * k), 28, 14), paint(ACCENT))
        c.drawCircle(tx0 + (tx1 - tx0) * k, ty, 26, paint(ACCENT))
    done_disc(c, x + w - 78, ty, 48, clamp((t - P1_VID_OK) / 0.3))
    if a < 0.999:
        c.restore()


def calc_display(t):
    s = ""
    for tk, key in CALC_KEYS:
        if t >= tk:
            s = "4" if key == "=" else (s + (f" {key} " if key in "+−×÷" else key))
    return s.strip() if s else "0"


def calculator(c, t):
    x, y, w, h = CALC
    soft_shadow(c, x, y, w, h, 80, a=0.22)
    c.drawRRect(rrect(x, y, w, h, 80), paint(CREAM))
    c.drawRRect(rrect(x, y, w, h, 80), stroke(HAIR, 4))
    c.drawRRect(rrect(x + 70, y + 70, w - 140, 290, 40), paint(WHITE))
    c.drawRRect(rrect(x + 70, y + 70, w - 140, 290, 40), stroke(HAIR, 3))
    rtext(c, calc_display(t), x + w - 130, y + 290, "bold", 150, INK)
    kw, kh, g = (w - 140 - 3 * 40) / 4, (h - 430 - 70 - 3 * 40) / 4, 40
    for ri, row in enumerate(KEYS):
        for ci, key in enumerate(row):
            kx, ky = x + 70 + ci * (kw + g), y + 430 + ri * (kh + g)
            press = max([bump(t, tk, 1, 0.24) for tk, kk in CALC_KEYS if KEY_POS.get(kk) == (ri, ci)] + [0])
            op = key in "÷×−+"
            base = ACCENT if key == "=" else (CREAM_2 if op else WHITE)
            fill = mix(base, PEACH if key != "=" else (190, 96, 66), press)
            c.save()
            c.translate(kx + kw / 2, ky + kh / 2)
            sc = 1 - 0.06 * press
            c.scale(sc, sc)
            c.drawRRect(rrect(-kw / 2, -kh / 2, kw, kh, 36), paint(fill))
            if key != "=":
                c.drawRRect(rrect(-kw / 2, -kh / 2, kw, kh, 36), stroke(HAIR, 3))
            ctext(c, key, 0, 30, "uisb", 84, WHITE if key == "=" else INK)
            c.restore()


def welcome_box(c, x, y, w, a=1.0, size=58):
    """Claude Code's welcome: an orange-edged box, ✻ Welcome to Claude Code!"""
    c.drawRRect(rrect(x, y, w, 230, 26), stroke(ACCENT, 5, a))
    text(c, "✻", x + 50, y + 110, "mono", size + 6, ACCENT, a)
    text(c, "Welcome to Claude Code!", x + 50 + size * 1.35, y + 108, "mono", size, CREAM, a)
    c.drawRRect(rrect(x + 50 + size * 1.35, y + 150, 560, 30, 15), paint(TERM_LINE, a))


def tw1_content(c, t):
    x, y, w, h = TW1
    term_window(c, x, y, w, h)
    term_prompt(c, x + 80, y + 250, typed_at("claude", t, P1_CC + 0.15, P1_CC + 0.55), t, P1_CC + 0.7, 80)
    wa = smooth((t - P1_CC - 0.65) / 0.3)
    if wa > 0:
        welcome_box(c, x + 70, y + 330 + (1 - ease_out_quart(wa)) * 30, w - 140, wa, 62)
    k = smooth((t - P1_REPLY) / 0.25)
    if k > 0:
        c.drawCircle(x + 110, y + 700, 22, paint(ACCENT, k))
    skel_lines(c, x + 160, y + 680, [980, 1120, 760, 900], P1_REPLY, t, step=105, h=42)


def s_calc(c, t):
    page(c)
    video_bar(c, t)
    x, y, w, h = TW1
    put_abs(c, t, P1_CC - 0.06, x + w / 2, y + h / 2, lambda cc: tw1_content(cc, t))
    x2, y2, w2, h2 = CALC
    put_abs(c, t, P1_CALC - 0.06, x2 + w2 / 2, y2 + h2 / 2, lambda cc: calculator(cc, t))
    k = clamp((t - P1_EQ) / 0.4)
    if k > 0:
        c.save()
        c.translate(2090, 1135)
        s = lerp(0.6, 1.0, ease_out_quart(k))
        c.scale(s, s)
        for dy in (-40, 40):
            c.drawRRect(rrect(-95, dy - 20, 190, 40, 20), paint(ACCENT, smooth(k * 2)))
        c.restore()
    done_disc(c, x + w - 30, y + 30, 64, clamp((t - P1_OK) / 0.3))
    done_disc(c, x2 + w2 - 30, y2 + 30, 64, clamp((t - P1_OK - 0.06) / 0.3))


# ---------------------------------------------------------------- B1b: the course: 0 -> Toʻliq, three columns, ✓ one by one
COLS_X, COL_Y, COL_W, COL_H = [330, 1430, 2530], 800, 980, 1180
ROW_Y0, ROW_STEP = 250, 168
COL_ROWS = [5, 3, 3]


def row_tick_t(ci, j):
    i = sum(COL_ROWS[:ci]) + j
    return P2_TICKS[0] + i * P2_TICKS[1]


def course_col(c, t, ci):
    x0 = COLS_X[ci]
    t_in = [P2_COL1, P2_COL2, P2_NEWS_IN][ci]
    title = ["Funksiyalari", "Ishlash yoʻllari", "Yangiliklari"][ci]
    ic = ["settings-2", "list", "calendar"][ci]

    def fn(cc):
        card(cc, COL_W, COL_H, fill=WHITE)
        icon(cc, ic, 110, 120, 96, ACCENT, sw=2.0)
        ta = 1.0 if ci < 2 else smooth((t - P2_NEWS) / 0.35)
        text(cc, title, 190, 150, "uisb", 80, INK, ta)
        cc.drawLine(70, 215, COL_W - 70, 215, stroke(HAIR, 3))
        for j in range(COL_ROWS[ci]):
            a, r, _ = enter(t, t_in + 0.12 + j * 0.09, 0.45)
            if a <= 0:
                continue
            ry = ROW_Y0 + j * ROW_STEP + r
            cc.drawRRect(rrect(70, ry, COL_W - 140, 130, 34), paint(CREAM, a))
            cc.drawRRect(rrect(70, ry, COL_W - 140, 130, 34), stroke(HAIR, 3, a))
            if ci == 1:
                cc.drawCircle(140, ry + 65, 38, paint(INK, a))
                ctext(cc, str(j + 1), 140, ry + 83, "uisb", 50, WHITE, a)
                cc.drawRRect(rrect(210, ry + 48, [420, 360, 480][j], 34, 17), paint(SKEL, a))
            elif ci == 2:
                k = clamp((t - P2_NEWS_TAGS - j * 0.12) / 0.3)
                if k > 0:
                    cc.save()
                    cc.translate(0, -(1 - ease_out_quart(k)) * 60)
                    pill(cc, 175, ry + 65, "Yangi", "uisb", 44, WHITE, ACCENT, pad=30, h=78, a=a * smooth(k * 2))
                    cc.restore()
                cc.drawRRect(rrect(270, ry + 48, [380, 450, 330][j], 34, 17), paint(SKEL, a))
            else:
                cc.drawRRect(rrect(110, ry + 35, 60, 60, 16), paint(PEACH, a))
                cc.drawRRect(rrect(200, ry + 48, [460, 380, 520, 340, 430][j], 34, 17), paint(SKEL, a))
            done_disc(cc, COL_W - 140, ry + 65, 38, clamp((t - row_tick_t(ci, j)) / 0.3))
    put_abs(c, t, t_in - 0.06, x0 + COL_W / 2, COL_Y + COL_H / 2, lambda cc: (cc.translate(x0, COL_Y), fn(cc)))


def s_course(c, t):
    page(c)

    def head(cc):
        cc_mark(cc, 420, 300, 170)
        text(cc, "Claude Code", 545, 352, "serif", 150, INK)
    put_abs(c, t, P2_HEAD - 0.06, 900, 300, head)
    # the bar: 0 ----- Toʻliq
    tx0, tx1, ty = 560, 2980, 600
    a, r, _ = enter(t, P2_FULL - 0.05, 0.5)
    if a > 0:
        c.drawRRect(rrect(tx0, ty - 30 + r, tx1 - tx0, 60, 30), paint(CREAM_2, a))
        c.drawRRect(rrect(tx0, ty - 30 + r, tx1 - tx0, 60, 30), stroke(HAIR, 3, a))
        k = ease_in_out((t - P2_FILL[0]) / (P2_FILL[1] - P2_FILL[0]))
        if k > 0:
            c.drawRRect(rrect(tx0, ty - 30, max(60, (tx1 - tx0) * k), 60, 30), paint(ACCENT))
        full = smooth((t - P2_FILL[1]) / 0.3)
        lbl = "Toʻliq"
        pw = tw(lbl, "uisb", 76) + 120 + (70 * full)
        px = 3040
        c.drawRRect(rrect(px, ty - 75 + r, pw, 150, 75), paint(mix(WHITE, ACCENT, full), a))
        c.drawRRect(rrect(px, ty - 75 + r, pw, 150, 75), stroke(ACCENT, 5, a))
        text(c, lbl, px + 60, ty + 27 + r, "uisb", 76, mix(ACCENT, WHITE, full), a)
        if full > 0:
            tick(c, px + pw - 80, ty + r, 44, WHITE, full)
    a0, r0, _ = enter(t, P2_ZERO - 0.05, 0.5)
    if a0 > 0:
        ctext(c, "0", 430, ty + 62 + r0, "serif", 180, INK, a0)
    for ci in range(3):
        course_col(c, t, ci)


# ---------------------------------------------------------------- B1c: a player, the "Garantiya" stamp, the playhead to the end
PL = (520, 250, 2800, 1575)


def playhead(t):
    if t < P3_PLAY:
        return 0.0
    if t < P3_END[0]:
        return 0.1 * (t - P3_PLAY) / (P3_END[0] - P3_PLAY)
    return lerp(0.1, 1.0, ease_in_out((t - P3_END[0]) / (P3_END[1] - P3_END[0])))


def stamp(c, t):
    k = clamp((t - P3_STAMP) / 0.22)
    if k <= 0:
        return
    s = lerp(1.6, 1.0, ease_in(k)) + bump(t, P3_STAMP + 0.22, 0.04, 0.2)
    c.save()
    c.translate(3140, 520)
    c.rotate(-12)
    c.scale(s, s)
    a = smooth(k * 2)
    c.drawCircle(0, 8, 270, paint((0, 0, 0), 0.2 * a, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 24)))
    c.drawCircle(0, 0, 270, paint(PEACH, a))
    c.drawCircle(0, 0, 252, stroke(ACCENT, 16, a))
    c.drawCircle(0, 0, 214, stroke(ACCENT, 5, a))
    tick(c, 0, -80, 70, ACCENT, a)
    ctext(c, "Garantiya", 0, 70, "uisb", 82, ACCENT, a)
    for dx in (-70, 0, 70):
        star_glyph(c, dx, 140, 18, ACCENT, a)
    c.restore()


def player(c, t):
    x, y, w, h = PL
    soft_shadow(c, x, y, w, h, 56, a=0.28, sigma=50, dy=24)
    c.drawRRect(rrect(x, y, w, h, 56), paint(TERM_BG))
    cc_mark(c, x + w / 2, y + 640, 380, shadow=False)
    ctext(c, "Claude Code", x + w / 2, y + 1060, "serif", 200, CREAM)
    by = y + h - 120
    bx0, bx1 = x + 250, x + w - 140
    if t < P3_PLAY:
        play_glyph(c, x + 130, by, 80, CREAM)
    else:
        pause_glyph(c, x + 130, by, 80, CREAM)
    c.drawRRect(rrect(bx0, by - 11, bx1 - bx0, 22, 11), paint((90, 88, 82)))
    p = playhead(t)
    if p > 0:
        c.drawRRect(rrect(bx0, by - 11, max(22, (bx1 - bx0) * p), 22, 11), paint(ACCENT))
    c.drawCircle(bx0 + (bx1 - bx0) * p, by, 32, paint(ACCENT))
    done_disc(c, bx1 + 10, by - 110, 64, clamp((t - P3_OK) / 0.3))


def s_watch(c, t):
    page(c)
    x, y, w, h = PL
    put_abs(c, t, PUSH3 + 0.1, x + w / 2, y + h / 2, lambda cc: player(cc, t))
    stamp(c, t)


# ---------------------------------------------------------------- F1: Oʻtgan darslar: Claude ✓ (right)
def f1_card(c, t):
    if not (F1_IN <= t < B2[0] + TIN):
        return

    def fn(cc):
        card(cc, FC_W, 430)
        text(cc, "Oʻtgan darslar", 70, 125, "uisb", 60, ACCENT)
        a, r, _ = enter(t, F1_CLAUDE - 0.06, 0.6)
        if a > 0:
            draw_sprite(cc, "claude", 140, 285 + r, 140, a, shadow=False)
            text(cc, "Claude", 240, 330 + r, "serif", 124, INK, a)
        done_disc(cc, FC_W - 95, 105, 56, clamp((t - F1_OK) / 0.3))
    shown(c, t, F1_IN, None, FC_X, FC_Y, FC_W, 430, fn)


# ---------------------------------------------------------------- B2a: inside Claude: six features, the lens, 6 / 6
BOX = (330, 230, 3180, 1730)
T1_W, T1_H, T1_Y = 900, 580, 540
T2_H, T2_Y = 400, 1270
T_XS = [480, 1500, 2520]
FEATS = [("Skills", "zap"), ("Plugins", "puzzle"), ("Connectors", "plug"),
         ("Projects", "folder"), ("Inkognito", "ghost"), ("Avtomatizatsiya", "timer")]


def tile_rect(i):
    if i < 3:
        return T_XS[i], T1_Y, T1_W, T1_H
    return T_XS[i - 3], T2_Y, T1_W, T2_H


def feat_icon(c, kind, cx, cy, s, rgb):
    if kind == "puzzle":
        puzzle_glyph(c, cx, cy, s, rgb)
    elif kind == "plug":
        plug_icon(c, cx, cy + s * 0.06, s * 0.92, rgb)
    else:
        icon(c, kind, cx, cy, s, rgb, sw=1.9)


def lens_at(i):
    """the lens over tile i's icon: (x, y, size) of the Lucide search icon whose ring frames that icon"""
    x, y, w, h = tile_rect(i)
    cx, cy, size = (x + w / 2, y + 250, 380) if i < 3 else (x + 160, y + h / 2, 270)
    return cx + size / 24, cy + size / 24, size


def lens_xy(t):
    pts, sz = [], []
    for i, tl in enumerate(LENS_T):
        lx, ly, s = lens_at(i)
        pts += [(tl - 0.12 if i else tl, lx, ly), (tl + 0.08, lx, ly)]
        sz += [(tl - 0.12 if i else tl, s, 0), (tl + 0.08, s, 0)]
    x, y = glide(t, pts, arc=0.05)
    return x, y, glide(t, sz, arc=0.0)[0]


def s_inside(c, t):
    page(c)
    bx, by, bw, bh = BOX
    n_done = sum(1 for tl in LENS_T if t >= tl + 0.12)

    def box(cc):
        cc.translate(bx, by)
        card(cc, bw, bh, r=70)
        draw_sprite(cc, "claude", 150, 150, 150, shadow=False)
        text(cc, "Claude", 260, 205, "serif", 150, INK)
        ka = smooth((t - LENS_T[0]) / 0.3)
        if ka > 0:
            s = 1 + max([bump(t, tl + 0.12, 0.12, 0.25) for tl in LENS_T] + [0])
            cc.save()
            cc.translate(bw - 300, 150)
            cc.scale(s, s)
            done = smooth((t - LENS_T[-1] - 0.12) / 0.3)
            pill(cc, 0, 0, f"{n_done} / 6", "uisb", 72, mix(INK, WHITE, done), mix(WHITE, GREEN, done), pad=60, h=140,
                 a=ka, border=mix(HAIR, GREEN, done))
            cc.restore()
    put_abs(c, t, P4_BOX - 0.06, bx + bw / 2, by + bh / 2, box)
    # dashed slots for the first row
    for i in range(3):
        a, r, _ = enter(t, P4_SLOTS + i * 0.08, 0.45)
        x, y, w, h = tile_rect(i)
        fill = smooth((t - P4_TILES[i] + 0.06) / 0.3)
        if a > 0 and fill < 1:
            dashed_rrect(c, x, y + r, w, h, 60, MUTED, 6, a * (1 - fill))
    for i, (label, kind) in enumerate(FEATS):
        t0 = P4_TILES[i] if i < 3 else P4_ROW2 + (i - 3) * 0.18
        x, y, w, h = tile_rect(i)
        lit = max([show_k(t, tl - 0.1, tl + 0.12, 0.12, 0.15) for j, tl in enumerate(LENS_T) if j == i] + [0])
        done = clamp((t - LENS_T[i] - 0.12) / 0.3)

        def fn(cc, i=i, label=label, kind=kind, w=w, h=h, lit=lit, done=done):
            soft_shadow(cc, 0, 0, w, h, 60, a=0.14, sigma=30, dy=14)
            cc.drawRRect(rrect(0, 0, w, h, 60), paint(mix(mix(WHITE, PEACH, lit * 0.7), (236, 246, 239), done * 0.6)))
            cc.drawRRect(rrect(0, 0, w, h, 60), stroke(mix(mix(HAIR, ACCENT, lit), GREEN, done * 0.8), 4 + 3 * lit))
            if i < 3:
                feat_icon(cc, kind, w / 2, 250, 230, ACCENT)
                ctext(cc, label, w / 2, 470, "uisb", 100, INK)
            else:
                feat_icon(cc, kind, 160, h / 2, 150, GREY if done < 1 else INK)
                size = fit(label, "uisb", 84, w - 330)
                text(cc, label, 270, h / 2 + size * 0.36, "uisb", size, INK)
            done_disc(cc, w - 70, 70, 52, done)
        put_abs(c, t, t0 - 0.06, x + w / 2, y + h / 2, lambda cc, fn=fn, x=x, y=y: (cc.translate(x, y), fn(cc)))
        # the orange "?" on each "nima"
        if i < 3:
            dq = t - P4_Q[i]
            qa = smooth(dq / 0.2) * (1 - smooth((dq - 0.75) / 0.3))
            if qa > 0.002:
                c.save()
                c.translate(x + w - 90, y + 90)
                c.rotate(math.sin(dq * 14) * 12 * math.exp(-dq * 4))
                s = lerp(1.3, 1.0, ease_out_quart(clamp(dq / 0.3)))
                c.scale(s, s)
                c.drawCircle(0, 0, 74, paint(ACCENT, qa))
                ctext(c, "?", 0, 40, "serif", 112, WHITE, qa)
                c.restore()
    # the lens
    la = smooth((t - LENS_T[0] + 0.25) / 0.25) * (1 - smooth((t - LENS_T[-1] - 0.25) / 0.3))
    if la > 0.002:
        lx, ly, ls = lens_xy(t)
        icon(c, "search", lx, ly, ls, WHITE, la, sw=3.6)          # a white halo under the ring and handle
        icon(c, "search", lx, ly, ls, ACCENT, la, sw=2.2)


# ---------------------------------------------------------------- B2b: "Claude" + one more term: "Code"; the staircase of lessons
T_SIZE, T_SPR, T_GAP, T_SP = 380, 300, 60, 110
T_BASE = 1250


def title_layout(t):
    wc, wk = tw("Claude", "serif", T_SIZE), tw("Code", "serif", T_SIZE)
    ta = T_SPR + T_GAP + wc
    tb = ta + T_SP + wk
    left = lerp(1920 - ta / 2, 1920 - tb / 2, ease_in_out((t - P5_SLOT) / 0.6))
    return left, wc, wk


def title_group(c, t):
    left, wc, wk = title_layout(t)
    a, r, _ = enter(t, P5_CLAUDE - 0.06, 0.6)
    if a <= 0:
        return
    draw_sprite(c, "claude", left + T_SPR / 2, T_BASE - 135 + r, T_SPR, a, shadow=False)
    text(c, "Claude", left + T_SPR + T_GAP, T_BASE + r, "serif", T_SIZE, INK, a)
    sx = left + T_SPR + T_GAP + wc + T_SP - 50
    sw_, sy, sh = wk + 100, T_BASE - 330, 450
    sa, sr, _ = enter(t, P5_SLOT + 0.1, 0.5)
    code = clamp((t - P5_CODE) / 0.4)
    if sa > 0 and code < 1:
        dashed_rrect(c, sx, sy + sr, sw_, sh, 60, mix(MUTED, ACCENT, smooth((t - P5_PLUS) / 0.3)), 7, sa * (1 - smooth(code * 2)))
        pa = sa * (1 - smooth(code * 3))
        ps = 1 + bump(t, P5_PLUS, 0.3, 0.3)
        c.save()
        c.translate(sx + sw_ / 2, sy + sh / 2 + sr)
        c.scale(ps, ps)
        ctext(c, "+", 0, 70, "serif", 220, mix(MUTED, ACCENT, smooth((t - P5_PLUS) / 0.3)), pa)
        c.restore()
    if code > 0:
        dy = -(1 - ease_out_quart(code)) * 240
        text(c, "Code", sx + 50, T_BASE + dy, "serif", T_SIZE, ACCENT, smooth(code * 2))


STEPS = [(360 + i * 800, 760 + i * 300) for i in range(4)]
STEP_W, STEP_H = 760, 280


def s_term(c, t):
    page(c)
    pa, pr, _ = enter(t, P5_PILL - 0.05, 0.5)
    pa *= 1 - smooth((t - P5_UP) / 0.35)
    if pa > 0.002:
        w = tw("Bugungi dars", "uisb", 72) + 180
        c.drawRRect(rrect(1920 - w / 2, 300 - 70 + pr, w, 140, 70), paint(PEACH, pa))
        c.drawCircle(1920 - w / 2 + 70, 300 + pr, 16, paint(ACCENT, pa))
        text(c, "Bugungi dars", 1920 - w / 2 + 110, 300 + 26 + pr, "uisb", 72, ACCENT, pa)
    # the title glides up and shrinks
    k = ease_in_out((t - P5_UP) / 0.8)
    s = lerp(1.0, 0.42, k)
    c.save()
    c.translate(1920, lerp(1100, 380, k))
    c.scale(s, s)
    c.translate(-1920, -1100)
    title_group(c, t)
    c.restore()
    # the staircase
    for i, (x, y) in enumerate(STEPS):
        t0 = P5_TODAY if i == 0 else P5_NEXT + (i - 1) * 0.12
        a, r, _ = enter(t, t0 - 0.06, 0.5)
        if a <= 0:
            continue
        mk = clamp((t - P5_MARKS - i * 0.1) / 0.4)
        lx = x + 70 + 170 * ease_out_quart(mk)
        if i == 0:
            soft_shadow(c, x, y + r, STEP_W, STEP_H, 50, a=0.14 * a, sigma=30, dy=12)
            c.drawRRect(rrect(x, y + r, STEP_W, STEP_H, 50), paint(PEACH, a))
            c.drawRRect(rrect(x, y + r, STEP_W, STEP_H, 50), stroke(ACCENT, 6, a))
            text(c, "Bugun", lx, y + r + STEP_H / 2 + 32, "uisb", 88, ACCENT, a)
        else:
            dashed_rrect(c, x, y + r, STEP_W, STEP_H, 50, MUTED, 6, a)
            c.drawRRect(rrect(lx, y + r + STEP_H / 2 - 20, 300 - 120 * ease_out_quart(mk), 40, 20), paint(SKEL, a))
        if mk > 0:
            cc_mark(c, x + 120, y + r + STEP_H / 2, 140 * lerp(0.6, 1, ease_out_quart(mk)), smooth(mk * 2))
    la, lr, _ = enter(t, P5_NEXT + 0.1, 0.5)
    if la > 0:
        text(c, "Keyingi darslar", STEPS[1][0] + 20, STEPS[1][1] - 50 + lr, "uisb", 66, GREY, la)
    # "koʻproq ichiga kirib": an arrow down along the steps' outer corners (it never crosses a step)
    x0, y0 = STEPS[0][0] + STEP_W + 30, STEPS[0][1] - 40
    x1, y1 = STEPS[3][0] + STEP_W + 30, STEPS[3][1] - 40
    arrow(c, x0, y0, x1, y1, ease_in_out((t - P5_DEEP[0]) / (P5_DEEP[1] - P5_DEEP[0])), ACCENT, 14, head=46)


# ---------------------------------------------------------------- F2: "Code deganda": Dasturlash, IT; Kursimizda: "Kod yozish" struck (left)
FL_X, FL_Y, FL_W, FL_H = 160, 400, 1200, 780


def f2_card(c, t):
    if not (F2_IN <= t < B3[0] + TIN):
        return

    def fn(cc):
        card(cc, FL_W, FL_H)
        code_glyph(cc, 120, 112, 90, ACCENT)
        text(cc, "Code deganda", 200, 136, "uisb", 66, GREY)
        x = 70
        for j, (lbl, ic, t0) in enumerate([("Dasturlash", "square-terminal", F2_DEV), ("IT", "monitor", F2_IT)]):
            a, r, _ = enter(t, t0 - 0.05, 0.5)
            wch = tw(lbl, "uisb", 70) + 70 * 1.4 + 70 * 1.25
            if a > 0:
                chip(cc, x + wch / 2, 300 + r, lbl, 70, INK, WHITE, ic, a)
            x += wch + 40
        cc.drawLine(70, 440, FL_W - 70, 440, stroke(HAIR, 3))
        a, r, _ = enter(t, F2_KURS - 0.05, 0.5)
        if a > 0:
            icon(cc, "graduation-cap", 115, 528 + r, 76, GREY, a, sw=2.0)
            text(cc, "Kursimizda", 175, 552 + r, "uisb", 62, GREY, a)
        a, r, _ = enter(t, F2_KOD - 0.05, 0.5)
        if a > 0:
            k = clamp((t - F2_NO) / 0.22)
            dim = 1 - 0.45 * smooth((t - F2_NO - 0.15) / 0.3)
            wch = tw("Kod yozish", "uisb", 72) + 72 * 2.65
            chip(cc, 70 + wch / 2, 680 + r, "Kod yozish", 72, INK, WHITE, "square-terminal", a * dim)
            strike(cc, 50, 70 + wch + 20, 680, k, 14)
            x_disc(cc, 70 + wch + 110, 680, 52, clamp((t - F2_NO - 0.1) / 0.3))
    shown(c, t, F2_IN, None, FL_X, FL_Y, FL_W, FL_H, fn)


# ---------------------------------------------------------------- B3a: Claude writes the code; you prompt it
CODE_WIN = (1480, 300, 2150, 1580)
_rng = np.random.default_rng(11)
CODE_LINES = []
for _i in range(12):
    ind = [0, 1, 1, 2, 2, 1, 0, 0, 1, 2, 1, 0][_i]
    segs = [(int(_rng.integers(90, 300)), int(_rng.integers(0, 5))) for _ in range(int(_rng.integers(2, 5)))]
    CODE_LINES.append((ind, segs))
CODE_TOTAL = sum(sum(w for w, _ in s) for _, s in CODE_LINES)


def code_body(c, t, p, w, cursor=True, ok=0.0, grey=0.0):
    """the code lines inside a window whose content area starts at (0, 0) in local units; p = 0..1 written"""
    written = p * CODE_TOTAL
    acc = 0
    cur = None
    for i, (ind, segs) in enumerate(CODE_LINES):
        y = 200 + i * 92
        lw = sum(sw for sw, _ in segs)
        if written <= acc:
            break
        text(c, f"{i + 1:>2}", 40, y + 30, "mono", 46, TERM_DIM)
        x = 170 + ind * 80
        left = written - acc
        for sw, ci in segs:
            if left <= 0:
                break
            ww = min(sw, left)
            col_ = mix(SYN[ci], GREEN, ok * 0.0)
            c.drawRRect(rrect(x, y, max(ww - 24, 8), 38, 19), paint(mix(col_, (90, 88, 82), grey)))
            x += sw
            left -= sw
        if written < acc + lw:
            cur = (x - 6, y - 10)
        acc += lw
    if ok > 0:
        for i in range(len(CODE_LINES)):
            done_disc(c, w - 90, 200 + i * 92 + 19, 26, clamp(ok * 3 - i * 0.12))
    return cur


def code_window(c, t, p, x, y, s=1.0, cursor=True, ok=0.0, grey=0.0, prompt=0.0):
    w, h = CODE_WIN[2], CODE_WIN[3]
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    term_window(c, 0, 0, w, h)
    cur = code_body(c, t, p, w, cursor, ok, grey)
    # the input line at the bottom
    iy = h - 190
    c.drawRRect(rrect(50, iy, w - 100, 130, 30), stroke(mix((90, 88, 82), ACCENT, prompt), 4 + 2 * prompt))
    text(c, ">", 90, iy + 88, "mono", 62, ACCENT)
    if prompt > 0:
        c.drawRRect(rrect(160, iy + 47, (w - 400) * smooth(prompt), 36, 18), paint((120, 116, 108), smooth(prompt)))
    if cursor and cur is not None:
        cl_cursor(c, cur[0], cur[1], 1.0, 1.0, True, ACCENT, 5.2)
    c.restore()


def write_p(t):
    return clamp((t - P6_WRITE[0]) / (P6_WRITE[1] - P6_WRITE[0]))


def siz_tile(c, s=800):
    role_tile(c, s, "Siz", "user")


def prompt_bubble(c, cx, cy, w, a=1.0):
    h = w * 0.34
    soft_shadow(c, cx - w / 2, cy - h / 2, w, h, h * 0.3, a=0.18 * a, sigma=24, dy=10)
    c.drawRRect(rrect(cx - w / 2, cy - h / 2, w, h, h * 0.3), paint(CREAM_2, a))
    c.drawRRect(rrect(cx - w / 2, cy - h / 2, w, h, h * 0.3), stroke(HAIR, 3, a))
    for j, f in enumerate((0.72, 0.5)):
        c.drawRRect(rrect(cx - w * 0.38, cy - h * 0.2 + j * h * 0.34, w * f, h * 0.13, h * 0.065), paint(GREY, a))


SIZ_XY = (760, 900)


def s_writes(c, t):
    page(c)
    x, y, w, h = CODE_WIN
    prompt = smooth((t - P6_PROMPT - 0.45) / 0.25)
    ok = clamp((t - P6_OK) / 0.6)
    put_abs(c, t, P6_WIN - 0.06, x + w / 2, y + h / 2,
            lambda cc: code_window(cc, t, write_p(t), x, y, 1.0, t < P6_WRITE[1] + 0.3, ok, 0.0, prompt))
    put(c, t, P6_SIZ - 0.06, SIZ_XY[0], SIZ_XY[1], lambda cc: siz_tile(cc))
    # the prompt: next to Siz, then into the input line
    ba = smooth((t - P6_PROMPT + 0.3) / 0.25)
    if ba > 0 and t < P6_PROMPT + 0.5:
        if t < P6_PROMPT:
            prompt_bubble(c, SIZ_XY[0], SIZ_XY[1] + 700, 560, ba)
        else:
            fly(c, t, P6_PROMPT, 0.5, (SIZ_XY[0], SIZ_XY[1] + 700), (x + w / 2, y + h - 125), 560, 420,
                lambda cc, fx, fy, fw: prompt_bubble(cc, fx, fy, fw), arc=160)
    if ok > 0:
        a, r, _ = enter(t, P6_OK + 0.1, 0.5)
        chip(c, x + w / 2, y + h + 120 + r, "Toʻgʻri", 72, GREEN, (236, 246, 239), "check", a, border=GREEN)
    a, r, _ = enter(t, P6_LEARN - 0.05, 0.5)
    if a > 0:
        chip(c, SIZ_XY[0], SIZ_XY[1] + 700 + r, "Oʻrganamiz", 76, INK, WHITE, "graduation-cap", a)


# ---------------------------------------------------------------- B3b: the code builds an Agent and a personal assistant
CW2 = (230, 560, 0.66)
AG = (2050, 300, 1530, 700)
AS = (2050, 1160, 1530, 700)
_brng = np.random.default_rng(5)
BLOCKS = [(float(_brng.uniform(0.15, 0.85)), float(_brng.uniform(0.2, 0.8)), int(_brng.integers(0, 5)),
           float(_brng.uniform(0.0, 0.25))) for _ in range(10)]


def build_card(c, t, rect, t0, t_ok, label, draw_icon, dash_t):
    """a dashed slot with a grey "?" from dash_t ("oʻzimizning"); code blocks fly in at t0 and the card resolves"""
    x, y, w, h = rect
    da, dr, _ = enter(t, dash_t, 0.5)
    if da <= 0:
        return
    k = clamp((t - t0 - 0.35) / 0.35)          # the card resolves once the blocks land
    if k < 1:
        dashed_rrect(c, x, y + dr, w, h, 60, MUTED, 6, da * (1 - k))
        ctext(c, "?", x + w / 2, y + h / 2 + 70 + dr, "serif", 200, MUTED, da * (1 - smooth(k * 3)))
    if k > 0:
        c.save()
        c.translate(x + w / 2, y + h / 2)
        s = lerp(0.96, 1.0, ease_out_quart(k))
        c.scale(s, s)
        c.translate(-w / 2, -h / 2)
        c.saveLayerAlpha(None, int(255 * smooth(k)))
        soft_shadow(c, 0, 0, w, h, 60, a=0.16, sigma=36, dy=16)
        c.drawRRect(rrect(0, 0, w, h, 60), paint(WHITE))
        c.drawRRect(rrect(0, 0, w, h, 60), stroke(HAIR, 3))
        draw_icon(c, 260, h / 2)
        size = fit(label, "serif", 170, w - 540)
        text(c, label, 470, h / 2 + size * 0.34, "serif", size, INK)
        done_disc(c, w - 80, 80, 60, clamp((t - t_ok) / 0.3))
        c.restore()
        c.restore()
    # code blocks flying from the code window into the card
    cx0, cy0 = CW2[0] + CODE_WIN[2] * CW2[2] * 0.5, CW2[1] + CODE_WIN[3] * CW2[2] * 0.4
    for j, (fx, fy, ci, dl) in enumerate(BLOCKS):
        kb = clamp((t - t0 - dl * 0.6) / 0.4)
        if kb <= 0 or kb >= 1:
            continue
        e = ease_in_out(kb)
        bx = lerp(cx0 + (fx - 0.5) * 600, x + fx * w, e)
        by = lerp(cy0 + (fy - 0.5) * 400, y + fy * h, e) - math.sin(math.pi * e) * 160
        c.drawRRect(rrect(bx - 80, by - 20, 160, 40, 20), paint(SYN[ci], 1 - smooth((kb - 0.8) / 0.2)))


def bot_draw(c, cx, cy):
    icon(c, "bot", cx, cy, 300, ACCENT, sw=1.9)


def assist_draw(c, cx, cy):
    icon(c, "user", cx - 10, cy + 10, 250, ACCENT, sw=1.9)
    icon(c, "sparkles", cx + 105, cy - 95, 120, ACCENT, sw=2.0)


def s_agents(c, t):
    page(c)
    gx = smooth((t - P7_GREY) / 0.4)
    x, y, s = CW2
    code_window(c, t, 1.0, x, y, s, False, 0.0, gx * 0.85, 1.0)
    if gx > 0:
        w, h = CODE_WIN[2] * s, CODE_WIN[3] * s
        c.drawRRect(rrect(x, y, w, h, 40 * s), paint(PAGE, 0.45 * gx))
        dq = t - P7_GREY
        c.save()
        c.translate(x + w / 2, y + h / 2)
        c.rotate(math.sin(dq * 12) * 10 * math.exp(-dq * 4))
        sc = lerp(1.3, 1.0, ease_out_quart(clamp(dq / 0.3)))
        c.scale(sc, sc)
        c.drawCircle(0, 0, 150, paint(GREY, gx))
        ctext(c, "?", 0, 80, "serif", 230, WHITE, gx)
        c.restore()
    build_card(c, t, AG, P7_AGENT, P7_AGENT_OK, "Agent", bot_draw, P7_SLOT1)
    build_card(c, t, AS, P7_ASSIST, P7_ASSIST_OK, "Shaxsiy assistent", assist_draw, P7_SLOT2)


# ---------------------------------------------------------------- F3: Kodni tushunish struck, Oddiy, Darslarni kuzating -> Hammasini tushunasiz (right)
def f3_card(c, t):
    if not (F3_IN <= t < B4[0] + TIN):
        return
    rows = [(F3_ODDIY, "Oddiy", "sparkles", GREEN, (236, 246, 239), GREEN),
            (F3_DARS, "Darslarni kuzating", "book-open", INK, WHITE, HAIR),
            (F3_OK, "Hammasini tushunasiz", "check", GREEN, (236, 246, 239), GREEN)]
    n = sum(ease_in_out((t - t0 + 0.15) / 0.4) for t0, *_ in rows)
    h = 300 + 200 * n                          # the card grows a row at a time

    def fn(cc):
        card(cc, FC_W, h)
        k = clamp((t - F3_STRIKE) / 0.22)
        dim = 1 - 0.45 * smooth((t - F3_STRIKE - 0.15) / 0.3)
        wch = tw("Kodni tushunish", "uisb", 80) + 80 * 2.65
        chip(cc, 70 + wch / 2, 150, "Kodni tushunish", 80, INK, WHITE, "square-terminal", dim)
        strike(cc, 50, 70 + wch + 20, 150, k, 16)
        x_disc(cc, 70 + wch + 120, 150, 56, clamp((t - F3_STRIKE - 0.1) / 0.3))
        for j, (t0, lbl, ic, fg, bg, bd) in enumerate(rows):
            a, r, _ = enter(t, t0 - 0.05, 0.5)
            if a > 0:
                wch = tw(lbl, "uisb", 80) + 80 * 2.65
                chip(cc, 70 + wch / 2, 350 + j * 200 + r, lbl, 80, fg, bg, ic, a, border=bd)
    shown(c, t, F3_IN, None, FC_X, FC_Y, FC_W, h, fn)


# ---------------------------------------------------------------- B4a: the chapter move: 3 ways
ROWS_X, ROWS_W, ROW_YS, ROW_H = 1560, 2000, [620, 1080, 1540], 380
WAYS = ["Claude ilovasi", "Terminal (CLI)", "IDE extension"]


def way_icon(c, i, cx, cy, s):
    if i == 0:
        draw_sprite(c, "claude", cx, cy, s, shadow=False)
    elif i == 1:
        cc_mark(c, cx, cy, s * 0.92, badge_=False)
    else:
        draw_sprite(c, "vscode", cx, cy, s * 0.9, shadow=False)


def way_row(c, i, x, y, w, h, filled, lit=0.0, done=0.0, num_lit=0.0, a=1.0):
    """one way's row; filled 0..1 turns the dashed slot into a white card with its icon and name"""
    if a <= 0.002:
        return
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    if filled < 1:
        dashed_rrect(c, x, y, w, h, 70, MUTED, 6, 1 - filled)
        ctext(c, "?", x + w / 2 + 60, y + h / 2 + 50, "serif", 150, MUTED, 1 - filled)
    if filled > 0:
        soft_shadow(c, x, y, w, h, 70, a=0.14 * filled, sigma=32, dy=14)
        c.drawRRect(rrect(x, y, w, h, 70), paint(mix(mix(WHITE, PEACH, lit * 0.6), (236, 246, 239), done * 0.6), filled))
        c.drawRRect(rrect(x, y, w, h, 70), stroke(mix(mix(HAIR, ACCENT, lit), GREEN, done), 4 + 3 * lit, filled))
        way_icon(c, i, x + 330, y + h / 2, h * 0.55)
        size = fit(WAYS[i], "uisb", 110, w - 560)
        text(c, WAYS[i], x + 480, y + h / 2 + size * 0.36, "uisb", size, INK, filled)
    nl = max(num_lit, filled * 0.0)
    c.drawCircle(x + 130, y + h / 2, 74, paint(mix(WHITE, ACCENT, nl)))
    c.drawCircle(x + 130, y + h / 2, 74, stroke(mix(MUTED, ACCENT, nl), 5))
    ctext(c, str(i + 1), x + 130, y + h / 2 + 34, "uisb", 96, mix(GREY, WHITE, nl))
    done_disc(c, x + w - 80, y + 80, 56, done)
    if a < 0.999:
        c.restore()


def s_ways(c, t):
    page(c)
    a, r, _ = enter(t, P8_LABEL - 0.05, 0.55)
    if a > 0:
        text(c, "Claude Code'ni ishlatish", ROWS_X, 440 + r, "uisb", 100, ACCENT, a)
    na, nr, ns = enter(t, P8_NUM - 0.06, 0.55)
    if na > 0:
        g = ease_in_out((t - P8_GLIDE) / 0.7)
        size = lerp(1500, 1150, g) * lerp(0.85, 1.0, ease_out_quart((t - P8_NUM + 0.06) / 0.55))
        cx = lerp(1920, 760, g)
        base = lerp(1650, 1560, g) + nr
        ctext(c, "3", cx, base, "serif", size, ACCENT, na)
    for i in range(3):
        ra, rr, _ = enter(t, P8_ROWS[i] - 0.05, 0.5)
        if ra <= 0:
            continue
        filled = smooth((t - P8_APP) / 0.35) if i == 0 else 0.0
        lit = smooth((t - P8_FIRST) / 0.3) if i == 0 else 0.0
        way_row(c, i, ROWS_X, ROW_YS[i] + rr, ROWS_W, ROW_H, filled, lit, 0.0, lit, ra)


# ---------------------------------------------------------------- the navigator over B4's detail pages
NAV_W, NAV_H, NAV_G, NAV_Y = 760, 150, 50, 80
NAV_LIT = [(P8_APP, P9_OK), (P10_TERM, PUSH11 + 0.3), (P11_IDE, 999)]


def nav_overlay(c, t):
    a = smooth((t - PUSH9) / 0.5) * (1 - smooth((t - PUSH12) / 0.4))
    if a <= 0.002:
        return
    x0 = 1920 - (3 * NAV_W + 2 * NAV_G) / 2
    c.saveLayerAlpha(None, int(255 * a))
    for i in range(3):
        x = x0 + i * (NAV_W + NAV_G)
        t_fill = [P8_APP, P10_TERM, P11_IDE][i]
        filled = smooth((t - t_fill) / 0.3)
        lit = show_k(t, NAV_LIT[i][0], NAV_LIT[i][1], 0.3, 0.3)
        done = smooth((t - P9_OK) / 0.3) if i == 0 else 0.0
        if filled < 1:
            dashed_rrect(c, x, NAV_Y, NAV_W, NAV_H, 40, MUTED, 5, 1 - filled)
            ctext(c, "?", x + NAV_W / 2 + 40, NAV_Y + NAV_H / 2 + 34, "serif", 100, MUTED, 1 - filled)
        if filled > 0:
            soft_shadow(c, x, NAV_Y, NAV_W, NAV_H, 40, a=0.12 * filled, sigma=24, dy=10)
            c.drawRRect(rrect(x, NAV_Y, NAV_W, NAV_H, 40), paint(mix(mix(WHITE, PEACH, lit * 0.7), (236, 246, 239), done * 0.6), filled))
            c.drawRRect(rrect(x, NAV_Y, NAV_W, NAV_H, 40), stroke(mix(mix(HAIR, ACCENT, lit), GREEN, done), 3 + 3 * lit, filled))
            size = fit(WAYS[i], "uisb", 60, NAV_W - 190)
            text(c, WAYS[i], x + 150, NAV_Y + NAV_H / 2 + size * 0.36, "uisb", size, INK, filled)
        nl = lit if done < 0.5 else 0.0
        c.drawCircle(x + 80, NAV_Y + NAV_H / 2, 44, paint(mix(mix(WHITE, ACCENT, nl), GREEN, done)))
        c.drawCircle(x + 80, NAV_Y + NAV_H / 2, 44, stroke(mix(mix(MUTED, ACCENT, nl), GREEN, done), 4))
        if done > 0.5:
            tick(c, x + 80, NAV_Y + NAV_H / 2, 44, WHITE)
        else:
            ctext(c, str(i + 1), x + 80, NAV_Y + NAV_H / 2 + 20, "uisb", 56, mix(GREY, WHITE, nl))
        if i > 0:
            ring_burst(c, x + 80, NAV_Y + NAV_H / 2, t, P10_TWO + (i - 1) * 0.12, 50, 130, ACCENT, 0.45)
    c.restore()


# ---------------------------------------------------------------- B4b: the Claude app: download, the Code button, Claude Code opens
APPW = (330, 320, 3180, 1720)
D_BG, D_SIDE, D_BAR, D_COMP, D_SKEL = (38, 38, 36), (31, 31, 30), (31, 31, 31), (48, 48, 46), (66, 66, 63)
SW_BG, SW_SEL, SW_ICON, SW_ICON_SEL = (42, 42, 42), (64, 64, 64), (183, 183, 183), (242, 242, 242)
SW_X, SW_Y, SW_BW, SW_BH = APPW[0] + 46, APPW[1] + 22, 156, 104     # the switch (the user's screenshot, x3)
ICON_C = (1920, 1130)


def code_btn_xy():
    return SW_X + 12 + SW_BW * 1.5 + 8, SW_Y + 12 + SW_BH / 2


def mode_switch(c, x, y, sel, code_lit=0.0, s=1.0):
    """the user's Chat / Code switch: a dark pill, the selected button lighter; sel 0 = chat, 1 = code"""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    pw, ph = 2 * SW_BW + 32, SW_BH + 24
    c.drawRRect(rrect(0, 0, pw, ph, 30), paint(SW_BG))
    bx = 12 + lerp(0, SW_BW + 8, ease_in_out(sel))
    c.drawRRect(rrect(bx, 12, SW_BW, SW_BH, 24), paint(SW_SEL))
    icon(c, "message-circle", 12 + SW_BW / 2, 12 + SW_BH / 2, 58, mix(SW_ICON_SEL, SW_ICON, sel), sw=2.0)
    c.drawCircle(12 + SW_BW / 2 + 16, 12 + SW_BH / 2 + 14, 9, stroke(mix(SW_ICON_SEL, SW_ICON, sel), 4))
    code_glyph(c, 12 + SW_BW * 1.5 + 8, 12 + SW_BH / 2, 62, mix(mix(SW_ICON, SW_ICON_SEL, sel), ACCENT, code_lit))
    c.restore()


def app_window(c, t, sel, code_view, code_lit=0.0):
    x, y, w, h = APPW
    soft_shadow(c, x, y, w, h, 40, a=0.3, sigma=50, dy=24)
    c.drawRRect(rrect(x, y, w, h, 40), paint(D_BG))
    c.save()
    c.clipRRect(rrect(x, y, w, h, 40), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 150), paint(D_BAR))
    c.drawRect(skia.Rect.MakeXYWH(x, y + 150, 560, h - 150), paint(D_SIDE))
    c.restore()
    for j, gl in enumerate(("min", "max", "x")):
        gx = x + w - 90 - j * 120
        if gl == "x":
            c.drawLine(gx - 18, y + 57, gx + 18, y + 93, stroke(SW_ICON, 5))
            c.drawLine(gx + 18, y + 57, gx - 18, y + 93, stroke(SW_ICON, 5))
        elif gl == "max":
            c.drawRect(skia.Rect.MakeXYWH(gx - 18, y + 57, 36, 36), stroke(SW_ICON, 5))
        else:
            c.drawLine(gx - 18, y + 75, gx + 18, y + 75, stroke(SW_ICON, 5))
    mode_switch(c, SW_X, SW_Y, sel, code_lit)
    # the sidebar
    c.drawCircle(x + 110, y + 250, 40, paint(ACCENT))
    c.drawLine(x + 92, y + 250, x + 128, y + 250, stroke(WHITE, 7))
    c.drawLine(x + 110, y + 232, x + 110, y + 268, stroke(WHITE, 7))
    c.drawRRect(rrect(x + 180, y + 233, 220, 34, 17), paint(D_SKEL))
    for j, lw in enumerate([320, 260, 360, 240, 300, 280, 220]):
        c.drawRRect(rrect(x + 70, y + 400 + j * 110, lw, 32, 16), paint(D_SKEL))
    mx = x + 560 + (w - 560) / 2
    # chat view
    if code_view < 1:
        a = 1 - code_view
        draw_sprite(c, "claude", mx - 380, y + 640, 120, a, shadow=False)
        c.drawRRect(rrect(mx - 290, y + 615, 680, 54, 27), paint(D_SKEL, a))
        cw = 1700
        c.drawRRect(rrect(mx - cw / 2, y + 820, cw, 300, 44), paint(D_COMP, a))
        c.drawRRect(rrect(mx - cw / 2 + 70, y + 900, 600, 40, 20), paint(D_SKEL, a))
        c.drawRRect(rrect(mx + cw / 2 - 150, y + 1020, 100, 100, 26), paint(ACCENT, a * 0.6))
    if code_view > 0:
        a = code_view
        r_ = (1 - ease_out_quart(code_view)) * 40
        cc_mark(c, mx, y + 560 + r_, 260, a)
        ctext(c, "Claude Code", mx, y + 850 + r_, "serif", 150, CREAM, a)
        cw = 1700
        c.drawRRect(rrect(mx - cw / 2, y + 1000 + r_, cw, 280, 44), paint(D_COMP, a))
        c.drawRRect(rrect(mx - cw / 2, y + 1000 + r_, cw, 280, 44), stroke((80, 80, 76), 3, a))
        text(c, ">", mx - cw / 2 + 70, y + 1100 + r_, "mono", 66, ACCENT, a)
        c.drawRRect(rrect(mx - cw / 2 + 140, y + 1065 + r_, 640, 40, 20), paint(D_SKEL, a))
        c.drawRRect(rrect(mx - cw / 2 + 60, y + 1170 + r_, 300, 70, 35), paint((60, 60, 57), a))
        icon(c, "folder", mx - cw / 2 + 115, y + 1205 + r_, 44, SW_ICON, a)
        c.drawRRect(rrect(mx - cw / 2 + 155, y + 1190 + r_, 170, 30, 15), paint(D_SKEL, a))
        c.drawRRect(rrect(mx + cw / 2 - 150, y + 1170 + r_, 100, 80, 24), paint(ACCENT, a))


def p9_cursor(t):
    bx, by = code_btn_xy()
    return glide(t, [(P9_CUR, 2700, 1560), (P9_CLICK - 0.2, bx + 10, by + 14)], arc=0.1)


def s_app(c, t):
    page(c)
    k = ease_in_out((t - P9_OPEN) / 0.75)
    # the app icon with its download ring
    if k < 1:
        ia = 1 - smooth(k * 1.6)
        ea, er, _ = enter(t, PUSH9 + 0.1, 0.6)
        ia *= ea
        if ia > 0.002:
            cx, cy = ICON_C[0], ICON_C[1] + er
            c.drawCircle(cx, cy, 400, stroke(CREAM_2, 30, ia))
            dl = ease_in_out((t - P9_DL[0]) / (P9_DL[1] - P9_DL[0]))
            if dl > 0:
                p = skia.Path()
                p.addArc(skia.Rect.MakeXYWH(cx - 400, cy - 400, 800, 800), -90, 360 * dl)
                c.drawPath(p, stroke(ACCENT, 30, ia))
            draw_sprite(c, "claude", cx, cy, 520, ia)
            done_disc(c, cx + 300, cy - 300, 80, clamp((t - P9_DL_OK) / 0.3), ia)
            w_ = icon_chip(c, cx, cy + 560, "Claude ilovasi", 80, download_glyph, INK, WHITE, HAIR, ia)
    if k > 0:
        x, y, w, h = APPW
        s = lerp(560 / w, 1.0, k)
        cx, cy = lerp(ICON_C[0], x + w / 2, k), lerp(ICON_C[1], y + h / 2, k)
        sel = ease_in_out((t - P9_CLICK - 0.05) / 0.25)
        code_view = ease_in_out((t - P9_CLICK - 0.15) / 0.5)
        code_lit = show_k(t, P9_CODEBTN, P9_CLICK + 0.4, 0.3, 0.4)
        c.save()
        c.translate(cx, cy)
        c.scale(s, s)
        c.translate(-(x + w / 2), -(y + h / 2))
        c.saveLayerAlpha(None, int(255 * smooth(k * 2.2)))
        app_window(c, t, sel, code_view, code_lit)
        c.restore()
        c.restore()
        if k >= 1:
            # the top corner rings, then the Code button
            pw, ph = 2 * SW_BW + 32, SW_BH + 24
            kk = show_k(t, P9_CORNER, P9_CLICK, 0.45, 0.4)
            lit_ring(c, SW_X - 26, SW_Y - 26, pw + 52, ph + 52, 48, clamp((t - P9_CORNER) / 0.45), kk, 10)
            ring_burst(c, SW_X + pw / 2, SW_Y + ph / 2, t, P9_CORNER, 160, 420, ACCENT, 0.6)
            bx, by = code_btn_xy()
            ring_burst(c, bx, by, t, P9_CODEBTN, 60, 200, ACCENT, 0.45)
            ring_burst(c, bx, by, t, P9_CLICK, 40, 150, ACCENT, 0.4)
            ca = smooth((t - P9_CUR + 0.1) / 0.25) * (1 - smooth((t - P9_CLICK - 1.0) / 0.4))
            if ca > 0.002:
                px, py = p9_cursor(t)
                draw_cursor(c, px, py, 8.6, ca, press_at(t, [P9_CLICK]))


# ---------------------------------------------------------------- B4c: Terminal / CLI
MON = (840, 330, 2160, 1280)
DOCK = (1920, 1465)
TW3 = (1010, 440, 1820, 1000)


def installer(c, t):
    cx, cy = 1920, 900
    w, h = 1150, 460
    x, y = cx - w / 2, cy - h / 2
    soft_shadow(c, x, y, w, h, 46, a=0.16, sigma=30, dy=12)
    c.drawRRect(rrect(x, y, w, h, 46), paint(WHITE))
    c.drawRRect(rrect(x, y, w, h, 46), stroke(HAIR, 3))
    cc_mark(c, x + 150, y + 150, 150)
    text(c, "Claude Code", x + 270, y + 180, "uisb", 84, INK)
    k = ease_in_out((t - P10_INSTALL[0]) / (P10_INSTALL[1] - P10_INSTALL[0]))
    done = smooth((t - P10_INSTALL[1]) / 0.3)
    c.drawRRect(rrect(x + 80, y + 290, w - 160, 36, 18), paint(CREAM_2))
    if k > 0:
        c.drawRRect(rrect(x + 80, y + 290, max(36, (w - 160) * k), 36, 18), paint(mix(ACCENT, GREEN, done)))
    lbl = "Oʻrnatildi" if done > 0.5 else "Oʻrnatilmoqda"
    text(c, lbl, x + 80, y + 410, "uisb", 62, mix(GREY, GREEN, done))
    done_disc(c, x + w - 90, y + 395, 50, done)


def terminal3(c, t):
    x, y, w, h = TW3
    term_window(c, x, y, w, h)
    # the welcome box
    c.drawRRect(rrect(x + 60, y + 160, w - 120, 250, 26), stroke(ACCENT, 5))
    text(c, "✻", x + 110, y + 265, "mono", 64, ACCENT)
    text(c, "Welcome to Claude Code!", x + 190, y + 262, "mono", 58, CREAM)
    c.drawRRect(rrect(x + 190, y + 320, 640, 30, 15), paint(TERM_LINE))
    # the prompt box
    c.drawRRect(rrect(x + 60, y + 460, w - 120, 130, 22), stroke((96, 94, 88), 4))
    typed = typed_at(TASK, t, *P10_TYPE)
    term_prompt(c, x + 100, y + 545, typed, t, P10_TYPE[1] + 0.3, 50)
    ra = smooth((t - P10_TYPE[1] - 0.05) / 0.2)
    if ra > 0:
        c.drawCircle(x + 115, y + 680, 18, paint(ACCENT, ra))
    skel_lines(c, x + 160, y + 663, [1100, 900, 1250, 700], P10_TYPE[1] + 0.05, t, step=82, h=34)
    done_disc(c, x + w - 80, y + 55, 50, clamp((t - P10_OK) / 0.3))


def s_cli(c, t):
    page(c)
    ma, mr, _ = enter(t, PUSH10 + 0.1, 0.6)
    c.save()
    c.translate(0, mr)
    if ma < 0.999:
        c.saveLayerAlpha(None, int(255 * ma))
    monitor(c, MON)
    sx, sy, sw, sh = screen_rect(MON)
    c.save()
    c.clipRRect(rrect(sx, sy, sw, sh, 18), True)
    # the dock
    c.drawRRect(rrect(DOCK[0] - 520, DOCK[1] - 70, 1040, 140, 46), paint((232, 229, 220)))
    for j in range(4):
        c.drawRRect(rrect(DOCK[0] - 450 + j * 170, DOCK[1] - 45, 90, 90, 22), paint(BAR_GREY))
    # the terminal app on the desktop ("terminal"), until the installer comes
    ta, tr, _ = enter(t, P10_TERM - 0.05, 0.5)
    ta *= 1 - smooth((t - P10_INSTALL[0] + 0.5) / 0.3)
    if ta > 0.002:
        cc_mark(c, 1920, 860 + tr, 300, ta, badge_=False)
        ctext(c, "Terminal", 1920, 1120 + tr, "uisb", 80, INK, ta)
    # the installer
    ia = smooth((t - P10_INSTALL[0] + 0.4) / 0.35) * (1 - smooth((t - P10_CLAUDE[0] + 0.3) / 0.35))
    if ia > 0.002:
        c.saveLayerAlpha(None, int(255 * ia))
        installer(c, t)
        c.restore()
    # Claude lands in the dock
    if t >= P10_CLAUDE[1]:
        draw_sprite(c, "claude", DOCK[0] + 230, DOCK[1], 96, shadow=False)
        done_disc(c, DOCK[0] + 275, DOCK[1] - 45, 24, clamp((t - P10_CLAUDE_OK) / 0.3))
    # the terminal opens from the dock
    k = ease_out_quart((t - P10_TERMWIN) / 0.5)
    if k > 0:
        x, y, w, h = TW3
        c.save()
        cx, cy = lerp(DOCK[0] + 230, x + w / 2, k), lerp(DOCK[1], y + h / 2, k)
        s = lerp(0.08, 1.0, k)
        c.translate(cx, cy)
        c.scale(s, s)
        c.translate(-(x + w / 2), -(y + h / 2))
        c.saveLayerAlpha(None, int(255 * smooth(k * 2)))
        terminal3(c, t)
        c.restore()
        c.restore()
    c.restore()
    if ma < 0.999:
        c.restore()
    c.restore()
    # Claude flies in from the left onto the computer
    fa = smooth((t - P10_CLAUDE[0] + 0.35) / 0.3)
    if fa > 0 and t < P10_CLAUDE[1]:
        if t < P10_CLAUDE[0]:
            draw_sprite(c, "claude", 430, 1000, 300, fa)
        else:
            fly(c, t, P10_CLAUDE[0], P10_CLAUDE[1] - P10_CLAUDE[0], (430, 1000), (DOCK[0] + 230, DOCK[1]), 300, 96,
                lambda cc, fx, fy, fw: draw_sprite(cc, "claude", fx, fy, fw), arc=260)
    a, r, _ = enter(t, P10_CLI - 0.05, 0.5)
    if a > 0:
        chip(c, 3400, 620 + r, "CLI", 84, INK, WHITE, "square-terminal", a)


# ---------------------------------------------------------------- B4d: the IDE extension; VS Code / Antigravity
IDE = (330, 330, 2500, 1580)
I_BG, I_ACT, I_SIDE, I_BAR = (30, 30, 30), (44, 44, 44), (37, 37, 38), (51, 51, 51)
EXT_ROW_Y = IDE[1] + 330


def install_btn_xy():
    x, y = IDE[0] + 130, EXT_ROW_Y
    return x + 640 - 140, y + 175


def ide_window(c, t):
    x, y, w, h = IDE
    soft_shadow(c, x, y, w, h, 30, a=0.3, sigma=50, dy=24)
    c.drawRRect(rrect(x, y, w, h, 30), paint(I_BG))
    c.save()
    c.clipRRect(rrect(x, y, w, h, 30), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 90), paint(I_BAR))
    c.drawRect(skia.Rect.MakeXYWH(x, y + 90, 130, h - 150), paint(I_ACT))
    c.drawRect(skia.Rect.MakeXYWH(x + 130, y + 90, 640, h - 150), paint(I_SIDE))
    c.drawRect(skia.Rect.MakeXYWH(x, y + h - 60, w, 60), paint(I_ACT))
    ext = smooth((t - P11_EXT) / 0.3)
    # activity bar: files, search, branches, extensions
    for j, kind in enumerate(("file-text", "search", "list", "ext")):
        ay = y + 170 + j * 140
        lit = ext if kind == "ext" else 0.0
        rgb = mix((140, 140, 140), WHITE, lit if kind == "ext" else (1 - ext if j == 0 else 0))
        if kind == "ext":
            for dx, dy in ((-20, -20), (20, 20), (-20, 20)):
                c.drawRRect(rrect(x + 65 + dx - 15, ay + dy - 15, 30, 30, 5), stroke(rgb, 5))
            c.drawRRect(rrect(x + 65 + 20 - 15 + 8, ay - 20 - 15 - 8, 30, 30, 5), stroke(rgb, 5))
            if lit > 0:
                c.drawRect(skia.Rect.MakeXYWH(x, ay - 50, 8, 100), paint(ACCENT, lit))
        else:
            icon(c, kind, x + 65, ay, 64, rgb, sw=2.0)
    # the sidebar: the explorer, then the Extensions list
    sx = x + 130
    if ext < 1:
        for j, lw in enumerate([300, 240, 380, 260, 320, 200, 280]):
            c.drawRRect(rrect(sx + 60 + (40 if j % 3 else 0), y + 160 + j * 90, lw, 28, 14), paint((70, 70, 70), 1 - ext))
    if ext > 0:
        text(c, "EXTENSIONS", sx + 50, y + 160, "uisb", 40, (170, 170, 170), ext)
        c.drawRRect(rrect(sx + 40, y + 200, 560, 80, 12), paint((60, 60, 60), ext))
        text(c, typed_at("claude code", t, P11_EXT + 0.1, P11_EXT + 0.45), sx + 70, y + 252, "mono", 40, WHITE, ext)
        ry = EXT_ROW_Y
        c.drawRRect(rrect(sx + 20, ry, 600, 250, 16), paint((55, 55, 58), ext))
        draw_sprite(c, "claude", sx + 110, ry + 90, 110, ext, shadow=False)
        text(c, "Claude Code", sx + 190, ry + 90, "uisb", 54, WHITE, ext)
        text(c, "Anthropic", sx + 190, ry + 150, "ui", 40, (170, 170, 170), ext)
        bx, by = install_btn_xy()
        inst = smooth((t - P11_INSTALL - 0.05) / 0.2)
        lbl = "Installed" if inst > 0.5 else "Install"
        bw = tw(lbl, "uisb", 40) + 60
        c.drawRRect(rrect(bx - bw / 2, by - 34, bw, 68, 12), paint(mix(ACCENT, (80, 80, 80), inst), ext))
        ctext(c, lbl, bx, by + 14, "uisb", 40, WHITE, ext)
        for j in range(2):
            yy = ry + 290 + j * 200
            c.drawRRect(rrect(sx + 60, yy + 30, 90, 90, 16), paint((70, 70, 70), ext))
            c.drawRRect(rrect(sx + 190, yy + 45, 300, 30, 15), paint((70, 70, 70), ext))
            c.drawRRect(rrect(sx + 190, yy + 95, 200, 24, 12), paint((60, 60, 60), ext))
    # the editor: code
    ex = x + 770
    for j in range(13):
        yy = y + 160 + j * 86
        text(c, f"{j + 1:>2}", ex + 30, yy + 28, "mono", 38, (100, 100, 100))
        ind = [0, 1, 1, 2, 2, 1, 0, 0, 1, 2, 2, 1, 0][j]
        xx = ex + 130 + ind * 70
        for sw_, ci in CODE_LINES[j % len(CODE_LINES)][1]:
            c.drawRRect(rrect(xx, yy, max(sw_ * 0.8 - 20, 8), 32, 16), paint(mix(SYN[ci], I_BG, 0.35)))
            xx += sw_ * 0.8
    # Claude Code's panel docks on the right
    dk = ease_out_quart((t - P11_DOCK) / 0.5)
    if dk > 0:
        pw = 760
        px = x + w - pw * dk
        c.drawRect(skia.Rect.MakeXYWH(px, y + 90, pw, h - 150), paint(I_SIDE))
        c.drawLine(px, y + 90, px, y + h - 60, stroke((60, 60, 60), 3))
        cc_mark(c, px + 110, y + 200, 110, badge_=True)
        text(c, "Claude Code", px + 200, y + 222, "uisb", 58, ACCENT)
        skel_lines(c, px + 60, y + 340, [560, 480, 600, 380], P11_DOCK + 0.2, t, step=80, h=30, rgb=(70, 70, 70))
        c.drawRRect(rrect(px + 40, y + h - 260, pw - 80, 150, 24), stroke((90, 90, 90), 4))
        text(c, ">", px + 80, y + h - 165, "mono", 56, ACCENT)
    c.restore()


def s_ide(c, t):
    page(c)
    x, y, w, h = IDE
    put_abs(c, t, PUSH11 + 0.1, x + w / 2, y + h / 2, lambda cc: ide_window(cc, t))
    ca = smooth((t - P11_CUR) / 0.25) * (1 - smooth((t - P11_INSTALL - 0.6) / 0.35))
    if ca > 0.002:
        bx, by = install_btn_xy()
        px, py = glide(t, [(P11_CUR, 2300, 1700), (P11_INSTALL - 0.15, bx + 10, by + 10)], arc=0.1)
        draw_cursor(c, px, py, 8.6, ca, press_at(t, [P11_INSTALL]))
    ring_burst(c, *install_btn_xy(), t, P11_INSTALL, 40, 150, ACCENT, 0.4)
    put(c, t, P11_VS - 0.06, 3330, 700, sprite_at("vscode", 400))
    a, r, _ = enter(t, P11_YOKI - 0.05, 0.45)
    if a > 0:
        ctext(c, "yoki", 3330, 1110 + r, "uisb", 84, GREY, a)
    put(c, t, P11_AG - 0.06, 3330, 1480, sprite_at("antigravity", 400))


# ---------------------------------------------------------------- B4e: ways 2-3 into "Keyingi dars"; way 1 = Bugun; held
R_X, R_W, R_YS, R_H = 330, 1900, [420, 900, 1380], 380
NC = (2440, 420, 1080, 920)
NC_ROW_Y = [NC[1] + 300, NC[1] + 640]
NC_S = 0.5


def next_card2(c, t):
    a, rise, _ = enter(t, P12_NEXT, 0.6)
    if a <= 0.002:
        return
    slide = (1 - ease_out_quart((t - P12_NEXT) / 0.6)) * 260
    x, y, w, h = NC
    c.save()
    c.translate(x + slide, y)
    c.saveLayerAlpha(None, int(255 * a))
    card(c, w, h, fill=WHITE)
    icon(c, "book-open", 100, 120, 86, ACCENT, sw=2.2)
    text(c, "Keyingi dars", 175, 148, "uisb", 76, INK)
    n = sum(1 for tf in P12_FLY if t >= tf + 0.6)
    if n > 0:
        s = 1 + max(bump(t, tf + 0.6, 0.25, 0.3) for tf in P12_FLY)
        c.save()
        c.translate(w - 95, 118)
        c.scale(s, s)
        c.drawCircle(0, 0, 50, paint(INK))
        ctext(c, str(n), 0, 21, "uisb", 60, WHITE)
        c.restore()
    for j in range(2):
        da = smooth((t - P12_NEXT - 0.2) / 0.3) * (1 - smooth((t - P12_FLY[j] - 0.45) / 0.15))
        if da > 0.002:
            dashed_rrect(c, 55, NC_ROW_Y[j] - y - R_H * NC_S / 2, w - 110, R_H * NC_S + 40, 40, MUTED, 5, da)
    c.restore()
    c.restore()


def row_rect_at(i, t):
    """(cx, cy, s) of way i's row: in place, flown into the card, or (way 1) moved to the centre"""
    cx0, cy0 = R_X + R_W / 2, R_YS[i] + R_H / 2
    if i == 0:
        k = ease_in_out((t - P12_BUGUN) / 0.8)
        return lerp(cx0, 1280, k), lerp(cy0, 880, k), lerp(1.0, 1.18, k)
    j = i - 1
    k = ease_in_out((t - P12_FLY[j]) / 0.6)
    tx, ty = NC[0] + NC[2] / 2, NC_ROW_Y[j] + 20
    return lerp(cx0, tx, k), lerp(cy0, ty, k) - math.sin(math.pi * k) * 120, lerp(1.0, NC_S, k)


def s_next(c, t):
    page(c)
    next_card2(c, t)
    for i in range(3):
        a, r, _ = enter(t, PUSH12 + 0.1 + i * 0.08, 0.5)
        cx, cy, s = row_rect_at(i, t)
        lit = show_k(t, P12_RING, P12_NEXT + 0.2, 0.3, 0.3) if i > 0 else smooth((t - P12_BUGUN) / 0.4)
        c.save()
        c.translate(cx, cy + r)
        c.scale(s, s)
        way_row(c, i, -R_W / 2, -R_H / 2, R_W, R_H, 1.0, lit, 1.0 if i == 0 else 0.0, lit, a)
        if i > 0:
            ring_burst(c, -R_W / 2 + 130, 0, t, P12_RING + (i - 1) * 0.1, 80, 220, ACCENT, 0.45)
            ia = smooth((t - P12_INST - (i - 1) * 0.15) / 0.3)
            if ia > 0:
                c.drawCircle(R_W / 2 - 200, 0, 110, paint(PEACH, ia))
                download_glyph(c, R_W / 2 - 200, -5, 130, ACCENT, ia)
        else:
            ring_burst(c, -R_W / 2 + 330, 0, t, P12_APP, 120, 300, ACCENT, 0.5)
            ka = smooth((t - P12_USE) / 0.35)
            if ka > 0:
                c.save()
                c.translate(R_W / 2 - 470, -70 + (1 - ease_out_quart(ka)) * 30)
                c.saveLayerAlpha(None, int(255 * ka))
                mode_switch(c, 0, 0, 1.0, smooth((t - P12_USE - 0.2) / 0.3), 0.9)
                c.restore()
                c.restore()
        c.restore()
    # "Bugun" over way 1
    ba, br, _ = enter(t, P12_BUGUN + 0.4, 0.5)
    if ba > 0:
        cx, cy, s = row_rect_at(0, t)
        pill(c, cx - R_W * s / 2 + 230, cy - R_H * s / 2 - 110 + br, "Bugun", "uisb", 80, WHITE, ACCENT, pad=70, h=150, a=ba)


# ---------------------------------------------------------------- frame
STRETCHES = [(B1, [(B1[0], s_calc), (PUSH2, s_course), (PUSH3, s_watch)]),
             (B2, [(B2[0], s_inside), (PUSH5, s_term)]),
             (B3, [(B3[0], s_writes), (PUSH7, s_agents)]),
             (B4, [(B4[0], s_ways), (PUSH9, s_app), (PUSH10, s_cli), (PUSH11, s_ide), (PUSH12, s_next)])]


def face_overlays(c, t):
    f0_card(c, t)
    f1_card(c, t)
    f2_card(c, t)
    f3_card(c, t)


def footage_window(c, src, s, a, t):
    """his video (with whatever is on it) as a rounded window scaled s about the frame centre"""
    if a <= 0.002:
        return
    w, h = W * s, H * s
    x, y = (W - w) / 2, (H - h) / 2
    r = lerp(0, 90, clamp((1 - s) / 0.5))
    c.save()
    c.saveLayerAlpha(None, int(255 * a))
    soft_shadow(c, x, y, w, h, r, a=0.3, sigma=60, dy=30)
    c.clipRRect(rrect(x, y, w, h, r), True)
    c.translate(x, y)
    c.scale(s, s)
    c.drawImage(src, 0, 0, SAMPLE, skia.Paint(AntiAlias=True))
    face_overlays(c, t)
    c.restore()
    c.restore()


def scene(c, src, t):
    for (a, b), scenes in STRETCHES:
        if a <= t < b:
            page(c)                     # under push_scenes: the strip between sliding scenes is never stale
            push_scenes(c, t, scenes)
            if a == B4[0]:
                nav_overlay(c, t)
            if t < a + TIN:
                k = ease_in_out((t - a) / TIN)
                footage_window(c, src, lerp(1.0, 0.5, k), 1 - smooth((k - 0.35) / 0.65), t)
            elif t >= b - TOUT:
                k = ease_in_out((t - (b - TOUT)) / TOUT)
                footage_window(c, src, lerp(0.5, 1.0, k), smooth(k / 0.5), t)
            return
    c.drawImage(src, 0, 0)
    face_overlays(c, t)


def blur_samples(t):
    return max([n for a, b, n in MOVES if a <= t < b], default=1)


def render_frame(frame, t, out):
    """frame: H x W x 4 uint8 source; out: same-shape array written in place"""
    if t < ACTIVE_FROM:
        out[:] = frame
        return
    src = skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kOpaque_AlphaType)
    surf = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    n = blur_samples(t)
    if n == 1:
        scene(surf.getCanvas(), src, t)
        return
    acc = np.zeros((H, W, 4), np.float32)
    for k in range(n):
        scene(surf.getCanvas(), src, t + (k + 0.5) / n * SHUTTER / FPS)
        acc += out
    out[:] = (acc / n + 0.5).astype(np.uint8)


def decode_cmd(extra_in=(), extra_out=()):
    return [FFMPEG, "-v", "error", *extra_in, "-i", SRC, *extra_out, "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba",
            "-f", "rawvideo", "-pix_fmt", "rgba", "-"]


def grab(t):
    fi = int(round(t * FPS))
    cmd = decode_cmd(("-ss", f"{fi / FPS:.5f}"), ("-frames:v", "1"))
    raw = subprocess.run(cmd, stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy(), fi


def still(t):
    frame, fi = grab(t)
    out = np.zeros((H, W, 4), np.uint8)
    render_frame(frame, fi / FPS, out)
    return Image.fromarray(out).convert("RGB")


def preview(times, name="sheet"):
    os.makedirs(f"{SP}/prev", exist_ok=True)
    tw_, th_ = 960, 540
    cols = 4
    rows = math.ceil(len(times) / cols)
    sheet = Image.new("RGB", (cols * tw_, rows * th_))
    for i, t in enumerate(times):
        im = still(t)
        im.save(f"{SP}/prev/s_{t:.2f}.jpg", quality=90)
        sheet.paste(im.resize((tw_, th_), Image.LANCZOS), (i % cols * tw_, i // cols * th_))
    sheet.save(f"{SP}/prev/{name}.jpg", quality=90)


def full(out_path, f0=0, f_end=NFRAMES):
    """frames f0..f_end-1 (so the render can run in chunks joined with the concat demuxer)"""
    dec = subprocess.Popen(decode_cmd(("-ss", f"{f0 / FPS:.5f}") if f0 else (), ("-frames:v", str(f_end - f0))),
                           stdout=subprocess.PIPE, bufsize=W * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-threads", "4",
         "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    out = np.zeros((H, W, 4), np.uint8)
    i = f0
    while i < f_end:
        raw = dec.stdout.read(W * H * 4)
        if len(raw) < W * H * 4:
            break
        frame = np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy()
        render_frame(frame, i / FPS, out)
        enc.stdin.write(out.tobytes())
        if i % 30 == 0:
            print(f"  frame {i}/{f_end}", flush=True)
        i += 1
    enc.stdin.close()
    enc.wait()
    print("frames", i - f0, "->", out_path, flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "preview":
        preview([float(x) for x in sys.argv[2:]])
    elif cmd == "sheet":
        preview([float(x) for x in sys.argv[3:]], sys.argv[2])
    elif cmd == "still":
        os.makedirs(f"{SP}/prev", exist_ok=True)
        still(float(sys.argv[2])).save(f"{SP}/prev/still_{sys.argv[2]}.jpg", quality=92)
    elif cmd == "full":
        full(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 0, int(sys.argv[4]) if len(sys.argv) > 4 else NFRAMES)
