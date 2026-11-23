#!/bin/sh
# q0 and q2 again (stopped for memory while nine chunks ran): starts once the two short window-in chunks are done
export PYTHONUTF8=1
PY=../../.venv-win/Scripts/python
for q in q1 q6; do
  until grep -q "^$q done" chunks_done.txt 2>/dev/null; do sleep 10; done
done
run() { $PY render.py full q$1.mp4 $2 $3 > render_$1.log 2>&1; echo "q$1 done $(date +%T)" >> chunks_done.txt; }
run 0 0 99 &
run 2 123 420 &
wait
until grep -q "^ALL" chunks_done.txt 2>/dev/null; do sleep 10; done
echo LATE_DONE >> chunks_done.txt
cat chunks_done.txt
