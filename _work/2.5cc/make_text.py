"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Source: sourses/claude-course/2.5.mp4 (lesson 2: what a Connector is, 40.87 s, jump cuts at 3.60 and 22.96).
Whisper large-v3 twice (whisper.json: no prompt; whisper_p.json: Uzbek Latin prompt) + ru / tr / kk passes (whisper_lang.txt).
Doubtful: "oʻzi" (0.9, whisper "uzu"), "ssenariy yozganmiz-da" (8.3, whisper "scenario ozganmizdi"),
"copy qiladi-da" (11.6, whisper "qob qaladlidi", tr "kopyalatılır"), "99 %" said as "toʻqson toʻqqiz foiz" (12.4, odam / -dan?),
"nusxa qilib olib" (17.6, whisper "nux qalab olib"), "yuklaydi-da" (22.4, whisper "ucaylidi", kk "жоғалайды"),
"dostavshikka" (24.5, Russian доставщик), "sunʼiy intellektga" (30.4, whisper "suni incilikligi"),
"bitta Notion'imiz, balki" (34.4-35.4, no "emas" heard), "ulab qoʻysa boʻladi" (38.6, kk "ойла қойсай болады")."""
import json, re
S = [
 "Xoʻp, bu narsaning nomi oʻzi nima?",
 "Bu narsaning nomi Connector deb ataladi.",
 "Misol uchun olaylik, bizda qanaqadir bitta Notion'imiz bor, va oʻsha Notion'imizda biz ssenariy yozganmiz-da.",
 "Oʻsha ssenariyni qaytatdan Claude'ga berish uchun copy qiladi-da.",
 "99 % odam oʻsha Notion'dagi hamma ssenariyni oʻzi copy qiladi-da, yaʼni nusxa qilib olib, qaytib kelib Claude'ning chatini ochib, chat ochib, unga oʻshani paste qiladi, yaʼni qaytib yuklaydi-da.",
 "Va shunaqa qilib oʻzi xuddi bir dostavshikka oʻxshab qoladi,",
 "yaʼni kuryerga oʻxshab bu app'dan bu app'ga, yaʼni bu dasturdan Claude'ga, sunʼiy intellektga qaytib olib kelib beradi.",
 "Va biz xuddi oʻshanaqa narsalarni, bitta Notion'imiz, balki boshqa hamma platformalarni toʻgʻridan-toʻgʻri bir-biriga ulab qoʻysa boʻladi.",
 "Connector'lar yordamida.",
]
PHON = {"Connector": "konnektor", "Notion'imiz": "noushnimiz", "Notion'imizda": "noushnimizda", "Notion'dagi": "noushndagi",
        "Claude'ga": "klodga", "Claude'ning": "klodning", "copy": "kopi", "paste": "peyst", "99": "toʻqson toʻqqiz", "%": "foiz",
        "app'dan": "epdan", "app'ga": "epga", "dostavshikka": "dostavshikka", "kuryerga": "kuryerga",
        "toʻgʻridan-toʻgʻri": "toʻgʻridantoʻgʻri", "bir-biriga": "birbiriga", "Connector'lar": "konnektorlar",
        "qiladi-da": "qiladida", "yozganmiz-da": "yozganmizda", "yuklaydi-da": "yuklaydida", "sunʼiy": "suniy",
        "intellektga": "intellektga", "yaʼni": "yani"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!:]", "", w) for w in s.split()]
    words = []
    for w in ws:
        p = PHON.get(w, w)
        for i, part in enumerate(p.split()):   # "99" -> two spoken words
            words.append({"w": part, "shown": w if i == 0 else ""})
    out["sentences"].append({"text": s, "words": words})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
