# 5cld: Claude course, Projects (part 2 of 4cld's topic) (2026-11-18)

**Brief:** one of eight parallel sessions (2cld–9cld) started by the main course session: "montage `sources/Claude-Course/5cld.mp4` in the clusag look, deliver `output/cld/5cld_montage.mp4` + `_no-sfx`". The plan (`_work/5cld/motion_scenario.md`) went out with defaults and **no assets needed**; the user answered "Yes, build it". The preview was then passed on the user's standing instruction to the main session ("run other renders automatically one by one") without a separate preview OK.

**Files:** source `sources/Claude-Course/5cld.mp4` (3840×2160, 29.97 fps, h264 84 Mbps, **505 frames, 16.85 s**, voice peak −1.5 dB). The 1cld room (blue light, brick, poster, lamp right, orange monitor + plant left, black laptop low centre). **One jump cut at 13.71 s** (frame 411, scdet score 2.2, in the pause after "sababli"). Head + sway x ≈ 1500–2450 like 1cld; his right hand gestures low on screen-left. Pipeline `_work/5cld/`: `prep.py` (fonts, `claude.png`, `ic_claude.png`, 13 Lucide icons), `render.py` (on `../clusag_kit/kit.py`, imported; 1cld's frame code), `sfx.py` (1cld's / clusag5's synths), `deliver.py` (sfx, both muxes, checks, seam sheet), `make_text.py` → `text.json` → `align_mms.py` → `transcript.txt`, `whisper_segments.py` / `whisper_prompted.py`, `motion_scenario.md`. Renders in `output/cld/`: `5cld_montage.mp4`, `5cld_montage_no-sfx.mp4`.

**Transcript:** Gemini key dead → whisper large-v3 on GPU twice through `_work/cld_heavy.py` (no prompt / neutral Uzbek Latin prompt; both Cyrillic-ish and nearly identical), corrected by hand, then MMS_FA. Whisper ran 0.2–0.4 s early against MMS. The text:

> Va shu bilan, siz har doim yangi chat ochmaysiz-da, prosto oʻsha proyektning ichiga kirasiz, va boʻladigan sohangizmi, ishlaydigan qanaqadir proyekt ustida ishlayapsizmi, oʻshani toʻgʻridan-toʻgʻri oʻsha proyektning ichida ishlaysiz. Hamma kontekstini bizning Claude'imiz ushlab qoladigani sababli, ‖ proyekt haqida umumiy maʼlumotga ega boʻladi. Shuning uchun, bu proyekt…

Unsure, none on screen: "ochmaysiz-da" (1.6 s; the 4cld session heard "ochmasdan"), "boʻladigan" (4.3, a hesitation; may be "oʻqiydigan"), "ishlayapsizmi" (7.2), "Claude'imiz" (11.9), "ushlab qoladigani" (12.4). The clip stops mid-sentence; 6cld goes on.

## Continuity (4cld → 5cld → 6cld)

- **Opening = 4cld's last frame, pixel for pixel.** 4cld ends on a page held to its last frame: claude.ai's New chat pill and four white chat cards (1 "Biologiya" with the DNA book + PDFs and an orange outline; 2–4 "Yangi chat" with a dashed book, a dashed file and a "?"). `render.py held4` imports `_work/4cld/render.py`, renders its frame `NFRAMES − 1` (529) with a dummy source, and cuts the page into pieces: each card and the pill becomes a sprite whose shadow is un-composited into alpha (pixel = PAGE × (1 − a), so a = 1 − pixel / PAGE outside the card's rounded rect). Drawn back on `PAGE`, the pieces match 4cld's frame to within 3 levels everywhere except 53 corner pixels (max 14). Pieces meet at the gap midpoints and the pill's margin stops at the cards' margin, so no shadow is drawn twice. Files: `assets/held4.png` (the frame), `held4_0..4.png`, `held4.json` (rects + where each was cut).
  - **If 4cld's last page changes, re-run `python render.py held4` and re-render 5cld.** Done last at 17:20 from 4cld's `render.py` of 17:12 (the one 4cld queued).
  - `OPEN_HELD = False` switches back to the planned face opening (face for 0.3 s, window-in at 0.30; the new chats then land on "har · doim · yangi").
- **Ending = his plain face.** 6cld opens on his plain face (its hand-over note), so the face card leaves at 16.30–16.75 instead of being held; the last three frames are untouched source.

## Look

- The clusag kit as in 1cld: page `(245, 244, 237)`, white / cream cards with hairline + soft shadow, ink, Claude orange the only accent, green ✓, red only for the strike; Source Serif 4 + Inter; the claude.ai rail on the Projects page.
- 4cld's visual words carried on: the **Biologiya book** (orange cover, DNA helix, serif title; my `book()` + `dna()` redraw 4cld's), PDF files, **numbered black discs** for chats, "Biologiya" / "Yangi chat" chat names.
- The literal, counted things: three new chats struck; one chat sliding into a project folder; two project cards; a chat counter 1 → 4 ta chat; nine items flying into a "Kontekst" box that counts "5 ta fayl · 4 ta chat"; Claude holding the box (an orange frame drawn round both, ✓).
- **New moves** (reusable): the camera **dives into a folder** (the folder page scales 1 → 3.6 about the folder and fades while the next page settles from 1.06 → 1), a card **sliding into a folder** between its back and its front flap (`folder_parts`: kit's `folder()` split in two), and **continuing a neighbour clip's held page** by cutting its last frame into sprites (`held4_cmd`).
- B-roll 0.00–13.71 = **81 %**; the one face stretch carries one card.

## Timeline

| Time | Word | What happens |
|---|---|---|
| 0.00 | "Va shu bilan" | 4cld's last page, as it ended |
| 1.60 | "ochmaysiz" | a red strike across each "Yangi chat" card (staggered 0.06 s), they dim to 55 % |
| 2.22 | "prosto" | the three new chats and New chat sink and fade (0.45 s, staggered) |
| 2.60 | "oʻsha proyektning" | Claude's orange folder lands in the middle (1000 px), orange "P R O Y E K T" above, serif "Biologiya" under |
| 2.80–3.40 | "proyektning ichiga" | the Biologiya chat glides into the folder (1 → 0.40, an arc 140 px up) between its back and its front flap, its top peeking out |
| 3.34 / 3.44–4.06 | "kirasiz" | the flap opens; the camera dives into the folder → claude.ai "Projects" (rail + serif heading) |
| 3.95 | (the dive lands) | project card A: folder with a graduation cap, **"Biologiya"**, Fayllar (the book + 4 PDFs), Chatlar "1 ta chat": ① Biologiya with the book + PDF attached |
| 4.74 | "sohangizmi" | A's tag "Sohangiz" (peach chip, graduation cap) |
| 5.62 | "ishlaydigan" | project card B: laptop, **"Ish proyekti"**, tag "Ishingiz", XLSX · DOCX · PDF, 2 chats |
| 7.12–7.78 | "oʻshani" | the cursor comes in and clicks A: an orange ring draws round it, B dims to 50 % |
| 9.04 / 9.40 / 9.68 | "oʻsha proyektning ichida ishlaysiz" | the cursor clicks A's orange + three times: ② ③ ④ "Yangi chat" drop in, **each with the book and the PDF already attached** (4cld's were dashed and empty); "4 ta chat" |
| 10.40 | "Hamma" | B leaves |
| 10.73 | "kontekstini" | the "Kontekst" box lands right, five dashed file slots + four dashed chat slots, "0 ta fayl · 0 ta chat" |
| 10.95–12.17 | | the book, 4 PDFs, then the 4 chats fly in on arcs (0.09 s apart, 0.5 s each); each original lights peach as it goes; the count rolls to **"5 ta fayl · 4 ta chat"** |
| 11.83 | "Claude'imiz" | Claude's orange tile lands above the box |
| 12.43 / 12.71 | "ushlab qoladigani" | an orange frame draws round Claude + the box; green ✓ |
| 13.16–13.71 | "sababli" | window-out, opening on his jump cut |
| 13.75–16.75 | "proyekt haqida umumiy maʼlumotga ega boʻladi. Shuning uchun, bu proyekt…" | right of the head (2560, 400, 1160 × 560): Claude tile + "Claude", **"Proyekt haqida"** (ink) / **"umumiy maʼlumot"** (orange) word by word (13.79 / 14.07 / 14.45 / 14.75), ✓ on "ega boʻladi" 15.17; leaves 16.30 |

## Placeholders and my wording (not his)

"P R O Y E K T", "Projects" (claude.ai's own heading), "Ish proyekti", the tags "Sohangiz" / "Ishingiz", "Fayllar", "Chatlar", "N ta chat", the files as type badges only (PDF ×4 for Biologiya — 4cld's pile; XLSX · DOCX · PDF for Ish proyekti), "Kontekst", "N ta fayl · N ta chat", "Claude" on the face card. His words on screen: "Biologiya" (his example in 4cld), "Proyekt haqida umumiy maʼlumot". "Biologiya" / "Yangi chat" and the numbered chats are 4cld's.

## Sound

19 sounds (`render.SFX`), ≈ 1.13 per second: scratch + thump on the strike, pop on the folder, swish on the dive, pop on card A and a tick on its tag, pop on card B, click on the pick and on each of the three new chats, pop on the Kontekst box, two ticks as items land, thump when Claude lands, ding on ✓ (twice), swish on the window-out and on the face card. Voice untouched.

## Render and checks

- Rendered by the shared queue (`_work/cld_queue.py`: `READY` at 17:20, behind 7cld, 2cld and 4cld; 4 chunks of 127 frames in parallel), **505 frames in 7 min**, `RENDERED` 17:50 → `video_noaudio.mp4` (8.5 Mbps; 81 % of the clip is flat page). `deliver.py` then: `sfx.py`, both muxes (voice + sfx through `amix=normalize=0`, AAC 256k 48 kHz; the no-sfx one `-c copy`; no `-shortest`), the checks, a seam sheet. `DELIVERED` 17:52.
- Both files: **505 decoded frames**, 3840×2160, 29.97 fps, **16.85 s** like the source, AAC 48 kHz stereo, bt709 via `setparams`. Voice peak **−1.5 dB** in source and both outputs (mean −16.4 dB in all three); the sfx peak at −25.2 dB.
- Untouched frames against the source (Y, frame i to frame i / i+1 / i−1), on the delivered `5cld_montage.mp4`: frame 411 (13.71 s, the first frame after the cut) 3.26 / 6.40 / 11.27, 412: 3.27 / 6.66 / 6.33, 503 (16.78 s) 3.47 / 4.49 / 4.48, 504: 3.48 / – / 4.49: aligned, no offset; the same-frame level is 1cld's (this camera's grain).
- **The 4cld → 5cld join:** 4cld's delivered frame 529 against 5cld's delivered frame 0: mean difference 0.15 levels; 297 pixels over 20, scattered on text edges (the two encodes), none in a block: the same page. `_work/5cld/prev/join_4cld_5cld.jpg`.
- Chunk seams (frames 126 | 127, 253 | 254, 380 | 381) continuous on `_work/5cld/prev/final_seams.jpg`.
- Checked on stills and sheets; **not watched in real time and the mix not listened to.**

