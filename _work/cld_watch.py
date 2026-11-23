"""Watch the Claude-course clips 2cld-9cld (2026-11-18) and print one line per change, for the main session's Monitor:
a session's STATUS.txt stage line, the queue markers (READY / RENDERED / DELIVERED), delivered files in output/cld/,
and the render queue's own log (clip start, every 10 %, RENDERED, failures). Polls every 5 s; the first pass only takes a baseline.
usage: python -u cld_watch.py [clips...]
"""
import json
import os
import sys
import time

WORK = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(WORK)
clips = sys.argv[1:] or [f"{n}cld" for n in range(2, 10)]


def snap():
    s = {}
    for c in clips:
        d = os.path.join(WORK, c)
        try:
            st = open(os.path.join(d, "STATUS.txt"), encoding="utf-8", errors="replace").read().strip().splitlines()[0]
        except (OSError, IndexError):
            st = None
        marks = tuple(m for m in ("READY", "RENDERED", "DELIVERED") if os.path.exists(os.path.join(d, m)))
        outs = tuple(f for f in (f"{c}_montage.mp4", f"{c}_montage_no-sfx.mp4") if os.path.exists(os.path.join(ROOT, "output", "cld", f)))
        s[c] = (st, marks, outs)
    try:
        q = json.load(open(os.path.join(WORK, "cld_queue_status.json"), encoding="utf-8"))
        s["_qlog"] = q.get("log", [])
        s["_qbeat"] = q.get("heartbeat", 0)
    except (OSError, ValueError):
        s["_qlog"], s["_qbeat"] = [], 0
    return s


prev = snap()
queue_dead_said = False
while True:
    time.sleep(5)
    try:
        cur = snap()
    except Exception as e:  # never die on a half-written file
        print(f"watch: read error {e}", flush=True)
        continue
    out = []
    for c in clips:
        (st0, m0, o0), (st1, m1, o1) = prev[c], cur[c]
        if st1 != st0 and st1:
            out.append(f"{c}: {st1}")
        for m in set(m1) - set(m0):
            out.append(f"{c}: {m}")
        for m in set(m0) - set(m1):
            if m != "READY":  # READY going away is the queue taking it; RENDERED says that
                out.append(f"{c}: {m} removed (re-render?)")
        for f in set(o1) - set(o0):
            out.append(f"{c}: output/cld/{f} written")
    seen = set(prev["_qlog"])
    for ln in cur["_qlog"]:
        if ln not in seen and "waiting for READY" not in ln:
            out.append(f"queue {ln}")
    age = time.time() - cur["_qbeat"] if cur["_qbeat"] else None
    if age is not None and age > 120 and not queue_dead_said:
        out.append(f"queue: heartbeat stopped ({age:.0f} s old)")
        queue_dead_said = True
    elif age is not None and age < 60:
        queue_dead_said = False
    for ln in out:
        print(ln, flush=True)
    prev = cur
