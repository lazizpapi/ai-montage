# Video cl1 (`sources/clauds/cl1.mp4`): montage notes

The opener of the "clauds" series (cl1–cl7): the AI apps on a macOS dock, "which one is the best?" typed into Spotlight, then the B-roll on green paper introducing the guy behind Jev AI. Built from the user's dictated brief; their assets for every element.

## Output

| File | Contents |
|---|---|
| `output/cl1_montage.mp4` | voice + 7 tiny sounds |
| `output/cl1_montage_no-sfx.mp4` | voice only |

- Specs: **3840×2160 (4K), 29.97 fps (30000/1001)**, 10.68 s (320 frames), H.264 CRF 16 bt709, AAC 256k. This matches the source, which is the first 4K clip in the project (untagged colour, decoded as bt709 like the 1080p series).
- Every frame carries an overlay (the dock starts at frame 0), so no frame passes through untouched.

## What he says

"**ChatGPT**, **Claude**, **Gemini** va **yana boshqa sunʼiy intellektlar** bir-biridan kim oʻzarga **jang** qilishayotganda, **mana bu birodar tomonidan** **yangi** sunʼiy intellekt taqdim qilindi va uning nomi **Jeff AI**."

Word times: Gemini text + MMS_FA alignment (`_work/cl1/transcript.txt`). The voice peaks at about −1.5 dBFS.

## Brief (dictated)

- A macOS-style dock at the bottom centre with a **liquid glass** look; the apps are AIs: ChatGPT (**on white, not transparent: all logos square**), Claude, Gemini, then Kimi, Perplexity, Grok, DeepSeek. The one he names gets bigger, then goes back as the next one grows. "Other AI models" → they light up, "lighting between the shapes, like a glowing effect".
- Around 4 s ("who is the better AI") the dock turns **from the right side** into a **white search bar** like Spotlight (Cmd-Space), and "Eng zoʻr sunʼiy intellekt qaysi?" is **typed** until about 5 s.
- After 5 s the **green paper** comes up from the bottom and the B-roll starts. The portrait slides up from the bottom and stays on the left. Hand-written words in an **Excalidraw font** with the user's **arrow** point at him ("Mabu brat tomonidan" in the brief = "mana bu birodar tomonidan" in the speech). **Yellow** for the background words and the arrows.
- Around 7 s the **Jev AI** logo pops on the right, big; around 10 s the bold text "Jev AI" above it.

