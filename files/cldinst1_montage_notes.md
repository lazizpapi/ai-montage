# cldinst1: "Claude / GPT / Gemini → Instagram", the intro (2026-11-12)

The first clip of the **cldinst** series and the first clip edited in **sam-styling** (`skills/sam-styling/SKILL.md`): he keeps handing the screen to dark pages where every object is the thing he is naming and appears on its word.

**Brief (dictated):** "first transcribe and learn what is going on and use /sam-styling, tell me what resources need if there is any". After the plan and the asset list the user sent the logos and screenshots and answered the questions (below), then approved ten stills with "Yes, render it".

**Files:** source `sources/cld+inst/cld+inst1.mp4` (3840×2160, 29.97 fps, h264, 2697 frames, 89.99 s, one take, no cuts; voice peak 0.0 dB, mean −20 dB). Pipeline in `_work/cldinst1/`: `sam.py` (the sam-styling kit, reusable), `render.py`, `sfx.py`, `prep.py`, `make_text.py` → `text.json`, `align_mms.py` → `transcript.txt`, `whisper_local.py`, `motion_scenario.md` (the plan). Renders in `output/cldinst/`: `cldinst1_montage.mp4`, `cldinst1_montage_no-sfx.mp4`.

**Transcript:** Gemini's key now returns 401 (`ACCESS_TOKEN_TYPE_UNSUPPORTED`), so whisper large-v3 → corrected by hand → MMS. faster-whisper's own audio decoder breaks with the installed PyAV (`open() got an unexpected keyword argument 'metadata_errors'`); `whisper_local.py` here reads the wav with `wave` and passes the samples. Whisper heard "qanaqa qilib" as "kanak klip", "ManyChat" as "mini chat", "ChatGPT" as "chaji pichi". Unsure, not on screen: "Ha, aytgancha" (19.6). At 57.9 `text.json` still has my first guess, "salgina qiyinroq jarayon"; he says "sal-pal qiyin" (the user confirmed it on 2026-11-12), and the words after it stay unclear.

**Frame:** speaker centred (head x ≈ 37–56 %, y ≈ 5–45 %), black sweater, glasses; plant and green lamp left, white floor lamp right (shade x 68–92 %, y 8–36 %), a black laptop lid over the lower right (x > 58 %, y > 69 %). Free zones: left of the head, right of the head over the lamp, the chest.

## What the user supplied

| Asked for | Got |
|---|---|
| Logos | `logos/instagram.webp`, `logos/meta.png` (opaque, baked checkerboard: cut out by saturation in `prep.py`), `logos/manychat.png` (black on white → white tile), `logos/chatplace.png` (gradient squircle inside a white circle: the squircle is cut out) |
| The previous Telegram video | `creatives/claude-telegram-thumb.jpg`, title "Telegramda 1000 dollarlik — AI Agent Yasaymiz", length 19:33 |
| The Remote Control switch | `creatives/remote-control-toggle.png` (Claude Code desktop, Environment panel, switched off) |
| The Meta permission steps | "i dont have them just draw" |
| Instagram profiles | "use default and create new company just from your own" |
| YouTube channel | `creatives/yt-channel-row.png`: Xondamir Xolmurodov, @xondamir_ai, 6,82 тыс. подписчиков (Russian UI) |

## v2 (2026-11-12, after the user watched v1)

**Feedback (dictated, with three screenshots):** "1. insta vlog pic 2. company insta page pic 3. telegram profile chat pic 4. @creatives/yt-subs-section.png for subscribing and any yt stuff use these, dont use my cute pout pic use these. And also can you sometimes just add captions when there is not animation, or just a bit animation into my face, no b-roll times. Some motions are kind of fast between them, not like giving transition smooth, make the animation motion smoother."

What changed (v1 is kept as `render_v1.py` + `sam_v1.py`; the table below describes v2 where they differ):

