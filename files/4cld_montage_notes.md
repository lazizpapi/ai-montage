# 4cld: Claude course, "why do you need Projects?" (2026-11-18)

**Brief:** one of eight parallel sessions (2cld–9cld) started by the main course session: montage `sources/Claude-Course/4cld.mp4` in the clusag look (the `clusag-styling` skill), 1cld as the model. The plan (`_work/4cld/motion_scenario.md`) went out with defaults and no assets needed; the user answered "Yes, build it". After the preview, the main session relayed the user's "then run other renders automatically one by one", so the clip was queued without a second stop.

**Files:** source `sources/Claude-Course/4cld.mp4` (3840×2160, 29.97 fps, h264, **530 frames, 17.68 s**, voice peak −1.4 dB). 1cld's room. **One continuous take, no jump cut** (scdet's top score 0.26; 1cld's cuts scored 1.7–2.9). Head + sway x ≈ 1650–2400, chin ≈ 1050; his hands gesture low on the left. Pipeline `_work/4cld/`: `prep.py`, `render.py` (on `../clusag_kit/kit.py`, imported), `sfx.py` (clusag5's synths via 1cld), `deliver.py` (both muxes + checks), `make_text.py` → `text.json` → `align_mms.py` → `transcript.txt`, `whisper_segments.py` / `whisper_prompted.py` / `whisper_tail.py`, `motion_scenario.md`. Renders in `output/cld/`: `4cld_montage.mp4`, `4cld_montage_no-sfx.mp4`.

**Transcript:** Gemini key dead → whisper large-v3 on GPU (through `_work/cld_heavy.py`) four ways: no prompt, the neutral Uzbek Latin prompt, and each half alone (`whisper_tail.py`; on the second half the prompt swallowed everything into the prompt text). Corrected by hand, then MMS:

> Xoʻp, Project'lar oʻzi sizga nima uchun kerak? Misol uchun, deylik, sizda qanaqadir bitta fan bor, oʻqiysiz, va sizda, deylik, biologiya fani bor, va oʻshani siz oʻqishingiz kerak, va oʻsha haqida sizga koʻproq darsliklar tushadi. Siz har doim yangi chat ochsangiz, siz berayotgan oldingi kitobni, faylni Claude sunʼiy intellekti, sunʼiy intellekti…

The clip **stops mid-sentence** (no verb); 5cld opens with a new sentence ("Va shu bilan, siz har doim yangi chat ochmaysiz-da, prosto oʻsha proyektning ichiga kirasiz…"). Unsure: **"darsliklar"** (9.75; whisper heard "darsizdi / darsiliyat"), the only one on screen ("5 ta darslik"); off screen "oʻzi sizga" 0.6, "oʻqiysiz" 4.3, "oʻshani siz" 6.9, "ochsangiz" 12.7 (whisper "otsiniz"). MMS put "Siz" at 11.32 where whisper had 10.76; nothing lands on it.

## Look (clusag's, as 1cld)

- The kit as it is: page `(245, 244, 237)`, white/cream cards with hairline + soft shadow, ink, Claude orange the only accent, Source Serif 4 + Inter; `enter` (fade + 50 px rise + 0.95 → 1), the 0.78 s window-in, `push_scenes` (0.6 s).
- **No Lucide DNA icon in the workspace**, so `dna()` in `render.py` draws one in Lucide's line style: two sine strands on a −45° axis (length 1.22 × size, amplitude 0.22 × size, 1.25 turns), rungs at 0.8 × the stroke where |sin| > 0.55. The first try (vertical, 1.5 turns, narrow) read as a stack of filled blobs.
- New pieces: `book()` (a closed textbook: Claude-orange cover, darker spine, cream page edge, the white DNA and a serif title), `file_stack()` (three kit PDFs stacked, the back ones peeking up-right), `file_outline()` (a dashed empty page with the folded corner), `chat_frame()` (a white chat card: Claude tile + serif title, an ink number disc, hairline, a small composer). From 1cld: `put`, `dashed_rrect`, `role_tile`; from clusag2: `new_chat_pill`, `cursor_path`, `press_at`.
- ~15.6 s of 17.68 s is B-roll (**≈ 88 %**, above the usual 70–80 %): with no jump cut, a second face stretch would have lasted under a second.

## Timeline

