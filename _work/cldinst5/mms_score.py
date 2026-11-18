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


BASE = {"A": "bilmaganingiz", "B": "to'rt besh", "C": "ikki yuz yigirma mingmi", "D": "ikki yuz mingmi", "E": "open replaydan",
        "F": "meni chat shunaqa oldin", "G": "chiqarib yuborishim"}
TEXT = ("{A} agar sizning akkauntingizda chatpleys {F} ishlatgan bo'lsangiz sizning u instagram akkauntingizga ulangan bo'lib "
        "qoladi misol uchun men o'zim {B} oydan beri chatpleysdan foydalanib unga oyiga {C} to'lardim {D} adashmasam va endi men "
        "bu {E} tekin foydalanmoqchi bo'lsam men u yo'ldan chatpleysni birinchi {G} kerak o'chirib qo'yishim kerak instagram akkauntdan")
VAR = {
    "A": ["", "bilmaganingiz", "bilmagan", "bu bilmaganingiz", "bu yerda gap", "muhimi", "bunisi muhimi", "eng muhimi", "bu imadi gani",
          "bilmadingizmi", "unutmaganingiz", "bilmaganlar", "bir narsani bilmaganingiz", "bu ilmadi gani", "imadi gani", "ilmagani",
          "qilmaganingiz", "bilmaganingizni", "bilmaganlarga", "bundan tashqari", "va keyingisi"],
    "B": ["to'rt besh", "to'rtinchi", "to'rt", "besh", "uch to'rt", "olti", "to'rt bir", "to'rtbesh"],
    "C": ["ikki yuz yigirma mingmi", "bir yuz yigirma mingmi", "yuz yigirma mingmi", "ikki yuz yigirma ming", "ikki yuz ellik mingmi",
          "ikki yuz o'n mingmi", "ikki yuz mingmi", "ikki yuz o'ttiz mingmi"],
    "D": ["ikki yuz mingmi", "ikki yuz ming", "uch yuz mingmi", "yuz mingmi", "ikki yuz ellik mingmi", "ikki yuz o'ttiz mingmi",
          "ikki yuz o'n mingmi", "bir yuz mingmi"],
    "E": ["open replaydan", "openreplaydan", "open replydan", "open rep laydan", "openklodan", "open eyaydan", "openeydan",
          "ouen replaydan", "open repleydan", "open reliydan"],
    "F": ["meni chat shunaqa oldin", "menichat shunaqa oldin", "mini chat shunaqa oldin", "meni chat shunaqalarni oldin",
          "meni chatlarni shunaqa oldin", "va meni chat shunaqa oldin", "yoki meni chat shunaqa oldin"],
    "G": ["chiqarib yuborishim", "chiqarivorishim", "chiqarib tashlashim", "o'chirib yuborishim"],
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