- **Real profiles.** `creatives/insta-xondamir-profile.png` and `insta-ustozai-profile.webp` are rebuilt as Instagram headers in `profile_card`: xondamir.ai ✔ · Xondamir Xolmurodov · 48 posts / 17,1K followers / 17 following, and ustozai · Ustoz AI · 465 / 70,7K / 16 in place of the made-up "nur.kafe". His avatar everywhere (Instagram, Telegram card, YouTube card and row, the crowd) is the circle cut from his Instagram screenshot, not a crop of the footage. The Telegram card says "Xondamir Xolmurodov", as in `creatives/telegram-xondamir-chat.png`.
- **YouTube row.** Rebuilt from `creatives/yt-subs-section.png` in YouTube's light theme: one white bar with the picture, name, "6,99 ming obunachi" (the count the user gave on 2026-11-12; his screenshots say 6,82 and, older, 3,38), a black "Obuna boʻlish" pill that becomes a grey "Obuna boʻlingan" with a bell, and the like | dislike pill, 20 → 21 with the thumb filling. Text is in Uzbek; the screenshot is the Russian UI.
- **Captions on the face-only stretches:** "mana bu video **aynan siz uchun**" (10.8), "va biz **boshladik**" (35.2, fading into the dip to black), "U ruxsat olish **sal-pal qiyin**" (56.4), "oʻziga **qoʻyib beramiz**" (89.1, held to the end). At 56.4 the Meta tile with its red lock also sits right of his head (`fo_meta_lock`).
- **Slower, smoother motion.** Arrivals 0.5 s with a cubic ease-out starting 0.1 s before the word, from 90 % (v1: 7 frames from 80 %). Face → page: blur and dim over 9 frames, cross-fade 8, content rises 80 px over 20 (v1: 5 / 4 / 13, 110 px). Page → face: content leaves over 10, background over 8, the face clears over 18 (v1: 7 / 4 / 12). Moves inside a page 0.85–0.9 s (v1: 0.55–0.6). Caption words fade over 7 frames, the line leaves over 12.

**Wording, confirmed by the user ("ye correct", 2026-11-12):** the caption at 56.4, "U ruxsat olish sal-pal qiyin". The words between "qiyin" and "boʻladi" are unclear (whisper: "qiroz ziyan", "qiran siyan"; MMS scores "sal-pal qiyin" above "salgina qiyinroq jarayon"), so the caption stops at "qiyin".

## Timeline

