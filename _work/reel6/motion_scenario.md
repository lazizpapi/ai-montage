# reel6: motion scenario (approved 2026-11-03: "Yes, build it"; the 4 questions went unanswered, so the defaults stand)

As built, the differences from the draft: the lane chips are "Arxitektura / Database / Savol" and "Fayl nomi / Oʻqish / Tugma rangi" (they had to fit the lanes); the plan board shows skeleton rows from the start; 38 sounds. The as-built timeline is in `files/reel6_montage_notes.md`.

Source: `sources/REELS/03.11/3.mp4`, **2160×3840** HEVC (4K this time), 29.97 fps, 38.10 s (1142 frames), Uzbek. First and last frames are clean; he talks from frame 0 and the last word ends at 37.97.
Set: a new room. Purple/teal brick wall, lit blinds on the left, a Claude-logo lightbox on the shelf, a grey quarter-zip and a DJI mic. His head sways a lot left and right (the window framing follows `head.json`).
Jump cuts already in the source: **4.07, 5.44, 15.12, 19.19, 24.02**. The layout cuts below land on them, so they're hidden.

Output: 1080×1920 like reel4 and the series (the source is decoded scaled down, as `_work/reel4/prep.py` does).

Topic: **Claude Code's `/advisor` command.** The cheap model (Sonnet) does the easy work, and when a hard task comes it calls Opus on its own. Opus plans and acts as the manager, so you spend Opus only on what matters and save your limit. To use it, type `/advisor` and pick Opus.

Words: Gemini 3.1 Pro → `align_mms.py` → `transcript.txt` (two words to confirm, see the end).

