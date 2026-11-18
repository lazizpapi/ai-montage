# 90sec: "the right prompt in 90 seconds: FIKR" (2026-11-03)

**Brief (dictated):** analyze the whole video and give ideas first; the method is FIKR (spelled F-I-K-R, Uzbek *fikr* = thought; the side chat corrected the dictated "FIQR"), each letter gets its own animation; as much B-roll as possible ("like you draw stuff"), about 70 % B-roll and the rest his face with "animations here and there"; "cool, modern, not AI slop".

**Files:** source `sources/90sec/90sec.mp4` (3840×2160, 29.97 fps, 2720 frames, 90.76 s, voice peak −1.4 dB). Pipeline in `_work/90sec/`: `render.py` (v3, delivered) on the style kit `glass.py`; `render_v2.py` (the flat B + C mix), `render_v1.py` (= v2 before the polish pass); the rejected hand-drawn kit `kit.py` + `chars.py`; `prep.py`, `sfx.py`, `transcript.txt`, `motion_scenario.md`. Renders in `output/90sec/`: `90sec_montage.mp4`, `90sec_montage_no-sfx.mp4` (v3; the v2 files were replaced).

**Transcript:** Gemini is still out of credits (`RESOURCE_EXHAUSTED`), so whisper large-v3, corrected by hand (`text.json`), then `align_mms.py`. Unclear phrases were settled by CTC-scoring candidate wordings against the audio with MMS (`score_alt.py`): "sekund" (not "soniya"), "90 foiz odam", "toʻliq ochib bermasligi", "nimaga shu topshiriqni", "umumiy holatni", "balki unga toʻgʻri koʻrsatma". The spelled letters were aligned as *ef / i / ka / er*; FIKR and the spelled F I K R at 21–23 s were set from the audio envelope. None of the unsure words go on screen.

**Source quirks:** one locked-off take in the clvid room (pink light this time, grey quarter-zip), jump cuts at 4.70, 8.44, 11.11, 16.12, 20.42, 23.36, 26.83, 32.93, 36.94, 41.61, 43.61, 47.61, 53.29, 58.19, 60.26, 68.27, 72.81, 74.91, 78.45, 81.58, 83.95. Most B-roll changes sit on them.

## How the look got here

1. **v1, hand-drawn, stopped before any render:** a sketchbook (paper with a dot grid, wobbly ink lines that boil, offset marker fills, a speech-bubble mascot in costumes): "kids' type of content … it has to be cool, modern".
2. **Three modern looks of one moment** (`prev/look_A_dark.jpg`, `look_B_light.jpg`, `look_C_colour.jpg`): "B or C, not the dark one" → **v2, delivered first**: an off-white stage plus a flat full-colour page per letter (coral, amber, teal, blue), Inter Display ExtraBold, Fluent 3D emoji.
3. **v2 feedback:** the "90 sekund" card and the pill text in the first seconds "weird and childish"; "you pick the color in a kid style"; asked for glassmorphism and gradients, not a plain white background, fonts in grey; "fast and slow, fast and slow … not very smooth"; emojis "chosen in a very wrong way: skip emojis, draw new things"; FIKR should first be written on the left side, each letter getting big as he says it, then the background comes. The ideas and timing were kept ("the ideation is pretty good").
4. **v3 (delivered):** prototypes `prev/v3_hook.jpg`, `v3_problem.jpg`, `v3_fikr_left.jpg`, `v3_rsplit.jpg`, `v3_kmap.jpg`, then the full rebuild.

## Look (v3)

