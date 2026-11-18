# Reel 4 (`sources/REELS/03.11/1.mp4`): montage notes

"You can now copy any program with Claude Code, so you don't pay its monthly subscription next month. You need a skill called **Replica**. It's unlike any skill you know: inside are 11 skills that build any program you want. Install it in Claude Code, type an app's name as the prompt, and Claude Code analyses the app, reads its users' reviews and copies it for you. At the end you can change its design and make the copy your own. Comment *plyus* and I'll send you the skill."

This is the fourth reel in the REELS style, and the first from the 03.11 batch (4K footage, new set). The brief was "make whole motion animation with the exact idea from `Guidline-source/6.mp4`". That file is **byte-identical to reference `1.mp4`** ("Clone Any App With Claude Code"), and his script is an Uzbek retelling of it, so the reel follows reference 1 beat for beat.

## Output

| File | Contents |
|---|---|
| `output/REELS/reel4_montage.mp4` | voice + 42 synthesized sounds |
| `output/REELS/reel4_montage_no-sfx.mp4` | voice only |

**Specs:** 1080×1920 (the 2160×3840 source is scaled on decode), 29.97 fps (30000/1001), 40.61 s (1217 frames), H.264 CRF 16 bt709, AAC 256k. There's no music: the user adds it.

**Verified:** both files have 1217 frames, 40.61 s, 1080×1920 at 29.97, and bt709 tags.
- **Levels:** the mix peaks at 0.0 dB, mean −15.1 dB. **The 03.11 sources' voice is already limited to 0 dBFS** (9 400 full-scale samples; earlier reels peaked at −1.5). The sfx at −26…−31 dB add only 0.0003 dB, so no limiter was needed and the voice is untouched.
- **Render:** ~35 min as 6 parallel chunks on the i5-13450HX. A Skia sample takes 0.2 s on his full shot, 0.5 s on a split and 1–1.7 s on a takeover, and push frames take up to 12 samples.
- **Muxing:**
  - The concat demuxer drops the bt709 primaries/transfer tags. They're written back with `-bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1`.
  - `-shortest` cut one video frame from the sfx mux, so it's muxed without it (`amix duration=first` already stops at the voice).

## Brief and decisions (2026-11-03)

