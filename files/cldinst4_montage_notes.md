# cldinst4: testing the bot from a test account (2026-11-13)

Part 4 of the **cldinst** series, in **sam-styling** at cldinst1 v2's pace. Start from `files/cldinst1_learnings.md` for the method.

**Brief (dictated):** "do this ones montaging and every style as this first one u did (cldinst1_montage.mp4) using this /sam-styling and tell me if u need sources". Built with defaults (below) and delivered as v1; the sources question went to the user with it.

**Files:** source `sources/cld+inst/cld+inst4.mp4` (3840×2160, 29.97 fps, h264, 290 frames, 9.68 s, one take, no cuts; voice peak 0.0 dB). Pipeline in `_work/cldinst4/`: `sam.py` (cldinst1's kit, unchanged), `render.py`, `sfx.py`, `make_text.py` → `text.json`, `align_mms.py` → `transcript.txt`, `whisper_local.py`, `whisper_try.py` (several whisper passes over one stretch), `mms_rank.py` (ranks candidate readings by CTC loss), `motion_scenario.md`. Renders: `output/cldinst/cldinst4_montage.mp4`, `cldinst4_montage_no-sfx.mp4`.

**Frame:** as cldinst1 (plant left, floor lamp right, laptop lid lower right). At about 9.4 s he turns down to the laptop; the test itself is in the next part.

## Transcript

> Biz birinchi marta oʻsha botni tekshirib koʻrish uchun testoviy akkauntdan asosiy akkauntga yozib koʻramiz.
> Misol uchun, "Salom" deymiz, va javob qaytaradimi yoʻqmi, shuni bilish uchun.
> Va bizdagi oʻsha ikkalasiniyam … (7.5–9.6, unclear) … boʻladi.

Whisper large-v3 on CPU (two other sessions were transcribing), 15 passes with different prompts, beams and languages (`whisper_full_try.txt`, `whisper_end_try.txt`). The first two sentences agree across passes; the Russian and Turkish passes both translate "Misol uchun" as "for example". Sentence 3 does not settle: "vabizigi oshi ikela sinayim, yuzirdayim, ikeliye bolaydi"; `mms_rank.py` scores "…ikkalasiniyam yuzerdayam ikkala(si) boʻladi" a little above "brauzerdayam" or "ikkiga boʻldim", but the spread is small. **Nothing of sentence 3 is on screen.** "marta" (0.68) might be "navbatda"; not on screen either.

## Timeline

| Time | Words | What happens |
|---|---|---|
| 0.00–0.92 | "Biz birinchi marta" | face; it blurs from 0.62 |
| 0.92–4.50 | "oʻsha botni tekshirib koʻrish uchun testoviy akkauntdan asosiy akkauntga yozib koʻramiz" | dark page: the "AI agent" tile (bot glyph) on "botni"; a lens glides over it on "tekshirib koʻrish" (tile lit); a test-account header left on "testoviy" (grey picture, test_akkaunt, Test, 0/0/0, grey label "Test akkaunt"); his real header right on "asosiy" (xondamir.ai ✔, 48 / 17,1K / 17, blue label "Asosiy akkaunt"); the AI agent tile flies down onto its corner on "akkauntga"; a dotted line test → main with a message travelling it on "yozib koʻramiz" |
| 4.50–7.62 | "Misol uchun Salom deymiz va javob qaytaradimi yoʻqmi shuni bilish uchun" | the headers slide to the sides (0.7 s); the DM thread rises between them (header xondamir.ai, seen from the test account) on "uchun"; "Salom" types in the composer and is sent on "deymiz" (blue bubble right); dotted lines test → thread → main carry it; a dashed reply slot with typing dots and the "AI agent" tag on "javob"; a blue tick on "qaytaradimi", a grey cross on "yoʻqmi"; the lens returns over the slot on "shuni bilish" |
| 7.62–9.68 | sentence 3 | face; on "ikkalasiniyam" both accounts beside his head (test_akkaunt left at x 380, xondamir.ai with the AI agent badge right over the lamp), face dimmed 22 %; they blur away at 9.38 as he turns to the laptop, so the last frames are clean |

One page, 6.7 s of 9.7 (70 %); 13 beats.

## My wording and stand-ins (listed to the user on delivery)

- The test account: "test_akkaunt", name "Test", 0 posts / 0 followers / 0 following, a grey picture with a user glyph. No screenshot was supplied.
- The main account is assumed to be xondamir.ai (the bot docks on it).
- "AI agent" as the bot's name (the series' tag), "Xabar yozing…", the tick / cross as the two outcomes, the lens for "tekshirib" and "bilish".
- Labels "Test akkaunt", "Asosiy akkaunt" and the typed "Salom" are his words.

## Sound

`sfx.py`, 19 sounds: whooshes into the page (−27), on the slide (−32) and out (−29); pops on the tile, headers, the message, the bubble, the reply slot and the two face chips (−30 to −34); a tick on the dock and on the tick / cross; key ticks under "Salom" (−34); a click on send (−27). Peak −27 dB; the mix peaks at −0.3 dB.

## Delivery checks (2026-11-13)

- One chunk, 290 frames, 9.68 s, 3840×2160, 29.97 fps, bt709 tags, 15.8 MB each. Muxed without `-shortest`.
- Untouched frames 5 and 15 against the source on the Y plane: 45.1 dB, mean −1.0 level (as in cldinst1).
- Final sheet from the delivered file: `_work/cldinst4/prev/final_sheet.jpg` (one frame every 0.5 s).

## Open

- What he says at 7.5–9.6 s. If it should be a caption, it goes over the face stretch with the two account chips.
- A screenshot of the real test account, if there is one; `PROFILES["test"]` and `avatar(…, "test")` in `render.py` are the only places to change.
- `INDEX.md` / `STYLE.md` rows not added yet: cldinst2 and cldinst3 were being built in parallel sessions at the same time.