- **Living gradients** (`glass.py` `PALETTES`, `draw_gradient`): a base colour + four soft radial blooms drifting on slow Lissajous paths (18–34 s periods), dithered, with a fine overlay grain. The same bloom positions on every page, so pages change colour by cross-fading (`pal_at`). `frost` (light ice-blue) for the problem, the reveal, the payoff; one vivid **blue** for the four letter pages, each with its own bloom (sky, aqua, teal, ice); `mix` for the end card.
- **One colour world, not four toy hues:** v2's blue / green / yellow / red F-I-K-R read as the Google logo. Letters and accents are a blue gradient `(104, 156, 255) → (52, 104, 232)`; the only warm colour is the highlight `(255, 138, 101) → (244, 102, 84)` (the live chip, the caret, the "last letter" bar, the post image). A warm bloom over blue mixes to lavender, so the blooms stay blue-cyan.
- **Glass** (`glass`, `glass_path`): frosted panels with a real backdrop blur (Skia `SaveLayerRec` with a backdrop filter, σ 46–50) where something sits behind (his footage, the giant letters), a white tint (16 % on the blue pages, 58 % "milk" over his footage and on frost), a rim brighter at the top, a soft shadow. Each letter page has its letter as a huge sheet of glass, low right, drifting.
- **Type:** Inter variable (`Inter[opsz,wght].ttf`, weight 500–650, display optical size, −2.5 % tracking at display sizes). White on the blue pages, near-black `#1D1D1F` and grey `#6E6E73` on frost and milk glass.
- **Icons:** Lucide line icons (ISC licence, `src/lucide/`, drawn through Skia's SVG DOM), white on blue tiles or blue in white circles. No emoji.
- **Motion:** one soft entrance everywhere (fade + 50 px rise + scale 0.95 → 1, ease-out quart 0.6–0.8 s), no overshoot or twist; sine in-out for moves; everything floats a few px; pages drift into each other over 0.8 s (old content slides left with a blur, the new from the right, the giant letters glide past, the navigator's white tile slides); his video shrinks to a window and dissolves (0.78 s) and opens back from a window (0.52 s) on the jump cuts.

## Timeline (v3)

| Time | Word | What happens |
|---|---|---|
| 0.62–4.30 | "toʻqson … toʻgʻri prompt … olasiz" | face: frosted disc "90 sekund" with a blue→warm ring that starts running down (right); milk pill with a sparkle types "toʻgʻri prompt", ✓ (left) |
| 4.70–5.48 | jump cut | his video shrinks to a window and dissolves; frost page |
| 4.95–6.18 | "90 foiz odam" | 10×10 grid builds, 90 squares fill blue as the counter rolls to 90 %, "odam" |
| 6.54–7.86 | "xuddi Google'ni ishlatganday ishlatadi" | Google wordmark + milk search bar, "kofe post" types; the bar glides into an AI chat box (search → sparkle icon); sent as a blue bubble |
| 8.54–10.48 | "javobni bermaydi" | milk reply card (bot icon, bland text, image placeholder); red ✗ on "bermaydi", the card dims, a damped shake |
| 11.11–16.02 | "Sababi … ochib bermasligi" | the chat drifts out; the tiny "kofe post" box first (11.56), the cards "Siz xohlagan" / "AI tushungan" (12.88); coffee, graduation cap, "Yangi taʼm", Instagram as blue tiles (13.34–14.40); they fly at the box, bounce off and fall; the AI card gets a blurred coffee tile + "?" |
| 15.62–16.12 | | his video opens back from a window |
| 16.44–20.80 | "koʻrsatma, yaʼni prompt … bitta soʻzni" | face: milk pill "koʻrsatma = prompt" (prompt in the blue gradient), milk card "1 ta soʻz" |
| 20.50–23.40 | "Bu soʻz esa FIKR. F, I, K, R." | face: a milk panel rises on the left, "Bitta soʻz" + F I K R in ink; **each letter grows and turns blue on its spoken letter** (21.88, 22.34, 22.66, 22.96) |
| 23.40–24.20 | "Keling …" | **the panel opens to the whole frame** and becomes the frost page; the letters move to the centre (760 px) |
| 24.26–25.50 | "oxirgi harfidan boshlaymiz" | F I K fade, a warm bar slides from F to R; the camera dives into the R as the page turns blue |
| 25.72–27.80 | "R harfi, rol. … kim boʻlib javob bersin?" | giant glass R, navigator; "Rol" big then docked; the question types |
| 27.80–32.93 | "Doktormi, oʻqituvchimi, SMM …, oʻrtogʻingizmi" | **R's move, the role reel**: a frosted slot window of roles (icon in a white circle + name) eases to a stop on Doktor 28.92, Oʻqituvchi 29.58, SMM mutaxassis 30.30, Doʻst 32.33 (fillers: Dasturchi, Talaba, Dizayner, Sotuvchi) |
| 32.93–36.55 | "qaysi tonda gapirishini aniqlashtirib oladi" | his video opens back; milk card: a sample message that changes tone with a Rasmiy ↔ Samimiy slider |
| 36.94–41.57 | "Misol uchun … «Sen tajribali SMM mutaxassisisan»" | his video shrinks into a portrait tile; "Rol" + the frosted prompt box, the R row types (warm live chip), megaphone tile on "SMM", ✓ |
| 41.62–44.20 | "Keyingi harfimiz bu K, kontekst" | page drift R → K; "Kontekst" builds and docks |
| 44.46–47.61 | "kimligingizni va nimaga …" | glass chips "Kimsiz?" (ID card) and "Nimaga?" (target); the prompt box rises, the chips glide into its K row |
| 47.61–52.80 | "koʻproq maʼlumot … yaxshiroq tushunib oladi" | his video opens back; milk card: Joy · Mijozlar · Maqsad chips fill a ring around a grey bulb, which turns blue with a warm disc on "yaxshiroq tushunib" |
| 53.29–58.13 | "«Toshkentda kichik kofexonam bor va mijozlarim talabalar»" | **K's move, the pull-back**: tight on a coffee pin; pull back onto a frosted Tashkent map; the pin shrinks, a milk place card "Kichik kofexona ★ 4,9 · Toshkent"; graduation cap, backpack, laptop tiles; the K row types below, ✓ |
| 58.19–60.80 | "Uchinchi harfimiz I, instruksiya" | page drift K → I; **I's move**: a giant white text cursor blinks, "nstruksiya" types out of it; docks |
| 61.55–62.26 | "vazifangiz" | frosted task card: clipboard icon, "Vazifa", an empty checkbox |
| 62.26–68.27 | "Yozsinmi, chizsinmi, … yasab … mana shu joyda yozasiz" | his video opens back; milk "?"; pencil, paintbrush, hammer tiles around the head; a milk prompt pill rises under the chin and the tiles fly into its I row |
| 68.27–72.73 | "«Yangi kofe taʼmi uchun Instagram post yozib ber»" | the blue page opens as a circle from the pill, which grows into the full prompt box; the I row types, an Instagram icon, ✓ |
| 72.81–77.97 | "oxirgi harf, F, format … qanaqa koʻrinishda va qancha uzunlikda" | page drift I → F; "Format"; **F's move**: the F's strokes peel off into a frosted answer card (the title's F hands over and comes back); paragraph → list → table → post; the Qisqa / Oʻrta / Uzun switch slides to Qisqa and the caption folds 8 → 4 lines |
| 78.45–81.50 | "referens boʻlsa, oʻshani joylaysiz" | the card shrinks top right; the prompt box rises (F row typing); a reference post slides in and drops in as "referens.jpg" |
| 81.58–83.87 | "siz xohlagan natijani chiqarib beradi" | the page turns frost; **the same prompt box glides to the centre**, a cursor clicks send, it moves left; an Instagram post builds (warm image with a coffee icon, glass "Yangi taʼm" tag, caption, hashtags), likes roll to 1 248 with hearts, ✓ |
| 83.95–88.10 | "aqlli model kerak emas" | his video opens back; milk pill "Eng aqlli model" with a crown icon, struck red on "emas" |
| 88.27–90.76 | "balki unga toʻgʻri koʻrsatma berishingiz kerak" | the end page rises over his video: F I K R in the blue gradient, words filled R → K → I → F, "= toʻgʻri koʻrsatma", ✓, held |

About 62 s of B-roll (68 %) and 29 s of his face with overlays.

## Layout (px)

- Head x ≈ 1400–2100, top y ≈ 160, chin ≈ 940. Face overlays: right cards centred x 3000–3060, y 600–640; left pills centred x 830, y 820; the FIKR panel (230, 380, 1130×700); the prompt pill under the chin (1170, 1480, 1500×220).
- Pages: navigator (250, 150), 4 tiles of 118 px, pitch 140; docked header x 250, baseline 560, 240 px; giant letters 2300 px, offset to (2640–3120, 2360).
- Prompt box: (1720, 860, 1870) in the R split, full width at the bottom in K, (300, 980, 3240, 96 px rows) in the I example, (250, 900, 2160) in F and the payoff.
- R split tile (250, 400, 1168×1520) cropped from source (1010, 40, 2470, 1940).

## Placeholders and my wording (not his)

"kofe post" (the Google-style query), the bland reply, "Siz xohlagan" / "AI tushungan", "Bitta soʻz", the tone samples ("Assalomu alaykum, hurmatli mijoz." / "Salom! Qalaysiz?"), the reel's filler roles, "Kimsiz?", "Nimaga?", "Joy / Mijozlar / Maqsad", "Kichik kofexona ★ 4,9 · Toshkent", "Vazifa", the F row ("Post shaklida, 5 qatordan oshmasin, uslubi — referensdagidek."; he gives no F example), "referens.jpg", the Instagram post (kofexona_toshkent, caption, hashtags, 1 248 likes), "Eng aqlli model", "= toʻgʻri koʻrsatma" (his words "toʻgʻri koʻrsatma"). His quoted prompt lines are on screen in standard spelling ("Sen", not the spoken "San").

## Sound

43 sounds (`render.SFX`): swish on page changes and window moves, pop per key arrival, a tick on each spoken letter, a clunk per role stop and for the attachment, click on the sends and the switch, thump on the ✗, ding per ✓, scratch for the strike. −27 to −31 dB, voice untouched.

## Checks (v3)

- Both files: 2720 frames, 3840×2160, 29.97 fps, 90.76 s, AAC 48 kHz stereo. Peaks −1.3 dB with the sounds (44 sounds, loudest −27 dB), −1.4 dB voice only.
- Untouched frames against the source (Y, frame i to frame i; frames 9, 486, 1010, 1890, 2560): mean difference 1.04–1.14 from re-encoding, against 2.7–6.2 for the neighbouring frame.
- Rendered as four 680-frame chunks (`render.py full v3partN.mp4 f0 f1`, decoder and x264 capped at 4 threads) joined with the concat demuxer. The seams at 22.69, 45.38 and 68.07 s look continuous on the final file (`prev/final_v3_sheet.jpg`). About 3.5 s per frame on the glass-heavy pages; the whole render took ~25 min.
- A `while pgrep -f "<pattern>"` watcher matches its own shell and never ends; wait on the PIDs instead.
- I looked at stills and contact sheets (`prev/v3_s1…s8`, `prev/final_v3_sheet.jpg`). The video wasn't watched in real time and the mix wasn't listened to.

## Feedback

- v1 hand-drawn look rejected mid-build (kids' cartoon). Pick: B or C, not dark → v2.
- v2: styling "childish", kid colours, wrong emoji, motion not smooth; wants glass + gradients + grey type, FIKR on the left first → v3.
