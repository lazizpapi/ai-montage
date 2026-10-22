# Video cl3 (`sources/clauds/cl3.mp4`): montage notes

"Clauds" series 3/7, the plan of the video: after one second the footage is pushed off to the left and the whole rest of the clip is a green-paper B-roll with three pages that scroll up, one per point of the plan (what Jev AI is → three projects → how you use it). Built from the user's dictated brief.

## Output

| File | Contents |
|---|---|
| `output/cl3_montage.mp4` | voice + 6 tiny sounds |
| `output/cl3_montage_no-sfx.mp4` | voice only |

- Specs: **3840×2160 (4K), 29.97 fps (30000/1001)**, 7.67 s (230 frames), H.264 CRF 16 bt709, AAC 256k, the same as cl1. Frames before 0.84 s pass through untouched.

## What he says

"Bugungi videoda **Jev AI oʻzi bu nima**, u bilan yaratgan **uch xil proyektim** va **siz** oʻzingiz qanaqa qilib **Jev AI'dan foydalanishingizni** koʻrsatib beraman."

Word times: Gemini text (`gemini-3.8-flash`; `gemini-2.5-pro` is gone, and `gemini-3.1-pro-preview` hung) + MMS_FA alignment (`_work/cl3/transcript.txt`). He speaks fast: "Jev AI oʻzi bu nima" takes 0.82–1.91 s. Gemini's own times ran up to 0.7 s late; the clip's one real pause (6.45–6.75 s) confirmed MMS's times.

## Brief (dictated)

- From 0:01 the face camera slides out to the left, and the green paper B-roll comes in from the right. The B-roll is a plan of the video.
- The Jev AI logo pops on the left, with "Jev AI, Bu nema" written on the right and an arrow to the logo.
- From 2 s everything goes up, and three blurred 16:9 *videos* (not images) pop up in a row, numbered 1st, 2nd and 3rd on top of each one. The footage can be any clip (even this one), blurred so it can't be seen.
- Around 5 s everything goes up again. An emoji pointing at you sits big at middle-left, and the text "Jev AI ni ishlatihs yo’li" is written. User: "Don't change the text."

Choices I made in render 1:
- **Text:** "Bu nema" → "Bu nima?" (STT garble; he says "bu nima"; "?" added), and "ishlatihs" → "ishlatish" (typo). Otherwise verbatim, including the capital "Bu" and the ’ in "yo’li".
- **Emoji:** 🫵 from Microsoft Fluent Emoji 3D, because there is no pointing emoji in `emojis/`.
- **Card footage:** three gesture moments of cl7.
- **Numbers:** white bold, in the middle of each card.
- **Lettering:** both texts hand-written in yellow Excalifont, like cl1's callout.
- **Scrolling:** the paper stays put; only the content scrolls.

## Scenes (constants in `_work/cl3/render.py`)

