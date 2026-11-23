# 7cld: Claude course, automation: "check my calendar every morning at 7" (2026-11-18)

**Brief:** one of the 2cld–9cld sessions started by the main course session: montage `sources/Claude-Course/7cld.mp4` in the clusag look (the `clusag-styling` skill), 1cld as the model. The plan (`_work/7cld/motion_scenario.md`) went out with defaults and no required assets; the user answered "Yes, build it", then approved the preview with "Yes, render it". Built with every default.

**Files:** source `sources/Claude-Course/7cld.mp4` (3840×2160, 29.97 fps, h264, 554 frames, 18.49 s, 82 Mbps, voice peak −1.4 dB, AAC 48 kHz stereo). The same blue room as 1cld. **One jump cut at 14.75 s** (frame 441 → 442, scdet 1.27); nothing else above 0.44. Head + sway x ≈ 1650–2470, top y ≈ 290, chin ≈ 1060; his hands gesture into the right zone below y ≈ 1000. Pipeline `_work/7cld/`: `prep.py`, `render.py` (on `../clusag_kit/kit.py`, imported), `sfx.py` (1cld's), `make_text.py` → `text.json` → `align_mms.py` → `transcript.txt`, `whisper_segments.py` / `whisper_prompted.py` / `whisper_bits.py`, `deliver.py` (both muxes + checks + final sheet), `motion_scenario.md`. Renders in `output/cld/`: `7cld_montage.mp4`, `7cld_montage_no-sfx.mp4`.

**Transcript:** Gemini key dead → whisper large-v3 on GPU twice (no prompt / neutral Uzbek Latin prompt; both complete for this short clip) + `whisper_bits.py` (the doubtful spans again in uz / ru / tr), corrected by hand, then MMS. Every GPU step ran through `_work/cld_heavy.py`. Unsure words, **none on screen**: "uygʻonmasimdan" (12.2: "uyqanmasanvan" / "uygon basiman", "before I wake up"), and the word before "bor" (17.5: "qatilanlarim" / "atilanlarim" / "qatulanlanim" / "katılanlarım"; maybe "rejalarim"). He says "Bu sizga nima foydasi tegishi mumkin? Bu shunaqa avtomatizatsiya. Misol uchun, har kuni ertalab soat yettida mana mening kalendarimni tekshir degan … zadacha berib qoʻysam, yaʼni vazifa bersam, bu har kuni, men uygʻonmasimdan Claude oʻzi avtomatik tarzda uygʻonib, kalendarimni tekshiradi. Yaʼni nima ish qilishim kerak, bugun qanaqa …larim bor."

**Continuity:** 6cld ends held on claude.ai with its "Doska" panel ✓ ("Claude'da ham bor"); 7cld opens on his face with a new question, so the join is page → face (as 1cld → 2cld). His opening "bu" isn't shown as anything. 8cld (the Pro plan's price) opens on his face.

## Look (clusag's, as in 1cld)

- The clusag kit as it is (page, cards, pills, badge, cursor, push_scenes, enter / shown); 1cld's `put`, `spinner`, `done_disc`; clusag3's `analog_clock`, `sun_icon` and hour wheel re-drawn in `render.py` (not imported).
- **New drawn pieces** (no Lucide download): `loop_arrow` (a 300° orange arc + head that keeps turning: "it runs by itself"), `moon` (a crescent by path difference, flat grey), `bed` (headboard, frame, legs, pillow, a head and a blanket hump, ink line style), `zzz` (three "z" floating up on a loop), `sprite_grey` (a sprite with its colour drained by a colour-matrix filter: Claude "asleep" → orange on "uygʻonib").
- One matched mark: Claude's orange tile (`claude.png`) everywhere. Lucide: calendar, users, handshake, laptop.
- **~16 s of 18.5 s is B-roll (86 %)**, held to the end; his face only for the opening question (the greeting-free clip starts on it).

## Timeline

