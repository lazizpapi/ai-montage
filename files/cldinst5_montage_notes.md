# cldinst5: "ChatPlace stays plugged in; it has to come out before OpenReply" (2026-11-13)

The fifth clip of the **cldinst** series, in **sam-styling** at cldinst1 v2's pace (`skills/sam-styling/SKILL.md`, `files/cldinst1_learnings.md`).

**Brief (dictated):** "do this ones montagin and every style as this frist one u did @output/cldinst/cldinst1_montage.mp4 using this /sam-styling and tell me if u need sources". I asked for one thing, the OpenReply logo, with a default; the user answered "Yes, build it", so it was built with the defaults below.

**Files:** source `sources/cld+inst/cld+inst5.mp4` (3840×2160, 29.97 fps, h264, 634 frames, 21.15 s, one take; same set and framing as cldinst1). Pipeline in `_work/cldinst5/`: `render.py` (cldinst1's frame code via cldinst2, two pages and a face card), `sam.py` + `fonts/` + `assets/` (copied from cldinst1, unchanged), `src/lucide/` (+ `link.svg`, `calendar.svg`, written from Lucide's sources), `sfx.py`, `make_text.py` → `text.json`, `align_mms.py` → `transcript.txt`, `whisper_try.py` / `whisper_win.py` / `mms_score.py` / `mms_score2.py` (below), `check.py`, `motion_scenario.md`. Renders in `output/cldinst/`: `cldinst5_montage.mp4`, `cldinst5_montage_no-sfx.mp4`.

**Source quirk:** it opens on a new sentence ("Bu nima degani?", 0.16) and the last word ("akkauntdan") runs to the last frame.

## Transcript

> Bu nima degani? Agar sizning akkauntingizda ChatPlace, ManyChat shunaqa oldin ishlatgan boʻlsangiz, sizning u Instagram akkauntingizga ulangan boʻlib qoladi.
> Misol uchun, men oʻzim toʻrt-besh oydan beri ChatPlace'dan foydalanib, unga oyiga 220 mingmi toʻlardim, 200 mingmi, adashmasam.
> Va endi men bu OpenReply'dan tekin foydalanmoqchi boʻlsam, men u yerdan ChatPlace'ni birinchi chiqarib yuborishim kerak, oʻchirib qoʻyishim kerak Instagram akkauntdan.

