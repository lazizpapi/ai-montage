# 3ccd → shared docs (for the master session to merge)

## CLAUDE.md
- Series table, **claude-code** row: add clip **3** (10.0 s, one page, opens on clip 2's last frame, ends held on the Local house with
  Remote Control off; pipeline `_work/3ccd/`, `output/claude-code/3_montage.mp4` + `_no-sfx` + `3_sfx_only.wav`; start from
  `files/3ccd_montage_notes.md`).
- Conventions table, claude-code voice peak: 3.mp4 is **−6.9 dB peak / −23.7 dB mean** (already cleaned, like 2.mp4 and 5.mp4); the sfx
  go 7.7 dB under clip 1's levels (`GAIN_DB` in `sfx.py`).

## INDEX.md
- §2 (clips): 3 — `sourses/caludec/3.mp4` → `output/claude-code/3_montage.mp4`, `3_montage_no-sfx.mp4`, `3_sfx_only.wav`.
- §3 (docs): `files/3ccd_montage_notes.md`.
- §5 (pipelines): `_work/3ccd/` — one-page clip on 5ccd's craft; `render.py` assembled once from `_parts/` (edit it directly);
  `prep.py c2last` renders clip 2's last frame via `_work/2ccd/render.py` (read-only import) into `assets/c2_last.png`;
  `render_v1.py` = the pre-craft version; `deliver.py`.

## STYLE.md §8 (moves) and the skill §4 ("Claude Code" table) + changelog (both copies)
- "it lives inside your own computer (local)" → **a house builds round the desk computer** (facade with a window onto the room, a
  Claude-orange roof dropping on, a door); the app's dark **"Local" picker** flies onto the gable as its sign; Claude Code runs full
  screen on the computer, the things clip 2 named (Kod · Agent · App) drop into the screen. `3ccd` `house_and_computer`, `facade`,
  `roof`, `door`, `monitor2`, `cc_screen_ui`, `local_picker`.
- "you can't control it from another computer / your phone" → the laptop slides in (its lid opens on a spring), the phone rises
  turned −4°, both running Claude Code; dashed lines to the house's door, packets run on the verb and stop at a red ✗ on the negating
  verb, the screens go "Ulanmoqda…" → "Ulanmadi". `3ccd` `devices`, `laptop2`, `phone2`, `device_screen`.
- "unless setting X is on" (an ending) → the setting as a dark plate in the app's colours dropping onto the door (the gate), its
  switch **off**, an orange ring on "…-masa"; held (the next clip answers). `3ccd` `rc_plate`.
- One camera over the page: on the hero (z 1.5) → on the house as it builds (z 1.22) → the whole page on the next sentence (z 1).
  `3ccd` `cam`.

## Skill §2 (rules), small additions
- `kit.draw_on` sets its own dash effect to trim a path, so it **replaces a dashed paint**: draw a dashed line on by hand
  (`drawLine` to a lerped end point). Found on 3ccd.
- Consolas has no **✻**: the welcome box needs a drawn spark (`3ccd` `spark`); 1ccd's terminals show a box there.

## Hand-offs
- Clip 3 opens on clip 2's last frame, rendered from `_work/2ccd/render.py` at the time 2ccd was READY. **If clip 2's ending changes,
  re-run `python prep.py c2last` in `_work/3ccd/` and re-render frames 0–23** (the push ends at 0.74 s).
- Clip 4 can open on clip 3's last frame: `cd _work/3ccd && python render.py still 9.98`.
