# INDEX: what's in this folder and what to use when

A catalog of every doc, source clip, asset and pipeline, so you can find things without opening videos. It was built on 2026-10-09 from file metadata, the notes and the scripts; no videos were watched. Keep it current: when a file is added, moved or renamed, update its row here.

> **The folder was reorganized on 2026-10-09 (22:06–22:13).** Clips, docs and art moved from the project root into `sources/`, `files/`, `emojis/`, `logos/`, `creatives/` and `backgrounds/`, and some files were renamed (table 7). **Every `_work/*` script still points at the old root paths** (table 8), so fix its paths before you re-run it.

---

## 1. Read first (by task)

| Task | Read, in this order |
|---|---|
| Any new montage job | `STYLE.md` (the house style as shipped: look, motion constants, the user's rules, move library) → `files/MASTER_PROMPT.md` (workflow + 3 stops) → `files/MOTION_SCENES.md` → the notes of the closest finished clip (`STYLE.md` §8) |
| Write a scenario (= per-moment design + motion script, never the spoken text) | `files/MOTION_SCENES.md` §1 + §4 (format), `files/STYLE_PLAYBOOK.md` §1 |
| Pick colours, type, components | `files/STYLE_PLAYBOOK.md` §2, `_work/claude28/motion_scenario.md` header (style tokens) |
| Motion timing (easing, durations) | `files/MOTION_SCENES.md` §3, `files/STYLE_PLAYBOOK.md` §3 |
| Revise a finished clip | `files/<clip>_montage_notes.md` → `_work/<clip>/motion_scenario.md` → constants at the top of `_work/<clip>/render.py` |
| Sounds | `files/STYLE_PLAYBOOK.md` §4 + the "Sounds" table in any 1.x notes file |
| Uzbek word timings | `files/1.2_montage_notes.md` "Word timings": Gemini text → `align_mms.py` |

## 2. Docs (`files/`)

| File | What it is | Use it for |
|---|---|---|
| `MASTER_PROMPT.md` | End-to-end workflow: intake → analyze → scenario → assets (**STOP 1**) → align → style frame (**STOP 2**) → build → render (**STOP 3**) → revise. Also house style (§6) and technical standard (§7) | Running any new job; when the user says "start from the master prompt" |
| `STYLE_PLAYBOOK.md` | The "PRO darajada oʻrganasiz" style: video skeleton, "he says X → show Y" dictionary, rhythm rules, brand-colour themes, components, layout, animation recipes, sound | Style transfer onto the user's footage |
| `MOTION_SCENES.md` | Scene library: 34 templates T01–T34 (when X is said → this design + motion), shared motion constants, the scenario block format `Bxx · m:ss.s–m:ss.s · title (Txx)` | Picking scenes and writing scenarios |
| `claude28_reference_learnings.md` | What the Claude reference video taught (look, measured motion at 25 fps, habits, where it differs from house rules, tool lessons) | Background for the Claude theme |
| `chatgpt22_reference_learnings.md` | Same for the ChatGPT reference, plus what both references share (§5) | Background for the ChatGPT theme |
| `1.1_montage_notes.md` | Clip 1.1 (old 2940×1912 series): mascots → pixel monitor → swap to people → coin drop; pixel-office screen | Pixel-art office look, mascot pop/fly/flip/drop |
| `1.1b_montage_notes.md` | Clip 1.1b = `1.1 (1).mp4`, the hook: blue paper B-roll, 5 role characters in a row, money + lines, push transition to footage | Paper B-roll, people pop on their words, push-off transition |
| `1.2_montage_notes.md` | Clip 1.2: process flow on white grid paper (T34), the forced-alignment method | Process/step chains, keycap tiles, camera pans; how to get word times |
| `1.3_montage_notes.md` | Clip 1.3: "ODDIY" punch-in, key + card with strikes on paper, bare Claude/ChatGPT logos + Pro/Plus pills, ✓ callback row | Punch-ins, strike-through negation, logo pops |
| `1.4_montage_notes.md` | Clip 1.4: YouTube channel card, cursor clicks Like + Subscribe | Like/subscribe call-to-action |
| `2.1_motion_notes.md` | Clip 2.1 (old series): isometric "how it works" + orbit of app tiles | Isometric diagram, orbit (pipeline is lost) |
| `3.1_montage_notes.md` | Clip 3.1 (old series): mascot peeking from behind a logo, pixel office screen, blue VS Code mascot | Peek-from-behind technique (pipeline is lost) |
| `4.1_montage_notes.md` | Clip 4.1 (old series): YouTube channel bar slides up, subscribe click, camera pull-back into a watch page | YouTube UI rebuilt as vectors, pull-back camera |
| `seq01_montage_notes.md` | Clip seq01 = `Sequence 01.mp4`: Telegram chat card goes online, on/off switch, "?" → brain, Telegram senders with bubbles | Chat UI, typing → reply, switch, question → answer; 3 template candidates |
| `cl1_montage_notes.md` | Clip cl1 (4K, "clauds" series 1/7): liquid-glass macOS dock of AI apps magnifying on their names, dock → white Spotlight bar with a typed question, green paper B-roll with a cut-out portrait, Excalifont handwriting + arrow, Jev AI icon + title | Glass/refraction in numpy, dock magnify, Spotlight typing, paper takeover from below, hand-written callouts |
| `cl2_montage_notes.md` | Clip cl2 (4K, "clauds" 2/7): Jev slides into cl1's dock and rams the AI icons off it; "200x" + rocket (left), "200x" + wallet with coins dropping in (right); no graphics after 6.8 s | Push-chain / knock-off physics, emoji pops, coins into a wallet |
| `cl3_montage_notes.md` | Clip cl3 (4K, "clauds" 3/7): footage pushed off left at 0.84 s → green paper "plan" with 3 pages scrolling up: Jev icon + "Jev AI, Bu nima?" + arrow; 3 numbered blurred-video 16:9 cards; 🫵 + "Jev AI ni ishlatish yo’li" | Horizontal push to B-roll, scrolling plan pages, blurred teaser video cards, emoji pop + poke |
| `cl4_montage_notes.md` | Clip cl4 (4K, "clauds" 4/7): 4.1's YouTube pull-back on "layk va podpiska"; title "Jev AI Sun'iy Intellekti", like → 10K, subscribe → bell, push back in on "boshladik" | Like/subscribe in a watch page, 4K version of the 4.1 camera |
| `cl5_montage_notes.md` | Clip cl5 (4K, "clauds" 5/7): over the footage, cl3's 3 numbered blurred video cards fall from the top on "uch" and stick in a row below his face to the end | Cards dropping in over footage, reusing a previous clip's elements |
| `cl6_montage_notes.md` | Clip cl6 (4K, "clauds" 6/7), project 1, all on green paper: "1-proyekt" top left; Jev icon → arrow → robotic brain + IQ gauge → arrow → Telegram-style quiz card that answers itself | Left-to-right chain that ends as the final frame, IQ gauge, quiz poll card |
| `REA1_montage_notes.md` | Clip REA/1: Claude tile + our own REA cartridge docking; chat bar with "1" badge + typed prompt; Duolingo owl leaps in, phone pops, welcome-screen pieces drop in, owl hops into the screen and waves | Cartridge dock, prompt typing, phone build, wing-rig wave |
| `REA2_montage_notes.md` | Clip REA/2: two floating phones playing screen recordings (real Duolingo left, Claude's copy right); each glows on "chap" / "oʻng" | Side-by-side comparison, phone frame with video screen, float, highlight glow |
| `REA3_montage_notes.md` | Clip REA/3: rea2's phones carry over, glide together + "="; flip card Reverse Engineering → Qayta muhandislik; phone explodes into 3D layers and snaps back | Continuing elements across a cut between clips, exploded view, card flip |
| `REA4_montage_notes.md` | Clip REA/4: REA cartridge plugs into the 3D Claude tile + progress ring; browser window flips Netflix → Spotify → Airbnb → YouTube; Duolingo phone; empty "localhost" copy fills behind a scan line, 1:1 + ✓ | Browser window UI, page flips, skeleton → reveal scan, copy/compare |
| `REA5_montage_notes.md` | Clip REA/5: like + subscribe card with the user's real channel (1.4's UI), then a zoom dive into the monitor's starburst hub; REA/6 opens with the mirrored pull-back (`REA6_dive-in.mp4`) | **Zoom transition between clips** (match zoom on a locked-off set), radial motion blur, channel card |
| `REA6_montage_notes.md` | Clip REA/6: pull-back head (from rea5); big terminal types `claude mcp add` → progress bar → ✓; **B-roll takeover** (footage pushes up, blue paper): big still phone, skeleton → Ustoz AI splash → screen recording, Duolingo-style 70+; fanned Claude/Gemini/ChatGPT cards + camera, edit, Photoshop around the head; app icon below the chin fills green | Push-up takeover, terminal + progress bar, app splash/open, Duolingo-style counter, card fan, icon fill |
| `argon1_montage_notes.md` | Clip argon/1, the intro of the argon (Gemini 4 Argon) series. Google's own look: Google Sans Flex, white + Google blue, Material shapes, a vector Gemini sparkle. Name lockup on the wall that flies into a white Gemini page's app bar; carousel of the user's 3 game recordings (chess, Comet Pop arcade with an in-card push, 3D fur); chips + Claude/ChatGPT logos fly into a comparison card; Claude model picker + cursor + ripple; 🥤 🍿; ends on the white page for argon2. Also has the **reuse table + lessons** (Mac screen-recording crop and colour range, vector logo from a bitmap, font choice) | Starting any argon clip; Google/Material-styled UI; carousel of recordings; comparison card; model picker |
| `argon2_montage_notes.md` | Clip argon/2, the verdict ("stay on Claude/GPT; don't pay $100 for Ultra"). Opens by pulling argon1's closing page down. Claude/ChatGPT logos + green ✓ stamps + "$20/oy" pills that roll to "$100/oy" + dashed "?" next-model squares; small "only a little lower" bar card; **release timeline** on the Gemini page (dashed Argon slot + spinner, "4–5 oy" bracket, GPT-6/Fable bars, slot fills, "10–15 kun", ghost bars Fable 5.5 / GPT-7 Astra / GPT-6.1 Astra above a reference line, push onto the gap); Ultra plan card + red ✗; chat · flask · code icons, padlock on code; rea5's like/subscribe card | Timelines and "it'll be overtaken soon"; "don't buy plan X"; price pills that roll; continuing from the previous clip's last frame |
| `argon2_learnings.md` | How argon2 was made: the step-by-step process, the argon design tokens, every move as a recipe (function names + constants in `_work/argon2/render.py`), 9 lessons (Gemini broken-JSON retry, small contact sheets mislead, push = glide + scale, continuity check, copy don't import from a live session, lamp contrast…), and a checklist for the next argon clip | Before the next argon clip; before reusing the timeline, plan card, price roll or stamp |
| `cl7.1_montage_notes.md` | Clip cl7.1 (4K, "clauds"): footage → green paper; 3 stacked slot-machine reels spin model names and stop on Haiku / Sonnet / Opus as he says them; Jev icon + 3 arrows; a roulette selector picks Opus (green ✓) | Slot reels (drum, box motion blur, exact landing), roulette pick |

Root-level docs: `CLAUDE.md` (environment, pipeline, conventions), `INDEX.md` (this file), `STYLE.md` (the house style as shipped in all finished clips, with the user's feedback rules and the full move library; it wins over `STYLE_PLAYBOOK.md`).

## 3. Source clips (`sources/`) and finished outputs (`output/`)

All talking-head clips are in Uzbek. Durations and formats were read from the file headers.

| Source | Job name | Format | Length | Content (from notes) | Output | Pipeline |
|---|---|---|---|---|---|---|
| `1.1.mp4` | 1.1 | 2940×1912, 29.97 fps | 12.15 s | old series, mascots → monitor | `1.1_montage(.mp4/_no-sfx.mp4)` | **lost** (notes only) |
| `2.1.mp4` | 2.1 | 2940×1912, 29.97 | 5.61 s | old series, isometric + orbit | `2.1_motion.mp4`, `2.1_motion_sfx.mp4`, `2.1_sfx_only.wav` | **lost** |
| `3.1.mp4` | 3.1 | 2940×1912, 29.97 | 10.14 s | old series, logo peek + pixel office | `3.1_montage…` | **lost** |
| `4.1.mp4` | 4.1 | 2940×1912, 29.97 | 7.04 s | old series, YouTube subscribe | `4.1_montage…` | `_work/4.1/` |
| `1.1 (1).mp4` | **1.1b** | 1920×1080, 23.976 | 8.22 s | Telegram-bot series 1/4: hook ("dasturchi, SMM-chi … aynan siz uchun") | `1.1b_montage…` | `_work/1.1b/` |
| `1.2.mp4` | 1.2 | 1920×1080, 23.976 | 8.09 s | series 2/4: "build a bot with Claude, put it on a server, connect it" | `1.2_montage…` | `_work/1.2/` |
| `1.3.mp4` | 1.3 | 1920×1080, 23.976 | 12.01 s | series 3/4: "simple, no API key, no paying; a subscription is enough" | `1.3_montage…` | `_work/1.3/` |
| `1.4.mp4` | 1.4 | 1920×1080, 23.976 | 4.21 s | series 4/4: "get comfortable; like and subscribe". **Last frame is already the next segment** | `1.4_montage…` | `_work/1.4/` |
| `Sequence 01.mp4` | **seq01** | 1920×1080, 23.976 | 14.22 s | bot goes online → its memory. **Frame 0 is black** | `seq01_montage…` | `_work/seq01/` |
| `clauds/cl1.mp4` | **cl1** | **3840×2160, 29.97** | 10.68 s | "clauds" series 1/7: ChatGPT, Claude, Gemini and other AIs compete → Jev AI by this guy | `cl1_montage…` | `_work/cl1/` |
| `clauds/cl2.mp4` | **cl2** | 3840×2160, 29.97 | 8.24 s | "clauds" 2/7: Jev AI is 200x faster and 200x cheaper. **Gemini mishears "Jev AI" as "DeepSeek"** | `cl2_montage…` | `_work/cl2/` |
| `clauds/cl3.mp4` | **cl3** | 3840×2160, 29.97 | 7.67 s | "clauds" 3/7: the plan: what Jev AI is, 3 projects made with it, how you use it | `cl3_montage…` | `_work/cl3/` |
| `clauds/cl4.mp4` | **cl4** | 3840×2160, 29.97 | 4.50 s | "clauds" 4/7: "press like and subscribe… and we've started" | `cl4_montage…` | `_work/cl4/` |
| `clauds/cl5.mp4` | **cl5** | 3840×2160, 29.97 | 6.01 s | "clauds" 5/7: "let me show you 3 projects I made with Jev". Raises three fingers on "uch" | `cl5_montage…` | `_work/cl5/` |
| `clauds/cl6.mp4` | **cl6** | 3840×2160, 29.97 | 6.27 s | "clauds" 6/7: project 1, a Telegram extension that runs quiz tests to check an AI's intelligence. All B-roll | `cl6_montage…` | `_work/cl6/` |
| `REA/1rea.mp4` (REA/2rea–6rea too) | **rea1** | 1920×1080, 29.97 | 8.81 s | "plugged this technique (REA) into Claude → one prompt → it built the Duolingo app from zero" | `REA1_montage…` | `_work/rea1/` |
| `REA/3rea.mp4` | **rea3** | 1920×1080, 29.97 | 8.94 s | "no difference between the two; hi, I'm Xondamir; today: reverse engineering = qayta muhandislik". Cut at 2.00 s | `REA3_montage…` | `_work/rea3/` |
| `REA/2rea.mp4` | **rea2** | 1920×1080, 29.97 | 6.51 s | "on the left the real Duolingo, on the right Claude's one-to-one copy" | `REA2_montage…` | `_work/rea2/` |
| `REA/4rea.mp4` | **rea4** | 1920×1080, 29.97 | 7.57 s | "teach the AI this technique and you can copy any website or web app one-to-one" | `REA4_montage…` | `_work/rea4/` |
| `REA/5rea.mp4` | **rea5** | 1920×1080, 29.97 | 4.44 s | "before I start: like and subscribe; and here we go" (last intro clip) | `REA5_montage…` (`REA6_dive-in.mp4` superseded by REA6_montage) | `_work/rea5/` |
| `REA/6rea.mp4` | **rea6** | 1920×1080, 29.97 | 24.56 s | "install the REA MCP; I'll build Ustoz AI" + Ustoz AI ad (70+ professions, link below). Voice peaks −2.5 dB | `REA6_montage…` | `_work/rea6/` |
| `argon/1argon.mp4` | **argon1** | 1920×1080, 29.97 | 41.21 s | "finally Gemini 4 Argon is out; people build Harry Potter chess, arcade games, 3D objects with it; today: price and speed vs Opus 5.5 and GPT-6 Astra; why Opus, not Fable; grab a snack, we've started". Same room as REA, no cut | `argon/argon1_montage…` | `_work/argon1/` |
| `argon/2argon.mp4` | **argon2** | 1920×1080, 29.97 | 88.25 s | "if you use Claude or GPT, stay; their $20 plans are fine and Argon is only a little better; we waited 4–5 months, GPT-6 and Fable filled the market; in 10–15 days Fable 5.5 / GPT-7 Astra / GPT-6.1 Astra may beat it; I don't recommend Ultra for $100; chatting or testing is fine, coding needs $100; like, subscribe, bye". Same room, no cut. Voice peaks 0 dB | `argon/argon2_montage…` | `_work/argon2/` |
| `argon/Screen Recording 2026-10-21 at 16.43.18 / 16.44.41 / 16.45.16 (online-video-cutter.com).mp4` | (B-roll) | 2940×1912, 57–58 fps | 5.2 / 6.7 / 7.9 s | the user's game recordings for argon1: Wizard Chess 3D, Comet Pop (playglow arcade), 3D GPU fur creature. bt709 TV range; app title bar on rows 70–170 | used in argon1 | `_work/argon1/prep.py` |
| `clauds/cl7.1.mp4` | **cl7.1** | 3840×2160, 29.97 | 8.21 s | "it lists the models itself: Haiku, Sonnet, Opus; it tries them and sees which answers best" | `cl/cl7.1_montage…` | `_work/cl7.1/` |
| `clauds/cl7.mp4` | cl7 | 4K; 28.16 s | | rest of the "clauds" series (all talking head; cl3/cl5 use it blurred) | not yet | |

Every job has two outputs: `<job>_montage.mp4` (voice + sfx) and `<job>_montage_no-sfx.mp4` (voice only). 2.1 uses `_motion` names instead. Every clip outside `sources/clauds/` has an output; `clauds/cl7` is not done yet. The `clauds` outputs are in `output/cl/`.

**Reference videos** (not in this folder; they are the creator's finished videos, analysed already): `~/Downloads/28_daqiqada_Claude'ni_PRO_darajada_oʻrganasiz_online_video_cutter.mp4` (2:30, 1280×720, 25 fps) and `~/Downloads/22_daqiqada_ChatGPT'ni_PRO_darajada_oʻrganasiz_online_video_cutter.mp4` (3:16). Don't re-watch them; use their breakdowns (table 5).

## 4. Which finished clip to copy from

This table covers the 1.x and seq01 jobs. **The full list, including the clauds and REA moves, is `STYLE.md` §8.** The newest pipelines are `_work/rea6/` and `_work/cl7.1/`; start from one of them unless a closer match is listed.

| If the new moment is… | Copy from | Key draw code / constants |
|---|---|---|
| B-roll on blue crumpled paper, characters pop on their words | `_work/1.1b/` (v2), `_work/seq01/` B01 | `ROLES`, `ZOOM_IN`, `GLIDE`, `PULLBACK`; `bg_paper.png` |
| Push transition from B-roll back to the footage | `_work/1.1b/` PUSH, `_work/seq01/` `PUSH_OUT` | 0.38 s push with motion blur |
| Process / step chain (A → B → C) | `_work/1.2/` (T34) | `LABELS`, `VERBS`, `CAM`, `POP_*`, `ARR*` |
| Big word punch-in ("ODDIY"), word-by-word blur-in, underline | `_work/1.3/` B01, `_work/seq01/` B04 | `PUNCH1`, `WORDS`, `UNDERLINE` |
| "No / not needed" strike-through | `_work/1.3/` B02 | `STRIKES` (wait for the verb-final negation) |
| Brand logos pop beside the head + pills | `_work/1.3/` B03 | `CLAUDE_POP`, `GPT_POP`, `LOGO_H` |
| ✓ checklist / callback of earlier tiles | `_work/1.3/` `draw_minis` | `MINI_T`, `CHECK_T` |
| Like + subscribe card with cursor | `_work/1.4/` (1080p), `_work/4.1/` (2940 px) | `BAR_IN`, `LIKE_CLICK`, `SUB_CLICK` |
| Chat UI: message typed, sent, typing dots, reply | `_work/seq01/` B01 | `TYPE_IN`, `SEND`, `TYPING`, `REPLY` |
| Optional / on-off | `_work/seq01/` B03 switch | `TOGGLE_*` |
| Question → answer object | `_work/seq01/` B04 | `Q_POP`, `BRAIN_POP` |
| Many senders / messages arriving | `_work/seq01/` B05 | `ROW_T`, `ROW_MSGS` |
| YouTube page / camera pull-back into a page | `_work/4.1/`, `_work/cl4/` (4K, 16:9), `_work/1.1b/render_v2b_ytpage.py` | `ZOOM_OUT`, `QX, QY` |

## 5. Work folders (`_work/`)

| Folder | What's there |
|---|---|
| `claude28/` | Claude reference analysis: `reference_breakdown.md`, `motion_scenario.md` (frame-measured, 549 lines), `scenario.md` (study example), `transcript_ref.txt/.json`, `ref/` `ref_sheets/` `ref_strips/` `ref_full/` (frames), `analyze_ref.py`, `strip.py` |
| `chatgpt22/` | Same for the ChatGPT reference (`motion_scenario.md` 526 lines) |
| `1.1b/` | `prep.py` (procedural paper), `prep_broll.py` (user art → `assets/st_*.png`, paper photo → `bg_paper.png`), `render.py` (v2, current), `render_v1.py`, `render_v2b_ytpage.py` (superseded versions), `sfx.py`, `transcribe_gemini.py`, `transcribe_whisper.py`, `motion_scenario.md`, `src/` (user art originals) |
| `1.2/` | `prep.py`, `render.py` (Skia), `sfx.py`, **`align_mms.py`** (forced aligner), `transcribe_gemini.py`, `audio_align.png`, `motion_scenario.md` |
| `1.3/` | `prep.py`, `render.py`, `sfx.py`, `align_mms.py`, `motion_scenario.md`, `align_other/` |
| `1.4/` | `render.py`, `sfx.py`, `align_mms.py`, `motion_scenario.md`; YouTube icons in `assets/` |
| `4.1/` | `prep.py` (icons from yt screenshots), `render.py`, `sfx.py`, `transcribe.py` (whisper) |
| `seq01/` | `prep.py`, `render.py` (render 2), `render_v1.py`, `sfx.py`, `align_mms.py`, `transcribe_gemini.py`, `motion_scenario.md`, `src/` (brain, robot, paper photo) |
| `cl1/` | `prep.py` (squircle app icons, Jev icon, yellow arrow, green paper), `render.py` (Skia + numpy liquid glass), `sfx.py`, `align_mms.py`, `transcribe_gemini.py`, `transcript.txt`, `fonts/` (Excalifont, Urbanist, Roboto), `src/` (copied Claude/ChatGPT logos) |
| `cl2/` | `prep.py` (wallet crop, Fluent rocket/coin SVG → PNG), `render.py` (dock kick, rocket, wallet + coins), `sfx.py` (adds thud, clink), `align_mms.py`, `transcribe_gemini.py`, `transcript.txt`, `src/` (Fluent SVGs) |
| `cl3/` | `prep.py` (copies cl1's Jev/arrow/paper, upscales the 🫵, cuts + blurs 3 cl7 moments → `card*.npy`), `render.py` (push, 3 scrolling pages, video cards), `sfx.py`, `align_mms.py`, `transcribe_gemini.py`, `transcript.txt`, `fonts/` (Excalifont, Urbanist) |
| `cl4/` | copy of `4.1/` adapted to 4K: `render.py` (page pull-back, like then subscribe), `sfx.py` (2 clicks), `align_mms.py`, `transcribe_gemini.py`, `transcript.txt`, `assets/` (YouTube icons, avatar), `fonts/` (Roboto) |
| `cl5/` | `render.py` (3 cards fall in and stick), `sfx.py` (cl3's), `align_mms.py`, `transcribe_gemini.py`, `transcript.txt`, `assets/card*.npy` (copied from cl3), `fonts/` (Urbanist) |
| `cl6/` | `prep.py` (copies cl1's Jev/arrow/paper, crops the brain + Telegram logo), `render.py` (no decode: label, chain, IQ gauge, quiz card), `sfx.py` (cl3's), `align_mms.py`, `transcribe_gemini.py`, `transcript.txt`, `src/` (brain, telegram), `fonts/` (Urbanist, Roboto) |
| `rea1/` | `prep.py` (cuts owls + welcome-screen pieces from `creatives/duolingo*.png`, wing split for the wave), `render.py`, `sfx.py`, `transcribe_gemini.py` (default model now gemini-3.1-pro-preview), `align_mms.py`, `transcript.txt`, `motion_ideas.md` |
| `rea2/` | `prep.py` (cuts phone-screen clips from screen recordings → `assets/scr_left/right.npy`), `render.py` (2 floating phones + glow), `sfx.py`, `transcribe_gemini.py`, `align_mms.py`, `transcript.txt` |
| `rea3/` | `render.py` (imports `rea2/render.py`; equals sign, flip card, 3D exploded phone via `setPolyToPoly`), `sfx.py`, `transcribe_gemini.py`, `align_mms.py`, `transcript.txt`, `fonts/` (Urbanist) |
| `rea4/` | `prep.py` (crops the 4 site screenshots → `assets/page_*.png`, Duolingo screen), `render.py` (rea1's slab + cartridge, progress ring, browser window + page flips, phone, skeleton copy + scan reveal, stamps), `sfx.py`, `transcribe_gemini.py`, `align_mms.py`, `transcript.txt`, `motion_ideas.md` |
| `rea5/` | `prep.py` (avatar from `creatives/youtube-home.png`), `render.py` (1.4's channel card + cursor; the dive; `full6` renders 6rea with the pull-back head), `sfx.py` (clicks + swish), `transcribe_gemini.py`, `align_mms.py`, `transcript.txt`, `motion_ideas.md` (6 transition concepts) |
| `rea6/` | `prep.py` (Ustoz logo/mark, AI cards, icons, `scr_ustoz.npy` from `creatives/ustozai-vid.MP4`), `render.py` (v2: imports rea5's head; terminal, B-roll takeover with phone + 70+, profession icons, app icon fill), `render_v1.py` (side phone, ring), `sfx.py`, `transcript.txt` |
| `argon1/` | `prep.py` (Claude/ChatGPT/🥤/🍿 crops; the 3 game recordings → `assets/game1–3.npy`, title bar cropped to 16:9, bt709), `render.py` (the argon kit: `sparkle()`, Google Sans `text()`, lockup → page header, carousel, chips, comparison card, Material picker + cursor, closing page; see the reuse table in the notes), `sfx.py` (rea6's synths + click), `looktest.py` (the first style stills), `motion_ideas.md`, `transcript.txt`, `fonts/` (Google Sans Flex 400/500/700). The `.npy` files total about 1.6 GB and are regenerated by `python prep.py games` |
| `argon2/` | `prep.py` (Claude/ChatGPT as argon1; the user's chat/flask/code/padlock icons cropped; rea5's YouTube kit → `assets/yt/`; Google Sans Flex + Roboto → `fonts/`), `render.py` (argon1's helpers copied, not imported; `draw_open` from argon1's last frame, logos + `stamp` + `price_pill` roll + ghost squares, bar card, release-timeline chart with `draw_bar` / `spinner` / `bracket` / `chart_cam` push, Ultra card + ✗, icons + padlock, rea5's `draw_yt`), `sfx.py` (argon1's), `transcribe_gemini.py` (**retries on broken JSON**: use this copy), `align_mms.py`, `transcript.txt`, `motion_ideas.md` |
| `cl7.1/` | `render.py` (paper takeover, slot reels, Jev + arrows, selector pick; reads cl7.1 for the first 1.5 s), `sfx.py` (adds clunk), `align_mms.py`, `transcribe_gemini.py`, `transcript.txt`, `assets/` (copied from cl1), `fonts/` (from cl6) |
| `sources/` | `creatives/sources.jpg` cut into readable pieces: `sheet_00–11.jpg`, `overview.jpg`, `frames.json` |

Common helpers in the 1.x/seq01 folders: `transcribe_gemini.py AUDIO16K.wav OUT.txt [model]` (reads the key from `.env`), `align_mms.py AUDIO16K.wav GEMINI.json OUT.txt`, `strip.py NAME T0 T1` (frame strip from the ChatGPT reference; copied, mostly unused).

## 6. Assets

### Ready-to-use art (from the user)

| File | What it shows | Size | Notes |
|---|---|---|---|
| `logos/cladue-logo-removebg-preview.png` | Claude logo: orange rounded square + starburst | 500² | **Starburst is a transparent hole.** Use the fixed copy `_work/1.2/assets/claude.png` |
| `logos/chatgpt-logo-removebg-preview.png` | ChatGPT knot, black | 500² | fine as-is; cropped copy in `_work/1.3/assets/chatgpt.png` |
| `logos/telegram.png` | Telegram plane in a blue circle (`#039BE5`) | 512² | cropped copy in `_work/1.2/assets/telegram.png` |
| `logos/vs-logo-removebg-preview.png` | VS Code logo | 447² | fine as-is |
| `emojis/claude-mascot1–4.png` | Orange Claude pixel critters (old **a1–a4**): 1 detective, 2 coffee + laptop, 3 wizard, 4 chef | 500² | used in 1.1, 3.1; hue-shift to blue for a VS Code mascot |
| `emojis/mascot1–4.png` | Pixel-art people (old **b1–b4**): 1 boy, white shirt; 2 boy, glasses; 3 girl, grey jacket; 4 girl, long hair | 250² | used in 1.1 |
| `emojis/key-flaticon.png` | Flat yellow key (Flaticon) | 512² | 1.3 "API kalit"; free-standing, no tile |
| `emojis/card-flaticon.png` | Flat bank cards (Flaticon) | 512² | 1.3 "pul toʻla" |
| `backgrounds/blue-paper.png` (was `image_2026-10-09_17-50-18 (1).png`) | Blue crumpled paper photo (portrait; rotate 90°) | 736×1308 | the B-roll background of 1.1b and seq01 → `bg_paper.png` |
| `backgrounds/green-paper.png` | Green crumpled paper photo (portrait; rotate 90°) | 736×1308 | cl1 B-roll → `_work/cl1/assets/bg_paper.png` (4224×2376, grain added) |
| `logos/gemini.png`, `kimi.png`, `perplexity.png`, `grok.png`, `deepseak.png` | Gemini star on white; Kimi tile on a white card; Perplexity tile with baked shadow; Grok white-on-black; DeepSeek whale tile | various | squircle versions in `_work/cl1/assets/ic_*.png` |
| `logos/jev-ai.png` | Jev AI black mark on pink (`#e650bc`) | 640×360 | re-set on a pink squircle → `_work/cl1/assets/jev.png` |
| `emojis/paper-portrait.png` | Paper-cutout portrait of a man (bust), transparent, bottom edge ragged | 1254² | cl1 B-roll |
| `emojis/chat-bubble.png`, `flask.png`, `code.png`, `padlock.png` | Flaticon: two chat bubbles (blue + yellow, "…"); glass flask with green liquid and cork; blue `</>`; ornate gold padlock with key | 512² / 978² / 512² / 766² | argon2 (chat · test · code, padlock on code); cropped copies in `_work/argon2/assets/` |
| `arrows/arrow1.png` | Hand-drawn curved arrow, black, top-right → bottom-left | 512² | recoloured yellow in `_work/cl1/assets/arrow.png` |
| `emojis/wallet.png` | Apple-style 3D wallet emoji with green bills, transparent | 1002² | cl2 (coins drop into it; pocket line at 40 % of its height) |
| Fluent Emoji `rocket_color.svg`, `coin_color.svg` (Microsoft, MIT) | 🚀 and 🪙 as vector SVGs (look like the 3D set) | vector | `_work/cl2/src/`; rendered by `cl2/prep.py`. More at github.com/microsoft/fluentui-emoji `assets/<Name>/Color/*.svg` |
| Fluent Emoji 3D `emoji_point_3d.png` (Microsoft, MIT) | 🫵 index pointing at the viewer, 3D style | 256² | `_work/cl3/src/`; upscaled 4× by `cl3/prep.py` → `assets/emoji.png` |
| `creatives/youtube-home.png`, `airbnb.png`, `spotify.png`, `netflix.png` | iPad screenshots of the sites' home pages (YouTube = the user's own channel; Airbnb/Spotify in Russian) | ~2930 wide | REA/4 browser pages; cleaned crops in `_work/rea4/assets/page_*.png` |
| `creatives/yt-main-section.png` | YouTube watch page screenshot (Russian UI, dark) | 2072×1376 | layout reference only; rebuild as vectors |
| `creatives/yt-subs-section.png` | YouTube channel row ("Xondamir Xolmurodov", Подписаться, likes) | 1260×124 | defines the "u" unit of 4.1/1.4 geometry |
| `creatives/sources.jpg` | Storyboard board from another studio (yellow labels, 3D emoji stickers, paper takeovers) | 7613×24122 | **style direction only**; read `_work/sources/sheet_*.jpg`, not the full file |

### Prepared assets inside job folders (reuse these, don't redo the fixes)

| Asset | Where | What |
|---|---|---|
| Claude logo, hole filled | `_work/1.2/assets/claude.png`, `_work/1.3/assets/` | white starburst restored |
| Telegram, ChatGPT, key, card (cropped) | `_work/1.3/assets/` | alpha-bbox crops |
| Role characters: dasturchi, smm, telegram (menejer), biznes, frilans | `_work/1.1b/src/emoji_*.png` (originals), `assets/st_*.png`, `_work/seq01/assets/p_*.png` | the user's emoji-style people (no outline in use) |
| Money pile (stand-in, drawn in code) | `_work/1.1b/assets/st_money.png` | |
| Robot avatar, robotic brain | `_work/seq01/src/robot.png`, `brain.png` | the user's art |
| Blue paper, ready | `_work/1.1b/assets/bg_paper.png`, `_work/seq01/assets/bg_paper.png` | 2400×1350, from the photo |
| Procedural blue paper | `_work/1.1b/assets/paper.png`, `_work/1.3/assets/paper.png` | generated by `1.1b/prep.py` |
| YouTube icons: like, like_filled, dislike, bell, chevron, share, more, avatar | `_work/4.1/assets/`, `_work/1.4/assets/` | extracted from the screenshots |
| Gemini sparkle (vector) | `_work/argon1/render.py` `sparkle()` | drawn from `logos/gemini.png`'s colours; sharp at any size |
| 🥤 cup with straw, 🍿 popcorn (Fluent 3D, MIT) | `_work/argon1/assets/drink.png`, `popcorn.png` | cropped; ☕ `hot_beverage.png` there is the rejected lavender cup |

### Fonts

| Font | Where | Used for |
|---|---|---|
| Urbanist 600 / 700 / 700i / 800 / 900 | `_work/1.1b/fonts/`, `_work/1.3/fonts/` (`_work/1.2/fonts/` has the variable + Bold/ExtraBold/BoldItalic cuts) | statements (Black 900), terms (Bold Italic), labels |
| Roboto Regular / Medium / Bold | `_work/4.1/fonts/` and copies in 1.1b, 1.3, 1.4, seq01 | YouTube and chat UI |
| Excalifont (Excalidraw's hand-drawn font, OFL; Latin subset) | `_work/cl1/fonts/Excalifont-Regular.ttf` | hand-written callouts (cl1) |
| SF Pro (system) | `/System/Library/Fonts/SFNS.ttf` | macOS UI text (cl1 Spotlight) |
| Google Sans Flex 400 / 500 / 700 (Google, OFL; fontsource static cuts, covers Uzbek ʻ) | `_work/argon1/fonts/GoogleSansFlex-*.ttf` | the whole argon (Gemini) series |

### Made in code (no file needed)

Pixel office (1.1/3.1; code lost), keycap tiles, robot head / server rack / person avatar / ✓ badge (1.2), strike scribbles and underlines (1.3), YouTube card and cursor (4.1/1.4), Telegram chat card, bubbles, switch and "?" (seq01), coins (1.1b v1).

## 7. Old names → current location

| Old path (in CLAUDE.md, notes, scripts) | Now |
|---|---|
| `1.1.mp4`, `1.2.mp4` … `Sequence 01.mp4`, `1.1 (1).mp4` | `sources/<same name>` |
| `<clip>_montage_notes.md`, `MASTER_PROMPT.md`, `MOTION_SCENES.md`, `STYLE_PLAYBOOK.md`, `*_reference_learnings.md` | `files/<same name>` |
| `a1`–`a4-removebg-preview.png` | `emojis/claude-mascot1–4.png` |
| `b1`–`b4-removebg-preview.png` | `emojis/mascot1–4.png` (250 px now) |
| `cladue-logo…`, `chatgpt-logo…`, `vs-logo…`, `telegram.png` | `logos/<same name>` |
| `key-flaticon.png`, `card-flaticon.png` | `emojis/<same name>` |
| `yt-main-section.png`, `yt-subs-section.png`, `sources.jpg` | `creatives/<same name>` |
| `image_2026-10-09_17-50-18 (1).png` (blue paper) | `backgrounds/<same name>` |
| `22_daqiqada…mp4`, `28_daqiqada…mp4` | `~/Downloads/` (never in this folder) |

## 8. Known broken paths in scripts

The scripts hardcode `ROOT = "/Users/smartbook/Documents/ai-montage"` and read files straight from it. After the move, these lines fail:

| Script | Reads | Should read |
|---|---|---|
| `_work/1.1b/render*.py` | `ROOT/1.1 (1).mp4` | `ROOT/sources/1.1 (1).mp4` |
| `_work/1.2/render.py` | `ROOT/1.2.mp4` | `ROOT/sources/1.2.mp4` |
| `_work/1.2/prep.py` | `ROOT/cladue-logo-removebg-preview.png`, `ROOT/telegram.png` | `ROOT/logos/…` |
| `_work/1.3/render.py` | `ROOT/1.3.mp4` | `ROOT/sources/1.3.mp4` |
| `_work/1.3/prep.py` | `ROOT/chatgpt-logo…`, `ROOT/key-flaticon.png`, `ROOT/card-flaticon.png` | `ROOT/logos/…`, `ROOT/emojis/…` |
| `_work/1.4/render.py` | `ROOT/1.4.mp4` | `ROOT/sources/1.4.mp4` |
| `_work/4.1/render.py` | `ROOT/4.1.mp4` | `ROOT/sources/4.1.mp4` |
| `_work/4.1/prep.py` | `ROOT/yt-subs-section.png`, `ROOT/yt-main-section.png` | `ROOT/creatives/…` |
| `_work/seq01/render*.py` | `ROOT/Sequence 01.mp4` | `ROOT/sources/Sequence 01.mp4` |
| `_work/*/strip.py` | `../../22_daqiqada…mp4` / `28_daqiqada…` | `~/Downloads/…` |
| mux commands in `CLAUDE.md` and notes | `../../<clip>.mp4` | `../../sources/<clip>.mp4` |

Scripts that read only their own `assets/`, `src/` and `fonts/` folders still work, as do `sfx.py`, `align_mms.py` and `transcribe_gemini.py` (`.env` is still at the root).

## 9. Environment at a glance

- `.venv/` (Python 3.9): numpy 2.0, pillow 11.3, skia-python, imageio-ffmpeg (ffmpeg 7.1 static), faster-whisper, torch + torchaudio 2.8 (MMS_FA model cached in `~/.cache/torch/hub/checkpoints/`). No opencv.
- `.env`: the Gemini API key (`GEMINI-API-KEY`, read by `transcribe_gemini.py`). Never print it.
- Not connected in earlier sessions: the Higgsfield bridge to After Effects / Premiere. Everything was rendered in code.
