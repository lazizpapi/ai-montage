---
name: "clusag-styling"
description: "The 'claude-usage motions' montage (the clusag look) for the user's 16:9 talking-head videos in Uzbek: the speaker hands the screen to full-page B-roll on Claude's own cream page (claude.ai rebuilt, Source Serif 4 + Inter, Claude orange as the only accent), where every idea is a literal, countable object (tokens as coins flying into a counter, a tile per name, steps that tick ✓, N / 4 scores) landing on the word that names it; things are drawn as layered objects with real contents and move like objects (damped springs, one camera over a page), never line icons in tiles or skeleton bars; his video shrinks into a rounded window to open each page and opens back on his jump cuts; one small card on his face in between. One file: the user's rules, the method from a word-timed transcript to a plan, the said-to-shown move library (clusag1-5, 1cld-9cld, the claude-course clips), the kit, motion and sound constants, and the build recipe on _work/clusag_kit. Use whenever the user says 'clusag', 'claude-usage motions', 'claude usage style', 'like the Claude limit video', 'like 1cld', 'this type of montage' for a Claude course / AI tutorial / explainer clip, or starts a new clip of the Claude course (sources/Claude-Course/)."
---

# clusag-styling (the claude-usage look)

The look the user picked for explaining AI tools in their own videos, built on clusag1–clusag5 ("Claude limit, 8 lifehacks", 2026-11-03) and carried into the Claude course (1cld, 2026-11-18). In the user's words about clusag1: *"I like the way that you did the B-roll animations … the words actually being the coins and then you count them … insane. Make it so the other ones also get this type of vibe."* After 1cld: *"every this type of videos I will make this type of montage."*

Everything here runs in `D:/ai-montage` (Windows, `.venv-win`, `PYTHONUTF8=1`). The shared code is `_work/clusag_kit/kit.py`; the cleanest template is `_work/1cld/render.py`, and **the template for how things are drawn and how they move is `_work/5ccd/render.py`** (§6 "Drawing and motion craft"). Read `CLAUDE.md` for the environment and `STYLE.md` §7 for the full rule list; this file is the method and the kit for this one look.

---

## 1. The look in one paragraph

A locked-off talking head (him centred, a room behind) alternates with **full-frame pages in Claude's own world**: the claude.ai cream page `(245, 244, 237)`, white and cream cards with a hairline and a soft shadow, ink `#141413`, **Claude orange `#D97757` as the only accent**, green for ✓ / done, red only for "wrong / not / out". Headings and big numbers in **Source Serif 4**, UI in **Inter**. Real logos (the user's files) bare with a soft drop shadow. **Things are drawn as objects, not as icons in boxes**: a folder with a back, a tab and a front plate that tilts open, paper sheets with real contents, an app window that assembles; Lucide line icons only as small labels inside them. Each idea becomes **a thing you can count** that lands on its word: coins, tiles, steps, bars, a score. Motion is **smooth, continuous and physical**: things settle on a damped spring (no overshoot), lift off the page and land on it, come out of and go into each other, one camera moves over a page, a held page keeps drifting; his video shrinks into a window to open a page and opens back out of one. About **70–80 % of the clip is B-roll**; between pages his face carries **one small card or pill** beside the head. No glow, no neon, no gradients, no emoji, no mascots.

## 2. The user's rules for this look (from feedback; non-negotiable)

| Rule | From |
|---|---|
| **B-roll has to be B-roll.** An idea gets a full page, not a card beside his face. A chapter ("birinchi lifehack…", "3 xil yoʻl") is a full chapter page: the number lands big, then the title, then the idea in motion. For every chapter, not only the first | clusag1 v1 → v2 |
| **Everything has to look made, not generated.** The user: *"you have to make it better, like the elements, the drawings, everything has to be better, like maybe more natural, maybe more motion animation style … not like AI slop type."* The main thing on every page is a drawn object with weight and real contents, and it moves like an object (§6 "Drawing and motion craft", the code in `_work/5ccd/render.py`). What they call AI slop: a line icon in a white tile as the hero, grey skeleton bars where words would read, the same fade + rise on every element, a sideways push for every sentence, a page that is mostly empty cream. Better inside this look, never another look. **5ccd v2 is the approved reference** ("cool cool … everything cool nothing to change"): match that level | 5ccd, 2026-11-23 |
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
| Several 4K renders at once ran the PC out of memory: render in chunks, check free RAM, queue with `_work/render_queue.py` when other sessions render. One 4K chunk costs ≈ 2 GB (≈ 0.4 GB Python + ≈ 1.6 GB x264 encoder): with nothing else open (32 GB) run at most 7 at once, 4 when Premiere is open (2.5cc: nine left 0.9 GB free). Counting the 4K decoder and the blur buffers it is ≈ 3.9 GB a chunk (1ccd: 6 at once left 1 GB free, paging out): run 5 for a clip with many moves; cut the chunks by cost (`_work/1ccd/render_chunks.py`). For cld clips worked one session each: create `READY` for `_work/cld_queue.py` and wait for `RENDERED`; GPU steps (whisper, MMS) through `_work/cld_heavy.py` | clusag, 2cld–9cld |
| **The Claude plans are Free · Pro · Max · Ultra.** When he says the prices come later, plan cards show "$ ?" and no prices ("no nither of them shold show price"); ask before printing prices he doesn't say | 3cld v2 |
| **Paint the page under `push_scenes`** (`page(c)` before it in `scene()`): otherwise the strip between the sliding scenes shows stale pixels, black on a render chunk's first frame | 8cld v2, 7cld, 9cld |
| When a neighbour clip ends on a held page, open on it: render its last frame with its own `render.py` and cut it into sprites | 5cld |
| When the user sends a screenshot of the real product page, rebuild that page's design (glyphs, wording, prices, dark mode) and translate it into Uzbek, keeping only what he talks about | 2cld, 6cld, 9cld |
| A cleaned / enhanced voice the user sends for a clip: deliver it + the same sfx as one wav on the video's clock (measure its offset to the source audio by cross-correlation, shift and pad it, lower the sfx by the voice RMS ratio) and the sfx alone | 1ccd |

## 3. Method: from the clip to a plan

