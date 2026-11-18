"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Sentence 3 is NOT certain (whisper: "vabizigi oshi ikela sinayim, yuzirdayim, ikeliye bolaydi"; MMS ranks the readings below about
equally). It is here only to give the aligner syllables; none of its words go on screen until the user confirms them."""
import json, re
S = [
 "Biz birinchi marta oʻsha botni tekshirib koʻrish uchun testoviy akkauntdan asosiy akkauntga yozib koʻramiz.",
 "Misol uchun Salom deymiz va javob qaytaradimi yoʻqmi shuni bilish uchun.",
 "Va bizdagi oʻsha ikkalasiniyam yuzerdayam ikkalaya boʻladi.",
]
PHON = {"akkauntdan": "akauntdan", "akkauntga": "akauntga"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
