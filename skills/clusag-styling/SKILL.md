---
name: "clusag-styling"
description: "The 'claude-usage motions' montage (the clusag look) for the user's 16:9 talking-head videos in Uzbek: the speaker hands the screen to full-page B-roll on Claude's own cream page (claude.ai rebuilt, Source Serif 4 + Inter, Claude orange as the only accent), where every idea is a literal, countable object (tokens as coins flying into a counter, a tile per name, steps that tick ✓, N / 4 scores) landing on the word that names it; his video shrinks into a rounded window to open each page and opens back on his jump cuts; one small card on his face in between. One file: the user's rules, the method from a word-timed transcript to a plan, the said-to-shown move library (clusag1-5, 1cld), the kit, motion and sound constants, and the build recipe on _work/clusag_kit. Use whenever the user says 'clusag', 'claude-usage motions', 'claude usage style', 'like the Claude limit video', 'like 1cld', 'this type of montage' for a Claude course / AI tutorial / explainer clip, or starts a new clip of the Claude course (sources/Claude-Course/)."
---

# clusag-styling (the claude-usage look)

The look the user picked for explaining AI tools in their own videos, built on clusag1–clusag5 ("Claude limit, 8 lifehacks", 2026-11-03) and carried into the Claude course (1cld, 2026-11-18). In the user's words about clusag1: *"I like the way that you did the B-roll animations … the words actually being the coins and then you count them … insane. Make it so the other ones also get this type of vibe."* After 1cld: *"every this type of videos I will make this type of montage."*

Everything here runs in `D:/ai-montage` (Windows, `.venv-win`, `PYTHONUTF8=1`). The shared code is `_work/clusag_kit/kit.py`; the cleanest template is `_work/1cld/render.py`. Read `CLAUDE.md` for the environment and `STYLE.md` §7 for the full rule list; this file is the method and the kit for this one look.

---

## 1. The look in one paragraph

A locked-off talking head (him centred, a room behind) alternates with **full-frame pages in Claude's own world**: the claude.ai cream page `(245, 244, 237)`, white and cream cards with a hairline and a soft shadow, ink `#141413`, **Claude orange `#D97757` as the only accent**, green for ✓ / done, red only for "wrong / not / out". Headings and big numbers in **Source Serif 4**, UI in **Inter**. Real logos (the user's files) bare with a soft drop shadow; Lucide line icons for things. Each idea becomes **a thing you can count** that lands on its word: coins, tiles, steps, bars, a score. Motion is **smooth and continuous**: one soft entrance, soft exits, no overshoot, his video shrinking into a window to open a page and opening back out of one. About **70–80 % of the clip is B-roll**; between pages his face carries **one small card or pill** beside the head. No glow, no neon, no gradients, no emoji, no mascots.

## 2. The user's rules for this look (from feedback; non-negotiable)

