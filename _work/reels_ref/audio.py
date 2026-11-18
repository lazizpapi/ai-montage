"""See the soundtrack: python audio.py 1 2 3 4 5 (extracts audio/N_st.wav itself)

-> audio/N_spec.png   mid (L+R) and side (L-R) spectrograms on a log-frequency axis + level curves
-> audio/N_audio.txt  peak/RMS levels, how stereo the mix is, music-bed check in voice pauses,
                      and onsets (sharp broadband or high-band events = likely sound effects)
The voice is mono, so anything in the side channel was added in the edit (music, stereo SFX)."""
import os
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
HOP = 480            # 10 ms
NFFT = 2048


def load(n):
    w = wave.open(os.path.join(HERE, "audio", f"{n}_st.wav"))
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768
    return x[:, 0], x[:, 1]


def stft_db(x):
    win = np.hanning(NFFT).astype(np.float32)
    n = 1 + (len(x) - NFFT) // HOP
    idx = np.arange(NFFT)[None, :] + HOP * np.arange(n)[:, None]
    spec = np.abs(np.fft.rfft(x[idx] * win, axis=1)) / (NFFT / 4)
    return 20 * np.log10(spec + 1e-9)  # frames x bins


def db(v):
    return 20 * np.log10(max(v, 1e-9))


