# 1 (Claude Code course, `sourses/caludec/`): what Claude Code is, three ways to run it (2026-11-23)

**Brief:** `/clusag-styling @sourses/caludec/1.mp4`, one session. The plan (`_work/1ccd/motion_scenario.md`) went out with
defaults; the user answered "1. yes 2. (the Antigravity logo) 3. (a screenshot of the app's Chat / Code switch) 4. draw 5–7. ye",
and added: *"`sourses/caludec/C8971_1-enhanced-v2.mp3` … is the audio for that montage video … make for this separate audio file
with the exact sfx"*. So there is a fourth deliverable: the enhanced voice + the same sfx as one audio file.

**Files:** source `sourses/caludec/1.mp4` (3840×2160, 29.97 fps, h264, **3817 frames, 127.36 s**, voice peak −1.3 dB, colour tags
unset). A new room (grey quarter-zip, a monitor with the Claude mark on the left, a pop-art poster and a lamp on the right, a
laptop low right). **Jump cuts 3.84, 7.61, 27.29, 52.89, 76.68, 81.78** (scdet 1.7–3.6, confirmed on before/after stills; 76.68
falls mid-sentence: "tushunishimiz ham | kerakmas"). Head + sway x ≈ 1500–2450, top y ≈ 130, chin ≈ 1050; his hands come up wide.
Pauses (RMS, 50 ms): 12.65–12.95, 46.05–46.30, 66.30–66.55, 109.55–109.80.

The user's assets (2026-11-23): `logos/antigravity.png` (240 px, real alpha; upscaled ×4 in `prep.py`: colours bled past the
edge and bicubic-upscaled, the alpha rebuilt sharp: ×8 bicubic + a 0.9 source-px blur, threshold, 2× box down → 748 px),
`creatives/claude-app-code-button.png` (197×58: the Claude app's dark switch, a chat icon and `</>` with Code selected; colours
(31,31,31) bar, (42,42,42) pill, (64,64,64) selected button, (183,183,183) / (242,242,242) icons).

