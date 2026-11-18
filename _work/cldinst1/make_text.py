"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py."""
import json, re
S = [
 "Bu video oʻzi kim uchun?",
 "Agar siz frilanser boʻlib, Instagramda AI botlar qurib berib sotmoqchi boʻlsangiz,",
 "yoki oʻzingizni blogingizni, kompaniyangizni Instagram akkauntini sunʼiy intellektga ulab qoʻymoqchi boʻlsangiz,",
 "mana bu video aynan siz uchun.",
 "Chunki bu videoda men sizga qanaqa qilib Claude, GPT yoki Gemini, boshqa sunʼiy intellektlarni Instagramga qadam-baqadam ulashni koʻrsatib beraman.",
 "Ha, aytgancha, bu videodan keyin sizga hech qanaqa ChatPlace, ManyChat yoki boshqa shunaqa platformalar kerak boʻlmaydi.",
 "Chunki ular qiladigan ishni endi bizning AI agent botimiz Instagramda bemalol qila oladi.",
 "Va bu sizga toʻliq tekinga tushadi.",
 "Videoni boshlashdan oldin videoga layk va menga obuna boʻlishni unutmang va biz boshladik.",
 "Men bundan oldingi videoda qanaqa qilib Claude sunʼiy intellektini Telegramdagi oʻzingizni shaxsiy profilingizga ulashni koʻrsatib bergandim",
 "va koʻpchilik oʻsha 20 minutlik darsni koʻrib, oʻzlarining Telegram akkauntiga Claude sunʼiy intellektini ulab, bemalol ishlatishyapti.",
 "Lekin bu video sal qiyinroq boʻladi, chunki Instagram akkauntni sunʼiy intellektga ulash uchun biz Meta platformasidan ruxsat olishimiz kerak.",
 "U ruxsat olish salgina qiyinroq jarayon boʻladi.",
 "Lekin u ruxsatni biz bittama-bitta knopkalarni bosib chiqib oʻtirmaymiz,",
 "va ularni hammasini bizning ChatGPT yoki Claude sunʼiy intellektimiz remote control degan funksiyasi orqali qiladi.",
 "Remote control funksiyasi oʻzi nima desangiz,",
 "remote control funksiyasi orqali sizning sunʼiy intellektingiz bemalol kompyuteringizni, brauzeringizni, lyuboy bitta ilovalaringizni boshqara oladi.",
 "Shuning uchun biz remote control funksiyasini yoqamiz va sunʼiy intellektga oʻzi toʻliq Meta akkaunt yaratishni, Instagramni ulashni oʻziga qoʻyib beramiz.",
]
PHON = {"20": "yigirma", "Claude": "klod", "GPT": "jipiti", "ChatGPT": "chatjipiti", "AI": "eyay", "ChatPlace": "chatpleys", "ManyChat": "menichat",
        "remote": "rimout", "Remote": "rimout", "control": "kontrol", "Gemini": "jemini"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
