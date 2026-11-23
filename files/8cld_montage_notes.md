# 8cld: Claude course, the Pro plan (2026-11-18)

**Brief:** from the main Claude-course session: montage `8cld` in the clusag look (the `clusag-styling` skill, 1cld as the model), one session per clip, renders through the shared queue. The plan (`_work/8cld/motion_scenario.md`) went out with defaults and no required assets; the user answered a bare "yes, build it", then (through the main session) "run other renders automatically one by one", so the render was queued after my own full-size check of the preview, without a second stop.

**Files:** source `sources/Claude-Course/8cld.mp4` (3840×2160, 29.97 fps, h264, 812 frames, 27.09 s, 83 Mbps, voice peak −1.4 dB). 1cld's blue room. For 0–4 s he reads the price off the laptop. **No jump cuts**: the top scdet score is 0.44 at 17.05 (a hand move; 1cld's real cuts scored 1.75+), so both face returns are plain window-outs placed in his pauses. Head + sway x ≈ 1600–2550, top y ≈ 280, chin ≈ 1100; hands sweep wide at 10, 16, 18 s. Pipeline `_work/8cld/`: `prep.py`, `render.py` (imports `../clusag_kit/kit.py`, as 1cld), `sfx.py` (1cld's), `deliver.py` (both muxes + checks), `make_text.py` → `text.json` → `align_mms.py` → `transcript.txt`, `whisper_segments.py` / `whisper_prompted.py` / `whisper_try.py` / `whisper_try2.py`, `mms_score.py`, `stills.py`, `motion_scenario.md`. Renders in `output/cld/`: `8cld_montage.mp4`, `8cld_montage_no-sfx.mp4`.

**Transcript:** whisper large-v3 on the GPU (through `_work/cld_heavy.py`), no prompt and with the neutral Uzbek Latin prompt, then each doubtful span alone in uz / ru / auto (`whisper_try*.py`); `mms_score.py` ranked readings by MMS CTC loss (not decisive: it prefers shorter text). Corrected by hand, then MMS_FA. MMS matched the RMS silences at 5.85–6.15, 7.75–8.05, 12.85–13.25 (whisper ran ~0.35 s early, as on 2cld). The ru and auto decodes showed he says **"Pro planni" twice** (23.45 and 24.41); without the first one MMS had squeezed the last sentence.
Doubtful: "lekin oylik turadi, siz" (3.3), "shu mumkin" (7.3), **"haftalik, yuzichini, bir martalik, uch martalik"** (9.6–11.8, on screen as 1 then 3 uses a week), "boya aytib oʻtganimdek" (14.5), "tarzi" (19.2). He says "90 foizi, 99 foizi" (whisper 0.95 on 99).

## Look (clusag's, as 1cld)

- The clusag kit unchanged (imported): page `(245, 244, 237)`, cream cards, ink, Claude orange the only accent, green ✓; Source Serif 4 + Inter. The terminal's text is Consolas (`C:/Windows/Fonts/consola.ttf`, registered as `kit.TF["mono"]` in `render.py`).
- Motion: one soft entrance; the window-in (0.78 s) / window-out (0.55 s); `push_scenes` (0.6 s); motion blur on the window moves, the push, the toggle glides and the cursor moves.
- New pieces in `render.py` (overrides, the kit untouched): `s_price` (the Pro card with an "Oylik · Yillik" segmented toggle, a rolling serif price, month chips), `my_composer` (the kit's composer with a named model chip + chevron: the kit's says "Opus 5.5"), the model menu, the week strip, `padlock` / `lock_badge` (a padlock whose shackle lifts and swings open, then a green ✓), `tile_claude_code` (an ink terminal), `tile_connectors` (Notion / Calendly / GitHub rows with clusag3's switch), `tile_functions` (a ring gauge 0 → 90 → 99 %), the dashed "?" slots.
- Assets: Claude's tile (clusag5), Notion + Calendly crops (clusag3), Lucide github / calendar / check / sparkles / chevron-down / lock + the rail's two. Nothing downloaded.
- **≈ 83 % B-roll** (22.6 of 27.1 s), more than 1cld's 73 %: the price talk at the start is read off the laptop, so it's a page from frame 0.

## Timeline

| Time | Word | What happens |
|---|---|---|
| 0.00–6.15 | B1 | window-in from frame 0. The **Pro card** (cream, 2028 px wide: Claude tile, serif "Pro", "Oylik · Yillik" toggle); **$20 / oy** lands on "20 dollar" (0.24) with grey "har oy"; the cursor comes in on "hozir mana" and clicks **Yillik** on "17" (1.94): the price rolls to **$17**, "yillik toʻlovda"; an orange underline on "koʻrsatib" (2.56); on "oylik" (3.62) the cursor clicks **Oylik**: back to $20, "har oy", the price bumps on "20 dollar" (4.28); three chips "1-oy / 2-oy / 3-oy −$20" drop out on "sizdan yechib oladi" (4.90–5.18). The window-out ends in the pause before "Va" |
| 6.20–8.40 | "Va bundan siz nima olasiz" | right of the head: cream card, Claude tile + grey "Pro", serif "Bundan nima / olasiz?" word by word, orange "?" disc on "olasiz" (7.12) |
| 7.62–13.10 | B2a | window-in; claude.ai (rail + composer, drawn 1.3×), a "Pro" chip on top; on "Fable" (8.62) the model chip opens the menu (Fable [Pro] · Opus · Sonnet · Haiku), the Fable row lights, ✓ on "modelini", the chip reads **Fable**; on "haftalik" (9.58) the **Haftalik** week strip (Du Se Ch Pa Ju Sh Ya); Du lights with Claude's spark on "bir" (10.69, "1 marta"), Ch + Ju on "uch" (11.29, "3 marta"); ✓ on "ishlatib koʻrsangiz" (11.80) |
| 13.10–24.10 | B2b | push; the **Pro container** opens on "uning ichida" (header: Claude tile, serif "Pro", "$20 / oy", orange **"Pro planni olish"** button); three dashed "?" slots on "har qanaqa"; **Claude Code** (ink terminal, `> claude` types) on "Claude Code" (15.28), **Connectors** (Notion, Calendly, GitHub, switches flick on) on "Connector" (15.86), **Funksiyalar** (ring gauge **90 %** on "90", **99 %** on "99") on "Claude'ning" (16.88), each with a padlock badge; "Pro" in the header turns orange on "Pro planni" (21.17); the cursor clicks the button on "olish" (21.79); the padlocks spring open on "ochsangiz" (22.39–22.63) and become green ✓ on "boʻladi" (22.70–22.94), tiles green-edged. The window-out ends in the pause between his two "Pro planni" |
| 24.38–end | "Pro planni ochganingizdan soʻng, sizga Claude limit beradi" | left of the head: cream card, green "✓ Pro" chip, grey "ochilgach" on "soʻng"; the card grows; Claude tile on "Claude" (26.17), serif **"Limit"** on "limit" (26.50), an orange meter fills to full on "beradi" (26.64–27.02). **Held to the last frame** for 9cld |

## Placeholders and my wording (not his)

"Oylik · Yillik", "/ oy", "har oy", "yillik toʻlovda", "1-oy / 2-oy / 3-oy −$20", "Pro" (grey label and chips), "Bundan nima olasiz?" (from his "bundan siz nima olasiz"), the model menu "Model: Fable [Pro] · Opus · Sonnet · Haiku" (no versions), "Sonnet" as the chip before Fable, "Haftalik" (his word), "Du Se Ch Pa Ju Sh Ya", "1 marta / 3 marta", "$20 / oy", the terminal (`claude`), "Connectors" + Notion / Calendly / GitHub, "Funksiyalar", the "?" slots, "ochilgach", "Limit". **"Pro planni olish"** on the button is his phrase.

## Continuity

- **7cld** (automation, held on a calendar page) → 8cld opens on his face and shrinks it into the window from frame 0: a page → face join at the clip boundary, as 1cld → 2cld. 8cld's "Bu 20 dollar" (this) is the Pro plan, which 3cld announced ("pullik rejalar … bittama-bitta tushuntirib beraman").
- **9cld** opens on his face with "Keyingisi, bizda Max plan bor va Ultra plan bor" and a four-plan page (Free · Pro · Max · Ultra); at its request 8cld's Pro card uses the same build (cream card, serif name, serif price, "/ oy").
- 8cld ends on his face with the small Limit card (no "5 soat", no %), held to the last frame.

## Sound

33 sounds (`render.SFX`), loudest −26.0 dB, ≈ 1.2 per second: swish on each window move and the push; pop on $20, the "?" disc, Fable selected, the week strip, the container, each tile, the Limit; click on each toggle click and the button; tick on the underline, each month chip, two days, two switches, the 99 %, the meter; ding on the week ✓ and the tiles' ✓; thump on the padlocks springing open. Voice untouched.

## Render and checks

- Rendered by the shared queue (`_work/cld_queue.py`, READY → RENDERED): 4 parallel chunks `render.py full qK.mp4 f0 f1` at 0 / 203 / 406 / 609, joined into `video_noaudio.mp4`, 812 frames in 14 min (v2 at 19:18). `sfx.py` (33 sounds, peak −26.0 dB), then `deliver.py`: both muxes and the checks.
- Both files: 812 decoded frames, 27.093733 s like the source, 3840×2160, 30000/1001, bt709 tags, AAC 48 kHz stereo; voice peak −1.4 dB in both (as the source). 30.1 MB each (≈ 8.9 Mbps: 83 % of the clip is flat page).
- Untouched frames against the source (Y, frame i to frame i / i+1), on the delivered `8cld_montage.mp4`: frame 185 (6.17 s) 3.41 / 5.27, frame 724 (24.16 s) 3.32 / 6.09, frame 729 (24.32 s) 3.29 / 5.09: aligned, no offset; the same-frame level matches 1cld's 3.31 (the same grainy camera).
- Chunk seams: 203 (on his face, consecutive-frame diffs 0.9–1.6 like its neighbours), 406 (inside the push, on the empty page between the week card leaving and the container opening: identical frames, as designed), 609 (the held container: identical). Left edge of frames 396–415 (the push): 0 dark columns, page grey throughout (`_work/8cld/prev/v2_push_strip.jpg`).
- Checked on stills, contact sheets and the push strip; not watched in real time, the mix not listened to.

## Versions

- **v1** (18:10, not kept as final): frames 406–409 had a dark strip at the left edge (124, 56, 21, 4 columns wide), because the queue's chunk start 406 fell inside the 13.10 push and `scene()` left that edge unpainted (the bug under "For the shared docs"). Everything else checked out.
- **v2** (19:18, delivered, same file names): `scene()` paints the page before `push_scenes`. Only that line changed; re-queued, re-muxed, all the checks above re-run on the new files.

## For the shared docs

- **INDEX.md §2 / §3 / §5:** `8cld` | `sources/Claude-Course/8cld.mp4` | 27.09 s, 812 frames, 4K 29.97 | the Pro plan: $20 / $17 yearly, what it unlocks (Fable, Claude Code, Connectors, 99 % of functions), the limit | `output/cld/8cld_montage.mp4`, `8cld_montage_no-sfx.mp4` | `_work/8cld/` (render.py on clusag_kit, deliver.py) | notes `files/8cld_montage_notes.md`.
- **STYLE.md §8 / clusag-styling §4 (moves):**
  - "it costs $X; here it shows $Y (yearly); monthly it takes $X" → the plan card with an "Oylik · Yillik" segmented toggle the cursor clicks, a serif price that rolls between the two, an orange underline on "shows", month chips "1-oy −$X" dropping out on "takes it from you" (`8cld` `s_price`).
  - "you can try model X here" → the composer's model chip opens claude.ai's model menu, X's row lights with a "Pro" tag, ✓, the chip renames (`8cld` `my_composer`, `s_fable`).
  - "N times a week" → a week strip (Du … Ya), one day lit with Claude's spark per use, an "N marta" pill, ✓ (`8cld` `s_fable`).
  - "inside it: A, B and N % of the features; you unlock them by getting the plan" → a plan container with dashed "?" slots on "inside", a tile per feature on its word (a terminal for Claude Code, connector rows with switches, a ring gauge for a %), each with a padlock; the cursor clicks the plan's button on "get", padlocks spring open and turn green ✓ on "unlock" (`8cld` `s_inside`, `padlock`, `lock_badge`, `tile_*`).
  - "after that, Claude gives you a limit" (a clip ending) → a small Limit card on his face: green "✓ Pro" chip, Claude + serif "Limit", a meter filling on the verb, held (`8cld` `f2_card`).
- **Bug in the shared frame code (1cld's `scene()`, copied into every cld clip, and the skill's build recipe):** late in a `push_scenes` move the left edge (up to ~0.55·W·(1−k) px) is painted by nobody, and `render_frame` never clears `out`. So that strip shows the old pixels: **black on a render chunk's first frame** (8cld v1 frames 406–409, where the queue's chunk start fell inside the push), a faint ghost of the previous frame elsewhere, and a dark band on any preview still taken mid-push. Fix: `c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))` before `push_scenes` in `scene()` (8cld's `render.py`). It belongs in the clusag-styling skill's §9 recipe and in `_work/1cld/render.py` if that is ever re-rendered. On 2026-11-18, 2cld–7cld had no queue chunk start inside a push, and 9cld (chunk start 662 inside its 21.85 push) already had the fix (`page(c)` before `push_scenes`); 7cld and 9cld wrote the same finding up in the shared notes.
- **STYLE.md §7 (rule):** in a clip with no jump cuts, the face returns go in his pauses (the window-out ends in the silence before his next sentence); found from the RMS envelope, not from scdet.
- **CLAUDE.md "Series so far", cld row:** add 8cld to the clips list.
