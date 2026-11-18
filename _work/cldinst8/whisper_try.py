"""python whisper_try.py AUDIO16K.wav T0 T1 -- several whisper passes over one stretch (different prompts / beams), to pin down unclear words."""
import sys
import wave
import numpy as np
from faster_whisper import WhisperModel
w = wave.open(sys.argv[1])
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
t0, t1 = float(sys.argv[2]), float(sys.argv[3])
x = x[int(t0 * 16000):int(t1 * 16000)]
m = WhisperModel("large-v3", device="cpu", compute_type="int8")
prompts = [None,
           "Oʻzbek tilida gaplashyapman. Salom, doʻstlar, bugun bir narsani aytib beraman.",
           "Instagram akkaunt, test akkaunt, asosiy akkaunt, bot, sunʼiy intellekt.",
           "Мы проверим бота. Instagram akkaunt, user, ikkita akkaunt kerak boʻladi."]
for i, p in enumerate(prompts):
    for beam, temp in ((5, 0.0), (10, 0.0), (5, 0.4)):
        segs, _ = m.transcribe(x, language="uz", beam_size=beam, temperature=temp, initial_prompt=p, condition_on_previous_text=False,
                               word_timestamps=True)
        txt = " | ".join(s.text.strip() for s in segs)
        print(f"p{i} beam{beam} T{temp}: {txt}", flush=True)
for lang in ("ru", "tr", "kk"):
    segs, _ = m.transcribe(x, language=lang, beam_size=5, condition_on_previous_text=False)
    print(f"lang {lang}: {' | '.join(s.text.strip() for s in segs)}", flush=True)
