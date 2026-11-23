# 4cld: Claude course, "why do you need Projects?" — montage plan (scenario)

**Source:** `sources/Claude-Course/4cld.mp4`: 3840×2160, 29.97 fps, h264, **530 frames, 17.68 s**, voice peak −1.4 dB. The 1cld room (blue light, brick, poster, lamp right, orange monitor + plant left, black laptop low centre). **One continuous take: no jump cut** (scdet's top score is 0.26; 1cld's cuts scored 1.7–2.9). Head + sway x ≈ 1650–2400, top y ≈ 270, chin ≈ 1050; his hands gesture out to the left low (y > 1300). Free zones: left over the monitor/plant (x 160–1360, y 380–1000), right over the lamp/brick (x 2540–3720).

**Transcript:** whisper large-v3 on GPU four ways (no prompt, neutral prompt, and each half alone) → corrected by hand (`make_text.py`) → MMS (`transcript.txt`):

> Xoʻp, Project'lar oʻzi sizga nima uchun kerak? Misol uchun, deylik, sizda qanaqadir bitta fan bor, oʻqiysiz, va sizda, deylik, biologiya fani bor, va oʻshani siz oʻqishingiz kerak, va oʻsha haqida sizga koʻproq darsliklar tushadi. Siz har doim yangi chat ochsangiz, siz berayotgan oldingi kitobni, faylni Claude sunʼiy intellekti, sunʼiy intellekti…

The clip **stops mid-sentence** (no verb after "Claude sunʼiy intellekti"); 5cld opens with a new sentence ("Va shu bilan, siz har doim yangi chat ochmaysiz-da, prosto oʻsha proyektning ichiga kirasiz…").

Unsure words: **"darsliklar"** (9.75; whisper heard "darsizdi / darsiliyat") **goes on screen** in "5 ta darslik"; off screen: "oʻzi sizga" 0.6, "oʻqiysiz" 4.3, "oʻshani siz" 6.9, "ochsangiz" 12.7.

**Continuity:** 3cld ends on paid plans ("…bularni bittama-bitta koʻrib chiqamiz"); 4cld opens a new topic, so it opens on his face, nothing carried over. 4cld sets up the problem that 5cld answers (Projects keep the context). The 5cld session plans to open on "Yangi chat ×3 struck on 'ochmaysiz'" → an orange "Biologiya" folder; my last page (four chats, three of them "Yangi chat") is held to the end so 5cld can open on it; I've left the layout in the shared notes.

## Look: clusag's, as 1cld

Claude's cream page `(245, 244, 237)`, white/cream cards with hairline + soft shadow, ink, Claude orange the only accent, Source Serif 4 + Inter; soft entrances, his video shrinking into a rounded window (0.78 s), `push_scenes` (0.6 s) between scenes. On `_work/clusag_kit` (imported). The literal, counted thing: a subject tile that becomes "Biologiya", textbooks that literally drop ("tushadi") and are counted, one chat card per "new chat", the missing book and file as dashed outlines.

## Timeline

