# Reel 1 (`sources/REELS/1.mp4`): montage notes

"Three plugins every web coder must use: Claude Code Setup, Task Observer, Graphify. Save the video. You can get all three free on my Telegram channel; comment *uch* and I'll send the link." The speaker is Xondamir, the channel owner. This is the first reel in the **REELS style** learned from five reference reels (`files/REELS_reference_learnings.md`).

## Output

| File | Contents |
|---|---|
| `output/REELS/reel1_montage.mp4` | voice + 36 synthesized sounds (v2; v1 had 34) |
| `output/REELS/reel1_montage_no-sfx.mp4` | voice only |

- **Specs:** 1080×1920, 29.97 fps (30000/1001), 45.21 s (1355 frames), H.264 CRF 16 bt709, AAC 256k. No music: the user adds it (the reference has a bed ~15–20 dB under the voice).
- **No untouched frames:** every frame is a layout (split, takeover, white or close-up), unlike the 16:9 series.
- **Verified (v1, and again for v2):** both files are 1355 frames, 45.21 s, 1080×1920 at 29.97. The mix peaks at −1.2 dB (the voice alone at −1.5), mean −18.1 dB. The full render took ~11 min (`render.py full`, motion blur on moves only).

## Brief and decisions (2026-10-27)

- "Get the first reel from the reels folder and montage it in this style" = `sources/REELS/1.mp4`.
- **Glow is kept for reels**: the CTA keyword, card edges, border beam, and accent words on dark. This is an exception to the house "no glow" rule, for this series only.
- **SFX density matches the reference**: a whoosh on every layout change and card push, typing under typing, a landing sound per named item, dings on results. 34 sounds in 45 s.
- **Telegram:** the user's real channel from `creatives/telegram-channel.png` (avatar, "Xondamir Xolmurodov", "2 177 subscribers"), rebuilt in Telegram's dark theme.
- **Plugin pages:** "rebuilt", so no screenshots. The listing cards, terminals, profile, diff and graph are vector rebuilds with illustrative content.
- **Defaults I took** (not corrected at the stop):
  - title "Veb koderlar ishlatishi shart / [3 ta plagin]"
  - chapter "Plagin / Birinchisi · Ikkinchisi · Uchinchisi"
  - CTA keyword “UCH”
  - accent #0083FC (the reference's blue, not Claude orange)
  - English UI text in the dev cards, Uzbek in the explainer cards and pills

## Feedback round 1 (2026-10-27) → v2

The user's words, dictated, with what each became:

| # | The user said | Change in v2 |
|---|---|---|
| 1 | "my head here is very big, make it not that close a shot" | The split window shows his footage at **1:1** (was ×1.10). No more ×1.55 close-ups: those scenes are his **full shot** |
| 2 | "in the intro we don't need [the cut-out] on my head; animations, everything should be in my own video" | **0–4.74 s plays on his own full video**: no plate, no window, no head pop-out. The title is white at the top; the terminal sits low over his chest and drops away at 2.5 s |
| 3 | "when I [say] save this video, like Instagram Reels, a mascot should come and the mouse should click the save button; make some ideas" | His video becomes a **Reel**: "Reels" header, the action column ♥ 💬 ➤ 🔖 ⋯, his avatar + name + caption, progress bar. The **laptop Claude critter** (`emojis/claude-mascot2.png`, pixel-crisp) hops in on "uchun" and lands with a squash. A cursor slides out of its laptop to the save icon and clicks on "saqlab": the icon fills white with a ring burst, the critter jumps, "Saqlandi" toast. Three alternative concepts in `_work/reel1/motion_ideas.md` |
| 4 | "make the text a bit bolder" | Captions, title and chapter heading go Inter Display SemiBold 620 → **Bold 720**. The one-weight DM Serif gets a hairline stroke (2.2 % of its size) to match |
| 5 | "at 6 s, why is the animation not in the middle? Put it in the middle" | The **chapter block is centred** (+270 px: heading 615, box 642, card 795, caption ~1333). **Takeover cards are centred** on y 900 with the caption under them |
| 6 | "when you show me whole … I'm too close to the camera, and the text comes just below my head; it should be below my neck" | Full-shot captions sit at **y ≈ 1000 (below the neck)**; "eng / zoʻr plagin" at 1016 / 1146; "kommentga / “UCH”" at 1043 / 1236. A soft dark **halo** behind light text keeps it readable on his cream T-shirt |
| 7 | "the Telegram section needs a better animation" | The Telegram logo pops on the cut and **the app opens out of it** (launch zoom) into his channel. A new post **slides up**; its 3 links are previews with the plugins' own icons. His name highlights on "kanalimdan", "BEPUL" slams in (the card dips), and a **cursor taps link 1** on "olishingiz … mumkin" |

