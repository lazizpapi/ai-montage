# 9cld: Claude course, the plans (Max, Ultra, the advice) (2026-11-18)

**Brief:** one of eight parallel sessions (2cld–9cld) started by the main course session: montage `sources/Claude-Course/9cld.mp4` in the clusag look (the `clusag-styling` skill), on `_work/clusag_kit` (imported, not copied), like 1cld. The plan (`_work/9cld/motion_scenario.md`) went out with defaults; the user answered by sending a **screenshot of claude.ai's plans page** (saved as `_work/9cld/ref/claude_plans.png`), which counts as the yes. The user then told the main session to "run other renders automatically one by one", so the render went to the queue without a preview stop.

**Files:** source `sources/Claude-Course/9cld.mp4` (3840×2160, 29.97 fps, h264, **1321 frames, 44.08 s**, voice peak −1.5 dB). The same blue room as 1cld. **Jump cuts only at 38.872 (frame 1165) and 43.310 (frame 1298)** (scdet scores 1.43 / 1.60; the next, 20.5 at 0.30, is a hand gesture, not a cut). The clip ends mid-sentence on "olasiz". Head + sway x ≈ 1500–2460. Pipeline `_work/9cld/`: `prep.py`, `render.py`, `sfx.py` (1cld's), `make_text.py` → `text.json` → `align_mms.py` → `transcript.txt`, `whisper_segments.py` / `whisper_prompted.py`, `motion_scenario.md`, `ref/claude_plans.png`. Renders in `output/cld/`: `9cld_montage.mp4`, `9cld_montage_no-sfx.mp4`.

**Continuity:** it opens on "Keyingisi, bizda Max plan bor va Ultra plan bor", so it continues 7cld/8cld's plan list (8cld = Pro, "$20"). Not knowing how 8cld ends, 9cld opens on his face for 0.35 s and windows into its own plans page with Free and Pro already there, dimmed. A note for the 8cld session is in the shared notes folder (`9cld_continuity.md`).

**Transcript:** whisper large-v3 on GPU twice (through `_work/cld_heavy.py`), both badly garbled, corrected by ear-reading, then MMS. Unsure, none on screen except the count: "Keyingisi" (0.0), "ochadigan funksiya" (7.3), "qisqa qilib aytganda … mutlaqo" (12.8–15.5), "bunda" (17.3), "maslahatim" (25.4), "Toʻgʻrisini aytganda" (30.8), **"ikkita promptda"** (34.3–35.9, shown as two prompts), "Tekinda … uncha" (38.9–39.9), "oʻtsangiz" (41.9), "anchagina" (42.9). MMS put "ikkita" at 35.27, whisper at 34.44; the audio has a word at 34.25–34.65, a 0.6 s pause, then 35.25 on.

## Look

- The clusag kit as it is (cream page, ink, Claude orange, green ✓, red for "not"; Source Serif 4 + Inter), 1cld's frame code.
- **The plan cards are claude.ai's plans page** (the user's screenshot, which is in dark mode) rebuilt on the cream page in Uzbek: the line glyph (a stem with 2 / 4 / 6 buds for Free / Pro / Max, a wheel for Ultra, drawn in code: `plan_glyph`), the serif name, the one-line pitch, the price as the page writes it ("100 $"), "oyiga" (per month), the divider, one ✓ line each from the page's lists. Added: **a coin stack per card, price ÷ 20 $** (0 / 1 / 5 / 10), the countable object.
- Pro shows **20 $** (monthly, what he says in 8cld), not the page's 17 $ annual price.
- claude.ai rebuilt (rail, composer), the column drawn 1.22× with its centre moved to x 1690 so a side object fits on the right; the composer's model chip is a parameter (`composer2`, my copy of `kit.composer`) and there are no version numbers.
- ≈ 87 % B-roll (0.35–38.87): more than the usual 70–80 %, because there's no jump cut to come back on before 38.87.

## Timeline

