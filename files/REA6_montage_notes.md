# Video REA/6 (`sources/REA/6rea.mp4`): montage notes

"Let's install the reverse-engineer-anything MCP and build an app; in this video I'll build Ustoz AI as a test", then an 18 s Ustoz AI ad (70+ professions: AI, mobilography, editing, graphic design; download from the link below).

## Output

| File | Contents |
|---|---|
| `output/REA6_montage.mp4` | voice + 10 tiny sounds |
| `output/REA6_montage_no-sfx.mp4` | voice only |

- Specs: 1920×1080, 29.97 fps (30000/1001), 24.56 s (736 frames), H.264 CRF 15 bt709, AAC 256k.
- Supersedes `output/REA6_dive-in.mp4` (head-only render made with rea5). The first 0.75 s is the same pull-back, so REA5 → REA6 cut seamlessly.
- Frames with no overlay pass through untouched (0.75–0.95, 4.60–5.05, 15.72–16.11, 21.62–21.72).

## What he says

Word times: Gemini text + MMS_FA (`_work/rea6/transcript.txt`, made by another session that also wrote the first analysis). His voice peaks at about −2.5 dB, hotter than the series, so the sounds sit at −28 to −31 dB.

## Brief

v1 took the other session's plan (terminal install → phone → 70+ → one profession per word → link + download) plus the user's assets and one note: for "sunʼiy intellekt", **stacked Claude / Gemini / ChatGPT cards, every one visible** (dictated "claude gmeini and claude": read as ChatGPT).

## Timeline (v2, current)

| Time | Word | Beat |
|---|---|---|
| 0.00–0.75 | | pull back out of the monitor's starburst hub (rea5's dive mirrored; `R5.render_frame(…, 6)`) |
| 0.95 | reverse | big terminal pops, left (x 34–774, y 140–390; Menlo 26 px) |
| 1.02–2.62 | reverse engineer anything degan MCPni | types `claude mcp add reverse-engineer-anything` |
| 2.90 | oʻzimizga | Enter: the window dips 1.8 %; "Installing" + a blue progress bar fills with a little stall (0 → 38 → 52 → 100 %) |
| 3.36 / 3.42 | oʻrnatib | green "✓ reverse-engineer-anything: connected", new prompt; green ✓ stamp on the corner |
| 4.30–4.58 | | terminal slides out left |
| 5.05–5.45 | bitta | **B-roll takeover**: the footage pushes up, the blue paper (`bg_paper.png`, from 1.1b) comes up from the bottom |
| 5.30–5.85 | app | big phone (408×851, screen 378×821) rises into the centre, then **stays still** (only the paper drifts left, ~1.8 %/s) |
| 5.80 | yasab koʻramiz | empty app (skeleton blocks) builds |
| 8.00 | (before "Ustoz" 8.21) | white splash, Ustoz AI logo pops; phone bumps 3 % |
| 8.65 | | app opens: the user's recording zooms 1.08 → 1 while fading up, plays (home feed, then Mini Apps) |
| 11.30–11.80 | Ustoz AI | phone slides left to x 640 |
| 12.31–12.71 | yetmishtadan | "70" counts up in 8 steps on the right, **Duolingo style**: Nunito Black 300 px, white face, navy lip (15 px) + outline, soft shadow; every step pulses, the landing harder |
| 12.73 | ortiq | green "+" (Duolingo green, darker lip) pops |
| 15.30–15.70 | U yerdan | the takeover pushes back down, the footage comes down from the top |
| 16.11 | sunʼiy intellekt | AI card fan (190 px cards, 140 px apart, ±12°) deals out at (410, 262): ChatGPT, Gemini, Claude on top |
| 16.81 | mobilografiya | camera 300 px at (1630, 245), tilted 5° |
| 17.61 | montaj | video edit 268 px at (380, 600), −4° |
| 18.15 | grafik dizayn | Photoshop 252 px at (1660, 610), 4° |
| 20.31 | kasblarni | the four bounce in a wave |
| 21.18–21.58 | | staggered ease-in-back exits |
| 21.72 | Pastdagi | Ustoz AI app icon, 280 px, **centred below the chin** at (1012, 735), still (no float); three white chevrons pulse downward under it |
| 23.68–24.18 | yuklab olsangiz | chevrons fade; **the icon fills with green** from the bottom (wavy top edge), the U turns white |
| 24.20 | boʻladi | the icon bounces; holds to the end |

