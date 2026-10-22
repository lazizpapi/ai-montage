# REA 5: motion / transition ideas (draft, not approved)

Source: `sources/REA/5rea.mp4`, 4.44 s, 1920×1080, **29.97 fps**, AAC 48 kHz. Same set and framing as REA/1–4 and REA/6
(monitor with the orange Claude logo behind-left at x ≈ 240–620, y ≈ 360–590; laptop lower left; lamp right).
Word times: `transcript.txt` (Gemini 3.1 Pro + MMS_FA).

> **Videoni boshlashimdan oldin** videoga **layk** va menga **obuna boʻlishni unutmang** va **bizlar boshladik**.
> ("Before I start the video, don't forget to like it and subscribe — and here we go.")

Key words: boshlashimdan 0.38 · layk 1.59 · obuna 2.31 · unutmang 2.95 · bizlar 3.58 · **boshladik 3.90–4.36** (clip ends 4.44).
This is the last intro clip; REA/6 (24.6 s) starts the content, so "boshladik" is the transition into REA/6.
No big gesture to ride (hands move moderately the whole time), so the transition is driven by the word, not his hands.

Shared front half for every option: "layk" 1.59 → a like button pops beside him; "obuna" 2.31 → a Subscribe button gets
clicked by a cursor (red → grey) and the bell rings on "unutmang" 2.95. The 4.1 vector YouTube UI can be reused.

## T1: Dive into the monitor (recommended)
On "bizlar" 3.58 the camera starts creeping toward the Claude monitor behind him; on "boshladik" 3.90 it **rockets
into the screen** (zoom about the monitor centre, ease-in, heavy motion blur), the orange Claude logo fills the frame
→ hard cut on full orange → REA/6 opens **zoomed into the same monitor and pulls back out** to its normal framing
(0.35 s, ease-out). Same set in both clips, so it reads as one continuous camera move.
Cost: also render the first ~0.5 s of REA/6 (a short head piece, or REA/6's own render starts with it).

## T2: Press START (retro game)
The like/subscribe beats behave like a game HUD (pixel thumbs-up flies to a corner counter "+1", the bell is a coin
ding). On "bizlar" the whole frame shrinks into a pixel-art CRT/console screen sitting on paper; "PRESS START" blinks;
on "boshladik" START is pressed → CRT switch-off line → switch-on flash into REA/6 with a "LEVEL 1" card for 0.6 s.
Most on-style (pixel art) and the most fun; the most to build.

## T3: Play-button iris
"Before I start the video" → a red YouTube progress bar sits at the bottom, frozen at 0:00, its dot pulsing.
On "boshladik" the dot shoots right (the bar fills in 0.2 s) and a big red ▶ punches in centre; the frame is cut
through the ▶ triangle, which opens wide like an iris onto REA/6. "Press play" = "we've started".

## T4: Pixel shatter
On "boshladik" the frame breaks into ~40 px pixel blocks that fall and scatter (staggered, gravity, a little spin)
and the blocks of REA/6's first frame drop back in and stack into place, Tetris-style. Code only, no assets.

## T5: Whip pan through the lamp
Fast whip right on "boshladik" with streaking motion blur across the lamp; land from the left into REA/6.
Classic and cheap; the least "crazy".

## T6 (risky): Into the glasses
Push into his glasses lens; the reflection turns into the Claude logo / REA/6. The lens is ~60 px wide in the source,
so the zoom gets soft fast; it only works if the motion blur hides it.

## Questions for the user
1. Which transition? (T1 recommended; T2 if you want the wildest one.)
2. Should REA/5 + REA/6 be delivered as one file, or should REA/6 just start with the transition's second half?
3. Like/subscribe beats: YouTube UI buttons (like 4.1), or Flaticon icons (thumbs-up, bell) shown bare?

## Assets needed
- T1, T3, T4, T5: nothing new (YouTube UI rebuilt as vectors, Claude logo already fixed in `_work/1.2/assets/claude.png`).
- Like/subscribe as icons: thumbs-up + bell PNGs from Flaticon.
- T2: nothing required (pixel CRT drawn in code); a pixel-art console/TV PNG would make it nicer.