| Time | Word | What happens |
|---|---|---|
| 0–0.35 | "Keyingisi, bizda" | plain |
| 0.35–5.50 | S1 "Max … Ultra … 100 … 200 dollarlik" | window-in; header "Claude planlari"; four plan cards: Free (0 $) and Pro (20 $) dimmed, dashed slots for the other two; **Max** lands on "Max" (0.84), **Ultra** on "Ultra" (1.86); "100 $" counts up on "100" (3.42) with 5 coins dropping in from under the divider; "200 $" on "200" (4.78), 10 coins |
| 5.50–12.00 | S2 "Max planida … ochadigan funksiya bu Fable modeli … keyingi darsimizda" | push to claude.ai; the Max card on the left; the cursor clicks the composer's "Opus" chip (6.12), the model menu opens above the composer (Fable · Opus ✓ · Sonnet · Haiku), Fable dim with a padlock; the Fable row lights on "bitta zoʻr narsani" (6.62); **the padlock swings open and a "Max" tag lands on "ochadigan" (7.28)**, the Max card's outline turns orange; the cursor picks Fable on "Fable" (8.20), the chip reads "Fable" ✓ on "modeli" (8.70) and the Max card's "Fable kiritilgan" line ticks; on "keyingi darsimizda" a **"Keyingi dars"** card slides in on the right and a "Fable" chip flies into it, ✓ on "koʻrib chiqamiz" |
| 12.00–15.45 | S3 "Fable modeli … eng zoʻr modellardan" | push; "Claude modellari": Haiku · Sonnet · Opus · **Fable** on a shelf (Claude squircles); Fable rises with an orange ring on "eng zoʻr" (13.78), the others dim; a crown stamps on "modellardan" (14.15); ✓ on "mutlaqo" |
| 15.45–21.85 | S4 "Ultra planining esa eng zoʻr tomoni, bunda 5 soatlik limit yoʻq. Limitlar haqida ham keyingi darsimizda" | push; the Ultra card in the middle, lit orange on "eng zoʻr tomoni"; it glides left on "bunda" (17.20) as its "5 soatlik limit yoʻq" line lands in peach; the kit's limit card (1.25×) lands on "5 soatlik limit" (17.70); **"5 soat" struck red on "yoʻq" (18.71)**, the limit card dims, the Ultra line and card get ✓; on "keyingi darsimizda" the "Keyingi dars" card comes back holding Fable and the limit card shrinks into it as "Limitlar"; count 2, ✓ |
| 21.85–30.55 | S5 "toʻrt xil plan … maslahatim, birinchi boʻlib Free … ishlatib koʻring. Agar yoqsa, albatta Pro planiga oʻting" | push back to the plans, all lit, each with its ✓ line; the header becomes "4 xil plan" and the cards number 1–4 on "toʻrt xil plan" (23.67); "Maslahat" chip, Max + Ultra dim (25.37); Free lifts with an orange outline and its 1 turns orange on "birinchi" (25.85); "Ishlatib koʻring" chip in Free's coin spot (26.89); a thumbs-up on "yoqsa" (28.37); an orange arrow under the cards Free → Pro on "albatta"; Pro lifts on "Pro" (29.25), ✓ on "oʻting" (29.83) |
| 30.55–38.87 | S6 "koʻpchilik Free, yaʼni tekin … ikkita promptda limitga urib qoʻyadi. Chunki Claude shunaqa ishlaydi" | push to claude.ai: "Koʻpchilik" (people icon) → "Free · tekin"; the limit card top right at 100 % (32.95); prompt 1 types and sends on "va" (34.25), its coin flies into the meter, bite to 50 %; prompt 2 sends on "promptda" (35.45), bite to 0 % on "limitga" (36.15), the meter turns red; **"Limit tugadi"** on "urib qoʻyadi" (36.60); a "1 → 2 ta prompt" counter; the composer greys out with a lock and a red "Limit tugadi" chip on "shunaqa ishlaydi" (37.76). Window-out ends on the cut at 38.87 |
| 38.90–44.08 | "Tekinda … uncha qoʻyib bermaydi. Lekin … Pro planiga … anchagina foydalana olasiz" | right of the head: a cream card (Claude tile + "Foydalanish"); Free's grey bar creeps to 16 % and stops, red ✗ on "bermaydi"; Pro's row on "Pro planiga" (41.40), its orange bar fills to 92 % on "anchagina", green ✓ on "foydalana olasiz" (43.30); held to the end (the cut at 43.31 passes under it) |

