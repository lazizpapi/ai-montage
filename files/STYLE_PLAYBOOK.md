# Style playbook: "PRO darajada oʻrganasiz" montage style

This is how to write the scenario, design the graphics and animate them for **new footage with its own script**, in the style of the two reference videos:

- `28_daqiqada_Claude'ni_PRO…mp4`: details in `claude28_reference_learnings.md`, `_work/claude28/`
- `22_daqiqada_ChatGPT'ni_PRO…mp4`: details in `chatgpt22_reference_learnings.md`, `_work/chatgpt22/`

Both are by the same creator, so together they show one system. Mode is always **style transfer**: the user's words decide *what* appears, and this style decides *how*.

**A "scenario" here means the design and motion script**: for each moment, what is said, the visual idea, the design, and the motion step by step, timed to the words. It does not mean the spoken text. The scene templates and the scenario format are in **`MOTION_SCENES.md`**. This file covers the video's structure, the colour and type system, and the motion constants.

Music is not our job; the user adds their own. We deliver the voice plus tiny effects only.

---

## 1. How he writes a scenario

### 1.1 The skeleton of a video

Both videos follow the same arc. Map the user's transcript onto these sections first, then pick beats inside each.

| # | Section | What he says | How it's shown | Ref (Claude / ChatGPT) |
|---|---|---|---|---|
| 1 | **Hook** | What the video is about, naming the product | The most "designed" moment: kinetic text around the head, or a UI action (dock → click → app opens) | 0:00–0:05 / 0:00–0:08 |
| 2 | **Myth / problem** | "Koʻpchilik… lekin aslida…" (most people think X, but really…) | The people who don't know (person icon, a label); the myths around the logo, struck out; the "but really" split left and right of the head | 0:02–0:16 / 0:08–0:29 |
| 3 | **Promise** | "Agar videoni oxirigacha koʻrsangiz…" (if you watch to the end) | YouTube watch page with the footage inside, or a progress line | 0:05–0:12 / 0:29–0:33 |
| 4 | **Outline** | "Bugungi videoda: … nima, qanday ishlaydi, qanday foydalanish" (today: what it is, how it works, how to use it) | Numbered list card on the saturated surface, one item per spoken item | — / 0:33–0:44 |
| 5 | **Why it matters** | Big facts about the tool (revenue, users, growth) | Full-screen counters, comparisons, logos | 0:16–0:58 / 1:15–2:36 |
| 6 | **Who I am** | "Ismim…, … asoschisiman" (my name is…, founder of…), years in IT, project counts, results with AI | Name lower third → company website → years as a huge number behind the head → before/after counters | 1:01–1:22 / 0:44–1:15 |
| 7 | **Climax line** | "Buni hammasiga sabab…" (the reason for all this) | One-word full-screen cuts, then a brand title card | 0:53–1:01 / — |
| 8 | **Motivation** | "Top 1 %", "you'll be ahead" | **Plain speaker**, only camera cuts | 1:35–1:59 / 2:36–3:05 |
| 9 | **Section start** | "Xoʻp, boshlaydigan boʻlsak…" (OK, let's start) / "Buni bir nechta yoʻli bor" (there are several ways) | Question card → numbered tiles 1, 2, … at the side → a UI card for each item | 1:59– / 3:05– |

Sections can come in any order (Claude puts the facts before "who I am"; ChatGPT puts them after). Use whichever order the user speaks in.

### 1.2 The dictionary: when he says X, he shows Y

This is more specific than the generic table in `MASTER_PROMPT.md`, and wins over it for this style.

| When the speaker says… | Show | Where | Examples |
|---|---|---|---|
| the product name, first time in a section | Brand logo tile pops (rotation settle), or the logo split either side of the head | beside the head / centre | Claude 0:07.5, ChatGPT 0:08.1 |
| "koʻpchilik", "hamma", "odamlar" (most people, everyone, people) | White person or group glyph icons | takeover | Claude 0:02, 0:35 |
| a label for those people ("eshitgan", "bilmaydigan": "have heard", "don't know") | Pill or label next to the icon | next to the icon | ChatGPT 0:09.5, Claude 0:02.4 |
| a list of myths or complaints | Phrases appear around the logo one by one, each struck out by a red scribble | takeover | ChatGPT 0:17–0:27 |
| "lekin aslida…" (but really) | Two short text blocks, left and right of the head | over the footage | ChatGPT 0:27 |
| a question **he imagines the viewer asking** ("siz soʻrashingiz mumkin…", "you might ask") | Chat bubbles stacking up | beside the head | Claude 0:13 |
| a question **he answers next** (section heading) | The question as big text | full screen or top-left | Claude 1:59, ChatGPT 1:09 |
| "Bugungi videoda" / an outline (today's video) | Numbered list, zooming to each item as he says it | full screen | ChatGPT 0:33 |
| "bir nechta yoʻli bor" (there are several ways) | Number tiles 1, 2, …, stacked at the screen edge | right edge | Claude 2:02 |
| "birinchisi / ikkinchisi" (first, second) | That tile lights up; a UI card for that way slides up over blurred footage | centre-low | Claude 2:04 |
| an on-screen action (search, open, install, click, type) | Rebuilt UI with a cursor or typing, timed to the verb | full screen or card | ChatGPT 0:01, 0:10; Claude 2:05 |
| a money, user or record number (a fact) | Full-screen counter, or a big white number low over the footage | takeover / bottom | Claude 0:19, ChatGPT 2:07 |
| a credential number (years, projects) | Huge white number **behind the head** (person matte) | upper middle | ChatGPT 0:49, 0:52 |
| a multiplier or growth ("3–4 barobar", three to four times) | "3X→4X" behind the head + a green growth chart wiping in | behind the head + bottom | ChatGPT 1:04 |
| before → after counts (80 staff → 40) | Two icons with counters + a pile of the thing that grew (projects) | takeover | Claude 1:13 |
| a comparison across items or eras (radio, TV, Facebook) | The word with a real object replacing some letters + a "38 yil" (38 years) tag; one per item, then the winner | takeover | ChatGPT 1:37–1:58 |
| a date or historical fact | Lower-third caption with the logo | bottom-left | ChatGPT 1:23 |
| "Ismim…" (my name is…) | Name lower third | bottom-left | both |
| the company name | Website screenshot scrolling, or a site card | full screen / right ⅔ | both |
| a single stressed word ("hammasiga", "sabab": "all of it", "the reason") | That word alone, full screen, cut exactly on it | takeover | Claude 0:53 |
| "videoni oxirigacha" (to the end of the video) | YouTube page, or a red progress line drawn along the desk | full page / desk | both |
| a category ("sunʼiy intellekt", AI tools) | A row of that category's app icons | takeover | ChatGPT 0:58 |
| "bepul / pro", or tariffs (free / paid plans) | Plan tags + a cursor clicking the one he means | top-left | ChatGPT 3:11 |
| motivation, filler, connecting sentences | Nothing: plain speaker | — | — |

### 1.3 Rhythm rules

- **Density:** about **10–12 beats per minute** in the first 1.5 min (one every 4–5 s), then thinner. Long plain stretches (10–30 s) are fine during motivation.
- **Screen time:** about **35–40 %** full-screen takeovers, **25 %** overlays on the footage, **25–40 %** plain speaker.
- **Takeover length:** 2–10 s, as long as its sentence. Back-to-back takeovers are fine only when they are one idea (myth cloud → zoom → next myth). Otherwise return to the speaker between ideas.
- **Timing on the word:** text starts on its spoken word and finishes by the word's end. Pops land 0–2 frames early. Clicks land exactly on the verb.
- **Overlays outlive cuts:** numbers and captions stay on screen across camera cuts and punch-ins.
- **Variety:** never use the same visual twice in a row. Alternate the light and saturated surfaces, and alternate takeover and overlay.
- **Exits:** a graphic leaves when its idea ends: a hard cut, a slide-down, a whip push, or a fade with the next cut. Nothing lingers empty.

### 1.4 Writing the scenario for new footage

Use the scene format and templates in `MOTION_SCENES.md` §4. In short:


1. Transcribe with Gemini (`transcribe_gemini.py`, word timings).
2. Split the transcript into the §1.1 sections. Mark the motivation and filler sentences **plain**.
3. In each remaining sentence, find triggers from §1.2. Pick the strongest one per sentence (one beat per idea, not per word).
4. Choose takeover or overlay to keep the §1.3 ratios and alternation.
5. Pick the theme (§2.1) from the video's main product.
6. Write `_work/<job>/motion_scenario.md`, one scene block per moment (Said / Visual idea / Design / Motion / Exit), as in `MOTION_SCENES.md` §4. Then add a one-line-per-scene summary table for the chat.

---

## 2. How he designs

### 2.1 Theme = the product's brand colour

Every video gets **two surfaces**: one light and one saturated, both derived from the brand. Accents come from the brand's own logo colours.

| Token | Claude theme | ChatGPT theme | New brand (recipe) |
|---|---|---|---|
| Light surface | White grid paper `#ffffff` + `#e5e5e5` lines (cell 6.75 % of width) | Mint-white `#f4faf8` + soft blobs `#74c8a6`→`#b0dfcd` | White, plus grid **or** 2 soft blobs tinted ~30 % toward the brand colour |
| Saturated surface | Blue crumpled paper `#67a4d8` (folds `#4388c7`→`#7ab2e2`) | Deep green `#16855b`→`#23a575` + soft top-left light | Brand colour, darkened 25–35 %, with a soft light falloff, plus a faint watermark (logo or "?") |
| Text on light | Blue `#178fcc` | Dark `#292f2c` | Brand-dark or near-black |
| Text on saturated / footage | White | White `#f4fcf6` | White |
| Brand accent | Orange `#d97757` (starburst) | Green `#2aba85` (icon) | The logo's colour |
| Signal accents | Chat bubble `#1b90ce`, red line `#cf1328` | Label `#5671f8`, chart `#52fd91`, strike dark red | Keep a blue label, a red strike and a bright green "growth" |
| Font | **Urbanist** (ExtraBold/Black + Bold Italic) | **Manrope** (Medium + Light) | Pick one geometric sans per video |

If the video isn't about one product, use the ChatGPT (mint and green) theme for "AI in general" or the Claude (blue paper) theme for business topics. Ask at the style-frame stop.

### 2.2 Components (one draw function each in `render.py`)

| Component | Spec |
|---|---|
| **Logo tile** | Coloured rounded square (radius ~22 %) on a white keycap tile with a soft large shadow; on footage, a white tile with a dark logo |
| **Glyph icons** | Flat white person, group, folder or blueprint on saturated; thin blue line icons on light |
| **Big number** | White, Light/Regular, 9–11 % of frame height, low centre or top-left over the footage |
| **Behind-head number** | White ~70 % opacity, 22–25 % of frame height, masked by a person matte |
| **Pill / label** | Squared rounded rectangle, brand blue, white Medium text |
| **Number tile** | White square ~7 % of width, coloured numeral, thin paper or colour frame |
| **Chat bubble** | Full pill radius, tail bottom-left, brand blue, white text 3 % of frame height |
| **Lower third** | Full-width strip (Claude) **or** text only with an icon (ChatGPT), bottom 15 %, left-aligned at 4–13 % |
| **UI card** | White rounded card in a frame (paper or hairline), over **blurred** footage |
| **Rebuilt UIs** | Dock (frosted glass), app window + circular speaker PiP, composer close-up, Google, YouTube page: crisp vectors, real fonts |
| **Word + object** | The word set huge, with a cut-out photo replacing the middle letters + a green tag ("38 yil") |
| **Strike scribble** | Red hand-drawn double stroke over a phrase |
| **Hand-drawn arrow** | White loop arrow, drawn on |
| **Growth chart** | Bright green line + translucent fill, bottom third |

### 2.3 Layout

- The speaker stays centred. Side text and tiles go left and right of the head. Numbers go low centre, top-left, or behind the head.
- Never cover the face with an overlay; only full takeovers replace the shot.
- Takeovers are wide canvases: lay out several ideas left to right (or top to bottom) and **move the camera** between them, instead of cutting.

---

## 3. How he animates (recipes)

Times are at 25 fps in the references; use the same seconds at 29.97.

| Recipe | Parameters |
|---|---|
| **Word blur-in** | opacity 0→1, blur 12 px→0, scale 1.04→1, 0.12–0.3 s per word, on its word |
| **Letter typing** | 0.03–0.04 s per letter; each letter fades and un-blurs; tracking tightens ~10 % as the word lands; numbers type digit by digit |
| **Icon pop** | scale 0→1.1→1 in 0.2–0.25 s, rotation 10–15°→0, tiny spark dot; group re-centres in 0.2 s |
| **Counter roll** | 0.3–1 s for small jumps, ~3 s for big ones; vertical motion blur on the changing digits; lands on the stressed number word |
| **Camera drift** | always on takeovers: 2–4 % of frame width per second |
| **Pan across canvas** | 0.4–0.6 s ease-in-out between ideas, with motion blur |
| **Snap zoom** | 1.4× in 0.1–0.15 s on a new idea; pull back to reveal everything at the end |
| **Shrink to card** | footage 1→0.6 in 0.45 s, soft shadow; exit by a whip pan (0.25 s, heavy blur) |
| **Card over blur** | card slides up 0.35 s with overshoot; footage behind blurs over 0.3 s; reverse on exit |
| **Chat bubble** | grows from the tail in 0.16 s with overshoot; the next one pushes the stack |
| **Strike** | the scribble draws in 0.3 s, staggered 0.15 s per phrase |
| **Chart wipe** | left→right 0.7 s |
| **Cursor click** | glide 0.5–0.8 s ease-in-out; press dip + ripple on the verb; non-targets dim 40 % and blur |
| **List karaoke** | the new line types at 100 %, older lines dim to 40 %, the camera scrolls one line |
| **Panel drop** | the takeover slides off the bottom in 0.5 s ease-in, revealing the footage |
| **Punch-in** | a hard cut to ×1.25 on a beat word (stands in for the reference's camera-angle cuts when the footage is one camera) |

**Not copied** (house rules): light-leak burns, glow halos, music. Use a 0.2 s white dip or a hard cut instead of a light leak.

---

## 4. Sound (no music)

- No music bed (the user adds their own music).
- Effects on arrivals only, as in the references: icon pops, the dock or UI click, list items landing, a counter landing, a takeover whoosh in.
- About 4–6 per minute. Each under ~0.15 s with no tail, peaking around −24 to −30 dB (the references sit −28 to −40 dBFS), panned toward the element's side.
