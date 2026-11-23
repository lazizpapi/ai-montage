# 3cld: Claude course, part 3 ("these are paid, the plans come later") — montage plan (scenario)

**Source:** `sources/Claude-Course/3cld.mp4`: 3840×2160, 29.97 fps, h264, 634 frames, 21.15 s, voice peak −1.5 dB. 1cld's room (blue light, brick, poster, lamp right, orange monitor + plant left, black laptop low centre). **No jump cuts** (one continuous take: the strongest scdet score is 0.33 vs 1.75–2.9 for 1cld's cuts), so the face comes back in a pause instead (15.61–15.77, before "Claude"). Head + sway x ≈ 1650–2300, top y ≈ 300, chin ≈ 1050; his hands come up on both sides.

**Transcript:** whisper large-v3 twice (Gemini key dead) → corrected by hand (`make_text.py`) → MMS (`transcript.txt`). Whisper ran ~0.3 s early; MMS agrees with the loudness map.

> Lekin bularning sizga koʻpi koʻrinmasligi mumkin, aynan sizda, Claude sunʼiy intellektingizda. Sababi, bu yoʻldagi koʻp narsalar platniy, yaʼni pullik, va siz qaysi pullik rejada boʻlayotganingizga qarab, oʻsha narsalar ochiladi. Hozir men bittama-bitta rejalarni ham tushuntirib beraman, Claude sunʼiy intellektiga qancha pul toʻlashingiz kerak, qaysi biri sizga toʻgʻri kelishini. Lekin ungacha keling, bularni bittama-bitta koʻrib chiqamiz.

Unsure words (none goes on screen as his words): "koʻrinmasligi mumkin" (1.9), "intellektingizda" (4.1), "bu yoʻldagi" (6.0), "boʻlayotganingizga" (10.2), "Hozir men" (12.7), 13.5–14.1 (speech whisper and MMS place differently: "rejalarni" is at 13.6 or 14.4), "qancha pul toʻlashingiz kerak" (16.6), "ungacha" (19.4).

**Continuity:** "bularning / bularni" ("these") are the features shown in the earlier clips (2cld is about incognito chat; 4cld opens on "proyektlar", Projects). 3cld does not know what 2cld's last page shows, so it opens on his face and shrinks it into a window from frame 0, and ends on his face with a small card where feature 1 (Loyihalar / Projects) lights up, so 4cld can open on his face.

## Look: clusag's (as in 1cld)

claude.ai cream page `(245, 244, 237)`, white/cream cards with a hairline and soft shadow, ink, Claude orange the only accent, green ✓; Source Serif 4 headings, Inter UI; the soft entrance, his video shrinking into a rounded window (0.78 s) and opening back out of one (0.55 s), `push_scenes` (0.6 s) between scenes. Code: `../clusag_kit/kit.py` imported (not copied) as 1cld does. **≈ 74 % B-roll** (15.7 of 21.15 s).

## Timeline

