"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Unsure bits were ranked with mms_rank.py (see motion_scenario.md); only certain words go on screen."""
import json, re
S = [
 "Xoʻp, botga keladigan boʻlsak, bizning botimiz oʻzi toʻliq tayyor.",
 "Prosto siz Claude'ga yozasiz: mening botim tayyor, uni online qilishni qanaqa qilsa boʻladi, deysiz.",
 "Bizning promptimizni berganligimiz sababli, prompt sizga qadam-baqadam oʻzi tushuntirib beradi, qanaqa online qilishingiz mumkin, nimalarni bosishingiz kerak.",
 "Agar siz nimadir qiyinchilik boʻladigan boʻlsa, Claude'ning oʻziga aytasiz, brauzer funksiyasidan foydalanib, oʻzingiz oʻsha ishniyam bajara olasizmi,",
 "oʻzi sizning kompyuteringizni bemalol boshqarib, oʻtib, online ham qilib beradi.",
 "Hech qanaqa muammosi boʻlmaydi.",
]
PHON = {"Claude'ga": "klodga", "Claude'ning": "klodning", "online": "onlayn", "prompt": "prompt", "Prosto": "prosto",
        "brauzer": "brauzer", "Xoʻp": "xop"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!:]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
