"""One-at-a-time lock for the heavy GPU steps of the Claude-course clips (2026-11-18): faster-whisper large-v3, MMS_FA alignment,
any torch / onnxruntime-gpu job. The GPU is an RTX 3050 with 6 GB, so two whisper large-v3 runs at once fail.

usage (from _work/<clip>/):  python ../cld_heavy.py <clip> -- <command> [args...]
  e.g. python ../cld_heavy.py 3cld -- ../../.venv-win/Scripts/python whisper_segments.py
Waits for the lock (_work/.cld_heavy.lock), runs the command, releases the lock and exits with the command's exit code.
A lock whose owner process is gone is taken over.
"""
import ctypes
import json
import os
import shutil
import subprocess
import sys
import time

WORK = os.path.dirname(os.path.abspath(__file__))
LOCK = os.path.join(WORK, ".cld_heavy.lock")


def alive(pid):
    k = ctypes.windll.kernel32
    h = k.OpenProcess(0x1000, False, int(pid))
    if not h:
        return False
    code = ctypes.c_ulong()
    k.GetExitCodeProcess(h, ctypes.byref(code))
    k.CloseHandle(h)
    return code.value == 259


def owner():
    try:
        return json.load(open(os.path.join(LOCK, "owner.json"), encoding="utf-8"))
    except (OSError, ValueError):
        return None


def main():
    if "--" not in sys.argv or sys.argv.index("--") < 2:
        sys.exit(__doc__)
    tag = sys.argv[1]
    cmd = sys.argv[sys.argv.index("--") + 1:]
    said = None
    while True:
        try:
            os.mkdir(LOCK)
            with open(os.path.join(LOCK, "owner.json"), "w", encoding="utf-8") as f:
                json.dump({"pid": os.getpid(), "clip": tag, "cmd": " ".join(cmd), "since": time.strftime("%H:%M:%S")}, f)
            break
        except FileExistsError:
            o = owner()
            if o is None:
                time.sleep(3)
                o = owner()
            if o is None or not alive(o["pid"]):
                shutil.rmtree(LOCK, ignore_errors=True)
                continue
            if said != o["pid"]:
                print(f"[cld_heavy] waiting: {o['clip']} holds the GPU lock since {o['since']} ({o['cmd'][:80]})", flush=True)
                said = o["pid"]
            time.sleep(10)
    print(f"[cld_heavy] lock taken by {tag}", flush=True)
    try:
        code = subprocess.call(cmd, env=dict(os.environ, PYTHONUTF8="1"))
    finally:
        shutil.rmtree(LOCK, ignore_errors=True)
        print(f"[cld_heavy] lock released by {tag}", flush=True)
    sys.exit(code)


if __name__ == "__main__":
    main()
