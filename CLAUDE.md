# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this folder is

This is a video-montage workspace, not a software project. Each source clip is a short talking-head video in Uzbek. The work is adding animated overlays and B-roll takeovers (logos, characters, emoji, rebuilt UIs, motion graphics) and a few sound effects, rendered frame by frame in Python. The user dictates a brief for each clip, and finished renders go in `output/`.

Read these first:
- **`INDEX.md`** is the catalog of every doc, clip, asset and pipeline, with what to use when.
- **`STYLE.md`** is the house style as shipped in the 21 finished clips: the look, the motion constants taken from the code, transitions, layout, sound, the user's rules from feedback, and a move library ("when he says X → this move, copy it from `_work/<clip>`"). Read it before designing anything. Where it disagrees with `files/STYLE_PLAYBOOK.md`, `STYLE.md` wins.

Folders and docs:
- **Folders:** `sources/` (clips: the old and 1.x clips at the top level, plus `clauds/`, `REA/` and `argon/`), `files/` (all docs below), `logos/`, `emojis/` (mascots, people, Flaticon icons, wallet…), `creatives/` (screenshots, screen recordings, `sources.jpg` storyboard), `backgrounds/` (blue and green paper photos), `arrows/`, `output/` (the clauds renders in `output/cl/`, REA in `output/REA/`), `_work/<clip>/`. The folder was reorganized on 2026-10-09: the 4.1, 1.x and seq01 scripts still use the old root paths (see `INDEX.md` §8), while the clauds and REA scripts use the new ones.
- **Series so far:** old (1.1, 2.1, 3.1, 4.1), Telegram bot (1.1b, 1.2, 1.3, 1.4, seq01), clauds (cl1–cl6, cl7.1; `clauds/cl7` not done), REA (rea1–rea6), argon (Gemini 4 Argon, 2026-10-21: argon1 done, argon2 in progress; `sources/argon/` also holds the user's three game screen recordings for argon1).
- **Clip notes:** `files/<clip>_montage_notes.md` (and `files/2.1_motion_notes.md`; REA uses `REA<n>_montage_notes.md`). There's one file per finished clip, covering the brief, final timeline, pixel layout, asset fixes and user feedback. Read the relevant one before touching a clip. When you finish a new clip, write one in the same style and add any new move or rule to `STYLE.md` §7–§8.
- **Pipelines:** `_work/<clip>/` holds the surviving pipelines for 4.1, 1.1b, 1.2, 1.3, 1.4, seq01, cl1–cl6, cl7.1 and rea1–rea6. Each has `prep.py`, `render.py`, `sfx.py`, `align_mms.py`, `transcribe_gemini.py`, `transcript.txt`, `assets/` and `fonts/`.
  - The scripts for 1.1–3.1 lived in session scratchpads and are gone, including the pixel-office drawing `office.py`. Rebuilding them means working from their notes.
  - Keep new work in `_work/<clip>/`, never only in a scratchpad.
- **`files/MOTION_SCENES.md`:** the scene library (34 templates: when the speaker says X → this design and this motion, timed to the word) and the scenario format. To this user, a **scenario** means this design and motion script per moment, never the spoken text. The frame-measured scripts of the references are `_work/claude28/motion_scenario.md` and `_work/chatgpt22/motion_scenario.md`.
- **`files/STYLE_PLAYBOOK.md`:** the video structure, colour and type system and motion constants learned from the two reference videos (`~/Downloads/28_daqiqada_Claude'ni…`, `~/Downloads/22_daqiqada_ChatGPT'ni…`). The per-video detail is in `files/claude28_/chatgpt22_reference_learnings.md`, `_work/claude28/` and `_work/chatgpt22/`. This is the theory behind the style; `STYLE.md` is what we actually ship.
- **`files/MASTER_PROMPT.md`:** the end-to-end workflow for a new job (reference video → transcript and breakdown → scenario → asset request → montage of the user's footage), with three stops for the user's approval. Follow it when the user starts a job from it.

## Environment

There is no system ffmpeg, OpenCV or Homebrew. System `python3` is 3.9.6 with no packages. The project venv `.venv/` exists (numpy, pillow, skia-python, imageio-ffmpeg, faster-whisper, fonttools + brotli for woff2 fonts, torch + torchaudio for `align_mms.py`). If it's ever lost, recreate it:

```sh
python3 -m venv .venv && . .venv/bin/activate
pip install numpy pillow imageio-ffmpeg skia-python faster-whisper fonttools brotli torch torchaudio
FF=$(python -c "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())")   # bundled static ffmpeg
```

`.env` holds the Gemini API key (`GEMINI-API-KEY`), which `transcribe_gemini.py` reads. Never print it. After Effects 2026 is installed, but the Higgsfield bridge was never connected, so every clip was rendered in code.

## Commands

Every pipeline has the same interface. Run these from `_work/<clip>/`; the scripts use absolute paths (`ROOT` is hardcoded to this folder).

```sh
python prep.py                           # crop/fix assets into assets/ (most clips have already run it)
python render.py preview 0.3 2.3 3.5     # stills + contact sheet for those times -> prev/sheet.jpg
python render.py full video_noaudio.mp4  # full render, video only
python sfx.py                            # -> sfx.wav; sound times are imported from render.SFX
```

(4.1 also has `render.py info`, and rea5 has `render.py full6`, which renders 6rea's pull-back head.)

Mux the audio as a separate step (example: 4.1; use the clip's own source and output names):

```sh
$FF -i video_noaudio.mp4 -i ../../sources/4.1.mp4 -i sfx.wav \
  -filter_complex "[2:a]aformat=channel_layouts=stereo[s];[1:a][s]amix=inputs=2:duration=first:normalize=0[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart ../../output/4.1_montage.mp4
$FF -i video_noaudio.mp4 -i ../../sources/4.1.mp4 -map 0:v -map 1:a -c copy -shortest -movflags +faststart ../../output/4.1_montage_no-sfx.mp4
```

Word timings: get Gemini's text, then force-align it with MMS_FA. Gemini's own times drift late (up to 0.7 s), and whisper lands early and fails on longer Uzbek audio.

```sh
$FF -i ../../sources/<clip>.mp4 -vn -ac 1 -ar 16000 audio16k.wav
python transcribe_gemini.py audio16k.wav gemini.txt gemini-3.1-pro-preview   # writes gemini.txt + gemini.json; or gemini-3.8-flash.
                                                                             # Pass the model: copies older than rea1 default to gemini-2.5-pro, which 404s
python align_mms.py audio16k.wav gemini.json transcript.txt
```

Check product names by ear: Gemini wrote "Jev AI" as "DeepSeek" and "Jeff AI".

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

- **Deliverables:** `<clip>_montage.mp4` (voice + sfx) and `<clip>_montage_no-sfx.mp4` (voice only). They go in `output/` (the clauds clips in `output/cl/`, REA in `output/REA/` as `REA<n>_…`, argon in `output/argon/` as `argon<n>_…`). 2.1 used `_motion` names and also has a sfx-only wav.
- **Preview first:** render a contact sheet of about 12 key timestamps and check the layout before a full render. When the look is new or ambiguous, show one still and confirm it before rendering.
- **Source quirks:** check the first and last frames of every new clip. `Sequence 01` starts on a black frame. The last frame of `1.4` is already the next segment. 3rea has a camera cut at 2.00 s.
- **Layout:** the speaker is centred and sways. His head is off-limits to overlays; only a full takeover covers him. Overlays go in the side zones and above the shoulders, cards and bars low centre, and each notes file records that clip's safe zones. Details are in `STYLE.md` §5.
- **Briefs are dictated** through speech-to-text, so file names and numbers arrive garbled. Map them to real files and to what's said in the clip, treat times as approximate, and put beats on the stressed word from the transcript. **Text the user quotes for the screen is used verbatim** (slang included); fix only obvious typos, and say so.
- **Visual style:** see `STYLE.md`. In short:
  - The user's art, logos and Flaticon icons go on screen bare and big, with a soft drop shadow: no white tile, no sticker outline, no label.
  - When the topic is a product, borrow its design language.
  - Never use neon, bloom, glow or purple/magenta gradients, even when the brief says "AI style". The one exception is a halo in the brand colour when the user asks for a glow.
  - Don't add stylization that wasn't asked for.
  - The flat pixel-art look belongs to the old series only.
- **Sound:** a handful of tiny sounds synthesized with numpy, only on key arrival moments, never during continuous motion. Each is under about 0.15 s with no tail. Pops and ticks peak around −26 to −30 dB and clicks −24 to −26 against a voice at about −1.5 dB. Pan each one toward its side of the screen. Recipes are in `STYLE.md` §6.
- **Parallel sessions:** the user often runs one session per clip. Before touching another clip's `_work/` folder or a shared doc, check its timestamps and `ListAgents`.

## Assets

`INDEX.md` §6 lists every asset and every prepared copy. Reuse the prepared copies; don't redo the fixes.

- **Claude logo:** `logos/cladue-logo-removebg-preview.png` (the filename typo is real). Background removal made its white starburst transparent. To fix it, flood-fill transparency from the border and make any transparent pixels the fill doesn't reach opaque white. The fixed copy is `_work/1.2/assets/claude.png`.
- **Other logos:** `vs-logo`, `chatgpt-logo` and `telegram` are fine as-is. Crop every sprite to its alpha bounding box.
- **Series kits:**
  - clauds: `_work/cl1/assets/` (squircle AI icons `ic_*.png`, `jev.png`, yellow `arrow.png`, green `bg_paper.png`, Excalifont)
  - Telegram bot: `_work/1.1b/assets/bg_paper.png` (blue paper) and the user's role characters
  - REA: the cartridge and 3D slab code in `_work/rea1/` and `_work/rea4/`, the phone screens in `_work/rea2/assets/`, Nunito in `_work/rea3/fonts/`
  - argon (Gemini): Google Sans Flex in `_work/argon1/fonts/`; the vector Gemini sparkle, white Gemini page, carousel, comparison card and Material picker in `_work/argon1/render.py` (reuse table in `files/argon1_montage_notes.md`)
  - the 4.1-family YouTube UI: icons and Roboto in `_work/4.1/` (and its copies)
- **Fetched emoji and fonts:** Microsoft Fluent Emoji (MIT) for missing emoji (rocket, coin, 🫵). Fonts come from fontsource or Google Fonts.
- **Old-series art:** `emojis/claude-mascot1–4.png` (formerly `a1`–`a4`) are orange Claude-style pixel critters (detective, laptop + coffee, wizard, chef), and `emojis/mascot1–4.png` (formerly `b1`–`b4`) are pixel-art people. There is no VS Code mascot; 3.1 made one by hue-shifting the orange of a1/a4 to blue.
- **YouTube screenshots:** `creatives/yt-main-section.png` and `creatives/yt-subs-section.png` (Russian UI) are layout references only. That UI is rebuilt as vectors rather than pasted in.
- Check that assets are actually present before rendering (b4 went missing once).
