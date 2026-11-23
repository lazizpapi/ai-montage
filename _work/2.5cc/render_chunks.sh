#!/bin/sh
# renders the chunks of 2.5 four at a time; each window move gets its own short chunk
export PYTHONUTF8=1
PY=../../.venv-win/Scripts/python
run() { $PY render.py full q$1.mp4 $2 $3 > render_$1.log 2>&1; echo "q$1 done $(date +%T)" >> chunks_done.txt; }
rm -f chunks_done.txt
run 1 99 123 &
run 6 757 781 &
run 5 672 757 &
run 3 420 560 &
wait
run 4 560 672 &
run 7 781 1000 &
run 8 1000 1225 &
run 2 123 420 &
wait
run 0 0 99
echo ALL >> chunks_done.txt
