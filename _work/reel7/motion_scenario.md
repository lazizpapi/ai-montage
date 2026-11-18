# reel7: motion scenario (approved 2026-11-03; as built in `files/reel7_montage_notes.md`)

Built as below with these changes: the hook uses idea A with both critters (laptop left, wizard right) flanking the box; in B03 the place the Skills menu leaves gets a "Mentor skill yoqildi" panel (toggle + topics); B06's audio is Isaev's book as audio and the podcast is Turdiyev's YouTube (he has no book); the prompt is a stand-in (the user has none yet).

Source: `sources/REELS/03.11/4.mp4`, 2160×3840 HEVC (render at 1080×1920), 29.97 fps, 38.81 s (1163 frames), Uzbek. One continuous take, no camera cuts. He talks from frame 0, the last word ends at 38.69, the last frames are clean (mouth closed, hands on the desk). He raises a finger at ~27 s ("mana shu men tayyorlab qoʻygan prompt").
Topic: **a "mentor" skill for Claude**. Type `/hormozi` (or any mentor's name) and Claude answers like that person. You build the skill by turning the mentor's books, audio and podcasts into text and giving them to Claude with his prompt. CTA: comment **"mentor"** to get the prompt.

Words: Gemini 3.1 Pro → MMS_FA → `transcript.txt` (clean; check the spelling of the two Uzbek names).

Style: the REELS recipe (`files/REELS_reference_learnings.md` §12): split hook, 1:1 window with head pop-out, Inter Display Bold + DM Serif Display Italic, glow only on the CTA word and card edges + beam, dense SFX.
**Accent = Claude orange `#D97757`**, Claude UI cards on claude.ai cream `#FAF9F5` / ink `#141413`, Source Serif 4 for names (as in reel3).
Ideas taken from reference 7 (`_work/reel5/ref7/breakdown.md`): slots that fill one by one, then a result builds (B06–B08).

Thread through the whole reel: **one mentor-tile design** (cut-out photo, serif name, an orange mono slash command `/hormozi`). The tiles come in the hook, the slash menu lists them in B03, and the new skill drops into the same menu at the end of B08.

| # | Time | Words | Layout | Design + motion (on the word) | Sound |
|---|---|---|---|---|---|
| B01 | 0.00–8.17 | "Endi siz ishlatayotgan sunʼiy intellekt Alex Hormozi, Alisher Isayev, Davron Turdiyev yoki boshqa mentorlar kabi savollaringizga javob va maslahatlar bera oladi." | **split hook** | Title on the plate: "Claude endi" (ink) + orange box "*mentor*" (0.45 s build). Under it a cream card with the Claude spark in its header. The three **mentor tiles** pop into a row on their names (Alex 1.82, Alisher 2.74, Davron 3.54). On "boshqa mentorlar" (4.56) a second row of dim ghost tiles slides in behind with a "+" chip. On "savollaringizga" (5.68) the tiles shrink into avatars at the top and the card becomes a group chat: a "Siz" question bubble types. On "javob", "va" and "maslahatlar" the three mentors each reply with a bubble (typing dots → grey text lines, so we don't put words in real people's mouths) | whoosh, 3 pops, slide, typing, 3 bubble pops |
| B02 | 8.17–9.07 | "U qanaqa boʻladi?" | **full** | One caption under the chin: "U *qanaqa* boʻladi?". An orange "?" wobbles in on the wall beside his head | whoosh, pop |
| B03 | 9.07–15.23 | "Siz Claudega oʻtib, oʻzingiz xohlagan mentorni nomini slash komandasi bilan yozasiz va oʻzingizda boʻlgan savolni berasiz." | **takeover** | The Claude spark spins in on "Claudega" and the claude.ai composer opens out of it ("Qanday yordam bera olaman?"). On "slash" (11.98) a big "/" keycap presses, "/" types in the composer and the **slash menu** pops up with the three mentor tiles as rows. The highlight lands on Hormozi on "komandasi", and on "yozasiz" "/hormozi" completes into an orange skill chip. On "savolni berasiz" the question types after it ("Mahsulotimni qanday qimmatroq sotsam boʻladi?"), then send pulses on "berasiz" | whoosh, spin, key clack, pop, typing, click |
| B04 | 15.23–18.95 | "Shu orqali siz oʻsha odamdan javoblar va maslahatlar olsangiz boʻladi." | **split** | The answer card: header "Alex Hormozi · skill" with his avatar. On "javoblar" (17.00) the answer streams in (his value-equation idea in Uzbek: "Narxni emas, qiymatni oshiring…"). On "maslahatlar" (17.76) three numbered tips pop and get ✓ (Natija kafolati · Tezroq natija · Bonuslar) | whoosh, typing, 3 ticks |
| B05 | 18.95–20.63 | "Bu skillni yaratish juda ham oson." | **full** | The emotional line under the chin: "*juda ham*" (serif) + **OSON** (yellow gradient + glow, 1.14 → 1 pop on "oson") | pop |
| B06 | 20.63–26.67 | "Siz oʻzingiz xohlagan mentorni kitoblarini, audiolarini yoki podkastlarini tekst formatga oʻtkazib olasiz" | **takeover** | A "Manbalar" card with three slots: a **book cover** drops in on "kitoblarini", an **audio** tile (waveform + ▶) on "audiolarini", a **podcast** episode tile on "podkastlarini". On "tekst formatga" an orange scan line runs down each tile and it flips into a `.txt` page (kitob.txt · audio.txt · podkast.txt) with lines filling in. On "oʻtkazib olasiz" a word counter rolls to "184 320 soʻz" | whoosh, 3 drops, sweep, 3 flips, ticks |
| B07 | 26.67–30.25 | "va mana shu men tayyorlab qoʻygan prompt bilan Claudega berasiz, boʻldi." | **split** | On "mana shu" (26.92) **his prompt card** slides in (`MENTOR_PROMPT.md`, "@xondamir.ai"): the first two lines are readable, the rest is blurred under a small lock "kommentda" (it teases the CTA). Orange ring on "tayyorlab". On "Claudega berasiz" the prompt and the 3 `.txt` files fly into the composer as attachment chips, send pulses. "Boʻldi" pill + ✓ on "boʻldi" | whoosh, slide, 4 chip pops, click, ding |
| B08 | 30.25–34.03 | "Claude sizga avtomatik tarzda oʻsha odamni skillini yaratib beradi." | **takeover** | "Skill yaratilmoqda…" with a progress bar on "avtomatik". `SKILL.md` writes itself (name: hormozi / description / ## Uslub / ## Qoidalar) while the bar fills. On "skillini" (32.65) the file folds into the Hormozi mentor tile with `/hormozi`. On "yaratib beradi" "✓ Skill tayyor" lands with a ding, and the tile drops into the slash menu from B03 (the callback) | whoosh, typing, rising ticks, fold, ding |
| B09 | 34.03–38.81 | "Xuddi oʻsha promptni olish uchun kommentga mentor soʻzini yozib qoldiring va men sizga promptni tashlab beraman." | **full CTA** | Under the chin: "*kommentga*" (serif) + **MENTOR** (yellow gradient + glow) on "mentor" (35.84), held to the end. On "men sizga" (37.23) an Instagram DM banner from **@xondamir.ai** drops in on top (y 196, ~840 wide) with a `MENTOR_PROMPT.md` file chip, swept on "promptni" | whoosh, pop, notify |

Time per layout: split 40 % (hook, answer, prompt), takeover 41 % (Claude composer, sources, skill build), full 19 % (question, "oson", CTA). 9 layout changes in 39 s, plus a change on every clause inside them.
Sounds: about 35–40 (reel2's recipe set). The first pass will be trimmed to that.

## Other ideas for the hook (if you don't like B01)

- **A. Mentor tiles → group chat** (above, recommended): shows "like these mentors" and "answers your questions" in one object.
- **B. Mentor picker:** the claude.ai model menu rebuilt, but the rows are mentors (Hormozi / Isayev / Turdiyev / "+ boshqalar") instead of models; the highlight hops on each name, then the menu shuts and the question types. It's reel3's hook, so it's quicker to build but less new.
- **C. Business-card fan:** three tall portrait cards fan out of the Claude spark like playing cards on the names, then flip over to show a chat answer on their backs on "javob".

## What I asked for (answered: photos ×3, spelling OK, Hormozi + Isaev books, Turdiyev = YouTube, no prompt yet → example, draw the chat, mascot yes)

1. **Photos of the 3 mentors:** Alex Hormozi, Alisher Isayev and Davron Turdiyev. A clear head-and-shoulders shot of each. PNG with the background removed is best, but any sharp photo works.
2. **Spelling:** is it "Alisher Isayev" and "Davron Turdiyev" on screen? And the slash commands: `/hormozi`, `/isayev`, `/turdiyev`, OK?
3. **Book and podcast (for B06):** 1 book cover (for example Hormozi's *$100M Offers*) and 1 podcast cover or thumbnail. If you don't have them, I'll rebuild generic ones.
4. **Your prompt:** the real text, or just its first 2 lines. The rest stays blurred.
5. **Optional:** a screen recording of the real skill answering in Claude. Otherwise I'll rebuild the chat.
6. **Mascot:** do you want a Claude critter by the hook title (like reference 7), or none?
