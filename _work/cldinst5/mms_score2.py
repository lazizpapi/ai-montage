"""python mms_score2.py AUDIO16K.wav -- second pass: the opening and the two prices scored together, on the clip's own span."""
import sys
import wave

import numpy as np
import torch
from torchaudio.pipelines import MMS_FA as bundle

w = wave.open(sys.argv[1])
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
model, tok, vocab = bundle.get_model(with_star=False), bundle.get_tokenizer(), bundle.get_dict(star=None)


def lp_of(a, b):
    with torch.inference_mode():
        em, _ = model(torch.from_numpy(x[int(a * 16000):int(b * 16000)])[None])
    return torch.log_softmax(em[0], -1)


def norm(s):
    s = s.lower().replace("ʻ", "'").replace("ʼ", "'").replace("‘", "'").replace("’", "'")
    return [w for w in ("".join(c for c in wd if c in vocab and c != "-") for wd in s.split()) if w]


def loss(lp, text):
    t = [i for ws in tok(norm(text)) for i in ws]
    return torch.nn.functional.ctc_loss(lp[:, None], torch.tensor([t]), torch.tensor([lp.shape[0]]), torch.tensor([len(t)]),
                                        blank=0, reduction="sum").item()


def rank(title, lp, tmpl, opts):
    print("==", title)
    for l, o in sorted((loss(lp, tmpl.format(o)), o) for o in opts):
        print(f"   {l:8.2f}  {o!r}")


lpA = lp_of(0, 2.7)
rank("opening", lpA, "{} agar sizning akkauntingizda chatpleys", [
    "bu nima degani", "nima degani", "bu nima degani endi", "bu imadi gani", "bu ilmadi gani", "bu nimani degani", "bu nima deganim",
    "yani bu nima degani", "u nima degani", "bu nima digani", "bilmagan"])
lpN = lp_of(10.4, 14.2)
rank("prices", lpN, "unga oyiga {} adashmasam", [
    "ikki yuz yigirma mingmi to'lardim ikki yuz mingmi", "ikki yuz mingmi to'lardim yuz mingmi",
    "yuz yigirma mingmi to'lardim yuz mingmi", "ikki yuz mingmi to'lardim ikki yuz mingmi",
    "ikki yuz yigirma mingmi to'lardim yuz mingmi", "yuz yigirma mingmi to'lardim ikki yuz mingmi",
    "ikki yuz mingmi to'lardim ikki yuz yigirma mingmi", "ikki yuz o'n mingmi to'lardim ikki yuz mingmi",
    "ikki yuz yigirma ming to'lardim ikki yuz ming", "yigirma mingmi to'lardim yuz mingmi"])
lpE = lp_of(14.0, 17.4)
rank("product", lpE, "va endi men bu {} tekin foydalanmoqchi bo'lsam", [
    "open replaydan", "openreplaydan", "open replydan", "open repleydan", "open reliydan", "opn replaydan", "o'pen replaydan",
    "open eyaydan", "openklodan", "open rayderdan", "open relaydan", "openreypdan"])
