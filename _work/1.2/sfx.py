"""Minimal SFX for 1.2 -> sfx.wav. Times and pans come from render.py's timeline and camera.
Three sounds, each < 0.1 s with no tail, peaks at -28 dB (voice peaks around -7.5 dB)."""
import os
import wave

import numpy as np

import render as R

SP = os.path.dirname(os.path.abspath(__file__))
SR = 48000
DUR = R.NFRAMES / R.FPS


def db(x):
    return 10 ** (x / 20)


def soft_pop():
    n = int(0.10 * SR)
    t = np.arange(n) / SR
    f = 300 * np.exp(-t / 0.03) + 150
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 - np.exp(-t / 0.002)) * np.exp(-t / 0.022)
    return s / np.abs(s).max()


def blip2():
    """two short rising sine notes: the bot lands in the server, the LEDs switch on"""
    out = np.zeros(int(0.095 * SR))
    for t0, hz in ((0.0, 880), (0.045, 1320)):
        n = int(0.05 * SR)
        t = np.arange(n) / SR
        s = np.sin(2 * np.pi * hz * t) * (1 - np.exp(-t / 0.001)) * np.exp(-t / 0.012)
        i = int(t0 * SR)
        out[i:i + n] += s[: len(out) - i]
    return out / np.abs(out).max()


def tick():
    """tiny bright tick for the check mark"""
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    s = (np.sin(2 * np.pi * 2400 * t) + 0.4 * np.sin(2 * np.pi * 3600 * t)) * (1 - np.exp(-t / 0.0007)) * np.exp(-t / 0.008)
    return s / np.abs(s).max()


def pan_of(x, t):
    """stereo position of canvas x at time t, from the render camera (-1 left .. 1 right)"""
    cx, _, z = R.camera(t)
    return float(np.clip(((x - cx) * z) / (R.W / 2), -1, 1)) * 0.6


def place(buf, snd, t, peak_db, pan=0.0):
    i = int(t * SR)
    snd = snd * db(peak_db)
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    seg = slice(i, i + len(snd))
    buf[seg, 0] += snd[: buf[seg].shape[0]] * l * np.sqrt(2)
    buf[seg, 1] += snd[: buf[seg].shape[0]] * r * np.sqrt(2)


SOUNDS = [  # (name, generator, time, canvas x for pan)
    ("Claude tile pop", soft_pop, R.POP_CLAUDE + 0.03, R.XS[0]),
    ("deploy blip (LEDs on)", blip2, R.LEDS[0], R.XS[2]),
    ("check tick (connected)", tick, R.DONE + 0.02, R.XS[3]),
]

if __name__ == "__main__":
    buf = np.zeros((int(DUR * SR) + SR // 10, 2))
    for name, gen, t, x in SOUNDS:
        p = pan_of(x, t)
        place(buf, gen(), t, -28.0, p)
        print(f"{t:5.2f}s  {name:24s} -28 dB  pan {p:+.2f}")
    buf = buf[: int(DUR * SR)]
    print("sfx peak dB", round(20 * np.log10(np.abs(buf).max()), 1))
    pcm = (np.clip(buf, -1, 1) * 32767).astype("<i2")
    with wave.open(f"{SP}/sfx.wav", "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print("wrote", f"{SP}/sfx.wav")
