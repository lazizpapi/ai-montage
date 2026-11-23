# STYLE: how our montages look and move

This is the house style as it was actually shipped in every finished clip (2026-10-04 → 2026-11-04: 36 landscape clips and 15 reels across the ten series in §2), with every piece of the user's feedback folded in. `files/STYLE_PLAYBOOK.md` and `files/MOTION_SCENES.md` describe what the two reference videos do. This file describes what we do. **Where they disagree, this file wins**, because every rule here survived the user's review.

Per-clip detail (timelines, pixel layouts, asset fixes) is in `files/<clip>_montage_notes.md`. File locations are in `INDEX.md`.

---

## 1. The style in short

- **The talking head stays the main picture.** Graphics either sit beside him (overlays in the side zones) or replace him for one sentence (a paper B-roll takeover), then hand back.
- **Every graphic lands on a spoken word.** Word times come from Gemini text plus MMS_FA forced alignment. Pops start one to three frames before the word.
- **The art is the real thing, bare and big.** That means the user's logos, emoji-style characters, Flaticon icons, real screenshots and screen recordings, and rebuilt UIs (YouTube, Telegram, macOS, terminal, browser, phone). Cut-outs get a soft drop shadow and nothing else: no tiles, no white sticker edge, no labels.
- **Motion is snappy and physical.** Elements pop with an overshoot and a small twist that settles, bob gently while they wait, and push on and off with motion blur.
- **Flat colours.** Nothing glows. There's no neon, no bloom and no purple gradient.
- **Sound is a few tiny synthesized pops and clicks**, on arrivals only. There's no music; the user adds their own.

## 2. The series

| Series | Clips | Format | Surfaces | Colour and type | Signature moves |
|---|---|---|---|---|---|
| **Old** (pixel era) | 1.1, 2.1, 3.1, 4.1 (Oct 4) | 2940×1912, 29.97 fps | overlays only | orange Claude pixel mascots, flat pixel-art office (drawn at 199×78, scaled ×6–7 nearest-neighbour), isometric diagram | mascots pop, fly, flip and drop like coins; peek from behind a logo; orbit of glass tiles; YouTube camera pull-back |
| **Telegram bot** ("1.x") | 1.1b, 1.2, 1.3, 1.4, seq01 (Oct 9) | 1920×1080, 23.976 | blue crumpled paper B-roll, white grid paper (1.2), footage | Claude orange `#d97757`, white Urbanist Black, Roboto for UI | characters pop in a row, push-off transition, process flow, ×1.25 punch-in, strike-through, chat card goes online, switch, "?" → brain |
| **clauds** | cl1–cl6, cl7.1 (Oct 9–10) | 3840×2160, 29.97 | green crumpled paper B-roll, footage | yellow `#ffd43b` Excalifont handwriting + yellow hand-drawn arrow, white Urbanist Black titles, Jev AI pink squircle | liquid-glass dock, Spotlight typing, paper takeover from below, knock-off physics, emoji pops, blurred numbered video cards, slot reels, roulette pick |
| **REA** | rea1–rea6 (Oct 19–20) | 1920×1080, 29.97 | footage (overlays in the side zones), one blue-paper takeover in rea6 | Claude orange + Duolingo green `#58CC02`, Nunito 800/900 for Duolingo things, Menlo terminal | 3D Claude slab + cartridge plug-in, floating phones playing real recordings, exploded phone, browser page flips, skeleton → scan reveal, terminal install, Duolingo-style counter, zoom dive between clips |
| **argon** (Gemini 4 Argon) | argon1, argon2 (Oct 21) | 1920×1080, 29.97 (the REA room) | footage + the Gemini app's off-white page (`#f8fafd`) as the takeover | Google's own language: **Google Sans Flex**, white + Google blue `#0b57d0`, Material 3 pills, cards and ripple, the Gemini sparkle as a vector | name lockup that flies into the page's app bar, carousel of real recordings, chips + logos flying into a comparison card, Material model picker + cursor, release timeline (argon2) |
| **REELS** (vertical, from 5 reference reels) | reel1–reel3 (Oct 27), reel4–reel7 (Nov 3, shot 4K vertical), reel8–reel15 (Nov 4, the clusag talk re-cut: captions at his shoulders, a beat every ~3 s, a silent YouTube CTA; `files/reel8_montage_notes.md`) | **1080×1920**, 29.97 | **split hook** (title on the plate + card, him in the window; reel2 v3), split (light leaf-shadow plate + his footage 1:1 in a rounded window, head popping out), takeover (card on a blurred copy of itself, centred), white chapter cards (centred), his full video for "save", the emotional line and the CTA (one caption under the chin) | accent = the product's colour (`#0083FC` default, OmniRoute coral, Claude orange), **Inter Display** Bold + **DM Serif Display Italic** accent words, UI cards with an accent edge, glow and border beam (**glow allowed**); product cards in the product's own paper/ink/type, "not AI slop" | word-by-word captions, hook title + accent box, card pushes with motion blur, chapter card gliding into a takeover, terminals that type on the words, Claude critters, banners on top at y 196, "kommentga “UCH”" / "menga OBUNA" CTA. **Current recipe: `files/REELS_reference_learnings.md` §12** |
| **art** (Art Illustration course, new speaker) | art1 (Oct 31) | 3840×2160, 29.97 | footage + the artist's grey page with a blue gouache patch; a full Procreate canvas to end | colours from the artist's sheet: drum orange `#f5a03c`, cocoa ink `#2b1c12`, coat stripes; **Caveat Brush** on orange gouache strokes | before/after on the speaker's tracked palms, pencil → painted reveal, colour bridge behind the head, rebuilt Procreate UI |
| **clvid** (Claude making videos) | 1clvid–5clvid (Nov 1) | 3840×2160, 29.97 | a **dark stage** built in code (wall, floor line, one pool of light, blind-shaped slats, fine grain; the light version was turned down) for the B-roll; cards beside his head on the footage | 9:16 video cards playing the user's real shorts (radius 60, floor reflection, hairline white edge), Claude orange, green for "free / done", red for flaws | three shorts on the stage + view counters, a card that flips to code, a bill rolling to $0, a crowd of tools thrown off, code window → browser → fix with a closing ring, the loop track that sharpens the video each lap, SKILL.md → prompt → video |
| **90sec** (the FIKR prompt method) | 90sec (Nov 3, v3) | 3840×2160, 29.97 (the clvid room, pink light) | ~68 % B-roll on **living gradients** (slow drifting blooms: light "frost" for the problem / payoff, one vivid blue for the four letter pages, a huge glass letter per page); his face with **frosted "milk" glass** cards that blur the room behind | **glassmorphism** (real backdrop blur, white tint, top-lit rim), Inter variable 500–650 in white / grey `#6E6E73`, a blue gradient for accents + one warm highlight, Lucide line icons, no emoji (`_work/90sec/glass.py`) | one prompt box that fills row by row on his words, footage ↔ window / video-call tile, FIKR on a left glass panel that opens into the page, role reel, text-cursor I, F strokes → layout, pull-back onto a map, Google bar → AI chat, soft entrances, pages drifting into each other |
| **clusag** ("Claude limit, 8 lifehacks": an 11-min video cut into 5 parts at sentence ends) | clusag1–5 (Nov 3) | 3840×2160, 29.97 (the clvid room) | claude.ai rebuilt as the B-roll page (cream `(245, 244, 237)`, collapsed rail, chat column, composer); a full chapter page per lifehack; cream cards over his face | Claude cream / ink `#141413` / orange `#D97757`, Source Serif 4 headings + Inter UI; red for "wrong / out", green ✓; no glow | tokens as coins flying into a counter (the user's favourite), the re-reading sweep, the bitten limit card, the 8-lifehack navigator, the chapter page (number big → title → the idea in motion); kits `_work/clusag4/kit.py` (part 1's code extracted, used by part 4) and `_work/clusag_kit/kit.py` (the same + coins, files, folder, cache box, chips, a chapter page; parts 2 and 5); part 3 copies part 1's code in |
| **cld** (the Claude course) | 1cld–9cld (Nov 18) | 3840×2160, 29.97 (a new blue room: white brick, lamp, orange monitor) | the clusag page and cards, unchanged (`clusag_kit` imported); ~73 % B-roll | the clusag tokens; cl1's squircle AI logos as one matched set; the user's Anthropic A\ mark | a ring of professions round Claude, the "Claude kursi" progress bar, the top-models shelf with a crown, the claude.ai agent run, a three-lane race, a ladder Claude climbs, maker → product, a release line, a chapter-style number with "?" slots held for the next clip (4 in 1cld). The whole look is written up as the `clusag-styling` skill |
| **claude-code** (the Claude Code course, `sourses/caludec/`) | 1 (Nov 23) | 3840×2160, 29.97 (a new room: grey quarter-zip, the Claude mark on a monitor, a pop-art poster) | the clusag page and cards (`clusag_kit`), ~83 % B-roll | the clusag tokens + Claude Code's dark terminal (`(38, 37, 34)`, Consolas, an orange-edged "✻ Welcome to Claude Code!"), the user's dark Chat / Code switch from their screenshot | Claude Code's mark (a dark `>_` squircle, Claude's tile as a badge), code writing itself behind Claude's cursor, the three ways with a navigator, and a separate enhanced-voice + sfx wav |

Everything since 2026-10-09 is the reference style transfer. The pixel-art look belongs to the old series only. Start new work from the newest code of the closest series: reel7 or reel15 for a reel, clusag (`_work/clusag_kit/`), 90sec or 5clvid for 16:9. Those run on Windows as they are; the REA, clauds and argon code needs the path and Skia fixes in `INDEX.md` §8 first.

Each series keeps one paper colour, one accent and one set of reused assets from its first clip to its last.

---

## 3. Look

### 3.1 Art on screen

- **Bare cut-outs**, cropped to their alpha box, with one soft drop shadow: offset y ≈ 3–3.5 % of the art's size, blur ≈ 4–4.5 %, black at 0.30–0.32 (`draw_sprite`, `draw_pop_image`). Text gets the same treatment: offset 4–10 px, blur 10–14 px, alpha 0.28–0.42 (`shadowed_string`). No outline, no glow.
- **A logo keeps its own shape** (Claude's orange rounded square, Jev's pink squircle). When a row of logos has to match, every logo goes on the same shape: the cl1 dock puts each on a 512 px superellipse squircle (`_work/cl1/prep.py`), and rea6's fan puts each on a white card.
- **Big.** These are sizes the user accepted:

| Element | Size |
|---|---|
| Logos beside the head (1080p) | 220 px = 20 % of frame height (1.3), after 162 px tiles were called too small |
| Hero prop beside the head (1080p) | 340 px Claude slab (rea1) |
| Side icons around the head (1080p) | 250–300 px, halfway between the frame edge and the face (rea6 v3) |
| Hero icon on B-roll (4K) | 640–960 px = 30–45 % of frame height (cl3, cl6, cl7.1) |
| Phones | 772 px tall at the sides (rea2, 71 %); 850 px in the centre of a B-roll (rea6, 79 %) |
| Big words and numbers | Urbanist Black 140–380 px at 1080p/4K: "ODDIY" 145 (1080p), "200x" 300 (4K), card numbers 380 (4K) |

- **Where art comes from:**
  - item icons: Flaticon PNGs the user downloads
  - emoji: Microsoft Fluent Emoji (MIT; 3D PNG, or the Color SVG for crisp 4K)
  - logos and characters: the user
  - when something is missing, ask. A code-drawn stand-in is only for generic shapes, and say it's a stand-in.
- **Borrow the subject's own design language** instead of a generic card. Examples:
  - Duolingo word-bank tiles in Nunito for "reverse engineering", after the user called a plain white card "AI slop" (rea3)
  - a Duolingo-style "70+" (rea6)
  - Telegram's quiz poll (cl6)
  - YouTube's real buttons (4.1, 1.4, cl4, rea5)

### 3.2 Surfaces

