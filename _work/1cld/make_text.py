"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Whisper large-v3 (whisper.json: no prompt, Cyrillic-ish; whisper_p.json: Uzbek Latin prompt, lost 0-30 s), corrected by ear-reading.
Doubtful (none goes on screen): "sferangizda" (3.1 s), "Xohlaysiz" (5.9, 7.3), "arxitektor boʻlasizmi" (10.4),
"agar savol qoʻysangiz" (20.8), "lyuboy" (44.0), "shuni gaplashaylik" (52.6), "birinchi boʻlib chiqardi" (60.9)."""
import json, re
S = [
 "Hammaga assalomu alaykum, bu kursda siz Claude sunʼiy intellektini oʻzingizning sferangizda toʻgʻri ishlatishni oʻrganib olasiz.",
 "Xohlaysiz siz vrach boʻling, xohlaysiz oʻqituvchi, targetolog, SMMchik, umuman farqi yoʻq, arxitektor boʻlasizmi, har qanaqa sohada, mana shu kurs davomida oʻqib chiqib, siz Claude'ni oʻzingizning sohangizda toʻgʻri ishlatishni oʻrganib olasiz.",
 "Nima uchun aynan bu kurs faqat Claude sunʼiy intellekti haqida, deb siz agar savol qoʻysangiz,",
 "sababi, hozirgi kunda Claude chiqaradigan sunʼiy intellekt modellari bugungi kundagi eng zoʻr va top modellardan biri.",
 "Va uning agentlik qismi, yaʼni sizga assistent boʻlish yoki agent boʻlib sizga yordam berish qismi, juda ham zoʻr ishlaydi, chem boshqa sunʼiy intellektlar, misol uchun ChatGPT yoki Gemini'ga qaraganda.",
 "Va Claude sunʼiy intellekti bu prosto oddiy chat qiladigan sunʼiy intellekt emas, biz uni qanaqa qilib lyuboy sohangizga toʻgʻri keladigan darajaga keltirishni mana shu kurs davomida oʻrganib chiqamiz.",
 "Xoʻp, keling, oʻzi Claude sunʼiy intellekti nima va uni siz qanaqa qilib ishlatishingiz mumkin, shuni gaplashaylik.",
 "Claude sunʼiy intellekti bu Anthropic tomonidan chiqarilgan sunʼiy intellekt modeli, bu ChatGPT, Gemini'dan keyin chiqqan sunʼiy intellekt boʻlib, uni Anthropic birinchi boʻlib chiqardi, va Claude sunʼiy intellektini siz uch xil yoʻl yordamida ishlatsangiz boʻladi.",
]
PHON = {"Claude": "klod", "Claude'ni": "klodni", "ChatGPT": "chatjipiti", "Gemini'ga": "geminiga", "Gemini'dan": "geminidan",
        "Anthropic": "antropik", "SMMchik": "esememchik", "Hammaga": "hammaga", "assistent": "asistent", "keyin": "kin"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!:]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
