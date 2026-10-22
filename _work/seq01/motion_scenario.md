# Motion scenario: seq01 (`Sequence 01.mp4`)

**Mode:** style transfer, series style (Claude theme, as 1.1b–1.4). **Clip:** 1920×1080, 23.976 fps, 14.22 s.
**Style:** the user's blue crumpled paper for B-roll; white Urbanist on the footage; Telegram UI rebuilt as vectors (Roboto);
user art bare with a soft drop shadow only (no tiles, outlines or labels). Pops are twist-pops with overshoot, holds drift,
hard cuts and the 1.1b push transition between B-roll and footage.

**User's brief (2026-10-09):**
1. "Endi bizni botimiz online va bu ishlashni boshlidi" → B-roll: a box pops in from the left side and shows the bot is online and working.
2. "Bu nima?" → on the face footage (not B-roll): text "bu botni xotirasi" on the left, the bot's robotic brain on the right (the user's brain PNG).
3. "Analyze the transcript and make your own scenarios for the rest."

Brief scenes: B01, B04. My additions: B03 (toggle), the "?" in B04, B05 (Telegram senders).

**User at STOP 1:** sent the robot avatar (`src/robot.png`); "we don't need B02, just no animation at that time" (the punch-in is dropped, 3.04–5.96 is plain).
Defaults taken: header name "AI Bot", status "online" in English, keep B03 and B05, B05 holds to the last frame.

**Word times** (Gemini text + MMS_FA alignment, `transcript.txt`):
endi 0.22 · botimiz 0.58 · onlayn 1.02 · ishlashni 1.82 · boshlaydi 2.24 · Lekin 2.98 · bitta 3.90 · narsani 4.12 ·
qoʻshmadim 4.50 · buni 5.64 · xohlasangiz 6.02 · qoʻshishingiz 6.46 · xohlasangiz 7.14 · qoʻshmasligingiz 7.57 ·
Bu 8.57 · nima 8.75 · Bu 9.13 · botning 9.47 · xotirasi 9.89 · Misol 10.75 · Telegramda 12.13 · hamma 12.65 · har 12.91 ·
xil 13.11 · yozadi 13.27 · Deylik 13.79 · end 14.22

**Safe zones (px, wide shot):** head with sway x 600–1190, y 90–600. Hands: lower-left x 480–690, y 540–880 (3.4–5.5 s);
both sides low at 0.5 s and 12.5 s (x 240–770 and 1270–1575, y 530+). Left zone x 60–720, y 60–520 (palm, dark green:
white reads well). Right zone x 1300–1880, y 40–620 (light blinds, then blue-grey brick from x 1530).

---

**v2 (user, after render 1):** "salom not slm"; "the B-roll a bit longer, ~0.5 s, with the texting slowed down". B01 now runs to 3.54: "/start" is typed into the input bar 1.30–1.72, sent on "ishlashni" (1.80), typing dots 2.12–2.74, reply 2.74, push 3.17–3.54. Steps 4–6 and the exit below are the v1 times.

