"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Source: sourses/claude-course/1.3.mp4 (the outro of lesson 1, Computer Use, 8.71 s).
Whisper large-v3 twice (whisper.json: no prompt; whisper_p.json: Uzbek Latin prompt) + ru/tr/kk as phonetic hints, corrected
by reading them together; 2.1 ("har bitta ilovani toʻgʻridan-toʻgʻri man shu Claude'ga ulashni koʻrsatib beraman") confirms the
second sentence's wording.
Doubtful: "mana shu" (1.5-1.96; whisper "masul", tr "mesul", kk "мәсул"), "ulashni" (2.9-3.3, "-golashi" / "gölge" / "көрләші")."""
import json, re
S = [
 "Xoʻp, bugungi darsimizda biz qanaqa qilib mana shu kompyuterimizni Claude'ga ulashni oʻrganib chiqdik.",
 "Keyingi darsimizda esa biz aynan ilovalarni toʻgʻridan-toʻgʻri Claude'ga ulashni koʻrsatib beraman.",
]
PHON = {"Claude'ga": "klodga", "toʻgʻridan-toʻgʻri": "toʻgʻridantoʻgʻri"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!:]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
