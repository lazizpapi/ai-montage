# 5cld: motion scenario (plan, 2026-11-18)

> **As built** (see `files/5cld_montage_notes.md`): it opens on 4cld's held last page (4cld ended on one) instead of 0.3 s of face, striking 4cld's own three "Yangi chat" cards and sliding its "Biologiya" chat into the folder; the project card lands as the dive ends; the face card leaves at 16.30 (6cld opens on his plain face) instead of being held.

## Source

`sources/Claude-Course/5cld.mp4`: 3840×2160, 29.97 fps, h264, **505 frames, 16.85 s**, voice peak −1.5 dB. The 1cld room (blue light, brick, lamp right, orange monitor left, black laptop low centre). **One jump cut at 13.71 s** (frame 411, scdet score 2.2; in the pause after "sababli"). Head + sway x ≈ 1500–2450 like 1cld; his right hand gestures low on screen-left.

**Continuity.** 5cld goes on from 4cld (Projects: "why you need Projects… say you study biologiya… if you always open a new chat, the books and files you gave before…", cut off mid-sentence). 5cld is that sentence's answer and ends cut off too ("Shuning uchun, bu proyekt…" goes on in 6cld). I don't know what 4cld's last frame shows, so 5cld opens on his face (as the source does) and shrinks into the window from 0.30 s. If 4cld ends on a held page, the first 0.3 s can be matched to it later.

## Transcript (whisper ×2, corrected, MMS-aligned)

> Va shu bilan, siz har doim yangi chat ochmaysiz-da, prosto oʻsha proyektning ichiga kirasiz, va boʻladigan sohangizmi, ishlaydigan qanaqadir proyekt ustida ishlayapsizmi, oʻshani toʻgʻridan-toʻgʻri oʻsha proyektning ichida ishlaysiz. Hamma kontekstini bizning Claude'imiz ushlab qoladigani sababli, ‖ proyekt haqida umumiy maʼlumotga ega boʻladi. Shuning uchun, bu proyekt…

‖ = the jump cut. Unsure, none on screen: "ochmaysiz-da" (could be "ochmasdan"), "boʻladigan" (a hesitation; could be "oʻqiydigan"), "ishlayapsizmi", "Claude'imiz", "ushlab qoladigani".

## The look

clusag-styling as in 1cld: Claude's cream page, cream / white cards with a hairline + soft shadow, ink, Claude orange the only accent, green ✓, red only for the strike; Source Serif 4 + Inter; the claude.ai rail on the project page; one soft entrance; his video shrinks into a window (0.78 s) and opens back out of one (0.55 s) **ending on the cut at 13.71**. B-roll 0.30–13.71 = **80 %**.

## Timeline

| Time | His words | On screen |
|---|---|---|
| 0–0.30 | "Va shu bilan" | his face, plain |
| 0.30–1.08 | | window-in to the cream page |
| 0.82–1.38 | "har doim yangi chat" | left half: three small claude.ai chat windows ("Yangi chat", empty composer, a dashed empty file slot each) land fanned, one per word ("har · doim · yangi") |
| 1.62 | "ochmaysiz" | a red strike across the three on the verb; they dim to 60 % |
| 2.70 | "oʻsha proyektning" | right half: Claude's orange folder lands big, "Biologiya" under it in serif (his example from 4cld) |
| 3.08–3.66 | "ichiga kirasiz" | the cursor comes in and clicks the folder on "kirasiz" (3.30); the flap opens and the camera **dives into the folder** (0.6 s) |
| 3.70–4.60 | | inside: the claude.ai Projects page (rail, "Projects" heading) |
| 4.76 | "sohangizmi" | project card A lands left: folder + graduation cap, **"Biologiya"**, caption "Sohangiz"; its 3 files (PDF · PDF · DOCX) and an empty "Chatlar" list |
| 6.70 | "proyekt" ("ishlaydigan qanaqadir proyekt") | project card B lands right: folder + laptop, **"Ish proyekti"**, caption "Ishingiz"; 3 files (XLSX · DOCX · PDF) |
| 7.75 | "oʻshani" | the cursor moves to card A and clicks: an orange ring on A, B dims |
| 8.40 | "toʻgʻridan-toʻgʻri" | B slides away; A glides left to make room |
| 9.10 / 9.40 / 9.70 | "oʻsha proyektning ichida ishlaysiz" | chats drop into A's "Chatlar" list one by one; its counter rolls 0 → 3 chat |
| 10.77 | "kontekstini" ("Hamma kontekstini") | a "Kontekst" box lands on the right; A's 3 files and 3 chats fly into it one by one (each original lights peach as it's read); the box's line counts "3 fayl · 3 chat" |
| 11.87 | "Claude'imiz" | Claude's orange tile lands above the box |
| 12.43–12.71 | "ushlab qoladi" | an orange frame draws round Claude + the box (Claude holds it), green ✓ |
| 13.16–13.71 | "sababli" | window-out, opening back on his jump cut |
| 13.75–16.85 | "proyekt haqida umumiy maʼlumotga ega boʻladi. Shuning uchun, bu proyekt…" | right of the head: cream card, Claude tile + "Proyekt haqida" / "umumiy maʼlumot" word by word (his words), green ✓ on "ega boʻladi" (15.17); **held to the end** (6cld continues the sentence) |

## Sound (~19 sounds, ~1.1 / s, clusag5's synths via 1cld's `sfx.py`)

swish on the window-in, the dive and the window-out; a pop per chat window (left), scratch + thump on the strike, pop on the folder, click on each cursor click, pop per project card (left / right), a tick per chat dropping in, pop on the Kontekst box, two ticks as items fly in, thump when Claude lands, ding on each ✓; a soft swish when the face card comes in. Mix peaking ≈ −25 dB under the voice; voice untouched.

## What we need

**Nothing from you.** Everything is in the kit or already in the workspace: Claude's tile (`claude.png`), the Inter / Source Serif fonts, Lucide icons (graduation cap, laptop, chat, file, plus), and the kit's own folder, files, cursor and claude.ai rail. Optional: a screenshot of your real claude.ai Projects page if you want your own project names and files instead of my stand-ins (stand-in: the kit's rebuilt claude.ai page).

## Defaults (a bare "yes" builds with these)

1. **Example projects:** "Biologiya" (his example from 4cld) and "Ish proyekti" (my wording), captions "Sohangiz" / "Ishingiz" (my wording).
2. **Files:** type badges only (PDF, PDF, DOCX / XLSX, DOCX, PDF), no file names.
3. **Heading:** "Projects" in English, as claude.ai shows it (clusag2 did the same); "Chatlar", "Kontekst", "N chat", "3 fayl · 3 chat" are my wording.
4. **Opening:** his face for 0.3 s, then the window-in (doesn't assume what 4cld ends on).
5. **Ending:** his face with the "Proyekt haqida umumiy maʼlumot ✓" card held to the last frame; 6cld picks up "Shuning uchun, bu proyekt…".
6. **Output:** `output/cld/5cld_montage.mp4` + `5cld_montage_no-sfx.mp4`.

## Build

`prep.py` (done: fonts, `claude.png`, `ic_claude.png`, 13 Lucide icons) → `render.py` on `../clusag_kit` (1cld's frame code) → `render.py sheet` previews (one process) → `READY` for the shared queue → `sfx.py` → both muxes → checks → `files/5cld_montage_notes.md`.