| Time | Words | What happens |
|---|---|---|
| 0.00–1.12 | "Bu video oʻzi kim uchun?" | face punched in 115 % and dimmed; caption word by word, "kim uchun?" blue |
| 1.12–5.30 | "frilanser … Instagramda AI botlar qurib berib sotmoqchi" | dark page: Frilanser tile → a dashed "AI bot" tile that three parts fly into and make solid ("qurib") → a small bot docks on the Instagram tile ("berib") → a blue $ flies back to the freelancer ("sotmoqchi") |
| 5.30–10.74 | "yoki … blogingizni, kompaniyangizni Instagram akkauntini sunʼiy intellektga ulab" | the first row shrinks up and dims; two rebuilt Instagram headers (xondamir.ai ✔ · Blog, ustozai · Kompaniya; v1 had a made-up "nur.kafe"), an Instagram badge on each, the "Sunʼiy intellekt" tile, dotted lines with travelling dots on "ulab", blue outlines |
| 10.74–13.72 | "mana bu video aynan siz uchun. Chunki bu videoda men sizga qanaqa qilib" | face; caption "mana bu video **aynan siz uchun**" to 12.30 (v1: clean) |
| 13.72–19.50 | "Claude, GPT yoki Gemini … Instagramga qadam-baqadam ulashni" | tiles on their names, lines merge, step chips 1 · 2 · 3 light on "qa-dam-ba-qa-dam", dots run into Instagram on "ulashni" |
| 19.50–24.70 | "hech qanaqa ChatPlace, ManyChat … kerak boʻlmaydi" | face, dimmed 30 %: ChatPlace left of the head and ManyChat right (over the lamp) on their names, grey on "kerak", crumble on "boʻlmaydi" |
| 24.70–32.25 | "ular qiladigan ishni endi bizning AI agent botimiz Instagramda bemalol qila oladi. Va bu sizga toʻliq tekinga tushadi" | a rebuilt Instagram DM thread: the customer writes twice, the "AI agent" tile connects, typing dots, the reply types at speaking speed with an "AI agent" tag; price card: greyed ChatPlace + ManyChat and "oylik toʻlov" struck in red, "$0 toʻliq tekin" on "tekinga" |
| 32.25–36.30 | "videoga layk va menga obuna boʻlishni unutmang va biz boshladik" | face: YouTube's white channel bar low over the chest (his picture, name, "6,99 ming obunachi", the black "Obuna boʻlish" pill, the like / dislike pill); the cursor clicks each on its word (the thumb fills and 20 → 21; "Obuna boʻlish" → grey "Obuna boʻlingan" with a bell); caption "va biz **boshladik**"; dip to black on "boshladik" |
| 36.30–43.00 | "oldingi videoda … Claude … Telegramdagi … shaxsiy profilingizga ulashni" | from black: the previous video as a card (real thumbnail, 19:33, title, channel); it slides left; Claude tile, his Telegram profile card, "shaxsiy profil", a dotted line down on "ulashni" |
| 43.00–49.10 | "koʻpchilik oʻsha 20 minutlik darsni koʻrib … Telegram akkauntiga Claude … ulab, bemalol ishlatishyapti" | the one profile becomes 15 people; the 19:33 chip grows and lights on "20 minutlik"; a red progress bar runs on "koʻrib"; Telegram badges, then Claude badges, in waves; blue rings on "ishlatishyapti" |
| 49.10–50.78 | "Lekin bu video sal qiyinroq boʻladi" | face punched in; caption, "qiyinroq" blue |
| 50.78–56.15 | "Instagram akkauntni sunʼiy intellektga ulash uchun biz Meta platformasidan ruxsat olishimiz kerak" | Instagram ··· Meta ··· "Sunʼiy intellekt": the line stops at Meta, a red lock lands on it, a handwritten "ruxsat kerak" with a curved arrow |
| 56.15–59.35 | "U ruxsat olish sal-pal qiyin … boʻladi" | face; caption "U ruxsat olish **sal-pal qiyin**" and the Meta tile with its red lock right of his head, 56.45–58.95 (v1: clean) |
| 59.35–63.6 | "u ruxsatni biz bittama-bitta knopkalarni bosib chiqib oʻtirmaymiz" | the "Meta · ruxsat olish" checklist (7 rows, a "Keyingi" button each): his plain cursor clicks rows 1–4, faster; on "oʻtirmaymiz" it greys, falls apart and the ticks undo |
| 63.8–70.25 | "hammasini bizning ChatGPT yoki Claude … remote control degan funksiyasi orqali qiladi" | blue outline round the whole list; it slides right; ChatGPT and Claude tiles; a "Remote control" chip between them and the list; a cursor tagged "Claude" ticks three rows in blue |
| 70.25–72.38 | "Remote control funksiyasi oʻzi nima desangiz" | face punched in; caption "Remote control funksiyasi oʻzi nima?" |
| 72.38–81.45 | "sizning sunʼiy intellektingiz bemalol kompyuteringizni, brauzeringizni, lyuboy bitta ilovalaringizni boshqara oladi" | the rebuilt Remote Control row opens the page big, steps up; Claude tile; a desktop, a browser, four app tiles, one per word; the tagged cursor drags a window, types a URL, presses an app |
| 81.45–83.5 | "biz remote control funksiyasini yoqamiz" | macro on the switch (the rest blurs and dims); his cursor clicks it on "yoqamiz", it turns blue |
| 83.5–88.95 | (pause) "sunʼiy intellektga oʻzi toʻliq Meta akkaunt yaratishni, Instagramni ulashni" | the one white flash, in his pause; Claude working alone: the checklist beside a browser on meta.com; the tagged cursor fills the form, clicks "Yaratish" (rows 1–3 tick), then "Ulash" on the Instagram ↔ Meta page (row 4 ticks, "Ulandi") |
| 88.95–end | "oʻziga qoʻyib beramiz" | face; caption "oʻziga **qoʻyib beramiz**", held to the last frame |

