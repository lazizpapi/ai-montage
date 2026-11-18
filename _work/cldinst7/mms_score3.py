"""Round 3: "sizning limitingiz ___" (16.0-19.6 s) and what fills 25.55-26.27 before "bitta", each on its own stretch of audio."""
import sys
import wave

import numpy as np
import torch
from torchaudio.pipelines import MMS_FA as bundle

w = wave.open(sys.argv[1])
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
model, tok, vocab = bundle.get_model(with_star=False), bundle.get_tokenizer(), bundle.get_dict(star=None)


def norm(s):
    s = s.lower().replace("ʻ", "'").replace("ʼ", "'")
    return [w for w in ("".join(c for c in wd if c in vocab and c != "-") for wd in s.split()) if w]


def run(a, b, template, opts):
    seg = x[int(a * 16000):int(b * 16000)]
    with torch.inference_mode():
        em, _ = model(torch.from_numpy(seg)[None])
    lp = torch.log_softmax(em[0], -1)
    res = []
    for o in opts:
        t = [i for ws in tok(norm(template.format(X=o))) for i in ws]
        res.append((torch.nn.functional.ctc_loss(lp[:, None], torch.tensor([t]), torch.tensor([lp.shape[0]]), torch.tensor([len(t)]),
                                                 blank=0, reduction="sum").item(), o))
    for l, o in sorted(res):
        print(f"   {l:8.2f}  {o!r}")


print("== 15.8-19.6")
run(15.8, 19.6, "va shu holatda sizning limitingiz {X} juda ham tez ketadi",
    ["tez ketib qoladi", "tez ketadi", "bir tez ketadi", "birdan tez ketadi", "birdan tez ketib qoladi", "bir tez ketib qoladi",
     "juda tez ketadi", "tez ketib boradi", "bir zumda tez ketadi", "birpasda tez ketadi"])
print("== 24.2-27.4")
run(24.2, 27.4, "birinchi martasida {X} limitingiz to'liq",
    ["bitta", "sizning bitta", "e bitta", "mana bitta", "bu bitta", "o'sha bitta", "albatta bitta", "bitta sizning", "besh soatlik", "sizning besh soatlik",
     "e besh soatlik", "bir sutkalik", "bitta kunlik"])
