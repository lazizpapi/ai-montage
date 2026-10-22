# REA 1: motion ideas (draft, not approved)

Source: `sources/REA/1rea.mp4`, 8.81 s, 1920×1080, **29.97 fps** (not the 23.976 of the 1.x series), AAC 48 kHz.
Word times: `transcript.txt` (Gemini 3.1 Pro + MMS_FA alignment).

> Mana shu sunʼiy intellektga xuddi mana shu texnikani **ulaganimdan** keyin, **Claude** sunʼiy intellekti bor-yoʻgʻi **bittagina prompt** orqali **Duolingo** ilovasini **noldan toʻliq** yasab berdi.
> ("Once I plugged this exact technique into this AI, Claude built the Duolingo app from scratch with just one prompt.")

Frame: speaker centred (about x 560–1350), monitor glowing at upper left, laptop lower left, lamp on the right.
Free zones: left x 0–520 (above the laptop), right x 1400–1920 (in front of the lamp), and above the head.

Key words: ulaganimdan 2.04–2.52 · Claude 3.16 · bittagina 4.53 · prompt 5.01 · Duolingo 5.83 · noldan 7.03 · toʻliq 7.77 · berdi 8.37–8.65 (clip ends 8.81).

## Concept A: "Plug in → one prompt → the app builds itself" (recommended)

| # | Time | Said | Visual | Motion |
|---|---|---|---|---|
| 1 | 0.25–3.0 | "Mana shu sunʼiy intellektga" | Claude starburst, big and free-standing, left zone | Overshoot pop at 0.25 (scale 0→1.12→1, 400 ms), slow idle drift |
| 2 | 1.55–2.6 | "texnikani ulaganimdan" | The "technique" as an object (a cartridge, chip or plug) on the right; a cable arcs over the head to Claude | Object slides in from the right edge at 1.55; the cable draws on (stroke-on, 350 ms); the plug **clicks in on "ulaganim" ~2.25**; Claude gives a one-frame squash and an orange "power-on" ring. SFX: click |
| 3 | 3.16 | "Claude" | Claude starburst spins one notch (a 45° snap with overshoot) as its name is said; the cable fades out | 200 ms snap |
| 4 | 4.1–5.7 | "bor-yoʻgʻi bittagina prompt orqali" | A single chat input bar slides up low centre (over the desk). A **big "1"** pops behind the head on "bittagina" 4.53 | Bar rises 4.10; types a short prompt 4.6–5.3; cursor hits ↑ send on "orqali" ~5.5. SFX: tick on send |
| 5 | 5.6–6.9 | "Duolingo ilovasini" | The sent message flies into a phone mockup that springs up in the right zone; the Duolingo owl splash fills the screen **on "Duolingo" 5.83** | Message flies up-right (250 ms, ease-in); the phone pops with a slight tilt that settles; the owl does a little hop |
| 6 | 7.0–8.81 | "noldan toʻliq yasab berdi" | On "noldan" the screen wipes to an empty wireframe grid with "0 %"; Duolingo lesson UI blocks drop in one by one (top progress bar → owl + speech bubble → question → 4 answer tiles → green CHECK button) while the counter rolls 0→100 % | Blocks land roughly every 180 ms with a small bounce; the counter hits 100 % on "toʻliq" 7.77; a green ✓ stamp lands on "berdi" 8.37. SFX: soft ticks on 2 of the blocks, ding on the ✓ |

Density: 6 beats in 8.8 s is dense, but this is a hook (STYLE_PLAYBOOK §1.1: the hook is the most designed moment). Nothing is left bare except 2.9–4.1 ("keyin, Claude sunʼiy intellekti"), where only the small notch snap happens.

## Concept B: "Proof on screen" (full takeover, literal)

0–3.1 stays on the speaker with a Claude logo + plug beat (as A1–A2). From 4.1 a **full-screen takeover**: a rebuilt Claude chat window on the light surface. One prompt is typed and sent on "orqali"; Claude's reply streams in; on "Duolingo" the right half of the window opens a preview panel (like Artifacts) where the Duolingo app builds itself (A6), ending on ✓ at "berdi". Strongest "receipt" feel and closest to the ChatGPT reference hook (UI action). Costs: more UI to rebuild, and the speaker is hidden for 4.7 s.

## Concept C: "Kinetic numbers" (light, around the head)

- "bittagina prompt": a huge white **1** behind the head (needs a person matte) plus the word "PROMPT" low centre.
- "noldan toʻliq": a big counter **0 → 100 %** at the bottom, with a thin green bar filling along the desk edge.
- "Duolingo": the owl peeks up from the bottom-right edge and hops back down on "berdi".
Quickest to build and least literal.

## Open questions for the user

1. What is "mana shu texnika"? (a skill file, a prompt template, an MCP, Claude Code…) That decides how beat 2 looks (cartridge, document, plug).
2. Does the graphic need to carry over into `REA/2.mp4`? The sentence ends at 8.65 and the clip at 8.81, so the ✓ only gets about 0.4 s.
3. Theme: Duolingo green (#58CC02) + Claude orange, or the blue paper from the Claude reference?

## Assets that would help

- Duolingo owl (Duo) as a transparent PNG, and the app icon.
- 2–3 real screenshots of a Duolingo lesson screen (to rebuild as vectors, not paste).
- Their real prompt text if they want it shown in beat 4 (otherwise a short Uzbek line like "Duolingo kabi ilova yasab ber").
- Claude logo: the fixed copy `_work/1.2/assets/claude.png` exists.
