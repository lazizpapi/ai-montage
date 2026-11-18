# cldinst6: "on your own computer the bot dies; on Railway it keeps working" (2026-11-13)

A clip of the **cldinst** series, in **sam-styling** at cldinst1 v2's pace (`skills/sam-styling/SKILL.md`, `files/cldinst1_learnings.md`).

**Brief (dictated):** "do this ones montagin and every style as this frist one u did @output/cldinst/cldinst1_montage.mp4 using this /sam-styling and tell me if u need sources". Sources needed: Railway's logo and the Google "G". Asked in one question with defaults; the user chose "copy both from railway.com" and "name + avatar, no email" for the Google account card.

**Files:** source `sources/cld+inst/cld+inst6.mp4` (3840×2160, 29.97 fps, h264, 715 frames, 23.86 s, one take, same set and framing as cld+inst1; untagged, decoded `in_range=tv` like cldinst1). Pipeline in `_work/cldinst6/`: `render.py` (cldinst1's frame code as in cldinst2, two pages + a face overlay), `sam.py` + `fonts/` + `assets/` + `src/` (cldinst1's, plus the pieces below), `prep6.py` (the two SVG logos → 512 px PNGs; Inter and Google Sans Flex copied from `_work/90sec/fonts`), `sfx.py`, `make_text.py` → `text.json`, `align_mms.py` → `transcript.txt`, `whisper_local.py`, `mms_score.py` (candidate wordings scored against the audio), `motion_scenario.md`, `check.py`. Renders in `output/cldinst/`: `cldinst6_montage.mp4`, `cldinst6_montage_no-sfx.mp4`.

