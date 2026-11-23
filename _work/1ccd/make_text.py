"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Source: sourses/caludec/1.mp4 (Claude Code course, lesson 1 intro, 127.36 s, jump cuts 3.84 7.61 27.29 52.89 76.68 81.78).
Whisper large-v3 twice (whisper.json: no prompt; whisper_p.json: Uzbek Latin prompt) + ru / tr / kk passes (whisper_lang.txt).
Doubtful: "uni qanaqa qilib foydalanish kerak" (31.8, whisper "xana xifadilanskiri", kk "қана қықпайданыланшы керек"), "IDE'da" (110.9), "ustanovka" (119.2); "Antigravity" (113.9) confirmed by ru "Anti-Grad", tr "Antigrade", kk "әнтиграити"."""
import json, re
S = [
 "Claude deganda judayam koʻpchilikning xayoliga Claude Code keladi.",
 "Chunki Claude sunʼiy intellektini tanitgan funksiyam xuddi mana shu Claude Code.",
 "Bu videoni koʻrganingizdan soʻng, siz Claude Code bilan xuddi kalkulyatordan foydalanganday foydalanasiz.",
 "Chunki Claude Code'ni mana shu videoda toʻliq noldan oʻrganib chiqamiz,",
 "uning har bitta funksiyasini, ishlash yoʻllarini va oxirgi kunlarda chiqaradigan har bitta yangiliklarini ham birma-bir koʻrib chiqamiz.",
 "Bu video qiziq boʻlishiga men sizga garantiya beraman, shuning uchun videoni oxirigacha koʻring.",
 "Biz oʻtgan darslarimizda ham Claude'ni oʻzi toʻliq oʻrganib chiqdik.",
 "Uning ichida nimalar bor, uni qanaqa qilib foydalanish kerak, skill'i nima, plugin'i nima, connector'i nima,",
 "har bitta funksiyasining ichiga birma-bir kirib, ularni oʻrganib chiqdik.",
 "Endi, hozirgi darsimizda esa, oʻsha Claude degan sunʼiy intellektga yana bitta degan termin qoʻshiladi, va u termin Code.",
 "Yaʼni, biz oʻzi bugun oʻrganadigan, va keyingi darslarimizda ham koʻproq ichiga kirib oʻrganadigan funksiyamiz bu Claude Code boʻladi.",
 "Xoʻp, Code deganda judayam koʻpchilikning xayoliga dasturlash, IT keladi,",
 "lekin biz kursimizda umuman hech qanaqa kod yozishni oʻrganmaymiz,",
 "balki oʻsha kodlarni Claude yozadi, va oʻsha kodlarni qanaqa qilib toʻgʻri yozdirishni biz oʻrganamiz desak ham boʻladi.",
 "Chunki biz oʻsha kodlar orqali oʻzimizning agentlarimizni yarata olishimiz mumkin, oʻzimizning shaxsiy assistentlarimizni xuddi shu kodlar orqali yasaymiz,",
 "lekin biz u kodlarni tushunishimiz ham kerakmas,",
 "va u narsalar judayam oddiy boʻladi, darslarni kuzatib borsangiz, hammasini tushunasiz.",
 "Okey, oʻzi Claude Code'ni ishlatishning uch xil yoʻli bor.",
 "Birinchisi bu Claude'ning oʻzi ilovasi orqali.",
 "Biz oʻtgan darslarimizda ham oʻsha Claude ilovasini yuklab olgandik,",
 "va oʻsha yerda, tepadagi burchak qismidagi Code degan funksiyasini, oʻsha icon'ini bosish orqali biz Claude Code'imizni ochishimiz mumkin.",
 "Va yana ikki xil yoʻli bor.",
 "Birinchisi bu terminal orqali, yaʼni CLI deyiladi.",
 "Bu sizning kompyuteringizga toʻliq oʻrnatiladi,",
 "va oʻsha Claude oʻzi sizning kompyuteringizga oʻrnatilib, oʻsha terminal orqali siz Claude Code'ni boshqarsangiz boʻladi.",
 "Va uchinchi yoʻli bu IDE'da extension orqali, u VS Code yoki Antigravity extension'i boʻlishi mumkin.",
 "Unda biz qolgan ikki xil yoʻlini keyingi darsimizda koʻrib, ustanovka qilib, sizga koʻrsatib beraman, toʻliqroq.",
 "Lekin bugun keling, biz Claude Code'ni oʻzi ilovasidan, yaʼni Claude ilovasidan ishlatib koʻramiz.",
]
PHON = {"Claude": "klod", "Claude'ni": "klodni", "Claude'ning": "klodning", "Code": "kod", "Code'ni": "kodni",
        "Code'imizni": "kodimizni", "sunʼiy": "suniy", "yaʼni": "yani", "Yaʼni": "yani", "skill'i": "skili",
        "plugin'i": "plagini", "connector'i": "konnektori", "IT": "ayti", "CLI": "si el ay", "IDE'da": "ay di ida",
        "VS": "vi es", "Antigravity": "antigraviti", "extension": "ekstenshn", "extension'i": "ekstenshni",
        "icon'ini": "ikonini", "birma-bir": "birmabir", "Okey": "okey", "garantiya": "garantiya"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!:]", "", w) for w in s.split()]
    words = []
    for w in ws:
        p = PHON.get(w, w)
        for i, part in enumerate(p.split()):   # "CLI" -> three spoken letters
            words.append({"w": part, "shown": w if i == 0 else ""})
    out["sentences"].append({"text": s, "words": words})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
