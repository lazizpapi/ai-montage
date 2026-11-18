# 1cld: Claude course, lesson 1 intro (2026-11-18)

**Brief (dictated):** "make this video and make plans of how we're gonna do the montage; the styling I want is like claude-usage motions; first just make the plan and what we need, then make the montage." The plan (`_work/1cld/motion_scenario.md`) went out with defaults; the user answered by sending the Anthropic logo (the only missing asset), and the clip was built with every default.

**Files:** source `sources/Claude-Course/1cld.mp4` (3840×2160, 29.97 fps, h264, 2045 frames, 68.23 s, voice peak −1.4 dB). A **new room**: blue light, white brick, poster, white lamp right, orange monitor + plant left, a black laptop low centre; grey quarter-zip, glasses. Jump cuts at **18.49, 39.47, 49.18** (scdet; subtle position jumps at sentence ends). Head + sway x ≈ 1500–2450, top y ≈ 270, chin ≈ 1050. Pipeline `_work/1cld/`: `prep.py`, `render.py` (on `../clusag_kit/kit.py`, imported as clusag5 does), `sfx.py` (clusag5's), `make_text.py` → `text.json` → `align_mms.py` → `transcript.txt`, `whisper_segments.py` / `whisper_prompted.py`, `motion_scenario.md`. Renders in `output/cld/`: `1cld_montage.mp4`, `1cld_montage_no-sfx.mp4`.

**Transcript:** Gemini key still dead → whisper large-v3 on GPU twice (no prompt: Cyrillic-ish but complete; with the neutral Uzbek Latin prompt: Latin, but it swallowed 0–30 s into the prompt text), corrected by hand, then MMS. Unsure words, none on screen: "sferangizda" (3.7), "Xohlaysiz" (6.2), "arxitektor boʻlasizmi" (10.8), "agar savol qoʻysangiz" (21.6), "lyuboy" (44.4), "shuni gaplashaylik" (52.7), "birinchi boʻlib chiqardi" (61.8). He says Claude came out after ChatGPT **and Gemini**; Claude actually launched in March 2023, before Gemini, so the line shows his order without years.

## Look (clusag's, in a new room)

- The clusag kit as it is: page `(245, 244, 237)`, cream cards with hairline + soft shadow, ink `#141413`, Claude orange the only accent, green ✓, red for "not"; Source Serif 4 headings and big numbers, Inter UI.
- Motion: one soft entrance (`enter`: fade + 50 px rise + 0.95 → 1, ease-out quart), his video shrinking into a rounded window and dissolving into the page (0.78 s) and opening back out of one (0.55 s) **ending exactly on his jump cuts**, `push_scenes` (0.6 s) between scenes inside a B-roll.
- AI logos as one matched set: cl1's squircles (`ic_claude`, `ic_chatgpt`, `ic_gemini`, `ic_grok`, `ic_deepseek`); Claude's own orange tile (`claude.png`) as the hero mark.
- **The Anthropic mark** (`logos/anthropic.png`, from the user: 512 px, ink A\ on opaque cream): `prep.py` turns its ink coverage into an alpha mask through a ×6 bicubic upscale + a narrow threshold + 2× box down → `assets/anthropic.png` (844×600, sharp at 4K). Drawn without a shadow.
- Professions are Lucide line icons on white tiles (no assets needed): stethoscope, graduation cap, target, Instagram, ruler + ten more fields.
- ~50 s of 68 s is B-roll (≈ 73 %); each face stretch carries one small object.

## Timeline

| Time | Word | What happens |
|---|---|---|
| 0–1.40 | "Hammaga assalomu alaykum" | plain |
| 1.40–6.68 | "bu kursda … Claude … sferangizda … toʻgʻri ishlatishni" | right of the head: cream course card ("K U R S"), Claude tile + serif "Claude" on "Claude"; the card grows and a dashed "Sizning sohangiz" slot lands on "sferangizda", turns green with ✓ on "toʻgʻri" |
| 5.90–18.49 | B1 | window-in; a white tile per profession on its word (Vrach 6.72, Oʻqituvchi 7.72, Targetolog 8.28, SMMchik 9.00); orange "=" between them on "farqi", ink "Farqi yoʻq" pill on "yoʻq"; Arxitektor 10.78 (+ its "="); on "har qanaqa sohada" the row glides into a ring of 15 (equal arc-length slots on an ellipse) as ten dim fields fill in; "Claude kursi" bar slides in on "kurs" and fills through "oʻqib chiqib"; Claude lands in the middle on "Claude'ni"; lines draw out to every tile with dots running on "sohangizda"; ✓ in a wave on "toʻgʻri ishlatishni". Opens back on the cut |
| 18.54–24.18 | "Nima uchun aynan … Claude … savol" | left: question card ("Savol"), "Nima uchun / aynan Claude?" word by word (Claude in orange), an orange "?" disc wobbles in on "savol" |
| 23.40–29.30 | B2a | window-in; Claude tile + "Claude" on "Claude"; a "Claude modellari" menu (Opus · Sonnet · Haiku) slides out of it on "modellari"; push on "bugungi kundagi" to "Bugungi top modellar": ChatGPT, Gemini, **Claude**, Grok, DeepSeek on a shelf; Claude rises with an orange ring on "eng zoʻr" (the others dim to 70 %), a crown stamps on "top", ✓ on "biri" |
| 29.30–35.53 | B2b | push to claude.ai (rail, composer), drawn 1.22× about (CX, 1080): "Agent" chip on "agentlik"; *"Shu haftalik hisobotni tayyorla"* types and sends on "assistent"; Claude's skeleton reply on "boʻlish" becomes an "Agent" panel on "agent boʻlib": three steps with spinners, ✓ on "yordam / berish / qismi", "3 / 3"; green "Bajarildi" on "zoʻr" |
| 35.53–39.47 | B2c | push to the race: Claude, ChatGPT, Gemini lanes with the same four steps; Claude 4 / 4 by 37.25 (lane turns green, ✓ badge), ChatGPT stuck at 2 / 4, Gemini at 3 / 4 with spinners; each logo rings on its name; the two dim on "qaraganda". Opens back on the cut |
| 40.95–43.93 | "oddiy chat … emas" | right: "Oddiy chat" chip, struck red on "emas", dims |
| 43.15–49.18 | B3 | window-in; four steps rise (Oddiy chat · Assistent · Agent · Sizning sohangiz); Claude stands on the first; the top step lights peach on "sohangizga" and the five B1 icons line up on it; Claude hops up on "darajaga keltirishni" (✓ on each step it leaves); the course bar fills on "kurs davomida", ✓ on "oʻrganib chiqamiz". Opens back on the cut |
| 49.81–54.18 | "Claude … nima … ishlatishingiz" | left: "Claude nima?" ("Claude" with the logo, "nima?" on its word), "Qanday ishlatiladi?" under a hairline |
| 53.40–62.75 | B4a–b | window-in; Claude tile lands in the middle on "Claude", moves right as the Anthropic A\ + "Anthropic" land left on "Anthropic"; an orange arrow draws between them on "tomonidan chiqarilgan"; "Sunʼiy intellekt modeli" chip on "modeli". On "bu" they leave; a line draws with three dashed slots; ChatGPT on "ChatGPT", Gemini on "Gemini'dan", Claude (orange ring) on "keyin chiqqan"; an "Anthropic" chip with the mark under Claude on "Anthropic" |
| 62.75–68.23 | B4c | push; Claude lands in the middle on "Claude", moves up-left in the pause before "uch"; a serif **4** lands at 1500 px on "uch" and glides left to 1150 px on "xil"; "Claude'ni ishlatishning" (orange) + "xil yoʻli" (serif 220); four dashed slots 1 · 2 · 3 · 4 with "?" on "yordamida". **Held to the end** for the next clip. **4, not 3, by the user's call** after v1 (he says "uch"; `N_WAYS` in `render.py`) |

## Placeholders and my wording (not his)

"K U R S", "Sizning sohangiz", "Farqi yoʻq" (his "farqi yoʻq"), the ten extra fields (Dizayner, Dasturchi, Sotuvchi, Fotograf, Usta, Sartarosh, Marketolog, Rassom, Muhandis, Tadbirkor), "Claude kursi", "Savol", "Claude modellari" + Opus / Sonnet / Haiku (no versions), "Bugungi top modellar", the crown, "Agent", the task *"Shu haftalik hisobotni tayyorla"* and its steps (Fayllarni oʻqidi · Jadval tuzdi · Hisobot yozdi), "Bajarildi", the race steps (Oʻqish · Jadval · Hisobot · Yuborish) and the scores 4 / 2 / 3 of 4, "Oddiy chat", "Assistent / Agent", "Claude nima?", "Qanday ishlatiladi?", "Sunʼiy intellekt modeli" (his words), "Claude'ni ishlatishning … xil yoʻli", the four "?" slots (the ways aren't named in this clip; 4 by the user's call).

## Sound

77 sounds (`render.SFX`), loudest −25.7 dB, about 1.1 per second (clusag ran 0.75–1): swish on every window move and push, pop on arrivals, thump on Claude landing in the ring, the crown, the Anthropic mark and the big 3; a tick per counted step; click on Send; ding per ✓ moment; scratch + thump on the red strike. Voice untouched.

## Render and checks

- Rendered as 3 parallel chunks (`render.py full chunkN.mp4 f0 f1`: 0–682, 682–1364, 1364–2045), 15:31–16:25; the middle one (window moves, pushes, the race: most motion-blur frames) took ~3× the others. Free RAM was only ~7 GB with Premiere open (11 GB after closing it); no memory errors. Joined with the concat demuxer → `video_noaudio.mp4`.
- Both files: 2045 frames (decoded), 3840×2160, 29.97 fps, 68.23 s like the source, AAC 48 kHz stereo; bt709 via `setparams` in the encode `-vf`. Voice peak −1.4 dB in both (the loudest sound is −25.7 dB).
- The first no-sfx mux came out truncated ("moov atom not found"); a re-mux was fine. Check every output with `ffprobe -count_frames`.
- Seams at 22.7 and 45.5 s look continuous on `_work/1cld/prev/final_sheet.jpg`. Checked on stills and contact sheets; not watched in real time, the mix not listened to, untouched frames not compared to the source by Y difference.
- Untouched frames against the source (Y, frame i to frame i / i+1), on the delivered `1cld_montage.mp4`: frame 10 (0.33 s) 3.31 / 5.08, frame 1200 (40.04 s) 3.27 / 4.51, frame 1482 (49.45 s) 3.35 / 5.89: aligned, no offset. The same-frame difference is higher than clusag's ~1.9 because this camera is grainier (the source is 83 Mbps; ours 11.6 Mbps at CRF 16, since 73 % of the clip is flat page); a 100 % crop of his face (`_work/1cld/prev/q_cmp.png`) shows no visible loss.
- Both deliverables re-checked at 16:30: 2045 decoded frames each.

## Versions and feedback

- **v1** (16:27): the ending showed 3 ways, as he says.
- **Feedback:** "one small change, can you make it 4 ways not 3 in the last", and "make a skill so every this type of videos I will make this type of montage" → the `clusag-styling` skill (`skills/clusag-styling/SKILL.md` + `~/.claude/skills/clusag-styling/SKILL.md`).
- **v2** (delivered, same file names): `N_WAYS = 4`, four slots 500 px wide (gap 50), staggered 0.12 s, a fourth tick (78 sounds). Only the end was re-rendered: chunk2 had a keyframe at frame 1867 (62.30 s, before the last page's push at 62.75), so its first 503 frames were stream-copied (`chunk2a.mp4`, frame 502 md5-identical to chunk2's) and frames 1867–2045 re-rendered (`chunk3.mp4`, 178 frames); joined chunk0 + chunk1 + chunk2a + chunk3 → 2045 frames. Both files re-muxed and re-checked: 2045 decoded frames, 68.23 s, AAC 48 kHz stereo, voice peak −1.4 dB; the join at 62.30 s is continuous on `_work/1cld/prev/final_end.jpg`.