| Rule | From |
|---|---|
| **B-roll has to be B-roll.** An idea gets a full page, not a card beside his face. A chapter ("birinchi lifehack…", "3 xil yoʻl") is a full chapter page: the number lands big, then the title, then the idea in motion. For every chapter, not only the first | clusag1 v1 → v2 |
| **Make the abstract thing literal and count it**: tokens are coins that fly into a counter; names are tiles; steps tick ✓ with "2 / 3"; a race ends 4 / 4 vs 2 / 4. Prefer full pages to cards on his face | clusag1 |
| Every element lands on the word that names it (start 0.04–0.1 s before). Uzbek puts the verb last: strikes, ✓ and verdicts wait for the verb | all |
| Smooth and continuous, never "fast and slow, fast and slow": one soft entrance (fade + 50 px rise + 0.95 → 1, ease-out), no overshoot, no twist pops | 90sec, cldinst1 v2 |
| Flat colours. No neon, bloom, glow, purple/magenta or any gradient. "AI style" means plain | 1.1, 90sec |
| Borrow the product's own design language: claude.ai rebuilt (rail, composer with "Opus 5.5" chip and orange send, cream user bubbles, the spark + skeleton lines for replies); a generic white card is "AI slop" | rea3, clusag |
| Logos and icons bare and big, soft shadow, no white tile, no sticker edge, no label under characters. A row of rival logos uses one matched set (cl1's squircles) | 1.3, 1.1b |
| Don't leave him on screen with nothing: each face stretch gets one card, pill or caption beside the head. Greetings ("assalomu alaykum") and anything the user marks stay plain | cldinst1 v2, rea3 |
| His head is off-limits; only a full page covers him | all |
| Text he quotes goes on screen verbatim (slang too); fix only obvious typos and say so. List every on-screen line that is **my** wording in the plan and the notes | cl1 |
| Don't invent numbers, scores, prices or quotes. When he states something wrong (a date, an order), show it as he says it without the wrong detail (no years) and tell the user | clusag5, 1cld |
| The user's own accounts and channel with their real pictures and numbers from their screenshots, never crops of the footage | cldinst1 v2 |
| A plan goes out with a default beside every question; the user approves with a bare "yes" (or by sending the missing asset); build with the defaults and list them again on delivery | CLAUDE.md |
| When the user overrides what he says (1cld: "make it 4 ways not 3"), do what the user says, note it in the code comment and the notes, mention the mismatch in one line | 1cld |
| Ask for assets in plain words and only what's needed; build with a stand-in and say so | art1 |
| Several 4K renders at once ran the PC out of memory: render in chunks, check free RAM, queue with `_work/render_queue.py` when other sessions render | clusag |

## 3. Method: from the clip to a plan

1. **Probe the source** (`ffprobe`): size, fps, frame count, length, voice peak (`volumedetect`). Look at stills every ~10 s plus the first and last frame (a contact sheet at 960 px).
2. **Find his jump cuts**: `ffmpeg -i SRC -vf "scale=480:-1,scdet=threshold=6,metadata=print:file=scd.txt" -an -f null -`, sort by score, and confirm the top ones on before/after stills. Locked-off talks cut at sentence ends with subtle position jumps (1cld: 18.49, 39.47, 49.18). **These are where his face comes back.**
3. **Measure the head zone** at 4K (1cld: x ≈ 1500–2450 with sway, top y ≈ 270, chin ≈ 1050). Left zone x ≈ 160–1360, right zone x ≈ 2540–3720; check what's behind (a bright lamp, a monitor).
4. **Word times**: `audio16k.wav` → Gemini text if the key works (it has been dead since 2026-11-12), else faster-whisper large-v3 on GPU (`whisper_segments.py`; `import torch` first and add torch/lib as a DLL dir; pass samples, not a path). Run it twice: without a prompt (complete but Cyrillic-ish) and with a neutral Uzbek Latin prompt (Latin, but it may swallow the start). Correct by hand into `make_text.py` → `text.json` (phonetic spellings in `PHON` for MMS: Claude → "klod", ChatGPT → "chatjipiti", Anthropic → "antropik", SMMchik → "esememchik") → `align_mms.py audio16k.wav text.json transcript.txt`. List the words you're unsure of; ask only about the ones that go on screen.
5. **Cut the talk into stretches.** F = his face with one small object; B = a full page.
   - **B** for anything that explains, lists, compares, defines, counts, shows a process or promises a result.
   - **F** for a greeting, a question to the viewer ("Nima uchun aynan Claude?"), a short contrast ("oddiy chat emas"), a transition line ("keling, gaplashaylik"), a call to action.
   - Aim for 70–80 % B. A B can hold several scenes (push between them).
   - **Timing a B:** the window-in (0.78 s) starts ~0.4–0.6 s before the first word the page must show, so the page is revealed as the word lands; the window-out (0.55 s) **ends exactly on his next jump cut**, so the face comes back under the cut. A B that runs to the end of a clip is held (the next clip opens on it).
6. **Turn each sentence into a scene** with the move library (§4): the noun becomes the object, the verb becomes the motion, the sentence shape becomes the layout (a list → tiles in a row; "A vs B" → lanes; "made by" → arrow; "after A and B" → a line; "level" → a ladder; "N ways" → the chapter number + N slots). One beat per idea; a roll call (names, items, numbers) gets one landing per name.
7. **Write `_work/<clip>/motion_scenario.md`**: source facts, the look, a table *time | his words | what's on screen*, sound, **what we need** (assets: have / missing + the stand-in), **defaults** (output folder, the ending, model names, my wording), build steps. Send it and stop for approval.

## 4. Said → shown (the move library)

Copy from the named folder; the function names are in its `render.py`.

### Opening, chapters, structure

| When he says… | Move | Code |
|---|---|---|
| "in this course / video you'll learn X" | cream course card beside the head: small orange "K U R S", Claude tile + serif name on its word; the card grows and a dashed "Sizning sohangiz" slot lands, turns green with ✓ on the verb | `1cld` `f1_card` |
| "lifehack N: title" / any numbered chapter | **chapter page**: the navigator tiles on top (earlier ✓, current orange), the serif number lands at 1500 px in the middle and glides left to 1150 px, orange label + 220 px serif title build, the idea animates under it | `clusag1` `draw_chapter_page`, `clusag_kit` `chapter_page` |
| "you can do it in N ways" (listed next clip) | the chapter number move with N dashed numbered "?" slots; held to the end | `1cld` `s_three` (`N_WAYS`) |
| "these N lifehacks" (recap) | a grid of every chapter's card, ✓ in a wave | `clusag5` `s_recap` |
| "there's more, I'll make a video" | the topics (a file, a folder) fly into a "Keyingi video" card | `clusag5` `s_next` |
| a series of N parts | the N-tile navigator docked top-left on his face; current orange, done ✓ | `clusag_kit` `nav_tile`, `clusag5` `nav_face` |
| "over this course / after the course" | "Claude kursi" pill (book icon) whose track fills on the words, ✓; it comes back later | `1cld` `kurs_bar` |

### People, fields, products

| When he says… | Move | Code |
|---|---|---|
| "doctor, teacher, X… no difference, any field" | a white tile (Lucide icon + name) per profession on its word; orange "=" between them on "no difference" + an ink "Farqi yoʻq" pill; the row glides into a ring of 15 fields (equal arc-length slots) as the rest fill in dim; Claude lands in the middle, lines with running dots draw out, ✓ wave | `1cld` `s_roles`, `role_tile`, `ring_slots` |
| "X's models are among today's best" | X's tile; its models slide out as a picker menu ("Opus · Sonnet · Haiku", no versions) on "models"; push to a shelf of rival logos, X in the middle rises with an orange ring on "best", a crown stamps on "top", ✓; no scores | `1cld` `s_models`, `s_shelf`, `logo_ring` |
| "X is made by company Y" | X lands, moves aside as Y's mark lands; an arrow draws Y → X on "made by"; a tag chip on the noun | `1cld` `s_origin` |
| "it came out after A and B" | a line with dashed slots; A, B, then X land in order on their names (no dates unless he says them) | `1cld` `s_origin` |
| "people use the big model even for simple jobs" | a task card → model chips; coins pour across into a counter that turns red | `clusag4` `anim_overkill` |
| "model A is cheap and fast, B smarter, C best but slow" | the models table: columns unlock by plan (lock icons), speed and brains as segmented meters, price as coins, "Top" crown | `clusag4` `page_models` |
| "for X use A at effort E; for Y use B…" | the jadval: one row per kind of task → model chip → effort chip (five bars) → coins; ★ TAVSIYA stamp | `clusag4` `page_jadval`, `model_chip`, `effort_chip` |
| "Pro $20 vs Max $100" / a higher plan gives more | two plan cards; the cheaper one's bar stretches to full with a tick at its old width, ✓ | `clusag1` |

### The product working (claude.ai rebuilt)

| When he says… | Move | Code |
|---|---|---|
| "it's an assistant / an agent that helps you" | claude.ai page (rail + composer), the column drawn 1.22× so it fills the frame: "Agent" chip; a task types and sends; the skeleton reply grows into an Agent panel whose steps spin then ✓ on the words, "3 / 3"; green "Bajarildi" | `1cld` `s_agent` |
| "it works better than A or B" | three lanes with the same 4 steps; X ticks to 4 / 4 and turns green while the others stall with spinners; each logo rings on its name; the others dim at the end | `1cld` `s_race` |
| "do it in one prompt, not piece by piece" | two lanes: the split parts each re-read the context and stack coins; the single prompt reads once, ✓, three coins | `clusag2` `s_race`, `lane_frame` |
| "it re-reads every message from the start" | the thread page: an orange read line sweeps top to bottom, each message lights, the token counter rolls | `clusag1` TK1 (`draw_thread(sweep=…)`) |
| "your Nth message costs N× the first" | a thread card: numbered messages stack, cost bars grow in a wave, the Nth turns orange, "11× qimmat" | `clusag1` `draw_hook` |
| "N words are M tokens" | the composer types the sentence, the words get numbers, it re-splits into pastel token chunks, "4 soʻz → 6 token" | `clusag1` TK2 |
| "each message costs more than the last" | the staircase: bar n = n blocks, re-read ones grey, the new one orange | `clusag1` TK3 |
| "edit the message instead of sending a new one" | cursor onto the bubble, ✎ + "Edit" tooltip, click; the bubble opens into an edit box, old text deletes, new types, Save, "‹ 2 / 2 ›", the reply regenerates | `clusag1` `page_tk5` |
| "open a new chat every 20–30 messages" | a chat fills (an "N xabar" pill rolls to 30, red), the column swaps for a fresh one, ✓; the cursor clicks the rail's New chat | `clusag2` `s_chats`, `s_new` |
| "ask for a summary and paste it into a new chat" | the thread folds into a Xulosa card, the counter drops; copy → paste into a fresh chat | `clusag2` `summary_card`, `s_sum` |
| "upload the files to a Project once / it's kept as a cache" | files drop into Project knowledge, "1 marta oʻqildi", folded into a "kesh" box that lights on every message; one book re-read in four chats costs four stacks | `clusag2` `s_project`, `s_kesh`, `s_four`, `kesh_box` |
| "connectors stay on and eat tokens: turn them off" | composer + → Connectors list with real logos and switches; a light runs down them; each row pays a coin into the counter; switches flick off, the struck count becomes a small green one, "Tejaldi" | `clusag3` `conn_list`, `toggle`, `page_b6` |
| "set a cron job under Automation" | a Claude-styled settings window: Automation clicked, Cron jobs tab, an hour wheel rolls to the spoken hour, the task types, Save → Saqlandi | `clusag3` `b4_setup`, `b4_fire` |
| "effort is how hard it thinks" | a Low → Max slider and claude.ai's thinking block: Low finishes in 2 s with 2 coins; Max grows line by line while coins stream | `clusag4` `page_effort` |

### Limits, time, money

| When he says… | Move | Code |
|---|---|---|
| "and that eats your limit" | the limit card (Claude logo, "Limit", "5 soat" pill, meter, "N % qoldi"); coins fly into it and it takes a bite per stressed word (scalloped edge, crumbs), red "Limit tugadi" at 0; green "Tejaldi" ✓ when saved | `clusag_kit` `draw_limit`, `bite_table`, `coin_fly` |
| tokens, cost, usage of any kind | coins (`coin_disc`, `coin_stack`) flying on arcs into the token counter pill (`counter_pill`, `roll`) | `clusag_kit` |
| "say hi in the morning so the 5-hour window starts early" | an analog clock sweeps to 07:00 with the sun rising; "Salom!" sends; the window bar starts at 07:00; ten coins in the window | `clusag3` `analog_clock`, `b1_timeline` |
| "you start at 10, eat it in 2–3 hours, then wait" | the 10–15 window opens, coins eaten to 12:30, red "Limit tugadi", the rest hatched, "2 soat kutish" | `clusag3` `page_b2` |
| "on some days, at some hours" / "Mon–Fri, 17–24" | week tiles light, a week × hours grid in local time, the band fills, a coin per peak cell flies into the counter | `clusag5` `s_day`, `s_grid` |
| "at the wrong time it eats the limit faster" | a 24-hour dial with the peak sector; the hand moves in, the limit is bitten fast, ✗, the hand moves out | `clusag5` `s_clock` |
| "they posted it officially" | a skeleton post (no invented quote) with an "ofitsial" chip, lines marked on "mana shu" | `clusag5` `draw_post` |

### On his face (F stretches)

| When he says… | Move | Code |
|---|---|---|
| the viewer's question ("why only X?") | cream card on the free side: "Savol", the question word by word in serif (the product name in orange), an orange "?" disc wobbles in on "savol" | `1cld` `f2_card` |
| "not just X" / "X emas" | a white chip with an icon ("Oddiy chat"), a red strike drawn on the negating verb, the chip dims | `1cld` `f3_pill`, `clusag1` |
| "what is X and how do we use it" | a cream card: "X nima?" (logo + name in orange), "Qanday ishlatiladi?" under a hairline on the second verb | `1cld` `f4_card` |
| "the biggest mistake" / a short verdict | a red or green pill on the free side | `clusag1` |
| "like and subscribe" | his real channel card (rea5's, his avatar and numbers), the cursor clicks Like and Subscribe | `clusag1`, `rea5` |
| "write it in the comments" | a YouTube comment box rises low over the chest, the comment types, Comment is clicked | `clusag5` `draw_comment` |
| "we'll climb to the level your field needs" | (a B) a staircase Oddiy chat → Assistent → Agent → Sizning sohangiz, the profession icons on the top step; Claude hops up on the verb, ✓ on each step it leaves | `1cld` `s_ladder`, `climb_pos` |

**When nothing fits:** make the noun a real object in the product's world (a file, a folder, a chip, a card, a meter), make the verb its motion (flies in, fills, ticks, gets bitten, struck, rings), and count something.

## 5. The kit (`_work/clusag_kit/kit.py`)

**Tokens:** `PAGE (245,244,237)`, `CREAM (250,249,245)`, `CREAM_2 (240,238,230)`, `WHITE`, `INK (20,20,19)`, `GREY (115,112,104)`, `MUTED (160,156,148)`, `HAIR (222,219,210)`, `ACCENT (217,119,87)`, `PEACH (247,224,214)` (lit / highlight fills), `RED (222,52,44)`, `GREEN (34,158,88)`, `SKEL (226,222,212)` (skeleton text), `TINTS` (pastel token chunks), coin colours `COIN_FACE/RIM/EDGE/DARK`. Done-green fill `(236,246,239)`.

**Type** (`kit.use(folder)` loads `fonts/` from the clip's folder): `"serif"` Source Serif 4 Display (headings 120–220 px, big numbers 1150–1500 px, card titles 140–160), `"uisb"` Inter SemiBold (labels and chips 64–100; never under ~52 px at 4K), `"ui"` Inter Regular (message text 64–80), `"bold"` / `"xb"` Inter Display (percentages). Uzbek ʻ (U+02BB) and ʼ (U+02BC) render in both.

**Components:** `card` (+ `soft_shadow`), `card_head`, `pill`, `chip` (with a Lucide icon), `counter_pill`, `badge` (✓ / ✗ disc that settles), `tick`, `draw_on` (stroke draw-on), `icon` (Lucide SVG from `src/lucide/`), `draw_sprite` (an asset PNG with the soft shadow), `draw_rail` / `draw_page_base` (claude.ai page), `composer` (+ `typed_at`, `send_button`), `Msg` / `draw_thread` (read sweep) / `mini_thread_card`, `draw_cursor`, `copy_icon`, `draw_limit` (+ `bite_table`), `nav_tile` / `chapter_nav` / `chapter_page`, `coin_disc` / `coin_stack` / `coin_fly` / `roll`, `file_icon`, `folder`, `kesh_box`, `push_scenes`, `ring_burst`, easing (`smooth`, `ease_in_out`, `ease_out_quart`, `ease_out_back`, `bump`, `keys`), `enter` / `shown` (the soft entrance). 1cld adds `put` (place + entrance + exit about a point), `dashed_rrect`, `spinner`, `done_disc`, `logo_ring`, `role_tile`, `ring_slots`, `kurs_bar`.

**Assets:** Claude's orange tile `claude.png` (fixed copy, `_work/clusag5/assets/`); the matched squircle AI logos `ic_claude / ic_chatgpt / ic_gemini / ic_grok / ic_deepseek / ic_kimi / ic_perplexity` (`_work/cl1/assets/`); the Anthropic A\ mark cut out at 844×600 (`_work/1cld/assets/anthropic.png`, from `logos/anthropic.png`); Notion and Calendly crops (`_work/clusag3/assets/`); his avatar and YouTube icons (`_work/clusag5/assets/`); about 75 Lucide icons spread over `_work/*/src/lucide/` (collect them with `glob` in `prep.py`, as 1cld does). New Lucide icons are a download: ask first.

## 6. Motion constants

| Move | Values |
|---|---|
| Entrance (`enter`) | 0.6–0.7 s; alpha over the first 45 %, rise 50 px → 0 and scale 0.95 → 1 on ease-out quart; start 0.04–0.1 s before the word; groups stagger 0.03–0.12 s |
| Exit | 0.45 s: fade (smooth), sink 40 px, scale → 0.97 |
| Face → page (`TIN`) | 0.78 s: his frame (with its overlays) scales 1 → 0.5 about the centre into a rounded window (r up to 90), dissolving from 35 % of the move; the page is already drawn under it |
| Page → face (`TOUT`) | 0.55 s: the window grows 0.5 → 1 and becomes opaque in its first half; **ends on his jump cut** |
| Scene → scene in a page (`push_scenes`) | 0.6 s ease in-out: the old slides 55 % of the width left and fades, the new comes in from the right |
| Glides inside a page | 0.6–0.8 s ease in-out (a row → a ring, a logo moving aside, the number gliding left) |
| Chapter number | lands at 1500 px (scale 0.85 → 1 + the entrance), glides to 1150 px at (760, 1200) on the next word; label at (1380, 700), title at (1380, 930) |
| ✓ badge | 0.3 s, scale 1.25 → 1, the tick draws on from 0.08 s |
| Strike | a red line drawn left → right in 0.22 s on the negating verb, then the object dims to ~60 % |
| Typing | the whole string over its spoken span (`typed_at`), orange caret blinking at 2.4 Hz |
| Hops / steps | 0.26 s per hop on an arc (170 px up) |
| Spinners | an orange 270° arc turning 420°/s |
| Motion blur | sub-frames over a half-frame shutter, only inside `MOVES`: 8 samples for window moves and pushes, 6 for glides, 4 for hops |

Things to read **hold still**. Leave no page empty for more than ~0.7 s after it opens: move the window-in later instead.

## 7. Layout (3840×2160)

- Face cards: left zone x 160–1360 or right zone x 2540–3720, top y ≈ 380–420, about 1160–1200 × 560–760; one per face stretch; alternate sides between stretches when it helps.
- Pages use the whole frame: rows of 4–5 tiles 520 px wide (gap 110), rings with rx 1500 / ry 650 about (1920, 950), lanes 1060 × 1780, steps 840 wide. If the claude.ai column looks sparse, draw it 1.2–1.3× about (CX, 1080) and move the composer up.
- A course / progress bar low centre at y ≈ 1880–1890, 2300 wide.
- The claude.ai rail is 150 px on the left; its content centre is `CX = 1995`, the chat column `COL_X, COL_W = CX - 850, 1700`.
- Minimum sizes at 4K: labels ≥ 52 px, chips 64–100 px, heroes 420–600 px, logos in rows 420–440 px, icons in tiles 42 % of the tile.

## 8. Sound (`sfx.py`, clusag5's synths, times from `render.SFX`)

`swish` on every window move and push, `pop` on arrivals, `thump` on a big landing (a hero, a stamp, a crown, the chapter number, a red strike), `tick` on counted items and steps (not on every one when there are many), `click` on Send / Save / toggles / Like, `ding` on each ✓ moment and "Tejaldi", `bite` on each limit bite, `scratch` under a red strike, `clunk` for a plug-in. Density **0.75–1.1 per second** (clusag3 0.75, clusag5 1.0, 1cld 1.1). Levels: pops and ticks −30 to −35 dB, clicks −26, thumps −27 to −29, the mix peaking ≈ −25 dB under a voice at −1.4 dB; pan toward the element's side (±0.3–0.6). Voice never ducked.

## 9. Build recipe

1. **Folder** `_work/<clip>/`: `prep.py`, `render.py`, `sfx.py`, `make_text.py`, `align_mms.py`, `whisper_segments.py`, `text.json`, `transcript.txt`, `motion_scenario.md`, `assets/`, `fonts/`, `src/lucide/`, `prev/`.
2. **`prep.py`** (copy `_work/1cld/prep.py`): copy the clusag fonts, `claude.png`, the squircle logos and every Lucide icon the scenes use; cut out any opaque logo (ink coverage → ×6 bicubic upscale → threshold → 2× box down = a sharp alpha mask).
3. **`render.py`** (copy `_work/1cld/render.py`; keep everything from `# ---- frame` down as it is):
   ```python
   SP = os.path.dirname(os.path.abspath(__file__))
   sys.path.insert(0, os.path.join(os.path.dirname(SP), "clusag_kit"))
   import kit
   from kit import *
   SP = os.path.dirname(os.path.abspath(__file__))   # `import *` brought the kit's own SP
   kit.use(SP)
   ```
   Then: `SRC`, `NFRAMES`; the **timeline block** (one constant per beat, each commented with its word, B stretches as `(start, end)` with `TIN, TOUT = 0.78, 0.55`, the last one `(t, 999.0)` if held); `MOVES`; `SFX`; the scene functions (`s_*`, each starts with `page(c)` or `draw_page_base(c)`); the face overlays (`f*_card`, each gated to `t_in <= t < next_B_start + TIN`); `STRETCHES = [(B, [(t0, s_a), (t1, s_b)]), …]`; `face_overlays` calling every face card.
4. **Preview**: `python render.py sheet NAME t1 t2 …` (12 times a sheet; full-size stills land in `prev/s_<t>.jpg`). Check every scene at its busiest moment and in mid-move, and read the stills **at full size** (crop with PIL); fix sizes and collisions before the full render.
5. **Full render**: check free RAM (`Win32_OperatingSystem.FreePhysicalMemory`) and running renders first. Render 3–4 chunks in parallel, `python render.py full chunkN.mp4 f0 f1` (frame ranges), each logging to `render_N.log`; a 68 s clip took ~55 min wall-clock in 3 chunks (the chunk with the most window moves and pushes is the slowest). Join with the concat demuxer (`-c copy`) into `video_noaudio.mp4`. Encode tags: `setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709` in the encode `-vf` (the bundled ffmpeg ignores `-color_*`).
   - **Changing one late scene:** find the last keyframe before it (`ffprobe -show_entries packet=pts_time,flags`), stream-copy the earlier frames of that chunk (`-c copy -frames:v K`), re-render only from that frame, re-join, and check a frame on the cut is identical (md5 of the decoded frame).
6. **Sound**: `python sfx.py` → `sfx.wav`.
7. **Mux** into `output/<series>/`: `<clip>_montage.mp4` (voice + sfx through `amix=inputs=2:duration=first:normalize=0`, AAC 256k 48 kHz) and `<clip>_montage_no-sfx.mp4` (`-c copy`). Don't use `-shortest` (it dropped end frames on clusag).
8. **Checks**: decoded frame count of both files (`ffprobe -count_frames`), size / fps / length like the source, voice peak; untouched frames against the source (Y, frame i to i and i+1; this ffmpeg needs `-fps_mode passthrough`, not `-vsync`); a contact sheet from the delivered file with frames on both sides of every chunk seam. Say plainly what was not checked (not watched in real time, the mix not listened to).
9. **Docs**: `files/<clip>_montage_notes.md` (brief, files, transcript doubts, look, timeline, my wording, sound, render and checks, feedback); rows in `INDEX.md` §2, §3, §5 (+ §6 for new assets); new moves in `STYLE.md` §8 and new rules in §7; add any proven move to §4 of this file and to its changelog (both copies).

## 10. Checklist

- [ ] Source probed, first/last frames seen, jump cuts found and confirmed, head zone measured
- [ ] Word times aligned; unsure on-screen words asked about
- [ ] 70–80 % B-roll; every face stretch has one object; the greeting is plain
- [ ] Every page opens on a word and every face return sits on a jump cut
- [ ] Each idea is literal and counted; nothing invented (numbers, scores, quotes, dates)
- [ ] Only Claude orange as the accent; no glow or gradient; logos bare, rows matched
- [ ] Plan sent with defaults and an asset list; approved
- [ ] Sheets checked at full size; no collisions; nothing under 52 px
- [ ] Sounds ~1 per second, mix ≈ −25 dB
- [ ] Both files: frame count, length, levels, untouched-frame match, seams
- [ ] Notes + INDEX + STYLE updated; defaults listed again on delivery

## 11. Sources

`files/clusag1_montage_notes.md` … `clusag5_montage_notes.md` (the lifehack series: the look's origin and the user's feedback), `files/1cld_montage_notes.md` (the first clip of the Claude course in this look), `_work/clusag_kit/kit.py`, `_work/clusag1–5/render.py`, `_work/1cld/render.py`, `STYLE.md` §2 (clusag, cld rows), §7, §8.

## Changelog

- 2026-11-18: written after 1cld, at the user's request ("make a skill so every this type of videos I will make this type of montage"). Covers clusag1–5 and 1cld.
