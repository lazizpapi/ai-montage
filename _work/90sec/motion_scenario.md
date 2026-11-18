# 90sec: motion scenario, v2 (modern look)

**Built 2026-11-03** in the user's pick, the B + C mix (light stage + a colour page per letter). The final times, layout and wording are in `files/90sec_montage_notes.md` and the constants at the top of `render.py`; small changes from this proposal: the "kofe post" box appears first in P3, the role reel stops on 🙋 at 32.33, the ✓ on the end card lands on "kerak" 90.28.

Source: `sources/90sec/90sec.mp4`, 3840×2160, 29.97 fps, 90.76 s, voice peak −1.4 dB. One locked-off take in the clvid room (pink light this time) with jump cuts at 4.70, 8.44, 11.11, 16.12, 20.42, 23.36, 26.83, 32.93, 36.94, 41.61, 43.61, 47.61, 53.29, 58.19, 60.26, 68.27, 72.81, 74.91, 78.45, 81.58, 83.95.
Words: `transcript.txt` (whisper large-v3, corrected by hand, MMS candidate scoring, MMS_FA times; Gemini is still out of credits).

**v1 (hand-drawn sketchbook, ink + marker, speech-bubble mascot) was rejected mid-build:** "kids' cartoon style … it has to be cool, modern, not AI slop". Kept from v1: the beat plan, the colour per letter, the prompt that grows row by row. Dropped: paper, ink, the mascot, the drawn café.

## Look (three options rendered, same moment: `prev/look_A_dark.jpg`, `look_B_light.jpg`, `look_C_colour.jpg`)

- **A Graphite** (recommended): near-black stage `#0E0F12` with film grain, white Inter Display, dark composer like a real AI app.
- **B Light**: warm off-white `#F4F3EF`, black type, white composer with a soft shadow.
- **C Colour**: each letter's section takes its own full-bleed colour (R coral, K amber, I teal, F blue), white + black type.

Shared system:
- One colour per letter, everywhere: R coral `#FF6B4E`, K amber `#F5B028`, I teal `#1EB296`, F blue `#4070EC`.
- Type: Inter Display ExtraBold for the hero words, Inter for UI (both cover Uzbek ʻ).
- Each section title is the word built from its letter: a huge coloured **R** + "ol" → **R**ol; **K**ontekst, **I**nstruksiya, **F**ormat.
- Icons: 3D emoji (Microsoft Fluent, MIT) and the user's Apple-style icons (`emojis/coffee.png`), bare and big with a soft shadow, no tiles, no labels.
- The spine: one prompt composer (rows R, K, I, F; empty rows dashed) that fills as he dictates his example, then gets sent.
- FIKR navigator: four small letter tiles top-left on every B-roll, the current letter lit.
- No glow, no neon, no purple. Motion blur on every push and slide.

## Beats

