# 6cld — motion scenario (plan, 2026-11-18)

## Source
`sources/Claude-Course/6cld.mp4`: 3840×2160, 29.97 fps, h264, **315 frames, 10.51 s**, voice peak −1.5 dB. The same blue room as 1cld (grey quarter-zip, glasses, lamp right, orange monitor left). **No jump cut inside the clip** (scdet's best score after frame 1 is 0.27; 1cld's cuts scored 1.7–2.9). Head + sway x ≈ 1500–2450; his hands gesture into both side zones from 6 s on, below y ≈ 1000.

**Continuity:** it carries on from 5cld (Projects in claude.ai; 5cld's whisper ends mid-sentence on "Shuning uchun, bu proyekt…"). 6cld opens on "Yoki, bu yerda hattoki…" ("Or, here there's even…"), so "bu yerda" = in Claude. I don't know what 5cld shows last; 6cld opens on his face as the source does.

## What he says (whisper ×2 + ru/uz/tr re-hearing, corrected, MMS-aligned)
| Time | Words |
|---|---|
| 0.10–2.48 | Yoki, bu yerda hattoki mana bunaqa **doska** (1.30) degan funksiyasi bor. |
| 2.52–5.45 | Xuddi misol uchun, agar **Miro** (3.60) yoki **Figma**'ni (4.22) ishlatib koʻrganmisiz, |
| 5.53–8.09 | u yerda biz **chizib** (5.99), qanaqadir (6.47) **Excalidraw'lab** (6.89) qoʻyamiz-ku (7.71), |
| 8.45–10.39 | **xuddi oʻshanaqa** (8.45) funksiyasi (8.99) ham **mana shu yerda** (9.83) **bor** (10.27). |

"Or here there's even a function called 'doska' (board). Like, if you've used Miro or Figma, where we draw and Excalidraw things, the same function is right here."

## The look
clusag-styling as in 1cld: cream page (245,244,237), cream/white cards + hairline + soft shadow, ink, Claude orange the only accent, green ✓; Source Serif 4 + Inter; his video shrinks into a rounded window (0.78 s) to open the page. ~7.5 s of 10.5 s is B-roll (71 %).

## Timeline
| Time | His words | On screen |
|---|---|---|
| 0–1.24 | "Yoki, bu yerda hattoki mana bunaqa" | plain |
| 1.24–3.0 | "**doska** degan funksiyasi bor" | right of the head (x 2560–3700, y ≈ 400): a cream card: a line-drawn whiteboard icon (board on an easel, drawn in code, Lucide style) in a peach disc + serif **"Doska"**, a small grey "funksiyasi" under it; one soft entrance on "doska" |
| 3.00–3.78 | "misol uchun, agar" | window-in: his frame (with the card) shrinks into the rounded window and dissolves into the page |
| 3.54 / 4.16 | "**Miro** yoki **Figma**'ni" | two big logos (440 px) land side by side on their names, a small grey "yoki" between them on "yoki"; hold still through "ishlatib koʻrganmisiz" |
| 5.40–6.00 | "u yerda" | the two logos shrink and glide up into the tag row of a big **whiteboard card** that grows behind them (dotted grid, a floating toolbar on its left: cursor · pen · square · sticky · arrow · text, drawn in code) |
| 5.95 | "**chizib**" | the pen tool lights orange; an orange freehand stroke draws itself on the board (0.45 s) |
| 6.43 | "**qanaqadir**" | two sticky notes (the kit's pastel tints, skeleton lines, no words) land one after the other |
| 6.85 | "**Excalidraw**'lab" | the Excalidraw logo joins the tag row; a hand-drawn box and two arrows draw on, linking the stickies |
| 7.67 | "qoʻyamiz-ku" | a third sticky lands at the end of the arrow (the board now holds 4 things) |
| 8.40–9.00 | "**xuddi oʻshanaqa**" | the same board glides right and becomes the right-hand panel of **claude.ai** (rail + chat column fade in on the left, a user bubble and the composer); the three tool tags slide off its top |
| 8.95 | "funksiyasi" | the panel's header lands: Claude tile + **"Doska"** (orange chip) |
| 9.80 | "**mana shu yerda**" | an orange ring pulses once around the panel |
| 10.20 | "**bor**" | green ✓ badge on the panel + a green pill **"Claude'da ham bor"**; **held to the end** (10.51) |

## Sound (~12, ≈1.1 / s; clusag5's synths, −30…−26 dB, voice untouched)
pop on the card (1.24), swish on the window-in (3.0), pop Miro (3.54), pop Figma (4.16), swish on the glide (5.4), tick under the pen stroke (5.95), pop × 2 stickies (6.43, 6.55), pop Excalidraw (6.85), tick on the arrows (7.1), pop on the third sticky (7.67), swish on the move into Claude (8.4), pop on "Doska" (8.95), ding on ✓ (10.2).

## What we need
| Asset | Have? | Stand-in if none comes |
|---|---|---|
| **Miro logo** (PNG, transparent if possible) | no | a white squircle tile with "Miro" in Inter SemiBold, ink |
| **Figma logo** | no | same, "Figma" |
| **Excalidraw logo** (if he does say Excalidraw) | no | same, "Excalidraw" |
| **A screenshot of the Claude feature he calls "doska"** (what it looks like, where it opens) | no | a Claude-styled whiteboard panel beside the claude.ai chat, titled "Doska" (his word), with a generic toolbar |
| Claude tile, fonts, claude.ai rail / composer | yes (1cld, clusag_kit) | — |

## Questions (with defaults)
1. **Which Claude feature is the "doska"?** → default: a whiteboard panel beside the chat in claude.ai, titled "Doska", as above.
2. **"qanaqadir Excalidraw'lab qoʻyamiz-ku" (6.9 s):** whisper heard "x-galitroflaq / X-калитров"; I read it as **Excalidraw**. → default: Excalidraw goes on screen as the third tool.
3. **The end:** there is no jump cut, so the face can't come back under a cut. → default: hold the Claude "Doska" page to the last frame (7cld then opens on his face). Alternative: open back to his face at 10.3 s (0.2 s of face, I'd advise against).
4. Output: `output/cld/6cld_montage.mp4` + `6cld_montage_no-sfx.mp4`.

## My wording (not his)
"funksiyasi" under "Doska" (his word), "yoki" between the logos (his word), the board's contents (stickies with skeleton lines, a box, arrows, a freehand stroke: no text), the toolbar icons, the user bubble in the chat (skeleton lines), **"Claude'da ham bor"** (from his "ham mana shu yerda bor").

## Unsure words (none on screen except Excalidraw)
"Excalidraw'lab" (6.9), "koʻrganmisiz" (4.9; heard "korgiyamo siz", might be "koʻrgan boʻlsangiz"), "qoʻyamiz-ku" (7.7).

## Build
`_work/6cld/`: `prep.py` (fonts, `claude.png`, logos when they come), `render.py` on `../clusag_kit/kit.py` (imported), `sfx.py`; preview sheet + full-size stills → user → `READY` for the shared queue.
