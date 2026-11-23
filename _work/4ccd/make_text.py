"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Source: sourses/caludec/4.mp4 (Claude Code course, clip 4: the Cloud environment by example, 32.73 s, no jump cut).
Whisper large-v3 (whisper.json: no prompt; the prompted pass hallucinated its own prompt) + ru / tr / kk passes (whisper_lang.txt).
Clip 3 (10 s) ends on Remote control (a Local session can't be driven from a phone unless it's on); this clip answers with Cloud.
Doubtful (none on screen): the first words 0.0-1.6 (whisper "Qloud qodi bozi", kk "Бұл өзізде, мысал үшін, клауд коды болса",
tr "O yüzden, mesela cloud kodu varsa"); "qachonki" (1.9, whisper "unki", kk "үнге қабы"); "koʻchada Mac'im bilan yuraman"
(10.3-11.7, whisper "qochi demi maqim moli uramad", tr "köşede Mac'imi alıyorum", kk "көте деме, Mac-ым алы еурамын");
"Windows'da, Mac'imda" (13.3-14.3); "yashaydi" (20.7-21.1, tr "yaşayabiliyordu"); "bogʻliq" (27.7, whisper "bali", tr "bağlı");
the last sentence (30.2-32.6, whisper "gitqa bozini me xozerce maqshirarsi itadi", ru "китхабозынымэ хозырча мащырарси этады")."""
import json, re
S = [
 "Bu esa, misol uchun, Cloud'da boʻlsa,",
 "qachonki mana shu proyektni ulab qoʻysangiz, u mana shu Cloud'da bemalol ishlashi mumkin.",
 "Va bu shunisi bilan qulay.",
 "Misol uchun, siz, misol uchun, menda ham Windows bor, va koʻchada Mac'im bilan yuraman.",
 "Va asosan agar oʻsha Windows'da, Mac'imda qanaqadir bitta ish qilishim kerak boʻladigan boʻlsa, uni Cloud'da ishlataman,",
 "yaʼni Anthropic'ning oʻzini serverida ishlaydi, hamma kodlar oʻshatta yashaydi.",
 "Men oʻzim koʻchaga chiqib, oʻshatdagi kodni yozdirib ketaveraman.",
 "Bu xuddi shunaqa narsa.",
 "Bu koʻproq GitHub bilan bogʻliq, u haqida keyingi darslarimizda tanishib chiqamiz.",
 "GitHub boʻyicha esa hozircha mana shu narsa yetadi.",
]
PHON = {"Cloud'da": "klaudda", "Mac'im": "makim", "Mac'imda": "makimda", "Windows": "vindovs", "Windows'da": "vindovsda",
        "Anthropic'ning": "antropikning", "yaʼni": "yani", "GitHub": "githab", "proyektni": "proektni"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!:]", "", w) for w in s.split()]
    words = []
    for w in ws:
        p = PHON.get(w, w)
        for i, part in enumerate(p.split()):
            words.append({"w": part, "shown": w if i == 0 else ""})
    out["sentences"].append({"text": s, "words": words})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
