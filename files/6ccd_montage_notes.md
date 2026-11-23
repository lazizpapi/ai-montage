# 6 (Claude Code course, `sourses/caludec/`): the environment is handy but often not needed; "This computer"; one folder for the code (2026-11-23)

**Brief:** clip 6 of the Claude Code course, one of four clip sessions (2ccd, 3ccd, 4ccd, 6ccd) run in parallel by a master session
with the `clusag-styling` skill; full renders through `_work/ccd_queue.py`. The plan (`_work/6ccd/motion_scenario.md`) went out
with five questions and defaults; the answer was "ye", then, relayed verbatim by the master: *"Yes, all in clip 5's style"*
(all defaults; default 3, clip 5's improved drawing and motion, is what they chose, and clips 2–4 switched to it too). While building, the skill was updated to make clip 5's
drawing and motion craft the default for every clip ("everything has to be better … not like AI slop type"), so two scenes were
redrawn from the plan: the "koʻp holatda" grid of icon tiles became a fanned deck of app windows, and the Ilova / Agent / Istalgan
cards became code sheets with real code that lift off the screen and slide into the folder.

**Files:** source `sourses/caludec/6.mp4` (3840×2160, 29.97 fps, h264, **898 frames, 29.96 s**, voice peak **−5.5 dB**, mean
−23.6, colour tags unset). The same room as clip 1 (grey quarter-zip, the Claude-mark monitor left, poster and lamp right, laptop
low right). **One jump cut, 12.78** (frame 383; scdet 1.45, head and hand jump on the before/after stills), between "hozircha" and
"beginner". Head + sway x ≈ 1450–2500, top y ≈ 160, chin ≈ 1080; his right hand comes up to x ≈ 3150 at 12–16 s.
Pauses (RMS, 50 ms): 2.90–3.15, 6.65–6.95, 11.25–11.55, 16.70–16.90, 20.55–20.70, 22.85–23.10.

Pipeline `_work/6ccd/`: `render.py` (assembled from `_parts/head.py` + `_parts/helpers.py` (1ccd's helpers) + `_parts/scenes.py`;
edit the parts and `cat` them, or edit `render.py` itself from now on), **`c5_render.py`** (a read-only snapshot of
`_work/5ccd/render.py` v2, md5 `bb03ad08…`, imported as `c5` for clip 5's pieces: `folder2`, `picker`, `paper`, `shadow2`,
`spring`, `reveal`, `your_cursor`, `app_icon`, `drift`, `world`), `sfx.py`, `deliver.py`, `make_text.py` → `text.json` →
`align_mms.py` → `transcript.txt`, `whisper_segments.py` / `whisper_prompted.py` / `whisper_lang.py` / `whisper_slow.py`,
`cutpairs.py`, `motion_scenario.md`. `render.py strip NAME t0 t1 n` reads a move frame by frame.

## Transcript

whisper large-v3 twice + ru / tr / kk + the 0.8× slowed audio (uz with and without a prompt, ru), all through `_work/cld_heavy.py`;
corrected by hand; MMS_FA. MMS agrees with every pause; "beginner" starts at 12.86, right after the cut.

> Shuning uchun environment sizga shunaqa qulayligi bor. Lekin judayam koʻp holatda sizga environment unchalik kerak emas.
> Buni toʻgʻri ishlatmaganda foydasi judayam kamroq. Agar toʻgʻri ishlata bilsangiz, albatta foydasi tegadi. Va biz hozircha |
> beginner level'da This computer'ni bosib, yaʼni oʻzimizning kompyuterimizda ishlatganimiz qulay. Undan keyingisi, biz bitta
> papka tanlashimiz kerak. Yaʼni bizning kompyuterimizda kodlar yozilyapti, oʻsha ilovaning kodimi, agentning kodini yozasizmi,
> nimaning kodini yozasizmi, oʻsha kodlar qanaqadir bitta papkada saqlanishi kerak.

Unsure: **"Buni toʻgʻri ishlatmaganda"** (6.3–7.6; whisper "buni dorsin etkende", slowed "toğur siletkende", kk "тұрсын еткенде",
ru "правильно"; read from the contrast with the next sentence) — it gives the first meter its label **Notoʻgʻri**;
**"tanlashimiz kerak"** (19.7; "talajimiza kerey", kk "талайшымызды керек") — not on screen as text; "koʻp holatda" (4.0); a
syllable before the cut (12.55, "ot / od"), dropped. Clip 6 finishes clip 5's unfinished last sentence ("Va qachonki siz mana bu
yoqdan…").

## Look

The clusag look on `_work/clusag_kit`, **drawn and moved with clip 5's craft** (`skills/clusag-styling/SKILL.md` §6 "Drawing and
motion craft", the default since 2026-11-23): layered objects, warm two-part shadows with lift, critically damped springs (no
overshoot), `reveal` text, things out of / into things, a slow drift on held pages.
- **Opens on clip 5's held last page, pixel for pixel**: `world0(t=0)` equals `c5.world(c5's last frame)` exactly (max diff 0) and
  clip 5's rendered last frame to within encoding noise (mean 1.4). The folder, ✓, Saqlandi and your cursor are redrawn with
  clip 5 v2's own formulas so they can then move; the drift carries on at clip 5's rate.
- A **fanned deck of five app windows** (a site, a chat, a table, a dashboard, a form; wireframes, turned −7° … +5°, overlapping,
  floating 4 px) for "koʻp holatda", each with an empty dashed **Local** slot in its title bar, all ✓ on "kerak emas".
- **"Foydasi"**: a paper card with the Local picker in its header and two **segmented meters** (10 segments): Notoʻgʻri lights two
  and stops (+ "Kam"), Toʻgʻri fills in a wave and turns green ✓.
- F1: clip 5's dark **Local ▾** picker opens a rebuilt menu (**This computer** with a laptop, a dim **Cloud** with a drawn cloud);
  your cursor clicks This computer, an orange ✓; "= Oʻz kompyuterimiz"; ✓ Qulay. No screenshot of the real menu exists.
- B1: a two-step strip (1 This computer ✓ → 2 Papka); a **manila folder** (clip 5's `folder2` in a neutral tan, so it isn't the
  environment) drops out of step 2 into a dashed slot; a computer (1.1cc's monitor) with Claude Code's dark window where
  **real code types itself** behind Claude's orange cursor (`<h1>Salom!</h1>`, `<button>Boshlash</button>`,
  `agent = Agent("Yordamchi")`, `agent.run("Vazifa")`, `# istalgan kod`, `print("Tayyor")`); each pair of lines lights and lifts off
  the screen as a **code sheet** (Ilova / Agent / Istalgan) on its word; the three sheets slide into the folder (drawn behind its
  front plate, clipped to its inside), "</> 3", the flap closes, ✓, **Bitta papkada**, a dotted orange arrow computer → folder.