1. **Probe the source** (`ffprobe`): size, fps, frame count, length, voice peak (`volumedetect`). Look at stills every ~10 s plus the first and last frame (a contact sheet at 960 px).
2. **Find his jump cuts**: `ffmpeg -i SRC -vf "scale=480:-1,scdet=threshold=6,metadata=print:file=scd.txt" -an -f null -`, sort by score, and confirm the top ones on before/after stills. Locked-off talks cut at sentence ends with subtle position jumps (1cld: 18.49, 39.47, 49.18). **These are where his face comes back.**
3. **Measure the head zone** at 4K (1cld: x ≈ 1500–2450 with sway, top y ≈ 270, chin ≈ 1050). Left zone x ≈ 160–1360, right zone x ≈ 2540–3720; check what's behind (a bright lamp, a monitor).
4. **Word times**: `audio16k.wav` → Gemini text if the key works (it has been dead since 2026-11-12), else faster-whisper large-v3 on GPU (`whisper_segments.py`; `import torch` first and add torch/lib as a DLL dir; pass samples, not a path). Run it twice: without a prompt (complete but Cyrillic-ish) and with a neutral Uzbek Latin prompt (Latin, but it may swallow the start). Correct by hand into `make_text.py` → `text.json` (phonetic spellings in `PHON` for MMS: Claude → "klod", ChatGPT → "chatjipiti", Anthropic → "antropik", SMMchik → "esememchik") → `align_mms.py audio16k.wav text.json transcript.txt`. List the words you're unsure of; ask only about the ones that go on screen. For a garbled span, run whisper again as Russian, Turkish or Kazakh (`_work/2cld/whisper_lang.py`, `_work/6cld/whisper_ru.py`): loanwords ("inkognito", "poisk", "Excalidraw") come out readable. Whisper ran ~0.35 s early on 2cld: check MMS against the silences before timing beats.
5. **Cut the talk into stretches.** F = his face with one small object; B = a full page.
   - **B** for anything that explains, lists, compares, defines, counts, shows a process or promises a result.
   - **F** for a greeting, a question to the viewer ("Nima uchun aynan Claude?"), a short contrast ("oddiy chat emas"), a transition line ("keling, gaplashaylik"), a call to action.
   - Aim for 70–80 % B. A B can hold several scenes (push between them).
   - **Timing a B:** the window-in (0.78 s) starts ~0.4–0.6 s before the first word the page must show, so the page is revealed as the word lands; the window-out (0.55 s) **ends exactly on his next jump cut**, so the face comes back under the cut. A B that runs to the end of a clip is held (the next clip opens on it).
   - **No jump cut in the take** (2cld, 3cld, 4cld, 6cld, 8cld): one long B with pushes beats a 1–2 s face return; put a face return in his longest pause before a new sentence (RMS envelope in 50 ms steps), or hold the last page to the end. 85–91 % B is fine then.
6. **Turn each sentence into a scene** with the move library (§4): the noun becomes the object, the verb becomes the motion, the sentence shape becomes the layout (a list → tiles in a row; "A vs B" → lanes; "made by" → arrow; "after A and B" → a line; "level" → a ladder; "N ways" → the chapter number + N slots). One beat per idea; a roll call (names, items, numbers) gets one landing per name.
7. **Write `_work/<clip>/motion_scenario.md`**: source facts, the look, a table *time | his words | what's on screen*, sound, **what we need** (assets: have / missing + the stand-in), **defaults** (output folder, the ending, model names, my wording), build steps. Send it and stop for approval.

## 4. Said → shown (the move library)

Copy from the named folder; the function names are in its `render.py`.

### Opening, chapters, structure

