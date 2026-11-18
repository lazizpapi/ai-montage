"""python mms_score.py AUDIO16K.wav -- score candidate transcripts against the audio with MMS_FA's CTC (lower loss = closer).
One slot is varied at a time; the others stay at their first option."""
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


TEXT = ("birinchi bo'lib u o'sha mana {A} mana shu peyjni ko'radi-yu o'ziga {B} qaysi tugmani bosish kerakligini qaytib sun'iy intellektga beradi "
        "sun'iy intellekt {C} misol uchun testing degan tugmani {D} {E} mishkani olib kelib o'sha kursorini olib kelib testingni bosadi yana qaytib {F} "
        "va shu holatda sizning limitingiz {G} juda ham {H} "
        "shuning uchun {I} agar siz mana shunaqa bot yaratmoqchi {J} birinchi {K} {L} limitingiz to'liq ketib qoladi lekin {M} "
        "sababi bir marta botni yasab olasiz va qaytib umuman pul to'lashingiz {N} "
        "misol uchun chatpleysga har oy ikki yuz {O} endi umuman {P} pul to'lashingiz {Q}")
SLOTS = {
    "A": ["brauzerdagi", "brauzerda", "brauzerdan", "brauzer"],
    "B": ["rasmga oladi", "rasmga tushirib oladi", "skrinshot qilib oladi", "rasmga tushiradi", "rasm qilib oladi", "skrinshot oladi"],
    "C": ["deydi mana shu tugmani bos deydi", "aytadi mana shu tugmani bosadi", "deydiki mana shu tugmani bosish kerak", "deydi mana shu tugmani bosadi",
          "aytadi mana shu tugmani bos"],
    "D": ["bos deydi", "bosadi", "bosish kerak", "bos"],
    "E": ["keyin", "ki", "", "keyin u"],
    "F": ["skrinshot qiladi", "skrinshot qilib oladi", "rasmga oladi", "skrinshot oladi", "skrinshot qilib beradi"],
    "G": ["birdan tez ketib qoladi", "bir tez ketib qoladi", "biroz tez ketib qoladi", "tez ketib qoladi", "birpasda tez ketib qoladi", "birdan tez ketadi",
          "birdan tez tugab qoladi"],
    "H": ["tez ketib qoladi", "tez ketadi", "tez tugab qoladi"],
    "I": ["aytib qo'yaman", "aytaman", "aytyapman", "aytib qo'yay"],
    "J": ["bo'lsangiz", "bo'lyapsizmi", "bo'lganingizda", "bo'lsangizda"],
    "K": ["martasida", "marta", "martada"],
    "L": ["besh soatlik", "bitta", "besh soatli", "bir soatlik"],
    "M": ["bu o'shanga arziydi stoit arziydi", "bu o'shanga arziydi", "bu o'shanga arzigulik stoit arziydi", "buz o'shanga arziydi stoit arziydi",
          "bu o'shanga arzisa stoit arziydi"],
    "N": ["kerakmas", "kerak emas", "kerak bo'lmaydi", "shartmas"],
    "O": ["mingni to'laysiz", "mingmi to'laysiz", "mingmi to'laydi", "ming to'laysiz", "mingmi to'lardingiz", "mingni to'laydi", "mingmi to'ladingiz"],
    "P": ["boshqa", "hech", "bunaqa", "", "hech qanaqa"],
    "Q": ["shartmas", "kerakmas", "kerak emas", "shart emas"],
}
BASE = {k: v[0] for k, v in SLOTS.items()}
for slot, opts in SLOTS.items():
    res = sorted((loss(TEXT.format(**dict(BASE, **{slot: o}))), o) for o in opts)
    print(f"== {slot}", flush=True)
    for l, o in res:
        print(f"   {l:9.2f}  {o!r}", flush=True)
