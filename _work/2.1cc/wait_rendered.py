"""Wait for the shared queue to render this clip: exits 0 on RENDERED, 3 if the queue's heartbeat is older than 2 minutes
(then start `cld_queue.py 1.2cc 1.3cc 2.1cc` again from _work/), 4 if RENDER_PROGRESS.txt says FAILED."""
import json
import os
import sys
import time

SP = os.path.dirname(os.path.abspath(__file__))
STATUS = os.path.join(os.path.dirname(SP), "cld_queue_status.json")
while True:
    if os.path.exists(os.path.join(SP, "RENDERED")):
        print("RENDERED:", open(os.path.join(SP, "RENDERED"), encoding="utf-8").read().strip())
        sys.exit(0)
    try:
        prog = open(os.path.join(SP, "RENDER_PROGRESS.txt"), encoding="utf-8").read()
        if "FAILED" in prog:
            print(prog)
            sys.exit(4)
    except OSError:
        pass
    try:
        hb = json.load(open(STATUS, encoding="utf-8"))["heartbeat"]
    except (OSError, ValueError, KeyError):
        hb = time.time()
    if time.time() - hb > 150:
        print("queue heartbeat stale:", round(time.time() - hb), "s")
        sys.exit(3)
    time.sleep(30)
