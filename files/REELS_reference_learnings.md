# What the 5 reference reels taught us (vertical "split" reels)

References: `sources/REELS/Guidline-source/1.mp4`–`5.mp4`. These are five Instagram reels by one English-speaking creator in the AI-tools niche, analysed on 2026-10-27. Each is 720×1280 (probably a 1080×1920 master re-encoded by Instagram), 30 fps, 34–47 s. They are finished edits from someone else's channel: references only, never crop graphics out of them.

The user's own footage for this style is `sources/REELS/1.mp4`–`3.mp4`:
- 1080×1920 HEVC, 29.97 fps, 45.2 / 36.3 / 46.3 s, exported from Adobe.
- A young man at a wooden desk in a cream T-shirt with a clip-on mic, in front of a blue wall with a projected leaf-shadow pattern. The head is in the upper third and the desk fills the bottom fifth.
- Not edited yet.

The full analysis is in `_work/reels_ref/`:
- `reel_breakdowns.md`: every reel beat by beat (words, layout, on-screen content, motion, sound) plus where each reel's material came from
- `anatomy.jpg`: the five layouts, annotated
- `sheets/` (2 fps), `strips/` (every frame of a move), `stills/` (full-resolution crops, font comparison, grid overlays), `audio/` (spectrograms)
- `N_words.txt` (whisper large-v3 word times), `N_cuts.txt`, `N_sound_gemini.json`
- scripts: `analyze.py`, `strip.py`, `still.py`, `transcribe.py`, `audio.py`, `specz.py`, `describe_gemini.py`

Pixel numbers below are for the 720×1280 references. **Multiply by 1.5 for 1080×1920.**

---

## 1. The formula in one paragraph

The speaker sits small in the bottom third, framed in a rounded window, with his head breaking out of it. A clean UI card in the top half acts out exactly what he is saying, step by step, while word-by-word captions sit between the two. When the card needs the whole screen, he disappears, and the card sits on a blurred copy of itself. Lists get white "Number One / Two / Three" chapter cards. Once in the middle, and again at the end, it cuts to a tight face close-up. The reel ends on "comment KEYWORD" in a glowing colour. The same script shape, layouts, fonts and moves repeat in all five reels; only the accent colour changes (it takes the brand colour of the product). A music bed and soft whooshes play throughout.

## 2. Structure and pacing

| | |
|---|---|
| Length | 34–47 s. The speech ends about 0.3 s before the last frame |
| Script | 1. **Hook claim** (3–5 s): "You can now X with Y" / "People are now X-ing with Y" / "Y is now insanely good at X, but Z still sucks" / "X put all the best Y in one place" / "4 free plugins that…"<br>2. **What it is + social proof** (2–4 s): "It's called…, and it's not just another…", "it's blowing up on the internet"<br>3. **Steps**: "first it'll… then… then… plus… finally…", or for lists "the first is… the second… and finally…"<br>4. **CTA** (3.4–5.6 s): "So if you want to try it (for yourself), just comment KEYWORD down below and I'll send you the link directly" |
| Speech | 3.9–4.7 words/s (230–280 wpm). No pause is longer than 0.18–0.38 s: every breath is cut, and the jump cuts are left visible |
| Rhythm | A layout change every ~3.5 s (9–14 segments per reel), always on a clause boundary. A new card or card state every ~2 s. Cards animate inside even when the layout holds, so nothing is ever static |
| Time per layout (average of 5) | split 40 %, takeover 37 %, close-up 13 %, white 10 %. The speaker is visible about half the time but full-frame only 13 % of the time |
| CTA mechanics | Comment-to-DM: one keyword per reel ("Clone", "TV", "Sound", "Access", "Agency") that matches the topic, the kind of keyword an auto-DM tool (ManyChat-style) triggers on |

Which layout goes where (holds in all five):

| The line is… | Layout |
|---|---|
| a claim, an instruction, "you just…" | **split** |
| a demonstration or proof: what the tool does, the page, the numbers | **takeover** |
| an ordinal for a list item ("the first is…", "and finally…") | **white chapter card** |
| the one emotional line mid-reel ("completely free", "just like a pro editor would", "here's why that's a big deal") | **close-up**, 0.9–1.1 s |
| the CTA | **close-up**, held to the end |

