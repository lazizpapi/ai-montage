"""python mms_score.py AUDIO16K.wav -- score candidate transcripts against the audio with MMS_FA's CTC (lower loss = closer).
One part is varied at a time; the rest stays at the base text. (cldinst2's tool, with cldinst6's candidates.)"""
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


BASE = {
    "A": "bu sizga qanaqa foyda beradi",
    "B": "misol uchun hozir bizning botimiz faqat kompyuterimiz ichida yashab o'tiribdi",
    "C": "va qachonki mening kompyuterim yoniq bo'lsa o'sha bot ishlaydi",
    "D": "va qachonki kompyuterimni o'chirsam u bot ham o'chib qoladi",
    "E": "agar biz mana shu reylveyga o'xshagan hosting platformalarida xost qilsak",
    "F": "u bot bizning kompyuterimizni o'chirsak ham bemalol ishlayveradi",
    "G": "shuning uchun mana shu reylvey dot kom degan vebsaytga o'tasiz",
    "H": "o'zingizni gugl akkauntingiz bilan ro'yxatdan o'tvolasiz",
}
TEXT = " ".join("{%s}" % k for k in BASE)
VAR = {
    "A": ["bu sizga qanaqa foyda beradi", "bu sizga qanday foyda beradi", "bu sizga nima foyda beradi", "bu sizga xavfsizlik beradi",
          "bu sizga qanaqa qulaylik beradi", "bu sizga qay foyda beradi", "bu sizga ana qanaqa foyda beradi", "bu sizga xana qafayda beradi"],
    "B": ["misol uchun hozir bizning botimiz faqat kompyuterimiz ichida yashab o'tiribdi",
          "misol uchun hozir bizning botimiz faqat kompyuterimiz ichida yashayapti",
          "misol uchun hozir bizning botimiz faqat kompyuterimizni ichida yashab o'tibdi",
          "misol uchun hozir bizning botimiz faqat kompyuterimiz ichida yashab turibdi",
          "misol uchun hozir bizni botimiz faqat kompyuterimizni ichida yashab otdi",
          "misol uchun hozir bizning botimiz faqat kompyuterimizning ichida yashavotti"],
    "C": ["va qachonki mening kompyuterim yoniq bo'lsa o'sha bot ishlaydi", "va qachonki meni kompyuterim yoniq bo'lsa o'sha bot ishlaydi",
          "va qachonki mening kompyuterim yonib tursa o'sha bot ishlaydi", "va qachonki mening kompyuterim yoqilgan bo'lsa o'sha bot ishlaydi",
          "va qachonki mening kompyuterim yoniq bo'lsa u bot ishlaydi", "va qachonki mening kompyuterim yon bo'lsa o'shanda bot ishlaydi"],
    "D": ["va qachonki kompyuterimni o'chirsam u bot ham o'chib qoladi", "ammo qachonki kompyuterimni o'chirsam u bot ham o'chib qoladi",
          "mana qachonki kompyuterimni o'chirsam u bot ham o'chib qoladi", "qachonki kompyuterimni o'chirsam u bot ham o'chib qoladi",
          "lekin qachonki kompyuterimni o'chirsam u bot ham o'chib qoladi", "va qachonki kompyuterimni o'chirsam u botam o'chib qoladi"],
    "E": ["agar biz mana shu reylveyga o'xshagan hosting platformalarida xost qilsak", "agar biz mana shu reylveyga o'xshagan xosting platformalarida xost qilsak",
          "agar biz mana shu reylveyga o'xshagan hosting platformalariga xost qilsak", "agar biz mana shu reylveyga o'xshagan hosting platformalarida joylashtirsak",
          "agar biz mana shu reylvey degan hosting platformalarida xost qilsak", "agar biz mana shunaqa reylveyga o'xshagan hosting platformalarida xost qilsak"],
    "F": ["u bot bizning kompyuterimizni o'chirsak ham bemalol ishlayveradi", "u bot bizning kompyuterimizdan o'chirsak ham bemalol ishlayveradi",
          "u bot bizning kompyuterimiz o'chsa ham bemalol ishlayveradi", "u bot biz kompyuterimizni o'chirsak ham bemalol ishlayveradi",
          "u bot bizning kompyuterimizni o'chirsak ham bemalol ishlab turadi", "u bot bizning kompyuterimizni o'chirsak ham bemalol ishlaydi"],
    "G": ["shuning uchun mana shu reylvey dot kom degan vebsaytga o'tasiz", "shu uchun mana shu reylvey dot kom degan vebsaytga o'tasiz",
          "shuning uchun mana shu reylvey dot kom degan saytga o'tasiz", "shuning uchun mana shu reylvey dot kom degan vebsaytga kirasiz",
          "shuning uchun mana shu reylvey kom degan vebsaytga o'tasiz", "shuning uchun mana shu reylvey dot kom degan vebsaytga o'tvolasiz"],
    "H": ["o'zingizni gugl akkauntingiz bilan ro'yxatdan o'tvolasiz", "o'zingizni gugl akkauntingiz orqali ro'yxatdan o'tvolasiz",
          "o'zingizning gugl akkauntingiz bilan ro'yxatdan o'tib olasiz", "o'zingizni gugl akkauntingizdan ro'yxatdan o'tvolasiz",
          "o'zingizni gugl akkauntingiz bilan ro'yxatdan o'tasiz", "o'zingizni gugl akkauntingizni ulab ro'yxatdan o'tvolasiz"],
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
