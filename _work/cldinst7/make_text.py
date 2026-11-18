"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Doubtful words were scored against the audio with MMS_FA's CTC loss (mms_score.py, mms_score2-4.py); see files/cldinst7_montage_notes.md."""
import json, re
S = [
 "Birinchi boʻlib, u oʻsha mana brauzerdagi mana shu page'ni koʻradi-yu, oʻziga rasmga tushirib oladi, qaysi tugmani bosish kerakligini qaytib sunʼiy intellektga beradi.",
 "Sunʼiy intellekt aytadi: mana shu tugmani bos, misol uchun Testing degan tugmani bos deydi, keyin mishkani olib kelib, oʻsha kursorini olib kelib, Testing'ni bosadi, yana qaytib skrinshot oladi.",
 "Va shu holatda sizning limitingiz bir tez ketib qoladi, juda ham tez ketadi.",
 "Shuning uchun aytib qoʻyaman, agar siz mana shunaqa bot yaratmoqchi boʻlganingizda, birinchi martasida bitta limitingiz toʻliq ketib qoladi,",
 "lekin bu oʻshanga arziydi, stoit, arziydi, sababi bir marta botni yasab olasiz va qaytib umuman pul toʻlashingiz kerak emas.",
 "Misol uchun ChatPlace'ga har oy 200 mingmi toʻlaydi, endi umuman boshqa pul toʻlashingiz shartmas.",
]
PHON = {"page'ni": "peyjni", "Testing'ni": "testingni", "ChatPlace'ga": "chatpleysga", "200": "ikkiyuz", "keyin": "kin"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!:]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
