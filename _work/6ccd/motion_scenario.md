# 6 (Claude Code course, clip 6) — motion scenario

**Brief:** montage `sourses/caludec/6.mp4` in the clusag look (`skills/clusag-styling/SKILL.md`) on `_work/clusag_kit`, pipeline
`_work/6ccd/` (copied from `_work/1ccd/`). Clip 6 finishes clip 5's last, unfinished sentence ("Va qachonki siz mana bu yoqdan…").

## Source

- `sourses/caludec/6.mp4`: 3840×2160, 29.97 fps, h264, **898 frames, 29.96 s**, voice peak **−5.5 dB** (mean −23.6; clip 1 was
  −1.3), the same room as clip 1 (grey quarter-zip, the Claude-mark monitor left, poster + lamp right, laptop low right).
- **One jump cut: 12.78** (scdet 1.45, confirmed on before/after stills: head and hand jump), between "hozircha" and "beginner".
  No other cut (the next-best scores, 0.3, are hand moves). First and last frames clean.
- Head + sway x ≈ 1450–2500, top y ≈ 160, chin ≈ 1080; his right hand comes up to x ≈ 3150 (12–16 s), his left low-left.
- Pauses (RMS, 50 ms): 2.90–3.15, 6.65–6.95, 11.25–11.55, 16.70–16.90, 20.55–20.70, 22.85–23.10.

## Transcript (whisper large-v3 ×2 + ru / tr / kk + 0.8× slowed uz / ru, corrected by hand, MMS_FA → `transcript.txt`)

> Shuning uchun environment sizga shunaqa qulayligi bor. Lekin judayam koʻp holatda sizga environment unchalik kerak emas.
> Buni toʻgʻri ishlatmaganda foydasi judayam kamroq. Agar toʻgʻri ishlata bilsangiz, albatta foydasi tegadi. Va biz hozircha |
> beginner level'da This computer'ni bosib, yaʼni oʻzimizning kompyuterimizda ishlatganimiz qulay. Undan keyingisi, biz bitta
> papka tanlashimiz kerak. Yaʼni bizning kompyuterimizda kodlar yozilyapti, oʻsha ilovaning kodimi, agentning kodini yozasizmi,
> nimaning kodini yozasizmi, oʻsha kodlar qanaqadir bitta papkada saqlanishi kerak.

Unsure: **"Buni toʻgʻri ishlatmaganda"** (6.3–7.6; whisper "buni dorsin etkende", slowed "toğur siletkende", kk "тұрсын еткенде",
ru "правильно": the contrast with the next sentence makes it "used wrongly → little use") — it decides the first bar's label;
**"tanlashimiz kerak"** (19.7; "talajimiza kerey", kk "талайшымызды керек") — "we need to *choose* a folder"; "koʻp holatda"
(4.0; "kogu qoladidi", kk "көп қолады да"); a syllable before the cut (12.55, "ot / od"), dropped. MMS agrees with every pause.

## The look

The clusag look as in 1ccd (Claude's cream page, Source Serif 4 + Inter, Claude orange the only accent, green ✓, no glow or
gradient). **Clip 6 opens on clip 5's held page**, so it reuses clip 5's pieces (`_work/5ccd/render.py`, read only, a snapshot copy
in `_work/6ccd/c5_render.py`): the layered orange folder with the app's label and the dark **Local** picker as its tag, the warm
two-part shadows, spring settles and the slow drift (clip 5 is trying "better drawing and motion" at your request). The face card
and the second page use the same pieces. ≈ **84 % B-roll** (25.0 of 30.0 s).

## Timeline

F = his face with one card · B = full page (window-in 0.78 s, window-out 0.55 s ending on his jump cut)

