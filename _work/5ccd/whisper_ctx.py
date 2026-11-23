# Whisper large-v3 (GPU) on neighbour-clip snippets, uz + tr + ru, for context only.
import sys, os, wave
import numpy as np
import torch
os.add_dll_directory(os.path.join(os.path.dirname(torch.__file__), "lib"))
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cuda", compute_type="float16")
for p in sys.argv[1:]:
    wf = wave.open(p); x = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
    for lang in ["uz", "tr", "ru"]:
        segs, _ = m.transcribe(x, language=lang, beam_size=5, word_timestamps=True, condition_on_previous_text=False)
        print("==", p, lang)
        for s in segs:
            print(f"{s.start:6.2f}-{s.end:6.2f} {s.text.strip()}", flush=True)
