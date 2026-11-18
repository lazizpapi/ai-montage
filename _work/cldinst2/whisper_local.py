"""python whisper_local.py AUDIO16K.wav  -- free local fallback when Gemini has no credits. Prints rough Uzbek text to correct by hand.
Reads the wav with the wave module and passes samples: faster-whisper's own decoder breaks with the installed PyAV (metadata_errors)."""
import sys
import wave
import numpy as np
from faster_whisper import WhisperModel
w = wave.open(sys.argv[1])
assert w.getframerate() == 16000 and w.getnchannels() == 1
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
m = WhisperModel("large-v3", device="cpu", compute_type="int8")
prompt = "Oʻzbek tilida gaplashyapman. Salom, doʻstlar, bugun bir narsani aytib beraman."
segs, _ = m.transcribe(x, language="uz", beam_size=5, word_timestamps=True, initial_prompt=prompt, condition_on_previous_text=False)
for s in segs:
    print(f"[{s.start:.2f}-{s.end:.2f}] {s.text}", flush=True)
    print("   ", " ".join(f"{w.word.strip()}({w.start:.2f}, p={w.probability:.2f})" for w in s.words), flush=True)
