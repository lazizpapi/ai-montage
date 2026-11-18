# Reel 14 (clusag reel 7 of 8): montage notes

**Topic:** many people run simple jobs on Opus or Fable, which burns a lot of tokens. Effort is how hard the model tries. Easy jobs (read a document, change a button's colour or shape) → Sonnet 5.5 at High: cheap and fast. Hard jobs (a plan, an architecture) → Fable or Opus at Extra or High, since they're built to think more. Everyday jobs → Opus 5.5 at Medium, which handles 90 % of tasks.

This is the seventh reel from the clusag talk, built on reel12's renderer and reel8 v2's rules.

## Output

| File | Contents |
|---|---|
| `output/REELS/reel14_montage.mp4` | voice + 52 synthesized sounds |
| `output/REELS/reel14_montage_no-sfx.mp4` | voice only (silent CTA) |

**Specs:** 1080×1920, 29.97 fps, 57.96 s (1737 frames: his 1662 + a 2.5 s silent CTA), H.264 CRF 16 bt709, AAC 48 kHz stereo. There's no music.

## Brief and decisions (2026-11-04)

- **The brief:** "lets go for 5-6-7-8 one by one", the same defaults as reels 1–6.
- **The beat table and the defaults** are in `_work/reel14/motion_scenario.md`. The running example is claude.ai's model menu (Haiku 4.5 / Sonnet 5.5 / Opus 5.5 / Fable 5.1) and its effort slider (Low / Medium / High / Extra / Max), one recipe per kind of job.
- **The source** is `r7` from the silence-safe cutter: 5 runs, joints at 10.68, 14.25, 30.80 and 38.87 s, plus his jump cuts at 1274, 1408 and 1590. It's the busiest of the eight (16 layouts in 55 s). The matte came from the side session's queue.

## Build

- **`render.py`** was assembled once from reel12's: head, look and kit, plus reel11's `doc_icon` (extracted with `ast`), the new timeline, phrase plan and cards.
- **New:**
  - `model_chip2` (a dark "model · level" chip), `effort_slider` (five levels, keyed `[(t, level)]`, the thumb springs), `model_menu` (the four models with highlight and ✓, a compact form)
  - `person` + `card_hook` (six people, three easy tasks, the chips turning Fable · Max), `card_tk1` (the 45 000 bill as a coin stack vs 3 000 needed), `card_sp1` (the effort sweep)
  - `card_tk2` (Shartnoma.pdf read), `mini_button_r` + `card_sp2` (the button recolours, then reshapes), `card_tk3` / `card_sp3` (Sonnet + High, ★ Tavsiya, a small bill, ⚡ 4 s)
  - `gauge` (a half-circle difficulty gauge) + `card_sp4` (split → split push), `card_tk4` (plan rows + architecture boxes), `card_tk5` (take → take push to the menu), `card_sp5` (Extra, then High), `card_tk6` (the thinking block)
  - `card_tk7` (Opus 5.5 Medium), `card_end` (the three recipes, 90 %, series 7/8)
- **Fixes in the previews:**
  - `doc_icon` / `DOC_COL` were reel11-only, so they were extracted into this renderer
  - the hook's card was empty for its first second, so the six people were added on "koʻpchilik odamni"
  - a "kuzataman…" line repeated the caption under it, so it was removed

## Checks

- **Both files:** 1737 frames, 57.96 s, 1080×1920, bt709, AAC 48 kHz stereo.
- **Peaks:** voice −1.5 dB, with sounds −1.3 dB.
- **Mux:** the voice is `r7_voice.wav`, padded with silence under the CTA.
- **Render:** 4 chunks of ~434 frames in parallel. Seams 433/434, 867/868, 1301/1302 and the CTA cut 1661/1662 match fresh renders (lowest at N every time); joined, checked and muxed by `_work/clreels/deliver.py`.
- Checked on contact sheets (`prev/final_sheet.jpg`), not watched in real time.