## 3. The five layouts (see `_work/reels_ref/anatomy.jpg`)

### 3.1 Split: the signature (40 %)

Layers, back to front:

1. **Plate.** A light, cool paper/plaster texture (`#DEE8EF`–`#E6EBEC`) with soft palm-leaf shadows in the top corners. It's static.
2. **Window.** The speaker's real footage, with his own wall (mauve-grey `#B3A5A6`, darker at the edges), clipped to a rounded rectangle:
   - x 52–668 (86 % of the width)
   - top edge at y ≈ 890 (70 % down), radius ≈ 40, running off the bottom of the frame
   - no border, no shadow
3. **Pop-out.** A person matte of the same footage drawn again where it crosses above the window edge. His hair (top at y ≈ 755–765) breaks about 130 px out of the frame onto the plate. **This is "the crop of the person": framed footage plus a cut-out only where he crosses the frame edge.** Matte edges are only ever seen against the light plate, so a decent matte is enough.
4. **Card.** x 78–642 (78 % width), y ≈ 160–615. During the hook it sits under the title, at y 320–625.
5. **Caption.** Centred at y ≈ 670, between the card and the hair, in ink.
6. **Hook only.** A two-line title above the card:
   - line 1: ink sans, y 150–205
   - line 2: a solid accent box, y 218–306, with white serif italic

**Speaker scale:** ear-to-ear ≈ 310 px (43 % of the width), face centre at y ≈ 990. The window shows head, shoulders and the top of the mic.

### 3.2 Takeover (37 %)

- **No speaker.** The card is bigger: x 60–660 (83 %), top at y ≈ 170, bottom wherever its content ends (620–850).
- **Caption** under the card at y ≈ 900–960, in white with a soft shadow.
- **Backdrop.** The card's own content (or its photo), scaled ×3–4 to cover the frame, heavily blurred (~40–60 px), darkened to about 15–25 % (`#262828`–`#363636`) with a vignette. You can still read giant blurred shapes in it: the "sn" of "doesn't fit" (reel 3), the TV launcher tiles (reel 2), the blue half of a banner (reel 3). With a white card and lighter darkening it reads light grey (reel 2 at 20 s, reel 4 at 17.5 s).

### 3.3 White (10 %)

Flat `#FDFDFD`.
- **Chapter cards** (reels 3 and 5): "Tool Number" / "Plugin Number" in ink sans (y 175–235), then an accent box with "One / Two / Three / Four" (y 245–330), then the card (y 350–765), then the item's name as the caption in ink (y ≈ 830).
- **White takeovers** (reel 1's subscription list, reel 4's prompt tabs) use the same placement without the heading.

### 3.4 Close-up (13 %)

A full-frame crop of the same camera: the face fills about 72 % of the width (×1.65 the split scale), eyes at ~43 % of the height, mic at the bottom. Captions sit at y ≈ 880–1000 over the hoodie, in white. It's always a hard cut with a static crop (no zoom animation).

## 4. Type and colour

| Role | Reference | Free match (rendered side by side, `stills/font_compare*.jpg`) | Size @720 → @1080 |
|---|---|---|---|
| Title line 1, captions, numbers, CTA keyword | neutral grotesk, slightly tight | **Inter Display** (opsz 32) SemiBold–Bold, wght ≈ 620, tracking −1…−2 % | title 52 → 78 px; captions ≈ 51 → 76 px; CTA keyword ≈ 80 → 120 px |
| Accent words, title box, chapter numbers, "comment" | condensed, high-contrast display serif *italic* | **DM Serif Display Italic** (closest weight and width). Instrument Serif Italic has the same skeleton but is too thin, even stroked. The original may be a commercial editorial serif (e.g. PP Editorial New) | box text ≈ 73 → 110 px |
| Terminal | monospace | JetBrains Mono / SF Mono / Menlo | 13–16 → 20–24 px |
| UI inside cards | the product's own (GitHub's system sans, etc.) | Inter / SF Pro | |

Colours, sampled from the frames:

