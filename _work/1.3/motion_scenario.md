# Motion scenario: 1.3 (`1.3.mp4`, 0:00–0:12.0)

**Footage:** 1920×1080, 23.976 fps (24000/1001), 12.01 s (288 frames), AAC 48 kHz stereo. Same set and format as 1.1b and 1.2. The voice peaks at −1.5 dBFS here, louder than the −7.5 the older notes assume. Outputs: `output/1.3_montage.mp4` and `output/1.3_montage_no-sfx.mp4`.

**Mode:** style transfer (own script, `STYLE_PLAYBOOK.md` + `MOTION_SCENES.md`).

**Theme:** **Claude**, the same as 1.1b and 1.2, so the series reads as one video. Surfaces are blue crumpled paper (`#67a4d8`, folds `#4388c7`→`#7ab2e2`) and white grid paper. Pill blue `#1b90ce`, Claude orange `#d97757`, Telegram blue `#2AABEE`, done green `#3ccf6e`, strike red `#d62f3a`, and **Urbanist** (Black, ExtraBold, SemiBold, Bold Italic).

**Style summary:**
- This clip is the **promise** after the outline: "it'll be simple: no API keys, no paying for them; a Claude or GPT subscription is enough to build everything."
- Three scenes, one per sentence: an overlay word, a dark takeover, then an overlay with logos. 1.2 ends on a light takeover, so this clip opens on the speaker and its takeover uses the blue paper.
- The Uzbek verb comes last ("…boshingizni ogʻritib **oʻtirmayman**", "I **won't** give you a headache with…"). The hassles appear as he names them, and the red strikes wait for the "won't", so the picture says "no" exactly when he does.
- The last scene calls back to 1.2: the three outcome tiles (bot, server, profile) return small and each gets a green ✓. "Everything we'll build" is the outline the viewer just saw.

## Anchor words

The text comes from Gemini (1.1b's context run, which has the proper ʻ spelling and "yaratadigan", matching whisper's "yarat adge"). The times come from forced alignment with **torchaudio MMS_FA** (`align_mms.py`). A fresh Gemini run put the last three words past the end of the clip, and whisper ran 0.2–0.5 s early. The aligned times match every pause in the audio envelope (2.04–2.22, 6.34–6.64, 9.04–9.38) to within ±0.05 s.

| Word | Start–end (s) | | Word | Start–end (s) | | Word | Start–end (s) |
|---|---|---|---|---|---|---|---|
| Eng | 0.10–0.20 | | yana | 3.84–4.02 | | yoki | 7.83–7.99 |
| qizigʻi | 0.22–0.52 | | qanaqadir | 4.08–4.46 | | **GPT** | 8.05–8.29 |
| video | 0.68–0.88 | | **pul** | 4.54–4.68 | | **obunasi** | 8.35–8.69 |
| **juda** | 0.94–1.10 | | toʻla | 4.75–4.99 | | boʻlsa | 8.73–8.97 |
| ham | 1.14–1.30 | | qilib | 5.07–5.26 | | siz | 9.35–9.49 |
| **oddiy** | 1.38–1.60 | | **boshingizni** | 5.29–5.61 | | hozir | 9.53–9.71 |
| boʻladi | 1.64–1.98 | | ogʻritib | 5.63–5.83 | | yaratadigan | 9.73–10.23 |
| **Sizga** | 2.16–2.38 | | **oʻtirmayman** | 5.85–6.33 | | **hamma** | 10.27–10.47 |
| **API** | 2.48–2.66 | | **Prosta** | 6.61–6.91 | | narsamni | 10.51–10.91 |
| kalit | 2.82–3.10 | | sizda | 6.95–7.15 | | **bemalol** | 11.03–11.41 |
| yarat | 3.16–3.46 | | agar | 7.21–7.41 | | qila | 11.45–11.57 |
| unga | 3.62–3.78 | | **Claude** | 7.47–7.83 | | olasiz | 11.59–11.97 |

