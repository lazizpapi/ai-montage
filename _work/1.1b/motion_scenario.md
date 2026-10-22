# Motion scenario: 1.1b, v2b (current)

**User's 2nd brief (2026-10-09):** the business owner and freelancer art arrived. "No white shape around the emojis, no text for them; list them left to right in one line, not going down; the money is at the bottom: it doesn't fly in, you draw lines from the emojis down to the money."

### V1 · 0:00.0–0:06.7 · five roles in a row → lines down to the money
**Design:**
- The user's blue paper. 5 user-art characters, each fitting a 325×315 box, plain cut-outs with only a soft drop shadow (no outline, no labels).
- They sit in **one row** at y 360: x 250 · 605 · 960 · 1315 · 1670 (Dasturchi, SMM-chi, Telegram menejer, Biznes egasi, Frilans).
- Money (220 px) sits at the **bottom centre** (960, 860).
**Motion:**
1. Pops are as in v2 (0.32 · 1.06 · 1.88 · 2.84 · 3.96). The camera is zoomed ×1.38 and glides **sideways** to each new character.
2. 4.40–4.72 Pull back to ×1.0.
3. 4.64 The money pops in place (no fly-in).
4. 4.86: a white line drops straight down from under each person and curves into the money, with an arrowhead on arrival. The order is centre first, then outward, 0.07 s apart, 0.34 s each. The money thumps when the last line lands.
5. Hold with a 2.5 %/s push.
6. 6.50–6.88 **Push out**: the whole B-roll slides off to the left while his footage slides in from the right (ease-in-out, motion blur), on "mana". From 6.88 the footage is plain and untouched to the end (no YouTube page, per the user).

---

# Motion scenario: 1.1b, v2 (current)

**User's brief (2026-10-09):** "use this as bg and start this video with B-roll; first the emojis of the people I'm counting come in, each one zooming and popping out, 5 of them listed in the middle on a diagonal from left to right; then, when I talk about money, a line comes from each of them to the money."

### V1 · 0:00.0–0:06.7 · "Agar siz dasturchi … pul topish …": five roles → money   (T22a on a diagonal + T20 arrows)
**Design:**
- The user's blue crumpled-paper photo, full screen. It's rotated to landscape and scaled to a 2400×1350 canvas, with grain added.
- 5 emoji-style role stickers, 250 px tall, each with a white die-cut edge and a soft blue-black drop shadow.
  - They sit on a top-left → bottom-right diagonal: (330, 250) → (1590, 830), stepping 315 px across and 145 px down.
  - A yellow label `#ffc72c` with a white edge sits under each (Urbanist ExtraBold 36): Dasturchi · SMM-chi · Telegram menejer · Biznes egasi · Frilans.
- Money (a glossy banknote stack, 230 px) sits at the top right (1575, 255).
**Motion:**
1. 0.00–0.32 Empty paper. The camera is at ×1.38 on role 1.
2. Each role **twist-pops** (scale 0.2→1, ±18°→0°, 0.26 s), 2 frames before its word: dasturchi 0.32 · SMM-chi 1.06 · Telegram 1.88 · biznes 2.84 · frilans 3.96. Its label pops 0.10 s later.
3. Before each pop, the zoomed-in camera **glides along the diagonal** to the new role (0.24 s ease-in-out, motion blur), so every role arrives in close-up.
4. 4.40–4.72 The camera **pulls back** to ×1.0, showing the whole diagonal, and lands on "pul".
5. 4.64 Money twist-pops (−20°→0°).
6. 4.86 + 0.07 s × i: a curved white **arrow draws** from each role to the money (0.30 s each, arrowhead on arrival), on "topish". The money thumps (×1.06) as the last arrow lands.
7. 5.5–6.67 Hold with a 2.5 %/s push. The stickers breathe ±2 %.
**Exit:** hard cut to the YouTube page (B04 below, unchanged) on "mana".
**SFX:** 5 tiny pops (−31 dB, panned along the diagonal) and a coin tick on the money (−28 dB).

**Stand-ins:** "Biznes egasi" (briefcase tile) and "Frilans" (laptop tile) wait for emoji art from the user. The money is drawn in code.

---

# v1 (superseded: tiles over the footage, paper glyphs, coins; code in `render_v1.py`)

# Motion scenario: 1.1b (`1.1 (1).mp4`, 0:00–0:08.2)

