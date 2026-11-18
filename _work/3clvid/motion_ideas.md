# 3clvid: motion ideas (2026-11-01)

**Picked: A, the B-roll, then v2 with the real reels from 1clvid. See `files/3clvid_montage_notes.md` for the final timeline.**

## The clip

- `sources/clvid/3clvid.mp4`: 3840×2160, 29.97 fps, 14.48 s (434 frames), voice peak −1.5 dB. Talking head, no B-roll.
- No jump cuts. The peaks at 0.27 and 2.07 s in the frame differences are his hands and a glance, and the wall doesn't move.
- The Gemini call returned no text, so this is whisper, corrected by hand, then force-aligned (`transcript.txt`). Least sure: "man sizga" (1.46), "qani qanaqadir" (10.08), "yoqmidigan" (11.92), "ana oʻshani" (13.40). None of these go on screen.
- The next clip opens with "AI da looping degan termin bor" (rough whisper of `4clvid`), so this one can end by handing it the loop.

**What he says**

| Time | Speech | Meaning |
|---|---|---|
| 0.16–2.94 | Oʻzi bu video qanaqa yaratiladi, man sizga qisqacha tushuntirib beraman. | How is this video made? I'll explain briefly |
| 3.24–4.98 | Bu videoni bu kod shaklida yozadi. | It writes the video as code |
| 5.36–8.60 | Kod shaklida yozganidan keyin, oʻzi brauzerga oʻtib, oʻsha videoni koʻradi. | Then it goes to the browser by itself and watches that video |
| 8.96–14.38 | Videoni koʻrgandan soʻng, qani qanaqadir bitta xatolari boʻlsa, oʻziga yoqmidigan joylari boʻlsa, ana oʻshani ustida ishlaydi. | After watching, it works on any errors or parts it doesn't like |

**Frame (rough, from stills)**

- Same room and locked-off camera as 2clvid.
- Head stays around x 1500–2450, top y ≈ 60, chin y ≈ 1100. Off-limits.
- Left zone: x 100–1450, over the monitor. Right zone: x 2550–3750, over the poster.
- His hands reach up to y ≈ 1300 on both sides (6.7 s on the left, 0.05 s on the right). Side overlays stay above that.
- The real monitor stays untouched, as the user decided on 2clvid.

## Directions

### A. "Claude's loop" B-roll (recommended)

He asks the question on camera. Then one continuous B-roll on 1clvid's stage from 3.24 to the end, built as three stops: code window → browser → fixing, with the camera travelling between them. The arrows close into a ring on "ishlaydi", which sets up "looping" in 4clvid.

This is a process with three clear steps, and it's hard to show beside a head because the windows need to be big. B-roll also gives his 14 s some contrast after 2clvid's overlays.

### B. "Beside him"

No B-roll. Code window on the left, browser on the right, about 1200 px wide each, with a line passing behind his head between them (RVM matte, as in art1). He stays on screen, but the windows are small and his hands sweep under them, so the errors are harder to see.

### C. Real screen recording

Same structure as A, but a real recording of Claude making a video plays in a Mac window on the stage, sped up to fit the words. It's the most convincing option because it proves the claim. It needs that recording from the user. A can swap to it later, since the windows are placeholders either way.

## Moment by moment (for A)

| # | Time | Land on | Move | Copy from |
|---|---|---|---|---|
| 1 | 0.40–2.90 | video 0.46, yaratiladi 0.96 | Video card from 1–2clvid pops right of his head; an orange "?" twist-pops on it and waits. "Qisqacha" stays plain | 1clvid cards, `seq01` B04 |
| 2 | 2.94–3.30 | silent gap | Footage pushes out left, stage comes in with it. The card glides to centre, "?" spins out | `cl3` push |
| 3 | 3.38–4.98 | kod 3.92, yozadi 4.60 | Card flips in 3D, same as 2clvid's flip: its back is a Claude window, which widens and types `video.html` from "yozadi" | 2clvid move 2, `reel1` terminal |
| 4 | 5.36–6.70 | yozganidan 5.90 | Code scrolls fast, ✓ when it finishes, tiny tick | `rea6` |
| 5 | 6.78–7.76 | brauzerga 6.78, oʻtib 7.30 | Whip-pan right to a browser window; URL pill types `localhost:3000/video.html`; page loads on "oʻtib" | `1.2` whip-pan, `rea4` browser |
| 6 | 7.84–8.60 | videoni 7.84, koʻradi 8.22 | Video plays in the browser. Detective critter hops in with its magnifier on "koʻradi" | `reel1` `draw_mascot` |
| 7 | 8.96–10.85 | koʻrgandan 9.30 | Playhead scrubs; frames drop one by one into a filmstrip under the browser; the magnifier travels along it | new |
| 8 | 10.90–11.62 | xatolari 10.90 | Playhead stops. Push into a frame where the title runs off the edge: red box snaps on it | `reel3` `card_code` red |
| 9 | 11.68–13.01 | yoqmidigan 11.92, joylari 12.43 | Second mark in amber, on a logo that's too small. Critter shakes its head, so it reads as Claude's own taste, not just a bug | new |
| 10 | 13.01–14.48 | ana 13.40, ustida 13.77, ishlaydi 14.04 | Pull back: code and browser both in frame. Wizard critter zaps a spark back to the code, the lines flip red → green, both marks snap right in the browser. Arrows draw and close into a ring that keeps turning | `reel3` `wiz_pose`, `spark`; `reel1` B08 diff |

**Look:** 1clvid's stage (whichever theme its session settles on), with cream Claude windows (`#FAF9F5`, ink `#141413`, Source Serif 4, Menlo for code). No neon or glow. About 10 tiny sounds on arrivals, none during typing or the whip-pan.

**Critters:** they're the old pixel art, used in reels by the user's choice. Moves 6, 9 and 10 also work without them, using only the magnifier and the marks. Show one still of each before the full render.

**The errors are staged.** Whatever video plays in the browser, the title and the logo are knocked out of place on top of it, so the fix is visible.

## What's needed

- One real Claude-made video to play in the browser. The same one can fill the blank cards in 1clvid and 2clvid. Until then it's a placeholder animation drawn in code.
- Optional: a real screen recording of Claude doing this, for direction C.

## Other note

"Looping" handoff: if 4clvid's session wants it, the ring can stay as a small element when 4clvid opens. That session is running now, so nothing there is touched yet.
