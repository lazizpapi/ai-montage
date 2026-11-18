"""See the soundtrack: python audio.py
-> audio_spec_XX.png  spectrograms (mid and side, log-frequency), one per 60 s
-> audio.txt          levels, stereo width, music-bed check in voice pauses, onsets (likely SFX), per-10 s loudness
The voice is mono-ish (centre), so energy in the side channel = music / stereo SFX added in the edit."""
import os
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
HOP = 480            # 10 ms
NFFT = 2048
FONT = "C:/Windows/Fonts/arial.ttf"


def db(v):
    return 20 * np.log10(np.maximum(v, 1e-9))


def ts(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


def stft_db(x):
    win = np.hanning(NFFT).astype(np.float32)
    n = 1 + (len(x) - NFFT) // HOP
    out = np.empty((n, NFFT // 2 + 1), np.float32)
    for s in range(0, n, 4000):
        idx = np.arange(NFFT)[None, :] + HOP * np.arange(s, min(n, s + 4000))[:, None]
        out[s:s + 4000] = 20 * np.log10(np.abs(np.fft.rfft(x[idx] * win, axis=1)) / (NFFT / 4) + 1e-9)
    return out


def main():
    w = wave.open(os.path.join(HERE, "audio48k.wav"))
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768
    L, R = x[:, 0], x[:, 1]
    mid, side = (L + R) / 2, (L - R) / 2
    dur = len(L) / SR
    k = len(mid) // HOP
    rm = np.sqrt((mid[:k * HOP].reshape(k, HOP) ** 2).mean(1) + 1e-12)
    rs = np.sqrt((side[:k * HOP].reshape(k, HOP) ** 2).mean(1) + 1e-12)
    lines = [f"{dur:.2f} s",
             f"peak L {db(np.abs(L).max()):.1f} dBFS, R {db(np.abs(R).max()):.1f} dBFS",
             f"RMS mid {db(np.sqrt((mid ** 2).mean())):.1f} dBFS, side {db(np.sqrt((side ** 2).mean())):.1f} dBFS",
             f"L/R correlation {np.corrcoef(L[::7], R[::7])[0, 1]:.4f}", ""]

    Sm, Ss = stft_db(mid), stft_db(side)
    freqs = np.fft.rfftfreq(NFFT, 1 / SR)
    n = Sm.shape[0]

    def band(S, lo, hi):
        m = (freqs >= lo) & (freqs < hi)
        return 10 * np.log10((10 ** (S[:, m] / 10)).sum(1) + 1e-12)

    # per-10 s loudness, mid vs side, and low/high band of side (music bed)
    lines.append("per 10 s: mid RMS, side RMS, side 60-250 Hz, side 2-8 kHz (dB)")
    per = 1000
    sl, sh = band(Ss, 60, 250), band(Ss, 2000, 8000)
    for s in range(0, n, per):
        e = min(n, s + per)
        lines.append(f"{ts(s / 100)}  mid {db(np.sqrt((rm[s:e] ** 2).mean())):6.1f}  side {db(np.sqrt((rs[s:e] ** 2).mean())):6.1f}"
                     f"  sideLow {np.median(sl[s:e]):6.1f}  sideHigh {np.median(sh[s:e]):6.1f}")
    lines.append("")

    # quietest moments of the mid channel = what is under the voice (music bed / room)
    rm_db = db(rm)
    q = np.percentile(rm_db, [1, 5, 25, 50, 75, 95, 99])
    lines.append("mid RMS percentiles 1/5/25/50/75/95/99: " + " ".join(f"{v:.1f}" for v in q))
    q = np.percentile(db(rs), [1, 5, 25, 50, 75, 95, 99])
    lines.append("side RMS percentiles 1/5/25/50/75/95/99: " + " ".join(f"{v:.1f}" for v in q))
    lines.append("")

    # onsets: spectral flux in the side channel (stereo SFX / music hits) and in the high band of mid
    def onsets(S, lo, hi, thr, name):
        m = (freqs >= lo) & (freqs < hi)
        flux = np.maximum(S[1:, m] - S[:-1, m], 0).mean(1)
        base = np.convolve(flux, np.ones(100) / 100, mode="same")
        dev = flux - base
        sd = dev.std()
        pk = []
        last = -100
        for i in np.argsort(-dev):
            if dev[i] < thr * sd:
                break
            if all(abs(i - p) > 12 for p in pk):
                pk.append(i)
        pk.sort()
        lines.append(f"{name}: {len(pk)} onsets (flux > {thr} sd)")
        return pk, dev / sd

    pk_s, dev_s = onsets(Ss, 200, 12000, 4.0, "side 0.2-12 kHz")
    pk_h, dev_h = onsets(Sm, 5000, 14000, 4.5, "mid 5-14 kHz")
    allp = sorted(set(pk_s) | set(pk_h))
    lines.append("")
    lines.append("time      side_flux  midHigh_flux  side_dB  mid_dB")
    for i in allp:
        lines.append(f"{ts((i + 1) / 100)}  {dev_s[i]:6.1f}  {dev_h[i]:6.1f}  {db(rs[min(i + 2, k - 1)]):6.1f}  {rm_db[min(i + 2, k - 1)]:6.1f}")
    open(os.path.join(HERE, "audio.txt"), "w").write("\n".join(lines))
    np.save(os.path.join(HERE, "audio_levels.npy"), np.stack([rm_db[:n], db(rs)[:n]]))

    # spectrogram pictures, 60 s each, 2 rows (mid, side), log-frequency 40 Hz..16 kHz
    os.makedirs(os.path.join(HERE, "spec"), exist_ok=True)
    H = 220
    fl = np.geomspace(40, 16000, H)
    bins = np.clip(np.searchsorted(freqs, fl), 0, len(freqs) - 1)
    font = ImageFont.truetype(FONT, 13)
    for s in range(0, n, 6000):
        e = min(n, s + 6000)
        Wd = (e - s) // 3
        img = Image.new("RGB", (Wd, H * 2 + 24), (0, 0, 0))
        for r, S in enumerate((Sm, Ss)):
            a = S[s:e][:Wd * 3].reshape(Wd, 3, -1).max(1)[:, bins]
            v = np.clip((a + 95) / 75, 0, 1)
            rgb = np.stack([v ** 0.8, v ** 1.6, v ** 3], -1)
            im = Image.fromarray((rgb.transpose(1, 0, 2)[::-1] * 255).astype(np.uint8))
            img.paste(im, (0, r * (H + 12)))
        d = ImageDraw.Draw(img)
        for sec in range(0, (e - s) // 100 + 1, 5):
            xx = sec * 100 // 3
            d.line([xx, 0, xx, H * 2 + 24], fill=(60, 60, 60))
            d.text((xx + 2, H - 1), ts(s / 100 + sec)[:-3], fill=(255, 255, 0), font=font)
        img.save(os.path.join(HERE, "spec", f"{s // 6000:02d}.png"))
    print("\n".join(lines[:5]))
    print(len(allp), "onsets")


if __name__ == "__main__":
    main()
