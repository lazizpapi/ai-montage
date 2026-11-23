# Whisper large-v3 (GPU) on one stretch of audio16k.wav (t0..t1), with and without the neutral prompt; checks the clip's last words.
import json, sys, os, wave
import numpy as np
import torch
os.add_dll_directory(os.path.join(os.path.dirname(torch.__file__), "lib"))
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cuda", compute_type="float16")
wf = wave.open(sys.argv[1]); x = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
t0, t1 = float(sys.argv[2]), float(sys.argv[3]); x = x[int(t0 * 16000):int(t1 * 16000)]
for prompt in (None, "Oʻzbek tilida gaplashyapman. Salom, doʻstlar, bugun bir narsani aytib beraman."):
    for beam in (1, 5):
        segs, _ = m.transcribe(x, language="uz", beam_size=beam, word_timestamps=True, initial_prompt=prompt, condition_on_previous_text=False)
        print("prompt" if prompt else "no prompt", "beam", beam, ":", " ".join(f"{w.word.strip()}[{w.start + t0:.2f}]" for s in segs for w in s.words), flush=True)
