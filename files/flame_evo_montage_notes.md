# flame_evo: blue flame evolution, stage 1–9 (demo, 2026-10-31)

Test of whether the user's 9 flame PNGs can play as one continuous animation. Not on a clip yet.

**Files:** `_work/flame_evo/` (`src/` the 9 PNGs, `prep.py`, `render.py`). Renders in `output/flame_evo/`: `flame_evo_demo.mp4` (dark background) and `flame_evo_alpha.mov` (ProRes 4444, transparent). Both 1200×1200, 29.97 fps, 9.78 s, silent.

**Dependency:** `prep.py` and `render.py` need `opencv-python-headless`, added to `.venv` for this job (optical flow and remap). It is not in the venv recreate line in `CLAUDE.md`.

**How it works**
- Each PNG is doubled and placed on one canvas, sitting on the same base line (`BASE_Y`). `SCALE` keeps the fire growing, because later PNGs are drawn smaller inside the same width.
- Morph: optical flow (Farneback, chosen over DIS for smoother silhouettes) in both directions between neighbours. Each frame warps both pictures toward each other.
- Wipe instead of a cross dissolve: pixels switch from base to tip with a noisy edge (`WIPE_SOFT`, `WIPE_HEIGHT`). A plain dissolve looked like a double exposure, worst on the book and laurel. With the wipe, the laurel climbs its branches.
- During holds, waves travel up the flame (`WOB_*`). Masked per stage so the book and laurel stay still.
- A small scale pop on each arrival (`POP_*`). All warps share one remap per frame, so there is no double resampling.

**Timeline constants:** `HOLD_FIRST` 0.80, `MORPH` 0.66, `HOLD` 0.30, `HOLD_LAST` 1.60. Retime here to land stages on words.

**Check:** `python render.py check` compares hold frames (wobble and pop off) with the prepared stages; max difference 0.000 on all 9.

**Limits:** the PNGs are about 410 px wide, so the demo is already a 2× upscale. Larger on frame goes soft without higher-resolution PNGs. The drops and sparkles only move with the morph; they don't float on their own during holds.
