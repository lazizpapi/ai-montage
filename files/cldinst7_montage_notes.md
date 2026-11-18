# cldinst7: "remote control eats the limit, but it is worth it" (2026-11-13)

The seventh (last) part of the **cldinst** series in **sam-styling**, at cldinst1 v2's pace. Made in the cld+inst2 session right after cldinst2 ("gow ith 7 now"); parts 3–6 had their own sessions.

**Files:** source `sources/cld+inst/cld+inst7.mp4` (3840×2160, 29.97 fps, h264, 1198 frames, 39.97 s, one take; same set as parts 1–2, he sways and gestures more). Starts on "Birinchi" and ends after "shartmas". Pipeline in `_work/cldinst7/`: `render.py`, `sam.py` + `fonts/` + `assets/` + `src/` (cldinst1's kit; `src/lucide/camera.svg` added by hand), `sfx.py`, `make_text.py` → `text.json`, `align_mms.py` → `transcript.txt`, `whisper_local.py`, `mms_score.py` + `mms_score2–4.py`, `check.py`, `motion_scenario.md`. Renders in `output/cldinst/`: `cldinst7_montage.mp4`, `cldinst7_montage_no-sfx.mp4`.

## Transcript

> Birinchi boʻlib, u oʻsha mana brauzerdagi mana shu page'ni koʻradi-yu, oʻziga rasmga tushirib oladi, qaysi tugmani bosish kerakligini qaytib sunʼiy intellektga beradi.
> Sunʼiy intellekt aytadi: mana shu tugmani bos, misol uchun Testing degan tugmani bos deydi, keyin mishkani olib kelib, oʻsha kursorini olib kelib, Testing'ni bosadi, yana qaytib skrinshot oladi.
> Va shu holatda sizning limitingiz bir tez ketib qoladi, juda ham tez ketadi.
> Shuning uchun aytib qoʻyaman, agar siz mana shunaqa bot yaratmoqchi boʻlganingizda, birinchi martasida bitta limitingiz toʻliq ketib qoladi,
> lekin bu oʻshanga arziydi, stoit, arziydi, sababi bir marta botni yasab olasiz va qaytib umuman pul toʻlashingiz kerak emas.
> Misol uchun ChatPlace'ga har oy 200 mingmi toʻlaydi, endi umuman boshqa pul toʻlashingiz shartmas.

Whisper large-v3 wrote it half in Azerbaijani spelling ("bransortak mansh pejdi", "bisotli limitiz", "pultualashi geraymaz"). Each doubtful slot was scored with MMS_FA's CTC loss (`mms_score.py`, whole clip, one slot varied at a time; `mms_score2–4.py` on short stretches):

- "rasmga tushirib oladi" over "skrinshot qilib oladi"; "aytadi: mana shu tugmani bos" over "deydi … bos deydi"; "skrinshot oladi" for the second screenshot.
- "bitta limitingiz" scores far above "besh soatlik limitingiz" (148 vs 179 on the stretch), so the meter is just "Limit" and no hours are named.
- "bir tez ketib qoladi, juda ham tez ketadi"; "aytib qoʻyaman"; "kerak emas"; "shartmas".
- **The price:** whisper hears "200" in four runs (two prompts, Uzbek and Turkish), MMS ranks "yuz" (68.6) above "ikki yuz" (75.8), as it preferred the shorter reading on cldinst5's prices too. In cldinst5 he names his own ChatPlace bill ("oyiga 220 mingmi … 200 mingmi"), so **200 ming** (`PRICE` in `render.py`) is kept; it is on screen in six cells and the end pill.

## Timeline

| Time | Words | What happens |
|---|---|---|
| 0.00–1.50 | "Birinchi boʻlib, u oʻsha mana" | face |
| 1.50 | "brauzerdagi" | dark page: a browser (developers.facebook.com) pops; the rebuilt Meta app page fills in on "page'ni" (2.30): Meta logo, "Mening ilovam", buttons Testing · Sozlamalar · Live, skeleton rows |
| 3.88–5.46 | "rasmga tushirib oladi, qaysi tugmani bosish kerakligini" | the screenshot: a white flash inside the browser, a copy of the page lifts out and shrinks to a card on the right; a camera counter "1" under the browser; a dashed box on each button on "qaysi / tugmani / bosish", a blue "?" on "kerakligini" |
| 6.30–7.10 | "qaytib sunʼiy intellektga beradi" | the card flies on an arc into the Claude tile, which pops on "sunʼiy intellektga" and pulses |
| 8.36–11.26 | "Sunʼiy intellekt aytadi: mana shu tugmani bos, misol uchun Testing…" | Claude lights; its bubble types "Mana shu tugmani bos:"; a "Testing" button chip pops in the bubble and the real Testing button in the browser gets a blue outline |
| 11.64–14.35 | "keyin mishkani olib kelib, oʻsha kursorini olib kelib, Testing'ni bosadi" | the cursor tagged "Claude" leaves the tile, crosses to the button and clicks on "bosadi": the button fills blue |
| 14.71–16.0 | "yana qaytib skrinshot oladi" | flash again, counter 2, the second copy flies straight to Claude |
| 16.2–19.62 | "Va shu holatda sizning limitingiz bir tez ketib qoladi, juda ham tez ketadi" | the loop again and again, faster each time (11 flashes, copies streaming into Claude, the cursor hopping and clicking, the counter racing to 13); a Claude "Limit" card pops on "limitingiz" and drains 88 % → 4 %, turning red under a quarter |
| 19.5–23.0 | "Shuning uchun aytib qoʻyaman" | face punched in 115 %; caption "Shuning uchun **aytib qoʻyaman**" |
| 23.0–28.35 | "bot yaratmoqchi … birinchi martasida bitta limitingiz toʻliq ketib qoladi" | a dashed "AI agent" tile with an Instagram badge; parts fly in and a progress bar creeps; "Birinchi marta" chip; on "bitta limitingiz" a big Limit card (100 %) feeds the bot through a dotted line; on "toʻliq ketib qoladi" it runs to 0 % (red) and the bot turns solid and lights |
| 28.2–30.65 | "lekin bu oʻshanga arziydi, stoit, arziydi" | face punched in; caption "Lekin bu oʻshanga **arziydi**" |
| 30.65–37.75 | "sababi bir marta botni yasab olasiz … kerak emas. Misol uchun ChatPlace'ga har oy 200 ming…" | a six-month table: "1 marta" chip, the AI agent built on "yasab olasiz", month headers on "qaytib", a blue "0" per month on "umuman pul toʻlashingiz" (lit on "kerak emas"); the ChatPlace tile, then "200 ming" in each month on "har oy 200 ming" |
| 37.75–end | "endi umuman boshqa pul toʻlashingiz shartmas" | face (dimmed 20 %); ChatPlace with a "200 ming / oy" pill left of his head; red strike on "pul", grey on "toʻlashingiz", it falls apart on "shartmas"; caption "Endi umuman boshqa pul toʻlashingiz **shartmas**" held to the last frame |

Three pages (about 30 s, 75 %), three captioned face stretches; 14 beats in 40 s.

## My wording and stand-ins (listed to the user on delivery)

- **"200 ming"**: whisper's number, matching the 200–220 ming he names for ChatPlace in cldinst5 (see above).
- The Meta page is drawn: "developers.facebook.com", "Mening ilovam", buttons "Testing" (his word), "Sozlamalar", "Live". A real screenshot of the page he means would replace it.
- The Claude "Limit" card (logo, "Limit", percentage, bar) is drawn; the percentages are illustrative (88 → 4 % in the loop, 100 → 0 % for the first build).
- Claude's bubble "Mana shu tugmani bos:" + "Testing"; the camera counter; "Birinchi marta", "1 marta", "AI agent", "1-oy … 6-oy", "200 ming / oy".
- Claude (not ChatGPT) does the remote control, as in cldinst1's remote-control pages.

## Build notes

- `render.py` is cldinst1's frame code with three pages (`pa`, `pb`, `pc`), `fo_end` and three `Caption`s. New pieces: `meta_app` (the page drawn in its own units so the same function draws the browser page and every screenshot copy: `thumb` scales it into a card), `flight` (a copy on an arc into a target, fading as it lands), `limit_card` (small and big; blue until a quarter is left, then red), `cell` (a table cell that pops).
- The screenshot loop is a list of times, `LOOP`, with shrinking gaps; each entry drives a flash, a copy's flight, a cursor hop with a click and the counter. Retiming the acceleration means editing that list.
- `PUNCH` runs from when a page starts to leave until the next page has covered him, so the framing never jumps under a visible face.

## Delivery checks (2026-11-13)

- Two chunks in parallel (frames 0–598, 599–1197; 6.6 GB free, one sibling whisper running), joined with the concat demuxer: 1198 frames, 39.97 s, 3840×2160, 29.97 fps, bt709 tags. Both deliverables 1198 frames, AAC 48 kHz stereo, about 40 MB each; muxed without `-shortest`.
- Untouched frames (0–34 pass through) against the source on the raw Y plane: frames 0 and 20 at 45.9 / 45.2 dB, mean −1.05 level.
- The seam at frame 599 (20.0 s, on the punched face under the first caption): frame-to-frame mean differences 3.16 / **2.96** / 2.76, i.e. the seam is as smooth as its neighbours.
- `sfx.wav` peaks at −25.0 dB; the mix peaks at −0.1 dB (source 0.0 dB). `prev/final_sheet.jpg` is 20 frames from the delivered file.

## Sound

`sfx.py` (cldinst1's), 50 sounds: whooshes into and out of each page (−27 / −29) and under the two copy flights (−33, −34); a shutter click per screenshot (−26, −27; the first six loop shots −30 to −36, then none); the cursor's click (−25); pops on Claude, the Testing chip, the limit cards, the chips and ChatPlace (−30 / −31); a tick as the build completes (−28) and one per table cell (−33); key ticks under Claude's bubble (−34); the crumble (−28). The voice is not ducked.
