# clusag1: montage scenario (draft, 2026-11-03)

Part 1 of 5 of the "Claude limit: 8 lifehacks" video (`sources/claude-usage/clusag1.mp4`, cut from `clusag.mp4` 0:00–2:22.5).

## The clip

- 3840×2160, 29.97 fps, 142.5 s. Talking head in the clvid room (peach monitor left, pop-art poster right, pink light). No B-roll of his own.
- **Jump cuts** (some are zoom changes): 5.67, 25.16, 73.91, 80.21, 87.55, 89.96, 98.40, 108.21, 113.25, 116.48, 139.67. Most moves below start on one of them.
- Head + sway ≈ x 1650–2350, y 180–1150 (medium shot); bigger on the close shots (~80–100 s). Left zone x 150–1500 (over the monitor), right zone x 2550–3700 (over the poster). Both hands come up low at the sides.
- The times below are rough Whisper times. Before the build they get re-timed with MMS forced alignment, so expect ±0.2 s.

## What he says

| Time | Speech (cleaned up) | Meaning |
|---|---|---|
| 0.00–5.52 | Bilarmidingiz, siz Claudeʼga yozgan 10-chi xabar 1-chi yozgan xabaringizdan 11 marta qimmat ekanini? | **Hook:** your 10th message costs 11× your 1st |
| 5.54–6.54 | Yoʻq, gap promptda emas. | It's not the prompt |
| 6.76–16.44 | Claude yangi xabaringizni oʻqish uchun boshida yozgan har bitta xabaringizni qaytadan oʻqib chiqadi va shu orqali limitingiz juda ham tez ketib qoladi. | It re-reads the whole chat every time, so the limit goes fast |
| 16.64–24.96 | Avvallari Claude limitimni har kun tugatib qoʻyardim, lekin ayrim amallardan foydalana boshlaganimdan soʻng Claudeʼdan soatlab foydalanaman. | I used to burn it daily; now I use it for hours |
| 25.10–33.40 | Bugun oʻrgatadigan 8 ta lifehackʼdan keyin 20 dollarlik obunadan xuddi 100 dollarlik obunadan foydalangandek foydalanasiz. | After 8 lifehacks, $20 works like $100 |
| 33.52–38.88 | Toʻgʻri foydalansangiz limitingizni unchi-munchiga urib qoʻymaysiz. | Used right, you won't hit the limit |
| 39.00–42.80 | Videoga like va menga obuna boʻlib qoʻying, va biz boshladik. | Like, subscribe, let's go |
| 43.66–47.72 | Keling, avval Claude limitini qanday ketkazishini tushunamiz. | First: how the limit gets spent |
| 47.78–51.84 | Sunʼiy intellektda "soʻz" degan tushuncha yoʻq, unda "token" deyiladi. | AI counts tokens, not words |
| 52.00–58.70 | "Men bugun darsga bordim" — toʻrtta soʻz. Claude uchun bu oltita token. | 4 words = 6 tokens |
| 58.82–65.44 | Oʻnta soʻzimiz Claude uchun 10–15 ta token, va shu asosida Claude limitini yeydi. | 10 words ≈ 10–15 tokens, and that eats the limit |
| 65.92–73.30 | Har safar xabar yozganingizda Claude boshidan har bitta xabarni oʻqib chiqib, shunga yarasha token sarflab, javob beradi. | Every reply re-reads everything |
| 73.88–79.48 | Birinchi xabaringizga 300 ta token ketsa, keyingilariga 4–5 minglab token sarflanadi. | 300 tokens first, thousands later |
| 80.18–87.24 | Token nimaligini tushungan boʻlsangiz zoʻr; hamma lifehacklarim shu tushuncha asosida. | Everything builds on this |
| 87.38–89.74 | Birinchi lifehack: ketma-ket xabarlarni yozish. | **LH1:** stacking follow-up messages |
| 89.90–98.16 | Eng katta xato: AI xato qilsa, oʻsha joyda toʻgʻrilab yana xabar yozish. | The big mistake: correcting with new messages |
| 98.38–104.24 | "Yoʻq, men uni qil demadim, buni qil." "Bu men xohlagan narsa emas." "Boshqa fayl ishlat." "Menga bu faylni oʻzgartir." | His four example messages |
| 104.36–122.64 | Biz doim ketma-ket yuboramiz… xabarlar koʻpayib ketadi, har birini boshidan oʻqigani uchun limit juda tez ketadi. | The thread grows, the limit dies |
| 122.82–131.68 | Eng zoʻr yechim: xabaringizni edit tugmasi, qalamcha tugmasini bosib, oʻzgartirib, tahrirlab qaytadan joʻnatish. | **Fix:** press ✎ edit, change it, resend |
| 132.22–141.84 | Koʻproq prompt bermaymiz, oʻsha promptni tahrirlab qayta beramiz, va Claude tokenlarini tejab qoladi. | Same prompt, edited, so tokens are saved |

