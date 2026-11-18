# Reel 13 (clusag reel 6 of 8): montage notes

**Topic:** most people never look at the connectors. In claude.ai, "+" → Connectors shows every MCP connector that's switched on, and just being on costs limit: each one carries its own code, tools and prompt, and Claude reads them all on every message, even when nothing there is needed. Switch off the ones you don't use.

This is the sixth reel from the clusag talk, built on reel12's renderer and reel8 v2's rules.

## Output

| File | Contents |
|---|---|
| `output/REELS/reel13_montage.mp4` | voice + 40 synthesized sounds |
| `output/REELS/reel13_montage_no-sfx.mp4` | voice only (silent CTA) |

**Specs:** 1080×1920, 29.97 fps, 38.84 s (1164 frames: his 1089 + a 2.5 s silent CTA), H.264 CRF 16 bt709, AAC 48 kHz stereo. There's no music.

## Brief and decisions (2026-11-04)

- **The brief:** "lets go for 5-6-7-8 one by one", the same defaults as reels 1–5.
- **The beat table and the defaults** are in `_work/reel13/motion_scenario.md`. The story is claude.ai's Connectors page: eight on, six never used, switched off.
- **The source** is `r6` from the silence-safe cutter: 2 runs, joint at 31.16 s, plus his jump cuts at 47 and 538. It opens on a 1.5 s split hook ("connector va plaginlar") before his first full shot. The matte came from the side session's queue.

## Build

- **`render.py`** was assembled once from reel12's: head, look and kit, plus the new timeline, phrase plan and cards.
- **New:**
  - `conn_tile` (a flat lettered tile in the brand colour), `toggle`, `conn_list` (the Connectors page with an optional "last used" column)
  - `card_hook` (eight tiles), `card_tk1` (the "+" menu → Connectors), `card_sp1` (eight rows, all on), `card_tk2` (the tiles throw coins into a draining bar)
  - `card_sp2` (Gmail's config typing in a dark panel), `card_tk3` (its tools + prompt, a message sent)
  - `card_tk4` (the orbit: Claude visits each tile in turn, the token pill climbs, "kerakmas"), a take → take push
  - `card_sp3` (last used), `card_sp4` (six toggles off + stamp), `card_end` (per message before / after, a split → split push)

## Checks

- **Both files:** 1164 frames, 38.84 s, 1080×1920, bt709, AAC 48 kHz stereo.
- **Peaks:** voice −1.5 dB, with sounds −1.3 dB.
- **Mux:** the voice is `r6_voice.wav`, padded with silence under the CTA.
- **Render:** 4 chunks of 291 frames in parallel. Seams 290/291, 581/582, 872/873 and the CTA cut 1088/1089 match fresh renders (lowest at N every time). This was the first reel delivered with `_work/clreels/deliver.py`, which does the join, the seam check, both muxes, the peak check and the final sheet in one go.
- Checked on contact sheets (`prev/final_sheet.jpg`), not watched in real time.
