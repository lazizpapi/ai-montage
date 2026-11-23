"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Source: sourses/claude-course/1.2.mp4 (Computer Use lesson, the privacy warning, 26.66 s).
Whisper large-v3 twice (whisper.json: no prompt; whisper_p.json: Uzbek Latin prompt) + ru/tr/kk as a phonetic second opinion
(whisper_lang.py), corrected by ear-reading.
Doubtful: "Qaraylik ... eʼtibor qilaylik" (0.0-1.8; kk "Қарайлы", tr "Kareli"), "bunga umuman berib koʻrmang" (13.1-14.3),
"oʻzi tarqatvorishi mumkin" (15.0-17.9), "hech kim bilib boʻlmaydi" (18.0-18.9), "bermanglar / joylamanglar" (22.2, 23.6)."""
import json, re
S = [
 "Qaraylik, yana bitta narsaga eʼtibor qilaylik, Claude'ning oʻzi ham bu narsalar haqida aytib oʻtgan:",
 "siz hech qanaqa meditsinaga bogʻliq, yoki oʻzingizni parolingiz koʻrinadigan, yoki oʻzingizni bank schyotlaringiz koʻrinadigan fayllarni, papkalarni, rasmlarni bunga umuman berib koʻrmang,",
 "chunki buni oʻzi tarqatvorishi mumkin, buni hech kim bilib boʻlmaydi.",
 "Hattoki Anthropic'ning oʻzi ham aytib oʻtgan, unaqa narsalarni bizga umuman bermanglar, unaqa narsalarni joylamanglar.",
 "Shuning uchun ehtiyot boʻlib bu funksiyadan foydalaning.",
]
PHON = {"Claude'ning": "klodning", "Anthropic'ning": "antropikning", "meditsinaga": "meditsinaga", "schyotlaringiz": "shyotlaringiz"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!:]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