| Token | Value | Use |
|---|---|---|
| Accent (default) | `#0083FC`, ≈ Apple system blue `#007AFF` | title box, accent words, card edges and beam, counter landing, ✓ badges, pills |
| Accent (product reel) | Higgsfield lime `#D9EC2F` | **the accent becomes the product's brand colour everywhere** (reel 4) |
| Ink | `#0B0F11` | text on the plate and on white |
| Plate | `#DEE8EF`–`#E6EBEC` + leaf shadows | the split background |
| Card fill / terminal | `#FDFDFD` / `#0F0F11` | |
| Backdrop | `#262828`–`#363636` (the blurred card) | takeovers |
| CTA keyword | yellow `#FCED51`, highlight `#FFFDDF` (reels 1–3); lime-yellow (4); green `#4BFB5B` (5) | the comment word, with a vertical gradient and a glow |
| Selection | light blue ≈ `#BDDCFF` behind ink | highlighting the sentence being said |
| Negative | red | strike lines, "Expensive" tags, failure pills, ✗ |

## 5. The card kit (all B-roll is cards)

There is no full-bleed stock footage, ever. Every visual is a card:
- **Shape:** a rounded rectangle (r ≈ 14), a 1.5–2 px accent edge, a soft accent outer glow and a faint shadow.
- **Border beam:** a bright, soft accent streak (60–100 px long) travels clockwise around the outline at about 330 px/s, so the card always looks alive.
- **Chrome:** macOS traffic lights plus a centred title for terminals ("claude — my-app"), a Safari-style URL pill for web pages ("github.com/…"), and sometimes a page counter "2/4".

| Card | Reels | What moves inside |
|---|---|---|
| Web page: GitHub repo or README, product site, App Store, G2, Reddit, X post, LinkedIn | all | the spoken sentence gets a selection sweep; a button gets a focus ring (Star 23.4k); scrolls; push to the next page |
| Terminal: the Claude Code welcome box, then typed commands | 1, 2, 3, 5 | typing; ● status lines; ✓ lines one per beat; red ✗ + strikethrough rows; pills that count (0/25 → "✓ 25 disabled") |
| Counter pill: a dark rounded rect with a big number + one line, over the dimmed card | 1, 2, 3, 5 | odometer roll; white → accent gradient + glow on landing |
| Icon grid with arrows (paid app → free alternative) | 1 | icons pop one by one |
| Price list rolling to $0 | 1 | prices roll, the total becomes "$0" |
| Flow map, wireframe phones ("screen 1 of 18") | 1 | counter, skeleton → filled, carousel |
| Stacked review cards + "✓ fix: …" pills | 1 | red highlight on the complaint, blue fix pill attaches |
| Photo from the story (the TV) | 2 | |
| Drawn TV (bezel + stand) showing a launcher | 2 | install progress → clean launcher |
| Editor timeline (V1/A1 tracks, playhead, meters) | 3 | markers drop, clips snap to them |
| Logo tiles with a red strike | 5 | the line draws in 4 frames, the tile dims |
| Map with pins + a lead counter, CSV table filling | 5 | pins pop, rows fill, column highlights |
| Social UI (post, comment typing, inbox) | 5 | typing, new messages arriving |
| Product marketing art + playing AI clips + status pills | 4 | clips play inside the cards; processing → ✓ completed |
| Cursor + click + "Copied!" tooltip | 2, 4 | |
| Chapter heading + accent box | 3, 5 | the box grows, the number fades in |

## 6. Motion, frame-measured at 30 fps

