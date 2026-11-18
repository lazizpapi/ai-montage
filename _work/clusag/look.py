import wave, numpy as np
wf = wave.open("audio16k.wav"); a = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32)
for c in [142.28, 310.53, 451.03, 612.74]:
    s = int((c-0.7)*16000); row = []
    for k in range(28):  # 50 ms bins
        seg = a[s+k*800:s+(k+1)*800]; row.append(int(20*np.log10(np.sqrt((seg**2).mean())/32768+1e-9)))
    print(f"{c-0.7:.2f}:", " ".join(f"{v:3d}" for v in row))
