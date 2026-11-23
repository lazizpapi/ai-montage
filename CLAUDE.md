# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this folder is

This is a video-montage workspace, not a software project. Each source clip is a talking-head video in Uzbek. The work is adding animated overlays and B-roll takeovers (logos, characters, emoji, rebuilt UIs, motion graphics) and a few sound effects, rendered frame by frame in Python. The user dictates a brief for each clip, and finished renders go in `output/`.

Read these first:
- **`INDEX.md`** is the catalog of every doc, clip, asset and pipeline, with what to use when.
- **`STYLE.md`** is the house style as shipped in the finished clips: the look, the motion constants taken from the code, transitions, layout, sound, the user's rules from feedback (§7), and a move library (§8: "when he says X → this move, copy it from `_work/<clip>`"). Read it before designing anything. Where it disagrees with `files/STYLE_PLAYBOOK.md`, `STYLE.md` wins.
- **`files/<clip>_montage_notes.md`** for the clip you're touching, or for the closest finished one.

## Folder map

| Folder | What's in it |
|---|---|
| `sources/` | The user's footage, one subfolder per series: `mini-agent/` (old: 1.1, 2.1, 3.1, 4.1), `JEV-AI/` (Telegram bot: `1.1 (1)`, 1.2, 1.3, 1.4, `Sequence 01`), `clauds/`, `REA/`, `argon/` (also the three game screen recordings for argon1), `art-illustration/`, `clvid/` (+ `shorts/`), `90sec/`, `claude-usage/` (clusag), `REELS/` (`01.11/`, `03.11/` + `examples/`, `clusag/` pre-cuts, `Guidline-source/` reference reels; `6.mp4` there is a byte copy of `1.mp4`), `cld+inst/` (cldinst series, from 2026-11-12), `Claude-Course/` (the Claude course, cld series, from 2026-11-18). **On 2026-11-18 (night) `sources/` was no longer in the workspace**; a new top folder `sourses/` (sic) held only `claude-course/1.1.mp4`; it now holds `claude-course/` and `caludec/` (the Claude Code course, from 2026-11-23: `1.mp4`–`18.mp4` + the user's enhanced voice for clip 1, `C8971_1-enhanced-v2.mp3`) |
| `output/` | Finished renders: old and Telegram-bot clips at the top level, then `cl/`, `REA/`, `argon/`, `art/`, `clvid/`, `90sec/`, `clusag/`, `cldinst/`, `cld/`, `claude-course/`, `claude-code/`, `REELS/`, `flame_evo/` |
| `files/` | All docs except the three at the root: clip notes, learnings, `MASTER_PROMPT.md`, `MOTION_SCENES.md`, `STYLE_PLAYBOOK.md`, `clusag_reels_plan.md` |
| `_work/<clip>/` | One pipeline per clip, plus shared tools: `clreels/` (cut and deliver reels from a talk), `clusag_kit/`, `reels_ref/`, `claude28/` and `chatgpt22/` (reference analyses), `render_queue.py` |
| `logos/`, `emojis/`, `creatives/`, `backgrounds/`, `arrows/` | The user's art: logos; mascots, people, Flaticon icons and 3D emoji; screenshots, screen recordings, `sources.jpg` storyboard, `telegram-channel.png`, `mentors/`, `lemo-opuscar-frames/`; paper photos; the hand-drawn arrow |
| `education/` | `1.mp4`–`5.mp4`: five Anthropic films (1080p, 34–91 s), put here by the user on 2026-11-18 as a style reference. A skill and a test in that style were made and rejected the same day ("the old one was better") and removed, so nothing in the workspace uses them. The earlier `1edu.mp4` and `2edu.mp4` (1080p, 30 fps, about 22 and 21 min, added 2026-11-12; the sam-styling references, analysed in `_work/samref/`) are no longer in the folder |
| `skills/` | `motion-prompt-director/` (a Claude skill and its zip), `sam-styling/` and **`clusag-styling/`** (the montage looks as one-file skills; each has an identical copy in `~/.claude/skills/`, edit both) |
| `earshot/` | A clone of github.com/Leonxlnx/earshot ("ears for coding agents": describes and scores audio, makes sounds in code), with its own `.git` and `.venv`. Third-party code: don't edit it, and don't add it to this repo |
| `.venv-win/`, `.venv/` | The Windows venv (use this one) and the old macOS venv (dead weight here) |

**Paths have moved three times, and old scripts were not updated.** New scripts (reel4 onwards, clvid 2–5, 90sec, clusag) derive `ROOT` from their own folder and run as they are. Everything older hardcodes `ROOT = "/Users/smartbook/Documents/ai-montage"`, and some also point at a source location that has since moved. `INDEX.md` §8 lists what to change in each before a re-run.

