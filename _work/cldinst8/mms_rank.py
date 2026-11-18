"""python mms_rank.py AUDIO16K.wav T0 T1 "candidate one" "candidate two" ...
Ranks candidate transcripts of one stretch of audio by their CTC loss under MMS_FA (lower = closer to what is said).
Used to choose between readings of an unclear phrase; it only ranks the candidates given, it cannot hear new ones."""
import sys
import wave

import numpy as np
import torch
from torchaudio.pipelines import MMS_FA as bundle

w = wave.open(sys.argv[1])
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
t0, t1 = float(sys.argv[2]), float(sys.argv[3])
wav = torch.from_numpy(x[int(t0 * 16000):int(t1 * 16000)].copy())[None]
vocab = bundle.get_dict()
model = bundle.get_model()
with torch.inference_mode():
    em, _ = model(wav)
lp = torch.log_softmax(em, -1)[0]


def toks(s):
    s = s.lower().replace("ʻ", "'").replace("ʼ", "'").replace("‘", "'").replace("’", "'")
    out = []
    for ch in s:
        if ch == " ":
            continue
        if ch in vocab and ch not in "-*":
            out.append(vocab[ch])
    return out


res = []
for cand in sys.argv[4:]:
    tg = toks(cand)
    loss = torch.nn.functional.ctc_loss(lp[:, None, :], torch.tensor([tg]), torch.tensor([lp.shape[0]]), torch.tensor([len(tg)]),
                                        blank=0, reduction="sum").item()
    res.append((loss / max(1, len(tg)), loss, cand))
for per, loss, cand in sorted(res):
    print(f"{per:7.3f} per char  {loss:8.1f}  {cand}")
