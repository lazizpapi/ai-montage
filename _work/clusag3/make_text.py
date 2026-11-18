# Whisper's rough text for clusag3 (from the full-video run in ../clusag/), corrected by hand, in Gemini's json shape for align_mms.py.
import json
S = """Xoʻp, keyingi degan lifehackimni koʻpchilik foydasini bilmaydi, lekin bu sizga anchagina ish samaradorligini oshirishi mumkin.
Beshinchi lifehack, bu Claudeʼga ertalabdan salom berish.
Xoʻp, bu nima degani, ertalabdan siz Claudeʼga salom berasiz, yoki qanaqadir bitta message berasiz.
Bu sizga besh soatlik limitingizni boshlash, startini bosib beradi.
Besh soatlik limitingizning starti boshlanganidan soʻng, siz ertalabdan hali ishingizni qilib, zavtrakingizni qilib, qaytib ishga kelguningizcha, sizga besh soatlik limitingizdan allaqachon uch soat yoki ikki soat qoladi.
Va soʻng, siz oʻsha ikki soat, uch soat ichida bemalol Opus yoki Fable modellarini tanlab, qoʻyib ishlashingiz boʻladi.
Va shu orqali, siz produktivroq boʻlasiz.
Lekin, deylik, siz keldingiz, soat oʻnda ishga kelib, oʻsha Claudeʼingizga qanaqadir bitta vazifalarni berib boshladingiz.
Va shunaqa vazifalarni berib boshlaganingizdan soʻng, sizga besh soatlik limitingiz oʻshanda boshlanadi.
Yaʼni, siz ish boshlaganingizda, sizga besh soatlik limitingizning starti beriladi.
Soʻngra, siz Claude limitini allaqachon ikki uch soatda yeb qoʻyasiz, keyin qolgan ikki soat ichida nima qilishni bilmay oʻtirasiz.
Shuning uchun, agar ertalabdan birdan koʻzingizni ochganingizda, Claudeʼga salom deb prosto yozib qoʻysangiz, oddiy modelni tanlab, bemalol ishga kelguningizcha Claudeʼingizda ikki uch soat vaqt boʻladi, keyin esa qimmatroq modelni qoʻyib, yaxshigina ishlatsangiz boʻladi.
Uning zoʻr varianti, bu cron jobs qoʻyish, agar Claudeʼning oʻzida automation degan joyga oʻtib, cron jobsini tanlasangiz va ertalab soat oltini yoki yettini tanlab qoʻysangiz, va oddiy bitta vazifani qilsin deb yozib qoʻysangiz.
Misol uchun, ertalab har doim qanaqadir kalendarni tekshirsin deb.
Va bu Claudeʼga ertalabdan qanaqadir bitta vazifa beradi, va vazifa berilgandan soʻng bizning besh soatlik sessiyamizni start beriladi.
Toki siz ishga kelguningizcha, yana bemalol sizda ikki uch soatlik vaqt boʻladi ishlay olishga.
Oltinchi lifehack, connector va plaginlar.
Koʻpchilik bunga eʼtibor qilmaydi, lekin Claudeʼingizda agar mana bu plus tugmasini bosib connectors qismiga oʻtsangiz, sizda har xil MCPʼli connectorlar mana shunaqa yoniq turgan boʻladi.
Va buni yoniq turishining oʻziyam sizning anchagina limitingizni sarflab qoʻyadi, sababi ularning ichida oʻzining kodlari va vazifalari bor, prompt yozilgan boʻladi, har bitta yozgan xabaringizda Claude oʻzi borib har bitta toolning ichiga kirib oʻqib chiqadi, kerakmas maʼlumot boʻlsa ham.
Shuning uchun, agar sizga oʻsha toolni ishlatmayotgan boʻlsangiz, connectorni ishlatmayotgan boʻlsangiz, oʻchirib qoʻying, bemalol sizning Claudeʼingiz unchalik koʻp tokenini behudaga sarflab bermaydi."""
sents = [{"text": s, "words": [{"w": w} for w in s.split()]} for s in S.splitlines()]
json.dump({"model": "whisper large-v3, corrected by hand", "sentences": sents}, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
