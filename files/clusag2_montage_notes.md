# clusag2: "Claude limit, 8 lifehacks", part 2 of 5 (2026-11-03)

**Brief (dictated, after part 1):** "I like the way you did the B-roll … the words being the coins and then you count them … insane. Make the other ones get this vibe, more like B-roll. The B-roll has to be B-roll, not a card on my left side: the number gets big, then the text, then some animation." Then: "not 1-lifehack but all the lifehack ideas", meaning every lifehack idea plays as full-frame B-roll and each lifehack opens on a chapter page.

**Files:** source `sources/claude-usage/clusag2.mp4` (cut from `clusag.mp4` 2:22.51–5:10.74; 3840×2160, 29.97 fps, 5043 frames, 168.27 s). Pipeline in `_work/clusag2/`: `render.py`, `sfx.py` (4clvid's + 90sec's `clunk`), `make_text.py` → `text.json`, `align_mms.py` → `transcript.txt`. Built on the shared kit **`_work/clusag_kit/kit.py`** (= `kit_base.py`, extracted from part 1's renderer by `extract.py`, + `kit_more.py`: coins, files, folder, cache box, chips, chapter page, scene push). Renders in `output/clusag/`: `clusag2_montage.mp4`, `clusag2_montage_no-sfx.mp4`.

**Transcript:** whisper large-v3 (from `_work/clusag/whisper.txt`), corrected by hand, then MMS. Two sessions did this in parallel: the timeline constants come from this session's alignment; `make_text.py` / `transcript.txt` in the folder are session "4"'s (it reads whisper's "pashdi" as "pochti", better than my "deyarli"). Not confirmed by the user: "ikki uch million" (10.48–11.22, "2–3 mln token" on screen), "pochti yarmi" (14.76–15.14).

**Source quirks:** jump cuts at 3.24, 8.78, 50.12, 62.50, 99.20. Head + sway x ≈ 1400–2420.

## Structure

About 121 s of B-roll (72 %), in seven stretches. His video shrinks into a window and dissolves (0.78 s) and opens back from one (0.55 s); inside a stretch, scenes push (the old one slides left and fades, the new one comes in from the right, 0.6 s).

| Time | Stretch / face | What happens |
|---|---|---|
| 0.00–17.62 | B1 | opens from part 1's last frame (limit "Tejaldi", tile 1 ✓, shrinking into the window). **Chapter 2**: the eight tiles at the top, the "2" grows out of its tile to 1500 px, "2-lifehack / Yangi chat", a big **New chat** pill clicked on "ochish". Then a chat fills with 30 messages ("N xabar" pill rolling to 30, red), and on "yangi chat" the column swaps for a fresh one, ✓ on "zarur". Then "100-xabar" + thirteen **coin stacks** rising while "2–3 mln token" builds word by word; on "sarflab yuboradi" the stacks fly off. Then the limit card at 1.55× takes two bites to "50 % qoldi" on "deyarli yarmi", coins raining into it; "Pro · $20 / oy" on "oddiy planda" |
| 17.62–22.90 | face | right: a Claude card whose chat runs 12 → 30 messages, red "uzun" |
| 22.90–46.62 | B2 | claude.ai page, 30 messages: the cursor goes to the rail's **New chat** (tooltip), clicks on "bosib", the column swaps to a fresh chat, a message on "davom". Then **the summary**: "Eski chat" (180 000 token, amber "yakunlanmagan") centred; "Shu chat haqida xulosa yozib ber" types and sends on "soʻraysiz"; the thread folds into a **Xulosa** card, the counter rolls to 2 400; cursor clicks copy ("Copied ✓") on "copy"; the old chat slides left as "Yangi chat" comes in; the summary flies across on "yangi chatga tashlaysiz" and lands as a pasted block; Claude answers; green "hammasini biladi" on "bilib oladi" |
| 46.62–50.12 | face | limit card 78 %, "Tejaldi" ✓ on "tejab"; navigator docked, tile 2 ✓ |
| 50.12–53.20 | B3 | **Chapter 3** "Bitta promptga / koʻproq vazifa": three task chips fly into one composer on "vazifa bering" |
| 53.20–63.70 | face | left "90 % odam" (nine of ten user icons go orange); right "xayol": 1-, 2-, 3-qism on "boʻlib boʻlib", "tezroq ✓ yaxshiroq ✓"; on "yoʻq" the ✓ turn into red ✗ and get struck |
| 63.70–78.55 | B4 | **the race**, two lanes: "Boʻlib-boʻlib" sends three parts, each re-reading the context → a stack of coins, 3 600 token, its result still loading; "Birdan": Dizayn · Matn · Kod + kontekst fly into one prompt on "hamma vazifalaringizni … toʻliq kontekst", sent on "birdan bersangiz", one read, ✓ on "tushunib oladi", three coins / 1 200 token on "kamroq tokenlar", the result with a green "tezroq" on "natijani tezroq" |
| 78.55–84.70 | face | right: the three chips glide into one composer on "bitta promptga", ✓ on "harakat qiling" |
| 84.70–99.20 | B5 | the context sheet re-read three times on "Claude kontekst reloadini" (three ↻ with coin stacks); "2–3×" on "ikki uch barobarga", "kam" + two stacks fly off on "kamaytiradi"; one read on "qaytadan oʻqib chiqadi"; the limit card, "Tejaldi" on "tejab". Push to **Chapter 4** "Fayllarni / Projectsʼga": PDF / DOCX / XLSX fly into a Projects folder on "yuklash" |
| 99.20–112.00 | face | left: "Student", "Kompaniya" chips; right: three files, pencil on "tahrirlash", search on "maʼlumotni olish", into a Claude composer on "yuklaysiz" |
| 112.00–136.95 | B6 | "hisobot.pdf" read top to bottom (counter to 48 000), folded into the **kesh** box on "kesh sifatida"; each message on "har doim xabar yozganingizda" lights the box and throws coins into the counter; "qaytadan oʻqiydi". Push to **four chats**: the book drops into chats 1–4 on "uch toʻrt marta … yana yuklaydi", each read with a coin stack; "kitob" badges; all four re-read on "toʻliq qaytadan"; red "720 000 token" on "koʻp tokeningizni sarflab" |
| 136.95–140.60 | face | left: one file, then a fan of five on "koʻp fayllar" |
| 140.60–163.70 | B7 | a claude.ai **Project** ("Mening loyiham", ✓ on "juda zoʻr"): 20 files drop into **Project knowledge** on "yigirmatacha" (counter "20 fayl"), one read + "1 marta oʻqildi" on "bir marta oʻqiydi", they fold into "kesh · 20 fayl"; two prompts; coins come from the cache, the limit card (80 %) gets a green ring and ✓ on "ketkizmasdan"; Claude answers |
| 163.70–168.27 | face | navigator docked (1–3 ✓, 4 current → ✓ on "zoʻr"); right: "Projects · 20 fayl · 1 marta oʻqiladi" card, ✓. Held to the end (part 3 continues) |

## Kit additions (`_work/clusag_kit/kit_more.py`)

`coin_disc` (a token coin in 3/4 view: face, rim ring, edge, highlight), `coin_stack` (a fractional count drops the next coin in), `coin_fly`, `roll`; `file_icon` (folded corner, type band PDF/DOCX/XLSX/TXT, optional label), `folder` (front flap opens), `kesh_box`; `chip` (rounded chip with a Lucide icon); `chapter_nav` + `chapter_page` (tiles at the top, the number grows out of its tile to 1500 px at (980, 1700), "N-lifehack" label, title lines in Source Serif 240, an `anim(c, t)` slot under the title); `push_scenes`; `ring_burst`.

The parallel sessions built their own chapter pages for parts 1, 3 and 4 (part 1's: the number lands in the middle and glides left, label "lifehack", title at x 1380). They look alike but are not the same code.

## Placeholders and my wording (not his)

"Shu chat haqida xulosa yozib ber", "Eski chat" / "Yangi chat", "yakunlanmagan" (his word), "hammasini biladi", "Xulosa · Pasted · 4 band", "Dizayn / Matn / Kod", "1-/2-/3-qism", "xayol" (his word), "natija…", "tezroq" (his word), "hisobot.pdf", "kitob" (his word), "Mening loyiham", the 20 file names, "1 marta oʻqildi", "kesh · 20 fayl", "Pro · $20 / oy", all token numbers (180 000 → 2 400, 1 200 / 3 600, 48 000, 720 000).

## Sound

129 sounds (`render.SFX`), loudest −25.7 dB: a swish per window move and scene push, pops on arrivals, ticks per stack / message / chip, clicks on New chat, send, copy, clunks when files land in a folder, chat or cache, bites on the limit, dings on ✓, thumps on "uzun" and "yoʻq".

## Checks

- Rendered by the parent session's one-at-a-time queue (`_work/render_queue.py`, 4 chunks: 0–1261, 1261–2522, 2522–3783, 3783–5043), after the first parallel render died at 23:43 when ~20 render processes from four sessions ran the machine out of memory. `video_noaudio.mp4` decodes to 5043 frames.
- Both files: 5043 frames, 3840×2160, 29.97 fps, 168.27 s, AAC 48 kHz stereo; muxed without `-shortest` (the source's audio ends a few hundredths before its video). Peaks −1.3 dB with the sounds (129, loudest −25.7 dB), −1.4 dB voice only.
- Untouched frames against the source (Y, frame i to frame i; frames 536, 1597, 2979, 4121): mean difference 1.94–2.01 against 3.66–6.58 for the neighbouring frame.
- The queue's seams (1259–1261, 2520–2522, 3781–3783, `prev/final_seams.jpg`) are continuous.
- Checked on stills and contact sheets (`prev/sheetA`–`sheetD`), not watched in motion.