Full text: "Eng qizigʻi, video juda ham oddiy boʻladi. Sizga API kalit yarat, unga yana qanaqadir pul toʻla qilib boshingizni ogʻritib oʻtirmayman. Prosta sizda agar Claude yoki GPT obunasi boʻlsa, siz hozir yaratadigan hamma narsamni bemalol qila olasiz." (The best part is that the video will be very simple. I won't give you a headache with "create an API key, then pay some money for it". Simply, if you have a Claude or GPT subscription, you can easily do everything I'm about to build.)

## Safe zones (frame pixels, 1920×1080)

They come from stills at 0.4, 2.5, 4.0, 7.0, 9.6 and 11.0 s (`still_zones.jpg`, gridded).

- **Head including sway:** x 700–1150, y 80–600. **Body:** x 330–1500 from y 560 down.
- **Hands:** at the bottom corners only. 4.0 s: x 250–340 and 1575–1635 at the bottom edge. 7.0 s: both up, x 260–500 and 1530–1730, y 880–1080. 11.0 s: x 320–510, y 800–1080.
- **Left zone:** x 60–640, y 60–600, over the palm tree (busy; white text needs a soft shadow and a light edge vignette).
- **Right zone:** x 1230–1860, y 60–620, over the light blinds (tiles and pills only, never bare white text).
- **After the ×1.25 punch-in** about (960, 280): head x 635–1200, y 30–680. Left zone x 60–590, right zone x 1290–1860. The 11.0 s hand moves to x 160–400, y 940–1080.

---

### B01 · 0:00.0–0:02.16 · "juda ham oddiy": the word beside the head + punch-in   (T08 + punch-in)
**Said:** "Eng qizigʻi, video **juda ham oddiy** boʻladi." (The best part: the video will be very simple.)
**Visual idea:** the promise in one word, *simple*, landing with a camera cut like a punchline.
**Design:**
- On the footage, with the left edge darkened ~15 % (soft vignette) so white reads over the palm.
- "Juda ham": white Urbanist Bold Italic, 6 % (65 px), left zone, left edge x 130, baseline y 260, soft shadow.
- "ODDIY": white Urbanist Black, 13 % (145 px), left edge x 112, baseline y 410, 451 px wide. The block drifts only 20 px/s, so it stays clear of the punched-in head at x 635.
- A hand-drawn underline in Claude orange `#d97757`, 10 px, round caps, a slight upward swoosh, under "ODDIY" (x 120–590, y ≈ 440).

**Motion:**
1. 0.00–0.94 Plain speaker ("Eng qizigʻi, video").
2. 0.94 "Juda" blurs in (0.12 s, blur 12→0, scale 1.04→1). 1.14 "ham" blurs in.
3. **1.29** Hard **punch-in ×1.25** about (960, 280), 2 frames before "oddiy". "ODDIY" pops with the cut (scale 0.6→1.06→1, blur 12→0, 0.2 s), settled by 1.50. The text stays in screen space across the cut.
4. 1.64–1.94 The orange underline draws left→right (0.3 s, ease-out). *On "boʻladi".*
5. Throughout: the text block drifts right 20 px/s and grows 3 %.

**Exit:** hard cut to the blue paper at 2.16, on "Sizga". The text leaves with the cut.
**SFX:** none (the cut is enough).

---

