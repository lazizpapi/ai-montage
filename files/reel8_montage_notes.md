# Reel 8 (clusag reel 1 of 8): montage notes

**Topic:** your 10th message to Claude costs 11× the first, because Claude re-reads the whole thread each time. The biggest mistake is stacking corrections as new messages. Instead, edit the message (the ✎ button) and resend, and Claude saves its tokens. He speaks no CTA; v2 adds a silent one after his last word.

This is the first reel cut from a YouTube talk rather than shot for Reels: the 11-min `sources/claude-usage/clusag.mp4` ("Claude limit, 8 lifehacks"), split into 8 reels by `files/clusag_reels_plan.md`. The kit is reel7's renderer.

## Output (v2, delivered under the same names)

| File | Contents |
|---|---|
| `output/REELS/reel8_montage.mp4` | voice + 53 synthesized sounds |
| `output/REELS/reel8_montage_no-sfx.mp4` | voice only (silent CTA) |

**Specs:** 1080×1920, 29.97 fps, **52.65 s (1578 frames: his 1503 + a 2.5 s silent CTA)**, H.264 CRF 16 bt709, AAC 48 kHz stereo. There's no music: the user adds it.

## v2.1 (2026-11-04): re-cut so no word is clipped

- **Found while cutting reel9:** the v1 cut's pause joints were placed on MMS word times, which drift by up to 0.25 s. Three joints cut through speech (−8 to −16 dB at the cut):
  - the tail of "oʻzgartir" (31.2 s)
  - the end of "bermaymiz" (43.81 s)
  - the start of "qayta" (46.08 s)
  All three sat under takeovers, so no jump showed, but the words were clipped by up to 0.17 s.
- **`cut.py` now cuts only inside real silence** (see `files/reel9_montage_notes.md`). r1 became **3 runs, 1525 frames (50.88 s)**: the two joints at 43.8 and 46.1 s are gone (those pauses stay) and section 2 ends 7 frames later.
- **`render.py` maps its v1-cut timeline onto the new cut** (`old_to_new`, through his source frames; `r1_cuts_v1.json` kept), with a new matte and transcript.
  - Frames: **1600 (53.39 s with the CTA)**.
  - The v1-cut files are kept as `r1_v1.mp4`, `r1_voice_v1.wav`, `r1_transcript_v1.txt`, `matte_v1/` and `head_v1.json`, which `render_v1.py` now points at.

## v2 (2026-11-04): the user's feedback on v1, and what changed

- **"The text here is basically on my lips. It should be dropping … to the bottom of my chin, or … the same height as my shoulders."**
  - On his full shots the caption and the slam now sit at `full_cap_y` = hair top + 1.62 × head width (per shot): y ≈ 1047 on the 5.67 s shot and ≈ 1175 on the closer 16.68 s shot.
  - The serif line is 22 px under that, the yellow word 166 px under it.
- **"The meanings and stuff are kind of giving me a slow vibe … take as much time as possible and make it the better one."** The full table is in `_work/reel8/motion_scenario.md`.
  - **Pacing:** 17 segments instead of 12, a beat every ~3 s (v1 held one card for 5–7.6 s), two pushes, punches (a 3 % scale bump) on the stressed words, and a slow 3 % push-in on every card while its layout holds.
  - **Real words everywhere:** ten real messages in the hook, Claude's replies as text, a button preview instead of grey skeleton bars.
  - **Tokens as coins**, the clusag1 move the user called "insane":
    - 1 coin vs 11 dropping on a stack in the hook
    - each re-read message throwing a coin into the token pill
    - coins leaving the limit meter, and coming back on "tejab"
    - three coins per stacked correction
  - **One running story:**
    - "Tugmani koʻk qil" → Claude makes a green "Send" button ("Rang xato", "Matn ham xato")
    - → "Yoʻq, koʻk qil dedim!" + his four lines pile up
    - → Edit rewrites the first message ("Tugmani koʻk qil, matni oʻzgarmasin")
    - → the pile flies off, the button turns blue "Yuborish" ✓, 21 400 → 3 200 tokens, "−85% token"
  - The pencil gets its own white beat: a big orange badge with an "Edit" tooltip. The click beat is the same card zoomed ×1.32 in the split.
