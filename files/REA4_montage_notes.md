# REA 4 montage notes

**Source:** `sources/REA/4rea.mp4`, 7.57 s (227 frames), 1920×1080, **29.97 fps**, AAC 48 kHz.
**Output:** `output/REA4_montage.mp4` (voice + sfx), `output/REA4_montage_no-sfx.mp4`. Pipeline: `_work/rea4/`
(`prep.py` → `render.py full video_noaudio.mp4` → `sfx.py` → mux as CLAUDE.md).

## Brief
"Sababi bu texnikani siz sunʼiy intellektga oʻrgatish orqali har qanday veb-sayt yoki veb-dastur ilovalarni birga-bir
nusxasini koʻchirsangiz boʻladi." (Teach the AI this technique and you can copy any website or web app one-to-one.)
The user asked for B-roll motion ideas; three concepts were offered (`_work/rea4/motion_ideas.md`), they picked **A**
("teach it → any site → 1:1 copy", continuing REA/1's cartridge + Claude and REA/2's left/right comparison).
Assets from the user: `creatives/youtube-home.png` (their own channel), `airbnb.png`, `spotify.png`, `netflix.png`
(iPad screenshots). No web-app screenshot was given, so "veb-dastur" uses the Duolingo welcome screen from REA/1.

## Timeline (word times from Gemini 3.1 Pro + MMS_FA)
| Time | Word | Beat |
|---|---|---|
| 0.58 | texnikani | REA cartridge (rea1's design) pops standing on the laptop's top edge, bottom-centre (290, 752), 0.85× |
| 1.32 | sunʼiy intellektga | Claude tile pops above it, centre (290, 300), 250 px; turns into the 3D slab 1.42–1.80 |
| 1.84–2.22 | oʻrgatish | cartridge flies up (90 px arc) and plugs into the port; click + orange ring at 2.22 |
| 2.24–2.70 | orqali | orange progress ring (r 200) fills clockwise round the tile, pulses out, fades by 3.25 |
| 2.75 | har | browser window pops in the right zone (x 1320–1860, y 140–466), showing Netflix |
| 2.93 / 3.11 / 3.28 | qanday … veb-sayt | the page slides up to Spotify, Airbnb, then lands on YouTube (overshoot); URL pill follows |
| 3.95 | veb-dastur | phone with the Duolingo welcome screen pops over the window's lower-right corner (top y 380) |
| 4.70–5.05 | ilovalarni | Claude group slides out left |
| 5.45 | birga-bir | empty copy (skeleton page + skeleton phone, URL "localhost:3000") pops on the left (x 30–570) |
| 5.62 | birga-bir | orange "1:1" badge stamps on the copy's top-left corner |
| 6.07–6.95 | nusxasini koʻchirsangiz | orange scan line sweeps the original; the copy fills in behind a matching line |
| 7.17 | boʻladi | green ✓ stamps on the copy's top-right corner; holds to the end |

SFX (−22 to −25 dB, all < 0.1 s): pop 0.61 L, pop 1.35 L, clunk 2.22 L, pop 2.78 R, tick 3.36 R, pop 3.98 R,
pop 5.48 L, tick 7.19 L.

## Asset fixes
- Screenshots: cut the left 40 px (iPad stage-manager handle) and the bottom 90 px (home pill); YouTube also loses its
  browser bar (top 142 px). Cropped to 1.85:1 from the top (taller) or from the **left** (wider; a centred crop cut
  Spotify's logo), saved 1000 px wide (2× the 540 px page area).
- First reel (7 pages in 0.5 s, slot-machine style) only showed blur; changed to 3 discrete 0.09 s slides so each
  site is readable for ~5 frames.

## Layout
Same set as REA/1. Speaker x ≈ 620–1700 with arms, head x 910–1240, top ≈ y 80. Free: left x 0–600 above the laptop
(lid top ≈ y 740), right x 1300–1910 above y ~720. The phones were first placed higher and covered a third of the
page; moved down to top y 380 so they only overlap the window's corner.

## Status
First full render delivered 2026-10-20; waiting for user feedback.
