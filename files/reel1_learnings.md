# reel1: how it was made, and what to reuse

This is everything learned while making the first reel in the REELS style:
- how the five reference reels were analysed
- how the pipeline was built
- the design kit with its exact numbers
- every move as a recipe (function names + constants in `_work/reel1/render.py`)
- the bugs and the user's feedback
- a checklist

The timeline (which beat lands on which word) is in `reel1_montage_notes.md`. The style itself is in `REELS_reference_learnings.md`. Read §6 below before reusing reel1 as-is: reel2 and reel3 (other sessions, 2026-10-27) changed some of its choices.

- **Source:** `sources/REELS/1.mp4`. 1080×1920, 29.97 fps (30000/1001), 45.21 s, 1355 frames, HEVC exported from Adobe. Xondamir at a wooden desk, cream T-shirt, clip mic, blue wall with a leaf-shadow gobo. Uzbek.
- **Output:** `output/REELS/reel1_montage.mp4` (voice + 36 sounds) and `reel1_montage_no-sfx.mp4`. v2 is current; v1 is replaced.
- **Code:** `_work/reel1/`:
  - `prep.py`: matte, fonts, plate, assets
  - `render.py`: v2; `render_v1.py` is v1
  - `sfx.py`
  - `motion_scenario.md`, `motion_ideas.md`
  - `transcript.txt`, `head.json`
  - `matte/`, `models/`, `assets/`, `fonts/`, `prev/`
- **Reference analysis:** `_work/reels_ref/`. Its scripts, sheets, strips, stills, audio and `reel_breakdowns.md` are summarised in `REELS_reference_learnings.md`.

---

## 1. Process, step by step

