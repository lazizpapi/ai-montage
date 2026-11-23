"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Whisper large-v3 on GPU: whisper.json (no prompt), whisper_p.json (neutral Uzbek Latin prompt), whisper_tail.py on 0-10.6 and 10.4-17.68
alone (the prompt swallowed the second half there). Corrected by reading the four takes against each other.
Doubtful: "oʻzi sizga" (0.5 s), "oʻqiysiz" (4.2), "oʻshani siz" (6.7), "koʻproq darsliklar tushadi" (9.1-10.4), "ochsangiz" (12.6).
None of those goes on screen. The clip stops mid-sentence: "... Claude sunʼiy intellekti, sunʼiy intellekti" (no verb; 5cld opens
with a new sentence, "Va shu bilan, har doim yangi chat ochmasdan ...")."""
import json, re
S = [
 "Xoʻp, Project'lar oʻzi sizga nima uchun kerak?",
 "Misol uchun, deylik, sizda qanaqadir bitta fan bor, oʻqiysiz,",
 "va sizda, deylik, biologiya fani bor, va oʻshani siz oʻqishingiz kerak, va oʻsha haqida sizga koʻproq darsliklar tushadi.",
 "Siz har doim yangi chat ochsangiz, siz berayotgan oldingi kitobni, faylni Claude sunʼiy intellekti, sunʼiy intellekti",
]
PHON = {"Project'lar": "proyektlar", "Claude": "klod", "biologiya": "biologiya", "Xoʻp": "xop", "chat": "chat", "faylni": "faylni"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!:]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
