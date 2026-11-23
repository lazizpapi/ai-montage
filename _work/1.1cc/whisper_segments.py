# Rough Uzbek transcript with segment + word times, to find sentence ends for splitting.
import json, sys, os
import torch  # loads the CUDA DLLs (cublas, cudnn) that ctranslate2 needs on Windows
os.add_dll_directory(os.path.join(os.path.dirname(torch.__file__), "lib"))
from faster_whisper import WhisperModel
try:
    m = WhisperModel("large-v3", device="cuda", compute_type="float16")
except Exception as e:
    print("cuda failed:", e); m = WhisperModel("large-v3", device="cpu", compute_type="int8")
import wave, numpy as np
wf = wave.open(sys.argv[1]); audio = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
segs, _ = m.transcribe(audio, language="uz", word_timestamps=True, vad_filter=True)
out = []
for s in segs:
    out.append({"start": s.start, "end": s.end, "text": s.text.strip(),
                "words": [[w.start, w.end, w.word] for w in s.words]})
    print(f"{s.start:7.2f}-{s.end:7.2f} {s.text.strip()}", flush=True)
json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
