"""Dashboard for the Claude-course clips 2cld-9cld (2026-11-18): one line per clip.

Reads _work/<clip>/STATUS.txt (the clip session's own stage line), the queue markers (READY / RENDERED / DELIVERED),
_work/<clip>/RENDER_PROGRESS.txt and _work/cld_queue_status.json (the render queue's heartbeat).
usage: python cld_status.py [clips...]
"""
import json
import os
import sys
import time

WORK = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(WORK)
clips = sys.argv[1:] or [f"{n}cld" for n in range(2, 10)]


def ago(p):
    m = (time.time() - os.path.getmtime(p)) / 60
    return f"{m:.0f} min ago" if m >= 1 else "just now"


def first_line(p):
    try:
        return open(p, encoding="utf-8", errors="replace").read().strip().splitlines()[0]
    except (OSError, IndexError):
        return None


print(f"{'clip':6} {'stage (session)':62} {'render':40} out")
for c in clips:
    d = os.path.join(WORK, c)
    st = first_line(os.path.join(d, "STATUS.txt"))
    stage = f"{st} ({ago(os.path.join(d, 'STATUS.txt'))})" if st else ("folder made, no STATUS yet" if os.path.isdir(d) else "not started")
    marks = [m for m in ("READY", "RENDERED", "DELIVERED") if os.path.exists(os.path.join(d, m))]
    rp = first_line(os.path.join(d, "RENDER_PROGRESS.txt"))
    if rp and rp.startswith(("rendering", "retrying", "FAILED")):
        render = rp  # READY stays until the render is joined, so this beats "queued"
    else:
        render = "queued" if "READY" in marks else (rp or "-")
    outs = [f for f in (f"{c}_montage.mp4", f"{c}_montage_no-sfx.mp4") if os.path.exists(os.path.join(ROOT, "output", "cld", f))]
    print(f"{c:6} {stage[:62]:62} {render[:40]:40} {len(outs)}/2" + (f"  [{','.join(marks)}]" if marks else ""))

try:
    q = json.load(open(os.path.join(WORK, "cld_queue_status.json"), encoding="utf-8"))
    age = time.time() - q["heartbeat"]
    print(f"\nqueue: {'ALIVE' if age < 120 else 'STOPPED'} (heartbeat {age:.0f} s ago)"
          + (f", rendering {q['current']} {q['pct']} % ({q['frames']} frames, ~{q['eta_min']} min left)" if q.get("current") else ", idle"))
    for ln in q.get("log", [])[-4:]:
        print("  " + ln)
except (OSError, ValueError, KeyError):
    print("\nqueue: not started")
for lk in (".cld_heavy.lock",):
    p = os.path.join(WORK, lk, "owner.json")
    if os.path.exists(p):
        o = json.load(open(p, encoding="utf-8"))
        print(f"GPU lock: held by {o['clip']} since {o['since']} ({o['cmd'][:70]})")