| Surface | Used in | Notes |
|---|---|---|
| Footage, with overlays | every series | the default |
| Blue crumpled paper (photo) | 1.1b, seq01, rea6 | `_work/1.1b/assets/bg_paper.png`, 2400×1350, wider than the frame so it can drift |
| Green crumpled paper (photo) | cl1, cl3, cl6, cl7.1 | `_work/cl1/assets/bg_paper.png`, 4224×2376, grain added back after the upscale |
| White grid paper | 1.2 | `#ffffff`, `#e5e5e5` lines 1.2 px, 130 px cell; the light surface for diagrams |
| White YouTube page | 4.1, cl4 | the footage becomes the player |
| Gemini page (flat `#f8fafd`) + app bar "✦ Gemini [4 Argon ▾]" | argon1, argon2 | slides up over the footage with a 90 px shadow on its leading edge; holds still (no drift: it's a UI, not paper). The app bar always holds still; argon2's timeline chart *under* it creeps 0.15 %/s and pushes in ×1.45 onto the gap |

Paper never sits dead still. It gets a slow push (0.8–1 %/s on the 4K clauds clips, 2.5 %/s in seq01) or a drift (rea6, 1.8 %/s to the left).

### 3.3 Colours

| Token | Value | Use |
|---|---|---|
| Claude orange | `#d97757` (217, 119, 87) | underlines, progress ring, "1" badge, the Claude highlight, the 1.x accent |
| Yellow | `#ffd43b` | clauds handwriting, arrows, selector ring, the "1" in "1-proyekt" |
| White | `#ffffff` | big words and numbers on paper and footage |
| Ink | `#1f2328` | text on white cards and reels |
| Green "done" | `#34c759` (iOS: seq01, rea6), `#3dae5b` (clauds picks) | online dot, ✓ stamps, correct answer |
| Duolingo green | `#58CC02`, lip `#58A700` | Duolingo-themed elements only |
| Telegram blue | `#039BE5` (logo), `#3390ec` (send, quiz), `#2a9ef1` (status) | Telegram UI |
| Google / Gemini (argon) | blue `#0b57d0`, tonal `#d3e3fd`, surface `#f0f4f9`, ink `#1f1f1f`, dots `#c4c7c5`, skeleton `#e2e7ee`, page `#f8fafd` | pills, ✓, the active dot, selected rows, chips, text on the page |
| Dimmed | 28–42 % opacity | the options that weren't picked |

**Never:** neon, bloom, glow halos, purple or magenta gradients, light leaks. **The one exception** is when the user asks for a glow ("glowing" dock icons in cl1, "it glows when I say it" in rea2). Then use a soft halo in the element's own brand colour.

### 3.4 Type

| Font | Use |
|---|---|
| Urbanist Black 900 | big words and numbers: "ODDIY", "xotirasi", "200x", "Jev AI", card numbers, reel names. White with a soft shadow |
| Urbanist ExtraBold 800 / Bold Italic | secondary words ("Bu botning"), headers and verbs (1.2) |
| Excalifont | hand-written yellow callouts (clauds) |
| Roboto | UI text: YouTube, Telegram chat, quiz |
| Nunito 800/900 | anything Duolingo-styled (rea3, rea6) |
| Menlo / SF Pro | terminal (rea6) / macOS Spotlight (cl1) |
| Google Sans Flex 500 / 700 | everything in the argon series (Google's own typeface, OFL, from fontsource; `_work/argon1/fonts/`). The answer to "the font shouldn't look like AI slop": **use the subject's real typeface** |

On-screen words are short Uzbek Latin. Text the user quotes goes on screen verbatim, slang included (cl1: "Mabu brat tomonidan", not the spoken "mana bu birodar"). Fix only obvious speech-to-text typos, and say so in the reply.

### 3.5 Rebuilt UI kit

Everything here is drawn as vectors in Skia with real fonts, never pasted screenshots (except page contents inside a browser or phone).

| Component | Clips |
|---|---|
| YouTube channel card + cursor (like, subscribe, bell) | 4.1, 1.4, cl4, rea5 |
| YouTube watch page with the footage as the player | 4.1, cl4 |
| Telegram chat card (status dot, typing, bubbles, ticks) | seq01 |
| Telegram quiz poll that answers itself | cl6 |
| iOS switch | seq01 |
| macOS liquid-glass dock (numpy blur + refraction) | cl1, cl2 |
| Spotlight bar with typing | cl1 |
| Prompt bar with a typed prompt and send | rea1 |
| Terminal: typed command, progress bar, "✓ connected" | rea6 |
| Browser window with URL pill and page flips | rea4 |
| Phone frame playing a screen recording | rea2, rea3, rea4, rea6 |
| Skeleton page → content, revealed behind a scan line | rea4, rea6 |
| Slot-machine reels | cl7.1 |
| IQ gauge (red/yellow/green semicircle) | cl6 |
| Blurred numbered 16:9 video cards | cl3, cl5 |
| Keycap tiles + arrows + typed verbs (process flow) | 1.2 (tiles only for code-drawn art, never for logos) |
| Gemini app bar, carousel of 16:9 recording cards + Material page indicator | argon1 |
| Comparison card (logos as column heads, chips as row labels, skeleton cells) | argon1 |
| Material menu / model picker: tonal selected row, "Yangi" pill, ✓ draw-on, cursor click + ripple | argon1 |
| Gemini sparkle as a vector (bitmap colours as a shader) | argon1 (`sparkle()`) |

---

## 4. Motion

### 4.1 On the word

- **Word times:** Gemini text (`gemini-3.1-pro-preview` or `gemini-3.8-flash`), then `align_mms.py`. Gemini's own times drift up to 0.7 s late, and whisper's run early. Check product names by ear: Gemini heard "Jev AI" as "DeepSeek" and "Jeff AI".
- **Pops** start 0.03–0.1 s (1–3 frames) before their word. **Clicks** land on the verb.
- **Negations wait for the verb.** Uzbek puts the verb last, so strikes and confirmations land on it (1.3: the strikes wait for "oʻtirmayman").
- **Typing and handwriting** follow the speech word by word.
- **One beat per idea**, not per word. The exception is a roll call (names, list items, numbers 1·2·3), where each name gets its own landing.
- **Leave plain stretches.** The introduction ("hi, I'm Xondamir", rea3) stays plain, as does anything the user marks "no animation at that time" (seq01). Frames with no overlay pass through as the untouched source frame.

### 4.2 Motion constants (from the code)

| Move | Values | Code |
|---|---|---|
| **Pop** | scale 0.35–0.55 → 1 with `ease_out_back` (back 1.8–2.4) over 0.22–0.36 s; opacity fades in over the first 25–30 % | `pop_scale`, `pop_state` |
| **Twist-pop** | the pop plus a rotation that settles to 0°: 25° (seq01), −16° (clauds), 6° (REA). Bigger twists read as playful, smaller as calm | `draw_pop_image` (clauds), `popped` (REA) |
| **Exit** | `ease_in_back` (2.0) shrink over 0.22 s, fading in its second half; a group leaves staggered 0.035–0.06 s | `popped(out=…)` |
| **Idle bob** | 4 px / 1.6 s (seq01, 1080p); 6 px / 2.8 s (REA); 7 px / 2.2 s (clauds, 4K). Phones float on a 9×15 px circle + 2.2° rock per 2.8 s lap, neighbours in opposite phase | `bob`, `float_dy` |
| **Hold still** | anything the viewer must read (a big phone, an end logo) stays still: the user rejected a phone that "floated and shook" (rea6) | |
| **Stamp** | scale 1.7 → 1 and −12° → 0° over 0.22 s, then a 6 % pulse; a coloured disc with a white ✓ or "1:1" | `stamp` (rea4, rea6) |
| **Word blur-in** | opacity 0 → 1, blur 12 → 0 px, scale 1.04 → 1, 0.20 s per word | `blur_word` (seq01) |
| **Typing** | 0.02–0.07 s per character, caret, slight pauses at spaces; chat UIs at the slow end so they read | seq01, cl1, rea1, rea6 |
| **Handwriting** | yellow Excalifont; a left-to-right clip reveals each word over its spoken span | `draw_hand` (cl1, cl3) |
| **Arrow draw-on** | the hand-drawn arrow PNG is placed by its tail and tip; a half-plane sweeps from tail to tip, `ease_in_out_cubic`, 0.30–0.34 s | `draw_arrow` (cl1, cl3, cl6, cl7.1) |
| **Glide / slide** | `ease_in_out_cubic` or `smooth`, 0.3–0.5 s | everywhere |
| **Punch-in** | hard cut to ×1.25 on a beat word; split the scene there so motion blur never straddles the cut | 1.3, 1.4 |
| **Count-up** | 0 → 70 in 8 steps over 0.40 s, each step pulses and the landing harder (rea6); 9,999 → 10K roll (4.1, cl4) | |
| **Pick / confirm** | press dip; a green fill sweeps across (0.28 s); ✓ draws on; the others dim to ~40 % | cl6, cl7.1 |
| **Highlight one of two** | the named one scales to 1.07 with a halo, outline and pulse ring in its brand colour; the other dims to 28 % and shrinks 4 % | rea2 |
| **Camera on B-roll** | slow push 0.8–2.5 %/s; a ×1.38 zoom gliding between items (1.1b); whip-pans of 0.24–0.3 s between ideas (1.2); pull back to show the whole thing at the end | |
| **Slot reel** | at most 13 names/s (above ~15 it seems to spin backwards); each stops with `ease_out_back` 0.8 over 1.0 s, phase-shifted to land exactly on its name | cl7.1 |
| **Readable flips** | each state holds ≥ ~5 frames: 7 pages in 0.5 s read as blur, so rea4 uses 3 discrete 0.09 s slides | rea4 |
| **Physics** | knocked-off items get thrown with gravity and spin (cl2 at 4K: 2100 px/s up, 9000 px/s², 560°/s); squash on each landing; coins clipped at the wallet's pocket line | cl2, 1.1 |
| **3D** | `setPolyToPoly` homographies with a simple projection (focal 1400–3600) for slabs, flips and exploded layers. Settle to a gentle pose: a 30° rotation that stayed crooked was rejected (rea1) | rea1, rea3, rea4 |

### 4.3 Motion blur

Every render averages sub-frames over a half-frame shutter (`SHUTTER = 0.5`), but only inside the windows listed in `MOVES`:

| Kind of move | Samples |
|---|---|
| pops | 4–6 |
| glides | 8–10 |
| full-frame pushes | 12–14 (a full white page carrying text: 20, argon1) |

Frames with nothing fast moving render once, and frames with no overlay are the source frame untouched.

Two cases need special handling:
- **Long zooms** need one sample per ~1.5 px of corner travel (rea5's dive uses up to 160), or the blur breaks into ghost copies.
- **Fast text** (reel names) is drawn as copies along its travel and summed, which works as a box blur. A Gaussian blur looks like a barcode.

### 4.4 Moving between footage and B-roll

| Transition | How | Clips |
|---|---|---|
| **Sideways push** | footage and paper move together in lock-step, 0.36–0.38 s, ease in-out, motion blur | 1.1b (paper out left), cl3 (footage out left), seq01 |
| **Paper takeover from below** | the paper slides up in 0.40–0.46 s (`ease_in_out_cubic`) with a soft shadow on its leading edge (150 px gradient, ~0.32 alpha at 4K). It either covers the footage (cl1, cl7.1) or pushes it up out of frame (rea6) | cl1, cl7.1, rea6 |
| **Takeover back down** | the reverse, 0.40 s | rea6 |
| **Page up + the title flies into its header** | the white page covers from below (0.46 s); the title on the wall glides and shrinks into the page's app bar. Each word turns white → ink as the page edge passes under it | argon1 |
| **Pull-back into a page** | the footage shrinks to ~80 % into a rounded player on a white YouTube page about a fixed point (`QX, QY`), then pushes back in on "boshladik" | 4.1, cl4 |
| **Zoom dive between clips** | on a locked-off shot, zoom into a soft-focus spot (log zoom k^3.5, to ×32) at the end of one clip, and pull back out of it at the start of the next, with matched speeds | rea5 → rea6 |
| **Hard cut** | to the grid paper (1.2), punch-ins | 1.2, 1.3, 1.4 |

A takeover lasts one sentence (2–10 s), then hands back. Some clips are all B-roll (cl6), and some end on it because the next clip continues (cl3, cl7.1, seq01).

### 4.5 Continuity across clips

The user edits a series back to back, so elements carry over. Import or copy the earlier clip's draw code and assets rather than redrawing them. When a parent clip changes, re-render the clip that follows it.

- rea2's phones start rea3 exactly where they ended (`r2.pose(side, r2.END + t)`).
- cl1's dock comes back in cl2.
- cl3's cards drop in again in cl5.
- The REA cartridge and Claude slab return in rea4.
- rea5 ends deep in a zoom that rea6 starts from.
- argon1 ends on the white Gemini page with the sparkle; argon2 opens by pulling that page down.

---

## 5. Layout

- **The speaker is centred, and his head plus its sway is off-limits** to overlays; only a full takeover covers him. Each notes file measures that clip's zones. Typical values:
  - 1080p: head x ≈ 600–1240, top y 50–90
  - 4K: head x ≈ 1440–2340, y 160–1200
- **Overlays go left and right of the head**, above the shoulders. Low centre, over the chest and desk, is fine for cards and bars: the YouTube card, cl5's cards below the chin, rea6's end icon centred below the chin.
- **Put objects where his hands or eyes go.** In rea1 the chip appears on the desk between his hands. In cl5, card 1 lands under his raised fingers and leaves them visible.
- **Use the room.** The user wants objects bigger and closer to him, but not hugging the face (rea6 v3 settled halfway between the frame edges and the head). Avoid symmetric, edge-hugging layouts.
- **Check what's behind.** White reads on the dark palm and the brick; the light blinds need dark or brand colours; a halo needs boosting over the bright lamp (rea2).
- **A zoom can make room.** rea1 zooms 1.00 → 1.15 about the top-right corner to free the right side.

---

## 6. Sound

The synths live in `_work/rea4/sfx.py` (and its copies). Each `sfx.py` reads its times from `render.SFX`.

| Sound | Recipe | Use |
|---|---|---|
| pop | sine falling 900 → 380 Hz, 70 ms, fast decay | something pops in |
| tick | glassy 1.9 kHz + 3.8 kHz partial, 45 ms | a card lands, a ✓, a pick |
| click | mouse click (4.1's) | like, subscribe, send |
| clunk | low knock 165 → 110 Hz + a tiny click, 80 ms | a plug-in, a reel locking, layers slamming together |
| swish | band-passed noise, 150 ms, cut off with no tail | paper takeover, push, rocket |
| blip | two notes | "online", a deploy landing |
| thud, coin clink, switch click, pen scratch | short one-offs | cl2, seq01, 1.3 |

- **Count:** 2–13 sounds per clip, on arrivals only. Never on every movement, and none while reels spin.
- **Length:** each under ~0.15 s, with no tail. Synthesized in numpy and mixed with `amix normalize=0`; the voice is never ducked.
- **Levels:** the voice peaks around −1.5 dB in the current series (−2.5 in rea6, −7.5 in the old 2940 px clips). Default peaks:
  - pops and ticks: −26 to −30 dB
  - clicks: −24 to −26 dB

  The user has asked for "too loud / too many" fixes twice (2.1, 3.1) and for "a bit louder" once (rea1, +5 dB, ending at −22 to −26). So start in the default range and adjust on feedback.
- **Pan:** equal-power, toward the element's side (±0.2–0.6); the louder side keeps the peak level.

---

## 7. The user's rules (from feedback)

| Rule | From |
|---|---|
| No neon, bloom, glow or purple/magenta gradients. "AI style" in a brief means plain, not stylized | 1.1 |
| Few, tiny sounds; start quieter than seems right | 2.1, 3.1 |
| No white tile or keycap around logos and icons; make them bigger; items come from Flaticon | 1.3 |
| No white sticker edge and no text label under characters | 1.1b |
| Follow a dictated layout literally (one row, not a diagonal; the money at the bottom with lines drawn down to it) | 1.1b |
| Quoted on-screen text is verbatim, slang included | cl1 |
| A generic white card with header labels "looks like AI slop": use the subject's own design language | rea3 |
| The key object must be big and stay on screen at least ~1 s so it reads | rea1 |
| Things to read stay still: no float, no shake | rea6 |
| Texting UIs need time: type, send, ~0.5 s of typing dots, then the reply | seq01 |
| No animation where they say so (intro, pauses) | seq01, rea3 |
| 3D or tilted things settle back upright | rea1 |
| Use the user's real channel, recordings and assets when they exist; stand-ins only until they arrive | rea2, rea5 |
| When they want just him at the end, push back to the footage (no YouTube page) | 1.1b |
| When the user asks for ideas, offer 3–6 concepts with a recommendation (`motion_ideas.md`), then build the one they pick | rea4, rea5 |
| "The font shouldn't look like AI slop" + "colours like the product": use the product's real typeface and UI tokens (Google Sans Flex + Material blue for Gemini) | argon1 |
| Missing recordings don't block the build: animate with labelled placeholder cards, and swap the real files in later through `prep.py` | argon1 |
| "Make it better" means review my own cut and fix what's weak, then list each change. Pick emoji that read at a glance and fit the palette: the user flagged Fluent's lavender ☕ and 🥤 replaced it | argon1 |
| When the user gives a time and the frames disagree, trust the frames and the words, and say so: "9–10 s" for the before/after gesture was really 16–17 s | art1 |
| Ask for assets in plain words and only for what's needed: a list of optional extras got "i dont get what u want". Build from what's there and name what was substituted | art1 |
| Don't use the real monitor behind him: no screen replacement, no zoom into it | 2clvid |
| A "boring" stretch usually means one object held while the sentence runs on: give each clause its own change, and carry objects across the gap instead of letting them leave | 2clvid |
| **REELS series only:** keep the reference's glow (CTA keyword, card edges + border beam, counter landings, accent words on dark). Everywhere else the no-glow rule stands | reel1 |
| **REELS series only:** match the reference's sound density: a soft whoosh on every layout change and card push, typing under typed text, one landing sound per named item, a ding on each result (~34 sounds in 45 s, all well under the voice) | reel1 |
| In reels, use the user's real channel for "my Telegram / my channel" (`creatives/telegram-channel.png`), rebuilt in that app's own theme; plugin/product pages may stay rebuilt cards when the user says "rebuilt" | reel1 |
| **Reels: don't frame him close.** The split window shows his footage at 1:1 (his own framing); "close-up" beats use his **full shot**, never a tight crop ("my head is very big", "show me whole") | reel1 v2 |
| **Reels: the intro plays on his own video.** No plate, window or head cut-out in the hook; the title and cards overlay his full footage (title at the top, cards low over the chest) | reel1 v2 (**superseded by reel2 v3: the hook is the reference split**) |
| **Captions on his full shot sit below the neck** (y ≈ 1000 at 1080×1920, on the chest), never just under the chin; light text gets a soft dark halo so it reads on a light shirt | reel1 v2 |
| **Reels (reel2 v3): keep the serif-italic accent words and the plain caption style.** No heavy ExtraBold / dark-outlined "AI" words (tried in reel2 v2, rejected). On his face shots, **one compact caption just under the chin** (≈ 0.2 face-heights below it, y ≈ 1000), as in the reference, and nothing else piled onto his body | reel2 v3 |
| **Reels hook = the reference split layout** (title + card on the plate, him in the rounded window with the head popping out); the user picked it over a full-video hook in reel2 v3. Hard cut to his full face for the emotional repeat | reel2 v3 |
| **Reels: Instagram crops the edges.** Keep titles and banners out of the top ~190 px and off the bottom; DM / notification banners sit **on top, lowered** (y ≈ 196) and **narrow** (~840 wide), never full width, never at the bottom | reel2 v3 |
| Reel text a bit bolder: Inter Display **Bold** for captions, titles and headings; the one-weight serif gets a hairline stroke | reel1 v2 |
| Keep the animation in the middle: chapter blocks and takeover cards are **centred vertically**, not parked in the top half | reel1 v2 |
| "Save the video" = his video dressed as an Instagram Reel; a mascot (the Claude critters in `emojis/claude-mascot*.png`) comes in and the cursor clicks 🔖. When asked for ideas, list concepts in `motion_ideas.md` and build the one that matches the brief | reel1 v2 |
| **Reels: product cards "but not AI slop".** Take the product's own paper, ink and type (Claude: cream `#FAF9F5`, ink `#141413`, an upright editorial serif, Source Serif 4, for names); meters and charts flat and segmented; no emoji, no gradients inside the cards. The series frame (accent edge, glow, beam) stays | reel3 |
| **Reels from a landscape talk** (clusag → reel8–15): pre-cut a full-height strip of the 4K, frame his head per shot, and scale the split window per shot so his head stays one size (his zoom cuts change it 12 %); his full shot stays 1:1. Layout cuts sit on his jump cuts and our joints | reel8 |
| **Reels from the YouTube talk: full-shot captions at his shoulders** ("the text is on my lips … the bottom of my chin, or my shoulders"), placed per shot (hair top + 1.62 × head width), the slam words under that | reel8 v2 |
| **Reels: no "slow vibe".** A beat every ~3 s (never one card for 5+ s), pushes and 3 % punches on the stressed words, a slow push-in while a card holds, real words in the UI (no skeleton bars as the content), tokens/cost as coins that fly and get counted, one concrete example carried from the hook to the payoff | reel8 v2 |
| **Clusag reels end on a silent CTA** (2.5 s after his last word, no voice): the YouTube logo pops, marker doodles, "Toʻliq video uchun" + "*comment* +", an arrow drawn to Instagram's comment button | reel8 v2 |
| **Reels: "the exact idea from reference N"** means its beats one for one: the same layout per clause, the same cards rebuilt in our kit with Uzbek text, and real data for real products (repo stars, forks and description from the GitHub API). The reference's own words become our accent words. A bare "+" stays the comment keyword (no quotes) | reel4 |
| "B-roll **like you draw stuff**" means modern motion design built in code, not hand-drawn art. A sketchbook look (wobbly ink, marker fills, a speech-bubble mascot in costumes) was stopped as "kids' content … it has to be cool, modern". No mascots or doodles unless asked by name | 90sec |
| When the look is open, render **one moment in 2–3 modern looks** and let the user pick before building. For 90sec they took "B or C, not the dark one" (light stage + colour pages); a near-black keynote stage lost | 90sec |
| **Flat bright colours + heavy black type read "childish / kid style"** (90sec v2: coral / amber / teal / blue pages, white cards, Inter Display ExtraBold, Fluent emoji). What they asked for instead: **glassmorphism, gradient backgrounds (never a plain white page), grey type**, drawn icons instead of emoji, and four letter colours that don't read as the Google logo. Keep one colour world with one warm highlight; keep warm blooms off blue (they mix to lavender) | 90sec |
| **Motion must be smooth and continuous**, not "fast and slow, fast and slow": one soft entrance (fade + rise + slight scale, ease-out 0.6–0.8 s, no overshoot, no twist), moves on sine in-out, everything floating a little, pages drifting into each other, his video opening from / shrinking to a window rather than hard cuts. The overshoot pops of earlier series don't suit this kind of piece | 90sec |
| **"B-roll has to be B-roll"**: a chapter opening ("birinchi lifehack…") is a full page, never a card beside his head: the number lands big, then the title, then the idea in motion. For every chapter, not only the first ("not 1-lifehack but all the lifehack ideas") | clusag1 |
| The user's favourite move: the abstract thing made literal and counted ("the words actually being the coins and then you count them … insane"): tokens as coins that fly into a counter. Give the other B-rolls that vibe, and prefer full pages to cards on his face | clusag1 |
| Four sessions rendering 4K at once ran the 16-thread PC out of memory (2026-11-03 23:43): full renders of a series go through one queue (`_work/render_queue.py`: READY → 4 chunks → RENDERED), previews stay local | clusag |
| **The Claude plans are Free · Pro · Max · Ultra**, and when he says the prices come later, **plan cards show "$ ?", no prices** ("no nither of them shold show price"; 3cld v2 added Ultra and kept every card unpriced). Ask before printing prices in a clip that doesn't say them | 3cld v2 |
| **A take with no jump cut**: run one long B-roll (pushes between scenes) rather than coming back to his face for a second or two; a face return goes in his longest pause before a new sentence, found from the RMS envelope (50 ms steps), not scdet; if there's no good pause, hold the last page to the end. 88–91 % B-roll is fine then | 2cld, 3cld, 4cld, 6cld, 8cld |
| **When a neighbour clip ends on a held page, open on that page**: render the neighbour's last frame with its own `render.py` and cut it into sprites, so the cut is invisible (5cld's first frame matched 4cld's last but 53 corner pixels). Re-run that step if the neighbour changes | 5cld |
| **`push_scenes` needs a page fill under it**: draw the page (`page(c)` or a `PAGE` rect) before `push_scenes` in `scene()`. Without it the strip between the two sliding scenes shows stale pixels, black on a render chunk's first frame (8cld v1, frames 406–409) and a dark band on preview stills | 8cld v2, 7cld, 9cld |
| **When the user sends a screenshot of the real product page**, rebuild that page's own design (glyphs, wording, price format, dark mode if that's what it shows) and translate its lines into Uzbek, keeping only what he talks about: claude.ai incognito (2cld), Claude's Whiteboard tile (6cld), the plans page (9cld) | 2cld, 6cld, 9cld |
| **Claude's hands vs yours:** when Claude works the computer, its cursor is the arrow in Claude orange with a "Claude" name tag, and an orange frame round the screen + "Claude boshqaryapti" says who's driving; the speaker's or viewer's own clicks use the plain black cursor | 1.1cc |
| **Many clips at once, one session each**: renders go one by one through `_work/cld_queue.py` (READY → RENDERED → the session delivers and writes DELIVERED), GPU steps through `_work/cld_heavy.py`; once the user says "run renders automatically one by one", sessions queue after their own full-size check instead of stopping for the preview. A clip the user puts on hold gets its READY renamed (`READY.held`) | 2cld–9cld |
| **A separate enhanced voice** (1ccd: "this is the audio for that montage … make for this separate audio file with the exact sfx"): deliver the user's cleaned voice + the same sfx as one wav on the video's clock. Measure its offset to the source's own audio by cross-correlation at several points (1ccd's mp3: 1235 samples = 25.7 ms late, no drift), drop / pad it to the video's sample count, and lower the sfx by the voice RMS ratio so the balance matches the montage; give the sfx alone too (`_work/1ccd/deliver.py`) | 1ccd |
| **"Improving, not just changing"** (5ccd's brief: "drawing and then like animations, a bit improving, not just changing but improving"): the answer tried on 5ccd keeps the clusag look and raises the craft: objects built in layers instead of line icons in tiles (a folder that really opens, paper sheets with real contents, an app assembling), warm two-part shadows that spread as a thing lifts, the product's own control (the app's dark picker), critically damped springs instead of fixed eases, one camera instead of pushes, things coming out of and going into other things, text rising from its baseline, a slow drift so a hold never freezes. Then, while it was building: **"everything has to be better … more natural, more motion animation style … not like AI slop type"** and "update the skill too": this craft is the default of `clusag-styling` (§6 of the skill). v2 of 5ccd removed what was left of the old way: real words on the sheets and in the app in place of grey skeleton bars, drawn glyphs in place of Lucide icons in tiles, bigger heroes. The user's verdict on v2: **"cool cool … everything cool nothing to change"**: it is the approved reference, and **no overshoot** stays (a settle past the mark was offered; "nothing to change") | 5ccd |
| **The user's own accounts are shown with their real pictures and numbers**, from screenshots they send (Instagram header, Telegram chat row, `creatives/yt-subs-section.png` for anything YouTube). Never crop an avatar out of the footage: "dont use my cute pout pic use these" | cldinst1 v2 |
| **Don't leave him on screen with nothing.** On face-only stretches add a caption (one emphasised phrase, words on their times) or one small object beside the head: "sometimes just add captions when there is not animation, or just a bit animation into my face" | cldinst1 v2 |
| **sam-styling at this user's pace is slower than the skill's measured frames.** 7-frame pops and a 13-frame page arrival read as "kind of fast … not giving transition smooth". Use 0.5 s arrivals with a soft ease-out (start 0.1 s before the word), face ↔ page over about 1 s (blur 9 frames, cross-fade 8, content 20; back 10 / 8 / 18), moves inside a page 0.85 s on sine in-out. Same taste as 90sec's "smooth and continuous" | cldinst1 v2 |

The user's own wording, layout and asset choices beat my defaults. Name the defaults I took in the reply, so they can correct them.

---

## 8. Move library: what we've built and where the code is

These are grouped by what the speaker says. The list extends `INDEX.md` §4 to all series. Copy from the named `_work/` folder.

| When he says… | Move | Copy from |
|---|---|---|
| several app or AI names | liquid-glass dock: each icon magnifies on its name, "and others" lift in a wave | `cl1` D01 |
| "which is best?" / a typed question | the dock turns into a Spotlight bar and the question types | `cl1` D02 |
| introduces a person on B-roll | paper takeover + cut-out portrait + yellow handwriting + arrow | `cl1` B01 |
| a newcomer beats the incumbents | it slides into the dock and rams the icons off | `cl2` D01 |
| "N times faster / cheaper" | 🚀 + "200x"; wallet with coins dropping in | `cl2` F01–F02 |
| a list of roles or people | characters twist-pop in a row on paper; lines draw down to money | `1.1b` |
| "in this video: A, B, C" | plan pages scrolling up (cl3), or a process flow with nouns as tiles and verbs on arrows (1.2) | `cl3`, `1.2` |
| "N projects / examples" | blurred numbered 16:9 video cards, in a row on paper or dropping in over the footage | `cl3`, `cl5` |
| a project as a chain | icon → arrow → idea (IQ gauge) → arrow → product (quiz card) | `cl6` |
| "for example X, Y, Z" + it picks one | slot reels stop on each name; arrows + a roulette selector pick the winner | `cl7.1` |
| a stressed adjective ("oddiy") | ×1.25 punch-in + the big word | `1.3` B01 |
| "no X, no Y needed" | icons + red strike scribbles on the negating verb | `1.3` B02 |
| "a Claude or GPT subscription" | bare logos beside the head + plan pills; ✓ callback row | `1.3` B03 |
| like + subscribe | channel card + cursor; or the watch-page pull-back | `1.4`, `rea5`, `cl4`, `4.1` |
| it's online / it works | chat card: status goes online, type → send → typing dots → reply | `seq01` B01 |
| optional, "you can or not" | iOS switch flips on and back off | `seq01` B03 |
| "what is it? it's X" | "?" pops, then spins out as the answer object pops in its place | `seq01` B04 |
| many people message | senders pop with their bubbles | `seq01` B05 |
| plugging a technique into an AI | 3D Claude slab with a port; cartridge plugs in; progress ring | `rea1`, `rea4` |
| one prompt built an app | prompt bar types and sends; the app's pieces drop into a phone; mascot hops in and waves | `rea1` |
| "on the left… on the right…" | two floating phones playing recordings, each lit on its word | `rea2` |
| "no difference" | the phones glide together + "=" | `rea3` |
| a term + its translation | Duolingo word-bank tiles flip green | `rea3` |
| how a thing is built | exploded phone layers, then they slam back together | `rea3` |
| "any website" | browser window flipping through real sites | `rea4` |
| a one-to-one copy | skeleton copy fills in behind a scan line + "1:1" badge + ✓ | `rea4` |
| installing a tool | terminal types the command, progress bar, "✓ connected" | `rea6` |
| an app / ad | B-roll phone: skeleton → splash → screen recording | `rea6` |
| a count ("70+") | Duolingo-style counter + "+" | `rea6` |
| a list of fields or tools | card fan + free icons around the head, bounce wave, staggered exit | `rea6` |
| "download from the link below" | app icon below the chin, chevrons pulse down, the icon fills green | `rea6` |
| "let's start" at the end of an intro | zoom dive into the monitor; the next clip pulls back out | `rea5` → `rea6` |
| "finally, X is out" (a product or model launch) | name lockup on the wall: sparkle spins in, "Gemini 4" blurs in word by word, "Argon" pops big, a blue "Yangi model" pill wipes out; slow 4.5 % push-in on his face underneath | `argon1` B01 |
| "people are making X, Y, Z like this…" (examples you can show) | white page comes up, the title flies into its app bar; a carousel of the user's real screen recordings, one slide per "mana", a page indicator, an in-card push where the content is small | `argon1` B02 |
| "we'll compare A on price and speed with B and C" | lockup + "$ Narx" / "⚡ Tezlik" chips left, rival logos with name pills right; on "compare" everything flies into a comparison card low centre (logo columns, chip rows, skeleton cells) | `argon1` B03 |
| "why X and not Y? X is better / newer; I picked X" | Material model-picker card: rows flash on their names, "?" badge, X selected + "Yangi" pill, Y dims, ✓ draws on, the pill pulses on "newer", cursor click + ripple on "I picked" | `argon1` B04 |
| "grab a drink and a snack" | 🥤 and 🍿 (Fluent 3D) twist-pop either side of the head and bob | `argon1` B05 |
| "boshladik" when the next clip continues on the page | the white page covers the frame + the sparkle spins in; the next clip pulls the page down | `argon1` → `argon2` |
| "we waited; others came out; better ones are coming" | release timeline on the page: dashed slot + spinner, wait bracket ("4–5 oy"), rival bars rise inside the wait, the slot fills, ghost (dashed) bars of upcoming models rise above a reference line, push onto the gap | `argon2` B03 |
| "I don't recommend plan X" | plan card in the subject's own UI (price as spoken) + red ✗ stamp at the end of the sentence, card dims | `argon2` B04 |
| a vertical reel, any claim or instruction (REELS) | **split**: his footage in a rounded window (86 % wide, top at 68 %), his head popping out over the leaf-shadow plate via an RVM matte; the UI card above; word-by-word captions between | `reel1` (`draw_window`, `cutout`, `place`) |
| "N plugins / tools that…" (reel hook) | two-line title (ink line + accent box that grows from a line) over a terminal installing the N items, ✓ on the count word | `reel1` B01 |
| "save the video" | his own video becomes a Reel (header, ♥ 💬 ➤ 🔖 ⋯ column, avatar + name, progress bar); the laptop Claude critter hops in, a cursor slides out of its laptop and clicks 🔖 on "saqlab" (fills, ring burst, critter jumps), "Saqlandi" toast | `reel1` v2 B02 (`reels_ui`, `draw_mascot`, `reels_cursor`) |
| "the first / second / third is X" | white chapter card "Plagin / *Birinchisi*" + the item's listing card; the card then glides into a takeover on a blurred copy of itself | `reel1` B03/B06/B09 |
| the tool does A, B, C | terminal that types the command on the word, then rows landing on their names, ✓ ✓ ✓, a result pill | `reel1` B05 |
| "it learns how you work / your tone" | profile card: chips, hour bars, tone chips, a learning bar to 100 % | `reel1` B07 |
| "it rewrites / improves your skills" | SKILL.md diff: old rule struck red, + lines type in, version odometer, "↑ yaxshilandi" | `reel1` B08 |
| "it turns the codebase into data / finds what it needs" | file tree → files fly into a graph; then a red ✗ over "read all files" and a glowing path to the 2 files it needs | `reel1` B11–B12 |
| "get it free on my Telegram" | the Telegram logo pops and the app opens out of it into his channel (dark theme, real avatar/name); a new post slides up with link previews carrying the items' icons; name highlight, green "BEPUL" stamp (card dips), a cursor taps link 1 | `reel1` v2 B13 |
| "comment X and I'll send the link" (reel CTA) | close-up; "kommentga" serif italic + “X” in a yellow gradient with glow, held to the end | `reel1` B14 |
| "X is free now" (reel hook) | split hook: the title on the plate + the product's own billing card under it: every plan's price rolls to $0 and gets struck, "Siz toʻlaysiz $0 / oy" lands with a ka-ching; the repeat ("yes, free") slams the word in yellow with a 0.3 s frame shake | `reel2` B01–B02 |
| "it connects X to N models" | hub map: X node → the product's logo as a hub whose spokes grow → model icons pop, a counter pill rolls to N, then spokes reach every icon with pulses | `reel2` tk1 (`card_hub`, `omni_logo`) |
| "N billion free tokens / a big number" | a real odometer (a place turns only while the places below wrap), white → accent + glow on landing, BEPUL pill | `reel2` sp1 (`odometer`) |
| "when the limit runs out it switches to the next model" | terminal: usage bar → 100 % red + limit box, stream freezes; then a combo list with toggles: red row off, route rail slides down, next row glows and turns on; back to the same terminal, which carries on | `reel2` sp2 → tk2 → sp3 |
| "it shortens your prompts / saves tokens" | prompt card: filler words struck red one by one, then collapse while kept words glide to their new places; token count rolls down, "−75 % token" | `reel2` tk3 (`card_prompt`) |
| "comment X and I'll send you the link" (payoff) | CTA under the chin + an iOS-style Instagram DM banner from him (on top, y ≈ 196, ~840 wide) with the link, swept on "linkini" | `reel2` CTA (`draw_dm`) |
| "if you don't know which X to use…" (reel hook) | split hook: the product's own picker rebuilt (claude.ai composer + model menu); the cursor can't decide, the highlight hops between rows on the words, an orange "?" wobbles in; the menu shuts and the composer types the viewer's question | `reel3` hook (`card_picker`, `hook_cursor`) |
| "save the video" (variant) | the wizard critter rises beside the Reel's action column; wind-up, a pixel spark flies from its wand to 🔖, which fills with a ring burst | `reel3` save (`wiz_pose`, `wiz_tip`, `spark`) |
| "the first / second / third model is X" | white chapter "1-model / *Sonnet*" + **one model-card design** for every item (logo, serif name + version, role tag, Tezlik / Kuch / Narx segmented meters), so viewers compare at a glance; it glides into the takeover and can grow a row (week ✓ ripple for "every day") | `reel3` ch1–ch3 (`card_model`) |
| "it's very fast" | chat answer streams in at once on the word, with a ⚡ timer chip counting to 0.9 s; topic chips pop, then ✓ each | `reel3` sp1 (`card_chat`) |
| "check a bug in one app" | code card: the buggy line goes red with a wavy underline, an accent scan bar runs down the file, `<=` → `<` flips green, "Bag topildi: 3-qator" | `reel3` tk2 (`card_code`) |
| "but when the work gets serious…" | difficulty gauge: the task retypes bigger, the needle swings Oddiy → Jiddiy (ease-out-back) with a thump and card shake; the old option greys and strikes, the next one waits dashed | `reel3` sp2 (`card_gauge`) |
| "I recommend X" | a rubber stamp "★ TAVSIYA" slams onto the item's card at a tilt (1.7 → 1), the card dips | `reel3` ch2 (`tavsiya_stamp`) |
| "for bugs / hard problems / designs" | three pushes: errors flash red then ✓ each + "3 ta xato topildi"; a thinking block opens into numbered steps; a grey wireframe fills block by block into a finished landing page | `reel3` tk3 (`card_errs`, `card_think`, `card_design`) |
| "the strongest and most expensive" | leaderboard: bars grow on "strongest" (the winner in accent + glow, "1-oʻrin" tag), $ / $$ / $$$ pop on "expensive" with a ka-ching, ring on the winner | `reel3` tk4 (`card_board`) |
| "for big projects' architecture" | files flood the card while a counter rolls to "1 248 fayl", then fly into architecture boxes (Frontend / API / Auth / Queue / DB) whose links draw; the model tag stamps on | `reel3` sp3 (`card_arch`) |
| "I use it when I plan" | Claude Code terminal: the prompt types, "⏸ plan mode on" in teal, a numbered plan types in, the model name in the status line rings | `reel3` sp4 (`card_plan`) |
| "subscribe to me" (reel CTA) | his Instagram chip drops in on top (y 196, under Instagram's bar); the wizard pops in on the wall beside his head, mirrored, and zaps "Obuna boʻlish" → "Obunadasiz ⌄"; "*menga*" + **OBUNA** in yellow under the chin | `reel3` CTA (`ig_card`) |
| "you can clone / copy any app with X" (reel hook) | the paid apps pop with red price chips; on X a dark ✻ X pill pops and arrows draw from the apps into it; on "copy" arrows run out to dashed blueprint tiles that scan in top to bottom into the same icons, each with a ✻ badge and a green "$0" tag | `reel4` hook (`card_hook`, `logo`) |
| "so you don't pay the subscription" | white, the hook title stays: a subscriptions list whose prices roll to $0 one after another; the black total bar slams "$0" (1.35 → 1, white → accent + glow), ka-ching | `reel4` subs (`card_subs`) |
| "you need the X skill / repo" | the real GitHub repo rebuilt in Safari chrome (owner / repo, tabs with counts, Fork / Star, About, topics) with live numbers; a selection on the repo name on its word, on the About line, Star → Starred with a yellow burst + ring | `reel4` tk1 (`card_gh`, `browser_bar`, `gh_button`) |
| "it's unlike the other X you know" | push to a list: X on top in the accent ("11 ta skill"), the ordinary ones slide in grey underneath, each tagged "1 ta vazifa" and dimmed | `reel4` tk1 (`card_skl`) |
| "inside are N skills that build any app" | a black badge odometer rolls 1 → N (white → accent + glow); the N commands pop in pairs; on "build" a light runs through them in order, ✓ each | `reel4` tk2 (`card_eleven`) |
| "install it and type any app's name" | Claude Code terminal: marketplace add → install ✓ on "install"; the command types, a dim placeholder cycles app names on "some app", then the name types solid with the app's logo; "✻ Mapping every screen…" | `reel4` sp1 (`card_term`) |
| "it analyses the whole app" | flow map: the app's screens pop as mini phones, arrows draw between them, "18 ta ekran · 7 ta oqim" counts up, "✓ recon.md tayyor" | `reel4` tk3 (`card_map`, `phone`) |
| "it reads the users' reviews" | push to three browser cards stacking (App Store, G2 tags, Reddit); the complaints sweep red on the word, a ring on "Expensive", a red "3 ta muammo topildi" pill | `reel4` tk3 (`card_rev`) |
| "it copies it for you" | "replica-build · ekran N / 18" + a progress bar; phones go skeleton → filled, the carousel slides on, blue fix pills under them | `reel4` tk3 (`card_build`, `phone`, `screen_content`) |
| "change its design and make it yours" | the brand card: the name types, the swatches flip (scaleX through 0) to the new brand colour, the phone recolours, the logo pops; push to an App Store card whose developer reads "Siz" (ring on "yours") with ✓ pills | `reel4` sp2 (`card_brand`, `card_store`) |
| "this command saves your limit" (reel hook) | Claude Code card: the first letters of the command type, the rest hides behind a frosted "?" pill (shimmer, blurred letters); a segmented usage bar races amber → red, ring on "limit", drains back to green on "save", "✓ limit tejaladi". The pill bursts and the command types big on its name, with autocomplete rows | `reel6` hook → adv (`card_hook`, `tease_pill`, `card_adv`) |
| "the cheap model does easy tasks: A, B, C" | Claude Code tool calls landing on their object words (● blinking → green ✓, ⎿ result lines): a file name struck → retyped, a read bar + line count, a colour value swapping while a live button recolours | `reel6` tk1 (`card_work`, `tool_dot`, `elbow`) |
| "on a hard task it calls model Y itself" | a red "Qiyin" tag thumps onto the task (card shake); a dashed empty slot + spinner on "automatically"; Y's node slides in on its name; a pulse runs along the link on "calls", Y lights up, X dims, the status line switches | `reel6` sp1 (`card_call`, `draw_node`) |
| "it plans the database / the new feature" | plan board: tables pop and their key links draw on the words, a dashed "+ yangi" slot fills into the new table (YANGI tag), skeleton rows type into a numbered plan with ✓, "Reja tayyor" | `reel6` tk2 (`card_planb`, `table`, `draw_poly`) |
| "X works like a manager" | full shot: X's chip drops in on top (above the hair) and its tag flips to "Menejer" on the word; "xuddi" + **MENEJER** slam under the chin | `reel6` cu (`mgr_chip`, `draw_close_cu`) |
| "A for important work, B for simple work → you save" | two lanes (manager / worker); task chips fly up into their lane on the words, a ring per model name; then two segmented bars: "all on A" fills red, "with the split" stops at a third, "✓ limit tejaldi" | `reel6` tk3 (`card_lanes`, `seg_bar`) |
| "to use it: open X, type /cmd, pick Y, done" | shell `claude` → welcome box → the command types → a select menu with a ❯ highlight walking down to Y, ✓, status line "advisor: Y" + ring; a green "✓ BOʻLDI" stamp on "done" | `reel6` sp2 (`card_setup`, `stamp`) |
| "here's how you make these trending videos with X" (reel hook) | reference 7's split hook: the title + accent box flanked by two Claude critters (laptop left, wizard right, mirrored) that pop in and bob; the card under it plays **the user's own example videos**, hard-swapped inside the card on the words | `reel5` hook (`draw_critters`, `card_examples`, `clip_frame`) |
| "inside are N styles / templates" | the product's own dark gallery page (the skill's real stills, 6 × 11 grid) fills in a diagonal wave; one tile grows out of the grid per beat with its gold title band, its slot keeps a gold ring; an "N / ta video stil" odometer pill over the dimmed grid on the number | `reel5` gal (`card_gallery`, `draw_pop`, `draw_count`) |
| "pick the style you want, then describe the video" | Claude Code asks "Qaysi stilda qilamiz?" with thumbnail options; the › cursor hops on the words, ✓ on "tanlab"; the prompt types on his words and the box grows for the detail lines; enter + spinner | `reel5` ask (`card_ask`) |
| "Claude makes the video itself; with X it adds sound and voice and renders an MP4" | one project window carried across two takeovers: a 9:16 preview, a storyboard grid that pops in, lanes STORY / BOARDS / VOICE / SFX filling on their words (X's mark on voice and sfx); the playhead runs as the film plays; the storyboard pushes off for a render panel (code, frame counter, bar) and a `.mp4` file chip drops out with ✓ | `reel5` make / sound (`card_project`, `lanes`, `render_panel`, `file_icon`) |
| "connect X to Claude" | two app tiles; a cable draws on the verb and snaps in with a ring burst, "✓ Ulandi" | `reel5` conn (`card_conn`, `el_mark`) |
| "I made a full tutorial" | video-lesson card: skeleton → his own frame as the thumbnail with a title band and a play button, his avatar row, "✓ Tayyor" | `reel5` lesson (`card_lesson`) |
| "it can answer like A, B, C or other people" (reel hook) | **mentor tiles**: dashed slots; each person's cut-out (the user's photo, RVM on a still) pops into a warm tile on his name, rising, head over the tile's top edge, serif name + orange /command; grey avatars + "+ boshqalar" on "other", zapped by the wizard's spark; push to a group chat where the question types and each person replies (dots → grey skeleton lines, no invented quotes) | `reel7` hook (`mentor_tile`, `card_tiles`, `card_group`, `wand_tip`) |
| "open Claude and type /name" | the Claude spark spins in big on a blurred backdrop, claude.ai opens out of it and the spark flies into the greeting; suggestion chips pop; a "/" keycap presses, the Skills menu lists the commands with faces, highlight, the name types (other rows dim), it becomes a chip; the menu's place shows the skill switched on (toggle + topics) | `reel7` tk1 (`tk1_intro`, `card_comp`, `keycap`, `skill_panel`, `cmd_chip`) |
| "turn their books, audio, podcasts into text" | three dashed slots fill on the words (real book covers drop, an audio player with a live waveform, a YouTube tile); one scan line turns all three into TXT pages, file names pop, a word counter rolls and lands in the accent | `reel7` tk2 (`card_src`, `draw_book`, `txt_page`) |
| "give it to Claude with my prompt" (the prompt is the CTA's prize) | his prompt file slides up with two lines readable and the rest blurred under a black "🔒 kommentda" pill; on "Claude" it shrinks and flies into the composer as a file chip, the other files join, send, "✓ Boʻldi!" | `reel7` sp2 (`card_prompt`, `prompt_doc`, `attach_chip`) |
| "Claude builds the skill for you" | "Skill yaratilmoqda…" bar + % while SKILL.md types; the panel folds into the person's tile, "✓ Skill tayyor" | `reel7` tk3 (`card_build`) |
| "comment X and I'll send it" (variant) | under the chin "*kommentga*" + **X**; on top an Instagram comment bar drops in, X types, "Joylash" pulses, it leaves upward as his DM drops in with the file | `reel7` CTA (`comment_bar`, `draw_dm`) |
| "the Nth message costs M× the first" (reel hook) | claude.ai: N real messages pile in fast (numbered, auto-scroll, a count chip), the Nth lights orange on the ordinal; **push** to "Har bir xabar narxi": one coin drops for the 1st, the Nth's column pops, M coins drop on its stack while the label counts to M×, red + glow + punch on "expensive" | `reel8` v2 hook (`card_hookA`, `card_hookB`, `coin_drops`) |
| "Claude re-reads every message from the start" | zoom out from the new message to the whole thread; an orange beam ("Oʻqiyapti…") runs down, each message lights and throws a spinning coin into the token pill, which counts up | `reel8` v2 tkB (`card_threadB`, `fly_coin`, `token_pill`) |
| "and your limit goes fast" | limit card: big serif % + a 20-cell meter draining while coins leave it; ring on "limit"; a bite on each stressed word (crumbs, shake; green → amber → red), 0 %, "Limit tugadi" stamp | `reel8` v2 spC (`card_limC`) |
| "when the AI answers wrong" | Claude's reply as real text + a live preview of the result (a button in the wrong colour and label); a red ring + "Rang xato" tag on the first "wrong", the label struck + "Matn ham xato" on the second, card shake | `reel8` v2 spD (`card_result`, `mini_button`) |
| his own example lines ("No, I didn't say that…") | push to a chat where his words type into big bubbles on his own word times (no caption), each answered by a real but still-wrong reply (wavy red + ✗); three coins per message fly to the token pill, "+N xabar" in the chrome, a limit strip drains | `reel8` v2 tkF (`card_chain`, `draw_thread`) |
| "the best fix is the edit / pencil button" | white beat: a big orange pencil badge pops and wobbles with an "Edit" tooltip, the heading pops word by word, the accent box on "fix" | `reel8` v2 white (`draw_white`) |
| "press edit, change it, send again" | the first message with the pile of corrections under it; the cursor and an "Edit" ring; the split zooms ×1.32 on the pencil for the click; the message opens into an edit box, the text is rewritten, Save: **the pile flies off**, the result slides up and turns right (blue, ✓), the token pill drops | `reel8` v2 tkH → spI → tkJ (`edit_content`, `card_editZ`, `edit_cursor`) |
| "don't do A, do B instead" (cost comparison) | two columns: A's real messages pop, each throwing coins into its bill (long red bar), ✗ + dim on the "not"; B's one message rewrites, short green bar, ✓ and a "−85% token" stamp | `reel8` v2 spK → tkL (`card_cmp`) |
| the end of one part of a series | the payoff card (coins fly back into the meter, it refills, "Tejaldi") over a series strip "8 ta lifehack · 1/8": the tiles pop, tile 1 ✓, the next tile pulses with "Keyingisi: … →" | `reel8` end (`card_end`) |
| "every N messages, open a new chat" (reel hook) | messages fly in at 20/s with a count chip that turns red at the threshold, punch at the top number; push to claude.ai with its sidebar: the cursor clicks "+ New chat", the long chat slides out, a fresh one ("Xayrli kech, …") slides in, "✓ Yangi chat · 0 token" | `reel9` hook (`card_hookA/B`, `sidebar`, `count_chip`) |
| "the Nth message costs millions of tokens" | the message pops, coins rain onto piles while a big serif counter rolls to the number, red + glow + punch on "spends" | `reel9` tk1 (`card_tk1`) |
| "when the chat gets too long" | the count rolls past the threshold, the view zooms out over a very long thread while the scrollbar thumb shrinks, a red "Chat juda uzun" stamp | `reel9` tk2 (`card_thread`) |
| "ask for a summary, copy it, paste it into the new chat" | the old chat types the request; Claude's summary streams (real lines), the cursor clicks Copy ("Nusxalandi"); the summary folds into a pasted-text chip and flies into the new chat's composer; sent, Claude replies and context chips pop ✓, "⚡ Birdaniga", "Hammasini biladi" | `reel9` tk5 → tk6 → sp4 → tk7 (`card_tk6`, `chip_attach`, `card_new`) |
| a short fact on his full shot | an orange chip wobbles in on the wall beside his head ("Pro · $20", "Davom etadi"), the caption stays at his shoulders | `reel9` (`wall_chip`) |
| "90 % of people think X" (reel hook) | the % counts up while 9 of 10 people icons light up, then a thought bubble with the belief; push to the belief acted out (one message per task, each re-read); push to the expected result (meters fill green ✓), which turns grey with "?" on "deb oʻylaydi" | `reel10` hook (`card_hookA/B/C`, `person`) |
| "give all the tasks and the context at once" | a prompt builds: the title types, the task bullets pop on "all the tasks", the context line types; sent as ONE bubble ("1 ta xabar"); one read beam, a ✓ per task, "Birdan tushundi" | `reel10` sp1 → tk1 → sp2 (`prompt_box`) |
| "A vs B: cheaper and faster" | two lanes of coin stacks (4 bills vs 1, totals in red/green, "3× arzon"); push to a race where B's bar fills and a mini finished page pops while A stalls at 2/4 | `reel10` tk2 → tk2b (`card_tk2`, `card_tk2b`, `mini_page`) |
| "put everything into one prompt" | separate messages fly into one prompt box that grows, the count chip "4 → 1 ta xabar", "✓ Sigʻdi" | `reel10` tk3 (`card_tk3`) |
| "N times less re-reading" | ↻ icons spin (3 vs 1), a big number rolls 3× → 1× red → green, a "2–3× kam" stamp; then two threads where the read beam laps three times vs once | `reel10` sp3, tk4 (`reload_icon`, `mini_thread`) |
| "people upload the same file again and again" | the document (typed icon, pages, size) drops into the composer; push to a row of chats each receiving it on the words, the last chat sliding in on "new chat", "N× yuklandi" turning red | `reel11` hook (`card_hookA/B`, `doc_icon`) |
| "it re-reads the whole book" | the page streams under a read beam while a big page counter rolls 1 → N and coins fly to the token pill; "Yana 5-marta!" (shake) | `reel11` tk1 (`card_tk1`) |
| "use Projects" | the sidebar's Projects gets the cursor + ring, the Projects page opens, the project card pops; a dashed drop zone, then N file icons drop in with a count and a capacity bar | `reel11` sp1 → tk2 → tk3 (`sidebar2`, `card_tk3`) |
| "it learns them once, as a cache" | one beam over all the files, then their data (coloured chips) flies into a dark "⚡ Kesh" box whose meter fills; later the box feeds Claude with pulses while the limit meter gets a ring and doesn't move ("Limitdan ketmaydi") | `reel11` sp2 → tk4 → tk5 (`kesh_box`) |
| "one message in the morning starts the clock" | a day axis (06–18) with the sun rising behind the hour; the message types and sends; a countdown ring with a Start button that gets clicked on "start", then a session bar grows across the axis | `reel12` hook → tk1 → sp1 (`timeline`, `sun`, `session_ring`) |
| "by the time you get to work…" (time passes) | the clock runs (07:00 → 10:00) while routine chips pop on each spoken errand; a marker drops on "arrive"; then the bar splits into "oʻtdi" / "qoldi" and "N soat qoldi" rolls on the spoken numbers | `reel12` tk2 → sp2 |
| "set a cron job / an automation" | the product sidebar's item gets the cursor and a click, its page opens, the tab switches; an hour wheel rolls to each number he says; the task types and Save is clicked; a job card gets a ✓ per weekday; then 06:59 flips to 07:00, a spinner, "Bajarildi" and the session ring starting by itself | `reel12` tk4 → sp6 (`sidebar3`, `hour_wheel`, `job_card`) |
| "switch off the ones you don't use" | the settings list with toggles: a "last used" column fills, the unused rows light, then their toggles flick off one by one and a stamp lands ("6 ta oʻchirildi") | `reel13` sp1 → sp3 → sp4 (`conn_list`, `toggle`) |
| "it reads every one of them on every message" | an orbit: the product's mark in the centre, the items around it; a read beam visits each in turn while the token pill climbs; the useless ones get a "kerakmas" tag | `reel13` tk4 (`orbit_xy`, `card_tk4`) |
| "set it to level X" (effort, quality, speed) | a keyed slider with the product's level names; the thumb springs to each level on the word (a Low → Max → High sweep for "how hard it tries"); a half-circle gauge whose needle swings to "Qiyin" with a shake for "a hard task"; end on a recipe card, one row per case | `reel14` sp1 / tk3 / sp4 / end (`effort_slider`, `gauge`, `model_menu`) |
| "on some days, at some hours" / "Monday to Friday, 17 to 21" | a week × hours heat grid: the day columns light (one per beat when he lists them), a red line draws at the start hour, then the band fills red cell by cell; push to a meter that drains fast with coins flying off | `reel15` hook / tk2 / sp2 (`heat_grid`) |
| "X posted it officially" | the product's own post card (account, verified ✓, skeleton text, a small chart as its image, no invented quote) pops, and a stamp in the platform's colour lands on "official" ("Rasmiy") | `reel15` tk1 (`x_post`, `mini_grid`) |
| "it eats your limit faster than usual" | three big bites out of a segmented meter on the stressed words, coins flying off each, a shake, "Odatda / Hozir" lines and "Limit tugadi" | `reel15` tk4 (`card_tk4`) |
| "full video on YouTube" (silent CTA) | on the plate: the YouTube logo pops and bobs with marker sparks, "Toʻliq video uchun" word by word, "*comment*" + a red "+" disc pops, a marker arrow draws to Instagram's comment button, a scribble circles the "+" | `reel8` v2 CTA (`draw_cta`, `marker_path`) |
| "this X → this Y" with both hands open (before/after) | each image sits on its own tracked palm, on the word that hand moves: the photo card rises off one, the character stands on the other as a pencil drawing and gets painted in; a band of colours bridges between them over and behind the head (RVM matte) | `art1` H01 (`palm_left`, `draw_character`, `char_image`, `draw_ribbon`) |
| "we work in program X" | the logo rises from behind the real device on the desk (clipped by its edge), a rebuilt app window grows out of it, a Pencil draws | `art1` P01 (`draw_procreate`, `draw_ui`) |
| "vector and raster" | the same object twice: Bézier nodes + a pulled handle vs a real low-res render whose pixels grow in three steps | `art1` V01 (`draw_drum`, `raster_drum`) |
| "over my lessons… today lesson 1" | a sketchbook riffles through pencil studies, turns to a clean page, "1-dars" writes on | `art1` S01 (`draw_book`, `doodle`) |
| "professionally" (a craft) | paper takeover with the artist's real tools: brush tabs, a pencil circle painted into a study, swatches, the word on a gouache stroke | `art1` B01 (`draw_paper`) |
| "code made this, not a video model" | video card beside him; rival names struck on the verb; the card flips 180° and its back is Claude typing the code | `2clvid` (`draw_open_card`, `draw_code`) |
| "you only need X" | a crowd of other tools fills in around him; on "xolos" they're thrown off and X stays, then flies into its own UI's header | `2clvid` (`draw_crowd`, `draw_claude_alone`) |
| "it's fully free" | a bill comes in with the paid options at $$$; on the word its rows strike, the total lands on a green $0, and BEPUL stamps over a punch-in | `2clvid` (`draw_receipt`, `draw_stamp`) |
| "we make it with X" | empty video cards with X's spark turning in them; a scan line fills them with the real videos on the verb | `2clvid` (`draw_reels`) |
| "download the app; once it's downloaded…" | a cursor clicks the app icon on the verb, it fills green from the bottom and gets a ✓, then opens into the app window; the composer lifts out to type | `2clvid` (`draw_icon`, `draw_app`, `draw_prompt`) |
| "the more detail and rules, the better" | the prompt card grows line by line on the words, and the video beside it sharpens a step per line, fully sharp on "better" | `2clvid` (`draw_prompt`, `blur_now`, `draw_preview`) |
| "the skill writes the prompt for you, the prompt gets you the video" | SKILL.md page twist-pops beside the head and takes a stamp; a Claude composer rises under it and types itself on the words, no cursor; then a one-sentence stage: file → prompt card (rows ✓, segmented bar) → video card, the rest dims on "only" | `5clvid` (`draw_file`, `draw_prompt`) |
| "it writes the code, watches it in the browser, fixes what it doesn't like" | one B-roll: the card flips into a code window that types; whip-pan to a browser whose URL types; frames flash into a strip while a detective critter hops along; push in, red "xato" and amber "yoqmadi" boxes on the words; pull back to both windows, a wizard zaps the code green, and a ring closes between them as the video snaps right | `3clvid` (`draw_card`, `draw_browser`, `draw_mark`, `draw_ring`, `cam`) |
| "do it again and again until it's right" (looping) | a stadium track around one video card, with stations eye → pin → send; an arrow runs it and a lap counter rolls; the same video starts blurred and desaturated and sharpens each lap; repeated words ("yana" ×3) each land on a station | `4clvid` (`draw_track`, `LAPS`, `BLUR`, `draw_counter`) |
| "tell it the flaws, prompt again" | composer on the side types his own words word by word on their timings, the flaw word in red, red pins drop on the card; send, and the pins pop off as the card sharpens | `4clvid` (`draw_composer`, `draw_marks`) |
| "it eats your limit" | limit card in Claude's paper: the bar takes one bite per word (scalloped edge, crumbs), % rolling | `4clvid` (`draw_limit_card`, `draw_limit_meter`) |
| "it may or may not be enough" | same bar twice: a simple video finishes with limit left + ✓; a hard one drains it to red 0 % + ✗ and the video beside it freezes and goes grey, waiting for the fix | `4clvid` (`LEFT`, `PROG`, `frozen`) |
| "the videos you're watching got lots of views on X and Y" | three real shorts on a dark stage with a floor reflection; each platform's logo pops on its card as named; on "many" the camera pulls back, a wall of dim stills fills in behind and view counters roll and land | `1clvid` (`draw_wall`, `draw_counter`, `draw_reflection`) |
| "a higher plan gives more limit" | product + plan pill; the bar shoots across from its old width, a tick stays where the old limit was, no number unless he says one | `4clvid` (`draw_max_card`) |
| a method or acronym, spelled letter by letter | the letters slam in huge in their colours, each hops on its spoken letter and gets an empty word slot; the end card brings them back with every slot filled | `90sec` (`draw_fikr_letters`, `draw_word_slot`, `draw_end_page`) |
| "let's start from the last letter" | the others dim, an arrow sweeps to it, the camera dives into the letter's stem until its colour fills the frame and becomes that letter's page | `90sec` (`draw_fikr`) |
| a section word | the word builds from its coloured initial ("R" slams, "ol" types) big in the centre, then docks as the page header under a FIKR navigator | `90sec` (`section_title`, `navigator`) |
| "who should it be: A, B, C or D?" | a white slot window of 3D role icons spins and clunks to a stop on each name | `90sec` (`draw_reel`, `REEL_KEYS`) |
| "in my prompt I wrote '…'" | one prompt box, a row per part (dashed until filled); the row types on his words, ✓ on "yozdim"; his video as a portrait tile beside it | `90sec` (`composer`, `tile_pose`) |
| "people use AI like Google" | a rebuilt Google bar types two keywords, morphs into an AI chat box and sends; the bland reply gets a red ✗ on the verb | `90sec` (`draw_problem_chat`) |
| "your instruction doesn't say what you want" | the tiny prompt box between "what you want" and "what the AI got"; the details fly at it, bounce off and fall; the AI gets a blurred grey cup and a "?" | `90sec` (`draw_problem_why`) |
| "the more context you give, the better it understands" | context chips fill a ring around a grey 💡 that lights up on "understands" | `90sec` (`draw_bulb`) |
| "in city X I have a small Y, my customers are Z" | tight on the object; pull back onto a vector map with a city pin; the object becomes a place pin with a maps-style card; customer icons pop round it | `90sec` (`draw_kex_page`, `draw_map`) |
| instruction, "the task you give it" | the I is a giant blinking text cursor that types the word out of itself; a task card with an empty checkbox | `90sec` (`draw_isec_page`) |
| "what shape and how long the answer is" | the F's strokes peel off into a page layout; the card morphs paragraph → list → table → post on the words; a Qisqa / Oʻrta / Uzun switch folds the text | `90sec` (`f_strokes`, `f_state`, `draw_switch`) |
| "add your reference" | a reference post slides in and drops into the prompt box as a 📎 attachment chip | `90sec` (`draw_reference`) |
| "should it write, draw or build?" | ✍️ 🎨 🛠 pop round the head on the verbs, fly into a prompt pill under the chin; the next B-roll opens as a circle from the pill, which grows into the prompt box | `90sec` (`draw_tools`, `draw_iex`) |
| "and it gives you the result you want" | a cursor clicks send, the prompt shrinks aside, a rebuilt Instagram post builds, likes roll with hearts, ✓ | `90sec` (`draw_post`) |
| "you don't need the smartest model" | a "👑 Eng aqlli model ▾" picker pill struck red on "emas" | `90sec` (`draw_model`) |
| "your Nth message costs N× the first" | a Claude thread card: ten numbered messages stack, their cost bars grow in a wave, "1×", the 10th turns orange, "11× qimmat" | `clusag1` (`draw_hook`) |
| "it re-reads every message from the start" | the claude.ai thread page: an orange read line sweeps it top to bottom, each message lights as it passes, the token counter rolls | `clusag1` TK1 (`draw_thread(sweep=…)`) |
| "N words are M tokens" | the composer types the sentence, the words get numbers, then it re-splits into pastel token chunks; "4 soʻz → 6 token" | `clusag1` TK2 |
| "and that eats your limit" (variant) | coins fly from the thing into the limit card, which takes a bite (scalloped edge, crumbs) | `clusag1` TK2 (`draw_limit`) |
| "each message costs more than the last" | the staircase: bar n = n blocks, the re-read ones grey, the new one orange; the counter follows the newest bar | `clusag1` TK3 |
| "edit the message instead of sending a new one" | cursor onto the bubble, copy + ✎ appear, ring + "Edit" tooltip, click; the bubble opens into an edit box, the old text deletes, the new types, Save, "‹ 2 / 2 ›", the reply regenerates without its red line | `clusag1` TK5 (`page_tk5`) |
| "lifehack N: title" (any chapter) | the chapter page: eight navigator tiles (earlier ✓, current orange), the number lands at 1500 px and glides left, "lifehack" + the serif title, the idea animated under it | `clusag1` (`draw_chapter_page`, `anim_stack`), `_work/clusag4/kit.py` |
| "open a new chat every 20–30 messages" | a chat fills (an "N xabar" pill rolls to 30, red), the column swaps for a fresh one on "yangi chat", ✓; on the page the cursor clicks the rail's New chat | `clusag2` (`s_chats`, `s_new`) |
| "ask for a summary of the chat and paste it into a new one" | "Eski chat" (big token count, amber "yakunlanmagan"), the request types and sends, the thread folds into a Xulosa card and the counter drops; copy → paste into a fresh chat | `clusag2` (`summary_card`, `s_sum`) |
| "give every task in one prompt, not piece by piece" | the race: two lanes; the split parts each re-read the context and stack coins, the one prompt reads once, ✓, three coins | `clusag2` (`s_race`, `lane_frame`) |
| "it re-reads the context N× less" | the context sheet re-read three times with a coin stack each (↻), "2–3×", two stacks fly off on "kamaytiradi" | `clusag2` (`s_reload`) |
| "the file is kept as a cache / re-uploading it costs" | the file read top to bottom and folded into a kesh box that lights on every message; then one book dropped into four chats, each re-reading it with its own coin stack | `clusag2` (`s_kesh`, `s_four`) |
| "upload the files to a Project once" | a claude.ai Project: 20 files drop into Project knowledge, "1 marta oʻqildi", folded into "kesh · 20 fayl"; the prompts draw from the cache, the limit gets a green ring | `clusag2` (`s_project`) |
| "say hi in the morning so the 5-hour window starts early" | an analog clock sweeps to 07:00 with the sun rising behind it; "Salom!" types and sends; the window bar starts at 07:00 | `clusag3` (`analog_clock`, `b1_salom`, `b1_timeline`) |
| "you start at 10, eat it in 2–3 hours, then wait" | the 10–15 window opens, coins eaten 10 → 12:30, red "Limit tugadi", the rest hatched, "2 soat kutish", a "?" | `clusag3` (`page_b2`) |
| "set a cron job under Automation" | a Claude-styled settings window: Automation clicked, the Cron jobs tab, an hour wheel rolls to the spoken hour, ✓ | `clusag3` (`b4_setup`, `b4_fire`) |
| "connectors stay on and eat tokens: turn them off" | the composer's + → Connectors list with the real logos and switches; a light runs down the switches on "yoniq"; they flip off, the struck count becomes a small green one, "Tejaldi" | `clusag3` (`conn_list`, `toggle`, `page_b6`) |
| "people use the big model even for simple jobs" | a task card → Opus and Fable chips; coins pour from them across into a counter that turns red | `clusag4` (`anim_overkill`) |
| "model A is cheap and fast, B is smarter, C is the best but slow" | the models table: columns unlock by plan (Bepul → $20 → Max · Ultra, lock icons), speed and brains as segmented meters, price as coins, "Top" crown, a "+" past the end for the strongest | `clusag4` (`page_models`) |
| "effort is how hard it thinks" | a Low → Max slider and claude.ai's thinking block: Low finishes in "Thought for 2s" with 2 coins; Max grows line by line while its timer runs and coins stream into the counter | `clusag4` (`page_effort`) |
| "for X use A at effort E; for Y use B…" (the table he promises) | the jadval: one row per kind of task (its icons on their words) → model chip → effort chip (five bars) → coins; ★ TAVSIYA stamp, a ring + "90 %" on the everyday row | `clusag4` (`page_jadval`, `model_chip`, `effort_chip`) |
| "on some days, at some hours" | week tiles light up, then a 24-hour track whose peak fills | `clusag5` (`s_day`) |
| "they posted it officially" | a skeleton post on X from the product with an "ofitsial" chip, lines marked on "mana shu"; no invented quote | `clusag5` (`draw_post`) |
| "Mon–Fri, 17:00 to 24:00 (local time)" | a week grid in local time: the tint sweeps Du → Ju, a 17:00 line, the band grows to 24:00, a coin in each peak cell flies into the counter | `clusag5` (`s_grid`) |
| "at the wrong time it eats the limit faster" | a 24-hour dial with the peak sector; the hand moves into it, the limit (dashed "har doim" mark) is bitten fast, ✗, the hand moves out | `clusag5` (`s_clock`) |
| "these N lifehacks" (a series recap) | a grid of every chapter's card, ✓ in a wave | `clusag5` (`s_recap`) |
| "there are more advanced ways, I'll make a video" | the topics (a CLAUDE.md file, a skills folder) fly into a "Keyingi video" card | `clusag5` (`s_next`) |
| "write it in the comments" | a YouTube comment box rises, the comment types, the cursor clicks Comment | `clusag5` (`draw_comment`) |
| **sam-styling clips** (dark pages; kit `_work/cldinst1/sam.py`) | every row below is in `_work/cldinst1/render.py` | |
| "who is this for?", "what is X?" (the viewer's question) | his face punched in 115 % and dimmed, the question as a caption word by word, the key phrase blue | `cldinst1` (`Caption`, `PUNCH`) |
| "a freelancer builds AI bots and sells them" | person tile → a dashed tile that parts fly into and make solid → a small copy docks on the client's app → a $ flies back | `cldinst1` (`p1_row_a`) |
| "or connect your own blog / company account to AI" | the first row shrinks up and dims; rebuilt profile cards with the app's badge, dotted lines with travelling dots into the AI tile | `cldinst1` (`p1`, `profile_card`) |
| "connect A, B or C to X, step by step" | a tile per name, lines merge into one trunk with step chips 1 · 2 · 3 that light per syllable, dots run into X | `cldinst1` (`p2`) |
| "you won't need X or Y" | X's tile left of the head, Y's right, on their names; grey on "kerak", they fall apart on "boʻlmaydi" | `cldinst1` (`fo_platforms`, `crumble`) |
| "our AI agent does it on Instagram" | a rebuilt DM thread: the customer writes, the agent tile connects, typing dots, the reply types with an "AI agent" tag | `cldinst1` (`p3`) |
| "completely free" | a glass price card: the paid tools greyed, "oylik toʻlov" struck in red, a big blue $0. No real prices shown for other products | `cldinst1` (`p3`) |
| "like and subscribe" | a Layk pill and the real channel row low over the chest; the cursor clicks each on its word | `cldinst1` (`fo_like_sub`) |
| "in the previous video I showed …" | the video as a card (real thumbnail, length chip, title, channel); the length chip grows and lights when he says the length, a red progress bar on "watched" | `cldinst1` (`p4`) |
| "many people now use it" | one profile card becomes a grid of people; each gets the app badges in a wave, then a blue ring | `cldinst1` (`p4`) |
| "we need permission from the platform" | source ··· platform ··· target: the line stops at the platform, a red lock lands, a handwritten note with a curved arrow | `cldinst1` (`p5a`) |
| "we won't click through it button by button" | a checklist with a button per row; his plain cursor clicks faster and faster, then greys and falls apart and the ticks undo | `cldinst1` (`p5b`, `checklist`) |
| "the AI does all of it through (function)" | AI tiles → a blue function chip → the same checklist; a cursor with a coral name tag ticks rows in blue | `cldinst1` (`p5b`) |
| "it can control your computer, browser, any app" | the function's real switch on top, the AI tile, then a desktop, a browser and app tiles on their words; the tagged cursor acts inside each | `cldinst1` (`p6_overview`) |
| "we turn it on" | macro on the rebuilt switch (the rest blurs), his cursor clicks, it turns blue; white flash into the machine working alone | `cldinst1` (`p6`, `rc_row`, `flash_alpha`) |
| "and leave it to the AI" | the checklist beside a browser: the tagged cursor fills the form and clicks, rows tick themselves | `cldinst1` (`p6_work_body`, `meta_page`) |
| "when someone writes, not we but the AI answers" | his real profile header, a DM thread growing out of it, the message pops; his avatar ("Biz") with typing dots → grey on "we", falls apart on "not"; the AI tile arrives in the same place behind the falling pieces and the reply types under its tag | `cldinst2` (`p1`, `thread`) |
| "which AI / what kind of X?" (the viewer's question) | face punched in, two-line caption with the question word blue; the X tile from the page comes back beside the head and gets a blue "?" on the question word | `cldinst2` (`fo_question`) |
| "a tool like X: you post a reel with a keyword, people comment it, the link goes out automatically" | left to right: his reel (9:16, the call to action typing on it with his voice), X's tile flying up into the header of a rule card ("Kalit soʻz" / "Javob" / "Avtomatik"), the keyword lifting off the reel into the card, a viewer's comment matching it, the switch turning on, the link flying into a DM | `cldinst3` (`pa`, `reel_card`, `rule_card`) |
| "we often make content like that" | the reel's copies fan out behind it for a second and go back | `cldinst3` (`pa`) |
| "in that case we don't need X" / "in that case we need X" (a contrast told on the face) | caption with the verdict blue; X's tile beside the head goes grey on the first, comes back outlined blue on the second | `cldinst3` (`fo_ai`) |
| "people write to your personal profile" | his rebuilt DM inbox (his avatar and handle in the header): new chats come in at the top with unread dots and push the list down; one opens and its thread slides in over the inbox | `cldinst3` (`inbox`, `thread`) |
| "the AI tells them the services, what to do, sends the address" | the window steps aside for the AI tile, a dotted line joins them, typing dots, then one reply per clause on its word, the last a location card (drawn map, pin, "Manzil"); the thread scrolls as they arrive | `cldinst3` (`pb`, `thread_items`, `location_card`) |
| "if you used X or Y before, it stays connected to your account" | his header top centre, X and Y below on their names; dotted lines with running dots up into it on "used"; on "connected" they turn solid blue with an "Ulangan" pill (link icon) each; outlined blue on "stays" | `cldinst5` (`p_a`, `link`) |
| "I've used X for 4–5 months, paying about N a month" (his own example, said to camera) | a glass card left of the head that grows as he talks: "4–5 oydan beri" with month pips (the uncertain month dashed) → X's header → "Oyiga … soʻm"; the number counts up; when he corrects himself the second number slides in as a range ("200–220 ming"), never a guess between them; the pips go blue on "paying" | `cldinst5` (`fo_card`, `pip`) |
| "to use Z, I first have to remove X" | the same diagram comes back; Z's tile and its price at left, Z's line reaches for the account and stops short; X lit + a "1" chip on "first"; his cursor clicks X's link and it breaks, the halves pulling back; X greys and falls apart on the second verb | `cldinst5` (`p_c`, `link(brk=…)`) |
| "the bot lives on my computer: on, it works; off, it stops" | the bot tile pops, a laptop builds around it and it settles into the screen; a power row ("Yoniq" + switch) on "yoniq"; the laptop slides aside for the Instagram DM, a dotted line, the reply types, "● Ishlayapti"; his cursor clicks the switch off on the verb: the screen goes dark, the bot greys, the line greys with a red ✕, a new message stays unanswered | `cldinst6` (`p1`, `draw_laptop`, `power_row`, `status_pill`) |
| "host it on a platform like X and it keeps working with the computer off" | the page steps down; X's card (its mark, name, a dashed slot) on X's name, dashed "server" tiles beside it on "like"; the grey bot flies up into the slot from below and gets its colour back; a handwritten note + arrow at the dark laptop; on "keeps working" a new line from X carries dots and the unanswered message gets its reply | `cldinst6` (`p1`, `railway_card`, `bot_state`) |
| "go to (site).com" | on the face, an address bar low over the chest types the URL as he says it; the page that follows opens with that URL already in the browser and a loading line | `cldinst6` (`fo_bar`, `p2`) |
| "sign up with your Google account" | the site's real login rebuilt from the live page (its colours and font); his cursor, the Google button outlined blue while the others dim, click → Google's "Choose an account" (his picture and name, the email a blank bar), click → the site's dashboard with his picture lit top right | `cldinst6` (`railway_login`, `google_chooser`, `railway_dash`) |
| "it takes a screenshot of the page and gives it to the AI; the AI says press this button; it moves the mouse and clicks; screenshots again" (how computer use works) | the rebuilt page in a browser; a flash, the copy lifts out and shrinks to a card, a dashed box per button and a "?" on "which button"; the card flies into the AI tile; the AI's bubble names the button and the real one gets a blue outline; the tagged cursor travels over and clicks; flash again | `cldinst7` (`pa`, `meta_app`, `thumb`, `flight`) |
| "so your limit goes fast, very fast" | the same loop again and again with shorter gaps each time, a camera counter racing, a usage "Limit" card draining blue → red | `cldinst7` (`LOOP`, `limit_card`) |
| "the first time, building it takes one whole limit" | the thing being built (dashed tile, parts flying in, a progress bar) fed by a big Limit card through a dotted line; on "toʻliq" the card runs to 0 % and the tile turns solid and lights | `cldinst7` (`pb`) |
| "build once and never pay again; X costs N every month" | a table over six months: the built thing with a "1 marta" chip and a blue 0 in every month, then X's tile with N in every month; on the face after, X with an "N / oy" pill, struck on "pul", grey, falls apart on "shartmas" | `cldinst7` (`pc`, `fo_end`) |
| **the Claude course** (clusag look; every row below is in `_work/1cld/render.py`) | | |
| "whether you're a doctor, a teacher, X… it makes no difference, any field" | a white tile (Lucide icon + name) per profession on its word; orange "=" between them on "no difference"; the row glides into a ring of 15 fields (equal arc-length slots) as the rest fill in dim; Claude lands in the middle, lines with running dots draw out to every tile, ✓ in a wave | `1cld` (`s_roles`, `role_tile`, `ring_slots`) |
| "over this course" / "after the course you'll…" | a "Claude kursi" pill (book icon) whose track fills on the words, ✓ at its end; comes back later as the same bar | `1cld` (`kurs_bar`) |
| "X's models are among today's best" | X's tile; its models slide out as a picker menu on "models"; push to a shelf of rival logos, X in the middle rises with an orange ring on "best", a crown stamps on "top", ✓ (no scores) | `1cld` (`s_models`, `s_shelf`, `logo_ring`) |
| "it's an assistant, or an agent that helps you" | claude.ai (zoomed 1.22×): "Agent" chip, a task types and sends, the skeleton reply turns into an Agent panel whose steps spin then ✓ on the words, "3 / 3", green "Bajarildi" | `1cld` (`s_agent`) |
| "it works better than A or B" | three lanes with the same steps; X's ticks through to 4 / 4 and turns green while the others stall with spinners; each logo rings on its name, the others dim at the end | `1cld` (`s_race`) |
| "we'll bring it up to the level your field needs" | a staircase of steps (Oddiy chat → Assistent → Agent → Sizning sohangiz, the earlier profession icons on the top); X's tile hops up on the verb, ✓ on each step left behind | `1cld` (`s_ladder`, `climb_pos`) |
| "X is made by company Y" | X's tile lands, moves aside as Y's mark lands; an arrow draws Y → X on "made by"; a tag chip on the noun | `1cld` (`s_origin`) |
| "it came out after A and B" | a line with dashed slots; A, B, then X land in order on their names (no dates unless he says them) | `1cld` (`s_origin`) |
| "you can use it in N ways" (the next clip lists them) | the chapter page's number move: N lands at 1500 px and glides left, an orange label + serif title build, N dashed numbered "?" slots pop; held to the end | `1cld` (`s_three`, `N_WAYS`) |
| **the Claude course, 2cld–9cld** (clusag look; each on `clusag_kit` with 1cld's frame code) | | |
| "turn on incognito / private mode" | the product's own window; a switch flips on the verb and the whole window goes dark in the product's incognito colours (Chrome: flat dark grey + hat-and-glasses; claude.ai: page `(25, 25, 25)`, dashed composer, ghost) | `2cld` (`browser`, `s_claude`) |
| "it doesn't save what you searched / the sites you visited" | the query and the sites lift out of the window as chips; a "Tarix" card lands on "xotira"; the chips fly in and fade as they reach it; a big serif 0 on the negating verb | `2cld` (`s_google`) |
| "X works the same way" ("xuddi shunaqa") | do the same move on X's own page, then [A] = [B] chips | `2cld` (`s_claude`) |
| "many of these are paid / you may not see them" | the feature tiles fade to dashed ghosts on "not visible", a lock lands on each on "paid", then a "Pullik" tag with a coin | `3cld` (`feat_tile`) |
| "depending on which plan you're on, they open" | a Free · Pro · Max · Ultra switch whose knob glides on the words, an account chip's plan tag following; the locks open in a wave and turn ✓ | `3cld` (`plan_switch`, `account_chip`) |
| "I'll explain the plans later" / "before that" | plan cards one by one with "$ ?" price slots and skeleton rows; a grey "Keyinroq" stamp on the face card | `3cld` (`plan_card`, `f1_card`) |
| "let's go through these one by one" | a small strip of the items' icons landing one by one, item 1 lit orange with its name, held (the next clip opens on item 1) | `3cld` (`f2_card`) |
| "say you have some subject … say, biology" | a "Siz" tile, a dashed "?" slot that fills as "Fan", an arrow "oʻqiysiz"; the card turns into the named subject on its word | `4cld` (`s_fan`) |
| "more textbooks come for it" ("tushadi") | files literally drop in from above one by one beside the book, a "N ta darslik" chip counting | `4cld` (`s_fan`) |
| "if you open a new chat every time, what you gave before…" | chat cards under claude.ai's New chat; the cursor clicks it on each stressed word and an empty "Yangi chat" lands; the old chat's book and file light while dashed empty copies appear in each new chat, a grey "?" by Claude | `4cld` (`s_chats`) |
| "you don't open a new chat, you go into the project" | strike the new chats, slide the one chat into an orange project folder, the flap opens and the camera **dives into the folder** to the Projects page | `5cld` (`s_open`, `folder_parts`) |
| "you work right inside that project" / "Claude keeps all the context" | project cards; new chats drop in already holding the files; the files and chats fly into a "Kontekst" box that counts them, Claude lands on it, an orange frame round both on "ushlab", ✓ | `5cld` (`project_card`, `s_projects`) |
| "there's a feature like tools X and Y" | the tools' logos land on their names and glide into a board's tag row; the board does one thing per verb (draw, stickies, an Excalidraw sketch, arrows); then the board **shrinks into the product's own feature tile**, the tools stacked beside it with "=", ✓ "X'da ham bor" | `6cld` (`s_board`, `board_content`, `wb_tile`) |
| "it's automation" | Claude's tile in an orange loop arrow that keeps turning + the serif word, which docks as the page header | `7cld` (`loop_arrow`, `s_setup`) |
| "every day at 7, give it a task: check my calendar" | a clock 05 → 07 with the sun rising + a Claude-styled task card (hour wheel in step, "Har kuni", the task types, the cursor clicks Saqlash → Saqlandi) | `7cld` (`s_setup`, `task_card`); clusag3 `b4_setup` is the settings-window version |
| "every day" / "before I wake up, Claude wakes up by itself" | seven day tiles Du … Ya with the job's time; you asleep (drawn bed, moon, z z z), 06:59 → 07:00, Claude's tile grey → orange with a ring burst | `7cld` (`day_tile`, `s_night`) |
| "it checks my calendar: what I have today" | a calendar card read by Claude's orange line; the events fly into Claude's "Bugungi rejangiz" reply, ✓ each, an "N ta ish" count | `7cld` (`s_cal`, `event_row`) |
| "it costs $X; here it shows $Y (yearly); monthly it takes $X" | the plan card with an "Oylik · Yillik" toggle the cursor clicks, the price rolling between the two, month chips "1-oy −$X" dropping out on "takes it from you" | `8cld` (`s_price`) |
| "you can try model X here, N times a week" | the composer's model chip opens claude.ai's model menu, X's row lights, ✓, the chip renames; a week strip with one day lit per use, "N marta" | `8cld` (`my_composer`, `s_fable`) |
| "inside it: A, B and N % of the features; you unlock them by getting the plan" | a plan container with dashed "?" slots; a tile per feature on its word (a terminal, connector rows with switches, a ring gauge for a %), each with a padlock; the cursor clicks the plan's button, the padlocks spring open to green ✓ | `8cld` (`s_inside`, `padlock`, `tile_*`) |
| "plans A, B, C cost …" (when he says prices) | claude.ai's plans page rebuilt from the user's screenshot: a card per plan (glyph, serif name, price counting up, "oyiga", ✓ lines), a coin stack per card (price ÷ $20) | `9cld` (`plan_card`, `s_plans`) |
| "plan X unlocks model Y" | the model menu above the composer; Y's row dim with a padlock that swings open on the verb, the cursor picks it, the chip changes | `9cld` (`picker`, `lock_mark`) |
| "we'll look at that in the next lesson" | a "Keyingi dars" card slides in and the topic flies into it as a row; it counts topics across the clip | `9cld` (`next_card`, `topic_chip`) |
| "my advice: start with A, then move to B" | the plans row; the others dim, A lifts with an orange 1, a thumbs-up on "if you like it", an arrow A → B, B lifts with a 2, ✓ on the verb | `9cld` (`s_plans`) |
| "on Free you hit the limit in two prompts" | claude.ai on Free: each prompt sends and pays a coin into the limit card, which takes a bite; red "Limit tugadi"; the composer locks | `9cld` (`s_free`) |
| "A doesn't give you much, B gives a lot" (face) | a card with two bars: A creeps and stops, B fills on the word, ✓ | `9cld` (`f1_card`) |
| **the Claude course, 1.1 (Computer Use)** (clusag look, on `clusag_kit`) | | |
| "Claude can control your computer: files, apps, buttons" | a flat computer; Claude's own cursor (orange, "Claude" tag) leaves its tile on an arc, an orange frame round the monitor + "Claude boshqaryapti"; it opens a folder, runs along the dock, opens an app, clicks three buttons; a chip per noun ticks | `1.1cc` (`s_hook`, `cl_cursor`, `monitor`, `screen_frame`) |
| "you work in program X every day, and a problem comes up" | a "Siz" tile, seven day tiles light, the screen lights, one window opens and its bar fills; a red "Xatolik" card on "muammo", the bar turns red; on the program's name the window becomes its own UI (Premiere's dark editor) | `1.1cc` (`s_day`, `app_generic`, `pr_editor`, `err_dialog`) |
| "we screenshot it, ask YouTube or an AI chat, and fix it ourselves" | a loop of cards: Muammo → Screenshot (a flash, the copy flies in) → YouTube *yoki* AI chat (the copy flies in, his question types) → Oʻzingiz (grey ticks one by one), an orange way back + "1-marta"; "Siz: N qadam" counts each step | `1.1cc` (`s_loop`, `thumb_pr`, `fly`, `path_arrow`, `steps_chip`) |
| "or profession Y in app Z: the same thing" | profession tiles; an empty window becomes the app (Meta) on its name, an error banner; the loop runs again, faster, in dashed slots that waited beside it; the counter carries on, "2-marta" | `1.1cc` (`s_meta`, `meta_page`) |
| "Claude solves it by controlling the computer" | both broken windows on one screen, red ✗ on each; Claude's cursor flies in with the frame, clicks each, ✗ → ✓; the step counter struck red, "Claude oʻzi", green "Hal qilindi" | `1.1cc` (`s_claude`) |
| "turn it on first, it's off by default" (face) | a card with the setting's real row and its switch off; a cursor glides onto it and an orange ring pulses (no click), grey "Odatiy holatda: oʻchiq" | `1.1cc` (`f3_card`) |
| "I'll show it in English, then in Russian: the places differ" | the user's settings screenshot rebuilt dark in English (the switch turned on), a Russian page with a dashed "?" where its switch is, both places ring orange, "≠" + "Joylashuvi ikki xil", held | `1.1cc` (`s_lang`, `en_page`, `ru_page`) |
| **the Claude course, 1.2 (the privacy warning)** | | |
| "never give it files with X, Y or Z in them" (medical, passwords, bank) | three dashed slots, then a card per kind lands in its slot on its word, each with its own literal object (a pulse line, a "••••" field, a drawn bank card); an eye on a card opens orange on "visible"; the forms (file, folder, photo) land under them; the rows glide aside as Claude lands, a dashed group + an arrow to Claude on "give", the items lean in; on the negating verb the arrow turns red with a ✗ and a red pill of his words | `1.2cc` (`s_p1`, `kind_card`, `eye`, `bank_card`, `photo`) |
| "it may spread it, and nobody would know" | the stack slides into Claude; copies fly out on dashed lines to dashed slots fanned on the right; on "nobody" each copy fades and a grey "?" is left; "… mumkin" chip + an ink pill with a struck eye | `1.2cc` (`s_p2`) |
| "even the company says: don't give us that, don't upload it" | the company's notice as skeleton lines + "ofitsial" (no invented quote), lines marked peach as he says each half; beside it one row per verb: the items → an arrow → the company's mark / an upload tray, struck red with a ✗ and his verb in a red pill | `1.2cc` (`s_p3`, `notice`, `no_row`, `upload_tray`) |
| "so use this feature carefully" (the end) | a shield whose tick draws on + "Ehtiyot boʻling"; padlocks settle on the sensitive items in a wave; the feature's real setting row (switch on) lands, ✓; held | `1.2cc` (`s_p4`, `shield`, `mini_tile`) |
| **the Claude course, 1.3 (the outro of lesson 1)** | | |
| "today we learned to connect X to Claude" (a recap) | "Bugungi dars"; the setting's real row sits on the line between Claude's tile and X as its cable, dashed while off; a cursor switches it on, the cable goes orange from Claude with dots running, Claude's cursor rides it into X; "Oʻrganib chiqdik" ✓ on the verb | `1.3cc` (`cable`, `row_card`, `s_main`) |
| "next lesson I'll show connecting apps to Claude" | in place, no push: the recap sinks away, Claude glides to the centre, "Keyingi dars"; dashed slots round it, the app tiles drop in on "ilovalarni" (missing logos stay "?"), straight lines on "toʻgʻridan-toʻgʻri", orange with running dots on "ulash", no ✓ (not done yet); ▶ "Koʻrsatib beraman", held | `1.3cc` (`hub_slot`, `hub_lines`, `show_pill`) |
| **the Claude course, 2.1 (lesson 2 opens: apps into Claude)** | | |
| "last lesson we learned X" / "but today…" (face, a new lesson) | the lesson card on his face: "Oʻtgan dars" + Claude tile + X's name, ✓ on the verb; the previous lesson's own page replayed as the recap (retimed to the new sentence, a grey "Oʻtgan dars" chip on it); at "today" the same card returns with X dimmed ✓ and an orange "Bugungi dars" row holding a dashed "?", answered on the next page's top pill | `2.1cc` (`f0_card`, `f1_card`, `s_hook`, `today_pill`) |
| "connect every app directly to Claude: A, B, C…" (a roll call) | six dashed slots in a wave on "every app", straight dashed lines into an empty ring on "directly", Claude lands in the ring, the lines fill orange on "connect"; then one slot fills with its real mark per name, a dot runs down its line into Claude every 1.4 s, "N ta ilova" counts, ✓ wave, the chip turns green; "any of Google's" = three small brand squircles sliding out from behind the G | `2.1cc` (`s_hub`, `count_chip`, `dot_on_line`, `mini_app`) |
| "find the analytics there and analyse them" | push to a pipeline: the apps panel ("6 ta ilova ✓") → Claude → an "Analitika" card; a chart chip flies from every app into Claude, the bars rise (no numbers), the tallest turns orange with a drawn ring on "find", then Claude + "Tahlil" and skeleton rows that tick on "analyse" | `2.1cc` (`s_pipe`, `apps_panel`, `mini_chart`, `analytics_card`) |
| "what's this called? It's called X" (face) | a cream name card: grey "Nomi", a dashed orange slot on "name", an orange "?" disc wobbles in on "what", the slot fills with X's icon + serif name on its word, ✓ on the verb | `2.5cc` (`f0_card`) |
| "people copy it from A, open B, paste it in" (a manual hand-off between two apps) | A and B rebuilt as their own windows side by side (Notion: grey sidebar, title types, skeleton lines; claude.ai: rail, New chat +, composer); a dashed arrow + "Copy" chip between them; the viewer's black cursor rides the head of a peach selection, Copy tooltip, a paper copy lifts to the cursor and is carried over, each click on its verb (chat, New chat, composer, Send), Paste drops it in as claude.ai's "PASTED" card; "Siz: N qadam" counts the clicks; a "N % odam" chip rolls for his share | `2.5cc` (`s_manual`, `notion_window`, `claude_window`, `my_composer`, `cursor_xy`, `tooltip`, `paper`) |
| "you become a delivery man / a courier between apps" | face: "Siz" tile = a drawn parcel + his word; page: A and B big at both ends of a dashed road, you as a white disc with the user icon and a "Kuryer" tag; a parcel pops out of A into your hands per "from", carried across, flies over B into a pile under it per "to", "N marta" counts | `2.5cc` (`f1_card`, `parcel`, `s_courier`, `courier`, `marta_chip`) |
| "connect them all directly, with X (a connector)" | the page glides into the hub (B to the centre, A to its slot, the others land), the courier steps down and fades on "directly", straight lines draw and go orange, a plug joint pops on the middle of every line on X's name, "N ta X" counts, ✓ wave; the top pill with X's name lights | `2.5cc` (`plug_joint`, `connector_chip`, `topic_pill`) |
| "X is what made Y famous" (face) | Y's tile + serif name, a dotted line down on "xayoliga", X's mark + name on its word; the card grows and an orange ★ "Y'ni tanitgan" pill lands on the verb | `1ccd` (`f0_card`, `cc_mark`) |
| "after this video you'll use X like a calculator" | a "Bu video" bar that fills to ✓ on "after watching"; X's own window (the terminal: `claude` types, the welcome box opens) and a drawn calculator (2 + 2 = 4 pressed) land on their names, an orange "=" between them on "like", ✓ both on the verb | `1ccd` (`s_calc`, `calculator`, `video_bar`, `welcome_box`) |
| "we'll learn it from zero, fully: every feature, way of working, every new update, one by one" | "0 —— Toʻliq" (the flag on "fully", 0 on "from zero") filling on "learn"; a column card per noun (Funksiyalari / Ishlash yoʻllari / Yangiliklari, "Yangi" tags dropping on "released"); a ✓ down every row on "birma-bir" | `1ccd` (`s_course`, `course_col`) |
| "I guarantee it, watch to the end" | a player with X's thumbnail that starts playing; a round "Garantiya" stamp thumps on the word; the playhead glides to the end on "oxirigacha", ✓ | `1ccd` (`s_watch`, `player`, `stamp`) |
| "we went into each feature one by one: skills, plugins, connectors…" | Claude's box; dashed slots, a tile per name with a "?" on each "nima", earlier topics in a second row; a magnifier whose ring frames each tile's icon in turn, a ✓ behind it, "N / 6" → green | `1ccd` (`s_inside`, `lens_xy`, `puzzle_glyph`) |
| "one more term is added to X: Y" | X's tile + huge serif X; a dashed slot with "+" slides in beside it on "one more", the "+" goes orange on "added", Y drops into the slot in orange; the title glides up for the next idea | `1ccd` (`title_group`, `s_term`) |
| "what we learn today and dig into in the next lessons" | a staircase going down: "Bugun" lit, dashed "Keyingi darslar" steps, an orange arrow along the steps' outer corners on "deeper", the topic's mark on every step | `1ccd` (`s_term`, `STEPS`) |
| "Claude writes the code; we learn to make it write it right" | a dark Claude Code window: lines of syntax bars write themselves behind Claude's orange tagged cursor, line numbers rolling; a "Siz" tile sends a prompt into the input line, every line ✓ + "Toʻgʻri"; "Oʻrganamiz" under Siz | `1ccd` (`s_writes`, `code_window`) |
| "with that code we build agents / assistants (you needn't understand it)" | dashed slots with "?" on "our own"; code blocks fly out of the code window and assemble each card (Agent: bot; Shaxsiy assistent: user + sparkles), ✓; "needn't understand" greys the code under a grey "?" | `1ccd` (`s_agents`, `build_card`) |
| "there are N ways to run X: A, B, C" (then each in turn) | the chapter move with N dashed numbered rows filling on their names; then a navigator of N tiles at the top over the detail pages ("?" until named, current orange, ✓ when shown), drawn outside the pushes | `1ccd` (`s_ways`, `way_row`, `nav_overlay`) |
| "in the app, click the Code button in the top corner" | the app icon with a download ring (✓ on "downloaded") opens into the app window (dark, from the user's screenshot); an orange outline round the corner switch on "top corner", the button lights on its name, your cursor clicks it on "bosish", the selection slides and the window turns into the new mode | `1ccd` (`s_app`, `app_window`, `mode_switch`) |
| "via the terminal (CLI): it installs on your computer, you control it from there" | a computer: a Terminal app on its desktop on "terminal", a "CLI" chip, an installer filling to "Oʻrnatildi" ✓, Claude's tile flying onto the dock, the terminal opening from the dock with the welcome box, a task typed, the reply ✓ | `1ccd` (`s_cli`, `installer`, `terminal3`) |
| "an extension in an IDE: VS Code or Antigravity" | a dark code editor; its Extensions panel opens on "extension", your cursor clicks Install → Installed, the product's panel docks on the right; the IDE logos land on their names with "yoki" between | `1ccd` (`s_ide`, `ide_window`) |
| "the other two next lesson; today, the first" | the ways rows; the deferred ones ring and fly into a "Keyingi dars" card with a download mark each on "install"; the chosen one glides to the centre with a "Bugun" pill, its mode switch lands lit; held | `1ccd` (`s_next`, `next_card2`, `row_rect_at`) |
| "X is like a folder" (a product setting = an everyday object) | the product's own control big on the left (the Claude app's dark "Local" picker), an orange "=", the object drops in on its word with a shadow that tightens as it lands; on the verb the control flies onto the object and becomes its tag | `5ccd` (`big_picker`, `picker`, `folder2`, `tag_local`) |
| "say you're building some app" | your cursor (black, a "Siz" tag) drags out a dashed rectangle with corner handles; it becomes the app's window on "app"; nav, picture, heading, lines and cards assemble block by block on "building", your click places the button | `5ccd` (`cursor_a`, `drag_rect`, `app_window`, `block_k`) |
| "and that app has its own folder" | a copy of the app's mark lifts off the window's tab and flies onto the folder: it is now the folder's label; a dotted line with running dots app → folder; the folder lifts a little on the noun | `5ccd` (`app_mark`, `label_local`, the flight in `stage`) |
| "what's in it: A, B, C … it keeps them" | the camera goes to the folder and it opens (the front plate tilts in perspective); dashed "?" slots above it; a sheet per item rises out from behind the front plate to its slot on its word (N / 3), each with real contents (a chat, `KEY = ••••` rows, a speech bubble + style chips); on "keeps" an outline round each, they slide back in, the flap closes, paper tops stay visible, ✓ + "Saqlandi" | `5ccd` (`cam`, `slots`, `sheet`, `sheet_xf`, `folder2(open_, stuffed)`) |
| an unfinished "and whenever you, from here…" at the end of a clip | no text: your cursor comes to the object and it lifts under it; held | `5ccd` (`E_CUR`, `E_HOVER`) |
| old series only | mascots, pixel office, peek from behind a logo, isometric diagram, orbit | 1.1, 2.1, 3.1 (code lost; notes only) |

---

## 9. Habits that keep it consistent

- **New clip:**
  1. Read this file and the notes of the closest finished clip.
  2. Copy that clip's `_work/` folder, including its helpers: easing functions, `pop_scale`, `draw_pop_image`, `blur_samples`, the `sfx.py` synths. Don't write new versions of them.
- **Preview first:** a contact sheet of ~12 key times. When the look is new, show one still and confirm it.
- **After delivery:** write `files/<clip>_montage_notes.md` in the usual shape, with the feedback recorded.
- **When a move proves itself:** add it to §8 here and to `files/MOTION_SCENES.md`. When the user gives a rule, add it to §7.