**Job name:** `1.1b`, because `1.1` is already taken by the older clip (`1.1.mp4`, `1.1_montage_notes.md`). Outputs will be `output/1.1b_montage.mp4` and `output/1.1b_montage_no-sfx.mp4`.

**Footage:** 1920×1080, 23.976 fps (24000/1001), 8.22 s (197 frames), AAC 48 kHz stereo. It's a new format: the earlier clips were 2940×1912 at 29.97. The output keeps this one's format.

**Mode:** style transfer (own script, `STYLE_PLAYBOOK.md` + `MOTION_SCENES.md`).

**Theme:** **Claude** (blue crumpled paper `#67a4d8`, folds `#4388c7`→`#7ab2e2`; white grid paper; white type and glyphs on paper; pill blue `#1b90ce`; **Urbanist** Black + SemiBold + Bold Italic). Accent: Telegram blue `#2AABEE`. Why: the series (1.1 → 1.4) is "build a Telegram bot with **Claude**, put it on a server, connect it to your Telegram profile" (from 1.2), and Telegram's blue sits naturally inside the Claude blues.

**Style summary:**
- This clip is the **hook**: one sentence calling out the audience. The reference hooks are fully designed for their first 8 s, with a new scene every ~2 s inside a single sentence (claude28 S01–S04), and this one does the same.
- Every role gets the **same blue pill label**, so the five roles read as one list even though the medium changes (tiles on the footage → glyphs on paper → tile on the footage).
- Alternation: overlay → dark takeover → overlay (punched in) → YouTube page. The face is visible about 75 % of the time.

## Anchor words

Gemini and whisper disagreed by up to 0.25 s, so these anchor times are cross-checked against the silences in the audio. Phase 5 re-checks them frame by frame.

| Word | Start (s) | | Word | Start (s) |
|---|---|---|---|---|
| Agar | 0.00 | | frilans | 4.04 |
| siz | 0.28 | | pul | 4.72 |
| dasturchi | 0.40 | | topish | 4.90 |
| SMM-chi | 1.14 | | istagida | 5.36 |
| Telegram | 1.96 | | boʻlsangiz (end) | 6.62 |
| menejer | 2.45 | | mana | 6.70 |
| biznes | 2.92 | | video | 7.08 |
| egasi | 3.36 | | aynan | 7.40 |
| | | | siz uchun | 7.72–8.23 |

