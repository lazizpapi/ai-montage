"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Whisper large-v3 (whisper.json: no prompt; whisper_p.json: the neutral Uzbek Latin prompt; whisper_try.log: each span alone),
corrected by ear-reading; mms_score.py ranked the doubtful readings (not decisive: CTC prefers shorter text).
Doubtful: "lekin oylik turadi, siz" (3.1 s), "shu mumkin" (7.2, not on screen), "haftalik, yuzichini, bir martalik, uch martalik"
(9.4-11.1: once / three times a week?), "boya aytib oʻtganimdek" (14.4), "90 foizi, 99 foizi tarzi" (17.3-19.2: he says 90 then 99).
He says "Pro planni" twice at 23.5-24.8 (whisper_try2.py, the ru and auto decodes)."""
import json, re
S = [
 "Bu 20 dollar turadi, hozir mana bu yerda 17 dollar koʻrsatib turibdi, lekin oylik turadi, siz 20 dollar sizdan yechib oladi.",
 "Va bundan siz nima olasiz, shu mumkin.",
 "Bu yerda siz Fable modelini haftalik, yuzichini, bir martalik, uch martalik ishlatib koʻrsangiz boʻladi,",
 "va uning ichida har qanaqa, boya aytib oʻtganimdek, Claude Code, Connector, va Claude'ning 90 foizi, 99 foizi tarzi funksiyalarini, mana shu Pro planni olish orqali ochsangiz boʻladi.",
 "Pro planni, Pro planni ochganingizdan soʻng, sizga Claude limit beradi.",
]
PHON = {"Claude": "klod", "Claude'ning": "klodning", "Fable": "feybl", "Code": "kod", "Connector": "konnektor",
        "20": "yigirma", "17": "oʻnyetti", "90": "toʻqson", "99": "toʻqsontoʻqqiz", "Pro": "pro"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!:]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
