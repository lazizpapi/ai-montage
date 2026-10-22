# What the Claude reference video taught us

Reference: `28_daqiqada_Claude'ni_PRO_darajada_oʻrganasiz_online_video_cutter.mp4` (1280×720, 25 fps, 2:30.6). It is a finished edit from someone else's channel. It is a reference only: never crop graphics out of it.

The full analysis is in `_work/claude28/`:
- `reference_breakdown.md`: style sheet, 31-beat map, habits
- `scenario.md`: 30-beat remake plan anchored on Uzbek words
- `transcript_ref.txt` / `.json`: word timings
- `ref_sheets/`, `ref_strips/`, `ref_full/`: the frames the measurements came from

## 1. The look

| Element | Spec |
|---|---|
| Takeover surfaces | Photographic **blue crumpled paper** (mid `#67a4d8`, folds `#4388c7`→`#7ab2e2`) and **white grid paper** (`#ffffff` + `#e5e5e5` 1 px lines, cell = 6.75 % of frame width) |
| Type | Gilroy-like geometric sans with a single-storey "a". Google stand-in: **Urbanist**. ExtraBold/Black for statements and numbers, Bold Italic for terms and questions. Sentence case, tight tracking |
| Colours | Type blue `#178fcc` on white; white `#ffffff` on paper; icons off-white `#eeeeee`; chat bubble `#1b90ce`; Claude orange `#d16952` (brand `#d97757`) |
| Icons | Flat white glyphs on paper (person, group, blueprint); thin blue line icons on grid (buildings); white "Project" folder cards |
| Frames | Cards, number tiles and phones get a **paper-texture border**, with white inside, rounded corners and a faint shadow |
| Lower third | Full-width paper strip on the bottom 15 %, white text left-aligned at 13 %, Claude starburst at the end |
| Sizes (% of frame height) | Hero words 13–15 %, full-screen statements 9–11 %, side text 5–6 %, lower third 6 %, chat bubble 3 % |

## 2. The motion (measured at 25 fps)

- **Word in:** opacity 0→1, blur about 12 px→0 and scale 1.04→1 over 0.12–0.3 s, one word per spoken word. Long captions wipe left→right with a soft blurred edge in about 0.6 s.
- **Icon pop:** scale 0→1.1→1 in 0.2 s (5 frames), with a tiny white spark dot.
- **Group re-centres** when a new item pops in (0.2 s ease-out).
- **The camera never stops** on a takeover: a slow drift or push of about 2–4 % of frame width per second. Between ideas it pans or tilts **across one wide canvas** (0.4–0.6 s, ease-in-out, motion blur).
- **Counters roll fast:** 0.3–1 s ($3→$10→$30 mlrd; 11→23→30 mln+).
- **Chat bubble:** grows from its tail in about 4 frames; the next bubble pushes the stack.
- **Card:** slides up 0.35 s with overshoot while the footage behind **blurs** (about 0.3 s); a number tile drops in above it.
- **Exits:** the panel drops off the bottom (0.5 s ease-in), a whip push sideways (0.7 s, motion blur), or a hard cut.
- **Kinetic intro:** huge white words layered **behind the speaker's head**. This needs a person matte (segmentation).

## 3. The habits

- About **12 beats per minute**: one every ~5 s, densest in minute 1.
- About **39 %** of runtime is full-screen takeovers, and about **25 %** is the plain speaker.
- Every number, every "Claude", every question, every key term and every product mention gets a beat. Filler and connective sentences get nothing.
- Reveals start 0–0.3 s before the stressed word. Single-word takeovers ("hammasiga", "sabab") cut exactly on the word.
- Three camera angles (front, side, close-up) change the shot every 5–15 s. With one camera, imitate this with ×1.25 punch-in cuts.
- Side graphics never cover the face; only full takeovers replace the shot.
- Sound: a quiet stereo music bed under the first minute only (side about −31 dBFS, swelling to −25 dBFS on the Claude title card). No separable sound effects.

## 4. Where this differs from our house rules

| Reference does | We do (standing rules) |
|---|---|
| Soft glow behind the Claude logo on the dark card; glowing red line | Flat, with a soft shadow; no glow |
| Music bed under the intro | No music unless asked; only a few tiny synthesized sounds |
| Real stock photo (hands holding a laptop) | Ask the user for a photo, or draw a flat stand-in |
| Screen recordings of real apps | The user's own recordings or screenshots, or crisp vector rebuilds; never crop the reference |

## 5. Workflow lessons (tools)

- **Transcription:** local faster-whisper fails on long Uzbek audio. `small` looped after 1:35 and stopped at 1:54. `medium` with `language="uz"` printed Georgian-script garbage.
- **Use Gemini instead:** `_work/<job>/transcribe_gemini.py AUDIO16K.wav OUT.txt gemini-3.8-flash`.
  - The key is read from `.env` (`GEMINI-API-KEY=` or `GEMINI_API_KEY=`) and never printed.
  - It cuts the audio into ~30 s chunks at quiet points, sends them in parallel, and asks for JSON word timings in seconds.
  - 2:30 of audio takes about 46 s. Times matched Whisper and the frames to within about 0.2 s, and the Uzbek spelling is clean.
  - `gemini-3.5-transcribe` gives clean text but no timestamps and no JSON mode. `gemini-3.1-pro-preview` timed out (more than 5 min per chunk).
- **Reading a reference:**
  1. `analyze_ref.py`: 2 fps frame difference plus 4×4 contact sheets. Spikes above about 40 are cuts or graphic entrances.
  2. `strip.py NAME T0 T1`: every frame of a window, labelled, for measuring durations and overshoot.
  3. Sample colours from `ref_full/` stills with a median over a masked region.
- **Finding music and effects:** the voice is mono, so the **side channel (L−R)** isolates added stereo sound. Windows where side RMS is above −45 dBFS show where music or effects play, and how loud they are.