Full text: "Agar siz dasturchi, SMM-chi, Telegram menejer, biznes egasi yoki frilans boʻlib pul topish istagida boʻlgan boʻlsangiz, mana bu video aynan siz uchun." (If you're a programmer, an SMM specialist, a Telegram manager, a business owner, or you want to earn money freelancing, this video is exactly for you.)

## Safe zones (frame pixels, 1920×1080)

- **Head including sway:** x 700–1180, y 60–600. **Body:** x 340–1490 from y 560 down.
- **Left zone:** x 60–660, y 60–620, over the palm tree, which is busy. White text there needs a soft shadow plus a light edge vignette.
- **Right zone:** x 1220–1860, y 60–640, over light blinds and a lamp. Use tiles and pills there, never bare white text.
- **Hand:** a pointing gesture at 6.5–6.8 s, lower left (x 400–560, y 750–920).
- **After the ×1.25 punch-in** about (960, 280): head x 635–1235, y 5–680. Left zone x 60–590, right zone x 1290–1860.

---

### B01 · 0:00.0–0:01.9 · "Agar siz…": the roles start around the head   (T01 + T04 + T06 pill)
**Said:** "**Agar siz** **dasturchi**, **SMM-chi**," (If you are a programmer, an SMM specialist,)
**Visual idea:** the video opens by naming *you*; each role you might be gets its own badge beside the head.
**Design:**
- On the footage, with the frame edges darkened ~15 % so the white reads.
- "Agar siz" in white Urbanist Black at 10 % of frame height (108 px), top-left, left edge x 90, baseline y 190, with a soft shadow.
- **Tile 1** (left, under the text): a white keycap tile at 14 % (150 px), radius 22 %, with a soft large shadow, at x 110–260, y 260–410. It holds a dark `</>` code glyph (`#2b2f36`).
  - Its pill: "Dasturchi", pill blue `#1b90ce`, white Urbanist SemiBold 3.2 % (35 px), growing rightward out of the tile's right edge (ends before x 650).
- **Tile 2** (right zone, eye level): the same tile at x 1520–1670, y 230–380, holding an SMM glyph: a chat bubble with a red heart (`#e5484d`) and three small bars.
  - Its pill: "SMM-chi", growing leftward out of the tile.

**Motion:**
1. 0.00 "Agar" wipes in left→right behind a soft blurred edge (0.25 s).
2. 0.28 "siz" blurs in on its word (0.12 s). The text block drifts right 2 %/s and grows 3 % for the whole scene.
3. 0.32 Tile 1 **twist-pops** (scale 0.5→1.08→1, 25°→0°, 0.22 s), 2 frames before "dasturchi".
4. 0.48 The "Dasturchi" pill grows out of the tile (0.12 s, slight overshoot). The text is in by 0.60.
5. 1.06 Tile 2 twist-pops on the right (−25°→0°), 2 frames before "SMM-chi".
6. 1.20 The "SMM-chi" pill grows out leftward.
7. 1.30–1.94 Hold. The tiles bob gently (±4 px) and the drift continues.

**Exit:** hard cut to the paper at 1.94, on "Telegram".
**SFX:** one soft pop on tile 1 (−28 dB, panned left).

---

### B02 · 0:01.9–0:04.0 · "Telegram menejer, biznes egasi": people with labels on paper   (T06 + pan between ideas)
**Said:** "**Telegram** **menejer**, **biznes** **egasi**" (a Telegram manager, a business owner)
**Visual idea:** the list goes on as people: the same person glyph, a different badge, a different label.
**Design:**
- Full **blue crumpled paper**, soft light top-left. One wide canvas, two screens across.
- **Idea 1** (screen 1): a white person glyph (head circle + shoulders), 26 % tall (280 px), right of centre (x ≈ 1150).
  - A **Telegram badge** on its lower-right shoulder: a `#2AABEE` circle with a white paper plane, 9 % (97 px), with a 6 px white ring.
  - The pill "Telegram menejer" (`#1b90ce`, white SemiBold 3.5 %) sits to its left at head height.
- **Idea 2** (screen 2): the same glyph, with a white **briefcase** glyph (12 %) at its right side. The pill "Biznes egasi" sits to its left.

**Motion:**
1. 1.94 Hard cut to the paper. Glyph 1 pops at once (0.16 s). A slow drift left (3 % of width per second) starts.
2. 2.02 The Telegram badge twist-pops onto the shoulder (0.18 s), on "Telegram".
3. 2.42 The pill grows out leftward from the glyph (0.1 s), on "menejer". The text is in by 2.55.
4. 2.66 **Fast pan right**, 0.24 s ease-in-out, with horizontal motion blur. Idea 1 slides out left. Glyph 2 is already on the canvas, so the pan *is* its reveal; it lands at 2.90, just before "biznes".
5. 2.96 The briefcase twist-pops beside glyph 2 (0.18 s).
6. 3.32 The "Biznes egasi" pill grows out leftward, on "egasi".
7. 3.48 **Snap zoom** ×1.4 in 2 frames onto the glyph and the pill, then a slow drift until 4.00.

**Exit:** hard cut at 4.00 to the speaker, punched in, on "frilans".
**SFX:** one soft pop on the Telegram badge (−28 dB, panned slightly right).

---

### B03 · 0:04.0–0:06.7 · "frilans boʻlib pul topish": laptop + coins piling up   (T04 + T21)
**Said:** "yoki **frilans** boʻlib **pul topish** istagida boʻlgan boʻlsangiz," (or you want to earn money freelancing,)
**Visual idea:** freelancing → the money adds up, coin by coin.
**Design:**
- The footage at a **×1.25 punch-in** about (960, 280). This stands in for the reference's camera-angle cut.
- **Left zone:** a white keycap tile at 15 % (162 px), at x 170–332, y 250–412, with a flat laptop glyph: dark grey body `#2b2f36`, screen `#178fcc`.
  - The pill "Frilans" grows rightward out of it (ends before x 590). It's the same pill as B01, so it reads as the same list.
- **Right zone:** flat gold coins, each 6.5 % (70 px) wide, with a face `#f2c14e`, a rim `#d9a227` and an embossed "$".
  - There are ~11 of them in 3 short stacks, with the base at y ≈ 560 and x 1380–1640. The tallest stack is in the middle.
  - Each coin has a soft contact shadow and no glow.

**Motion:**
1. 4.00 Hard cut to the punched-in speaker. The laptop tile twist-pops with the cut (0.22 s).
2. 4.10 The "Frilans" pill grows out (0.12 s).
3. 4.66 Coin 1 drops in from above into the right zone (0.18 s, one small bounce), 2 frames before "pul".
4. 4.90 On "topish", coins keep landing, **accelerating**: 0.16 → 0.12 → 0.08 → 0.05 s apart, about 11 by 5.60. Each one lands with a 2 px squash.
5. 5.60–6.66 Hold. The stacks sway ±1°, and the tile bobs.

**Exit:** hard cut at 6.66 to the YouTube page, on "mana". Both overlays leave with the cut.
**SFX:** one tiny coin tick on the first coin (−30 dB, panned right). The rest are silent.

---

### B04 · 0:06.7–0:08.2 · "mana bu video aynan siz uchun": this very video   (T30, page version)
**Said:** "**mana bu video** **aynan** siz uchun." (this video is exactly for you.)
**Visual idea:** "this video" = the one you're watching. His footage is now the YouTube player.
**Design:**
- A white YouTube watch page, rebuilt as vectors. Reuse the 4.1 rebuild of `yt-main-section.png` (Roboto, the extracted icons).
- **Player:** the live footage, full frame (no punch-in), 72 % of frame width (1382×778), centred high (y 70–848), radius 24 px.
- **Under the player:** the title, then the channel row (avatar, name, Subscribe) and the like and Share pills at the right.
  - Default: grey skeleton bars for the title and the channel name, as the reference did (claude28 S04). This changes if you send your channel details (question 1).

**Motion:**
1. 6.66 Hard cut in, on "mana". His pointing gesture (6.5–6.8) now points out of the player at the viewer.
2. 6.66–7.36 Slow push-in, 8 % per second, centred on the player.
3. 7.36 **Snap zoom** ×1.2 onto the player in 3 frames, on "aynan".
4. 7.48–8.23 Hold with a slow 3 %/s push to the end of the clip.

**Exit:** the clip ends on the page. If 1.2 is joined after it, 1.2 can open inside the same page ("Sababi, **bu videoda** Claude yordamida…") and push back into full frame (question 2).
**SFX:** none (the cut is enough).

---

## Rhythm check

| | Seconds | Share |
|---|---|---|
| Overlays on the footage (B01, B03) | 4.6 | 56 % |
| Dark takeover (B02) | 2.1 | 25 % |
| YouTube page with live footage (B04) | 1.6 | 19 % |
| Plain speaker | 0 | 0 % |

- 4 scenes in 8.2 s matches the reference hook (claude28: S01–S04 in the first 7.9 s). Later clips should thin out.
- No two neighbouring scenes share a surface. The face is never covered by an overlay.
- **Plain on purpose:** nothing. A hook is the most designed moment of the video. The plain stretches belong in the motivation lines of 1.3–1.4 ("Qulayroq oʻrnashib oling").
- **SFX:** 3 sounds in total (tile pop, Telegram badge pop, coin tick), each under 0.12 s, −28 to −30 dB.

## Assets

| # | Asset | Used in | Status |
|---|---|---|---|
| 1 | Telegram logo | B02 | NEED a transparent PNG ≥ 400 px, or I'll redraw it as a vector (a simple mark, easy to match) |
| 2 | Role glyphs: `</>`, SMM bubble + heart, person, briefcase, laptop | B01–B03 | I'LL MAKE (flat vector, theme colours) |
| 3 | Gold coins | B03 | I'LL MAKE |
| 4 | Blue crumpled paper texture | B02 | I'LL MAKE procedurally; a real blue crumpled-paper photo (≥ 1920 px) would look closer to the reference |
| 5 | Urbanist font | all | I'LL GET it from Google Fonts (free) |
| 6 | YouTube page | B04 | FOUND: the layout from `yt-main-section.png` and the 4.1 rebuild; channel name, avatar and title are to be confirmed |
| 7 | Claude logo | (1.2) | FOUND: `cladue-logo-removebg-preview.png` (needs the starburst hole fix). Not used in 1.1 |
