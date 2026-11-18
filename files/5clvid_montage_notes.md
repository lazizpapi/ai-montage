# 5clvid montage notes

The outro of the clvid series (Claude making videos): "I gave you the skill: it writes the prompt, the prompt gets you the video", then like, subscribe, bye. The user asked for a transcript and ideas, three directions were offered (`_work/5clvid/motion_ideas.md`), and they picked A, "Skill → prompt → video".

- **Source:** `sources/clvid/5clvid.mp4`, 3840×2160, 29.97 fps, 727 frames, 24.26 s, voice peak −1.4 dB.
- **Shorts:** `sources/clvid/shorts/` (`left`, `mid`, `right`), the same three real videos as 1clvid, muted. `right` skips its black first 0.7 s.
- **Output:** `output/clvid/5clvid_montage.mp4` and `5clvid_montage_no-sfx.mp4`. Earlier cut: `5clvid_preview_v1.mp4` (drawn hills instead of the shorts; renderer kept as `render_v1.py`).
- **Pipeline:** `_work/5clvid/` (`prep.py`, `render.py`, `ytcard.py`, `sfx.py`, `transcript.txt`).

## Speech

Whisper, corrected by hand, then MMS_FA (the Gemini key has no credits). Least sure: "orasida" (3 s) and the middle of the third sentence (13–15 s). Neither goes on screen.

> Bu haqida oʻzi video qilishim kerak emasdi, lekin koʻpchilik orasida trendda boʻlganligi uchun silarga oʻsha skillni berdim. Chunki skill bu silarga eng kerakli boʻladigan narsa, sababi u oʻzi sizga prompt yozib beradi. U prompt sizni toʻliq, oxirigacha oʻzi siz xohlagan video chiqarishga yordam beradigan yagona narsa. Agar sizga video yoqqan boʻlsa, videoga like va menga obuna boʻlib qoʻying. Keyingi videolarda koʻrishguncha, xayr, salomat boʻling.

## Timeline

| Time | Word | What happens |
|---|---|---|
| 0–2.47 | | Clean |
| 2.47 | koʻpchilik | The three real shorts rise on the right, playing, counters roll |
| 3.41 | trendda | Counters land, a green trend line draws on upward |
| 5.47–5.50 | skillni | The cards are thrown off to the right, SKILL.md twist-pops in |
| 7.27 | skill | The file pulses |
| 8.56 | kerakli | Orange "ENG KERAKLI" stamp slams on, the file dips |
| 10.58 | u | The file moves up, a Claude composer rises under it |
| 10.87–12.30 | oʻzi … beradi | The prompt types itself with no cursor; the logo on the file turns while it writes |
| 11.36 | prompt | Orange "prompt" tag pops on the composer |
| 12.42–12.86 | | The dark stage comes up from below |
| 12.62–13.02 | | The file and composer glide to their stage places, only once the stage has covered his head |
| 12.96 | sizni | Arrow file → prompt |
| 13.36–13.84 | toʻliq | Four rule rows land with ✓, the card grows |
| 13.83–14.37 | oxirigacha | A segmented bar fills |
| 14.60 | oʻzi | Arrow prompt → video |
| 15.18 | xohlagan | `mid.mp4` rises and starts at 15.52, so its wide shot (3.14 s) lasts until the cut |
| 15.88 | chiqarishga | ✓ on the video |
| 17.88 | yagona | File, arrows and video dim, the prompt scales up with a ring, slow push |
| 18.65 (frame 559) | | Hard cut back to him, on his own jump cut |
| 18.86–21.98 | like 20.34, obuna 21.02 | Channel card + cursor: Like fills, Subscribe → Subscribed, the bell rings, the card drops off before "Keyingi" |
| 22–23.23 | | Clean |
| 23.23 | xayr | 👋 pops on the right and waves to the end |

## Layout (px)

- Head: x 1450–2350, y 0–1060. Off-limits outside the takeover.
- Right zone: x 2450–3750, y 150–1000, clear of his hands the whole clip; his arm comes in below y 1040 around 15.6 s.
- Cards: x 2640 / 3100 / 3560, 450×800 (sides ×0.87), bottoms at y 985.
- File: 720×900 at (3090, 585); ×0.60 at (3100, 400) above the composer; ×0.86 at (660, 1080) on the stage.
- Composer: (2500, 780, 1240×470); on the stage it becomes the card at x 1290, 1320 wide, centred.
- Video on the stage: 697×1240 centred at (3200, 1080). The whole stage sits at ×1.06.
- Channel card: rea5's, at F = 2.30 px per u, ~2980 px wide, bottom 92 px from the frame edge. It sits low, under his hands.

## Assets

- **Reused:** rea5's card, avatar and icons; 1clvid's `bg_dark.png` and shorts; Inter and Source Serif 4 from reel3; 2clvid's helpers.
- **New:** `wave.png`, Fluent 3D 👋 (MIT), 224 px. Shown at 600 px, so it's slightly soft.

## Stand-ins to replace

- **File name:** "SKILL.md" (`draw_file_page`, composer chip), until the skill has a real name.
- **Prompt:** `PROMPT_TXT` and `ROWS` are written by me to describe `mid.mp4` (47 s, low-poly 3D, rainy night, Claude and Codex). It isn't the real prompt or the skill's real output.
- **View counts:** `VIEWS` are 1clvid's invented 1.0M.
- **Channel card:** `SUBS` is "4.83K subscribers" and `LIKES` "12K" (`ytcard.py`), both from rea5 in October.

## Sound

14 sounds, peak −23.7 dB where two overlap, voice untouched at −1.4 dB: swish (cards, knock, stage), tick (counters, rows, "yagona"), pop (file, tag, 👋), thump (stamp), ding (✓ on the video), click (Like, Subscribe). Panned to their side.

## Checks

- 727 frames at 3840×2160, same length as the source.
- Frames with no overlay line up with the source frame for frame (absolute luma difference ~0.9 of 255 from re-encoding), with a constant −0.32 luma offset. Not visible.
- I looked at stills and contact sheets. I haven't watched it in real time or listened to the mix.

## User feedback

- "use official reelses from 1clvid": the drawn hills were replaced with the three real shorts. The example prompt about mountains no longer matched the video, so it was rewritten to describe `mid.mp4` (my call).
