"""1.3 sound effects -> sfx.wav (48 kHz stereo, clip length). Times, levels and pans come from render.SFX."""
import math
import os
import wave

import numpy as np

from render import END, SFX, SP

SR = 48000
rng = np.random.default_rng(5)


def pop(n_ms=70):
    """soft pop: a sine blip whose pitch falls 900 -> 380 Hz, fast exponential decay, no tail (as 1.1b)"""
    t = np.arange(int(SR * n_ms / 1000)) / SR
    f = 380 + 520 * np.exp(-t / 0.012)
    ph = 2 * np.pi * np.cumsum(f) / SR
    env = (1 - np.exp(-t / 0.002)) * np.exp(-t / 0.018)
    return np.sin(ph) * env


def scratch(n_ms=120):
    """pen scratch: band-passed noise (~2-5 kHz) with a quick rise, two strokes of grain, no tail"""
    n = int(SR * n_ms / 1000)
    t = np.arange(n) / SR
    x = rng.normal(0, 1, n)
    spec = np.fft.rfft(x)
    fr = np.fft.rfftfreq(n, 1 / SR)
    spec *= np.exp(-((np.log(fr + 1) - np.log(3200)) / 0.45) ** 2)
    x = np.fft.irfft(spec, n)
    grain = 0.75 + 0.25 * np.sin(2 * np.pi * 38 * t) ** 2
    env = np.minimum(1, t / 0.008) * np.exp(-np.maximum(0, t - 0.06) / 0.015)
    return x * grain * env


def tick(n_ms=50):
    """tiny UI tick: two partials, 12 ms decay"""
    t = np.arange(int(SR * n_ms / 1000)) / SR
    s = np.sin(2 * np.pi * 1900 * t) + 0.5 * np.sin(2 * np.pi * 2850 * t)
    return s * np.exp(-t / 0.012) * (1 - np.exp(-t / 0.0006))


out = np.zeros((int(SR * END) + SR // 10, 2))
for t0, kind, db, pan in SFX:
    x = {"pop": pop, "scratch": scratch, "tick": tick}[kind]()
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
