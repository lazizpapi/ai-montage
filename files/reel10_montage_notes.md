# Reel 10 (clusag reel 3 of 8): montage notes

**Topic:** 90 % of people think Claude works faster and better if they give it the work piece by piece. It doesn't. Give every task and the full context in one prompt: Claude understands it at once, uses fewer tokens and finishes sooner, because it re-reads the context 2–3× less.

This is the third reel from the clusag talk, built on reel9's renderer and reel8 v2's rules.

## Output

| File | Contents |
|---|---|
| `output/REELS/reel10_montage.mp4` | voice + 48 synthesized sounds |
| `output/REELS/reel10_montage_no-sfx.mp4` | voice only (silent CTA) |

**Specs:** 1080×1920, 29.97 fps, 45.71 s (1370 frames: his 1295 + a 2.5 s silent CTA), H.264 CRF 16 bt709, AAC 48 kHz stereo. There's no music.

## Brief and decisions (2026-11-04)

- **The brief:** "Yes, reel 3" (the same way as reels 1 and 2).
- **The beat table and the defaults** are in `_work/reel10/motion_scenario.md`. The story is a coffee-shop landing page: four tasks sent one by one vs one prompt with all four + the context.
- **The source** is `r3` from the silence-safe cutter: 2 runs, joint at 39.57 s in silence. The matte came from the side session's queue (`_work/clreels/matte_queue.py`), so `prep.py matte` was not run here.

## Build

- **`render.py`** was assembled once:
  - reel9's head, look and kit sections
  - reel9 functions copied by name (`title_line`, `count_chip`, `scroll_thread`, `greet`, `mini_composer`, `chip_attach`, `long_chat`, `wall_chip`, `caption_style`, `draw_split`, `draw_take`, `compose`)
  - the new timeline, phrase plan and cards
- **New:**
  - `person` (a head-and-shoulders icon), `card_hookA` (the 90 % + ten people + a thought bubble), `card_hookB` (one message per task, each re-read), `card_hookC` (expected meters → "?"), and a three-stage hook push in `draw_hook`
  - `prompt_box` (a prompt with a title, task bullets and a context line), `card_sp1` / `card_tk1` (the prompt builds and is sent as one bubble), `card_sp2` (one read, ✓ per task, a stamp)
  - `lane_head`, `card_tk2` (coin stacks per lane), `mini_page` (the finished landing page), `card_tk2b` (the race)
  - `card_tk3` (four messages fly into one prompt), `reload_icon` + `card_sp3` (3× → 1×), `mini_thread` + `card_tk4` (the beam laps)
  - `series_strip` (generic: `SERIES_N`, `NEXT_LABEL`) + `card_end`
- **Sounds:** reel9's `sfx.py`; 54 on the first pass, trimmed to 48 with no stacks.

## Checks

- **Both files:** 1370 frames, 45.71 s, 1080×1920, bt709, AAC 48 kHz stereo.
- **Peaks:** voice −1.4 dB, with sounds −1.3 dB.
- **Mux:** the voice is `r3_voice.wav`, padded with silence under the CTA.
- **Render:** 4 chunks of ~343 frames in parallel (~30 min). Seams 342/343, 685/686, 1028/1029 and the CTA cut 1294/1295 match fresh renders (lowest at N every time).
- Checked on contact sheets (`prev/final_sheet.jpg`), not watched in real time.
