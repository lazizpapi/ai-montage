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
for name, a, b, prompt in [("all/noprompt", 0, 99, None), ("all/P2", 0, 99, P2),
                           ("0-3/P1", 0, 3.0, P1), ("0-3/P2", 0, 3.0, P2),
                           ("6.3-end/P1", 6.3, 99, P1), ("6.3-end/P2", 6.3, 99, P2), ("6.3-end/noprompt", 6.3, 99, None)]:
    seg = x[int(a * 16000):int(b * 16000)]
    segs, _ = m.transcribe(seg, language="uz", beam_size=5, word_timestamps=True, initial_prompt=prompt, condition_on_previous_text=False)
    print(f"== {name}", flush=True)
    for s in segs:
        print("   ", " ".join(f"{w.word.strip()}({a + w.start:.2f})" for w in s.words), flush=True)
