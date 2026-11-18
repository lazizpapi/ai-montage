# cldinst3: "ChatPlace needs no AI; a real DM conversation does" (2026-11-13)

Part 3 of the **cldinst** series, edited in **sam-styling** like cldinst1 (`files/cldinst1_learnings.md`), on cldinst1's kit and v2
timings. Part 2 (`files/cldinst2_montage_notes.md`) ends on the viewer's question "which AI?"; this part answers it.

**Brief (dictated):** "do this ones montagin and every style as this frist one u did (cldinst1_montage.mp4) using this /sam-styling and
tell me if u need sources". After the plan and five questions with defaults, the user answered **"Use defaults"**, so everything I
asked about is drawn or left off screen (listed below).

**Files:** source `sources/cld+inst/cld+inst3.mp4` (3840×2160, 29.97 fps, h264, 1414 frames, 47.18 s, one take, no cuts; same set and
framing as cld+inst1; the last frame has him looking down at the laptop). Pipeline in `_work/cldinst3/`: `sam.py` (cldinst1's kit,
unchanged), `render.py`, `sfx.py`, `make_text.py` → `text.json`, `align_mms.py` → `transcript.txt`, `whisper_local.py`, `whisper_try.py`
(whisper on parts with several prompts), `motion_scenario.md`, `timing.py` (one frame of each kind, timed). Six Lucide icons were added
to `src/lucide/` (link, zap, key-round, chevron-left, camera, square-pen). Renders in `output/cldinst/`: `cldinst3_montage.mp4`,
`cldinst3_montage_no-sfx.mp4`.

**Transcript:** whisper large-v3 (`whisper_local.py`), corrected by hand, then MMS. MMS times match the pauses in the audio (checked
against a 10 ms energy envelope); whisper's run up to 0.6 s early. Two phrases stay unclear after whisper on parts with three prompts
and are **not on screen**: 26.4 s "misol uchun men [kovrashla geyasa] berganman" and 30.6 s "[Mahmutum oru atdi], uni qanaqa qilib
tuzatsa boʻladi" (whisper also heard "Mahmut Umar batdi"). The start "Yaʼni ChatPlace" may be "Yaʼni-da ChatPlace"; "kalit soʻz aytib
qoldirasiz" (5.9 s) is a guess, not on screen.

**What he says (corrected):** ChatPlace: you post a reel and leave a keyword on it ("write 'plus' in the comments and I'll send you the
link", the kind of content we often make); when someone writes "plus" or the keyword, the link goes out automatically. In that case we
need no AI. But when it takes a real conversation, people write to your personal profile: "how can it be fixed, what do you advise?",
or they ask about your services. Then, if you connect the AI, it tells them the services, what to do, and sends the address right in
the DMs. In that case we need AI.

**Frame:** as cld+inst1: head x ≈ 43–60 %, y ≈ 5–45 %; the white floor lamp right (shade x 67–89 %, y 10–36 %); the laptop lid lower
right. The face tiles sit at (1560, 300) in 1080p units, the same place as cldinst2's `fo_question` tile.

## Timeline

| Time | Words | What happens |
|---|---|---|
| 0.00–0.62 | "Yaʼni" | face; blurs into the page from 0.32 |
| 0.62–21.0 | "ChatPlace … reels joylaganingizdan soʻng … kalit soʻz" | dark page. The ChatPlace tile alone, big (0.92); his reel rises at the left (3.04: avatar, xondamir.ai, heart / comment / send, a playing progress bar), outlined on "oʻsha reelsga"; on "kalit soʻz" (5.54) ChatPlace flies up into the header of a rule card that unfolds under it: "Kalit soʻz" (empty dashed field), "Javob" (empty), "Avtomatik" (switch off); a dotted line reel → card |
| | "mana shu kommentga plus yozib qoldirsangiz … linkni tashlab beraman … koʻpincha kontent qilamiz" | the reel's comment icon lights; the reel's text types with his voice: "Kommentga / “plus” / yozib qoldirsangiz, / linkni tashlab / beraman"; on "plus" (9.10) a blue "plus" chip lifts off the reel and lands in the keyword field; on "linkni" (10.93) a link chip lands in "Javob"; on "koʻpincha kontent" (12.37) two more reels with the same text fan out behind it and go back (13.8) |
| | "plus soʻzini qoldiradimi yoki kalit degan soʻz … avtomatik tarzda oʻsha linkni joʻnatamiz" | a viewer's comment "plus" rises under the reel (15.09); on "kalit degan soʻz" the comment's "plus" and the field's chip get blue outlines and a dotted line joins them; the "Avtomatik" switch turns blue (18.35); a DM window ("Mijoz", Instagram) pops at the right (19.39) and on "joʻnatamiz" the link chip flies into it and becomes the bubble "Siz soʻragan link" |
| 21.0–23.9 | "Unaqa holatda bizga sunʼiy intellekt kerak boʻlmaydi" | face; caption, "kerak boʻlmaydi" blue; the "Sunʼiy intellekt" tile right of his head on "sunʼiy" (21.95), grey and dimmed on "kerak" (22.39) |
| 23.9–44.95 | "Lekin agar shaxsiy chat … shaxsiy profilingizga odam yozadi" | dark page. His Instagram DMs, centred (24.13): header with his avatar and xondamir.ai, "Xabarlar", four read chats; the header gets a blue outline on "oʻzingizni shaxsiy profilingizga" (28.27); on "odam yozadi" (29.55) four new chats with blue unread dots come in at the top and push the list down |
| | "Misol uchun … uni qanaqa qilib tuzatsa boʻladi, nima maslahat berasiz … Yoki … uslugalarini soʻraydi" | the top chat is selected (30.27) and its thread slides in over the inbox (30.5); the customer's bubbles pop: "Uni qanaqa qilib tuzatsa boʻladi?" (31.83), "Nima maslahat berasiz?" (32.99), "Qanaqa uslugalaringiz bor?" (35.58) |
| | "Oʻshanaqa holatda siz AI-ni ulab qoʻysangiz, AI shaxsiyning oʻzida … uslugani aytadi, nima qilish kerakligini aytadi, manzilni tashlab beradi" | the window steps left as the "AI" tile arrives at the right (38.28); on "ulab qoʻysangiz" a dotted line with travelling dots joins them and both get blue outlines; typing dots under an "AI" tag (39.4); the replies pop on their words: the services (41.72), what to do (42.54), a location card with a drawn map, a pin, "Manzil" and "Xaritada ochish" (43.72); the thread scrolls as they arrive |
| 44.95–end | "Oʻshanaqa holatda bizga AI kerak boʻladi" | face; caption, "AI kerak boʻladi" blue; the same tile right of his head on "AI" (46.20), now outlined blue, held to the last frame |

Two pages, about 41 s of the 47 (87 %); 27 beats, one every 1.7 s. No flash and no dip to black: neither page change is an Enter, a
merge or a result.

## My wording and stand-ins (the user said "Use defaults"; listed for correction)

- The reel is drawn, not one of his real reels: a dark gradient, "Reels", his avatar and xondamir.ai, and the call to action typed on it
  in his words: "Kommentga “plus” yozib qoldirsangiz, linkni tashlab beraman".
- The ChatPlace rule card is my rebuild, not ChatPlace's real UI: "Kalit soʻz", "Javob", "Avtomatik", the "plus" chip and a "link" chip.
- The DM bubble "Siz soʻragan link".
- The customer's first message shows only the words I am sure of: "Uni qanaqa qilib tuzatsa boʻladi?" and "Nima maslahat berasiz?" (his
  words; the part before them is unclear). "Qanaqa uslugalaringiz bor?" is mine, from "uslugalarini soʻraydi".
