import sys, os, wave
import numpy as np
import torch
os.add_dll_directory(os.path.join(os.path.dirname(torch.__file__), "lib"))
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cuda", compute_type="float16")
for p in sys.argv[1:]:
    wf = wave.open(p); x = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
    for lang in ["uz", "tr", "ru", "kk", "az"]:
        for kw in [dict(), dict(initial_prompt="Oʻzbek tilida gaplashyapman. Salom, doʻstlar, bugun bir narsani aytib beraman.")]:
            segs, _ = m.transcribe(x, language=lang, beam_size=8, condition_on_previous_text=False, **kw)
            print("==", p, lang, "prompt" if kw else "", "|", " ".join(s.text.strip() for s in segs), flush=True)
