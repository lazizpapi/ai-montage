# clusag1: "Claude limit, 8 lifehacks", part 1 of 5 (2026-11-03)

**Brief (dictated):** split the 11-minute video into 2–3 minute pieces that end on whole sentences, then "read the whole transcript and give me the idea and how I want to do the montage" for part 1. Look A ("Claude's own UI") picked from the scenario's three looks, approved from two stills (`prev/still_4.9.jpg`, `prev/still_58.4.jpg`), then "build part 1".

**Files:** the full source `sources/claude-usage/clusag.mp4` (3840×2160, 29.97 fps, 673.67 s, ~84 Mbps, voice peak ≈ −1.5 dB) is cut into `clusag1–5.mp4` at sentence-end silences (x264 CRF 14, audio copied; `_work/clusag/` has the whisper transcript of the whole video and `find_cuts.py`):

| Part | Source range | Length | Content |
|---|---|---|---|
| clusag1 | 0:00 – 2:22.51 | 142.51 s | hook, how tokens work, LH1 (edit instead of stacking messages) |
| clusag2 | 2:22.51 – 5:10.74 | 168.27 s | LH2 new chat, LH3 one prompt many tasks, LH4 Projects |
| clusag3 | 5:10.74 – 7:31.22 | 140.47 s | LH5 morning "hi" / cron jobs, LH6 connectors |
| clusag4 | 7:31.22 – 10:12.88 | 161.66 s | LH7 the right model and effort |
| clusag5 | 10:12.88 – 11:13.67 | 60.79 s | LH8 peak hours, outro |

Part 4's first cut copied its audio from 0.79 s early (input seek + `-c:a copy`); its audio was rebuilt from the source at the exact cut. All five starts were checked by cross-correlating their audio against the source.

Pipeline in `_work/clusag1/`: `render.py`, `sfx.py`, `make_text.py` → `text.json`, `align_mms.py` → `transcript.txt`, `motion_scenario.md`. Renders in `output/clusag/`: `clusag1_montage.mp4`, `clusag1_montage_no-sfx.mp4`.

