# Whisper large-v3 (GPU) in other languages, as a phonetic second opinion on unclear Uzbek words.
import json, sys, os, wave
import numpy as np
import torch
os.add_dll_directory(os.path.join(os.path.dirname(torch.__file__), "lib"))
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cuda", compute_type="float16")
wf = wave.open(sys.argv[1]); x = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
for lang in ["ru", "tr", "kk"]:
    segs, _ = m.transcribe(x, language=lang, beam_size=5, word_timestamps=True, condition_on_previous_text=False)
    print("==", lang)
    for s in segs:
        print(" ".join(f"{w.word.strip()}@{w.start:.2f}" for w in s.words), flush=True)
