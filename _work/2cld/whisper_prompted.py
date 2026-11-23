# Whisper large-v3 (GPU) with a neutral Uzbek Latin prompt; prints segments + word times.
import json, sys, os, wave
import numpy as np
import torch
os.add_dll_directory(os.path.join(os.path.dirname(torch.__file__), "lib"))
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cuda", compute_type="float16")
wf = wave.open(sys.argv[1]); x = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
prompt = "Oʻzbek tilida gaplashyapman. Salom, doʻstlar, bugun bir narsani aytib beraman."
segs, _ = m.transcribe(x, language="uz", beam_size=5, word_timestamps=True, initial_prompt=prompt, condition_on_previous_text=False)
out = []
for s in segs:
    out.append({"start": s.start, "end": s.end, "text": s.text.strip(), "words": [[w.start, w.end, w.word, w.probability] for w in s.words]})
    print(f"{s.start:6.2f}-{s.end:6.2f} {s.text.strip()}", flush=True)
json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
