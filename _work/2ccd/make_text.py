"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Source: sourses/caludec/2.mp4 (Claude Code course, clip 2: where the code lives, Local vs Cloud; 48.72 s, jump cuts 13.48 29.10).
Whisper large-v3 twice (whisper.json: no prompt; whisper_p.json: Uzbek Latin prompt) + ru / tr / kk passes (whisper_lang.txt).
Doubtful (none printed on screen): "xuddi boshqa Claude'im boʻlsa" (11.1, whisper "hudibansi cloudim", tr "başka bir cloud varsa"),
"Cloud'da yaʼni nima boʻladi" (24.4, "Cloud də basi inima"), "Claude'ning oʻzini cloud'ida" (25.7, "cloudun uzini cloud də"),
"Cloud'da yozadigan" (28.8, "Bluetooth də yozadigan"), the last words "Yaʼni Cloud'da ishlat…" (47.2, cut off).
"Cloud deyiladi" (44.9) is on screen: plain whisper "cloud", prompted "qod", tr "kod", kk "қол" — Cloud by sense."""
import json, re
S = [
 "Biz yozadigan kodlar, biz yozadigan, yasaydigan agentlar, app'lar, hammasi bizning kompyuterimizning ichida boʻladi.",
 "Va, misol uchun, men koʻchaga chiqib ketsam, yoki boshqa kompyuterim boʻlsa, xuddi boshqa Claude'im boʻlsa, boshqa kompyuterim boʻlsa,",
 "app'da oʻzgartirmoqchi boʻlsam, boshqa funksiya qoʻshmoqchi boʻlsam, men uni oʻzgartirolmayman.",
 "Chunki hamma kodlar, hamma narsa mening kompyuterimning ichida, yaʼni local'da yashaydi.",
 "Va ikkinchisi bor, bizda bu Cloud degan.",
 "Cloud'da yaʼni nima boʻladi?",
 "Bu Claude'ning oʻzini cloud'ida yozadi.",
 "Cloud'da yozadigan, misol uchun, aytaylik, siz qanaqadir bitta kod yozasiz, va ularning hammasi Anthropic'ning oʻzini serverida joylangan boʻladi.",
 "Siz qanaqadir app yasaysizmi, qanaqadir agentlar yasaysizmi, ularning hammasi Anthropic'ning oʻzida, oʻsha kodlar Anthropic'ning oʻzini serverining ichida yashayotgan boʻladi.",
 "Va bu narsa Cloud deyiladi.",
 "Buning sizga foydasi nima, a?",
 "Yaʼni Cloud'da ishlat",
]
PHON = {"Claude'im": "klodim", "Claude'ning": "klodning", "Cloud": "klaud", "Cloud'da": "klaudda", "cloud'ida": "klaudida",
        "yaʼni": "yani", "Yaʼni": "yani", "app'lar": "eplar", "app'da": "epda", "app": "ep", "local'da": "lokalda",
        "Anthropic'ning": "antropikning", "a": "a"}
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
