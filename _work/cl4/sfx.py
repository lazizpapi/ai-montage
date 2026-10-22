"""Minimal SFX for cl4: a mouse click on like and on subscribe (4.1's click).
Each sound < 0.1 s, no tail, well under the voice (voice: peak -1.5 dB, mean -17.5 dB)."""
import os
import wave

import numpy as np

SP = os.path.dirname(os.path.abspath(__file__))
SR = 48000
DUR = 4.53
rng = np.random.default_rng(7)


def db(x):
    return 10 ** (x / 20)


def mouse_click():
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
    return out / np.abs(out).max()


def place(buf, snd, t, peak_db, pan=0.0):
    i = int(t * SR)
    snd = snd * db(peak_db)
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    seg = slice(i, i + len(snd))
    buf[seg, 0] += snd * l * np.sqrt(2)
    buf[seg, 1] += snd * r * np.sqrt(2)


if __name__ == "__main__":
    import render as R
    buf = np.zeros((int(DUR * SR), 2))
    place(buf, mouse_click(), R.LIKE_CLICK, -24.0, pan=0.15)     # like (right of centre)
    place(buf, mouse_click(), R.SUB_CLICK, -24.0, pan=-0.12)     # subscribe (left of centre)
    print("sfx peak dB", round(20 * np.log10(np.abs(buf).max()), 1))
    pcm = (np.clip(buf, -1, 1) * 32767).astype("<i2")
    with wave.open(f"{SP}/sfx.wav", "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print("wrote", f"{SP}/sfx.wav")