| ID | Time | What |
|---|---|---|
| P00 | 0.84–1.20 | `PUSH`: the footage slides out to the left and the paper slides in from the right in lock-step (14-sample motion blur, soft shadow on the paper's leading edge) |
| P01 | 1.14–2.20 | Jev icon twist-pops on the left (`JEV_POP` 1.14, end of "Jev AI") and bobs. "Jev AI," is written 1.22–1.50; "Bu nima?" is written 1.52–1.94 on "bu nima"; the arrow draws on 1.58–1.90 |
| P02 | 2.20–3.60 | `SCROLL[0]` 2.20–2.58 (the content goes up one screen, ease in-out, 12-sample blur). Cards pop and rise at 2.44 / 2.70 / 2.96 ("yaratgan" / "uch" / "xil"), each number popping 0.06 s after its card. Each card plays its own blurred clip from the moment it pops |
| P03 | 3.60–end | `SCROLL[1]` 3.60–4.00 ("va siz"). The 🫵 twist-pops on "siz" (3.90), pokes ×1.09 on "oʻzingiz" (4.33) and bobs. "Jev AI ni" is written 4.62–5.36 ("qanaqa qilib Jev AI'dan"), "ishlatish yo’li" 5.42–6.34 ("foydalanishingizni"). Holds 1.3 s to the last frame |

## Layout (4K px)

- Full-screen B-roll from 1.20 s, so there are no head zones to respect. The paper is cl1's `bg_paper.png` (4224×2376, centred), fixed while the content scrolls; there is no camera push.
- **Page 1:** Jev icon 960 px at (1220, 1170). Handwriting Excalifont 250 px, `#ffd43b`, x 2260, baselines 800 / 1070 ("Bu nima?" ≈ 1046 px wide). The arrow is placed by its tail (2400, 1240) and tip (1820, 1400), which sets its scale (≈1.6) and rotation.
- **Page 2:** cards 1060×596 (16:9), gap 110, row centred (x 220 / 1390 / 2560, top 782), radius 44, soft shadow. Numbers in Urbanist Black 380 px, white, shadowed, centred on the card.
- **Page 3:** 🫵 1050 px tall (1123 wide), centre (1060, 1090). Handwriting Excalifont 270 px at x 1800, baselines 1000 / 1300 ("ishlatish yo’li" 1719 px wide).

## Assets

- **Reused from cl1** (copied by `prep.py` from `_work/cl1/assets/`): `jev.png` (pink squircle), `arrow.png` (yellow), `bg_paper.png` (green paper, 4K + grain). Fonts copied from `_work/cl1/fonts/`.
- **Fetched:** `src/emoji_point_3d.png`, Microsoft Fluent Emoji 3D "index pointing at the viewer" (U+1FAF5), MIT licence, 256 px PNG from `github.com/microsoft/fluentui-emoji` (via jsdelivr). `prep.py` crops it and upscales it 4× → `assets/emoji.png`. It reads clean at 1050 px because it is all soft gradients. The vector "Color" style (`…_color_default.svg`, renders through `skia.SVGDOM`) looks almost the same if a crisper edge is ever needed.
- **Cards:** `prep.py` cuts 3.0 s at `CARD_STARTS` = 4, 8 and 18 s of `sources/clauds/cl7.mp4` at 480×270 and bakes in a Gaussian blur (`CARD_BLUR` 12 px ≈ 27 px on the card) → `assets/card{1,2,3}.npy`. Re-run `prep.py` after changing the blur or the source moments.

## Sounds (`sfx.py`, times from `render.SFX`)

| Time | Sound | Peak | Pan |
|---|---|---|---|
| 0.86 | paper swish, 150 ms (push) | −30 dB | slightly right |
| 1.20 | soft pop (Jev icon) | −27 dB | left |
| 2.49 / 2.75 / 3.01 | glassy tick (each card) | −31 dB | left / centre / right |
| 3.96 | soft pop (🫵) | −27 dB | left |

## Easy to change (constants at the top of `_work/cl3/render.py`)

- **Timing:** `PUSH`, `JEV_POP`, `HAND1`, `ARROW1`, `SCROLL`, `CARD_POP`, `EMOJI_POP`, `EMOJI_POKE`, `HAND3`.
- **On-screen text:** the line strings in `HAND1` / `HAND3` (each word in a line has its own write-on span).
- **Layout:** `JEV_C/SIZE`, `HAND1_*`, `ARROW1_TAIL/TIP`, `CARD_W/GAP/R/CY`, `NUM_SIZE`, `EMOJI_C/H`, `HAND3_*`.
- **Sounds:** `SFX`.

## Template candidates (add to `MOTION_SCENES.md` if the user likes them)

- **Plan pages that scroll up:** one page per point of "in this video I'll show…"; the content scrolls up one screen per point over fixed paper.
- **Blurred teaser cards:** a row of numbered 16:9 cards playing blurred footage, for "the N projects / examples you'll see later" without spoiling them.

## Feedback

- (no feedback on render 1 yet)