def ts(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


def main(n):
    L, R = load(n)
    mid, side = (L + R) / 2, (L - R) / 2
    dur = len(L) / SR
    Smid, Sside = stft_db(mid), stft_db(side)
    freqs = np.fft.rfftfreq(NFFT, 1 / SR)
    nfr = Smid.shape[0]

    def rms_curve(x):
        k = len(x) // HOP
        return np.sqrt((x[:k * HOP].reshape(k, HOP) ** 2).mean(1) + 1e-12)

    rm, rs = 20 * np.log10(rms_curve(mid)), 20 * np.log10(rms_curve(side))
    lines = [f"reel {n}: {dur:.2f} s",
             f"peak L {db(np.abs(L).max()):.1f} dBFS, R {db(np.abs(R).max()):.1f} dBFS",
             f"RMS mid {db(np.sqrt((mid ** 2).mean())):.1f} dBFS, side {db(np.sqrt((side ** 2).mean())):.1f} dBFS "
             f"(side-mid {db(np.sqrt((side ** 2).mean())) - db(np.sqrt((mid ** 2).mean())):.1f} dB)",
             f"L/R correlation {np.corrcoef(L, R)[0, 1]:.4f}"]

    # Voice pauses: 10 ms frames where the speech band (300-3400 Hz) is low; what is left there is the bed.
    band = (freqs > 300) & (freqs < 3400)
    sp = 10 * np.log10((10 ** (Smid[:, band] / 10)).mean(1) + 1e-12)
    thr = np.percentile(sp, 20)
    quiet = sp < thr
    low = (freqs > 30) & (freqs < 150)
    hi = (freqs > 5000) & (freqs < 16000)
    lowe = 10 * np.log10((10 ** (Smid[:, low] / 10)).mean(1) + 1e-12)
    hie = 10 * np.log10((10 ** (Smid[:, hi] / 10)).mean(1) + 1e-12)
    lines.append(f"quietest 20% of frames (speech band < {thr:.1f} dB): mid RMS {np.median(rm[:nfr][quiet]):.1f} dBFS, "
                 f"side RMS {np.median(rs[:nfr][quiet]):.1f} dBFS, 30-150 Hz {np.median(lowe[quiet]):.1f} dB, "
                 f"5-16 kHz {np.median(hie[quiet]):.1f} dB")
    # per-second side level (a music bed shows up as steady side energy)
    lines.append("\nper-second RMS (dBFS): t  mid  side")
    for s in range(int(dur)):
        a, b = s * 100, min(len(rm), (s + 1) * 100)
        lines.append(f"  {s:3d}s  {10 * np.log10((10 ** (rm[a:b] / 10)).mean()):6.1f}  "
                     f"{10 * np.log10((10 ** (rs[a:b] / 10)).mean()):6.1f}")

    # Onsets: positive spectral flux, broadband and high band separately
    lin = 10 ** (Smid / 20)
    flux = np.maximum(lin[1:] - lin[:-1], 0)
    fb = flux.sum(1)
    fh = flux[:, freqs[:flux.shape[1]] > 4000].sum(1)
    fs = np.maximum(10 ** (Sside[1:] / 20) - 10 ** (Sside[:-1] / 20), 0).sum(1)
    lines.append("\nonsets (top flux peaks; t, broadband, high>4k, side) - sharp events such as clicks, pops, whooshes:")
    for name, f in (("broadband", fb), ("high", fh), ("side", fs)):
        med = np.median(f) + 1e-9
        pk = [i for i in range(2, len(f) - 2) if f[i] == f[i - 2:i + 3].max() and f[i] > 6 * med]
        pk = sorted(pk, key=lambda i: -f[i])[:25]
        lines.append(f"  {name}: " + ", ".join(f"{(i + 1) * HOP / SR:.2f}({f[i] / med:.0f}x)" for i in sorted(pk)))
    open(os.path.join(HERE, "audio", f"{n}_audio.txt"), "w").write("\n".join(lines) + "\n")

    # Picture: log-frequency spectrograms (30 Hz - 16 kHz), 1 px per 20 ms
    px_per_s = 50
    Wd = int(dur * px_per_s)
    Hs = 260
    fy = np.geomspace(30, 16000, Hs)[::-1]
    bins = np.clip(np.searchsorted(freqs, fy), 0, len(freqs) - 1)
    cols = np.clip((np.arange(Wd) / px_per_s * SR / HOP).astype(int), 0, nfr - 1)

    def panel(S, lo, hi_):
        a = S[cols][:, bins].T
        a = np.clip((a - lo) / (hi_ - lo), 0, 1)
        rgb = np.stack([a ** 0.7, a ** 1.2, a ** 2.2 * 0.6 + a * 0.4], -1)
        return (rgb * 255).astype(np.uint8)

    top = panel(Smid, -100, -20)
    bot = panel(Sside, -100, -20)
    curve_h = 120
    img = Image.new("RGB", (Wd + 60, Hs * 2 + curve_h + 70), (18, 18, 22))
    img.paste(Image.fromarray(top), (60, 20))
    img.paste(Image.fromarray(bot), (60, 40 + Hs))
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 13)
    d.text((4, 22), "MID", fill="white", font=font)
    d.text((4, 42 + Hs), "SIDE", fill="white", font=font)
    for f0 in (100, 1000, 5000, 10000):
        y = int(np.argmin(np.abs(fy - f0)))
        for yy in (20 + y, 40 + Hs + y):
            d.text((4, yy - 7), f"{f0 // 1000}k" if f0 >= 1000 else f"{f0}", fill=(150, 150, 150), font=font)
    cy = 60 + 2 * Hs
    for s in range(int(dur) + 1):
        x = 60 + s * px_per_s
        d.line([(x, cy), (x, cy + curve_h)], fill=(50, 50, 55))
        d.text((x + 2, cy + curve_h + 2), str(s), fill=(170, 170, 170), font=font)
    for curve, colr in ((rm, (90, 200, 255)), (rs, (255, 120, 90))):
        pts = []
        for x in range(Wd):
            i = min(len(curve) - 1, int(x / px_per_s * 100))
            v = np.clip((curve[i] + 80) / 80, 0, 1)
            pts.append((60 + x, cy + curve_h - v * curve_h))
        d.line(pts, fill=colr, width=1)
    d.text((64, cy + 2), "RMS mid (blue) / side (red), -80..0 dBFS", fill="white", font=font)
    img.save(os.path.join(HERE, "audio", f"{n}_spec.png"))
    print("\n".join(lines[:5]))


if __name__ == "__main__":
    for a in sys.argv[1:]:
        main(int(a))