## Placeholders and my wording (not his)

"Claude planlari", the four pitches translated from the page ("Claudeʼni sinab koʻring", "Har kungi ish uchun", "Kun boʻyi ish uchun", "Eng uzun vazifalar uchun"), "Hamma uchun tekin", "oyiga", the ✓ lines translated from the page ("Har 5 soatda cheklangan", "Freeʼdan koʻproq foydalanish", "Fable kiritilgan", "5 soatlik limit yoʻq"), the coin stacks, the model menu (Fable, Opus, Sonnet, Haiku, no versions) and its "Max" tag, "Keyingi dars", "Limitlar", "Claude modellari", the crown, "4 xil plan" (his "toʻrt xil plan"), "Maslahat", "Ishlatib koʻring" (his words), "Koʻpchilik", "Free · tekin", the prompts *"Instagram uchun post yozib ber"* and *"Yana 3 ta variant ber"*, "N ta prompt", "Sonnet" in the Free composer, "Foydalanish", the two bars (no numbers).

Facts checked against the user's screenshot: Max includes Fable ("Fable included, up to half your weekly limit"; on Pro it's "paid with usage credits", which the padlock simplifies to what he says, "Max opens it"); Ultra has "No 5-hour limit"; Free has "Limited usage every 5 hours"; Pro "More usage than Free". "Two prompts and the limit is gone" is his claim, shown as he says.

## Sound

