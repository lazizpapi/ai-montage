import wave, numpy as np
def rd(p):
    w = wave.open(p); return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
src = rd("audio16k.wav")
for i, exp in [(2, 142.509), (3, 310.744), (4, 451.218), (5, 612.879)]:
    p = rd(f"p{i}.wav")[:16000*3]
    lo = int((exp-2)*16000); seg = src[lo:lo+16000*7]
    c = np.correlate(seg, p, "valid"); k = int(np.argmax(c))
    print(i, "audio starts at source", round((lo+k)/16000, 3), "expected", exp)
