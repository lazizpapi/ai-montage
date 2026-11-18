"""Round 4: the price he names for ChatPlace (34.8-38.2 s); it goes on screen, so check the number."""
import sys
import wave

import numpy as np
import torch
from torchaudio.pipelines import MMS_FA as bundle

w = wave.open(sys.argv[1])
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
model, tok, vocab = bundle.get_model(with_star=False), bundle.get_tokenizer(), bundle.get_dict(star=None)
seg = x[int(34.8 * 16000):int(38.2 * 16000)]
with torch.inference_mode():
    em, _ = model(torch.from_numpy(seg)[None])
lp = torch.log_softmax(em[0], -1)


def norm(s):
    s = s.lower().replace("ʻ", "'").replace("ʼ", "'")
    return [w for w in ("".join(c for c in wd if c in vocab and c != "-") for wd in s.split()) if w]


res = []
for o in ["ikki yuz", "uch yuz", "yuz", "bir yuz", "besh yuz", "ikki yuz ellik", "to'rt yuz", "ikki yuzta", "ikki ming", "olti yuz", "yetti yuz"]:
    t = [i for ws in tok(norm(f"misol uchun chatpleysga har oy {o} mingmi to'laydi endi")) for i in ws]
    res.append((torch.nn.functional.ctc_loss(lp[:, None], torch.tensor([t]), torch.tensor([lp.shape[0]]), torch.tensor([len(t)]),
                                             blank=0, reduction="sum").item(), o))
for l, o in sorted(res):
    print(f"   {l:8.2f}  {o!r}")
