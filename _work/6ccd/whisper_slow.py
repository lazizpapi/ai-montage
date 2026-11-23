# Whisper large-v3 (GPU) on the 0.8x slowed audio, uz neutral prompt + ru, times scaled back to the source clock.
import sys, os, wave
import numpy as np
import torch
os.add_dll_directory(os.path.join(os.path.dirname(torch.__file__), "lib"))
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cuda", compute_type="float16")
wf = wave.open(sys.argv[1]); x = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
prompt = "Oʻzbek tilida gaplashyapman. Salom, doʻstlar, bugun bir narsani aytib beraman."
for lang, pr in [("uz", prompt), ("uz", None), ("ru", None)]:
    segs, _ = m.transcribe(x, language=lang, beam_size=5, word_timestamps=True, initial_prompt=pr, condition_on_previous_text=False)
    print("==", lang, bool(pr))
    for s in segs:
        print(" ".join(f"{w.word.strip()}@{w.start*0.8:.2f}" for w in s.words), flush=True)
