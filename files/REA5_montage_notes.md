# Video REA/5 (`sources/REA/5rea.mp4`): montage notes

The last clip of the REA intro (REA/1 → … → **REA/5** → REA/6 starts the content): "before I start, like and subscribe, and here we go."

## Output

| File | Contents |
|---|---|
| `output/REA5_montage.mp4` | voice + 2 clicks + swish |
| `output/REA5_montage_no-sfx.mp4` | voice only |
| `output/REA6_dive-in.mp4` | **superseded by `REA6_montage.mp4`** (same head). All of 6rea (24.56 s, its own voice), with the first 0.75 s pulling back out of the monitor; the rest passes through |

- Specs: 1920×1080, 29.97 fps (30000/1001), 4.44 s (133 frames), H.264 CRF 15 bt709, AAC 256k. 6rea: 736 frames.
- Untouched frames: ~40 dB PSNR (Y) against the source (grainy 19 Mbps footage).
- **REA5's last frame and REA6's first frame are both deep in the same hub**, so place them back to back with no gap or transition in the edit.

## What he says

"Videoni boshlashimdan oldin videoga **layk** va menga **obuna** boʻlishni **unutmang** va bizlar **boshladik**." Word times: Gemini 3.1 Pro + MMS_FA (`_work/rea5/transcript.txt`).

## Brief

The user asked for "crazy ideas, maybe a crazy transition". Six concepts were offered (`_work/rea5/motion_ideas.md`); the user said "ye go" to the recommended T1 (dive into the monitor) with the like/subscribe beats in front.

## Timeline

| Time | Word | Beat |
|---|---|---|
| 0.00–1.00 | Videoni boshlashimdan oldin | plain |
| 1.02–1.44 | videoga | YouTube channel card slides up bottom-centre; cursor glides in from bottom-right (0.98–1.48) |
| 1.60 | layk | click on Like: thumb fills and pops, line burst |
| 1.80–2.20 | va menga | cursor glides to Subscribe |
| 2.33 | obuna | click: black Subscribe → grey "Subscribed", bell pops in and rings |
| 2.97 | unutmang | the bell rings again (bigger, small scale pop) |
| 2.62–2.88 / 3.20–3.44 | | cursor leaves; card drops off the bottom |
| 3.48–3.90 | bizlar | camera creeps toward the monitor behind him (s 1 → 1.24) |
| 3.90–4.40 | boshladik | rockets into the white hub of the starburst wallpaper (s → 32 on the last frame) |
| REA6 0.00–0.75 | | the mirror image: from s 32 in the hub, pulls back out, decelerating, to the normal framing |

## The dive (how it works)

- The camera is locked off: the hub sits at **(446.3, 454.8)** in every frame of both 5rea and 6rea; the screen is x 242–614, y 373–583.
- The monitor shows an orange wallpaper with a soft-focus white starburst (not the Claude logo). Because it's out of focus, a 32× zoom of the real footage stays clean; the source is pre-blurred (up to 2.6 px, growing with the zoom, `src_blur`) so magnified h264 blocks melt into the defocus.
- Zoom: log-zoom = k^3.5 over `DIVE` (6rea: (1−k)^3.5 over `OUT6`). The hub starts in place and drifts to the frame centre as the zoom grows (`dive_center`).
- Motion blur: brute-force sub-samples, one per ~1.5 px that the frame corners travel (`dive_disp`, up to 160), accumulated at half resolution when the streaks are long. Fewer samples gave stepped ghost copies of his head. The shutter opens from half a frame while the zoom creeps (he stays readable on "bizlar") to a full frame as it rockets (`dive_shutter`).
- Speeds match across the cut (~440 px/frame at the end of 5rea, ~540 at the start of 6rea).

## Layout (px)

- Card: 1.4's (1488×148, left x 237, top y 887), with the user's real channel: avatar cut from `creatives/youtube-home.png` (`prep.py`), "Xondamir Xolmurodov", "4.83K subscribers". English labels, "12K" likes (1.4's default).
- No punch-in here (unlike 1.4), so the card sits over his hands and desk; the head (top ≈ y 60) stays clear.

## Sounds (`sfx.py`)

| Time | Sound | Peak | Pan |
|---|---|---|---|
| 1.60 | click (Like) | −26 dB | slightly right |
| 2.33 | click (Subscribe) | −26 dB | centre |
| 4.30–4.44 | swish: band-passed noise sweeping 700 → 3200 Hz, swelling into the cut, 4 ms cut-off | −27 dB | left (toward the monitor) |

## Easy to change (constants at the top of `_work/rea5/render.py`)

- Timing: `BAR_IN`, `CUR_IN`, `LIKE_CLICK`, `CUR_TO_SUB`, `SUB_CLICK`, `RING2`, `CUR_OUT`, `BAR_OUT`, `DIVE`, `DIVE_POW`, `OUT6`, `SMAX`.
- Channel: `NAME`, `SUBS`, `LIKES`, `SUB_LABEL`, `SUBD_LABEL`.
- Re-render 6rea's head with `python render.py full6 video6_noaudio.mp4`. **When REA/6 gets its own montage, its render must keep this head** (import `dive_zoom`, `dive_center`, `render_dive` from `_work/rea5/render.py`, or start from `REA6_dive-in.mp4`'s logic).

## Feedback

- (no feedback on the render yet)