Seven pages, about 67 s (74 %); 20 beats, one every 4.5 s.

## My wording and stand-ins (listed to the user on delivery)

- The seven Meta steps: Meta akkaunt yaratish, Developer rejimini yoqish, Yangi ilova ochish, Instagram akkauntni ulash, Ruxsatlarni yoqish, Token olish, Webhook sozlash; the "Keyingi" buttons; "Meta · ruxsat olish".
- The DM: "Assalomu alaykum!", "Narxi qancha?" → "Va alaykum assalom! Narxlar roʻyxatini yuboryapman."; "Mijoz"; "Xabar yozing…".
- v1 only: "nur.kafe" (made-up company), an avatar cropped from the footage, skeleton bars instead of follower numbers. v2 uses the real profiles.
- 15 anonymous people instead of viewer messages; Telegram, Instagram, Notion, YouTube as "any app".
- The price card shows no real prices for ChatPlace or ManyChat, only "oylik toʻlov" struck out and "$0".
- The YouTube row in Uzbek ("Obuna boʻlish", "Obuna boʻlingan", "6,99 ming obunachi"); the like count 20 → 21 is the number in his screenshot plus one.
- The work view: "Akkaunt yaratish", "Yaratish", "Instagram akkauntni ulash", "Ulash" / "Ulandi", "meta.com", "Remote Control · yoqilgan".
- Labels: "Frilanser", "AI bot", "AI agent", "Sunʼiy intellekt", "shaxsiy profil", "ruxsat kerak" (his words, shortened).

## The kit (`_work/cldinst1/sam.py`)

Everything is drawn in 1080p units and the 4K canvas is scaled ×2, so the sizes measured on the 1080p references apply as they are.

- **Page:** `#010109` to `(40, 41, 47)` at the bottom, still vertical streaks 50–90 px apart fading by mid-height (`page_image`).
- **Type:** Urbanist variable (300 running, 600–700 emphasis; has ʻ and ʼ), Caveat variable for notes (no ʻ: `_fix` swaps in ‘).
- **Components:** `tile` (prepared 512 px squircles, name under, blue outline when lit), `dark_tile` (glyph + blue name; `dashed` = not built yet), `window`, `card_frame`, `pill`, `checkbox`, `toggle`, `cursor` (plain = the person, coral tag = the machine), `click_ring`, `dotted` (connector with travelling dots), `arrow` + `hand`, `crumble`, `num_chip`, `skel`, `Caption` (words laid out first, each appears on its time; the lower part of the picture dims under it).
- **`FX`** context manager: alpha, scale about a point, blur, rise, grey, dim. A pop is `FX(c, pop(t, t0), cx, cy)`.
- Lucide icons in `src/lucide/` (the 90sec set plus lock, monitor, bell, thumbs-up, check, dollar-sign, globe, written by hand from the ISC paths).

## Motion, as built (v2; v1's numbers are in the v2 section above)

- Face → page: the face blurs (σ 26), darkens 50 % and drifts up over 9 frames (`T_PRE`); the page fades over it in 8 (`T_BG`); the content rises 80 px out of blur over 20 (`T_IN`). Page → face: content lifts and blurs over 10 (`T_OUT`), the page fades over 8 (`T_BGOUT`), the face comes out of blur over 18 (`T_BACK`).
- Pop: 0.5 s from 90 % with blur, starting 0.1 s before the word, cubic ease-out, no overshoot (`sam.pop`). Captions: 7-frame fade per word, the line leaves over 12.
- One dip to black ("boshladik", 35.78–36.72) and one white flash (83.52: 13 frames up, 5 white, 13 down).
- Punch-in 115 % about (47 %, 34 %) on the three caption segments, as hard framings.