- ≈ **84 % B-roll** (25.0 of 30.0 s). Flat colours; the only non-Claude colours are the syntax on dark and the manila folder.

## Timeline

| Time | Word | What happens |
|---|---|---|
| 0.00–12.78 | B0 | **clip 5's last page** (no window-in): your cursor glides off the folder on "Shuning uchun" (0.32–0.95); the Local tag rings on "environment" (0.90); green **👍 Qulay** above the folder on "qulayligi" (2.18). On "Lekin" (3.16–3.96) Qulay, ✓ and Saqlandi leave and the folder glides left and shrinks (1560 → 1000 px wide); grey **Koʻp holatda** (4.00); five app windows drop in fanned (4.06, 0.11 s apart); an empty dashed Local slot on each on "environment" (4.96); all five ✓ on "kerak emas" (5.86), the folder dims, grey **Unchalik kerak emas** under it. On "Buni" (6.34) the deck sinks away and the **Foydasi** card lands (6.45) with the Local picker; row **Notoʻgʻri** on "toʻgʻri ishlatmaganda" (6.88), serif **Foydasi** on "foydasi" (7.58), two segments light on "judayam kamroq" (8.05 / 8.30) and it stops, **Kam** (8.39); row **Toʻgʻri** on "toʻgʻri ishlata" (9.28), ten segments light on "foydasi tegadi" (10.42–11.02), green ✓, the folder's tag and the card's picker ring (11.04); window-out 12.23–12.78 onto the cut |
| 12.78–17.70 | F1 | card left of his head: level glyph + **Beginner** (12.80); the card grows, the **Local ▾** picker on "This computer" (14.17), its menu opens (14.36), your cursor clicks **This computer** on "bosib" (14.91), orange ✓; the card grows, orange **=** on "yaʼni" (15.29), **Oʻz kompyuterimiz** (15.49); green **✓ Qulay** on "qulay" (17.44) |
| 17.70–end | B1 | window-in 17.70–18.48. Step **1 This computer** ✓ (18.06); step **2** dashed "?" lights with a running dotted line (18.29); a dashed folder slot "?" on "bitta" (18.94); step 2 fills **Papka** on "papka" (19.36); your cursor clicks it on "tanlashimiz" (19.68) and the manila folder drops out of it into the slot (19.72–20.30); it glides right on "Yaʼni" (20.76–21.50) as the computer lands left on "kompyuterimizda" (21.24); the code types on "kodlar yozilyapti" (21.66–22.86); sheets **Ilova** (23.40), **Agent** (24.82), **Istalgan** (25.98) lift off the screen; they lift on "kodlar" (27.80) and slide into the folder (27.96 / 28.10 / 28.24, 0.62 s each), "</> 1 → 3", ring on "papkada" (28.74); the flap closes on "saqlanishi" (29.16); ✓ on the folder and on step 2, **Bitta papkada**, the dotted arrow computer → folder (29.30). **Held to the last frame** |

