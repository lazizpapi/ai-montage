"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Choices scored with mms_score.py (MMS_FA CTC loss): "qanaqa foyda" (whisper: "xana qafayda"), "Railwayga oʻxshagan" (whisper:
"Railwaygi oxishigan"), "xost qilsak" ("xoz kisi"), "bemalol ishlayveradi" ("bi monol ishli uradi"), "railway.com degan websaytga oʻtasiz",
"Google akkauntingiz bilan roʻyxatdan oʻtvolasiz" ("Google accountusmilari oxatda otvalasiz"). "Ammo" before "qachonki" (7.5) is a guess
and stays off screen. PHON spells words the way he says them, for the aligner; "shown" keeps the written form for the screen."""
import json
import re

S = [
    "Bu sizga qanaqa foyda beradi?",
    "Misol uchun, hozir bizning botimiz faqat kompyuterimiz ichida yashab oʻtiribdi, va qachonki mening kompyuterim yoniq boʻlsa, oʻsha bot ishlaydi.",
    "Ammo qachonki kompyuterimni oʻchirsam, u bot ham oʻchib qoladi.",
    "Agar biz mana shu Railwayga oʻxshagan hosting platformalarida host qilsak, u bot biz kompyuterimizni oʻchirsak ham, bemalol ishlayveradi.",
    "Shuning uchun, mana shu railway.com degan websaytga oʻtasiz, oʻzingizni Google akkauntingiz bilan roʻyxatdan oʻtvolasiz,",
]
PHON = {"bizning": "bizni", "kompyuterimiz": "kompyuterimizni", "oʻtiribdi": "otdi", "mening": "meni", "Railwayga": "reylveyga",
        "host": "xost", "railway.com": "reylveydotkom", "websaytga": "vebsaytga", "Google": "gugl"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,?!]|\.$", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
