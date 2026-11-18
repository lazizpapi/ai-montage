# Reel 7 (`sources/REELS/03.11/4.mp4`): montage notes

"A mentor skill for Claude":
- the AI you use can now answer and advise like **Alex Hormozi, Alisher Isayev, Davron Turdiyev** or any other mentor
- type the mentor's name as a **slash command** in Claude and ask your question
- to make the skill, turn the mentor's **books, audio or podcasts into text** and give them to Claude with his prompt; Claude builds the skill
- CTA: comment **"mentor"** and he sends the prompt

This is the seventh reel in the **REELS style** (03.11 batch: 03.11/1–3 are reel4–reel6, made in parallel sessions). The kit is a self-contained copy of reel3's.

## Output

| File | Contents |
|---|---|
| `output/REELS/reel7_montage.mp4` | voice + 43 synthesized sounds |
| `output/REELS/reel7_montage_no-sfx.mp4` | voice only |

**Specs:** 1080×1920 (the source is 2160×3840 HEVC, decoded with lanczos to 1080×1920), 29.97 fps (30000/1001), 38.81 s (1163 frames), H.264 CRF 16 bt709, AAC 256k. There's no music: the user adds it.

## Brief and decisions (2026-11-03)

- **The brief:** "watch this reel and make a plan and animation ideas; any source images I will provide."
- **The stop:** `_work/reel7/motion_scenario.md` (9 beats, 3 hook alternatives) + 6 questions. The user's answers:
  1. Photos of the three mentors (Hormozi, Alisher Isayev, Davron Turdiyev), the last one already cut out.
  2. Spelling and `/hormozi`, `/isayev`, `/turdiyev`: yes.
  3. Hormozi's *$100M Leads* and Isaev's *Oʻsish nuqtasi* covers. Isaev also has a podcast; **Turdiyev has no book but a lot of YouTube content**, so his slot is a YouTube podcast tile.
  4. "I don't have the prompt yet, just write something as an example": a stand-in prompt, two readable lines, the rest blurred under a "kommentda" lock.
  5. No screen recording: "draw the Claude chat" (rebuilt claude.ai).
  6. The mascot: yes. The laptop critter and the wizard flank the hook's accent box (reference 7's move).
