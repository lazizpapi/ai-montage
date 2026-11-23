# 2cld: Claude course, incognito mode (2026-11-18)

**Brief:** from the main Claude-course session (one session per clip, 2cld–9cld): montage `sources/Claude-Course/2cld.mp4` in the clusag look (the `clusag-styling` skill), deliver both files to `output/cld/`. The plan (`_work/2cld/motion_scenario.md`) went out with defaults; the user answered by sending the one asset asked for (a screenshot of Claude with Incognito on, kept as `_work/2cld/src/claude_incognito.png`), which counts as the yes. The Claude half was redrawn after that screenshot. The user then told the main session to "run other renders automatically one by one", so the full render was queued after my own full-size preview check, without a second stop.

**Files:** source `sources/Claude-Course/2cld.mp4` (3840×2160, 29.97 fps, h264, **505 frames, 16.85 s**, voice peak −1.4 dB). The same blue room as 1cld. **One continuous take, no jump cuts** (scdet's top score 0.24; 1cld's cuts scored 1.7–2.9). Head + sway x ≈ 1700–2400, top y ≈ 290, chin ≈ 1065. Pipeline `_work/2cld/`: `prep.py`, `render.py` (on `../clusag_kit/kit.py`, imported as 1cld does), `sfx.py` (1cld's), `make_text.py` → `text.json` → `align_mms.py` → `transcript.txt`, `whisper_segments.py` / `whisper_prompted.py` / `whisper_lang.py`, `motion_scenario.md`. Renders in `output/cld/`: `2cld_montage.mp4`, `2cld_montage_no-sfx.mp4`.

**Continuity:** 2cld does **not** name the ways from 1cld's "4 xil yoʻli" page (it's about incognito mode), so it opens plain on his face, not on 1cld's last frame.

**Transcript:** Gemini key dead → whisper large-v3 on GPU twice (no prompt, and the neutral Uzbek Latin prompt) through `_work/cld_heavy.py`. The key phrase came out as "inkaq din torizmimi" in both; **`whisper_lang.py` runs the same audio as Russian, Turkish and Kazakh as a phonetic second opinion**, and all three heard "inkognito rejimi" ("интернет-режима", "inklentör rejimini", "инфектиент өрежімі"); the same trick gave "yoqish orqali" and "nimadirni poisk qilib". Corrected by hand → MMS. **Whisper's times ran ~0.35 s early**; MMS matched the silences in the RMS envelope at 5.9–6.2, 10.6–10.95 and 15.5–15.75. Unsure words, none on screen: "Axir" (0.1, maybe "Agar"), "Google'da ham" (0.5, maybe "Google'dagidek"), "yoqish orqali" (2.9), "nimadirni poisk qilib koʻrsangiz" (3.8), "xuddi shunaqa" (12.3), "bu yerda" (13.6, maybe "bir yoʻla").

> Axir, Google'da ham bu narsa bor, Google'da bu funksiyani yoqish orqali, siz nimadirni poisk qilib koʻrsangiz, yaʼni izlab koʻrsangiz, oʻsha yozgan narsalaringiz, kirgan websaytlaringiz hech qanaqa oʻzining xotirasida saqlanib qolmaydi. Va inkognito rejimi ham xuddi shunaqa. Misal uchun, siz bu yerda har qanaqa narsani soʻrashingiz mumkin, misal uchun, deylik…

## Look

- The clusag kit as it is (cream page, ink, Claude orange the only accent, green / red unused here; Source Serif 4 + Inter), his video shrinking into a rounded window (0.78 s) to open the page, `push_scenes` (0.6 s) between the two halves.
- **Each product in its own design language, both going dark on the switch:** Google as a flat browser window (tab with the G, `google.com`, the big G, a search box) that turns Chrome's incognito dark grey (`#202124` page, `#35363A` toolbar) when its switch flips; Claude as claude.ai (the kit's rail and composer) that turns into **the user's screenshot**: page `(25, 25, 25)`, the orange spark + serif heading, the dark composer `(48, 48, 48)` with a **dashed** edge, the grey info line, a ghost + "Inkognito" title. The same move on both sides is the picture of "xuddi shunaqa".
- **Drawn in code, no downloads:** Chrome's incognito mark (`incog_icon`: a hat over round glasses), Claude's incognito ghost (`ghost_icon`: a dome, three feet, two square eyes cut out, matched to the screenshot's title-bar icon), the switch (clusag3's `toggle`). Lucide `history` written from its path data. The orange spark alone (`assets/spark.png`) is cut out of the white starburst of `claude.png` (×4 bicubic → threshold → 2× box down). The Google G is `logos/google-g.svg` rasterized at 1024 px in `prep.py`.
- B-roll 1.55 → 16.85 = **91 %** (above the usual 70–80 %: with no jump cuts to hide a face return, one long page with a push read smoother than two window moves in 2 s; listed as a default in the plan).

