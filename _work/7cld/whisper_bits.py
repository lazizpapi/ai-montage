# Re-hear doubtful spans with whisper large-v3 (GPU) in several languages, no prompt: python whisper_bits.py audio16k.wav
import os, sys, wave
import numpy as np
import torch
os.add_dll_directory(os.path.join(os.path.dirname(torch.__file__), "lib"))
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cuda", compute_type="float16")
wf = wave.open(sys.argv[1]); x = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
SR = 16000
for a, b in [(0.0, 3.95), (10.9, 15.75), (15.6, 18.49)]:
    seg = x[int(a * SR):int(b * SR)]
    for lang in ("uz", "ru", "tr"):
        out, _ = m.transcribe(seg, language=lang, beam_size=5, condition_on_previous_text=False, vad_filter=False)
        print(f"{a:5.2f}-{b:5.2f} [{lang}] " + " ".join(s.text.strip() for s in out), flush=True)
