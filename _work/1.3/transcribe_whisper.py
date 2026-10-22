"""python transcribe.py AUDIO16K.wav OUT.txt [model] [lang]
Writes one word per line as [m:ss.ss–m:ss.ss] word, with each segment's text above its words."""
import sys
from faster_whisper import WhisperModel

src, out = sys.argv[1], sys.argv[2]
size = sys.argv[3] if len(sys.argv) > 3 else "small"
lang = sys.argv[4] if len(sys.argv) > 4 else "uz"


def ts(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


m = WhisperModel(size, device="cpu", compute_type="int8")
segs, info = m.transcribe(src, word_timestamps=True, language=lang, beam_size=5, vad_filter=False, condition_on_previous_text=False)
with open(out, "w") as f:
    f.write(f"# model={size} lang={info.language} duration={info.duration:.2f}\n")
    for s in segs:
        f.write(f"\n## [{ts(s.start)}–{ts(s.end)}] {s.text.strip()}\n")
        for w in s.words:
            f.write(f"[{ts(w.start)}–{ts(w.end)}] {w.word.strip()}\n")
        f.flush()
