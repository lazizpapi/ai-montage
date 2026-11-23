"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Source: sourses/caludec/6.mp4 (Claude Code course, clip 6, 29.96 s, one jump cut 12.78).
Whisper large-v3 (whisper.json: no prompt; whisper_p.json: Uzbek Latin prompt) + ru / tr / kk (whisper_lang.txt) + the 0.8x slowed
audio in uz (prompted / plain) and ru (whisper_slow.txt). Doubtful: "Buni toʻgʻri ishlatmaganda" (6.3-7.4: whisper "buni dorsin
etkende", slowed "toğur siletkende", kk "тұрсын еткенде", ru "правильно"); "tanlashimiz kerak" (19.5: "talajimiza kerey",
kk "талайшымызды керек"); "koʻp holatda" (3.9: "kogu qoladidi", kk "көп қолады да"); a syllable "ot" before the 12.78 cut."""
import json, re
S = [
 "Shuning uchun environment sizga shunaqa qulayligi bor.",
 "Lekin judayam koʻp holatda sizga environment unchalik kerak emas.",
 "Buni toʻgʻri ishlatmaganda foydasi judayam kamroq.",
 "Agar toʻgʻri ishlata bilsangiz, albatta foydasi tegadi.",
 "Va biz hozircha beginner level'da This computer'ni bosib, yaʼni oʻzimizning kompyuterimizda ishlatganimiz qulay.",
 "Undan keyingisi, biz bitta papka tanlashimiz kerak.",
 "Yaʼni bizning kompyuterimizda kodlar yozilyapti,",
 "oʻsha ilovaning kodimi, agentning kodini yozasizmi, nimaning kodini yozasizmi,",
 "oʻsha kodlar qanaqadir bitta papkada saqlanishi kerak.",
]
PHON = {"environment": "invayroment", "beginner": "biginer", "level'da": "levelda", "This": "dis", "computer'ni": "kompyuterni",
        "yaʼni": "yani", "Yaʼni": "yani", "koʻp": "kop", "oʻzimizning": "ozimizning", "oʻsha": "osha", "toʻgʻri": "togri"}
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
