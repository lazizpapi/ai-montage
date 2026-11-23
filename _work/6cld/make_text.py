"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Whisper large-v3 (whisper.json: no prompt; whisper_p.json: Uzbek Latin prompt; whisper_ru.py: the four spans again in ru / uz / tr).
Doubtful: "Excalidraw'lab" (6.4 s; heard "x-galitroflaq", "X-калитров", "x-galit rovnaqib": goes on screen, asked),
"koʻrganmisiz" (4.6; "korgiyamo siz", "gorgemosi"), "qoʻyamiz-ku" (7.5; "qoramizi"). The rest is clear."""
import json, re
S = [
 "Yoki, bu yerda hattoki mana bunaqa doska degan funksiyasi bor.",
 "Xuddi misol uchun, agar Miro yoki Figma'ni ishlatib koʻrganmisiz,",
 "u yerda biz chizib, qanaqadir Excalidraw'lab qoʻyamiz-ku,",
 "xuddi oʻshanaqa funksiyasi ham mana shu yerda bor.",
]
PHON = {"Miro": "miro", "Figma'ni": "figmani", "Excalidraw'lab": "ekskalidroflab", "qoʻyamiz-ku": "qoyamizku",
        "koʻrganmisiz": "korganmisiz", "Xuddi": "xuddi", "xuddi": "xuddi"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!:]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
