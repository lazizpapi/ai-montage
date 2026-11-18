"""python whisper_try2.py AUDIO16K.wav T0 T1 [T0 T1 ...] -- a few whisper passes per stretch (fewer than whisper_try.py)."""
import sys
import wave
import numpy as np
from faster_whisper import WhisperModel
w = wave.open(sys.argv[1])
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
m = WhisperModel("large-v3", device="cpu", compute_type="int8")
prompts = [None,
           "Oʻzbek tilida gaplashyapman. Salom, doʻstlar, bugun bir narsani aytib beraman.",
           "Claude, bot, prompt, online, brauzer, kompyuter, Instagram."]
a = sys.argv[2:]
for t0, t1 in zip(a[0::2], a[1::2]):
    seg = x[int(float(t0) * 16000):int(float(t1) * 16000)]
    print(f"== {t0}-{t1}", flush=True)
    for i, p in enumerate(prompts):
        segs, _ = m.transcribe(seg, language="uz", beam_size=5, initial_prompt=p, condition_on_previous_text=False)
        print(f"p{i}: {' | '.join(s.text.strip() for s in segs)}", flush=True)
    for lang in ("ru", "tr"):
        segs, _ = m.transcribe(seg, language=lang, beam_size=5, condition_on_previous_text=False)
        print(f"{lang}: {' | '.join(s.text.strip() for s in segs)}", flush=True)
