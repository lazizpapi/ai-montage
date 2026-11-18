# Video art/1 (`sources/art-illustration/Art Intro.mp4`): montage notes

The first clip of the Art Illustration course, a new series with a different speaker: "Today we start the Art Illustration course. I'll teach it professionally. We work in Procreate. I'll teach vector and raster work over the lessons. Today is lesson 1, and in it we learn to turn this boy into this national character. Let's start."

## Output

| File | Contents |
|---|---|
| `output/art/art1_montage.mp4` | voice + 15 tiny sounds |
| `output/art/art1_montage_no-sfx.mp4` | voice only |

- Specs: 3840×2160, 29.97 fps (30000/1001), 22.22 s (666 frames), H.264 CRF 16 bt709, AAC 256k. Voice peak is −4.3 dB, unchanged after the mix. First and last frames are clean; no internal cut.
- Frames that pass through untouched: 0–0.60, 6.64–7.34, 11.68–11.96, 15.78–15.96, 20.44–21.18.

## The brief and how it was read

- The user pointed at "around 9 and 10 seconds" for the before/after gesture. The frames say otherwise: at 9.4–11.3 s the hands move on "vektor va raster", and the before/after gesture is at **16.0 s (palm out, screen right) and 17.0 s (hand up, screen left)**, on "mana bu bolakayni… mana bunday…". Right = before and left = after, as briefed. I put before/after there and used 9.4–11.4 s for a vector/raster beat. Tell the user if they meant otherwise.
- Sources: before = `sources/art-illustration/before_photo.png` (user's `IMG_5029.PNG`), after = `after_sheet.png` (`IMG_5083.PNG`, the artist's process sheet: photo in a blue gouache frame, sketch, painted character, sphere study, brush tabs, swatches). Both confirmed by the user. A third image in Downloads (a cartoon man at the university) was "random".
- The user didn't want to supply extra art (portfolio, time-lapse, layers, screen recording), so everything is built from the sheet, `logos/procreate.png` and code.

## The art series look (new)

| | Choice |
|---|---|
| Surface | the footage; takeover = the sheet's grey page (`#e4e4e4`) with a blue gouache patch (`#92b0e8`), generated in `prep.py paper()` |
| Colours | taken from the sheet: drum orange `#f5a03c`, rim `#b2622c`, cocoa ink `#2b1c12`; coat stripes for the ribbon: magenta `#e51e6e`, lime `#84d02f`, teal `#189678`, sky `#28aadc`, blue `#3a6ed7` |
| Type | **Caveat Brush** (fontsource, OFL), cocoa ink on an orange gouache stroke, or white + the house shadow on the footage. Roboto Medium in the Procreate UI. It has no Uzbek ʻ, so check before putting a word with one on screen |
| Rules | the 16:9 house rules: no glow, few tiny sounds, head stays clear |

## Timeline

| Time | Word | Beat |
|---|---|---|
| 0.60–1.42 | Art Illustration | two orange strokes paint on the wall right of the head, cocoa letters reveal with them, a drawn brush rides along and leaves |
| 2.20 | start | a small spatter beside "Art" |
| 3.02–3.44 | Sizga | paper up over the footage (covers the title) |
| 3.58–4.12 | Art Illustrationni | the artist's four brush tabs pop, left |
| 3.60–5.00 | | pencil outlines a circle, the sphere study is painted into it by a brush |
| 4.22–4.67 | | the ten swatches wave in, right |
| 5.00–5.70 | professional | "Professional" on a stroke, low centre, small pulse at the end |
| 6.24–6.64 | oʻrgataman | paper back down |
| 7.34–7.90 | Procreate | the logo rises from behind the real iPad on the desk (clipped by the case's top edge) and arcs to the right |
| 7.92–8.26 | programmasida | a rebuilt iPad + Procreate UI grows out of the logo |
| 8.18–9.00 | ishlaymiz | a Pencil draws two curves; exit 9.06–9.28 |
| 9.32–9.98 | Vektor | a drum with Bézier nodes and handles, left; the top node is pulled and let go |
| 9.96–10.32 | raster | the same drum, right, its resolution dropping 96 → 44 → 22 in three steps |
| 11.34 | chizishni | both exit |
| 11.96–13.24 | darslarim davomida | a sketchbook on the right, pages turn: sphere, cube, eye, leaf, doʻppi |
| 13.56 | Bugun | it turns to a clean page |
| 14.00–14.58 | birinchi dars | "1-dars" writes on a stroke; small pulse on the second "birinchi"; exit 15.48 |
| 15.96 | mana (bu bolakayni) | **before:** the photo card rises off the screen-right palm |
| 16.98 | mana (bunday) | **after:** the character pops onto the screen-left hand as it rises, in pencil, and lands standing on the palm by 17.45 |
| 17.50–18.30 | milliy personajga | colour is painted in, top to bottom, with a brush following |
| 18.76–19.76 | aylantirishni | a band of the coat's six colours bridges from behind the photo, over and behind the head, into the character; the character kicks on landing (19.30) |
| 20.02 | | both exit as the hands drop |
| 21.18–21.60 | qani boshladik | a full Procreate canvas comes up with the photo imported |
| 21.66–end | | the Pencil starts the first circle; ends mid-stroke, ready for the lesson |

## Pixel layout (4K)

- Head: x 1124–2180 across the clip, top y 178–240 (`head.json`). By beat: title 1238–2020, Procreate 1344–2180, vector/raster 1124–1964, book 1220–1994, palms 1272–2038.
- Title x from 2150, stroke rows y 814–1428. iPad centre (2990, 900), 1400×1000. Drums centred (580, 680) and (2880, 660), R 390, labels at baseline 1270. Sketchbook centre (2880, 980), 880×1100.
- Palms: `palms.json`, NCC template tracking outward from 17.9 s, smoothed. Seeds at 17.9 s: left (1060, 1800), right (2528, 1680). Before 16.3 s (right) and 17.45 s (left) the tracker loses the moving hand, so those stretches are hand-keyed in `palm_right` / `palm_left`.
- Character: 1370 px tall, feet centre at palm x − 240, y + 22, with a soft contact shadow. Photo card: 1130 px tall, bottom just above the right palm, tilted 3.5°.

## Asset fixes

- **`logos/procreate.png` is not transparent:** it has a checkerboard and a "PNGate" watermark baked in. `prep.py` crops it and floods the light background away to get `assets/procreate.png`.
- Character: flood-fill from the border across the grey page, pencil lines and gouache, keep the largest blob, hand-mask the blue touching the coat hem at the left. `char_sketch.png` is a dodge-blend pencil version of the same drawing, not the artist's own sketch (theirs is half hidden behind the character on the sheet).
- Photo card is cut from the sheet with its frame and clip, not rebuilt.
- The brush tabs keep the artist's real labels, two of them in Russian ("Средняя насадка 1", "Гуашь 1").
- Brush and Pencil are drawn in code as stand-ins. emojis.com has good 3D palettes and brushes if the user wants to swap them in; nothing was downloaded from there.

## Word timings

Gemini credits are still out, so this used the fallback: faster-whisper large-v3, hand correction into `text.json`, then `align_mms.py`. **"milliy" at 17.53 is my reading of a garbled word ("dayminli") and hasn't been confirmed by ear.** It isn't on screen, so a different word changes nothing visible.

## User feedback

(none yet on the video. On the plan: the user confirmed the two images, called the third random, supplied `logos/procreate.png`, and didn't want the optional asset list.)