## Defaults (sent with the plan; the answer was "ye")

1. Names: `_work/6ccd/`, `output/claude-code/6_montage.mp4` + `6_montage_no-sfx.mp4` + `6_sfx_only.wav`.
2. Opens on clip 5's held page, drawn by clip 5's own code from a snapshot; re-checked against clip 5 v2 before the render.
3. Clip 5's drawing and motion craft for the whole clip (it then became the skill's default anyway).
4. The environment menu rebuilt: **Local ▾ → This computer (laptop, clicked) · Cloud (dim)**; no screenshot.
5. Meter labels **Notoʻgʻri / Toʻgʻri**; "papka tanlashimiz kerak" shown as clicking a **Papka** step, no "tanlash" text.
6. Nothing invented: no numbers he doesn't say ("</> 3" counts the three sheets drawn; five apps = "koʻp", no count).
7. **My wording on screen:** Qulay · Koʻp holatda · Unchalik kerak emas · Foydasi · Notoʻgʻri · Toʻgʻri · Kam · Beginner ·
   This computer · Cloud · Oʻz kompyuterimiz · Papka · Ilova · Agent · Istalgan · Bitta papkada, and the six lines of code.
8. Held to the end on the folder with the three sheets (clip 7 can open on it: `render.py still 29.93`).

## Sound

32 sounds (`render.SFX`), 1.07 per second, every level 4.5 dB under 1ccd's (`G = -4.5`: this clip's voice peaks at −5.5 dB,
clip 1's at −1.3); `sfx.wav` peaks ≈ −32 dB. swish on the window moves, the folder's glide and the deck leaving, pop on arrivals,
tick on the slots, Kam and the last sheet in, click on This computer and the Papka step, thump on the folder landing and closing,
ding on each ✓ moment. Voice untouched. No enhanced voice for clip 6 exists yet (only clip 1's): `deliver.py` makes
`6_enhanced+sfx.wav` by itself if a `*_6-enhanced*` file appears in `sourses/caludec/`.

## Render and checks

(filled in after the render)

## Feedback

(none yet)
