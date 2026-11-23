"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Source: sourses/caludec/5.mp4 (Claude Code course, clip 5: what the Local environment is, 23.76 s, no jump cut).
Whisper large-v3 (whisper.json: no prompt; whisper_p.json: Uzbek Latin prompt) + tr / kk / ru / az passes, also on slowed audio.
Doubtful: the last, unfinished sentence (21.7-23.5: whisper "Va qachun gixiz, bana bi odan", az "Və qaçın ki, siz mənə belə də...");
"papkaday desayam" (4.0-5.5: whisper "papka di disiyan", kk "папкады десең"). Neither goes on screen."""
import json, re
S = [
 "Local degan environment oʻzi, buni oʻzi nima foydasi bor?",
 "Bu xuddi bir papkaday desayam boʻladi.",
 "Misol uchun siz qanaqadir bitta app yasayotsiz, va oʻsha app'ni oʻzining papkasi.",
 "Va bu papka qanaqa boʻladi:",
 "oʻsha app'da nima gaplar ketvotti,",
 "qanaqa variable'larni siz ishlatvotsiz,",
 "qanaqa stilda u sizga gapirishi kerak,",
 "oʻshani environment oʻzida saqlab qoladi.",
 "Va qachonki siz mana bu yoqdan",
]
PHON = {"Local": "lokal", "environment": "invayroment", "app": "ep", "app'ni": "epni", "app'da": "epda",
        "variable'larni": "veriabllarni"}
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
