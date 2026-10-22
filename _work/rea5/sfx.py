"""REA 5 sound effects -> sfx.wav (48 kHz stereo, clip length): a tiny mouse click on Like and on Subscribe (1.4's),
and a short airy swish that rises into the cut as the camera dives into the monitor (left).
Times, levels and pans come from render.SFX."""
import math
import os
import wave

import numpy as np

from render import END, SFX, SP

SR = 48000
rng = np.random.default_rng(7)


def click():
    n = int(0.085 * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)

    def tick(t0, amp, ring_hz, body_hz):
        tt = t - t0
        on = tt >= 0
        noise = np.diff(rng.standard_normal(n) * np.exp(-np.clip(tt, 0, None) / 0.0006) * on, prepend=0)
        ring = np.sin(2 * np.pi * ring_hz * tt) * np.exp(-np.clip(tt, 0, None) / 0.0028) * on
        body = np.sin(2 * np.pi * body_hz * tt) * np.exp(-np.clip(tt, 0, None) / 0.0055) * on
        return amp * (0.55 * noise + 0.5 * ring + 0.25 * body)

    out += tick(0.0, 1.0, 3300, 1050)        # press
    out += tick(0.052, 0.45, 3900, 1250)     # release
    return out


def swish():
    """0.14 s of noise through a resonant band-pass sweeping 700 -> 3200 Hz, swelling into a 4 ms cut-off (no tail)"""
    n = int(0.14 * SR)
    x = rng.standard_normal(n)
    k = np.arange(n) / n
    fc = 700 * (3200 / 700) ** (k ** 1.5)
    y = np.zeros(n)
    y1 = y2 = 0.0
    q = 2.2
    for i in range(n):                          # state-variable band-pass, retuned per sample
        f = 2 * math.sin(math.pi * fc[i] / SR)
        hp = x[i] - y2 - y1 / q
        y1 += f * hp
        y2 += f * y1
        y[i] = y1
    env = k ** 2.2
    env[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR))
    return y * env


out = np.zeros((int(SR * END) + SR // 10, 2))
for t0, kind, db, pan in SFX:
    x = {"click": click, "swish": swish}[kind]()
    x = x / np.abs(x).max() * 10 ** (db / 20)
    gl, gr = math.cos((pan + 1) * math.pi / 4), math.sin((pan + 1) * math.pi / 4)   # equal-power pan
    gl, gr = gl / max(gl, gr), gr / max(gl, gr)                                      # loud side keeps the peak
    i = int(t0 * SR)
    out[i:i + len(x), 0] += x * gl
    out[i:i + len(x), 1] += x * gr
out = out[:int(SR * END)]
pcm = (np.clip(out, -1, 1) * 32767).astype(np.int16)
with wave.open(os.path.join(SP, "sfx.wav"), "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("sfx.wav", [(round(t, 2), k, db) for t, k, db, _ in SFX], "peak dB", round(20 * np.log10(np.abs(out).max()), 1))
