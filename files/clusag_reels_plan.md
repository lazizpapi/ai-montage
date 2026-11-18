# clusag → Reels: the cut plan (proposal, 2026-11-04)

The idea: re-cut the 11-min YouTube talk `sources/claude-usage/clusag.mp4` ("Claude limit, 8 lifehacks") into **one reel per lifehack**, montaged in the reel style (`files/REELS_reference_learnings.md` §12). This means 8 reels plus 2 optional extras.

**Status (2026-11-04): all eight are done.** reel8–reel15 are in `output/REELS/` (each with a `_no-sfx` copy), one notes file per reel (`files/reel8…reel15_montage_notes.md`) and a beat table in each `_work/reel<N>/motion_scenario.md`. The user approved reel 1, gave the v1 feedback that became the series rules (captions at his shoulders, no slow vibe, the silent YouTube CTA), then said "Yes" to reels 2, 3 and 4 and "lets go for 5-6-7-8 one by one". To make another reel from a talk, copy `_work/reel15/render.py` with its `prep.py`/`sfx.py`, point `SRC`/`CUTS` at the pre-cut, run `prep.py matte` (set `NFRAMES`), replace the timeline and cards, render in 4 chunks, and deliver with `_work/clreels/deliver.py`. The two optional extras below were not made.

## The 8 reels

Times are **absolute seconds in `clusag.mp4`**, cut on word boundaries from the clusag1–5 MMS transcripts (part offsets: p2 +142.51, p3 +310.74, p4 +451.22, p5 +612.88). "Length" is after tightening pauses to ≤ 0.22 s. He already speaks at reel pace, so tightening saves only 1–2 s.

| # | Name | Hook (his first words) | Source ranges (abs s) | Length | B-roll to port from clusag (vertical cards) |
|---|---|---|---|---|---|
| 1 | **10-xabar 11× qimmat** → Edit | "Bilarmidingiz siz Claudeʼga yozgan oʻninchi xabar … oʻn bir marta qimmat" | 0.08–16.58 · 90.03–104.32 · 123.08–142.34 | ~49 s | ten bubbles + 11× cost bars, read line + limit bites (clusag1 TK1); "eng katta xato" + his four wrong-fix bubbles typed on his voice; the ✎ Edit flow → "‹ 2 / 2 ›", "Tejaldi" |
| 2 | **Yangi chat** | "Har yigirma oʻttizta xabardan keyin … yangi chat ochishimiz zarur" | 145.63–192.59 | ~45 s | "100-xabar ≈ 2–3 mln token" counter, 5-hour limit half eaten, New chat button, summary → copy → paste into the new chat (clusag2) |
| 3 | **Bitta promptga hamma vazifa** | "Bilasizmi, toʻqson foiz odamga keladigan xayol …" / "Lekin yoʻq, unaqa emas" | 195.73–238.84 | ~42 s | "90 %" stat, split prompts vs one full prompt, context reload "2–3× kam" (clusag2) |
| 4 | **Projects** | "Koʻp holatlarda, odamlar oʻsha fayllarni uch toʻrt marta yuklaydi …" | 267.68–279.34 · 279.82–310.56 | ~41 s | the same file uploaded 3–4× eating tokens; Projects with ~20 files read once into a cache (clusag2) |
| 5 | **Ertalab "salom"** + cron | "Claudeʼga salom berasiz, yoki qanaqadir bitta message …" (title: "Koʻpchilik bu lifehack foydasini bilmaydi") | 322.86–350.07 · 385.63–413.58 | ~53 s | morning "salom" starts the 5-hour clock, timeline with you arriving at 10 and "2–3 soat" left; Automation → Cron jobs 07:00 "Kalendarimni tekshir" ✓ (clusag3 B4) |
| 6 | **Connectorlarni oʻchiring** | "connector va plaginlar. Koʻpchilik bunga eʼtibor qilmaydi …" | 414.80–451.04 | ~35 s | + → Connectors panel with MCP toggles on, Claude reading every tool on every message, toggles switched off (clusag3) |
| 7 | **Toʻgʻri model + effort** | "Men juda ham koʻpchilik odamni kuzataman, ular oddiy ishlarni ham Opus yoki Fable … qoʻyib qilishadi" | 453.54–464.04 · 543.81–547.17 · 571.50–612.80 | ~53 s | model picker + effort slider; the three task → model/effort recipes (Sonnet High · Opus/Fable Extra/High · Opus 5.5 Medium = 90 % of tasks) (clusag4) |
| 8 | **Pik soatlar** | "Claude ayrim kunlarda va kunning ayrim soatlarida oʻzining limitini juda ham tez ketkazib yuboradi" | 616.10–653.45 | ~36 s | Claude's official X post, week strip Du–Ju with 17:00–21:00 (Toshkent) in red, the limit draining faster (clusag5) |