`render_v1.py` keeps the v1 renderer.

## What he says

Word times come from Gemini (`gemini-3.1-pro-preview`) + MMS_FA (`_work/reel1/transcript.txt`), 119 words. His voice peaks at −1.5 dB and he talks from frame 0, with no black frames. The last ~0.1 s after "beraman" is a neutral hold.

## Timeline

The full design is in `_work/reel1/motion_scenario.md`; the constants are at the top of `_work/reel1/render.py`. Every cut lands 2 frames before the clause's first word.

| Time | Layout | Beat |
|---|---|---|
| 0.00–4.74 | **full (his own video)** | The white title at the top builds in 0.45 s. The low terminal: `/plugin install`, 3 rows, ✓ on "uchta plagin"; it drops away at 2.50. The Reel UI comes in at 2.56; the critter hops in at 3.14–3.46; the cursor runs from its laptop to 🔖 (3.56–3.96); click on "saqlab" 4.08; "Saqlandi" toast 4.24 |
| 4.74–6.34 | white | "Plagin / *Birinchisi*" + claude-code-setup listing |
| 6.34–8.98 | take | The card glides up as the white turns into its backdrop. "by Anthropic" gets a selection sweep on "Anthropicning"; "✓ Official" + ring on "rasmiy" |
| 8.98–15.65 | split | Setup terminal: types `/claude-code-setup`, analyzes, then the rows MCP / Skills / Subagents land on their names; ✓ ✓ ✓ on "topib"; "✓ 7 ta tanlandi" on "tanlaydi" |
| 15.65–17.08 | white | "Plagin / *Ikkinchisi*" + task-observer listing |
| 17.08–22.36 | take | Glide, then a push to the "Claude sizni oʻrganmoqda" profile: work-style chips, hour bars + "kechqurun", tone chips, learning bar → "✓ Toʻliq oʻrganildi" |
| 22.36–25.76 | split | SKILL.md diff: the old rule is struck, two + lines type in, v1 → v2 → v3, "↑ yaxshilandi" |
| 25.76–27.03 | white | "Plagin / *Uchinchisi*" + graphify listing |
| 27.03–28.66 | **full** | "mana shu listdagi" → "eng" (serif) over "zoʻr plagin" (yellow, glow), below the neck |
| 28.66–33.63 | take | graphify: the scan runs down the file tree, files fly into a graph, edges draw, "✓ graph.json tayyor" |
| 33.63–38.57 | split | Same graph: Claude node; red ✗ over "barcha fayllarni oʻqish" on "emas"; the path to session.ts → auth.ts lights up; "✓ 2 ta fayl topildi" |
| 38.57–41.88 | take | Logo pop → app opens (38.71–39.03) → the post slides up on "plaginni" (38.93) → link previews 39.03 / 39.13 / 39.23 → Telegram badge on "telegram" → name sweep on "kanalimdan" → BEPUL on "bepulga" → cursor to link 1 (41.02–41.38), tap 41.50 |
| 41.88–45.21 | **full** (CTA) | "kommentga" + **“UCH”** (yellow gradient + glow + dark halo) on "uch", below the neck, held to the end |

Time per layout: split 41 %, take 36 %, white 11 %, close 12 %, which matches the reference's 40 / 37 / 10 / 13.

## Layout (px, 1080×1920)

- **Full (v2):** his frame untouched + a floor gradient (0 → 52 % black, y 860 → 1920). Captions at 1000 with a halo. Intro title baseline 178 (white) + accent box top 202. Hook terminal x 160–920, y 1130–1543. Reel column x 984: ♥ 1150, 💬 1290, ➤ 1425, 🔖 1558, ⋯ 1672. Critter lands at (752, 1712), 230 px tall
- **Split:**
  - plate `assets/plate.png`
  - window x 78–1002, top 1300, radius 60, running off the bottom
  - footage ×1.0 at (−14, 800) in v2 (×1.10 at (−69.4, 750) in v1): source row 500 (just above the brows) sits on the window edge
  - pop-out drawn above y 1301.5 only
  - card x 117–963, y 240–922
  - caption centre 1045
  - hook title baseline 300, accent box top 322; hook card y 480–940
