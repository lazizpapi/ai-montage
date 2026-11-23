"""Full render of 5 (Claude Code course) in cost-balanced chunks, POOL at a time, then the concat join -> video_noaudio.mp4.
python render_chunks.py [POOL]      (logs: render_K.log; chunk list: chunks.json)
A page frame costs ~0.6 s per motion-blur sample, a frame inside the window-in ~1.4 s per sample, a face frame ~0.15 s, so the
chunks are cut by that cost, not evenly. One 4K chunk takes ~3-4 GB (Python + decoder + x264): 5 at once need ~18 GB free."""
import json
import os
import subprocess
import sys
import time

SP = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SP)
import render as R  # noqa: E402

POOL = int(sys.argv[1]) if len(sys.argv) > 1 else 5
N_CHUNKS = 8
PY = os.path.join(os.path.dirname(os.path.dirname(SP)), ".venv-win", "Scripts", "python.exe")


def cost(f):
    t = f / R.FPS
    if t < R.ACTIVE_FROM:
        return 0.05
    if t < R.B[0]:
        return 0.15
    n = R.blur_samples(t)
    return n * (1.4 if t < R.B[0] + R.TIN else 0.6)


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
    time.sleep(3)

with open(f"{SP}/concat.txt", "w") as f:
    for i, _, _ in chunks:
        f.write(f"file 'q{i:02d}.mp4'\n")
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy",
                "-movflags", "+faststart", "video_noaudio.mp4"], cwd=SP, check=True)
print(f"[{time.time() - t0:6.0f}s] joined -> video_noaudio.mp4", flush=True)