| When he says… | Move | Code |
|---|---|---|
| "in this course / video you'll learn X" | cream course card beside the head: small orange "K U R S", Claude tile + serif name on its word; the card grows and a dashed "Sizning sohangiz" slot lands, turns green with ✓ on the verb | `1cld` `f1_card` |
| "lifehack N: title" / any numbered chapter | **chapter page**: the navigator tiles on top (earlier ✓, current orange), the serif number lands at 1500 px in the middle and glides left to 1150 px, orange label + 220 px serif title build, the idea animates under it | `clusag1` `draw_chapter_page`, `clusag_kit` `chapter_page` |
| "let's go through these one by one" | a small strip of the items' icons landing one by one, item 1 lit orange with its name, held (the next clip opens on item 1) | `3cld` `f2_card` |
| "we'll look at that in the next lesson" | a "Keyingi dars" card slides in and the topic flies into it as a row; it counts topics across the clip | `9cld` `next_card`, `topic_chip` |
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
| "say you have some subject … say, biology" | a "Siz" tile, a dashed "?" slot that fills as "Fan", an arrow "oʻqiysiz"; the card turns into the named subject (drawn icon) on its word; then the materials drop in from above, a "N ta darslik" chip counting | `4cld` `s_fan`, `dna()`, `book()` |
| "there's a feature like tools X and Y" | the tools' logos land on their names and glide into a board's tag row; the board does one thing per verb; then it **shrinks into the product's own feature tile**, the tools beside it with "=", ✓ "X'da ham bor" | `6cld` `s_board`, `board_content`, `wb_tile` |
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
| "turn on incognito / private mode" | the product's own window; a switch flips on the verb and the whole window goes dark in its incognito colours (claude.ai: page `(25, 25, 25)`, composer `(48, 48, 48)` with a dashed edge, ghost + "Inkognito") | `2cld` `browser`, `s_claude` |
| "it doesn't save what you searched / visited" | the query and the sites lift out as chips, fly into a "Tarix" card and fade as they reach it; a big serif 0 on the negating verb | `2cld` `s_google` |
| "X works the same way" | the same move on X's own page, then [A] = [B] chips | `2cld` `s_claude` |
| "if you open a new chat every time, what you gave before…" | chat cards under New chat; the cursor clicks it on each stressed word and an empty "Yangi chat" lands; the old chat's book and file light while dashed empty copies appear in each new chat, a grey "?" by Claude | `4cld` `s_chats` |
| "you go into the project and work there" | strike the new chats, the chat slides into an orange project folder, the camera dives into the folder to the Projects page; project cards; new chats drop in already holding the files | `5cld` `s_open`, `folder_parts`, `project_card` |
| "Claude keeps all the context" | the project's files and chats fly into a "Kontekst" box that counts them; Claude lands on it; an orange frame round both on "ushlab", ✓ | `5cld` `s_projects` |
| "it's automation: every day at 7 it checks my calendar" | Claude's tile in a turning loop arrow + "Avtomatizatsiya"; a clock 05 → 07 with the sun rising beside a task card (hour wheel, "Har kuni", the task types, Saqlash → Saqlandi); seven day tiles; you asleep (bed, moon, z z z) while 06:59 → 07:00 and Claude wakes; a calendar read by Claude's line, the events fly into "Bugungi rejangiz", "N ta ish" ✓ | `7cld` `loop_arrow`, `task_card`, `day_tile`, `s_night`, `s_cal` |
| "you can use model X (N times a week)" / "plan P unlocks model X" | the composer's model chip opens the model menu; X's row lights (or its padlock swings open on the verb), the cursor picks it, the chip renames; a week strip with a day lit per use | `8cld` `my_composer`, `s_fable`; `9cld` `picker`, `lock_mark` |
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
| "many of these are paid / you may not see them" | feature tiles fade to dashed ghosts on "not visible", a lock lands on each on "paid", a "Pullik" tag with a coin | `3cld` `feat_tile` |
| "depending on your plan, they open" | a Free · Pro · Max · Ultra switch whose knob glides on the words, an account chip's plan tag following; the locks open in a wave and turn ✓ | `3cld` `plan_switch`, `account_chip` |
| "I'll explain the plans later" | plan cards one by one with "$ ?" slots and skeleton rows (`SHOW_PRICES = False`) | `3cld` `plan_card` |
| "it costs $X; it shows $Y yearly; monthly it takes $X" | the plan card with an "Oylik · Yillik" toggle the cursor clicks, the price rolling between the two, month chips "1-oy −$X" dropping out | `8cld` `s_price` |
| "inside it: A, B and N % of the features; you unlock them with the plan" | a plan container, a tile per feature on its word (terminal, connector rows with switches, a ring gauge), each with a padlock; the cursor clicks the plan's button, padlocks spring open to green ✓ | `8cld` `s_inside`, `padlock` |
| "plans A, B, C cost …" (prices he says) | claude.ai's plans page rebuilt: a card per plan, the price counting up, a coin stack per card (price ÷ $20) | `9cld` `plan_card`, `s_plans` |
| "my advice: start with A, then move to B" | the plans row; the others dim, A lifts with an orange 1, a thumbs-up on "if you like it", an arrow A → B, B lifts with a 2, ✓ | `9cld` `s_plans` |
| "on Free you hit the limit in two prompts" | each prompt sends and pays a coin into the limit card, which takes a bite; red "Limit tugadi"; the composer locks | `9cld` `s_free` |
| "they posted it officially" | a skeleton post (no invented quote) with an "ofitsial" chip, lines marked on "mana shu" | `clusag5` `draw_post` |

### On his face (F stretches)

