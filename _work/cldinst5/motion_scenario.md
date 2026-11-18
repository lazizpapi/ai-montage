# cldinst5: motion scenario (sam-styling, cldinst1 v2 pace)

Source: `sources/cld+inst/cld+inst5.mp4`, 3840×2160, 29.97 fps, 634 frames, 21.15 s, h264, AAC 48 kHz stereo.
Same set and framing as cldinst1 (speaker centred, plant left, white floor lamp right, laptop lid lower right). One take, no cuts.
It opens on a new sentence ("Bu nima degani?") and ends at the last syllable of "akkauntdan" (cut tight).

Words: `transcript.txt` (whisper large-v3 → hand → MMS_FA). Doubtful words checked with `mms_score.py`, `mms_score2.py` and
whisper on short windows (`whisper_win.py`, output in this conversation): see "Words to confirm".

> Bu nima degani? Agar sizning akkauntingizda ChatPlace, ManyChat shunaqa oldin ishlatgan boʻlsangiz, sizning u Instagram
> akkauntingizga ulangan boʻlib qoladi.
> Misol uchun, men oʻzim toʻrt-besh oydan beri ChatPlace'dan foydalanib, unga oyiga 220 mingmi toʻlardim, 200 mingmi, adashmasam.
> Va endi men bu OpenReply'dan tekin foydalanmoqchi boʻlsam, men u yerdan ChatPlace'ni birinchi chiqarib yuborishim kerak,
> oʻchirib qoʻyishim kerak Instagram akkauntdan.

**The idea, as three pictures:** (A) the old tools stay plugged into the account → (B) what that cost him → (A again) the new
free one can only come in once ChatPlace is pulled out. Page A comes back as page C ("return to the map").

State: F = face, CAP = face + caption, FO = face + overlay, D = dark page.