## Timeline

| Time | Word | What happens |
|---|---|---|
| 0–1.55 | "Axir, Google'da ham bu narsa bor" | his face. Right of the head (3010, 880): a white pill with the Google G + "Google" on "Google'da" (0.42); a dark disc with the incognito mark joins it on "bu narsa bor" (0.98) |
| 1.55–2.33 | "…Google'da" | window-in; under it a white browser window centred (2600 × 1660 at 620, 250): tab "Google", `google.com`, the G, the search box; "Inkognito" + switch top right of the toolbar |
| 2.48 | "funksiyani" | an orange ring draws round the Inkognito switch |
| 2.90 | "yoqish" | the switch flips; the window fades to Chrome's incognito dark; the G fades out, the incognito mark + "Inkognito rejimi" fade in |
| 3.78–4.62 | "nimadirni poisk qilib" | *"sovgʻa gʻoyalari"* types into the box, orange caret |
| 5.24 | "izlab" | Enter (the box dips); three skeleton results rise |
| 6.42, 7.36, 7.66 | "yozgan", "kirgan", "websaytlaringiz" | the search, then results 1 and 2, lift out as white chips (✎ + the query; globe + a skeleton line) |
| 8.55 | "hech qanaqa" | the window glides left and shrinks to 0.82 (0.6 s), the chips with it |
| 9.30 | "xotirasida" | the **Tarix** card lands right (1200 × 1360 at 2480, 400): history icon, serif "Tarix", three dashed empty rows |
| 9.62–10.36 | "saqlanib" | the chips fly to the rows one by one (0.12 s apart, arcs) and fade out as they reach them, a grey puff each |
| 10.30 | "qolmaydi" | a serif orange **0** (440 px) lands in the card, "Hech narsa saqlanmaydi" under it |
| 10.80–11.40 | (pause) "Va" | push to claude.ai, light: the rail, the composer (950 px down), a ghost button top right (3650, 160) |
| 10.92–11.40 | "inkognito" | the cursor glides onto the ghost and clicks; an orange ring draws round it; the page fades to the incognito dark (0.5 s) |
| 11.52 | | the title (ghost + "Inkognito", top centre), then **"Siz inkognitodasiz"** with the spark (serif 170); the composer becomes the dark dashed one, *"Qanday yordam bera olaman?"* |
| 11.80 | "rejimi" | the info line: "Inkognito chatlar tarixda, xotirada va qidiruvda / saqlanmaydi" |
| 12.10, 12.27, 12.47 | "ham", "xuddi", "shunaqa" | above the heading: [incognito mark + Google], an orange **=**, [ghost + Claude] |
| 13.90–15.08 | "har qanaqa narsani soʻrashingiz" | *"Doʻstimga qanday sovgʻa olsam boʻladi?"* types into the dark composer; the send button appears with the text |
| 15.22 | "mumkin" | Send; the greeting folds away, the composer slides to the bottom, the question lands as a dark bubble at the top |
| 15.80–16.85 | "misal uchun, deylik…" | the spark + four skeleton lines grow under it; **held to the end** (the example comes in a later clip) |

## Placeholders and my wording (not his)

