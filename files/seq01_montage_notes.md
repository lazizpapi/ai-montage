# Video seq01 (`Sequence 01.mp4`): montage notes

The bot goes live, then the "one thing I didn't add": the bot's memory. It's in the series style (blue crumpled paper B-roll, Claude theme, `STYLE_PLAYBOOK.md`), built from the user's dictated brief plus my own scenes for the rest.

## Output

| File | Contents |
|---|---|
| `output/seq01_montage.mp4` | voice + 4 tiny sounds |
| `output/seq01_montage_no-sfx.mp4` | voice only |

- Specs: 1920×1080, 23.976 fps (24000/1001), 14.22 s (341 frames), H.264 CRF 16 bt709, AAC 256k. This matches the source.
- Frames 85–142 (3.54–5.96 s) pass through untouched: 45–46 dB Y-PSNR against the source, measured frame by frame, with a mean shift of −0.3. ffmpeg's `psnr` filter reports 38 dB on the same range, because it mismatches the untagged source; ignore it.
- **Source quirk:** frame 0 of `Sequence 01.mp4` is black (an artefact of the sequence export). The B-roll covers it.

## What he says

"Xoʻp, endi bizda **botimiz onlayn** va bu **ishlashni boshlaydi**. Lekin men bu yoqqa bitta narsani qoʻshmadim, buni siz xohlasangiz **qoʻshishingiz** mumkin, xohlasangiz **qoʻshmasligingiz** mumkin. Bu **nima**? Bu botning **xotirasi**. Misol uchun siz **Telegramda** **hamma har xil** yozadi. Deylik,"

Word times: Gemini text + MMS_FA alignment (`_work/seq01/transcript.txt`). The voice peaks at −1.5 dBFS.

## Brief

- "Endi bizni botimiz online va bu ishlashni boshlidi": B-roll; a box pops in from the left and shows the bot is online and working.
- "Bu nima?": on his face footage (not B-roll), the text "bu botni xotirasi" on the left and the bot's robotic brain on the right (the user's brain PNG).
- "Analyze the transcript and make your own scenarios." I added the switch (B03), the "?" before the brain, and the Telegram senders (B05).
- **At STOP 1** the user sent the robot avatar and dropped B02 (my punch-in on "bitta"): "just no animation at that time". Defaults taken: header "AI Bot" / "online", keep B03 and B05, B05 holds to the end.

## Scenes (full blocks in `_work/seq01/motion_scenario.md`)

| ID | Time | What |
|---|---|---|
| B01 | 0.00–3.54 | B-roll on the blue paper: a Telegram chat card (robot avatar, "AI Bot") slides in from the left with motion blur. On "onlayn" (0.96) a green dot pops with one ripple, "offline" → "online", and the card thumps. "/start" types into the input bar letter by letter (1.30–1.72), the send button presses on "ishlashni" (1.80) and the bubble pops; typing dots (2.12–2.74); the reply "Salom! Qanday yordam bera olaman?" (2.74). Push out to the footage 3.17–3.54, as in 1.1b |
| — | 3.54–5.96 | plain footage, per the user |
| B03 | 5.96–8.62 | iOS-style switch over the brick, right of the head: pops in off, flips green on "qoʻshishingiz" (6.44), back to grey on "qoʻshmasligingiz" (7.55); the knob stretches while it slides; shrinks out at 8.50 |
| B04 | 8.67–10.94 | white "?" twist-pops on "nima" and wobbles. "Bu botning" blurs in word by word on the left, then "xotirasi" big (9.86) with a Claude-orange underline. On "xotirasi" the "?" spins out and the brain twist-pops in its place (9.81). The text slides down and fades on "Misol" (10.72) |
| B05 | 10.94–end | the brain keeps floating on the right. On "Telegramda" (12.08) the Telegram logo pops top-left; on "hamma / har / xil" (12.60 / 12.86 / 13.12) three senders pop with their bubbles ("Salom, bormisiz?", "Assalomu alaykum!", "Narxi qancha??"). Holds to the last frame, because "Deylik," continues in the next clip |

## Layout (px)