| # | Step | What was done | Time |
|---|---|---|---|
| 1 | Find the material | The brief said "reels folder, guidelines-source subfolder" → `sources/REELS/Guidline-source/1–5.mp4` (references, 720×1280 IG downloads) and `sources/REELS/1–3.mp4` (his raw footage) | 1 min |
| 2 | Analyse the 5 references | §4 below: cuts + 2 fps sheets, whisper transcripts, Gemini listening, spectrograms, frame strips, full-resolution crops, pixel grids, font comparison, the anatomy diagram. Written up as `REELS_reference_learnings.md` + `_work/reels_ref/reel_breakdowns.md` | ~1.5 h |
| 3 | User decisions | Keep the glow for reels; match the reference's sound density | |
| 4 | Probe his clip | Format, 1355 frames, voice peak −1.5 dB, first and last frames (he talks from frame 0, no black frame) | 1 min |
| 5 | Words | `audio16k.wav` → `transcribe_gemini.py … gemini-3.1-pro-preview` (2 chunks) → `align_mms.py`: 119 words, 11 sentences | ~2 min |
| 6 | Beat map | One layout per clause, by the reference's rule (§2 of the style doc). Cuts land 2 frames before the clause's first word (`cut()`) | |
| 7 | Prep | `prep.py matte` (RVM ONNX, 102 ms/frame, 138 s), `fonts` (static Inter cuts via fontTools), `plate` (procedural paper + palm fronds), `assets` | ~3 min |
| 8 | Build | `render.py`: argon2's helpers (easing, `pop_k`-style pops, Skia text, motion blur, io) + the new reel kit (§3) | |
| 9 | Previews | Contact sheets of ~14 frames, plus a sheet of **the frame right after every cut**. 4 bugs found (§5) | ~5 s per sheet |
| 10 | Style frames → STOP | `prev/style_frames.jpg`: one frame per layout. The user answered: render; "my Telegram" = `creatives/telegram-channel.png`; plugin cards "rebuilt" | |
| 11 | Telegram from the screenshot | Avatar circle found from the bbox of non-background pixels, cut with a 4× supersampled ellipse mask; theme colours sampled (#12181F, #1A222C, #78BAF4) | 2 min |
| 12 | Render + sound + mux | `render.py full` (v1 ~11 min under load, v2 ~5 min) → `sfx.py` → two ffmpeg muxes. Checked frames, duration, peak, plus a contact sheet decoded from the final MP4 | ~15 min |
| 13 | Write-up | notes, `STYLE.md` §2/§7/§8 rows, `INDEX.md`, memory | |
| 14 | Feedback round 1 → v2 | 7 points (§5, lessons 13–19): rebuilt, previewed, re-rendered. `render_v1.py` kept | ~1 h |

---

## 2. The reel kit: tokens and geometry (1080×1920)

### Colour

| Token | Value | Use |
|---|---|---|
| `ACCENT` | `#0083FC` (0, 131, 252) | title/chapter box, accent words on light, card edge, pills, ✓ |
| `ACCENT_DK` | (84, 168, 255) | accent words and highlights on dark (with glow) |
| `BEAM` | (170, 214, 255) | border beam |
| `INK` | (11, 15, 17) | text on the plate and on white |
| plate | #E2E9EF + grain + leaf shadows (14 %, cool (150, 166, 182)) | split background |
| `CHAPTER_BG` | (253, 253, 253) | white chapter |
| terminal | bg (15, 15, 17), row (26, 26, 31), text (232, 232, 235), dim (138, 138, 147), welcome-box border Claude orange (217, 119, 87) | Claude Code look |
| `SEL` | (189, 220, 255) | text selection sweep |
| `GREEN` / `RED` | (52, 199, 89) / (255, 69, 58) | done, BEPUL / strike, ✗ |
| CTA yellow | top (255, 253, 223) → (252, 237, 81), glow in the same yellow | "zoʻr plagin", “UCH” |
| Telegram dark | bg (18, 24, 31), panel (26, 34, 44), row (33, 43, 56), link (120, 186, 244), sub (139, 152, 166); edge `TG` (42, 171, 238) | his channel card |

### Type (`_work/reel1/fonts/`, made by `prep.py fonts`)

| Role | Font | Size |
|---|---|---|
| captions, titles, chapter heading | **InterDisplay-Bold** (opsz 32, wght 720; v1 used SemiBold 620) | captions 74, title ≤ 76 (auto-fit to 980 px), heading 84 |
| accent words | **DM Serif Display Italic** + hairline stroke `size × 0.022` (faux bold) | × 1.14 the caption size |
| CTA / big yellow | InterDisplay-ExtraBold (wght 820) | 124 ("zoʻr plagin"), 210 (“UCH”) |
| UI in cards | Inter 400 / 500 / 600 (opsz 14) | 18–40 |
| terminal | SF Mono (system `/System/Library/Fonts/SFNSMono.ttf`) | 17–22 |

DM Serif has no ʻ / ʼ, so `fix()` swaps in ‘ ’. Inter has every Uzbek letter.

### Geometry

| Layout | Numbers |
|---|---|
| **full** (his own video) | Frame untouched + a floor gradient 0 → 52 % black from y 860. Captions centred at **y 1000** (below the neck) with a dark halo. v2 intro: white title baseline 178 + box top 202; hook terminal x 160–920, y 1130–1543 |
| **split** | `plate.png`; window x 78–1002, top **1300**, radius 60, running off the bottom. Footage **1:1** at (−14, 800) (v1: ×1.10); source row 500 on the window edge; pop-out above y 1301.5; card x 117–963, y 240–922; caption centre 1045 |
| **white** | heading baseline 615, box top 642, card top 795 (block centred, `CH_SHIFT` 270); caption 98 px under the card |
| **take** | card x 90–990, **centred on y 900** (`TAKE_CY`), caption 96 px under it |
| card base unit | Every card is drawn in a base 846-wide space and scaled by `place()`. Heights: hook 460, plugin 440, setup 682, profile 700, diff 682, graph 682, Telegram 760 |

### Card frame (`card_frame`)

- radius 21
- shadow: blur 26, alpha 0.20, offset y 12
- accent glow: **outer** blur 13 at 0.42
- edge: 2.6 px at 0.95
- macOS chrome: bar 54 px, lights at x 30 / 53 / 76, title Inter Medium 20
- **beam**: a dashed stroke `[150, per/2 − 150]` round the rrect, phase `−495 px/s × t`. Two passes (blur 4.5 at 0.55 and blur 2.2 full), so two streaks run opposite each other

### Captions

- **Phrases:** 1–3 words, from `PHRASE_PLAN`.
- **Word entrance:** each word appears 1 frame before its spoken start: fade 0.10 s, blur 3.5 → 0.
- **Accent words:** serif, blue (light background) or lifted blue + glow (dark background).
- **Glitch words** ("Yoʻqotib", "emas"): red/cyan copies offset ±9 px, flickering for 0.16 s.
- **Layout:** auto-fit to 960 px. Positions are fixed for the whole phrase, so the line doesn't shift as words arrive.

---

## 3. The moves, as recipes (all in `_work/reel1/render.py`)

### Layout engine

- **Timeline:** `SEGS` lists `(t0, t1, layout, scene)`, with cuts from `cut(word_start)` (2 frames early, snapped to the frame). `seg_at(t)` picks the segment; `compose()` routes it to `draw_full_scene` / `draw_split` / `draw_white` / `draw_take`.
- **Retiming:** all beat times are named constants at the top, each commented with its word. Change them and `sfx.py` follows through `SFX`.

### Full shot (`draw_full`, `draw_full_scene`)

- His frame drawn 1:1, plus the floor gradient.
- Light text gets `halo=` (a black blur, `size × 0.22`, behind the glyphs) so it reads on the cream shirt.

### Split + head pop-out (`draw_window`, `cutout`)

1. Draw his footage clipped to the window rrect.
2. Draw `cutout(frame, fi)` over it, clipped to y < window top + 1.5. That's his head band (source rows 0–720) with the RVM alpha, premultiplied in numpy.
3. The head above the edge is the matte; the part inside the window is the real footage, so the seam is invisible.

### Chapter (`draw_chapter`, `accent_box`)

- "Plagin" fades in (0.10 s).
- `accent_box` grows from an 8 px line to full width (`ease_out_cubic`, 0.17 s); then its serif text wipes in left to right through a clip rect, fading with it.
- The listing card comes in with `card_in` (3 frames + scale 0.965 → 1).

### Takeover (`take_box`, `backdrop`, `take_cards`, `draw_take`)

- **Layer:** the cards are drawn into a transparent layer.
- **Backdrop:** that layer, scaled about the card centre by `max(W/w, H/h) × 1.12` (cover), drawn at 1/8 resolution, blurred (σ 4.5 there), upscaled, brightness ×0.36 (+6/255), radial vignette 0.45.
- **Chapter → takeover:** the box lerps from `CH_BOX` to `take_box(key)` over 0.30 s (`ease_out_cubic`) while white crossfades to the backdrop in 0.13 s.

### Card moves

- `place(c, box, bh, draw, a, scale, dx, dy)`: base-unit cards anywhere.
- **Push:** the old card `dx = −k(W+60)`, the new one `dx = (1−k)(W+60)`, `ease_in_out_cubic`, 0.32 s, 12 blur samples.
- **Drop away:** `dy = k × 560` with `ease_in_cubic`.

### The cards

| Card | Function | Recipe |
|---|---|---|
| Hook terminal | `card_hook` | Welcome box (`term_head`, ✻ drawn by `asterisk`), `typed()` command + `caret`, numbered rows that slide up (`ease_out_cubic` 0.24 s, 18 px), `spinner` → `check_badge` on the count word |
| Plugin listing | `card_plugin`, `plugin_icon` | Icon tile (Claude logo / eye with a blink / graph glyph), name, author, 2-line description, Install + chips. "Official" pill pops (`pop_k` + `scaled`), then a `ring` draws on; `sweep_hl` over "by Anthropic" |
| Setup terminal | `card_setup` | Typed command, analyse spinner → green dot, "└ Next.js · …", rows land on their names, ✓ ✓ ✓ 0.10 s apart, result pill with glow |
| Profile | `card_profile`, `chips_row` | Chips pop 0.12 s apart; 24 hour bars rise in a 0.012 s wave; tone chips; learning bar `ease_in_out` → "Toʻliq oʻrganildi" in green |
| SKILL.md diff | `card_diff` | File name sweep, "avtomatik" pill with a spinning arc, the old line turns red and gets a strike drawn in 0.18 s, + lines typed on green rows, version odometer (old slides up and fades, new rises from below, 0.18 s), "↑ yaxshilandi" |
| Graph | `card_graph`, `node_pos` | Scan bar down the tree; dots stagger 0.035 s; files fly from row to node (0.42 s each, 0.07 s apart); edges draw on 0.25 s each; split part: Claude node pops, nodes pulse, red ✗ (two strokes) over "barcha fayllarni oʻqish", glowing path along `PATH_NODES`, found pill |
| Telegram | `card_tg` + the launch in `take_cards` | The logo pops (`pop_k` 0.22 s) and grows ×1.5 while fading; the card scales 0.16 → 1 out of it (0.32 s, 12 blur samples); the post slides up 260 px with `ease_out_back 1.3`; link rows use `plugin_icon`; name sweep; BEPUL stamp (1.7 → 1, −22° → −10°, then a 6 % pulse) while the card dips 3 %; the cursor glides to link 1 and clicks; the row ripples |
| Reels save (v2) | `reels_ui`, `mascot_pose`, `draw_mascot`, `laptop_point`, `reels_cursor`, `save_toast` | White icons get a `shadowed()` DropShadow layer. Column x 984: ♥ 1150, 💬 1290, ➤ 1425, 🔖 1558, ⋯ 1672. Header "Reels" + camera, account row, progress bar = t/END. The critter hops on an arc (x from W+180, 240 px high, `ease_out_cubic`), squashes ×1.12 / 0.84 on landing, bobs 4 px. The cursor grows out of its laptop (0.35 → 1, `ease_out_back`); the click fills 🔖 + ring burst; the critter jumps 90 px with stretch. Pixel art drawn with `FilterMode.kNearest` |

### Captions (`PHRASE_PLAN`, `build_phrases`, `draw_captions`, `draw_word`)

- **Plan:** per sentence, `(n_words, accent indices, glitch indices)` or `("SPECIAL", n)` for words drawn by a scene (the close-up line, the CTA). `build_phrases` asserts the counts match `transcript.txt`.
- **End times:** a phrase ends at the next phrase's start or at a SPECIAL barrier, whichever is first.
- **Cut gate:** `draw_captions` skips any phrase that started before the current segment, so **a caption never crosses a cut**.
- **Style per layout:** `caption_style(seg)` returns the y, ink, shadow and dark flag.

### Close-up line and CTA (`draw_close1`, `draw_cta`, `yellow_shader`)

- "eng" in white serif with a halo; "zoʻr plagin" in yellow ExtraBold with a vertical gradient, halo and glow that blooms over 0.22 s, scale 1.14 → 1 in 0.13 s.
- The CTA: "kommentga" in serif with a white → grey gradient at 1043; “UCH” at 1236, landing on "uch" (1.16 → 1), held to the end.

### Motion blur (`MOVES`, `blur_samples`, `render_frame`)

- Half-frame shutter.
- Samples: pushes 12, glides 10, the Telegram open 12, the critter hop 8, pops 4–5, the cursor 6.
- Everything else renders once.

### Sound (`sfx.py`, levels in `render.SFX`)

- **New synths:**
  - `whoosh`: noise with its band moved per 1024-sample block by FFT shaping, centre 600 → 2600 → 1200 Hz, envelope sin^1.6, 0.32 s
  - `typing`: 18 ms clicky bursts every 45–70 ms + a 180 Hz thump
  - `ding`: 1320 + 2645 + 3960 Hz, 0.16 s decay
  - `sweep`: a rising 1.8 → 4.4 kHz band, 0.2 s
- **From argon2:** pop, tick, click, clunk.
- **Levels:** −25 to −31 dB under a voice peaking at −1.5. Pan toward the element. The mix peaks at −1.2 dB.
- **Count:** 36 sounds in v2.

### Prep (`prep.py`)

- **matte:** `onnxruntime` CPU on `models/rvm_mobilenetv3_fp32.onnx`. Inputs `src` [1,3,H,W] 0–1, `r1i–r4i` starting as zeros [1,1,1,1], `downsample_ratio` 0.25. The recurrent states are fed back each frame. Saves `matte/NNNN.png` for rows 0–720 only (23 MB) and `head.json` (hair top 360–396, head x 465–612).
- **fonts:** `instancer.instantiateVariableFont(TTFont("Inter[opsz,wght].ttf"), {"opsz": 32, "wght": 720})`, then print the coverage of ʻ ʼ ‘ “ per font.
- **plate:** base colour + two-scale noise + 4 procedural palm fronds (`leaf_frond`: a curved midrib, 15 lanceolate leaflets per side), blurred σ 7 + 5, multiplied in at 14 % with a top fade.
- **assets:** Claude and Telegram logos from `_work/1.2/assets`; `mascot.png` = `emojis/claude-mascot2.png` cropped; `tg_avatar.png` cut from the screenshot (circle from the bbox of non-background pixels, inset 2 px, 4× supersampled mask).

---

## 4. How the references were analysed (reusable for any new reference)

All in `_work/reels_ref/`:

1. **`analyze.py N`:** decode at 90×160, mean luma diff + 8×8×8 colour-histogram distance per frame. "Jumps" are frames above max(6, 3 × neighbour median + 2). Writes `N_cuts.txt` and 2 fps 6×3 contact sheets. Single-frame spikes are hard cuts; multi-frame ramps are animated transitions.
2. **`transcribe.py`:** faster-whisper large-v3 (cached) for **English**, with word timestamps. Use Gemini + MMS for Uzbek.
3. **`audio.py` / `specz.py`:** mid (L+R) and side (L−R) spectrograms. The voice is mono, so side energy means added music or SFX. The quietest 20 % of frames show the music bed (≈ −28 dBFS, bass, side energy).
4. **`describe_gemini.py`:** sends the mp4 inline and asks for the music + every SFX as JSON. ⚠ For longer clips **Gemini writes times as m.ss** (0.16 = 16 s) and rounds them. Check against the spectrogram. 62 kb/s HE-AAC leaks voice into the side channel, so only whooshes on cuts confirmed cleanly.
5. **`strip.py N name t0 t1 cols step width [--crop]`:** every frame of a move, labelled. This is how the durations were measured (title build 0.45 s, push 0.3–0.4 s, counter 0.93 s, beam 330 px/s at 720).
6. **`still.py N name t… [--crop] [--scale]`:** full-resolution crops for type, hair edges and borders.
7. **Pixel-grid overlays** (`stills/grid_layouts.jpg`) to read positions; colours by median patch, or the most saturated / darkest 2 % of a region for text.
8. **Font matching:** render candidates beside the reference crop (`stills/font_compare*.jpg`) and compare proportions (width / cap height), not just letterforms.
9. **`anatomy.jpg`:** the layouts annotated, for the user.

---

## 5. Lessons

Technical:

1. **The takeover backdrop must cover the frame.** Scaling the card ×3.4 about a fixed point left the bottom half black. Scale about the card's own centre by `max(W/w, H/h) × 1.12`.
2. **A caption never crosses a cut.** Without the segment gate, the last phrase lingered 1–2 frames into the next layout ("saqlab qoʻying" on the white chapter, "Graphify" on the close-up). The reference's chapter frames start clean.
3. **Special captions are barriers.** "mana shu listdagi" stayed under "eng zoʻr plagin" until `build_phrases` ended phrases at the SPECIAL's first word.
4. **Check the frame right after every cut** in previews, not only mid-beat frames. That's where bugs 2 and 3 showed.
5. **Count the sounds against the reference before the stop.** The first pass had 53 (2× the reference); trimmed to 34, and 36 in v2.
6. **Light text on a light shirt needs a halo.** White captions vanished on his cream T-shirt; a black blur (`size × 0.22`, alpha 0.5–0.6) fixed it without a box. Yellow needs it most.
7. **1080-wide footage can't punch in like the reference** (it uses ×1.65 from 4K). ×1.55 + sharpen was usable, but the user found it too close anyway.
8. **Matte only what you draw:** the head band (rows 0–720) is 23 MB instead of GBs. RVM's hair edges are clean on a light plate, and nothing else needs the matte.
9. **Uzbek in display fonts:** check ʻ U+02BB and ʼ U+02BC in every font (`prep.py fonts` prints it). DM Serif lacks them → ‘ ’.
10. **Skia recipes:**
    - faux bold = `kStrokeAndFill_Style` + a stroke of `size × 0.022`
    - sharpen = `ImageFilters.MatrixConvolution` 3×3
    - white icons on video = a `DropShadow` saveLayer
    - `clipRRect(rr, ClipOp.kIntersect, True)`
11. **zsh:** `echo =====` fails (`=word` is command expansion). Use `-----` as a divider.
12. **Glyphs missing from the fonts** (✻, ⚡): draw them (`asterisk`) or drop them; never rely on a fallback font.

The user and the process:

13. **"My head is very big, not that close a shot":** frame him **1:1** in the split, and use his **full shot** instead of crops.
14. **"In the intro, everything should be in my own video":** reel1 v2 put the hook on his footage. reel2 v3 later reversed this as the series default (§6).
15. **"Save the video" = Instagram Reels + a mascot + a mouse click on save.** Built as concept 1 of four in `motion_ideas.md`; the user asked for ideas, so the alternatives were written down too.
16. **"Text a bit bolder":** one weight step (SemiBold → Bold) plus a faux-bold serif. Not ExtraBold, not outlines: reel2 learned that heavy outlined words read as "AI".
17. **"At 6 s the animation isn't in the middle":** centre chapter blocks and takeover cards vertically.
18. **"The text should be below my neck":** full-shot captions at y ≈ 1000 (≈ 0.2 face-heights under the chin), not right under the head.
19. **"A better Telegram animation":** make the app *open* (logo → screen), have content *arrive* (the post slides up), and *use* it (cursor tap), each on its word.
20. **Ambiguity:** reel1 v2 guessed the dictated readings of 7 points without asking, and the user accepted v2. reel2 then showed that when a correction has two readings, **render stills of both and ask** before a full render (memory: `ambiguous-feedback-show-stills`).
21. **Keep each version runnable** (`render_v1.py`), so a rejected change is a file copy, not a re-edit.
22. **Parallel sessions edit the shared docs mid-job** (`STYLE.md` §7, `INDEX.md`, `CLAUDE.md`, `REELS_reference_learnings.md`). Re-read §7 before a full render; don't edit a doc another busy session is writing.

---

## 6. What later reels changed (read before reusing reel1 as-is)

reel2 and reel3 were built from this kit by other sessions on 2026-10-27. Their user feedback overrides some of reel1 v2:

| reel1 v2 does | Now (reel2 v3 / reel3) |
|---|---|
| Hook on his full video, white title at baseline 178 | **Hook = the reference split** (title + card on the plate, him in the window, head popping out). The user picked it over a full-video hook in reel2 v3 |
| Title at the very top; a fake Instagram "Reels" header (y 128), account row (y 1752–1830) and progress bar (y 1904) in the save beat | **Instagram crops and covers the top ~190 px and the bottom**: keep titles and banners out of them. Banners go on top at y ≈ 196, ~840 wide. A fake Reel UI inside a real Reel would sit under Instagram's own |
| The Claude critter on the save beat (asked for in reel1) | **No mascot unless asked** (removed in reel2) |
| Account row shows "Xondamir Xolmurodov" | His Instagram is **@xondamir.ai** (same avatar) |
| Rebuilt dev cards in the series' white/dark | Product cards in **the product's own paper, ink and type**, flat meters, no emoji (reel3, "cards but not AI slop") |
| Gemini for words | Gemini's credits ran out on 2026-10-27; the fallback is **whisper large-v3 + hand fixes + `align_mms.py`** (`CLAUDE.md`) |

The current recipe for a new reel is `REELS_reference_learnings.md` §12 and reel3's assembled `_work/reel3/render.py` (see `INDEX.md` and memory). reel1 is the original kit.

If reel1 should match reels 2–3, a v3 would:
- move the hook back to the split (title out of the top band),
- drop or restyle the fake Reel chrome in the save beat,
- use @xondamir.ai.

The rest of reel1 already follows the current rules.

---

## 7. Checklist for the next reel

1. `ListAgents` + timestamps: other reel sessions may be running. Work only in your own `_work/reelN/`.
2. Read `REELS_reference_learnings.md` (§12 = current recipe), the reel rows in `STYLE.md` §7 (re-read before the full render), and the notes of the closest reel.
3. Copy the latest kit (reel3's `render.py` per memory; reel1's is the original). Keep `render_v1.py`.
4. Probe: format, frame count, first and last frames. Run `prep.py matte` and check `head.json` (hair top, head x).
5. Words: Gemini → `align_mms.py`; if Gemini is out of credits, whisper large-v3 + hand fixes → `text.json` → `align_mms.py`. Check product names.
6. **Plan first** (the user's order): a beat table (clause → layout → card → word), the asset list, ≤ 3 questions with defaults.
7. Layout rule:
   - hook = split
   - claims and instructions = split
   - demos and proof = takeover (centred)
   - ordinals = white chapter (centred)
   - the one emotional line + the CTA = his full shot, caption at y ≈ 1000 with a halo
8. Prep: fonts (check ʻ ʼ), plate, assets (the user's real channel / handle / logos).
9. Build, then preview:
   - a contact sheet of ~14 frames
   - **the frame right after every cut**
   - backdrop coverage
   - captions crossing cuts
   - Instagram's top/bottom zones
   - light text over light clothes
10. Count the sounds (~30–36 per 45 s). Whoosh on every layout change and push; typing under typing; one pop per named item; dings on results.
11. Style frames → stop for the OK. If feedback is ambiguous, show still options and ask.
12. `render.py full` → `sfx.py` → mux → verify (frames, duration, peak ≤ −1 dB) → a contact sheet decoded from the final MP4.
13. Write the notes (with the user's words per change), the `STYLE.md` §7/§8 rows, the `INDEX.md` row, and memory.
