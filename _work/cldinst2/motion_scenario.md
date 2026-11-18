# cldinst2: motion scenario (sam-styling, cldinst1 v2 pace)

Source: `sources/cld+inst/cld+inst2.mp4`, 3840×2160, 29.97 fps, 305 frames, 10.18 s, h264, AAC 48 kHz stereo. Same set and framing
as cldinst1 (speaker centred, plant left, white floor lamp right, laptop lid lower right). One take, no cuts. It is cut out of a longer
take: it opens on the tail of a word ("…ganda") and ends inside one ("soʻra…"); cld+inst3 starts on a new sentence.

Words: `transcript.txt` (whisper large-v3 → corrected by hand → MMS_FA). Unclear bits were scored with `mms_score.py`:
"uchun" beats "oʻrniga", "iya agar oʻsha" beats the other fillers, the first sound is "ganda".

> …ganda shaxsiy profilimizdagi kimdir yozganda, biz unga javob berishimiz uchun, yaʼni oʻzimiz emas, sunʼiy intellekt javob beradi.
> Iya, agar oʻsha sunʼiy intellekt qanaqa sunʼiy intellekt boʻlishini soʻra…

State: F = face, D = dark page, C = caption on the face.

| # | Time | Lands on | State | Object | Motion |
|---|---|---|---|---|---|
| 1 | 0.00–0.45 | — | F | — | face → page (blur-push) |
| 2 | 0.40 | "shaxsiy profilimizdagi" 0.40 / 1.06 | D | his real Instagram header (xondamir.ai ✔ · 48 / 17,1K / 17), centred; Instagram badge on "profilimizdagi" | pop |
| 3 | 1.86–2.42 | "kimdir" 1.86, "yozganda" 2.18 | D | a DM thread grows out of the profile: an anonymous sender ("Mijoz"), then two bubbles "Assalomu alaykum!", "Narxi qancha?" | window grows; bubbles pop |
| 4 | 2.72–3.61 | "biz" 3.00, "javob" 3.61 | D | the profile + thread slide left; his avatar ("Biz") on the right; a dotted line to the thread; his typing dots in the thread | slide; pop; line draws, dots run |
| 5 | 4.95–5.23 | "oʻzimiz" 4.95, "emas" 5.23 | D | his avatar greys, then falls apart; the line and his typing dots fade | grey → crumble |
| 6 | 5.39–6.75 | "sunʼiy intellekt" 5.39, "javob beradi" 5.87 | D | the "Sunʼiy intellekt" tile (as in cldinst1) in the same place; a new line runs to the thread; the reply types under a "Sunʼiy intellekt" tag: "Va alaykum assalom! / Narxlar roʻyxatini yuboryapman." | pop; line + dots; typing; tile lit |
| 7 | 6.73–7.55 | "Iya, agar" | D | the finished thread holds | slow hold, then page → face |
| 8 | 7.42–end | "oʻsha sunʼiy intellekt" 7.85, "qanaqa" 8.63 | C | face punched in 115 % and dimmed; caption "Oʻsha sunʼiy intellekt / **qanaqa** sunʼiy intellekt?"; the "Sunʼiy intellekt" tile right of his head with a blue "?" on "qanaqa" | words on their times; tile pops; badge pops |

Pace: 7 beats in 10 s. Page 0.45–7.55 (70 %), the question on the face for the rest.

## Defaults (no new sources needed)
- His profile header and avatar: the cldinst1 v2 assets (`assets/avatar.png`, the numbers from `creatives/insta-xondamir-profile.png`).
- The DM: the same customer and wording as cldinst1 ("Mijoz", "Assalomu alaykum!", "Narxi qancha?" → "Va alaykum assalom! Narxlar roʻyxatini yuboryapman.").
- "Biz" under his avatar; "Sunʼiy intellekt" as the AI's tag and tile label (his words).
- The caption stops at "intellekt?": the last word is cut by the edit.