## The look (pick one before I build)

This part sets the look for all five parts, so it's worth choosing carefully. I'd render the same moment, the tokenizer page at 52–58 s, in A and B and let you pick.

**A. "Claude's own world" (recommended).** The lifehacks are literally buttons in claude.ai (✎ edit, New chat, Projects, Connectors), so the B-roll is claude.ai rebuilt in its own design: cream page `#FAF9F5`, ink `#141413`, Claude orange `#D97757`, serif headings (Source Serif 4) + Inter for UI. That's the same kit as 4clvid's limit card, and it matches his peach monitor. Over his face, cream cards with a soft shadow. Motion is the 90sec kind: one soft entrance (fade + rise, ease-out 0.6–0.8 s), no overshoot, pages drifting into each other, his video shrinking to a window and opening back on the jump cuts.

**B. "Glass" (the 90sec kit).** Living gradient pages and frosted milk-glass cards, Lucide line icons, grey Inter type. You already approved this look, but it's less "this is Claude", and the claude.ai buttons would be stylized rather than real.

**C. "Lean".** Overlays on his face only, with no takeovers except the token page. It's the fastest build for 11 minutes of video, but the lesson ("Claude re-reads everything") is hard to show without a page.

### Three objects that run through the whole video (all 5 parts)

1. **The limit bar.** Claude's own usage meter ("Joriy sessiya · 5 soatlik limit", segmented, orange → red). It lives on a small cream card and reacts every time he says "limit": it drains, takes bites (4clvid's move), goes red at "tugadi", or stays low with a ✓ when a lifehack saves it.
2. **The token counter.** A small pill "1 248 token" (a line coin icon, no emoji) that rolls up whenever Claude reads. It's the cost you can see.
3. **The 8-lifehack navigator.** Eight numbered tiles that appear on "8 ta lifehack" (26.3) and dock top-left on each chapter title. The current tile is orange and finished ones get a ✓. Part 1 ends with tile 1 ✓, and part 2 opens on tile 2.

## Moment by moment (for A)

**B-roll ≈ 52 s (37 %)**, the rest is his face with cards. Plain stretches are 33.5–38.9 (only a quiet ✓) and 89.9–98.2.

