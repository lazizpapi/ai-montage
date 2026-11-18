"""clusag2 (sources/claude-usage/clusag2.mp4, 168.27 s, 3840x2160 29.97 fps). Part 2 of 5: lifehacks 2, 3 and 4.

Look A on the clusag kit (../clusag_kit/kit.py, from part 1). After part 1 the user asked for every lifehack idea as real
full-frame B-roll, not cards beside him: each lifehack opens on a chapter page (the number grows out of its navigator tile,
the title builds, a small scene plays), and the ideas play as full pages, ~70 % of the clip. Tokens are coins you can count.

  LH2 new chat       0–50     chapter, 30 messages → New chat, the 100th message's 2–3 mln tokens, half the 5-hour limit,
                              the New chat button, the summary carried into a fresh chat
  LH3 one prompt     50–96    chapter, "90 % think splitting is faster", the race (split vs all at once), 2–3× less reload
  LH4 Projects       96–168   chapter, files you upload, the cache re-read on every message, the book uploaded into four chats,
                              Projects: 20 files read once, answers without touching the limit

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
ROOT = os.path.dirname(os.path.dirname(SP))
SRC = f"{ROOT}/sources/claude-usage/clusag2.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 5043
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
# B-roll stretches: his video shrinks into a window and dissolves at the start, opens back from one at the end
TIN, TOUT = 0.78, 0.55
B1 = (0.00, 17.62)
B2 = (22.90, 46.62)
B3 = (50.12, 53.20)
B4 = (63.70, 78.55)
B5 = (84.70, 99.20)
B6 = (112.00, 136.95)
B7 = (140.60, 163.70)

# LH2: "Keyingi lifehack, bu koʻproq yangi chat ochish."
CH2 = 0.50                      # the 2 grows (after the window has dissolved; "Keyingi" is 0.04)
CH2_T = 1.74                    # "yangi chat"
CH2_CLICK = 2.46                # "ochish"
# "Har yigirma oʻttizta xabardan keyin, biz Claudeʼga yangi chat ochishimiz zarur."
S_CHATS = 3.00
N30 = [(3.12, 1), (3.68, 8), (4.94, 30)]       # "Har yigirma oʻttizta xabardan"
FRESH = 6.14                    # "yangi chat"
ZARUR = 7.28
# "tasavvur qiling, sizning yuzinchi xabaringiz, deyarli ikki uch million tokenni sarflab yuboradi"
S_COINS = 7.78
C100 = 9.00                     # "yuzinchi"
C_GROW = (9.82, 11.90)          # "deyarli … tokenni" the stacks rise
BIG_NUM = [("2", 10.48), ("–3", 11.08), (" mln", 11.22), (" token", 11.58)]
SPENT = 12.00                   # "sarflab yuboradi"
# "Bu degani, besh soatlik limitingizning deyarli yarmi degani, agar siz oddiy planda boʻlsangiz."
S_HALF = 12.80
HALF_BITES = [14.76, 15.14]     # "deyarli yarmi"
PRO_CHIP = 16.68                # "oddiy planda"
# face: "chatingiz yigirma oʻttizta xabardan uzun boʻlib ketgan boʻlsa"
F1_IN = 18.26
F1_N = [(19.30, 12), (20.20, 20), (20.88, 30)]
F1_UZUN = 21.64
F1_OUT = 22.50
# "siz new chat tugmasini bosib, yangi chat ochib, oʻsha yerda davom ettirishingiz kerak boʻladi"
S_NEW = 22.90
NEW_CUR = (23.34, 24.05)        # "new chat tugmasini"
NEW_CLICK = 24.20               # "bosib"
NEW_OPEN = 24.68                # "yangi chat ochib"
NEW_GO = 26.28                  # "davom ettirishingiz"
# "ish yakunlanmagan boʻlsa … Claudeʼdan chat haqida xulosa yozib berishini soʻraysiz, xulosani copy qilib, yangi chatga tashlaysiz"
S_SUM = 27.80
YAKUN = 30.08                   # "yakunlanmagan"
ASK_TYPE = (34.46, 37.20)       # "Claudeʼdan … yozib berishini"
ASK = "Shu chat haqida xulosa yozib ber"   # close to his words; the request itself isn't quoted
ASK_SEND = 37.44                # "soʻraysiz"
SQUASH = (37.50, 38.40)         # the thread folds into the summary
COPY = 39.32                    # "copy"
RIGHT_IN = 39.40
FLY = (40.18, 40.70)            # "yangi chatga tashlaysiz"
REPLY = 43.28                   # "Claude"
KNOWS = 46.00                   # "bilib oladi"
# face: "Va shu bilan … tokeningizni ancha tejab qolasiz."
F2_IN = 46.98
F2_TEJAB = 49.32                # "tejab"
F2_OUT = 49.70

# LH3: "Uchinchi lifehack, bitta promptga koʻproq vazifa bering."
CH3 = 50.55
CH3_L = [("Bitta promptga", 51.08), ("koʻproq vazifa", 51.80)]
CH3_FLY = (52.26, 52.70)        # "vazifa bering"
# face: "toʻqson foiz odamga keladigan xayol … boʻlib boʻlib … tezroq va yaxshiroq ishlaydi … Lekin yoʻq, unaqa emas."
F3_90 = 53.64                   # "toʻqson foiz"
F3_XAYOL = 55.12                # "xayol"
F3_PARTS = [57.06, 57.40, 57.70]   # "boʻlib boʻlib oʻzimning"
F3_TEZ = 60.38                  # "tezroq"
F3_YAX = 61.00                  # "yaxshiroq"
F3_YOQ = 62.86                  # "yoʻq"
F3_EMAS = 63.34                 # "emas"
F3_OUT = 63.38
# the race: "hamma vazifalaringizni toʻliq kontekst bilan birdan bersangiz … tushunib oladi … kamroq tokenlar … tezroq"
R_TASKS = 66.30                 # "hamma vazifalaringizni"
R_CTX = 67.38                   # "toʻliq kontekst"
R_SEND = 68.24                  # "birdan bersangiz"
R_READ = (69.69, 70.53)         # "umumiy kontekstga qarab"
R_GETS = 72.72                  # "tushunib oladi"
R_COINS = 73.61                 # "kamroq tokenlar"
R_RESULT = 76.11                # "natijani tezroq"
R_FAST = 76.72
L_SENDS = [64.40, 66.00, 67.60]  # the split lane just runs: three prompts, three reads
L_RESULT = 77.47
TASKS = ["Dizayn", "Matn", "Kod"]   # my wording: he names no tasks
# face: "hamma vazifalaringizni bitta promptga sigʻdirishga harakat qiling"
F4_IN = 79.34
F4_CHIPS = 81.17                # "hamma vazifalaringizni"
F4_ONE = 82.17                  # "bitta promptga"
F4_OK = 83.77                   # "harakat qiling"
F4_OUT = 84.30
# "kontekst reloadini ikki uch barobarga kamaytiradi … ikki uch barobar kamroq qaytadan oʻqib chiqadi … limitini tejab qolasiz"
RELOADS = [85.23, 85.69, 86.17]  # "Claude kontekst reloadini"
X23 = 86.83                     # "ikki uch barobarga"
KAM = 87.63                     # "kamaytiradi"
ONCE = (91.29, 92.11)           # "qaytadan oʻqib chiqadi"
RL_LIM = 94.71                  # "ancha limitini"
RL_TEJAB = 95.65                # "tejab"

# LH4: "Fayllarni Claude projects degan qismga yuklash."
CH4_PUSH = 96.40
CH4 = 96.55
CH4_L = [("Fayllarni", 97.13), ("Projectsʼga", 97.53)]
CH4_FLY = (98.39, 98.79)        # "qismga yuklash"
# face: "student … kompaniyada … fayllar bilan … tahrirlash … maʼlumotni olish … Claudeʼga yuklaysiz"
F5_STUDENT = 99.71
F5_COMPANY = 101.41
F5_FILES = 103.59
F5_EDIT = 107.27
F5_INFO = 108.83
F5_COMP = 110.15
F5_UP = (110.79, 111.30)        # "Claudeʼga yuklaysiz"
F5_OUT = 111.60
# "toʻliq oʻqib chiqishga … umumiy maʼnosini kesh sifatida … har doim xabar yozganingizda keshni qaytadan oʻqiydi"
K_READ = (113.37, 114.89)
K_FOLD = (117.55, 118.77)       # "umumiy maʼnosini oʻziga kesh"
K_MSGS = [121.59, 122.13, 122.45]   # "har doim xabar yozganingizda"
K_REREAD = 123.91               # "qaytadan oʻqiydi"
# "uch toʻrt marta yuklaydi, yangi chat ochib yana yuklaydi … kitob … toʻliq qaytadan oʻqishga … koʻp tokeningizni sarflab yuboradi"
S_FOUR = 125.00
UPLOADS = [126.87, 127.23, 127.39, 129.19]
KITOB = 131.07
FOUR_AGAIN = 132.25
FOUR_TOTAL = (134.71, 136.17)
# face: "bitta fayl boʻlsa, koʻp fayllar boʻlsa"
F6_ONE = 138.53
F6_MANY = 139.81
F6_OUT = 140.30
# Projects: "projects qismi … juda zoʻr … yigirmatacha faylni … bir marta oʻqiydi … kesh … prompt … ketkizmasdan … javob"
P_ZOR = 142.65
P_FILES = 144.95                # "yigirmatacha"
P_ONCE = (148.85, 149.40)       # "bir marta oʻqiydi"
P_KESH = (151.97, 153.51)       # "maʼlumotlarni oʻziga kesh sifatida"
P_ASK = [156.25, 157.67]        # "prompt" "buyruq"
P_LIMIT = 160.03                # "umumiy limitingizdan"
P_FREE = 161.13                 # "ketkizmasdan"
P_REPLY = 162.83                # "javob"
# face: "uni projectsʼga yuklagani juda zoʻr"
F7_IN = 165.81
F7_ZOR = 167.85

SFX = [  # (time, kind, peak dB, pan)
    (B1[0] + 0.05, "swish", -30, 0.0), (CH2, "pop", -29, -0.4), (CH2_T, "pop", -31, 0.2), (CH2_CLICK, "click", -26, 0.3),
    (S_CHATS, "swish", -31, 0.0), (N30[1][0], "tick", -32, 0.0), (N30[2][0], "pop", -29, 0.0), (FRESH, "swish", -30, 0.0), (ZARUR, "ding", -29, 0.0),
    (S_COINS, "swish", -31, 0.0), (C100, "pop", -29, 0.0)] + [(C_GROW[0] + i * 0.16, "tick", -33, -0.6 + i * 0.1) for i in range(13)] + [
    (BIG_NUM[0][1], "pop", -28, 0.0), (BIG_NUM[1][1], "pop", -28, 0.0), (SPENT, "swish", -30, 0.3),
    (S_HALF, "swish", -31, 0.0)] + [(b, "bite", -27, 0.0) for b in HALF_BITES] + [
    (PRO_CHIP, "pop", -30, 0.0), (B1[1] - TOUT, "swish", -31, 0.0), (F1_IN, "pop", -30, 0.5), (F1_UZUN, "thump", -29, 0.5),
    (B2[0], "swish", -30, 0.0), (NEW_CLICK, "click", -26, -0.4), (NEW_OPEN, "swish", -31, 0.0), (NEW_GO, "tick", -31, 0.0),
    (S_SUM, "swish", -31, 0.0), (YAKUN, "pop", -30, -0.4), (ASK_SEND, "click", -26, -0.4), (SQUASH[0] + 0.1, "swish", -30, -0.4),
    (COPY, "click", -26, -0.4), (RIGHT_IN, "swish", -32, 0.4), (FLY[0], "swish", -29, 0.0), (FLY[1], "click", -27, 0.4),
    (KNOWS, "ding", -28, 0.4), (B2[1] - TOUT, "swish", -31, 0.0), (F2_IN, "pop", -30, 0.5), (F2_TEJAB, "ding", -27, 0.5),
    (B3[0], "swish", -30, 0.0), (CH3, "pop", -29, -0.4), (CH3_FLY[1], "click", -27, 0.3), (B3[1] - TOUT, "swish", -31, 0.0),
    (F3_90, "pop", -29, -0.5), (F3_XAYOL, "pop", -30, 0.5)] + [(p, "tick", -30, 0.5) for p in F3_PARTS] + [
    (F3_TEZ, "ding", -31, 0.5), (F3_YAX, "ding", -31, 0.5), (F3_YOQ, "thump", -28, 0.5), (B4[0], "swish", -30, 0.0)] + [
    (s, "click", -29, -0.5) for s in L_SENDS] + [
    (R_TASKS, "pop", -30, 0.5), (R_CTX, "pop", -30, 0.5), (R_SEND, "click", -26, 0.5), (R_READ[0], "swish", -32, 0.5),
    (R_GETS, "ding", -29, 0.5), (R_COINS, "tick", -30, 0.5), (R_RESULT, "pop", -29, 0.5), (R_FAST, "ding", -28, 0.5),
    (L_RESULT, "tick", -31, -0.5), (B4[1] - TOUT, "swish", -31, 0.0), (F4_CHIPS, "pop", -30, 0.5), (F4_ONE, "swish", -31, 0.5),
    (F4_OK, "ding", -28, 0.5), (B5[0], "swish", -30, 0.0)] + [(r, "tick", -30, 0.3) for r in RELOADS] + [
    (X23, "pop", -28, 0.2), (KAM, "swish", -30, 0.3), (ONCE[0], "swish", -32, -0.4), (RL_LIM, "pop", -30, 0.3), (RL_TEJAB, "ding", -27, 0.3),
    (CH4_PUSH, "swish", -30, 0.0), (CH4, "pop", -29, -0.4), (CH4_FLY[1], "clunk", -28, 0.3), (B5[1] - TOUT, "swish", -31, 0.0),
    (F5_STUDENT, "pop", -30, -0.5), (F5_COMPANY, "pop", -30, -0.5), (F5_FILES, "pop", -30, 0.5), (F5_EDIT, "tick", -30, 0.5),
    (F5_INFO, "tick", -30, 0.5), (F5_UP[1], "clunk", -28, 0.5), (B6[0], "swish", -30, 0.0), (K_READ[0], "swish", -32, -0.3),
    (K_FOLD[1], "clunk", -28, -0.3)] + [(m, "tick", -30, 0.4) for m in K_MSGS] + [
    (K_REREAD, "swish", -32, -0.3), (S_FOUR, "swish", -31, 0.0)] + [(u + 0.5, "clunk", -30, -0.6 + i * 0.4) for i, u in enumerate(UPLOADS)] + [
    (KITOB, "pop", -30, 0.0), (FOUR_AGAIN, "swish", -31, 0.0), (FOUR_TOTAL[0], "pop", -28, 0.0), (B6[1] - TOUT, "swish", -31, 0.0),
    (F6_ONE, "pop", -30, -0.5), (F6_MANY, "pop", -30, -0.5), (B7[0], "swish", -30, 0.0), (P_ZOR, "ding", -29, -0.3),
    (P_FILES, "swish", -31, 0.5), (P_ONCE[0], "swish", -32, 0.5), (P_ONCE[1], "pop", -29, 0.5), (P_KESH[1], "clunk", -28, 0.5)] + [
    (a, "tick", -30, -0.3) for a in P_ASK] + [(P_FREE, "ding", -27, -0.3), (P_REPLY, "tick", -31, -0.3),
    (B7[1] - TOUT, "swish", -31, 0.0), (F7_IN, "pop", -30, 0.5), (F7_ZOR, "ding", -27, -0.3)]

AMBER = (226, 150, 52)


# ---------------------------------------------------------------- shared bits
def page(c, rail=False):
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))
    if rail:
        draw_rail(c)


def chats_n(t, table):
    return int(round(keys(t, table)))


def cursor_path(t, pts):
    """pts = [(t, x, y)]: the cursor glides between points (ease in-out), holds between them"""
    if t <= pts[0][0]:
        return pts[0][1], pts[0][2]
    for (t0, x0, y0), (t1, x1, y1) in zip(pts, pts[1:]):
        if t < t1:
            e = ease_in_out((t - t0) / (t1 - t0))
            return lerp(x0, x1, e), lerp(y0, y1, e)
    return pts[-1][1], pts[-1][2]


def press_at(t, clicks):
    return 1 - 0.15 * sum(bump(t, tc, 1, 0.16) for tc in clicks)


def new_chat_pill(c, cx, cy, s=1.0, a=1.0, press=1.0, ring=0.0):
    """claude.ai's New chat: the orange plus disc and the label"""
    w, h = 640 * s, 170 * s
    c.save()
    c.translate(cx, cy)
    c.scale(press, press)
    soft_shadow(c, -w / 2, -h / 2, w, h, h / 2, a=0.16 * a, sigma=30 * s, dy=12 * s)
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), paint(WHITE, a))
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), stroke(mix(HAIR, ACCENT, ring), 4 * s, a))
    c.drawCircle(-w / 2 + 95 * s, 0, 52 * s, paint(ACCENT, a))
    c.drawLine(-w / 2 + 73 * s, 0, -w / 2 + 117 * s, 0, stroke(WHITE, 9 * s, a))
    c.drawLine(-w / 2 + 95 * s, -22 * s, -w / 2 + 95 * s, 22 * s, stroke(WHITE, 9 * s, a))
    text(c, "New chat", -w / 2 + 180 * s, 26 * s, "uisb", 74 * s, INK, a)
    c.restore()