| When he says… | Move | Code |
|---|---|---|
| the viewer's question ("why only X?") | cream card on the free side: "Savol", the question word by word in serif (the product name in orange), an orange "?" disc wobbles in on "savol" | `1cld` `f2_card` |
| "not just X" / "X emas" | a white chip with an icon ("Oddiy chat"), a red strike drawn on the negating verb, the chip dims | `1cld` `f3_pill`, `clusag1` |
| "what is X and how do we use it" | a cream card: "X nima?" (logo + name in orange), "Qanday ishlatiladi?" under a hairline on the second verb | `1cld` `f4_card` |
| "before that" (putting a topic off) | a grey "Keyinroq" stamp on the face card, which then leaves | `3cld` `f1_card` |
| "after that you get a limit" (a clip ending) | a small card: green "✓ Pro" chip, Claude + serif "Limit", a meter filling on the verb, held | `8cld` `f2_card` |
| "A doesn't give you much, B gives a lot" | a card with two bars: A creeps and stops, B fills on the word, ✓ | `9cld` `f1_card` |
| "the biggest mistake" / a short verdict | a red or green pill on the free side | `clusag1` |
| "like and subscribe" | his real channel card (rea5's, his avatar and numbers), the cursor clicks Like and Subscribe | `clusag1`, `rea5` |
| "write it in the comments" | a YouTube comment box rises low over the chest, the comment types, Comment is clicked | `clusag5` `draw_comment` |
| "we'll climb to the level your field needs" | (a B) a staircase Oddiy chat → Assistent → Agent → Sizning sohangiz, the profession icons on the top step; Claude hops up on the verb, ✓ on each step it leaves | `1cld` `s_ladder`, `climb_pos` |

### Computer use (Claude at the controls)

| When he says… | Move | Code |
|---|---|---|
| "Claude can control your computer: files, apps, buttons" | a flat computer; Claude's own cursor (the arrow in Claude orange with a "Claude" tag) leaves its tile on an arc, an orange frame round the monitor + "Claude boshqaryapti"; it opens a folder, runs along the dock, opens an app, clicks three buttons; a chip per noun (Fayllar / Ilovalar / Tugmalar) ticks | `1.1cc` `s_hook`, `cl_cursor`, `monitor`, `screen_frame` |
| "you work in program X every day and a problem comes up" | a "Siz" tile, seven day tiles light, the screen lights, one window opens and its bar fills; a red "Xatolik" card on "muammo"; on the program's name the window becomes its own UI (Premiere's dark editor) | `1.1cc` `s_day`, `app_generic`, `pr_editor`, `err_dialog` |
| "we screenshot it, ask YouTube or an AI chat, fix it ourselves" | a loop of cards Muammo → Screenshot (flash, the copy flies in) → YouTube *yoki* AI chat (the copy flies in, his question types) → Oʻzingiz, an orange way back + "1-marta"; "Siz: N qadam" counts each step by hand; a second case runs the loop again in dashed slots, "2-marta" | `1.1cc` `s_loop`, `s_meta`, `fly`, `path_arrow`, `steps_chip`, `meta_page` |
| "Claude solves it by controlling the computer" | both broken windows on one screen with red ✗; Claude's cursor flies in with the frame, clicks each, ✗ → ✓; the step counter struck red, "Claude oʻzi", green "Hal qilindi" | `1.1cc` `s_claude` |
| "it's off by default, turn it on" (face) / "I'll show English, then Russian" | the setting's real row on a card, switch off, a ring pulses (no click), "Odatiy holatda: oʻchiq"; then the user's settings screenshot rebuilt dark in English (switched on) beside the other language with a dashed "?" where its switch is, both ring, "≠" + "Joylashuvi ikki xil" | `1.1cc` `f3_card`, `s_lang`, `en_page`, `ru_page` |
| "never give it files with X, Y or Z" (medical, passwords, bank) | a card per kind lands in a dashed slot on its word, each with a literal object (a pulse line, a "••••" field, a drawn bank card), an eye opens orange on "visible"; the forms (file, folder, photo) under them; the rows glide aside as Claude lands, a dashed group + an arrow to Claude on "give", struck red with a ✗ on the negating verb, his words in a red pill | `1.2cc` `s_p1`, `kind_card`, `eye`, `bank_card` |
| "it may spread it; nobody would know" | the stack slides into Claude, copies fly out on dashed lines to dashed slots; on "nobody" each copy fades and a "?" is left | `1.2cc` `s_p2` |
| "even the company says: don't give us that, don't upload it" | its skeleton notice + "ofitsial" (no quote), lines marked as he speaks; a row per verb: items → arrow → the mark / an upload tray, struck red, his verb in a red pill | `1.2cc` `s_p3`, `notice`, `no_row` |
| "so use it carefully" (an ending) | a shield + "Ehtiyot boʻling", padlocks on the sensitive items, the feature's real setting row on, ✓; held | `1.2cc` `s_p4`, `shield` |
| "today we learned to connect X to Claude; next lesson: apps" (an outro) | the setting's real row as the cable Claude → X, switched on, the cable goes orange and Claude's cursor rides it in, "Oʻrganib chiqdik" ✓; then in place Claude glides to the centre of a "Keyingi dars" hub: app tiles drop into dashed slots (missing logos stay "?"), straight lines turn orange with running dots, no ✓; held | `1.3cc` `cable`, `hub_slot`, `hub_lines` |
| "last lesson we learned X" / "but today…" (a new lesson opens) | face: the lesson card "Oʻtgan dars" + Claude tile + X, ✓ on the verb; the previous lesson's own page replayed as the recap, retimed, with a grey "Oʻtgan dars" chip; at "today" the card returns with X dimmed ✓ and an orange "Bugungi dars" row holding a dashed "?", answered by the next page's top pill ("Bugungi dars | Ilovalarni ulash") | `2.1cc` `f0_card`, `f1_card`, `s_hook`, `today_pill` |
| "connect every app directly to Claude: A, B, C…" | six dashed slots on "every app", straight dashed lines into an empty ring on "directly", Claude lands in it, the lines fill orange on "connect"; one slot per name fills with the real mark, a dot runs down its line into Claude, "N ta ilova" counts, ✓ wave; "any of Google's" = three brand squircles sliding out behind the G | `2.1cc` `s_hub`, `count_chip`, `dot_on_line` |
| "find the analytics there and analyse them" | push: the apps panel ("6 ta ilova ✓") → Claude → an "Analitika" card; a chart chip flies from each app into Claude, bars rise (no numbers), the tallest turns orange with a ring on "find", Claude + "Tahlil" rows tick on "analyse"; held | `2.1cc` `s_pipe`, `analytics_card` |
| "what's this called? It's called X" (face) | a name card: grey "Nomi", a dashed orange slot on "name", an orange "?" disc wobbles in on "what", the slot fills with X's icon + serif name on its word, ✓ on the verb | `2.5cc` `f0_card` |
| "people copy it from A, open B, paste it in" | A and B rebuilt as their own windows side by side (Notion: sidebar, title types, skeleton lines; claude.ai: rail, New chat +, composer); a dashed arrow + "Copy" chip; the viewer's black cursor rides the head of a peach selection, Copy tooltip, a paper copy lifts to the cursor and is carried over, a click per verb (chat, New chat, composer, Send), Paste drops it in as claude.ai's "PASTED" card; "Siz: N qadam" counts; "N % odam" rolls | `2.5cc` `s_manual`, `notion_window`, `claude_window`, `cursor_xy`, `paper` |
| "you become a delivery man / a courier between apps" | face: "Siz" tile = a drawn parcel + his word; page: A and B big at both ends of a dashed road, you as a white disc (user icon) with a "Kuryer" tag; a parcel pops out of A into your hands, carried across, flies over B into a pile under it, "N marta" counts | `2.5cc` `f1_card`, `parcel`, `s_courier`, `courier` |
| "connect them all directly, with X" (a connector) | the page glides into the hub (B to the centre, A to its slot, the others land), the courier fades on "directly" as straight lines draw and go orange, a plug joint pops on every line on X's name, "N ta X" counts, ✓ wave; the top pill with X's name lights | `2.5cc` `plug_joint`, `connector_chip`, `topic_pill` |

### Claude Code (the Claude Code course)

