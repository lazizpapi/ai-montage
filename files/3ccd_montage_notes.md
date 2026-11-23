# 3 (Claude Code course, `sourses/caludec/`): a Local session can't be driven from elsewhere (2026-11-23)

**Brief:** clip 3 of the Claude Code course, one of four clip sessions (2ccd, 3ccd, 4ccd, 6ccd) run in parallel by a master session,
in the clusag look (`skills/clusag-styling/SKILL.md`). The plan (`_work/3ccd/motion_scenario.md`) went out with defaults; the user
answered **"Yes, defaults"**. While it was being built, the skill gained the **"Drawing and motion craft"** rule (from 5ccd, the same
evening: *"everything has to be better … more natural … not like AI slop"*), so the page was rebuilt to that standard (see "Changes
from the plan").

**Files:** source `sourses/caludec/3.mp4` (3840×2160, 29.97 fps, h264, **300 frames, 10.01 s**, colour tags unset). Voice **peak
−6.9 dB, mean −23.7 dB** (clip 1: −1.3 / −16.0; it looks already cleaned, like 2.mp4 and 5.mp4). The room of lesson 1. **No jump
cut** (scdet ≤ 0.34). He talks from 0.02 to 9.91 s; pauses (RMS, 50 ms) 4.70–4.98, 8.45–8.70. Head + sway x ≈ 1650–2350, top
y ≈ 90, chin ≈ 920.

Pipeline `_work/3ccd/`: `prep.py` (fonts, Claude's tile and Lucide icons copied from 1ccd; `prep.py c2last` renders clip 2's last
frame with `_work/2ccd/render.py`, imported read-only, into `assets/c2_last.png`), `render.py` (assembled once from `_parts/`: my
head and scenes, 1ccd's helpers, **5ccd's craft pieces** (spring, seg, shadow2, round_poly, reveal, layer, picker, app_icon), 5ccd's
frame tail with `strip`; edit `render.py` itself from now on; `render_v1.py` is the first, pre-craft version), `sfx.py` (5ccd's
synths, `GAIN_DB = -7.7`), `deliver.py` (both videos, the sfx wav, the checks), `make_text.py` → `text.json` → `align_mms.py` →
`transcript.txt`, `whisper_segments.py` / `whisper_prompted.py` / `whisper_lang.py` / `whisper_tail.py` (the head alone and slowed
to 0.8, in five languages), `motion_scenario.md`.

## Transcript

whisper large-v3 twice + ru / tr / kk, then the first 3.55 s alone and slowed in uz / tr / ru / kk / az, all through
`_work/cld_heavy.py`; corrected by hand; MMS_FA (it agrees with both pauses).

> Bunda biz agar desktop kompyuterdagisi, boya aytganim, oʻzimizning kompyuterimizning ichida yashaydi, va biz hech qanaqasiga
> boshqa kompyuter orqali, telefonimiz orqali, bu narsani boshqara olmaymiz, agar Remote Control yoqilmasa.

Unsure, none on screen: "Bunda biz agar" (0.0), "desktop kompyuterdagisi" (0.6, whisper "disk kompüterdisi"), "boya aytganim"
(1.4, "bayat otganib", kk "баяту өткенім"), "oʻzimizning kompyuterimizning ichida yashaydi" (2.0–3.5, whisper "ozmizan kompütermizan
uchi deyashidi", prompted "içide yeshidim"). Clear: boshqa kompyuter, telefonimiz, boshqara olmaymiz, Remote Control, yoqilmasa.

Neighbours: clip 2 ends "Buning sizga foydasi nima? Yaʼni Cloud'da ishlat…" held on its Cloud page; clip 4 opens "Bu esa, misol
uchun, Cloud'da boʻlsa…". So clip 3 is the Local side of the comparison and ends on Remote Control **off**.

## Look

The clusag look on `_work/clusag_kit`, drawn and moved with the skill's craft (5ccd's code): ≈ **100 % B-roll** (one page from the
first frame, opening on clip 2's last page; no jump cut to come back to his face). New pieces, all in `_work/3ccd/render.py`:
- **The house** (`facade`, `roof`, `door`, `inside`): a white facade with a darker foot, a window opening onto a darker room, a sill;
  a Claude-orange roof band (`round_poly`) with a lit top edge and a darker underside; a door in the roof's dark orange with two
  recessed panels, a cream knob and a step. It builds round the computer (the facade grows in about the window, the roof drops on,
  the door rises).
- **The desk computer** (`monitor2`, `desk`): a bezel with a lit top edge, a stand and foot, a wooden desk; **Claude Code full screen**
  on it (`cc_screen_ui`): the bar, `claude` typed, the orange-edged "Welcome to Claude Code!" box with a drawn ✻ (`spark`; Consolas
  has no ✻), and **Kod · Agent · App** chips that drop into the screen.
- The app's dark **"Local" picker** (5ccd's `picker`) flies in on a bent path and lands on the gable as the house's sign.
- **The other computer** (`laptop2`: an aluminium base with a darker lip, the lid opening on a spring) and **the phone** (`phone2`,
  turned −4°, a camera island), both running Claude Code (`device_screen`: the mark, the name, then a status pill **"Ulanmoqda…"**
  with a spinner → red **"Ulanmadi"** with ✗).
- **Remote Control**: a dark plate in the app's colours (`rc_plate`: "Remote / Control", a grey switch, off) that drops onto the door;
  an orange ring draws round the switch on "yoqilmasa".
- **One camera** (`cam`): on the computer (z 1.5), on the house (z 1.22) as it builds, then the whole page (z 1) on "va biz"; a 2.2 %
  drift to the end; the laptop and phone float 4 px once settled.

## Timeline

| Time | Word | What happens |
|---|---|---|
| 0.00–0.74 | "Bunda" | frame 0 = clip 2's last frame; it pushes out to the left as this page comes in (0.14–0.74) |
| 0.52 | "desktop" | the desk computer drops in (spring, its ground shadow tightening); camera on it at z 1.5 |
| 0.85 | "kompyuterdagisi" | Claude Code wakes on its screen |
| 1.36–1.80 / 1.90 | "boya aytganim" | `claude` types; the welcome box springs in, its text rising from the baseline |
| 2.00 / 2.20 / 2.40 | "oʻzimizning kompyuterimizning" | the house: facade + window, the roof drops on, the door; the camera eases to the house (2.00–2.75) |
| 3.00 / 3.10 / 3.20 | "ichida" | Kod · Agent · App drop into the screen, turning as they fall |
| 3.24–3.86 | "yashaydi" | the "Local" picker flies in from the upper right and lands on the gable |
| 3.58–4.45 | "va biz hech qanaqasiga" | the camera pulls back to the whole page |
| 4.90 | "boshqa kompyuter" | the other computer slides in from the right, its lid opens; **Boshqa kompyuter** |
| 6.00 | "telefonimiz" | the phone rises from below; **Telefon** |
| 6.95–7.40 | "bu narsani" | dashed lines draw from both toward the door |
| 7.42–7.95 | "boshqara" | the dashes flow, a packet runs down each line; both screens "Ulanmoqda…" |
| 7.95 / 8.05 | "olmaymiz" | the packets stop at a red ✗ on each line; the lines go red-grey; "Ulanmadi"; the devices dim a little |
| 8.86 | "Remote Control" | the dark **Remote Control** plate drops onto the door, its switch off |
| 9.49 | "yoqilmasa" | an orange ring round the switch (it stays off); **held to the last frame**, drifting |

## Changes from the plan (all within the approved defaults or the skill's new rule; list them to the user)

1. **Opening on clip 2's last page** (default 2's own condition: clip 2's plan ends held on its Cloud page), not on his face.
2. **Drawn to the new craft rule:** the dashed orange boundary became a drawn house round the computer; things land on springs; one
   camera instead of a glide; drift.
3. **"Local"** (English, as clips 2 and 5 write it) on the app's own dark picker (clip 5's), instead of an orange "Lokal" pill.
4. **"Sizning kompyuteringiz" dropped** (the house + "Local" say it); **"Ulanmoqda…" / "Ulanmadi"** added on the devices' screens
   (my wording: "connecting… / didn't connect").
5. Sound **7.7 dB under clip 1's levels** (this voice is that much quieter), like clips 2 and 5.

**My wording on screen:** Kod · Agent · App · Boshqa kompyuter · Telefon · Ulanmoqda… · Ulanmadi; the typed `claude`; "Welcome to
Claude Code!" (the CLI's own line); "Local" (the app's picker). His words: Remote Control.

## Sound

11 sounds (`render.SFX`, 1.1 per second), at clip 1's levels in the table and lowered by `GAIN_DB = -7.7` in `sfx.py` → peak
−35.7 dB under a voice peaking at −6.9: swish on the push, thump as the computer lands and as the roof drops on, pop as Kod / Agent
/ App drop, click as the picker lands, swish on the pull-back, pop on the laptop and the phone, scratch under the ✗, clunk as the
plate lands on the door, tick on the ring. Voice untouched.

## Render and checks

(filled in after the render)

## Feedback

(none yet)
