# Video argon/2 (`sources/argon/2argon.mp4`): montage notes

The verdict after argon1's intro. If you use Claude or GPT, stay with them: on the $20 plans their results are good, and Gemini 4 Argon is only a little better. We waited 4–5 months for Gemini 4, and GPT-6 and Fable filled the market in the meantime. Pay $100 to switch now, and in 10–15 days Fable 5.5, GPT-7 Astra or GPT-6.1 Astra may come out and beat it, because the gap is small. So he doesn't recommend Ultra ($100) for Gemini 4 Argon. Chatting with it, testing it or writing a little code is fine, but for coding you need the $100 plan. Then like, subscribe, bye.

How it was made, the moves as reusable recipes, and the lessons are in `argon2_learnings.md`.

## Output

| File | Contents |
|---|---|
| `output/argon/argon2_montage.mp4` | voice + 20 tiny sounds |
| `output/argon/argon2_montage_no-sfx.mp4` | voice only |

- Specs: 1920×1080, 29.97 fps (30000/1001), 88.25 s (2645 frames), H.264 CRF 15 bt709, AAC 256k.
- One continuous shot, no cuts. The first and last frames are clean. The voice peaks at 0 dB, hotter than the series, so the sounds sit at −26 to −32 dB.
- **Continuity:** argon1 ends with the white Gemini page covering the frame and a 300 px sparkle at centre. argon2's frame 0 is that same state (page `(248,250,253)`), and the page then pulls down off him over 0–0.40 s. Measured against argon1's render: mean difference 1.4/255. If argon1's ending changes, change `draw_open` to match.
- Plain stretches: 26.4–26.9 between the logos and the page, 61.4–63.5, 67.6–70.45, 82.4–83.6, and the goodbye from 86.2 to the end.

## What he says

Word times: Gemini 3.1 Pro text + MMS_FA (`_work/argon2/transcript.txt`). On the first Gemini pass one chunk came back as broken JSON, so argon2's `transcribe_gemini.py` now retries on `JSONDecodeError`/`KeyError` too.

Names confirmed with the user: "Fable beshu besh" = **Fable 5.5** (not Opus 5.5), "GPT yetti Astra" = **GPT-7 Astra**, "oltiyu bir Astra" = **GPT-6.1 Astra**. Prices go on screen exactly as he says them: **$20/oy** and **Ultra $100/oy** (the user's call, even though Google's real Ultra price is different).

## Brief

The user asked for ideas. `_work/argon2/motion_ideas.md` laid out a beat plan plus three options for the 27–61 s middle; the user picked **M1, the leapfrog chart**. The user supplied four Flaticon icons: `emojis/chat-bubble.png`, `flask.png`, `code.png`, `padlock.png`. Question 4 (keep the green ✓ "stay" stamps) went unanswered, so the stamps stayed.

## Look

