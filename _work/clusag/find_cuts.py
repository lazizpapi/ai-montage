# Snap each sentence-boundary cut to the quietest 10 ms in the gap Whisper found.
import wave, numpy as np
wf = wave.open("audio16k.wav"); a = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32)
win = 160  # 10 ms
rms = np.sqrt(np.convolve(a**2, np.ones(win)/win, "same"))
# (end of last word, start of next sentence): after LH1, after LH4, after LH6, after LH7
for end, start in [(142.22, 142.34), (310.44, 310.62), (450.92, 451.12), (612.68, 612.80)]:
    lo, hi = int((end-0.25)*16000), int((start+0.25)*16000)
    i = lo + int(np.argmin(rms[lo:hi]))
    print(f"{end:.2f}-{start:.2f} -> cut {i/16000:.3f}  rms {20*np.log10(rms[i]/32768+1e-9):.1f} dB")
