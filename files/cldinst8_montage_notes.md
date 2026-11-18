# cldinst8: putting the bot online with Claude (2026-11-13)

Part 8 of the **cldinst** series, in **sam-styling** at cldinst1 v2's pace. Start from `files/cldinst1_learnings.md` for the method.
It follows part 6 (Railway hosting: railway.com, sign-up with Google, the dashboard) and part 7 (Claude works the browser itself and
eats the limit), and reuses their objects.

**Brief (dictated):** "go with this now @sources/cld+inst/cld+inst8.mp4" (after cldinst4 in the same session; the brief there was
"every style as this first one … using /sam-styling and tell me if u need sources"). Built with defaults and delivered as v1.

**Files:** source `sources/cld+inst/cld+inst8.mp4` (3840×2160, 29.97 fps, h264, 885 frames, 29.53 s, one take, no cuts). Pipeline in
`_work/cldinst8/`: `sam.py` (cldinst1's kit), `render.py`, `sfx.py`, `make_text.py` → `text.json`, `align_mms.py` → `transcript.txt`,
`whisper_local.py`, `whisper_try2.py` (a few passes per stretch), `mms_rank.py`, `motion_scenario.md`. Railway's logo, Google's G and
Inter come from `_work/cldinst6/`. Renders: `output/cldinst/cldinst8_montage.mp4`, `cldinst8_montage_no-sfx.mp4`.

**Frame:** as cldinst1 (head x 40–60 %, y 5–48 %; lamp shade right; laptop lid lower right).

## Transcript

> Xoʻp, botga keladigan boʻlsak, bizning botimiz oʻzi toʻliq tayyor. Prosto siz Claude'ga yozasiz: "Mening botim tayyor, uni online
> qilishni qanaqa qilsa boʻladi?" deysiz. Bizning promptimizni berganligimiz sababli, prompt sizga qadam-baqadam oʻzi tushuntirib
> beradi, qanaqa online qilishingiz mumkin, nimalarni bosishingiz kerak. Agar siz nimadir qiyinchilik boʻladigan boʻlsa, Claude'ning
> oʻziga aytasiz: "Brauzer funksiyasidan foydalanib, [oʻzingiz oʻsha ishniyam bajara olasizmi]", oʻzi sizning kompyuteringizni bemalol
> boshqarib, oʻtib, online ham qilib beradi. Hech qanaqa muammosi boʻlmaydi.

Whisper large-v3 (CPU) plus three prompts and two languages per third of the clip (`whisper_try2.txt`); the Russian / Kazakh-script
passes gave "клоуд үзге тасыз" = "Claude'ning oʻziga aytasiz". `mms_rank.py`: "Agar siz nimadir…" clearly above "sizga" / "sizda";
"muammosi boʻlmaydi" above "muammo boʻlmaydi" (on screen, listed for the user); 21.5–23.8 flat, so not on screen.

## Timeline

| Time | Words | What happens |
|---|---|---|
| 0.00–3.48 | "… bizning botimiz oʻzi toʻliq tayyor" | face, dimmed 22 %: the "AI agent" tile (bot glyph, Instagram badge) right of his head over the lamp on "botimiz"; a blue tick and outline on "tayyor"; it leaves on "Prosto" |
| 3.48–7.80 | "Prosto siz Claude'ga yozasiz: Mening botim tayyor … deysiz" | dark page: Claude's chat rebuilt in Claude's dark theme (logo + "Claude", composer "Claude'ga yozing…", coral send button) on "Claude'ga"; the composer focuses on "yozasiz"; his question types at his pace; sent on "deysiz", it rises into the thread |
| 8.66–10.64 | "Bizning promptimizni berganligimiz … prompt" | the "Prompt" file tile pops left of the window, flies in on "berganligimiz" and becomes an attachment card (prompt.md) above his message; it lights blue on "prompt" |
| 11.22–15.62 | "qadam-baqadam … tushuntirib beradi … nimalarni bosishingiz kerak" | Claude's answer: logo, step numbers 1 · 2 · 3 on the syllables, then "railway.com saytiga kiring", "Yangi loyiha oching" [+ New Project], "Botni ishga tushiring" [Deploy] type in turn; the two buttons light on "nimalarni" / "bosishingiz" |
| 15.62–18.00 | "Agar siz nimadir qiyinchilik boʻladigan boʻlsa" | face punched in 115 %, dimmed; caption, "qiyinchilik" blue |
| 18.00–21.11 | "Claude'ning oʻziga aytasiz, brauzer funksiyasidan foydalanib" | the Claude tile (left) on "Claude'ning"; his message under it on "aytasiz", typing "Brauzer funksiyasidan foydalanib…"; a browser on railway.com/dashboard (part 6's dashboard) on "brauzer"; dotted line Claude → browser on "foydalanib" |
| 21.50–23.50 | (unclear) | the cursor tagged "Claude" crosses into the browser, clicks "+ New Project", then "Deploy from GitHub repo" in Railway's menu; a service card "AI agent / instagram-bot" with "Building…" |
| 24.73 | "kompyuteringizni" | the browser shrinks into a monitor (bezel and stand): it is his computer |
| 25.85–27.15 | "bemalol boshqarib, oʻtib" | the tagged cursor clicks the card; "Deploy logs" slides in, four lines appear |
| 27.57 / 27.91 | "online" / "qilib beradi" | "Building…" → "● Online" (blue, as the series' accent; Railway uses green); the card's outline lights |
| 28.40–end | "Hech qanaqa muammosi boʻlmaydi" | face; caption, "muammosi boʻlmaydi" blue, held to the last frame |

Two pages, about 22.5 s of 29.5 (76 %); 20 beats.

## My wording and stand-ins (listed to the user on delivery)

- The three steps ("railway.com saytiga kiring", "Yangi loyiha oching", "Botni ishga tushiring") and the buttons "+ New Project",
  "Deploy"; Railway's menu ("What can we help with?", "Deploy from GitHub repo", "Empty project"); the service name "instagram-bot";
  the log lines; "Claude'ga yozing…"; the file name "prompt.md".
- His question on screen is his own words: "Mening botim tayyor. Uni online qilishni qanaqa qilsa boʻladi?"; his message to Claude
  stops at the last sure words, "Brauzer funksiyasidan foydalanib…".

## Sound

`sfx.py`, 101 sounds: whooshes into and out of both pages (−27 / −29), on the prompt's flight and on the monitor (−32 / −33); pops on
arrivals (−30 / −31); clicks on send and the three cursor clicks (−27 / −28); ticks on the step numbers, the lit buttons, the
"Online" flip and the log lines; key ticks under every typed line (−34 / −36). Peak −27 dB.

## Delivery checks (2026-11-13)

- Two chunks in parallel (frames 0–442, 443–884), joined with the concat demuxer: 885 frames, 29.53 s, 3840×2160, 29.97 fps, bt709
  tags, 33.5 MB each. Muxed without `-shortest`. The mix peaks at 0.0 dB like the source voice.
- Untouched frame 20 against the source on the Y plane: 45.4 dB, mean −1.0 level. Seam 442 → 443: 0.05 level.
- Final sheet from the delivered file: `_work/cldinst8/prev/final_sheet.jpg` (one frame a second).

## Open

- "muammosi" (28.75) is on screen; MMS prefers it to "muammo" but it was not confirmed by ear.
- The steps, the menu, the service name and the logs are my wording (above).
- `INDEX.md` / `STYLE.md` rows not added yet: parts 5–7 were being built in parallel sessions.