## For the shared docs

- **CLAUDE.md, Series table, cld row:** add 5cld ("Projects, part 2: opens on 4cld's held last page; Biologiya project, Kontekst box held by Claude; 81 % B-roll").
- **INDEX.md §2 (clips):** `5cld` · `sources/Claude-Course/5cld.mp4` · 3840×2160 29.97 · 505 frames 16.85 s · `output/cld/5cld_montage.mp4`, `5cld_montage_no-sfx.mp4` · notes `files/5cld_montage_notes.md`.
- **INDEX.md §3 (docs):** `files/5cld_montage_notes.md`.
- **INDEX.md §5 (pipelines):** `_work/5cld/`: clusag kit (imported); `render.py held4` (a neighbour clip's last frame cut into sprites with shadow alpha), `folder_parts` (folder back / front flap), the folder dive, `book()` + `dna()` (4cld's Biologiya book), `project_card` (a claude.ai project as a card: files, numbered chats, + button), the Kontekst box; `deliver.py` (sfx, muxes, checks, seam sheet).
- **STYLE.md §8 (moves):**
  - "you don't open a new chat every time, you go into the project" → strike the new chats, slide the one chat into an orange project folder, **dive into the folder** to the Projects page (`_work/5cld` `s_open`, `b1_page`).
  - "whether it's your field or a project you work on" → two project cards side by side, a tag each on its word (`project_card`).
  - "you work right inside that project" → the cursor clicks the project's + and new chats drop in **already holding the files** (contrast with the previous clip's dashed empty slots).
  - "Claude keeps all the context" → the project's files and chats fly into a "Kontekst" box that counts them; Claude lands on it; an orange frame round both on "ushlab", ✓ (`s_projects`).
- **STYLE.md §7 (rules):** when a neighbour clip ends on a held page, open on that page by rendering its last frame with its own `render.py` and cutting it into sprites (`_work/5cld/render.py held4`), and re-run that step if the neighbour changes; when the next clip opens on his plain face, let the last face card leave before the end instead of holding it.
- **clusag-styling SKILL.md §4:** the four moves above under "The product working"; changelog line "2026-11-18: 5cld (folder dive, card into folder, Kontekst box, opening on a neighbour's held page)".
