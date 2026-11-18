"""python score_alt.py  -- CTC loss of candidate transcripts over audio windows (lower = better fit), MMS_FA emissions."""
import wave, numpy as np, torch
from torchaudio.pipelines import MMS_FA as bundle
w = wave.open("audio16k.wav")
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
model = bundle.get_model(with_star=False)
vocab = bundle.get_dict(star=None)
def norm(s):
    s = s.lower().replace("ʻ", "'").replace("ʼ", "'").replace("’", "'")
    return [vocab[c] for c in s if c in vocab]
def score(t0, t1, cands):
    seg = torch.from_numpy(x[int(t0 * 16000):int(t1 * 16000)])[None]
    with torch.inference_mode():
        em, _ = model(seg)
    lp = torch.log_softmax(em, -1)[0]
    out = []
    for c in cands:
        tg = torch.tensor(norm(c.replace(" ", "|")))
        # MMS dict: '|' may not exist; drop spaces then
        if "|" not in vocab:
            tg = torch.tensor(norm(c.replace(" ", "")))
        loss = torch.nn.functional.ctc_loss(lp[:, None, :], tg[None], torch.tensor([lp.shape[0]]), torch.tensor([len(tg)]), blank=0, reduction="sum")
        out.append((loss.item() / len(tg), c))
    for l, c in sorted(out):
        print(f"  {l:7.3f}  {c}")
    print()
TESTS = [
 (0.0, 1.7, ["bor yo'g'i to'qson sekund ichida", "bor yo'g'i to'qson soniya ichida", "bor yo'g'i to'qson sekundda"]),
 (4.6, 8.3, ["sun'iy intellektni to'qson foiz odam xuddi googleni ishlatganday ishlatadi",
             "sun'iy intellektni to'qson foizdan xuddi googleni ishlatganday ishlatadi",
             "sun'iy intellektni to'qson foizi xuddi googleni ishlatganday ishlatadi",
             "sun'iy intellektni to'qson foiz odam xuddi googleni ishlatgandek ishlatadi"]),
 (14.4, 16.05, ["to'liq ochib bermasligi", "to'liq yetkazib bermasligi", "to'liq tushuntirib bermasligi", "to'liq ochib bermaydi", "to'liqligicha bermasligi"]),
 (44.85, 47.6, ["va nima uchun bu topshiriqni berayotganingizni yozasiz", "va nima uchun shu topshiriqni berayotganingizni yozasiz",
                "va nima degan topshiriqni berayotganingizni yozasiz", "va nima uchun bu topshirig'ni berayotganingizni yozasiz"]),
 (47.55, 49.95, ["bu joyda ko'pincha siz ko'proq ma'lumot berasiz", "bu joyda qanchalik siz ko'proq ma'lumot bersangiz", "bu joyda ko'pincha siz ko'proq ma'lumot bersangiz"]),
 (49.95, 53.15, ["sun'iy intellekt uni holatingizni yaxshiroq tushunib oladi", "sun'iy intellekt sizni holatingizni yaxshiroq tushunib oladi",
                 "sun'iy intellekt shunchalik yaxshiroq tushunib oladi", "sun'iy intellekt o'sha holatingizni yaxshiroq tushunib oladi",
                 "sun'iy intellekt uni xolatingizni yaxshiroq tushunib oladi", "sun'iy intellekt sizning holatingizni yaxshiroq tushunib oladi"]),
 (88.05, 90.6, ["balki to'g'ri ko'rsatma berishingiz kerak", "balki aniq to'g'ri ko'rsatma berishingiz kerak", "balki o'ng to'g'ri ko'rsatma berishingiz kerak",
                "balki aniq ko'rsatma berishingiz kerak", "balki ongli to'g'ri ko'rsatma berishingiz kerak"]),
 (10.85, 14.5, ["sababi siz bergan ko'rsatma undan aniq nimani xohlayotganingizni", "sababi siz bergan ko'rsatma undan aniq nima xohlayotganingizni"]),
 (16.0, 20.3, ["to'g'ri ko'rsatma ya'ni prompt berish uchun siz faqatgina bitta so'zni eslab qolsangiz bo'ladi",
               "to'g'ri ko'rsatma ya'ni prompt berish uchun siz faqat bitta so'zni eslab qolsangiz bo'ladi"]),
 (32.85, 36.9, ["shu joyda sun'iy intellekt aynan sizga qaysi tonda gapirishini aniqlashtirib oladi",
                "shu joyda sun'iy intellekt aynan siz bilan qaysi tonda gaplashishini aniqlashtirib oladi",
                "shu joyda sun'iy intellekt aynan siz qaysi tonda gapirishingizni aniqlashtirib oladi"]),
 (78.35, 83.9, ["shu joyda agar o'zingizda qanaqadir referens bo'lsa o'shani joylaysiz sun'iy intellekt sizga siz xohlagan natijani chiqarib beradi",
                "shu joyda agar o'zingizda qanaqadir referenslar bo'lsa o'shani joylaysiz sun'iy intellekt sizga siz xohlagan natijani chiqarib beradi",
                "shu joyda agar o'zingizda qanaqadir referensingiz bo'lsa o'shani joylaysiz sun'iy intellekt siz xohlagan natijani chiqarib beradi"]),
]
print("vocab has |:", "|" in vocab)
for t0, t1, c in TESTS:
    print(f"[{t0}-{t1}]")
    score(t0, t1, c)
