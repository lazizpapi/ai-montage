# 2clvid: the video's back is code (clvid series, 2026-11-01)

**Brief:** "analyze this and give me ideas", then direction A from `_work/2clvid/motion_ideas.md`. The user ruled out using the real monitor behind him ("no dont"): no screen replacement and no zoom into it.

**Files:** source `sources/clvid/2clvid.mp4` (3840×2160, 29.97 fps, 1684 frames, 56.19 s, voice peak −1.4 dB). Pipeline in `_work/2clvid/` (`render_v1.py` is the previous version). Renders in `output/clvid/`: `2clvid_montage.mp4`, `2clvid_montage_no-sfx.mp4` (v2); `2clvid_montage_v1*.mp4`.

**Transcript:** the Gemini key has no credits (HTTP 402), so whisper large-v3, corrected by hand (`text.json`), then `align_mms.py`. Least sure: "biz biladigan" (6 s), "oʻzi sizga" (20 s). Neither is on screen.

**Source quirks:** jump cuts at 10.54, 19.55, 32.90 s. The spike at 38.5 s is a hand swing, not a cut. The camera is locked off.

## Timeline (v2)

| Time | Word | Move |
|---|---|---|
| 0.71 | bunaqa | Video card rises on the left (697×1240, centre 820, 800), playing the real short, with 1clvid's view pill |
| 2.13, 2.55 | Veo, Seedance | Their logos pop on the right (3190, 540 and 1160) |
| 4.79, 4.92 | yaratmagan | Red scribbles draw on, logos dim |
| 7.30 | AI agentlar | Card flips 180° (0.66 s, homography, focal 3200); the back is a Claude window typing code until 10.1 |
| 8.61, 9.37 | Claude, ChatGPT | Logos pop into the same two slots; ChatGPT is the white icon |
| 10.30 | | Everything off by the cut at 10.54 |
| 10.54–14.52 | | Clean, source frames |
| 14.52–15.48 | Eng qizigʻi… sizga | "Video narxi" bill on the left (130, 340, 1200×800): Veo $$$, Seedance $$$, Jami $$$ |
| 15.73–17.07 | toʻliq | Hard punch-in ×1.22 about (2000, 620), hard cut back |
| 16.09 | tekinga | Bill rows struck, Jami → green $0, green BEPUL stamp on the chest |
| 17.45 | narsani | Three empty video cards pop on the left, a Claude spark turning in each |
| 18.09 | Claude | Claude pops on the right (3180, 860), pulses on 18.41, 21.22, 23.08 |
| 18.50–19.01 | yordamida yaratamiz | A scan line fills the cards with the three real shorts; off at 19.82 |
| 20.11 | videolar | Seven other icons fill in around him |
| 24.49 | xolos | They are thrown off with gravity and spin; Claude grows 16 % |
| 25.20 | Agar | Claude flies into the header of its model menu (2690, 360, 1060×900) |
| 25.70, 28.46 | Pro, Opus | Pro pill pops; selection and ✓ move from Sonnet to Opus |
| 31.12–32.05 | yaxshiroq sifatli | "Video sifati" meter fills 3 → 10 |
| 32.93 | Birinchidan | "1-qadam" chip |
| 34.28 | Claude | App icon pops on the left |
| 34.52–34.98 | | Cursor slides in, clicks on "yuklab" with a ripple |
| 34.98–35.60 | yuklab olamiz | Icon fills green from the bottom (spark stays white), chevrons, then ✓ stamp |
| 36.00 | buni | Browser window pops on the right; "claude.ai" types in its address bar |
| 37.12, 37.94 | brauzer, yaratmaymiz | Window bumps; red ✗ draws on, window dims |
| 38.22 | | The struck browser falls away, spinning |
| 39.20, 39.92 | Claude, yuklab | The green icon, still there, pulses on each |
| 40.42 | olganimizdan soʻng | The icon opens into the Claude app (110, 270, 1420×900): "Salom!" and a composer |
| 42.14–42.50 | oʻshanaqa videolarni | The three real shorts fan in on the right, playing |
| 43.22 | uchun | The composer lifts out of the app, glides low centre (960, 1450, 1920×380), types the prompt to 45.20 |
| 45.22, 45.52 | zoʻr, prompt | Accent ring; "prompt" tag pops above the corner |
| 46.55 | | 1clvid's dark stage comes up over him (0.44 s); the composer glides into a card |
| 46.95 | | The real short enters, heavily blurred (centre 2900, 1080; 799×1420) |
| 50.12–54.29 | detalli… qoidalari… | Eight lines land on their words; the card grows around them, centred; each line sharpens the video a step |
| 55.42 | yaxshi | Video goes fully sharp, ✓ stamp, held to the end |

## Assets

- Shorts: `sources/clvid/shorts/` (left, mid, right; muted). `mid` is "the video". It plays at t + 7 s at the opening and in the three cards, and t − 32 s in the fan and on the end card.
- `logos/veo.png` and `logos/seedance.png` are the user's. `prep.py` puts them on the kit's white squircle (`veo_ic`, `seedance_ic`) so they match the white ChatGPT icon. That tile is my choice.
- `ic_claude_green` is `ic_claude` recoloured in `prep.py`: terracotta → `(34, 158, 88)`, the white spark stays.

## Placeholders and my wording

- The "1.0M" view pill is the same placeholder as 1clvid's.
- The prompt, rule lines, "Video narxi", "Video sifati", "Salom!" and the $$$ are my wording, not his. $$$ avoids stating real prices.

## Sound

28 sounds through `amix=normalize=0`, listed in `render.SFX`: swish, pop, tick, click, thump, ding and `scratch` for the red scribble. −26 to −32 dB, each under 0.15 s. The voice is not ducked. That's above the usual "few sounds" for a 16:9 clip, so it's the first thing to cut if it feels busy.

## Checks

- v2: 1684 frames, same size and frame rate as the source; final audio peak −1.4 dB; 20 rendered frames sampled and looked at. Motion and sound were not reviewed in real time.
- v1, same pipeline: untouched frames against the source (Y, frame i to frame i, every 20th frame sampled in 0–0.7 s and 11–15 s) had a mean difference of about 0.7, from re-encoding at CRF 16. Not re-measured for v2.

## Feedback

- Don't use the real monitor behind him.
- v1 → v2: use 1clvid's real shorts; the user's Veo and Seedance logos; ChatGPT with the white background; Claude goes green on the download; 15–20 s and 34–43 s were boring.
