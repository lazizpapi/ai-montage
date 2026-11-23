"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Whisper large-v3 on GPU: whisper.json (no prompt), whisper_p.json (neutral Uzbek Latin prompt), and whisper_lang.py
(the same audio heard as Russian / Turkish / Kazakh: a phonetic second opinion; all three hear "inkognito rejimi" at 11.0 s).
Doubtful (none goes on screen): "Axir" (0.0, maybe "Agar"), "Google'da ham" (0.3, maybe "Google'dagidek"),
"yoqish orqali" (2.8), "nimadirni poisk qilib koʻrsangiz" (3.7), "xuddi shunaqa" (12.0), "bu yerda" (13.4, maybe "bir yoʻla")."""
import json, re
S = [
 "Axir, Google'da ham bu narsa bor, Google'da bu funksiyani yoqish orqali, siz nimadirni poisk qilib koʻrsangiz, yaʼni izlab koʻrsangiz, oʻsha yozgan narsalaringiz, kirgan websaytlaringiz hech qanaqa oʻzining xotirasida saqlanib qolmaydi.",
 "Va inkognito rejimi ham xuddi shunaqa.",
 "Misal uchun, siz bu yerda har qanaqa narsani soʻrashingiz mumkin, misal uchun, deylik...",
]
PHON = {"Google'da": "gugulda", "websaytlaringiz": "vebsaytlaringiz", "poisk": "poisk", "inkognito": "inkognito"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!:]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