| When he says… | Move | Code |
|---|---|---|
| "X is what made Y famous" (face) | Y's tile + serif name, a dotted line down on "xayoliga", X's mark + name on its word; the card grows, an orange ★ "Y'ni tanitgan" pill on the verb | `1ccd` `f0_card`, `cc_mark` |
| "after this video you'll use X like a calculator" | a "Bu video" bar filling to ✓; X's terminal (`claude` types, the orange-edged "✻ Welcome to Claude Code!" box) and a drawn calculator (2 + 2 = 4 pressed) land on their names, an orange "=" between them, ✓ both | `1ccd` `s_calc`, `calculator`, `welcome_box` |
| "from zero, fully: every feature, way of working, new update, one by one" | "0 —— Toʻliq" filling on "learn"; a column card per noun ("Yangi" tags dropping on "released"); a ✓ down every row on "birma-bir" | `1ccd` `s_course`, `course_col` |
| "I guarantee it, watch to the end" | a player with X's thumbnail; a round "Garantiya" stamp thumps; the playhead glides to the end, ✓ | `1ccd` `s_watch`, `stamp` |
| "we went into each feature one by one" | Claude's box, a tile per name ("?" on each "nima"), a magnifier framing each tile's icon in turn with a ✓ behind it, "N / 6" | `1ccd` `s_inside`, `lens_xy` |
| "one more term is added: Code" | Claude's tile + huge serif "Claude"; a dashed slot with "+" slides in on "one more", the "+" goes orange on "added", "Code" drops in orange | `1ccd` `title_group` |
| "today, and deeper in the next lessons" | a staircase going down: "Bugun" lit, dashed "Keyingi darslar" steps, an orange arrow along the steps' outer corners, the topic's mark on every step | `1ccd` `s_term` |
| "Claude writes the code, we learn to make it write it right" | a dark Claude Code window, syntax bars writing themselves behind Claude's tagged cursor; a "Siz" tile sends a prompt in, every line ✓ + "Toʻgʻri", "Oʻrganamiz" | `1ccd` `s_writes`, `code_window` |
| "with that code we build agents / assistants" | dashed "?" slots on "our own"; code blocks fly out of the code and assemble each card, ✓; "needn't understand it" greys the code under a "?" | `1ccd` `s_agents`, `build_card` |
| "N ways to run X: A, B, C" | the chapter number + N dashed numbered rows filling on their names; then a navigator of N tiles at the top over a page per way ("?" until named, current orange, ✓), drawn outside `push_scenes` | `1ccd` `s_ways`, `nav_overlay` |
| "the Code button in the app's top corner" | the app icon with a download ring opens into the dark app window (the user's screenshot); an orange outline round the corner switch, your cursor clicks Code, the selection slides, the window turns into Claude Code | `1ccd` `s_app`, `app_window`, `mode_switch` |
| "via the terminal (CLI), installed on your computer" | a computer: a Terminal app on "terminal", "CLI" chip, an installer to "Oʻrnatildi" ✓, Claude's tile onto the dock, the terminal opening from it, a task typed, ✓ | `1ccd` `s_cli`, `terminal3` |
| "an IDE extension: VS Code or Antigravity" | a dark editor; Extensions opens, your cursor clicks Install, the panel docks right; the IDE logos land with "yoki" | `1ccd` `s_ide`, `ide_window` |
| "the other two next lesson; today the first" | the deferred rows fly into a "Keyingi dars" card (a download mark each); the chosen one glides to the centre with "Bugun", held | `1ccd` `s_next` |
| "X is like a folder: your app's own folder" | the product's own control big (the app's dark "Local" picker, ×2.5), an orange "=", a folder 1150 px wide drops in; the control flies onto it as its tag; your cursor ("Siz" tag) drags out an app window and builds it block by block (the app's mark and an avatar in the nav, a picture, a heading in words, three drawn widgets: bars that grow, a ring that fills, a switch that flicks on), your click places the button; a copy of the app's mark flies onto the folder as its label | `5ccd` `big_picker`, `picker`, `cursor_a`, `drag_rect`, `app_window`, `folder2` |
| "what's in it: A, B, C … it keeps them" | the camera goes to the folder, it opens in perspective; "?" slots; a sheet per item rises out of it on its word (N / 3), each with a drawn glyph for a head and real contents: a chat (your request in a bubble, Claude's reply streaming in word by word), `KEY = ••••••` rows typed one by one, one answer in a speech bubble that rewrites itself as the style chip slides; on "keeps" an outline round each, they slide back in (the folder swells a little as it takes each), the flap closes, paper tops stay visible, ✓ + "Saqlandi"; at an unfinished last sentence your cursor comes to it and it lifts, held | `5ccd` `cam`, `slots`, `sheet_head`, `glyph_chat`, `sheet_chat`, `sheet_vars`, `sheet_style`, `sheet_xf` |

Claude's cursor is orange with its name tag; the speaker's or viewer's own clicks use the kit's black cursor.

**When nothing fits:** make the noun a real object in the product's world (a file, a folder, a chip, a card, a meter), make the verb its motion (flies in, fills, ticks, gets bitten, struck, rings), and count something.

## 5. The kit (`_work/clusag_kit/kit.py`)

**Tokens:** `PAGE (245,244,237)`, `CREAM (250,249,245)`, `CREAM_2 (240,238,230)`, `WHITE`, `INK (20,20,19)`, `GREY (115,112,104)`, `MUTED (160,156,148)`, `HAIR (222,219,210)`, `ACCENT (217,119,87)`, `PEACH (247,224,214)` (lit / highlight fills), `RED (222,52,44)`, `GREEN (34,158,88)`, `SKEL (226,222,212)` (skeleton text), `TINTS` (pastel token chunks), coin colours `COIN_FACE/RIM/EDGE/DARK`. Done-green fill `(236,246,239)`.

**Type** (`kit.use(folder)` loads `fonts/` from the clip's folder): `"serif"` Source Serif 4 Display (headings 120–220 px, big numbers 1150–1500 px, card titles 140–160), `"uisb"` Inter SemiBold (labels and chips 64–100; never under ~52 px at 4K), `"ui"` Inter Regular (message text 64–80), `"bold"` / `"xb"` Inter Display (percentages). Uzbek ʻ (U+02BB) and ʼ (U+02BC) render in both.

**Components:** `card` (+ `soft_shadow`), `card_head`, `pill`, `chip` (with a Lucide icon), `counter_pill`, `badge` (✓ / ✗ disc that settles), `tick`, `draw_on` (stroke draw-on), `icon` (Lucide SVG from `src/lucide/`), `draw_sprite` (an asset PNG with the soft shadow), `draw_rail` / `draw_page_base` (claude.ai page), `composer` (+ `typed_at`, `send_button`), `Msg` / `draw_thread` (read sweep) / `mini_thread_card`, `draw_cursor`, `copy_icon`, `draw_limit` (+ `bite_table`), `nav_tile` / `chapter_nav` / `chapter_page`, `coin_disc` / `coin_stack` / `coin_fly` / `roll`, `file_icon`, `folder`, `kesh_box`, `push_scenes`, `ring_burst`, easing (`smooth`, `ease_in_out`, `ease_out_quart`, `ease_out_back`, `bump`, `keys`), `enter` / `shown` (the soft entrance). 1cld adds `put` (place + entrance + exit about a point), `dashed_rrect`, `spinner`, `done_disc`, `logo_ring`, `role_tile`, `ring_slots`, `kurs_bar`.

**Craft pieces** (in `_work/5ccd/render.py`, not in `kit.py` yet; copy them from there): `spring` / `seg` / `drift` (motion), `shadow2` / `paper` (two-part warm shadows with lift), `round_poly` (a polygon with rounded corners: tabs, plates), `reveal` (text rising from its baseline), `layer`, `folder2` (the layered folder that opens in perspective), `sheet` / `sheet_xf` (paper sheets that rise out of a thing and slide back in) with `sheet_head` + `glyph_chat` (drawn heads), `sheet_chat` (a reply streaming in word by word), `sheet_vars`, `sheet_style` (an answer rolling over into another style), `picker` (the Claude app's dark control), `app_icon` / `app_mark` / `app_window` + `win_pt` (a generic app assembling, with drawn widgets), `your_cursor` (the black cursor with a "Siz" tag) / `drag_rect`, `cam` (one camera for a page), and the `strip` command. What each does is in §6.

**Assets:** Claude's orange tile `claude.png` (fixed copy, `_work/clusag5/assets/`); the matched squircle AI logos `ic_claude / ic_chatgpt / ic_gemini / ic_grok / ic_deepseek / ic_kimi / ic_perplexity` (`_work/cl1/assets/`); the Anthropic A\ mark cut out at 844×600 (`_work/1cld/assets/anthropic.png`, from `logos/anthropic.png`); Notion and Calendly crops (`_work/clusag3/assets/`); his avatar and YouTube icons (`_work/clusag5/assets/`); about 75 Lucide icons spread over `_work/*/src/lucide/` (collect them with `glob` in `prep.py`, as 1cld does). New Lucide icons are a download: ask first (there's no Lucide DNA in the workspace; `_work/4cld/render.py` `dna()` draws one; `_work/3cld/src/handmade/` has folder, ghost, square-terminal, lock-open drawn by hand). The user's Miro, Figma and Excalidraw logos are prepared in `_work/6cld/assets/`; their claude.ai screenshots (incognito, plans page, Whiteboard tile) are listed in `INDEX.md` §6.

## 6. Motion constants

| Move | Values |
|---|---|
| Entrance (`enter`) | 0.6–0.7 s; alpha over the first 45 %, rise 50 px → 0 and scale 0.95 → 1 on ease-out quart; start 0.04–0.1 s before the word; groups stagger 0.03–0.12 s. For chips, pills and small labels; a hero or anything with weight lands on `spring` (below) |
| Exit | 0.45 s: fade (smooth), sink 40 px, scale → 0.97 |
| Face → page (`TIN`) | 0.78 s: his frame (with its overlays) scales 1 → 0.5 about the centre into a rounded window (r up to 90), dissolving from 35 % of the move; the page is already drawn under it |
| Page → face (`TOUT`) | 0.55 s: the window grows 0.5 → 1 and becomes opaque in its first half; **ends on his jump cut** |
| Scene → scene in a page (`push_scenes`) | 0.6 s ease in-out: the old slides 55 % of the width left and fades, the new comes in from the right. Only between two different ideas; the next sentence of the same idea stays on the page and the camera moves (`cam`, below) |
| Glides inside a page | 0.6–0.8 s ease in-out (a row → a ring, a logo moving aside, the number gliding left) |
| Chapter number | lands at 1500 px (scale 0.85 → 1 + the entrance), glides to 1150 px at (760, 1200) on the next word; label at (1380, 700), title at (1380, 930) |
| ✓ badge | 0.3 s, scale 1.25 → 1, the tick draws on from 0.08 s |
| Strike | a red line drawn left → right in 0.22 s on the negating verb, then the object dims to ~60 % |
| Typing | the whole string over its spoken span (`typed_at`), orange caret blinking at 2.4 Hz |
| Hops / steps | 0.26 s per hop on an arc (170 px up) |
| Spinners | an orange 270° arc turning 420°/s |
| Motion blur | sub-frames over a half-frame shutter, only inside `MOVES`: 8 samples for window moves and pushes, 6 for glides, 4 for hops |

Things to read **hold still**. Leave no page empty for more than ~0.7 s after it opens: move the window-in later instead.

### Drawing and motion craft (**the default since 2026-11-23**)

Asked for on 5ccd ("drawing and animations, a bit improving, not just changing but improving"), then made the rule for every clip: *"everything has to be better … more natural … more motion animation style … not like AI slop type"*, and "update the skill too". Their verdict on the result (5ccd v2): **"cool cool … everything cool nothing to change"**, so v2 is the reference: when in doubt, open its stills (`_work/5ccd/prev/`) and match them. It changes none of the rules above (flat colours, Claude orange as the only accent, no overshoot, nothing hand-drawn): it raises how things are drawn and how they move. The code is `_work/5ccd/render.py`; clips before it (1cld–9cld, the claude-course clips, 1ccd) show the old level, so copy their moves and layouts but draw and move them this way.

**What reads as AI slop → what to do instead**

| Slop | Craft |
|---|---|
| a line icon in a white tile as the main thing on the page | the thing itself, built in layers: ground shadow, back, a darker inside, its contents, a front; a lit top edge and a darker foot in flat tones of one colour (`folder2`). A small head on a sheet gets a drawn glyph of its own (`glyph_chat`, a serif "Aa"), not a Lucide icon in a peach box |
| grey skeleton bars where the viewer would read | real contents in the product's own design: `KEY = ••••••` rows, named chips, his words in a bubble. Bars only for text that is beside the point (a wireframe's nav). 5ccd v1 had bars in its bubbles and its app; v2 put words there: a request and a reply that streams in word by word on the chat sheet, one answer rewriting itself as the style chip slides, a heading and a button label in the app. Such lines are my wording: keep them short and neutral and list them for the user |
| every element arriving with the same fade + rise | a move chosen per element: a drop whose shadow tightens as it lands, a rise out of the thing that holds it, a flight on a bent path, text rising from its baseline (`reveal`); the parts of one object stagger 0.06–0.12 s; the holder answers what it receives (the folder swells 1.2 % as each sheet drops in) |
| a sideways push to a new page for the next sentence of the same idea | one camera over one page (`cam`): it goes to the object the sentence is about, and an element of the old view becomes part of the new one (the control flies onto the folder and is its tag) |
| one black drop shadow under everything | `shadow2`: a tight contact shadow + a wide soft one in warm brown `(70, 46, 28)`; `lift` spreads and softens both while a thing is carried |
| everything square to the grid | sheets turned ±4°, overlaps, one thing in front of another |
| a held page that sits frozen | `drift` and a 4 px float on settled things; text being read still holds |
| a 400 px hero in a sea of cream | the hero 1300–1560 px wide (5ccd v2's folder; its sheets 980 × 700, its window 1605 × 1091); the page is about one object and what comes out of it or goes into it |

**How to work with it**

- Build each page round **one object** and let the sentence happen to it: it lands, opens, things come out on their words, go back in on the verb, it closes.
- Read **every move frame by frame on a strip** before the full render (`render.py strip NAME t0 t1 n`): the draw order in mid-flight, a path crossing another object, a pop where a settle should be.
- `spring` is critically damped: **no overshoot**, and that is settled: a small settle past the mark on physical objects was offered to the user and their answer was "everything cool nothing to change". A holder may answer what it receives with a 1–2 % swell (`bump`); nothing lands past its mark.
- It costs little: 5ccd (23.8 s, one page) rendered in 6–7 min (v1 and v2), 8 chunks, five at once. The sub-frames on fast flights are what cost (10 on a flight, 8 on the camera and the sheets).

| Piece | What it does |
|---|---|
| `spring(t, t0, dur)` | a critically damped settle (quick start, long soft tail, **no overshoot**) for every landing, growth and opening, in place of the fixed ease-out |
| `shadow2(…, lift)` / `paper` | a tight contact shadow + a wide soft one in warm brown `(70, 46, 28)`; `lift` spreads and softens both, so a carried thing visibly leaves the page and lands |
| `folder2(w, open_, stuffed, label_k, tag_k)` | an object in layers: ground shadow, back plate + tab (`round_poly`), a darker inside, `mid(c)` for what is in it, kept papers, a front plate drawn under a perspective matrix (`setPolyToPoly`) so it tilts open; labels placed through the matrix but not stretched |
| `cam(t)` | one camera for the page (a zoom to the folder) instead of `push_scenes` |
| out of / into | an element becomes part of another: the big picker flies onto the folder and is its tag; the app's mark its label; sheets rise from behind the front plate (y on a spring, x on an ease: the path bends) and slide back in |
| `reveal` | text rises from behind its own baseline instead of fading |
| `drift`, the sheets' float | the page pushes in 2.2 % over its length and settled sheets float 4 px, so a hold never freezes |
| `sheet_chat` | real words on a sheet: your request in claude.ai's cream bubble, Claude's mark, its reply appearing word by word (0.11 s apart, each rising 14 px) over the spoken span |
| `sheet_style` | one answer in two voices: as the chip selection slides, the old lines roll up and out, the new ones rise in, and the bubble follows their width |
| `sheet_head` + `glyph_chat` | a drawn head per sheet (two speech bubbles, a solid `{x}` block, a serif "Aa") in place of a Lucide icon in a tile; the title on `reveal` |
| `app_window` | a generic app that assembles block by block in its own 1500 × 1020 layout (scaled by `WS`, points through `win_pt`): the mark + an avatar, a picture, a heading in words, a button with a label, three widgets that animate once they land |
| sample wording | words on a sheet or in a mock are **my wording**: two to four short neutral lines, tied to what is on the page (5ccd: the chat is about the button the viewer just placed), ≥ 52 px, listed in the notes and on delivery |
| `render.py strip NAME t0 t1 n` | n frames of a move on one sheet: read every move frame by frame before the full render (it caught a flying tag hidden behind the folder) |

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
2. **`prep.py`** (copy `_work/1cld/prep.py`): copy the clusag fonts, `claude.png`, the squircle logos and every Lucide icon the scenes use; cut out any opaque logo (ink coverage → ×6 bicubic upscale → threshold → 2× box down = a sharp alpha mask). A small logo (~150 px) needs a ~0.9 source-px blur at the upscaled size before the threshold or its edges come out serrated; a logo the user sent cropped is redrawn as vector in its own colours (`_work/6cld/prep.py`).
3. **`render.py`** (copy `_work/1cld/render.py`; keep everything from `# ---- frame` down as it is; for a clip with several face returns take 1ccd's `STRETCHES` frame code). **Copy the craft pieces from `_work/5ccd/render.py`** (`spring`, `seg`, `drift`, `shadow2`, `paper`, `round_poly`, `reveal`, `layer`, `cam`, the `strip` command) and draw the scenes with them (§6):
   ```python
   SP = os.path.dirname(os.path.abspath(__file__))
   sys.path.insert(0, os.path.join(os.path.dirname(SP), "clusag_kit"))
   import kit
   from kit import *
   SP = os.path.dirname(os.path.abspath(__file__))   # `import *` brought the kit's own SP
   kit.use(SP)
   ```
   Then: `SRC`, `NFRAMES`; the **timeline block** (one constant per beat, each commented with its word, B stretches as `(start, end)` with `TIN, TOUT = 0.78, 0.55`, the last one `(t, 999.0)` if held); `MOVES`; `SFX`; the scene functions (`s_*`, each starts with `page(c)` or `draw_page_base(c)`); **in `scene()`, paint the page before `push_scenes`** (1cld's copy doesn't, and a chunk starting mid-push then shows a black strip on the left); the face overlays (`f*_card`, each gated to `t_in <= t < next_B_start + TIN`); `STRETCHES = [(B, [(t0, s_a), (t1, s_b)]), …]`; `face_overlays` calling every face card.
4. **Preview**: `python render.py sheet NAME t1 t2 …` (12 times a sheet; full-size stills land in `prev/s_<t>.jpg`). Check every scene at its busiest moment and in mid-move, and read the stills **at full size** (crop with PIL); fix sizes and collisions before the full render. Then **every move on a strip**: `python render.py strip NAME t0 t1 n` puts n frames of one move on a sheet (5ccd read seven strips; they caught a flying tag passing behind the folder and a paper poking out under it).
5. **Full render** (when other cld sessions are working: create `READY` for `_work/cld_queue.py` instead and wait for `RENDERED`, then do 6–8): check free RAM (`Win32_OperatingSystem.FreePhysicalMemory`) and running renders first. Render 3–4 chunks in parallel, `python render.py full chunkN.mp4 f0 f1` (frame ranges), each logging to `render_N.log`; a 68 s clip took ~55 min wall-clock in 3 chunks (the chunk with the most window moves and pushes is the slowest). A frame inside a window move costs ~30 s (8 samples, each redrawing his scaled 4K frame), a cursor glide ~2 s, a plain page frame ~0.5 s: **cut the chunks so each window move gets its own short chunk** instead of splitting evenly (1.1cc: 12 pieces, 18 min for 85 s). Join with the concat demuxer (`-c copy`) into `video_noaudio.mp4`. Encode tags: `setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709` in the encode `-vf` (the bundled ffmpeg ignores `-color_*`).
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
- [ ] Every page's hero is a layered object with real contents, 1300 px or wider: no line icon in a tile as the main thing, no skeleton bars where words would read, no page that is mostly empty cream
- [ ] Moves are chosen per element (spring landings, out of / into, `reveal`, one camera); no page of things that only fade in; holds drift; every move read on a strip
- [ ] Plan sent with defaults and an asset list; approved
- [ ] Sheets checked at full size; no collisions; nothing under 52 px
- [ ] Sounds ~1 per second, mix ≈ −25 dB
- [ ] Both files: frame count, length, levels, untouched-frame match, seams
- [ ] Notes + INDEX + STYLE updated; defaults listed again on delivery

## 11. Sources

`files/clusag1_montage_notes.md` … `clusag5_montage_notes.md` (the lifehack series: the look's origin and the user's feedback), `files/1cld_montage_notes.md` (the first clip of the Claude course in this look), `_work/clusag_kit/kit.py`, `_work/clusag1–5/render.py`, `_work/1cld/render.py`, `files/5ccd_montage_notes.md` and `_work/5ccd/render.py` (the drawing and motion craft), `STYLE.md` §2 (clusag, cld rows), §7, §8.

## Changelog

- 2026-11-18: written after 1cld, at the user's request ("make a skill so every this type of videos I will make this type of montage"). Covers clusag1–5 and 1cld.
- 2026-11-18 (evening): 2cld–9cld added (eight clips, one session each, through `_work/cld_queue.py`): incognito, paid features + plan switch, Projects (subject → materials, forgetting chats, the folder dive, Kontekst), Whiteboard vs Miro / Figma / Excalidraw, automation, the Pro price toggle and unlocks, the plans page, "Keyingi dars", the Free limit. Rules: Free · Pro · Max · Ultra with no prices unless he says them, the `push_scenes` page fill, clips with no jump cut, opening on a neighbour's held page, rebuilding the user's screenshots.
- 2026-11-18 (night): 1.1 from `sourses/claude-course/` (Computer Use) added: Claude's orange tagged cursor and the framed monitor, programs rebuilt as their own UI (Premiere, a Meta ads page), the manual screenshot → ask → fix loop with a step counter, Claude fixing it, a setting in two UI languages.
- 2026-11-18 (night): 1.2 (the 26.7 s privacy warning, one jump cut, one page to the end) added: sensitive kinds as cards with literal objects (an eye that opens, a drawn bank card, dots only), a struck hand-off to Claude, copies to "?" slots, a company's skeleton notice with struck rows, padlocks + the setting on.
- 2026-11-18 (night): 1.3 (the 8.7 s outro of lesson 1, no jump cut) added: one page held to the end, changing in place (no push): the settings row as the cable Claude → computer, then the "Keyingi dars" hub of app tiles round Claude.
- 2026-11-18 (night): 2.1 (lesson 2 opens, 27.8 s, no jump cut, 88 % B-roll) added: the lesson card "Oʻtgan dars" → "Bugungi dars ?" answered on the page, the previous lesson's opening page replayed as the recap, a hub of six apps filling round Claude with "N ta ilova", apps → Claude → an "Analitika" card. The user's small opaque Drive / Excel logos redrawn as vectors in `_work/2.1cc/prep.py`.
- 2026-11-19: 2.5 (what a Connector is, 40.9 s, jump cuts 3.60 / 22.96, 86 % B-roll) added: the name card ("?" → the name), the manual copy-paste between two rebuilt windows with the viewer's cursor riding a selection and a paper copy carried over ("Siz: N qadam"), the courier carrying parcels into a pile ("N marta"), the hub with a plug joint on every line ("N ta Connector"). The 3.60 jump cut is hidden inside the first window-in.
- 2026-11-23: 1 from `sourses/caludec/` (the Claude Code course, lesson 1 intro, 127 s, six jump cuts, 83 % B-roll) added: Claude Code's mark and terminal, code writing itself behind Claude's cursor, the three ways with a navigator (the user's Chat / Code switch, Terminal / CLI, an IDE extension: VS Code / Antigravity). Rule: a cleaned voice the user sends is delivered as its own wav with the same sfx, shifted onto the video's clock (`_work/1ccd/deliver.py`).
- 2026-11-23 (night): 5 from `sourses/caludec/` (the Local environment, 23.8 s, no jump cut, 85 % B-roll) added as **a try at better drawing and motion** ("improving, not just changing"): layered objects, a perspective flap, two-part warm shadows with lift, springs, one camera, things out of / into things, `reveal`, drift, the `strip` preview.
- 2026-11-23 (night, later): **the 5ccd craft is the default.** The user: "you have to make it better, like the elements, the drawings, everything has to be better, like maybe more natural, maybe more motion animation style … not like AI slop type", then "update the skill too". Changed: §1 (objects, physical motion), a new rule in §2, the craft pieces in §5, §6 "Drawing and motion craft" (slop → craft table, how to work with it), §9 steps 3–4 (copy 5ccd's pieces, the strip preview), two lines in §10. No overshoot still stands. 5ccd was re-delivered as v2 the same night to this standard (words in place of bars, drawn glyphs on the sheet heads, bigger heroes; v1 kept in `_work/5ccd/v1/` and `render_v1.py`), and §6 cites v2.
- 2026-11-23 (night, last): **the user's verdict on 5ccd v2: "cool cool … everything cool nothing to change"**, and "just update the skill". v2 is the approved reference (§2 rule, §6 opening); the overshoot question is closed (no overshoot; a 1–2 % swell of a holder is fine); §4's two 5ccd rows describe v2; §5 and §6 name its sheet and app pieces and the rule for sample wording.
