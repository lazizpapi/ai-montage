"""3 (sourses/caludec/3.mp4, 10.01 s, 3840x2160 29.97 fps, no jump cut): the Claude Code course, clip 3: a Local session lives
inside your own computer; another computer or your phone can't control it unless Remote Control is on. The clusag look on the
clusag kit (../clusag_kit/kit.py), drawn and moved with 5ccd's craft (the skill's "Drawing and motion craft", 2026-11-23): objects
in layers with real contents, two-part warm shadows, critically damped springs, one camera, things out of / into things, drift.
The craft pieces (spring, seg, shadow2, round_poly, reveal, layer, picker, app_icon ...) are 5ccd's; cc_mark, the glyphs, x_disc,
toggle, put are 1ccd's; the frame code is 5ccd's with clip 2's page as the opening.

  B  0.00-end   (opens on clip 2's held Cloud page, assets/c2_last.png, pushed out on "Bunda"; without that file: a window-in from
                his face) a desk computer drops in, Claude Code wakes on its screen, `claude` types, the welcome box; a house builds
                round it (facade + window, roof, door), the camera settles on the house; Kod / Agent / App drop into the screen; the
                app's dark "Local" picker flies onto the roof; the camera pulls back; the other computer slides in (its lid opens),
                the phone rises; dashed lines to the door, packets run, "Ulanmoqda…" -> a red ✗ on each line, "Ulanmadi"; a dark
                "Remote Control" plate drops onto the door, its switch off; a ring on "yoqilmasa"; held, drifting

usage: render.py sheet NAME t1 t2 ...  |  render.py strip NAME t0 t1 n  |  render.py still t  |  render.py full OUT.mp4 [f0 f1]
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
SRC = f"{ROOT}/sourses/caludec/3.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 300
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt, MMS_FA)
TIN = 0.78
C2_LAST = f"{SP}/assets/c2_last.png"     # clip 2's last frame (prep.py c2last); clip 2 ends held on its Cloud page
OPEN_ON_C2 = os.path.exists(C2_LAST)
B = (0.0, 999.0) if OPEN_ON_C2 else (0.03, 999.0)   # one page to the end (no jump cut)
PUSH0 = 0.14                    # "Bunda" 0.02     clip 2's page slides out, this one in

# "Bunda biz agar desktop kompyuterdagisi, boya aytganim, oʻzimizning kompyuterimizning ichida yashaydi,"
P_MON = 0.52                    # "desktop" 0.62   the desk computer drops in
P_WAKE = 0.85                   # "kompyuterdagisi" 0.80   Claude Code wakes on its screen
P_TYPE = (1.36, 1.80)           # "boya aytganim"  `claude` types
P_WELCOME = 1.90                # the welcome box
P_HOUSE = 2.00                  # "oʻzimizning" 2.00   the house builds round it: facade + window
P_ROOF = 2.20                   # the roof drops on
P_DOOR = 2.40                   # "kompyuterimizning" 2.40   the door
CAM1 = (2.00, 2.75)             # the camera settles on the house
P_ITEMS = [3.00, 3.10, 3.20]    # "ichida" 3.02    Kod, Agent, App drop into the screen (clip 2: "kodlar, agentlar, app'lar")
P_LOCAL = (3.24, 3.86)          # "yashaydi" 3.28  the app's "Local" picker flies onto the roof
# "va biz hech qanaqasiga boshqa kompyuter orqali, telefonimiz orqali, bu narsani boshqara olmaymiz,"
CAM2 = (3.58, 4.45)             # "va biz" 3.58    the camera pulls back
P_LAPTOP = 4.90                 # "boshqa kompyuter" 4.99   the other computer slides in, its lid opens
P_PHONE = 6.00                  # "telefonimiz" 6.07   the phone rises
P_LINES = (6.95, 7.40)          # "bu narsani" 6.97    dashed lines to the door
P_RUN = (7.42, 7.95)            # "boshqara" 7.45      packets run, "Ulanmoqda…"
P_NO = [7.95, 8.05]             # "olmaymiz" 7.95      a red ✗ on each line, "Ulanmadi"; the devices dim
# "agar Remote Control yoqilmasa."
P_RC = 8.86                     # "Remote Control" 8.95   a dark Remote Control plate drops onto the door, its switch off
P_RING = 9.49                   # "yoqilmasa" 9.49    a ring on the switch (it stays off); held

MOVES = ([(PUSH0, PUSH0 + 0.6, 8)] if OPEN_ON_C2 else [(B[0], B[0] + TIN, 8)]) + [
    (P_MON, P_MON + 0.35, 4), (CAM1[0], CAM1[1], 6), (P_ROOF, P_ROOF + 0.35, 4), (P_LOCAL[0], P_LOCAL[1], 8),
    (CAM2[0], CAM2[1], 8), (P_LAPTOP, P_LAPTOP + 0.5, 6), (P_PHONE, P_PHONE + 0.5, 6), (P_RUN[0], P_RUN[1], 4),
    (P_RC, P_RC + 0.4, 6)]
ACTIVE_FROM = 0.0 if OPEN_ON_C2 else B[0]

SFX = [  # (time, kind, peak dB, pan) at clip 1's levels; sfx.py lowers them all by GAIN_DB (this clip's voice is 7.7 dB quieter)
    ((PUSH0 if OPEN_ON_C2 else B[0]) + 0.05, "swish", -30, 0.0), (P_MON + 0.14, "thump", -29, -0.2),
    (P_WELCOME + 0.02, "tick", -34, -0.2), (P_HOUSE + 0.1, "swish", -33, 0.0), (P_ROOF + 0.16, "thump", -29, 0.0),
    (P_ITEMS[1] + 0.12, "pop", -32, -0.2), (P_LOCAL[1] - 0.02, "click", -28, -0.1), (CAM2[0] + 0.05, "swish", -32, 0.0),
    (P_LAPTOP + 0.2, "pop", -31, 0.5), (P_PHONE + 0.2, "pop", -31, 0.45), (P_NO[0], "scratch", -30, 0.3),
    (P_RC + 0.22, "clunk", -28, 0.0), (P_RING, "tick", -33, 0.0)]
