# 1edu.mp4 kit: the look, the motion and the sound, measured

`D:/ai-montage/education/1edu.mp4`, 1920x1080, 30 fps, 22 min 05 s (39 751 frames). Same creator and set as 2edu.mp4, but the
graphics kit is different in places. Where the two disagree this file says so; the user has not said which variant they prefer, so
**ask, or show one still of each, before the first build**. Analysis files: `D:/ai-montage/_work/samref/` (`analyze.py` cuts and
1 fps sheets, `strip.py` frame strips, `audio.py` sound, `measure.py` colours, `words.txt` word-timed transcript).

"Measured" below means read from pixels or samples of the compressed video. "Approx" means judged by eye.

## 1. How 1edu differs from 2edu

| | 2edu.mp4 (SKILL.md §1-§3) | 1edu.mp4 |
|---|---|---|
| Dark page | slate-blue with a faint square grid | near-black, blue-tinted, with **vertical light streaks rising from the bottom edge** (it echoes the slatted wall of the set) |
| Emphasis in text | one word in blue **italic serif** | one phrase in a **heavier weight of the same sans**, often blue; no serif anywhere |
| Annotations | small sans labels with arrows | **handwritten** labels with curved arrows |
| Chapter marker | "Chapter One" italic lower-third + node map | **glowing glass cubes**, one per principle; numbered chips ("#1 ...") for sub-sections and steps |
| Pitch sections | on the dark desk | on a separate **light page** (off-white, big faint grid) |
| Cards | rounded, soft drop shadow | rounded, inside a **glass frame** (a translucent border a few pixels wide), almost no drop shadow |

Everything else (alternating face and takeovers, literal visuals on the word, rebuilt UIs, blur as the transition and as the
"inactive" state) is the same.

## 2. Colours (measured)

| Token | Value | Where |
|---|---|---|
| Dark page, top | `#010109` (near-black, slightly blue) | upper 55 % of every dark page |
| Dark page, bottom | `#1d1e23` to `#292a2f` | bottom edge, between and on the streaks |
| Streaks | irregular vertical light lines 50-90 px apart; brightness about 22/255 at the bottom edge, 10/255 at 65 % height, gone above about 55 % | all dark pages; they stay still while cards move |
| Cube page floor | `#422e1c` warm amber glow at the bottom | chapter cards only |
| Prompt box / dark UI fill | `#1c1d22`; chips `#34353a`; dark glass card `#252426` | rebuilt Claude UI, price card |
| Accent blue | `#5eb7f4` (text), `#3fb1fc` (button) | emphasised caption words, labels of skills, counters, outlines of the active item, CTA |
| Light page | `#f7f5f3`, grid cell 256 px, lines barely visible; a pale-blue halo `#dfe7ec` behind a centred object | the pitch |
| Result page | black, with a blurred copy of the playing reel's colours as ambient light (sampled `#1c1618` left, `#171f26` right) | 19:49-20:53 |
| Red | only: the word "not" in one caption, the strike through the old price, silent gaps in a waveform, the "bad edit" cards, a countdown clock | warnings and removal |
| Amber / gold | only the cubes, and inside the reels being shown (their own palette: `#F2E186`, `#8E4A2B`, `#F6EBE2`, `#15110E`, from the lamp `#FACE7C`) | never as a UI accent |

## 3. Type

- One geometric sans for everything (approx: it looks like Outfit or Urbanist; not identified). Running text is thin, about weight
  300. Emphasis is the same family at 600-700. The reels inside the video use PP Neue Montreal or Urbanist, named on screen at 2:10.
- Handwriting: a thin marker script (approx: Caveat-like), white on dark, blue-grey on light, for annotations only.
- Sizes at 1080p (measured from glyph extents): on-face caption about 52-56 px (ascender to descender 52 px); the big feeling words
  at 7:00 about 130 px; page headers and chips about 30 px (approx); small labels under tiles 18-22 px (approx).
- Captions: one line, centred as a whole, vertical centre at 85-86 % of the frame height (text spans y 900-952); two lines when the
  sentence is long. Words appear in pre-laid-out positions, so the line does not re-centre as it grows. One phrase per line is
  semibold, usually blue. No plate behind the text; the lower part of the picture is darkened and softened a little while a caption
  is up.
- Check that the chosen font has the Uzbek ʻ (U+02BB) before rendering.

## 4. Components

- **Glass card:** the picture with rounded corners inside a slightly larger rounded frame, translucent grey-blue, lighter on its top
  edge. Used for every reel, clip and screenshot on a dark page.
- **Fan of 3** (centre card in front and larger), **carousel row** (centre upright, sides turned and dim), **wall** (many small
  cards at several depths around the head, far ones blurred, slowly drifting).
- **App tile + label**; **skill tile** (dark rounded square, white brain glyph) with the name as a blue label that glows softly.
- **Cube:** glass cube with a bright amber interior, slowly rotating; label under it.
- **Number chip:** small dark tile "#2" + title with the first words bold ("#2 **Graphs and Numbers** Scenes"). Starts in the
  centre, then rides up to become the page header. Step chips show the other step numbers as ghosts at the frame edges.
- **Prompt box:** "✳ What are we **training** today?" above a rounded dark box; attachment chips (icon, name, type line); model
  chip; coral send button. The headline verb changes with the task (training, editing).
