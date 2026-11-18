# clusag3: "Claude limit, 8 lifehacks", part 3 of 5 (2026-11-03)

**Brief (dictated, after watching part 1):** "I like the way you did the B-roll animations … The B-roll has to be B-roll. It does not have to be in a card on my left side. The number has to get big, and then there's the text, and then there has to be some kind of animation there. … the words actually being the coins and then you count them … insane. Make it so the other ones also get this type of vibe and more like B-roll stuff." Then "go for 3rd", and "not 1-lifehack but all the lifehack ideas": every lifehack, and every idea inside one, is full-screen B-roll.

**Files:** source `sources/claude-usage/clusag3.mp4` (cut from `clusag.mp4` 5:10.74–7:31.22; 3840×2160, 29.97 fps, 4210 frames, 140.47 s). Pipeline in `_work/clusag3/`: `render.py` (part 1's kit copied in, plus the new scenes), `sfx.py` (part 1's + `clunk` from 90sec), `make_text.py` → `text.json` → `align_mms.py` → `transcript.txt`, `assets/notion.png` + `assets/calendly.png` (cropped from `logos/`). Renders in `output/clusag/`: `clusag3_montage.mp4`, `clusag3_montage_no-sfx.mp4`.

**Transcript:** whisper large-v3 from the full-video run in `_work/clusag/`, corrected by hand, then MMS. Readings I settled myself (none goes on screen except the model names): "BMRL" = *bemalol*, "zaftarigizi" = *zavtrakingizni*, "soot ol diyo ki 7-tani" = *soat oltini yoki yettini*, "bilxudagi" = *behudaga*, "Ultinchi layfrak, connector va plug-illi" = *Oltinchi lifehack, connector va plaginlar*.

**Source quirks:** the clvid room again, jump cuts at 10.28, 54.02, 60.56, 74.71, 97.86, 103.04, 105.51. The last word ends 139.94; part 4 starts on "Yettinchi lifehack".

## What changed from part 1