- **"At the end we have to have the CTA … not going to be transcribed … the YouTube icon is going to pop up, and then a little drawing and writing: 'Toloq video uchun comment +'."**
  - 2.5 s on the plate after his last word: the user's YouTube logo (`logos/youtube.png`) pops with drawn marker sparks; "Toʻliq video uchun" word by word; "*comment*" + a red "+" disc; a marker arrow drawn to Instagram's comment button; an orange scribble round the "+".
  - It's silent apart from 4 small sounds.
  - "Toloq" was fixed to "Toʻliq"; the rest is verbatim ("comment", not "komment").
- **Fixes found in the previews:**
  - A takeover's backdrop was made from its own card while the card faded in, so two cuts opened on a black frame. The backdrop now always comes from the finished card, and cards fade from 40 % instead of 0.
  - The read beam moved linearly, so the first coin isn't late.
  - The CTA's "+" touched "comment".
- **v1** is `render_v1.py` (the timeline below is v1's).

## Brief and decisions (2026-11-04)

- **The brief:** "is it possible to make something from this content … turn it into Reels … divide it with my montaging style of Reels". I proposed 8 reels (one per lifehack, plus 2 optional extras) and the user answered "Yes, build reel 1". The defaults below stand.
- **Ending:** no CTA is spoken in the talk, so the reel ends on his payoff line over a series strip ("8 ta lifehack · 1/8", tile 2 pulsing, "Keyingisi: Yangi chat →"). There's no Instagram chip and no extra silent end card.
- **My wording** (not his): "10-xabaringiz / 11× qimmat", "Har bir xabar narxi", the thread's messages ("Menga landing sahifa qil", "Endi tugmani koʻk qil", "Login sahifasini tuzat", "Yoʻq, bunday emas, qaytadan qil", "Faqat 2-faylni oʻzgartir"), "Foydalanish limiti", "Limit tugadi", "Tejaldi", "Eng zoʻr / yechim", "Yangi xabarlar", the token numbers (5 200, 1 800 → 21 400, 3 200) and the limit percentages (72 → 4 → 78 %). claude.ai's Cancel / Save buttons stay in English.
- **His four corrections** ("Yoʻq, men uni qil demadim, buni qil." …) are typed into the bubbles word by word on his voice, with no caption under them.

## Source: the pre-cut (`_work/clreels/cut.py`)

- **What it does:**
  - For each planned window of `clusag.mp4` it keeps the words whose start falls inside (the clusag1–5 MMS word times + each part's offset).
  - It splits a window wherever he pauses longer than 0.40 s, and keeps each run from 0.10 s before its first word to 0.14 s after its last (never more than half the pause).
  - Runs are frame-quantised; the audio is cut on the same frame boundaries with 6 ms fades.
  - Run edges snap onto his own jump cuts when they land 1–6 frames away, or a 1-frame flash of the other shot is left.
- **Video:** a full-height strip x 945–2835 of the 4K frame (1890×2160), scaled ×0.889 to **1680×1920**. It's wider than 9:16 so the renderer can frame his head per shot.
- **Writes** `sources/REELS/clusag/r<n>.mp4`, `r<n>_voice.wav` (the voice used for the final mux), `r<n>_transcript.txt` (remapped) and `r<n>_cuts.json` (runs, joints, `shot_starts`).
- **Speed:** ~1 min per reel alone, ~3.5 min alongside a matte. `verify.py <n>` checks the frame count and that every run starts on its planned source frame (Y MAD against N−1 / N / N+1).
- **All 8 are cut:**

  | Reel | Length (s) |
  |---|---|
  | r1 | 50.88 (v1 cut: 50.15) |
  | r2 | 46.88 |
  | r3 | 43.21 |
  | r4 | 42.91 |
  | r5 | 56.29 |
  | r6 | 36.34 |
  | r7 | 55.46 |
  | r8 | 37.34 |

  (after the silence-safe re-cut, v2.1)

- **r1:** 5 runs. The shots start at frames 170 / 500 / 753 / 935 / 1313 / 1381 / 1420 (his jump cuts at 170, 753, 1420; our joints at 500, 935, 1313, 1381).

## Framing a landscape talk in a vertical reel

- **Head per shot:**
  - The matte (`prep.py matte`, RVM over the 1680 strip, 1086 s) gives the hair top and head cx per frame.
  - `render.py` takes per-shot medians: shots = `shot_starts` ∪ joints.
  - It also measures each shot's head width from the matte, 230 rows under the hair top. His own jump cuts change the zoom: 555–560 px before 16.7 s, 618–632 px after.
- **Split:** the strip is scaled per shot so his head is `HEAD_W` = 455 px wide (scale 0.72–0.82, matching the head size of the reels shot for Instagram). It's centred on the head, with the hair top at `HAIR_Y` 1092 under the caption. The head pops out of the window through the matte as in reels 1–7.
- **Full shot:** the 1080 of the strip centred on the shot's head, at 1:1.
  - His hair is only ~90 px from the top, inside Instagram's top bar, because the 16:9 shot has nothing above his head. Shrinking him would need a fake extension of the wall.
  - It's used for only 3.1 s (the two slam beats).

## Timeline (v1; v2's is in `_work/reel8/motion_scenario.md`)

Constants are at the top of `_work/reel8/render_v1.py`. Cuts at 5.67 / 16.68 / 25.13 / 31.20 / 43.81 / 47.38 are `at_frame()` on the shot starts; the others are `cut()`, 2 frames before the clause. Shot 46.08 is hidden inside take 4.

| Time | Layout | Beat |
|---|---|---|
| 0.00–5.67 | **split (hook)** | "10-xabaringiz" + orange box "*11× qimmat*". claude.ai card "Har bir xabar narxi": ten rows; the bars grow in a wave on "oʻninchi xabar" (row 10 orange); ring + "1×" on "birinchi"; row 10's label rolls to "11×" on "oʻn bir marta", red + glow on "qimmat" |
| 5.67–6.81 | full | "Yoʻq" caption, then "*gap promptda*" + **EMAS** under the chin |
| 6.81–12.63 | take | claude.ai thread (3 exchanges): "Endi tugmani koʻk qil" types and sends on "xabaringizni", the thread scrolls; on "boshida" an orange read line runs down the thread, each message lights as it passes, and the token pill rolls to 5 200 by "chiqadi" ("Oʻqilmoqda…" spinner) |
| 12.63–16.68 | split | limit card "Foydalanish limiti · 5 soatlik sessiya", 72 % segmented meter; ring on "limitingiz"; bites on "tezda / juda / tez" (72 → 48 → 26 → 4 %, green → amber → red, crumbs fly off, the card shakes); red **Limit tugadi** stamp on "ketib" |
| 16.68–18.60 | full | caption "Koʻpchilik qiladigan", then "*eng katta*" + **XATO** |
| 18.60–25.13 | split | Claude's answer streams; a line goes red with a wavy underline + ✗ on each "xato"; "Yoʻq, bunday emas, qaytadan qil" types on "qaytadan toʻgʻrilab", sends on "xabar" (token pill 5 200 → 7 900), "+1 xabar" chip |
| 25.13–31.20 | take | his four corrections typed into big bubbles on his voice, each followed by a wrong reply (red line + ✗); the thread scrolls; token pill 1 800 → 21 400 (red from the 3rd), the limit strip 42 → 3 % |
| 31.20–33.08 | white | the edit card, "Eng zoʻr" on its words, orange box "*yechim*" |
| 33.08–40.74 | take (glide) | the card glides up; the cursor comes onto the bubble on "xabarimizni" (copy + ✎ appear), moves to ✎, ring + "Edit" tooltip on "edit", ✎ pulses on "qalamcha", click on "bosish"; the bubble opens into the edit box (Cancel / Save), the reply dims; the old text is selected on "oʻzgartirib" and deleted, "Faqat 2-faylni oʻzgartir" types on "tahrirlab"; Save on "joʻnatish"; the box closes into the bubble, "‹ 2 / 2 ›", the reply regenerates clean, "✓ Toʻgʻri" |
| 40.74–43.81 | split | compare card: left "Yangi xabarlar": five real-text bubbles stack on "koʻproq prompt", "21 400 token" + long red bar, ✗ + dim on "bermaymiz"; right "Edit": a dashed slot |
| 43.81–47.38 | take | the right column fills: "Bu faylni oʻzgartir" bubble on "promptni", ✎ pulse + it becomes "2-faylni oʻzgartir" on "tahrirlab", "‹ 2 / 2 ›" on "qayta", "3 200 token" short green bar + ✓ on "beramiz" |
| 47.38–50.15 | split (end) | the limit card at 4 % with the series strip (8 tiles pop); tile 1 ✓ on "tokenlarini"; tile 2 pulses + "Keyingisi: Yangi chat →" (49.0); the meter refills to 78 % on "tejab", **✓ Tejaldi** stamp on "qoladi" |

Time per layout: take 46 %, split 44 %, full 6 %, white 4 %.

## Layout (px)

- **Split:** window x 78–1002, top 1300; cards centred in y 220–990 (`split_box`); caption 1045.
- **Hook:** title baseline 300, box top 322, card `HOOK_BOX` (138, 480, 804), 494 units tall.
- **Takeovers:** centred on y 900, 900 wide, caption 96 under the card.
- **White:** heading 445, box 472, card at `CH_BOX` top 630.
- **Full shot:** caption 1000, slam serif 1016 + yellow word 1160.

## Build

- **`render.py`** was assembled once (head + reel7 kit lines + body) and is self-contained.
  - From reel7: helpers, type, captions, card frame + beam, widgets, cursor, backdrop, accent box, claude.ai bits, send / plus buttons.
  - From reel6 (rewritten): `stamp` (+ an ✗ icon) and `seg_bar`.
  - New: per-shot framing (`SHOT_STATS`, `split_geom`, a `draw_full` offset); `token_pill`, `coin`, `x_badge`, `wavy`, `pencil`, `copy_icon`, `bubble`, `reply`, `composer`; `draw_thread` (items arrive eased, the view keeps the newest at the bottom, a read line lights items); `card_hook`, `card_thread`, `card_lim` (+ `crumbs`, `bite_shake`), `card_wrong`, `card_chain` (bubbles typed on his word times), `card_edit` (+ `edit_cursor`), `card_cmp`, `card_end`; `draw_slam`.
- **Words:** no Gemini or whisper; the clusag1 MMS times remapped by `cut.py`.
- **Sounds:** reel7's `sfx.py` unchanged; 45 sounds (the first pass had 53, then I removed the stacked ones and minor ticks), peak −25 dB.
- **Render:** three chunks in parallel (`full OUT f0 f1`), joined with concat `-c copy`.

## Checks (v2)

- **Both files:** 1578 frames, 52.65 s, 1080×1920, 29.97 fps, bt709 tags (re-tagged losslessly with `h264_metadata`), AAC 48 kHz stereo 256k.
- **Peaks:** the voice alone −1.4 dB, with the sounds −1.3 dB.
- **Mux:** the voice is the pre-cut's `r1_voice.wav`, padded with silence under the CTA (`apad=whole_dur`), mixed `amix duration=first`, no `-shortest`.
- **Render:** 4 chunks of ~395 frames in parallel (~35 min; the coin and push frames are the heavy ones). Joined with concat `-c copy`. `full` holds his last frame for the CTA frames.
- **Seams:** frames 394/395, 789/790, 1184/1185 and the CTA cut 1502/1503 match a fresh render of the same frame (mean |Δ| 1.0–1.8, lowest at N every time).
- v1 (50.15 s, 1503 frames) passed the same checks.
- **The pre-cut:** `verify.py 1`: every run starts on its planned source frame.
- Checked on stills and contact sheets (`prev/key_moments.jpg`, `prev/final_sheet.jpg`), not watched in real time.

## Lessons

- **Re-cutting a YouTube talk works:** he already speaks at reel pace, so tightening pauses saves only 1–2 s per reel. The value is in the reorder (hook first) and the per-shot framing.
- **His own zoom cuts change the head size by 12 %:** scale the split per shot from the matte, or the window jumps.
- **Snap run edges to his jump cuts**, or a run that starts one frame early flashes the other shot.
- **Text inside a morphing box must travel with it** (bubble → edit box): drawn at the box's final position, it was clipped on the left.
- **Put the "next" line early:** on the last word it was on screen for 0.2 s.
- **What "slow vibe" meant (v1 → v2):**
  - one card held for 5–7 s
  - grey skeleton bars where words should be
  - generic UI with no story
  - The fix is a beat every ~3 s, real words, coins for tokens, and one example carried from the hook to the payoff.
- **On a landscape talk the full-shot caption goes by the shot:** his head sits lower and bigger after a zoom cut, so a fixed y lands on his lips.
