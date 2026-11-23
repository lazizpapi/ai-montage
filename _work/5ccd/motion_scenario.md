# 5 (Claude Code course, clip 5: what the Local environment is) — motion scenario

**Brief (dictated, 2026-11-23):** `/clusag-styling … I want to like maybe drawing and then like animations, a bit improving, not just
changing but improving … @sourses/caludec/5.mp4 try it here`. So: the clusag look on this clip, and a try at **better drawing and
better motion** inside that look. Built straight through with the defaults below ("try it here"); nothing was sent for approval first.

## Source

- `sourses/caludec/5.mp4`: 3840×2160, 29.97 fps, h264, **712 frames, 23.76 s**, voice mean −22.4 dB / peak −6.8 dB (6.4 dB quieter
  than `1.mp4`; it looks already cleaned), colour tags unset.
- The room of lesson 1 (grey quarter-zip, the monitor with the Claude mark on the left, the pop-art poster and the lamp on the right,
  a laptop low right). **No jump cut** (scdet ≤ 0.41 everywhere after frame 0). First and last frames clean; he looks down at the
  laptop at the end, mid-sentence.
- Head x ≈ 1480–2240, top y ≈ 120, chin ≈ 1100; his hands come up wide and low (y > 1200).
- Pauses (RMS, 50 ms): 4.85–5.10, 10.50–10.80, 12.35–12.65, 21.70–21.95, 22.80–23.05.
- Before it, clip 4 ends on "…Cloud, i.e. Anthropic's server"; after it, clip 6 opens "Shuning uchun environment sizga shunaqa
  qulayligi bor…".

## Transcript (whisper large-v3 ×2 + tr / kk / ru / az, also on slowed audio; corrected by hand; MMS_FA → `transcript.txt`)

> Local degan environment oʻzi, buni oʻzi nima foydasi bor? Bu xuddi bir papkaday desayam boʻladi. Misol uchun siz qanaqadir bitta
> app yasayotsiz, va oʻsha app'ni oʻzining papkasi. Va bu papka qanaqa boʻladi: oʻsha app'da nima gaplar ketvotti, qanaqa
> variable'larni siz ishlatvotsiz, qanaqa stilda u sizga gapirishi kerak, oʻshani environment oʻzida saqlab qoladi. Va qachonki siz
> mana bu yoqdan…

Unsure: the last, unfinished sentence (21.96–23.64; whisper "Va qachun gixiz, bana bi odan", az "Və qaçın ki, siz mənə belə də…") —
not on screen; "papkaday desayam" (4.1–5.5) — not on screen. MMS agrees with all five pauses.

## The look, and what is "improved"

