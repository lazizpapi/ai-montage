# REA 1 montage notes

**Source:** `sources/REA/1rea.mp4`, 8.81 s (264 frames), 1920×1080, **29.97 fps**, AAC 48 kHz. First clip of the REA series (REA/1–6).
**Output:** `output/REA1_montage.mp4` (voice + sfx), `output/REA1_montage_no-sfx.mp4`. Pipeline: `_work/rea1/` (`prep.py` → `render.py full video_noaudio.mp4` → `sfx.py` → mux as CLAUDE.md).

## Brief
Hook clip. "Mana shu sunʼiy intellektga xuddi mana shu texnikani ulaganimdan keyin, Claude sunʼiy intellekti bor-yoʻgʻi bittagina prompt orqali Duolingo ilovasini noldan toʻliq yasab berdi." No B-roll exists. The "technique" is **REA (reverse engineer anything)**, a GitHub tool; the user said putting its own image would be wrong, so we drew our own object (grey cartridge, magnifier, "REA" label). Duolingo art from the user: `creatives/duolingo.png` (8 owl poses on cream) and `creatives/duolingo-screen.png` (welcome screen, 520×924). Ask: drop the screen's pieces in one by one and make the owl say hi with its wing.

## Timeline (word times from Gemini 3.1 Pro + MMS_FA)
| Time | Word | Beat |
|---|---|---|
| 0.25 | sunʼiy intellektga | Claude orange tile (`_work/1.2/assets/claude.png`) pops over the monitor, centre (430, 470), 270 px |
| 1.50–1.92 | texnikani | REA cartridge slides in from the left edge over the laptop |
| 1.98–2.24 | ulaganimdan | rises and docks behind the logo (its gold-contact tab hidden), click + squash-pulse + orange ring |
| 3.14 | Claude | bump + wiggle that settles upright (rotating it 30° left the tile crooked; changed) |
| 4.06–4.40 | bor-yoʻgʻi | chat bar rises low centre (860×96, y 930–1026) |
| 4.50 | bittagina | orange "1" badge stamps on the bar's top-left corner |
| 4.62–5.28 | prompt | "Duolingo ilovasini noldan yasab ber" types (our line; the user gave no prompt) |
| 5.40 | orqali | send pressed; 5.50–5.86 logo, cartridge (left) and bar (down) leave |
| 5.53–5.83 | Duolingo | owl (jump pose) leaps up from below the frame, lands on the desk at (1752, feet 1046) as the happy pose with a squash |
| 7.02 | noldan | phone pops, x 1495–1905, y 150–860; screen = the welcome screen at 0.74 scale |
| 7.12–7.48 | noldan | wordmark, tagline, GET STARTED, I ALREADY HAVE AN ACCOUNT drop in from above |
| 7.10–7.77 | toʻliq | owl hops from the desk into its slot on the screen, floor line grows |
| 7.98–end | yasab berdi | owl waves its wing (±16°, 2.6 Hz) |

SFX (all < 0.1 s, −27 to −31 dB): pop 0.28 L, clunk 2.24 L, pop 4.52, tick 5.41, pop 5.83 R, tick 7.77 R.

## Asset fixes
- Owls keyed off cream (255,253,245): distance alpha + border flood fill (eye whites kept), floor shadow removed by grey test below the feet, specks/sparkles dropped by component area, edge choked 2 px (the sheet has a pale rim).
- Screen pieces keyed off white; speck filter must stay tiny for text (min_area 30 removed the periods in "free. Forever.").
- Wave: `scr_owl.png` split along (70,48)–(42,108); wing layer keeps a 12 px wing-green strip past the cut and is drawn behind the body, rotated about (52,96).

## Layout
Speaker x ≈ 640–1400 (arms to ~1560 low), head top ≈ y 60, so nothing can go over the head. Free: left over the monitor (240–620 × 360–600) and laptop; right in front of the lamp (x > 1450).

## Status
First full render delivered 2026-10-19; waiting for user feedback.

## Revision 2 (2026-10-19, user feedback)
The user asked for: Claude turned 3D with a visible port the chip goes into; the chip appearing on the desk where his
hands land (~2.27 s, "I thought the chip is gonna be there"); the prompt box and owl a bit higher; the phone moved
toward him; a bigger owl; and a zoom on him so the right side has more room.
- **3D slab:** `Proj` (tilt about x, yaw about y, FOCAL 1400) + `setPolyToPoly` homographies. Sides = the tile's
  silhouette stacked back to front (darker at the back), front = `claude.png`. Size 300, depth 0.30×, centre (430, 420).
  Turns 1.30–1.80 to (−40°, −24°) so the underside with a dark port (0.56× wide) faces the viewer; settles 3.00–3.40
  to (−22°, −16°) with a slow yaw sway.
- **Chip:** pops at 2.25 standing on the desk between his hands, bottom-centre (1090, 995), 0.8×; flies 2.42–2.78 (corner
  lerp from the desk quad to the 3D plugged quad, +150 px arc); pushed in 2.78–2.88 in the port's mid-plane, clipped at
  the port line; click + ring at 2.88.
- **Zoom:** 5.40–5.90, 1.00 → 1.15 anchored at the top-right corner (1920, 0), held to the end (the speaker moves left
  ~135 px; the desk drops out of frame).
- Bar centre y 978 → 912. Owl uses `owl_*@2x.png` (Lanczos 2x + alpha re-tightened) at 0.75 = 1.5x, standing feet
  y 1000 at x 1712. Phone centre x 1700 → 1625, top 150 → 140.
- The user renamed the clips to `sources/REA/1rea.mp4` … `6rea.mp4` mid-session; `render.py` points at `1rea.mp4`.

## Revision 3 (2026-10-19)
User: "the flash card should be bigger and show at least 1 second; sound effects a bit louder".
- Chip on the desk 0.8x → 1.15x, stays 2.25–3.25 with a gentle bob (faded out before the flight); flies 3.25–3.58,
  plugs 3.58–3.68 (click on "intellekti"); slab settles 3.80–4.20. The "Claude" bump (3.14) now happens while the chip
  still waits on the desk.
- Tile 300 → 340, port 0.56 → 0.60 of the tile (the tile's flat bottom edge is 63 % of its width), so the plugged chip
  is ~0.97x.
- All sfx +5 dB (now −22 to −26 dB peak); the chip's appearance is a pop instead of a tick.
