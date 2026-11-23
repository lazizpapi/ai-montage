"""One render queue for the Claude-course clips (2cld-9cld, 2026-11-18), so only one 4K clip renders at a time.

Built on _work/render_queue.py (clusag): parallel 4K renders ran the PC out of memory on 2026-11-03.

Protocol, per clip folder _work/<clip>/:
  READY      the clip's session creates it when render.py is final (re-rendering after feedback: delete RENDERED, create READY).
  RENDERED   written here when video_noaudio.mp4 is joined and its frame count matches NFRAMES (READY is removed).
  DELIVERED  the clip's session writes it after muxing output/cld/<clip>_montage*.mp4.
  RENDER_PROGRESS.txt  written here while the clip renders: "rendering 40 % (300/750 frames), ~6 min left".
Never run `render.py full` yourself while this queue is alive: create READY and wait for RENDERED.

READY clips render one at a time, lowest number first: 4 chunks of `render.py full qK.mp4 f0 f1` in parallel, then joined into
video_noaudio.mp4. A failed chunk is retried once on its own. Before each clip it waits until no other `render.py full` runs.
The queue writes _work/cld_queue_status.json every 20 s (heartbeat) and exits when every listed clip has DELIVERED and none has
READY. If the heartbeat is older than 2 minutes the queue is gone: start it again in the background.
A second copy exits at once (lock: _work/.cld_queue.lock).

usage: python cld_queue.py [clips...]   (default: 2cld 3cld 4cld 5cld 6cld 7cld 8cld 9cld)
"""
import ctypes
import json
import os
import re
import shutil
import subprocess
import sys
import time

WORK = os.path.dirname(os.path.abspath(__file__))
PY = os.path.join(os.path.dirname(WORK), ".venv-win", "Scripts", "python.exe")
FF = "ffmpeg"
CHUNKS = 4
ENV = dict(os.environ, PYTHONUTF8="1")
LOCK = os.path.join(WORK, ".cld_queue.lock")
STATUS = os.path.join(WORK, "cld_queue_status.json")
DEFAULT = [f"{n}cld" for n in range(2, 10)]
state = {"current": None, "pct": None, "frames": None, "eta_min": None, "clips": {}, "log": []}


def log(msg):
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    state["log"] = (state["log"] + [line])[-30:]
    beat()


def beat():
    state["heartbeat"] = time.time()
    state["heartbeat_s"] = time.strftime("%Y-%m-%d %H:%M:%S")
    tmp = STATUS + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=1, ensure_ascii=False)
    os.replace(tmp, STATUS)


def alive(pid):
    k = ctypes.windll.kernel32
    h = k.OpenProcess(0x1000, False, int(pid))  # PROCESS_QUERY_LIMITED_INFORMATION
    if not h:
        return False
    code = ctypes.c_ulong()
    k.GetExitCodeProcess(h, ctypes.byref(code))
    k.CloseHandle(h)
    return code.value == 259  # STILL_ACTIVE


def take_lock():
    while True:
        try:
            os.mkdir(LOCK)
            with open(os.path.join(LOCK, "pid"), "w") as f:
                f.write(str(os.getpid()))
            return True
        except FileExistsError:
            try:
                pid = int(open(os.path.join(LOCK, "pid")).read().strip())
            except (OSError, ValueError):
                pid = None
            if pid and alive(pid):
                return False
            if pid is None:
                time.sleep(2)  # the other copy may be writing its pid right now
                try:
                    pid = int(open(os.path.join(LOCK, "pid")).read().strip())
                    if alive(pid):
                        return False
                except (OSError, ValueError):
                    pass
            shutil.rmtree(LOCK, ignore_errors=True)


def nframes(d):
    m = re.search(r"^NFRAMES = (\d+)", open(os.path.join(d, "render.py"), encoding="utf-8").read(), re.M)
    return int(m.group(1))


def others_rendering():
    """command lines of render.py full processes that aren't this queue's chunks"""
    ps = ("Get-CimInstance Win32_Process | Where-Object { $_.Name -like 'python*' -and $_.CommandLine -like '*render.py*full*' } "
          "| ForEach-Object { \"$($_.ProcessId)|$($_.CommandLine)\" }")
    out = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True).stdout
    return [ln for ln in out.splitlines() if ln.strip() and not re.search(r" (q\d|qr\d_\d)\.mp4", ln)]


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


def progress(d, clip, text):
    with open(os.path.join(d, "RENDER_PROGRESS.txt"), "w", encoding="utf-8") as f:
        f.write(f"{text}  [{time.strftime('%H:%M:%S')}]\n")
    state["clips"][clip] = text
    beat()


