"""reel1 sound effects -> sfx.wav (48 kHz stereo, clip length). Times, levels and pans come from render.SFX.

Density matches the reference reels (user, 2026-10-27: "match the density"): a soft airy whoosh on every card push and
layout change, keyboard typing under typed commands, pops on items, ticks on ✓, a ding on results, a click on the
cursor, a clunk for the stamp. All synthesized here (argon2's pop / tick / click / clunk + new whoosh, typing, ding,
sweep), all well under the voice (voice peaks -1.5 dB; these sit at -25 to -31 dB)."""
import math
import os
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


def clunk(n_ms=80):
    t = np.arange(int(SR * n_ms / 1000)) / SR
    f = 110 + 55 * np.exp(-t / 0.015)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.020)
    click_ = np.sin(2 * np.pi * 2400 * t) * np.exp(-t / 0.0025)
    return (body + 0.45 * click_) * (1 - np.exp(-t / 0.0008))


def click():
    n = int(0.085 * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)

    def tk(t0, amp, ring_hz, body_hz):
        tt = t - t0
        on = tt >= 0
        noise = np.diff(rng.standard_normal(n) * np.exp(-np.clip(tt, 0, None) / 0.0006) * on, prepend=0)
        ring = np.sin(2 * np.pi * ring_hz * tt) * np.exp(-np.clip(tt, 0, None) / 0.0028) * on
        body = np.sin(2 * np.pi * body_hz * tt) * np.exp(-np.clip(tt, 0, None) / 0.0055) * on
        return amp * (0.55 * noise + 0.5 * ring + 0.25 * body)

    out += tk(0.0, 1.0, 3300, 1050)
    out += tk(0.052, 0.45, 3900, 1250)
    return out


def shaped_noise(n, centre_hz, width_oct, env):
    """noise whose band centre moves over time (per-block FFT shaping, overlap-add)"""
    blk, hop = 1024, 256
    win = np.hanning(blk)
    x = rng.standard_normal(n + blk)
    out = np.zeros(n + blk)
    freqs = np.fft.rfftfreq(blk, 1 / SR)
    for i in range(0, n, hop):
        k = min(1.0, i / max(1, n - 1))
        fc = centre_hz(k)
        g = np.exp(-0.5 * (np.log2(np.maximum(freqs, 20) / fc) / width_oct) ** 2)
        seg = np.fft.irfft(np.fft.rfft(x[i:i + blk] * win) * g, blk)
        out[i:i + blk] += seg * win * env(k)
    return out[:n]


def whoosh(n_ms=320):
    """the reference's soft airy whoosh: noise swelling up and back down while its band sweeps 600 -> 2600 -> 1200 Hz"""
    n = int(SR * n_ms / 1000)
    x = shaped_noise(n, lambda k: 600 + 2000 * math.sin(math.pi * min(1, k * 1.2)) ** 1.2 + 600 * k, 0.9,
                     lambda k: math.sin(math.pi * k) ** 1.6)
    return x


def sweep(n_ms=200):
    """a marker / highlight stroke: a short rising band of noise"""
    n = int(SR * n_ms / 1000)
    return shaped_noise(n, lambda k: 1800 + 2600 * k, 0.5, lambda k: math.sin(math.pi * k) ** 0.8 * (1 - 0.3 * k))


def typing(n_ms=420):
    """quick keyboard: short clicky bursts every 45-70 ms with a little thump"""
    n = int(SR * n_ms / 1000)
    out = np.zeros(n)
    tpos = 0.0
    while tpos < n_ms / 1000 - 0.03:
        i = int(tpos * SR)
        m = int(0.018 * SR)
        tt = np.arange(m) / SR
        burst = rng.standard_normal(m) * np.exp(-tt / 0.0025)
        burst = np.diff(burst, prepend=0) * 0.6 + burst * 0.4
        thump = np.sin(2 * np.pi * 180 * tt) * np.exp(-tt / 0.006) * 0.5
        amp = 0.6 + 0.4 * rng.random()
        out[i:i + m] += (burst + thump)[:max(0, min(m, n - i))] * amp
        tpos += 0.045 + 0.025 * rng.random()
    return out


def ding(n_ms=420):
    """a result lands: two bell partials (1320 + 2640 Hz, a little detune), soft attack, 0.16 s decay"""
    t = np.arange(int(SR * n_ms / 1000)) / SR
    x = (np.sin(2 * np.pi * 1320 * t) + 0.45 * np.sin(2 * np.pi * 2645 * t) + 0.2 * np.sin(2 * np.pi * 3960 * t))
    return x * np.exp(-t / 0.16) * (1 - np.exp(-t / 0.002))


SYNTH = {"pop": pop, "tick": tick, "clunk": clunk, "click": click, "whoosh": whoosh, "sweep": sweep,
         "typing": typing, "ding": ding}

if __name__ == "__main__":
    out = np.zeros((int(SR * END) + SR, 2))
    for t0, kind, db, pan in SFX:
        x = SYNTH[kind]()
        x = x / np.abs(x).max() * 10 ** (db / 20)
        gl, gr = math.cos((pan + 1) * math.pi / 4), math.sin((pan + 1) * math.pi / 4)
        gl, gr = gl / max(gl, gr), gr / max(gl, gr)
        i = max(0, int(t0 * SR))
        out[i:i + len(x), 0] += x * gl
        out[i:i + len(x), 1] += x * gr
    out = out[:int(SR * END)]
    pcm = (np.clip(out, -1, 1) * 32767).astype(np.int16)
    with wave.open(os.path.join(SP, "sfx.wav"), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"sfx.wav: {len(SFX)} sounds, peak {20 * np.log10(np.abs(out).max()):.1f} dB")