- **Chat view:** status line "✳ Collecting the **assets**", growing rows, blue file cards ("Planning document"), a cursor tagged
  "Claude" in coral when the machine acts, a plain white cursor when the user acts.
- **Handwritten note + curved arrow**, **selection box** (thin outline, four corner handles), **zone box** (translucent blue),
  **loupe + hex chip**, **swatch** (hex inside, name and role under it), **name pill**, **checklist row**, **progress row**,
  **folder + counter**, **storyboard timeline**, **multitrack timeline**, **table with a highlighted column**.
- **Caption accent:** hand-drawn blue ellipse around the time phrase.
- **Price card:** dark glass; product name; old price in grey struck through in red; new price big and blue; blue button.

## 5. Motion (frame counts at 30 fps, measured from strips)

| Move | Timing |
|---|---|
| **Blur-push**, face → page (the default transition) | the face blurs and darkens over 4-5 frames while drifting up; the page's content rises from below, blurred, and is sharp 8-12 frames later. 0.6-0.8 s in all [4:58.4-4:59.2] |
| Page → face | the page blurs and lifts over 6-8 frames; the face comes out of blur over 10-14 frames [6:28.6-6:29.5] |
| **White flash** (enter pressed, result revealed, parts merged) | bloom to white 12-14 frames, white 4-7 frames, clear 12-14 frames onto the new scene, which arrives blurred. About ten in the video: 0:02, 1:03, 6:35, 11:19, 11:50, 14:42, 15:21, 15:31, 19:49 |
| Dip to black | once, 0:28.3: 0.5 s out, 0.3 s black, 0.5 s in (end of the roadmap) |
| Hard cut | between face framings (wide ↔ punch-in of about 115-130 %), and for the shortest face inserts |
| Caption word | appears on its spoken word, 3-4 frame fade with a little blur [7:13.0-7:15.2] |
| Caption ellipse | draws in 8-12 frames, starting when its word has landed |
| Caption exit | the whole line blurs and fades in 8-10 frames, 0.2-0.5 s after the sentence ends |
| Big word beside the head | blur-in 5 frames on the word; drifts slightly while held [7:01.1, 7:02.0] |
| Arrow | draws in 0.3-0.4 s, just before its label [2:08.0-2:08.4] |
| Handwriting | writes on left to right in 0.4-0.6 s [2:09.1-2:09.6] |
| Letter scramble (label → real name) | 0.5-0.7 s, letters land in random order [2:10.5-2:11.2] |
| Select → fly → land | box snaps on; 0.5 s flight with motion blur; restyles on landing [3:01.8-3:02.3] |
| Pop (tile, card by the head) | scale from about 80 % with blur, 6-8 frames, no visible overshoot; rows stagger 3-5 frames |
| Negation crumble | grey over about 10 frames, particles over about 15 |
| Chapter card | 3.5-4 s: travel between cubes about 1 s, scramble, hold |
| Number chip | centre about 1 s, then 0.4 s rise to the header as the content comes up |
| Holds | a finished page holds with a slow push-in (a few percent) for up to 8 s [6:20-6:28]; nothing is ever fully frozen |
| Typing | at the pace of the voice, never faster than he reads |
| Counters | 2-3 s to the final value |
| Inserted clip | pops forward and plays 3-5 s with its own sound |

Pace: 518 frame jumps in the analysis collapse to **249 separate visual events, one every 5.3 s** on average. The bare (or lightly
captioned) face is **about 17 % of the running time** (56 runs, median 3.2 s, longest 15.5 s); stretches without a clean face have
a median of 10.5 s and one of 101 s (the result playing plus the pages before it). Shots where the face has a wall of cards or
other large overlays count as "not clean face" in this number, so the speaker is visible for more than 17 %.

## 6. Sound (measured; I could not listen, only read levels and spectrograms)

- Voice: centred (L/R correlation 0.987), mid RMS -20.9 dBFS, peak -1.4 dBFS, median level while talking about -24 dBFS.
- **Almost every transition has a stereo whoosh.** Of 249 visual events, 190 (76 %) coincide with a burst in the side (L minus R)
  channel more than 10 dB above the local level. In the spectrogram these are broadband swells about 1 s long that rise into the
  change and peak on it. Peaks sit around -26 dBFS in the side channel, the two loudest (-20 dBFS) on the white flashes at 6:35 and
  14:42. That is roughly 2 dB under the voice's median and well under its peaks.
- **A quiet stereo bed runs under the first eight minutes** (chapter 1 and the first pitch): the side channel never drops below
  about -52 dBFS there, with steady low-frequency content around -45 dB. From 8:00 to the end the side channel falls to -65 to
  -69 dB between effects, so the bed is gone or mono there. I could not tell from the data whether it is music or ambience.
- Not classified: clicks, typing and pops (there are about 930 high-frequency onsets in the centre channel, but most of them are
  consonants). The speaker says at 19:15 that in his workflow sound design is done last, from a table of time, what happens on
  screen, the effect and its level.

For our renders: a soft whoosh on every page change and flash, panned wide, peaking about 25 dB under the voice's peak; keep the
workspace rule that the voice is never ducked.
