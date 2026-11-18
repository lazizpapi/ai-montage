# cldinst2: "someone writes to our Instagram, the AI answers" (2026-11-12)

The second clip of the **cldinst** series, in **sam-styling** at cldinst1 v2's pace (`skills/sam-styling/SKILL.md`, `files/cldinst1_montage_notes.md`).

**Brief (dictated):** "do this ones montagin and every style as this frist one u did @output/cldinst/cldinst1_montage.mp4 using this /sam-styling and tell me if u need sources". No new sources were needed: everything on screen is cldinst1's kit and the user's real profile from cldinst1 v2.

**Files:** source `sources/cld+inst/cld+inst2.mp4` (3840×2160, 29.97 fps, h264, 305 frames, 10.18 s, one take; same set and framing as cldinst1). Pipeline in `_work/cldinst2/`: `render.py` (cldinst1's frame code, one page), `sam.py` + `fonts/` + `assets/` + `src/` (copied from cldinst1, unchanged), `sfx.py`, `make_text.py` → `text.json`, `align_mms.py` → `transcript.txt`, `whisper_local.py`, `whisper_try.py` and `mms_score.py` (below), `motion_scenario.md`. Renders in `output/cldinst/`: `cldinst2_montage.mp4`, `cldinst2_montage_no-sfx.mp4`.

**Source quirk:** the clip is cut out of a longer take. It opens on the tail of a word ("…ganda", 0.06–0.30) and ends inside one ("soʻra…", cut at 10.18 s). `cld+inst3` does not continue that word; it starts on a new sentence ("Yaʼni, ChatPlace, agar bilsangiz…").

## Transcript

> …ganda shaxsiy profilimizdagi kimdir yozganda, biz unga javob berishimiz uchun, yaʼni oʻzimiz emas, sunʼiy intellekt javob beradi.
> Iya, agar oʻsha sunʼiy intellekt qanaqa sunʼiy intellekt boʻlishini soʻra…

Whisper large-v3 drifts into Azerbaijani spelling on this clip ("şəxsi profilimizdəki … cavab verişimizə uçun … uzmuzmaz"), with or without a prompt. Run on parts (`whisper_try.py`) it gave cleaner Uzbek for the second sentence ("ushi suni ichilik, qanaqa suni ichilik bolishini sorot"). The doubtful words were then **scored with MMS_FA's CTC loss** (`mms_score.py`: one part of the text varied at a time, lower loss = closer to the audio): "ganda" beats "endi / keyin / va / shunda" for the first sound, "uchun" beats "oʻrniga / shart emas" by far, "iya agar oʻsha" beats the other fillers, and the cut last word scores best as "soʻrot" (a cut "soʻra-"). This is a useful tool when Gemini is unavailable and whisper is unsure. Unsure, not on screen: the first sound, "Iya", the cut last word.

## Timeline

| Time | Words | What happens |
|---|---|---|
| 0.00–0.45 | "…ganda" | face, then the blur-push into the page |
| 0.40 | "shaxsiy profilimizdagi" | dark page: his real Instagram header (xondamir.ai ✔ · Xondamir Xolmurodov · 48 / 17,1K / 17) pops at the centre; the Instagram badge on "profilimizdagi" (1.06) |
| 1.86–2.42 | "kimdir yozganda" | a DM thread grows down out of the profile, the sender "Mijoz" in its header; "Assalomu alaykum!" and "Narxi qancha?" pop on "yozganda" |
| 2.72–3.61 | "biz unga javob" | profile and thread slide left (0.85 s); his avatar with "Biz" right; a dotted line to the thread on "unga"; his blue typing dots on "javob" |
| 4.95–5.23 | "yaʼni oʻzimiz emas" | the avatar and its label go grey on "oʻzimiz", the line and his dots fade; it falls apart on "emas" |
| 5.39–6.75 | "sunʼiy intellekt javob beradi" | the "Sunʼiy intellekt" tile (sparkles, as in cldinst1) arrives in the same place, behind the falling pieces; a new line with travelling dots; its typing dots under a "Sunʼiy intellekt" tag; the reply types: "Va alaykum assalom! / Narxlar roʻyxatini yuboryapman."; the tile lights blue |
| 6.75–7.55 | "Iya, agar" | the finished thread holds, then the page lifts away |
| 7.42–end | "oʻsha sunʼiy intellekt qanaqa sunʼiy intellekt…" | face punched in 115 % and dimmed 20 %; caption "Oʻsha sunʼiy intellekt / **qanaqa** sunʼiy intellekt?" word by word, held to the last frame; the "Sunʼiy intellekt" tile comes back right of his head on "oʻsha" (7.85) and gets a blue "?" on "qanaqa" (8.63) |

One page, 0.45–7.55 (70 %); 8 beats in 10.2 s.

## My wording and defaults (listed to the user on delivery)

- The DM is cldinst1's customer and wording: "Mijoz", "Assalomu alaykum!", "Narxi qancha?" → "Va alaykum assalom! Narxlar roʻyxatini yuboryapman.", "Xabar yozing…".
- "Biz" under his avatar; "Sunʼiy intellekt" as the AI's tag and tile label (his words).
- The caption stops at "intellekt?" because the last word is cut by the edit, the way cldinst1's "Remote control funksiyasi oʻzi nima?" dropped "desangiz".
- The thread shows his profile above it (the "shaxsiy profil" he names) rather than the inbox list.

## Build notes

- `render.py` is cldinst1's file with the timeline and page functions replaced; `soft`, `compose`, `base_face`, `np_blend`, `profile_card` and the motion constants are unchanged.
- `PUNCH` starts at 7.42, when the page background starts to leave, not at the end of the page, so the blurred face under the fading page doesn't jump in scale.
- The crumble and the arriving tile share one spot. Drawn tile-then-crumble, the shards fall in front of the new tile and read as the old picture breaking away; drawn the other way round (first try) the two blur into each other and "Biz" sits on "Sunʼiy intellekt". The tile's label waits 0.2 s (`la=pop(t, AI + 0.2)`) and "Biz" fades in 0.14 s.

## Delivery checks (2026-11-13)

- One chunk, 305 frames in about 3 minutes; `video_noaudio.mp4` 305 frames, 10.18 s, 3840×2160, 29.97 fps, bt709 tags. Both deliverables 305 frames, AAC 48 kHz stereo, about 12 MB each; muxed without `-shortest`.
- Untouched frames (only 0–3 pass through; the blur-push starts at frame 4) against the source on the raw Y plane: frames 0 and 2 at 46.0 / 45.5 dB, mean −1.0 level, as on cldinst1. `check.py` also writes `prev/final_sheet.jpg` from the final file.
- `sfx.wav` peaks at −27.0 dB; the mix peaks at 0.0 dB like the source voice.

## Sound

`sfx.py` (cldinst1's), 19 sounds: whoosh into the page (−27 dB) and out (−29), a quieter one on the slide (−33); pops on the two messages, the AI tile and the "?" (−30); the crumble (−28); key ticks under the typed reply (−34). Voice not ducked.