"Google" (the chip and tab), `google.com`, "Inkognito", "Inkognito rejimi" (his words, as Chrome's heading), the search *"sovgʻa gʻoyalari"*, the skeleton results and site chips (no invented domains), "Tarix", the "0", "Hech narsa saqlanmaydi", "Claudeʼga yozing" (the kit's placeholder), "Inkognito", **"Siz inkognitodasiz"** (for the screenshot's "You're incognito"), **"Qanday yordam bera olaman?"** (for "How can I help you today?"), **"Inkognito chatlar tarixda, xotirada va qidiruvda saqlanmaydi"** (shortened from the screenshot's "Incognito sessions stay out of your history, memory, and search, and aren't used to train Claude"), the Google = Claude pair, the question *"Doʻstimga qanday sovgʻa olsam boʻladi?"*.

## Sound

19 sounds (`render.SFX`), loudest −26.0 dB, about 1.1 per second: pop on the Google pill and the incognito disc, swish on the window-in, the glide, the flights and the push, click on the switch, Enter, the ghost and Send, pop per lifted chip (3), pop on the Tarix card, thump on the 0, pop on the heading and on the two chips of the pair, pop on the bubble. Voice untouched.

## Render and checks

- Full render through the shared queue (`_work/cld_queue.py`: `READY` at 17:15, after 7cld): 4 chunks of `render.py full qK.mp4 f0 f1` (0–127, 127–254, 254–381, 381–505), 505 frames in 6 min, joined to `video_noaudio.mp4` (`RENDERED` 17:27). bt709 tags via `setparams` in the encode `-vf`.
- Muxed without `-shortest`: `2cld_montage.mp4` (voice + `sfx.wav` through `amix=normalize=0`, AAC 256k 48 kHz) and `2cld_montage_no-sfx.mp4` (`-c copy`).
- Both files: **505 decoded frames** (`ffprobe -count_frames`), 3840×2160, 29.97 fps, 16.850 s like the source, AAC 48 kHz stereo (790 audio frames), voice peak −1.4 dB in both (the loudest sound −26.0 dB).
- Untouched frames against the source (Y, on the delivered `2cld_montage.mp4`, `-fps_mode passthrough`): frames 2 / 6 / 10 differ by 1.19 from the same source frame against 1.9–2.9 from the neighbours: aligned, no offset.
- Seams at frames 127 / 254 / 381 continuous on `_work/2cld/prev/final_sheet.jpg` (frames 40, 126–127, 200, 253–254, 320, 360, 380–381, 430, 504 of the delivered file).
- Not done: not watched in real time, the mix not listened to.

## Versions and feedback

- **v1** (17:28): delivered; the user saw the preview sheet and the two full-size stills before the render was queued (no feedback on them yet).

## For the shared docs

- **CLAUDE.md, Series:** the cld row: clips "1cld, 2cld, …".
- **INDEX.md §2 (clips):** `2cld` | `sources/Claude-Course/2cld.mp4` | 16.85 s, 505 frames, 4K 29.97 | `output/cld/2cld_montage.mp4`, `2cld_montage_no-sfx.mp4` | incognito mode (Google's, Claude's) | `files/2cld_montage_notes.md`.
- **INDEX.md §3 (docs):** `files/2cld_montage_notes.md`.
- **INDEX.md §5 (pipelines):** `_work/2cld/`: on `clusag_kit`; Chrome's incognito window (`browser`, `incog_icon`, `toggle`), the Tarix card + chips that fade into it (`s_google`, `lift_chip`), claude.ai going incognito after the user's screenshot (`s_claude`, `dark_composer`, `ghost_icon`, `rail(dk)`, `icon_chip`); `whisper_lang.py` (phonetic second opinion).
- **INDEX.md §6 (assets):** `_work/2cld/assets/spark.png` (Claude's spark alone, orange, cut from `claude.png`), `assets/google.png` (the G at 1024 px), `src/claude_incognito.png` (the user's screenshot of Claude incognito), `src/lucide/history.svg`.
- **STYLE.md §8 / the skill's §4 (new moves):**
  - "turn on incognito / private mode" → the product's window, a switch flips on the verb and the whole window goes dark in the product's own incognito colours (`2cld` `browser`, `s_claude`).
  - "it doesn't save what you searched / the sites you visited" → the search and the sites lift out of the window as chips, a "Tarix" card lands on "xotira", the chips fly in and fade out as they reach it, a big 0 on the negating verb (`2cld` `s_google`).
  - "X works the same way" / "xuddi shunaqa" → do the same move on X's own page (both go dark), then [A] = [B] chips (`2cld` `s_claude`).
- **STYLE.md §7 / the skill (method):**
  - A take with no jump cuts: one long B-roll with a push in the middle beats coming back to his face mid-take (two window moves in ~2 s); say so in the plan (91 % on 2cld).
  - Unclear Uzbek words: run whisper large-v3 again as Russian, Turkish and Kazakh (`_work/2cld/whisper_lang.py`); loanwords ("inkognito rejimi", "poisk") come out readable there.
  - Whisper's word times ran ~0.35 s early on 2cld; check MMS against the silences (RMS in 50 ms steps) before timing beats.
  - claude.ai incognito, from the user's screenshot: page `(25, 25, 25)`, composer `(48, 48, 48)` with a dashed edge, text `(239, 239, 239)`, the orange spark + serif "You're incognito", the info line under the composer, a ghost + "Incognito" title.
