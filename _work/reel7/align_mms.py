"""python align_mms.py AUDIO16K.wav GEMINI.json OUT.txt
Forced alignment of a known transcript (Gemini's words) to the audio with torchaudio's MMS_FA
(wav2vec2 CTC, 1100+ languages, romanized text). Gemini's text is clean but its timings drift
0.1-0.4 s; whisper's timings land early. This keeps Gemini's words and replaces the times.
Writes OUT.txt (one word per line as [m:ss.ss–m:ss.ss] word, sentence text above) and OUT.json
(same structure as the Gemini json)."""
import json
import re
import sys
import wave

import numpy as np
import torch
from torchaudio.pipelines import MMS_FA as bundle

src, gem, out = sys.argv[1], sys.argv[2], sys.argv[3]

w = wave.open(src)
assert w.getframerate() == bundle.sample_rate and w.getnchannels() == 1
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
wav = torch.from_numpy(x)[None]

sents = json.load(open(gem))["sentences"]
words = [wd["w"] for s in sents for wd in s["words"]]
vocab = bundle.get_dict()


def norm(word):
    # Uzbek Latin: oʻ/gʻ and the tutuq belgisi become an apostrophe if the model has one, else vanish
    word = word.lower().replace("ʻ", "'").replace("ʼ", "'").replace("‘", "'").replace("’", "'")
    word = "".join(c for c in word if c in vocab and c not in "-*")
    return word or "*"


toks = [norm(wd) for wd in words]
model = bundle.get_model()
tokenizer = bundle.get_tokenizer()
aligner = bundle.get_aligner()
with torch.inference_mode():
    emission, _ = model(wav)
    spans = aligner(emission[0], tokenizer(toks))
ratio = wav.shape[1] / emission.shape[1] / bundle.sample_rate

times = [(sp[0].start * ratio, sp[-1].end * ratio) for sp in spans]


def ts(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


i = 0
res = {"model": "mms_fa (text from " + json.load(open(gem)).get("model", "gemini") + ")", "sentences": []}
with open(out, "w") as f:
    f.write(f"# forced alignment: torchaudio MMS_FA, text from {gem}\n")
    for s in sents:
        n = len(s["words"])
        ws = [{"w": s["words"][k]["w"], "start": round(times[i + k][0], 3), "end": round(times[i + k][1], 3)} for k in range(n)]
        i += n
        res["sentences"].append({"text": s["text"], "start": ws[0]["start"], "end": ws[-1]["end"], "words": ws})
        f.write(f"\n## [{ts(ws[0]['start'])}–{ts(ws[-1]['end'])}] {s['text']}\n")
        for wd in ws:
            f.write(f"[{ts(wd['start'])}–{ts(wd['end'])}] {wd['w']}\n")
json.dump(res, open(re.sub(r"\.txt$", "", out) + ".json", "w"), ensure_ascii=False, indent=1)
print(open(out).read())