def greeting(c, cx, y, t, t0, s=1.0, title="Yangi chat"):
    """an empty claude.ai chat: the spark and a serif greeting"""
    a, rise, _ = enter(t, t0, 0.5)
    if a <= 0:
        return
    w = tw(title, "serif", 130 * s) + 150 * s
    x0 = cx - w / 2
    draw_sprite(c, "claude", x0 + 50 * s, y - 45 * s + rise, 100 * s, a, shadow=False)
    text(c, title, x0 + 150 * s, y + rise, "serif", 130 * s, INK, a)


def task_chips_layout(cx, y, size, names, gap=40):
    ws = [tw(n, "uisb", size) + size * 1.4 for n in names]
    total = sum(ws) + gap * (len(ws) - 1)
    out, x = [], cx - total / 2
    for w_ in ws:
        out.append(x + w_ / 2)
        x += w_ + gap
    return out


def doc_block(c, x, y, w, h, a=1.0, lit=None, title=None, lines=7):
    """a context / document block: white sheet with skeleton lines; lit = (sweep 0..1) draws the orange read line"""
    soft_shadow(c, x, y, w, h, 36, a=0.12 * a, sigma=30, dy=12)
    c.drawRRect(rrect(x, y, w, h, 36), paint(WHITE, a))
    c.drawRRect(rrect(x, y, w, h, 36), stroke(HAIR, 3, a))
    top = y + 60
    if title:
        icon(c, "file-text", x + 90, y + 90, 80, GREY, a)
        text(c, title, x + 150, y + 116, "uisb", 66, INK, a)
        top = y + 190
    lh = (y + h - 60 - top) / lines
    for i in range(lines):
        lw = [0.92, 0.84, 0.88, 0.7, 0.9, 0.62, 0.8, 0.86, 0.74, 0.5][i % 10]
        c.drawRRect(rrect(x + 60, top + i * lh + lh * 0.3, (w - 120) * lw, lh * 0.32, lh * 0.16), paint(SKEL, a))
    if lit is not None and 0 <= lit <= 1:
        yy = lerp(y + 20, y + h - 20, lit)
        c.save()
        c.clipRRect(rrect(x, y, w, h, 36), True)
        grad = skia.GradientShader.MakeLinear([skia.Point(0, yy - 180), skia.Point(0, yy)], [col(ACCENT, 0), col(ACCENT, 0.16 * a)])
        c.drawRect(skia.Rect.MakeXYWH(x, yy - 180, w, 180), skia.Paint(Shader=grad))
        c.drawRect(skia.Rect.MakeXYWH(x, yy - 4, w, 8), paint(ACCENT, a))
        c.restore()


