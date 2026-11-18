# 1clvid montage notes

The opening of the clvid series (Claude making videos): "the videos you're watching now got a lot of views on Instagram and YouTube". The user asked for a transcript and ideas, then dictated the layout: 2 seconds in front of the clip, three short-form videos (left, middle, right), the whole clip as B-roll with no face, on a new background "of your own idea, better".

- **Source:** `sources/clvid/1clvid.mp4`, 3840×2160, 29.97 fps, 151 frames, 5.04 s, voice peak −1.5 dB. The speaker's picture isn't used, only the voice.
- **Shorts:** `sources/clvid/shorts/` (`mid`, `left`, `right`), the user's three videos, 720×1280, 30 fps, 46–49 s. "1st in middle"; the second and third were placed left and right in the order given (my default). They play muted from frame 0.
- **Output:** `output/clvid/1clvid_montage.mp4` and `1clvid_montage_no-sfx.mp4`, 7.04 s (**longer than the source on purpose**: 60 frames of lead-in). Earlier cuts: `1clvid_preview_v1.mp4` (blank cards), `1clvid_preview_v2.mp4` (same picture and mix as the final).
- **Pipeline:** `_work/1clvid/` (`prep.py` backdrops, `prep_wall.py` wall stills, `render.py`, `sfx.py`, `whisper_local.py`, `transcript.txt`).

## Speech

Whisper large-v3 run locally, corrected by hand, then MMS_FA (the Gemini key has no credits). Whisper with `language="uz"` writes garbled Cyrillic unless the prompt is Uzbek Latin. A prompt containing the expected words biases the output: "yigʻdim" came from my own first prompt, so re-run with a neutral prompt. Least sure, never confirmed by ear: "videola" and "yigʻib oldi". Neither goes on screen.

> Hozir sila koʻrib turgan videola Instagram va YouTubeʼda juda koʻp prosmotrlani yigʻib oldi.

## Timeline

Clip time = source time + 2.002 s.

| Time | Word | What happens |
|---|---|---|
| 0.03 | (no voice) | The middle card rises from below |
| 0.30 | (no voice) | Left and right slide out from behind it |
| 2.04 | Hozir | Voice starts |
| 2.97 | videola | The three cards bump, left to right |
| 3.66 | Instagram | Logo twist-pops on the left card's corner, the left card leans in, the others dim |
| 4.40 | YouTubeʼda | Logo on the right card's corner, the spotlight moves there |
| 5.29 | koʻp | Camera pulls back to ×0.82, a wall of dark blurred stills fills in outward from the centre |
| 5.63 | prosmotrlani | Eye + counter pills roll up on each card |
| 6.41, 6.49, 6.57 | yigʻib | Counters land left to right, each with a pulse and a tick |
| to 7.04 | oldi | Hold, slow push |

## Layout

- **Stage (new, this series' dark stage):** built in code in `prep.py`: wall, floor line at y 1880, one soft pool of light, soft blind-shaped slats echoing the window in the speaker's room, fine grain so the dark gradient doesn't band. `THEME=light` gives a light version, which the user turned down ("keep dark").
- **Cards:** 878×1560 (9:16), radius 60, bottom on the floor, floor reflection, hairline white edge so dark videos separate from the stage. Sides are ×0.86, centres ±925 px.
- **Wall:** 340×604 cards, 72 px gap, 21 stills from the three shorts, blurred 2.2 px, brightness ×0.36.
- **Camera:** scales about (centre, floor), so the floor line stays put.

## Stand-ins still in the final

- **`VIEWS` = 1,000,000 on all three: invented.** The user asked for the render without giving real counts ("it is good, just render"). Edit `VIEWS` and re-run `render.py full` + the mux when they arrive.
- **Instagram and YouTube logos:** drawn in code; the user offered to upload theirs but said this was fine.
- The wall repeats only the three shorts.

## Sound

9 sounds: 3 swishes (in, sides, pull-back), 1 tick on "videola", 2 pops (panned to their logos), 3 landing ticks. Peaks −27 to −32 dB. The lead-in has only the swishes, no music; the user adds their own.

## User feedback

- "bio" in the dictated brief meant B-roll; "don't use the background I have, use your own idea".
- Asked for blank cards first to judge the layout before sending the videos.
- Dark stage picked over light; v2 accepted as it was.