### Optional extras

| # | Name | Hook | Source ranges | Length |
|---|---|---|---|---|
| 9 | **Token nima?** | "Sunʼiy intellektda soʻz degan tushuncha yoʻq" (drop "Chunki") | ≈ 48.3–80.15 | ~31 s; the coins-into-counter move the user loved in clusag1 |
| 10 | **Claude modellari** (Haiku / Sonnet / Opus / Fable by plan) | "Siz agar Claudeʼning bepul … versiyasida boʻlsangiz, sizda faqat ikkita model bor" | 476.92–493.19 · 499.27–516.15 · 521.39–539.41 | ~50 s; clusag4's models table as one card per model |

## Shared decisions

- **Framing.** The source is 3840×2160 and he's centred. Each reel's source is a vertical **1215×2160 crop at native pixels** (the full height, 9:16), centred on his head per camera shot (head cx from the RVM matte; he sways x ≈ 1340–2420). It renders at 1080×1920. The 4K gives room for a sharp ×1.3 punch-in, which the 1080p reels never had.
  - His hair sits high in the frame (~8 % from the top), so on his full shot it comes close to Instagram's top ~190 px. Check this on the style frame.
  - The split window (him small, head popping out) is unaffected.
- **Pre-cut once, for all 8.** A `_work/clreels/cut.py` writes `sources/REELS/clusag/r<n>.mp4` (vertical crop, pauses tightened, 10 ms audio crossfades at each joint) plus that reel's `transcript.txt`, remapped from the clusag MMS word times. No Gemini or whisper needed.
- **Look.** Use reel4's Windows-safe kit with **Claude orange** `#D97757` as the accent (as in reel3). The cards are the clusag objects on claude.ai cream (`#FAF9F5`, ink `#141413`, Source Serif 4): the limit card with bites, the token counter with coins, the rebuilt claude.ai thread. Captions are Inter Display Bold + DM Serif Display Italic.
- **Series identity.** A small "8 ta lifehack · N/8" chip with clusag's 8-tile navigator (the current tile orange).
- **CTA (decided by the user on reel8 v2):** after his last word, a **silent 2.5 s CTA**: the YouTube logo pops, marker doodles, "Toʻliq video uchun" + "*comment* +", an arrow drawn to Instagram's comment button (`draw_cta` in `_work/reel8/render.py`). The series strip stays on the last beat.
- **Pace (reel8 v2 feedback "slow vibe"):** a beat every ~3 s, real words, tokens as coins, one example carried from the hook to the payoff. Full-shot captions sit at his shoulders, per shot.
- **Names.** Continue the reel numbering: **reel8–reel15** (extras reel16–17), `_work/reel<n>/`, `output/REELS/reel<n>_montage.mp4` + `_no-sfx`.
- **Order of work.**
  1. The pre-cut for all 8 here.
  2. Reel 1 (reel8) as the pilot, with the usual stop on style frames.
  3. The other seven, one session each, copying the pilot's `render.py`.
