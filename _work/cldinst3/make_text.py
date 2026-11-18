"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py. cldinst3 (sources/cld+inst/cld+inst3.mp4).
Words in [brackets] were unclear to whisper and are only my phonetic guess, so they never go on screen."""
import json, re
S = [
 "Yaʼni ChatPlace, agar bilsangiz, qanaqadir reels joylaganingizdan soʻng, oʻsha reelsga qanaqadir bitta kalit soʻz aytib qoldirasiz.",
 "Misol uchun, mana shu kommentga plus yozib qoldirsangiz, mana shu sizga mana shu linkni tashlab beraman deb, biz koʻpincha kontent qilamiz.",
 "Va oʻsha, misol uchun, plus soʻzini qoldiradimi yoki kalit degan soʻz yozib qoldirganmi, biz avtomatik tarzda oʻsha linkni joʻnatamiz.",
 "Unaqa holatda bizga sunʼiy intellekt kerak boʻlmaydi.",
 "Lekin agar shaxsiy chat qilish kerak boʻladigan boʻlsa, misol uchun men [kovrashla] [geyasa] berganman, bunda sizni oʻzingizni shaxsiy profilingizga odam yozadi.",
 "Misol uchun, [mahmutum] [oru] [atdi], uni qanaqa qilib tuzatsa boʻladi, nima maslahat berasiz deb soʻraydi.",
 "Yoki ularni uslugalarini soʻraydi.",
 "Oʻshanaqa holatda siz AI-ni ulab qoʻysangiz, AI shaxsiyning oʻzida bemalol uslugani aytadi, nima qilish kerakligini aytadi, manzilni tashlab beradi.",
 "Oʻshanaqa holatda bizga AI kerak boʻladi.",
]
PHON = {"ChatPlace": "chatpleys", "AI-ni": "eyayni", "AI": "eyay", "reels": "rils", "reelsga": "rilsga", "kontent": "kontent",
        "linkni": "linkni", "plus": "plyus"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!\[\]]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
