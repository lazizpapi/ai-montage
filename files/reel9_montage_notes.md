# Reel 9 (clusag reel 2 of 8): montage notes

**Topic:** open a new chat after every 20–30 messages. Your 100th message costs almost 2–3 million tokens, about half of a 5-hour limit on the regular plan. Press New chat and carry on there; if the work isn't finished, ask the old chat for a summary, copy it into the new one, and Claude knows the whole story at once while you save tokens.

This is the second reel from the 11-min clusag talk (`files/clusag_reels_plan.md`). It's built on reel8 v2's renderer and rules: a beat every ~3 s, real words, tokens as coins, captions at his shoulders, and the silent YouTube CTA.

## Output

| File | Contents |
|---|---|
| `output/REELS/reel9_montage.mp4` | voice + 51 synthesized sounds |
| `output/REELS/reel9_montage_no-sfx.mp4` | voice only (silent CTA) |

**Specs:** 1080×1920, 29.97 fps, 49.38 s (1480 frames: his 1405 + a 2.5 s silent CTA), H.264 CRF 16 bt709, AAC 48 kHz stereo. There's no music.

## Brief and decisions (2026-11-04)

- **The brief:** "Yes, reel 2" (build it the same way as reel8 v2). No separate stop; the defaults are in `_work/reel9/motion_scenario.md`.
- **The source:** `r2` was re-cut with the silence-safe cutter (see below). His pauses here are all under 0.3 s, so it's **one continuous run** of 1405 frames with nothing tightened.
  - The start snaps onto his jump cut at source frame 4368: the old start had a 7-frame flash of the previous shot and the tail of "ochish".
  - The first word "Har" was aligned 0.12 s before the cut, so its start is clamped to 0.
- **The running story:** a "Landing sahifa" chat grows to 31 messages → New chat → the old chat's unfinished checklist → a summary, Copy, pasted into the new chat → Claude knows it all → 2 500 000 vs 3 000 tokens.
- **Defaults:**
  - my wording for every chat line and chip
  - 2 500 000 for "pochti ikki uch million", 48 % for "pochti yarmi"
  - "Pro · $20" for "oddiy plan"
  - "New chat" kept in English as on claude.ai

## The cutter fix (found while cutting r2; it also changed reel8)

MMS word edges drift by up to 0.25 s, so cutting pauses on the word times clipped words:
- r1's joints (reel8 as first delivered) cut off the end of "bermaymiz" (43.81 s) and the start of "qayta" (46.08 s), and trimmed the tail of "oʻzgartir" (31.2 s); all three sit under takeovers, where his face isn't on screen
- r2's planned cut clipped "hali"

`cut.py` now:
- puts every pause cut inside real silence: frames below −38 dB, keeping 3 silent frames on each side
- merges runs when there's no silence of 6+ frames
- moves section edges out of sound
- also snaps a run's start onto one of his jump cuts up to 10 frames away when the audio there is silent

All 8 sources were re-cut with it (r3–r8 at 18:35–18:40, verified frame-exact). r1 = reel8 was re-rendered on the new cut; see `files/reel8_montage_notes.md`, v2.1. The mattes for r3–r8 are made by a side session's `_work/clreels/matte_queue.py` into `_work/reel10–15/matte` + `head.json`: don't re-run a matte where `head.json` exists.

## Build

- **`render.py`** was assembled once:
  - reel8's head
  - the new timeline + phrase plan
  - reel8's kit section: the kit, per-shot framing, reel8's pieces, v2 helpers
  - reel8 v2 functions copied by name with `ast`: `text_reply`, `mini_button`, `draw_limit`, `full_cap_y`, `draw_slam`, `marker_path`, `cta_layout`, `draw_cta`, `draw_captions`, `big_word`, `split_box`, `take_box` and the io
  - reel7's `file_icon`
  - the new cards
- **New:**
  - `count_chip`, `scroll_thread` (messages arriving and scrolling)
  - `sidebar` (claude.ai's rail with "+ New chat", recents), `greet`, `mini_composer`, `chip_attach` (a pasted-text chip), `long_chat`
  - `card_hookA` / `card_hookB` (push), `card_tk1` (coin rain onto six piles + the 2 500 000 counter), `card_sp1` (one big bite), `card_thread` (count roll + zoom out + scrollbar), `card_tk3` (the New chat click + pane swap), `card_sp3`, `card_tk4` (checklist), `card_tk5`, `card_tk6` (summary → Copy → fold into a chip → fly into the new chat), `card_new`, `card_end` (old vs new token bars + series strip)
  - `wall_chip` (an orange chip beside his head on full shots)
  - a generic take → take push (`PUSH_FROM`)
- **Matte:** `prep.py matte` on r2 (1293 s, run alongside reel8's).

## Lessons

- **Check the audio at every cut, not just the word times:** `frame_db` around each joint showed speech at −8 to −16 dB where the cut was.
- **A count that turns red at the threshold tells "20–30" faster than words.** 30 messages at 20/s read as "a lot", and the count does the rest.

## Checks

- **Both files:** 1480 frames, 49.38 s, 1080×1920, bt709, AAC 48 kHz stereo.
- **Peaks:** voice −1.4 dB, with sounds −1.3 dB.
- **Mux:** the voice is `r2_voice.wav`, padded with silence under the CTA.
- **Render:** 4 chunks of 370 frames in parallel. Seams 369/370, 739/740, 1109/1110 and the CTA cut 1404/1405 match fresh renders (lowest at N every time).
- Checked on contact sheets and stills (`prev/final_sheet.jpg`), not watched in real time.
