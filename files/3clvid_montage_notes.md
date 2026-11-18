# Clip 3clvid (`sources/clvid/3clvid.mp4`): montage notes

"How is this video made? It writes it as code, goes to the browser by itself and watches it, then works on any errors or parts it doesn't like." The clip after 2clvid and before 4clvid, which opens on "looping". The user asked for ideas and suggested B-roll, then picked direction A in `_work/3clvid/motion_ideas.md`.

## Output

| File | Contents |
|---|---|
| `output/clvid/3clvid_montage.mp4` | voice + 12 tiny sounds |
| `output/clvid/3clvid_montage_no-sfx.mp4` | voice only |
| `output/clvid/3clvid_v1_placeholder.mp4`, `…_no-sfx.mp4` | v1, with the drawn sunrise (renderer: `_work/3clvid/render_v1.py`) |

- Specs: 3840×2160, 29.97 fps (30000/1001), 14.48 s (434 frames), H.264 CRF 16 bt709, AAC 256k. Voice peak −1.5 dB, unchanged after the mix. Sounds peak at −26 dB.
- No jump cuts in the source. Frames before 0.38 s pass through untouched (PSNR 46–48 dB against the source, on Y).
- Text: the Gemini call returned no text, so whisper, corrected by hand, then `align_mms.py`. Least sure: "man sizga" (1.46), "qani qanaqadir" (10.08), "yoqmidigan" (11.92), "ana oʻshani" (13.40). Not checked by the user. None of them go on screen.

## Look

The clvid kit: 1clvid's dark stage (`bg_dark`), 2clvid's video card and flip, the user's reels from 1clvid, Claude's paper and ink (`#FAF9F5`, `#141413`, accent `#d97757`), Source Serif 4, Inter, SF Mono. The code window is dark with a `#625C54` rim, because `TERM` alone disappeared on the dark stage. No glow.

The pixel critters are in by default (laptop, detective, wizard). `CRITTERS=0 python render.py …` gives a version with a plain magnifier instead. The user hasn't chosen yet; both previews are in `_work/3clvid/prev/`.

## Timeline

| Time | Word | What happens |
|---|---|---|
| 0.38 | "video" | Card rises right of his head (x 3140, y 720, 697×1240) playing `mid`, with `left` and `right` fanned behind it (±225 px, ±9°, ×0.88). All muted |
| 0.93 | "yaratiladi" | Orange "?" twist-pops in the middle of the card |
| 2.92–3.30 | gap after "beraman" | Footage pushes out left with the stage in lock-step; card glides to centre and grows to window height; "?" spins out; the fan tucks in behind it and fades |
| 3.85–4.35 | "kod" | Card flips to its code side |
| 4.28–4.68 | | Code side opens into the full window (2720×1560) |
| 4.40–6.28 | "yozadi", "yozganidan" | Code types slowly on the words, then fast and scrolling. Laptop critter pops at 4.57. ✓ at 6.30 |
| 6.72–7.04 | "brauzerga" | Whip-pan to the browser (world x 1920 → 5420, 24 blur samples) |
| 6.94–7.30 | "oʻtib" | URL types, enter on 7.30, progress line, page fades in |
| 7.81 | "videoni" | `mid` plays from its first frame |
| 8.19 | "koʻradi" | Detective critter pops in |
| 8.96–10.26 | "koʻrgandan soʻng" | Five grabs flash and fly into the strip, each seeking further into the reel (1.5, 4.0, 5.5, 9.7, 11.6 s); the critter hops along under them. The last is the bad frame, and the player holds on it |
| 10.50–10.88 | | Push onto the player (×1.24); critter hops back from 10.58 and faces it |
| 10.87 | "xatolari" | Red box + "xato" on the caption running off the frame |
| 11.89 | "yoqmidigan" | Amber dashed box + "yoqmadi" on the reel's Claude critter, gone grey; the detective shakes its head from 11.92 |
| 13.03–13.53 | "boʻlsa" | Pull back to both windows (×0.54). The two code lines go red |
| 13.25 / 13.40 | "ana" | Wizard pops between the windows; spark from the wand to the code (0.35 s) |
| 13.59 | "oʻshani" | The ring leaves the code window over the top |
| 13.77 | "ustida" | The two code lines turn green and change |
| 14.04 | "ishlaydi" | The ring reaches the browser: the caption glides back, the critter turns orange, marks go green and fade, ✓ on the player, wizard and detective hop. The reel then plays on from the same frame |
| 14.40 | | The ring closes. Three dots keep turning to the end, ready for "looping" |

## Layout

World coordinates: at zoom 1 on the code window, world = frame. Windows are centred at x 1920 and 5420, y 1000. Inside the browser window: bar 130, player 720×1280 at (120, 205), strip thumbs 290×516 from x 970 every 337.5, critter feet at y 1530 and 600 tall. The ring is an ellipse about (3670, 1000), rx 1750, ry 1150, drawn behind the windows.

The real monitor is untouched (the user's call on 2clvid).

## The reels and what's staged

- **Reels:** `sources/clvid/shorts/` (720×1280, 30 fps), the same three as 1clvid. `mid` is the card and the browser's video; `left` (from 8 s) and `right` (from 12 s) are only the fan, chosen for brighter moments.
- **The bad frame is doctored from `mid` at 11.6 s** (`prep.py`), so both errors are staged. The caption pill is cut out and moved to x 530, with the plate under it filled column by column. The critter is greyed by a hue mask inside its box. `render.py` crossfades back to the real colours and glides the pill home, which lands on the real frame.
- The code is a mock, not a real file. "xato" and "yoqmadi" are my labels, not quoted by the user.
- The card's "1.0M" pill is 1clvid's placeholder, and 1clvid's `VIEWS` are still invented.

## Sounds (12)

Two pops (card, "?"), four swishes (2.92, 3.85, 6.72, 13.03), tick on the ✓, click on enter, pop on the detective, thump on red, pop on amber, ding at 14.04. None during typing, the strip, the zap or the ring.

## Feedback

- B-roll was the user's own suggestion; direction A picked from `motion_ideas.md`.
- v1 → v2: "use the official reels I had in 1clvid". The drawn sunrise and "Tong" title are gone, and the staged errors were redesigned to fit the real frame.
