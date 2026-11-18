"""python whisper_try.py AUDIO16K.wav -- whisper large-v3 with a few settings and on parts, to pin down unclear words."""
import sys
import wave
import numpy as np
from faster_whisper import WhisperModel
w = wave.open(sys.argv[1])
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
m = WhisperModel("large-v3", device="cpu", compute_type="int8")
P1 = "Oʻzbek tilida gaplashyapman. Salom, doʻstlar, bugun bir narsani aytib beraman."
P2 = "Assalomu alaykum. Bugun men sizlarga koʻrsataman, qanday qilib ishlaydi."
parts = [("all/P1", 0, 99, P1), ("all/noprompt", 0, 99, None), ("all/P2", 0, 99, P2)]
for a in range(0, 21, 5):
    parts.append((f"{a}-{a + 7}/P1", a, a + 7, P1))
for name, a, b, prompt in parts:
    seg = x[int(a * 16000):int(b * 16000)]
    segs, _ = m.transcribe(seg, language="uz", beam_size=5, word_timestamps=True, initial_prompt=prompt, condition_on_previous_text=False)
    print(f"== {name}", flush=True)
    for s in segs:
        print("   ", " ".join(f"{w.word.strip()}({a + w.start:.2f})" for w in s.words), flush=True)