| # | Time | Words | B-roll / face | What happens |
|---|---|---|---|---|
| H1 | 0.00–4.70 | "Bor-yoʻgʻi **90** sekund … **toʻgʻri prompt** … **oʻrganib olasiz**" | face | "90" + "sekund" right of the head with a ring that starts draining (0.68); a small composer pill types "toʻgʻri prompt" left of the head (2.70–3.24); ✓ on "olasiz" (4.26) |
| P1 | 4.70–8.32 | "**90 foiz odam** xuddi **Google**'ni ishlatganday ishlatadi" | B-roll | on the jump cut the footage shrinks into a rounded window and flies out left; a 10×10 waffle chart fills 90 squares in a wave as the counter rolls to 90 % (5.56); a rebuilt Google search bar types "kofe post" (6.94); on "ishlatganday" (7.30) it morphs into an AI composer, same two words, sent on "ishlatadi" |
| P2 | 8.54–10.90 | "… xohlagan javobni **bermaydi**" | B-roll | the AI's bland reply slides in (generic text + grey stock-like cup); on "bermaydi" (10.48) it greys out and a red ✗ stamps on with a small shake |
| P3 | 11.20–16.02 | "koʻrsatma undan aniq **nimani xohlayotganingizni** toʻliq ochib **bermasligi**" | B-roll | left: the picture in your head, sharp (cup, students, "Yangi taʼm", Instagram) builds on 13.34–14.78; middle: the tiny "kofe post" box; right: what the AI got. The details fly at the box, bounce off and drop; the right card shows only a blurred grey cup + "?" (14.92–16.02) |
| H2 | 16.12–20.40 | "**koʻrsatma**, yaʼni **prompt** … **bitta soʻzni** eslab qolsangiz" | face | "koʻrsatma = prompt" types left (16.50, 17.32); a big "1" + "ta soʻz" pops right (18.80) |
| T1 | 20.40–25.60 | "Bu soʻz esa **FIKR**. **F, I, K, R.** … **oxirgi** harfidan boshlaymiz" | B-roll | hard cut on "esa": F I K R slam in huge (21.06); each hops on its spoken letter (21.88, 22.34, 22.66, 22.96) and gets an empty word slot under it; on "oxirgi" (24.26) F I K dim, an arrow points to R; on "boshlaymiz" (25.04) the camera dives into the R |
| R1 | 25.60–32.93 | "R harfi, **rol**. … **kim** boʻlib javob bersin? **Doktor**mi, **oʻqituvchi**mi, **SMM**…, **oʻrtogʻ**ingizmi" | B-roll | "ol" types after the R (26.50); the question types under it; R's own move, a **role reel**: a drum of 3D role icons spins and clicks to a stop on each name: 🧑‍⚕️ 28.92, 🧑‍🏫 29.58, 📣 30.30, 🙋 31.98 |
| H3 | 32.93–36.94 | "… qaysi **tonda** gapirishini aniqlashtirib oladi" | face | right of the head: a "Rasmiy ↔ Samimiy" slider; the knob sweeps on "tonda/gapirishini" and settles on "aniqlashtirib"; a sample chat bubble above it changes tone with the knob |
| R2 | 36.94–41.57 | "Misol uchun … «**Sen tajribali SMM mutaxassisisan**» deb **yozdim**" | split | the footage shrinks into a video-call tile on the left (he keeps talking); the composer on the right; the R row types word by word on his words (38.97–41.01); 📣 pops at the row's end on "SMM"; ✓ on "yozdim" |
| K1 | 41.69–47.63 | "Keyingi harfimiz bu **K**, **kontekst**. … **kimligingizni** va **nimaga** …" | B-roll | the tile slides out; a giant K, "ontekst" types after it (43.07); two question chips pop: 🙋 "Kimsiz?" (44.51), 🎯 "Nimaga?" (45.47); on "yozasiz" both slide down into the composer's dashed K row |
| H4 | 47.61–53.29 | "koʻproq **maʼlumot** berasiz, … **yaxshiroq tushunib** oladi" | face | right of the head: a grey 💡 inside a ring; three context chips (📍 Joy, 👥 Mijozlar, 🎯 Maqsad) drop in on 48.09 / 48.77 / 49.19, each adds a third of the ring; on "yaxshiroq tushunib" (52.25) the ring closes and the bulb turns on (colour, not glow) |
| K2 | 53.29–58.13 | "«**Toshkentda** kichik **kofexonam** bor va mijozlarim **talabalar**» deb yozdim" | B-roll | K's own move, **the pull-back**: tight on the 3D coffee cup alone; "Toshkentda" (54.47): pull back onto a clean vector map with a Tashkent pin; "kofexonam" (55.31): the cup becomes a café pin with a maps-style place card; "talabalar" (56.91): 🧑‍🎓 🎒 💻 pop around it; the composer bar under it types the K row on his words, ✓ on "yozdim" |
| I1 | 58.19–62.27 | "Uchinchi harfimiz **I**, **instruksiya**. … **vazifangiz**" | B-roll | I's own move: the I is a giant **text cursor** that blinks twice, then "nstruksiya" types out of it (59.53); a task card with an empty checkbox slides in on "vazifangiz" (61.65) |
| H5 | 62.26–68.27 | "nima qilib bersin? **Yozsin**mi, **chizsin**mi, nimadir **yasab** bersinmi? Shuni **mana shu joyda** yozasiz" | face | ✍️ (64.29), 🎨 (64.99), 🛠 (65.95) twist-pop around the head; on "mana shu joyda" (67.19) a composer pill rises under the chin and the three icons fly into its I row |
| I2 | 68.27–72.73 | "«**Yangi kofe taʼmi** uchun **Instagram post** yozib ber» deb **yozdim**" | B-roll | the whole composer full screen, tilted, straightening; R and K rows filled, the I row types on his words; Instagram glyph at the row's end on "Instagram" (70.93); ✓ on "yozdim" |
| F1 | 72.91–78.37 | "oxirgi harf, **F**, **format**. AI beradigan **javob qanaqa koʻrinishda** va **qancha uzunlikda**" | B-roll | F's own move: the F's three strokes slide apart into a page layout, "ormat" types after it (74.31); the answer card morphs on the beats: paragraph (75.83) → list (76.11) → table (76.47) → Instagram post shape; a Qisqa / Oʻrta / Uzun switch moves to Qisqa on "uzunlikda" (77.57) and the caption collapses from 8 lines to 4; the composer's F row types alongside |
| F2 | 78.51–81.57 | "agar … **referens** boʻlsa, **oʻshani joylaysiz**" | B-roll | a reference post slides in on "referens" (79.89); on "joylaysiz" (81.11) it shrinks into a 📎 attachment chip that drops into the composer |
| PAY | 81.61–83.87 | "sunʼiy intellekt siz **xohlagan natijani chiqarib beradi**" | B-roll | pull back to the full composer (all four rows + 📎); a cursor clicks send (81.61); the composer slides away and a rebuilt Instagram post builds in (82.71): café account, the coffee picture, caption, hashtags; likes roll up and hearts pop on "chiqarib beradi"; ✓ |
| H6 | 83.95–88.15 | "sizga **aqlli model** kerak **emas**" | face | left of the head: a model-picker pill "👑 Eng aqlli model ▾" (86.97); struck through and dimmed on "emas" (87.83) |
| END | 88.27–90.76 | "balki unga **toʻgʻri koʻrsatma** berishingiz kerak" | B-roll | the end card slides up over him: the FIKR title from T1 again, now with every slot filled (Format · Instruksiya · Kontekst · Rol); ✓ on "kerak" (90.31); held to the end, screenshot-able |

About 62 s of B-roll (68 %), 29 s of his face with overlays (32 %).

## My wording (not his), to confirm
- The Google-style query: "kofe post".
- The bland reply: "Kofe — hayotimizning bir qismi. Har kuni kofe iching! #kofe".
- Tone samples: "Assalomu alaykum, hurmatli mijoz." ↔ "Salom! Qalaysiz? 😊".
- Chips: "Kimsiz?", "Nimaga?", "📍 Joy", "👥 Mijozlar", "🎯 Maqsad".
- The F row (he gives no example for F): "Post shaklida, 5 qatordan oshmasin, uslubi — referensdagidek."
- The Instagram post (account name, caption, like count) and "Eng aqlli model".
- On screen his quotes are in standard spelling ("Sen", not the spoken "San").

## Sound (draft)
About 35 quiet sounds: a soft whoosh on every window move and stage change, light key ticks under typed rows, a pop per icon, a clunk per reel stop, a thud on the FIKR slam, a ding per ✓, a send swish, small pops on the hearts. Peaks −26 to −32 dB, voice untouched.