Whisper large-v3 on the whole clip is consistent across prompts but garbles the opening ("Bugun imadi gani") and "toʻrt-besh" ("torbi shoydan"). Two things helped:
- **Whisper on short windows with no prompt** (`whisper_win.py`): the opening came out as "Bu nima digana", the prices as "ikiyuzigirma mimini toladim, ikiyuz mimini". The prompted part-runs of `whisper_try.py` hallucinated the prompt ("Salom, doʻstlar…") and are useless.
- **MMS CTC scoring** (`mms_score.py` on the whole clip, `mms_score2.py` on each word's own span): "bu nima degani" beats every other opening by a wide margin. On the prices MMS prefers shorter readings ("yuz mingmi") with no clear winner, so whisper's 220 / 200 was kept.

## Timeline

| Time | Words | What happens |
|---|---|---|
| 0.00–1.10 | "Bu nima degani?" | face punched in 115 % and dimmed; caption "Bu **nima degani?**" word by word |
| 1.10–7.25 | sentence 1 | **page A**: his Instagram header (xondamir.ai ✔, 48 / 17,1K / 17) top centre on "akkauntingizda" (1.42); ChatPlace lower left (2.10), ManyChat lower right (2.78); dotted lines with travelling dots up into the account on "ishlatgan" (3.72); the Instagram badge on "Instagram" (5.18); on "ulangan" (6.08) the lines turn solid blue with an "Ulangan" pill (link icon) on each; both tiles get the blue outline on "boʻlib qoladi" (6.58) |
| 7.25–8.40 | "Misol uchun, men oʻzim" | face |
| 8.40–14.20 | sentence 2 | glass card left of the head, over the plant; face dimmed 22 %. "**4–5** oydan beri" with five month pips (four solid, the fifth dashed and half-filled) on "toʻrt-besh" (8.40); the card grows a ChatPlace header ("Oylik obuna") on "ChatPlace'dan" (9.70); grows a price section "Oyiga … soʻm" on "oyiga" (11.20); "220 ming" counts up on "220" (11.80); the pips go blue one per month on "toʻlardim" (12.70); "200–" slides in on "200 mingmi" (13.15): **200–220 ming** |
| 14.90–end | sentence 3 | **page C** = page A's diagram again, shifted right. OpenReply (dark tile, bot glyph, blue name) at left on "OpenReply'dan" (15.30); "0 soʻm · tekin" card under it on "tekin" (16.30); its dotted line reaches for the account and stops short on "foydalanmoqchi" (16.60); ChatPlace lit and ManyChat dimmed and blurred on "ChatPlace'ni" (18.25); "1" chip on "birinchi" (18.68); his cursor clicks ChatPlace's "Ulangan" pill on "chiqarib" (18.97) and the link breaks, the halves pulling back; ChatPlace greys on "oʻchirib" (19.65) and falls apart on "qoʻyishim" (19.95); the account card lights on "Instagram akkauntdan" (20.42) and holds to the last frame |

Two pages (about 62 % of the clip) and the card beside the face (27 %); 25 beats in 21.2 s.

## My wording and defaults (listed to the user on delivery)

- **OpenReply** is a stand-in: no logo was supplied, so it is the series' dark bot tile with "OpenReply" (the spelling he says) as its blue name. One tile to swap in `p_c` (`dark_tile(c, "bot", …)`) when a logo arrives.
- **The price** is shown as he hedges it: "Oyiga **200–220 ming** soʻm".
- **"sizning akkauntingiz"** is shown as his own xondamir.ai header, so page C can come back as the same picture.
- Labels: "Ulangan", "Oylik obuna", "Oyiga", "4–5 oydan beri", "0 soʻm · tekin" (mine, from his words).
- ManyChat stays in page C, dimmed, because page C is page A coming back; he only talks about ChatPlace there.

## Build notes

- `render.py` is cldinst2's file with the timeline and page functions replaced; `soft`, `compose`, `base_face`, `np_blend`, `profile_card` and the motion constants are unchanged. `face_dim` adds the card's 22 % dim and `is_plain` its window.
- `PUNCH` runs to 1.42, past the page's background fade-in (1.10 + 8 frames), so the punched face never jumps to the wide framing under a half-transparent page.
- `link()` draws one connection in three states: dotted (in use), solid blue + pill (connected), and broken (two halves pull back from the middle and fade). Pages A and C share it with `link_path()`.
- The card grows instead of popping three times: its top edge moves up for the header and its bottom edge moves down for the price (0.85 s moves), and the contents are clipped to it.

## Delivery checks (2026-11-13)

- One chunk, 634 frames; slow (about 15 minutes) because the cldinst3/4/6 sessions were using the CPU at the same time. `video_noaudio.mp4` 634 frames, 21.15 s, 3840×2160, 29.97 fps, bt709 tags.
- Both deliverables 634 frames, AAC 48 kHz stereo, 36.7 MB each; muxed without `-shortest`. The mix and the voice-only file both peak at −0.5 dB (the sfx don't raise the peak).
- Untouched frames (only 237–245 pass through, between page A and the card) against the source on the raw Y plane: frames 240 and 243 at 45.3 / 45.2 dB, mean −1.0 level, as on cldinst1 and cldinst2. `check.py` writes `prev/final_sheet.jpg` from the final file.

## Sound

`sfx.py` (cldinst1's), 30 sounds, peak −26.0 dB: whooshes into page A (−27), out of it (−29) and into page C (−27), quiet ones as the card comes and goes (−34); pops on the header, both tiles, the badge, ChatPlace's header on the card, "220", "200–", OpenReply, "0 soʻm" and the "1" (−30 / −31); ticks as the links turn solid (−32), on each month pip filling and going blue (−35), and as the account lights (−32); a click on the link (−26); the crumble (−28). Voice not ducked.