- The AI's replies are mine (a repair-style business, since the customer asks how to fix something): "Xizmatlarimiz: diagnostika,
  taʼmirlash va kafolat." and "Avval rasmini yuboring, usta koʻrib aytib beradi."; the location card has a drawn map and no real address.
- The inbox rows are anonymous (skeleton names and previews); "Mijoz" and "Xabarlar" are labels.
- Tile labels: "Sunʼiy intellekt" on the first face beat (his words there), "AI" on page B and the last face beat (his word there), the
  same sparkles tile as cldinst2's.

## Build notes

- New page functions in `_work/cldinst3/render.py`: `reel_card` (a 9:16 reel with typed text, the right rail and a playing progress
  bar), `rule_card` (the keyword rule), `kw_chip` and `link_chip` (the two things that fly), `comment_row`, `dm_window`; `inbox` (rows
  pushed down by newcomers: each new row comes from under the title, `arr` sums the arrivals), `thread` (an opaque view that slides in
  over the inbox; `thread_items` lays out the messages and the scroll follows their arrival), `location_card`, `fo_ai` (the face tile,
  grey or lit; its label is drawn outside the grey layer with a stronger shadow, because it sits on the bright wall).
- The DM page starts centred while it is alone and steps left (0.85 s) when the AI tile arrives, so the frame is never half empty.
- Frame costs (`timing.py`): page frames 0.24–0.4 s, the fan 1.0 s, page ↔ face transitions 0.6–1.8 s, captions 0.4 s.

## Delivery checks (2026-11-13)

- Rendered as two chunks in parallel (frames 0–706, 707–1413) and joined with the concat demuxer: 1414 frames, 47.18 s, 3840×2160,
  29.97 fps, bt709 tags, about 30 MB each (mostly dark pages). Muxed without `-shortest` (cldinst1's lesson 9).
- Untouched frames (only the first 0.3 s pass through in this clip), raw Y plane against the source: frame 0 45.8 dB, frame 5 45.2 dB,
  mean −1.0 level, as in cldinst1. The seam at frame 707: mean change 1.25 levels, against 0.99 for the frame before it (the face is
  blurring into page B there).
- Sound: `sfx.wav` peaks at −27 dB; the mix peaks at 0.0 dB, mean −19.5, like the source voice.
- The chunks ran at about 0.4 frames a second each, not the ~3 that `timing.py` predicted: three other cldinst sessions were running
  whisper on the CPU at the same time.
- A 20-frame sheet from the final file: `_work/cldinst3/prev/final_sheet.jpg`.

## Sound

`sfx.py` (cldinst1's), 57 sounds, peak −27 dB: whooshes on the two page changes (−27 in, −29 out) and on the moves inside a page (the
card unfolding, the fan, the thread sliding in, the link flying, −32 to −33); pops on the reel, the "plus" landing, the link chip, the
comment, the DM bubble, the three customer bubbles, the AI tile, the three replies and both face tiles (−29 to −31); a tick on the match
and on each new chat (−30, −33); clicks on the switch and the opened chat; keys under the reel's typed text (−34).
