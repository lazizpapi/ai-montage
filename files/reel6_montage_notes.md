# Reel 6 (`sources/REELS/03.11/3.mp4`): montage notes

**Topic: Claude Code's `/advisor` command.** The cheap model (Sonnet) does the easy work: renaming files, reading a file, changing a button's colour. When a hard task comes, it calls Opus on its own. Opus plans (how the database should work, how to add the new feature) and acts as the manager. So you spend Opus only on what matters and save your limit. To use it, type `/advisor` in Claude Code and pick Opus. There's no spoken CTA; it ends on "boʻldi".

This is the sixth reel in the REELS style and the first from the 2026-11-03 batch (03.11/1 = reel4, /2 = reel5, /3 = reel6). The kit is reel3's assembled `render.py`.

## Output

| File | Contents |
|---|---|
| `output/REELS/reel6_montage.mp4` | voice + 38 synthesized sounds |
| `output/REELS/reel6_montage_no-sfx.mp4` | voice only |

**Specs:** 1080×1920, 29.97 fps (30000/1001), 38.10 s (1142 frames), H.264 CRF 16 bt709, AAC 48 kHz stereo (256k with sfx; the no-sfx version copies the source's 317k track). There's no music: the user adds it. **The voice peaks at 0.0 dB in the source itself** (not the usual −1.5); the sfx don't raise it.

**Mux:** the bundled ffmpeg drops the bt709 primaries/transfer tags on encode, so both muxes re-tag losslessly with `-bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1`. The sfx mux runs **without `-shortest`**: with it the output lost its last frame (1141). `amix duration=first` already ends the audio with the voice.
**Source:** 2160×3840 HEVC (the first 4K reel footage), decoded scaled to 1080×1920 with lanczos, as reel4 does.

## Brief and decisions (2026-11-03)

- **The brief:** "watch this reel, get ideas and how we can montage it". I gave a beat plan plus 4 questions, and the user answered "Yes, build it" without answering the questions, so the defaults stand:
  1. **Captions:** "a oddiy *ishlovchilar* uchun" is shown as "ishlar" (the aligner gave the word only 0.26 s) and "savollar*dan*" as "savollarda". Also: "Claude kodga" → "Claude Code’ga", "slash advisor" → "/advisor", "Claude ga" → "Claude’ga". `transcript_mms.txt` keeps the raw alignment.
  2. **The `/advisor` menu** is rebuilt in Claude Code's select-menu style (no screenshot was supplied): "Advisor modelini tanlang", 1. Oʻchiq / 2. Sonnet 5.5 / 3. Opus 5.5.
  3. **Versions:** Sonnet 5.5 / Opus 5.5, as in reel3.
  4. **Ending:** the "✓ BOʻLDI" stamp on the last word. No Instagram chip, no mascot.
- **Accent:** Claude orange `#D97757` (on dark `#F09676`). The Claude cards use claude.ai's cream paper with Source Serif 4 names, as in reel3; the terminals are Claude Code's dark look.
- **Words:** Gemini 3.1 Pro worked again (credits back), then `align_mms.py`.

## Timeline

Constants are at the top of `_work/reel6/render.py`. The source has jump cuts at frames 122, 163, 453, 575 and 720, and the layout cuts sit exactly on them (`at_frame`) so the jumps vanish. The other cuts land 2 frames before the clause.

| Time | Layout | Beat |
|---|---|---|
| 0.00–4.07 | **split (hook)** | "Limitni tejaydigan" + orange box "*buyruq*". A Claude Code card: `/ad` types on "buyruqni", then the rest of the name hides behind a frosted pill with a "?" on "yozish". A segmented **"Foydalanish limiti"** bar races 58 → 88 % (amber → red), gets a ring on "limitingizni", drains to 34 % green on "ancha tejab", and the "✓ limit tejaladi" pill lands on "qolasiz" |
| 4.07–5.44 | take | The terminal grows to a takeover: the pill bursts and **`/advisor`** types big (mono 54) on "/advisor"; autocomplete rows drop in (`/advisor` highlighted, `/add-dir`, `/agents`), ring on the first |
| 5.44–6.81 | full | "Xoʻp, bu oʻzi" / "*qanaqa* ishlaydi"; an orange "?" wobbles in on the wall right of his head (905, 640) |
| 6.81–8.61 | white | "Arzon model" / box "*Sonnet*" + reel3's model card (Sonnet 5.5: Tezlik 5, Kuch 3, Narx $). A ring on the one "$"; the "Ishchi" tag stamps on "Sonnet" (card dips) |
| 8.61–15.12 | take + push | The card glides up and grows an "Oson vazifalar" row (Fayl nomi / Faylni oʻqish / Tugma rangi pop on "vazifalarni"). **Push** on "Fayllar" to the Sonnet terminal, one tool line per object word:<br>• `Rename(utils.js)`: utils.js struck, → helpers.js types<br>• `Read(src/App.tsx)`: a read bar, "120 qator oʻqildi"<br>• `Update(Button.css)`: background swaps #9CA3AF → #D97757 and a live "Yuborish" button turns orange on "rangini"<br>✓ each; the status line's "limit" barely moves 12 → 17 % |
| 15.12–19.19 | split | "Toʻlov tizimini qoʻsh" types; a red **Qiyin** tag thumps in on "qiyin" (card shake). On "avtomatik", `advisor → Opus 5.5` + spinner and a dashed empty slot. The Opus node slides in on "Opus"; on "chaqiradi" a pulse runs Sonnet → Opus, Opus lights up, Sonnet dims, and the status line turns "Opus 5.5 · advisor" (ring) |
| 19.19–24.02 | take | Opus's plan board (cream): `users` + `orders` tables pop on "database", the link draws on "ishlashi"; a dashed "+ yangi" slot on "yangi" becomes `payments` (YANGI tag) on "funksiyani"; three skeleton rows type into the plan on "hammasini planlashtiradi" (✓ each), "✓ Reja tayyor" |
| 24.02–27.09 | full | The Opus chip drops in on top (y 200, above his hair) with a "Maslahatchi" tag that flips to an orange **Menejer** stamp on "menejer"; under the chin "*xuddi*" + **MENEJER** (yellow + glow) |
| 27.09–32.57 | take | "Advisor rejimi" two-lane card: Opus (*Menejer*) / Sonnet (*Ishchi*). The chips fly up from below into their lanes: Arxitektura, Database (on "muhim vazifalar"), Savol ("savollarda"); Fayl nomi / Oʻqish / Tugma rangi ("oddiy ishlar uchun"). Rings on "Opusdan" and "Sonnetdan". On "foydalanasiz" the **Limit sarfi** payoff: "Hammasi Opus’da" fills 16 red cells, while "Advisor bilan" stops at 6 (4 Sonnet grey-brown + 2 Opus orange); "✓ limit tejaldi" (ka-ching) |
| 32.57–38.10 | split | How to: `~/my-app $ claude` types on "Claude’ga", the welcome box appears on "oʻtib", `/advisor` types, the menu opens on "yozasiz", the highlight steps down to "3. Opus 5.5" on "Opus", ✓ on "tanlaysiz" and the status line reads "advisor: Opus 5.5". On "boʻldi" a green **✓ BOʻLDI** stamp slams on (card dips), held to the end |

Time per layout: take 48 %, split 36 %, full 12 %, white 5 %.

## Layout (px)

- Same as reels 1–3:
  - split window x 78–1002, top 1300, footage 1:1, `RAW_EDGE` 500
  - card box x 117–963, top 240
  - takeovers centred on y 900
  - captions: 1045 (split), 1000 (full, with halo)
- **Footage offset:** `OX_SPLIT = 540 − 580` (head centre median x 580; he sways 514–675 at the 5th–95th percentile). Hair top 352–400.
- **Hook:** title baseline 300, box top 322; the card `HOOK_BOX` (138, 480, 804), 486 base units tall.
- **Full shots:** the "?" bubble at (905, 640); the Opus chip `MGR` x 250–830, y 200–324; "xuddi" baseline 1016, MENEJER baseline 1160 (150 px).

## Build

- **`render.py`** is reel3's assembled renderer with reel3's cards replaced. Kept:
  - helpers, type, captions, card frame + beam, place / push / backdrop, split window + pop-out
  - the chapter + title, `card_model` (here with a task row instead of the week row)
  - the stamp (now generic: `stamp(label, icon)`)
  - the I/O
  
  New: `card_hook`, `card_adv`, `card_work`, `card_call`, `card_planb`, `card_lanes`, `card_setup`, `mgr_chip`, plus the small pieces `seg_bar`, `tease_pill`, `tool_dot`, `elbow`, `draw_poly`, `task_chip` and `stamp_k`.
- **Windows fixes** (the first reel built on the Windows machine):
  - the output surface is created as `kRGBA_8888` (Skia's N32 is BGRA on Windows, which swapped red and blue)
  - `grab()` seeks with `-ss` instead of `select=eq(n,…)` (which decodes 4K HEVC from frame 0 for every still)
  - mono = Consolas / Consolas Bold when SF Mono is missing
  - run Python with `PYTHONUTF8=1`, or `transcribe_gemini.py` dies writing ʻ in cp1251
- **Matte:** `prep.py matte` (reel4's onnxruntime RVM), 310 s for 1142 frames.
- **Sounds:** reel3's `sfx.py` unchanged. 38 sounds, peak −25 dB (the first pass had 43; I removed stacked sounds and repeated tick runs).

## Lessons

- **Cut on the source's own jump cuts.** Five layout changes sit on his edit points, so no jump is ever visible in the split window.
- **A tease pays off fast:** the frosted "?" pill hides the command for 2.6 s and bursts on the word that names it.
- **Draw flying items after every container they cross.** The lane chips flew under the Sonnet lane's white box until the chips were drawn in a second pass.
- **Clip sliding pieces to their card:** the Opus node poked outside the terminal while sliding in.
- **Fill the waiting space:** the plan board had an empty bottom half for 2 s, so it now shows skeleton rows that type in.
- **Check the frame count after every mux:** `-shortest` with a re-encoded audio mix cut one frame.
- **Parallel sessions share one CPU:** the full render ran at about 1 s/frame at first, then slowed to about 3 s/frame once reel4/reel5 started rendering 12 chunks at once (59 min in all, 20:07–21:06). If the machine is free, chunked rendering (`full OUT f0 f1`, as reel4 does) is faster.
