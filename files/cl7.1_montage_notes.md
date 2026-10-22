# Video cl7.1 (`sources/clauds/cl7.1.mp4`): montage notes

A piece of the "clauds" series (after cl6). The first second is footage; then green paper slides up and three slot-machine reels ("777" style) spin with model names. Each reel stops on its name as he says it (Haiku, Sonnet, Opus), forming a list in the middle. Then the Jev AI icon pops on the left, arrows go to all three models, and a selector hops between them and picks Opus. Built from the user's dictated brief.

## Output

| File | Contents |
|---|---|
| `output/cl/cl7.1_montage.mp4` | voice + 6 tiny sounds |
| `output/cl/cl7.1_montage_no-sfx.mp4` | voice only |

- Specs: **3840×2160 (4K), 29.97 fps (30000/1001)**, 8.21 s (246 frames), H.264 CRF 16 bt709, AAC 256k, the same as cl1–cl6. Frames before 1.06 s pass through untouched.

## What he says

"Oʻzi avtomatik tarzda **modellarni list qiladi**. Misol uchun bizda **Haiku** bor, **Sonnet**, **Opus** bor va **unga berib koʻradi**, **qaysi biri** bunga **yaxshi** javob bera oladi." (It lists the models by itself: for example Haiku, Sonnet and Opus. It tries them all and sees which one answers this best.)

Word times: Gemini text (`gemini-3.8-flash`) + MMS_FA alignment (`_work/cl7.1/transcript.txt`). Gemini's own times ran up to 0.3 s late again.

## Brief (dictated)

- First asked as a question: can you do the "777 game" circling animation with a list of item names, picking them one by one?
- Then: "when I call model names, in the middle B-roll they will be circling, and when I call them name by name one by one they will stop and create a list in the middle. That time, from the left side, the Jev logo will pop up and with arrows it will choose the right model."

Choices I made in render 1:
- **Reels:** three stacked windows (one per model), not one reel, so the stops build a vertical list by themselves.
- **Names on the reels:** the three he says plus fillers so the spin reads as "a list of models": GPT-5, Gemini, DeepSeek, Grok, Kimi, Llama (`REEL_NAMES`). The names are text only, with no logos.
- **The pick:** Opus (`CHOSEN = 2`). He doesn't say which one wins.
- **"Choose with arrows":** three yellow arrows (cl1's) draw on from Jev to the three models on "unga berib koʻradi". Then a yellow selector ring hops row to row, slowing down like a roulette, on "qaysi biri bunga" and lands on Opus on "yaxshi". The row fills green with a ✓ (as in cl6's quiz), and the other rows and arrows dim to 42 %.
- **Transition:** cl1's paper takeover (slides up from the bottom), chosen to echo the reels' vertical motion. The clip ends on the B-roll.

## Scenes (constants in `_work/cl7.1/render.py`)

| ID | Time | What |
|---|---|---|
| S01 | 0.00–1.06 | footage, untouched |
| S02 | 1.06–1.50 | `PAPER`: green paper slides up (14-sample blur, shadow on its leading edge); 0.8 %/s push after |
| S03 | 1.44–4.87 | windows pop at `REEL_POP` 1.44 / 1.54 / 1.64 and spin up over 0.4 s to 13 names/s. Each stops with `ease_out_back` (BACK 0.8) over 1.0 s; the name first reaches the centre line at `LAND` 3.15 / 3.99 / 4.43 ("Haiku" / "Sonnet" / "Opus"), overshoots 0.12 of a name and settles. On the lock: a 4.5 % punch and a yellow ring flash (land + 0.10). After settling, the neighbours and the drum shading fade out over 0.3 s |
| S04 | 4.95–6.28 | `GLIDE` 4.95–5.45: the list moves right (x 1920 → 2643); `JEV_POP` 5.30 twist-pop on the left; `ARROWS` draw on at 5.74 / 5.86 / 5.98 (0.3 s each) |
| S05 | 6.50–end | `HOPS` 6.50 / 6.62 / 6.74 / 6.87 / 7.00 / 7.17 (rows 1-2-3-1-2-3); the last hop is `PICK` ("yaxshi"): a press, a green sweep (0.28 s), a ✓ draws on, and the other rows and arrows dim. Holds 1 s to the last frame |

