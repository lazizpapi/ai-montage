# REA 3 montage notes

**Source:** `sources/REA/3rea.mp4`, 8.94 s (268 frames), 1920×1080, 29.97 fps. **Camera cut at frame 60 (2.00 s)** between "yoʻq" and "Hammaga".
**Output:** `output/REA3_montage.mp4`, `output/REA3_montage_no-sfx.mp4`. Pipeline: `_work/rea3/` (`render.py full video_noaudio.mp4` → `sfx.py` → mux as CLAUDE.md). No prep: it loads `_work/rea2/render.py` as a module (`r2`) for the phones and their screen clips.

## Brief
"Ikkalasida deyarli umuman farqi yoʻq. Hammaga assalomu alaykum, mening ismim Xondamir. Bugungi videoda biz reverse engineering bilan tanishamiz, yaʼni oʻzbekchasiga aytganda qayta muhandislik." User: show "no difference" in the first second; no animation over the introduction; animate 4–8 s. From the ideas list they picked **1A** (phones glide together + "=") and **2+1** (exploded phone + flip card).

## Timeline (Gemini 3.1 Pro + MMS_FA)
| Time | Word | Beat |
|---|---|---|
| 0.00 | | rea2's phones continue exactly as rea2 ended: `r2.pose(side, r2.END + t)`, screens at `r2.END + t` (clips are 9 s long for this) |
| 0.12–0.36 | Ikkalasida | left relights green (pulse ring), so both are lit |
| 1.00–1.45 | umuman | glide inward to x 545 / 1395, lean 4° toward each other |
| 1.44 | farqi | white "=" (150 px bars, 30 thick) pops at (970, 640) |
| 1.68–1.98 | yoʻq | phones and "=" drop out of the bottom, gone before the cut |
| 4.88 | reverse | white card (470×252) at (385, 470): "INGLIZCHA" / **Reverse** (orange); right: upright phone (0.8× of rea2's) pops at (1668, 560) |
| 5.29 | engineering | "Engineering" (ink); phone tilts to pitch 66°, yaw −12° (5.25–5.80) and explodes 5.38–6.15 (glass, display, logic board, battery, frame; top layers first, gap 128 px, dashed corner guides, gentle bob) |
| 6.88–7.22 | oʻzbekchasiga | card flips about the vertical axis; back reads "OʻZBEKCHA" |
| 7.92 / 8.34 | qayta / muhandislik | "Qayta" (orange) / "muhandislik" (ink) pop on the back; layers slam together 7.92–8.16 (clunk), stand upright 8.16–8.62, held to the end |

The display layer shows a still of the clone's path screen (`r2.SCREENS["right"][30]`). Urbanist 900 words 66 px, 800 header 27 px.
SFX: tick 1.46 C, pop 4.91 L, swish 5.43 R, tick 7.00 L, clunk 8.16 R (−25 to −30 dB).

## Tuning notes
- First 3D pose (pitch 56°, yaw −30°, focal 1700) threw the stack off the right edge with strong perspective; mostly straight-on tilt + focal 3600 stacks the layers vertically in the narrow right zone.
- At pitch 60° / gap 100 the opaque display hid the board and battery; 66° / 128 separates them.

## Revision 2 (2026-10-19, user feedback)
User: "make the phone bigger from 5 s, use Duolingo's font (Nunito or similar), the card looks like AI slop".
- **Card → Duolingo word-bank tiles.** White tile, 3 px #E5E5E5 border + 9 px #E5E5E5 bottom lip, radius 22, text #4B4B4B,
  **Nunito 800** 72 px (`fonts/Nunito-800/900.ttf`, from fontsource; Duolingo's own Feather Bold isn't public). Centred
  on x 385, rows y 420 / 556. "Reverse" drops in at 4.91, "Engineering" at 5.29 (from 46 px above, ease-out-back).
  No header labels. Each tile flips over its horizontal axis into the green "correct" state (#58CC02, lip #58A700,
  white text): "Qayta" 7.84–8.10, "muhandislik" 8.26–8.52, landing on the words. The flip on "oʻzbekchasiga" is gone.
- **Phone 0.80 → 1.10×** (upright ≈ 400×850), centre (1662, 540), gap 138, yaw −9°, and it slides 52 px left as it tilts
  (`P3_SHIFT`) so the exploded stack (x ≈ 1365–1900) stays in frame.
- Tick moved to the first tile flip (7.96).

## Status
2026-10-20: the left phone now plays the real Duolingo recording (see REA2 notes), and the exploded phone's display layer is the original Duolingo path screen (`r2.SCREENS["left"][0]`) instead of the clone, since it's the app being reverse-engineered. Both clips re-rendered.