def render_clip(clip):
    d = os.path.join(WORK, clip)
    for fn in os.listdir(d):  # old chunks of an earlier render
        if re.fullmatch(r"(q\d|qr\d_\d)\.mp4|queue_.*\.(log|err)", fn):
            os.remove(os.path.join(d, fn))
    nf = nframes(d)
    step = -(-nf // CHUNKS)
    ranges = [(i * step, min(nf, (i + 1) * step)) for i in range(CHUNKS) if i * step < nf]
    log(f"{clip}: start, {nf} frames in {len(ranges)} chunks {ranges}")
    state.update(current=clip, pct=0, frames=f"0/{nf}", eta_min=None)
    progress(d, clip, f"rendering 0 % (0/{nf} frames)")
    t0 = time.time()
    procs = run_chunks(d, ranges)
    last = -1
    while any(p.poll() is None for _, _, _, p, _, _ in procs):
        time.sleep(20)
        tot = 0
        for name, f0, f1, p, _, _ in procs:
            fin, cur = done_frames(os.path.join(d, f"queue_{name}.log"))
            tot += fin if fin is not None else max(0, cur - f0)
        pct = tot * 100 // nf
        el = time.time() - t0
        eta = (el / tot * (nf - tot) / 60) if tot > 20 else None
        state.update(pct=pct, frames=f"{tot}/{nf}", eta_min=round(eta, 1) if eta is not None else None)
        progress(d, clip, f"rendering {pct} % ({tot}/{nf} frames)" + (f", ~{eta:.0f} min left" if eta is not None else ""))
        if pct // 10 > last:
            last = pct // 10
            log(f"{clip}: {pct} % ({tot}/{nf} frames)")
    names = []
    for name, f0, f1, p, lf, ef in procs:
        lf.close()
        ef.close()
        fin, _ = done_frames(os.path.join(d, f"queue_{name}.log"))
        if fin != f1 - f0:
            log(f"{clip}: chunk {name} ({f0}-{f1}) failed (exit {p.returncode}, {fin} frames), retrying it alone")
            progress(d, clip, f"retrying chunk {f0}-{f1}")
            (rn, rf0, rf1, rp, rlf, ref), = run_chunks(d, [(f0, f1)], tag=f"qr{name[-1]}_")
            while rp.poll() is None:
                time.sleep(20)
                beat()
            rlf.close()
            ref.close()
            fin, _ = done_frames(os.path.join(d, f"queue_{rn}.log"))
            if fin != f1 - f0:
                log(f"{clip}: chunk {f0}-{f1} failed twice (exit {rp.returncode}); see queue_{rn}.err; clip NOT rendered")
                progress(d, clip, f"FAILED: chunk {f0}-{f1} failed twice, see queue_{rn}.err")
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
        log(f"{clip}: joined video has {got} frames, expected {nf}; clip NOT rendered")
        progress(d, clip, f"FAILED: joined video has {got} frames, expected {nf}")
        return False
    mins = (time.time() - t0) / 60
    with open(os.path.join(d, "RENDERED"), "w") as f:
        f.write(f"video_noaudio.mp4 {nf} frames, rendered by _work/cld_queue.py in {mins:.0f} min at {time.strftime('%Y-%m-%d %H:%M')}\n")
    try:
        os.remove(os.path.join(d, "READY"))
    except OSError:
        pass
    progress(d, clip, f"RENDERED 100 % ({nf} frames in {mins:.0f} min)")
    state.update(current=None, pct=None, frames=None, eta_min=None)
    log(f"{clip}: RENDERED, video_noaudio.mp4 {got} frames in {mins:.0f} min")
    return True


def clip_state(clip):
    d = os.path.join(WORK, clip)
    for mark in ("READY", "DELIVERED", "RENDERED"):
        if os.path.exists(os.path.join(d, mark)):
            return mark
    return "not ready" if os.path.isdir(d) else "no folder yet"


def main():
    clips = sys.argv[1:] or DEFAULT
    if not take_lock():
        print("cld_queue: another copy is already running; exiting", flush=True)
        return
    try:
        failed = {}
        waiting = None
        log(f"queue: started for {' '.join(clips)}")
        while True:
            for c in clips:
                s = clip_state(c)
                if c in failed and s == "READY" and os.path.getmtime(os.path.join(WORK, c, "READY")) > failed[c]:
                    del failed[c]  # the session fixed it and asked again
                if c in failed or (s == "RENDERED" and state["clips"].get(c, "").startswith("RENDERED")):
                    continue  # keep the FAILED / RENDERED line with its details
                state["clips"][c] = "READY (queued)" if s == "READY" else s
            ready = [c for c in clips if c not in failed and clip_state(c) == "READY"]
            if not ready:
                if all(clip_state(c) == "DELIVERED" for c in clips):
                    log("queue: every clip DELIVERED; exiting")
                    return
                if waiting != tuple(clips):
                    log("queue: waiting for READY")
                    waiting = tuple(clips)
                time.sleep(20)
                beat()
                continue
            waiting = None
            busy = others_rendering()
            if busy:
                log(f"queue: {len(busy)} other render(s) running, waiting: " + "; ".join(b[:120] for b in busy))
                while others_rendering():
                    time.sleep(20)
                    beat()
            c = ready[0]
            if not render_clip(c):
                failed[c] = time.time()
    finally:
        shutil.rmtree(LOCK, ignore_errors=True)


if __name__ == "__main__":
    main()