- **Hook:** idea A from the plan (mentor tiles → group chat). The title is "Claude endi / *mentor*" (my wording; the box word echoes the CTA keyword).
- **Real people's words:** the hook's mentor replies are grey skeleton lines, not text. The one readable answer (B04) paraphrases Hormozi's own public value-equation idea.
- **Accent:** Claude orange `#D97757`; Claude cards on claude.ai cream `#FAF9F5`, Source Serif 4 for names (reel3's tokens).
- **Words:** Gemini 3.1 Pro worked again (the credits are back) → `align_mms.py`. Clean text; Gemini's ASCII apostrophes are mapped to ʻ / ʼ on load (`uz()`).

## Timeline

Constants are at the top of `_work/reel7/render.py`. Every cut lands 2 frames before the clause's first word.

| Time | Layout | Beat |
|---|---|---|
| 0.00–8.17 | **split (hook)** | "Claude endi / *mentor*" on the plate; the laptop critter (left) and the mirrored wizard (right) pop in beside the box and bob. Under it a cream "Claude · Mentorlar" card with three dashed slots; each **mentor tile** pops on his first name (Alex 1.82, Alisher 2.74, Davron 3.54): the cut-out rises into the tile, head over its top edge, serif name, orange /command. On "boshqa" the wizard flicks its wand and a pixel spark lands in the header, where 4 grey avatars + "+ boshqalar" pop. **Push** on "kabi" to "Mentorlar guruhi": "Biznesimni qanday oʻstiraman?" types, then each mentor answers (typing dots → a bubble of grey lines) on "javob", "va", "maslahatlar" |
| 8.17–9.07 | full | "U *qanaqa* boʻladi?" under the chin; an orange "?" wobbles in on the wall right of his head |
| 9.07–15.23 | take | The Claude spark spins in big on "Claudega"; claude.ai opens out of it on "oʻtib" (the spark flies into "Xayrli kech, Xondamir"). The mentors pop as suggestion chips on "mentorni"; a **"/" keycap** presses on "slash", "/" types and the **Skills menu** lists /hormozi /isayev /turdiyev with their faces; highlight on "komandasi", "hormozi" types on "yozasiz" (other rows dim), it becomes an orange chip; the menu's place shows "Alex Hormozi · Mentor skill yoqildi" with a toggle switching on and his topics (Sotuv · Taklif · Narx · Marketing); "Narxni qanday oshiraman?" types, send on "berasiz" |
| 15.23–18.95 | split | The answer card: the sent bubble (chip + question), Hormozi's avatar + ring on "odamdan", the answer streams on "javoblar" ("Narxni emas, qiymatni oshiring."), three numbered tips pop and ✓ on "maslahatlar", "✓ Alex Hormozi uslubida" on "olsangiz" |
| 18.95–20.63 | full | "Bu *skillni* yaratish", then "juda ham" (serif) + **OSON** (yellow + glow) |
| 20.63–26.67 | take | "Mentor manbalari": three dashed slots Kitoblar / Audio / Podkast. Two book covers drop on "kitoblarini" (Isaev's behind, Hormozi's in front), an audio player (Isaev, "Oʻsish nuqtasi", live waveform) on "audiolarini", a YouTube tile (Turdiyev, red play, 58:12) on "podkastlarini". An orange scan line on "tekst formatga" turns each into a TXT page; kitob.txt / audio.txt / podkast.txt pop; the counter rolls to "184 320 soʻz" on "oʻtkazib olasiz" |
| 26.67–30.25 | split | `MENTOR_PROMPT.md` (@xondamir.ai) slides up on "mana shu": two readable lines, the rest blurred under a black "🔒 kommentda" pill; ring on "tayyorlab". On "Claudega" the page flies into the composer as a file chip, the three .txt chips follow, send on "berasiz", ✓ "Boʻldi!" + "Claude skillni yaratmoqda…" on "boʻldi" |
| 30.25–34.03 | take | "Skill yaratilmoqda…": the bar and % run while `SKILL.md` types (name: hormozi, description, ## Uslub, ## Qoidalar) on "avtomatik tarzda"; on "skillini" the panel folds into the Hormozi tile; "✓ Skill tayyor" + a ✓ on the tile on "yaratib beradi" |
| 34.03–38.81 | full (CTA) | "Xuddi oʻsha *promptni* / olish uchun", then "*kommentga*" + **MENTOR** (yellow + glow) under the chin, held to the end. An Instagram comment bar drops in on top (y 196) on "soʻzini": "mentor" types, "Joylash" pulses; it leaves upward and his DM drops in on "men sizga" ("Mana prompt: MENTOR_PROMPT.md", swept on "promptni") |

Time per layout: split 40 %, take 41 %, full 19 %.

## Layout (px)

- Split window x 78–1002, top 1300, footage 1:1. **`RAW_EDGE = 560`** (his brows are at source row ~600; the hair top, median row 350, lands at y 1090, under the 1045 caption). **`OX_SPLIT = 540 − 593`** (head centre median x 593).
- Hook: title baseline 300, box top 322; critters' feet on the box bottom (449), laptop 118 px tall, wizard 150 px (mirrored, wand tip at (0.899, 0.354) of the sprite); card `HOOK_BOX` (138, 480, 804), 486 units (y 480–942).
- Split cards at (117, 240, 846); takeovers centred on y 900 at 900 wide; captions 1045 (split), under the card (take), 1000 (full).
- Full: chin ≈ 870, so captions at 1000 sit just under it; "juda ham" 1016 / OSON 1170; "kommentga" 1043 / MENTOR 1226; the "?" at (905, 560); comment bar and DM x 120–960, y 196.

## Build

- **`render.py` is self-contained** (built once from reel3's kit by line range; no `assemble.py`). It runs on Windows: Consolas for mono, and **`skia.Surface(out, colorType=kRGBA_8888)`**, because Skia's default N32 is BGRA on Windows (the first sheet came out blue).
- `render.py full OUT f0 f1` renders a frame range (seeks to just before f0; verified frame-exact). This reel was rendered as 3 chunks in parallel (0–388, 388–776, 776–1163; the hook chunk is the slowest) and joined with the concat demuxer (`-c copy`, `chunks.txt`).
- **Colour tags:** this ffmpeg build ignored `-color_primaries / -color_trc` on the encoder, so the chunks came out tagged only `bt709/unknown/unknown`. The deliverables were re-tagged losslessly at the concat (`-bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1`); `render.py` now adds `setparams=…bt709` to the encode filter.
- **Audio:** the source voice already peaks at +0.03 dBFS (float); the mix peaks at +0.07 dBFS. The voice is untouched, as always.
- `preview`/`still` grab frames with a fast seek (reel3's `grab` passed two `-vf` options, so the select was ignored).
- **Prep:** `prep.py matte` (RVM, 238 s for 1163 frames at 1080×1920); `prep.py mentors` (RVM on a still, fed 12 times so the recurrent state settles, on 2× upscales of Hormozi's and Isaev's photos; Turdiyev's PNG was already cut out; the book covers cropped; the two critters cropped). Raw files in `creatives/mentors/`.
- **Sounds:** reel3's `sfx.py`, 43 sounds, peak −24.3 dB.

## Lessons

- **Windows:** Skia's N32 surface is BGRA here: give the numpy-backed output surface an explicit RGBA colour type. Run Python with `PYTHONUTF8=1` (Gemini's JSON write failed on cp1251).
- **A single photo can be matted with RVM:** feed the same frame ~12 times; upscale small photos 2× first for finer hair.
- **A tile with the head over its top edge** (the reel's own pop-out motif) makes the people read as people, not thumbnails. Bottom-align the cut-out and zoom it until its straight crop edges sit outside the tile.
- **Fill the space a closing menu leaves:** in claude.ai the Skills menu shut and left half the card empty for 2 s; a "skill switched on" panel (toggle + topics) took its place.
- **Don't put words in real people's mouths:** skeleton lines in the mentors' replies; any readable advice paraphrases their public ideas.
