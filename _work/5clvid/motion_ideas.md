# 5clvid: motion ideas (2026-11-01)

**Picked: A. The final timeline is in `files/5clvid_montage_notes.md`; a few times moved from the table below.**

## The clip

- `sources/clvid/5clvid.mp4`: 3840×2160, 29.97 fps, 24.26 s, voice peak −1.4 dB. Talking head, no B-roll. It's the outro of the clvid series.
- One jump cut at 18.65 s (frame 559), in the pause before "Agar". The big change at 22.1 s is his hands dropping, not a cut.
- The camera is locked off. The real monitor sits where it does in 2clvid, and it stays out of this plan because the user ruled it out there.
- The voice runs almost to the last frame (fading out by 24.2 s), so there's no spare time for an end screen.
- Text is whisper, corrected by hand, then force-aligned (`transcript.txt`), because the Gemini key still has no credits. Least sure: "orasida" (3 s) and the middle of the third sentence (13–15 s). Neither goes on screen.

**What he says**

| Time | Speech | Meaning |
|---|---|---|
| 0.42–6.34 | Bu haqida oʻzi video qilishim kerak emasdi, lekin koʻpchilik orasida trendda boʻlganligi uchun silarga oʻsha skillni berdim. | I wasn't going to make a video on this, but it's trending, so I gave you that skill |
| 7.00–12.35 | Chunki skill bu silarga eng kerakli boʻladigan narsa, sababi u oʻzi sizga prompt yozib beradi. | The skill is what you need most: it writes the prompt for you |
| 12.67–18.59 | U prompt sizni toʻliq, oxirigacha oʻzi siz xohlagan video chiqarishga yordam beradigan yagona narsa. | That prompt is the one thing that gets you the video you want, all the way |
| 18.75–21.80 | Agar sizga video yoqqan boʻlsa, videoga like va menga obuna boʻlib qoʻying. | If you liked it, like and subscribe |
| 22.08–24.26 | Keyingi videolarda koʻrishguncha, xayr, salomat boʻling. | See you in the next videos, bye |

**Frame (rough, from contact sheets)**

- Head stays around x 1450–2350, y 0–1060. Off-limits.
- Right zone: x 2450–3750, y 150–1000, over the poster and brick. Clear of his hands the whole clip; his arm swings in below y 1040 around 15.6 s.
- Left zone: x 100–1400, y 100–800, over the blinds. His left hand comes up to about y 850 at 7.2 s and 20.2 s.
- From 18.65 s his hands stay over his chest, y 1100–1800.
- On "berdim" his hands drop to rest, so there's no giving gesture to build on. The file lands beside him instead of coming from his palms.

## Directions

### A. "Skill → prompt → video" (recommended)

The outro sums up the whole tutorial in one chain. The skill file lands beside him, writes a prompt with no hands on the keyboard, then a one-sentence takeover shows skill → prompt → finished video. Like and subscribe follows on his own jump cut. It reuses 1clvid's video cards and 2clvid's Claude-style prompt card, so the series ends on objects viewers have already seen.

### B. "The Claude machine"

REA's 3D Claude slab returns. The skill is a cartridge that plugs in on "skill", and on "prompt yozib beradi" a long paper strip feeds out of the slab like a receipt, then the strip turns into the video. It's the most fun and reads without any text, but it's the slowest to build and looks less like the Claude-card style of 2clvid. The cartridge and slab code are in `_work/rea1/` and `_work/rea4/`.

### C. "Lean"

Only three moments: the file pops on "skillni", the prompt types beside it, then like and subscribe. He stays clean everywhere else, with no takeover. It's the fastest and suits a 24 s goodbye, but 12.67–18.59 has nothing on screen.

## Moment by moment (for A)

| # | Time | Land on | Move | Copy from |
|---|---|---|---|---|
| 1 | 0.42–2.50 | none | Clean. He's only setting up | |
| 2 | 2.54–4.50 | koʻpchilik 2.54, trendda 3.44 | 1clvid's three video cards in the right zone, counters rolling on "koʻpchilik". A green trend arrow draws on upward on "trendda" | `1clvid` cards, `cl1` arrow draw-on |
| 3 | 4.84–6.34 | skillni 5.56, berdim 5.96 | The cards shove off. A big SKILL.md file twist-pops in their place and gets a small settle on "berdim" | `cl2` ram-off, `draw_pop_image` |
| 4 | 7.30–9.63 | skill 7.30, kerakli 8.59 | The file pulses on "skill". An orange stamp "ENG KERAKLI" slams onto it on "kerakli" | `rea4` `stamp` |
| 5 | 10.87–12.35 | oʻzi 10.87, prompt 11.39, beradi 11.91 | A Claude composer rises under the file and the prompt types itself on these words. No cursor and no hands: that's the point | `reel3` composer |
| 6 | 12.60–18.65 | toʻliq 13.39, oxirigacha 13.83, xohlagan 15.21, video 15.67, yagona 17.91 | Takeover on 1clvid's dark stage. Skill → arrow → prompt card → arrow → video card. Rule rows ✓ on "toʻliq", a bar runs to 100 % on "oxirigacha", the video card sharpens and plays on "xohlagan video", everything but the prompt dims on "yagona" | `cl6` chain, `2clvid` move 9 |
| 7 | 18.65 | the jump cut | Hard cut straight back to him on his own cut, so no transition is needed | |
| 8 | 18.85–22.00 | like 20.34, obuna 21.02 | His real channel card low centre + cursor: Like fills, Subscribe → Subscribed, the bell rings, then the card leaves before "Keyingi" | `rea5` card, scaled to 4K |
| 9 | 22.08–24.26 | xayr 23.26 | Clean goodbye with one 👋 popping in the right zone on "xayr" | Fluent Emoji, `argon1` B05 pop |

**Look:** Claude's own design for the cards (cream `#FAF9F5`, ink `#141413`, Source Serif 4), matching 2clvid. The takeover uses 1clvid's dark stage. No neon or glow. About 8 tiny sounds on arrivals only, starting at −26 to −30 dB.

**Defaults I'd take unless told otherwise**

- The file is labelled "SKILL.md", since I don't know the skill's real name.
- The typed prompt is placeholder text until there's a real one from the skill.
- The video cards stay placeholders, as they are in 1clvid, until the real example videos arrive. Their 1.0M counters are placeholders too.
- The channel card uses the name and avatar from rea5. Its "4.83K subscribers" dates from October and may be out of date.

## Other note

Move 6 repeats the "blurry video sharpens" idea if 2clvid ends that way. If both clips are watched back to back, this one can open with the video already sharp and only play it.
