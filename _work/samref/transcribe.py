"""python transcribe.py [lang]
faster-whisper large-v3 with word timestamps -> words.json, words.txt ([m:ss.ss-m:ss.ss] word)."""
import json
import os
import sys

from faster_whisper import WhisperModel

HERE = os.path.dirname(os.path.abspath(__file__))


def ts(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


if __name__ == "__main__":
    lang = sys.argv[1] if len(sys.argv) > 1 else None
    try:
        model = WhisperModel("large-v3", device="cuda", compute_type="int8_float16")
        print("cuda", flush=True)
    except Exception as e:  # no cuDNN / no GPU
        print("cpu fallback:", e, flush=True)
        model = WhisperModel("large-v3", device="cpu", compute_type="int8")
    import wave
    import numpy as np
    w = wave.open(os.path.join(HERE, "audio16k.wav"))
    audio = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    segs, info = model.transcribe(audio, language=lang, word_timestamps=True,
                                  vad_filter=True, beam_size=5)
    print("language", info.language, info.language_probability, flush=True)
    out = []
    for s in segs:
        out.append({"text": s.text.strip(), "start": s.start, "end": s.end,
                    "words": [{"w": w.word.strip(), "start": round(w.start, 2), "end": round(w.end, 2),
                               "p": round(w.probability, 2)} for w in s.words]})
        if len(out) % 20 == 0:
            print(ts(s.end), flush=True)
    json.dump(out, open(os.path.join(HERE, "words.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    with open(os.path.join(HERE, "words.txt"), "w", encoding="utf-8") as f:
        for s in out:
            f.write(f"\n## [{ts(s['start'])}-{ts(s['end'])}] {s['text']}\n")
            for w in s["words"]:
                f.write(f"[{ts(w['start'])}-{ts(w['end'])}] {w['w']}\n")
    with open(os.path.join(HERE, "transcript_sentences.txt"), "w", encoding="utf-8") as f:
        for s in out:
            f.write(f"[{ts(s['start'])}-{ts(s['end'])}] {s['text']}\n")
    print(f"{sum(len(s['words']) for s in out)} words", flush=True)