### B01 · 0:00.0–0:03.0 · "endi bizda botimiz onlayn va bu ishlashni boshlaydi": the bot goes online   (B-roll; T33 slide-in + T13 UI)
**Said:** "Xoʻp, endi bizda **botimiz** **onlayn** va bu **ishlashni boshlaydi**." (OK, now our bot is online and starts working.)
**Visual idea:** the bot's Telegram chat lights up: the status turns online and it answers its first message.
**Design:**
- Full-screen blue crumpled paper (the user's photo, as 1.1b).
- A Telegram chat window card, 860×640, centred, white, radius 40, soft blue-black shadow.
  - Header (150 px): round bot avatar 104 px (the user's robot, head and shoulders, on a light-blue circle);
    name "AI Bot" (Roboto Medium 46, `#1f2329`); status line (Roboto 34): grey "offline" → Telegram-blue "online".
  - Chat area `#e4ebf1`. Outgoing bubble `#e1ffc7` "/start" with time and green ✓✓; incoming white bubble
    "Salom! Qanday yordam bera olaman?" (Hi! How can I help?). Thin input bar at the bottom ("Xabar…").
**Motion:**
1. 0.00 the clip opens on the paper; camera at ×1.10, pushing 2.5 %/s.
2. 0.04–0.42 the card **slides in from the left edge** (x −900 → centre, −6°→0°, ease-out-back, motion blur). Status: grey dot, "offline".
3. 0.96 "onlayn": a green dot pops on the avatar (0→1.3→1, 0.2 s) and one ring ripples out from it (0.35 s); the status
   cross-fades to "online"; the card thumps ×1.03.
4. 1.76 "ishlashni": the "/start" bubble pops in bottom-right (grows from its tail, 0.18 s overshoot).
5. 1.98 a typing bubble (three bouncing dots) appears on the left.
6. 2.20 "boshlaydi": it becomes the bot's reply bubble, which grows to full size (0.2 s); the ✓✓ on "/start" turn green.
**Exit:** 2.66–3.04 **push**: the B-roll slides off to the left and the footage comes in from the right (0.38 s, motion blur), landing on "Lekin".
**SFX:** soft two-note blip on "online" (1.00, −27 dB, centre).

### B03 · 0:06.0–0:08.57 · "xohlasangiz qoʻshishingiz… qoʻshmasligingiz mumkin": the optional switch   (new: toggle)
**Said:** "buni siz xohlasangiz **qoʻshishingiz** mumkin, xohlasangiz **qoʻshmasligingiz** mumkin." (You can add it if you want, or not.)
**Visual idea:** "optional" = an on/off switch that flips with his words.
**Design:** a free-standing iOS-style switch, 300×168, on the right of the head (centre 1560, 320, over the wide shot). Track grey `#c7ccd3` (off) / green `#34c759` (on); white knob 140 px with a soft shadow. No label.
**Motion:**
1. 5.96 "xohlasangiz": the switch pops in, off (scale 0→1.08→1, 0.22 s).
2. 6.44 "qoʻshishingiz": the knob slides right (0.16 s ease-in-out), the track fills green from the knob side.
3. 7.55 "qoʻshmasligingiz": the knob slides back left, the track goes grey.
4. Holds with a 6 px float.
**Exit:** 8.50–8.62 it shrinks out (0.12 s ease-in), clearing the spot for the "?".
**SFX:** tiny click on each flip (6.46 −28 dB, 7.57 −30 dB, panned right).

### B04 · 0:08.57–0:10.75 · "Bu nima? Bu botning xotirasi.": the memory reveal   (brief; T24 setup → answer + T01 words)
**Said:** "Bu **nima**? Bu botning **xotirasi**." (What is it? It's the bot's memory.)
**Visual idea:** a question mark asks with him, and the answer replaces it: the bot's brain on the right, its name on the left.
**Design (wide shot):**
- Right: big white "?" (Urbanist Black, 330 px, soft shadow) at (1570, 320); then the user's robotic brain, ~460 px wide, in the same place.
- Left: "Bu botning" (Urbanist ExtraBold 84 px, white) above "xotirasi" (Urbanist Black 140 px, white), left x 110,
  baselines 250 / 400; a Claude-orange underline `#d97757` under "xotirasi". Soft shadows.
**Motion:**
1. 8.67 "nima": the "?" twist-pops (0→1.1→1, 20°→0°, 0.24 s) and wobbles ±6° for 0.4 s.
2. 9.10 / 9.44 "Bu", "botning" blur in word by word (blur 12→0, 0.2 s).
3. 9.86 "xotirasi": the word blurs in big (scale 1.06→1); at the same moment the "?" spins out (0.12 s) and the **brain
   twist-pops** in its place (0.3→1.08→1, 15°→0°, 0.28 s, motion blur). The underline draws 10.02–10.32.
4. Hold: the brain floats ±6 px and breathes ±1.5 %; the text drifts 15 px/s right.
**Exit:** 10.72 "Misol": the left text slides down 40 px and fades (0.22 s). The brain stays for B05.
**SFX:** soft pop on the brain (9.88, −27 dB, panned right).

### B05 · 0:10.75–0:14.22 · "Telegramda hamma har xil yozadi": everyone writes differently   (T09 chat bubbles + T04 logo)
**Said:** "Misol uchun siz **Telegramda** **hamma** **har xil** yozadi. Deylik," (For example, on Telegram everyone writes differently. Let's say…)
**Visual idea:** different people send the bot different messages; the brain on the right is what has to remember them.
**Design (left zone, wide shot):**
- Telegram logo (`telegram.png`, bare, 130 px) at (230, 190).
- 3 rows below it, centres y 300 / 415 / 530: a person (user art, 104 px, bare) at x 200, and a white Telegram bubble from x 270
  (height 80, tail bottom-left, Roboto Medium 34 `#1f2329`, small grey time):
  "Salom, bormisiz?" · "Assalomu alaykum!" · "Narxi qancha??" (three ways to write; v2: "Salom", not "slm", per the user).
- People: 1.1b's art (programmer, SMM woman, business owner), unless the user sends new emojis.
**Motion:**
1. 12.08 "Telegramda": the logo twist-pops.
2. 12.60 / 12.86 / 13.12 ("hamma", "har", "xil"): each person pops, then its bubble grows from the tail 0.06 s later (0.18 s overshoot).
3. Hold: everything drifts 1 %/s; the brain keeps floating.
**Exit:** holds to the last frame (14.22). The sentence continues in the next clip ("Deylik, …").
**SFX:** none (the brain pop just before is enough).

---

**Left plain on purpose:** 3.04–5.96 ("Lekin men bu yoqqa bitta narsani qoʻshmadim"), per the user; it also keeps the "one thing" unspoiled before "Bu nima?".
