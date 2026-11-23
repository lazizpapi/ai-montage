# 1.3 (claude-course) — the outro of lesson 1 (Computer Use): motion scenario

## Source

`sourses/claude-course/1.3.mp4`: 3840×2160, 29.97 fps, h264, **261 frames, 8.71 s**, voice peak −1.4 dB. The blue room of 1.1.
**No jump cut** (scdet: nothing above 0.29 after frame 1). First frame: him mid-gesture, talking; last frame (8.67): him looking at the
lens, mouth closed, after "beraman" (8.55).

## Transcript (whisper ×2 + ru/tr/kk hints, corrected, MMS_FA)

> **Xoʻp, bugungi darsimizda biz qanaqa qilib mana shu kompyuterimizni Claude'ga ulashni oʻrganib chiqdik.**
> (0.06–3.94) — *"OK, in today's lesson we learned how to connect this computer of ours to Claude."*
>
> **Keyingi darsimizda esa biz aynan ilovalarni toʻgʻridan-toʻgʻri Claude'ga ulashni koʻrsatib beraman.**
> (4.00–8.55) — *"In the next lesson I'll show you how to connect apps directly to Claude."*

Key words: Xoʻp 0.06 · bugungi 0.20 · darsimizda 0.46 · qanaqa qilib 1.16 · mana shu 1.64 · kompyuterimizni 2.06 · Claude'ga 2.80 ·
ulashni 3.10 · oʻrganib 3.40 · chiqdik 3.68 · Keyingi 4.00 · darsimizda 4.28 · esa biz 4.87 · aynan 5.67 · ilovalarni 6.03 ·
toʻgʻridan-toʻgʻri 6.63 · Claude'ga 7.19 · ulashni 7.51 · koʻrsatib 7.89 · beraman 8.27.

Unsure (neither goes on screen): "mana shu" (1.64; whisper "masul"), "ulashni" (3.10; "-golashi"). 2.1 says the same second
sentence ("har bitta ilovani toʻgʻridan-toʻgʻri man shu Claude'ga ulashni koʻrsatib beraman"), which supports both.

## The look

The clusag kit as in 1.1cc: cream page, Source Serif 4 + Inter, Claude orange the only accent, green for ✓. Reused from 1.1cc:
the flat monitor (`monitor`, `screen_frame`), Claude's orange tagged cursor (`cl_cursor`), the user's black cursor
(`draw_cursor`), the dark "Enable computer use" row rebuilt from `creatives/computer-use-settings.png` (blue switch, as in their UI).
App logos: the matched 512 px app tiles of cldinst1 (Notion, Instagram, YouTube) + the Google G on the same white squircle.

**One page from 0.30 to the end (≈ 97 % B-roll).** It's an 8.7 s outro with no jump cut, so a face return would be a 1 s flash;
the skill says to hold the last page to the end in that case.

## Timeline

| Time | His words | On screen |
|---|---|---|
| 0–0.30 | "Xoʻp," | him, plain |
| 0.30–1.08 | "bugungi darsimizda" | window-in: his video shrinks into the rounded window; under it the page: book icon + serif **"Bugungi dars"** top centre (lands 0.42) |
| 1.16 | "qanaqa qilib" | the dark settings row lands in the middle: **"Enable computer use"** + its switch, **off** |
| 1.64 | "mana shu" | the black cursor glides in from below toward the switch |
| 2.06 | "kompyuterimizni" | the flat monitor lands on the right (desktop: a folder, a dock of three apps) |
| 2.80 | "Claude'ga" | Claude's tile lands on the left; dashed grey lines draw Claude → row → monitor |
| 3.10 | "ulashni" | **click**: the switch turns on; the line goes solid orange from Claude through the switch into the monitor; Claude's orange cursor rides it onto the screen; the orange frame draws round the monitor (Claude at the controls, as in 1.1) |
| 3.40 / 3.68 | "oʻrganib chiqdik" | green pill **"Oʻrganib chiqdik"** low centre; its ✓ on "chiqdik" |
| 4.00 | "Keyingi" | the heading swaps: "Bugungi dars" lifts away, **"Keyingi dars"** rises in |
| 4.28–5.00 | "darsimizda" | the row, the lines, the monitor and the pill sink away; Claude's tile glides to the centre and grows |
| 4.87 | "esa biz" | six dashed slots land round Claude in a wave (three left, three right) |
| 6.03–6.30 | "ilovalarni" | the app tiles drop into four slots one by one: **Notion, Instagram, Google, YouTube**; two slots stay dashed "?" |
| 6.63 | "toʻgʻridan-toʻgʻri" | straight lines draw from each app to Claude (dashed for the "?" slots) |
| 7.19 | "Claude'ga" | Claude's tile gives one small bump + ring |
| 7.51 | "ulashni" | the lines turn orange in a wave, dots running along them into Claude (no ✓: it's next lesson) |
| 7.89 | "koʻrsatib beraman" | a pill under Claude: ▶ **"Koʻrsatib beraman"** |
| –8.71 | | held to the end |

## Sound (`sfx.py`, 1.1cc's synths)

About 11 sounds (≈ 1.3/s, a dense 8 s outro): swish on the window-in (0.32) and on Claude's glide (4.28); pop on the row (1.16),
the monitor (2.06), Claude (2.80); click on the switch (3.10); ding on ✓ (3.68); pop on the first and third app (6.03, 6.21); clunk
on "ulashni" (7.51); pop on the pill (7.89). Mix ≈ −25 dB under the voice, panned to each element's side. Voice untouched.

## What we need

| Thing | Have? | Stand-in |
|---|---|---|
| Claude tile | ✓ `_work/1.1cc/assets/claude.png` | — |
| "Enable computer use" row | ✓ rebuilt from `creatives/computer-use-settings.png` (as in 1.1cc) | — |
| Notion, Instagram, YouTube app tiles; Google G | ✓ `_work/cldinst1/assets/`, `_work/cldinst8/assets/google_g.png` | — |
| **Google Drive logo, Excel logo** (2.1 names both) | ✗ | two dashed "?" slots |

## Defaults (built this way unless the user says otherwise)

1. Names: `_work/1.3cc/`, `output/claude-course/1.3_montage.mp4` + `1.3_montage_no-sfx.mp4`.
2. Opens on his face for "Xoʻp" (0.3 s), then the page; **held on the "Keyingi dars" page to the end**, no face return.
3. The apps in the hub: Notion, Instagram, Google, YouTube (named in 2.1, logos we have) + two "?" slots. With Drive and Excel
   logos the "?" slots fill.
4. The switch is turned on by the black cursor (yours, as in 1.1's P6); Claude's orange cursor then rides the line in.
5. No lesson numbers on screen ("Bugungi dars" / "Keyingi dars", as he says).
6. **My wording on screen:** Bugungi dars · Oʻrganib chiqdik · Keyingi dars · Koʻrsatib beraman. From the user's screenshot:
   Enable computer use.

## Build

`prep.py` (fonts, claude, app tiles, Lucide book-open / play / link) → `render.py` (1.1cc's frame code, `NFRAMES = 261`, `full OUT
f0 f1`) → preview sheets → `READY` for `_work/cld_queue.py` → `sfx.py` → `deliver.py` (1.1cc's) → checks → notes.
