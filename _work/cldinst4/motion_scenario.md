# cldinst4: motion scenario (sam-styling, cldinst1 v2 pace)

Source: `sources/cld+inst/cld+inst4.mp4`, 3840×2160, 29.97 fps, 290 frames, 9.68 s, h264, AAC 48 kHz stereo, voice peak 0.0 dB.
Same set and framing as cldinst1 (speaker centred, plant left, white floor lamp right, laptop lid lower right). One take, no cuts.
At about 9.4 s he turns down to the laptop: the test itself starts in the next part.

Words: `transcript.txt` (whisper large-v3, several passes in `whisper_full_try.txt` / `whisper_end_try.txt` → corrected by hand →
MMS_FA). Sentence 3 could not be pinned down; `mms_rank.py` scores the readings about equally, so none of its words go on screen.

> Biz birinchi marta oʻsha botni tekshirib koʻrish uchun testoviy akkauntdan asosiy akkauntga yozib koʻramiz.
> Misol uchun, "Salom" deymiz, va javob qaytaradimi yoʻqmi, shuni bilish uchun.
> Va bizdagi oʻsha ikkalasiniyam … (unclear, 7.5–9.6) … boʻladi.

State: F = face, FO = face + overlay, D = dark page.

| # | Time | Lands on | State | Object | Motion |
|---|---|---|---|---|---|
| 1 | 0.00–0.92 | "Biz birinchi marta" | F | — | face → page (blur-push) |
| 2 | 1.04 | "botni" | D | the "AI agent" tile (bot glyph, as in cldinst1), top centre | pop |
| 3 | 1.38 | "tekshirib koʻrish" | D | a lens glides over the tile; the tile gets the blue outline while it is checked | glide, then the lens fades |
| 4 | 2.20 | "testoviy akkauntdan" | D | left: an Instagram header for the test account (grey picture, "test_akkaunt", 0 / 0 / 0); grey label "Test akkaunt" | pop, rise |
| 5 | 3.25 | "asosiy akkauntga" | D | right: his real header (xondamir.ai ✔, 48 / 17,1K / 17); blue label "Asosiy akkaunt" | pop, rise |
| 6 | 3.59 | "akkauntga" | D | the AI agent tile shrinks and flies down onto the main account's corner (the bot lives there) | 0.7 s flight |
| 7 | 3.93 | "yozib koʻramiz" | D | a dotted line test → main; a message travels along it into the main account | line draws, message flies |
| 8 | 4.62–4.79 | "Misol uchun" | D (same page) | the two headers slide to the sides and shrink; an Instagram DM thread rises between them, seen from the test account (header: xondamir.ai) | 0.85 s move; window pops |
| 9 | 5.13–5.43 | "Salom deymiz" | D | "Salom" types in the composer, sent on "deymiz": a blue bubble on the right; dotted lines test → thread → main account carry it | typing; click; bubble pops; dots run |
| 10 | 5.95 | "javob" | D | a dashed reply slot on the left with typing dots and the "AI agent" tag | pop |
| 11 | 6.30 / 6.59 | "qaytaradimi" / "yoʻqmi" | D | the two outcomes beside the slot: a blue tick, then a grey cross | pop each |
| 12 | 6.75 | "shuni bilish uchun" | D | the lens from beat 3 comes back over the reply slot | pop; page → face from 7.3 |
| 13 | 8.09 / 8.30 | "ikkalasiniyam" | FO | both accounts beside his head: the test account left, xondamir.ai (with the AI agent badge) right, over the lamp | pop each; face dims 22 % |
| 14 | 9.38 | "boʻladi" (he turns to the laptop) | F | — | both leave by blur; clean face for the cut |

Pace: 13 beats in 9.7 s; the page holds 0.9–7.6 s (70 %), the face with the two accounts for the rest.

## Defaults (built with these; listed to the user)
- Main account: xondamir.ai, rebuilt from `creatives/insta-xondamir-profile.png` as in cldinst1 v2 (avatar `assets/avatar.png`).
- Test account: none supplied, so a plain stand-in: grey picture with a user glyph, "test_akkaunt", "Test akkaunt", 0 / 0 / 0.
- The bot: the "AI agent" tile and tag of cldinst1–3. The DM: the series' Instagram thread; composer "Xabar yozing…".
- Labels "Test akkaunt" / "Asosiy akkaunt" are his words; "Salom" is his word, typed where it would be typed.
- No caption: sentence 3 is unclear; the two account chips cover the face stretch instead (no face-only stretch over 2 s).

## Words to confirm
- 7.5–9.6: whisper heard "vabizigi oshi ikela sinayim, yuzirdayim, ikeliye bolaydi"; my best reading is "Va bizdagi oʻsha
  ikkalasiniyam … -dayam … boʻladi". Nothing from it is on screen.
- 0.68 "marta" (could be "navbatda"); not on screen.
