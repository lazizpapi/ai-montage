"""REA 2 prep: cut the phone-screen clips into assets/scr_left.npy and assets/scr_right.npy.

Each is (frames, SCR_H, SCR_W, 3) uint8 at the clip's 29.97 fps, made of one or more segments played back to back.
RIGHT = Claude's Duolingo copy in the iPhone 18 Pro simulator, from the user's screen recording of 2026-10-19 15.23
(screen rect 2112,290 - 2772,1738 of the 2940x1912 recording).
LEFT  = the real Duolingo: the user's phone screen recording creatives/duolingo-vid.MP4 (1320x2868, full range, 13.25 s).
        0-6.50 is the path (all of rea2); 7.0-8.9 is an orange quests popup and Control Center comes down at ~11.6,
        so rea3 continues on 9.45-11.5, the path again.
A segment with crop=None is scaled to cover the screen (centre crop), which suits a phone's own screen recording.

usage: prep.py            (both)  |  prep.py left PATH [start end]   (swap in the real Duolingo recording)
"""
import os
import subprocess
import sys

import numpy as np

SP = os.path.dirname(os.path.abspath(__file__))
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
FPS_STR = "30000/1001"
SCR_W, SCR_H = 420, 921          # 660x1448 simulator screen (0.4558) at 0.636
DUO = os.path.join(os.path.dirname(os.path.dirname(SP)), "creatives", "duolingo-vid.MP4")
REC = os.path.expanduser("~/Documents/screenshots/Screen Recording 2026-10-19 at 15.23.43.mov")
SIM = (2112, 290, 660, 1448)     # x, y, w, h of the simulator screen in REC

RIGHT = [  # (file, start s, end s, crop[, colour range])
    (REC, 1190.0, 1193.4, SIM),  # the path with the owl, still
    (REC, 1207.6, 1213.2, SIM),  # the path scrolls down to "Talk about family" (runs on into rea3)
]
LEFT = [
    (DUO, 0.0, 6.50, None, "pc"),   # popup starts at ~6.53
    (DUO, 9.45, 11.5, None, "pc"),  # popup gone at 9.37
]
LEFT_STANDIN = [  # used before the real recording arrived
    (REC, 1185.0, 1187.5, SIM),  # "Which one of these is coffee?" lesson
    (REC, 1190.0, 1196.5, SIM),  # 9 s in all, so rea3 can carry the phones on
]


def segment(path, a, b, crop, rng="tv"):
    if crop:
        x, y, w, h = crop
        geo = f"crop={w}:{h}:{x}:{y},scale={SCR_W}:{SCR_H}:flags=lanczos"
    else:  # cover the screen, centre crop
        geo = (f"scale={SCR_W}:{SCR_H}:force_original_aspect_ratio=increase:flags=lanczos,"
               f"crop={SCR_W}:{SCR_H}")
    cmd = [FFMPEG, "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", path,
           "-vf", f"fps={FPS_STR},scale=in_color_matrix=bt709:in_range={rng},format=rgb24,{geo}",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, SCR_H, SCR_W, 3)


def build(name, segs):
    arr = np.concatenate([segment(*s) for s in segs])
    np.save(f"{SP}/assets/scr_{name}.npy", arr)
    print(name, arr.shape, f"{len(arr) / (30000 / 1001):.2f} s")


if __name__ == "__main__":
    os.makedirs(f"{SP}/assets", exist_ok=True)
    if len(sys.argv) > 1 and sys.argv[1] == "left":
        a, b = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (0.0, 9.0)
        build("left", [(sys.argv[2], a, b, None)])   # make it >= 9 s: rea3 continues it
    else:
        build("right", RIGHT)
        build("left", LEFT)
