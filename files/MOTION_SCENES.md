# Motion scene library

This is the design and motion **scenario** system, learned frame by frame from the two reference videos.

A **scenario** = for each moment of the footage:
- what is said
- the visual idea
- the design (what is on screen, where, what it looks like)
- the motion, step by step, timed to the words
- the exit

The full measured scripts of the references:
- `_work/claude28/motion_scenario.md` (31 scenes, S01–S31)
- `_work/chatgpt22/motion_scenario.md` (30 scenes, C01–C34)

Colours, fonts and surfaces come from `STYLE_PLAYBOOK.md` §2. Below:
- `{LIGHT}` / `{DARK}` = the light and saturated takeover surfaces
- `{INK}` = text colour on the light surface
- `{BRAND}` = the product's colour
- `{FONT}` = the video's font

**Timing notation:** `w` = start of the anchor word (from the Gemini transcript), `w_end` = its end. Durations are in seconds.

---

## 1. How to pick scenes

| When the speaker says… | Scene |
|---|---|
| opens the video, names the topic | **T01** Words around the head, or **T02** Video becomes a card, then **T03** App launch |
| a product or brand, the first time | **T04** Logo tile beside the head (or **T05** Logo split around the head) |
| "there are many X: A, B, C" / a category | **T22** Category row ★ |
| "koʻpchilik", "odamlar" (most people, people) + what they think | **T06** Person + label |
| myths, complaints, "they say it's…" | **T07** Myth cloud + strikes |
| "lekin aslida…" (but actually) | **T08** Rebuttal split |
| "siz soʻrashingiz mumkin…" (you might ask) | **T09** Chat bubbles |
| a question he answers next / a new chapter | **T10** Question card |
| "bugungi videoda…" (in today's video) / an outline | **T11** Agenda list (numbered or ▶ playlist) |
| an outline whose items are steps of one process ("build X with A, put it on B, connect it to C") | **T34** Process flow ★ |
| "bir nechta yoʻli bor… birinchisi…" (there are several ways… first…) | **T12** Number tiles → UI card per item |
| an action on a website or app (search, type, open) | **T13** UI action (typing / cursor) |
| what the tool *is* / how it works | **T14** Go inside the product |
| a big market fact (revenue, users) | **T15** Stat takeover with count-up |
| a big number in passing | **T16** Typed number over the footage |
| years, project counts, "3–4 times" | **T17** Number behind the head (+ **T18** Growth chart) |
| before → after (80 staff → 40) | **T19** Before/after counters |
| "one person + tool = big project" | **T20** Icon equation row |
| "more and more", "every day it grows" | **T21** Multiplying icons |
| comparing eras or items (radio 38 y, TV 13 y) | **T23** Object inside the word + tag |
| a setup line, then the answer is a brand | **T24** Setup → answer logo |
| a record or user count for a brand | **T25** Wordmark turns into a counter |
| "the reason for all this is…" (suspense) | **T26** One word per cut → **T27** Brand reveal |
| "Ismim…" (my name is) / company | **T28** Name + company site |
| a date or fact said in passing | **T29** Lower-third caption |
| "videoni oxirigacha" (watch to the end) / this video | **T30** YouTube page or progress line |
| free vs paid / choosing a plan | **T31** Tags + cursor |
| "features we'll cover" (unknown yet) | **T32** Mystery tiles |
| the phone / mobile app | **T33** Phone slide-in |
| motivation, filler, connecting sentences | nothing: plain speaker |

**Rhythm:**
- About 10–12 scenes per minute early on, then thinner.
- Alternate the light and dark takeovers, and alternate takeovers with overlays.
- About 80 % of exits are hard cuts.
- Something always moves: a drift of 2–4 % of frame width per second on every hold.

---

## 2. Scene templates

### T01 · Words around the head (hook)
Source: S01.
**Design:** the opening phrase in huge white `{FONT}` Black (15 % of frame height), with a smaller Bold Italic second word, stacked left and below the head, **behind the head** (person matte). Darken the frame edges slightly.
**Motion:**
- word 1 wipes in left→right behind a soft edge, 0.4 s, at `w`
- each next word blurs in 0.15–0.35 s on its own word
- the block drifts right 2 % and grows 5 % throughout

**Exit:** hard cut at the end of the phrase.

### T02 · The video becomes a card (hook)
Source: C01.
**Design:** the footage as a borderless card with a soft shadow, on `{LIGHT}` with drifting soft blobs.
**Motion:**
- scale 100 → 60 % over 0.48 s (ease-out), starting at `w`
- hold 0.6 s
- whip pan left with heavy motion blur, 0.3 s, straight into T03 or a takeover

### T03 · App launch: dock, cursor, click
Source: C02–C03.
**Design:** a frosted glass dock with 5 app icons (the product in the middle), a white hand cursor.
**Motion:**
1. Icons pop left→right 0.08 s apart; the dock widens to fit them.
2. The cursor glides in from the bottom-right (0.8 s, ease-out).
3. At `w − 0.2` all icons except the product **dim and blur** (0.12 s), and the product gets a white highlight.
4. The camera zooms ~1.4× on the dock over 0.9 s.
5. **Click on `w`** (or the verb "ochamiz", we open), with a small press dip.
6. The app window **grows out of the icon** (0.3 s) to ~95 % of the frame.
7. A circle PiP of the speaker pops bottom-right (0.2 s).
8. Slow push for the rest.

### T04 · Logo tile beside the head
Source: C04, C19.
**Design:**
- On the footage, a white rounded tile (14–15 % of frame height, radius 22 %, soft shadow) with the dark logo.
- It sits left or right of the head, at eye level.
- Optional: a `{BRAND}`-blue label pill above it (T06).

**Motion:**
- at `w − 0.08` it pops small and **rotated 25–30°**
- it grows and untwists to 0° with an overshoot (0.2–0.3 s)
- settle wobble for 0.1 s
- hold still until the next cut

### T05 · Logo split around the head
Source: S05.
**Design:** the logo mark on one side of the head and the wordmark on the other, the same height (~12 %), level with the face.
**Motion:**
- the mark pops (scale 0.6→1 with blur, 3 frames) at `w`
- the wordmark blurs in 0.12 s later
- hold for the whole sentence

### T06 · Person + label (who we're talking about)
Source: S02, C04.
**Design:**
- On `{DARK}`, a white person glyph (head circle + shoulders, ~10 %).
- A `{BRAND}` pill label grows out of it with a short phrase ("Qanday ishlatishni bilmaydigan", "Eshitgan").

**Motion:**
- the glyph pops 0.16 s at `w`
- the pill grows sideways out of the glyph 0.1 s later, on the label word
- snap zoom 1.5× in 2 frames, then a slow drift
- pan on to the next idea (no cut)

### T07 · Myth cloud + strikes
Source: C06.
**Design:**
- On `{LIGHT}`, the brand keycap tile (20 %) in the centre.
- Up to 6 short phrases in `{INK}` Regular (4 %) placed **clockwise** around it.
- Each phrase gets a dark-red hand-drawn loop scribble.

**Motion:**
1. The tile rises from the bottom of the frame, blurred while moving, into the centre (0.4 s).
2. Each phrase **types** on its spoken word (0.06 s per char).
3. Its scribble draws over it in 0.3 s (or is drawn first, with the text typed through it).
4. A snap zoom-in after the 1st phrase.
5. A snap zoom-out (0.6×) when the phrases need room.
6. Hold all of them to the end of the sentence.

**Exit:** hard cut on "lekin" (but).

### T08 · Rebuttal split
Source: C07.
**Design:** on the footage, white SemiBold (6 %) stacked one word per line: the first half left of the head, the second half right.
**Motion:** each word blurs in (0.08–0.15 s) **on its own spoken word**, and the right block starts on its first word. Hold.

### T09 · Chat bubbles (the viewer's question)
Source: S06.
**Design:** `{BRAND}`-blue pill bubbles, white text 3 %, right of the head; the longer bubble goes above.
**Motion:**
- bubble 1 grows from its left end (0.16 s, overshoot) on the 1st question
- bubble 2 grows in above it on the 2nd
- hold still; it leaves with the next cut

### T10 · Question card (chapter title)
Source: S27.
**Design:** full `{DARK}`, white Bold Italic, 2 lines (8 %), the second line indented.
**Motion:**
- 0.2 s of empty surface
- line 1 wipes in left→right behind a heavy blurred edge (0.3 s) at `w`
- line 2 wipes in 0.24 s later
- hold with a 3 % push

**Exit:** the whole card **pushes off to one side** (0.8 s, motion blur), revealing the footage and the next overlay (T12).

### T11 · Agenda list
Sources: C09 (numbered), C33 (playlist).
**Design:**
- `{DARK}` with a giant faint watermark ("?" or the brand mark).
- A header "Bugungi videoda:" (In today's video), then rows of a white number badge or ▶ + white Medium text.

**Motion:**
- each row's badge or ▶ grows from a dot (0.1 s), then its text **types or rises in word by word** on the spoken words
- numbered variant: snap zoom-in on the current row and snap zoom-out at the last row
- playlist variant: previous rows **dim to 40 %** and the list scrolls up half a line per new row

**Exit:** hard cut.

### T12 · Number tiles → a card per item
Source: S28–S30.
**Design:**
- Tiles "1", "2", "…": white squares (8 %) with a thin `{BRAND}` frame and Bold Italic numerals, stacked at the right edge.
- Per item: the footage blurs (~8 px) and darkens, and a wide UI card (75 % of frame width) in a `{BRAND}` paper or colour frame rises from below. The tile for that item sits above it.

**Motion:**
1. The tiles slide in from the right together, on "bir nechta" (several).
2. On "birinchisi" (first), the other tiles dim and fade; tile 1 moves to centre-top.
3. The card rises (0.5 s, ease-out) while the background blurs (0.3 s).
4. Hold with a ~4 % scale-up; hover or underline the target link on its word.
5. Hard cut out.
6. Item 2 repeats **exactly the same layout**, so the viewer reads it as a list.

### T13 · UI action: typing or a cursor
Source: C05.
**Design:** a rebuilt UI (Google, a chat app, a search box), full screen.
**Motion:**
- cross-dissolve in (0.1 s) on the app's name
- the text **types into the field following the speech** (~0.05 s per char)
- slow push-in on the field
- for clicks: a cursor glide of 0.5–0.8 s, with the **click on the verb**

### T14 · Go inside the product
Sources: C20, S25.
**Design:** the product UI in a big outlined white card on `{LIGHT}`.
**Motion:**
- start on the logo in the centre
- cut inside to the main control (the composer), whose chips type in
- **snap zoom ×4** onto one detail (send or mic button)
- one tiny state change (a timer 0:00 → 0:01, a "thinking…" status) on the last stressed word

### T15 · Stat takeover with count-up
Source: S07–S08.
**Design:**
- `{LIGHT}` grid, a `{INK}`/brand-colour label line ("Yillik daromadi", yearly revenue), and the number below it at the same size (9 %).
- A second stat lives on a `{DARK}` band under it.

**Motion:**
1. 0.15 s of empty surface.
2. Label words blur-fade in on their words.
3. The number **counts up in 4–14 steps** (0.36–1.1 s) and **lands on the number word**. The unit types in letter by letter.
4. For the second stat, the camera **tilts down** (0.25 s) to the band, its icon pops, and it counts.

### T16 · Typed number over the footage
Sources: C29, C30, C32, S13.
**Design:** white Regular, 9–10 % of frame height. Counts go **bottom-left**; percentages go **top-left** (the empty wall).
**Motion:**
- types **digit by digit** (~0.06 s per char), each digit rising into place, finishing on `w_end`
- it stays across camera cuts and punch-ins
- next number: the old one fades and drifts down while the new one blurs in
- optional: a hand-drawn arrow draws up from the number to a brand tile that pops (C29)

### T17 · Number behind the head
Sources: C13, C14, C17.
**Design:** white Medium, ~25 % of frame height, 70–85 % opacity, upper middle, **behind the head** (person matte).
**Motion:**
- **flicker in** (ghost → brighter → full → settle, 7 frames) at `w`
- counter variant: 0 → … → final in 6 steps over 0.4 s with blurred digits
- multiplier variant: "3X" hard-swaps to "4X" on the second number word

**Exit:** hard cut or white dip.

### T18 · Growth chart
Source: C17.
**Design:** a bright green line with a translucent green fill, rising across the bottom 40 % of the frame, behind the speaker.
**Motion:** wipes in left→right in 0.7 s on the growth verb ("oshira oldik", we were able to raise).

### T19 · Before / after counters
Source: S22.
**Design:**
- A `{DARK}` panel slides over the canvas.
- Group glyph + "80 ta" on top, person glyph + "40 ta" under it (10 %).
- On the right, the thing that *didn't* shrink, as a pile of white cards ("Project").

**Motion:**
- glyph pops, then the counter counts (0.7 s) and lands on its number word
- the second glyph and counter follow the same way
- cards **drop in one by one** (0.12 s apart) on the third idea

**Exit:** the panel drops off the bottom (0.5 s, ease-in).

### T20 · Icon equation row
Source: S12.
**Design:** on `{DARK}`, a row of three equal icons (10 %): who → tool → result.
**Motion:**
- continuous slow pan right (2.5 % of frame width per second)
- each icon pops (0.1 s, slight rotation) 2 frames before its word

### T21 · Multiplying icons
Source: S14.
**Design:** on `{LIGHT}` grid, thin `{BRAND}` line icons on one baseline.
**Motion:**
- start with 1 icon
- add icons at the right end, **accelerating** (0.24 → 0.1 s → several per frame) up to about 30
- the camera pulls back in step, so the row runs off both edges

### T22 · Category row ★ ("there are many AIs: ChatGPT, Claude, Gemini…")
Source: C16.
**Design:**
- `{DARK}` (or `{LIGHT}`) surface.
- One horizontal row of **real app-icon tiles**, all the same size (8–10 % of frame height), evenly spaced and centred.
- Each tile keeps its real colours (ChatGPT white/black, Claude orange, Gemini white/blue, DeepSeek blue, Grok black, Perplexity black…).

**Motion: two versions.**
- **(a) Names are spoken** ("ChatGPT, Claude, Gemini…"):
  - each tile **pops on its own name**, at `w − 0.08`, small and rotated 25° → full and untwisted with an overshoot (0.2 s)
  - as each new tile lands, the row **re-centres** (0.2 s ease-out), so the group always stays centred
  - for "…and many others", the remaining tiles **slide in from the edge** one after another, 0.06 s apart, while the camera pulls back ~15 %
- **(b) Only the category is said** ("sunʼiy intellekt", AI):
  - the hero product appears alone, small, then grows to 10 %
  - 0.6 s later the others slide in from the left, 0.06 s apart, while the camera pulls back and the hero ends at the right end

**Hold:** slow pull-back (~10 % over 5 s).
**Exit:** hard cut.

### T23 · Object inside the word + tag
Source: C23.
**Design:**
- On `{LIGHT}`, the word huge (14 %) in `{INK}`.
- A cut-out photo or drawing of the object **replaces the middle letters**.
- A small `{BRAND}` tag with the number sits on the object's screen or dial.

**Motion:**
- the object **drops in rotated** (40°, blurred) into the gap (0.25 s) at `w`
- the letters on either side type in (0.2 s)
- the tag flips in on the number word
- the next item cuts in with the same layout

### T24 · Setup → answer logo
Source: C25.
**Design:** on `{LIGHT}`, a 2-line setup in `{INK}` (5 %), then a brand app icon (13 %).
**Motion:**
- the setup types, letters rising
- on the answer word, the text clears and the icon **spins in** (45° → 0°, small → full, with overshoot, 0.15 s)
- slow push

### T25 · Wordmark turns into a counter
Source: C27.
**Design:** the brand name with its logo **replacing one letter** (ChatGPT → "Ch[knot]PT"), 10 %, on `{LIGHT}`.
**Motion:**
1. A short preceding phrase types on its words ("5 kun ichida", within 5 days).
2. On the brand word, the logo appears and the letters type around it.
3. On the number word, the letters **flip into digits** and roll like a slot machine with vertical blur, landing on the number.
4. It keeps ticking up slowly until the cut. The logo never moves.

### T26 · One word per cut (suspense)
Source: S15.
**Design:** each stressed word alone, centred (11 %), alternating `{DARK}` (white) and `{LIGHT}` (brand-coloured Bold Italic).
**Motion:** none. A **hard cut exactly on each word** is the animation, with only a tiny drift.

### T27 · Brand reveal
Source: S17–S18.
**Design:**
- First, the white logo + wordmark (8 %) on the speaker's chest, behind his hands (person matte), ~70 % opacity.
- Then a dark title card (dark navy vignette) with the full-colour logo (9 %) and a soft shadow (**no glow**).

**Motion:**
- the logo **flickers on** (on/off ×3, 2 frames each) just before `w`, settles and holds
- one-frame white flash → cut to the title card
- hold 2–3 s during his pause, with a slow light drift

### T28 · Name + company site
Sources: S19, C11, C12.
**Design:**
- Name: text only (white SemiBold 5 % + a 60 % opacity subtitle), or text on a short `{BRAND}` bar, bottom-left.
- Company: a full-screen website scroll, or a website card in a `{BRAND}` frame on a brand-tinted shot + the company name huge in Bold Italic.

**Motion:**
- the bar slides in from the left (0.3 s) and the name types or wipes in on "Ismim" (my name is)
- on the company name: a tint wash (0.1 s), the card slides up with overshoot (0.25 s), and the name blurs in
- the site scrolls ~1.5 screens in 3 s and lands on its numbers

### T29 · Lower-third caption
Sources: S09, C21.
**Design:** a full-width `{DARK}` strip (bottom 15 %) with white Bold text, **or** a small brand icon + white Medium text, 2 lines (3.5 %), bottom-left.
**Motion:**
- the strip slides up (0.3 s)
- the text wipes in left→right (0.6 s) or types (0.03 s per char) on `w`
- it stays across cuts
- a second caption replaces the first in 0.3 s

### T30 · "This video": YouTube page or progress line
Sources: S04, C08, S26.
**Design:**
- Page version: the live footage as the player on a rebuilt YouTube page.
- Line version: a thin flat red line along the desk edge.

**Motion:**
- page: the footage scales to 55–73 % (0.9 s, ease-in-out), then a slow push
- line: grows left→right like a progress bar over ~1.2 s from "videoni" (the video), then holds

### T31 · Plan tags + cursor
Source: C34.
**Design:** "Pro" (brand green) and "Free" (translucent grey) tags at the top-left (6 %), and a white hand cursor.
**Motion:**
- the tags pop 0.15 s apart
- the cursor glides up from the bottom (0.6 s) and lands on the chosen tag on its word
- a small press, a hover wobble, then it leaves after ~2.5 s

### T32 · Mystery tiles
Source: C10.
**Design:** 4 small `{DARK}` squares (9 %) with white "?", in a row at the bottom-left over the footage.
**Motion:** each tile flips up from a flat sliver (0.12 s), 0.16 s apart, completing on `w`; hold.

### T33 · Phone slide-in
Source: S31.
**Design:** a phone mock-up of the app in a `{BRAND}` frame (45 % of frame height) at the right edge.
**Motion:** slides in from the right with overshoot (0.3 s), 4 frames before `w`, then drifts left 3 %.

### T34 · Process flow ★ (nouns as tiles, verbs on arrows)
Source: our own job 1.2 (`_work/1.2/render.py`, `1.2_montage_notes.md`), not a reference. It combines T20 (icon row) and T11 (agenda).
**When:** an outline or promise whose items are the steps of one process. Example: "bu videoda **Claude** yordamida **Telegram bot** yaratib, **serverga** joylab, **profilingizga** ulashni koʻrsataman" (in this video I'll show you how to build a Telegram bot with Claude, put it on a server and connect it to your profile).
**Design:**
- Full `{LIGHT}` (grid paper reads as a diagram).
- A header ("Bu videoda:") in `{INK}` Bold Italic (6.5 %) at the top-left of the row.
- One row of 3–4 white keycap tiles (21 % of frame height at the final view), one per **noun** (tool → thing → place → destination). Each tile holds a coloured inner square with a flat glyph or the real logo. A label sits under each tile in `{INK}` Bold (4.8 %).
- `{INK}` arrows between the tiles, with each **verb** typed above its arrow in Bold Italic (3.6 %).

**Motion:**
1. Hard cut to the empty grid, with the camera at **zoom 1.6** on the first two slots. The header types on its word.
2. Each tile **twist-pops** 2 frames before its noun, and its label types on the noun.
3. Each arrow **draws** left→right on the connecting word, and its verb types on the verb.
4. One tiny state change per tile makes the verb visible: the bot blinks awake on "yaratib", a mini copy slides along the arrow into the server and its LEDs turn green on "joylab", a ✓ badge pops on "ulash".
5. **Whip-pan** (0.24–0.3 s, motion blur) to the next pair of slots when the next noun starts. The pan lands as the tile pops.
6. On the closing words ("koʻrsatib beraman", I'll show you), **pull back** to the whole chain (0.36 s), then **step badges 1·2·3** pop onto the arrows 0.1 s apart. The diagram becomes the video's agenda.

**Exit:** hold to the end of the sentence (slow push), then hard cut.
**SFX:** pop on the first tile, a blip on the state change, a tick on the final ✓.

---

## 3. Shared motion constants

| Name | Value |
|---|---|
| Pop | 0.16–0.3 s, ease-out-back; start 2 frames before the word |
| Twist pop | starts at 25–45° and 30–60 % scale, untwists to 0° with an overshoot |
| Blur-in | blur 12–15 px → 0, opacity 0 → 1, 0.1–0.3 s |
| Typing | 0.03–0.07 s per char; characters rise slightly into place |
| Snap zoom | ×1.5–2 in 1–2 frames; ×4 for UI details |
| Pan between ideas | 0.25–0.6 s, ease-in-out, motion blur |
| Idle drift | 2–4 % of frame width per second, never fully still |
| Count-up | lands exactly on the number word; 4–14 steps; changing digits blurred |
| Card rise | 0.25–0.5 s, ease-out, small overshoot; background blur 8 px in 0.3 s |
| Exit | hard cut (~80 %), push-off, panel drop, or white dip (instead of a light leak) |

---

## 4. Writing a motion scenario for new footage

1. Transcribe with Gemini (word times).
2. Go sentence by sentence. Pick the trigger in §1, or "plain".
3. For each chosen moment, write a scene block in this exact form:

```
### Bxx · m:ss.s–m:ss.s · <short title>   (template Txx)
**Said:** "<quoted words, anchor in bold>"
**Visual idea:** <one line: what the picture means>
**Design:** <surface, elements, sizes in % of frame, positions, colours>
**Motion:** <numbered steps with times, each tied to a word>
**Exit:** <how it leaves and when>
```

4. Check the rhythm (§1), make sure no two neighbouring scenes use the same surface, and confirm the face is never covered by an overlay.

### Worked example

Footage line (example timings): "Hozir juda koʻp sunʼiy intellektlar bor: **ChatGPT**, **Claude**, **Gemini** va boshqalar." (There are a lot of AIs now: ChatGPT, Claude, Gemini and others.)
Word times: sunʼiy 12.40, ChatGPT 13.10, Claude 13.72, Gemini 14.30, boshqalar 15.05, sentence ends 15.6.

```
### B07 · 0:12.4–0:16.0 · "Lots of AIs": the AI app row   (template T22a)
**Said:** "Hozir juda koʻp **sunʼiy intellektlar** bor: **ChatGPT**, **Claude**, **Gemini** va **boshqalar**."
**Visual idea:** AI isn't one tool; the family assembles one name at a time.
**Design:** full {DARK} surface with soft light top-left. One centred row of app tiles,
  9 % of frame height, gap 3 % of frame width, real icon colours:
  ChatGPT (white, black knot) · Claude (orange starburst) · Gemini (white, blue star),
  then DeepSeek · Grok · Perplexity for "boshqalar".
**Motion:**
  1. 12.40 hard cut to the empty surface on "sunʼiy"; slow push begins (3 %/s).
  2. 13.02 ChatGPT twist-pops in the centre (25°→0°, 0.2 s), 2 frames before "ChatGPT".
  3. 13.64 Claude twist-pops at the right; the row re-centres (0.2 s).
  4. 14.22 Gemini twist-pops at the right; the row re-centres.
  5. 15.05 "boshqalar": DeepSeek, Grok and Perplexity slide in from the right edge,
     0.06 s apart; the camera pulls back 15 % so all six fit.
  6. 15.4–16.0 hold, slow pull-back.
**Exit:** hard cut to the speaker at 16.0.
**SFX:** tiny pop on ChatGPT, Claude and Gemini (−28 dB, panned to each icon's side).
```