### B02 · 0:02.16–0:06.61 · "API key, paying": the hassles, struck out   (T07 myth cloud + strikes)
**Said:** "Sizga **API kalit yarat**, unga yana qanaqadir **pul toʻla** qilib **boshingizni** ogʻritib **oʻtirmayman**." (I won't give you a headache with "create an API key, then pay some money for it".)
**Visual idea:** the usual hassle of building a bot (an API key, paying for it) appears around a key, then gets crossed out on "won't".
**Design:**
- Full **blue crumpled paper**, soft light top-left. One canvas, as it looks at the final view (zoom 1.0):
  - **Centre:** the user's Flaticon key (`key-flaticon.png`), free-standing with no tile, 330 px, soft drop shadow, centre (960, 600). *(Render 2. Render 1 had a drawn gold key with "API" in a white keycap tile.)*
  - **P1, top-left of the tile:** "API kalit yaratish", white Urbanist SemiBold 7.8 % (84 px), soft shadow, right-aligned to x 770, baseline y 400.
  - **P2, right of the key:** the user's Flaticon card icon (two cards), free-standing, 272×262 px at (1275, 668), then "Pul toʻlash" in white SemiBold 84 px from x 1432, baseline y 700.
  - **Strikes:** red `#d62f3a` hand-drawn scribble (across, a loop, back lower, a small loop), 11 px, round caps. Strike 2 covers the card and "Pul toʻlash".
- **Camera framing:**
  - **Shot A** (2.17–4.22): zoom 1.3 centred (600, 520), so P1 and the tile fill the frame; drift right 2.5 %/s.
  - **Shot B** (4.46–5.29): zoom 1.3 centred (1290, 610): tile, card and P2 (the tail of P1 stays at the top-left edge).
  - **Final** (from 5.61): zoom 1.0 centred (955, 545), both phrases around the key, then a push to 1.02.

**Motion:**
1. **2.16** Hard cut to the paper, on "Sizga". The key tile **rises** from below the frame into place (0.32 s, ease-out-back, vertical motion blur while moving), landing at 2.48 on "API".
2. **2.48–3.40** P1 **types** at 0.05 s per character; each letter rises 6 px and un-blurs. *On "API kalit yarat".*
3. 3.46–4.22 Hold with drift ("unga yana qanaqadir").
4. **4.22–4.46** **Pan right** to shot B (0.24 s ease-in-out, horizontal motion blur).
5. **4.46** The card **twist-pops** (−25°→−8°, 0.2 s), 2 frames before "pul". **4.54–5.04** "Pul toʻlash" types.
6. **5.29–5.61** **Pull back** to the final view (0.32 s ease-in-out, motion blur). *On "boshingizni".*
7. **5.85** Strike 1 draws across P1 (0.3 s). **6.00** Strike 2 draws across P2 (0.3 s). *On "oʻtirmayman".*
8. 6.30–6.61 Hold, slow 2 %/s push.

**Exit:** hard cut to the speaker at 6.61, on "Prosta".
**SFX:** 5.85 a short pen-scratch (0.12 s, −28 dB, centre).

---

### B03 · 0:06.61–0:12.01 · "Claude or GPT subscription → everything we'll build"   (T04 + plan pills + 1.2 callback row)
**Said:** "Prosta sizda agar **Claude** yoki **GPT** **obunasi** boʻlsa, siz hozir yaratadigan **hamma narsamni** **bemalol** qila olasiz." (Simply, if you have a Claude or GPT subscription, you can easily do everything I'm about to build.)
**Visual idea:** all you need is one of these two subscriptions. With it, every piece of the build from the outline (1.2) gets a green tick.
**Design:**
- On the footage (no punch-in until "hamma").
- **Claude logo, left zone:** the orange Claude app icon on its own (no tile), 20 % (220 px), soft drop shadow, centre (370, 300). *(Render 2, after feedback. Render 1 used white keycap tiles at 162 px.)*
- **ChatGPT logo, right zone:** the black knot on its own, 220 px, centre (1550, 300). He says "GPT"; the ChatGPT mark is what people know.
- **Plan pills** (the series pill: `#1b90ce`, white Urbanist Bold 4 %, 44 px), centred under each tile, top y 400: "Pro" under Claude, "Plus" under ChatGPT (approved).
- **Callback row:** the three outcome tiles from 1.2 at 12 % (132 px), drawn exactly as in 1.2 (Telegram bot: blue square + robot head; server: slate rack with green LEDs; profile: avatar + Telegram badge). Bottom centre over the chest, x centres 804 · 960 · 1116, centre y 938. Each later gets a green `#3ccf6e` ✓ badge at its top-right corner.

**Motion:**
1. 6.61 Hard cut to the speaker (×1.0), on "Prosta". 6.61–7.39 plain.
2. **7.39** The Claude tile **twist-pops** (scale 0.5→1.08→1, 25°→0°, 0.22 s), 2 frames before "Claude".
3. **7.97** The ChatGPT tile twist-pops (−25°→0°), 2 frames before "GPT".
4. **8.35** "Pro" grows down out of the Claude tile (0.12 s, overshoot). **8.43** "Plus" grows out of the ChatGPT tile. *On "obunasi".*
5. 8.97–10.23 Hold; the tiles bob ±4 px, out of phase.
6. **10.22** Hard **punch-in ×1.25** about (960, 280), 2 frames before "hamma". The brand tiles and pills stay put in screen space.
7. **10.27 / 10.37 / 10.47** The three mini tiles **rise** from below the frame edge into the row (0.25 s ease-out-back each), left→right. *On "hamma narsamni".*
8. **11.03 / 11.13 / 11.23** A green ✓ badge pops onto each mini tile (0.16 s, overshoot). *On "bemalol qila olasiz".*
9. 11.40–12.01 Hold to the end, slow drift.

**Exit:** the clip ends on this frame. 1.4 ("Qulayroq oʻrnashib oling") opens plain.
**SFX:**

| Time | Sound | Level | Pan |
|---|---|---|---|
| 7.39 | soft pop (Claude tile) | −28 dB | left |
| 7.97 | soft pop (ChatGPT tile) | −28 dB | right |
| 11.03 | tiny tick (first ✓) | −28 dB | centre |

---

## Rhythm check

| | Seconds | Share |
|---|---|---|
| Plain speaker ("Eng qizigʻi, video", "Prosta sizda agar") | 1.72 | 14 % |
| Overlays (B01 from 0.94, B03 from 7.39) | 3.84 | 32 % |
| Overlay + punch-in (B01 1.30–2.16, B03 10.23–12.01) | 2.00 | 17 % |
| Dark takeover (B02) | 4.45 | 37 % |

- 3 scenes in 12 s (15 per minute) is slightly above the reference's 10–12, which is right for the intro run (1.1b → 1.4). The plain stretches belong in 1.4.
- Surfaces across the series: 1.1b blue → 1.2 white grid → 1.3 blue (with a speaker overlay in between). No neighbouring scenes share a surface or template.
- The face is never covered; the callback row sits on the chest, away from the hands.
- **Plain on purpose:** "Eng qizigʻi, video" (0.0–0.94) and "Prosta sizda agar" (6.61–7.39).

## Assets

| # | Asset | Used in | Status |
|---|---|---|---|
| 1 | Claude logo | B03 | FOUND: `cladue-logo-removebg-preview.png` (500 px). The starburst is a transparent hole (alpha 0 at the centre). Fix: flood-fill from the border, make unreachable transparent pixels opaque white |
| 2 | ChatGPT logo | B03 | FOUND: `chatgpt-logo-removebg-preview.png` (black knot, 372 px after cropping; enough for a ~126 px inset) |
| 3 | Telegram mark | B03 profile tile | FOUND: `telegram.png` (512 px), via 1.2's prepared copy |
| 4 | Gold key with "API" | B02 | I'LL MAKE (flat vector) |
| 5 | Bank card | B02 | I'LL MAKE (flat vector) |
| 6 | Red strike scribble | B02 | I'LL MAKE |
| 7 | Bot, server, profile tiles | B03 | I'LL MAKE (the same draw functions as 1.2, in a shared module) |
| 8 | Green ✓ badge | B03 | I'LL MAKE (the same as 1.2) |
| 9 | Blue crumpled paper | B02 | `_work/1.1b/assets/paper.png` (procedural, made by the 1.1b session), copied by `prep.py` |
| 10 | Urbanist font | all | FOUND: copied from `_work/1.1b/fonts/` into `_work/1.3/fonts/` |
