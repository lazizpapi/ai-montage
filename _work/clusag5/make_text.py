# Whisper's text for clusag5 (run on this part alone), corrected by hand, in Gemini's json shape for align_mms.py.
# Numbers and names are written as spoken ("oʻn yettidan", "Claude em di") so MMS can align them.
import json
S = """Va oxirgi lifehackimizda bu Claudeʼning pik soatlari.
Xoʻp, Claude ayrim kunlarda va kunning ayrim soatlarida oʻzining limitini juda ham tez ketkazib yuboradi.
Bu haqida Claude Twitterda oʻzi ofitsial post joylagan, yaʼni mana shu mana shu vaqtlarida Claudeʼning limiti juda ham tez ketadi.
Bu vaqtlar oʻzi qachon, agar biz Toshkent vaqti bilan oladigan boʻlsak, dushanba kunidan juma kunigacha, soat oʻn yettidan kechqurun soat yigirma birgacha, sizning limitingiz ancha tezroq ketadi.
Shuni siz esingizga olib qoʻying, agar siz qanaqadir bunaqa vazifalarni bajarayotgan boʻlsangizda, sizning Claudeʼingiz har doimgidan tezroq limitingizni yeb qoʻysa, bu siz xato vaqtda ishlatayotganingizdan boʻlishi mumkin.
Oʻylaymanki endi siz mana shu sakkizta lifehackdan foydalanib, Claude limitingizni unchi-munchiga yeb qoʻymaysiz.
Toʻgʻri, oʻzi bundan ham murakkabroq yoʻllar bor, misol uchun Claude em di bilan ishlash, skilllar bilan ishlash, men bu haqida ham video qilaman, agar sizga bu qiziq boʻlsa, kommentariyada yozib qoldiring.
Videoni oxirigacha koʻrganingiz uchun rahmat, keyingi videolarda koʻrishguncha xayr, sogʻ boʻling."""
sents = [{"text": s, "words": [{"w": w} for w in s.split()]} for s in S.splitlines()]
json.dump({"model": "whisper large-v3, corrected by hand", "sentences": sents}, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
