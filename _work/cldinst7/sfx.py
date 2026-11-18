"""cldinst7 sound effects (copied from cldinst1) -> sfx.wav (48 kHz stereo, clip length). Times, levels and pans come from render.SFX.
sam-styling В§9: a soft wide whoosh about 1 s long that swells into each page change and peaks on it; small clicks and ticks."""
import math
import wave

import numpy as np

from render import END, SFX, SP

SR = 48000
rng = np.random.default_rng(12)


def _band(n, centre, width):
    freqs = np.fft.rfftfreq(n, 1 / SR)
    g = np.exp(-0.5 * (np.log2(np.maximum(freqs, 20) / centre) / width) ** 2)
    return np.fft.irfft(np.fft.rfft(rng.standard_normal(n)) * g, n)


def whoosh():
    """stereo, decorrelated left and right; rises for 0.62 s, peaks, falls for 0.38 s. Returns (samples x 2, offset of the peak)"""
    n = int(SR * 1.0)
    u = np.arange(n) / n
    pk = 0.62
    env = np.where(u < pk, (u / pk) ** 2.6, ((1 - u) / (1 - pk)) ** 2.0)
    hi = np.where(u < pk, (u / pk) ** 4, ((1 - u) / (1 - pk)) ** 3)          # the bright part arrives late and leaves early
    ch = [(_band(n, 520, 1.3) + 0.55 * hi * _band(n, 2600, 1.0) / 0.6) * env for _ in range(2)]
    return np.stack(ch, 1), int(pk * n)


def click():
    t = np.arange(int(SR * 0.04)) / SR
    x = np.sin(2 * np.pi * 1100 * t) + 0.6 * rng.standard_normal(len(t))
    return x * np.exp(-t / 0.006) * (1 - np.exp(-t / 0.0004))


def tick():
    t = np.arange(int(SR * 0.045)) / SR
    x = np.sin(2 * np.pi * 1900 * t) + 0.35 * np.sin(2 * np.pi * 3800 * t)
    return x * np.exp(-t / 0.009) * (1 - np.exp(-t / 0.0006))


def key():
    t = np.arange(int(SR * 0.03)) / SR
    x = _band(len(t), 2400 * rng.uniform(0.85, 1.2), 0.7)
    return x * np.exp(-t / 0.004) * (1 - np.exp(-t / 0.0003))


def pop():
    t = np.arange(int(SR * 0.07)) / SR
    f = 380 + 520 * np.exp(-t / 0.012)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 - np.exp(-t / 0.002)) * np.exp(-t / 0.018)


def crumble():
    """a tile falling apart: a few dull grains over 0.3 s"""
    n = int(SR * 0.32)
    x = np.zeros(n)
    for t0 in (0.0, 0.05, 0.09, 0.15, 0.2, 0.25):
        g = _band(int(SR * 0.05), 700 * rng.uniform(0.7, 1.4), 0.8)
        g = g * np.exp(-np.arange(len(g)) / (SR * 0.011))
        i = int((t0 + rng.uniform(0, 0.02)) * SR)
        x[i:i + len(g)] += g[:n - i] * (1 - t0 * 2.2)
    return x


SYNTH = {"click": click, "tick": tick, "key": key, "pop": pop, "crumble": crumble}
out = np.zeros((int(END * SR) + 1, 2))
for t0, kind, db, pan in SFX:
    if kind == "whoosh":
        x, off = whoosh()
        x = x / np.abs(x).max() * 10 ** (db / 20)
        i = int(t0 * SR) - off
    else:
        m = SYNTH[kind]()
        m = m / np.abs(m).max() * 10 ** (db / 20)
        th = (pan + 1) * math.pi / 4
        g = np.array([math.cos(th), math.sin(th)])
        x = m[:, None] * (g / g.max())
        i = int(t0 * SR)
    if i < 0:
        x, i = x[-i:], 0
    x = x[:len(out) - i]
    out[i:i + len(x)] += x
w = wave.open(f"{SP}/sfx.wav", "wb")
w.setnchannels(2)
w.setsampwidth(2)
w.setframerate(SR)
w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
w.close()
print("sfx", len(SFX), "sounds, peak dB", round(20 * np.log10(np.abs(out).max()), 1))

