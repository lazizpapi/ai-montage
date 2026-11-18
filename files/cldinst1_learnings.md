# cldinst1: how it was made, and what to reuse

The first clip of the **cldinst** series ("connect Claude / GPT / Gemini to Instagram") and the first clip edited in **sam-styling** (`skills/sam-styling/SKILL.md`). Made on 2026-11-12 in two versions: v1 followed the skill's measured timings and used stand-ins; v2 answered the user's feedback and is what shipped. The clip's own record (brief, timeline, wording, checks) is `files/cldinst1_montage_notes.md`; this file is what carries over to the next clip.

Pipeline: `_work/cldinst1/`. The kit is `sam.py`; the clip is `render.py`. v1 stays beside them as `render_v1.py` + `sam_v1.py`.

## 1. Process, step by step

1. **Look at the source first.** `ffprobe`, then stills of the first, middle and last frames. cld+inst1 is one take with no cuts, 3840×2160, 29.97 fps, 2697 frames. It carries no colour tags but is limited range (the black laptop lid sits at Y ≈ 19.5), so decode with `in_range=tv`.
2. **Transcript.** Gemini's key is dead (401), so: `whisper_local.py` (faster-whisper large-v3, the wav read with `wave`, a neutral Uzbek-Latin prompt) → correct by hand → `make_text.py` writes `text.json` in Gemini's shape, with a `PHON` map that spells brand words the way he says them for the aligner → `align_mms.py` → `transcript.txt` with a time for every word.
3. **Plan before assets.** Read each sentence the skill's way (nouns → objects, verbs → motions, shape → layout) and write `motion_scenario.md`: `time | word | object | motion | where`. Out of that falls the asset list.
4. **Ask for assets in plain words, with a default beside each** ("if you don't have it I'll draw it"). The user answered in one numbered message and sent seven images.
5. **`prep.py`**: every logo becomes a 512 px squircle tile in `assets/`; avatars become circle crops.
6. **Ten stills of the new look**, one per page, shown before any render. The user answered "Yes, render it".
7. **Profile one frame of every kind before the full render** (see §4, lesson 1). Then render in two chunks, join, `sfx.py`, mux, verify, final contact sheet from the delivered file.
8. **Notes, `STYLE.md` rules, `INDEX.md` rows, memory.**

## 2. Tokens (all in `sam.py`, drawn in 1080p units; the 4K canvas is scaled ×2)

| What | Value |
|---|---|
| Page | `#010109` at the top to `(40, 41, 47)` at the bottom, faint still vertical streaks 50–90 px apart that fade out by mid-height (`page_image`) |
| Blue (the one accent) | `(94, 183, 244)`; red only for "blocked / struck out"; coral only for the machine's cursor tag |
| Type | Urbanist variable: 300 running text, 600–700 emphasis. Caveat variable for handwritten notes; it has no ʻ, so `_fix` swaps in ‘ |
| Tiles | 512 px squircles, shown at 120–200 px with the name under; lit = a blue outline; `dark_tile` for things with no logo (`dashed=1` = not built yet) |
| Caption | 54 px, centred at 85.5 % of the height, at most two lines, one emphasised phrase in blue 600; the lower half of the picture dims under it |
| Punch-in | 115 % about (47 %, 34 %), as a hard framing for the whole caption segment |
| Face under a page change | blur σ 26, 50 % darker, drifts 18 px up |

**Timings (v2, the ones to copy):**

| Move | Time |
|---|---|
| An object arriving (`pop`) | 0.5 s, from 90 % and out of a 6 px blur, cubic ease-out, starting 0.1 s before the word; no overshoot |
| Face → page | face blurs 9 frames (`T_PRE`), page cross-fades 8 (`T_BG`), content rises 80 px out of blur over 20 (`T_IN`) |
| Page → face | content leaves 10 (`T_OUT`), page fades 8 (`T_BGOUT`), face clears 18 (`T_BACK`) |
| A move inside a page (`move`) | 0.85–0.9 s, sine in-out |
| Caption | each word fades 7 frames on its own time; the line leaves over 12 |
| White flash (one per clip) | 13 frames up, 5 white, 13 down, placed in a pause |
| Dip to black (one per clip) | 0.38 s out, 0.14 s black, 0.42 s in |