**`._*` files** are macOS sidecars. The ones left by the copy from the Mac were deleted on 2026-11-12; if new ones arrive with files copied from a Mac, they're ignored by git and safe to delete.

## Series so far

| Series | Clips | Notes |
|---|---|---|
| **old** | 1.1, 2.1, 3.1, 4.1 | Pixel-art era. Only 4.1's pipeline survives (see Pipelines) |
| **Telegram bot** | 1.1b, 1.2, 1.3, 1.4, seq01 | Blue paper B-roll |
| **clauds** | cl1–cl6, cl7.1 | 4K. `clauds/cl7` is not done |
| **REA** | rea1–rea6 | rea5 dives into rea6 |
| **argon** (Gemini 4 Argon) | argon1, argon2 | argon2 opens on argon1's last frame |
| **art** (Art Illustration course, new speaker) | art1 | From `sources/art-illustration/` |
| **clvid** (Claude making videos) | 1clvid–5clvid | 4K; 1clvid is all B-roll with a 2 s lead-in; real shorts from `sources/clvid/shorts/` |
| **90sec** (the FIKR prompt method) | 90sec | One 90 s clip, ~68 % B-roll. Delivered as v3 (glassmorphism on living gradients, line icons, smooth motion) after a hand-drawn v1 and a flat-colour v2 were rejected as childish. Kit: `_work/90sec/glass.py` |
| **clusag** ("Claude limit, 8 lifehacks") | clusag1–clusag5 | The 11-min `sources/claude-usage/clusag.mp4` cut at sentence ends into five parts. claude.ai rebuilt as the B-roll page, a chapter page per lifehack, tokens as coins flying into a counter. Full renders go through one queue, `_work/render_queue.py`, because parallel 4K renders ran the PC out of memory. Start from `files/clusag1_montage_notes.md` |
| **cldinst** ("connect Claude / GPT / Gemini to Instagram") | cldinst1, cldinst2, cldinst3, cldinst7 | The first series in **sam-styling** (the skill in `skills/sam-styling/`): dark pages where every object appears on the word that names it, captions on his face for questions, tiles beside his head. The kit is `_work/cldinst1/sam.py`; start from `files/cldinst1_learnings.md`, then `files/cldinst1_montage_notes.md` |
| **cld** (the Claude course, `sources/Claude-Course/`) | 1cld–9cld | Lesson 1 intro, 4K, a new blue room. **The clusag look on `clusag_kit`** (imported, not copied), ~73 % B-roll; cl1's squircle AI logos; the user's Anthropic mark cut out in `_work/1cld/prep.py`. Ends on a "4 xil yoʻli" page with four "?" slots for the next lesson to fill (4 by the user's call, though he says "uch"). **For every new clip of this kind use the `clusag-styling` skill** (`skills/clusag-styling/SKILL.md`), then `files/1cld_montage_notes.md`. 2cld–9cld (2026-11-18, one session each, all in `output/cld/`): incognito, paid features and plans, Projects (4cld ends on the page 5cld opens on), Claude's Whiteboard, automation, the Pro plan, Max / Ultra. The plans are **Free · Pro · Max · Ultra**, and 3cld shows no prices (the user's call). Renders went one at a time through `_work/cld_queue.py` (GPU lock `cld_heavy.py`, dashboard `cld_status.py`). `sources/Claude-Course/1.1cld`–`1.9cld` are not montaged |
| **claude-course** (`sourses/claude-course/`) | 1.1, 1.2, 1.3, 2.1, 2.5 | Computer Use, the intro (2026-11-18), in the clusag look via the `clusag-styling` skill, ~82 % B-roll: Claude's orange tagged cursor driving a framed monitor, Premiere and a Meta ads page rebuilt, the manual screenshot → ask → fix loop with a step counter, the user's Computer use settings rebuilt. Pipeline `_work/1.1cc/`, delivered as `output/claude-course/1.1_montage….mp4` (`output/cld/1.1cld_montage.mp4` is a different talk). Start from `files/1.1cc_montage_notes.md`. **1.2** (26.7 s, the privacy warning): "don't give it medical / password / bank files" as kind cards → a struck arrow to Claude, copies flying to "?" slots, Anthropic's skeleton notice, padlocks + the switch on; `_work/1.2cc/`, `files/1.2cc_montage_notes.md`. **1.3** (8.7 s outro, no jump cut): one page held to the end, the settings switch as the cable Claude → computer, then a "Keyingi dars" hub of app tiles round Claude; `_work/1.3cc/`, `files/1.3cc_montage_notes.md`. **2.1** (27.8 s, lesson 2 opens, no jump cut): recap = 1.1's opening page retimed, then a hub where Notion · Drive · Google · Excel · Instagram · YouTube fill six slots round Claude ("N ta ilova"), then apps → Claude → an "Analitika" card, held; the user's Drive / Excel logos redrawn as vectors; `_work/2.1cc/`, `files/2.1cc_montage_notes.md`. **2.5** (40.9 s, what a Connector is, jump cuts 3.60 / 22.96): a name card, the manual Notion → claude.ai copy-paste with the viewer's cursor and "Siz: N qadam", you as a courier carrying parcels ("N marta"), then 2.1's hub with a plug on every line, held; `_work/2.5cc/`, `files/2.5cc_montage_notes.md`. `2.4.mp4` isn't in the folder, and `output/claude-course/2.2cld`–`3.3cld_montage.mp4` were made outside this workspace (no pipeline here) |
| **claude-code** (`sourses/caludec/`, the Claude Code course) | 1, 5 | Lesson 1 intro (2026-11-23, 127.4 s, ~83 % B-roll), the clusag look via the `clusag-styling` skill: Claude Code's mark and dark terminal, a calculator, the course columns, inside Claude (6 / 6), "Claude" + "Code" into a slot, code writing itself behind Claude's cursor and building agents, the **three ways** (the app's Code switch from the user's screenshot, Terminal / CLI, an IDE extension: VS Code / Antigravity) with a navigator, ways 2–3 into "Keyingi dars", way 1 "Bugun", held. Pipeline `_work/1ccd/`, delivered as `output/claude-code/1_montage.mp4` + `_no-sfx`, plus **`1_enhanced+sfx.wav`** (the user's enhanced voice `sourses/caludec/C8971_1-enhanced-v2.mp3`, shifted 25.7 ms onto the video's clock, + the same sfx) and `1_sfx_only.wav`. Start from `files/1ccd_montage_notes.md`. **5** (2026-11-23, 23.8 s, what the Local environment is, no jump cut, ≈ 85 % B-roll, `_work/5ccd/`, `output/claude-code/5_montage.mp4`) is **the first clip drawn and moved the better way** the user asked for ("improving, not just changing"; "everything has to be better … more natural, more motion animation style … not like AI slop type"): layered objects (a folder that opens in perspective, paper sheets with real words on them, an app assembling), drawn glyphs instead of boxed line icons, warm two-part shadows, springs with no overshoot, one camera instead of pushes, things coming out of and going into other things. That craft is **the default of the `clusag-styling` skill** since the same night ("update the skill too"); the delivered file is v2 (v1 in `_work/5ccd/v1/`). Read `files/5ccd_montage_notes.md` and copy `_work/5ccd/render.py` for how things are drawn and moved. `2.mp4`–`18.mp4` are in the folder, not montaged |
| **REELS** (vertical 9:16) | reel1–reel15 | See below |
| **flame_evo** | demo only | The user's 9 flame PNGs morphed into one animation; not on a clip yet. Needs `opencv-python-headless`, which is not in `.venv-win` |

**REELS**, in three batches:
- **reel1–reel3** (2026-10-27) from `sources/REELS/01.11/1–3.mp4`. The files were moved there from `sources/REELS/1–3.mp4`, and their scripts still point at the old path.
- **reel4–reel7** (2026-11-03) from the 4K batch `sources/REELS/03.11/1–4.mp4`, one session each: reel4 (the Replica skill, the Uzbek version of reference 1), reel5 (the lemo-opuscar skill, reference 7 = `Guidline-source/7.mp4`, with the user's own example videos from `03.11/examples/`), reel6 (`/advisor`), reel7 (the mentor skill).
- **reel8–reel15** (2026-11-04), the **clusag reels**: the 11-min clusag talk re-cut into 8 vertical reels, one per lifehack. The plan is `files/clusag_reels_plan.md`. The pre-cuts `sources/REELS/clusag/r1–r8.mp4` come from `_work/clreels/cut.py`, which places pause cuts only inside real silence. `files/reel8_montage_notes.md` covers framing a landscape talk and the rules from the user's feedback.

For any reel, read `files/REELS_reference_learnings.md` §12 (the current recipe) first. For another reel cut from a talk, copy `_work/reel15/render.py` and deliver with `_work/clreels/deliver.py`, which joins the chunks, checks the seams, muxes both files and makes the final sheet. For a reel shot vertically, start from `_work/reel7/render.py`.

## Docs

- **Clip notes:** `files/<clip>_montage_notes.md` (also `files/2.1_motion_notes.md`; REA uses `REA<n>_montage_notes.md`). There's one file per finished clip, covering the brief, final timeline, pixel layout, asset fixes and user feedback. Read the relevant one before touching a clip. When you finish a new clip, write one in the same style, add any new move or rule to `STYLE.md` §7–§8, and add the clip's rows to `INDEX.md` §2, §3 and §5.
- **Learnings:** the first clip of a series also gets a `files/<clip>_learnings.md` (process, kit tokens, every move as a recipe, lessons, a checklist for the next one): `argon2_learnings.md` for argon, `reel1_learnings.md` for reels, `cldinst1_learnings.md` for cldinst and sam-styling.
- **`files/MOTION_SCENES.md`:** the scene library (34 templates: when the speaker says X → this design and this motion, timed to the word) and the scenario format. To this user, a **scenario** means this design and motion script per moment, never the spoken text. The frame-measured scripts of the references are `_work/claude28/motion_scenario.md` and `_work/chatgpt22/motion_scenario.md`.
- **`files/STYLE_PLAYBOOK.md`:** the video structure, colour and type system and motion constants learned from the two reference videos (the 28-minute Claude and 22-minute ChatGPT videos, which were never kept in this folder). The per-video detail is in `files/claude28_reference_learnings.md`, `files/chatgpt22_reference_learnings.md`, `_work/claude28/` and `_work/chatgpt22/`. This is the theory behind the style; `STYLE.md` is what we actually ship.
- **`files/MASTER_PROMPT.md`:** the end-to-end workflow for a new job (reference video → transcript and breakdown → scenario → asset request → montage of the user's footage), with three stops for the user's approval. Follow it when the user starts a job from it.

## Pipelines

Every finished clip except 1.1, 2.1 and 3.1 has its pipeline in `_work/<clip>/`. Those three were written in session scratchpads and are gone, including the pixel-office drawing `office.py`; rebuilding them means working from their notes. **Keep new work in `_work/<clip>/`, never only in a scratchpad.**

A pipeline folder holds `prep.py`, `render.py`, `sfx.py`, `align_mms.py`, `transcribe_gemini.py`, `transcript.txt`, `assets/` and `fonts/`. Earlier versions stay beside the current one as `render_v1.py`, `render_v2.py`.

- **Reels** add a person matte (`prep.py matte`, RobustVideoMatting ONNX via onnxruntime → `matte/`, `head.json`) and `motion_scenario.md`. From reel4 on, each `render.py` is self-contained and takes `full OUT f0 f1` to render a frame range, so a reel renders as chunks that are joined afterwards. reel3's `render.py` is generated by `assemble.py`; never copy `assemble.py`, copy an assembled `render.py`.
- **`_work/reels_ref/`** holds the analysis of the 5 reference reels (cuts, word timings, sound, stills, `anatomy.jpg`, `reel_breakdowns.md`) and the tools that produced it.
- **Which one to copy:** `INDEX.md` §5 describes every folder, and `STYLE.md` §8 maps a spoken idea to the clip that already built it.

## Environment

The workspace has run on **Windows** at `D:\ai-montage` since 2026-11-03.

- **Python:** `.venv-win/Scripts/python` (numpy, pillow, skia-python, imageio-ffmpeg, faster-whisper, fonttools + brotli, onnxruntime and onnxruntime-gpu, torch + torchaudio 2.6 cu124). No OpenCV.
- **ffmpeg:** on PATH, and also bundled with imageio-ffmpeg (`imageio_ffmpeg.get_ffmpeg_exe()`).
- **Run every script with `PYTHONUTF8=1`**, or Python writes cp1251 and crashes on ʻ.
- **Skia's default surface is BGRA on Windows.** Create frame surfaces with `skia.Surface(array, colorType=skia.kRGBA_8888_ColorType)`, or red and blue swap.
- **`ROOT`:** derive it from the script's folder. Mac-era scripts hardcode `/Users/smartbook/...` and macOS fonts (SF Mono, Menlo); fall back to `C:/Windows/Fonts/consola.ttf`. `_work/reel4/render.py` is Windows-safe and can serve as the example.
- **Stills from 4K HEVC sources:** seek with `-ss` before `-i`, not `select=eq(n,…)`.
- **bt709 tags:** the bundled ffmpeg ignores `-color_primaries` and `-color_trc` on the encoder. Add `setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709` to the encode `-vf`.
- **Memory:** several 4K renders at once run the PC out of memory. One 4K render chunk is ≈ 2 GB (≈ 0.4 GB Python + ≈ 1.6 GB for the x264 encoder): at most 7 at once with nothing else open, 4 with Premiere open (measured on 2.5cc). With motion-blurred moves and the decoder counted it is more: on 1ccd (h264 source, 2026-11-23) each chunk held ≈ 0.9 GB Python + ≈ 1.9 GB encoder + ≈ 1.1 GB decoder, and 6 at once left 1 GB free with the pagefile paging out (no thrashing; the pagefile on D: is system-managed and grows): run 5 for a 4K clip with many moves. Queue them (`_work/render_queue.py` for clusag, `_work/cld_queue.py` for the cld clips, both READY → RENDERED) or render in chunks. The GPU (RTX 3050, 6 GB) holds one whisper large-v3 at a time: `_work/cld_heavy.py` serializes GPU steps.
- **Skia is slow on full 4K frames** (raster backend): a full-frame blend costs 0.2–0.5 s, a colour filter 0.5 s, a scaled draw 1.3 s, a big blur or a blurred full-frame layer 3–4 s. Do full-frame work on the arrays (copy, LUT, PIL `resize(box=…)`, uint16 blends) and blur in a half- or quarter-size surface; let Skia draw only what sits on top. `_work/cldinst1/render.py` (`compose`, `base_face`, `soft`) is the example.
- **faster-whisper + the installed PyAV:** `transcribe(path)` fails with `open() got an unexpected keyword argument 'metadata_errors'`. Read the wav with `wave` and pass the samples (`_work/cldinst1/whisper_local.py`).

If `.venv-win/` is ever lost, recreate it (PowerShell):

```sh
python -m venv .venv-win
.venv-win\Scripts\pip install numpy pillow imageio-ffmpeg skia-python faster-whisper fonttools brotli onnxruntime
.venv-win\Scripts\pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu124
```

The macOS venv `.venv/` (Python 3.9) came along in the copy and doesn't run here. On the Mac there was no system ffmpeg, OpenCV or Homebrew, and ffmpeg came from imageio-ffmpeg.

`.env` holds the Gemini API key (`GEMINI-API-KEY`), which `transcribe_gemini.py` reads. Never print it. The key's prepaid credits ran out on 2026-10-27, and since 2026-11-12 it is rejected outright (401 `ACCESS_TOKEN_TYPE_UNSUPPORTED`); see the whisper fallback below. After Effects was installed on the Mac, but the Higgsfield bridge was never connected, so every clip was rendered in code.

## Commands

Every pipeline has the same interface. Run these from `_work/<clip>/` with `PYTHONUTF8=1` and the venv's Python.

```sh
python prep.py                           # crop/fix assets into assets/ (most clips have already run it)
python render.py preview 0.3 2.3 3.5     # stills + contact sheet for those times -> prev/sheet.jpg
python render.py full video_noaudio.mp4  # full render, video only
python sfx.py                            # -> sfx.wav; sound times are imported from render.SFX
```

Extras: 4.1 has `render.py info`; rea5 has `render.py full6`, which renders 6rea's pull-back head; the reels have `render.py still <t>` for one full-size frame and `render.py full OUT f0 f1` for a frame range.

Mux the audio as a separate step (example: 4.1; use the clip's own source and output names):

```sh
ffmpeg -i video_noaudio.mp4 -i ../../sources/mini-agent/4.1.mp4 -i sfx.wav \
  -filter_complex "[2:a]aformat=channel_layouts=stereo[s];[1:a][s]amix=inputs=2:duration=first:normalize=0[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart ../../output/4.1_montage.mp4
ffmpeg -i video_noaudio.mp4 -i ../../sources/mini-agent/4.1.mp4 -map 0:v -map 1:a -c copy -shortest -movflags +faststart ../../output/4.1_montage_no-sfx.mp4
```

The clusag reels skip this step: `python ../clreels/deliver.py reelN n` joins the chunks and does both muxes.

**Word timings:** get Gemini's text, then force-align it with MMS_FA. Gemini's own times drift late (up to 0.7 s), and whisper lands early and fails on longer Uzbek audio.

```sh
ffmpeg -i ../../sources/<series>/<clip>.mp4 -vn -ac 1 -ar 16000 audio16k.wav
python transcribe_gemini.py audio16k.wav gemini.txt gemini-3.1-pro-preview   # writes gemini.txt + gemini.json; or gemini-3.8-flash.
                                                                             # Pass the model: copies older than rea1 default to gemini-2.5-pro, which 404s
python align_mms.py audio16k.wav gemini.json transcript.txt
```

Use argon2's copy of `transcribe_gemini.py`, which retries on broken JSON. Check product names by ear: Gemini wrote "Jev AI" as "DeepSeek" and "Jeff AI".

**If Gemini fails** (`RESOURCE_EXHAUSTED`: no credits), use the whisper fallback, as reel3, art1, the clvid clips and clusag did:
1. faster-whisper large-v3 (cached, `language="uz"`) gives a rough text for a clip under a minute. Give it a neutral prompt in Uzbek Latin; without one it writes garbled Cyrillic, and a prompt containing expected words puts those words in the output. For a long video, run whisper on each part alone.
2. Correct it by hand (e.g. "sonitilek" = "sunʼiy intellekt") and write it as `text.json` in Gemini's shape: `{"sentences": [{"text", "words": [{"w"}]}]}`.
3. Run `python align_mms.py audio16k.wav text.json transcript.txt`.
4. Ask the user to confirm the words you're unsure of, unless they never go on screen.

## How the renders work

All clips share the same pipeline:

1. ffmpeg decodes the source to raw frames on stdout (`-vf scale=in_color_matrix=bt709:in_range=tv,format=rgba`). Full-range iPhone screen recordings decode with `in_range=pc`.
2. Python composites each frame: Pillow for 1.1 and 3.1, Skia for everything since. Frames with no overlay pass through untouched. An all-B-roll clip (cl6) doesn't decode the source at all.
3. Frames are piped to libx264 (CRF 15–16, `preset medium`, `yuv420p`, `out_color_matrix=bt709` plus bt709 tags), so the untouched frames match the source. Measure that by decoding both files to raw Y and comparing frame i to frame i, not with ffmpeg's `psnr` filter.
4. Audio is muxed afterwards: the original voice plus synthesized sfx through `amix=normalize=0`. The voice is never ducked.

In `render.py`, each frame's state is a pure function of time `t`. The timeline is a block of constants at the top (`PAPER`, `JEV_POP`, `SUB_CLICK`, `ZOOM_OUT`, …), each commented with the word it lands on, and every draw function derives from them. Retiming means editing constants and re-rendering, and `sfx.py` imports `SFX` from the same file, so the sounds follow.

Motion blur averages sub-frames over a half-frame shutter (`SHUTTER = 0.5`), but only inside the windows listed in `MOVES` (4–14 samples). `blur_samples(t)` picks the count. Punch-ins and cuts split the scene list, so blur never straddles them.

Geometry for the 4.1-family YouTube UI (4.1, 1.4, cl4, rea5) is in "u", meaning pixels of `yt-subs-section.png`. The camera pull-back scales about a fixed point (`QX, QY`), so the player rect maps exactly onto the full frame at p=0.

## Conventions

- **Format:** output keeps the source's size, frame rate and length. All audio is AAC 48 kHz stereo.

  | Series | Size | Frame rate | Voice peak |
  |---|---|---|---|
  | old (1.1–4.1) | 2940×1912 | 29.97 (`30000/1001`) | −7.5 dB |
  | Telegram bot (1.1b–1.4, seq01) | 1920×1080 | 23.976 (`24000/1001`) | about −1.5 dB |
  | clauds | 3840×2160 | 29.97 | about −1.5 dB |
  | REA | 1920×1080 | 29.97 | about −1.5 dB (rea6: −2.5) |
  | argon | 1920×1080 | 29.97 | about −1.5 dB |
  | REELS | **1080×1920** (9:16). The 03.11 batch is shot 2160×3840, and the clusag reels are cut from a 4K landscape talk; both render at 1080×1920 | 29.97 | about −1.5 dB (03.11 batch: 0.0 dB, already limited) |
  | art | 3840×2160 | 29.97 | −4.3 dB |
  | clvid | 3840×2160 | 29.97 | about −1.5 dB |
  | 90sec | 3840×2160 | 29.97 | −1.4 dB |
  | clusag | 3840×2160 | 29.97 | −1.4 dB |
  | cldinst | 3840×2160 | 29.97 | 0.0 dB (already limited) |
  | cld | 3840×2160 | 29.97 | −1.4 dB |
  | claude-course | 3840×2160 | 29.97 | −1.4 dB |
  | claude-code | 3840×2160 | 29.97 | −1.3 dB (the enhanced voice: −6.2 dB) |

  Two clips are longer than their source on purpose: 1clvid (a 2 s lead-in) and the clusag reels (his last frame held under the CTA).

- **Deliverables:** `<clip>_montage.mp4` (voice + sfx) and `<clip>_montage_no-sfx.mp4` (voice only), in the series' folder under `output/` (REA as `REA<n>_…`, argon as `argon<n>_…`, and so on). 2.1 used `_motion` names and also has a sfx-only wav.
  - **What's on disk differs for two series**, because the user tidied them after delivery: `output/REELS/` holds one file per reel, named `1.mp4`–`15.mp4`, and `output/clvid/` holds only the `_montage.mp4` files. Don't overwrite or rename these. A new reel is still delivered under the `reel<n>_montage` names.
- **Preview first:** render a contact sheet of about 12 key timestamps and check the layout before a full render. When the look is new or ambiguous, show one still and confirm it before rendering. Read stills at full size; small contact sheets hide mistakes.
- **Source quirks:** check the first and last frames of every new clip. `Sequence 01` starts on a black frame. The last frame of `1.4` is already the next segment. 3rea has a camera cut at 2.00 s.
- **Layout:** the speaker is centred and sways. His head is off-limits to overlays; only a full takeover covers him. Overlays go in the side zones and above the shoulders, cards and bars low centre, and each notes file records that clip's safe zones. Details are in `STYLE.md` §5.
- **Briefs are dictated** through speech-to-text, so file names and numbers arrive garbled. Map them to real files and to what's said in the clip, treat times as approximate, and put beats on the stressed word from the transcript. **Text the user quotes for the screen is used verbatim** (slang included); fix only obvious typos, and say so.
- **Visual style:** see `STYLE.md`. In short:
  - The user's art, logos and Flaticon icons go on screen bare and big, with a soft drop shadow: no white tile, no sticker outline, no label.
  - When the topic is a product, borrow its design language.
  - Never use neon, bloom, glow or purple/magenta gradients, even when the brief says "AI style". The one exception is a halo in the brand colour when the user asks for a glow.
  - Don't add stylization that wasn't asked for. A hand-drawn look and a flat-colour look were both rejected as childish on 90sec.
  - B-roll has to be B-roll: an idea gets a full page, not a small card beside his face (the user's feedback on clusag1).
  - The flat pixel-art look belongs to the old series only.
  - **REELS are the exception** (the user's call, 2026-10-27): they keep the reference reels' glow (CTA keyword, card edges + border beam, accent words on dark). Product cards still avoid "AI slop": the product's own paper, ink and type, flat meters, no emoji or gradients inside the card. The reel layout rules (split hook, 1:1 framing, caption under the chin, Instagram's cropped top ~190 px) are in `STYLE.md` §7 and `files/REELS_reference_learnings.md` §12.
- **Sound:** a handful of tiny sounds synthesized with numpy, only on key arrival moments, never during continuous motion. Each is under about 0.15 s with no tail. Pops and ticks peak around −26 to −30 dB and clicks −24 to −26 against a voice at about −1.5 dB. Pan each one toward its side of the screen. Recipes are in `STYLE.md` §6. **REELS** match the references' density instead: a soft whoosh on every layout change and card push, typing under typed text, a pop per named item, a ding per result (~34 sounds in 45 s, all well under the voice).
- **Ambiguous feedback:** when a dictated note has two readings, render stills of both and ask before a full re-render (a wrong guess on reel2 v2 cost a full render). Keep the previous version's renderer.
- **Approvals:** the user approves a plan with a bare "yes". Put a default next to every question in the plan, build with those defaults, and list them again on delivery so they can be corrected.
- **Parallel sessions:** the user often runs one session per clip. Before touching another clip's `_work/` folder or a shared doc (`CLAUDE.md`, `INDEX.md`, `STYLE.md`), check its timestamps and `ListAgents`.
- **Git:** one commit so far (2026-10-22); everything since is uncommitted. Footage, renders and intermediates are ignored (`.gitignore`). Commit only when asked.

## Assets

`INDEX.md` §6 lists every asset and every prepared copy. Reuse the prepared copies; don't redo the fixes.

- **Claude logo:** `logos/cladue-logo-removebg-preview.png` (the filename typo is real). Background removal made its white starburst transparent. To fix it, flood-fill transparency from the border and make any transparent pixels the fill doesn't reach opaque white. The fixed copy is `_work/1.2/assets/claude.png`.
- **Other logos:** `vs-logo`, `chatgpt-logo` and `telegram` are fine as-is. Crop every sprite to its alpha bounding box. Several logos have no transparency at all (`ollama`, `qwen`, `veo`, `procreate`); `INDEX.md` §6 says which.
- **Series kits:**
  - clauds: `_work/cl1/assets/` (squircle AI icons `ic_*.png`, `jev.png`, yellow `arrow.png`, green `bg_paper.png`, Excalifont)
  - Telegram bot: `_work/1.1b/assets/bg_paper.png` (blue paper) and the user's role characters
  - REA: the cartridge and 3D slab code in `_work/rea1/` and `_work/rea4/`, the phone screens in `_work/rea2/assets/`, Nunito in `_work/rea3/fonts/`
  - argon (Gemini): Google Sans Flex in `_work/argon1/fonts/`; the vector Gemini sparkle, white Gemini page, carousel, comparison card and Material picker in `_work/argon1/render.py` (reuse table in `files/argon1_montage_notes.md`); argon2's release timeline, price-pill roll, stamps and plan card in `_work/argon2/render.py`
  - REELS: reel1's kit (leaf-shadow plate, rounded window + head pop-out, Inter Display + DM Serif Display Italic, card frame with accent edge + beam, terminals, Reel/Telegram/DM UIs) lives on in every later reel's `render.py`; start from reel7 (vertical footage) or reel15 (a talk). The user's channel is `creatives/telegram-channel.png`; their Instagram is @xondamir.ai
  - art: the artist's sheet cut up in `_work/art1/assets/` (character + pencil version, photo card, sphere, brush tabs, swatches, clean Procreate logo), Caveat Brush, the rebuilt Procreate UI and drawn brush/Pencil in `_work/art1/render.py`
  - clvid: the dark stage and the cards that play real shorts in `_work/1clvid/`; the shared kit in `_work/2clvid/prep.py`
  - 90sec: `_work/90sec/glass.py` (gradients, frosted glass with real backdrop blur, Inter variable, Lucide icons)
  - clusag (claude.ai rebuilt): `_work/clusag_kit/kit.py` (thread, composer, coins, files, chapter page)
  - cldinst (sam-styling): `_work/cldinst1/sam.py` (dark page, tiles, windows, captions, cursors, connectors, handwriting, crumble) and the 512 px app tiles in `_work/cldinst1/assets/`
  - the 4.1-family YouTube UI: icons and Roboto in `_work/4.1/` (and its copies)
- **Fetched emoji and fonts:** Microsoft Fluent Emoji (MIT) for missing emoji (rocket, coin, 🫵). Fonts come from fontsource or Google Fonts.
- **Old-series art:** `emojis/claude-mascot1–4.png` (formerly `a1`–`a4`) are orange Claude-style pixel critters (detective, laptop + coffee, wizard, chef), and `emojis/mascot1–4.png` (formerly `b1`–`b4`) are pixel-art people. There is no VS Code mascot; 3.1 made one by hue-shifting the orange of a1/a4 to blue.
- **YouTube screenshots:** `creatives/yt-main-section.png` and `creatives/yt-subs-section.png` (Russian UI) are layout references only. That UI is rebuilt as vectors rather than pasted in.
- Check that assets are actually present before rendering (b4 went missing once).

### Finding art online (learned on art1, 2026-10-31)

When the user says "find it on emojis.com / Flaticon", or a clip needs a prop nobody supplied, look it up in the **built-in browser pane** (`mcp__Claude_Browser__*`). Read pages with `get_page_text` or a little `javascript_tool`, and take screenshots only to judge the look.

- **emojis.com** has AI-made 3D emoji, which is the user's pick for props (palettes, brushes, a tablet with a stylus, a cartoon kid with a palette all exist).
  - Search with `https://www.emojis.com/search/<words>`, using `%20` for spaces. `?query=` is ignored.
  - The grid lazy-loads, so wait 8–15 s before a screenshot.
  - Each result opens at `/emoji/<slug>-<id>` with a **Download** button. The image is a webp served from `imgproxy.attic.sh/…/plain/https://attic.sh/<id>`, about **509 px** in the original.
  - Keep them to about 500 px on screen at 4K (about 600 at 1080p) or they go soft.
  - Quality and colour vary by creator, so pick ones that fit the clip's palette.
  - Whether Download needs a sign-in is untested.
- **Flaticon** has flat icons.
  - Search with `https://www.flaticon.com/search?word=<words>&color=color` (colour icons). Click **Reject All** on the cookie banner.
  - Results lazy-load. Scroll, or list `a[href*="/free-icon/"]` with JS.
  - An icon page is `/free-icon/<name>_<id>`. The free download is **PNG up to 512 px**; SVG, EPS and PSD carry a crown (Premium).
  - The direct file is `https://cdn-icons-png.flaticon.com/512/<first 4 digits of id>/<id>.png`.
  - Free icons need attribution under Flaticon's licence, so tell the user.
  - Brand searches ("procreate") return generic art icons, not the logo. Ask the user for logos.
- **Downloading:** ask in chat before saving any file, giving the name, source and size. Never sign in or create an account. Save raw files to `emojis/` or `logos/`, and the prepared crop to `_work/<clip>/assets/`. If the user downloads it, they drop it in the same folders.
- **Logos from free-PNG sites** (PNGate and the like) often come as an *opaque* PNG with a fake checkerboard and a watermark baked in (`logos/procreate.png` did). Check `Image.getchannel("A").getextrema()`: `(255, 255)` means there's no real transparency. Cut the art out by flooding the light checker from the border (`_work/art1/prep.py`, the logo block).
- **Fonts:**
  - fontsource on jsDelivr: `https://cdn.jsdelivr.net/npm/@fontsource/<family>@5.0.0/files/<family>-latin-400-normal.woff2`, converted to TTF with fontTools (`_work/art1/prep.py fonts`).
  - Check the Uzbek letters. Caveat Brush has no ʻ (U+02BB), so use ‘ (U+2018) or another font for words like "oʻ".
- **When nothing fits,** draw the generic prop in code (art1's `draw_brush`, `draw_pencil`), and say it's a stand-in.
