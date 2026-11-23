"""Wait for the queue to write RENDERED in this folder; exit early (code 2) if the queue's heartbeat goes stale (> 120 s)."""
import json, os, sys, time
SP = os.path.dirname(os.path.abspath(__file__))
ST = os.path.join(os.path.dirname(SP), "cld_queue_status.json")
t_end = time.time() + 3 * 3600
while time.time() < t_end:
    if os.path.exists(os.path.join(SP, "RENDERED")):
        print("RENDERED:", open(os.path.join(SP, "RENDERED")).read().strip()); sys.exit(0)
    try:
        age = time.time() - json.load(open(ST, encoding="utf-8"))["heartbeat"]
    except (OSError, ValueError, KeyError):
        age = 0
    if age > 120:
        print(f"queue heartbeat stale ({age:.0f} s)"); sys.exit(2)
    time.sleep(20)
print("timeout"); sys.exit(1)
