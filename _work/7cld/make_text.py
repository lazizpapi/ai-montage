"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Whisper large-v3 (whisper.json: no prompt; whisper_p.json: Uzbek Latin prompt; whisper_bits.txt: the doubtful spans again in
uz / ru / tr), corrected by ear-reading. Doubtful: "uygʻonmasimdan" (12 s: "uyqanmasanvan" / "uygon basiman"), and the last
words "bugun qanaqa …larim bor" (17.3 s: heard as "kani qatilanlarim" / "kanak atilanlarim" / "pana qatulanlanim" /
"kanal katılanlarım"); neither goes on screen verbatim."""
import json, re
S = [
 "Bu sizga nima foydasi tegishi mumkin? Bu shunaqa avtomatizatsiya.",
 "Misol uchun, har kuni ertalab soat yettida mana mening kalendarimni tekshir degan mana shunaqa zadacha berib qoʻysam, yaʼni vazifa bersam,",
 "bu har kuni, nima, men uygʻonmasimdan Claude oʻzi avtomatik tarzda uygʻonib, kalendarimni tekshiradi.",
 "Yaʼni nima ish qilishim kerak, bugun qanaqa qatilanlarim bor.",
]
PHON = {"Claude": "klod", "avtomatizatsiya": "aftamatizatsiya", "zadacha": "zadachi", "mening": "mani", "kalendarimni": "kalendarimi",
        "kerak": "gire", "qatilanlarim": "qatilanlarim"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!:]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
