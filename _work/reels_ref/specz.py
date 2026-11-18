"""python specz.py N T0 T1 [NAME] -> audio/N_z_NAME.png
Zoomed mid + side spectrograms (200 px/s, linear 0-16 kHz on top half, log below) to check what a
sound effect is: whoosh = broadband noise swell, typing = rows of thin clicks, ding/cash register =
ringing tonal lines, pop = short low blob."""
import os
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SR, HOP, NFFT, PXS = 48000, 240, 1024, 200
n, t0, t1 = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
name = sys.argv[4] if len(sys.argv) > 4 else f"{t0:.1f}"
w = wave.open(os.path.join(HERE, "audio", f"{n}_st.wav"))
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768
a, b = int(t0 * SR), int(t1 * SR)
L, R = x[a:b, 0], x[a:b, 1]


def spec(sig):
    win = np.hanning(NFFT).astype(np.float32)
    k = 1 + (len(sig) - NFFT) // HOP
    idx = np.arange(NFFT)[None, :] + HOP * np.arange(k)[:, None]
    return 20 * np.log10(np.abs(np.fft.rfft(sig[idx] * win, axis=1)) / (NFFT / 4) + 1e-9)


freqs = np.fft.rfftfreq(NFFT, 1 / SR)
Hh = 220
fy = np.geomspace(40, 16000, Hh)[::-1]
bins = np.clip(np.searchsorted(freqs, fy), 0, len(freqs) - 1)
Wd = int((t1 - t0) * PXS)
panels = []
for sig in ((L + R) / 2, (L - R) / 2):
    S = spec(sig)
    cols = np.clip((np.arange(Wd) / PXS * SR / HOP).astype(int), 0, S.shape[0] - 1)
    A = np.clip((S[cols][:, bins].T + 100) / 80, 0, 1)
    panels.append((np.stack([A ** 0.7, A ** 1.2, A ** 2.2 * 0.6 + A * 0.4], -1) * 255).astype(np.uint8))
img = Image.new("RGB", (Wd + 50, 2 * Hh + 50), (18, 18, 22))
img.paste(Image.fromarray(panels[0]), (50, 5))
img.paste(Image.fromarray(panels[1]), (50, 15 + Hh))
d = ImageDraw.Draw(img)
font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 12)
d.text((2, 8), "MID", fill="white", font=font)
d.text((2, 18 + Hh), "SIDE", fill="white", font=font)
for f0 in (100, 1000, 4000, 10000):
    y = int(np.argmin(np.abs(fy - f0)))
    d.text((2, 5 + y - 6), f"{f0 // 1000}k" if f0 >= 1000 else "100", fill=(150, 150, 150), font=font)
    d.text((2, 15 + Hh + y - 6), f"{f0 // 1000}k" if f0 >= 1000 else "100", fill=(150, 150, 150), font=font)
t = np.ceil(t0 * 10) / 10
while t <= t1:
    xx = 50 + int((t - t0) * PXS)
    major = abs(t * 2 - round(t * 2)) < 1e-6
    d.line([(xx, 2 * Hh + 18), (xx, 2 * Hh + 26 if major else 2 * Hh + 22)], fill="white")
    if major:
        d.text((xx - 10, 2 * Hh + 28), f"{t:.1f}", fill="white", font=font)
    t = round(t + 0.1, 3)
img.save(os.path.join(HERE, "audio", f"{n}_z_{name}.png"))
print(os.path.join(HERE, "audio", f"{n}_z_{name}.png"), img.size)