| Time | Word | What happens |
|---|---|---|
| 0.80–2.55 | "Bu sizga nima foydasi tegishi mumkin?" | left of the head: question card (Claude tile + grey "Savol"), "Sizga nima / foydasi?" word by word in serif (0.86 / 1.14 / 1.54), an orange "?" disc wobbles in on "mumkin" (2.22) |
| 2.55–3.33 | window-in | his frame (with the card) shrinks into the rounded window and dissolves into the page |
| 2.80 / 3.10 | "Bu shunaqa" / "avtomatizatsiya" | Claude's tile (440 px) in the middle; on "avtomatizatsiya" the serif title (230 px) lands under it and the orange loop draws round the tile, then keeps turning (38°/s) |
| 4.24–5.04 | "Misol uchun" | the title glides into the header (serif 150 at x 480, y 350) with a grey "misol"; the tile + loop shrink to 150 px beside it |
| 4.70–11.30 | "har kuni ertalab soat yettida … kalendarimni tekshir … berib qoʻysam, yaʼni vazifa bersam" | left: the analog clock (r 430) on a hairline horizon, 05:00 → 07:00 on "ertalab soat yettida" (5.30–6.38) with the sun rising behind it (clipped at the horizon), digital readout under it pulses at 07:00. Right: the "Yangi vazifa" card (1680 × 1300): the hour wheel rolls 05 → 07 in step with the clock, ✓ at 6.38; "Har kuni" pill on "har kuni" (4.88); "Kalendarimni tekshir" types on 6.62–7.80 (orange caret, orange border); the cursor comes in at 8.30, clicks **Saqlash** on "berib qoʻysam" (9.40) → green "✓ Saqlandi", then moves off the label; the Vazifa field pulses peach on "vazifa" (10.34) |
| 11.30 | "bu har kuni" | push: seven day tiles Du · Se · Ch · Pa · Ju · Sh · Ya (380 × 330, gap 60) land left → right from 11.44, each with the calendar icon + "07:00"; today (Du) peach with an orange edge |
| 12.04–14.66 | "men uygʻonmasimdan Claude oʻzi avtomatik tarzda uygʻonib" | under the week: "Siz" asleep (bed, moon, z z z) on "uygʻonmasimdan"; a big "06:59" in the middle; Claude's tile, grey, on "Claude" (12.90); 06:59 rolls up into an orange **07:00** on "avtomatik" (13.42); on "uygʻonib" (14.10) Claude's colour comes back with a bump and a ring burst, and a spinner starts on today's tile |
| 14.66 → end | "kalendarimni tekshiradi. Yaʼni nima ish qilishim kerak, bugun qanaqa …larim bor" | push (his 14.75 cut is under it): left the "Bugun" calendar card (three pastel events with a colour bar); Claude's orange read line (with the Claude tile on its end) runs down it on "tekshiradi" (15.22–15.92), each event lights as it passes and its bar turns orange; right "Bugungi rejangiz · 07:00" with three skeleton slots; the events fly across on an arc into the slots on "nima · ish qilishim · kerak" (16.12 / 16.41 / 16.73), ✓ each; "3 ta ish" pill on "qanaqa" (17.27); ✓ badge beside it on "bor" (18.02). **Held to the end** |

## Placeholders and my wording (not his)

"Savol", "Sizga nima foydasi?" (from his "Bu sizga nima foydasi tegishi mumkin?"), "misol", the "Yangi vazifa" card and its labels (Vaqt / Takrorlash / Vazifa / Saqlash / Saqlandi / "Vazifa yozing…": a Claude-styled stand-in, not the real app), the day names, "Siz", "z z z", "06:59", "Bugun", "Kalendar", the three events (09:00 Jamoa bilan uchrashuv · 13:00 Mijoz bilan uchrashuv · 16:00 Video montaj), "Bugungi rejangiz", "3 ta ish". His words on screen: "Avtomatizatsiya", "Har kuni", "07:00", "Kalendarimni tekshir".

## Sound

24 sounds (`render.SFX`), loudest −26.0 dB, about 1.3 per second: swish on the card, the window-in and both pushes; pop on the "?", Claude's tile, "Har kuni", the bed, each row landing in the reply and "3 ta ish"; thump on the title; tick on the day tiles, the 07:00 flip and each event the read line passes; click on Saqlash; ding on the wheel's ✓, "Saqlandi", Claude waking and the last ✓. Voice untouched.

## Preview fixes (before the render)

