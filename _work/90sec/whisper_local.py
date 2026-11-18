"""python whisper_local.py AUDIO16K.wav  -- free local fallback when Gemini has no credits. Prints rough Uzbek text to correct by hand."""
import sys
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cpu", compute_type="int8")
prompt = "Oʻzbek tilida gaplashyapman. Salom, doʻstlar, bugun bir narsani aytib beraman."
segs, _ = m.transcribe(sys.argv[1], language="uz", beam_size=5, word_timestamps=True, initial_prompt=prompt, condition_on_previous_text=False)
for s in segs:
    print(f"[{s.start:.2f}-{s.end:.2f}] {s.text}")
    print("   ", " ".join(f"{w.word.strip()}({w.start:.2f}, p={w.probability:.2f})" for w in s.words))
