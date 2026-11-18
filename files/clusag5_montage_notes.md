# clusag5: "Claude limit, 8 lifehacks", part 5 of 5: peak hours and the outro (2026-11-03)

**Brief (dictated):** after part 1 the user liked the B-roll ("the words actually being the coins and then you count them … insane"), asked for every part to be more B-roll in that vibe, and for this session to make part 5 while other sessions did parts 2–4 ("learn from 2-3-4 sessions"). Built on the shared kit `_work/clusag_kit/kit.py` that the part 2–4 sessions grew from part 1, with part 1's chapter page (`draw_chapter_page`, as parts 3 and 4 use it).

**Files:** source `sources/claude-usage/clusag5.mp4` (cut from `clusag.mp4` 10:12.88–11:13.67; 3840×2160, 29.97 fps, 1822 frames, 60.79 s). Pipeline in `_work/clusag5/`: `render.py`, `sfx.py`, `make_text.py` → `text.json`, `align_mms.py` → `transcript.txt`, `whisper.json` (whisper on this part alone). Renders in `output/clusag/`: `clusag5_montage.mp4`, `clusag5_montage_no-sfx.mp4`.

**Transcript:** whisper large-v3 on the part alone (much cleaner than on the whole video), corrected by hand, MMS. Whisper heard "Claude.md" as "cloud-emzi" (written "Claude em di" for the aligner), "unchi-munchiga" as "11.00-ge", "har doimgidan" as "hard-on-kidan". Unsure, not on screen: "Shuni siz esingizga olib qoʻying" (29.2), "qanaqadir bunaqa vazifalarni" (31.2).

**Source quirks:** jump cuts at 40.67 (under the B-roll) and 56.56 (a closer shot to the end). Head x ≈ 1575–2310.

## Timeline

| Time | Word | What happens |
|---|---|---|
| 0.00–3.2 | "oxirgi lifehackimizda … pik soatlari" | his video shrinks into the chapter page: tiles 1–7 ✓, the 8 lands on "lifehackimizda", "lifehack / Pik soatlar", a day's load curve draws and its 17–24 evening fills, "pik" |
| 3.22–9.62 | "ayrim kunlarda … ayrim soatlarida … limitini juda ham tez ketkazib yuboradi" | push: Du…Ya tiles, five light up on "kunlarda"; a 24-hour track, 17–24 fills on "soatlarida" ("pik"); the limit card 82 % takes four bites → 6 %, red, coins thrown off the bar |
| 9.62–17.10 | "Claude Twitterda … ofitsial post … mana shu vaqtlarida … tez ketadi" | his face, navigator top-left (8 current); right: a post on X from Claude (@claudeai, X mark, "ofitsial" chip, skeleton text, no invented quote); two lines marked on "mana shu, mana shu"; left: limit 70 % bitten to 14 % |
| 17.10–28.75 | "Toshkent vaqti … dushanba … juma … oʻn yettidan … … gacha … ancha tezroq ketadi" | the week grid (10:00–24:00 × Du…Ya), "Toshkent vaqti · UTC+5"; Du lights, the tint sweeps to Ju; a 17:00 line and pill; the band grows down to 24:00; a coin pops in each peak cell on "limitingiz", they all fly into the token counter on "ancha tezroq" (1 200 → 9 600) |
| 28.75–30.69 | "Shuni siz esingizga olib qoʻying" | his face, navigator |
| 30.69–40.79 | "vazifalarni bajarayotgan … har doimgidan tezroq … yeb qoʻysa … xato vaqtda … boʻlishi mumkin" | the 24-hour dial with the 17–24 sector; a "Vazifa" card with progress; the hand moves into the peak; the limit 84 % with a dashed "har doim" mark, bitten fast to 12 %; red ✗ on the sector on "xato"; the hand swings out to 11:00, ✓ |
| 40.79–46.69 | "sakkizta lifehackdan … unchi-munchiga yeb qoʻymaysiz" | recap: eight cards (the titles from parts 1–5), ✓ in a wave on "sakkizta lifehackdan", the limit 92 % "Tejaldi" ✓ on "qoʻymaysiz" |
| 46.69–53.85 | "murakkabroq yoʻllar … Claude.md … skilllar … video qilaman" | "Murakkabroq yoʻllar"; a CLAUDE.md file; a skills folder with three SKILL.md; both fly into a "Keyingi video" card on "video", "CLAUDE.md va skilllar" |
| 53.85–56.75 | "kommentariyada yozib qoldiring" | his face, navigator 8 / 8; a YouTube comment box rises, "CLAUDE.md haqida video kerak!" types, the cursor clicks Comment on "qoldiring" |
| 56.75–60.79 | thanks, goodbye | his face, navigator 8 / 8, held to the end |

About 44 s of B-roll (73 %).

## Placeholders and my wording (not his)

"Vazifa" (his "vazifalarni"), "har doim" (his "har doimgidan"), the load curve's shape, the token numbers, the X post's skeleton text, "Keyingi video", "CLAUDE.md va skilllar", the comment "CLAUDE.md haqida video kerak!", the recap card titles (from parts 1–4's chapter pages). The 11:00 the hand moves to at the end is a stand-in for "any time outside the peak".

## Sound

61 sounds (`render.SFX`), the loudest −26 dB: swish on the window moves and pushes, thump on the 8 and on "xato", ticks on the days, the cells and the recap ✓ wave, bites on the limit, pops on arrivals, dings on the ✓ and on the coins landing in the counter, a click on Comment.

## Render and checks

- The first parallel render (four chunks) died at 23:43 when the machine ran out of memory: about 20 render and ffmpeg processes from the five clusag sessions were running at once (1 GB of 32 GB free, "Cannot allocate memory"). From then on the parent session's queue (`_work/render_queue.py`) renders one part at a time: a part's session writes `_work/clusagN/READY`, the queue renders 4 chunks, joins them into `video_noaudio.mp4`, checks the frame count and writes `RENDERED`; the part's session then muxes. Part 5 rendered 01:54–02:15.
- Muxed without `-shortest` (the part's audio ends a few hundredths of a second before its video).
- Both files: 1822 frames, 3840×2160, 29.97 fps, 60.79 s, AAC 48 kHz stereo. Peaks −1.4 dB with and without the sounds (loudest sound −26 dB).
- Untouched frames against the source (Y, frame i to frame i; frames 290, 863): mean difference 1.97 against 4.3–6.5 for the next frame.
- The chunk seams (frames 455/456, 911/912, 1367/1368) look continuous on the final file (`prev/final_sheet.jpg`). Checked on stills and contact sheets; not watched in real time, the mix not listened to.

## Feedback

- 2026-11-04: "it is 17:00 to 24:00, not 21, just change that". The peak is now 17:00–24:00 everywhere on screen (the chapter curve, the day track, the grid band with a 24:00 pill and 35 coins, the clock sector, the ✗ at 20:30). The audio wasn't touched; the aligned text still has the 21 whisper heard ("yigirma birgacha" at 24.70), which doesn't reach the screen. Re-rendered through the queue (11:40–12:02), re-muxed and re-checked: 1822 frames, 60.79 s, −1.4 dB, untouched frames 290 and 863 still match the source (1.97 against 4.3–6.5), seams clean (`prev/final_sheet2.jpg`).