Pipeline `_work/1ccd/`: `prep.py`, `render.py` (assembled once from `_parts/`: the timeline, 2.5cc's helpers copied as they
are, 1.1cc's monitor, the scenes, 2.5cc's frame code with a navigator overlay; edit `render.py` itself from now on),
`sfx.py` (2.5cc's synths), `render_chunks.py` (cost-balanced chunks, a pool), `deliver.py` (all four files + checks),
`make_text.py` → `text.json` → `align_mms.py` → `transcript.txt`, `whisper_segments.py` / `whisper_prompted.py` / `whisper_lang.py`,
`cutpairs.py` (before/after stills of candidate cuts), `motion_scenario.md`.

## Transcript

whisper large-v3 twice + ru / tr / kk, all through `_work/cld_heavy.py`; corrected by hand; MMS_FA. MMS agrees with every cut
("Chunki" 3.94, "Bu videoni" 7.70, "Biz" 27.46, "Xoʻp" 52.99, "kerakmas" 76.71, "okey" 81.89) and the 12.65 pause.

> Claude deganda judayam koʻpchilikning xayoliga Claude Code keladi. Chunki Claude sunʼiy intellektini tanitgan funksiyam xuddi
> mana shu Claude Code. Bu videoni koʻrganingizdan soʻng, siz Claude Code bilan xuddi kalkulyatordan foydalanganday
> foydalanasiz. Chunki Claude Code'ni mana shu videoda toʻliq noldan oʻrganib chiqamiz, uning har bitta funksiyasini, ishlash
> yoʻllarini va oxirgi kunlarda chiqaradigan har bitta yangiliklarini ham birma-bir koʻrib chiqamiz. Bu video qiziq boʻlishiga
> men sizga garantiya beraman, shuning uchun videoni oxirigacha koʻring. | Biz oʻtgan darslarimizda ham Claude'ni oʻzi toʻliq
> oʻrganib chiqdik. Uning ichida nimalar bor, uni qanaqa qilib foydalanish kerak, skill'i nima, plugin'i nima, connector'i nima,
> har bitta funksiyasining ichiga birma-bir kirib, ularni oʻrganib chiqdik. Endi, hozirgi darsimizda esa, oʻsha Claude degan
> sunʼiy intellektga yana bitta degan termin qoʻshiladi, va u termin Code. Yaʼni, biz oʻzi bugun oʻrganadigan, va keyingi
> darslarimizda ham koʻproq ichiga kirib oʻrganadigan funksiyamiz bu Claude Code boʻladi. | Xoʻp, Code deganda judayam
> koʻpchilikning xayoliga dasturlash, IT keladi, lekin biz kursimizda umuman hech qanaqa kod yozishni oʻrganmaymiz, balki oʻsha
> kodlarni Claude yozadi, va oʻsha kodlarni qanaqa qilib toʻgʻri yozdirishni biz oʻrganamiz desak ham boʻladi. Chunki biz oʻsha
> kodlar orqali oʻzimizning agentlarimizni yarata olishimiz mumkin, oʻzimizning shaxsiy assistentlarimizni xuddi shu kodlar orqali
> yasaymiz, lekin biz u kodlarni tushunishimiz ham | kerakmas, va u narsalar judayam oddiy boʻladi, darslarni kuzatib borsangiz,
> hammasini tushunasiz. | Okey, oʻzi Claude Code'ni ishlatishning uch xil yoʻli bor. Birinchisi bu Claude'ning oʻzi ilovasi
> orqali. Biz oʻtgan darslarimizda ham oʻsha Claude ilovasini yuklab olgandik, va oʻsha yerda, tepadagi burchak qismidagi Code
> degan funksiyasini, oʻsha icon'ini bosish orqali biz Claude Code'imizni ochishimiz mumkin. Va yana ikki xil yoʻli bor.
> Birinchisi bu terminal orqali, yaʼni CLI deyiladi. Bu sizning kompyuteringizga toʻliq oʻrnatiladi, va oʻsha Claude oʻzi sizning
> kompyuteringizga oʻrnatilib, oʻsha terminal orqali siz Claude Code'ni boshqarsangiz boʻladi. Va uchinchi yoʻli bu IDE'da
> extension orqali, u VS Code yoki Antigravity extension'i boʻlishi mumkin. Unda biz qolgan ikki xil yoʻlini keyingi darsimizda
> koʻrib, ustanovka qilib, sizga koʻrsatib beraman, toʻliqroq. Lekin bugun keling, biz Claude Code'ni oʻzi ilovasidan, yaʼni Claude
> ilovasidan ishlatib koʻramiz.

Unsure: "uni qanaqa qilib foydalanish kerak" (31.8; whisper "xana xifadilanskiri", kk "қана қықпайданыланшы керек"), "IDE'da"
(110.9), "ustanovka" (119.2) — none on screen. **"Antigravity"** (113.9) was confirmed by the prompted whisper ("Anti-Gravity"),
ru "Anti-Grad", tr "Antigrade", kk "әнтиграити", and the user sent its logo.

## Look

The clusag look (`skills/clusag-styling/SKILL.md`) as in 1cld–9cld and the claude-course clips, on `_work/clusag_kit`.
New pieces:
- **Claude Code's mark** (`cc_mark`): a dark terminal squircle, an orange `>` and a cream `_`, Claude's tile as a badge on its
  corner (no badge where it plays "the Terminal app"). **Its terminal** (`term_window`): dark, three dots, Claude's tile +
  orange "Claude Code" in the title bar; the welcome box drawn as the CLI's own: an orange-edged box, "✻ Welcome to Claude Code!"
  in Consolas; a `>` prompt with an orange caret.
- **The user's Chat / Code switch** (`mode_switch`, from their screenshot ×3) in the top-left corner of a **dark Claude app
  window** (`app_window`: bar, sidebar with the orange new-chat +, the chat view or the Claude Code view).
- A drawn **calculator**, **puzzle piece** (Plugins), **`</>`**, **download** glyph, **star**, **play / pause**.
- A **dark code editor** (`ide_window`, VS Code's layout in neutral greys, the Install button in Claude orange) and Claude Code's
  panel docking on its right.
- B4's **navigator**: three tiles at the top (1 Claude ilovasi · 2 Terminal (CLI) · 3 IDE extension), "?" until named, the
  current one orange, 1 ✓ once the app opens Claude Code; drawn over the pushes (not pushed with them).
- ≈ **83 % B-roll** (105 of 127.4 s). Flat colours; the only non-Claude colours are the code syntax bars on dark (muted orange,
  cream, green, tan, blue) and the VS Code / Antigravity logos.

## Timeline

| Time | Word | What happens |
|---|---|---|
| 0.06–7.20 | F0 | card right: Claude tile + serif **Claude** (0.06); a dotted line down on "xayoliga" (1.90); Claude Code's mark + **Claude Code** on "Claude Code" (3.02); the card grows, an orange **★ Claude'ni tanitgan** pill on "tanitgan" (5.40); the mark rings on the second "Claude Code" (6.98). The 3.84 cut passes under the card |
| 7.20–27.29 | B1 | window-in 7.20–7.98 (the 7.61 cut inside it). **Calculator page:** "Bu video" bar on "Bu videoni" (7.70), fills over "koʻrganingizdan soʻng" (7.84–8.70), ✓; Claude Code's terminal on "Claude Code" (9.24), `claude` types, the welcome box opens; the calculator on "kalkulyatordan" (10.50), 2 + 2 = 4 pressed 10.62–11.30; an orange **=** on "foydalanganday" (11.20); the reply lines (11.40); ✓ both on "foydalanasiz" (11.96). **Push 12.80 → the course:** Claude Code header (13.44); the bar + **Toʻliq** flag on "toʻliq" (14.98), **0** on "noldan" (15.40), fill on "oʻrganib chiqamiz" (15.76–16.40), the flag goes orange ✓; **Funksiyalari** (17.42, five rows), **Ishlash yoʻllari** (18.02, three numbered rows), the third card's calendar on "oxirgi kunlarda" (19.08), **Yangi** tags drop on "chiqaradigan" (19.76), its title **Yangiliklari** on "yangiliklarini" (20.74); a ✓ down all eleven rows on "birma-bir koʻrib chiqamiz" (21.82, 0.075 s apart). **Push 23.05 → the player:** a dark player with the Claude Code thumbnail; it plays on "qiziq" (23.64); the **Garantiya** stamp on "garantiya" (24.68); the playhead to the end on "videoni oxirigacha" (26.00–26.50), ✓ (26.55); window-out 26.74–27.29 |
| 27.29–30.30 | F1 | card right: **Oʻtgan darslar**, Claude on "Claude'ni" (28.96), ✓ on "oʻrganib chiqdik" (30.05) |
| 30.30–52.89 | B2 | window-in 30.30–31.08. **The Claude box** on "ichida" (30.85); three dashed slots on "foydalanish" (32.27); **Skills** (33.24), **Plugins** (33.95), **Connectors** (34.73), an orange "?" on each "nima" (33.65 / 34.45 / 35.25); **Projects · Inkognito · Avtomatizatsiya** on "har bitta funksiyasining" (35.77); the magnifier frames each tile's icon in turn (36.77 + 0.24 s each), a ✓ behind it, **N / 6** → green **6 / 6** (38.2); held to 40.45. **Push 40.45 → Code:** **Bugungi dars** on "darsimizda esa" (40.70); Claude's tile + serif **Claude** on "Claude" (41.15); a dashed slot + "+" on "yana bitta" (42.85), the "+" goes orange on "qoʻshiladi" (44.21); **Code** drops in orange on "Code" (45.71); the title glides up on "Yaʼni" (46.35); the staircase: **Bugun** (47.25), three dashed steps + **Keyingi darslar** on "keyingi darslarimizda" (48.27), an orange arrow down the steps' outer corners on "koʻproq ichiga kirib" (49.27–49.95), Claude Code's mark on every step on "Claude Code" (51.77); window-out 52.34–52.89 |
| 52.89–60.10 | F2 | card left: `</>` **Code deganda** (53.02); **Dasturlash** (55.35), **IT** (56.23); **Kursimizda** (57.89); **Kod yozish** (59.05) struck red + ✗ on "oʻrganmaymiz" (59.59) |
| 60.10–76.68 | B3 | window-in 60.10–60.88. **Claude writes:** a big Claude Code window on "balki" (60.45); twelve lines of code write behind Claude's orange tagged cursor on "Claude yozadi" (61.65–63.40); a **Siz** tile on "va oʻsha kodlarni" (62.75); a prompt flies from Siz into the input line on "toʻgʻri yozdirishni" (63.71), every line ✓ + **Toʻgʻri** (64.30); **Oʻrganamiz** under Siz on "biz oʻrganamiz" (64.79). **Push 66.40 → agents:** the code window small on the left; a dashed slot + "?" on "oʻzimizning" (68.09); code blocks fly in and build the **Agent** card on "agentlarimizni" (69.09), ✓ on "olishimiz" (69.75); the second slot (70.49), **Shaxsiy assistent** (71.19), ✓ on "yasaymiz" (73.99); the code window greys under a grey "?" on "u kodlarni tushunishimiz" (75.61); window-out 76.13–76.68 |
| 76.68–81.45 | F3 | card right, growing a row at a time: **Kodni tushunish** struck red + ✗ on "kerakmas" (77.00); green **Oddiy** (78.61); **Darslarni kuzating** (79.47); green **Hammasini tushunasiz** (81.20) |
| 81.45–end | B4 | window-in 81.45–82.23 (the 81.78 cut inside it). **3 ways:** orange **Claude Code'ni ishlatish** (82.40); a big serif **3** on "uch" (83.51) gliding left (83.72); three dashed numbered rows on "xil yoʻli bor" (83.80–84.10); row 1 lights on "Birinchisi" (84.27) and fills **Claude ilovasi** on "ilovasi" (85.77). **Push 86.30 → the app** (the navigator fades in): Claude's icon with a download ring that fills on "ilovasini yuklab olgandik" (88.13–88.85), ✓; it opens into the dark app window on "oʻsha yerda" (89.86); an orange outline round the corner switch on "tepadagi burchak" (90.39); `</>` goes orange on "Code degan" (91.81); your cursor travels (92.38) and clicks on "bosish" (93.83); the selection slides to Code and the window becomes **Claude Code**; nav 1 ✓ on "mumkin" (96.22). **Push 96.65 → CLI:** nav 2 and 3 ring on "ikki xil" (97.38); a computer; a **Terminal** app on its desktop + nav 2 **Terminal (CLI)** on "terminal" (98.82); **CLI** chip on "CLI" (100.08); the installer fills on "kompyuteringizga toʻliq oʻrnatiladi" (101.76–102.92) → **Oʻrnatildi** ✓; Claude's tile flies onto the dock on "Claude oʻzi" (104.84–105.60), ✓ on "oʻrnatilib" (106.14); the terminal opens from the dock on "terminal orqali" (106.84): the welcome box; **Papkamdagi fayllarni tartiblab ber** types on "siz Claude Code'ni boshqarsangiz" (107.86–108.70), the reply lines, ✓ on "boʻladi" (109.22). **Push 109.55 → IDE:** nav 3 **IDE extension** on "IDE" (110.86); the Extensions panel on "extension" (111.62), "claude code" in its search, the **Claude Code / Anthropic** row; your cursor clicks **Install** on "orqali" (112.36) → Installed; Claude Code's panel docks right (112.62); the **VS Code** logo (113.06), **yoki** (113.60), the **Antigravity** mark (113.90). **Push 115.70 → next lesson / today** (the navigator fades out): the three rows (1 ✓); rows 2 and 3 ring on "qolgan ikki xil" (116.70); **Keyingi dars** slides in on "keyingi darsimizda" (118.00), rows 2 and 3 fly into it (118.30 / 118.50, count 2), a download mark on each on "ustanovka" (119.24); row 1 glides to the centre with **Bugun** on "bugun" (122.22); it rings on "Claude ilovasidan" (125.48); the user's switch lands on it, Code lit, on "ishlatib koʻramiz" (126.38). **Held to the last frame** |

## Defaults (sent with the plan; the user answered yes to all)

1. Names: `_work/1ccd/`, `output/claude-code/1_montage.mp4` + `1_montage_no-sfx.mp4` (+ the two audio files below).
2. Opens on his face (no greeting in the clip); ends held on "Bugun: Claude ilovasi" with the Code switch lit — the next clip
   can open on it (`render.py still 127.33`).
3. The extra topics on the "har bitta funksiyasi" row: **Projects · Inkognito · Avtomatizatsiya** (the cld lessons).
4. Nothing invented: no versions, prices or counts he doesn't say (6 / 6 and the 3 ways are what's drawn / said).
5. **My wording on screen:** Bu video · Toʻliq · Funksiyalari · Ishlash yoʻllari · Yangiliklari · Yangi · Oʻtgan darslar ·
   Skills · Plugins · Connectors · Projects · Inkognito · Avtomatizatsiya · Bugungi dars · Bugun · Keyingi darslar ·
   Code deganda · Dasturlash · IT · Kursimizda · Kod yozish · Siz · Toʻgʻri · Oʻrganamiz · Agent · Shaxsiy assistent ·
   Kodni tushunish · Oddiy · Darslarni kuzating · Hammasini tushunasiz · Claude Code'ni ishlatish · Claude ilovasi ·
   Terminal · Terminal (CLI) · CLI · Oʻrnatilmoqda / Oʻrnatildi · IDE extension · EXTENSIONS · Install / Installed ·
   Anthropic · yoki · Keyingi dars; the typed `claude`, "claude code" and **"Papkamdagi fayllarni tartiblab ber"**.
   His words as labels: Claude'ni tanitgan, Garantiya, Code.
6. The app's switch sits in the window's **top-left** corner (the screenshot doesn't show which corner).
7. Claude Code's terminal is drawn (the user: "draw"), not a screenshot.

## Sound

137 sounds (`render.SFX`), 1.08 per second, loudest −26.0 dB: swish on the 7 window moves, the 8 pushes and the big glides;
pop on arrivals; click on the calculator keys, Play, the Code button, the extension icon, Install and the final switch; tick
on counted rows, the "?" marks, the lens; thump on "Claude Code" (F0), the "=", the stamp, "Claude", **Code** into its slot,
the big **3**; ding on each ✓ moment; scratch under the two red strikes. Voice untouched.

**The enhanced-voice audio** (the user's request): `sourses/caludec/C8971_1-enhanced-v2.mp3` (48 kHz stereo mp3, 127.345 s,
peak −6.2 dB, mean −22.8 dB) runs **1235 samples (25.7 ms) late** against the video at 5, 40, 80 and 120 s alike (cross-correlation
with the source's own audio). `deliver.py` drops those samples, pads the end to the video's 6 113 307 samples, and mixes in
`sfx.wav` lowered by the measured voice RMS ratio so the balance matches the montage → `output/claude-code/1_enhanced+sfx.wav`.
`1_sfx_only.wav` is the sfx alone at the montage's level.

## Render and checks

- Measured frame costs (one process, 2026-11-23): a window move ≈ 11 s (8 samples), a push ≈ 9 s, the app window under the
  cursor ≈ 5.6 s (4 samples), a page ≈ 0.3–0.9 s, a face frame ≈ 0.1 s; ≈ 95 CPU-min in all. `render_chunks.py` cut 12 chunks of
  equal estimated cost and ran **6 at a time** (20:36 → 20:58, **22 min** for 3817 frames), then the concat join.
- **Memory:** each chunk held ≈ 0.9 GB Python + ≈ 1.9 GB x264 + ≈ 1.1 GB decoder (≈ 3.9 GB, not the 2 GB measured on 2.5cc);
  6 at once left ≈ 1 GB physical free and 0.6–2 GB commit free, with the system-managed pagefile on D: paging out (≈ 600–1000
  pages/s written, ≈ 9 read: no thrashing). Five at once is the safer number for a clip like this.
- Both videos: 3817 decoded frames, 127.3606 s like the source, 3840×2160, 30000/1001, bt709 tags, AAC 48 kHz stereo; voice peak
  −1.2 dB with sfx, −1.3 dB without (the source −1.3).
- Untouched frames against the source (Y, frame i / i+1): frame 1 (0.03 s) 3.13 / 5.11; frame 840 (28.03 s, left 1400 px beside
  F1's card) 2.86 / 3.13: aligned, the usual grain level.
- Chunk seams (mean Y difference across the seam / the pair before it): 394|395 0.00 / 1.03 (face), 793|794 0.06 / 0.02,
  975|976 0.24 / 0.24, 1395|1396 3.00 / 2.59 (the title glide), 1811|1812 19.86 / 18.36 (B3's window-in), 2073|2074 0.71 / 0.40,
  2449|2450 17.45 / 15.54 (B4's window-in), 2605|2606 0.06 / 0.01, 2805|2806 0.03 / 0.02, 3156|3157 0.27 / 0.31, 3471|3472
  13.18 / 7.46 (inside PUSH12: the pairs 3466–3479 run 0.0, 0.7, 1.9, 4.1, 7.5, 13.2, 19.5, 24.8, 28.7, 27.2, 16.1, 6.2, 4.4, a
  smooth ease): continuous. `prev/final_sheet.jpg` from the delivered file shows both sides of every seam.
- **The enhanced voice:** after the 1235-sample shift its correlation with the source voice is 0.94–0.95 at lag 0 against
  ≈ 0.1 at ±5 ms (10, 60, 110 s); it is 6.7 dB quieter (RMS on voiced samples), so the sfx in `1_enhanced+sfx.wav` are 6.7 dB
  lower than in the montage (their peak −32.7 dB under the voice's −6.2 dB). Both wavs: 6 113 307 samples = 127.3606 s, 48 kHz
  stereo 16-bit.
- Checked on stills, contact sheets at full size, a decoded frame of a finished chunk and the final sheet; **not watched in real
  time, the mixes not listened to**.

## Feedback

(none yet)
