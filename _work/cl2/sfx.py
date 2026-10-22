"""cl2 sound effects -> sfx.wav (48 kHz stereo, clip length). Times, levels and pans come from render.SFX."""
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


def tick(n_ms=45):
    """dock magnify: a glassy tick, 1.9 kHz with a 3.8 kHz partial, 9 ms decay"""
    t = np.arange(int(SR * n_ms / 1000)) / SR
    x = np.sin(2 * np.pi * 1900 * t) + 0.35 * np.sin(2 * np.pi * 3800 * t)
    return x * np.exp(-t / 0.009) * (1 - np.exp(-t / 0.0006))


def shimmer(n_ms=140):
    """the others light up: four tiny rising pings, one per icon, 9 ms each"""
    t = np.arange(int(SR * n_ms / 1000)) / SR
    out = np.zeros_like(t)
    for k, f in enumerate((2093.0, 2637.0, 3136.0, 4186.0)):
        u = t - k * 0.028
        on = u >= 0
        out[on] += np.sin(2 * np.pi * f * u[on]) * np.exp(-u[on] / 0.009) * (1 - np.exp(-u[on] / 0.0005)) * (1 - 0.12 * k)
    return out


def click(n_ms=40):
    """Spotlight opens: a short band of noise over a 2.4 kHz tick, 6 ms decay"""
    n = int(SR * n_ms / 1000)
    t = np.arange(n) / SR
    rng = np.random.default_rng(3)
    x = 0.6 * np.sin(2 * np.pi * 2400 * t) + 0.4 * rng.normal(0, 1, n)
    return x * np.exp(-t / 0.006) * (1 - np.exp(-t / 0.0004))


def thud(n_ms=90):
    """the ram: a soft low knock, 150 -> 70 Hz with a click on top, no tail"""
    t = np.arange(int(SR * n_ms / 1000)) / SR
    f = 70 + 80 * np.exp(-t / 0.02)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * np.exp(-t / 0.03) + 0.25 * np.sin(2 * np.pi * 1200 * t) * np.exp(-t / 0.004)
    return x * (1 - np.exp(-t / 0.001))


def clink(n_ms=80):
    """a coin drops in: two inharmonic metallic partials, 14 ms decay"""
    t = np.arange(int(SR * n_ms / 1000)) / SR
    x = np.sin(2 * np.pi * 3520 * t) + 0.6 * np.sin(2 * np.pi * 5270 * t) + 0.3 * np.sin(2 * np.pi * 7930 * t)
    return x * np.exp(-t / 0.014) * (1 - np.exp(-t / 0.0004))


def swish(n_ms=150):
    """the paper slides up: band-limited noise, rising then cut, no tail"""
    n = int(SR * n_ms / 1000)
    t = np.arange(n) / SR
    rng = np.random.default_rng(5)
    x = rng.normal(0, 1, n)
    # crude band-pass: difference of two one-pole lowpasses
    def lp(sig, fc):
        a = math.exp(-2 * math.pi * fc / SR)
        y = np.empty_like(sig)
        acc = 0.0
        for i, v in enumerate(sig):
            acc = (1 - a) * v + a * acc
            y[i] = acc
        return y
    x = lp(x, 4500) - lp(x, 900)
    env = np.sin(np.pi * np.clip(t / (n_ms / 1000), 0, 1)) ** 1.5
    return x * env


out = np.zeros((int(SR * END) + SR // 5, 2))
for t0, kind, db, pan in SFX:
    x = {"pop": pop, "tick": tick, "thud": thud, "clink": clink, "click": click, "swish": swish}[kind]()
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