Style: the REELS kit (reel3's assembled `render.py`) with the current standing rules: the hook is the reference split, footage 1:1, captions Inter Display Bold + DM Serif italic accents, banners on top at y 196, glow and dense SFX allowed.
**Accent = Claude orange `#D97757`** (on dark `#F09676`), as in reel3. The Claude cards use claude.ai's paper (cream `#FAF9F5`, ink `#141413`, Source Serif 4 for model names). The terminals are Claude Code's own dark look with its orange welcome box.

**Threads through the reel:**
1. **Two characters:** Sonnet = *Ishchi* (worker), Opus = *Menejer* (manager). It's reel3's model-card design again (logo, serif name + version, role tag, Tezlik / Kuch / Narx meters), so anyone who saw reel3 recognises them.
2. **A limit bar.** In the hook it races toward red. In the payoff it fills slowly with small Sonnet slices plus one Opus slice: "limit tejaldi".
3. **The status line** of every Claude Code card shows who's working right now (`Sonnet 5.5` / `Opus 5.5 · advisor`).

| # | Time | Words | Layout | Design + motion (on the word) | Sound |
|---|---|---|---|---|---|
| B01 | 0.00–4.07 | "Claude kodga mana bu buyruqni yozish orqali siz limitingizni ancha tejab qolasiz." | **split (hook)** | Title on the plate: "Limitni tejaydigan" + orange box "*buyruq*" (0.45 s build). Under it, a Claude Code terminal card. On "buyruqni yozish", `/ad` types, then the rest of the name hides behind a frosted pill with a "?" (a tease, revealed in B02). Below the prompt is a **Limit** usage bar already at ~80 % and amber, climbing. On "limitingizni" it gets an orange ring. On "ancha tejab" it **drains back** to green with ease-out and a "✓ tejaladi" pill on "qolasiz". Him in the window, head popping out | whoosh, typing, tick, ding |
| B02 | 4.07–5.44 | "Uni nomi slash advisor." | **take** | The frosted pill bursts and the terminal grows to a takeover: **`/advisor`** types big on "slash advisor", with the autocomplete row under it ("/advisor · Opus maslahatchi") and an orange focus ring on the command. Blurred terminal backdrop | whoosh, typing, pop |
| B03 | 5.44–6.81 | "Xoʻp, bu oʻzi qanaqa ishlaydi?" | **full** | His own shot, one compact caption under the chin: "bu oʻzi" + "*qanaqa ishlaydi?*" (serif). An orange "?" wobbles in **on the wall** beside his head on "qanaqa" | pop |
| B04 | 6.81–8.60 | "Arzon model, misol uchun Sonnet," | **white chapter** | "Arzon model" + orange box "*Sonnet*" + the **Sonnet 5.5 card** (Tezlik 5, Kuch 3, Narx $). The "$" price pops on "Arzon", and the role tag "Ishchi" stamps on "Sonnet" | whoosh, pop |
| B05 | 8.60–15.10 | "oʻzi oson vazifalarni bajaradi. Fayllar nomini oʻzgartirish, faylni oʻqish, qanaqadir tugmani rangini oʻzgartirish." | **take** + push | The card glides up and grows an "Oson vazifalar" row with 3 empty slots on "oson vazifalarni". **Push** on "Fayllar" to a Claude Code terminal (status `Sonnet 5.5`) where 3 tool lines land on their words:<br>1. `● Rename` on "nomini oʻzgartirish": a file in a mini tree retypes `old-utils.js → helpers.js`<br>2. `● Read(App.tsx) ⎿ 120 qator` on "faylni oʻqish": a scan bar runs down a code strip<br>3. `● Update(Button.css)` on "rangini": a live button preview flips grey → orange<br>✓ on each line, and the Limit bar at the bottom barely moves | whoosh, push, 3 pops, typing, 3 dings |
| B06 | 15.10–19.17 | "Va qachonki qiyin vazifa kelsa, u avtomatik tarzda Opus modelini chaqiradi." | **split** | The same terminal, and a heavy task arrives: "Toʻlov tizimini qoʻsh" with a red **Qiyin** tag that thumps in on "qiyin" (card shake). On "avtomatik", Sonnet's line reads `● advisor → Opus 5.5…` with a spinner. On "Opus" the **Opus 5.5 card** slides in on the right, linked to the Sonnet chip by a line. On "chaqiradi" a pulse runs along the link (Sonnet → Opus), Opus lights up orange, and the status line turns `Opus 5.5 · advisor`. "qiyin" glitches in | whoosh, thump, pulse, pop |
| B07 | 19.17–24.02 | "Misol uchun database qanaqa ishlashi kerak, yangi funksiyani siz qanaqa qoʻshmoqchisiz, hammasini planlashtiradi." | **take** | Opus's plan board (cream claude.ai paper, "Opus 5.5 · Reja"):<br>• on "database": 3 tables (`users`, `orders`, `payments`) draw in and their links connect<br>• on "yangi funksiyani": a dashed "+ Toʻlov" box slots into the diagram<br>• on "hammasini planlashtiradi": a numbered plan types 1 · 2 · 3 with ✓ each, then a "Reja tayyor" pill<br>Reuses reel3's arch boxes and plan typing | whoosh, 3 pops, typing, ding |
| B08 | 24.02–27.10 | "Va bu yerda Opus modeli xuddi menejer sifatida ishlaydi." | **full** (emotional line) | His shot. Under the chin: "xuddi" (serif) over **MENEJER** (yellow gradient + glow, 1.15 → 1 slam). On "Opus" a small Opus chip with a "Menejer" tag drops in **on the wall** beside his head (nothing on his body) | pop, slam |
| B09 | 27.10–32.57 | "Shu orqali siz muhim vazifalar va savollarda Opusdan, a oddiy ishlar uchun esa Sonnetdan foydalanasiz." | **take** + push | A **two-lane org card**: Opus (*Menejer*) on top, Sonnet (*Ishchi*) under it. On "muhim vazifalar" the chips "Arxitektura", "Database" fly up into the Opus lane, then "Savol" on "savollarda". **Push** on "a oddiy" (30.24): the chips "Rename", "Read", "Rang" drop into the Sonnet lane. On "foydalanasiz" the **Limit payoff**: two bars side by side, "Hammasi Opus" fills red to the end while "Advisor bilan" stops far shorter (mostly small Sonnet slices, one Opus slice), and the "✓ limit tejaldi" pill lands. Bars only, no made-up percentages | whoosh, 5 pops, push, rising tick, ding |
| B10 | 32.57–38.10 | "Ishlatish uchun esa siz Claude ga oʻtib, slash advisor deb yozasiz va Opus modelini tanlaysiz boʻldi." | **split** (how-to) | The real flow in the Claude Code terminal:<br>• on "Claude ga oʻtib": `claude` types in the shell and the orange welcome box appears<br>• on "slash advisor": `/advisor` types<br>• on "yozasiz": enter, and a select menu opens ("Advisor modelini tanlang": Off / Sonnet 5.5 / Opus 5.5)<br>• on "Opus modelini tanlaysiz": the highlight steps down to Opus 5.5 with a ✓<br>• the status line shows `advisor: Opus 5.5`<br>On **"boʻldi"** (37.68), a "✓ Boʻldi" stamp slams onto the card (card dips), held to the end | whoosh, typing ×2, tick ×2, ding, stamp |

Time per layout: take 48 % (B02, B05, B07, B09), split 36 % (B01, B06, B10), full 12 % (B03, B08), white 5 % (B04).
Sounds: ~30–34 planned for 38 s (reel2's recipe set), trimmed after the first pass.
Accent words (serif italic, about one per phrase): buyruqni, limitingizni, tejab, advisor, qanaqa, Arzon, Sonnet, oson, nomini, rangini, qiyin (glitch), avtomatik, Opus, database, funksiyani, planlashtiradi, menejer, muhim, oddiy, Sonnetdan, advisor, Opus, boʻldi. Words with ʻ (oʻqish, qoʻshmoqchisiz) stay plain unless the serif has U+02BB (to check in `prep.py fonts`).

## What I need

1. **Two words:** "a oddiy **ishlovchilar** uchun": did he say "**ishlar**"? (The aligner gave the word only 0.26 s.) And "savollar**dan** Opusdan": should the caption read "savollar**da**"? The plan above uses "ishlar" and "savollarda".
2. **The `/advisor` screen:** a screenshot of what Claude Code shows after `/advisor` (the model menu), so B10 matches the real thing. Without it I rebuild it in Claude Code's select-menu style.
3. **Versions:** Sonnet 5.5 / Opus 5.5, as in reel3?
4. **Ending:** the speech has no CTA. The default is to end on the "✓ Boʻldi" stamp. Or add your Instagram chip (@xondamir.ai, as in reel3) or a "save" mascot over the last 1.5 s?
