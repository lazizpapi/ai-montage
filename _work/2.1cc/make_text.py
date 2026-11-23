"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Source: sourses/claude-course/2.1.mp4 (lesson 2 intro: connecting apps to Claude, 27.83 s, one take).
Whisper large-v3 twice (whisper.json: no prompt; whisper_p.json: Uzbek Latin prompt), corrected by ear-reading.
Doubtful: "shto" (1.5, Russian "that"), "oʻzi knopkalarini" (6.4, whisper "ozu knoptalarini"),
"Google'ning har qanaqasini" (18.5-19.8, whisper "Google-ni xarkaniqi"), "Excel'ini" (19.8),
"uni analiz qilishlarni" (25.6-26.5)."""
import json, re
S = [
 "Biz oʻtgan darsimizda oʻrganib oldik, shto bizning Claude'imiz kompyuterimizni toʻliq boshqarib, fayllarni ochishi, hattoki app'larni, oʻzi knopkalarini bosishi ham mumkinligini.",
 "Lekin bugungi darsimizda man sizga har bitta ilovani toʻgʻridan-toʻgʻri man shu Claude'ga ulashni koʻrsatib beraman.",
 "Va misol uchun ilovalardan Notion'ni ulashimiz mumkin, Google Drive, Google'ning har qanaqasini, Excel'ini ulashimiz mumkin, Instagram, YouTube,",
 "ularni sizning Claude'ingizga ulab, oʻshatdan analitikalarni topib, uni analiz qilishlarni ham sizga koʻrsatib beraman.",
]
PHON = {"Claude'imiz": "klodimiz", "Claude'ga": "klodga", "Claude'ingizga": "klodingizga", "app'larni": "eplarni",
        "Notion'ni": "noushnni", "Google": "gugl", "Drive": "drayv", "Google'ning": "guglning", "Excel'ini": "ekselini",
        "YouTube": "yutub", "shto": "shto", "toʻgʻridan-toʻgʻri": "toʻgʻridantoʻgʻri"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!:]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
