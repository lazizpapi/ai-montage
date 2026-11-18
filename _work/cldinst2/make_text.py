"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
The clip is cut out of a longer take: it starts on the tail of a word ("…ganda") and ends inside one ("soʻra…").
Choices scored with mms_score.py (MMS_FA CTC loss): "ganda" first, "uchun" (not "oʻrniga"), "iya agar oʻsha", "soʻrot" for the cut word."""
import json, re
S = [
 "…ganda shaxsiy profilimizdagi kimdir yozganda, biz unga javob berishimiz uchun, yaʼni oʻzimiz emas, sunʼiy intellekt javob beradi.",
 "Iya, agar oʻsha sunʼiy intellekt qanaqa sunʼiy intellekt boʻlishini soʻra…",
]
PHON = {"…ganda": "ganda", "soʻra…": "soʻrot"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