| Move | Measured |
|---|---|
| Hook title | Words fade in one every 2–3 frames (0.07–0.1 s). The accent box grows from a vertical line to full width in ~5 frames, then its text fades in left to right. The whole title is built in ≈ 0.45 s, regardless of the speech. It leaves (fades) after the first sentence |
| Card in | Fades 0 → 100 % in ~3 frames with a slight scale. Items inside pop in sequence every 2–4 frames with a short vertically blurred slide |
| Card → card (same layout) | **Push**: the old card slides out left (or up), the new one in from the right (or below), as one continuous strip. 0.3–0.4 s, ease-out, strong directional motion blur |
| Layout → layout | Hard cut, on a clause boundary |
| Chapter → takeover | The same card continues: the white fades to the dark backdrop in ~4 frames while the card glides up and grows a little (0.2–0.3 s). The title and its caption fade |
| Takeover → split | Hard cut. The card fades in over 3 frames in its split slot, then its content zooms out to make room for the next element |
| Caption word | Appears at its spoken onset (±0.1 s): opacity 0 → 1 over ~3 frames (grey halfway), some words softly blurred as they come in. A phrase is 1–4 words, and the whole phrase is replaced by the next: no scrolling, no karaoke colour |
| Accent word | About one per phrase: the noun or verb that carries the idea (clone, Replica, reverse engineering, install, any app, reviews, fix, rebuilding, branding, yours). Serif italic in the accent colour |
| Negative word ("ads", "suck", "remove") | An RGB-split glitch flicker for 3–4 frames, then plain |
| Selection sweep | A light-blue box sweeps left to right at ≈ 140 chars/s (one line in ~0.23 s), in time with the words |
| Counter | The card dims ~40 % and the pill fades in. Linear count, then ease-out: in reel 2 it runs 0 → 16,000 in ~0.5 s (the spoken figure), then eases to 23,400 by 0.93 s. On landing it goes white → accent gradient + glow over 3 frames |
| Strike | A red line draws across the logo in ~4 frames; the logo desaturates and dims as the next one pops in |
| Cursor | A macOS arrow glides ~0.35 s to the button, a click ring shows, then the tooltip ("Copied!") appears |
| Ring / focus | A rounded accent outline appears around the word or button being named |
| Close-up punch | Hard cut, static crop; the caption may start 1 frame before the cut |
| CTA | On the word "comment", "comment" appears in serif italic (white → grey gradient). The keyword lands 0.2–0.45 s later just under it: bold sans, yellow gradient top to bottom, soft glow, from ~1.15× to 1.0 in ~4 frames. It holds to the end |
| Speaker | Plain jump cuts (the head jumps), sometimes with a small scale change. The footage itself never animates |

## 7. Sound

| | |
|---|---|
| Master | Loud: peaks −0.5…−0.9 dBFS, voice RMS ≈ −17 dBFS |
| Voice | Close dynamic mic, compressed and EQ'd, no room tone, every pause removed |
| Music | Always on, from 0:00 to a short fade at the end, ~15–20 dB under the voice, no ducking. The genre changes per reel: lo-fi/chillhop ~88 BPM (3, 5), ambient electronic ~115 BPM (1, 2), trap ~135 BPM (4). **Measured:** the quietest 20 % of frames still sit at ≈ −28 dBFS with bass under 150 Hz and stereo side energy, i.e. a bed |
| SFX | 14–26 per reel. A soft, airy whoosh on most card entrances and pushes (the side channel shows a noise swell exactly on the cuts). Literal sounds for literal actions: keyboard on typing, click on a cursor click, marker squeak on highlights (1), cash register on "$0" (1), dings on ✓ (1), ticks on counters (5), small pops on UI items (5). All quieter than the voice |

**Confidence:** the music bed and the whooshes on cuts are measured. The other sound types and their times come from Gemini listening (±0.5 s) and are only partly confirmed, because the 62 kb/s HE-AAC smears the stereo.

## 8. Where everything came from, and how we get ours