| Time | His words | What's on screen |
|---|---|---|
| **F1** 0.00–2.10 | "Xoʻp, Project'lar oʻzi sizga nima uchun kerak?" (+ "Misol uchun, deylik") | left of the head: a cream question card (Claude's orange folder + grey "Savol"); **"Project'lar"** (orange serif) on "Project'lar" 0.22, "nima uchun" on 1.00, "kerak?" on 1.40, an orange "?" disc wobbles in on "kerak" |
| **B1a** 2.10–6.85 | "sizda qanaqadir bitta fan bor, oʻqiysiz, va sizda, deylik, biologiya fani bor" | window-in; small orange "M I S O L" label; a white **"Siz"** tile (user icon) on "sizda" 2.66; a dashed "?" slot on "qanaqadir" 3.08 that fills as a **"Fan"** card (book icon) on "fan" 3.75; an orange arrow Siz → Fan draws on "oʻqiysiz" 4.29 with a small "oʻqiysiz" chip; on **"biologiya"** 5.85 the Fan card turns into **"Biologiya"** (a DNA helix, peach fill, orange ring) |
| **B1b** 6.85–10.70 | "va oʻshani siz oʻqishingiz kerak, va oʻsha haqida sizga koʻproq darsliklar tushadi" | on "oʻshani" Siz and the arrow leave and Biologiya glides left; on "oʻqishingiz" 7.65 a book lands (orange cover, "Biologiya" in serif); a line draws from Biologiya to it on "oʻsha haqida" 8.73; on "koʻproq darsliklar tushadi" 9.45–10.39 four PDF files **drop in from above** one by one and settle beside the book; a counter pill rolls **1 → 5 ta darslik** |
| **B1c** 10.70–17.68 | "Siz har doim yangi chat ochsangiz, siz berayotgan oldingi kitobni, faylni Claude sunʼiy intellekti, sunʼiy intellekti" | push to four chat cards under claude.ai's **New chat** button: **1-chat "Biologiya"** holds the book + files (as attachments) and Claude's reply; the cursor clicks New chat on "har" 11.66, "yangi" 12.22, "ochsangiz" 12.74 and a fresh **"Yangi chat"** card (empty greeting) lands each time. On "oldingi" 14.12 the 1-chat gets an orange outline; on **"kitobni"** 14.52 the book in it lights and a **dashed empty book** appears in each new chat; on **"faylni"** 15.16 the same for the files; on **"Claude"** 15.84 a grey "?" bubble appears by Claude in each new chat, in a wave. **Held to the end** (5cld can open on it) |

About 15.6 s of 17.68 s is B-roll (**≈ 88 %**, above the usual 70–80 %: the clip is one 17.7 s take with no jump cut, so a second face stretch would be under a second and look choppy).

## Sound (clusag5's synths, `render.SFX`)

About 19 sounds (≈ 1.1 / s, like 1cld), all well under the voice (mix ≈ −25 dB): swish on the window-in and the push; pops on the question words, the "?", Siz, Fan, the book; a thump on "Biologiya"; ticks on the slot and the files dropping; a click per New chat; pops on the lit book / file; ticks on the dashed slots; a soft pop on the "?" wave. Voice untouched.

## What we need

| Item | Status |
|---|---|
| Claude tile, orange folder, PDF file icons, cursor, New chat button | have (kit + `_work/1cld/assets/`) |
| Fonts (Source Serif 4, Inter), Lucide icons (user, book-open, message-circle) | have |
| Biology icon | **no Lucide DNA/microscope in the workspace.** Default: I draw a DNA helix in code in Lucide's line style. Alternative: download Lucide's `dna` (MIT, ~1 KB, unpkg) — only with your OK |
| Logos, screenshots, recordings | **none needed** for this clip |

## Defaults (change any)

1. Output: `output/cld/4cld_montage.mp4` + `4cld_montage_no-sfx.mp4`.
2. **End held on the four-chats page** (not back to his face), so 5cld can open on it.
3. The "?" by Claude in the new chats on "Claude" (he doesn't finish the sentence; the "?" shows the new chats don't have the book and file). Alternative: dashed slots only, no "?".
4. On-screen spelling **"Project'lar"** (claude.ai's own "Projects" + the Uzbek suffix, like "Claude'ni"). Alternative: "Proyektlar".
5. **"5 ta darslik"** for the pile (book + 4 PDFs; the count is mine). Alternative if the word is wrong: "5 ta fayl".
6. One face stretch only (0–2.1 s).
7. My wording on screen: "Savol", "Project'lar nima uchun kerak?", "M I S O L", "Siz", "Fan", "oʻqiysiz", "Biologiya" (his word), "5 ta darslik", "1-chat", "Yangi chat", "?". "New chat" is claude.ai's own label.

## Build steps

`prep.py` (fonts, Claude tile, Lucide icons) → `render.py` on the clusag kit → preview sheet + full-size stills → `READY` for `_work/cld_queue.py` (4 chunks) → `sfx.py` → two muxes → checks → `files/4cld_montage_notes.md`.
