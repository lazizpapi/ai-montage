# Motion scenario: 1.2 (`1.2.mp4`, 0:00–0:08.1)

**Footage:** 1920×1080, 23.976 fps (24000/1001), 8.09 s (194 frames), AAC 48 kHz stereo. Same set and format as `1.1 (1).mp4` (job `1.1b`). Outputs: `output/1.2_montage.mp4` and `output/1.2_montage_no-sfx.mp4`.

**Mode:** style transfer (own script, `STYLE_PLAYBOOK.md` + `MOTION_SCENES.md`).

**Theme:** **Claude**, the same as 1.1b, so the series reads as one video. Surfaces are white grid paper (`#ffffff` + `#e5e5e5` lines, cell 130 px = 6.75 % of width) and blue paper. Ink blue `#178fcc` on white, Claude orange `#d97757`, Telegram blue `#2AABEE` as the second accent, and **Urbanist** (ExtraBold, Bold, Bold Italic).

**Style summary:**
- This clip is the **outline** (STYLE_PLAYBOOK §1.1 row 4): "in this video: build a Telegram bot with Claude, put it on a server, connect it to your profile."
- The library's trigger is "bu videoda" → T11 agenda. But the three items are one *process*, so it's drawn as a flow diagram (T20 icon row): nouns become tiles, verbs become arrows. The diagram builds word by word, and the camera follows the build across one wide canvas. At the end it pulls back and numbers the arrows 1-2-3, which turns the diagram into the agenda (T11).
- It's one idea, so one takeover with camera moves inside it, and no cuts. It uses white grid paper because 1.1b's takeover was blue paper.
- This is a new pattern, a **process flow** (nouns as tiles, verbs on arrows). If it works, it goes into `MOTION_SCENES.md` as T34 at delivery.

## Anchor words