## 3. The moves, as recipes (function names in `_work/cldinst1/render.py`)

Every page is one function `pN(c, t)` that draws its whole state at time `t`; `PAGES` lists `(t_in, t_out, fn, from_black)` and the frame code does the transitions. Objects inside use `popped(c, t, T0, cx, cy, size)` (an `FX` or `None` before the word).

| He says | Move | Where |
|---|---|---|
| A question to the viewer ("Bu video oʻzi kim uchun?") | punched-in, dimmed face; `Caption` word by word, the question phrase blue | `CAP1`, `PUNCH` |
| "X builds a thing, hands it over, sells it" | tile → a dashed "not built yet" tile that parts fly into and make solid → a small copy docks on the customer's tile → a blue $ flies back | `p1_row_a` |
| "or your blog, your company's account … connected to AI" | the first row shrinks up and dims; two rebuilt Instagram headers; a badge lands on each; dotted lines with travelling dots run on "ulab" | `p1`, `profile_card`, `sam.dotted` |
| A named list of tools → one target, "step by step" | one tile per name, lines merge, three number chips light on the three syllables, dots flow into the target on the verb | `p2`, `sam.num_chip` |
| "you won't need X or Y" | on the face: X left of the head, Y right, each on its name; grey on "kerak"; crumble on "boʻlmaydi" | `fo_platforms`, `sam.crumble` |
| "our AI agent does that job in Instagram … for free" | a rebuilt DM thread: the customer writes, the agent tile connects, typing dots, the reply types at speaking speed; then a price card with the old thing struck in red and "$0" | `p3`, `bubble`, `sam.typed` |
| "like and subscribe" | YouTube's own white channel bar low over the chest; the cursor clicks like (thumb fills, 20 → 21), then subscribe (black pill → grey "Obuna boʻlingan" with a bell) | `fo_like_sub` |
| "in the previous video we …" | from black: that video as a card (real thumbnail, length chip, title, channel); it slides aside and the thing it taught is drawn beside it | `p4` |
| "many people watched it and are using it" | the one profile becomes 15; the length chip lights; a red progress bar runs; badges land in waves; blue rings on the verb | `p4`, `track` |
| "to connect A to B we need permission from M" | A ··· M ··· B: the line stops at M, a red lock lands on it, a handwritten note with a curved arrow | `p5a`, `sam.arrow`, `sam.hand` |
| The same idea said again on the face | caption, plus the M tile with its lock beside his head | `CAP6`, `fo_meta_lock` |
| "we won't click through every button ourselves" | a checklist with a button per row; his plain cursor clicks rows faster and faster; on "we won't" it greys, crumbles and the ticks undo | `p5b`, `checklist` |
| "the AI does all of it through (feature)" | blue outline round the whole list; it slides aside; the AI tiles; a chip naming the feature; a cursor tagged "Claude" ticks rows in blue | `p5b`, `sam.cursor(tag=…)` |
| "what is (feature)? your AI can control your computer, browser, any app" | the real settings row opens the page big, then one object per noun; the tagged cursor does one small real action in each | `p6_overview`, `rc_row`, `draw_computer`, `draw_browser` |
| "so we switch it on" | macro on the switch (everything else blurs and dims), his cursor clicks on the word, it turns blue | `p6`, `sam.toggle` |
| "and leave the AI to do it" | the one white flash, in his pause; the machine working alone: checklist beside a browser, the tagged cursor fills a form and the rows tick | `p6_work_body`, `meta_page` |

**Recurring objects for the rest of the series:** the 7-row Meta checklist, the cursor tagged "Claude", the Remote Control row, the Meta tile with a lock. Keep them identical so the viewer recognises them.

**The frame code (copy it whole, `soft()` and everything from `face_overlays` down):** `is_plain(t)` passes untouched frames straight through; `compose()` builds the full-size layers on the arrays and returns what Skia should draw on top; `soft()` draws blurred or faded page content at half or quarter size; `render_frame` ends with the flash and the black dip as array blends. `render.py still <t>`, `preview <times>` and `full OUT f0 f1` are the entry points.

## 4. Lessons

