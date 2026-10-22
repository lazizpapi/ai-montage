# STYLE: how our montages look and move

This is the house style as it was actually shipped in the 21 finished clips (2026-10-04 → 2026-10-20), with every piece of the user's feedback folded in. `files/STYLE_PLAYBOOK.md` and `files/MOTION_SCENES.md` describe what the two reference videos do. This file describes what we do. **Where they disagree, this file wins**, because every rule here survived the user's review.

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

Everything since 2026-10-09 is the reference style transfer. The pixel-art look belongs to the old series only. Start new work from the REA or clauds code, which is the newest and has the most complete helpers.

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
| old series only | mascots, pixel office, peek from behind a logo, isometric diagram, orbit | 1.1, 2.1, 3.1 (code lost; notes only) |

---

## 9. Habits that keep it consistent

- **New clip:**
  1. Read this file and the notes of the closest finished clip.
  2. Copy that clip's `_work/` folder, including its helpers: easing functions, `pop_scale`, `draw_pop_image`, `blur_samples`, the `sfx.py` synths. Don't write new versions of them.
- **Preview first:** a contact sheet of ~12 key times. When the look is new, show one still and confirm it.
- **After delivery:** write `files/<clip>_montage_notes.md` in the usual shape, with the feedback recorded.
- **When a move proves itself:** add it to §8 here and to `files/MOTION_SCENES.md`. When the user gives a rule, add it to §7.
