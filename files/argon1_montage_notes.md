# Video argon/1 (`sources/argon/1argon.mp4`): montage notes

The intro of the argon series: "Gemini 4 Argon is out; people are building a Harry Potter chess game, arcade games and 3D objects with it; today we compare its price and speed with Opus 5.5 and GPT‑6 Astra; why Opus and not Fable; grab a drink and a snack, we've started." 2argon continues it.

## Output

| File | Contents |
|---|---|
| `output/argon/argon1_montage.mp4` | voice + 13 tiny sounds |
| `output/argon/argon1_montage_no-sfx.mp4` | voice only |

- Specs: 1920×1080, 29.97 fps (30000/1001), 41.21 s (1235 frames), H.264 CRF 15 bt709, AAC 256k. The same room as REA. The first and last frames are clean, and the clip has no internal cut.
- Frames that pass through untouched: 14.04–14.98, 36.42–37.57.

## The argon series look (new)

The user asked for white and blue "like Argon / Google colours" and a font that "isn't AI slop". So the series borrows Google's own design language:

| | Choice |
|---|---|
| Type | **Google Sans Flex** (Google's typeface, open source since Nov 2025, OFL; fontsource static 400/500/700 in `_work/argon1/fonts/`; covers Uzbek ʻ). 500 for names, 700 for big words |
| Colours | white text with the house shadow on the footage · Google blue `#0b57d0` (pills, ✓, active dot, "?") · tonal `#d3e3fd` (selected rows) · surface `#f0f4f9` (chips) · ink `#1f1f1f` · dots `#c4c7c5` · skeleton `#e2e7ee` |
| B-roll surface | flat off-white page `#f8fafd` (the Gemini app background) with the Gemini app top bar "✦ Gemini [4 Argon ▾]". No paper |
| Shapes | Material 3: full pills, 28–36 px card radius, soft shadow, no outlines; Material ripple on the click |
| Gemini sparkle | **vector** (4 cubic edges, controls at 0.68 R along each tip axis, plus a 12 px round stroke for the soft tips), filled with `logos/gemini.png`'s own colours used as a shader. The PNG is 554 px on white, so the colours are pushed outward past its fringe (`_sparkle_tex`) |

## Timeline

| Time | Word | Beat |
|---|---|---|
| 0.00–4.90 | | slow push-in on his face, 1.000 → 1.045 about (960, 430); hidden by the page as it finishes |
| 1.10 | Gemini | sparkle spins in (90° → 0, 0.3 → 1, overshoot), 118 px at (151, 191) |
| 1.16 / 1.58 | Gemini / toʻrt | "Gemini" / "4" blur in (white 100 px, x 232, base 236) |
| 2.00 | Argon | "Argon" pops (184 px Bold, x 84, base 410) |
| 3.46 | taqdim qilindi | blue pill "● Yangi model" wipes out under it (y 472); out at 4.24 |
| 4.44–4.90 | U bilan | **the white page comes up** (shadowed top edge). The lockup glides and shrinks into the header (sparkle 54, "Gemini" 44, "4 Argon" chip), and each word turns from white to ink as the page edge passes under it |
| 5.46 | Garri | carousel lands (cards rise 70 px, `ease_out_back`): card 1 **Wizard Chess 3D** centred 1280×720 r 36, neighbours at ±1340 px, scale 0.88 |
| 8.38–8.80 | mana | slide → card 2 **Comet Pop** (arcade). Inside the card it pushes 1.0 → 1.4 about (0.505, 0.95) from 9.10 to 11.22, so the cabinet's small game screen gets big with the ship in frame |
| 11.42–11.84 | mana | slide → card 3 **3D GPU fur** creature (starts at 11.22: pink → blue → mint as it arrives) |
| | | Material page indicator below the cards: the active slot stretches into a blue pill |
| 13.64–14.04 | | the page goes down; footage before "Bugungi" |
| 14.98–15.80 | Gemini 4 Argon | the hook lockup again at 0.6 scale about (84, 130), same entrances |
| 17.11 / 18.17 | narxi / tezligini | white chips "$ Narx", "⚡ Tezlik" (y 360) |
| 20.73 / 21.75 | Opus 5.5 / GPT 6 Astra | Claude tile (1440, 250) and the ChatGPT tile (black knot on a white rounded square, 1712, 250), 170 px, with white name pills under them, bobbing |
| 23.28 | taqqoslashtirib | comparison card rises low centre (x 400–1520, y 726–1026). Everything flies into it: sparkle / Claude / ChatGPT → header logos (64 px), chips → row labels, names fade in. Cells are pulsing skeleton bars (no numbers yet) |
| 24.56 | | card drops out |
| 24.60 | Nimaga | Claude picker card on the left wall (84, 146, 540×318): "Claude" header, rows "Opus 5.5" / "Fable 5.1" |
| 24.95 / 25.31 | Opus / Fable | that row flashes tonal blue |
| 26.25 | savol | blue "?" badge pops on the card's top-right corner |
| 27.50 | Opus 5.5 | "?" spins out; the Opus row is selected (tonal fill, lifted 3.5 %) and gets a blue "Yangi" pill |
| 29.33 | Fable 5.1 | the Fable row dims to 35 % |
| 30.83 | yaxshiroq | blue ✓ draws on in the Opus row |
| 31.66 | yangiroq | the "Yangi" pill pulses |
| 34.55–35.30 / 35.40 | Opus 5.5ni … tanlaganman | the cursor (1.4's arrow) glides up to the Opus row and clicks: Material ripple, ✓ pulse |
| 36.10 | | the picker pops out |
| 37.57 / 38.20 | ichadigan / yeydigan | 🥤 (330, 300, 250 px) and 🍿 (1610, 300, 240 px) twist-pop, bob |
| 40.48–40.90 | boshladik | the white page covers the frame; the sparkle spins in at the centre (300 px). **2argon should open by pulling this page down** |

## Assets (`prep.py` → `_work/argon1/assets/`)

- Game recordings: `sources/argon/Screen Recording 2026-10-21 at 16.43.18 / 16.44.41 / 16.45.16 (online-video-cutter.com).mp4`. They are 2940×1912 Mac captures at 57–58 fps, tagged bt709 TV range. Crop y 170–1824 (below the window title bar, exactly 16:9, which also drops the "Controls" hint line), then scale with `in_color_matrix=bt709:in_range=tv` to `game1/3.npy` 1280×720 and `game2.npy` 1792×1008 (stored at 1.4× for the in-card zoom), at 29.97 fps, 8 s max. The .npy files total about 1.6 GB.
- `claude.png` from `_work/1.2/assets`; `chatgpt.png` = the knot cropped to alpha.
- Emoji: Fluent 3D (MIT). v1 used ☕ `hot_beverage`, which is a lavender cup seen from above: it read as neither coffee nor the white/blue look. It was replaced with 🥤 `cup_with_straw` (`drink.png`), which pairs with 🍿 as a cinema snack.

## Layout

- Head x ≈ 690–1200 with sway. Overlays go on the left blue wall (x 84–650, y 130–540, above the orange monitor at y ≥ 490) and on the right over the poster and lamp (solid tiles and pills only, since white text dies on the lamp).
- The comparison card goes over his chest, low centre.

## Sounds (`sfx.py`: rea6's synths + rea5's click)

There are 13 sounds at −26 to −32 dB:
- pop (sparkle 1.12)
- swish (page up 4.46)
- ticks on the 3 card arrivals
- swish (page down)
- pops (Claude and ChatGPT)
- clunk (the table lands 23.74)
- click (the pick 35.40)
- pops (🥤 🍿)
- swish (end page 40.50)

## Easy to change (constants at the top of `_work/argon1/render.py`)

- Every beat time.
- `HOOK_ZOOM`.
- `GAME_T0`: where each recording starts.
- `card_zoom()`: the Comet Pop push.
- Wording: `GAMES`, the "Yangi model", "Narx", "Tezlik" and "Yangi" strings, and `NAMES`.

## Reusing the kit (next argon clips: copy from `_work/argon1/render.py`)

| Piece | Function / constant | Notes |
|---|---|---|
| Google Sans text | `font(size, w)`, `tw()`, `text(…, sh=0.32)` | `sh` adds the house shadow; leave it at 0 on the white page |
| Gemini sparkle | `sparkle(c, cx, cy, size, rot, alpha)`, `sparkle_in(t, t0)` | vector edge + the logo's own colours; spins in 90° → 0 |
| Word entrances | `blur_in()` (seq01's blur-in), `popped()` (REA pop with `out=`) | |
| Name lockup | `draw_lockup_hook()`; `SMALL` re-uses it at 0.6 scale | "✦ Gemini 4" / big "Argon" |
| Lockup → page header | `draw_lockup_fly()` + `page_offset()` | each word turns white → ink as the page edge passes it |
| Gemini page | `draw_page()`, `draw_header()`, `page_edge()` (90 px shadow on the leading edge) | slides up 0.46 s `ease_in_out_cubic`; 20 blur samples |
| Carousel of recordings | `draw_carousel()`, `car_pos()`, `game_image()`, `GAME_T0`, `card_zoom()` | 1280×720 r 36 cards, ±1340 px, neighbours 0.88; Material page indicator |
| Chips | `chip(c, cx, cy, "narx"/"tezlik")` | white pill + blue icon disc; the ⚡ is a 6-point path |
| Logo tiles | `logo_tile("claude"/"chatgpt")`, `name_pill()` | ChatGPT = black knot on a white rounded square (its app icon) |
| Fly-into-a-card | `draw_b03()` + `fly_k(t, i)` | each member interpolates position and size into its cell, staggered 0.05 s |
| Material menu / picker | `draw_picker()`, `flash()` | tonal row fill, "?" badge, pill, ✓ draw-on via `PathMeasure.getSegment`, ripple clipped to the row |
| Cursor | `draw_cursor()` (1.4's arrow path, `CUR_SCALE` 3.2) | quadratic glide, click dip |
| Closing page | `draw_end_page()` | `argon2` B00 starts from it |

argon2 (another session) already imports this look.

## What this clip taught (lessons)

- **"Not AI-slop font" = the subject's real typeface.** For a Google product that's Google Sans Flex, which is free on fontsource. Look for the product's own open font before reaching for Urbanist or any display face.
- **A colour request ("white and blue like Google") → the product's own UI tokens** (Material 3 blue, tonal and surface values), not a generic palette.
- **A logo on white with a soft edge → redraw it as a vector and use the bitmap only as a colour shader.** The edge stays sharp at any size and while spinning, and the colours stay exact. Push the colours outward first (normalised blur), or the white fringe shows.
- **Mac screen recordings:**
  - 2940×1912 at 58–60 fps, tagged bt709 TV range. Pass `in_color_matrix=bt709:in_range=tv` or the colours shift.
  - Rows 0–70 are black and 70–170 are the app's title bar. Crop y 170–1824 to get exact 16:9 with the bottom hint line gone.
  - Resample to 29.97 when converting.
- **When the subject is small inside a recording** (the arcade cabinet's screen), push in *inside the card* while it's centred. Store that clip at the zoom factor so it stays sharp.
- **Time each recording's start so its best moment plays while centred** (`GAME_T0`). The fur creature's colour change is in its first 2 s, so it starts 0.2 s before its slide.
- **Text that crosses from footage onto a white page should switch colour where the page edge passes it**, not on a timer, or it goes dark over the footage mid-flight.
- **Check each Fluent emoji's real look before using it.** "Hot beverage" 3D is a lavender cup seen from above. It isn't readable as a drink, and it's off-palette.
- **Full-page slides at 1080p** need 20 motion-blur samples. At 14, the text on the page streaks into a barcode.
- **Badges must not cover labels:** the "?" on the picker's corner hid "Model", and the label went.

## Feedback

- v1 (placeholders) → the user sent the 3 recordings and pointed at the emoji, and asked to make anything better. v2 made these changes:
  - real recordings, cropped and colour-correct
  - the arcade in-card push
  - 🥤 instead of ☕
  - the hook push-in
  - the fur clip retimed so its colour change shows on arrival
  - the "Yangi" pulse on "yangiroq"
  - dropped the "Model" label that the "?" badge covered