1. **Time one frame of each kind before a 4K render.** The first full render ran at 3–4 s a frame (about 2.5 hours) and had to be stopped. Skia's raster backend at 4K: a full-frame blend 0.2–0.5 s, a colour filter 0.5 s, a scaled draw 1.3 s, a σ 52 blur 3.8 s, a blurred full-frame `saveLayer` 3–4 s. Full-frame work belongs on the arrays (copy, `np.take` LUT, PIL `resize(box=…)`, uint16 blends, a 4× box-average before any blur); Skia draws only what sits on top. After the rewrite: 0.07–0.4 s a page frame, 1–1.8 s a transition frame.
2. **Two chunks at a time, no more.** With about 6 GB free, two 4K chunks in parallel ran at about 3 frames a second in total; more would have run out of memory.
3. **Ask for the user's real accounts up front.** v1 had a made-up company and an avatar cropped from the footage; the user had screenshots of both profiles and did not like his face crop ("dont use my cute pout pic"). Ask for the Instagram header, the Telegram chat row and the YouTube row before designing.
4. **The skill's measured frames are too fast for this user.** 7-frame pops and a 13-frame page arrival read as "kind of fast … not giving transition smooth". The v2 table in §2 is the pace to start from.
5. **A clean face reads as "nothing happening".** The skill says announcements and bridges stay on the clean face; the user wants a caption or one small object beside the head there. Budget one per face-only stretch longer than about 2 s.
6. **Short gaps look like bugs.** A page that opened 0.3 s before its first word, or an object that arrived 0.4 s after the page, read as an empty page. Open the page on the first object's word (`FRIL`, `A_IG`, `P2`'s start were all moved).
7. **A caption stops where the words stop being certain.** At 0:56 whisper gave nonsense and MMS only ranked candidates; the caption ends at the last sure word ("sal-pal qiyin") and the user confirmed it. Never put a guessed word on screen.
8. **Whisper on this voice:** "qanaqa qilib" → "kanak klip", "ManyChat" → "mini chat", "ChatGPT" → "chaji pichi". Listen for product names; spell them phonetically for MMS and keep the real spelling for the screen.
9. **Mux without `-shortest`.** The source's audio is a few ms shorter than its video and `-shortest` dropped the last 3 frames.
10. **Measure untouched frames on the real Y plane.** Decoding both files with `-pix_fmt gray` gave a false 35.5 dB; `-pix_fmt yuv420p` and taking the Y plane gives 45 dB.
11. **Logos arrive in every state.** Opaque with a baked checkerboard (Meta: cut by saturation), black on white (ManyChat: kept on a white tile), a squircle inside a white circle (ChatPlace: cut the inner squircle, inset 3 px). Check the alpha extrema of every file.
12. **Patch scripts go through the Write tool.** A Bash heredoc containing `'''` fails in this shell; write the script to the scratchpad and run it. `tail -n 1`, not `tail -1`.
13. **A parallel session can carry a correction.** The subscriber count ("6,99 ming") came from another session while v2 was being rewritten and was overwritten once. Re-read the file before a large rewrite, and grep for such strings before rendering.

## 5. Checklist for the next cldinst clip

- [ ] Stills of the first and last frames; does it continue from the previous part's last sentence?
- [ ] Transcript by whisper + hand + MMS; product names checked by ear; unsure words listed.
- [ ] `motion_scenario.md` with a word for every object; a caption or a small object on every face-only stretch over 2 s.
- [ ] Assets asked for in one numbered list with defaults, including screenshots of any account that appears.
- [ ] Copy `sam.py`, the frame code, `sfx.py` and `prep.py`'s `tile()` / `circle()` from `_work/cldinst1/`; reuse `assets/` (tiles, `avatar.png`, `ustoz.png`).
- [ ] Keep v2's timings; reuse the checklist, the tagged cursor, the Remote Control row and the Meta lock as they are.
- [ ] One still per page, shown to the user before rendering.
- [ ] Time one frame of each kind; render two chunks at a time; join; mux without `-shortest`.
- [ ] Verify: frame count, untouched frames on the Y plane, the seam, a sheet from the delivered file.
- [ ] On delivery, list every wording and stand-in that was mine.
