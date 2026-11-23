# Whisper large-v3 on one span with language=ru / tr, to hear the doubtful words a second way (he mixes Russian words in).
import json, sys, os, wave
import numpy as np
import torch
os.add_dll_directory(os.path.join(os.path.dirname(torch.__file__), "lib"))
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cuda", compute_type="float16")
wf = wave.open(sys.argv[1]); x = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
for lang in ["ru", "uz", "tr"]:
    for t0, t1 in [(0, 2.4), (2.3, 5.4), (5.3, 8.1), (8.0, 10.5)]:
        seg = x[int(t0 * 16000):int(t1 * 16000)]
        segs, _ = m.transcribe(seg, language=lang, beam_size=5, temperature=0, condition_on_previous_text=False)
        print(lang, f"{t0:4.1f}-{t1:4.1f}", " ".join(s.text.strip() for s in segs), flush=True)