| # | Time | Lands on | State | Object | Motion |
|---|---|---|---|---|---|
| 1 | 0.00–1.05 | "Bu nima degani?" | CAP | face punched in 115 %, dimmed; caption "Bu **nima degani?**" | word by word (0.16 / 0.30 / 0.46); line leaves 0.9 |
| 2 | 1.05 | — | D | face → page (blur-push, v2 timings) | |
| 3 | 1.42 | "akkauntingizda" | D | **page A**: his Instagram header (xondamir.ai ✔, 48 / 17,1K / 17), top centre | pop |
| 4 | 2.04 | "ChatPlace" | D | ChatPlace tile, lower left, name under | pop |
| 5 | 2.72 | "ManyChat" | D | ManyChat tile, lower right | pop |
| 6 | 3.70 | "oldin ishlatgan" | D | dotted lines from both tiles up into the account, dots running (they were in use) | lines draw, dots flow |
| 7 | 5.15 | "Instagram akkauntingizga" | D | Instagram badge lands on the header | pop |
| 8 | 6.05 | "ulangan" | D | both lines turn solid blue; a small "Ulangan" pill with a link glyph sits on each line | restyle, pills pop |
| 9 | 6.60 | "boʻlib qoladi" | D | both tiles get the blue outline; hold | outline draws; page lifts 6.95–7.3 |
| 10 | 7.3–8.4 | "Misol uchun, men oʻzim" | F | — | face clears (1.1 s, under the 2 s limit) |
| 11 | 8.40 | "toʻrt-besh oydan beri" | FO | left of the head (over the plant, dark behind): a glass card with "**4–5** oydan beri" and five month pips, four solid, the fifth dashed | card pops; pips fill one by one; face dims 22 % |
| 12 | 9.70 | "ChatPlace'dan foydalanib" | FO | the card grows upward: ChatPlace tile + "ChatPlace" + grey "Oylik obuna" as its header | 0.85 s grow; tile pops |
| 13 | 11.20 | "oyiga" | FO | the card grows downward: grey "Oyiga" label | grow |
| 14 | 11.80 | "220 mingmi" | FO | big blue "220 ming" + grey "soʻm", counting up | counter 0.7 s |
| 15 | 12.70 | "toʻlardim" | FO | the five month pips flash blue one after another (paid each month) | 0.08 s stagger |
| 16 | 13.15 | "200 mingmi, adashmasam" | FO | "200–" slides in: "**200–220 ming** soʻm" (both numbers he said) | slide, the line re-centres once |
| 17 | 14.20 | "Va endi" | F → D | card leaves by blur; face → page | |
| 18 | 15.30 | "OpenReply'dan" | D | **page C** = page A's diagram again (header, two tiles, blue links), shifted right; at left the **OpenReply** tile, name under | page opens on it; tile pops |
| 19 | 16.30 | "tekin" | D | blue pill "**0 soʻm** · tekin" under OpenReply | pop |
| 20 | 16.60 | "foydalanmoqchi boʻlsam" | D | a dashed line from OpenReply toward the account draws and stops short of it (no way in yet) | draw 0.6 s, holds |
| 21 | 18.25 | "ChatPlace'ni" | D | ChatPlace lit (blue outline); ManyChat and its link dim and blur | |
| 22 | 18.70 | "birinchi" | D | number chip "1" beside ChatPlace | pop |
| 23 | 18.95 | "chiqarib yuborishim" | D | his plain cursor clicks ChatPlace's "Ulangan" pill; the link line breaks in the middle | click; line splits and retracts |
| 24 | 19.65 | "oʻchirib qoʻyishim" | D | ChatPlace greys and crumbles (the series' crumble) | grey 10 fr, fall 15 fr |
| 25 | 20.40 | "Instagram akkauntdan" | D | the Instagram badge on the header lights blue; the OpenReply line is still waiting at the edge | pulse; page holds to the last frame |

Pace: 25 beats in 21.2 s (one every 0.85 s). Pages 1.05–7.3 and 14.2–21.15 (about 63 %), card beside the face 8.4–14.2,
caption 0–1.05. No face-only stretch over 2 s.

Beat 23 note: no new wording; the link breaking is the picture of "chiqarib yuborish", the crumble of "oʻchirib qoʻyish".

## Sound (sfx.py, cldinst1's recipes)
Whoosh in (1.05, −27) and out (6.95, −29); pops on the header, both tiles, the badge (−30); two soft ticks as the links turn
solid (−32); a small whoosh on the card (8.40, −33); pop on ChatPlace (−30); five pip ticks (−34); counter ticks under 220 (−34);
pop on "200–" (−31); whoosh out/in at 14.2 / 14.55 (−29 / −27); pop on OpenReply and "0 soʻm" (−30); click (18.95, −26);
snap on the break (−31); crumble (19.65, −28). Voice not ducked.

## Defaults (built with these unless the user says otherwise)
- **OpenReply** is shown as a dark tile with the series' bot glyph and the name "OpenReply" under it, until a logo arrives.
- The account in pages A and C is his real header from `creatives/insta-xondamir-profile.png` (as in cldinst1–4), also for
  "sizning akkauntingiz".
- The price is shown as he says it, hedged: "Oyiga **200–220 ming** soʻm" under "ChatPlace · Oylik obuna".
- "Ulangan", "Oylik obuna", "Oyiga", "0 soʻm · tekin", "4–5 oydan beri": my labels, all from his words.

## Words to confirm
- 15.2–16.3 "OpenReply": every whisper pass hears "open reply"; spelling and what it is need the user.
- 11.8 / 13.2: whisper "ikki yuz yigirma mingmi ... ikki yuz mingmi" (220k / 200k); MMS cannot separate the numbers well.
- 0.0 "Bu nima degani?": whisper on the window and MMS agree; it goes on screen as the caption.
- 8.45 "toʻrt-besh" (whisper "tor bir shoydan"); on screen as "4–5".
