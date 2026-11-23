"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Source: sourses/caludec/3.mp4 (Claude Code course, clip 3, 10.01 s, 300 frames, no jump cut).
Whisper large-v3 twice (whisper.json: no prompt; whisper_p.json: Uzbek Latin prompt) + ru / tr / kk passes (whisper_lang.txt)
+ the first 3.55 s alone and slowed to 0.8 in uz / tr / ru / kk / az (whisper_head.txt).
Doubtful (none goes on screen): "Bunda biz agar" (0.0, whisper "Bozda biz agar", "Bu oda biz agar"), "desktop kompyuterdagisi"
(0.56, "disk kompüterdisi", kk "дискомпьютердесе"), "boya aytganim" (1.20, "bayat otganib", "bayadotken", kk "баяту өткенім"),
"oʻzimizning kompyuterimizning ichida yashaydi" (1.88, "ozmizan kompütermizan uchi deyashidi", prompted "içide yeshidim")."""
import json, re
S = [
 "Bunda biz agar desktop kompyuterdagisi, boya aytganim, oʻzimizning kompyuterimizning ichida yashaydi,",
 "va biz hech qanaqasiga boshqa kompyuter orqali, telefonimiz orqali, bu narsani boshqara olmaymiz,",
 "agar Remote Control yoqilmasa.",
]
PHON = {"desktop": "desk", "Remote": "rimout", "Control": "kontrol", "kompyuterdagisi": "kompyuterdisi",
        "oʻzimizning": "ozimizni", "kompyuterimizning": "kompyuterimizni"}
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