| Material | Their source (as far as the frames show) | How we get it |
|---|---|---|
| Speaker footage | One locked-off camera at eye level, a plain wall, a dynamic mic on an arm in frame. Probably shot 4K, since the ×1.65 close-ups stay sharp | The user's clips. **Our 1080×1920 footage only allows ~×1.3–1.5 punch-ins before it goes soft**, so shoot 4K (2160×3840) if the tight close-ups matter |
| The person matte (pop-out) | An AI cut-out: CapCut "Remove background", Premiere/AE Roto Brush, Resolve Magic Mask, or code | In the venv: a video matting model (RobustVideoMatting via torch, weights downloaded once; or MediaPipe/rembg per frame), or AE Roto Brush 3 (AE 2026 is installed). Only the head region above the window edge is ever used |
| Plate | A stock "white paper/plaster + palm-leaf shadow" overlay | Make it: a paper texture + a blurred leaf-silhouette shadow, or build it from the user's own leaf-shadow wall, lightened and blurred (it already has the gobo shadows) |
| Real web pages (GitHub, product sites, App Store, G2, Reddit, X, LinkedIn, Openverse, OpenSEO, Higgsfield) | Screenshots of the real pages, cropped and re-laid out large so they read on a phone | The user takes 2× screenshots (full-page: browser devtools "Capture full size screenshot"), or we rebuild the page as vectors with the real text (our usual way) and show it inside our browser-window component |
| Photos from the story | The original viral post (the TV photos) | Download from the post and credit it |
| Product art + sample videos | The product's site, press kit or sponsor (reel 4) | The product's site or press kit |
| App icons and logos | Official icons | The user downloads them (Flaticon, official press kits, macosicons.com) |
| Terminals, flow maps, checklists, counters, pipelines, CSVs, wireframes | **Built from scratch** to act out the steps; the content is illustrative ("Scrape gyms in Miami…"). The look plus reel 3 ("make a launch film … in Remotion") point to code-built motion graphics: React/Remotion-style components (Safari mockup, terminal, number ticker, border beam, blur-in text) | We build them in Skia in `render.py`, as every clip so far. Reuse: rea6 terminal + progress, rea4 browser window + page flips, rea2 phone, rea6 / 4.1 counters, argon1 cursor + ripple + Material card, rea4 / rea6 ✓ stamp, rea4 skeleton → scan reveal |
| Captions | Auto word timings (whisper-type) + picked accent words | Uzbek: Gemini text + `align_mms.py` → word times. A caption renderer reads `transcript.txt`, with an accent-word list and a glitch-word list |
| Music | A library bed, genre picked per topic | The user adds their own (as before) |
| SFX | Library whooshes, clicks, typing, dings. Reel 3 itself promotes Openverse / RealSFX / Earshot for this | Our numpy synths (pop, tick, click, swish, blip) or a library pack, depending on the density the user wants (§10) |

## 9. How we'd build it in our pipeline

