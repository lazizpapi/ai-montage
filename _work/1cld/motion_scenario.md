# 1cld: Claude course, lesson 1 intro — montage plan (scenario)

**Source:** `sources/Claude-Course/1cld.mp4`: 3840×2160, 29.97 fps, 2045 frames, 68.23 s, voice peak −1.4 dB. New room (blue light, brick wall, poster, lamp right, orange monitor left, black laptop low centre). Jump cuts at **18.49, 39.47, 49.18**. Head + sway x ≈ 1500–2450, top y ≈ 270, chin ≈ 1050. Free zones: right of the head over the lamp/brick (x 2550–3700), left over the plant/monitor (x 150–1400).

**Transcript:** whisper large-v3 (Gemini key dead) → corrected by hand (`make_text.py`) → MMS (`transcript.txt`). Unsure words, none on screen: "sferangizda" 3.7, "arxitektor boʻlasizmi" 10.8, "agar savol qoʻysangiz" 21.6, "lyuboy" 44.4, "shuni gaplashaylik" 52.7, "birinchi boʻlib chiqardi" 61.8.

## Look: clusag's ("Claude's own world")

- Page: claude.ai cream `(245, 244, 237)`, ink `#141413`, Claude orange `#D97757` the only accent, red = "wrong / not", green ✓. Source Serif 4 for headings and big numbers, Inter for UI. No glow, no gradients.
- Cards over his face: cream `(250, 249, 245)`, hairline, soft shadow, Claude logo + serif heading.
- Motion (clusag / 90sec): one soft entrance (fade + 50 px rise + 0.95 → 1, ease-out 0.7 s, no overshoot), soft exits; his video **shrinks into a rounded window and dissolves into the page (0.78 s)** and **opens back out of one (0.55 s)**, timed so the face comes back exactly on his jump cuts; scenes inside a B-roll drift/push into each other (0.6 s).
- The counted, literal thing (the user's favourite): tiles that land one per name, ✓ in a wave, steps that tick, a count chip.
- Code: `../clusag_kit/kit.py` imported as clusag5 does (page, cards, pills, chips, Lucide icons, cursor, composer, thread, tick/badge, ring burst, chapter number, push_scenes), plus clusag2's race lanes.
- ~50 s of 68 s is B-roll (**≈ 73 %**), like clusag. Every face stretch carries one small object, never nothing.

## Timeline

| Time | His words | What's on screen |
|---|---|---|
| **F0** 0.00–1.26 | "Hammaga assalomu alaykum" | plain (greetings stay plain) |
| **F1** 1.26–5.95 | "bu kursda siz Claude … oʻzingizning sferangizda toʻgʻri ishlatishni oʻrganib olasiz" | right of the head: a cream course card rises on "kursda" (small orange "KURS" label); the Claude logo + serif "Claude" land on "Claude"; a dashed slot "Sizning sohangiz" (user icon) on "sferangizda"; green ✓ on the slot on "toʻgʻri ishlatishni" |
| **B1** 5.95–18.49 | professions roll call | his video shrinks into a window and the page comes up. One tile per name, each landing on its word: **Vrach** (stethoscope) 6.72, **Oʻqituvchi** (graduation cap) 7.72, **Targetolog** (target) 8.28, **SMMchik** (Instagram) 9.00. "umuman farqi yoʻq" 9.62: "=" pops between the tiles and they line up level, a "Farqi yoʻq" pill. **Arxitektor** (ruler) 10.78. "har qanaqa sohada" 11.78: the row pulls back into a grid, ~12 dim tiles fill in a wave (Dizayner, Dasturchi, Sotuvchi, Oshpaz, …) + "har qanday soha" chip. "kurs davomida oʻqib chiqib" 13.10: a "Claude kursi" progress bar slides under the grid and fills. "Claude'ni" 15.18: the Claude logo lands big in the middle, the grid parts round it. "sohangizda" 16.08: lines draw from Claude to every tile, dots run along them. "toʻgʻri ishlatishni" 16.60: ✓ on every tile in a wave. Window opens back to his face on the cut at 18.49 |
| **F2** 18.49–22.70 | "Nima uchun aynan bu kurs faqat Claude … deb siz agar savol qoʻysangiz" | left of the head: a question card "Nima uchun aynan Claude?" builds word by word (Claude logo on "Claude"), an orange "?" wobbles on "savol" |
| **B2a** 22.70–29.30 | "sababi … Claude chiqaradigan … modellari bugungi kundagi eng zoʻr va top modellardan biri" | window-in on "sababi". The Claude logo on "Claude"; on "modellari" three model cards slide out of it (Opus, Sonnet, Haiku, in claude.ai's picker style); on "bugungi kundagi" the page pulls back to a "Bugungi top modellar" shelf as the other logos land beside them (ChatGPT, Gemini, Grok, DeepSeek); orange ring on Claude on "eng zoʻr", a "Top" crown stamps on "top", ✓ on "biri". No scores or numbers |
| **B2b** 29.30–35.55 | "Va uning agentlik qismi, yaʼni sizga assistent boʻlish yoki agent boʻlib sizga yordam berish qismi, juda ham zoʻr ishlaydi" | drift to the claude.ai page (rail, composer). An "Agent" chip on "agentlik"; on "assistent" a task types and sends (*"Shu haftalik hisobotni tayyorla"*, my wording) and Claude answers as a chat (skeleton lines); on "agent boʻlib" the answer turns into an agent run: step rows ● → ✓ one by one on "yordam berish" (*Fayllarni oʻqidi · Jadval tuzdi · Hisobot yozdi*, my wording), a "3 / 3" count; green "Bajarildi ✓" on "zoʻr ishlaydi" |
| **B2c** 35.55–39.47 | "chem boshqa sunʼiy intellektlar, misol uchun ChatGPT yoki Gemini'ga qaraganda" | push to the race (clusag2's lanes): Claude, ChatGPT, Gemini get the same 4-step task; each logo rings on its name; Claude's steps tick to 4 / 4 ✓ while the other two are still on 2 / 4 and 3 / 4 with spinners; on "qaraganda" Claude's lane gets the ✓ badge, the others dim. Window opens back on the cut at 39.47 |
| **F3** 39.47–43.15 | "Va Claude … bu prosto oddiy chat qiladigan sunʼiy intellekt emas" | left: an "Oddiy chat" pill (message icon) on "oddiy chat", struck red on "emas" |
| **B3** 43.15–49.18 | "biz uni qanaqa qilib lyuboy sohangizga toʻgʻri keladigan darajaga keltirishni mana shu kurs davomida oʻrganib chiqamiz" | the struck pill flies into the page and becomes the bottom rung of a ladder: Oddiy chat → Assistent → Agent → **Sizning sohangiz** (the B1 profession tiles come back fanned on the top rung, on "sohangizga"); on "darajaga keltirishni" the Claude tile climbs rung by rung, ✓ on each; on "kurs davomida" the "Claude kursi" bar from B1 fills under it; ✓ on "oʻrganib chiqamiz". Back to his face on the cut at 49.18 |
| **F4** 49.18–53.75 | "Xoʻp, keling, oʻzi Claude … nima va uni siz qanaqa qilib ishlatishingiz mumkin, shuni gaplashaylik" | left: a cream card with two questions on their words: **"Claude nima?"** (logo on "Claude", line on "nima") and **"Qanday ishlatiladi?"** on "ishlatishingiz" |
| **B4a** 53.75–57.70 | "Claude … bu Anthropic tomonidan chiqarilgan sunʼiy intellekt modeli" | window-in. The Claude spark big; the **Anthropic** wordmark lands on "Anthropic"; an arrow draws from it to Claude on "tomonidan chiqarilgan" and the Claude card comes out of Anthropic's box; an "AI model" tag on "modeli" |
| **B4b** 57.70–62.60 | "bu ChatGPT, Gemini'dan keyin chiqqan … uni Anthropic … chiqardi" | a release line: ChatGPT lands on "ChatGPT", Gemini on "Gemini'dan", Claude slides into the third slot on "keyin chiqqan" — the order as he says it, no years; the Anthropic link pulses on "Anthropic" |
| **B4c** 62.60–68.23 | "va Claude … siz uch xil yoʻl yordamida ishlatsangiz boʻladi" | chapter-page move: a big serif **3** lands on "uch" (65.95) and glides left, "xil yoʻl" builds beside it; three dashed slots **1 · 2 · 3** pop on "yordamida … boʻladi", each with a "?" and the Claude spark; **held to the end** so the next clip can fill them |

## Sound (clusag recipe, `render.SFX`)

About 50 sounds, all under the voice (loudest ≈ −25 dB): swish on every window move and push, a tick per tile and per agent step, pop on arrivals, thump on the big "3" and the red strike, click on Send, ding per ✓. Voice untouched.

## What we need

| Item | Status |
|---|---|
| Claude, ChatGPT, Gemini, Grok, DeepSeek logos | have (`_work/clusag5/assets/claude.png`, `logos/`) |
| Profession icons (stethoscope, graduation cap, target, Instagram, ruler, paintbrush, laptop, store, …) | have: Lucide line icons already in `_work/clusag5/src/lucide/` |
| Fonts (Source Serif 4, Inter) | have (`_work/clusag5/fonts/`) |
| **Anthropic logo** | **missing.** Default: the "ANTHROPIC" wordmark typeset as a stand-in, swapped when `logos/anthropic.png` arrives |
| The 3 ways (B4c) | not said in this clip. Default: dashed "?" slots |

## Defaults (change any)

1. Output: `output/cld/1cld_montage.mp4` + `1cld_montage_no-sfx.mp4` (new series folder "cld").
2. End held on the "3 xil yoʻl" page, not back to his face.
3. Model cards: Opus · Sonnet · Haiku, no version numbers; the "top models" shelf has no scores.
4. B4b shows ChatGPT → Gemini → Claude in the order he says, without years (Claude actually launched in March 2023, before Gemini).
5. My wording on screen: "KURS", "Sizning sohangiz", "Farqi yoʻq", "har qanday soha", "Claude kursi", "Nima uchun aynan Claude?", "Bugungi top modellar", "Top", the agent task + step names, "Bajarildi", "Oddiy chat", "Assistent / Agent", "Claude nima?", "Qanday ishlatiladi?", "AI model", "xil yoʻl".

## Build steps

`render.py` on the clusag kit → preview sheet of ~12 key times (checked at full size) → full render in 4 chunks (`render.py full OUT f0 f1`, through `_work/render_queue.py` if other renders are running) → `sfx.py` → two muxes → `files/1cld_montage_notes.md` + INDEX/STYLE rows.

**Change after v1 (user, 2026-11-18):** the last page shows **4** ways (four "?" slots), not the 3 he says.
