# Reel 12 (clusag reel 5 of 8): montage notes

**Topic:** say "salom" to Claude first thing in the morning. That one message starts the 5-hour limit window, so by the time you've worked, eaten and got to the office only 2–3 hours of it are left, and they're fresh, for Opus or Fable. The better way is a cron job: Automation → Cron jobs → every day at 6 or 7 with a simple task ("check my calendar"), which starts the session by itself.

This is the fifth reel from the clusag talk, built on reel11's renderer and reel8 v2's rules.

## Output

| File | Contents |
|---|---|
| `output/REELS/reel12_montage.mp4` | voice + 55 synthesized sounds |
| `output/REELS/reel12_montage_no-sfx.mp4` | voice only (silent CTA) |

**Specs:** 1080×1920, 29.97 fps, 58.79 s (1762 frames: his 1687 + a 2.5 s silent CTA), H.264 CRF 16 bt709, AAC 48 kHz stereo. There's no music.

## Brief and decisions (2026-11-04)

- **The brief:** "lets go for 5-6-7-8 one by one" (relayed from the user by the side session), so reels 5–8 were built back to back with the same defaults as reels 1–4.
- **The beat table and the defaults** are in `_work/reel12/motion_scenario.md`. The story is one day on a timeline: a salom at 07:00, arrival at 10:00, then a cron job doing the salom by itself.
- **The source** is `r5` from the silence-safe cutter: 4 runs, joints at 28.26, 38.00 and 54.65 s, plus his own jump cuts at 739 and 1536. The matte came from the side session's queue.

## Build

- **`render.py`** was assembled once from reel11's: head, look and kit (which carry reel9–11's pieces, `series_strip` and the split → split push), plus the new timeline, phrase plan and cards.
- **New:**
  - `timeline` (a day axis 06–18 with a session bar), `sun`, `session_ring` (a countdown ring with Start)
  - `card_hook` (salom → Claude's good morning), `card_tk1` (the 5-hour ring), `card_sp1` / `card_tk2` / `card_sp2` (the day passes, what's left at 10:00)
  - `card_tk3` (the fresh slot), `card_tk3b` (the model menu, a take → take push)
  - `sidebar3` (with Automation), `hour_wheel`, `job_card`, `card_tk4`–`card_sp6` (the cron flow and the job running at 07:00)
- **`draw_slam` now auto-fits** the big word (`min(150, 150 × 940 / width)`), because PRODUKTIVROQ clipped at 150 px. Reels 13–15 carry the fix.

## Checks

- **Both files:** 1762 frames, 58.79 s, 1080×1920, bt709, AAC 48 kHz stereo.
- **Peaks:** voice −1.4 dB, with sounds −1.3 dB.
- **Mux:** the voice is `r5_voice.wav`, padded with silence under the CTA.
- **Render:** 4 chunks of ~440 frames in parallel. Seams 440/441, 881/882, 1321/1322 and the CTA cut 1686/1687 match fresh renders (lowest at N every time).
- Checked on contact sheets, not watched in real time.