| Time | Word | What happens |
|---|---|---|
| 0–2.10 | "Xoʻp, Project'lar … nima uchun kerak?" | left of the head: a cream question card (orange kit folder + grey "Savol"); "Project'lar" (orange serif 150) on 0.22, "nima uchun kerak?" word by word (1.00 / 1.18 / 1.40), an orange "?" disc wobbles in on "kerak" (1.44) |
| 2.10–6.81 | B1a | window-in (0.5 s before "sizda"); "M I S O L" (orange, spaced); a white "Siz" tile (user icon, 620 px) on "sizda" 2.62; a dashed "?" slot on "qanaqadir" 3.04, filled as a "Fan" card (book-open) on "fan" 3.71; an orange arrow Siz → Fan + an "oʻqiysiz" chip on "oʻqiysiz" 4.25; on "biologiya" 5.81 the card turns into **Biologiya** (DNA, peach fill, orange edge, a small bump) |
| 6.71–10.70 | B1b | Siz, the arrow and the chip leave on "va"; Biologiya glides from x 2840 to 900 on "oʻshani" (0.7 s); the orange "Biologiya" book lands on "oʻqishingiz" 7.61; a line with two dots draws Biologiya → book on "oʻsha haqida" 8.69; four PDFs drop in from above (ease-out, a small tilt settling to 0) at 9.41 / 9.60 / 9.79 / 9.98 on "koʻproq darsliklar tushadi"; the "N ta darslik" chip counts 1 (the book) → 5, bumping on each landing, orange at 5 |
| 10.70–17.68 | B1c | push to four chat cards (800 × 1460, x = 200 + i·880, y 420) under claude.ai's **New chat** pill (1920, 215): 1-chat "Biologiya" holds the book + the PDF stack as attachments and Claude's skeleton reply; the cursor clicks New chat on "har" 11.66, "yangi" 12.22, "ochsangiz" 12.74 and a "Yangi chat" card (numbered 2, 3, 4; Claude's spark, empty) lands each time; 1-chat's edge turns orange on "oldingi" 14.08; on "kitobni" 14.48 the book lights (peach, ring burst, bump) and a dashed empty book lands in each new chat; the same for the files on "faylni" 15.12; on "Claude" 15.80 a grey "?" bubble by the spark in each new chat, 0.15 s apart. **Held to the end** for 5cld (its session was told the layout through the shared notes) |

## Placeholders and my wording (not his)

"Savol", "Project'lar nima uchun kerak?" (his question without "oʻzi sizga"), "M I S O L", "Siz", "Fan", "oʻqiysiz" (his word), "Biologiya" (his word), the book's cover title, "N ta darslik" and the count 5 (book + 4 PDFs; he says only "koʻproq"), "1-chat" numbering, "Biologiya" as the chat title, "Yangi chat", the "?" (he never finishes the sentence: the "?" shows the new chats don't have the book and file). "New chat" and "Claudeʼga yozing" are claude.ai's own labels.

## Sound

21 sounds (`render.SFX`), mix peak −26.0 dB, about 1.2 per second: swish on the card, the window-in, the glide and the push; pops on "Project'lar", the "?", Siz, Fan, the book, the lit book and file, the "?" wave; thump on "Biologiya"; a tick on the slot, on the first and last PDF landing, and on the dashed slots; a click per New chat. Voice untouched.

## Render and checks

- Previews: `render.py sheet` (12–16 times, ~50 s each, one process), stills read at full size; v1 of the sheet led to the DNA redraw, a bigger first page (Siz 620, subject 900 × 980, row y 1140), the PDFs restacked in 1-chat, the "?" bubble moved off Claude's spark and the dashed book given a page fill like the dashed file.
- Full render through the shared queue (`_work/cld_queue.py`: `READY` → 4 chunks q0–q3 of 133/133/133/131 frames → `video_noaudio.mp4` → `RENDERED`), 17:37–17:43, **6 min**, no failed chunk.
- `deliver.py`: both muxes (`amix=inputs=2:duration=first:normalize=0`, AAC 256k 48 kHz; the no-sfx file `-c copy`; no `-shortest`), 17:44.
- Both files: **530 decoded frames**, 3840×2160, 30000/1001, 17.684 s like the source, AAC 48 kHz stereo, voice peak −1.4 dB in both (sfx peak −26.0 dB).
- Untouched frames against the source (Y, `-fps_mode passthrough`): frames 0 and 1 (before the card) 3.23 / 3.27, frame 0 vs source frame 1 5.26 (aligned, no offset); frames 10, 30, 50 right of x 1500 (nothing drawn there) 3.19 / 3.18 / 3.12. The same grain-level difference as 1cld (3.3).
- Seams on the delivered file (`_work/4cld/prev/final_sheet.jpg`, frames 132|133, 265|266, 398|399): mean RGB difference 0.13 / 0.04 / 0.57 (the last is the cursor moving), continuous.
- Not checked: not watched in real time, the mix not listened to.

## For the shared docs

- **CLAUDE.md**, series table, cld row: add 4cld to the clips ("1cld, 4cld" or the full list when merged).
- **INDEX.md** §2 (clips): `4cld | sources/Claude-Course/4cld.mp4 | 17.68 s, 530 fr, 4K 29.97 | output/cld/4cld_montage.mp4, 4cld_montage_no-sfx.mp4 | files/4cld_montage_notes.md`.
- **INDEX.md** §3 (docs): `files/4cld_montage_notes.md`: Claude course, "why Projects": Fan → Biologiya, textbooks dropping in, four chats with the missing book and file.
- **INDEX.md** §5 (pipelines): `_work/4cld/`: on `clusag_kit` (imported); `dna()` (drawn Lucide-style helix), `book()`, `file_stack()`, `file_outline()`, `chat_frame()` / `first_chat()` / `new_chat()` (four chat cards under New chat); `deliver.py` (both muxes + checks); `whisper_tail.py` (whisper on part of the audio, with and without the prompt).
- **STYLE.md** §8 (moves), new rows:
  - "say you have some subject … say, biology" → a "Siz" tile, a dashed "?" slot that fills as "Fan", an arrow "oʻqiysiz"; the card turns into the named subject on its word (`4cld` `s_fan`, `subject_card`).
  - "more textbooks come for it" ("tushadi") → files literally drop in from above one by one beside the book, a "N ta darslik" chip counting (`4cld` `s_fan`).
  - "if you open a new chat every time, the book and file you gave earlier…" → four chat cards under claude.ai's New chat: the cursor clicks it on each stressed word and an empty "Yangi chat" lands; the old chat's book and file light while dashed empty copies appear in every new chat, a grey "?" by Claude (`4cld` `s_chats`).
- **STYLE.md** §7 (rules): a clip that is one take with no jump cut can carry one face stretch and run ~88 % B-roll; don't force a second face return under a second long.
- **clusag-styling SKILL.md** §4 (both copies): the three moves above; §5 assets: no Lucide DNA icon in the workspace, `_work/4cld/render.py` `dna()` draws one.
