"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Whisper large-v3 (whisper.json: no prompt; whisper_p.json: Uzbek Latin prompt; both Cyrillic-ish phonetics), corrected by ear-reading.
Doubtful (none goes on screen as his words): "koʻrinmasligi mumkin" (1.6 s, whisper "korunmasti gixan munkun"),
"sizda ... intellektingizda" (3.3-4.4, "sizdi ... izdi"), "bu yoʻldagi" (5.4), "boʻlayotganingizga" (10.2, "bogayaligizgi"),
"Hozir men" (12.4, "Qozima"), "qancha pul toʻlashingiz kerak" (16.6, "qanchi pullit dola siz gerek"), "ungacha" (19.3, "ungeci")."""
import json, re
S = [
 "Lekin bularning sizga koʻpi koʻrinmasligi mumkin, aynan sizda, Claude sunʼiy intellektingizda.",
 "Sababi, bu yoʻldagi koʻp narsalar platniy, yaʼni pullik, va siz qaysi pullik rejada boʻlayotganingizga qarab, oʻsha narsalar ochiladi.",
 "Hozir men bittama-bitta rejalarni ham tushuntirib beraman,",
 "Claude sunʼiy intellektiga qancha pul toʻlashingiz kerak, qaysi biri sizga toʻgʻri kelishini.",
 "Lekin ungacha keling, bularni bittama-bitta koʻrib chiqamiz.",
]
PHON = {"Claude": "klod", "platniy": "platniy", "bittama-bitta": "bittamabitta", "sunʼiy": "suniy", "yaʼni": "yani"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!:]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