## How the reel works

- **Drum:** a name `d` items from the centre sits at angle `d × 52°`, at y = 182 · sin(angle), squashed vertically by cos(angle), inside a window clip with dark gradients at the top and bottom. At rest you see the centre name with cut-off neighbours above and below, which is the slot-machine look.
- **Motion blur:** each name is drawn as up to 14 copies spread over one frame of its travel and summed with `kPlus` in a layer, which acts as a box blur along the motion. A Gaussian blur looked like a barcode.
- **Speed limit:** keep `VMAX` under about 15 names/s (half a name per frame at 29.97 fps). Faster, and the reel seems to spin **backwards** (wagon-wheel effect). Render 1 uses 13.
- **Landing exactly:** the position is computed analytically (spin-up `u³ − u⁴/2`, cruise, `ease_out_back` stop that starts at full speed). Each reel is then phase-shifted so that the stop ends exactly on its target (`SHIFTS`). Changing `LAND`, `VMAX` or `DECEL` keeps it landing right.

## Layout (4K px)

- Full-screen B-roll from 1.50 s, so there are no head zones. The paper is cl1's `bg_paper.png` (4224×2376, centred).
- **Windows:** 1440×330, radius 72, gap 72 (pitch 402), white with a soft shadow; centre y 1080 (rows at 678 / 1080 / 1482). Centre x 1920 while spinning, 2643 after the glide. Names in Urbanist Black 205, ink `#1f2328`.
- **Jev icon:** 700 px at (827, 1080). Arrows run from x 1237 (tails at y 990 / 1080 / 1170) to 46 px left of each window. The bottom arrow is mirrored so that it arcs downward.
- **Selector:** yellow `#ffd43b` ring, 18 px stroke, 20 px outside the window. Green `#3dae5b`; the ✓ disc is 70 px in radius at 150 px from the right end.

## Assets

- **Reused from cl1** (copied to `_work/cl7.1/assets/`): `jev.png`, `arrow.png` (yellow), `bg_paper.png`, plus `ic_claude.png` (unused). Fonts copied from `_work/cl6/fonts/`.
- Everything else (windows, drum, selector, ✓) is drawn in code.

## Sounds (`sfx.py`, times from `render.SFX`)

| Time | Sound | Peak | Pan |
|---|---|---|---|
| 1.08 | paper swish, 150 ms | −30 dB | centre |
| 3.25 / 4.09 / 4.53 | clunk: low knock 165 → 110 Hz + tiny click, 80 ms (each reel locks) | −29 dB | slightly right |
| 5.36 | soft pop (Jev) | −27 dB | left |
| 7.21 | glassy tick (pick) | −30 dB | slightly right |

There are no per-name ticks while the reels spin, following the minimal-sound rule; they could be added very quietly if the user asks.

## Easy to change (constants at the top of `_work/cl7.1/render.py`)

- **Timing:** `PAPER`, `REEL_POP`, `LAND`, `GLIDE`, `JEV_POP`, `ARROWS`, `HOPS` (the last one is the pick).
- **Content:** `REEL_NAMES` (the strip), `TARGETS` (where each reel stops), `REEL_ROT`, `CHOSEN`.
- **Reel feel:** `VMAX`, `SPIN_UP`, `DECEL`, `BACK` (overshoot), `DRUM_R`, `DRUM_STEP`, `STREAK_SHUTTER`, `SETTLE_FADE`.
- **Layout:** `ROW_*`, `LIST_CY`, `LIST_X0/X1`, `NAME_SIZE`, `JEV_*`, `ARROW_*`, `SEL_*`, `DIM`.
- **Sounds:** `SFX`.

## Template candidates (add to `MOTION_SCENES.md` if the user likes them)

- **Slot-reel roll call:** stacked slot windows spin through a list of names, and each one stops on the name as it is said, leaving a clean list. Use it for "for example we have X, Y, Z" or "it picks from many options".
- **Roulette selector pick:** arrows from a source to N options, then a ring hops between them, slowing down, and lands on the winner, which turns green with a ✓. Use it for "which one is the best".

## Feedback

- (no feedback on render 1 yet)
