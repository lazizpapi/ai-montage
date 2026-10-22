# Motion scenario: 1.4 (`1.4.mp4`, 0:00–0:04.2)

**Footage:** 1920×1080, 23.976 fps (24000/1001), 4.21 s (101 frames), AAC 48 kHz stereo. Same set and format as 1.1b–1.3. Outputs: `output/1.4_montage.mp4` and `output/1.4_montage_no-sfx.mp4`.

**Mode:** style transfer (own script, `STYLE_PLAYBOOK.md` + `MOTION_SCENES.md`).

**Theme:** the Claude series theme (1.1b–1.3). The only graphic is YouTube's own UI, rebuilt as vectors in Roboto, as in 4.1 and 1.1b B04.

**Style summary:**
- This clip closes the intro: "get comfortable; if the video is useful, hit like and subscribe."
- "Qulayroq oʻrnashib oling" and "video foydali boʻlsa" are motivation, so they stay **plain**, with one ×1.25 punch-in cut standing in for a camera change (STYLE_PLAYBOOK §1.1 row 8).
- "layk va podpiskani bosib qoʻying" is an on-screen action, so the YouTube channel bar rises in and a cursor does both clicks on the words (the 4.1 pattern, which the user approved).

## Anchor words (MMS_FA forced alignment of Gemini's text)

| Word | Start–end (s) | | Word | Start–end (s) |
|---|---|---|---|---|
| Qulayroq | 0.04–0.40 | | **layk** | 2.51–2.69 |
| oʻrnashib | 0.42–0.74 | | va | 2.74–2.80 |
| oling | 0.76–0.99 | | **podpiskani** | 2.84–3.34 |
| **Video** | 1.09–1.33 | | ham | 3.38–3.52 |
| foydali | 1.41–1.75 | | **bosib** | 3.56–3.80 |
| boʻladigan | 1.77–2.17 | | qoʻying | 3.82–4.10 |
| boʻlsa | 2.21–2.41 | | | |

Full text: "Qulayroq oʻrnashib oling. Video foydali boʻladigan boʻlsa, layk va podpiskani ham bosib qoʻying." (Get comfortable. If the video is useful, hit like and subscribe.)

## Safe zones

The same as 1.3 (stills at 0.0–3.5 s): head x 700–1150, y 80–600, no hand gestures in this clip. After the ×1.25 punch-in about (960, 280), the head is at y 30–680 and the chest from y 700 down is free.

---

### B01 · 0:00.0–0:02.1 · "Qulayroq oʻrnashib oling. Video foydali boʻlsa": plain + punch-in
**Said:** "Qulayroq oʻrnashib oling. **Video** foydali boʻladigan boʻlsa," (Get comfortable. If the video is useful,)
**Visual idea:** a breath after the dense intro; only the camera moves.
**Design:** the untouched footage, then the same footage at ×1.25 about (960, 280).
**Motion:** 1.09 hard punch-in cut, on "Video".
**Exit:** continues into B02 (the punch-in stays).

---

### B02 · 0:02.1–0:04.21 · "layk va podpiskani bosib qoʻying": channel bar + cursor   (T13 UI action, the 4.1 pattern)
**Said:** "**layk** va **podpiskani** ham **bosib** qoʻying." (hit like and subscribe.)
**Visual idea:** don't just say "subscribe"; do it on screen, on his words.
**Design:**
- A floating white YouTube channel card at the bottom centre, ~1150×120 px (60 % of the width), radius 36 px, soft shadow, at y ≈ 900–1020 over the chest.
- Rebuilt like 4.1 and 1.1b B04: avatar circle, channel name, subscriber line, a black **Subscribe** pill, and at the right the grey like/dislike pill ("12K", the same count as 1.1b's page).
- The classic arrow cursor (white outline, black fill, soft shadow) from 4.1.
- Labels and channel details depend on question 2 (default: English labels and grey skeleton bars, matching 1.1b's page).

**Motion:**
1. **2.10** The card slides straight up from below the frame (0.42 s, ease-out-quart), settled by 2.52.
2. **1.95–2.45** The cursor glides in from the bottom-right onto the like button (ease-out).
3. **2.51** **Click on "layk"**: a press dip and a grey ripple; the thumb fills and pops (scale 1→1.28→0.93→1, −16° wobble) with a small burst of lines.
4. **2.72–3.40** The cursor glides left to Subscribe (0.68 s, ease-in-out). *On "va podpiskani".*
5. **3.56** **Click on "bosib"**: the black Subscribe pill morphs into grey **Subscribed** (0.34 s) and the bell rings.
6. **3.80–4.00** Hold; the cursor slides off to the lower right.
7. **3.98–4.21** The card drops off the bottom (0.23 s, ease-in), so the main part of the video starts clean.

**Exit:** the card is gone at the clip's last frame.
**SFX:**

| Time | Sound | Level | Pan |
|---|---|---|---|
| 2.51 | tiny click (like) | −28 dB | slightly right |
| 3.56 | tiny click (subscribe) | −28 dB | centre |

---

## Rhythm check

| | Seconds | Share |
|---|---|---|
| Plain (incl. punch-in) | 2.10 | 50 % |
| Overlay (channel card) | 2.11 | 50 % |

- This is the first plain stretch of the series, after 1.1b–1.3 ran at 0–14 % plain. That's the reference's rhythm: the motivation lines are the speaker alone.
- **Plain on purpose:** "Qulayroq oʻrnashib oling. Video foydali boʻladigan boʻlsa" (0.0–2.1).

## Assets

| # | Asset | Used in | Status |
|---|---|---|---|
| 1 | YouTube icons (like, dislike, bell, chevron) | B02 | FOUND: `_work/4.1/assets/` (extracted earlier) |
| 2 | Roboto | B02 | FOUND: `_work/4.1/fonts/` |
| 3 | Channel avatar and name | B02 | question 2: skeleton bars by default, or the 4.1 channel (`yt-subs-section.png`) |
