# What the ChatGPT reference video taught us

Reference: `22_daqiqada_ChatGPT'ni_PRO_darajada_oʻrganasiz_online_video_cutter.mp4` (1280×720, 25 fps, 3:16.0). It is a finished edit from someone else's channel (Azizbek Baxodirov, Udevs). It is a reference only: never crop graphics out of it.

The full analysis is in `_work/chatgpt22/`:
- `reference_breakdown.md`: style sheet, 34-beat map, habits
- `scenario.md`: 32-beat remake plan
- `transcript_ref.txt` / `.json`: word timings
- `ref_sheets/`, `ref_strips/`, `ref_full/`: the frames the measurements came from

## 1. The look

| Element | Spec |
|---|---|
| Takeover surfaces | **Mint-white** `#f4faf8` with soft drifting green blobs (`#74c8a6`→`#b0dfcd`) in the corners, and **deep green** `#16855b`→`#23a575` lit by a soft top-left light, with a giant faint watermark ("?" or the ChatGPT knot) |
| Type | Geometric grotesk with a double-storey "a". Google stand-in: **Manrope**. Medium for labels and lists, **Light** for huge white numbers, dark `#292f2c` on mint, white `#f4fcf6` on green and footage |
| Brand icon | ChatGPT knot in white on a `#2aba85` rounded square, sitting on a white "keycap" tile with a soft shadow. On footage: a white tile with a black knot |
| Accents | Blue label pill `#5671f8`; "Pro" tag `#21a775`; "Free" tag translucent warm grey; red hand-drawn strike-throughs; a bright green `#52fd91` chart line with a translucent fill |
| Real objects | Cut-out photos replace letters inside words ("R[radio]o", "Tel[TV]zor"), with a green number tag on the object's screen |
| UI rebuilds | macOS frosted dock, ChatGPT app (Russian UI) with a circular speaker PiP, the composer close-up (mic, send, recording timer), Google search typing, YouTube watch page, the company website |
| Sizes (% of frame height) | Behind-head numbers 22–25 %, big numbers 9–11 %, hero words 12 %, labels 4–5 % |

## 2. The motion (measured at 25 fps)

- **Typing is the signature:** text types letter by letter (0.03–0.04 s per letter). Each letter fades and un-blurs, and the tracking tightens as the word lands. Numbers type digit by digit.
- **Snap zooms inside takeovers:** the whole canvas jumps about 1.4× in 0.1–0.15 s on each new idea, then drifts. It pulls back to reveal the full set at the end.
- **Shrink to card:** the footage scales 1→0.6 in 0.45 s with a soft shadow, then whip-pans out with heavy motion blur. This is the intro move.
- **Dock and cursor:** icons pop in 0.06 s apart; a hand cursor glides in; non-targets dim and blur; the click scales the app window out of the icon.
- **Icon pop:** scale 0→1 with a 10–15° rotation settle and overshoot, about 0.25 s.
- **Strike-through:** a red scribble draws over each myth in 0.3 s, staggered.
- **Rolling counter:** a word morphs into a slot-machine counter with vertical motion blur (about 3 s). The logo stays as the anchor.
- **List karaoke:** a new line types in full white, earlier lines dim to about 40 %, and the camera scrolls one line per item.
- **Behind-the-head numbers:** "7 yil", "3X→4X", "143+→150+" are huge, white and about 70 % opaque, cut out around the head and shoulders.
- **Transitions:** hard angle cuts; whip pans; a creamy **light-leak** sweep (0.3 s).

## 3. The habits

- About **10 beats per minute** (34 in 3:16). The first 1:28 is the densest (one every ~4 s), then it thins out. 2:36–3:05 is entirely plain.
- About **35 %** of runtime is takeovers, **25 %** is overlays on the footage, and **40 %** is the plain speaker.
- Every number, brand, question, list and myth gets a beat. Motivational talk gets none.
- Typed text starts on its word and finishes by the word's end. Pops land 0–2 frames early. Clicks land on the word.
- Numbers and captions **carry across angle cuts** (the edit cuts under the graphic).
- Sound:
  - A very quiet music bed (side about −50 dBFS) under 0:00–1:08 only.
  - About 22 short stereo effects at about −28 to −40 dBFS, on pops, clicks, whooshes, list items and number landings.
  - The loudest is the dock click.

## 4. Where this differs from our house rules

| Reference does | We do (standing rules) |
|---|---|
| Light-leak burn transitions | A plain 0.2 s white dip, or a hard cut; no leaks or glow |
| Soft green gradient blobs | Allowed only as flat, soft natural tones (no neon, no purple). Confirm the look at the style-frame stop, since the house style is flat pixel-art |
| Music bed under the first minute | No music unless asked; a handful of tiny synthesized sounds |
| Real photos of a radio and a TV | Ask the user for cut-out photos, or draw flat stand-ins |
| Third-party app icons (Perplexity, DeepSeek, Grok, Gemini…) | Ask the user for the icons, or redraw them as flat stand-ins marked in the notes |

## 5. What both references share (this creator's system)

These two videos are one channel's house style. A job from this channel should follow these patterns:

1. **Palette = the product's brand colour.** Claude → blue paper with orange accents; ChatGPT → mint and green. A future "Gemini" or "Cursor" video would take that brand's colour.
2. **Two takeover surfaces:** a light one (grid paper / mint-white) and a saturated one (blue paper / deep green). They alternate by idea.
3. **Same intro structure:**
   - a kinetic or motion hook (0:00–0:08)
   - the myth or claim (0:08–0:30)
   - the "Bugungi videoda" list or promise
   - the speaker's name lower third + company site
   - credentials as big numbers behind the head
   - facts as numbers and logos
   - a closing list of what the video covers
4. **Big numbers behind the head** using a person matte, in both videos ("Koʻpchilik", "7 yil", "3X/4X").
5. **Rebuilt UIs with a cursor** for every on-screen action (YouTube, Google, the app itself).
6. **Words arrive one at a time on the spoken word**: blur-in for Claude, letter typing for ChatGPT.
7. **Camera is always moving** on takeovers: a drift, a pan across one canvas, or snap zooms.
8. **Three camera angles cut every 5–15 s.** With one camera, use ×1.25 punch-ins on the same words.
9. **About 10–12 beats per minute** in the first minute and a half, then thinner, with long plain stretches for motivational talk.
10. **Quiet music only under the first minute**, plus small effects. Our rule is no music unless asked.

## 6. Workflow notes

- The Gemini transcription (`transcribe_gemini.py … gemini-3.8-flash`) took about 1 min for 3:16 of audio in 7 parallel chunks. The text is clean, including Russian loanwords ("i tak dalee", "zapusk", "skachat").
- Writing a shell loop over windows: zsh doesn't split `$var` into words, so use `while read a b c; do …; done <<EOF` instead of `for w in "a b c"; set -- $w`.
- The side channel (L−R) again isolated the music bed and the effects, because the voice is mono.