- **Chapters are full-screen B-roll** (`chapter`), laid out exactly as part 1's reworked chapter page (`draw_chapter_page` in `_work/clusag1/render.py`, so the parts cut together): his video shrinks into a window in 0.45 s and the page comes up without the sidebar; the 8 tiles sit on top at y 150 ×0.8 (earlier ones ✓, the current one turns orange on the number); the serif number lands at 1500 px in the middle and glides left to 1150 px at (760, 1200) on the "lifehack" word; "lifehack" (orange Inter 100) and the 220 px serif title build at x 1380 (word by word here); under the title runs that lifehack's own animation (5: a sun rising over a horizon and a "Salom!" bubble; 6: a plug sliding into Claude's tile with a ring). The sidebar fades in with the next scene.
- **The ideas are drawn as things you can count:** a 5-hour window holds its limit as ten coins; idle morning hours shade the window but leave the coins full; working with Opus eats them; a fresh window comes at 12:00. Connectors each pay coins into a counter on every message.
- ~80 % B-roll (6 takeovers), his face in between with one small pill at most.

## Timeline

| Time | Word | What happens |
|---|---|---|
| 0.22–7.1 | "keyingi" | face: the navigator docks top-left, 1–4 ✓, tile 5 pulsing |
| 6.95–39.35 | B1 | **chapter 5** on "Beshinchi": big 5 → "5-lifehack / Claudeʼga ertalab salom", sun + "Salom!"; drift (10.30) to an analog clock that sweeps to 07:00 with the sun rising behind it and a composer: "Salom!" types and sends on "berasiz", ghost bubbles "Hi" / "Bugun nima qilamiz?" on "yoki … message"; the 5-hour ring (five hour segments, "5:00:00") on "Bu sizga", the "Salom!" flies into **Start** on "startini", pressed on "bosib", the clock runs; drift (19.84) to the day timeline: the 07–12 window with ten coins, "Salom!" flag at 07:00, you walk 07 → 10 past "Ishlar", "Zavtrak", "Ish" (the window shades, the coins stay), "2–3 soat qoldi" bracket, Opus + Fable chips, the coins get eaten 10 → 12 on "tanlab, qoʻyib ishlashingiz", "Yangi 5 soat" window at 12:00 on "shu orqali", green "produktivroq ↑" |
| 39.35–43.65 | "soat oʻnda" | face: a "10:00" clock pill right |
| 43.65–60.50 | B2 | "Soat 10:00 da": "Ish" + "Vazifa" at 10:00; the 10–15 window opens on "oʻshanda boshlanadi", a ring on "starti"; the coins are eaten 10 → 12:30 on "2–3 soatda yeb qoʻyasiz", red "Limit tugadi"; the rest of the window hatched, "2 soat kutish", a "?" on "bilmay" |
| 61.57–65.75 | "ertalabdan … salom" | face: cream card right, sun + "07:00", "Salom!" bubble on "salom" |
| 66.00–74.70 | B3 | both days stacked: "Ertalab salom" (Haiku chip on the 07:00 salom for "oddiy model", you arrive at 10, "2–3 soat", Opus on "qimmatroq", coins eaten, ✓ on "boʻladi") over "Soat 10:00 da" as B2 ended, dimmed, ✗ |
| 76.10–107.05 | B4 | "Zoʻr variant / cron jobs" big on "cron jobs", docks as the header; a settings window (scaled 1.3): Chats / Projects / **Automation** (clicked on "automation") / Settings, tabs **Cron jobs** (clicked on "cron jobsini") / Triggers; the hour wheel rolls 05 → 06 on "oltini" → 07 on "yettini", ✓ on "tanlab"; "Har kuni"; the task field types "Kalendarimni tekshir" on "kalendarni tekshirsin", Save → Saqlandi on "deb"; drift (90.56): "06:59" → "07:00" on "ertalabdan" with the sun, the job's card "Cron job · har kuni 07:00 / Kalendarimni tekshir" spins and lands ✓ "Bajarildi" on "beradi"; the ring with "07:00 · Kalendarimni tekshir ✓" starts on "start beriladi"; drift (97.98) to "Cron job" timeline: you arrive at 10, "2–3 soat", Opus on "ishlay olishga"; **chapter 6** on "Oltinchi": big 6 → "6-lifehack / Connector va plaginlar", the plug animation; held past the 105.51 cut |
| 108.40–130.30 | B5 | claude.ai composer; the cursor clicks **+** on "bosib", "Connectors" on "connectors", the submenu on "qismiga oʻtsangiz": Gmail, Google Drive, Google Calendar, Notion, GitHub, Calendly, Supabase, all on; a light runs down the switches on "yoniq turgan"; drift (115.14): the list left, the limit card right takes a bite on "sarflab qoʻyadi"; Google Calendar's page (tools: list_events, create_event, find_free_time, update_event, then prompt lines) types on "kodlari … vazifalari … prompt yozilgan", four more pages fanned behind; a "Salom" message on "xabaringizda"; Claude's spark goes row by row on "har bitta toolning ichiga kirib oʻqib chiqadi", each row pays a coin into the counter → **8 400 token**; "kerakmas" tags on every row and the counter turns red on "kerakmas maʼlumot" |
| 135.30–140.47 | B6 | the same list: the switches go off on "oʻchirib qoʻying" (Google Calendar stays on); "Salom" again; the spark visits one row, one coin: "8 400" struck, **1 200 token** turns green, "Tejaldi" on "behudaga"; navigator tile 6 ✓. Held to the end |

## Placeholders and my wording (not his)

"Hi" / "Bugun nima qilamiz?", "5 soatlik limit qachon boshlanadi", "limit ish bilan boshlansa", "salomni Claude oʻzi aytadi", "Ishlar", "Ish", "Vazifa", "2 soat kutish", "Yangi 5 soat", "Zoʻr variant" (his "zoʻr varianti"), the settings window (Chats / Projects / Automation / Settings, Cron jobs / Triggers: a Claude-styled stand-in, not the real app), "Kalendarimni tekshir", "Saqlash / Saqlandi", "Bajarildi", the connector list and its tool names, "kerakmas" (his "kerakmas"), 1 200 tokens per connector per message, "Tejaldi". Gmail, Drive, Calendar, GitHub and Supabase are drawn stand-in marks in their brand colours; Notion and Calendly are the real logos from `logos/`.

## Sound

105 sounds (`render.SFX`), loudest −25.0 dB: swish on every window move and page drift, thump on each big number, pop on arrivals, ticks on the chips, rows and spark hops, bites as the coins are eaten, clicks on Send / Start / Automation / Cron jobs / Save / + / the switches, clunk when the plug lands, ding on each ✓ and "Tejaldi". Voice untouched.

## Render and checks

- Rendered by the shared queue (`_work/render_queue.py`, one part at a time) after four sessions rendering at once ran the machine out of memory (ffmpeg "Failed to allocate packet", Python `OSError 22` on the pipe) and part 3's own chunks died. Protocol: `READY` when `render.py` is final → the queue renders 4 chunks, joins `video_noaudio.mp4`, writes `RENDERED`; then sfx + mux here.
- Mux without `-shortest` (the source audio ends at 140.42 s, 0.05 s before the video).
- Both files: 4210 frames by decoding (`ffprobe -count_frames`), 3840×2160, 29.97 fps, AAC 48 kHz stereo; peaks −1.4 dB with the sounds (loudest sound −25.0 dB), −1.5 dB voice only.
- Untouched frames against the source (Y, frame i to frame i / i+1): frame 4 1.91 / 5.61, frame 2245 (74.91 s) 2.00 / 7.46, frame 3925 (130.96 s) 1.94 / 6.46.
- The chunk seams (35.13, 70.27, 105.40 s) look continuous on the final file (`_work/clusag3/prev/final_sheet.jpg`). Checked on stills and contact sheets; not watched in real time, and the mix wasn't listened to.