The text comes from Gemini (via 1.1b's context run). The times come from forced alignment with **torchaudio MMS_FA** (`align_mms.py`). Gemini's own times ran 0.1–0.4 s late, and whisper's ran 0.1–0.3 s early. The aligned times sit on every closure and silence in the spectrogram (`audio_align.png`) to within ±0.03 s.

| Word | Start–end (s) | | Word | Start–end (s) |
|---|---|---|---|---|
| Sababi | 0.12–0.50 | | joylab | 3.86–4.24 |
| bu | 0.60–0.66 | | va | 4.32–4.38 |
| videoda | 0.74–1.10 | | shaxsiy | 4.46–4.82 |
| **Claude** | 1.26–1.54 | | oʻzingizni | 4.92–5.24 |
| yordamida | 1.54–1.96 | | **Telegram** | 5.30–5.64 |
| **Telegram** | 2.04–2.40 | | profilingizga | 5.71–6.22 |
| **bot** | 2.42–2.54 | | *(silence)* | 6.29–6.61 |
| yaratib | 2.60–3.04 | | **ulashni** | 6.62–6.91 |
| uni | 3.20–3.32 | | ham | 6.95–7.09 |
| **serverga** | 3.38–3.82 | | **koʻrsatib** | 7.15–7.57 |
| | | | beraman | 7.59–7.95 |

Full text: "Sababi, bu videoda Claude yordamida Telegram bot yaratib, uni serverga joylab va shaxsiy oʻzingizni Telegram profilingizga ulashni ham koʻrsatib beraman." (Because in this video I'll show you how to build a Telegram bot with Claude, put it on a server, and connect it to your own Telegram profile.)

## Safe zones (frame pixels, 1920×1080)

They come from stills at 0.0, 1.5, 3.0, 4.7, 5.4, 6.4 and 7.6 s (`still_grid.jpg`). B02 is a full takeover, so they only matter for the plain opening and for the overlay alternative (question 1).

- **Head including sway:** x 690–1190, y 50–600. **Body:** x 330–1470 from y 560 down.
- **Hands:** both out at 4.5–4.8 s (x 380–560 and 1250–1480, y 690–1000). A pointing hand at 6.2–6.6 s (x 430–620, y 560–900).
- **Left zone:** x 40–640, y 40–600 (over the palm tree, which is busy).
- **Right zone:** x 1230–1880, y 40–620 (blinds). The lamp at x 1060–1310, y 410–660 sits behind his right shoulder.

---

### B01 · 0:00.0–0:00.56 · "Sababi,": plain speaker
**Said:** "Sababi," (Because,)
**Visual idea:** a breath between the hook (1.1b, which ends on the YouTube page) and the outline.
**Design:** the untouched footage.
**Exit:** hard cut to the grid paper at 0.56, on "bu".

---

### B02 · 0:00.56–0:08.09 · "Claude → bot → server → your Telegram": the build flow   (T20 + T11, new pattern "process flow")
**Said:** "**bu videoda** **Claude** yordamida **Telegram bot** **yaratib**, uni **serverga** **joylab** va **shaxsiy** oʻzingizni **Telegram** **profilingizga** **ulashni** ham **koʻrsatib** beraman."
**Visual idea:** the whole video in one picture. Each thing he names is a tile, each thing he does is an arrow, and the chain grows as he says it. At the end the three arrows get numbers, so the picture becomes the video's agenda.

**Design:**
- Full **white grid paper** with a camera that never stops (drift of 2–3 % of the width per second).
- One canvas, laid out as it looks at the final full view (zoom 1.0):
  - **Header** "Bu videoda:", Urbanist Bold Italic, ink blue `#178fcc`, 6 % (65 px), at the top-left (x 120, baseline y 190).
  - **Four tiles** on one row, centre y 540, x centres 250 · 730 · 1210 · 1690. Each is 200 px (18.5 % of frame height), a white keycap with radius 22 % and a soft large shadow (no glow):
    1. **Claude:** the orange app icon (`cladue-logo…png`, starburst fixed) inset in the keycap.
    2. **Telegram bot:** a Telegram-blue `#2AABEE` rounded square holding a white flat robot head (rounded head, two round eyes, a short antenna), with a small white paper-plane badge at the bottom-right corner.
    3. **Server:** a slate `#2b3440` rounded square holding three flat rack units in lighter slate `#4a5868`. Each unit has an LED dot (grey `#8a96a3` → green `#3ccf6e` when the bot lands) and two vent lines.
    4. **Your profile:** a white keycap holding a Telegram-blue circle avatar with a white person glyph (the same glyph as 1.1b B02). A Telegram badge (white circle with a blue plane, 34 % of the tile) sits at the bottom-right.
  - **Labels** under each tile, Urbanist Bold, ink blue, 4.4 % (48 px), baseline y 700: "Claude" · "Telegram bot" · "Server" · "Profilingiz".
  - **Arrows** between tiles: ink blue, 7 px, round caps, a small solid head, 240 px long (tile edge + 20 px to the next tile edge − 20 px).
  - **Verbs** centred above each arrow, Urbanist Bold Italic, ink blue, 3.6 % (39 px): "yaratish" · "joylash" · "ulash".
  - **Step badges** (appear last): ink-blue filled circles, 52 px, with white ExtraBold "1" "2" "3", left of each verb.
  - **Done badge:** a green `#3ccf6e` circle, 60 px, with a white ✓, at the top-right corner of the profile tile.
- **Camera framing:**
  - **Shot A** (0.56–3.10): zoom 1.6 centred (560, 440), so the header, Claude and the bot slot fill the frame and tiles show at 320 px.
  - **Shot B** (3.40–4.22): zoom 1.6 centred (1040, 450): bot → server.
  - **Shot C** (4.46–6.92): zoom 1.6 centred (1500, 450): server → profile.
  - **Final** (from 7.28): zoom 1.0 centred (960, 540), showing everything.

**Motion:**
1. **0.56** Hard cut to the grid (shot A, empty). The drift right begins (centre x 560 → 620 by 3.10).
2. **0.60** "Bu" types, then **0.74–1.06** "videoda:" types at 0.04 s per character. Each letter fades in, un-blurs and rises 6 px. *On "bu videoda".*
3. **1.18** The Claude tile **twist-pops** (scale 0.5→1.08→1, 25°→0°, 0.22 s), 2 frames before "Claude". **1.26–1.50** "Claude" types under it.
4. **1.60–1.92** Arrow 1 **draws** left→right from the Claude tile toward the empty slot (ease-out). *On "yordamida".*
5. **1.96** The bot tile **twist-pops** (−25°→0°), 2 frames before "Telegram". **2.04–2.52** "Telegram bot" types under it.
6. **2.60–2.92** "yaratish" types above arrow 1. **2.80** The bot **comes alive**: its eyes blink (scale-Y 1→0.1→1, 0.12 s) and the antenna tip turns Claude orange. *On "yaratib".*
7. **3.10–3.40** **Pan right** to shot B (0.3 s ease-in-out, horizontal motion blur from averaged sub-frames).
8. **3.30** The server tile twist-pops as the pan lands, 2 frames before "serverga". **3.38–3.62** "Server" types. **3.40–3.62** Arrow 2 draws, bot → server.
9. **3.86–4.14** **Deploy:** a mini copy of the bot square (40 % size) slides along arrow 2 into the server (ease-in-out) and drops into the top unit. **4.14 / 4.18 / 4.22** The three LEDs turn green, top to bottom. **3.86–4.12** "joylash" types above arrow 2. *On "joylab".*
10. **4.22–4.46** **Pan right** to shot C (0.24 s, motion blur).
11. **4.40** The profile tile (avatar only, no badge) twist-pops, 2 frames before "shaxsiy". *"shaxsiy oʻzingizni"* (your own) = the person.
12. **5.22** The Telegram badge twist-pops onto the avatar's corner (0.18 s), 2 frames before "Telegram". **5.71–6.15** "Profilingiz" types. *On "profilingizga".*
13. **6.22–6.62** Hold through his pause, drift only.
14. **6.62–6.88** Arrow 3 draws, server → profile. **6.62–6.82** "ulash" types above it. **6.88** The green ✓ badge pops onto the profile tile (0.16 s, overshoot). *On "ulashni".*
15. **6.92–7.28** **Pull back** to the final view (zoom 1.6→1.0, 0.36 s ease-in-out, motion blur), revealing the whole chain and the header again. *On "ham koʻrsatib".*
16. **7.24 / 7.34 / 7.44** The step badges **1 · 2 · 3** pop left→right in front of the verbs (0.14 s each, scale 0→1.1→1). *On "koʻrsatib".*
17. **7.44–8.09** Hold with a slow 2 %/s push to the end of the clip.

**Exit:** the clip ends on the full diagram (the idea ends with the sentence). 1.3 opens on the speaker.
**SFX (3):**

| Time | Sound | Level | Pan |
|---|---|---|---|
| 1.18 | soft pop (Claude tile) | −28 dB | left |
| 4.14 | short two-note blip (deploy lands, LEDs on) | −28 dB | slightly right |
| 6.88 | tiny tick (✓ connected) | −28 dB | right |

---

## Rhythm check

| | Seconds | Share |
|---|---|---|
| Plain speaker (B01) | 0.56 | 7 % |
| Light takeover (B02) | 7.53 | 93 % |

- This is one takeover with 6 pops, 3 arrows, 2 pans and a pull-back, so a new movement lands every ~0.5 s and it never sits still.
- It's heavy on takeover for one clip, but it matches the reference outline (chatgpt22 C08–C09: 10 s of graphics in a row). Joined with 1.1b, the first 16.3 s are about 59 % takeover, 28 % overlay and 10 % YouTube page.
- 1.1b ends on T30 (the YouTube page) and this starts with T20/T11 on a different surface, so there's no repeat across the join.
- **Plain on purpose:** "Sababi," (0.0–0.56).
- **Alternative** (question 1): keep Claude and the bot as tiles beside the head over the footage (left zone and right zone, 0.56–3.10), and start the grid only from "serverga". Face time rises to ~45 %, but the chain loses its first link on the final view.

## Assets

| # | Asset | Used in | Status |
|---|---|---|---|
| 1 | Claude logo | B02 tile 1 | FOUND: `cladue-logo-removebg-preview.png`, a 500 px app icon. The starburst is a transparent hole (checked: alpha 0 at the centre). Fix: flood-fill from the border and make unreachable transparent pixels opaque white |
| 2 | Telegram mark (paper plane) | B02 tiles 2 and 4 | NEED a transparent PNG ≥ 400 px, or I'll redraw it as a flat vector (the plane is a simple shape) |
| 3 | Robot head glyph | B02 tile 2 | I'LL MAKE (flat vector) |
| 4 | Server rack glyph | B02 tile 3 | I'LL MAKE (flat vector) |
| 5 | Person avatar glyph | B02 tile 4 | I'LL MAKE (the same glyph as 1.1b B02) |
| 6 | White grid paper | B02 | I'LL MAKE |
| 7 | Urbanist font (Bold, Bold Italic, ExtraBold) | B02 | I'LL GET it from Google Fonts (free) into `_work/1.2/fonts/` |
