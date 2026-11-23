"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Source: sourses/claude-course/1.1.mp4 (Computer Use lesson intro, 85.25 s).
Whisper large-v3 twice (whisper.json: no prompt; whisper_p.json: Uzbek Latin prompt), corrected by ear-reading.
Doubtful: "bosa oladi" (5.1-6.8), "koʻp holatlarda" (15.1), "oʻzingizning ishingizni" (21.1),
"biror ilovadan" (53.2), "oʻshatda" (55-56), "xatolik boʻlganda" (56.5), "yechsa boʻladi" (69.5),
"yoqib olishingiz kerak" (73-75), "joylashuvi ikki xil" (83.0); the clip ends mid-sentence on "Hozir man sizga" (84.6)."""
import json, re
S = [
 "Bilasizmi, Claude sizning kompyuteringizni toʻliq boshqarib, uning ichidagi hamma fayllarni yoki ilovalarni ichiga kirib, tugmalarni bemalol bosa oladi.",
 "Va bu darsimizda biz Computer Use, yaʼni Claude kompyuteringizni toʻliq boshqaradigan funksiya bilan tanishib oʻtamiz.",
 "Xoʻp, bu funksiyaning oʻzi sizga qachon va qanaqa foydasi boʻladi?",
 "Misol uchun, deylik, siz kompyuterdan koʻp holatlarda foydalanadigan odamsiz, kundalik sharoitda kompyuterga kirib, oʻzingizning ishingizni qaysidir bitta dasturda bajarasiz.",
 "Va shu sababli sizda oʻsha dasturda qanaqadir bitta muammo chiqishi mumkin.",
 "Deylik Premiere'da, Premiere Pro montajyorsiz, va Premiere Pro ilovasida sizda qanaqadir bitta muammo chiqdi.",
 "Oʻshanaqa muammolarni biz koʻp holatlarda nima qilamiz?",
 "Screenshot qilamiz-da, screenshot qilgandan keyin yoki YouTube'dan soʻraymiz-da, yoki oʻsha AI chatimizga beramiz-da,",
 "mana shuni qanaqa toʻgʻrilash mumkin deb, oʻzimiz bittalab toʻgʻrilashga harakat qilamiz-da.",
 "Yoki misol uchun siz targetolog boʻlasiz, yoki boshqa qanaqadir soha kasb egasi boʻlasiz, biror ilovadan foydalanasiz,",
 "misol uchun targetologlar Meta'dan foydalanib, oʻshatda ishlaydi.",
 "Va oʻshatda qanaqadir xatolik boʻlganda, koʻp holatlarda ular screenshot qilib, sunʼiy intellektdan soʻraydi, yoki YouTube'dan soʻraydi.",
 "Va bu muammoni biz bitta Claude sunʼiy intellektini kompyuterimizni toʻliq boshqarishga qoʻyib berganimiz orqali yechsa boʻladi.",
 "Xoʻp, oʻsha funksiyadan foydalanish uchun sizga birinchi navbatda u funksiyani oʻzingizning Claude'ingizdan yoqib olishingiz kerak, chunki u odatiy holatda oʻchiq turadi.",
 "Hozir man sizga birinchi ingliz tilidagi Claude'ni qanaqa yoqilishini koʻrsatsam, keyin rus tilidagini koʻrsatsam, chunki ikkalasining joylashuvi ikki xil.",
 "Hozir man sizga",
]
PHON = {"Claude": "klod", "Claude'ni": "klodni", "Claude'ingizdan": "klodingizdan", "Computer": "kompyuter", "Use": "yuz",
        "Premiere'da": "premyerda", "Premiere": "premyer", "Pro": "pro", "Screenshot": "skrinshot", "screenshot": "skrinshot",
        "YouTube'dan": "yutubdan", "AI": "eyay", "Meta'dan": "metadan", "qilamiz-da": "qilamizda", "soʻraymiz-da": "soʻraymizda",
        "beramiz-da": "beramizda"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!:]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
