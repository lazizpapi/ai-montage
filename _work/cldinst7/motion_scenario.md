# cldinst7: motion scenario (sam-styling, cldinst1 v2 pace)

Source: `sources/cld+inst/cld+inst7.mp4`, 3840×2160, 29.97 fps, 1198 frames, 39.97 s, h264, AAC 48 kHz stereo. Same set as cldinst1/2;
one take, no cuts; he sways and gestures more than in part 1. Starts on "Birinchi" (0.02) and ends after "shartmas" (39.87).

Words: `transcript.txt` (whisper large-v3 → corrected by hand → MMS_FA; doubtful words scored with `mms_score*.py`).

> Birinchi boʻlib, u oʻsha mana brauzerdagi mana shu page'ni koʻradi-yu, oʻziga rasmga tushirib oladi, qaysi tugmani bosish kerakligini qaytib sunʼiy intellektga beradi.
> Sunʼiy intellekt aytadi: mana shu tugmani bos, misol uchun Testing degan tugmani bos deydi, keyin mishkani olib kelib, oʻsha kursorini olib kelib, Testing'ni bosadi, yana qaytib skrinshot oladi.
> Va shu holatda sizning limitingiz bir tez ketib qoladi, juda ham tez ketadi.
> Shuning uchun aytib qoʻyaman, agar siz mana shunaqa bot yaratmoqchi boʻlganingizda, birinchi martasida bitta limitingiz toʻliq ketib qoladi,
> lekin bu oʻshanga arziydi, stoit, arziydi, sababi bir marta botni yasab olasiz va qaytib umuman pul toʻlashingiz kerak emas.
> Misol uchun ChatPlace'ga har oy 200 mingmi toʻlaydi, endi umuman boshqa pul toʻlashingiz shartmas.

State: F = face, D = dark page, C = caption on the face, FO = face + object.

| # | Time | Lands on | State | Object | Motion |
|---|---|---|---|---|---|
| 1 | 0.00–1.45 | "Birinchi boʻlib" | F | — | then face → page |
| 2 | 1.54–2.96 | "brauzerdagi" 1.54, "page'ni" 2.30 | D | a browser (developers.facebook.com) with a rebuilt Meta app page: Meta logo, "Mening ilovam", three buttons "Testing" · "Sozlamalar" · "Live", skeleton rows | window pops; page content on "page'ni" |
| 3 | 3.64–6.00 | "rasmga tushirib oladi" 3.88, "qaysi tugmani" 4.66 | D | screenshot: a white flash inside the browser, a copy of the page lifts out and shrinks to a card; a camera counter "1"; dashed boxes on its three buttons + a "?" | flash → shrink and move; boxes per button |
| 4 | 6.30–7.52 | "qaytib" 6.30, "sunʼiy intellektga" 6.58 | D | the Claude tile (as in cldinst1's remote-control pages) | the card flies into it along a dotted arc |
| 5 | 7.80–11.26 | "aytadi" 8.36, "mana shu tugmani bos" 8.74, "Testing" 10.06 | D | Claude's answer bubble: "Mana shu tugmani bos:" types, then a "Testing" button chip; the real "Testing" button in the browser gets a blue outline | Claude lights; typing; chip pops; outline draws |
| 6 | 11.64–14.35 | "mishkani olib kelib" 11.80, "kursorini olib kelib" 12.84, "bosadi" 13.96 | D | the cursor tagged "Claude" | leaves the tile, crosses to the button, clicks: the button fills blue |
| 7 | 14.71–15.87 | "yana qaytib skrinshot oladi" 15.14 | D | flash again; counter 1 → 2; a second card flies to Claude | |
| 8 | 16.16–19.49 | "Va shu holatda" 16.16, "limitingiz" 17.11, "tez ketib qoladi" 17.95, "juda ham tez ketadi" 18.65 | D | the loop again and again, faster each time (flash, card to Claude, cursor clicks); the counter races; a Claude "Limit" meter under the tile drains 64 % → 4 %, red under 25 % | accelerating repeat; meter pops on "limitingiz" and drains |
| 9 | 19.6–23.0 | "Shuning uchun aytib qoʻyaman" 20.31 | C | face punched in; caption "Shuning uchun **aytib qoʻyaman**" | word by word |
| 10 | 23.05–28.35 | "bot yaratmoqchi" 23.05, "birinchi martasida" 24.73, "bitta limitingiz" 26.27, "toʻliq ketib qoladi" 27.09 | D | a dashed "AI agent" tile (the bot, Instagram badge) being built: parts fly in, a progress bar; a "1-marta" chip; a big Limit card 100 % → 0 % feeding the bot through a dotted line; the bot becomes solid and lights as the limit hits 0 | pop; parts; chip; counter runs down; dots flow |
| 11 | 28.35–30.65 | "Lekin bu oʻshanga arziydi" 28.27–28.99 | C | face punched in; caption "Lekin bu oʻshanga **arziydi**" | word by word |
| 12 | 30.69–34.53 | "bir marta" 31.43, "botni yasab olasiz" 31.91, "qaytib umuman pul toʻlashingiz kerak emas" 33.01–34.53 | D | a table over six months: row 1, the AI agent (built once, "1 marta") and a blue "0" in every month | chip; tile; month headers; the 0s pop left to right |
| 13 | 35.35–37.75 | "ChatPlace'ga" 35.81, "har oy 200 ming" 36.33–37.13 | D | row 2: the ChatPlace tile; "200 ming" in every month | tile; cells pop left to right |
| 14 | 37.75–end | "endi umuman boshqa pul toʻlashingiz shartmas" 37.93–39.87 | FO + C | face; ChatPlace tile with a "200 ming / oy" pill left of his head; caption "Endi umuman boshqa pul toʻlashingiz **shartmas**", held to the end | price struck red on "pul", tile greys on "toʻlashingiz", crumbles on "shartmas" |

Pace: 14 beats in 40 s. Pages 1.54–19.6, 23.05–28.35, 30.69–37.75 (about 30 s, 75 %).

## Defaults, no new sources needed
- **"200 ming" (to confirm):** whisper hears "200" in four runs; MMS slightly prefers "yuz" (100). It goes on screen, so it is listed on delivery.
- The Meta page (title "Mening ilovam", buttons "Testing" / "Sozlamalar" / "Live", URL developers.facebook.com) and the Claude limit meter are drawn, not screenshots.
- "bitta limitingiz" (MMS: "bitta" well above "besh soatlik"): the meter is just "Limit", no hours named.
- The month table ("1-oy" … "6-oy"), "1 marta", "AI agent", "200 ming / oy" are my labels.
