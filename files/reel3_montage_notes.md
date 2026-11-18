# Reel 3 (`sources/REELS/3.mp4`): montage notes

"Which Claude model to use when":
- **Sonnet** for every day: fast, good on general topics, simple questions, a bug in one app
- **Opus** for serious work: bugs and errors, hard problems, design
- **Fable**, the strongest and most expensive: big-project architecture, and what he plans with

It ends with "subscribe to me". This is the third reel in the **REELS style**. The kit comes from `_work/reel1`, plus reel1's v2 standing rules.

## Output

| File | Contents |
|---|---|
| `output/REELS/reel3_montage.mp4` | voice + 46 synthesized sounds |
| `output/REELS/reel3_montage_no-sfx.mp4` | voice only |

**Specs:** 1080×1920, 29.97 fps (30000/1001), 46.28 s (1387 frames), H.264 CRF 16 bt709, AAC 256k. There's no music: the user adds it.

## Brief and decisions (2026-10-27)

- **The brief:** "montage the third reel in the REELS folder in reel1's style; make better ideas first, tell me what you need, then montage."
- **The stop:** the beat plan plus 5 questions. The user's answers:
  1. The transcript is OK.
  2. "cards but not ai slop": the model cards show the versions **Sonnet 5.5 / Opus 5.5 / Fable 5.1**.
  3. The CTA is Instagram **@xondamir.ai**, with the same avatar as Telegram.
  4. The model picker is "rebuilt but make it better".
  5. Use the wizard critter.
- **"Not AI slop":** the Claude cards borrow claude.ai's own look:
  - cream paper `#FAF9F5`, ink `#141413`, warm greys
  - an upright editorial serif for model names (**Source Serif 4**, OFL, cut to opsz 60 / wght 500 and opsz 20 / wght 450 in `fonts/`)
  - flat segmented meters, no gradients, no emoji (the planned 👑 became a "1-oʻrin" tag)
  - the series frame stays: accent edge, soft glow, border beam
- **Accent:** Claude orange `#D97757`, the product's colour, as reel2 used its product's coral. On dark surfaces it's `#F09676`.
- **Words:** Gemini returned `RESOURCE_EXHAUSTED`, because **the API key's prepaid credits are used up**. The text came from faster-whisper large-v3 (`language="uz"`), corrected by hand (e.g. "sonitilek" = "sunʼiy intellekt"), then aligned with `align_mms.py` as usual (`text.json` → `transcript.txt`).

## Timeline

Constants are at the top of `_work/reel3/render.py`. Every cut lands 2 frames before the clause's first word.

| Time | Layout | Beat |
|---|---|---|
| 0.00–4.25 | **split (hook)** | Following reel2 v3's rule (the hook is the reference split): "Claudeda qaysi model / *qachon?*" in ink on the plate (baseline 300, box 322). Under it, the rebuilt claude.ai picker (y 480–946): the model menu (Fable 5.1 / Opus 5.5 ✓ / Sonnet 5.5) opens above the composer. The cursor can't decide: the highlight hops Sonnet → Fable → Opus → Sonnet → Fable, and an orange "?" wobbles in on "bilmayotgan". The menu closes on "mana", and the composer types "Qaysi modelni qachon ishlataman?" over "mana bu video siz uchun", then send pulses. Him in the window, head popping out |
| 4.25–6.44 | full (save) | Hard cut on "Videoni" to his video dressed as a Reel (handle xondamir.ai). The wizard rises from below beside 🔖 on "yoʻqotib", winds up, and a pixel spark flies from its wand to 🔖 on "saqlab": it fills, a ring bursts and the wizard hops. "Saqlandi" toast |
| 6.44–7.47 | white | "1-model / *Sonnet*" + the Sonnet card (Tezlik 5, Kuch 3, Narx $). Caption "Sonnet modeli har kuni" |
| 7.47–9.14 | take | The card glides up and grows a week row Du–Ya; orange ✓ ripple; "7 / 7" |
| 9.14–12.54 | split | claude.ai chat (Sonnet 5.5): typing dots, then the answer **streams all at once on "tez"** with a ⚡ timer to 0.9 s. "Umumiy mavzular" chips (Tarjima, Email, Retsept, Gʻoyalar, Kod, Matematika) pop, then ✓ on "yaxshi javob" |
| 12.54–16.29 | take | A simple question types and is answered (`sorted()`); **push** on "yoki" to `cart.js`: the `<=` bug gets a red line + wavy underline on "bagni", an orange scan bar on "tekshirish", then `<=` → `<` turns green, "✓ Bag topildi: 3-qator" |
| 16.29–18.01 | full | "juda ham" (serif) over **"zoʻr eplaydi"** (yellow + glow), below the neck |
| 18.01–20.61 | split | "Vazifa" gauge: the task retypes to "Butun ilovani qayta yozish" on "ishimiz"; the needle swings Oddiy → **Jiddiy** on "jiddiyroq" (ease-out-back), thump + card shake; the Sonnet chip greys and strikes, a dashed "Opus" chip waits |
| 20.61–22.41 | white | "2-model / *Opus*" + the Opus card; a **★ TAVSIYA** rubber stamp slams on "tavsiya" (the card dips) |
| 22.41–28.58 | take | The Opus card glides up, then 3 pushes:<br>1. A terminal: 3 errors flash red on "errorlarni", ✓ each on "topishda", "3 ta xato topildi".<br>2. claude.ai thinking: "Fikrlanmoqda…" opens into 3 steps on "qiyin masala", then "6 soniya fikrladi".<br>3. A localhost:3000 wireframe fills block by block into a "Kofe." landing page on "dizaynlarni yaratishda", then "Dizayn tayyor" |
| 28.58–30.01 | white | "3-model / *Fable*" + the Fable card (Tezlik 2, Kuch 5, Narx $$$), with a 1.7× faster beam |
| 30.01–33.71 | take | Glide, then push to the "Claude modellari" leaderboard: Kuch bars grow on "kuchli" (Fable's orange + glow, "1-oʻrin"), prices $ / $$ / $$$ pop on "qimmat" with a ka-ching, and a ring on Fable on "modeli" |
| 33.71–39.77 | split | `~/katta-loyiha`: 33 files flood in and the counter rolls to "1 248 fayl" on "katta-katta proyektlarni". On "arxitekturasini" the files fly into 5 boxes (Frontend / API / Auth / Queue / DB) and the links draw on "tuzmoqchi". The "Fable 5.1" tag stamps on "modeldan"; "★ Tavsiya: Fable" pill on "maslahat" |
| 39.77–43.27 | split (push) | Claude Code: types "Toʻlov tizimini qoʻshamiz"; "⏸ plan mode on" on "plan"; a 3-line plan types on "tuzayotganda"; "Fable 5.1" in the status line turns orange + ring on "Fabledan" |
| 43.27–46.28 | full (CTA) | Captions "Claude uchun / shunaqa *qiziq* / videolar uchun". His Instagram chip drops in **on top, lowered out of Instagram's top bar** (y 196–346, 840 wide, like reel2 v3's DM banner): avatar, xondamir.ai, Xondamir Xolmurodov, blue "Obuna boʻlish". The wizard pops in from a pixel puff **on the wall right of his head** (mirrored, wand pointing at the chip) and zaps the button on "obuna": "Obunadasiz ⌄", ring burst, wizard hop. "*menga*" + **OBUNA** (yellow + glow) under the chin, held to the end |