| # | Time | Lands on | What happens | Copy from |
|---|---|---|---|---|
| **Hook** |||||
| 1 | 0.00–2.30 | xabar 1.96 | Right zone: a claude.ai chat column rises. Ten small user bubbles stack up fast (one per ~0.15 s), and the 10th lands with a "10-xabar" tag and an orange ring | `reel3` composer, `4clvid` card |
| 2 | 2.34–3.30 | 1-chi 2.34 | The first bubble lifts out to the left of the column with a tiny "1×" cost chip | new |
| 3 | 3.68–5.02 | 11 marta 3.68, qimmat 4.56 | The 10th bubble's chip grows into a big **"11×"** in orange serif (it scales on "11", a soft thump on "qimmat"). A thin cost bar under each one: short vs 11× long | `2clvid` receipt slam (soft version) |
| 4 | 5.54–6.54 | (cut 5.67) emas 6.08 | On the jump cut the hook clears. Left: a "prompt" pill, struck in red on "emas" | `90sec` "Eng aqlli model" strike |
| **Why: it re-reads everything** (takeover 1) |||||
| 5 | 6.76–8.72 | yangi xabar 7.46 | His video shrinks to a window and dissolves into the **claude.ai page** (cream, sidebar hint, composer at the bottom). A thread of 6 messages; a new one types in the composer and sends on "oʻqish" | `90sec` window move, `reel3` composer |
| 6 | 9.04–11.94 | boshida 9.04, har bitta 9.70, qaytadan 10.82 | **The reading sweep:** an orange highlight runs from the TOP message down through every bubble, each one lighting up as it's read, while the token counter top-right rolls up fast. It reaches the new message on "oʻqib chiqadi" | `reel1` glowing path (no glow: an orange fill), `90sec` counter |
| 7 | 12.26–16.18 | limitingiz 13.60, ketib qoladi 15.84 | The **limit bar** slides in under the counter at 60 % and drains to red in three bites on "juda ham tez ketib qoladi" | `4clvid` `draw_limit_meter` |
| **My story + the promise** |||||
| 8 | 16.44–19.00 | har kun 18.18, tugatib 18.80 | His video opens back. Right: a cream "week" card, Du Se Ch Pa Ju Sh Ya, each with a mini limit bar. They fill to red one after another on "har kun", with a red "Limit tugadi" tag on "tugatib" | `4clvid` bar |
| 9 | 19.60–24.58 | lekin 19.60, soatlab 23.62 | On "lekin" the bars drain back to calm orange, left to right. On "soatlab" a clock chip ticks 1 → 3 → 5 soat. Card off by 24.9 | `rea6` counter |
| 10 | 25.10–27.52 | (cut 25.16) 8 ta 26.30, lifehack 26.88 | **The navigator is born:** eight cream tiles 1–8 rise low centre (under the chin) in a wave; "8 ta lifehack" in serif above them | `90sec` `navigator` |
| 11 | 27.98–33.40 | 20 dollar 28.30, 100 dollar 30.72, foydalanasiz 32.72 | Tiles glide up into a top-left dock. Two plan cards from Claude's pricing page pop left and right: **Pro $20/oy** (left), **Max $100/oy** (right), each with its limit bar (Pro short, Max long). On "foydalanasiz" Pro's bar stretches to Max's length and an "=" lands between them | `4clvid` `draw_max_card`, `argon2` plan card |
| 12 | 33.52–38.88 | qoʻymaysiz 38.34 | Plan cards off. Quiet: just the small limit bar, top right, sitting low at 30 % with a green ✓ on "urib qoʻymaysiz" | |
| 13 | 39.00–42.80 | like 40.56, obuna 41.32, boshladik 42.80 | YouTube channel card (your real avatar + name) slides up low centre; a cursor clicks 👍 on "like" and Subscribe on "obuna". On "boshladik" the card drops | `rea5` / `1.4` channel card |
| **How the limit is spent** |||||
| 14 | 43.66–47.72 | tushunamiz 47.08 | Chapter title over his face, left: serif "Limit qanday ketadi?" builds word by word. No navigator tile, since this is the "0" chapter | `90sec` `section_title` |
| 15 | 47.78–51.84 | (takeover 2) soʻz 48.92, yoʻq 49.94, token 50.98 | His video shrinks away; the cream page. The big serif word **"soʻz"** gets a red strike on "yoʻq"; it splits apart and becomes **"token"**, which slides in | new |
| 16 | 52.00–55.74 | Men bugun darsga bordim 52.68–53.76, toʻrtta 54.86 | **The tokenizer:** a Claude composer types *Men bugun darsga bordim* word by word on his voice. On "toʻrtta soʻz" each word gets a grey number 1·2·3·4 under it | `90sec` `composer` |
| 17 | 56.14–58.70 | Claude uchun 56.62, oltita token 57.34 | The sentence re-splits into **6 pastel token chunks** (Men · bugun · dars · ga · bor · dim), like a tokenizer view. The counter beside it reads "4 soʻz → 6 token", with 6 landing on "oltita" | new |
| 18 | 58.82–62.58 | oʻnta soʻz 60.12, 10–15 token 61.80 | Push to a simple equation: "10 soʻz ≈ 10–15 token" (the range rolls on his numbers) | |
| 19 | 62.98–65.44 | limitini 65.04, yeydi 65.44 | The tokens fly into the limit bar (top right), which takes a bite on "yeydi" | `4clvid` bite |
| 20 | 65.92–73.30 | xabar yozganingizda 67.10, boshidan 68.52, oʻqib chiqib 70.34, javob 72.90 | His video opens back (face). Left zone: a mini thread card; the same reading sweep runs top → bottom on "boshidan… oʻqib chiqib", and a Claude reply bubble fades in on "javobini beradi". Counter pill rolls | callback of #6 |
| 21 | 73.88–79.48 | (cut 73.91, takeover 3) 300 75.68, keyingi 76.94, ming 78.36 | **The staircase chart** on the cream page: bar 1 = "300" lands on "300 ta token". Then bars 2…10 rise in a staircase, each one = all the earlier messages plus the new one, the counter rolling to "~5 000" on "minglab". It's the hook's "11×" made visible: the first and last bars get the 1× / 11× tags | `argon2` timeline bars |
| 22 | 80.18–87.24 | (cut 80.21) token 80.46, zoʻr 82.70, lifehack 85.02 | Face. A small "token ✓" pill on "zoʻr". On "lifehack" the navigator drops back into its top-left dock | |
| **Lifehack 1: stacking messages** |||||
| 23 | 87.38–89.74 | (cut 87.55) Birinchi 87.38, ketma-ket 88.34 | **Chapter title:** navigator tile 1 turns orange and grows; serif "1-lifehack" + "Ketma-ket xabarlar" builds beside it, left zone | `90sec` `section_title` |
| 24 | 89.90–98.16 | (cut 89.96) eng katta xato 90.80 | Face, mostly plain. A red "Eng katta xato" pill on "xato" (91.38), off by 94 | |
| 25 | 98.38–104.24 | (cut 98.40, takeover 4) his four quotes | The claude.ai thread page. **His four messages pop in as your bubbles, one per quote, on his words** (98.38, 100.20, 101.78, 102.94), each followed by a 2-line grey skeleton reply. The thread scrolls up; the token counter top right climbs with every bubble | `reel7` group chat (skeleton replies) |
| 26 | 104.36–108.20 | ketma-ket 104.92, doim 106.06 | The thread keeps going faster: more bubbles, scrolling, the counter rolling | |
| 27 | 108.21–113.20 | (cut 108.21) xato 108.62, toʻgʻrilash 109.04 | Face. Right zone: a small loop: red "xato" → "yangi xabar" → red "xato" → …, the arrow running one lap per clause | `4clvid` track (small) |
| 28 | 113.25–122.64 | (cuts 113.25, 116.48) koʻpayib 115.66, boshidan 117.84, limitimiz 120.66, qoladi 122.40 | Left zone: the mini thread grows tall and the reading sweep runs it top → bottom (#6 again). Right: the limit bar drains to 0 % red with a "Limit tugadi" tag on "tez ketib qoladi" | #6, #7 |
| **The fix: ✎ edit** |||||
| 29 | 122.82–126.20 | (takeover 5) eng zoʻr yechim 123.86, xabarimizni 125.34 | The claude.ai page again, close on ONE of your messages from #25 ("Bu men xohlagan narsa emas") | |
| 30 | 126.20–129.42 | edit 127.42, qalamcha 128.26, bosish 129.12 | The cursor hovers the bubble; its action row appears (copy, ✎). An orange ring on ✎ on "edit/qalamcha", and a click on "bosish" | `2clvid` cursor click |
| 31 | 129.90–131.68 | oʻzgartirib 129.90, tahrirlab 130.82, joʻnatish 131.68 | The bubble turns into an edit box; the old text deletes and a clear version types ("Faqat 2-faylni oʻzgartir, dizayn oʻsha-oʻsha qolsin"). Click on the orange Send on "joʻnatish". The message now shows "‹ 2 / 2 ›" | new |
| 32 | 132.22–139.22 | koʻproq prompt 134.10, tahrirlab 137.20, qayta 137.94 | His video opens back. **Side by side**: left zone the long stacked thread with a big red token bar ("Ketma-ket"), right zone the single edited message with "‹ 2 / 2 ›" and a short bar ("Edit"). The left one dims on "bermaymiz" | `rea2` highlight one of two |
| 33 | 139.67–142.50 | (cut 139.67) tejab qoladi 141.46 | Both clear. The limit bar comes back, top right, calm at 25 %, with a green ✓ "Tejaldi". Navigator tile 1 gets its ✓, ready for part 2 | |

## Sound

The clvid/90sec set at −27 to −31 dB: a soft swish on each window move and page drift, a tick per bubble and per token chunk, a pop on key arrivals ("11×", "8 ta", plan cards), small bites on the limit bar, clicks on Like / Subscribe / ✎ / Send, a ding per green ✓. Roughly 45–55 sounds over 142 s. The voice isn't touched.

## Words to confirm (they go on screen)

- **"11 marta qimmat"** at 3.7 s: is it 11×?
- **"4–5 minglab token"** at 78 s: Whisper heard "tur 5-mi ilad". Is it "toʻrt-besh minglab"?
- **"oltita token"** for *Men bugun darsga bordim* (57 s): 6 tokens.
- The example of the corrected message at #31 is **my wording**, since he doesn't say one. Tell me if you want different text.

## Assets

Nothing is needed to start. Claude logo, fonts and your YouTube channel card (avatar + "Xondamir Xolmurodov") already exist in earlier clips; claude.ai, the usage bar and the pricing cards are rebuilt in code.

Optional: if you record your screen pressing ✎ edit on a message in claude.ai (5–10 s), I'll use the real recording for #30–#31 instead of the rebuilt one.
