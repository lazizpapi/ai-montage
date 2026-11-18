"""python describe_gemini.py 1 2 3 4 5 [--model M]
Sends each reference reel (mp4, inline) to Gemini and asks for its sound design: the music bed and every
sound effect with times and the on-screen event it accompanies. These are what I can't hear myself.
-> N_sound_gemini.json. The key is read like transcribe_gemini.py does and is never printed."""
import base64
import json
import os
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = "/Users/smartbook/Documents/ai-montage"
SRC = os.path.join(ROOT, "sources", "REELS", "Guidline-source")
HERE = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[1:]
model = "gemini-3.1-pro-preview"
if "--model" in args:
    k = args.index("--model")
    model = args[k + 1]
    del args[k:k + 2]


def api_key():
    if os.environ.get("GEMINI_API_KEY"):
        return os.environ["GEMINI_API_KEY"].strip()
    for line in open(os.path.join(ROOT, ".env")):
        name = line.split("=", 1)[0].strip().upper().replace("-", "_")
        if "=" in line and name in ("GEMINI_API_KEY", "GOOGLE_API_KEY"):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    sys.exit("no key in .env")


KEY = api_key()

PROMPT = """You are a sound designer reviewing a finished vertical Instagram reel (a man talking to camera with
animated UI-card B-roll). Listen carefully to the whole soundtrack and report its sound design.

1. music: is there a music bed under the voice? If so: genre/style, mood, instruments, approximate BPM,
   how loud it sits relative to the voice (e.g. "about 20 dB under"), whether it ducks under speech,
   whether it changes, drops out, or hits a stinger anywhere (with times), and how it starts and ends.
2. sfx: list EVERY added sound effect (not speech, not the music itself) with its start time in seconds
   (two decimals, accurate to the audio), duration, type (whoosh, swoosh, swipe, riser, impact/boom, click,
   mouse click, keyboard typing, pop, bubble, ding/chime, notification, camera shutter, glitch, scratch,
   cash register, tick/counter, sparkle/shimmer, etc.), a short description of the sound, its loudness
   relative to the voice (quieter/similar/louder), and what happens on screen at that moment.
3. voice: how the voice is processed (EQ, compression, de-essing, room tone, noise floor), and whether
   any words are cut tight (jump cuts / silence removed between phrases).
4. overall: the mix strategy in 3-5 sentences: how dense the SFX are, what kinds of visual events get
   a sound and which do not.
Be precise and do not invent sounds you cannot hear. If unsure, say so in the description."""

SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "music": {"type": "OBJECT", "properties": {
            "present": {"type": "BOOLEAN"}, "style": {"type": "STRING"}, "mood": {"type": "STRING"},
            "instruments": {"type": "STRING"}, "bpm": {"type": "NUMBER"},
            "level_vs_voice": {"type": "STRING"}, "ducking": {"type": "STRING"},
            "changes": {"type": "STRING"}, "start_end": {"type": "STRING"}},
            "required": ["present", "style", "mood", "instruments", "bpm", "level_vs_voice", "ducking", "changes",
                         "start_end"]},
        "sfx": {"type": "ARRAY", "items": {"type": "OBJECT", "properties": {
            "t": {"type": "NUMBER"}, "dur": {"type": "NUMBER"}, "type": {"type": "STRING"},
            "sound": {"type": "STRING"}, "loudness": {"type": "STRING"}, "on_screen": {"type": "STRING"}},
            "required": ["t", "dur", "type", "sound", "loudness", "on_screen"]}},
        "voice": {"type": "STRING"},
        "overall": {"type": "STRING"},
    },
    "required": ["music", "sfx", "voice", "overall"],
}


def call(n):
    data = open(os.path.join(SRC, f"{n}.mp4"), "rb").read()
    body = {
        "contents": [{"parts": [
            {"inline_data": {"mime_type": "video/mp4", "data": base64.b64encode(data).decode()}},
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
            out = json.loads(resp["candidates"][0]["content"]["parts"][0]["text"])
            json.dump(out, open(os.path.join(HERE, f"{n}_sound_gemini.json"), "w"), indent=1)
            return f"reel {n}: music={out['music']['present']} sfx={len(out['sfx'])}"
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors="replace")[:300]
            if e.code in (429, 500, 503) and attempt < 3:
                time.sleep(8 * (attempt + 1))
                continue
            return f"reel {n}: HTTP {e.code}: {msg}"
        except (TimeoutError, OSError, urllib.error.URLError, json.JSONDecodeError, KeyError) as e:
            if attempt < 3:
                continue
            return f"reel {n}: failed {e!r}"


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as ex:
        for line in ex.map(call, [int(a) for a in args]):
            print(line, flush=True)
