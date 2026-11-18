# Whisper's rough text for clusag4, corrected by hand (Gemini is out of credits), in Gemini's json shape for align_mms.py.
import json
S = """Yettinchi lifehack, toʻgʻri modelni tanlash.
Men juda ham koʻpchilik odamni kuzataman, ular oddiy ishlarni ham Opus yoki Fable modellarni qoʻyib qilishadi.
Va bu ularning juda ham koʻp tokenini sarflashiga toʻgʻri kelib qoladi.
Chunki juda ham koʻp odam oʻzi qaysi modelni qanaqa effort, yaʼni kuchi bilan ishlatishni bilmaydi.
Keling, men sizga oddiy bitta jadval orqali, qaysi modelni qaysi kuchi orqali, qanday sharoitlarda ishlatishingizni tushuntirib beraman.
Xoʻp, oʻzi siz agar Claudeʼning bepul tekin versiyasida boʻlsangiz, sizda faqat ikkita model bor.
Birinchisi bu Haiku, ikkinchisi bu Sonnet.
Haiku modeli bu juda ham arzon va Claudeʼning eng tez modelidan biri.
A Sonnet modeli esa Haiku modelidan aqlliroq va undan sal sekinroq.
Lekin Haikudan koʻra ancha aqlliroq boʻlganligi tufayli siz Sonnetdan koʻproq foydalanishingiz kerak.
Lekin agar siz Claudeʼning yigirma dollarlik planini sotib olgan boʻlsangiz, sizga yana bitta yangi model qoʻshiladi.
Va bu modelning nomi Opus modeli.
Opus modeli toʻgʻrisini aytganda, hozirgi aynan bugungi kundagi Opus besh besh modeli dunyodagi eng zoʻr top modellardan biri.
U model Haiku Sonnetdan ancha aqlliroq, lekin ishlashi ham juda ham sekin.
Undan keyingisi, agar siz Max yoki Ultra planda boʻlsangiz, sizga yana bitta yangi model Fable modeli qoʻshiladi.
Bu Claudeʼning eng kuchli sunʼiy intellekt model oilasi boʻlib, unda har doim agar yangi model chiqsa, hamma qolgan modellardan juda ham zoʻr boʻlib chiqadi va narxi ham juda ham qimmat va uni ishlashi ham juda ham sekin.
Xoʻp, biz bilib oldik, bizda uch xil model bor.
Va endi ularning oʻzining effort ham bor.
Effort degani bu oʻsha model qancha bor kuchi bilan ishlashi.
Claudeʼda bizda besh xil effort bor.
Low bu eng pasti, yaʼni siz qachonki Lowni tanlab, misol uchun Sonnet modelini tanlaysiz, Sonnet modeli juda ham koʻp oʻzini harakat qilmasdan siz bergan vazifani bajaradi.
Agar siz Opus modelini tanlab, High yoki Maxga qoʻyib qoʻysangiz, Opus modeli koʻp vaqtini sarflab, oʻsha mavzuning ichiga koʻproq kirib, vazifani yaxshiroq bajarishga harakat qiladi, va juda ham koʻp oʻylaydi.
Shuning uchun, agar sizda berayotgan vazifangiz, qandaydir oddiy bitta dokumentni oʻqib chiqish, yoki oddiy bitta narsani, prosto rangini, yoki shaklini oʻzgartirish kerak boʻladigan boʻlsa, Sonnet modelini High effortga qoʻyib ishlatishni maslahat beraman, chunki bu sizning juda ham tokeningizni kam sarflaydi, va oʻzi juda ham tez.
Agar sizda qandaydir qiyinroq vazifa boʻlsa, umumiy plan tuzish, arxitektura qilish kerak boʻladigan boʻlsa, Fable yoki Opus modellarini Extraga qoʻyib, yoki da High effortga qoʻyib ishlatish, juda ham sizga zoʻr tushadi, chunki u modellar oʻzi koʻproq oʻylashga moslashgan.
Lekin siz umumiy oʻrtacha, agar vazifalar boʻlsa, Opus besh besh modelini Medium effortga qoʻyib, toʻqson foiz tasklarni bemalol bajara oladi."""
sents = [{"text": s, "words": [{"w": w} for w in s.split()]} for s in S.splitlines()]
json.dump({"model": "whisper large-v3, corrected by hand", "sentences": sents}, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