def sweep_k(t, t0, dur):
    k = (t - t0) / dur
    return k if 0 <= k <= 1 else None


# ---------------------------------------------------------------- LH2 B-roll
def ch2(c, t):
    def anim(cc, tt):
        a = enter(tt, 1.90, 0.5)[0]
        if a <= 0:
            return
        px, py = CH_TX + 560, 1780
        ring = smooth((tt - CH2_CLICK) / 0.15)
        new_chat_pill(cc, px, py, 1.75, a, press_at(tt, [CH2_CLICK]), ring)
        ring_burst(cc, px - 560 + 166, py, tt, CH2_CLICK, 110, 330)
        x, y = cursor_path(tt, [(1.95, W + 80, H + 120), (2.38, px + 260, py + 40)])
        draw_cursor(cc, x, y, 9.0, smooth((tt - 1.95) / 0.1), press_at(tt, [CH2_CLICK]))
    chapter_page(c, t, CH2, 2, "2-lifehack", [("Yangi chat", CH2_T)], anim)


def _many_msgs(t0, t1, n):
    out = []
    for i in range(n):
        ti = lerp(t0, t1, i / max(1, n - 1))
        out.append(Msg("u", ti, lines=[0.3 + 0.25 * ((i * 7) % 5) / 4]))
        out.append(Msg("c", ti + 0.02, lines=[0.9, 0.6 + 0.3 * ((i * 3) % 4) / 3]))
    return out


CHAT30 = [Msg("u", 0, lines=[0.4]), Msg("c", 0, lines=[0.9, 0.7])] + _many_msgs(3.20, 4.94, 29)


def count_pill(c, cx, y, n, label="xabar", red=0.0, a=1.0, size=96):
    s = f"{n} {label}"
    w = tw(s, "uisb", size) + size * 1.6
    h = size * 2.0
    soft_shadow(c, cx - w / 2, y, w, h, h / 2, a=0.16 * a, sigma=30, dy=12)
    c.drawRRect(rrect(cx - w / 2, y, w, h, h / 2), paint(mix(ACCENT, RED, red), a))
    ctext(c, s, cx, y + h / 2 + size * 0.36, "uisb", size, WHITE, a)


def s_chats(c, t):
    """30 messages pile up; on "yangi chat" the column swaps for a fresh chat (the rail stays)"""
    page(c, rail=True)
    k = ease_in_out((t - FRESH) / 0.6)
    if k < 1:
        c.save()
        c.translate(-W * 0.5 * k, 0)
        c.saveLayerAlpha(None, int(255 * (1 - smooth(k * 1.5))))
        draw_thread(c, CHAT30, t, COL_X, 360, COL_W, 1620, 1.2)
        count_pill(c, CX, 120, chats_n(t, N30), red=smooth((t - 4.94) / 0.3))
        c.restore()
        c.restore()
    if k > 0:
        c.save()
        c.translate(W * 0.5 * (1 - k), 0)
        c.saveLayerAlpha(None, int(255 * smooth(k * 1.5)))
        greeting(c, CX, 900, t, FRESH + 0.1)
        composer(c, COL_X, 1120, COL_W, 300, t)
        c.restore()
        c.restore()
        badge(c, CX + 560, 860, 70, t, ZARUR)
    # the New chat button in the rail answers
    ring_burst(c, RAIL_W / 2, 270, t, FRESH - 0.1, 50, 150)


_STACKS = [(450 + i * 245, 6 + (i * 5) % 9 + (3 if i in (5, 6, 7) else 0)) for i in range(13)]


def s_coins(c, t):
    page(c)
    a, rise, _ = enter(t, C100 - 0.1, 0.5)
    if a > 0:
        s = "100-xabar"
        w = tw(s, "uisb", 110) + 160
        c.drawRRect(rrect(CX - w / 2 - 75, 200 + rise, w, 200, 60), paint(CREAM_2, a))
        text(c, s, CX - w / 2 + 5, 340 + rise, "uisb", 110, INK, a)
    # the stacks rise on "deyarli … tokenni", then fly off on "sarflab yuboradi"
    fly = ease_in((t - SPENT) / 0.7)
    for i, (x, n) in enumerate(_STACKS):
        t0 = C_GROW[0] + i * 0.12
        g = clamp((t - t0) / (C_GROW[1] - C_GROW[0]))
        nn = n * ease_out(g)
        if nn <= 0:
            continue
        c.save()
        c.translate(fly * (600 + i * 60), -fly * (1500 + (i % 3) * 200))
        coin_stack(c, x, 2040, nn, 92, 1 - smooth(fly * 1.4))
        c.restore()
    # "2–3 mln token", built on his words
    parts = [(p, ti) for p, ti in BIG_NUM if t >= ti - 0.05]
    if parts:
        size = 330
        full = "".join(p for p, _ in BIG_NUM)
        x = CX - tw(full, "serif", size) / 2
        for p, ti in BIG_NUM:
            if t < ti - 0.05:
                break
            ea, er, _ = enter(t, ti - 0.05, 0.4)
            text(c, p, x, 980 + er, "serif", size, ACCENT if p != " token" else INK, ea * (1 - 0.6 * fly))
            x += tw(p, "serif", size)


def s_half(c, t):
    page(c)
    s = 1.55
    x0, y0 = W / 2 - LIM_W * s / 2, 470
    a, rise, _ = enter(t, S_HALF + 0.2, 0.6)
    c.save()
    c.translate(x0, y0 + rise)
    c.scale(s, s)
    c.saveLayerAlpha(None, int(255 * a))
    draw_limit(c, t, bite_table(S_HALF, 100, HALF_BITES, [74, 50]), HALF_BITES)
    c.restore()
    c.restore()
    # coins come down into the bar before each bite
    for b in HALF_BITES:
        for j in range(5):
            coin_fly(c, (900 + j * 520, -150), (x0 + (56 + (LIM_W - 112) * (0.74 if b == HALF_BITES[0] else 0.5)) * s, y0 + 270 * s),
                     (t - b + 0.42 - j * 0.03) / 0.42, 70, 120)
    if t >= PRO_CHIP:
        pa = enter(t, PRO_CHIP, 0.5)[0]
        chip(c, W / 2, y0 + LIM_H * s + 200, "Pro · $20 / oy", 84, INK, WHITE, None, pa)


# ---------------------------------------------------------------- LH2 on his face: a long chat
def f1(c, t):
    def fn(cc):
        w, h = RGT_W, 1250
        card(cc, w, h)
        card_head(cc, "Claude")
        n = chats_n(t, F1_N)
        red = smooth((t - F1_UZUN) / 0.25)
        s = f"{n} xabar"
        pw = tw(s, "uisb", 58) + 90
        cc.drawRRect(rrect(w - 56 - pw, 48, pw, 100, 50), paint(mix(ACCENT, RED, red)))
        ctext(cc, s, w - 56 - pw / 2, 118, "uisb", 58, WHITE)
        cc.drawLine(0, 190, w, 190, stroke(HAIR, 3))
        msgs = [Msg("u", 0, lines=[0.4]), Msg("c", 0, lines=[0.9, 0.7])] + _many_msgs(F1_N[0][0], F1_N[-1][0], 9)
        draw_thread(cc, msgs, t, 90, 240, w - 180, h - 300, 0.85)
        if red > 0:
            chip(cc, w / 2, h - 110, "uzun", 70, WHITE, RED, None, red, border=None)
    shown(c, t, F1_IN, F1_OUT, RGT_X, 380, RGT_W, 1250, fn)


