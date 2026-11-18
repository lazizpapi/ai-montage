# Reel 5 (`sources/REELS/03.11/2.mp4`): montage notes

"Here's how you make the trending AI videos with Claude for free":
- install the **lemo-opuscar** skill (66 video styles for Claude Code)
- pick a style and describe the video, and Claude makes it
- connect ElevenLabs and it adds sound effects and voice and renders an MP4
- "I made a full tutorial: comment + and I'll send it"

The fifth reel in the **REELS style**, and **reference 7 beat for beat** (`sources/REELS/Guidline-source/7.mp4`, new on 2026-11-03: the same creator's reel about the very same skill). His script is nearly reference 7's in Uzbek.

## Output

| File | Contents |
|---|---|
| `output/REELS/reel5_montage.mp4` | voice + 36 synthesized sounds |
| `output/REELS/reel5_montage_no-sfx.mp4` | voice only |

**Specs:** 1080×1920 (the 4K source scaled down, like the rest of the 03.11 batch), 29.97 fps (30000/1001), 35.90 s (1076 frames), H.264 CRF 16 bt709, AAC 256k. There's no music: the user adds it.

## Brief and decisions (2026-11-03)

- **The brief:** "`03.11/2.mp4` as this `Guidline-source/7.mp4`: make the scenario, how you'll do the plan and what you need."
- **The stop:** the beat table (`_work/reel5/motion_scenario.md`) + 4 questions + one in the box: "your own example videos or the skill's demo films?". The user answered **"I'll send mine"** and dropped 3 videos on the Desktop (Instagram downloads). The other questions went unanswered, so the defaults stand: lemo-opuscar, critters on, 1080×1920, a generic tutorial card.
- **The user's videos** (`sources/REELS/03.11/examples/ex1–3.mp4`) are 3D Claude-character skits, not the reference's watercolor-type films. So the hook card plays them, and the project window "makes" **ex2, the Uzbek Madina story**; the prompt on screen is written to match it.
- **The gallery** is the skill's real `docs/frames/*.jpg` (66 × 800×450), downloaded with the user's OK. They're **CC BY 4.0: credit LemoLab with a link to github.com/lemomo-ai/lemo-opuscar** in the post caption.
- **Accent:** the series blue `#0083FC` (reference 7 keeps blue for this Claude topic; the orange critters need the contrast). Claude's own UI keeps its orange inside the cards; the gallery uses the page's own black + gold.
- **Words:** Gemini 3.1 Pro (credits are back) → MMS_FA. Clean; "Man" kept as said. Captions show "oltmish olti" as **66** and "MP toʻrt" as **MP4** (a `SHOW` map; the hidden word keeps its time).
- **Repo data** is live from GitHub on the day: Fork 1.3k, Star 11.5k, the real About text and `claude plugin install lemo-opuscar@lemolab`.

## Timeline

Constants are at the top of `_work/reel5/render.py`. Every cut lands 2 frames before the clause's first word.

| Time | Layout | Beat |
|---|---|---|
| 0.00–4.33 | **split (hook)** | "Trenddagi AI videolar" + blue box "*Claude bilan*" (baseline 300, box 322). The laptop critter (`claude-mascot2`) pops in left and the wizard (`claude-mascot3`, mirrored) right, then they bob. The card under it (y 470–945) plays the user's videos, hard-swapped on "Mana" (ex1 girl + blobs), "xuddi" (ex2 boy "Romantikroq yoz!"), "hozir" (ex3 boy + cube), "AI videolarni" (ex2 boy + red box). Head pops out of the window |
| 4.33–5.39 | full | **TEKINGA** slams yellow under the chin on "tekinga", "*yaratasiz*" white serif under it |
| 5.39–8.02 | take | lemo-opuscar's GitHub page in Safari chrome: a selection sweeps "for Claude Code" on "Claudega", a blue ring round the repo name on "mana bu skillni"; a terminal strip slides up and types the install command on "oʻrnatib", "✓ lemo-opuscar oʻrnatildi" on "olasiz" |
| 8.02–13.40 | take | The OPUSCAR gallery (black + gold, the 66 real stills in a 6 × 11 grid) fills in a diagonal wave. A tile grows out of the grid with its gold title band: Watercolor Brush on "Claudega beriladigan", then a "**66** / ta video stil" odometer pill over the dimmed grid on "oltmish olti", then Mid-century Cartoon ("video stil"), 16-bit Pixel RPG ("animatsiyalari"), Low-poly Island ("yotibdi"). Each slot keeps a gold ring |
| 13.40–18.12 | split | Claude Code: "/lemo-opuscar" → "● Qaysi stilda qilamiz?" with 4 thumbnail options; the › cursor hops down and **Low-poly 3D** (his own frame as the thumbnail) gets ✓ on "tanlab". The prompt types on "qanaqa video xohlayotganingizni" ("45 soniyalik video qil: bola Claudedan / Madinaga javob yozib berishni soʻraydi."), two more lines on "toʻliq tushuntirib", enter + "ishlayapti…" on "berasiz" |
| 18.12–19.80 | take | Project window "~/films/madina": the story types into the 9:16 preview ("Madina" title card) and the STORY lane fills on "Claude videoni"; the 6 storyboard frames (ex2) pop in and fill the BOARDS lane on "oʻzi yaratadi" |
| 19.80–22.22 | split | Claude tile ↔ ElevenLabs tile (its two-bar mark drawn in code): ElevenLabs pops on its name, a cable draws on "ulab" and snaps in with a ring, "✓ Ulandi" |
| 22.22–28.81 | take | The same project window: 3 green SFX chips with ElevenLabs marks on "sound effect", the VOICE waveform draws on "ovozli video", the playhead runs and ex2's opening plays in the preview on "yaratib". On "sizga videoni" the storyboard pushes off for a render panel (render.js, "frame 0000 / 1350", bar to 100 % on "render"); **madina.mp4** drops out on "MP toʻrt", ✓ on "beradi" |
| 28.81–30.99 | split | Tutorial card: skeleton → his own frame (11.0 s) as the thumbnail, "Claude bilan AI video: / toʻliq darslik", play button, avatar row "xondamir.ai · Video darslik · bepul"; "✓ Tayyor" on "tayyorladim" |
| 30.99–35.90 | full (CTA) | "darslikni *tekinga* / olish uchun", then "*kommentga*" (white serif) and a big yellow glowing **+** on "plyus", held to the end; a DM banner from him drops in on top (y 196, 840 wide) on "tashlab beraman": "Mana darslik: Claude bilan AI video" with a sweep |

Time per layout: split 38 %, take 45 %, full 16 % (reference 7: 26 / 61 / 14; no white chapters in either, since there's no list).

## Layout (px)

- Split window x 78–1002, top 1300, footage 1:1. **`OX_SPLIT = 540 − 571`**, **`RAW_EDGE = 505`** (hair top median 363 in `head.json`, so ~140 px of hair and forehead pop out).
- Hook: title baseline 300, box top 322; critters' feet on the box bottom (447), laptop 132 px, wizard 142 px tall (158 touched the end of "videolar"); `HOOK_BOX` (138, 470, 804), card 500 base units tall.
- Split cards are centred in the band y 240–980 (`split_box`), captions at 1045. Takeovers are centred on y 900; the gallery is the tallest (1054 base units → caption at ~1556).
- Full shot: TEKINGA baseline 1080, "yaratasiz" 1196; "kommentga" 1043, "+" 1262; DM banner y 196.

## Build

- **`render.py` is self-contained:** reel3's assembled file with its reel3 cards cut out (lines 1–842 kept + the motion-blur/io tail), then reel5's header and cards. Windows fixes: the RGBA surface in `compose()`, `ROOT` from the script's folder, Consolas for mono, `-ss` seeking in `grab()` (reel3's version passed two `-vf` and always grabbed frame 0), the 4K source scaled to 1080×1920 in `decode_cmd()`.
- **`prep.py`** (reel4's Windows port of reel3's): `matte` (RVM ONNX on CPU, 190 s), `assets` (critters, the lesson thumbnail from the 4K source), `examples` (hook clips cropped 720×426, 6 storyboard stills, 132 film frames from ex2), `styles` (the 66 stills).
- **Render:** `render.py full part_F0.mp4 F0 F1` in parallel chunks (0–359, 359–538, 538–628, 628–718, 718–808, 808–897, 897–1076; ~4 at a time, ~10 min wall), joined with the concat demuxer (`-c copy`). A chunk starts with `trim=start_frame=F0` on the decode, not `-ss` (see Lessons).
- **Sounds:** `sfx.py` = reel3's synths. 36 sounds (a first pass had 46: ticks on the hook swaps, a pop on every style tile, typing under the short detail lines and the hop ticks went).
- **Mux:** the 03.11 voice is already limited at 0.0 dB, so `amix normalize=0` with the sfx at −25 to −32 dB adds nothing audible to the peak.

## Lessons

- **On Windows, skia's default surface is BGRA:** reel3's `skia.Surface(out)` swapped red and blue (the blue accent came out orange, his face blue). Pass `colorType=skia.kRGBA_8888_ColorType`. reel4 and reel6's sessions hit the same thing the same day.
- **The user's own example videos beat the product's demos:** asked "demo films or yours?", the user sent their own skits, one of them in Uzbek. Build the "Claude makes it" beats around that video (storyboard, preview, prompt text) so the whole reel tells one story.
- **A gallery of N real stills reads at a glance even tiny** (125 × 70 px tiles): the wave fill plus one big pop-out per beat carries "66 styles" better than any stand-in. Check a product's licence first: lemo-opuscar's stills are CC BY 4.0, so the post needs the credit.
- **Chunked renders: check the seams against the source.** Two bugs came up here:
  - A chunk's frame counter has to start at `f0`: the first pass started every chunk at 0 and replayed the hook's timeline over later footage.
  - `-ss (f0 − 0.5) / FPS` before `-i` landed **one frame early** on 2 of 5 chunks of this HEVC source, so the window footage lagged the overlays and the matte by a frame.

  Found by decoding output and source straight through at 1/3 size and comparing the split window of output N with source N−1 / N / N+1. A static wall can't show it. `trim=start_frame=` is exact.
- **Overlapping pops: draw the newer one on top,** and draw counters under the pops, or a fading pill ghosts over the next tile.
