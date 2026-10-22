"""argon1 sound effects -> sfx.wav (48 kHz stereo, clip length): rea6's synths + rea5's mouse click.
Times, levels and pans come from render.SFX; the voice peaks ~-1.5 dB, so everything sits at -26 to -32 dB."""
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
    """a card lands: a glassy tick, 1.9 kHz with a 3.8 kHz partial, 9 ms decay"""
    t = np.arange(int(SR * n_ms / 1000)) / SR
    x = np.sin(2 * np.pi * 1900 * t) + 0.35 * np.sin(2 * np.pi * 3800 * t)
    return x * np.exp(-t / 0.009) * (1 - np.exp(-t / 0.0006))


def clunk(n_ms=80):
    """a reel locks: a short low knock (165 Hz falling to 110) with a tiny click on top, 20 ms decay, no tail"""
    t = np.arange(int(SR * n_ms / 1000)) / SR
    f = 110 + 55 * np.exp(-t / 0.015)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.020)
    click = np.sin(2 * np.pi * 2400 * t) * np.exp(-t / 0.0025)
    return (body + 0.45 * click) * (1 - np.exp(-t / 0.0008))


rng = np.random.default_rng(7)


def click():
    """mouse click (rea5 / 1.4): press + release, 85 ms"""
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
    x = {"pop": pop, "tick": tick, "swish": swish, "clunk": clunk, "click": click}[kind]()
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