# ---------------------------------------------------------------- B2: the New chat button, then the summary
def s_new(c, t):
    page(c, rail=True)
    k = ease_in_out((t - NEW_OPEN) / 0.6)
    if k < 1:
        c.save()
        c.translate(-W * 0.5 * k, 0)
        c.saveLayerAlpha(None, int(255 * (1 - smooth(k * 1.5))))
        draw_thread(c, CHAT30, 99.0, COL_X, 360, COL_W, 1620, 1.2)
        count_pill(c, CX, 120, 30, red=1.0)
        c.restore()
        c.restore()
    if k > 0:
        c.save()
        c.translate(W * 0.5 * (1 - k), 0)
        c.saveLayerAlpha(None, int(255 * smooth(k * 1.5)))
        greeting(c, CX, 700, t, NEW_OPEN + 0.1)
        msgs = [Msg("u", NEW_GO, lines=[0.45])]
        draw_thread(c, msgs, t, COL_X, 900, COL_W, 400, 1.2)
        composer(c, COL_X, 1500, COL_W, 300, t)
        c.restore()
        c.restore()
    # the rail's New chat, pointed at, labelled, clicked
    lab = smooth((t - NEW_CUR[0]) / 0.3) * (1 - smooth((t - NEW_OPEN - 0.6) / 0.3))
    if lab > 0:
        w = tw("New chat", "uisb", 60) + 70
        c.drawRRect(rrect(RAIL_W + 40, 270 - 50, w, 100, 24), paint(INK, lab))
        text(c, "New chat", RAIL_W + 75, 270 + 21, "uisb", 60, WHITE, lab)
    ring_burst(c, RAIL_W / 2, 270, t, NEW_CLICK, 50, 170)
    x, y = cursor_path(t, [(NEW_CUR[0], W * 0.62, H * 0.75), (NEW_CUR[1], RAIL_W / 2 + 8, 270 + 8), (NEW_OPEN + 0.5, RAIL_W / 2 + 8, 270 + 8),
                           (NEW_OPEN + 1.2, 900, 900)])
    ca = smooth((t - NEW_CUR[0]) / 0.1) * (1 - smooth((t - NEW_OPEN - 1.0) / 0.3))
    draw_cursor(c, x, y, 9.0, ca, press_at(t, [NEW_CLICK]))


SUM_L = (220, 170, 1680, 1830)       # x, y, w, h of the old chat
SUM_R = (1940, 170, 1680, 1830)      # the new chat
OLD = [Msg("u", 0, lines=[0.5]), Msg("c", 0, lines=[0.9, 0.8, 0.6]), Msg("u", 0, lines=[0.35]), Msg("c", 0, lines=[0.88, 0.7]),
       Msg("u", 0, lines=[0.42]), Msg("c", 0, lines=[0.92, 0.84, 0.5]), Msg("u", 0, lines=[0.3]), Msg("c", 0, lines=[0.86, 0.6])]


def panel(c, x, y, w, h, title, tokens, a=1.0, dim=0.0):
    c.save()
    c.translate(x, y)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    card(c, w, h, fill=WHITE)
    card_head(c, title, 80)
    counter_pill(c, w - 50, 46, tokens, size=56)
    c.drawLine(0, 190, w, 190, stroke(HAIR, 3))
    if a < 0.999:
        c.restore()
    c.restore()


def summary_card(c, cx, cy, s, a=1.0):
    w, h = 1100 * s, 640 * s
    x, y = cx - w / 2, cy - h / 2
    soft_shadow(c, x, y, w, h, 40 * s, a=0.18 * a, sigma=40 * s, dy=16 * s)
    c.drawRRect(rrect(x, y, w, h, 40 * s), paint(CREAM, a))
    c.drawRRect(rrect(x, y, w, h, 40 * s), stroke(ACCENT, 5 * s, a))
    icon(c, "file-text", x + 90 * s, y + 95 * s, 90 * s, ACCENT, a)
    text(c, "Xulosa", x + 160 * s, y + 125 * s, "serif", 100 * s, INK, a)
    for i, lw in enumerate([0.8, 0.66, 0.74, 0.52]):
        yy = y + (230 + i * 95) * s
        c.drawCircle(x + 90 * s, yy + 15 * s, 13 * s, paint(ACCENT, a))
        c.drawRRect(rrect(x + 130 * s, yy, (w - 220 * s) * lw, 32 * s, 16 * s), paint(SKEL, a))


def s_sum(c, t):
    page(c)
    lx, ly, lw, lh = SUM_L
    rx, ry, rw, rh = SUM_R
    sq = ease_in_out((t - SQUASH[0]) / (SQUASH[1] - SQUASH[0]))
    tok_l = lerp(180000, 2400, ease_in_out((t - SQUASH[0] - 0.2) / 0.9))
    dim_l = 0.55 * smooth((t - FLY[1]) / 0.4)
    lx = lerp((W - lw) / 2, lx, ease_in_out((t - RIGHT_IN) / 0.6))
    panel(c, lx, ly, lw, lh, "Eski chat", tok_l)
    c.save()
    c.translate(lx, ly)
    # status chip: the work isn't finished
    ya = enter(t, YAKUN, 0.5)[0]
    if ya > 0:
        cx_ = lw / 2
        w = chip(c, cx_, 270, "yakunlanmagan", 60, WHITE, AMBER, "timer", ya, border=None, icon_rgb=WHITE)
    # the thread, folding into the summary on "yozib"
    if sq < 1:
        c.save()
        top = 360
        c.translate(lw / 2, top + (1 - sq) * 0)
        c.scale(1 - 0.75 * sq, 1 - 0.85 * sq)
        c.translate(-lw / 2, -top)
        c.saveLayerAlpha(None, int(255 * (1 - smooth(sq * 1.3))))
        msgs = OLD + [Msg("u", ASK_SEND, text=ASK)]
        draw_thread(c, msgs, t, 80, top, lw - 160, 1050, 0.95)
        c.restore()
        c.restore()
    fly = ease_in_out((t - FLY[0]) / (FLY[1] - FLY[0]))
    if sq > 0 and fly <= 0:
        summary_card(c, lw / 2, 820, lerp(0.5, 1.0, ease_out(sq)), smooth(sq * 2))
        # copy: the button under the summary, clicked
        ca = enter(t, SQUASH[1] + 0.2, 0.4)[0]
        if ca > 0:
            bx, by = lw / 2 + 440, 1210
            pr = press_at(t, [COPY])
            c.save()
            c.translate(bx, by)
            c.scale(pr, pr)
            c.drawCircle(0, 0, 60, paint(mix(WHITE, PEACH, smooth((t - COPY) / 0.15)), ca))
            c.drawCircle(0, 0, 60, stroke(HAIR, 3, ca))
            copy_icon(c, 0, 0, 80, GREY, ca)
            c.restore()
            if t >= COPY:
                tip = enter(t, COPY, 0.3)[0]
                w = tw("Copied", "uisb", 50) + 120
                c.drawRRect(rrect(bx - w / 2, by + 90, w, 86, 20), paint(INK, tip))
                tick(c, bx - w / 2 + 50, by + 133, 34, WHITE, tip)
                text(c, "Copied", bx - w / 2 + 85, by + 151, "uisb", 50, WHITE, tip)
    # the ask, typed in the old chat's composer, sent on "soʻraysiz"
    typing = typed_at(ASK, t, *ASK_TYPE) if t < ASK_SEND else ""
    composer(c, 80, lh - 330, lw - 160, 260, t, typing, ASK_TYPE[0] <= t < ASK_SEND, press=press_at(t, [ASK_SEND]), size=72)
    # what the old chat costs: a stack of coins that shrinks with the summary
    if dim_l > 0:
        c.drawRRect(rrect(0, 0, lw, lh, 54), paint(PAGE, dim_l))
    c.restore()
    # the new chat
    ra = enter(t, RIGHT_IN, 0.6)[0]
    if ra > 0:
        tok_r = 0 if t < FLY[1] else roll(0, 2400, t, FLY[1], 0.6)
        panel(c, rx, ry, rw, rh, "Yangi chat", tok_r, ra)
        c.save()
        c.translate(rx, ry)
        c.saveLayerAlpha(None, int(255 * ra))
        if t < FLY[1] + 0.2:
            greeting(c, rw / 2, 700, t, RIGHT_IN + 0.1, 0.8)
        landed = t >= FLY[1]
        if landed:
            # the summary, sent as the first message (a pasted block)
            pa, pr_, _ = enter(t, FLY[1], 0.4)
            bw, bh = 820, 200
            bx = rw - 80 - bw
            c.drawRRect(rrect(bx, 300 + pr_, bw, bh, 36), paint(CREAM_2, pa))
            icon(c, "file-text", bx + 90, 400 + pr_, 90, ACCENT, pa)
            text(c, "Xulosa", bx + 160, 390 + pr_, "uisb", 70, INK, pa)
            text(c, "Pasted · 4 band", bx + 160, 460 + pr_, "ui", 48, GREY, pa)
            rep = Msg("c", REPLY, lines=[0.9, 0.84, 0.7, 0.5])
            draw_msg(c, rep, 80, 600, rw - 160, t, 1.2)
            if t >= KNOWS - 0.4:
                ka = enter(t, KNOWS - 0.4, 0.5)[0]
                chip(c, rw / 2, 1180, "hammasini biladi", 66, WHITE, GREEN, "lightbulb", ka, border=None, icon_rgb=WHITE)
        composer(c, 80, rh - 330, rw - 160, 260, t, None, size=72)
        c.restore()
        c.restore()
    # the summary flying across into the new chat
    if 0 < fly < 1:
        x0, y0 = lx + lw / 2, ly + 820
        x1, y1 = rx + rw - 80 - 410, ry + 400
        x = lerp(x0, x1, fly)
        y = lerp(y0, y1, fly) - math.sin(math.pi * fly) * 260
        summary_card(c, x, y, lerp(1.0, 0.5, fly), 1.0)
    # the cursor: copy, then nothing
    if SQUASH[1] < t < FLY[0] + 0.3:
        x, y = cursor_path(t, [(SQUASH[1], lx + lw * 0.8, ly + 1500), (COPY - 0.05, lx + lw / 2 + 448, ly + 1218)])
        draw_cursor(c, x, y, 9.0, smooth((t - SQUASH[1]) / 0.1) * (1 - smooth((t - FLY[0]) / 0.25)), press_at(t, [COPY]))