- **Output:** 1080×1920, 29.97 fps (match the user's clips), our usual x264 settings, voice + sfx muxed after; the user adds music.
- **New job:** `_work/<reel>/` with `prep.py` (matte, plate, screenshots → assets), `render.py`, `sfx.py`, `align_mms.py`, `transcribe_gemini.py`. `render.py` keeps our rule: each frame is a pure function of `t`, the timeline is constants on words, and there's a `MOVES` list for motion blur.
- **Components to write once and reuse for the whole series:**
  - `split_layer(t)`: the plate, the window clip of the footage (rounded rect, 86 % width, top at 70 %), and the matte pop-out above the window edge
  - `closeup(t, k)`: crop ×k about the face
  - `card(img, rect, accent, beam_phase)`: rounded rect, accent edge, glow, border beam, chrome (traffic lights / URL pill / terminal title)
  - `push(a, b, dir, p)`: the continuous strip push, using our `blur_samples`
  - `backdrop(card_img)`: ×3.5 scale, blur, ×0.25 brightness, vignette
  - `captions(t)`: a phrase builder from word times (break at punctuation or a pause, max 3–4 words), a per-word fade of 0.1 s, the accent italic, the glitch
  - `counter(t)`, `sweep(t)`, `strike(t)`, `cursor(t)`, `ring(t)`, `chapter(t, n)`, `cta(t, word)`
- **Fonts:** Inter (OFL, fontsource/Google) + DM Serif Display Italic (OFL). Downloaded copies are in `_work/reels_ref/fonts/`. **Check the serif for the Uzbek ʻ (U+02BB) and oʻ/gʻ before use**, or keep accent words free of them.

## 10. Where this differs from our house rules (decide with the user first)

| Reference does | House rule (`STYLE.md`) | Proposal |
|---|---|---|
| Glow on the CTA keyword, the counter landings and the card edges (border beam) | no glow, ever, unless the user asks | Ask. The glow and beam are a big part of this look, and the user asked for "this type of montage" |
| 14–26 SFX per reel, a whoosh on almost every card | 2–13 tiny sounds, arrivals only | Ask: copy the density (quiet whooshes on every push) or keep ours |
| A music bed under everything | the user adds music | Same: the user adds it |
| Inter + an editorial serif italic | Urbanist for big words, or the subject's typeface | Use Inter + the serif as this series' typeface (like Google Sans for argon) |
| The accent switches to the product's colour | borrow the subject's design language | Same rule, already ours |
| Cards are screenshots of real pages | rebuild UIs as vectors; screenshots only inside a browser or phone | Consistent: the page sits inside the card's browser chrome |
| The head breaks out of the window | the head is off-limits to overlays | Fine: here the head is in front of everything; nothing covers it |

## 11. Checklist for the first reel in this style

1. **Words:** extract audio → `transcribe_gemini.py` → `align_mms.py`.
2. **Beat map** (= the scenario): for each clause, pick split / takeover / white / close-up using the table in §2, then list the cards and what moves inside each, on which word.
3. **Assets:** list the screenshots, logos and photos needed and ask the user for them. Stand-ins (labelled cards) until they arrive.
4. **Prep:** matte the speaker and build the plate.
5. **Style frames:** one still per layout → **STOP** for the user's approval (fonts, glow yes/no, SFX density).
6. **Build:** preview sheet of ~12 times → full render → mux.
7. **After delivery:** `files/<reel>_montage_notes.md`, and add the new moves to `STYLE.md` §8.

## 12. The current recipe (what reels 1–3 taught us, as of 2026-10-28)

§1–§11 are the analysis of the references. This section is what we actually ship now, after the user's feedback on reel1 (v2), reel2 (v2 rejected, v3) and reel3. Where it conflicts with anything above, **this section wins**. The per-rule history is in `STYLE.md` §7 (reels rows) and the notes `files/reel1–3_montage_notes.md`.

### Workflow

1. **Check for parallel sessions:** run `ListAgents` and look at `_work/reel*` timestamps. The user runs one session per reel, and those sessions write new standing rules into `STYLE.md` **while you work**. Re-read the reels rows in `STYLE.md` §7 before the full render. reel3's first full render had to be stopped and redone because reel2 v3 changed the hook and banner rules mid-job.
2. **Words:** Gemini → `align_mms.py`. If Gemini fails (credits), use the whisper large-v3 fallback in `CLAUDE.md`, and ask the user to confirm the words you're unsure of.
3. **Matte:** `prep.py matte` (RVM ONNX, ~160 s for 46 s). Set `OX_SPLIT = 540 − median head cx` from `head.json` (reel1 554, reel3 561).
4. **The stop:**
   - The ideas go first: a beat table (time · words · layout · card + motion on the word · sound) in `_work/<reel>/motion_scenario.md`.
   - Then a short numbered "what I need" list: uncertain words, names/versions, handles, screenshots or rebuilds, the mascot.
   - The user answers in a few words ("okay", "u can put wizard"). Treat everything else in the plan as approved.
5. **Previews** in three passes:
   - ~24 times across the reel for layout
   - a second sheet only on motion moments (pushes, glides, pops, sparks)
   - full-resolution crops of the cards to read the type
   Fix overlaps (labels on arcs, stamps over text, content spilling out of growing boxes) before the full render.
6. **Render and deliver:**
   - `render.py full` takes ~11–12 min for 46 s
   - mux to `output/REELS/reel<n>_montage.mp4` + `_no-sfx`
   - verify the frame count and the peak (~−1.3 dB)
7. **Write it down:**
   - `files/reel<n>_montage_notes.md`
   - new moves in `STYLE.md` §8, any new rule in §7
   - the `INDEX.md` rows
   - the reels memory

### Layout rules (current)

| Rule | Since |
|---|---|
| **The hook is the reference split:**<br>• the title in ink on the plate (baseline 300, accent box top 322)<br>• the hook card at y 480–950, caption at 1045<br>• him in the rounded window with the head popping out<br>A hard cut to his full video for the next beat ("save the video", or the emotional repeat) | reel2 v3 (replaced reel1 v2's full-video hook) |
| His footage at **1:1** in the window. Never a tight crop: "close-up" beats are his full shot | reel1 v2 |
| **Instagram crops the frame:**<br>• nothing important in the top ~190 px or at the bottom<br>• banners and chips go **on top at y 196, ~840 wide, ≤ 150 tall**, so they stay above his hair (top ≈ 355–400)<br>• they drop in from above | reel2 v3, reel3 |
| On his full shot: **one compact caption just under the chin** (y ≈ 1000, dark halo). The emotional line and the CTA are a white serif word + one yellow glowing slam word under the chin. Nothing else on his body; extras go on the wall beside his head | reel1 v2, reel2 v3, reel3 |
| Chapter blocks and takeover cards are **centred** (the takeover centre is at y 900) | reel1 v2 |

### Look rules (current)

- **Captions:** Inter Display **Bold** with **DM Serif Display Italic** accent words (hairline stroke), and the plain word fade. **No outlined or ExtraBold "AI" words**: tried in reel2 v2 and rejected ("some kind of shit AI").
- **Accent = the product's colour:**
  - reel1: blue `#0083FC`
  - reel2: OmniRoute coral `#E54D5E`
  - reel3: Claude orange `#D97757`
- **Glow is allowed in reels only:** the CTA word, card edges + border beam, and accent words on dark.
- **Product cards "not AI slop":**
  - the product's own paper, ink and type (reel3: claude.ai cream `#FAF9F5`, ink `#141413`, Source Serif 4 for names)
  - flat segmented meters and charts
  - no emoji, no gradients inside cards
- **One card design per list item:** when the reel compares N things, the same card with the same fields for each lets viewers compare at a glance (reel3's model card).
- **The user's accounts:**
  - "my Telegram" = his real channel (`creatives/telegram-channel.png`)
  - Instagram = **@xondamir.ai**
  - both use the avatar `tg_avatar.png`
- **Mascots** are the Claude critters (`emojis/claude-mascot1–4.png`), and only when the user wants one (reel2 removed it, reel3 picked the wizard):
  - for "save the video": the laptop critter with a cursor on 🔖, or the wizard with a wand spark
  - the wizard's wand tip sits at (0.899, 0.354) of the sprite
  - mirror it with `scale(-1, 1)` and flip the rotation sign so the wand points left

### Timing and craft

- Cuts land 2 frames before the clause. **A caption never crosses a cut.** Plan the phrases so a chapter's caption doesn't start a phrase the next cut cuts off (reel3: "har" alone → "Sonnet modeli har kuni").
- **Moves:**
  - card pushes 0.32 s with 12 blur samples
  - chapter → takeover glide 0.30 s
  - pops 0.24–0.26 s ease-out-back
  - stamps 1.7 → 1 in 0.13 s with a card dip
- **Sound:** aim for **~35–45 sounds per 45 s**. The first pass always overshoots (reel1 53, reel3 59), so trim before showing: drop sounds stacked within 0.1 s of each other, typing under short text, and per-item ticks when one tick-run covers them.
- **Growing containers clip their content** (reel3's thinking box).
- **Type sizes:** keep base-unit text ≥ 21 px on 846-wide cards. Takeovers scale ×1.06 and the split ×1.0, so smaller text won't read on a phone.

### Code

- **reel1** is the kit, **reel2** added sounds (ticks, kaching, thump, error, notify).
- **reel3's `render.py` is generated** by `assemble.py`: reel1's kit is pulled **by line range** from `_work/reel1/render.py` and patched (asserted).
  - This breaks if reel1's file is edited.
  - For reel4, start from a copy of **reel3's assembled `render.py`** (self-contained), not from `assemble.py`.
- **reel4's `render.py`** (2026-11-03) is self-contained and runs on Windows. It adds vector app logos, Safari / GitHub chrome, phones with skeleton → filled screens, one push helper for split and takeover cards (`draw_pushed`), and frame-range chunks for parallel renders (`full OUT f0 f1`). For a new reel on this machine, copy it rather than reel3's file.
- **Chunks and stills must seek frame-exactly.** `-ss (f0 − 0.5)/FPS` sometimes returns the frame before. Cut chunks with `trim=start_frame=…:end_frame=…,setpts=PTS-STARTPTS`. For stills, use a coarse `-ss` with `-copyts` + `select='between(t,…)'` (reel4's `full` / `grab`). Then check every chunk boundary against the source N−1 / N / N+1 (`files/reel4_montage_notes.md`, Build).
- **"The exact idea from reference N"** (reel4): follow its beats one for one. Map each of his clauses onto the reference's segment table in `_work/reels_ref/reel_breakdowns.md`, reuse its cards with Uzbek text and live data, and merge or split segments where his script is shorter or longer.
