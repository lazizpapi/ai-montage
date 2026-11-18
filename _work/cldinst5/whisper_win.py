"""python whisper_win.py AUDIO16K.wav -- whisper large-v3 on short windows with no prompt (the prompted part runs hallucinate)."""
import sys
import wave
import numpy as np
from faster_whisper import WhisperModel
w = wave.open(sys.argv[1])
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
m = WhisperModel("large-v3", device="cpu", compute_type="int8")
for a, b in [(0, 2.7), (6.8, 10.5), (10.4, 14.2), (10.9, 13.0), (12.9, 14.2), (14.0, 17.4), (17.3, 21.15)]:
    for lang in ("uz", "ru"):
        seg = x[int(a * 16000):int(b * 16000)]
        segs, _ = m.transcribe(seg, language=lang, beam_size=5, word_timestamps=True, condition_on_previous_text=False)
        print(f"== {a}-{b} {lang}:", " ".join(f"{w.word.strip()}({a + w.start:.2f})" for s in segs for w in s.words), flush=True)