Defaults I took in render 1: the handwriting was the spoken phrase "Mana bu birodar / tomonidan" (**rejected in render 2: use the user's own words, "Mabu brat tomonidan"**); the query is spelled "Eng zoʻr sunʼiy intellekt qaysi?" (the brief had "Suniy Intelletekt"); "Jev AI" was yellow (**render 2: white**); the Jev mark sits on a pink squircle like the dock icons; there are no app-name labels on the dock.

## Scenes (constants in `_work/cl1/render.py`)

| ID | Time | What |
|---|---|---|
| D01 | 0.00–3.20 | The glass dock slides up (0.00–0.30). ChatGPT magnifies ×1.75 at 0.16, Claude at 0.78, Gemini at 1.24 (each 2 frames before the name), Gemini settles at 1.78. A separator splits the big three from the others. On "yana / boshqa / sunʼiy / intellektlar" (1.86 / 2.08 / 2.36 / 2.60) Kimi, Perplexity, Grok and DeepSeek lift ×1.24 one by one, each with a soft halo in its own colour that stays on at half strength; a light band sweeps across the glass (1.86–2.95) |
| D02 | 3.20–5.30 | The icons leave right to left (35 ms apart), the glass reshapes into a 2640×300 bar and rises 112 px (3.20–3.66), white wipes in from the right (3.26–3.60). Magnifier at 3.54, caret, then the query is typed 3.76–5.06 (slight pauses at spaces), finishing on "qilishayotganda" |
| B01 | 5.30–end | Green paper slides up over the frame (5.30–5.76, motion blur, shadow on its leading edge). The portrait slides up and lands on "birodar" (5.68–6.10). "Mabu brat" is written on word by word as he says "mana bu birodar" ("Mabu" 5.80–6.07, "brat" 6.11–6.36), "tomonidan" 6.37–6.90; the arrow draws on 6.14–6.44. The Jev AI icon twist-pops on "yangi" (7.00) and bobs; white "Jev" pops on "Jeff" (9.78), "AI" on "AI" (10.20). Slow 1 %/s push about the bottom centre. Holds to the last frame |

## Layout (4K px)

- **Head with sway:** x 1500–2300, y 160–1200. The dock and the bar sit over his sweater (dark maroon), so the glass reads as dark frosted glass with a bright rim.
- **Dock:** icons 236 px, gaps 36, padding 36, separator gap 78; panel 2164×308 at rest, radius 106, bottom 44 px above the frame edge. A magnified icon is 413 px and rises 33 px; the neighbours slide aside and the panel widens.
- **Glass:** the footage below y 1560 blurred 16 px, refracted in a 64 px rim (up to 70 px shift outward), +18 % saturation, 14 % white, a top-left rim light, a hairline outline and a soft shadow (`glass_patch`).
- **Spotlight bar:** 2640×300, radius 110, centre y 1850; SF Pro 150 (`/System/Library/Fonts/SFNS.ttf`) in `#1d1d1f`, blue caret `#0a84ff`; the query is 2130 px wide.
- **B-roll:** portrait 1500 px tall, centre x 860, bottom tucked 34 px under the frame (its bottom edge is ragged). Handwriting Excalifont 150 px at x 1690, baselines 540 / 710, `#ffd43b` ("Mabu brat" 741 px, "tomonidan" 734 px wide). Arrow ×1.72, tail (1830, 780) → tip ≈ (1330, 1200) by his right ear. Jev icon 820 px at (3200, 1460); "Jev AI" Urbanist Black 300, white, baseline 960, centred over the icon.

## Assets

- **From the user:** `logos/gemini.png`, `kimi.png`, `perplexity.png`, `grok.png`, `deepseak.png`, `jev-ai.png`, `backgrounds/green-paper.png`, `emojis/paper-portrait.png`, `arrows/arrow1.png`.
- **Reused (copied into `_work/cl1/src/`):** 1.2's fixed Claude logo, 1.3's cropped ChatGPT logo. Fonts copied from seq01 (Urbanist, Roboto).
- **Fetched:** Excalifont (Excalidraw's hand-drawn font, OFL), Latin subset from the `@excalidraw/excalidraw@0.18.0` npm package, converted from woff2 → `_work/cl1/fonts/Excalifont-Regular.ttf` (needs `fonttools` + `brotli`, now in `.venv`).
- **`prep.py` fixes:** every logo becomes the same 512 px superellipse squircle (`ic_*.png`): ChatGPT and Gemini on white plates; Claude's own tile with its rounder corners filled in orange; Kimi cropped out of its white 1200×630 card; Perplexity cropped off its baked drop shadow; Grok's mark pulled in to 62 %; DeepSeek cropped to its tile. Jev AI: the black mark lifted off the pink by luminance and re-set on a 1024 px pink squircle. The arrow is recoloured yellow. The green paper photo (736×1308, portrait) is turned landscape and upscaled to 4224×2376 with grain added back, because the upscale is soft.

## Sounds (`sfx.py`, times from `render.SFX`)

| Time | Sound | Peak | Pan |
|---|---|---|---|
| 0.20 | glassy tick (ChatGPT magnifies) | −29 dB | left |
| 0.82 | tick (Claude) | −29 dB | slightly left |
| 1.28 | tick (Gemini) | −29 dB | centre |
| 1.88 | shimmer, four tiny rising pings (the others light up) | −31 dB | slightly right |
| 3.30 | click (Spotlight opens) | −30 dB | slightly right |
| 5.32 | paper swish, 150 ms | −30 dB | centre |
| 7.06 | soft pop (Jev AI) | −27 dB | right |

## Easy to change (constants at the top of `_work/cl1/render.py`)

- **Dock:** `DOCK_IN`, `FOCUS`, `FOCUS_END`, `MAG`, `WAVE`, `SHEEN`, `GLOW` (halo colours), `ICON`, `GAP`, `PAD`, `DOCK_BOTTOM`. Glass: `GLASS_BLUR`, `RIM`, `REFRACT`.
- **Spotlight:** `MORPH`, `ICON_OUT*`, `WIPE`, `LENS_IN`, `TYPE_IN`, `TYPE_END`, `QUERY`, `BAR_*`.
- **B-roll:** `PAPER`, `PORTRAIT_IN`, `HAND` (lines, words and their write times), `ARROW`, `JEV_POP`, `TITLE`, `YELLOW`, `CAM_PUSH`, and the layout block.
- **Sounds:** `SFX`.

## Template candidates (add to `MOTION_SCENES.md` if the user likes them)

- **Dock roll call:** a liquid-glass macOS dock of app icons; each one magnifies on its name, the "and others" group lifts in a wave with colour halos.
- **Dock → Spotlight question:** the dock turns into a white Spotlight bar from the right and the question is typed into it.
- **Paper takeover + hand-drawn callout:** coloured paper slides up over the footage; a cut-out portrait slides up from the bottom; hand-written words + an arrow point at him, written on as he says them.

## Feedback

- **Render 1 feedback:** "just write this text, not mana bu or smth: 'Mabu brat tomonidan'; make the text a bit smaller; Jev AI text in white." Done in render 2: the handwriting is "Mabu brat / tomonidan" (verbatim, 184 → 150 px) and the title is white. On-screen text the user quotes is used as written, even when it differs from the speech.
- (no feedback on render 2 yet)
