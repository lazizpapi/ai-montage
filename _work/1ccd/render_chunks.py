"""Full render of 1 (Claude Code course) in cost-balanced chunks, POOL at a time, then the concat join -> video_noaudio.mp4.
python render_chunks.py [POOL]      (logs: render_K.log; chunk list: chunks.json)
A frame inside a window move costs ~11 s (8 samples, his 4K frame scaled each time), a push ~9 s, the app window under the
cursor ~5.6 s, a page ~0.6 s, a face frame ~0.1 s (measured 2026-11-23), so the chunks are cut by that cost, not evenly.
One 4K chunk takes ~2 GB (Python + the x264 encoder): 6 at once fit with ~17 GB free."""
import json
import os
import subprocess
import sys
import time

SP = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SP)
import render as R  # noqa: E402

POOL = int(sys.argv[1]) if len(sys.argv) > 1 else 6
N_CHUNKS = 12
PY = os.path.join(os.path.dirname(os.path.dirname(SP)), ".venv-win", "Scripts", "python.exe")

WIN = [(R.B1[0], R.B1[0] + R.TIN), (R.B1[1] - R.TOUT, R.B1[1]), (R.B2[0], R.B2[0] + R.TIN), (R.B2[1] - R.TOUT, R.B2[1]),
       (R.B3[0], R.B3[0] + R.TIN), (R.B3[1] - R.TOUT, R.B3[1]), (R.B4[0], R.B4[0] + R.TIN)]


def cost(f):
    t = f / R.FPS
    if any(a <= t < b for a, b in WIN):
        return 11.0
    if any(p <= t < p + 0.6 for p in R.PUSHES):
        return 9.0
    n = R.blur_samples(t)
    if n > 1:
        return n * (1.4 if R.P9_OPEN <= t < R.P9_OK else 0.6)
    if any(a <= t < b for (a, b), _ in R.STRETCHES):
        return 0.6
    return 0.12


costs = [cost(f) for f in range(R.NFRAMES)]
total = sum(costs)
bounds, acc, k = [0], 0.0, 1
for f, cst in enumerate(costs):
    acc += cst
    if acc >= total * k / N_CHUNKS and k < N_CHUNKS:
        bounds.append(f + 1)
        k += 1
bounds.append(R.NFRAMES)
chunks = [(i, bounds[i], bounds[i + 1]) for i in range(len(bounds) - 1)]
json.dump(chunks, open(f"{SP}/chunks.json", "w"))
print(f"estimated {total / 60:.0f} CPU-min, {len(chunks)} chunks:", [(a, b) for _, a, b in chunks], flush=True)

env = dict(os.environ, PYTHONUTF8="1")
todo = list(chunks)
running = {}
t0 = time.time()
while todo or running:
    while todo and len(running) < POOL:
        i, a, b = todo.pop(0)
        if os.path.exists(f"{SP}/q{i:02d}.mp4") and os.path.exists(f"{SP}/q{i:02d}.done"):
            continue
        log = open(f"{SP}/render_{i}.log", "w")
        running[i] = (subprocess.Popen([PY, "render.py", "full", f"q{i:02d}.mp4", str(a), str(b)], cwd=SP, env=env,
                                       stdout=log, stderr=subprocess.STDOUT), log, a, b)
        print(f"[{time.time() - t0:6.0f}s] start q{i:02d} frames {a}-{b}", flush=True)
    for i in list(running):
        p, log, a, b = running[i]
        if p.poll() is not None:
            log.close()
            if p.returncode != 0:
                print(f"q{i:02d} FAILED ({p.returncode}), see render_{i}.log", flush=True)
                sys.exit(1)
            open(f"{SP}/q{i:02d}.done", "w").close()
            print(f"[{time.time() - t0:6.0f}s] done  q{i:02d}", flush=True)
            del running[i]
    time.sleep(5)

with open(f"{SP}/concat.txt", "w") as f:
    for i, _, _ in chunks:
        f.write(f"file 'q{i:02d}.mp4'\n")
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy",
                "-movflags", "+faststart", "video_noaudio.mp4"], cwd=SP, check=True)
print(f"[{time.time() - t0:6.0f}s] joined -> video_noaudio.mp4", flush=True)
