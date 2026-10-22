# REA 4: motion ideas (draft, not approved)

Source: `sources/REA/4rea.mp4`, 7.57 s, 1920×1080, **29.97 fps**, AAC 48 kHz. Same set as REA/1 (speaker x ≈ 640–1400,
head top ≈ y 60; monitor upper left, laptop lower left, lamp right).
Word times: `transcript.txt` (Gemini 3.1 Pro + MMS_FA).

> Sababi bu **texnikani** siz **sunʼiy intellektga oʻrgatish** orqali **har qanday veb-sayt** yoki **veb-dastur** ilovalarni
> **birga-bir nusxasini koʻchirsangiz** boʻladi.
> ("Because by teaching this technique to an AI, you can copy any website or web app one-to-one.")

Key words: texnikani 0.58 · sunʼiy intellektga 1.32–1.92 · oʻrgatish 2.02 · har qanday 2.75–3.21 · veb-sayt 3.25 ·
veb-dastur 3.95 · ilovalarni 4.61 · birga-bir 5.49 · nusxasini 6.07 · koʻchirsangiz 6.63 · boʻladi 7.15–7.49 (clip ends 7.57).

Free zones: left x 0–560 (over monitor + laptop), right x 1420–1920 (in front of the lamp). Nothing over the head.

## Concept A: "Teach it → any site → 1:1 copy" (recommended)

Continues REA/1 (cartridge + Claude) and REA/2 (left original / right copy).

| # | Time | Said | Visual | Motion |
|---|---|---|---|---|
| 1 | 0.55–1.3 | "bu texnikani" | REA cartridge from REA/1 pops in the left zone | Overshoot pop 0→1.12→1 (350 ms), small bob |
| 2 | 1.32–2.6 | "sunʼiy intellektga oʻrgatish" | Claude tile (3D slab from REA/1) pops beside it; cartridge flies + plugs in; a thin orange "learning" bar under the tile fills 0→100 % | Plug click on "oʻrgatish" 2.05; bar fills 2.05–2.60; tile squash + ring at full. SFX: click |
| 3 | 2.75–3.65 | "har qanday veb-sayt" | Right zone: a browser window springs up; its page **flips through real sites** (YouTube → Airbnb → Spotify → Netflix…), faster and faster, like a slot reel | Window pop at 2.75; page swaps every ~120 ms, accelerating on "har qanday"; lands on one site on "veb-sayt" 3.25 |
| 4 | 3.95–5.1 | "yoki veb-dastur ilovalarni" | Window morphs to an app window (sidebar + panels: Notion / Figma-like); or a phone slides out beside it | 250 ms shape tween on "veb-dastur"; app UI blocks drop in |
| 5 | 5.49–6.6 | "birga-bir nusxasini" | Left: Claude + cartridge slide out; **a second identical window slides out from behind the first** and parks to the left of the head; "=" or "1:1" pops between them | Copy slides 5.49–5.85 (ease-out, motion blur); "1:1" stamp on "birga-bir" 5.55 |
| 6 | 6.6–7.57 | "koʻchirsangiz boʻladi" | An orange scan line sweeps the original; the copy builds block by block as the line passes (wireframe → filled) | Sweep 6.63–7.10; green ✓ stamps on the copy on "boʻladi" 7.20; hold to end. SFX: soft whoosh on sweep, tick on ✓ |

Density: 6 beats in 7.5 s, but it is one continuous scene, so it reads as one idea, not six.

## Concept B: "The copier" (one object, characterful)

A flat pixel-art photocopier/scanner (Claude orange, REA cartridge slotted into its side) sits in the right zone.
- "texnikani … oʻrgatish": the cartridge clicks into the copier, its light turns green.
- "har qanday veb-sayt yoki veb-dastur": website cards (YouTube, Airbnb, Spotify, an app window) fall into the top tray one after another.
- "birga-bir nusxasini koʻchirsangiz": for each card, an identical copy shoots out of the output slot and stacks on the left side; last copy gets ✓ on "boʻladi".
Funnier, stronger metaphor for "copy". Costs: drawing the copier.

## Concept C: "Logo storm + 1:1" (light, fastest to build)

- "har qanday": 6–8 real site/app logos pop around the head, staggered ~80 ms, free-standing.
- "birga-bir": each logo gets an identical twin that slides out from behind it; a big "1:1" punches in low centre.
- "boʻladi": twins line up, ✓.
Least story, but quick.

## Left bare
0.00–0.55 "Sababi" (the clip starts mid-thought; a clean frame lets the cut from REA/3 breathe).

## Questions for the user
1. Which sites/apps to show on "har qanday veb-sayt yoki veb-dastur"? (YouTube, Airbnb, Spotify, Netflix, Notion, Figma…?)
2. Should the end frame (two windows, ✓) carry into REA/5?
3. Keep the REA cartridge + Claude callback from REA/1, or start fresh?

## Assets needed
- Logos of the sites you choose, transparent PNG (Flaticon), shown bare.
- 1–2 screenshots of each site's homepage, if you want the browser to show real pages (rebuilt or pasted small).
- Reusable already: `_work/rea1/assets/claude.png`, the REA cartridge + 3D slab code in `_work/rea1/render.py`,
  slot-reel code in `_work/cl7.1/render.py`, phone frame in `_work/rea2/render.py`.
