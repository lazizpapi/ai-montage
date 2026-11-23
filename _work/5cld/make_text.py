"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Whisper large-v3 (whisper.json: no prompt; whisper_p.json: Uzbek Latin prompt; both Cyrillic-ish and nearly identical), corrected
by ear-reading. Doubtful (none goes on screen): "ochmaysiz-da" (1.4 s, whisper "olchmixizdi"), "boʻladigan" (3.8, whisper
"boli digin", a hesitation in the middle; may be "oʻqiydigan"), "ishlayapsizmi" (7.1), "ushlab qoladigani" (12.3),
"Claude'imiz" (11.7, whisper "klodimizde"). The last sentence is cut off: it goes on in 6cld."""
import json, re
S = [
 "Va shu bilan, siz har doim yangi chat ochmaysiz-da, prosto oʻsha proyektning ichiga kirasiz,",
 "va boʻladigan sohangizmi, ishlaydigan qanaqadir proyekt ustida ishlayapsizmi, oʻshani toʻgʻridan-toʻgʻri oʻsha proyektning ichida ishlaysiz.",
 "Hamma kontekstini bizning Claude'imiz ushlab qoladigani sababli, proyekt haqida umumiy maʼlumotga ega boʻladi.",
 "Shuning uchun, bu proyekt",
]
PHON = {"Claude'imiz": "klodimiz", "ochmaysiz-da": "ochmaysizda", "toʻgʻridan-toʻgʻri": "toʻgʻridantoʻgʻri", "kontekstini": "kontekstini"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!:]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
