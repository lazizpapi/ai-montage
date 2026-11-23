# Whisper large-v3 (GPU) on the doubtful spans alone, a few decode settings, to read the unclear words.
import os, sys, wave
import numpy as np
import torch
os.add_dll_directory(os.path.join(os.path.dirname(torch.__file__), "lib"))
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cuda", compute_type="float16")
wf = wave.open("audio16k.wav"); x = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
SPANS = [(0.0, 6.0), (5.6, 7.9), (7.5, 12.9), (12.6, 20.5), (20.3, 27.09)]
P1 = "Oʻzbek tilida gaplashyapman. Salom, doʻstlar, bugun bir narsani aytib beraman."
P2 = "Claude Pro plan narxi, oylik toʻlov, haftalik limit."
for a, b in SPANS:
    seg = x[int(a * 16000):int(b * 16000)]
    print(f"=== {a}-{b}", flush=True)
    for name, kw in [("uz", dict(language="uz")), ("uz-p1", dict(language="uz", initial_prompt=P1)),
                     ("uz-p2", dict(language="uz", initial_prompt=P2)), ("ru", dict(language="ru")),
                     ("uz-t", dict(language="uz", temperature=0.4, best_of=5))]:
        segs, _ = m.transcribe(seg, beam_size=5, condition_on_previous_text=False, vad_filter=False, **kw)
        print(f"  {name:6s} " + " ".join(s.text.strip() for s in segs), flush=True)