**Transcript:** Gemini still out of credits, so whisper large-v3 (GPU: `import torch` first and `os.add_dll_directory(torch/lib)` so ctranslate2 finds cublas; pass the audio as a numpy array because faster-whisper's PyAV call breaks on this venv), corrected by hand in `make_text.py`, then MMS. Whisper ran ~0.3 s early. Not confirmed by the user: "oʻn bir marta" (4.04, "11×" on screen), "toʻrt besh minglab" (78.31, only "4 800" on screen), "oltita token" (57.57, "6 token" on screen).

**Source quirks:** one locked-off take in the clvid room (pink light, grey quarter-zip), jump cuts / zoom changes at 5.67, 25.16, 73.91, 80.21, 87.55, 89.96, 98.40, 108.21, 113.25, 116.48, 139.67. Head + sway x ≈ 1390–2400.

## Look (A, "Claude's own world")

- claude.ai rebuilt: page `(245, 244, 237)`, collapsed sidebar rail (logo, orange new-chat, chats, projects, avatar "X"), the chat column 1700 px, user bubbles in cream `(240, 238, 230)`, Claude replies as the spark + skeleton lines, composer with "Opus 5.5" chip and the orange send. Wrong replies carry one pink-red skeleton line.
- Cards over his face: cream `(250, 249, 245)`, hairline, soft shadow, Claude logo + Source Serif 4 heading (4clvid's kit). Claude orange is the only accent; red for "wrong / out", green for ✓.
- Motion is 90sec's: one soft entrance (fade + 50 px rise + 0.95 → 1, ease-out quart 0.7 s), soft exit, no overshoot; his video shrinks into a rounded window and dissolves into the page (0.78 s) and opens back from one (0.55 s); whatever is on his face shrinks with it.
- Three objects meant to run through all five parts: the **limit card** (`draw_limit`: "Limit" + "5 soat" pill, meter of what's left, "N % qoldi", bites with a scalloped edge and crumbs, red "Limit tugadi", green "Tejaldi"); the **token counter** pill (`counter_pill`, coin mark); the **8-lifehack navigator** (`draw_nav`, eight tiles docked top-left; current tile orange, done tile gets a green ✓).

## Timeline

| Time | Word | What happens |
|---|---|---|
| 0.55–5.6 | "Claudeʼga … oʻninchi xabar … birinchi … oʻn bir marta qimmat" | right: Claude card, ten "N-xabar" bubbles stack (the 10th on "xabar"), cost bars grow in a wave on "birinchi", "1×", the 10th turns orange and "11× qimmat" lands |
| 6.00–6.78 | "promptda emas" | left: "prompt" pill struck red on "emas" |
| 6.88–16.84 | TK1 | claude.ai thread: "Endi tugmani koʻk qil" types and sends on "oʻqish"; on "boshida … oʻqib chiqadi" an orange read line runs the thread top to bottom, each message lights, the counter rolls to 5 200; the limit card comes on "limitingiz" and takes three bites on "tez ketib qoladi" → 4 %, red, "Limit tugadi" |
| 17.30–25.1 | "har kun tugatib … lekin … soatlab" | right: the week card (Du … Ya) fills to red day by day, "Limit tugadi"; drains back on "lekin"; a green "1 → 5 soat" pill on "soatlab" |
| 26.52–33.8 | "sakkizta lifehack … 20 dollarlik … 100 dollarlik … foydalanasiz" | "8 ta lifehack" + eight tiles under the chin, docking top-left on "siz"; Pro $20 (left, 20 % limit) and Max $100 (right); Pro's bar stretches to full with "xuddi Max" and a tick at the old width, ✓ |
| 36.59–39.4 | "limitingizni … urib qoʻymaysiz" | right: limit card 72 %, ✓ |
| 39.30–43.2 | like, obuna, boshladik | rea5's channel card (his avatar, "Xondamir Xolmurodov", 4.83K) at 4K, cursor clicks Like and Subscribe |
| 45.0–47.85 | "qanaqasiga limitini ketkazishini" | left: chapter card "Limit qanday / ketadi?" word by word |
| 47.91–66.05 | TK2 | "soʻz" struck on "yoʻq" → "token"; the composer types *Men bugun darsga bordim*, numbers 1–4, "4 soʻz"; "Claude uchun" arrow; six pastel token chunks; "4 soʻz → 6 token"; on "bizning oʻnta" (59.95) it pushes up as "10 soʻz ≈ 10–15 token" comes in (counter to 15); coins fly into the limit card, bite on "yeydi" |
| 66.31–73.85 | "har doim … boshidan … oʻqib chiqib … javobini" | left: mini thread card, a new bubble, the read line, reply on "javobini", its counter to 2 900 |
| 73.91–80.25 | TK3 | the staircase: 16 bars, bar n = n blocks of 300 tokens (re-read ones grey, the new one orange); bar 1 rises on "birinchi", "300" on "uch yuzta", the rest rise on "keyingi", "4 800" on "minglab" |
| 80.61–84.9 | "token … zoʻr" | left: "token" pill, ✓ on "zoʻr" |
| 85.13–87.75 | "lifehacklarim" | the navigator docks again (it leaves into the window) |
| 87.55–91.15 | "Birinchi lifehack, ketma-ket xabarlarni yozish" | **chapter page** (v2): window-in 0.45 s on the cut; eight tiles on top, tile 1 orange; "1" lands at 1500 px on "Birinchi", glides left to 1150 px on "lifehack"; "lifehack" + "Ketma-ket xabarlar" build beside it; on "xabarlarni" five white message bubbles stack on the right, one every 0.3 s, each throwing a coin across into a big counter under the title (0 → 6 000 token) |
| 91.01–95.0 | "eng katta xato" | right: red "Eng katta xato" pill |
| 98.40–108.21 | TK4 | his four messages as bubbles, word by word on his voice, each answered wrong; then more, faster; counter 1 800 → 21 400 |
| 108.30–113.4 | "xatoni toʻgʻrilash … yana … xabarlarni" | right: a loop card, the dot runs "xato" → "yangi xabar" and pulses each on its word, counter climbing |
| 113.56–123.05 | "koʻpayib … boshidan qaytadan oʻqib … limitimiz … tez ketib qoladi" | left: mini thread grows, read line; right: limit 38 % bitten to 0 %, red, "Limit tugadi" |
| 123.08–132.50 | TK5 | close on "Bu men xohlagan narsa emas": ring on "xabarimizni"; cursor comes; copy + ✎ appear; orange ring + "Edit" tooltip on "edit", pulse on "qalamcha", click on "bosish"; the bubble opens into an edit box (Cancel / Save), the old text deletes on "oʻzgartirib", "Faqat 2-faylni oʻzgartir" types on "tahrirlab", Save on "joʻnatish"; "‹ 2 / 2 ›", the reply regenerates without the red line |
| 134.32–139.95 | "koʻproq prompt bermaymiz … tahrirlab qayta … beramiz" | left "Ketma-ket" card (stacked thread, long red token bar) dims with ✗ on "bermaymiz"; right "Edit" card (the edited bubble, "‹ 2 / 2 ›", short bar), ✓ on "beramiz" |
| 140.06–142.51 | "Claude oʻz tokenlarini tejab qoladi" | right: limit 78 %, "Tejaldi" ✓ on "tejab"; navigator docked, tile 1 ✓. Held to the end |

About 53.5 s of B-roll (38 %).

## Placeholders and my wording (not his)

"Endi tugmani koʻk qil" (TK1's new message), "Faqat 2-faylni oʻzgartir" (the edited message), "Limit qanday ketadi?", "Eng katta xato" (his "eng katta xato"), "xuddi Max", "Tejaldi", "Limit tugadi", the token numbers (5 200, 2 900, 1 800 → 21 400, 4 800 = 16 × 300), the plan bars (Pro 20 % of Max), "4.83K subscribers" / "12K" from rea5.

## Sound

115 sounds in v2 (`render.SFX`), the mix of overlapping ones peaking at −25.3 dB: swish on window moves and card arrivals, a tick per message bubble and token chunk, pops on key arrivals, bites on the limit, clicks on Send / Like / Subscribe / ✎ / Save, thump on "tugatib", "xato" and the ✗, ding per ✓. Voice untouched.

## Versions and feedback

- **v1** (2026-11-03 22:39): the chapter for lifehack 1 was a cream card in the left zone ("1-lifehack / Ketma-ket xabarlar"). After the first full render two empty moments were fixed before delivery: a blank page at 60.0 s (the push now happens on "oʻnta soʻz" itself) and an empty chart at 74.2–75.7 s (bar 1 rises from "birinchi").
- **Feedback on v1:** "I like the way that you did the B-roll animations … the words actually being the coins and then you count them … insane. Make it so the other ones also get this type of vibe and more like B-roll stuff." And: "the B-roll has to be B-roll. It does not have to be in a card on my left side. The number has to get big, and then there's the text, and then some kind of animation", then "not 1-lifehack but all the lifehack ideas": **every lifehack chapter is a full B-roll page**, and the ideas play out as pages rather than cards on his face.
- **v2** (delivered, same file names): the chapter page above (`draw_chapter_page`, `anim_stack`, `page_ch1`; TK entry `CH1_TK` with a 0.45 s window-in). Frames 2136–3204 were re-rendered and joined into the v1 chunks; the renderer before the change is `render_v1.py`.
- The series kit (`_work/clusag4/kit.py`) is this renderer's shared code extracted unchanged, including the chapter page.

## Checks (v2)

- Both files: 4271 frames (decoded count; the joined file's container header says 4267, a concat quirk), 3840×2160, 29.97 fps, 142.51 s like the source, AAC 48 kHz stereo; tagged bt709 with `h264_metadata` (the bundled ffmpeg ignores `-color_primaries`). Voice peak −1.4 dB alone, −1.3 dB with the sounds.
- Muxed **without `-shortest`**: this part's audio ends 0.07 s before its video, and `-shortest` dropped the last two frames.
- Untouched frames against the source (Y, frame i to frame i; frames 10, 1320, 2892): mean difference 1.9–2.0 against 4.9–6.3 for the next frame.
- Rendered as four chunks of ~1068 frames (`render.py full OUT f0 f1`, detached `Start-Process`, x264 4 threads each), about 45 min in all; v2 re-rendered frames 1068–3204 in four pieces. The seams at 35.6, 53.4, 71.3, 89.0 and 106.9 s look continuous on the final file (`prev/final2_sheet.jpg`). Checked on stills and contact sheets, not watched in real time.