- **White:** heading baseline 615, box top 642, card top 795 (v2, centred; v1 was 345 / 372 / 525), caption 98 px under the card.
- **Takeover:** card x 90–990, **centred on y 900** in v2 (v1: top 255), caption 96 px under the card. Backdrop = the card scaled to cover the frame (×1.12), 1/8-res blur 4.5, brightness 0.36, radial vignette 0.45.
- **Close-up (v1 only):** ×1.55 about source (554, 575) + a 3×3 sharpen. The user found it too close; v2 uses the full shot.
- **Speaker range** (`head.json`): hair top at source y 360–396, head centre x 465–612. The window is fixed; he sways inside it, as in the reference.

## Assets and prep (`_work/reel1/prep.py`)

- **matte:** Robust Video Matting, `models/rvm_mobilenetv3_fp32.onnx` (downloaded from the project's GitHub release), run by onnxruntime on CPU. Takes 102 ms/frame, 138 s for the clip. Only the head band (source rows 0–720) is saved, as `matte/NNNN.png` (23 MB), plus `head.json`. The hair edges come out clean on the plate.
- **plate:** procedural: #E2E9EF paper with fine grain + four blurred palm fronds in the top corners (cool shadow, 14 %).
- **fonts:**
  - static Inter Display (opsz 32) SemiBold 620 / Bold 720 / ExtraBold 820 and Inter 400/500/600, cut with fontTools' instancer from the OFL variable font
  - DM Serif Display Italic (OFL)
  - SF Mono (system) for terminals
  - DM Serif has no ʻ / ʼ, so `fix()` swaps in ‘ ’
- **logos and avatar:** Claude logo and Telegram logo from `_work/1.2/assets`; the Telegram avatar is cut as a circle from `creatives/telegram-channel.png` → `assets/tg_avatar.png`.

## Sounds (`sfx.py`, times from `render.SFX`)

| Kind | Count | Peak | Where |
|---|---|---|---|
| whoosh (noise band sweeping 600 → 2600 → 1200 Hz, 0.32 s) | 13 | −26…−28 dB | every layout cut and card push |
| typing (clicks every 45–70 ms) | 3 | −31 | `/plugin install`, `/claude-code-setup`, the diff lines |
| pop | 11 | −26…−29 | Official, MCP / Skills / Subagents, the 3 profile rows, yaxshilandi, Claude node, Telegram logo, “UCH” |
| ding (1320 + 2640 Hz, 0.16 s decay) | 3 | −28 | 7 ta tanlandi, oʻrganildi, 2 ta fayl topildi |
| tick / click / clunk / sweep | 1 each | −25…−29 | hook ✓, Save click, BEPUL stamp, the red ✗ |

## Easy to change

- **Any beat's time:** the constants at the top of `render.py`. `sfx.py` follows.
- **On-screen words:** `PHRASE_PLAN` (words per phrase, accent and glitch indices); the title words in `draw_title`; the chapter words in `CH_WORD`; the CTA word in `draw_cta`.
- **Accent colour:** `ACCENT` / `ACCENT_DK`. Telegram uses `TG*`.
- **Card contents:** `PLUG`, `ROWS_SETUP`, `CODE`, `FILES` / `NODES` / `EDGES_G`, the chips in `card_profile`.
- **Speaker framing:** `WIN`, `RAW_EDGE`, `S_SPLIT`, `K_CLOSE`.

## Lessons

- **A caption never crosses a cut:** a phrase only shows in the segment where its first word was spoken (the reference's chapter frames start clean).
- **Special captions are barriers:** "eng zoʻr plagin" and the CTA end the phrase before them, or two captions overlap.
- **The backdrop must cover the frame:** scale the card about its own centre until it covers 1080×1920, or the bottom half goes black.
- **Punch-in limit:** 1080-wide footage soft-limits punch-ins to about ×1.5. The reference's close-ups are ×1.65 of the split and need 4K.
- **Density at the stop:** the first SFX pass had 53 sounds, twice the reference. Trimmed to 34 before the stop.
