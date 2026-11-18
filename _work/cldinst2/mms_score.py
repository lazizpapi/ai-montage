"""python mms_score.py AUDIO16K.wav -- score candidate transcripts against the audio with MMS_FA's CTC (lower loss = closer).
One part is varied at a time; the rest stays at the base text."""
import sys
import wave

import numpy as np
import torch
from torchaudio.pipelines import MMS_FA as bundle

w = wave.open(sys.argv[1])
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
model, tok, vocab = bundle.get_model(with_star=False), bundle.get_tokenizer(), bundle.get_dict(star=None)
with torch.inference_mode():
    em, _ = model(torch.from_numpy(x)[None])
lp = torch.log_softmax(em[0], -1)


def norm(s):
    s = s.lower().replace("ʻ", "'").replace("ʼ", "'").replace("‘", "'").replace("’", "'")
    return [w for w in ("".join(c for c in wd if c in vocab and c != "-") for wd in s.split()) if w]


def loss(text):
    t = [i for ws in tok(norm(text)) for i in ws]
    return torch.nn.functional.ctc_loss(lp[:, None], torch.tensor([t]), torch.tensor([lp.shape[0]]), torch.tensor([len(t)]),
                                        blank=0, reduction="sum").item()


BASE = {"A": "endi", "B": "uchun", "C": "ha agar o'sha", "D": "bo'lishini so'rasangiz"}
TEXT = "{A} shaxsiy profilimizdagi kimdir yozganda biz unga javob berishimiz {B} ya'ni o'zimiz emas sun'iy intellekt javob beradi {C} sun'iy intellekt qanaqa sun'iy intellekt {D}"
VAR = {
    "A": ["", "endi", "keyin", "va", "ganda", "shunda", "keyinchalik", "agar", "endi esa", "yani"],
    "B": ["uchun", "o'rniga", "shart emas", "kerak emas"],
    "C": ["ha agar o'sha", "agar o'sha", "e agar o'sha", "endi agar o'sha", "endi u qaysi", "ha endi o'sha", "lekin o'sha", "yana o'sha",
          "e agar u", "agar u", "iya agar o'sha", "va agar o'sha", "ha agar u", "ha endi u", "yagin u"],
    "D": ["bo'lishini so'rasangiz", "bo'lishini so'rab", "bo'lishini so'ra", "bo'lishi uchun so'rov", "bo'lishini so'rot", "bo'lishini",
          "bo'ladi deb so'rasangiz", "bo'lishini so'rayapsizmi", "bo'lishini so'rashingiz", "bo'lishini so'raysiz"],
}
for part, opts in VAR.items():
    res = []
    for o in opts:
        d = dict(BASE, **{part: o})
        res.append((loss(TEXT.format(**d)), o))
    res.sort()
    print(f"== {part}")
    for l, o in res:
        print(f"   {l:8.2f}  {o!r}")