# ---------------------------------------------------------------- LH2 back on his face: tokens saved
def lim_card_face(c, t, t_in, t_out, pct, ok_at, y=460):
    shown(c, t, t_in, t_out, RGT_X, y, LIM_W, LIM_H, lambda cc: draw_limit(cc, t, [(t_in, pct)], tag=(ok_at, "ok")))


def nav_face(c, t, n, t_in, done_at, t_out=None):
    """the navigator docked top-left over his face: tiles < n done, tile n current, ✓ at done_at"""
    if t < t_in or (t_out is not None and t >= t_out + 0.45):
        return
    out = 1 - smooth((t - t_out) / 0.45) if t_out is not None else 1.0
    for i in range(8):
        a, rise, _ = enter(t, t_in + i * 0.04, 0.6)
        cur = 1.0 if i == n - 1 else 0.0
        done = 1.0 if i < n - 1 else 0.0
        if i == n - 1 and done_at is not None:
            done = clamp((t - done_at) / 0.35)
            cur = 1 - smooth((t - done_at) / 0.35)
        nav_tile(c, NAV_DOCK_XY[0] + i * (NAV_T + NAV_G) * NAV_DOCK_S, NAV_DOCK_XY[1] + rise * 0.5, NAV_DOCK_S, i, cur, done, a * out)


# ---------------------------------------------------------------- LH3
def ch3(c, t):
    def anim(cc, tt):
        a = enter(tt, 51.80, 0.5)[0]
        if a <= 0:
            return
        bx, by, bw, bh = CH_TX, 1700, 1840, 250
        soft_shadow(cc, bx, by, bw, bh, 48, a=0.1 * a, sigma=30, dy=12)
        cc.drawRRect(rrect(bx, by, bw, bh, 48), paint(WHITE, a))
        cc.drawRRect(rrect(bx, by, bw, bh, 48), stroke(HAIR, 3, a))
        send_button(cc, bx + bw - 100, by + bh / 2, press_at(tt, [CH3_FLY[1]]), a)
        xs = task_chips_layout(bx + bw / 2 - 150, 1520, 66, TASKS)
        in_xs = task_chips_layout(bx + 600, by + bh / 2, 56, TASKS, 24)
        for i, nm in enumerate(TASKS):
            ea, er, _ = enter(tt, 51.85 + i * 0.1, 0.4)
            f = ease_in_out((tt - CH3_FLY[0] - i * 0.06) / 0.4)
            x = lerp(xs[i], in_xs[i], f)
            y = lerp(1520 + er, by + bh / 2, f)
            chip(cc, x, y, nm, lerp(66, 56, f), INK, mix(CREAM_2, PEACH, f), None, ea)
    chapter_page(c, t, CH3, 3, "3-lifehack", CH3_L, anim)