- Black showed through the cross-fade of `push_scenes` in stills (both scenes half transparent over an empty buffer): `scene()` now draws `page(c)` under the push. **Worth copying to every clusag-kit clip**; in a full render the reused buffer hid it only partly.
- The clock first came in under the gliding title: it now waits until the title has mostly docked (4.70).
- The "Saqlandi" ✓ was too small and the cursor covered the label; the "3 ta ish" pill sat on the card's edge, and the ✓ badge in the card corner covered "07:00" (moved beside the pill).

## Render and checks

- `READY` at 17:14; the shared queue (`_work/cld_queue.py`) rendered it first, as 4 parallel chunks (frames 0–139, 139–278, 278–417, 417–554), 554 frames in 7 min, joined into `video_noaudio.mp4` (16.6 MB, 7.2 Mbps: 86 % flat page) → `RENDERED` 17:21. `render.py full` was never run by this session.
- `deliver.py`: voice + sfx through `amix=inputs=2:duration=first:normalize=0` (AAC 256k, 48 kHz) and voice only (`-c copy`); no `-shortest`.
- Both files: **554 decoded frames**, 3840×2160, 29.97 fps, 18.485 s like the source, AAC 48 kHz stereo (867 audio frames, as the source), bt709 tags; voice peak −1.4 dB, mean −16.6 dB in both (as the source; the loudest sound is −26 dB).
- Untouched frames against the source (Y, frame i to i / i+1, on `7cld_montage.mp4`): frame 5: 3.39 / 4.64, frame 20: 3.38 / 5.35: aligned, no offset (the same grainy-camera level as 1cld's 3.3).
- Chunk seams (frames 139, 278, 417: 4.64, 9.28, 13.91 s): the frame-to-frame difference across each seam is in line with its neighbours (2.76 among 3.84…2.37; 0.01 among 0.01; 0.15 among 0.06…0.19). `_work/7cld/prev/final_sheet.jpg` is a sheet from the delivered file.
- Not done: not watched in real time; the mix not listened to.

## For the shared docs

- **INDEX.md §2 (clips):** `7cld` | `sources/Claude-Course/7cld.mp4` | 3840×2160, 29.97, 554 frames, 18.49 s | `output/cld/7cld_montage.mp4`, `7cld_montage_no-sfx.mp4` | automation: a daily 07:00 "check my calendar" task, Claude wakes up by itself | `files/7cld_montage_notes.md`.
- **INDEX.md §3 (docs):** `files/7cld_montage_notes.md`: 7cld (Claude course): automation, the 07:00 calendar check; clusag look.
- **INDEX.md §5 (pipelines):** `_work/7cld/`: on `clusag_kit` (imported); clusag3's clock, sun and hour wheel re-drawn; new drawn `loop_arrow`, `moon`, `bed`, `zzz`, `sprite_grey`; `deliver.py` (both muxes + checks + sheet); rendered through `_work/cld_queue.py`.
- **STYLE.md §8 (moves):**
  - "it's automation" → Claude's tile with an orange loop arrow that keeps turning + the serif word, then the word docks as the page header (`7cld` `s_setup`, `loop_arrow`).
  - "every day at 7, give it a task: check my calendar" → clock 05 → 07 with the sun rising + a Claude-styled task card (hour wheel in step, "Har kuni", the task types, cursor clicks Saqlash → Saqlandi) (`7cld` `s_setup`, `task_card`; clusag3 `b4_setup` is the settings-window version).
  - "every day" → seven day tiles Du … Ya, each with the job's time (`7cld` `day_tile`).
  - "before I wake up, Claude wakes up by itself" → you asleep (drawn bed, moon, z z z), 06:59 → 07:00, Claude's tile grey → orange with a ring burst (`7cld` `s_night`, `bed`, `moon`, `zzz`, `sprite_grey`).
  - "it checks my calendar: what I have today" → calendar card read by Claude's orange line, the events fly into Claude's "Bugungi rejangiz" reply, ✓ each, an "N ta ish" count (`7cld` `s_cal`, `event_row`).
- **STYLE.md §7 (rules) / skill §9:** draw `page(c)` under `push_scenes` in `scene()` (the cross-fade is half transparent).

## Versions and feedback

- **v1** (17:21, delivered): every plan default (end held on the reply page, stand-in task card, plain calendar, my three events). No feedback yet.
