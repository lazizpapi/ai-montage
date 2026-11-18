# cldinst8: motion scenario (sam-styling, cldinst1 v2 pace)

Source: `sources/cld+inst/cld+inst8.mp4`, 3840×2160, 29.97 fps, 885 frames, 29.53 s, h264, AAC 48 kHz stereo. Same set and framing
as cldinst1 (head x 40–60 %, y 5–48 %; lamp shade right x 67–89 %; laptop lid lower right). One take, no cuts.

Words: `transcript.txt` (whisper large-v3, extra passes in `whisper_try2.txt` → corrected by hand → MMS_FA; unsure bits ranked with
`mms_rank.py`).

> Xoʻp, botga keladigan boʻlsak, bizning botimiz oʻzi toʻliq tayyor. Prosto siz Claude'ga yozasiz: "Mening botim tayyor, uni online
> qilishni qanaqa qilsa boʻladi?" deysiz. Bizning promptimizni berganligimiz sababli, prompt sizga qadam-baqadam oʻzi tushuntirib
> beradi, qanaqa online qilishingiz mumkin, nimalarni bosishingiz kerak. Agar siz nimadir qiyinchilik boʻladigan boʻlsa, Claude'ning
> oʻziga aytasiz: "Brauzer funksiyasidan foydalanib, [oʻzingiz oʻsha ishniyam bajara olasizmi]", oʻzi sizning kompyuteringizni
> bemalol boshqarib, oʻtib, online ham qilib beradi. Hech qanaqa muammosi boʻlmaydi.

The bracketed words (21.5–23.8) are unsure (MMS scores are flat) and never go on screen.

Continuity: part 6 introduced Railway (railway.com, sign-up with Google, the dashboard with "+ New Project"); part 7 has the Claude
tile, Claude's answer bubble and the cursor tagged "Claude". This part reuses them.

State: F = face, FO = face + object, D = dark page, C = caption on the face.

| # | Time | Lands on | State | Object | Motion |
|---|---|---|---|---|---|
| 1 | 1.38 / 2.50 | "botimiz" / "tayyor" | FO | the "AI agent" tile (bot glyph, Instagram badge) right of his head over the lamp; a blue tick lands on it, outline lit | pop; tick pops; leaves at 3.1 |
| 2 | 3.60 | "Claude'ga" | D | a Claude chat window rebuilt in Claude's dark theme: logo + "Claude", empty thread, composer "Claude'ga yozing…", coral send button | page opens, window pops |
| 3 | 3.94 | "yozasiz" | D | the composer focuses (blue edge, caret) | |
| 4 | 4.48–7.74 | "Mening botim tayyor … boʻladi" | D | his question types in the composer: "Mening botim tayyor. Uni online qilishni qanaqa qilsa boʻladi?" | typed at his pace |
| 5 | 7.80 | "deysiz" | D | send: the button presses, the message rises into the thread as his bubble | click; 0.45 s rise |
| 6 | 8.66 / 9.20 | "promptimizni" / "berganligimiz" | D | the "Prompt" file tile pops left of the window, then flies in and becomes an attachment card above his message | pop; 0.8 s flight |
| 7 | 10.64 | "prompt" | D | the attachment card lights blue | outline |
| 8 | 11.22–11.62 | "qa-dam-ba-qa-dam" | D | Claude's reply under it: Claude's logo, three step numbers | one chip per syllable |
| 9 | 11.98–14.2 | "tushuntirib beradi … online qilishingiz mumkin" | D | the three steps type: "railway.com saytiga kiring", "Yangi loyiha oching" + [+ New Project], "Botni ishga tushiring" + [Deploy] | typed in turn |
| 10 | 14.53 / 14.95 | "nimalarni" / "bosishingiz" | D | the two button chips get blue outlines | outline each |
| 11 | 15.62–18.0 | "Agar siz nimadir qiyinchilik boʻladigan boʻlsa" | C | face punched in 115 %, dimmed; caption, "qiyinchilik" blue | word by word |
| 12 | 18.09 | "Claude'ning" | D | the Claude tile, left | page opens, tile pops |
| 13 | 18.69 → 19.55–21.11 | "aytasiz" → "brauzer funksiyasidan foydalanib" | D | his message under the tile; it types his words "Brauzer funksiyasidan foydalanib…" | bubble pops; typing |
| 14 | 19.55 | "brauzer" | D | a browser on railway.com/dashboard (part 6's Railway dashboard: "Projects", "+ New Project") | pop |
| 15 | 20.49 | "foydalanib" | D | dotted line Claude → browser, dots run | draw, flow |
| 16 | 21.6–23.3 | "oʻzingiz oʻsha ishniyam bajara olasizmi" | D | the cursor tagged "Claude" crosses into the browser, clicks "+ New Project"; a menu ("Deploy from GitHub repo", "Empty project"); clicks the first; a service card "AI agent" appears, "Building…" | eased moves, clicks |
| 17 | 24.73 | "kompyuteringizni" | D | the browser shrinks into a monitor: bezel and stand around it (it is his computer) | 0.8 s |
| 18 | 25.51–26.25 | "bemalol boshqarib" | D | the tagged cursor clicks the service card; a log panel slides in, lines appear | click; rows |
| 19 | 27.57 / 27.91 | "online" / "qilib beradi" | D | the status flips "Building…" → "● Online" (blue), the card's outline lights | flip; outline |
| 20 | 28.40–end | "Hech qanaqa muammosi boʻlmaydi" | C | face; caption, "muammosi boʻlmaydi" blue, held to the last frame | word by word |

Pace: 20 beats in 29.5 s. Pages 3.48–15.62 and 18.0–28.40 (about 22.5 s, 76 %).

## Defaults (built with these; listed to the user)
- The Claude window, the steps, the menu, the service card and the logs are drawn, not screenshots. The steps are my wording,
  built from part 6 (railway.com, "+ New Project"); "Deploy from GitHub repo" and "Empty project" are Railway's own menu items.
- The prompt file is labelled "Prompt" / "prompt.md" (my name for it).
- His question is typed as he says it: "Mening botim tayyor. Uni online qilishni qanaqa qilsa boʻladi?"
- "Online" uses the series' blue for the live dot (Railway itself uses green).

## Words to confirm
- 28.75 "muammosi" (MMS prefers it over "muammo"); it is on screen.
- 21.5–23.8 the request to Claude after "foydalanib"; not on screen.
