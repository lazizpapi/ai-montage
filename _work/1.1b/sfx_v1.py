"""1.1b sound effects -> sfx.wav (48 kHz stereo, clip length). Times, levels and pans come from render.SFX."""
import math
import os
import wave

import numpy as np

from render_v1 import END, SFX, SP

SR = 48000
rng = np.random.default_rng(3)


def pop(n_ms=70):
    """soft pop: a sine blip whose pitch falls 900 -> 380 Hz, fast exponential decay, no tail"""
    t = np.arange(int(SR * n_ms / 1000)) / SR
    f = 380 + 520 * np.exp(-t / 0.012)
    ph = 2 * np.pi * np.cumsum(f) / SR
    env = (1 - np.exp(-t / 0.002)) * np.exp(-t / 0.018)
    return np.sin(ph) * env


def coin(n_ms=90):
    """tiny metallic tick: three inharmonic partials, 25 ms decay"""
    t = np.arange(int(SR * n_ms / 1000)) / SR
    s = sum(a * np.sin(2 * np.pi * f * t) for f, a in ((2950, 1.0), (4120, 0.6), (6230, 0.35)))
    click = rng.normal(0, 1, len(t)) * np.exp(-t / 0.0015) * 0.3
    return (s * np.exp(-t / 0.025) + click) * (1 - np.exp(-t / 0.0008))


out = np.zeros((int(SR * END) + SR // 10, 2))
for t0, kind, db, pan in SFX:
    x = {"pop": pop, "coin": coin}[kind]()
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
