"""Hand-corrected whisper text -> text.json in Gemini's shape, for align_mms.py.
Readings checked with mms_score.py / mms_score2.py and whisper on short windows (whisper_win.py):
- 0.0 "Bu nima degani" (whisper on the window: "Bu nima digana"; MMS ranks it first).
- 11.4 / 13.1 "220 mingmi ... 200 mingmi" (whisper: "ikiyuzigirma mimini ... ikiyuz mimini"); he hedges himself ("adashmasam").
- 15.2 "OpenReply" is how he says it ("open reply" in every pass); what it is has to come from the user.
- 8.0 "toʻrt-besh oydan" (whisper "tor bir shoydan"; MMS prefers "toʻrt besh")."""
import json, re
S = [
 "Bu nima degani?",
 "Agar sizning akkauntingizda ChatPlace, ManyChat shunaqa oldin ishlatgan boʻlsangiz, sizning u Instagram akkauntingizga ulangan boʻlib qoladi.",
 "Misol uchun, men oʻzim toʻrt-besh oydan beri ChatPlace'dan foydalanib, unga oyiga 220 mingmi toʻlardim, 200 mingmi, adashmasam.",
 "Va endi men bu OpenReply'dan tekin foydalanmoqchi boʻlsam, men u yerdan ChatPlace'ni birinchi chiqarib yuborishim kerak, oʻchirib qoʻyishim kerak Instagram akkauntdan.",
]
PHON = {"ChatPlace": "chatpleys", "ChatPlace'dan": "chatpleysdan", "ChatPlace'ni": "chatpleysni", "ManyChat": "menichat",
        "220": "ikkiyuzyigirma", "200": "ikkiyuz", "OpenReply'dan": "openreplaydan", "toʻrt-besh": "toʻrtbesh",
        "akkauntingizda": "akauntingizda", "akkauntingizga": "akauntingizga", "akkauntdan": "akauntdan",
        "Instagram": "instagram", "degani": "digani", "chiqarib": "chiqari", "yuborishim": "vorishim"}
out = {"model": "whisper large-v3, corrected by hand", "sentences": []}
for s in S:
    ws = [re.sub(r"[,.?!]", "", w) for w in s.split()]
    out["sentences"].append({"text": s, "words": [{"w": PHON.get(w, w), "shown": w} for w in ws]})
json.dump(out, open("text.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(sum(len(s["words"]) for s in out["sentences"]), "words")
