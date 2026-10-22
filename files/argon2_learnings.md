# argon2: how it was made, and what to reuse

This file covers how the argon2 montage was made: the process, the design system, every move as a recipe, and the lessons learned. The timeline itself (which beat lands on which word) is in `argon2_montage_notes.md`. Read both before you start argon3 or redo argon2.

- **Source:** `sources/argon/2argon.mp4`, 88.25 s, 1920×1080, 29.97 fps, one continuous shot.
- **Output:** `output/argon/argon2_montage.mp4` (voice + sfx) and `output/argon/argon2_montage_no-sfx.mp4`.
- **Code:** `_work/argon2/` (`prep.py`, `render.py`, `sfx.py`, `motion_ideas.md`, `transcript.txt`).

---

## 1. Process, step by step

| # | Step | What was done | Time it took |
|---|---|---|---|
| 1 | Check for parallel work | `ListAgents` showed two other sessions; `_work/argon1/` was being written by one of them. argon2 got its own `_work/argon2/`, and nothing in argon1 was edited. | seconds |
| 2 | Probe the clip | ffmpeg `-i` for size, fps and length; first and last frame; a 6×4 grid at one frame per 4 s (`fps=1/4,scale=480:-1,tile=6x4`) to see gestures, sway and set | 1 min |
| 3 | Words | `audio16k.wav` → `transcribe_gemini.py … gemini-3.1-pro-preview` → `align_mms.py` | ~3 min |
| 4 | Context | read argon1's sentences: argon1 is the intro, argon2 is the verdict, so the look and the names carry over | |
| 5 | Ideas | `motion_ideas.md`: a beat plan for the parts that are obvious, plus **3 options only for the big middle** (M1 chart, M2 podium, M3 calendar), with a recommendation, the questions, and the assets needed | |
| 6 | User answer | M1; "Fable 5.5" is right; prices as spoken; 4 Flaticon icons supplied. Question 4 went unanswered, so the default was kept | |
| 7 | Continuity | read argon1's `render.py`: it ends on `draw_end_page` (white page + 300 px sparkle at centre), so argon2's frame 0 had to be that exact state | |
| 8 | Build | `prep.py` (assets + fonts), then `render.py`: helpers copied from argon1, the YouTube card copied from rea5, new blocks B01–B05 | |
| 9 | Preview | a 22-frame contact sheet; then the problem frames at 100 %; fixed, re-previewed | ~5 s per sheet |
| 10 | Full render + sound + mux | `render.py full`, `sfx.py`, two ffmpeg muxes; checked 2645 frames, the specs, and an untouched frame against the source | ~10 min |
| 11 | Write-up | `argon2_montage_notes.md`, plus two new rows in `STYLE.md` §8 | |

---

## 2. Design system for the argon series (from argon1, kept as-is)

| Token | Value |
|---|---|
| Font | Google Sans Flex 400 / 500 / 700 (`_work/argon2/fonts/`); Roboto only inside the YouTube card |
| Ink / grey text | `(31,31,31)` / `(95,99,104)` |
| Google blue | `(11,87,208)` (Gemini bars, reference lines, the price on the Ultra card) |
| Page (B-roll surface) | `(248,250,253)`, with argon1's header "✦ Gemini [4 Argon ▾]" at the top left |
| Chip surface / divider / line | `(240,244,249)` / `(225,227,225)` / `(196,199,197)` |
| ✓ / ✗ | Google green `(52,168,83)` / Google red `(217,48,37)` |
| Brand bars | Claude `(217,119,87)`, GPT `(32,33,36)`, Gemini blue |
| Gemini logo | the vector sparkle (`SPK_PATH` + `_sparkle_tex()` from `logos/gemini.png`) |
| Claude / ChatGPT logo | Claude's own orange square; ChatGPT's knot on a white rounded square (r = 22.5 %) |
| Cards / pills | white, radius 32 (cards) or h/2 (pills), soft shadow 0.22–0.34 |

**"Not out yet" has one look:** a dashed outline in the brand colour with a 10 % tint (`dashed()`, 18/12 dash). It's used for the "?" squares in B01, the Argon slot before it launches, and the future-model bars. Use it whenever he talks about something that doesn't exist yet.

---

## 3. The moves, as recipes (all in `_work/argon2/render.py`)

### B00: start from the previous clip's last frame (`draw_open`)
- argon1 ends with its page covering the frame. argon2 starts in that exact state and slides the page down: `oy = H * ease_in_out_cubic(prog(t, (0, 0.40)))`, with `page_edge()` shading the top edge and 20 blur samples.
- **Check it with numbers:** decode argon1's last frame and compare it with argon2's rendered t=0 (mean abs diff 1.36/255 here). If the earlier clip's ending changes, re-render this head.

### B01: logos beside the head, with a ✓, a price and the "next one" (`draw_b01`)
- **Logos:** 230 px at (390, 300) and (1530, 300), halfway between the frame edge and the face, with the idle bob `float_dy`.
- **Grouping:** everything that belongs to a logo is drawn inside its `popped()` group (the pill, the stamp, the pulse), so the group exits together.
- **Pill:** drawn *before* the logo, so it slides out from under it (34 px drop, 0.30 s).
- **Price roll** (`price_pill`): the old text moves up out of a clipped pill while the new text comes up from below; the width lerps between the two text widths over 0.30 s.
- **Name pulse:** `bump(t, t_word, 0.08, 0.26)` on the logo's scale when he names it again.
- **Stamp** (`stamp(…, "check")`): scale 1.7 → 1 and −12° → 0° over 0.22 s, then a 6 % pulse; r 38 at the logo's lower-right corner.

