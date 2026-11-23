# 3 (Claude Code course, clip 3: a Local session can't be driven from elsewhere) — motion scenario

**Brief:** clip 3 of `sourses/caludec/`, one of four parallel clip sessions (2ccd, 3ccd, 4ccd, 6ccd) under the master session.
The clusag look (`skills/clusag-styling/SKILL.md`) on `_work/clusag_kit`, 1ccd's helpers and frame code (same room, same look).

## Source

- `sourses/caludec/3.mp4`: 3840×2160, 29.97 fps, h264, **300 frames, 10.01 s**, voice peak **−6.9 dB** (mean −23.7; quieter than
  clip 1's −1.3), colour tags unset.
- The same room as clip 1 (grey quarter-zip, the Claude monitor left, the pop-art poster and the lamp right, a laptop low right).
  First frame: he looks down at the laptop; last frame clean.
- **No jump cut** (scdet max 0.33). He talks from 0.02 to 9.91 s. Pauses (RMS, 50 ms): 4.70–4.98, 8.45–8.70.
- Head + sway x ≈ 1650–2350, top y ≈ 90, chin ≈ 920.

## Transcript (whisper large-v3 ×2 + ru / tr / kk + the head slowed, corrected by hand, MMS_FA → `transcript.txt`)

> Bunda biz agar desktop kompyuterdagisi, boya aytganim, oʻzimizning kompyuterimizning ichida yashaydi, va biz hech qanaqasiga
> boshqa kompyuter orqali, telefonimiz orqali, bu narsani boshqara olmaymiz, agar Remote Control yoqilmasa.

("Here, the one on the desktop computer, as I said, lives inside our own computer, and we can't control it in any way from another
computer or our phone, unless Remote Control is turned on.")

Unsure, **none of it on screen**: "Bunda biz agar" (0.0), "desktop kompyuterdagisi" (0.6, whisper "disk kompüterdisi"),
"boya aytganim" (1.4, "bayat otganib", kk "баяту өткенім"), "oʻzimizning kompyuterimizning ichida yashaydi" (2.0–3.5, whisper
"ozmizan kompütermizan uchi deyashidi", prompted "içide yeshidim"). Clear: boshqa kompyuter, telefonimiz, boshqara olmaymiz,
**Remote Control**, yoqilmasa.

**Neighbours:** clip 2 (`_work/2ccd/`) explains Local vs Cloud ("hammasi kompyuterimiz ichida … lokalda yashaydi"; then Cloud on
Anthropic's servers) — its `motion_scenario.md` doesn't exist yet, so this plan opens on its own page (see default 2). Clip 4
(`_work/4ccd/`) opens "Bu esa, misol uchun, Cloud'da boʻlsa…": it answers this clip with Cloud, so this clip ends on the Local
side with Remote Control **off** and leaves the switch for later.

## The look

The clusag look as in 1ccd: Claude's cream page, Source Serif 4 + Inter, Claude orange the only accent, green ✓, red only for the
✗. 1.1cc's flat **computer** (bezel, stand) with **Claude Code's dark terminal** on its screen (1ccd's `term_window` + welcome box);
a drawn **laptop** and **phone**; your own cursor is not needed. **≈ 99 % B-roll**: one page from the first frame's window-in to
the end (no jump cut to bring his face back; a 10 s clip that is one idea).

## Timeline

B = full page (window-in 0.78 s) · held to the last frame

| Time | His words | On screen |
|---|---|---|
| 0.03–0.81 | "Bunda biz agar" | window-in: his frame shrinks into the rounded window and dissolves; the page is under it |
| 0.56 | "desktop kompyuterdagisi" | **the computer** lands in the middle (1.1cc's monitor, ~1800 px wide), its screen the cream desktop |
| 0.85 | "kompyuterdagisi" | **Claude Code's terminal** opens on its screen (dark window, Claude tile + orange "Claude Code" in the bar) |
| 1.36–1.90 | "boya aytganim" | `claude` types at the `>` prompt; the orange-edged **✻ Welcome to Claude Code!** box opens (1.95) |
| 2.00 | "oʻzimizning kompyuterimizning" | a chip under the stand: monitor icon + **Sizning kompyuteringiz** |
| 3.02–3.54 | "ichida yashaydi" | an orange dashed **boundary** draws round the computer (3.02–3.45); a **Lokal** pill with a drawn house lands on its top edge on "yashaydi" (3.28); inside the terminal three small chips drop in a wave: `</>` **Kod** · bot **Agent** · grid **App** (3.05 / 3.15 / 3.25: what clip 2 said lives in the computer) |
| 3.60–4.30 | "va biz hech qanaqasiga" | the home (computer + boundary + pill) glides left and shrinks to ~0.72, making room on the right |
| 4.95 | "boshqa kompyuter" | a drawn **laptop** lands top right, label **Boshqa kompyuter** |
| 6.03 | "telefonimiz" | a drawn **phone** lands bottom right, label **Telefon** |
| 6.97–7.40 | "bu narsani" | grey dashed lines draw from the laptop and the phone toward a gate on the boundary's right edge |
| 7.45 | "boshqara" | an orange dot runs down each line toward the computer… |
| 7.95 / 8.05 | "olmaymiz" | …and stops short: a red **✗** disc lands on each line, the lines turn red-grey, the laptop and phone dim to ~60 % |
| 8.91 | "Remote Control" | a white settings row lands **on the gate**: **Remote Control** + a switch, **off** (grey) |
| 9.49 | "yoqilmasa" | an orange ring pulses round the switch (no click: it stays off); **held to the last frame** (10.01) |

## Sound

clusag5's synths via 1ccd's `sfx.py`, ~11 sounds (1.1 per second): swish on the window-in and a soft one on the glide; pop on the
computer, the label, the Lokal pill, the laptop, the phone, the Remote Control row; tick on the welcome box and on the ring;
scratch under the two ✗. Mix ≈ −25 dB peak, panned to each element's side; voice untouched.

## What we need

| Asset | Have | If missing |
|---|---|---|
| Claude tile, fonts, Lucide icons (monitor, laptop, bot) | yes (`_work/1ccd/`) | — |
| House, phone, app-grid glyphs | no (no Lucide copy in the workspace) | drawn in code |
| A screenshot of the real **Remote Control** setting (optional) | no | a generic Claude-styled row: "Remote Control" + a switch |

## Defaults (questions for the user)

1. Names: pipeline `_work/3ccd/`, `output/claude-code/3_montage.mp4` + `3_montage_no-sfx.mp4` + `3_sfx_only.wav`.
2. **Opening:** clip 2's plan isn't written yet, so the clip opens on his face and goes straight into the window-in from the first
   frame. If clip 2's plan ends held on a Local / Cloud page before I build, I open on that page instead and push into this one on
   "desktop" (0.56).
3. **Ending:** Remote Control stays **off** with a ring on "yoqilmasa", held (clip 4 answers with Cloud). The other choice: the switch
   flips on at 9.7 s and the lines go orange through to the computer.
4. Inside the computer, the three chips **Kod · Agent · App** (recalling clip 2's "kodlar, agentlar, applar"); without them the
   terminal holds alone.
5. Nothing invented: no product UI beyond Claude Code's welcome box, no real setting screenshot.
6. **My wording on screen:** Sizning kompyuteringiz · Lokal · Kod · Agent · App · Boshqa kompyuter · Telefon; the typed `claude`;
   "✻ Welcome to Claude Code!" (the CLI's own line). His words as labels: Remote Control.

## Build

Copy `_work/1ccd/` (prep, render helpers and frame code, sfx) → `render.py` (one stretch `B = (0.03, 999)`, two scenes in one
page, no push) → sheets at full size → `READY` for `_work/ccd_queue.py` → `RENDERED` → `deliver.py` (both muxes + the sfx-only
wav + checks) → `files/3ccd_montage_notes.md`, `DOCS_TODO.md`, `DELIVERED`.

## Built (after the user's "Yes, defaults")

Built with the defaults, and redrawn to the skill's **"Drawing and motion craft"** rule added the same evening (5ccd): a drawn house
round the desk computer instead of the dashed boundary, the app's dark "Local" picker (clip 5's) as its sign, springs, one camera,
drift. Clip 2's plan ends held on its Cloud page, so (default 2) the clip opens on clip 2's last frame. "Sizning kompyuteringiz" was
dropped; the devices' screens say "Ulanmoqda…" → "Ulanmadi". The final timeline is in `files/3ccd_montage_notes.md`.
