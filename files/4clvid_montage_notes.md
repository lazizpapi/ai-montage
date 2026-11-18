# 4clvid: one loop, one video (clvid series, 2026-11-01)

**Brief:** "transcribe and give me ideas", then direction A from `_work/4clvid/motion_ideas.md`. No feedback on the render yet.

**Files:** source `sources/clvid/4clvid.mp4` (3840×2160, 29.97 fps, 1253 frames, 41.81 s, voice peak −1.5 dB). Pipeline in `_work/4clvid/`. Renders in `output/clvid/`: `4clvid_montage.mp4`, `4clvid_montage_no-sfx.mp4`.

**Transcript:** whisper large-v3, corrected by hand (`text.json`), then `align_mms.py`. Gemini wasn't retried, since the 2clvid session had just found the key out of credits. "Claude Maxʼga" (38.51, heard as "cloud begge" / "cloud bek") is confirmed by the user. Least sure, neither on screen: "sifatli boʻlsin desangiz" (37.21), "juda ham yoqib chiqmasa" (9.02).

**Source quirks:** jump cuts at 6.57, 38.31 and 39.41 s. The camera is locked off. Speech runs to 41.79, so there is no tail.

## Timeline

| Time | Word | Move |
|---|---|---|
| 0.49 | looping | Ink pill top right (3220, 360), white serif word; its two o's are orange loop arrows that spin up and keep crawling |
| 1.71 | yaʼni | Video card rises on the left, track draws around it, three stations pop |
| 2.61 | AI | Claude logo, 560 px, right (3220, 1020) |
| 3.65–4.14 | koʻrib | Arrow on the eye station; scan line down the card |
| 4.61 | yoqmagan | Red circle draws on one spot; arrow on the pin station |
| 5.79 | ustida | Circle turns green, ✓ draws, card sharpens a step; arrow on the send station |
| 6.26 | | Word and logo off before the 6.57 cut |
| 8.01 | birinchi | Blur jumps up (σ 30), counter pill pops at "1" |
| 9.29–10.72 | yoqib chiqmasa | Red thumbs-down on the card's corner, card dims |
| 10.75–11.85 | looping | Arrow runs one full lap |
| 12.87 | Claudeʼga | Composer slides in on the right (2690, 520, 1060×660) |
| 13.68–16.32 | mana… ishla | His own words type in word by word, "kamchiligi" in red |
| 14.37, 14.53 | kamchiligi | Two red pins drop on the card; arrow on the pin station |
| 16.65, 16.92 | prompt, berasiz | "prompt" tag; send pressed, text goes up and out; pins off, counter 2, card sharper |
| 17.58, 18.78, 20.12 | yana ×3 | Arrow lands on eye, pin, send: one station for each "yana". Third pin on 18.96, second prompt types 18.81–19.83 |
| 20.56 | berasiz | Send, counter 3, card sharper |
| 20.92 | | Composer off |
| 21.56, 21.84 | toʻrt, besh | Whole laps, counter 4 then 5, fully sharp by 22.14 |
| 22.90–23.32 | oʻzingiz | 1clvid's dark stage rises, card grows to 1880 px tall, centred |
| 24.27 | darajaga | Green ✓ stamp |
| 24.84–25.22 | | Stage drops, card back home by "Toʻgʻri" |
| 26.80 | limitingizni | "Limit" card on the right (2690, 410): bar at 100 % |
| 28.06, 28.26, 28.42 | tez yeb qoʻyadi | One lap per bite: bar drops 72 → 46 → 24 %, scalloped edge, crumbs |
| 28.96–29.40 | Bitta | Bar refills. Card grows on 29.26 to take the "Bitta video" row |
| 30.52 | besh soatlik | "5 soat" pill |
| 31.30–32.16 | balkim yetishi | Limit falls to 28 %, video progress fills, green ✓ |
| 33.12–33.52 | qiyinligiga | Refill, row flips to red "Qiyin video" |
| 34.68–35.22 | yetmasligi | Limit drains to 0 % in red, progress stops at 62 %, red ✗. **The video freezes and goes grey** |
| 35.72 | | Limit card off; the frozen card stays through "Lekin…" |
| 38.31 | jump cut | The video starts again, colour returns, arrow runs a lap and keeps crawling |
| 38.48 | Claude | Claude + "Max" card, bar at its old 30 % width |
| 39.84 | koʻp limit | Bar shoots across, a white tick marks the old limit, "koʻp limit" inside it |
| 40.60, 40.98 | yaxshiroq, video | "Yaxshiroq video" row fills, ✓. Held to the end |

## Layout

- Track: stadium centred (720, 850), 900×1440, stroke 34, inside x 270–1170. Stations at laps 0, ⅓, ⅔.
- Card at home: 620×1102, same centre. Right zone x 2690–3750.
- The left and right objects stay put for the whole clip, so the head is never covered, except by the one takeover.

## Changes from the ideas file

- The card lives on the left from the start, rather than starting right and moving on the cut. Everything is one object that way, and it clears his hand on the left.
- The stations were added so the three "yana" each land on something. The ideas file had plain ring ticks.
- The frozen card stays through 35.97–38.31 instead of the frame clearing, so 38.31 has something to bring back.
- The real shorts arrived while this clip was being built, so the card plays `sources/clvid/shorts/mid.mp4` from its start rather than a placeholder. "Worse" is that video blurred and desaturated.
- 👎 is drawn in code. The Fluent emoji wasn't in the project and wasn't fetched.

## Assets

Claude sprite from `_work/1.2/assets/`, `bg_dark.png` from `_work/1clvid/`, fonts from `_work/reel3/fonts/`. Everything else is drawn in `render.py`.

## Sound

31 sounds, −26 dB at the loudest, with the voice peak still at −1.4 dB after the mix. New synth: `bite`, three on the limit bar.

## Checks

Frame 10 of the output matches frame 10 of the source (mean abs Y difference 0.50, against 2.52 for frame 11). Full 1253 frames. Checked on stills and contact sheets, not watched in motion.
