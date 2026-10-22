# Video cl4 (`sources/clauds/cl4.mp4`): montage notes

The like-and-subscribe beat of the "clauds" series (4/7). The brief was to use the 4.1 montage (`output/4.1_montage.mp4`) as the reference and copy its look and motion exactly, but with the title "Jev AI Suniy Intellekti", and to start the motion at about 1 s with the video "going behind", which is the 4.1 camera pull-back into a YouTube watch page.

## Output

| File | Contents |
|---|---|
| `output/cl4_montage.mp4` | voice + 2 clicks |
| `output/cl4_montage_no-sfx.mp4` | voice only |

- Specs: **3840×2160 (4K), 29.97 fps**, 4.50 s (135 frames), H.264 CRF 16 bt709, AAC 256k, the same as the source.
- Frames before 0.90 s and from 4.12 s on are the untouched video.

## What he says

"Qoʻllab-quvvatlash uchun **layk** va **podpiska** tugmasini bosishni unutmang va bizlar **boshladik**." ("To support us, don't forget to press like and subscribe. And we've started.")

Word times come from Gemini (`gemini-3.1-pro-preview`; `gemini-2.5-pro` is no longer available to this key) plus the MMS_FA alignment (`_work/cl4/transcript.txt`). "layk" is 1.45–1.59 (energy peak 1.45; Gemini put it 0.35 s early), "podpiska" 1.73–2.11 (stress "pis" ≈ 1.90), "bizlar" 3.62–3.88, "boshladik" 4.02–4.48. The voice peaks at −1.5 dBFS.

## Scenario (constants in `_work/cl4/render.py`)

| Time | What |
|---|---|
| 0.92–1.56 | `ZOOM_OUT`: the video shrinks to 80 % into a rounded player on a white YouTube page (4.1's layout and ease, slightly shorter). The camera reveals the title and the channel row below, and the title "Jev AI Sun'iy Intellekti" rises 14u and fades in as the camera lands. Motion blur is on |
| 1.10–1.41 | `CUR_IN`: the macOS arrow glides in from the right edge onto the like button. Its targets ride the camera, so it lands while the page is still settling |
| 1.47 | `LIKE_CLICK` on "layk": press dip, ripple, the thumb fills and pops with a burst, 9,999 rolls to 10K |
| 1.57–1.87 | `CUR_TO_SUB`: the cursor arcs left to "Подписаться" and the button gets the hover tint |
| 1.92 | `SUB_CLICK` on "podpiska": ripple, then the black button morphs into the grey "🔔 Вы подписаны ⌄" (`MORPH` 1.95–2.29) and the bell rings |
| 2.95–3.40 | `CUR_OUT`: the cursor drifts down-right and fades |
| 3.55–4.10 | `ZOOM_IN` on "bizlar boshladik": the camera pushes back into the player until it fills the frame. Plain video after that |

The order is the reverse of 4.1 (like first, then subscribe) because he says "layk" before "podpiska". 4.1's floating bar intro is dropped because the brief starts the motion at 1 s, so the row is part of the page from the start of the pull-back.

## Layout (4K px)

- "u" = pixels of `yt-subs-section.png`, the same as 4.1. Page scale `F_PAGE` = 1.877 px/u (4.1: 1.477).
- **Player:** 3063×1723 at (389, 49), radius 45 px, the video's own 16:9 (no crop). Camera fixed point `Q` = (1920, 241), `S0` = 1.254.
- **Row:** origin (366, 1916). Title baseline ≈ 1898. Subscribe click point (1567, 2055), like click point (2259, 2074).
- Cursor scale 6.6 (4.1's 5.2 × the page-scale ratio).
- His head stays inside the player the whole time, so nothing covers him.

## Easy to change

- `TITLE` (the brief's "Suniy" was spelled "Sun'iy", as in 4.1's title). `NAME`, `SUBS` and the avatar (`assets/avatar.png`) are still 4.1's channel, "Xondamir Xolmurodov".
- `LIKES_BEFORE` / `LIKES_AFTER` ("9,999" → "10K").
- Timings: `ZOOM_OUT`, `CUR_IN`, `LIKE_CLICK`, `CUR_TO_SUB`, `SUB_CLICK`, `MORPH`, `CUR_OUT`, `ZOOM_IN`. To hold the page to the end, set `ZOOM_IN` past 4.50.

## Sounds (`sfx.py`, times from `render.py`)

| Time | Sound | Peak | Pan |
|---|---|---|---|
| 1.47 | mouse click (like) | −24 dB | slightly right |
| 1.92 | mouse click (subscribe) | −24 dB | slightly left |

## Pipeline

`_work/cl4/` is a copy of `_work/4.1/` (assets, Roboto, `render.py`), adapted to 4K. `render.py preview t…` writes `prev/sheet.jpg`, `render.py full video_noaudio.mp4` writes the video, `sfx.py` writes `sfx.wav`, then mux as in `CLAUDE.md` with `../../sources/clauds/cl4.mp4`.

## Feedback

- (no feedback on render 1 yet)
