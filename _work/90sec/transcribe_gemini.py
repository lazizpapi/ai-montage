"""python transcribe_gemini.py AUDIO16K.wav OUT.txt [model]

Transcribes Uzbek speech with the Gemini API, word by word, with times in seconds.
The key is read from $GEMINI_API_KEY or from ai-montage/.env (GEMINI_API_KEY=...); it is never printed.
The audio is cut into ~30 s chunks at quiet points so Gemini's timestamps stay accurate,
and each chunk's times are offset back onto the full timeline.
Writes OUT.txt (one word per line as [m:ss.ss–m:ss.ss] word, with ## segment lines) and OUT.json."""
import base64
import io
import json
import os
import sys
import time
import urllib.error
import urllib.request
import wave
from concurrent.futures import ThreadPoolExecutor

import numpy as np

ROOT = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.abspath(os.path.join(ROOT, "..", ".."))
src, out = sys.argv[1], sys.argv[2]
model = sys.argv[3] if len(sys.argv) > 3 else "gemini-3.1-pro-preview"
CHUNK, SEARCH = 30.0, 4.0  # target chunk length, and how far to look for a quiet cut point


def api_key():
    if os.environ.get("GEMINI_API_KEY"):
        return os.environ["GEMINI_API_KEY"].strip()
    env = os.path.join(PROJECT, ".env")
    if os.path.exists(env):
        for line in open(env):
            name = line.split("=", 1)[0].strip().upper().replace("-", "_")
            if "=" in line and name in ("GEMINI_API_KEY", "GOOGLE_API_KEY"):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    sys.exit("No key: put GEMINI_API_KEY=... in " + env)


KEY = api_key()


def ts(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


w = wave.open(src)
sr = w.getframerate()
pcm = np.frombuffer(w.readframes(w.getnframes()), np.int16)
dur = len(pcm) / sr

# quiet cut points: lowest 50 ms RMS within ±SEARCH of every CHUNK boundary
hop = int(sr * 0.05)
rms = np.array([np.sqrt((pcm[i:i + hop].astype(np.float32) ** 2).mean()) for i in range(0, len(pcm) - hop, hop)])
cuts = [0.0]
while dur - cuts[-1] > CHUNK + SEARCH:
    lo, hi = int((cuts[-1] + CHUNK - SEARCH) / 0.05), int((cuts[-1] + CHUNK + SEARCH) / 0.05)
    cuts.append((lo + int(np.argmin(rms[lo:hi]))) * 0.05 + 0.025)
cuts.append(dur)

PROMPT = """This is a clip of a man speaking Uzbek (with some English/Russian words such as ChatGPT, Claude, Gemini, OpenAI, AI, prompt, YouTube, million).
Transcribe EVERY spoken word, in order, in Uzbek Latin script with standard spelling (oʻ, gʻ, sh, ch, ʼ). Keep English brand names as written in English (ChatGPT, OpenAI, GPT, Google, YouTube, Claude).
Numbers: write them as spoken words, not digits.
For each word give its start and end time in seconds from the start of THIS clip, with two decimals. Times must be accurate to the audio; do not spread words evenly.
Also group the words into sentences."""

SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "sentences": {
            "type": "ARRAY",
            "items": {
                "type": "OBJECT",
                "properties": {
                    "text": {"type": "STRING"},
                    "words": {
                        "type": "ARRAY",
                        "items": {
                            "type": "OBJECT",
                            "properties": {
                                "w": {"type": "STRING"},
                                "start": {"type": "NUMBER"},
                                "end": {"type": "NUMBER"},
                            },
                            "required": ["w", "start", "end"],
                        },
                    },
                },
                "required": ["text", "words"],
            },
        }
    },
    "required": ["sentences"],
}


def call(wav_bytes):
    body = {
        "contents": [{"parts": [
            {"inline_data": {"mime_type": "audio/wav", "data": base64.b64encode(wav_bytes).decode()}},
            {"text": PROMPT},
        ]}],
        "generationConfig": {"temperature": 0, "responseMimeType": "application/json", "responseSchema": SCHEMA},
    }
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    req = urllib.request.Request(url, json.dumps(body).encode(),
                                 {"Content-Type": "application/json", "x-goog-api-key": KEY})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                resp = json.load(r)
            return json.loads(resp["candidates"][0]["content"]["parts"][0]["text"])
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:400]
            if e.code in (429, 500, 503) and attempt < 3:
                time.sleep(5 * (attempt + 1))
                continue
            sys.exit(f"HTTP {e.code}: {msg}")
        except (TimeoutError, OSError, urllib.error.URLError, json.JSONDecodeError, KeyError) as e:
            if attempt < 3:
                print(f"  retry after {e!r}", flush=True)
                continue
            raise


def chunk(ab):
    a, b = ab
    buf = io.BytesIO()
    with wave.open(buf, "wb") as o:
        o.setnchannels(1)
        o.setsampwidth(2)
        o.setframerate(sr)
        o.writeframes(pcm[int(a * sr):int(b * sr)].tobytes())
    return call(buf.getvalue())


spans = list(zip(cuts[:-1], cuts[1:]))
with ThreadPoolExecutor(len(spans)) as ex:
    datas = list(ex.map(chunk, spans))
result = []
for (a, b), data in zip(spans, datas):
    for s in data["sentences"]:
        words = [{"w": x["w"], "start": round(a + max(0.0, x["start"]), 2), "end": round(a + min(b - a, x["end"]), 2)}
                 for x in s["words"]]
        if words:
            result.append({"text": s["text"], "start": words[0]["start"], "end": words[-1]["end"], "words": words})
    print(f"chunk {ts(a)}–{ts(b)}: {sum(len(s['words']) for s in data['sentences'])} words", flush=True)

json.dump({"model": model, "chunks": cuts, "sentences": result}, open(os.path.splitext(out)[0] + ".json", "w"),
          ensure_ascii=False, indent=1)
with open(out, "w") as f:
    f.write(f"# gemini model={model} duration={dur:.2f} chunks={[round(c, 2) for c in cuts]}\n")
    for s in result:
        f.write(f"\n## [{ts(s['start'])}–{ts(s['end'])}] {s['text']}\n")
        for x in s["words"]:
            f.write(f"[{ts(x['start'])}–{ts(x['end'])}] {x['w']}\n")
print("wrote", out)
