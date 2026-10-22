# Video cl5 (`sources/clauds/cl5.mp4`): montage notes

"Clauds" series 5/7. One move over the footage, with no B-roll: cl3's three blurred project cards fall in from the top on "uch" and stick in a row below his face to the end.

## Output

| File | Contents |
|---|---|
| `output/cl5_montage.mp4` | voice + 3 tiny ticks |
| `output/cl5_montage_no-sfx.mp4` | voice only |

- Specs: **3840×2160, 29.97 fps**, 6.01 s (180 frames), H.264 CRF 16 bt709, AAC 256k. Frames before 1.98 s pass through untouched.

## What he says

"Keling hozir men sizga oʻzim **Jev** bilan yaratgan **uch** xil **proyektni** koʻrsatib beraman. Shu orqali siz Jevni koʻproq tushunib olasiz." Gemini hears "Jev" as "Jeff". Word times: `gemini-3.8-flash` + MMS_FA (`_work/cl5/transcript.txt`). He raises three fingers on the left at "uch" (2.3–3.2 s).

## Brief (dictated)

- Around 2 s, "when I say three", the three 16:9 cards used before (cl3) come from the top of the screen.
- They land below the face, laid horizontally (left / middle / right). This is not B-roll.
- They stay "glued" there, and that is how the clip's animation ends.

## Scene (constants in `_work/cl5/render.py`)

| ID | Time | What |
|---|---|---|
| C01 | 1.98–end | Cards 1, 2 and 3 start falling at `DROP` = 1.98 / 2.10 / 2.22 from just above the frame. Each fall takes 0.36 s (`ease_out_back` 1.25: fast, a small dip past the spot, then it sticks) with a tilt of −3 / +2.5 / −2.5° that straightens on landing. They land at 2.34 ("uch"), 2.46 ("xil") and 2.58 ("proyektni"), with 12-sample motion blur while falling. Each card's blurred video plays from the start of its fall. They then hold still to the last frame |

## Layout (4K px)

- His chin sits at about y 1040–1210 (he sways and leans). The row is under it on the sweater: cards 1080×608, gap 90, x 210 / 1380 / 2550, top 1452, bottom 2060 (`CARD_BOTTOM` = H − 100). Radius 44, shadow 0.42 / 36 px. Numbers in Urbanist Black 380 px, white, centred.
- While falling, cards 1 and 2 pass briefly over his face (by design: "from the top of the screen"). On landing, card 1 covers his lower hand, and the three raised fingers stay visible above it.

## Assets

- `assets/card{1,2,3}.npy`: copied from `_work/cl3/assets/`, so they are the same three blurred cl7 moments as cl3 (made by `_work/cl3/prep.py`). There is no prep step of its own. Font: `fonts/Urbanist-900.ttf`.

## Sounds (`sfx.py` = cl3's, times from `render.SFX`)

| Time | Sound | Peak | Pan |
|---|---|---|---|
| 2.32 / 2.44 / 2.56 | glassy tick (each card lands) | −31 dB | left / centre / right |

## Easy to change

`DROP`, `DROP_DUR`, `TILT`, `CARD_W/GAP/R`, `CARD_BOTTOM`, `NUM_SIZE`, `SFX`.

## Feedback

- (no feedback on render 1 yet)
