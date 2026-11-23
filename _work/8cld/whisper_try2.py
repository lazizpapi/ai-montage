# Whisper large-v3 on the end spans alone (what is said at 23.45-24.05?)
import os, wave
import numpy as np
import torch
os.add_dll_directory(os.path.join(os.path.dirname(torch.__file__), "lib"))
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cuda", compute_type="float16")
wf = wave.open("audio16k.wav"); x = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
for a, b in [(23.3, 24.3), (22.0, 24.3), (24.3, 27.09), (23.3, 27.09), (8.0, 13.0), (9.5, 11.9)]:
    seg = np.concatenate([np.zeros(8000, np.float32), x[int(a * 16000):int(b * 16000)], np.zeros(8000, np.float32)])
    for lang in ["uz", "ru", None]:
        segs, _ = m.transcribe(seg, language=lang, beam_size=5, condition_on_previous_text=False, vad_filter=False, word_timestamps=True)
        print(f"{a}-{b} {lang}: " + " | ".join(f"{w.word.strip()}@{a - 0.5 + w.start:.2f}" for s in segs for w in s.words), flush=True)
