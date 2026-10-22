# REA 2 montage notes

**Source:** `sources/REA/2rea.mp4`, 6.51 s (195 frames), 1920×1080, 29.97 fps, AAC 48 kHz. Same set as REA/1.
**Output:** `output/REA2_montage.mp4` (voice + sfx), `output/REA2_montage_no-sfx.mp4`. Pipeline: `_work/rea2/` (`prep.py` → `render.py full video_noaudio.mp4` → `sfx.py` → mux as CLAUDE.md).

## Brief
"Koʻrishingiz mumkin chap tomonda Duolingoni haqiqiy versiyasi, a oʻng tomonda esa oʻsha Claude yaratib bergan birga-bir nusxasi." User: phones on the left and right with screen recordings, moving up/down and circling a bit; the left one glows when he says it, the right one glows on "oʻng tomonda".

## Screens
- **Right (Claude's copy):** the Duolingo clone in the iPhone 18 Pro simulator, from `~/Documents/screenshots/Screen Recording 2026-10-19 at 15.23.43.mov`, screen rect (2112, 290, 660×1448). Segments 1190.0–1193.4 (path with the owl) + 1207.6–1211.2 (path scrolls to "Talk about family"). Lesson "coffee" is at 1185–1187.5; 1188–1189.5 is a "Wait, don't go!" dialog; ~1197 the Attach-simulator panel covers it.
- **Left (real Duolingo):** `creatives/duolingo-vid.MP4`, the user's iPhone screen recording (1320×2868 HEVC, 59.8 fps, **full range**: decoded with `in_range=pc`, converted to RGB *before* the cover-scale/crop since 4:2:0 rounds the height to 920). Segments 0–6.50 (path; an orange "Задания октября" popup covers 6.53–9.37) + 9.45–11.5 (path; Control Center comes down ~11.6). rea2 uses frames 0–194; rea3 starts on the second segment. Before 2026-10-20 a stand-in from the simulator clip was used (`LEFT_STANDIN` in prep.py).

## Timeline (Gemini 3.1 Pro + MMS_FA)
| Time | Word | Beat |
|---|---|---|
| 0.08–0.72 / 0.20–0.84 | Koʻrishingiz mumkin | left / right phone rise from below the frame, swinging upright (±14°), ease-out-back |
| from ~0.4 | | float: circle 9×15 px + 2.2° rock, 2.8 s per lap, the two in opposite phase |
| 0.66–0.90 | chap (0.68) | left lights: Duolingo green (88,204,2) halo + 5 px outline + pulse ring, scale 1.07; right dims (28 %) and shrinks 4 % |
| 3.26–3.50 | oʻng (3.28) | left lets go and dims; right lights in Claude orange (217,119,87) (halo boosted 1.35× + a deeper orange layer, it sits on the bright lamp), held to the end |

SFX: swish 0.22 centre (−31 dB), pop 0.68 L, pop 3.28 R (−25 dB).

## Layout
Phones 366×772 (screen 340×746, bezel 13, corner 64), centres (312, 532) and (1660, 532). The right phone overlaps his left hand a little at x ≈ 1480–1560.

## Status
Revision 2026-10-20: real Duolingo recording swapped in; rea2 and rea3 re-rendered.
First render 2026-10-19 with the stand-in left screen; waiting for the real Duolingo recording. The screen clips are 9 s long because rea3 continues them; after swapping the left one, re-render rea3 too.
