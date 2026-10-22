"""seq01 sound effects -> sfx.wav (48 kHz stereo, clip length). Times, levels and pans come from render.SFX."""
import math
import os
import wave

import numpy as np

from render import END, SFX, SP

SR = 48000


def pop(n_ms=70):
    """soft pop: a sine blip whose pitch falls 900 -> 380 Hz, fast exponential decay, no tail (as 1.1b, 1.3)"""
    t = np.arange(int(SR * n_ms / 1000)) / SR
    f = 380 + 520 * np.exp(-t / 0.012)
    ph = 2 * np.pi * np.cumsum(f) / SR
    env = (1 - np.exp(-t / 0.002)) * np.exp(-t / 0.018)
    return np.sin(ph) * env


def blip(n_ms=110):
    """'online' blip: two short rising notes (E6 -> A6), each with a 14 ms decay"""
    t = np.arange(int(SR * n_ms / 1000)) / SR
    out = np.zeros_like(t)
    for t0, f in ((0.0, 1318.5), (0.055, 1760.0)):
        u = t - t0
        on = u >= 0
        out[on] += np.sin(2 * np.pi * f * u[on]) * np.exp(-u[on] / 0.014) * (1 - np.exp(-u[on] / 0.0008))
    return out


def click(n_ms=40):
    """switch click: a short band of noise over a 2.4 kHz tick, 6 ms decay"""
    n = int(SR * n_ms / 1000)
    t = np.arange(n) / SR
    rng = np.random.default_rng(3)
    x = 0.6 * np.sin(2 * np.pi * 2400 * t) + 0.4 * rng.normal(0, 1, n)
    return x * np.exp(-t / 0.006) * (1 - np.exp(-t / 0.0004))


out = np.zeros((int(SR * END) + SR // 10, 2))
for t0, kind, db, pan in SFX:
    x = {"pop": pop, "blip": blip, "click": click}[kind]()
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
