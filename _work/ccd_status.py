"""Dashboard for the Claude Code course clips 2ccd, 3ccd, 4ccd, 6ccd (2026-11-23): one line per clip.

Reads _work/<clip>/STATUS.txt (the clip session's own stage line), the queue markers (READY / RENDERED / DELIVERED),
_work/<clip>/RENDER_PROGRESS.txt, _work/ccd_queue_status.json (the render queue's heartbeat) and the GPU lock of cld_heavy.py.
usage: python ccd_status.py [clips...]
"""
import json
import os
import sys
import time

WORK = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(WORK)
clips = sys.argv[1:] or ["2ccd", "3ccd", "4ccd", "6ccd"]


def ago(p):
    m = (time.time() - os.path.getmtime(p)) / 60
    return f"{m:.0f} min ago" if m >= 1 else "just now"


def first_line(p):
    try:
        return open(p, encoding="utf-8", errors="replace").read().strip().splitlines()[0]
    except (OSError, IndexError):
        return None


print(f"{'clip':5} {'stage (session)':66} {'render':42} out")
for c in clips:
    d = os.path.join(WORK, c)
    st = first_line(os.path.join(d, "STATUS.txt"))
    stage = f"{st} ({ago(os.path.join(d, 'STATUS.txt'))})" if st else ("folder made, no STATUS yet" if os.path.isdir(d) else "not started")
    marks = [m for m in ("READY", "RENDERED", "DELIVERED") if os.path.exists(os.path.join(d, m))]
    rp = first_line(os.path.join(d, "RENDER_PROGRESS.txt"))
    if rp and rp.startswith(("rendering", "retrying", "FAILED")):
        render = rp
    else:
        render = "queued" if "READY" in marks else (rp or "-")
    n = c.replace("ccd", "")
    outs = [f for f in (f"{n}_montage.mp4", f"{n}_montage_no-sfx.mp4") if os.path.exists(os.path.join(ROOT, "output", "claude-code", f))]
    print(f"{c:5} {stage[:66]:66} {render[:42]:42} {len(outs)}/2" + (f"  [{','.join(marks)}]" if marks else ""))

try:
    q = json.load(open(os.path.join(WORK, "ccd_queue_status.json"), encoding="utf-8"))
    age = time.time() - q["heartbeat"]
    print(f"\nqueue: {'ALIVE' if age < 120 else 'STOPPED'} (heartbeat {age:.0f} s ago)"
          + (f", rendering {q['current']} {q['pct']} % ({q['frames']} frames, ~{q['eta_min']} min left)" if q.get("current") else ", idle"))
    for ln in q.get("log", [])[-4:]:
        print("  " + ln)
except (OSError, ValueError, KeyError):
    print("\nqueue: not started")
p = os.path.join(WORK, ".cld_heavy.lock", "owner.json")
if os.path.exists(p):
    try:
        o = json.load(open(p, encoding="utf-8"))
        print(f"GPU lock: held by {o['clip']} since {o['since']} ({o['cmd'][:70]})")
    except (OSError, ValueError):
        pass