## Render speed (learned here)

Skia's raster backend is slow on full 4K frames: one full-frame blend 0.2–0.5 s, a colour filter 0.5 s, a scaled draw 1.3 s, a σ 52 blur 3.8 s, a blurred full-frame `saveLayer` 3–4 s. The first full render ran at 3–4 s a frame and was stopped. Now:

- Full-frame layers are made on the arrays in `compose()`: the page background is a cached array copy, darkening is a LUT (`np.take`), punch-in and drift are a PIL `resize(box=…)`, the footage blur is a 4× box-average, a small Skia blur and a PIL upscale, cross-fades are `np_blend` in uint16.
- Blurred or faded page content goes through `soft()`: drawn into a half- or quarter-size surface, blurred there, scaled up.
- Skia draws only what sits on top. Typical page frame 0.07–0.4 s, transition frames 1–1.8 s; two chunks in parallel rendered about 3 frames a second.

## Sound

`sfx.py`, 80 sounds: a stereo whoosh about 1 s long that swells for 0.62 s and peaks on each page change (−27 dB in, −29 out, −30 to −33 for moves inside a page, −21 on the flash); clicks on every cursor click (−25 to −29); ticks on the self-ticking rows (−30); key ticks under the typed reply, URL and form (−34); small pops on the two DM bubbles, the $0 and the lock; a grainy crumble under the two tiles and the cursor. The voice is not ducked.

## Delivery checks (2026-11-12)

- Rendered as two chunks (frames 0–1349, 1349–2697), joined with the concat demuxer: 2697 frames, 89.99 s, 3840×2160, 29.97 fps, bt709 tags, 105 MB each. Muxed **without `-shortest`**: with it ffmpeg dropped the last 3 video frames, because the source's audio is a few ms shorter than its video.
- Untouched frames against the source, raw Y plane, frames 360 / 1723 / 2690: PSNR 45.1–45.3 dB, mean −1.0 level (the 8-bit RGB round trip). Comparing through `-pix_fmt gray` gives a false 35.5 dB, because the tagged output and the untagged source are range-converted differently on the way to grey; use `-pix_fmt yuv420p` and take the Y plane.
- The source is limited range (laptop lid at Y ≈ 19.5, 0.06 % of pixels under 16) although it carries no colour tags, so `in_range=tv` is right.
- The seam at frame 1349 (45.0 s, inside the previous-video page): mean frame-to-frame difference 0.1 level.
- Sound: `sfx.wav` peaks at −21.0 dB (the flash whoosh); the mix peaks at 0.0 dB like the source voice.

**v2 checks:** rendered the same way (two chunks; the first was restarted once to change the subscriber count to 6,99 ming, which a parallel session passed on from the user). 2697 frames, 89.99 s, 103 MB each; untouched frames 390 / 600 at 45.3–45.5 dB; seam at 1349: 0.07 level. A 28-frame sheet from the final file is `_work/cldinst1/prev/final_sheet_v2.jpg`. `video_noaudio_v1.mp4` keeps v1's picture.

## Open after delivery

- v2 answers the first round of feedback. After it the user confirmed the 0:56 caption and asked for the learnings to be saved (`files/cldinst1_learnings.md`); they said nothing more about v2's motion or wording, so "My wording and stand-ins" is still theirs to correct.
- `cld+inst1` is an intro that ends mid-thought ("oʻziga qoʻyib beramiz"); later parts of the lesson are not in the folder yet.

## For cldinst2 and later sam-styling clips

Read `files/cldinst1_learnings.md` first (process, tokens, every move as a recipe, lessons, checklist). Copy `_work/cldinst1/` (`sam.py`, `render.py`'s frame code from `soft()` and `compose()` down, `sfx.py`, `prep.py`'s `tile()`), keep the checklist, the Claude-tagged cursor and the Remote Control row as recurring objects, and replace the timeline constants and page functions.
