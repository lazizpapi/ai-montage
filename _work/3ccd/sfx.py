"""3 (Claude Code course) sound effects -> sfx.wav (48 kHz stereo, clip length). The clusag synths (1ccd's, via 5ccd); times, levels
and pans come from render.SFX. This clip's voice is 7.7 dB quieter than the series' usual source (mean -23.7 dB against 1.mp4's
-16.0 dB, peak -6.9: it looks already cleaned, like 2.mp4 and 5.mp4), so every sound is lowered by GAIN_DB to keep the usual balance."""
import math
import wave

import numpy as np

from render import END, SFX, SP

SR = 48000
GAIN_DB = -7.7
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


def click(n_ms=40):
    t = np.arange(int(SR * n_ms / 1000)) / SR
    x = np.sin(2 * np.pi * 1100 * t) + 0.6 * rng.standard_normal(len(t))
    return x * np.exp(-t / 0.006) * (1 - np.exp(-t / 0.0004))


def swish(n_ms=150):
    """band-passed noise, cut off with no tail"""
    n = int(SR * n_ms / 1000)
    freqs = np.fft.rfftfreq(n, 1 / SR)
    g = np.exp(-0.5 * (np.log2(np.maximum(freqs, 20) / 1500) / 1.0) ** 2)
    x = np.fft.irfft(np.fft.rfft(rng.standard_normal(n)) * g, n)
    return x * np.sin(np.pi * np.arange(n) / n) ** 1.5


def scratch(n_ms=130):
    """the red scribble: noise high up, a pen stroke with a little wobble"""
    n = int(SR * n_ms / 1000)
    freqs = np.fft.rfftfreq(n, 1 / SR)
    g = np.exp(-0.5 * (np.log2(np.maximum(freqs, 20) / 3600) / 0.7) ** 2)
    x = np.fft.irfft(np.fft.rfft(rng.standard_normal(n)) * g, n)
    u = np.arange(n) / n
    return x * np.sin(np.pi * u) ** 0.8 * (0.75 + 0.25 * np.sin(2 * np.pi * 34 * u))


def thump(n_ms=110):
    """a stamp landing: a short low knock"""
    t = np.arange(int(SR * n_ms / 1000)) / SR
    f = 95 + 150 * np.exp(-t / 0.018)
    env = (1 - np.exp(-t / 0.001)) * np.exp(-t / 0.032)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env


def ding(n_ms=140):
    """a small bright confirmation, faded out before it can ring"""
    t = np.arange(int(SR * n_ms / 1000)) / SR
    x = np.sin(2 * np.pi * 1320 * t) + 0.4 * np.sin(2 * np.pi * 1980 * t)
    env = (1 - np.exp(-t / 0.002)) * np.exp(-t / 0.04)
    return x * env * np.minimum(1, (t[-1] - t) / 0.03)


def bite(n_ms=70):
    """a small crunch: a dull knock with a burst of low noise"""
    n = int(SR * n_ms / 1000)
    u = np.arange(n) / SR
    freqs = np.fft.rfftfreq(n, 1 / SR)
    g = np.exp(-0.5 * (np.log2(np.maximum(freqs, 20) / 900) / 0.9) ** 2)
    x = np.fft.irfft(np.fft.rfft(rng.standard_normal(n)) * g, n)
    x = x / np.abs(x).max() + 0.8 * np.sin(2 * np.pi * np.cumsum(170 + 200 * np.exp(-u / 0.01)) / SR)
    return x * (1 - np.exp(-u / 0.001)) * np.exp(-u / 0.016)


def clunk(n_ms=80):
    """a reel locking: low knock 165 -> 110 Hz with a tiny click on top"""
    t = np.arange(int(SR * n_ms / 1000)) / SR
    f = 110 + 55 * np.exp(-t / 0.02)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 - np.exp(-t / 0.0008)) * np.exp(-t / 0.025)
    k = np.zeros_like(t)
    n = int(SR * 0.004)
    k[:n] = rng.standard_normal(n) * np.exp(-np.arange(n) / (n / 4))
    return body + 0.35 * k


def shutter(n_ms=120):
    """a screenshot: two quick mechanical clicks with a breath of noise between"""
    n = int(SR * n_ms / 1000)
    out = np.zeros(n)
    for t0, g in ((0.0, 1.0), (0.055, 0.7)):
        i = int(t0 * SR)
        m = int(SR * 0.03)
        u = np.arange(m) / SR
        x = (np.sin(2 * np.pi * 2300 * u) * 0.5 + rng.standard_normal(m)) * np.exp(-u / 0.005) * (1 - np.exp(-u / 0.0004))
        out[i:i + m] += g * x[:n - i]
    return out * np.minimum(1, (n - np.arange(n)) / (SR * 0.01))


SYNTH = {"pop": pop, "tick": tick, "click": click, "swish": swish, "scratch": scratch, "thump": thump, "ding": ding, "bite": bite, "clunk": clunk, "shutter": shutter}
out = np.zeros((int(END * SR) + 1, 2))
for t0, kind, db, pan in SFX:
    x = SYNTH[kind]()
    x = x / np.abs(x).max() * 10 ** ((db + GAIN_DB) / 20)
    th = (pan + 1) * math.pi / 4
    gains = np.array([math.cos(th), math.sin(th)])
    gains = gains / gains.max()
    i = int(t0 * SR)
    x = x[:len(out) - i]
    out[i:i + len(x)] += x[:, None] * gains
w = wave.open(f"{SP}/sfx.wav", "wb")
w.setnchannels(2)
w.setsampwidth(2)
w.setframerate(SR)
w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
w.close()
print("sfx", len(SFX), "sounds, peak dB", round(20 * np.log10(np.abs(out).max()), 1))