49 sounds (`render.SFX`), 1.1 per second, loudest −26.0 dB: swish on the window moves and the five pushes; pop on arrivals (Max, Ultra, the Max card, chips, the crown's Fable ring, the limit card, Free / Pro lifting, the face card rows); tick on the prices and on 1-2-3-4; click on the chip, the padlock, the Fable pick and both Sends; thump on the crown, the strike and "Limit tugadi"; scratch under the strike; bite on both limit bites; clunk when the composer locks; ding on each ✓. Voice untouched.

## Render and checks

- Previews: four contact sheets + full-size crops (`_work/9cld/prev/`), one process at a time. Fixed from them: the model menu was too small and the page empty on the left (menu 1240 wide, the Max card added left), the menu overlapped the composer, the limit card on the Ultra page too small (1.25×), the Ultra page empty for 2 s (the card starts centred and glides aside), coins falling across the price (clipped under the divider), the header cross-fade overlapping, Pro's ✓ on its number disc, labels under 52 px ("oyiga" 46 → 52), **the push gap** (below), and 58 → 49 sounds (1.3 → 1.1 per second).
- The user's instruction, relayed by the main session: "run other renders automatically one by one", so `READY` went in straight after my own full-size check. The main session held 9cld ("stop after 8cld dont go for 9h yet"), then released it ("go for 9").
- Rendered by `_work/cld_queue.py` in 4 chunks (0–331, 331–662, 662–993, 993–1321), 18:11–18:49 (38 min), joined to `video_noaudio.mp4`: 1321 frames, bt709 tags.
- Both files: **1321 decoded frames, 3840×2160, 29.97 fps, 44.08 s** like the source, AAC 48 kHz stereo. Voice peak −1.4 dB (with sfx) / −1.5 dB (no-sfx, like the source); the loudest sound is −26.0 dB.
- Untouched frames against the source (Y, frame i to frame i / i+1) on the delivered `9cld_montage.mp4`: frame 5 (0.17 s) 3.31 / 6.48; frames 1200 (40.04 s) and 1310 (43.71 s), left of the face card, 3.16 / 5.94 and 3.28 / 6.09. Aligned, no offset; the same grain level as 1cld (3.3).
- Seams on `_work/9cld/prev/final_sheet.jpg` (frames 330/331, 661/662/663/665, 992/993, the cut 1164/1165, the last frame 1320): continuous. Frame 662 is a chunk's first frame inside the S5 push; its left edge is page-coloured (mean 221), no black strip, so the push fix works.
- Not checked: not watched in real time, the mix not listened to.

## For the shared docs

**INDEX.md §2 (clips) / §3 (outputs) / §5 (pipelines):**
- §2: `9cld` · `sources/Claude-Course/9cld.mp4` · 44.08 s, 1321 frames, 4K 29.97 · the plans: Max + Ultra, Fable, the 5-hour limit, the advice (Free first, then Pro), the Free limit · notes `files/9cld_montage_notes.md`
- §3: `output/cld/9cld_montage.mp4`, `output/cld/9cld_montage_no-sfx.mp4`
- §5: `_work/9cld/`: on `clusag_kit` (imported). New here: `plan_card` / `plan_glyph` (claude.ai's plans page rebuilt in Uzbek, coin stack = price ÷ 20 $), `picker` + `lock_mark` (claude.ai's model menu, a padlock that swings open), `composer2` (kit.composer with the model chip as a parameter, and a locked state), `next_card` / `topic_chip` ("Keyingi dars": topics fly into the next lesson's card and are counted), `coin_pile` (coins fall in one by one), `zoom_in` with a moved centre (claude.ai column + a side object)
- §6 (assets): `_work/9cld/ref/claude_plans.png`: the user's screenshot of claude.ai's plans page (dark mode, English; Free 0 $ / Pro 17 $ annual, 20 $ monthly / Max 100 $ / Ultra 200 $ and their feature lists)

**STYLE.md §8 (said → shown), clusag-styling SKILL.md §4:**
- "plan X costs N dollars" / "we have plans A, B, C" → claude.ai's plans page rebuilt: a card per plan (line glyph, serif name, pitch, "N $", "oyiga", ✓ lines), dashed slots that the named plans land into, the price counting up and a coin stack per card (price ÷ 20 $) → `9cld` `plan_card`, `s_plans`
- "plan X unlocks / opens model Y" → the model menu above the composer; Y's row dim with a padlock that swings open on the verb, a plan tag lands, the cursor picks it, the chip changes, ✓ on the plan card's line → `9cld` `picker`, `lock_mark`, `s_pick`
- "we'll look at that in the next lesson" → a "Keyingi dars" card slides in and the topic flies into it as a row; it counts topics across the clip (1 → 2) → `9cld` `next_card`, `topic_chip`
- "plan X has no N-hour limit" → the plan's ✓ line + the kit's limit card with its "5 soat" pill struck red on "yoʻq" → `9cld` `s_ultra`
- "my advice: start with A; if you like it, move to B" → the plans row; the others dim, A lifts with its number turning orange, "Ishlatib koʻring" + a thumbs-up on "yoqsa", an arrow A → B on "albatta", B lifts, ✓ on the verb → `9cld` `s_plans` (S5)
- "on Free you hit the limit in two prompts" → claude.ai on Free: each prompt sends, pays a coin into the limit card and it takes a bite; red "Limit tugadi"; the composer locks → `9cld` `s_free`
- "A doesn't give you much, B gives a lot" (face) → a card with two bars, A creeps and stops (✗), B fills on the word (✓) → `9cld` `f1_card`

**STYLE.md §7 / skill §2 (rules):**
- `kit.push_scenes` leaves the strip between the two sliding scenes undrawn; the Skia surface wraps the previous frame, so that strip shows stale pixels, or black on a chunk's first frames and on stills. Paint the page first in `scene()` (`page(c)` before `push_scenes`). Found on 9cld; the note for the other cld sessions is in the shared notes folder (`kit_push_scenes_gap.md`). Worth fixing in the kit once no session imports it mid-render.
- When the user sends a screenshot of the real product page, rebuild that page's design (glyphs, wording, price format) on the cream page, translate its lines into Uzbek, and keep only the lines he talks about.
