# argon1: motion ideas for the whole clip

`sources/argon/1argon.mp4`: 1920×1080, 29.97 fps, 41.21 s, the same room as REA. The first and last frames are clean, with no cut inside. Word times are from `transcript.txt` (Gemini text + MMS_FA).

**What he says:** Gemini 4 Argon is out → people are building a Harry Potter chess game, arcade games and 3D objects with it → today we compare its price and speed with Opus 5.5 and GPT‑6 Astra → why Opus and not Fable → grab a drink and a snack, let's start. This is the intro of the argon series; 2argon continues it.

---

## Look: the argon series kit (Google's own design language)

| | Choice | Why |
|---|---|---|
| Type | **Google Sans Flex** (Google's own typeface, open source on Google Fonts since Nov 2025, OFL), 500 for names, 700 for big words. In `fonts/`; covers Uzbek ʻ | The product's real type, not a generic "AI" display font |
| Colours | White `#ffffff` text on the footage · Google blue `#0b57d0` (pills, the active indicator, ✓) · tonal blue `#d3e3fd` (selected rows) · Gemini surface `#f0f4f9` (chips) · ink `#1f1f1f` (text on white) · grey `#c4c7c5` (inactive dots) | White + blue, as asked |
| B-roll surface | Flat off-white page `#f8fafd`, the Gemini app's background | Not paper: a clean Google page |
| Shapes | Material 3: full-round pills, 28–36 px card radius, soft drop shadow, no outlines | Google's own components |
| Logo | The Gemini sparkle keeps its own 4-colour gradient and is redrawn as a vector (the 554 px `logos/gemini.png` is on white and soft) | Logos keep their own colours |
| Never | Gradients on text, glow, purple, "shimmer" text | House rule |

The look test is in `prev/look.jpg` (hook lockup on the left wall, and the games page).

---

## Recommended scenario

### B01 · 0:00.0–0:04.4 · Hook: the "Gemini 4 Argon" lockup on the left wall

- **0.00–1.12, "Nihoyat hammamiz kutgan":** just him. The wait is the point.
- **1.12, "Gemini":** the sparkle spins in, 90° → 0° with an overshoot, 118 px at (92, 132). Then "Gemini" blurs in beside it, white, 100 px.
- **1.58, "toʻrt":** "4" blurs in.
- **2.00, "Argon":** "Argon" pops big (184 px, 700), scale 0.6 → 1 `ease_out_back`.
- **3.45, "taqdim qilindi":** a blue pill "● Yangi model" slides out from under "Argon".
- **Exit:** at 4.4 the lockup stays for B02 (see the transition there).
- **Zone:** left blue wall, x 84–640, y 130–540, above the orange monitor. The head (x ≈ 740–1130) stays clear.

### B02 · 0:04.5–0:13.9 · Games takeover: the Gemini page with a carousel of your recordings

- **4.46, "U bilan hozir odamlar":** the white page slides up from below (0.42 s, `ease_in_out_cubic`, shadow on the leading edge). At the same time, the hook lockup glides and shrinks into the page's top-left header, "✦ Gemini [4 Argon ▾]", as in the Gemini app. One move carries the brand from the hook into the B-roll.
- **6.70, "mana shunaqa":** card 1, **Harry Potter chess**, lands centre. It is 1280×720, radius 36, plays your recording, and pops from 0.9.
- **8.46, "mana bunaqa":** the carousel slides one card left in 0.4 s, with motion blur. Card 2, **arcade**, is centred, and chess peeks on the left.
- **11.50, "mana bunaqa":** card 3, **3D objects**, centred.
- **Indicator:** a Material page indicator under the cards. The blue pill moves along on each slide.
- **13.9:** the page slides back down before "Bugungi" (14.06).
- **Cards:** no labels on them. Your recordings are the content.

### B03 · 0:14.1–0:24.6 · What we compare: three models + price and speed

- **15.05, "Gemini 4 Argon":** the sparkle pops on the left wall again (small lockup).
- **17.15, "narxi":** a white chip pops under it with a Material `$` icon and the word "Narx".
- **18.21, "tezligini":** a second chip with a ⚡ icon and "Tezlik".
- **20.79, "Opus 5.5":** the Claude logo pops on the right, over the lamp area; a solid logo reads there. "Opus 5.5" goes under it.
- **21.81, "GPT‑6 Astra":** the ChatGPT logo pops below it, with "GPT‑6 Astra".
- **23.35, "taqqoslashtirib":** all three logos fly down into a Google-style comparison card, low centre over his chest (≈ 1100×280, y 740–1020). It has three columns (Argon · Opus 5.5 · GPT‑6 Astra) and two rows (Narx · Tezlik). The cells are skeleton bars, a teaser with no numbers yet, because the numbers come later in the video.
- **Exit:** the card exits at 24.6.

### B04 · 0:24.6–0:36.0 · Why Opus and not Fable: a model picker that picks Opus

- **24.63, "Nimaga":** on the left wall, a white Material picker card pops with two rows: "Opus 5.5" and "Fable 5.1", each with the small Claude logo.
- **24.99 "Opus" / 25.35 "Fable":** the matching row flashes tonal blue on its name.
- **26.31, "savol":** a blue "?" pops beside the card, the "?" move from seq01.
- **27.55, "Opus 5.5":** the "?" spins out. The Opus row lifts (scale 1.04) and gets a blue "Yangi" pill.
- **29.37, "Fable 5.1":** the Fable row dims to 35 %.
- **30.87, "yaxshiroq":** a ✓ draws on the Opus row.
- **35.45, "tanlaganman":** a cursor clicks the Opus row. It fills tonal blue with a check (the cl6 and cl7.1 pick move), then the card exits.

### B05 · 0:36.2–0:41.2 · Snack + "boshladik"

- **37.63, "ichadigan":** ☕ pops on the left wall (Fluent Emoji, MIT, 3D).
- **38.26, "yeydigan":** 🍿 pops on the right.
- **Idle:** both bob gently.
- **40.60, "boshladik":** the white Gemini page slides up over everything and the sparkle spins once at the centre. The clip ends on the white page, and **2argon opens by pulling the page back down**. This is the same handoff as rea5 → rea6, in this series' language.

**Sound** (about 10 sounds, quiet, on arrivals only): sparkle pop 1.12, tick "Argon" 2.0, swish page 4.5, ticks on the 3 cards, swish down 13.9, pops on the Claude and ChatGPT logos, a clunk as the table lands 23.35, a click on the pick 35.45, a swish at the end.

---

## Alternatives for the big beats

| Beat | Option | What changes |
|---|---|---|
| B01 | **b. Gemini app model picker** | A white Gemini-app picker card opens on the left; "4 Argon · Yangi" is selected on "Argon". More "product", but less readable than the big word in a 4 s hook |
| B02 | **b. He stays on screen** | The footage shrinks to a rounded tile at the left (a Meet tile), and the games play big on the right. Use it if you don't want to lose his face for 9 s |
| B02 | **c. Browser windows** | Each game sits in a Chrome window with its real URL (AI Studio, playglow…), dropping in as a stack (rea4's browser) |
| B03 | **b. No table** | The three logos stay around the head; "VS" pops between Gemini and the other two on "taqqoslashtirib" |
| B05 | **b. Zoom dive** | A dive into the orange monitor on the left, as in rea5. But it shows a Claude-like logo, which is off-theme for a Gemini video |
| B05 | **c. Hard cut** | No transition at the end |

---

## What I need from you

1. **The three game recordings:** the Harry Potter chess game, the arcade game and the 3D objects. Any size works; 4–6 s of each is enough. Is `~/Downloads/foxfire-run-playglow.png` (Foxfire Run, "built with gemini") one of the arcade games? If so, a recording of it beats the still.
2. **Gemini logo:** optional. If you have an SVG or a large PNG with a transparent background, send it; otherwise I redraw the sparkle as a vector.
3. **"Yangi model" pill (B01) and "Narx" / "Tezlik" chips (B03):** the wording is mine. Tell me if you want different words.

I already have the Claude logo (`_work/1.2/assets/claude.png`) and the ChatGPT logo, and I fetch the ☕🍿 emoji myself.