Time per layout: split 43 %, take 33 %, full 15 %, white 9 %.

## Layout (px)

- Same as reel1 v2:
  - split window x 78–1002, top 1300, footage 1:1
  - card box x 117–963, top 240
  - takeovers centred on y 900, chapters centred
  - captions: 1045 (split), 1000 (full, with halo)
- **Footage offset:** `OX_SPLIT = 540 − 561` (reel3's head centre median x is 561; the hair top is at 357–399).
- **Hook (split):** title baseline 300, box top 322; picker `HOOK_BOX` (138, 480, 804), 486 base units tall (y 480–946); caption 1045.
- **Save beat:** wizard feet at (742, 1712), 230 px tall. The wand tip is at (0.899, 0.354) of the sprite and is rotated with the pose.
- **CTA:**
  - Instagram chip x 120–960, y 196–346
  - button `BTN` (700, 238, 232, 66)
  - wizard feet (930, 770), mirrored
  - "menga" baseline 1043, OBUNA 1236

## Build

- **`render.py` is generated:** `python assemble.py` = `part_head.py` (timeline, SFX, look, phrase plan) + reel1's shared kit, taken by line range from `_work/reel1/render.py` with 4 small patches + `part_body.py` (reel3's cards and scenes) + reel1's motion-blur/io. **Edit the parts, then reassemble.**
- **Matte:** `prep.py matte` (RVM, 161 s), `matte/` + `head.json`.
- **Assets:**
  - `assets/mascot.png` = `emojis/claude-mascot3.png` cropped (wizard)
  - the Claude logo, Telegram avatar and plate are reel1's copies
- **Sounds:** `sfx.py` is reel2's (adds ticks, kaching, thump, error, notify). 46 sounds, peak −24.7 dB (a first pass had 59 and was trimmed).

## Rules from reel2 v3 applied here

reel2's session (same evening) recorded new standing rules while this reel was in progress. The first full render had the hook on his full video and the Instagram chip low over his chest, so it was stopped and redone:
- the hook is the reference split (title on the plate at 300, card under it, him in the window)
- Instagram crops the top ~190 px and covers the bottom, so banners go on top, lowered to y 196, ~840 wide

## Lessons

- **Gemini credits can run out:** check before relying on it. Whisper large-v3 in Uzbek gives a usable rough text for a 46 s clip; correct it by hand, then MMS-align.
- **"Not AI slop" for a product's cards:** take the product's own paper, ink and type, and keep meters and charts flat. No emoji, no gradients inside the cards.
- **A chapter caption shouldn't start a phrase the next cut swallows:** "har" alone in the chapter got cut, so the chapter caption became "Sonnet modeli har kuni".
- **Growing content needs a clip:** the thinking box grows with its steps, so the steps are clipped to the box.
- **Re-read the shared rules before the full render:** reel2's session changed the reels hook and banner rules while this reel was in progress, and the first full render had to be stopped.
- **Preview in three passes:**
  1. layout times across the reel
  2. motion-only times (pushes, glides, sparks)
  3. full-resolution crops of the cards
  Pass 3 caught the gauge labels sitting on the arc, the stamp covering the role line, the `<` gap after the fix, and step 3 spilling out of the thinking box.
- **Trim the sound before showing it:** the first pass had 59 sounds. Cutting stacked sounds (< 0.1 s apart), typing under short text and per-item ticks brought it to 46.
- **Fragile build:** `assemble.py` pulls reel1's kit by line range. For reel4, copy reel3's assembled `render.py` instead.
- **Sprite pointing:** to make a sprite point the other way, mirror it with `scale(-1, 1)`, flip the rotation sign, and mirror the anchor (`wiz_tip(pose, m=-1)`). Popping in from a pixel puff (`pop=True`) lets a critter appear on the wall without crossing his body.