def f3(c, t):
    def left(cc):
        w, h = LFT_W, 880
        card(cc, w, h)
        text(cc, "90 %", 70, 300, "serif", 280, ACCENT)
        text(cc, "odam", 70 + tw("90 %", "serif", 280) + 40, 300, "serif", 130, INK)
        for i in range(10):
            x = 140 + (i % 5) * 230
            y = 480 + (i // 5) * 230
            on = smooth((t - F3_90 - i * 0.06) / 0.2)
            rgb = mix(BAR_GREY, ACCENT, on) if i < 9 else BAR_GREY
            icon(cc, "user", x, y, 190, rgb, 1.0, sw=2.2)

    def right(cc):
        w, h = RGT_W, 1180
        card(cc, w, h)
        icon(cc, "lightbulb", 100, 96, 90, ACCENT, sw=2.0)
        text(cc, "xayol", 166, 126, "serif", 92, INK)
        dim = smooth((t - F3_EMAS) / 0.3)
        for i, tp in enumerate(F3_PARTS):
            ea, er, _ = enter(t, tp, 0.4)
            y = 230 + i * 150
            s = f"{i + 1}-qism"
            bw = tw(s, "uisb", 58) + 90
            cc.drawRRect(rrect(w - 70 - bw, y + er, bw, 112, 34), paint(CREAM_2, ea))
            text(cc, s, w - 70 - bw + 45, y + 76 + er, "uisb", 58, INK, ea)
            send_button(cc, 140, y + 56 + er, 0.8, ea)
        for j, (lbl, tj) in enumerate((("tezroq", F3_TEZ), ("yaxshiroq", F3_YAX))):
            ea, er, _ = enter(t, tj - 0.15, 0.4)
            y = 760 + j * 170
            text(cc, lbl, 80, y + 80 + er, "serif", 110, mix(INK, MUTED, dim), ea)
            if t < F3_YOQ:
                badge(cc, w - 140, y + 46, 62, t, tj)
            else:
                badge(cc, w - 140, y + 46, 62, t, F3_YOQ + j * 0.08, RED, cross=True)
        if dim > 0:
            cc.drawLine(70, 845, 70 + (w - 280) * ease_in_out((t - F3_EMAS) / 0.3), 845, stroke(RED, 14, 0.9))
            cc.drawLine(70, 1015, 70 + (w - 280) * ease_in_out((t - F3_EMAS - 0.08) / 0.3), 1015, stroke(RED, 14, 0.9))
    shown(c, t, F3_90 - 0.15, 59.20, LFT_X, 560, LFT_W, 880, left)
    shown(c, t, F3_XAYOL, F3_OUT, RGT_X, 360, RGT_W, 1180, right)


LANE_L = (190, 170, 1680, 1830)
LANE_R = (1970, 170, 1680, 1830)


def lane_frame(c, x, y, w, h, title, a=1.0):
    c.save()
    c.translate(x, y)
    c.saveLayerAlpha(None, int(255 * a))
    card(c, w, h, fill=CREAM)
    text(c, title, 80, 150, "serif", 120, INK)
    c.restore()
    c.restore()


def s_race(c, t):
    page(c)
    la, lr, _ = enter(t, B4[0] + 0.3, 0.6)
    ra = enter(t, B4[0] + 0.45, 0.6)[0]
    # ---- left lane: split prompts, each one re-reads the whole context
    x, y, w, h = LANE_L
    lane_frame(c, x, y, w, h, "Boʻlib-boʻlib", la)
    c.save()
    c.translate(x, y)
    c.saveLayerAlpha(None, int(255 * la))
    lit = None
    for s in L_SENDS:
        k = sweep_k(t, s + 0.15, 0.55)
        if k is not None:
            lit = k
    doc_block(c, 80, 240, w - 160, 430, 1.0, lit, "kontekst", 4)
    nsent = sum(1 for s in L_SENDS if t >= s)
    for i in range(3):
        ea = smooth((t - L_SENDS[i] + 0.6) / 0.3)
        if ea > 0:
            s = f"{i + 1}-qism"
            sent = smooth((t - L_SENDS[i]) / 0.25)
            bx = 80 + i * 500
            c.drawRRect(rrect(bx, 720 - sent * 20, 440, 110, 34), paint(mix(WHITE, CREAM_2, sent), ea))
            c.drawRRect(rrect(bx, 720 - sent * 20, 440, 110, 34), stroke(HAIR, 3, ea))
            text(c, s, bx + 50, 795 - sent * 20, "uisb", 58, INK, ea)
            if sent > 0.5:
                tick(c, bx + 380, 775 - sent * 20, 36, GREEN, sent)
    coins_l = sum(clamp((t - s - 0.7) / 0.5) * 3 for s in L_SENDS)
    coin_stack(c, 300, 1720, coins_l, 105)
    tok_l = sum(roll(0, 1200, t, s + 0.7, 0.5) for s in L_SENDS)
    text(c, f"{fmt(tok_l)} token", 520, 1560, "serif", 120, mix(INK, RED, smooth((t - R_COINS) / 0.4)))
    # its result: still loading while the other lane finishes
    rx_, ry_ = 520, 1080
    if t >= L_SENDS[-1] + 0.8:
        a2 = enter(t, L_SENDS[-1] + 0.8, 0.5)[0]
        c.drawRRect(rrect(rx_, ry_, 1000, 300, 36), paint(WHITE, a2))
        c.drawRRect(rrect(rx_, ry_, 1000, 300, 36), stroke(HAIR, 3, a2))
        done = smooth((t - L_RESULT) / 0.3)
        if done < 1:
            ang = (t * 360) % 360
            p = skia.Path()
            p.addArc(skia.Rect.MakeXYWH(rx_ + 60, ry_ + 90, 120, 120), ang, 260)
            c.drawPath(p, stroke(ACCENT, 14, a2 * (1 - done)))
            text(c, "natija…", rx_ + 230, ry_ + 175, "uisb", 70, GREY, a2 * (1 - done))
        if done > 0:
            for i, lw_ in enumerate([0.8, 0.6]):
                c.drawRRect(rrect(rx_ + 60, ry_ + 80 + i * 90, 880 * lw_, 40, 20), paint(SKEL, done))
    c.restore()
    c.restore()
    # ---- right lane: all tasks + full context in one prompt, read once
    x, y, w, h = LANE_R
    lane_frame(c, x, y, w, h, "Birdan", ra)
    c.save()
    c.translate(x, y)
    c.saveLayerAlpha(None, int(255 * ra))
    doc_block(c, 80, 240, w - 160, 430, 1.0, sweep_k(t, R_READ[0], R_READ[1] - R_READ[0]), "kontekst", 4)
    if t >= R_GETS:
        badge(c, w - 150, 300, 70, t, R_GETS)
    # the composer: three task chips and the context chip fly in, sent on "birdan bersangiz"
    cy0 = 720
    sent = smooth((t - R_SEND) / 0.3)
    c.drawRRect(rrect(80, cy0, w - 160, 250, 40), paint(mix(WHITE, CREAM_2, sent)))
    c.drawRRect(rrect(80, cy0, w - 160, 250, 40), stroke(HAIR, 3))
    send_button(c, w - 170, cy0 + 125, press_at(t, [R_SEND]), 1 - sent)
    if sent > 0:
        tick(c, w - 170, cy0 + 125, 60, GREEN, sent)
    names = TASKS + ["kontekst"]
    outs = task_chips_layout(w / 2, 1080, 62, names, 30)
    ins = task_chips_layout(w / 2 - 110, cy0 + 125, 50, names, 18)
    for i, nm in enumerate(names):
        t0 = R_TASKS + i * 0.1 if i < 3 else R_CTX
        ea, er, _ = enter(t, t0 - 0.1, 0.35)
        f = ease_in_out((t - t0 - 0.3) / 0.4)
        cx_, cy_ = lerp(outs[i], ins[i], f), lerp(1080 + er, cy0 + 125, f)
        chip(c, cx_, cy_, nm, lerp(62, 50, f), INK, mix(CREAM_2, PEACH, f) if i < 3 else mix(WHITE, PEACH, f),
             "file-text" if i == 3 else None, ea)
    coins_r = clamp((t - R_COINS) / 0.6) * 3
    coin_stack(c, 300, 1720, coins_r, 105)
    tok_r = roll(0, 1200, t, R_COINS, 0.6)
    text(c, f"{fmt(tok_r)} token", 520, 1560, "serif", 120, mix(INK, GREEN, smooth((t - R_COINS - 0.3) / 0.4)))
    if t >= R_RESULT:
        a2 = enter(t, R_RESULT, 0.5)[0]
        rx_, ry_ = 520, 1080
        c.drawRRect(rrect(rx_, ry_, 1000, 300, 36), paint(WHITE, a2))
        c.drawRRect(rrect(rx_, ry_, 1000, 300, 36), stroke(GREEN, 4, a2))
        for i, lw_ in enumerate([0.8, 0.6]):
            c.drawRRect(rrect(rx_ + 60, ry_ + 80 + i * 90, 880 * lw_, 40, 20), paint(SKEL, a2))
        if t >= R_FAST - 0.1:
            chip(c, rx_ + 800, ry_ - 10, "tezroq", 58, WHITE, GREEN, "timer", enter(t, R_FAST - 0.1, 0.4)[0], border=None, icon_rgb=WHITE)
    c.restore()
    c.restore()


def f4(c, t):
    def fn(cc):
        w, h = RGT_W, 760
        card(cc, w, h)
        card_head(cc, "Claude")
        by, bh = 470, 210
        cc.drawRRect(rrect(56, by, w - 112, bh, 40), paint(WHITE))
        cc.drawRRect(rrect(56, by, w - 112, bh, 40), stroke(HAIR, 3))
        send_button(cc, w - 140, by + bh / 2, 0.9)
        outs = task_chips_layout(w / 2, 300, 58, TASKS, 26)
        ins = task_chips_layout(w / 2 - 90, by + bh / 2, 50, TASKS, 16)
        for i, nm in enumerate(TASKS):
            ea, er, _ = enter(t, F4_CHIPS + i * 0.1, 0.4)
            f = ease_in_out((t - F4_ONE - i * 0.06) / 0.4)
            chip(cc, lerp(outs[i], ins[i], f), lerp(300 + er, by + bh / 2, f), nm, lerp(58, 50, f), INK, mix(CREAM_2, PEACH, f), None, ea)
        badge(cc, w - 110, 96, 62, t, F4_OK)
    shown(c, t, F4_IN, F4_OUT, RGT_X, 520, RGT_W, 760, fn)


_RCOLS = [2080, 2620, 3160]


def s_reload(c, t):
    page(c)
    a = enter(t, B5[0] + 0.3, 0.6)[0]
    lit = None
    for r in RELOADS:
        k = sweep_k(t, r, 0.42)
        if k is not None:
            lit = k
    k = sweep_k(t, ONCE[0], ONCE[1] - ONCE[0])
    if k is not None:
        lit = k
    doc_block(c, 260, 330, 1250, 1560, a, lit, "kontekst", 9)
    # three reloads: each one a ↻ and a stack of coins; on "kamaytiradi" two of them go
    gone = ease_in_out((t - KAM) / 0.6)
    fade_cols = 1 - smooth((t - RL_LIM + 0.3) / 0.4)
    for i, x in enumerate(_RCOLS):
        ea, er, _ = enter(t, RELOADS[i] - 0.1, 0.4)
        if ea <= 0:
            continue
        k_out = gone if i > 0 else 0.0
        al = ea * (1 - smooth(k_out * 1.3)) * fade_cols
        dy = -k_out * 500
        c.save()
        c.translate(0, dy)
        c.drawCircle(x, 1020 + er, 120, paint(WHITE, al))
        c.drawCircle(x, 1020 + er, 120, stroke(HAIR, 3, al))
        p = skia.Path()
        p.addArc(skia.Rect.MakeXYWH(x - 62, 1020 + er - 62, 124, 124), -60, 290)
        c.drawPath(p, stroke(ACCENT, 14, al))
        ang = math.radians(-60)
        hx, hy = x + 62 * math.cos(ang), 1020 + er + 62 * math.sin(ang)
        c.drawLine(hx, hy, hx - 34, hy - 10, stroke(ACCENT, 14, al))
        c.drawLine(hx, hy, hx + 4, hy + 34, stroke(ACCENT, 14, al))
        ctext(c, f"{i + 1}-marta", x, 1250 + er, "uisb", 60, GREY, al)
        coin_stack(c, x, 1880, 5 * clamp((t - RELOADS[i] - 0.1) / 0.45), 110, al)
        c.restore()
    if t >= X23 - 0.05:
        ea, er, _ = enter(t, X23 - 0.05, 0.5)
        s = "2–3×"
        x0 = 2620 - tw(s + " kam", "serif", 300) / 2
        text(c, s, x0, 640 + er, "serif", 300, ACCENT, ea * fade_cols)
        ka = enter(t, KAM, 0.4)[0]
        text(c, " kam", x0 + tw(s, "serif", 300), 640 + er, "serif", 300, INK, ka * fade_cols)
    if t >= RL_LIM - 0.2:
        s_ = 1.15
        la, lr, _ = enter(t, RL_LIM - 0.2, 0.6)
        c.save()
        c.translate(1960, 620 + lr)
        c.scale(s_, s_)
        c.saveLayerAlpha(None, int(255 * la))
        draw_limit(c, t, [(RL_LIM, 80)], tag=(RL_TEJAB, "ok"))
        c.restore()
        c.restore()


def ch4(c, t):
    def anim(cc, tt):
        a = enter(tt, 97.80, 0.5)[0]
        if a <= 0:
            return
        fx, fy = CH_TX + 1500, 1760
        folder(cc, fx, fy, 420, a, open_=smooth((tt - CH4_FLY[0]) / 0.25) * (1 - smooth((tt - CH4_FLY[1] - 0.1) / 0.25)))
        ctext(cc, "Projects", fx, fy + 260, "uisb", 64, GREY, a)
        for i, ext in enumerate(("PDF", "DOCX", "XLSX")):
            ea, er, _ = enter(tt, 97.85 + i * 0.1, 0.4)
            f = ease_in_out((tt - CH4_FLY[0] - i * 0.07) / 0.38)
            x = lerp(CH_TX + 180 + i * 330, fx, f)
            y = lerp(1760 + er, fy - 40, f) - math.sin(math.pi * f) * 200
            file_icon(cc, x, y, lerp(300, 150, f), ext, ea * (1 - smooth((f - 0.75) * 4)))
    chapter_page(c, t, CH4, 4, "4-lifehack", CH4_L, anim)


# ---------------------------------------------------------------- LH4 on his face: who uploads files
def f5(c, t):
    for lbl, ic, t0, y in (("Student", "graduation-cap", F5_STUDENT, 640), ("Kompaniya", "building-2", F5_COMPANY, 900)):
        def fn(cc, lbl=lbl, ic=ic):
            chip(cc, 560, 110, lbl, 96, INK, CREAM, ic, 1.0, icon_rgb=ACCENT)
        shown(c, t, t0, 105.00, LFT_X + 60, y, 1120, 220, fn)
    if t < F5_FILES - 0.1 or t >= F5_OUT + 0.45:
        return
    out = 1 - smooth((t - F5_OUT) / 0.45)
    comp_a = enter(t, F5_COMP, 0.5)[0] * out
    cx0, cy0, cw, ch = RGT_X, 1380, RGT_W, 300
    if comp_a > 0:
        soft_shadow(c, cx0, cy0, cw, ch, 48, a=0.18 * comp_a)
        c.drawRRect(rrect(cx0, cy0, cw, ch, 48), paint(WHITE, comp_a))
        c.drawRRect(rrect(cx0, cy0, cw, ch, 48), stroke(HAIR, 3, comp_a))
        draw_sprite(c, "claude", cx0 + 90, cy0 + 90, 80, comp_a, shadow=False)
        text(c, "Claudeʼga yozing", cx0 + 150, cy0 + 112, "ui", 64, (172, 168, 160), comp_a)
        send_button(c, cx0 + cw - 100, cy0 + ch - 90, 0.9, comp_a)
    for i, ext in enumerate(("PDF", "DOCX", "XLSX")):
        ea, er, _ = enter(t, F5_FILES + i * 0.12, 0.45)
        f = ease_in_out((t - F5_UP[0] - i * 0.07) / 0.45)
        x0, y0 = RGT_X + 230 + i * 360, 800
        x1, y1 = cx0 + 160 + i * 150, cy0 + 200
        x = lerp(x0, x1, f)
        y = lerp(y0 + er, y1, f) - math.sin(math.pi * f) * 120
        file_icon(c, x, y, lerp(460, 120, f), ext, ea * out)
        if f < 0.3:
            for tb, ic, which in ((F5_EDIT, "pencil", 1), (F5_INFO, "search", 0)):
                if i == which and t >= tb:
                    ba = enter(t, tb, 0.35)[0] * (1 - smooth(f * 4))
                    c.drawCircle(x + 140, y - 190, 70, paint(ACCENT, ba))
                    icon(c, ic, x + 140, y - 190, 76, WHITE, ba, sw=2.4)


# ---------------------------------------------------------------- B6: the cache, then the book uploaded into four chats
KX, KY = 1000, 1100


def s_kesh(c, t):
    page(c)
    tok = roll(0, 48000, t, K_READ[0], K_READ[1] - K_READ[0]) + sum(roll(0, 6000, t, m + 0.2, 0.5) for m in K_MSGS)
    counter_pill(c, W - 120, 90, tok)
    fold = ease_in_out((t - K_FOLD[0]) / (K_FOLD[1] - K_FOLD[0]))
    if fold < 1:
        a = enter(t, B6[0] + 0.3, 0.6)[0] * (1 - smooth((fold - 0.7) * 3.3))
        c.save()
        c.translate(KX, KY)
        c.scale(1 - 0.85 * fold, 1 - 0.85 * fold)
        c.translate(-KX, -KY)
        doc_block(c, KX - 650, KY - 820, 1300, 1640, a, sweep_k(t, K_READ[0], K_READ[1] - K_READ[0]), "hisobot.pdf", 10)
        c.restore()
    if fold > 0:
        lit = max([math.exp(-max(0.0, t - m - 0.1) / 0.3) if t >= m else 0.0 for m in K_MSGS + [K_REREAD]] + [0.0])
        kesh_box(c, KX, KY, lerp(260, 900, ease_out(fold)), smooth(fold * 2), lit)
    # the chat: every message re-reads the cache
    if t >= K_MSGS[0] - 0.6:
        msgs = [Msg("u", K_MSGS[0] - 0.4, lines=[0.5]), Msg("c", K_MSGS[0] - 0.3, lines=[0.86, 0.6])] + [
            Msg("u", m, lines=[0.4 + 0.1 * i]) for i, m in enumerate(K_MSGS)]
        draw_thread(c, msgs, t, 2050, 420, 1550, 1500, 1.15)
        for m in K_MSGS:
            for j in range(4):
                coin_fly(c, (KX + 200, KY - 100), (W - 380, 150), (t - m - 0.1 - j * 0.05) / 0.5, 55, 300)
    if t >= K_REREAD:
        ra = enter(t, K_REREAD, 0.4)[0]
        chip(c, KX, KY + 560, "qaytadan oʻqiydi", 72, WHITE, ACCENT, None, ra, border=None)


CHAT4_X = [250 + i * 860 for i in range(4)]


def s_four(c, t):
    page(c)
    cw, ch, cy = 760, 980, 320
    again = [clamp((t - FOUR_AGAIN - i * 0.1) / 0.5) for i in range(4)]
    for i, x in enumerate(CHAT4_X):
        ea, er, _ = enter(t, S_FOUR + 0.2 + i * 0.08, 0.5)
        c.save()
        c.translate(x, cy + er)
        c.saveLayerAlpha(None, int(255 * ea))
        card(c, cw, ch, fill=WHITE)
        draw_sprite(c, "claude", 80, 80, 70, shadow=False)
        text(c, f"{i + 1}-chat", 140, 104, "serif", 76, INK)
        c.drawLine(0, 160, cw, 160, stroke(HAIR, 3))
        up = UPLOADS[i]
        landed = smooth((t - up - 0.45) / 0.2)
        if landed > 0:
            file_icon(c, cw / 2, 420, 300, "PDF", landed, label="kitob" if t >= KITOB else "PDF")
            if t >= KITOB:
                ka = enter(t, KITOB + i * 0.06, 0.3)[0]
                c.drawCircle(cw / 2 + 140, 300, 60, paint(ACCENT, ka))
                icon(c, "book-open", cw / 2 + 140, 300, 66, WHITE, ka, sw=2.2)
        for lit in (sweep_k(t, up + 0.5, 0.6), sweep_k(t, FOUR_AGAIN + i * 0.1, 0.5)):
            if lit is not None:
                yy = lerp(180, ch - 30, lit)
                c.drawRect(skia.Rect.MakeXYWH(10, yy - 4, cw - 20, 8), paint(ACCENT))
        for j, lw_ in enumerate([0.85, 0.6, 0.75]):
            c.drawRRect(rrect(60, 660 + j * 80, (cw - 120) * lw_, 34, 17), paint(SKEL, landed))
        c.restore()
        c.restore()
        n = 6 * clamp((t - up - 0.9) / 0.5) + 4 * again[i]
        coin_stack(c, x + cw / 2, 1950, n, 130)
        if n > 0:
            ctext(c, f"{fmt(roll(0, 120000, t, up + 0.9, 0.5) + roll(0, 60000, t, FOUR_AGAIN + i * 0.1, 0.5))}", x + cw / 2, 2050,
                  "uisb", 62, GREY)
    # the book flying into each chat
    for i, up in enumerate(UPLOADS):
        f = (t - up) / 0.45
        if 0 < f < 1:
            e = ease_in_out(f)
            x = lerp(W / 2, CHAT4_X[i] + cw / 2, e)
            y = lerp(-250, cy + 420, e)
            file_icon(c, x, y, 300, "PDF", 1.0, label="kitob" if t >= KITOB else "PDF")
    if t >= FOUR_TOTAL[0]:
        a, rise, _ = enter(t, FOUR_TOTAL[0], 0.5)
        v = roll(0, 720000, t, FOUR_TOTAL[0], FOUR_TOTAL[1] - FOUR_TOTAL[0])
        count_pill(c, W / 2, 80 + rise, fmt(v), "token", 1.0, a, 100)


# ---------------------------------------------------------------- LH4 back on his face: one file or many
def f6(c, t):
    if t < F6_ONE - 0.1 or t >= F6_OUT + 0.45:
        return
    out = 1 - smooth((t - F6_OUT) / 0.45)
    exts = ["PDF", "DOCX", "XLSX", "PDF", "TXT"]
    for i, ext in enumerate(exts):
        t0 = F6_ONE if i == 0 else F6_MANY + (i - 1) * 0.08
        ea, er, _ = enter(t, t0 - 0.1, 0.4)
        spread = ease_out((t - F6_MANY) / 0.5)
        x = LFT_X + 600 + (i - 2) * 230 * spread
        y = 1000 + er + abs(i - 2) * 40 * spread
        c.save()
        c.translate(x, y)
        c.rotate((i - 2) * 8 * spread)
        file_icon(c, 0, 0, 480, ext, ea * out)
        c.restore()


# ---------------------------------------------------------------- B7: a claude.ai Project
KN_X, KN_Y, KN_W, KN_H = 2520, 170, 1160, 1830
FILE_NAMES = ["darslik_1.pdf", "konspekt.docx", "jadval.xlsx", "maqola.pdf", "eslatma.txt", "loyiha.docx", "hisobot.pdf", "reja.xlsx",
              "darslik_2.pdf", "test.docx", "natija.xlsx", "kitob.pdf", "slayd.pdf", "savol.txt", "javob.docx", "daftar.pdf",
              "budjet.xlsx", "tahlil.pdf", "insho.docx", "lugʻat.txt"]


def s_project(c, t):
    page(c, rail=True)
    a, rise, _ = enter(t, B7[0] + 0.3, 0.6)
    c.save()
    c.translate(0, rise)
    c.saveLayerAlpha(None, int(255 * a))
    x0 = 330
    text(c, "Projects  ›", x0, 230, "uisb", 58, GREY)
    folder(c, x0 + 60, 360, 110)
    text(c, "Mening loyiham", x0 + 150, 400, "serif", 130, INK)
    badge(c, x0 + 160 + tw("Mening loyiham", "serif", 130) + 80, 355, 60, t, P_ZOR)
    composer(c, x0, 520, 2050, 260, t, None, size=72)
    msgs = [Msg("u", P_ASK[0], lines=[0.5]), Msg("u", P_ASK[1], lines=[0.38]), Msg("c", P_REPLY, lines=[0.92, 0.84, 0.66])]
    draw_thread(c, msgs, t, x0 + 40, 880, 1960, 700, 1.2)
    # the knowledge panel
    c.save()
    c.translate(KN_X, KN_Y)
    card(c, KN_W, KN_H, fill=WHITE)
    text(c, "Project knowledge", 60, 120, "uisb", 66, INK)
    nfiles = sum(1 for i in range(20) if t >= P_FILES + i * 0.06)
    pill(c, KN_W - 60 - (tw("20 fayl", "uisb", 50) + 80) / 2, 98, f"{nfiles} fayl", "uisb", 50, WHITE, ACCENT, pad=40, h=90)
    kesh = ease_in_out((t - P_KESH[0]) / (P_KESH[1] - P_KESH[0]))
    for i, nm in enumerate(FILE_NAMES):
        ea, er, _ = enter(t, P_FILES + i * 0.06, 0.35)
        if ea <= 0:
            continue
        col_i, row = i % 2, i // 2
        fx, fy = 60 + col_i * 540, 220 + row * 150
        tx_, ty_ = KN_W / 2, 1450
        x = lerp(fx, tx_ - 240, kesh)
        y = lerp(fy + er * 0.5, ty_, kesh)
        al = ea * (1 - smooth((kesh - 0.6) * 2.5))
        ext = nm.rsplit(".", 1)[1].upper()
        c.drawRRect(rrect(x, y, 500, 120, 24), paint(CREAM, al))
        file_icon(c, x + 60, y + 60, 90, ext, al, label=" ")
        name_size = 44
        text(c, nm, x + 120, y + 76, "ui", name_size, INK, al)
    lit = sweep_k(t, P_ONCE[0], P_ONCE[1] - P_ONCE[0])
    if lit is not None:
        yy = lerp(200, 1730, lit)
        c.drawRect(skia.Rect.MakeXYWH(20, yy - 4, KN_W - 40, 8), paint(ACCENT))
    if t >= P_ONCE[1]:
        oa = enter(t, P_ONCE[1], 0.4)[0] * (1 - smooth((kesh - 0.3) * 3))
        chip(c, KN_W / 2, 1640, "1 marta oʻqildi", 62, WHITE, ACCENT, None, oa, border=None)
    if kesh > 0:
        lit_k = max([math.exp(-max(0.0, t - m - 0.1) / 0.35) if t >= m else 0.0 for m in P_ASK] + [0.0])
        kesh_box(c, KN_W / 2, 1100, lerp(250, 640, ease_out(kesh)), smooth(kesh * 2), lit_k, "kesh · 20 fayl")
    c.restore()
    # the limit, untouched while the answers read the cache
    lx, ly, ls = 1460, 1440, 0.75
    if t >= P_ASK[0] - 0.3:
        la, lr, _ = enter(t, P_ASK[0] - 0.3, 0.5)
        c.save()
        c.translate(lx, ly + lr)
        c.scale(ls, ls)
        c.saveLayerAlpha(None, int(255 * la))
        ring = smooth((t - P_LIMIT) / 0.25)
        if ring > 0:
            c.drawRRect(rrect(-18, -18, LIM_W + 36, LIM_H + 36, 66), stroke(GREEN, 8, ring))
        draw_limit(c, t, [(P_ASK[0], 80)], tag=(P_FREE, "ok_plain"))
        c.restore()
        c.restore()
    for m in P_ASK:
        for j in range(4):
            coin_fly(c, (KN_X + KN_W / 2, KN_Y + 1100), (x0 + 1500, 960), (t - m - 0.2 - j * 0.06) / 0.55, 50, 260)
    c.restore()
    c.restore()


# ---------------------------------------------------------------- the end: the navigator, 4 done, held
def f7(c, t):
    def fn(cc):
        w, h = RGT_W, 420
        card(cc, w, h)
        folder(cc, 140, 210, 170)
        text(cc, "Projects", 270, 205, "serif", 110, INK)
        text(cc, "20 fayl · 1 marta oʻqiladi", 270, 300, "ui", 54, GREY)
        badge(cc, w - 110, 110, 60, t, F7_ZOR)
    shown(c, t, F7_IN, None, RGT_X, 780, RGT_W, 420, fn)


def face_overlays(c, t):
    # the first frames continue part 1's last one: limit "Tejaldi", lifehack 1 done
    if t < 0.9:
        shown(c, t, -5, None, RGT_X, 460, LIM_W, LIM_H, lambda cc: draw_limit(cc, 99.0, [(0, 78)], tag=(0, "ok")))
        nav_face(c, t, 1, -5, -5)
    f1(c, t)
    lim_card_face(c, t, F2_IN, F2_OUT, 78, F2_TEJAB)
    nav_face(c, t, 2, F2_IN - 0.2, F2_TEJAB, F2_OUT)
    f3(c, t)
    f4(c, t)
    f5(c, t)
    f6(c, t)
    nav_face(c, t, 4, F7_IN - 0.3, F7_ZOR)
    f7(c, t)


STRETCHES = [
    (B1, [(B1[0], ch2), (S_CHATS, s_chats), (S_COINS, s_coins), (S_HALF, s_half)]),
    (B2, [(B2[0], s_new), (S_SUM, s_sum)]),
    (B3, [(B3[0], ch3)]),
    (B4, [(B4[0], s_race)]),
    (B5, [(B5[0], s_reload), (CH4_PUSH, ch4)]),
    (B6, [(B6[0], s_kesh), (S_FOUR, s_four)]),
    (B7, [(B7[0], s_project)]),
]

MOVES = [(a, a + TIN, 8) for (a, b), _ in STRETCHES] + [(b - TOUT, b, 8) for (a, b), _ in STRETCHES] + [
    (ts, ts + 0.6, 10) for _, sc in STRETCHES for ts, _ in sc[1:]] + [
    (FRESH, FRESH + 0.6, 8), (NEW_OPEN, NEW_OPEN + 0.6, 8), (FLY[0], FLY[1], 6), (SPENT, SPENT + 0.7, 6), (SQUASH[0], SQUASH[1], 6),
    (CH2, CH2 + 0.75, 6), (CH3, CH3 + 0.75, 6), (CH4, CH4 + 0.75, 6)]
ACTIVE_FROM = 0.0


# ---------------------------------------------------------------- frame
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
            push_scenes(c, t, scenes)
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
        sheet.paste(still(t).resize((tw_, th_), Image.LANCZOS), (i % cols * tw_, i // cols * th_))
    sheet.save(f"{SP}/prev/{name}.jpg", quality=90)


def full(out_path, f0=0, f_end=NFRAMES):
    """frames f0..f_end-1 (so the render can run in chunks joined with the concat demuxer)"""
    dec = subprocess.Popen(decode_cmd(("-ss", f"{f0 / FPS:.5f}") if f0 else (), ("-frames:v", str(f_end - f0))),
                           stdout=subprocess.PIPE, bufsize=W * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-threads", "4",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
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
        if i % 60 == 0:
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
