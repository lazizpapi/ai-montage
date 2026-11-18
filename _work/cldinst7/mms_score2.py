"""Round 2: the slot after "birinchi martasida" scored on the audio around it only (23.5-28.3 s), and the level there."""
import sys
import wave

import numpy as np
import torch
from torchaudio.pipelines import MMS_FA as bundle

w = wave.open(sys.argv[1])
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
a, b = int(23.5 * 16000), int(28.3 * 16000)
seg = x[a:b]
n = 800
print("level 25.0-27.0:", " ".join(f"{(a + i) / 16000:.2f}:{int(20 * np.log10(np.sqrt((x[a + i:a + i + n] ** 2).mean()) + 1e-9))}"
                                   for i in range(int(1.5 * 16000), int(3.5 * 16000), n)))
model, tok, vocab = bundle.get_model(with_star=False), bundle.get_tokenizer(), bundle.get_dict(star=None)
with torch.inference_mode():
    em, _ = model(torch.from_numpy(seg)[None])
lp = torch.log_softmax(em[0], -1)
ratio = len(seg) / lp.shape[0] / 16000


def norm(s):
    s = s.lower().replace("ʻ", "'").replace("ʼ", "'")
    return [w for w in ("".join(c for c in wd if c in vocab and c != "-") for wd in s.split()) if w]


def loss(text):
    t = [i for ws in tok(norm(text)) for i in ws]
    return torch.nn.functional.ctc_loss(lp[:, None], torch.tensor([t]), torch.tensor([lp.shape[0]]), torch.tensor([len(t)]),
                                        blank=0, reduction="sum").item()


T = "{X} limitingiz to'liq ketib qoladi lekin"
HEAD = ["birinchi martasida", "bo'lganingizda birinchi martasida", "martasida"]
for head in HEAD[:1]:
    for o in ["bitta", "besh soatlik", "bitta besh soatlik", "besh soatli", "bisotlik", "bitta soatlik", "beshta soatlik", "bir soatlik",
              "sizning", "butun", "bisotli", "bu sutkalik", "besh soatlik bitta"]:
        txt = head + " " + T.format(X=o)
        print(f"   {loss(txt):8.2f}  {o!r}")
# where the words land with the two main readings
aligner = bundle.get_aligner()
for o in ["bitta", "besh soatlik"]:
    words = norm("birinchi martasida " + o + " limitingiz to'liq ketib qoladi lekin")
    with torch.inference_mode():
        spans = aligner(em[0], tok(words))
    print(o, " | ".join(f"{wd} {23.5 + sp[0].start * ratio:.2f}-{23.5 + sp[-1].end * ratio:.2f}" for wd, sp in zip(words, spans)))
