"""python transcribe.py 1 2 3 4 5
English reels -> local faster-whisper large-v3 with word timestamps (no API).
Writes audio/N_16k.wav, audio/N_48k.wav, N_words.txt ([m:ss.ss-m:ss.ss] word) and N_words.json."""
import json
import os
import subprocess
import sys

import imageio_ffmpeg
from faster_whisper import WhisperModel

ROOT = "/Users/smartbook/Documents/ai-montage"
SRC = os.path.join(ROOT, "sources", "REELS", "Guidline-source")
HERE = os.path.dirname(os.path.abspath(__file__))
FF = imageio_ffmpeg.get_ffmpeg_exe()
os.makedirs(os.path.join(HERE, "audio"), exist_ok=True)


def ts(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


def extract(n):
    src = os.path.join(SRC, f"{n}.mp4")
    a16 = os.path.join(HERE, "audio", f"{n}_16k.wav")
    a48 = os.path.join(HERE, "audio", f"{n}_48k.wav")
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", src, "-vn", "-ac", "1", "-ar", "16000", a16], check=True)
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", src, "-vn", "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", a48],
                   check=True)
    return a16


if __name__ == "__main__":
    model = WhisperModel("large-v3", device="cpu", compute_type="int8")
    for a in sys.argv[1:]:
        n = int(a)
        a16 = extract(n)
        segs, info = model.transcribe(a16, language="en", word_timestamps=True, vad_filter=False, beam_size=5)
        out = []
        for s in segs:
            out.append({"text": s.text.strip(), "start": s.start, "end": s.end,
                        "words": [{"w": w.word.strip(), "start": round(w.start, 2), "end": round(w.end, 2),
                                   "p": round(w.probability, 2)} for w in s.words]})
        json.dump(out, open(os.path.join(HERE, f"{n}_words.json"), "w"), indent=1)
        with open(os.path.join(HERE, f"{n}_words.txt"), "w") as f:
            for s in out:
                f.write(f"\n## [{ts(s['start'])}-{ts(s['end'])}] {s['text']}\n")
                for w in s["words"]:
                    f.write(f"[{ts(w['start'])}-{ts(w['end'])}] {w['w']}\n")
        print(f"reel {n}: {sum(len(s['words']) for s in out)} words", flush=True)