- **Head with sway:** x 600–1190, y 90–600. **Hands:** lower-left x 480–690, y 540–880 (3.4–5.5 s); both sides low around 12.5 s.
- **Zone colours:** left = dark palm `#1b4433` (white reads well); right = light blinds `#c5bdc9` up to x ≈ 1550, then blue-grey brick `#647b93`. White graphics go over the brick.
- **B01 card:** 860×560 card-local px, centred (960, 540), camera ×1.10 with a 2.5 %/s push. Header 150 px, input bar 80 px, bubbles 72 px tall (Roboto 38).
- **Switch:** 250×144 at (1660, 330). **"?":** Urbanist Black 380 at (1660, 330). **Brain:** 420 px tall at (1605, 335), x 1370–1840.
- **Words:** "Bu botning" Urbanist ExtraBold 84, x 110, baseline 255; "xotirasi" Urbanist Black 140, baseline 400 (496 px wide); drifts 8 px/s right.
- **B05:** Telegram logo 130 px at (150, 165); rows at y 318 / 462 / 606, people 132 px at x 150, white bubbles from x 236 (90 px tall, Roboto 40). The widest bubble ends at x 712.

## Assets

- **From the user:** blue paper (`image_2026-10-09_17-50-18 (1).png`, the same photo as 1.1b), robotic brain and robot (sent in chat, saved to `_work/seq01/src/brain.png` and `robot.png`).
- **Reused (copied):** 1.1b's character art for the B05 senders (dasturchi, smm, biznes), 1.2's `telegram.png`, and the Urbanist and Roboto fonts.
- **Made in code:** the Telegram chat card, bubbles, ticks, send button, switch, "?" and underline.

## Sounds (`sfx.py`, times from `render.SFX`)

| Time | Sound | Peak | Pan |
|---|---|---|---|
| 1.00 | two-note blip ("online") | −27 dB | slightly left |
| 6.46 | switch click (on) | −28 dB | right |
| 7.57 | switch click (off) | −30 dB | right |
| 9.88 | soft pop (brain) | −27 dB | right |

## Easy to change (constants at the top of `_work/seq01/render.py`)

- **B-roll:** `CARD_IN`, `ONLINE`, `TYPE_IN`, `TYPE_STEP`, `SEND`, `TYPING`, `REPLY`, `PUSH_OUT`; the strings `"AI Bot"`, `"offline"` / `"online"`, `MSG_START`, `MSG_REPLY`, `TIME_TXT`.
- **Switch:** `TOGGLE_IN`, `TOGGLE_ON`, `TOGGLE_OFF`, `TOGGLE_OUT`, `SW_C`.
- **Reveal:** `Q_POP`, `WORDS`, `XOT_T`, `BRAIN_POP`, `UNDERLINE`, `TEXT_OUT`, `BRAIN_C`, `BRAIN_H`.
- **Senders:** `TG_POP`, `ROW_T`, `ROW_MSGS`, `ROW_Y`. To end them early, add an exit like `TEXT_OUT`.
- **Sounds:** `SFX`.

## Template candidates (add to `MOTION_SCENES.md` if the user likes them)

- **Status goes live** (B01): a chat card slides in, the status dot pops with one ripple, then a first message → typing → reply. Use it for "it's online / it works now".
- **Optional = switch** (B03): an on/off switch flips on the "you can" verb and back on the "or not" verb.
- **"?" → answer object** (B04): a "?" pops on the question word, then spins out as the answer's object twist-pops in its place, while the answer's words blur in on the other side.

## Feedback

- STOP 1: robot avatar sent; B02 (punch-in) rejected: "we don't need B02, just no animation at that time". The rest was accepted with the defaults.
- **Render 1 feedback:** "salom not slm"; "the first B-roll a bit longer, like 0.5 s, by slowing down the texting". Done in render 2: the first sender says "Salom, bormisiz?". The B-roll ends at 3.54 instead of 3.04, and the texting is slower: "/start" is typed in the input bar, sent on "ishlashni", and the dots run 0.6 s before the reply. Render 1's timing is kept in `_work/seq01/render_v1.py`.
- In future, give UI texting moments room to read: type the message, send it, show typing dots for about 0.5 s, then the reply.
- (no feedback on render 2 yet)
