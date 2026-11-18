# Whisper's rough text for clusag1, corrected by hand (Gemini is out of credits), in Gemini's json shape for align_mms.py.
import json
S = """Bilarmidingiz siz Claudeʼga yozgan oʻninchi xabar birinchi yozgan xabaringizdan oʻn bir marta qimmat ekanini.
Yoʻq, gap promptda emas.
Balki, Claude yangi xabaringizni oʻqish uchun boshida yozgan har bitta xabaringizni qaytadan oʻqib chiqadi va shu orqali sizning limitingiz, yaʼni tezda juda ham tez ketib qoladi.
Avvallari Claude limitimni har kun tugatib qoʻyardim, lekin keyin ayrim bir amallardan foydalana boshlaganimdan soʻng, Claudeʼdan soatlab foydalanaman.
Bugun men sizga oʻrgatadigan sakkizta lifehackʼdan keyin, siz yigirma dollarlik Claude obunasidan, xuddi yuz dollarlik obunadan foydalangandek foydalanasiz.
Sababi shu lifehacklarni siz toʻgʻri foydalansangiz, Claude limitingizni siz unchi-munchiga urib qoʻymaysiz.
Videoni boshlashdan oldin, siz videoga like va menga obuna boʻlib qoʻying, va biz boshladik.
Okey, keling, birinchi navbatda Claude oʻzi qanaqasiga limitini ketkazishini tushunamiz.
Chunki sunʼiy intellektda soʻz degan tushuncha yoʻq.
Balki, ularda token deyiladi.
Misol uchun, men bugun darsga bordim degan gap, toʻrtta soʻzdan iborat.
Lekin, Claude uchun bu oltita token hisoblanadi.
Umumiy qilib aytganda, bizning oʻnta soʻzimiz Claude uchun oʻn oʻn beshta token, va aynan shu asosida Claude oʻzining limitini yeydi.
Har doim siz Claudeʼga xabar yozganingizda, Claude boshidan boʻlgan har bitta xabarni oʻqib chiqib, shunga yarasha tokenni sarflab, sizga javobini beradi.
Shuning uchun, hattoki sizning birinchi xabaringizga uch yuzta token ketsa, keyingi xabarlaringizga toʻrt besh minglab tokenlar sarflanadi.
Agar token oʻzi nimaligini tushungan boʻlsangiz juda zoʻr, endi esa men sizga koʻrsatadigan lifehacklarim xuddi shu tushuncha asosida boʻladi.
Birinchi lifehack, ketma-ket xabarlarni yozish.
Koʻpchilik qiladigan eng katta xato, bu sunʼiy intellekt qachonki xato javob bersa yoki xato qilsa, uni oʻsha joyda qaytadan toʻgʻrilab, yana xabar yozishi.
Yoʻq, men uni qil demadim, buni qil.
Bu men xohlagan narsa emas.
Boshqa fayl ishlat.
Menga bu faylni oʻzgartir.
Biz ketma-ket xabarlarni doim yuboramiz.
Sunʼiy intellekt xato yozadi, va biz oʻsha xatoni toʻgʻrilash maqsadida yana ketma-ket xabarlarni berib boramiz, oʻsha xatoni toʻgʻrilash uchun.
Shu qadar, bizning berib borgan xabarlarimiz juda ham koʻpayib ketadi, va har bitta xabarimizni Claude boshidan qaytadan oʻqib chiqqani tufayli, bizning limitimiz juda ham tez ketib qoladi.
Bunaqa holatda eng zoʻr yechim, bu biz yozgan xabarimizni qaytadan oʻsha edit tugmasi, qalamcha tugmasini bosish orqali, oʻzgartirib, tahrirlab qaytadan joʻnatish.
Shu orqali, biz yangi Claudeʼga koʻproq prompt bermaymiz, oʻsha oʻzimiz bergan promptni tahrirlab, qayta oʻsha promptni beramiz, va shu orqali Claude oʻz tokenlarini tejab qoladi."""
sents = [{"text": s, "words": [{"w": w} for w in s.split()]} for s in S.splitlines()]
json.dump({"model": "whisper large-v3, corrected by hand", "sentences": sents}, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
