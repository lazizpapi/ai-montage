# Reel 15 (clusag reel 8 of 8): montage notes

**Topic:** on some days and at some hours Claude's limit runs out much faster, and Claude posted about it officially on X. In Tashkent time that's Monday to Friday, 17:00 to 21:00. Remember it: if your limit goes faster than usual while you're working, you may simply be using it at the wrong time.

This is the last reel from the clusag talk, built on reel14's renderer and reel8 v2's rules.

## Output

| File | Contents |
|---|---|
| `output/REELS/reel15_montage.mp4` | voice + 39 synthesized sounds |
| `output/REELS/reel15_montage_no-sfx.mp4` | voice only (silent CTA) |

**Specs:** 1080×1920, 29.97 fps, 39.84 s (1194 frames: his 1119 + a 2.5 s silent CTA), H.264 CRF 16 bt709, AAC 48 kHz stereo. There's no music.

## Brief and decisions (2026-11-04)

- **The brief:** "lets go for 5-6-7-8 one by one", the same defaults as reels 1–7.
- **The beat table and the defaults** are in `_work/reel15/motion_scenario.md`. The running picture is one week × hours grid (Du … Ya, 06–24) whose Du–Ju 17–21 band fills red, with the limit meter draining whenever we're inside it.
- **Claude's X post** is drawn as a card in X's layout (Claude's mark, verified ✓, @claudeai) with skeleton text and a small chart as its image. It quotes nothing, because we don't have the post's real words. If the user has a screenshot, it can replace the card.
- **The series ends here:** the strip shows 8/8 with every tile ✓, and "8 ta lifehackning hammasi shu!" replaces the "Keyingisi" line.
- **The source** is `r8` from the silence-safe cutter: 3 runs, joints at 25.89 and 31.60 s, no jump cuts of his. The matte came from the side session's queue.

## Build

- **`render.py`** was assembled once from reel14's: head, look and kit (which carry `doc_icon`, the split → split push and the auto-fit slam), plus the new timeline, phrase plan and cards.
- **New:**
  - `heat_grid` (days across, hours down; day columns that light on their own beats or all at once, a red band that fills cell by cell, the 17:00 line with its pill), `centred_pill`
  - `card_hookA` (the grid) → `card_hookB` (the fast drain with flying coins), a push inside the hook split
  - `x_logo`, `mini_grid` (the post's chart), `x_post`, `card_tk1` (the post + "Rasmiy"), `card_sp1` (two lines highlight on "mana shu, mana shu", the limit drains over the chart)
  - `card_tk2` (Du…Ju one per beat, the 17:00 line), `card_sp2` (the band fills, "2× tez"), `card_tk3` (a pinned note), `card_sp3` (three tasks at 18:30), `card_tk4` (three bites), `card_end` ("Xato vaqt", three better times, series 8/8)
- **Fixes in the previews:**
  - the "Rasmiy" stamp covered the post's text lines, so it moved up beside the name
  - the wall chip said "Toshkent vaqti", the same words as the caption under it, so it now says "UTC+5"
- **Fix after the first full render:** the final sheet showed the X-post takeover as an empty white card for its first 0.6 s ("Bu haqida", before the post popped on "Claude"). The post now arrives with the card and "Claude" punches it. Only the first chunk was re-rendered, in two halves (`c0a`, `c0b`; `deliver.py` takes split chunk names).

## Checks

- **Both files:** 1194 frames, 39.84 s, 1080×1920, bt709, AAC 48 kHz stereo.
- **Peaks:** voice −1.5 dB, with sounds −1.2 dB.
- **Mux:** the voice is `r8_voice.wav`, padded with silence under the CTA.
- **Render:** 4 chunks of ~298 frames in parallel (the first later re-rendered as two halves). Seams 149/150, 298/299, 596/597, 895/896 and the CTA cut 1118/1119 match fresh renders (lowest at N every time); joined, checked and muxed by `_work/clreels/deliver.py`.
- Checked on contact sheets (`prev/final_sheet.jpg`), not watched in real time.
