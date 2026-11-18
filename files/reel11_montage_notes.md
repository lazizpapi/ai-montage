# Reel 11 (clusag reel 4 of 8): montage notes

**Topic:** people upload the same file (a book, a document) three or four times, open a new chat and upload it again, and Claude reads it in full every time, which eats tokens. Put your files in Projects instead. A project holds about 20 files; Claude reads them once, keeps them as a cache, and answers every prompt from them without spending your general limit.

This is the fourth reel from the clusag talk, built on reel10's renderer and reel8 v2's rules.

## Output

| File | Contents |
|---|---|
| `output/REELS/reel11_montage.mp4` | voice + 47 synthesized sounds |
| `output/REELS/reel11_montage_no-sfx.mp4` | voice only (silent CTA) |

**Specs:** 1080×1920, 29.97 fps, 45.41 s (1361 frames: his 1286 + a 2.5 s silent CTA), H.264 CRF 16 bt709, AAC 48 kHz stereo. There's no music.

## Brief and decisions (2026-11-04)

- **The brief:** "Yes, reel 4". The beat table and the defaults are in `_work/reel11/motion_scenario.md`.
- **The story:** "Marketing kitobi.pdf" uploaded in five chats vs a "Marketing" project with 20 files and a "Kesh".
- **The source** is `r4` from the silence-safe cutter: 2 runs, joint at 11.95 s. The matte came from the side session's queue.

## Build

- **`render.py`** was assembled once from reel10's: its head, look and kit sections (which include reel9's pieces), plus reel10's `series_strip`, the new timeline, the phrase plan and the cards.
- **New:**
  - `doc_icon` (typed documents: PDF / DOCX / XLSX / PPTX), `file_chip`
  - `card_hookA` (the book + composer drop), `card_hookB` (five chats, a per-word upload), `card_tk1` (the page streams + page counter + coins)
  - `folder_icon`, `sidebar2` (New chat / Chats / Projects / Artifacts), `card_sp1`, `card_tk2` (the Projects page + project card)
  - `knowledge_head`, `draw_tiles`, `card_tk3` (drop zone → 20 files + capacity), `card_sp2` (one read), `kesh_box`, `card_tk4` (data flies into the cache)
  - `project_head`, `card_sp3`, `card_tk5` (cache → Claude, the limit frozen), `card_sp4` (the answer), `card_end`
  - a **split → split push** (`SPLIT_PUSH`, in reel11's own `draw_split`)
- **Fixes in the previews:**
  - `RAIL_W` was reel9-only
  - the knowledge panel was empty for 1.4 s before the files arrived, so it now has a pulsing drop zone that fades as they land

## Checks

- **Both files:** 1361 frames, 45.41 s, 1080×1920, bt709, AAC 48 kHz stereo.
- **Peaks:** voice −1.5 dB, with sounds −1.2 dB.
- **Mux:** the voice is `r4_voice.wav`, padded with silence under the CTA.
- **Render:** 4 chunks of ~340 frames in parallel. Seams 340/341, 681/682, 1021/1022 and the CTA cut 1285/1286 match fresh renders (lowest at N every time).
- Checked on contact sheets (`prev/final_sheet.jpg`), not watched in real time.