### B02: "only a little lower" card (`draw_barcard`)
- A small white card under the chin with three bars (Claude · Gemini · GPT, so they match the logos left and right). Gemini rises first on its name; the other two reach 0.90 / 0.88 on "yomon".
- On "pastga", a dashed blue line at Argon's height draws left to right. The line says "almost the same" without any text.

### B03: release timeline on the page (`draw_page`, `draw_chart`)

This is the reusable "we waited / others came / more are coming" move.

**Geometry:**
- Timeline: y = 820. Bars: 150 px wide, x = 470 / 700 / **960** / 1240 / 1470 / 1700, so "today" sits at frame centre.
- Bars are clipped at the baseline, so only their top corners are rounded (`draw_bar`).
- Logos ride the bar tops. Labels sit under the line (30 px 700); brackets below that, with a 40 px label (`bracket`).

**Sequence:**
1. The page comes up (0.42 s), then the timeline draws on, then a small start sparkle appears.
2. The **dashed slot plus a Material spinner** says "we're waiting" (`spinner`: a rotating arc whose sweep breathes).
3. The wait bracket appears, then the rival bars grow *inside the wait* (`ease_out_back` 1.25, 0.5 s).
4. A bounce wave on "toʻldirib".
5. The price chip pops in the slot. The slot then fills with the solid bar, while the slot outline and spinner exit.
6. The future bracket, then ghost bars above a dashed **reference line** at Argon's height.

**Camera:**
- **Drift:** a slow 0.15 %/s about (960, 560).
- **Push** (`chart_cam`): the gap point is *carried* to a target (1010, 470) while the scale goes 1 → 1.45. Scaling about a fixed point instead pushed the logos into the header.
- **The header is chrome, not content.** It sits outside the camera, with a 0.92 page-coloured band under it so zoomed bars slide beneath.

### B04: "I don't recommend this plan" (`draw_ultra`)
- A plan card in the subject's own UI, on the left wall (110, 196, 520×330): ✦ Gemini, "Ultra" in 104 px Bold, then the price blurs in on the spoken number.
- **Uzbek order:** "tavsiya bermayman" comes *before* the object here, so the red ✗ stamp lands at the **end of the sentence** ("ishlatishga"). The card's content then dims to 45 %, and the ✗ stays bright.

### B05: "you can do A, B, C, but C needs $100" (`draw_icons`)
- **Row:** bare icons at 190 px in a row low centre (y 880), each on its word, with alternating twist (−12, 6, 12).
- **Focus:** on the second mention, the others exit (staggered) and the chosen icon glides to centre and grows to 250 px (`FOCUS`, 0.5 s).
- **Lock:** the price pill pops, then the padlock *stamps* onto the icon's corner with the same stamp motion, so "locked" reads as a verdict.

### B06: like and subscribe (`draw_yt`)
- rea5's channel card and cursor, unchanged except for times. The like click and subscribe click are 0.56 s apart here (0.73 s in rea5); the cursor path still reads. The second bell ring was dropped.

---

## 4. Lessons (what went wrong or nearly did)

1. **Gemini can return broken JSON** for one 30 s chunk (`JSONDecodeError` at char 6664), and the whole run dies. Fix in `_work/argon2/transcribe_gemini.py`: retry on `json.JSONDecodeError` and `KeyError` as well as network errors. Copy this version into new clips.
2. **Contact sheets at 0.25 scale lie about density.** The full-page chart looked small and empty in the sheet, but at 100 % (`prev/full_54.19.jpg`) it fills the frame. Check the full-size frame before re-laying anything out.
3. **A push-in is a camera move, not a scale.** Scaling 1.6× about a fixed point pushed the logos into the header band and cut them off. Glide the focus point to a chosen screen spot while scaling, and keep the UI chrome out of the camera.
4. **Continuity comes first in a series.** Read the previous clip's `render.py` *before* designing the opening; its last state is your frame 0. Note the dependency in both clips' notes.
5. **Copy, don't import, from a clip another session is editing.** argon1 was being changed live; importing its module could have broken argon2 mid-render.
6. **Check the voice level of every clip.** argon2 peaks at **0 dB** (the series is about −1.5), so the sfx defaults (−26 to −32 dB) are still safe under it.
7. **The bright lamp (right, x 1380–1840, y 170–510):** a white app tile still reads there thanks to its drop shadow. A dashed *dark* outline reads there; a dashed white one would not.
8. **Text on screen:** model names, prices and brackets are data, so they're allowed. They're spelled the way the user confirmed: "Fable 5.5", "GPT-7 Astra", "GPT-6.1 Astra", "$20/oy", "Ultra $100/oy", "4–5 oy", "10–15 kun". Ask about names that sound off ("Fable beshu besh" could have been Opus 5.5) instead of guessing.
9. **Sound count scales with length.** 20 sounds over 88 s (about one per 4.4 s) is less dense than rea6's 13 over 25 s. They're on arrivals only: no sound for rolls, pulses, the bounce wave, or the push.

---

## 5. Checklist for the next argon clip

- [ ] `ListAgents`; check the timestamps on `_work/argon*/`.
- [ ] Probe; first and last frame; 6×4 grid; measure voice peak (`volumedetect`).
- [ ] Gemini (3.1 Pro, with argon2's patched script) → MMS_FA; ask about any odd product names.
- [ ] Read the previous argon clip's last state, and start from it if the clips cut together.
- [ ] Copy `_work/argon2/` helpers: `popped`, `stamp`, `price_pill`, `bump`, `dashed`, `sparkle`, `logo`, `draw_bar`, `bracket`, `chart_cam`, `draw_yt`.
- [ ] Ideas file: a beat plan plus 3 options for the biggest section, with a recommendation.
- [ ] Preview sheet; check problem frames at 100 %; full render; `sfx.py`; mux both files; verify the frame count.
- [ ] Notes file plus any new `STYLE.md` §8 rows.
