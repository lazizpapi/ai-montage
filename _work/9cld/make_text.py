"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Whisper large-v3 twice (whisper.json: no prompt; whisper_p.json: Uzbek Latin prompt; both Latin-ish and garbled), corrected by ear-reading.
Doubtful: "Keyingisi" (0.0), "ochadigan funksiya" (7.2), "qisqa qilib aytganda ... mutlaqo" (12.7-14.6),
"bunda" (17.1), "tushuntirib beraman" (21.0), "maslahatim" (25.1), "Toʻgʻrisini aytganda" (30.6),
"ikkita promptda" (34.4-35.8, ON SCREEN: two messages, then the limit), "Tekinda ... uncha qoʻyib bermaydi" (38.7),
"oʻtsangiz" (41.8), "anchagina" (42.6)."""
import json, re
S = [
 "Keyingisi, bizda Max plan bor va Ultra plan bor.",
 "Max plani bu 100 dollarlik, Ultrasi esa bu 200 dollarlik.",
 "Max planida sizga yana bitta zoʻr narsani ochadigan funksiya bu Fable modeli.",
 "Bu model haqida ham keyingi darsimizda koʻrib chiqamiz.",
 "Fable modeli qisqa qilib aytganda eng zoʻr modellardan mutlaqo.",
 "Ultra planining esa eng zoʻr tomoni, bunda 5 soatlik limit yoʻq.",
 "Limitlar haqida ham keyingi darsimizda tushuntirib beraman.",
 "Xoʻp, bizda koʻrib turganingizdek toʻrt xil plan bor.",
 "Sizga maslahatim, birinchi boʻlib Free planni ishlatib koʻring.",
 "Agar yoqsa, albatta Pro planiga oʻting.",
 "Toʻgʻrisini aytganda, koʻpchilik Free, yaʼni tekin planni ishlatmoqchi boʻladi,",
 "va ikkita promptda limitga urib qoʻyadi.",
 "Chunki Claude shunaqa ishlaydi oʻzi.",
 "Tekinda sizga foydalanishga uncha qoʻyib bermaydi.",
 "Lekin siz Pro planiga oʻtsangiz, siz Claude'dan anchagina foydalana olasiz.",
]
PHON = {"Max": "maks", "Fable": "feybl", "Free": "fri", "Claude": "klod", "Claude'dan": "kloddan",
        "100": "yuz", "200": "ikkiyuz", "5": "besh", "promptda": "promtda", "Keyingisi": "keyingisi"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!:]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
