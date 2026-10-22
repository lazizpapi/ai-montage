# Video cl6 (`sources/clauds/cl6.mp4`): montage notes

"Clauds" series 6/7, project 1: the whole clip is a green-paper B-roll (the footage is never seen). A chain builds from left to right and holds to the end: "1-proyekt" top left, then Jev AI icon → arrow → robotic brain with an IQ gauge (middle) → arrow → a quiz card that answers itself (right). Built from the user's dictated brief.

## Output

| File | Contents |
|---|---|
| `output/cl6_montage.mp4` | voice + 6 tiny sounds |
| `output/cl6_montage_no-sfx.mp4` | voice only |

- Specs: **3840×2160 (4K), 29.97 fps (30000/1001)**, 6.27 s (188 frames), H.264 CRF 16 bt709, AAC 256k, the same as cl1/cl3. Every frame is the paper scene, so `render.py` doesn't decode the source at all.

## What he says

"**Birinchi proyektim** bu **sunʼiy intellektni** **aqlini** **tekshirib koʻrish** uchun **quiz testlarni** ishlaydigan **Telegramda** extension yaratdim." ("My first project: I built a Telegram extension that runs quiz tests to check an AI's intelligence.")

Word times: Gemini text (`gemini-3.8-flash`) + MMS_FA alignment (`_work/cl6/transcript.txt`). Gemini's own times ran up to 0.3 s late again.

## Brief (dictated)

- B-roll from the start.
- Top left: "1-point and Project".
- Around 2 s the Jev logo pops on the left as an icon.
- An arrow to the right, to a brain and "maybe IQ stuff": that shows Jev AI is clever. The brain goes in the middle, not on the right.
- Another arrow, and an animation of a quiz test on the right. That's how the motion ends: Jev (left) → arrow → brain (middle) → arrow → quiz (right).

Choices I made in render 1:
- **Label:** "1-point and Project" → **"1-proyekt"** (STT; he says "Birinchi proyektim"). The "1" is yellow and the rest white, in Urbanist Black.
- **Jev pop:** on "sunʼiy intellektni" (1.14 s), not 2.0 s, so that the brain can land on "aqlini" (1.92 s).
- **IQ:** a flat semicircle gauge (red / yellow / green thirds) under the brain, with "IQ" under the hub. The needle swings into the green on "tekshirib koʻrish". There's no number.
- **Quiz:** a white card in the style of Telegram's quiz poll: "2 + 2 × 2 = ?", "Quiz", options 8 / 6 / 4. The right one (6) is picked and turns green with a ✓, and the others dim. A small Telegram logo pops on the card's corner on "Telegramda". **That logo wasn't in the brief**; drop it by removing the `draw_pop_image(... IMG_TG ...)` call and its `SFX` line.
- **Arrows:** the yellow hand-drawn arrow (cl1's) placed tail-left → tip-right, so it arcs upwards.

## Scenes (constants in `_work/cl6/render.py`)

| ID | Time | What |
|---|---|---|
| P01 | 0.04–0.70 | "1" pops top left on "Birinchi" (`NUM_POP`); "-proyekt" wipes in with a small rise on "proyektim" (`WORD_IN` 0.30–0.62) |
| P02 | 1.14–1.86 | Jev icon twist-pops on the left (`JEV_POP` 1.14) and bobs; arrow 1 draws on (`ARROW1` 1.52–1.86) |
| P03 | 1.90–2.95 | the brain twist-pops in the middle on "aqlini" (`BRAIN_POP` 1.90); the gauge pops under it (`GAUGE_POP` 2.08); the needle swings 0 → 0.97 on "tekshirib koʻrish" (`NEEDLE` 2.33–2.85), then settles at 0.92 with a damped wobble |
| P04 | 2.98–end | arrow 2 draws on ("uchun", `ARROW2` 2.98–3.32); the quiz card pops and rises on "quiz" (`CARD_POP` 3.40); options pop at 3.62 / 3.76 / 3.90 ("testlarni"); "6" is picked (blue dot, small press) at `PICK` 4.20 and the green sweeps across it from `REVEAL` 4.38 (text and radio turn white where the green has reached, ✓ draws on); the Telegram logo twist-pops on the card's corner on "Telegramda" (`TG_POP` 4.76). Holds 1.2 s to the last frame |

## Layout (4K px)

- Full-screen B-roll, so there are no head zones. The paper is cl1's `bg_paper.png` (4224×2376, centred, fixed).
- **Label:** Urbanist Black 230, x 230, baseline 380.
- **Chain** (centre line y 1170): Jev icon 640 px at (560, 1170). Quiz card 860×900 at x 2760–3620, y 720–1620, radius 56. The brain is 672×600, centred half way between them at (1820, 1000). Gauge radius 200, stroke 46, hub at (1820, 1585); "IQ" Urbanist Black 140, baseline 1770. Arrows at y 1090: (920 → 1454) and (2186 → 2720), arrow scale ≈1.4.
- **Card inside:** padding 64; question Roboto Bold 104 (baseline 150); "Quiz" Roboto Regular 58 grey (baseline 236); rows 160 tall, 28 apart from y 300, radius 48, Roboto Medium 88. Telegram logo 220 px on the top-right corner.

## Assets

- **Reused from cl1** (copied by `prep.py`): `jev.png`, `arrow.png` (yellow), `bg_paper.png`. Fonts copied from `_work/cl3/fonts/`.
- **From the user:** the robotic brain (`_work/seq01/src/brain.png`, copied to `src/`) and `logos/telegram.png`; `prep.py` crops both to their alpha boxes.
- Gauge, quiz card and ✓ are drawn in code.

## Sounds (`sfx.py`, times from `render.SFX`)

| Time | Sound | Peak | Pan |
|---|---|---|---|
| 0.09 | soft pop ("1") | −29 dB | left |
| 1.20 | soft pop (Jev) | −27 dB | left |
| 1.96 | soft pop (brain) | −27 dB | centre |
| 3.46 | soft pop (quiz card) | −27 dB | right |
| 4.40 | glassy tick (right answer) | −30 dB | right |
| 4.82 | soft pop (Telegram) | −30 dB | right |

## Easy to change (constants at the top of `_work/cl6/render.py`)

- **Timing:** `NUM_POP`, `WORD_IN`, `JEV_POP`, `ARROW1`, `BRAIN_POP`, `GAUGE_POP`, `NEEDLE`, `ARROW2`, `CARD_POP`, `OPT_POP`, `PICK`, `REVEAL`, `TG_POP`.
- **Text:** `NUM_TXT`, `WORD_TXT`, `Q_TXT`, `SUB_TXT`, `OPTS`, `RIGHT` (index of the right answer).
- **Layout:** `CHAIN_Y`, `JEV_*`, `CARD_*`, `BRAIN_H`, `GAUGE_*`, `IQ_*`, `ARROW_Y`.
- **Sounds:** `SFX`.

## Template candidates (add to `MOTION_SCENES.md` if the user likes them)

- **Logo → idea → product chain:** icon, arrow, concept object, arrow, product UI, each landing on its word and holding as the final frame.
- **IQ gauge:** a flat three-colour semicircle gauge whose needle swings up on "check / measure", for "how smart / how good is it".
- **Self-answering quiz card:** a Telegram-style quiz poll where the right option is picked and turns green with a ✓.

## Feedback

- (no feedback on render 1 yet)