## Assets (`prep.py` → `_work/rea6/assets/`)

- `logos/ustoz-ai.jpg` is really a **transparent PNG**; cropped to `ustoz_logo.png` (splash) and `ustoz_mark.png` (the U, rows above the first empty band). The navy logo is unreadable on the dark wall, so it only appears on white (splash, app icon).
- AI cards: Claude = `_work/1.2/assets/claude.png` (already an app-icon card); Gemini keeps its white background on a white card; ChatGPT black on a white card. Logos at 56 % of the card.
- `emojis/camera.png`, `emojis/video-edit.png`, `logos/photoshop.png` (3840 px) cropped to alpha, ≤ 512 px, shown bare (soft floor shadow).
- `creatives/ustozai-vid.MP4`: 1320×2868 HEVC 60 fps, full range (`in_range=pc`); 0–7.6 s → `scr_ustoz.npy` 420×912 at 29.97 fps. Avoid ~17 s on (Control Center).
- `bg_paper.png`: the user's blue crumpled paper, 2400×1350 (from `_work/1.1b/assets`), so it can drift.
- Fonts: Menlo (system), Nunito-900 (from rea3).

## Layout

Same set as REA/1–5. Head x ≈ 870–1200, top y ≈ 80, chin y ≈ 450; arms reach x ≈ 550–1610 at 19 s. Left zone x 30–600 above the laptop (y < 690), right zone x 1600–1910.

## Sounds (`sfx.py`, rea4's synths)

tick 3.44 L (−28) · swish 5.07 (−31, takeover in) · pop 5.70 (−29) · pop 8.02 · tick 12.75 (−29) · pops 16.13 L, 16.83 R, 17.63 L, 18.17 R · tick 24.22 (all −28 unless noted).

## Easy to change (constants at the top of `_work/rea6/render.py`)

Timing: `TERM_POP`, `TYPE`, `ENTER`, `DONE`, `BROLL_IN`, `PHONE_IN`, `SKEL_BUILD`, `SPLASH`, `APP_OPEN`, `PHONE_SHIFT`, `COUNT`, `PLUS`, `BROLL_OUT`, `PROF`, `WAVE`, `PROF_OUT`, `APP_POP`, `DL`, `DL_DONE`. Text: `CMD`. Layout: `TX…TH`, `PCX0/PCX1`, `COUNT_C`, `SLOT`, `TILT`, `FAN`, `CARD`, `ICON_SIZE`, `APP_C`, `APP_S`. The head comes from `_work/rea5/render.py` (`OUT6`, `SMAX`). v1 is kept as `render_v1.py`.

## Feedback

- **v1 (2026-10-20):** opening cool; make the install part better/bigger. The phone on the right was too small and floated/shook: make it a B-roll (footage goes up, background comes from the bottom, the whole phone comes out big in the middle). Ustoz AI splash ~8.0 s, then the recording. 70+ should match the scene and use a Duolingo-style font. The profession icons are good but should be bigger and closer to the face, less symmetric/edge-hugging. The end logo goes in the middle just below the chin, bigger, no green ring; the app itself goes green.
- **v2 (2026-10-20):** all of the above applied (B-roll 5.05–15.70 keeps the 70+ inside it).
- **v3 (2026-10-20):** "the end logo a bit lower; the 4 logos are too close to me, I didn't say that close." End icon y 655 → 735; profession icons moved about halfway back toward v1's edges (v1 x 300/1748, v2 x 470–560/1475–1535, now x 380–410/1630–1660). Waiting for feedback.