| Time | His words | What's on screen |
|---|---|---|
| **B1** 0.00–15.70 | | his video shrinks into a window from frame 0 (no face hold); the page is the claude.ai page (rail) |
| 0.48 | "bularning" | heading "Imkoniyatlar"; six white feature tiles land in a 3 × 2 grid (Lucide line icon + name): **Loyihalar**, Research, **Inkognito chat**, Opus modeli, **Veb-qidiruv**, Claude Code |
| 1.94 | "koʻpi koʻrinmasligi" | three of them (Research, Opus modeli, Claude Code) fade to ghosts: dashed outline, content at 25 % (literally "not visible") |
| 3.38 / 3.66 | "aynan sizda, Claude…ingizda" | top right: an account chip "Sizning Claude'ingiz" (user icon); the Claude tile drops into it with a grey "Free" tag |
| 6.52 | "koʻp narsalar" | the three ghosts' dashed outlines turn orange |
| 7.30 | "platniy" | a lock lands on each ghost, 0.12 s apart (one tick each) |
| 8.15 | "yaʼni pullik" | an orange "Pullik" tag with a coin under each lock |
| 9.21 / 9.59 | "qaysi pullik rejada" | a plan switch rises low centre: **Free · Pro · Max**, knob on Free; a coin by Pro and by Max on "pullik" |
| 10.17 / 10.95 | "boʻlayotganingizga qarab" | the knob glides Free → Pro, then Pro → Max (click each); the account chip's tag follows |
| 12.01 | "oʻsha narsalar ochiladi" | the three locks open in a wave (shackle up, fade); the tiles come back solid with a green ✓; ding |
| 12.60 | "Hozir" | push to "Claude rejalari" |
| 12.99 / 13.27 / 13.55 | "bittama-bitta rejalarni" | three plan cards land one by one: **Free**, **Pro**, **Max** (coin by the paid two); a dashed price slot "$ ?" on each (he gives no prices) |
| 14.97 | "tushuntirib beraman" | three skeleton feature rows draw in on each card (the plans to be explained) |
| 15.15–15.70 | (pause) | his video opens back out of a window, before "Claude" |
| **F1** 15.80 | "Claude…" | left of the head: a cream "Rejalar" card (Claude tile + "Rejalar") |
| 16.63 / 16.91 | "qancha pul" | serif "Qancha pul?"; a coin drops beside it on "pul" |
| 17.79 | "qaysi biri sizga" | under a hairline: "Sizga qaysi biri?" |
| 19.37 → 19.65 | "Lekin ungacha keling" | a grey "Keyinroq" chip (timer icon) stamps on the card; the card leaves on "keling" |
| 20.01–20.57 | "bularni bittama-bitta" | same place: an "Imkoniyatlar" card; the six feature icons land one by one |
| 20.61 → end | "koʻrib chiqamiz" | tile 1 lights orange, "1 · Loyihalar" under it; **held to the end** |

## Sound (clusag recipe, `render.SFX`)

About 22 sounds (≈ 1 per second), all under the voice (loudest ≈ −26 dB): swish on the window moves and the push, pop on arrivals (tiles, chip, switch, plan cards, card lines), a tick per lock, click per knob move, ticks + ding on the unlock, ding on tile 1. Voice untouched.

## What we need

| Item | Status |
|---|---|
| Claude logo, fonts | have (`_work/clusag5/`) |
| Feature icons (folder, ghost, globe, search, sparkles, terminal, lock, open lock, timer, user) | have: Lucide icons from earlier pipelines; folder, ghost, terminal and the open lock drawn by hand in Lucide's style (`src/handmade/`), nothing downloaded |
| Anything from the user | **nothing needed.** Optional: a screenshot of the feature list or plans page as it looks in your account, if you want the tiles to match it exactly. Stand-in: rebuilt in code |

## Questions, each with a default

1. **Which features are "bularning", and which of them are paid?** Default: Loyihalar, Inkognito chat, Veb-qidiruv stay open on Free; **Research, Opus modeli, Claude Code** are locked (paid). If the earlier clips show other features, send their names and which are paid.
2. **Plans:** Free · Pro · Max (claude.ai's personal plans; Team / Enterprise left out), no prices, since he gives none.
3. **Start / end:** shrink into the window from frame 0; end on his face with the "Imkoniyatlar" card, Loyihalar lit (not held on a page).
4. **Output:** `output/cld/3cld_montage.mp4` + `3cld_montage_no-sfx.mp4`.
5. **My wording on screen:** "Imkoniyatlar", the six feature names, "Sizning Claude'ingiz", "Free / Pro / Max", "Pullik" (his word), "Claude rejalari", "$ ?", "Rejalar", "Qancha pul?" (his words), "Sizga qaysi biri?" (his words, reordered), "Keyinroq", "1 · Loyihalar".

## Build steps

`prep.py` (done) → `render.py` on the kit → preview sheet of ~12 key times, checked at full size → full render through `_work/cld_queue.py` (create `READY`) → `sfx.py` → two muxes → checks → `files/3cld_montage_notes.md`.