Same as argon1: Google's own design language. Google Sans Flex 400/500/700, white plus Google blue `(11,87,208)`, Material pills and cards, the Gemini app's off-white page with its header "✦ Gemini [4 Argon ▾]", and the vector Gemini sparkle in its own colours (argon1's `_sparkle_tex`). Logos are argon1's: Claude's orange square, and ChatGPT's knot on its white app square. Bar colours: Claude orange, GPT `(32,33,36)`, Gemini blue. Upcoming models are **ghosts**: a dashed outline in the brand colour with a 10 % tint. Stamps: Google green `(52,168,83)` for ✓ and Google red `(217,48,37)` for ✗.

## Timeline (v1)

| Time | Word | Beat |
|---|---|---|
| 0.00–0.40 | Agar | argon1's page (+ sparkle) slides down off him, motion blur |
| 0.50 / 1.06 | Claude / GPT | logos pop (230 px) at (390, 300) and (1530, 300), halfway between the frame edge and the face; idle bob |
| 5.30 | beraman | green ✓ stamps on both (stagger 0.06) |
| 7.08 / 7.98 | yigirma dollar / yigirma dollarda | white "$20/oy" pills slide out from under each logo |
| 12.96–18.74 | Gemini 4 argon … pastga | low-centre white card (680, 706, 560×330): Gemini's bar rises on "Gemini"; Claude's (0.90) and GPT's (0.88) on "yomon" 14.86; a dashed blue line at Argon's height on "pastga" 17.24 |
| 19.80 | yuz dollarlik | both pills roll $20 → $100 |
| 21.74 / 22.62 | GPTni / Claudeni | each logo pulses 8 % on its name |
| 24.94 | yaxshiroq model | dashed "?" squares (the next model) pop on the outer side of each logo |
| 26.08 | | staggered exits |
| 26.90–27.32 | Gemini | **page takeover** from below (argon1's page + header); slow 0.15 %/s drift |
| 27.30–27.86 | | timeline draws on (y 820); a small sparkle marks the start at x 170 |
| 28.24 | modelini | dashed blue Argon slot (x 960, 450 tall) + Material spinner |
| 29.30 / 31.21 | kutdik / toʻrt besh oy | bracket under the timeline, start → slot; "4–5 oy" |
| 32.54 / 34.19 | GPT olti / Fablelar | GPT-6 (350) and Fable (390) bars rise inside the wait, logos ride the tops |
| 37.60 | toʻldirib | the two bars bounce |
| 40.00 | yuz dollarlik | "$100/oy" chip pops in the slot |
| 41.45 / 42.15 | Gemini / Argonga | the Argon bar fills the slot (tallest so far), the spinner leaves; the sparkle pops on top |
| 45.20 | oʻn besh kun | bracket slot → right edge, "10–15 kun" |
| 46.97 | Fable 5.5 | ghost bar (510) |
| 48.91 | Gemini toʻrtdan | dashed blue line at Argon's height across the future |
| 50.90 / 52.94 | GPT yetti Astra / oltiyu bir Astra | ghost bars (525, 495) |
| 56.90–57.55 | farq uncha katta emas | camera push: the gap (1100, 340) glides to (1010, 470) at ×1.45; a small double arrow measures it (57.20) |
| 60.95–61.40 | chiqarib | page back down (from the pushed state) |
| 63.50 | ultra | Gemini Ultra plan card on the left wall (110, 196, 520×330): ✦ Gemini, "Ultra" |
| 64.62 / 65.60 | yuz dollar / Gemini | "$100/oy" blurs in; the sparkle spins |
| 66.55 | ishlatishga | red ✗ stamp on the corner; the card dims to 45 % |
| 70.45 / 73.73 / 74.95 | gaplashish / test / kod | chat, flask and code icons (190 px) pop in a row low centre (y 880) |
| 76.95–77.45 | kod yozishga | the other two leave; code glides to centre (960, 850) and grows to 250 |
| 80.55 / 81.35 | yuz dollarlik / kerak | "$100/oy" pill pops to the right; the padlock stamps onto the code icon's corner |
| 83.62–86.18 | video yoqqan … podpiska | rea5's YouTube channel card + cursor: like on "layk" 84.48, subscribe on "podpiska" 85.04 |

## Assets (`prep.py` → `_work/argon2/assets/`)

- `claude.png`, `chatgpt.png`: the same as argon1 (`_work/1.2/assets/claude.png`; the ChatGPT knot cropped).
- `chat.png`, `flask.png`, `code.png`, `padlock.png`: the user's icons, cropped to their alpha box, shown bare with the house shadow.
- `yt/`: rea5's YouTube kit (like, like_filled, dislike, bell, chevron, the user's avatar).
- Fonts: Google Sans Flex (from argon1), Roboto (from rea5, for the YouTube card).
- The Gemini sparkle is drawn as a vector from `logos/gemini.png`.

## Sound (`sfx.py`, argon1's synths)

20 sounds, all on arrivals:
- swish ×3: page down at the start, page up, page down
- pops: Claude, GPT, GPT-6, Fable, the three ghosts, the Ultra card, the three icons
- ticks: the ✓ stamps, Argon landing
- clunks: the ✗, the padlock
- clicks: like, subscribe

Peaks −26 to −32 dB, panned toward each element's side.

## Feedback

(none yet)
