# 6ccd → shared docs (for the master session to merge)

## CLAUDE.md — Series table, the **claude-code** row

Clips: `1, 6` (add 6; 2–5 are the other sessions'). Text to add:

> **6** (30.0 s, one jump cut 12.78, ~84 % B-roll): finishes clip 5's last sentence, so it **opens on clip 5's held last page,
> pixel for pixel** (clip 5's `render.py` imported from a snapshot `_work/6ccd/c5_render.py`); the environment is handy but often
> not needed (a fanned deck of apps with empty Local slots, all ✓; "Foydasi": Notoʻgʻri stops short, Toʻgʻri fills), the Local
> menu → This computer on his face, then one folder for the code (step 2 Papka, a manila folder, real code typing on a computer,
> sheets Ilova / Agent / Istalgan lifting off the screen and sliding into the folder), held. `_work/6ccd/`, `files/6ccd_montage_notes.md`.

Conventions table: claude-code voice peak — clip 6 is **−5.5 dB** (clip 1 −1.3); its sfx are 4.5 dB lower (`G` in `render.py`).

## INDEX.md

- §2 (clips): `6ccd` — `sourses/caludec/6.mp4`, 29.96 s, 898 frames, jump cut 12.78 → `output/claude-code/6_montage.mp4`,
  `6_montage_no-sfx.mp4`, `6_sfx_only.wav`; notes `files/6ccd_montage_notes.md`.
- §3 (docs): `files/6ccd_montage_notes.md`.
- §5 (pipelines): `_work/6ccd/` — `render.py` is assembled from `_parts/` (head + 1ccd's helpers + scenes); **`c5_render.py`** is a
  snapshot of clip 5's `render.py` imported as a module for its pieces and its last frame; `deliver.py` makes both videos + the
  sfx-only wav (+ an enhanced-voice wav if one appears); `render.py strip` for move strips.
- §6 (assets): nothing new from the user; Lucide `globe`, `table`, `image`, `thumbs-up` copied into `_work/6ccd/src/lucide/`.

## STYLE.md §8 (move library) and skills/clusag-styling/SKILL.md §4 (both copies) — new rows, "Claude Code" table

| When he says… | Move | Code |
|---|---|---|
| (the clip continues the previous clip's held page) | **import the neighbour's `render.py` as a module** (a snapshot copy) and redraw its end state with its own formulas, so frame 0 equals its last frame exactly (check: `world0(0)` vs `c5.world(last)` max diff 0) and the objects can then move | `6ccd` `stage0`, `c5_render.py` |
| "in many cases you don't need X" | a fanned deck of app windows (wireframe site / chat / table / dashboard / form, turned ±7°, overlapping) lands; an empty dashed slot where X's tag would sit; all ✓ anyway on the negating verb; X dims beside them + his words in a grey pill | `6ccd` `deck`, `mini_app` |
| "used wrongly it helps little; used right it surely helps" | a paper card: X's control in the header, two segmented meters; the first lights two segments and stops ("Kam"), the second fills in a wave and turns green ✓ | `6ccd` `bars`, `meter` |
| "for now, click X in the menu" (face) | the product's dark picker opens its menu; your cursor clicks the row, an orange ✓; "= his gloss" under it | `6ccd` `f1_card` |
| "next, choose one folder; whatever code you write is kept in it" | a two-step strip (1 ✓ → 2 "?" → Papka); a folder (clip 5's `folder2` in manila) drops out of step 2 into a dashed slot; a computer where real code types behind Claude's cursor; each pair of lines lights and lifts off the screen as a named code sheet; the sheets slide into the folder behind its front plate (clipped to its inside), a count, the flap closes, ✓ + his words; a dotted arrow computer → folder | `6ccd` `stage1`, `code_screen`, `code_sheet`, `sheet_xf`, `folder1` |

## STYLE.md §7 / skill §2 — candidate rules (for the user's eye, not decided)

- When a clip continues a neighbour still being made, snapshot the neighbour's `render.py` and **diff it again before READY**:
  clip 5 went v1 → v2 while 6ccd was being built (its last hold moved from (1920, 1230) w 1480 to (1920, 1200) w 1560 and its ✓ /
  Saqlandi formulas changed); the first snapshot no longer matched.
- Never edit `render.py` (or remove `READY`) after creating `READY`: the queue may already have started; a broken edit would fail a
  retried chunk. Edit only after `RENDERED`, then delete `RENDERED` and touch `READY` to re-render. (6ccd trimmed its SFX list
  after the queue had started; the chunks had already loaded the file, so no harm, but it was luck.)
