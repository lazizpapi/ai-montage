# Whisper's rough text for clusag2, corrected by hand (Gemini is out of credits), in Gemini's json shape for align_mms.py.
import json
S = """Keyingi lifehack bu koʻproq yangi chat ochish.
Har yigirma oʻttizta xabardan keyin, biz Claudeʼga yangi chat ochishimiz zarur.
Chunki tasavvur qiling, sizning yuzinchi xabaringiz pochti ikki uch million tokenni sarflab yuboradi.
Bu degani, sizning besh soatlik limitingizning pochti yarmi degani, agar siz oddiy planda boʻlsangiz.
Shuning uchun, agar sizning chatingiz yigirma oʻttiz xabardan uzun boʻlib ketgan boʻlsa, siz new chat tugmasini bosib, yangi chat ochib, oʻsha yerda davom ettirishingiz kerak boʻladi.
Agar sizda oʻsha chatda qandaydir ish yakunlanmagan boʻlsa, yoki hali ishni davom ettirishingiz kerak boʻladigan boʻlsa, Claudeʼdan oʻsha boʻlgan chat haqida xulosa yozib berishini soʻraysiz, yozib bergan xulosani copy qilib, yangi chatga joylaysiz.
Shu orqali, sizning yangi chatingizdagi Claude nima haqida gap ketayotganini birdaniga bilib oladi.
Va shu bilan, siz oʻzingizning tokeningizni ancha tejab qolasiz.
Uchinchi lifehack, bitta promptga koʻproq vazifa bering.
Bilasizmi, toʻqson foiz odamga keladigan xayol, bu Claudeʼga, men agar boʻlib boʻlib oʻzimning vazifamni bersam, Claude shu orqali tezroq va yaxshiroq ishlaydi deb oʻylaydi.
Lekin yoʻq, unaqa emas.
Siz Claudeʼga buyruq berganingizda, iloji boricha, hamma vazifalarni, toʻliq kontekstni birdan bersangiz, Claude umumiy kontekstga qarab, siz nimani xohlayotganingizni birdan tushunib oladi, va kamroq token ishlatib, siz xohlagan natijani tezroq ishlab chiqarib beradi.
Shuning uchun, agar siz qandaydir prompt bersangiz, hamma vazifalarni bitta promptga sigʻdirishga harakat qiling.
Shu bilan Claude kontekst reloadini ikki uch barobarga kamaytiradi.
Yaʼni, sizning kontekstingizni ikki uch barobar kamroq qaytadan oʻqib chiqadi, va bu bilan, sizning Claudeʼingiz ancha limitingizni tejab qoladi.
Fayllarni Claude Projects degan qismga yuklash.
Xoʻp, siz student boʻlasizmi yoki qandaydir kompaniyada ishlaysizmi, siz albatta siz ham fayllar bilan ishlashingiz boʻladi, va siz har doim fayllarni tahrirlash uchun, yoki qandaydir maʼlumotni olish uchun, u fayllarni siz Claudeʼga yuklaysiz.
Va Claude oʻsha fayllarni toʻliq oʻqib chiqishga harakat qiladi.
Oʻqib chiqqanidan keyin, oʻsha fayllarning umumiy maʼnosini oʻziga kesh sifatida olib qoladi.
Va bu, siz har doim xabar yozganingizda, oʻsha keshni qaytadan oʻqiydi.
Koʻp holatlarda, odamlar oʻsha fayllarni uch toʻrt marta yuklaydi, yangi chat ochib, yana yuklaydi, misol uchun, qandaydir bitta kitob bormi, yoki fayl bormi, toʻliqligicha qaytadan oʻqishga beradi.
Va bu, juda ham sizning koʻp tokeningizni sarflab yuboradi.
Agar sizda ham qandaydir bitta fayl boʻlsa, koʻp fayllarni Projects qismi bilan ishlasangiz, juda ham zoʻr.
Chunki Projectsga siz yigirmatacha faylni bemalol yuklay olasiz, va u fayllarni Claude barini bir marta oʻqiydi, bir marta oʻqiganidan keyin, hamma fayllardagi maʼlumotlarni oʻziga kesh sifatida oʻrganib oladi.
Va siz qachonki prompt berasiz, yoki qandaydir buyruq berasiz, oʻsha fayllardagi maʼlumotlarni umumiy limitingizdan ketkizmasdan oʻqib, sizga javobini beradi.
Shuning uchun, agar fayl bilan ishlasangiz, uni Projectsga yuklaganingiz juda ham zoʻr."""
sents = [{"text": s, "words": [{"w": w} for w in s.split()]} for s in S.splitlines()]
json.dump({"model": "whisper large-v3, corrected by hand", "sentences": sents}, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