The clusag look (Claude's cream page, Source Serif 4 + Inter, Claude orange the only accent, green ✓), ≈ **85 % B-roll**
(20.3 of 23.8 s; one page, held to the end). The try:

| | Before (1ccd and earlier) | Here |
|---|---|---|
| Objects | Lucide line icons in white tiles, skeleton bars | built in layers: a folder with a back plate, an inside, papers and a front flap that tilts open in perspective; paper sheets with real contents; an app assembling inside a window |
| Shadows | one black blur under everything | a tight contact shadow + a wide soft one, warm brown, both spreading as the thing lifts off the page |
| The product | a generic chip | the Claude app's own dark picker ("Local" + laptop + chevron) |
| Eases | fixed ease-out, 0.6 s | critically damped springs: quick off the mark, a long soft settle, no overshoot |
| Scene changes | a sideways push | one continuous camera: a zoom into the folder |
| Entrances | fade + rise | things come **out of** and go **into** other things: the picker becomes the folder's tag, the app's mark its label, the sheets rise out of the folder and slide back in |
| Text | fade | rises from behind its own baseline |
| Holds | frozen | a slow 2 % push-in on the page, a few px of float on the sheets |

## Timeline

| Time | His words | On screen |
|---|---|---|
| **F0** 0.44–3.45 | "Local degan environment oʻzi, buni oʻzi nima foydasi bor?" | card right of his head: the app's dark picker **Local** (0.44), grey **environment** rising beside it (1.08); the card grows, serif **Nima foydasi bor** word by word (2.50 / 2.70 / 3.08), an orange **?** disc wobbles in (3.12) |
| **B** 3.45–end | window-in 3.45–4.23 | |
| 3.6–6.2 | "Bu xuddi bir papkaday desayam boʻladi" | the picker big on the left (3.60), an orange **=** (3.80), the **folder** drops in on "papkaday" (4.06), "=" pulses on "desayam" (5.14); on "boʻladi" the picker flies onto the folder and becomes its **Local** tag (5.50–6.22) |
| 6.5–8.5 | "Misol uchun siz qanaqadir bitta app yasayotsiz" | your cursor ("Siz" tag) comes in (6.50) and **drags out a rectangle** (6.92–7.62); it becomes the app's window on "app" (7.70); the app assembles block by block on "yasayotsiz" (7.90–8.4): nav, picture, heading, lines, cards; your click places the button (8.42) |
| 8.9–10.4 | "va oʻsha app'ni oʻzining papkasi" | the app's mark lifts off the window's tab and flies onto the folder (8.90–9.60): the folder's label **app**; a dotted line app → folder (9.30); the folder lifts a little on "papkasi" (9.81) |
| 10.6–12.3 | "Va bu papka qanaqa boʻladi" | the camera goes to the folder (10.58–11.56), the app fades off; the folder **opens** on "qanaqa" (11.60); three dashed **?** slots above it + **0 / 3** (11.93) |
| 12.7–14.4 | "oʻsha app'da nima gaplar ketvotti" | sheet 1 rises out of the folder (13.20): **Suhbatlar** (13.52), your bubble (13.66), Claude's reply lines (13.86); 1 / 3 |
| 14.6–16.6 | "qanaqa variable'larni siz ishlatvotsiz" | sheet 2 (14.90): **Variable'lar** (15.04), rows `API_KEY` / `DB_URL` / `PORT` = •••••• typed one by one (15.42 / 15.74 / 16.06); 2 / 3 |
| 17.1–19.4 | "qanaqa stilda u sizga gapirishi kerak" | the third "?" lights on "qanaqa" (17.09); sheet 3 (17.90): **Uslub** (18.06), Claude + a speech bubble (18.36), chips Rasmiy · Doʻstona · Qisqa, the selection slides Rasmiy → Doʻstona on "gapirishi" (18.67) and the bubble's lines shorten; 3 / 3 |
| 19.7–21.7 | "oʻshani environment oʻzida saqlab qoladi" | an orange outline round each sheet (19.71); the **Local** tag rings on "environment" (20.25); the sheets slide back into the folder on "saqlab" (20.95 / 21.07 / 21.19), the flap closes on "qoladi" (21.46), paper tops stay visible; green ✓ + 3 / 3 green (21.66) |
| 21.9–end | "Va qachonki siz mana bu yoqdan…" | the folder glides to the middle (21.86–22.76), green **Saqlandi** under it; your cursor comes to it (22.26–23.04), the folder lifts under it (23.04); **held to the last frame** |

## Sound

27 sounds (1.1 per second), all 6.4 dB lower than the series' usual levels (the voice is that much quieter): swish on the window-in,
the two flights, the camera move and the dive; pop on arrivals; thump on the folder landing and closing; clunk as it opens; click
on the tag landing, the button and the style chip; tick on the first block, the slots, each variable row, the outline; ding on
"papkasi" and on ✓.

## What we need

Nothing blocks the build. Optional: a screenshot of the app's real environment picker (the Local / Cloud selector) — the picker
here is drawn from the app's dark colours in `creatives/claude-app-code-button.png`, not from a screenshot.

## Defaults

1. Names: `_work/5ccd/`, `output/claude-code/5_montage.mp4` + `5_montage_no-sfx.mp4` (+ `5_sfx_only.wav`).
2. One page held to the end (no jump cut, and the clip ends mid-sentence); clip 6 can open on its last frame.
3. The unfinished last sentence gets no text: only your cursor coming to the folder.
4. The picker is drawn (dark pill, laptop, "Local", chevron), not a screenshot.
5. Variables: `API_KEY`, `DB_URL`, `PORT`, their values hidden as dots. Styles: Rasmiy · Doʻstona · Qisqa.
6. **My wording on screen:** Suhbatlar · Uslub · Rasmiy · Doʻstona · Qisqa · Saqlandi · Siz · `API_KEY` · `DB_URL` · `PORT`.
   His words as labels: Local · environment · Nima foydasi bor · app · Variable'lar.
