"""One render queue for the clusag parts, so only one 4K part renders at a time (2026-11-03: four sessions rendering at once ran
the machine out of memory and every render died at 23:43).

A part's session creates _work/clusagN/READY when its render.py is final. This takes READY parts one at a time, lowest number
first: 4 chunks of `render.py full qK.mp4 f0 f1` in parallel, then joins them into video_noaudio.mp4, checks the decoded frame
count against NFRAMES and writes RENDERED (READY is removed). A failed chunk is retried once on its own. Before each part it
waits until no other `render.py full` is running. Progress goes to stdout (one line per 10 % of the part).

usage: python render_queue.py [parts...]   (default: 1 2 3 4 5; exits once every listed part is RENDERED)
"""
import os
import re
import subprocess
import sys
import time

WORK = os.path.dirname(os.path.abspath(__file__))
PY = os.path.join(os.path.dirname(WORK), ".venv-win", "Scripts", "python.exe")
FF = "ffmpeg"
CHUNKS = 4
ENV = dict(os.environ, PYTHONUTF8="1")


def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def nframes(d):
    m = re.search(r"^NFRAMES = (\d+)", open(os.path.join(d, "render.py"), encoding="utf-8").read(), re.M)
    return int(m.group(1))


def others_rendering():
    """command lines of render.py full processes that aren't ours"""
    ps = ("Get-CimInstance Win32_Process | Where-Object { $_.Name -like 'python*' -and $_.CommandLine -like '*render.py*full*' } "
          "| ForEach-Object { \"$($_.ProcessId)|$($_.CommandLine)\" }")
    out = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True).stdout
    return [ln for ln in out.splitlines() if ln.strip() and " q0.mp4" not in ln and " q1.mp4" not in ln and " q2.mp4" not in ln and " q3.mp4" not in ln and " qr" not in ln]


def done_frames(logf):
    try:
        txt = open(logf, encoding="utf-8", errors="replace").read()
    except OSError:
        return None, 0
    m = re.search(r"^frames (\d+) ->", txt, re.M)
    if m:
        return int(m.group(1)), int(m.group(1))
    fr = re.findall(r"frame (\d+)/", txt)
    return None, int(fr[-1]) if fr else 0


def count_frames(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames",
                          "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip()
    return int(out) if out.isdigit() else -1


def run_chunks(d, ranges, tag="q"):
    procs = []
    for k, (f0, f1) in enumerate(ranges):
        name = f"{tag}{k}"
        lf = open(os.path.join(d, f"queue_{name}.log"), "w")
        ef = open(os.path.join(d, f"queue_{name}.err"), "w")
        p = subprocess.Popen([PY, "render.py", "full", f"{name}.mp4", str(f0), str(f1)], cwd=d, stdout=lf, stderr=ef, env=ENV)
        procs.append((name, f0, f1, p, lf, ef))
    return procs


def render_part(n):
    d = os.path.join(WORK, f"clusag{n}")
    nf = nframes(d)
    step = -(-nf // CHUNKS)
    ranges = [(i * step, min(nf, (i + 1) * step)) for i in range(CHUNKS)]
    log(f"clusag{n}: start, {nf} frames in {CHUNKS} chunks {ranges}")
    procs = run_chunks(d, ranges)
    last = 0
    while any(p.poll() is None for _, _, _, p, _, _ in procs):
        time.sleep(20)
        tot = 0
        for name, f0, f1, p, _, _ in procs:
            fin, cur = done_frames(os.path.join(d, f"queue_{name}.log"))
            tot += fin if fin is not None else max(0, cur - f0)
        pct = tot * 100 // nf // 10 * 10
        if pct > last:
            log(f"clusag{n}: {pct} % ({tot}/{nf} frames)")
            last = pct
    names = []
    for name, f0, f1, p, lf, ef in procs:
        lf.close()
        ef.close()
        fin, _ = done_frames(os.path.join(d, f"queue_{name}.log"))
        if fin != f1 - f0:
            log(f"clusag{n}: chunk {name} ({f0}-{f1}) failed (exit {p.returncode}, {fin} frames), retrying it alone")
            (rn, rf0, rf1, rp, rlf, ref), = run_chunks(d, [(f0, f1)], tag=f"qr{name[-1]}_")
            rp.wait()
            rlf.close()
            ref.close()
            fin, _ = done_frames(os.path.join(d, f"queue_{rn}.log"))
            if fin != f1 - f0:
                log(f"clusag{n}: chunk {f0}-{f1} failed twice (exit {rp.returncode}); part NOT rendered")
                return False
            name = rn
        names.append(name)
    with open(os.path.join(d, "queue_parts.txt"), "w") as f:
        for name in names:
            f.write(f"file '{name}.mp4'\n")
    subprocess.run([FF, "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", "queue_parts.txt", "-c", "copy",
                    "video_noaudio.mp4"], cwd=d, check=True)
    got = count_frames(os.path.join(d, "video_noaudio.mp4"))
    if got != nf:
        log(f"clusag{n}: joined video has {got} frames, expected {nf}; part NOT rendered")
        return False
    with open(os.path.join(d, "RENDERED"), "w") as f:
        f.write(f"video_noaudio.mp4 {nf} frames, rendered by _work/render_queue.py at {time.strftime('%Y-%m-%d %H:%M')}\n")
    try:
        os.remove(os.path.join(d, "READY"))
    except OSError:
        pass
    log(f"clusag{n}: RENDERED, video_noaudio.mp4 {got} frames")
    return True


def main():
    parts = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5]
    failed = set()
    waiting_logged = set()
    while True:
        todo = [n for n in parts if n not in failed and not os.path.exists(os.path.join(WORK, f"clusag{n}", "RENDERED"))]
        if not todo:
            log("queue: all parts rendered" if not failed else f"queue: done; failed parts {sorted(failed)}")
            return
        ready = [n for n in todo if os.path.exists(os.path.join(WORK, f"clusag{n}", "READY"))]
        if not ready:
            key = tuple(todo)
            if key not in waiting_logged:
                log(f"queue: waiting for READY from parts {todo}")
                waiting_logged.add(key)
            time.sleep(30)
            continue
        busy = others_rendering()
        if busy:
            log(f"queue: {len(busy)} other render(s) running, waiting: " + "; ".join(b[:120] for b in busy))
            while others_rendering():
                time.sleep(30)
        n = ready[0]
        if not render_part(n):
            failed.add(n)


if __name__ == "__main__":
    main()