**New assets:** `logos/railway.svg` (Railway's mark, white) and `logos/google-g.svg` (the four-colour G), both copied from the inline SVGs of railway.com/login on 2026-11-13 with the user's OK; prepared as `_work/cldinst6/assets/railway.png` and `google_g.png`. Four Lucide icons written by hand from the ISC paths: `server`, `power`, `github`, plus the existing set.

## Transcript

> Bu sizga qanaqa foyda beradi? Misol uchun, hozir bizning botimiz faqat kompyuterimiz ichida yashab oʻtiribdi, va qachonki mening kompyuterim yoniq boʻlsa, oʻsha bot ishlaydi. Ammo qachonki kompyuterimni oʻchirsam, u bot ham oʻchib qoladi. Agar biz mana shu Railwayga oʻxshagan hosting platformalarida host qilsak, u bot biz kompyuterimizni oʻchirsak ham, bemalol ishlayveradi. Shuning uchun, mana shu railway.com degan websaytga oʻtasiz, oʻzingizni Google akkauntingiz bilan roʻyxatdan oʻtvolasiz,

Whisper large-v3 gave "Bu, sizge xana qafayda beradi … kempiturini chida yasha otdi … Railwaygi oxishigan … xoz kisi … bi monol ishli uradi … railwayi.com degani webisitka otdasiz, uz izi Google accountusmilari oxatda otvalasiz". Corrected by hand, and every doubtful phrase scored with `mms_score.py` (MMS_FA CTC loss, one part varied at a time): "qanaqa foyda" beats "qanday / nima foyda" and "xavfsizlik"; he says "bizni … kompyuterimizni ichida yashab otdi" (written "bizning … kompyuterimiz ichida yashab oʻtiribdi"), "meni kompyuterim", "akkauntingiz bilan" (≈ "akkauntingizdan"). Unsure and never on screen: "Ammo" at 8.03 (scores above "va / mana / lekin"). The clip ends mid-sentence ("oʻtvolasiz,"); cld+inst7 goes on.

## Timeline

| Time | Words | What happens |
|---|---|---|
| 0.00–2.62 | "Bu sizga qanaqa foyda beradi? Misol uchun, hozir bizning" | face punched in 115 % and dimmed 20 %; caption "Bu sizga **qanaqa foyda** beradi?" word by word, leaves at 1.95 |
| 2.62–18.25 | (one dark page that builds) | |
| 2.82 | "botimiz" | the "AI bot" dark tile (cldinst1's bot glyph) pops in the centre |
| 3.50 / 4.00 | "kompyuterimiz ichida" | a laptop builds around it; the bot shrinks into the screen |
| 6.33 | "yoniq" | a power row under the laptop: power icon, "Yoniq", the switch on, outlined blue for a moment |
| 6.56–7.41 | "oʻsha bot" | the laptop slides left; Instagram's DM window ("Mijoz · Instagram") rises at the right with "Assalomu alaykum!" |
| 7.17 | "ishlaydi" | a dotted line laptop → DM with travelling dots; "Va alaykum assalom!" types under an "AI bot" tag; "● Ishlayapti" under the bot |
| 8.23–8.91 | "qachonki kompyuterimni oʻchirsam" | his plain cursor goes to the switch and clicks on "oʻchirsam": "Oʻchiq", the switch grey, the screen goes dark |
| 9.43 / 9.73 | "u bot ham oʻchib qoladi" | "Narxi qancha?" arrives; the bot goes grey, "Ishlamayapti"; the line greys, its dots stop, a red ✕ lands on it |
| 11.04–11.94 | "Agar biz mana shu" | the whole page steps down 46 px to make room above |
| 11.39 | "Railwayga" | the hosting card at the top: Railway's mark, "Railway", an empty dashed slot |
| 11.83 | "oʻxshagan" | two dashed "server" tiles to its left (platforms like it) |
| 12.73 | "hosting" | "Hosting platforma" under the name |
| 13.87–14.77 | "host qilsak" | the grey bot lifts out of the dark laptop, travels right and then up into the slot from below; it gets its colour back on landing |
| 15.75–16.9 | "kompyuterimizni oʻchirsak ham" | a curved arrow to the dark laptop, then the handwritten note "kompyuter oʻchiq" |
| 16.93 | "bemalol" | a new dotted line Railway → DM with travelling dots; the old line and its ✕ fade; "● Ishlayapti" in the card; the bot outlined blue |
| 17.31–17.78 | "ishlayveradi" | "Narxlar roʻyxatini yuboryapman." types in reply to "Narxi qancha?" |
| 18.25–19.85 | "Shuning uchun, mana shu railway.com degan" | face; a browser address bar low over the chest (18.50), "railway.com" types as he says it (18.71–19.51), the lower half dims a little under it |
| 19.85–end | (second dark page) | a big browser window, "railway.com" in the bar, a blue loading line |
| 20.23 | "oʻtasiz" | Railway's login rebuilt from the live page (its colours and Inter): the mark, "Welcome to Railway", "Instant deployments, effortless scale", Continue with GitHub / Continue with Google, "Log in using email" |
| 21.58 / 22.00 | "Google akkauntingiz" | his cursor; the Google button outlined blue, GitHub dims; click → Google's "Choose an account" card (Google Sans): his picture and "Xondamir Xolmurodov", the email left as a grey bar, "Use another account" |
| 22.50 | "roʻyxatdan" | click on his row (it lights pale blue) |
| 22.90–end | "oʻtvolasiz" | the chooser and the login fade; Railway's dashboard: "Projects", "+ New", an empty "+ New Project" card, his picture top right with a blue ring; the URL becomes railway.com/dashboard; holds to the last frame |

Two pages (2.62–18.25, 19.85–end), about 80 % of the running time; the face carries a caption at the start and the address bar before the second page.

## My wording and defaults (listed to the user on delivery)

- The bot's label "AI bot" (cldinst1's word), the status pills "Ishlayapti" / "Ishlamayapti", "Yoniq" / "Oʻchiq", "Hosting platforma", the note "kompyuter oʻchiq".
- The DM is cldinst1's customer and wording: "Mijoz", "Assalomu alaykum!", "Narxi qancha?", "Va alaykum assalom!", "Narxlar roʻyxatini yuboryapman.", "Xabar yozing…".
- The two dashed "server" tiles stand for "platforms like Railway"; no other platform is named.
- Railway's login is in English, as on the real site; the GitHub button is a neutral dark grey instead of Railway's purple (the house rule against purple). Google's chooser is in English too.
- Google's chooser shows his name and Instagram picture; the email is a blank bar on purpose.
- Railway's dashboard after sign-up is a simplified stand-in ("Projects", "+ New", "+ New Project"); the real first screen may differ.

## Build notes

- `render.py` is cldinst2's file with the timeline and page functions replaced; `soft`, `compose`, `base_face`, `np_blend`, `np_lower_dim` and the motion constants are unchanged. `np_lower_dim` also dims under the address bar (`bar_alpha`).
- The laptop group (laptop, power row, status, bot) is drawn with an x offset `lap_dx(t)` so it starts centred and slides left as the DM arrives; the whole page is drawn with `cam(t)`, a 46 px step down when Railway arrives, so the three-part diagram stays centred.
- The bot's flight is a quadratic curve whose control point sits below the slot, so it rises into the card from beneath instead of crossing "Hosting platforma". Mid-flight it is grey, dimmed 15 % and blurred up to 5 px; dimmer than that it read as a smudge.
- The login card is drawn 15 % larger than Railway's own proportions (`LS`) to read at 1080p; the cursor targets use the scaled position (`GBTN_S`).
- Railway's page colours, from the live page: background (19, 17, 28), card border and the Google button (33, 31, 45) with a (51, 50, 62) edge, grey text (135, 133, 147), Inter 500 for the title and buttons.
- No frame passes through untouched: the caption, the two pages and the address bar cover the whole clip.

## Delivery checks (2026-11-13)

- One chunk, 715 frames in about 8 minutes (about 0.7 s a frame, sharing the CPU with another session's whisper; only 4.4 GB of memory was free, so no parallel chunks). `video_noaudio.mp4`: 715 frames, 3840×2160, 29.97 fps, bt709 tags.
- Both deliverables: 715 frames, 23.86 s, AAC 48 kHz stereo, about 19.9 MB each; muxed without `-shortest`. The mix peaks at −0.2 dB.
- No frame is untouched, so `check.py` compares the top half of frames 566 and 572 (face with the address bar, only the lower part dimmed) on the raw Y plane: 45.0–45.1 dB, mean −1.07 level, as on cldinst1. `prev/final_sheet.jpg` is 20 frames from the final file.

## Sound

`sfx.py` (cldinst1's), 44 sounds: a whoosh into and out of each page (−27 / −29) and a quieter one on the bot's flight (−33); pops on each arrival (−30 to −34, panned to their side); clicks on the switch, the Google button and his account row (−26); key ticks under both typed replies and "railway.com" (−34). `sfx.wav` peaks at −26.0 dB. The voice is not ducked.
