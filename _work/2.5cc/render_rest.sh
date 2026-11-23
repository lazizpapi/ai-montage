#!/bin/sh
# the second half of render_chunks.sh, started early once Premiere was closed (more free RAM); then waits for the first four
export PYTHONUTF8=1
PY=../../.venv-win/Scripts/python
run() { $PY render.py full q$1.mp4 $2 $3 > render_$1.log 2>&1; echo "q$1 done $(date +%T)" >> chunks_done.txt; }
run 4 560 672 &
run 7 781 1000 &
run 8 1000 1225 &
run 2 123 420 &
run 0 0 99 &
wait
for q in q1 q3 q5 q6; do
  until grep -q "^$q done" chunks_done.txt 2>/dev/null; do sleep 10; done
done
echo ALL >> chunks_done.txt
cat chunks_done.txt