- **The stop:** the beat plan in `_work/reel4/motion_scenario.md` plus 5 questions. The user answered "Go with defaults":
  1. Output at **1080×1920**, Instagram's size and the kit's (a 4K master would take ~4× the render time).
  2. **Logos drawn in code.** Ps / Pr are exact (letters on the tile); Notion, Calendly and Creative Cloud are close stand-ins (`logo()` in `render.py`). Only Photoshop existed in `logos/`.
  3. The comment word is **"+"**. Like reel2, it's a bare yellow glowing plus with no quotes.
  4. **Calendly** stays the demo app, as in the reference.
  5. Caption spelling: "Replica" (the product's name; he says "Replika"), "skillar / skillarga" (Gemini wrote "skilllar"), and his "shtobi" kept as spoken (`WORD_FIX` in `render.py`).
- **Accent:** reference 1's blue `#0083FC` (reel1 also used it for Claude Code). The clone's own brand ("Slotted") was orange `#FF6A2B` as in the reference (v1). In v2 it's purple, and the caption highlights are orange (see feedback round 1).
- **Real repo data:** `Jakeschincariol/replica-skill` from the GitHub API on 2026-11-03: 7 269 stars, 1 296 forks, 18 issues, 9 PRs, MIT, the description, the topics and the 11 skill folders. The cards show 7.3k / 1.3k.
- **Words:** Gemini 3.1 Pro worked again (the credits are back), then MMS_FA. 113 words.

## Feedback round 1 (2026-11-03) → v2 (current)

| # | The user said | Change in v2 |
|---|---|---|
| 1 | Sent the **Notion and Calendly logos** | They're saved as `logos/notion.png` / `logos/calendly.png` (real alpha), cropped into `assets/`, and drawn on the white app tile (`logo()`). The vector stand-ins remain as `notion_v1` / `calendly_v1` |
| 2 | "at the ending the colouring was orange (reference), make it purple" | The clone's brand ("Slotted": palette, S logo, phone accents, App Store phones) is **purple `#7C3AED`** (`BRAND`, light `#EBE2FF`) |
| 3 | "the own text highlight colouring not blue but orange" | This had two readings, so I showed stills of both: (A) only the "yours" moment, or (B) every highlight. The user first picked A, then switched to **B, for the whole reel**. **Every caption accent word** is now orange `#FF7A14` (lifted `#FF9848` with a glow on dark backdrops), and **every selection sweep** is light orange `#FFD8B4` (repo name, About line, DM link). The developer "Siz" and its ring are orange. The card edges, beam, badges, pills and counters stay blue. The switch is `HL_MODE` (env `HL=A`/`B`, default B) |

`render_v1.py` keeps v1. The v1 chunks and `reel4_montage_v1.mp4` are in `_work/reel4/chunks/v1/`.

## New environment (Windows, 2026-11-03)

The project moved to a Windows PC (`D:\ai-montage`, RTX 3050). The old `.venv` is macOS-only.
- **`.venv-win/`** is the new venv: numpy, pillow, skia-python, imageio-ffmpeg, faster-whisper, fonttools, brotli, onnxruntime(-gpu), torch + torchaudio 2.6 cu124. System ffmpeg 9 is also on PATH.
- **Run every script with `PYTHONUTF8=1`.** Otherwise Python writes files in cp1251 and crashes on ʻ.
- **Skia's default surface is BGRA on Windows.** `skia.Surface(array)` swapped red and blue (orange accent, blue skin) until `colorType=skia.kRGBA_8888_ColorType` was passed. reel1–3 ran on a Mac, where it happened to work.
- **The mono font:** `render.py` takes the first that exists of JetBrains Mono in `fonts/`, Consolas (`C:/Windows/Fonts`) and SF Mono, so the script runs on both systems. `ROOT` is derived from the script's folder, not hard-coded.
- **The 4K HEVC source:** the decoder scales it to 1080×1920 (`scale=1080:1920:flags=lanczos`). Previews seek with `-ss` before `-i` (frame-accurate) instead of `select=eq(n,…)`, which would decode from frame 0 every time.

## Timeline

The constants are at the top of `_work/reel4/render.py`. Every cut lands 2 frames before the clause.

| Time | Layout | Beat |
|---|---|---|
| 0.00–3.47 | **split (hook)** | "Har qanday dasturni / [*nusxalang*]" on the plate (baseline 300, box 322). The hook card (`card_hook`, y 480–962): Photoshop, Premiere Pro, Notion and Calendly pop 0.08 s apart, then red price chips ($22.99/oy…). On "Claude Code" a dark ✻ Claude Code pill pops and 4 arrows draw into it; on "nusxalay" arrows run out to dashed blueprint copies that scan in top to bottom, each with a ✻ badge; green "$0" tags on "olasiz". Him in the window, head popping out |
| 3.47–6.44 | **white** (title stays) | "Obunalar · har oy toʻlanadi" (`card_subs`): Creative Cloud Pro $69.99, Photoshop, Premiere Pro $22.99, Notion, Calendly $10. The black "Jami $135.97 /oy" bar slides up on "oylik obuna"; on "toʻlamaslik" each price rolls to $0 (0.07 s apart) and the total slams "$0" (1.35 → 1, white → blue + glow), ka-ching |
| 6.44–9.41 | **take** | The GitHub repo in Safari chrome (`card_gh`): Jakeschincariol / replica-skill · Public, Code · Issues 18 · Pull requests 9, Notifications / Fork 1.3k / Star 7.3k, About, topics, MIT · 7.3k stars · 1.3k forks. Selection on "replica-skill" on "Replica", on the About line on "skill"; Star → Starred (yellow star burst + ring) on "kerak" |
| 9.41–11.48 | take (push) | Skills list (`card_skl`): replica-skill on top in blue ("11 ta skill"); "Siz biladigan skillar": pdf, docx, xlsx, frontend-design, code-review, webapp-testing slide in, then each gets a grey "1 ta vazifa" tag and dims |
| 11.48–12.78 | **full** | "umuman" (white serif) + **OʻXSHAMAYDI** (yellow + glow) under the chin |
| 12.78–17.48 | **take** | `card_eleven`: the black badge odometer rolls **1 → 11** on "oʻn bir" (white → blue + glow) beside "ta skill"; the 11 `/replica-…` commands pop 0.09 s apart; on "yaratadigan" a light runs through them in order, ✓ each; the badge pulses on "skillar" |
| 17.48–22.29 | **split** | Claude Code terminal (`card_term`): `/plugin marketplace add …` → "Successfully added", `/plugin install …` → ✓ "Installed replica-skill · 11 skills" on "oʻrnatib"; `/replica-skill:replica-recon ` types on "prompt sifatida", the dim placeholder cycles notion.so → figma.com → calendly.com on "qanaqadir bitta dasturni", then "calendly.com" types solid on "nomini" with the Calendly logo; "✻ Mapping every screen and feature…" |
| 22.29–25.52 | **take** | Flow map (`card_map`): 5 Calendly screens (Home, Event types, Booking page, Recaps, Contacts) pop, 5 blue arrows draw, "18 ta ekran · 7 ta oqim" counts up on "toʻliq analiz", "✓ recon.md tayyor" |
| 25.52–27.02 | take (push) | Reviews (`card_rev`): App Store "Terrible customer service ★☆☆☆☆", G2 tags, Reddit "No way im gonna pay calendly $100/year…" stack 0.25 s apart; the complaints sweep red on "xulosasini", a ring on "Expensive (38)", "3 ta muammo topildi" on "koʻrib". Reviewer names left out |
| 27.02–28.90 | take (push) | `card_build`: "replica-build · ekran N / 18" + progress bar; phones go skeleton → filled (Today, Event types, Book a time, Plans, Billing with "Bir bosishda bekor qilish"), the carousel slides twice; fix pills "oson bekor qilish / arzon narx / ortiqchasiz" on "beradi" |
| 28.90–31.82 | **split** | `card_brand`: the name field types "Slotted"; on "dizaynini" the 4 swatches flip (scaleX through 0) to purple / ink / lilac / white (v1: orange / peach), the phone recolours black → purple, the "S" logo pops on "oʻzgartirib" |
| 31.82–35.37 | split (push) | `card_store`: App Store card: purple S, **Slotted**, "Uchrashuvlar, ortiqchasiz", developer **Siz** (orange ring on "oʻzingizniki"), GET; three purple phones slide up; pills "landing sahifa / App Store / oʻz domeningizda" on "oʻzlashtirib olsangiz" |
| 35.37–40.61 | **full (CTA)** | Captions "Xuddi shu skillni / *test* qilib / koʻrmoqchi boʻlsangiz", then "kommentga" (serif) + a bare yellow glowing **+** on "plyus", held to the end. On "joʻnatib" his Instagram DM banner drops in on top (y 196, 840 wide): avatar, xondamir.ai, "Mana skill: github.com/Jakeschincariol/replica-skill" (link swept) |

Time per layout: split 36 %, take 40 %, white 7 %, full 16 % (reference 1: 42 / 42 / 5 / 11).

## Layout (px)

- **The same as reel3:**
  - split window x 78–1002, top 1300, footage 1:1
  - split card box x 117–963, top 240; the hook and white card box (138, 480, 804)
  - takeovers centred on y 900; captions at 1045 (split), under the card + 96 (take, per card), 1000 (full, halo)
- **Footage offset:** `OX_SPLIT = 540 − 575` (the head centre median x is 575; the hair top is at 346–392, median 365). `RAW_EDGE` is 500, as in reel3.
- **His jump cuts** in this 4K source change his scale (head cx ranges 482–693). The matte follows every frame, so the pop-out holds.
- **CTA:** "kommentga" baseline 1043, "+" baseline 1280 at 300 px; DM banner y 196–336.

## Build

- **`render.py` is self-contained:** reel3's kit (lines 235–842: helpers, type, captions, card frame, place, widgets, window + matte, backdrop, accent box) + reel4's head and body. There's no assemble step. For the next reel, copy this file.
- **New in the kit:**
  - `logo()`: vector app tiles for ps / pr / notion / calendly / cc / slotted
  - `browser_bar()`: Safari chrome with a URL pill
  - `gh_button()`, `chip()`, `arrow()`, `dashed_rr()`
  - `phone()` + `screen_content()`: phones with a skeleton → filled crossfade (today, types, book, plans, billing, recap, contacts), recoloured by an accent
  - `draw_pushed()`: one push helper for split and takeover cards
  - `draw_plus()`
  - `full(out, f0, f1)`: frame-range chunks
- **Rendering:** 6 chunks in parallel (`render.py full chunks/cK.mp4 f0 f1`), joined with the concat demuxer (`-c copy`).
- **Chunk seeks must be frame-exact.**
  - `-ss (f0 − 0.5)/FPS` before `-i` landed **one frame early** on the chunks starting at 406 and 1015, while 203, 609 and 812 were exact. The source's timestamps are perfectly regular, so it's ffmpeg keeping the frame that overlaps the seek point.
  - The effect: in 17.5–20.3 s and 33.9–40.6 s of v2's first render, his footage ran a frame behind the matte, the overlays and the voice. The reel5 session found the same thing on its clip.
  - `full()` now cuts with `trim=start_frame=f0:end_frame=f1,setpts=PTS-STARTPTS`, decoding from frame 0, which costs only the skipped decode. `grab()` (previews) seeks coarsely 1 s early with `-copyts`, then `select='between(t, (fi−0.5)/FPS, (fi+0.5)/FPS)'`. Both were checked at MSE 0 against a straight decode.
  - **The check:** decode the output and the source straight through at 540×960 grey. Compare the footage region (the split window shifted by `OX/OY_SPLIT`, or his head on the full shot) of output frame N with source N−1 / N / N+1, on both sides of every chunk boundary.
- **Matte:** `prep.py matte` (RVM ONNX on CPU, 135 s for 1217 frames, decoded at 1080×1920).
- **Sounds:** `sfx.py` is reel3's (= reel2's set). There are 42 sounds; the first pass had 47 and was trimmed (stacked within 0.1 s, typing under "calendly.com" and "Slotted").
