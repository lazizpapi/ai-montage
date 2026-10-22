import sys
from faster_whisper import WhisperModel
size = sys.argv[1] if len(sys.argv) > 1 else "small"
lang = sys.argv[2] if len(sys.argv) > 2 else None
m = WhisperModel(size, device="cpu", compute_type="int8")
segs, info = m.transcribe("audio16k.wav", word_timestamps=True, language=lang, beam_size=5, vad_filter=False)
print("lang", info.language, round(info.language_probability, 2))
for s in segs:
    print(f"[{s.start:5.2f}-{s.end:5.2f}] {s.text}")
    for w in s.words:
        print(f"    {w.start:5.2f}-{w.end:5.2f} {w.word!r} p={w.probability:.2f}")