| Time | His words | On screen |
|---|---|---|
| **B0** 0.00–12.78 | (no window-in: the clip opens on clip 5's last frame) | |
| 0.0–3.1 | "Shuning uchun environment sizga shunaqa qulayligi bor." | **clip 5's held page, pixel for pixel**: the folder (app label + Local tag), ✓, **Saqlandi**, your cursor on it. Your cursor glides away on "Shuning uchun" (0.32); the Local tag rings on "environment" (0.90); a green **👍 Qulay** pill pops above the folder on "qulayligi" (2.22), ding |
| 3.1–6.3 | "Lekin judayam koʻp holatda sizga environment unchalik kerak emas." | on "Lekin" (3.16) Qulay and Saqlandi leave, the folder glides left and shrinks; grey **"Koʻp holatda"** + six small task cards land in a 3 × 2 grid on the right on "koʻp holatda" (4.04, a wave), each with an empty dashed slot where the Local tag would go (on "environment" 5.00); on "kerak emas" (5.83) all six tick ✓ anyway, the folder dims, a grey **"Unchalik kerak emas"** pill |
| 6.3–11.5 | "Buni toʻgʻri ishlatmaganda foydasi judayam kamroq. Agar toʻgʻri ishlata bilsangiz, albatta foydasi tegadi." | the grid sinks away (6.34), the folder comes back to full; serif **Foydasi** on "foydasi" (7.61); bar 1 **Notoʻgʻri** on "toʻgʻri ishlatmaganda" (6.91) creeps and stops short on "judayam kamroq" (8.05–8.39), a grey **Kam** chip; bar 2 **Toʻgʻri** on "toʻgʻri ishlata" (9.31), fills to the end on "foydasi tegadi" (10.45–10.95) and turns green ✓, the folder's Local tag rings |
| 11.6–12.78 | "Va biz hozircha" | held; window-out 12.23–12.78 onto the cut |
| **F1** 12.78–17.70 | "beginner level'da This computer'ni bosib, yaʼni oʻzimizning kompyuterimizda ishlatganimiz qulay." | card left of his head: a level glyph (3 steps, the first orange) + **Beginner** on "beginner" (12.90); clip 5's dark **Local ▾** picker on "This computer" (14.21) opens its menu: **This computer** (laptop) and a dim **Cloud**; your cursor clicks This computer on "bosib" (14.91), ✓ beside it; on "yaʼni oʻzimizning kompyuterimizda" (15.29–15.95) an orange **=** + **Oʻz kompyuterimiz** under it; green **✓ Qulay** on "qulay" (17.49) |
| **B1** 17.70–end | window-in 17.70–18.48 | |
| 18.1–20.6 | "Undan keyingisi, biz bitta papka tanlashimiz kerak." | a two-step strip at the top: **1 This computer** ✓ (18.10) — **2** a dashed "?" that lights orange on "keyingisi" (18.29) and fills **Papka** on "papka" (19.36); a dashed folder-shaped slot on the right on "bitta" (18.98); your cursor clicks step 2 on "tanlashimiz" (19.68) and a folder (clip 5's, in a neutral manila colour so it isn't the environment) drops into the slot |
| 20.8–23.0 | "Yaʼni bizning kompyuterimizda kodlar yozilyapti," | a computer lands left on "kompyuterimizda" (21.28) with Claude Code's dark window on its screen; code lines write themselves behind Claude's orange tagged cursor on "kodlar yozilyapti" (21.92–22.70) |
| 23.1–27.5 | "oʻsha ilovaning kodimi, agentning kodini yozasizmi, nimaning kodini yozasizmi," | a `</>` code file flies off the screen into a card in the middle column on each noun: **Ilova** (clip 5's app mark) on "ilovaning" (23.42), **Agent** (bot) on "agentning" (24.84), **Istalgan** (an orange "?") on "nimaning" (26.00) |
| 27.6–end | "oʻsha kodlar qanaqadir bitta papkada saqlanishi kerak." | the three code files lift on "kodlar" (27.82) and fly into the one folder on "bitta papkada" (28.52–28.80), a count chip on it 1 → 2 → 3; its flap closes on "saqlanishi" (29.16); ✓ on the folder and on step 2, a green **Bitta papkada** pill on "kerak" (29.60). **Held to the last frame** (clip 7 can open on it) |

## Sound

clusag5's / 1ccd's synths, ≈ 1 per second (≈ 32 sounds): swish on the window moves and the big glides, pop on arrivals, tick on
the grid and the steps, click on the menu row and the folder step, thump on the folder landing, ding on each ✓ moment. The voice is
−5.5 dB (4 dB under clip 1), so every sound is 4 dB lower than 1ccd's levels (mix ≈ −29 dB peak). Voice untouched.

## What we need

| Asset | Have | If missing |
|---|---|---|
| Clip 5's folder, Local picker, app mark, shadows, springs | yes (`_work/5ccd/render.py`, read only → a snapshot copy here) | — |
| Claude tile, fonts, Lucide (laptop, bot, folder, monitor, …) | yes (`_work/1ccd/`) | — |
| A screenshot of the app's **environment menu** (where you click "This computer") | no | rebuilt from clip 5's dark Local pill: **This computer** (laptop) + a dim **Cloud** row |

## Defaults (each question's default; a bare "yes" builds with these)

1. Names: `_work/6ccd/`, `output/claude-code/6_montage.mp4` + `6_montage_no-sfx.mp4` + `6_sfx_only.wav`.
2. **Opens on clip 5's held page** (it finishes clip 5's sentence), drawn by clip 5's own code from a snapshot; I compare it with
   clip 5's final last frame before my render and re-copy if clip 5 changed.
3. **Clip 5's improved drawing and motion** (layered objects, warm shadows, springs, drift) for the whole of clip 6, so the two match.
4. The environment menu: **Local ▾ → This computer (laptop, clicked) · Cloud (dim)**, rebuilt (no screenshot).
5. Bar labels **Notoʻgʻri / Toʻgʻri** (from "Buni toʻgʻri ishlatmaganda … Agar toʻgʻri ishlata bilsangiz"); "papka tanlashimiz kerak"
   shown as clicking a **Papka** step, no "tanlash" text.
6. Nothing invented: no numbers he doesn't say (the 3 on the folder counts the three files drawn; six task cards = "koʻp", no count).
7. **My wording on screen:** Qulay · Koʻp holatda · Unchalik kerak emas · Foydasi · Notoʻgʻri · Toʻgʻri · Kam · Beginner ·
   This computer · Cloud · Oʻz kompyuterimiz · Papka · Ilova · Agent · Istalgan · Bitta papkada (most are his words).
8. Held to the end on the folder with the three files (clip 7 can open on it).

## Build

`prep.py` (fonts, Claude tile, Lucide) → `c5_render.py` (snapshot of clip 5) → `render.py` (1ccd's frame code; the clip starts
on the page, `ACTIVE_FROM = 0`) → sheets at full size → `READY` for `_work/ccd_queue.py` → `sfx.py` → delivery (both muxes +
the sfx-only wav, checks) → `files/6ccd_montage_notes.md`, `DOCS_TODO.md`, `DELIVERED`.
