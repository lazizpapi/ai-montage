"""1clvid sound effects -> sfx.wav (48 kHz stereo, clip length). Times, levels and pans come from render.SFX."""
import math
import wave

import numpy as np

from render import END, SFX, SP

SR = 48000
rng = np.random.default_rng(7)


def pop(n_ms=70):
    t = np.arange(int(SR * n_ms / 1000)) / SR
    f = 380 + 520 * np.exp(-t / 0.012)
    env = (1 - np.exp(-t / 0.002)) * np.exp(-t / 0.018)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env


def tick(n_ms=45):
    t = np.arange(int(SR * n_ms / 1000)) / SR
    x = np.sin(2 * np.pi * 1900 * t) + 0.35 * np.sin(2 * np.pi * 3800 * t)
    return x * np.exp(-t / 0.009) * (1 - np.exp(-t / 0.0006))


def swish(n_ms=150):
    """band-passed noise, cut off with no tail"""
    n = int(SR * n_ms / 1000)
    freqs = np.fft.rfftfreq(n, 1 / SR)
    g = np.exp(-0.5 * (np.log2(np.maximum(freqs, 20) / 1500) / 1.0) ** 2)
    x = np.fft.irfft(np.fft.rfft(rng.standard_normal(n)) * g, n)
    return x * np.sin(np.pi * np.arange(n) / n) ** 1.5


SYNTH = {"pop": pop, "tick": tick, "swish": swish}
out = np.zeros((int(END * SR) + 1, 2))
for t0, kind, db, pan in SFX:
    x = SYNTH[kind]()
    x = x / np.abs(x).max() * 10 ** (db / 20)
    th = (pan + 1) * math.pi / 4
    gains = np.array([math.cos(th), math.sin(th)])
    gains = gains / gains.max()
    i = int(t0 * SR)
    out[i:i + len(x)] += x[:, None] * gains
w = wave.open(f"{SP}/sfx.wav", "wb")
w.setnchannels(2)
w.setsampwidth(2)
w.setframerate(SR)
w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
w.close()
print("sfx", len(SFX), "sounds, peak dB", round(20 * np.log10(np.abs(out).max()), 1))
