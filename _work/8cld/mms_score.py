"""python mms_score.py -- score candidate readings of the doubtful spans against the audio with MMS_FA's CTC (lower = closer).
One part varies at a time; the rest stays at the base text. (After _work/cldinst5/mms_score.py.)"""
import wave
import numpy as np
import torch
from torchaudio.pipelines import MMS_FA as bundle

w = wave.open("audio16k.wav")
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


BASE = {"A": "lekin oylik turadi siz", "B": "yechib oladi", "C": "va bundan siz nima olasiz", "D": "shu mumkin",
        "E": "haftalik yuzichini bir martalik uch martalik", "F": "ishlatib ko'rsangiz bo'ladi",
        "G": "to'qson foizi to'qson to'qqiz foizi tarzi", "H": "boya aytib o'tganimdek", "I": "ochsangiz bo'ladi"}
TEXT = ("bu yigirma dollar turadi hozir mana bu yerda o'n yetti dollar ko'rsatib turibdi {A} yigirma dollar sizdan {B} "
        "{C} {D} bu yerda siz feybl modelini {E} {F} va uning ichida har qanaqa {H} klod kod konnektor va klodning {G} "
        "funksiyalarini mana shu pro planni olish orqali {I} pro planni ochganingizdan so'ng sizga klod limit beradi")
VAR = {
    "A": ["lekin oylik turadi siz", "lekin oylik to'lasangiz", "lekin oylik to'lovda siz", "lekin oyiga turadi siz",
          "lekin oylik turaydi siz", "lekin oylikda turadi siz", "lekin oylik olsangiz siz", "lekin oylik turaverasiz"],
    "B": ["yechib oladi", "yechib olayapti", "yechib oladi deb", "yechvoladi", "yechib turadi"],
    "C": ["va bundan siz nima olasiz", "va bundan siz nima olaman", "va bundan siz nima olishingiz", "va bunda siz nima olasiz",
          "va buning uchun siz nima olasiz", "bundan siz nima olasiz", "va bundan nima olasiz"],
    "D": ["shu mumkin", "shuni ko'ramiz", "shunaqa", "shuni ko'ring", "siz bilan", "shuning uchun", "shu nima", "shuni",
          "sizning", "shunda", "shu ning ko'rinishi", "shu nuqtai"],
    "E": ["haftalik yuzichini bir martalik uch martalik", "haftalik limit ichida bir martalik uch martalik",
          "haftasiga bir marta ikki marta uch marta", "haftalik yo ikkichini bir martalik uch martalik",
          "haftalik yuz ichida bir martalik uch martalik", "haftalik ikki-uch marta bir martalik uch martalik",
          "haftalik o'z ichini bir martalik uch martalik", "haftalik yuzichini bir martalik ikki martalik",
          "haftalik yuzichini bir martalik uch martik", "haftalik yuz ichini bir marta uch marta",
          "haftalik bir martalik ikki martalik uch martalik", "haftalik yoki kunlik bir martalik uch martalik",
          "haftalik yo'q ichini bir martalik uch martalik", "haftalik yuzta ichini bir martalik uch martalik"],
    "F": ["ishlatib ko'rsangiz bo'ladi", "ishlatib ko'rishingiz bo'ladi", "ishlatib ko'rsangiz bo'lasiz", "ishlatib ko'rasiz bo'ladi"],
    "G": ["to'qson foizi to'qson to'qqiz foizi tarzi", "to'qson foiz to'qson to'qqiz foiz", "to'qson foizi to'qson to'qqiz foizigacha",
          "to'qson foizi to'qson to'qqiz foizi", "to'qson to'qson to'qqiz foizdagi", "to'qson foizi to'qson to'qqiz foizdagi",
          "to'qson foizi to'qson foizi", "to'qson to'qqiz foizi", "to'qson foizi to'qson to'qqiz foizlik"],
    "H": ["boya aytib o'tganimdek", "boya aytib o'tganimiz", "boya aytib o'tganim", "biz aytib o'tganimizdek", "aytib o'tganimdek"],
    "I": ["ochsangiz bo'ladi", "ochishingiz bo'ladi", "ochasiz bo'ladi", "ochib olsangiz bo'ladi"],
}
for part, opts in VAR.items():
    res = sorted((loss(TEXT.format(**dict(BASE, **{part: o}))), o) for o in opts)
    print(f"== {part}", flush=True)
    for l, o in res:
        print(f"   {l:8.2f}  {o!r}", flush=True)
