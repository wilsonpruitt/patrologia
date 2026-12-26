#!/bin/zsh
# ONE tesseract process at a time. g135 then g37; waits for the renderer to finish each file.
HERE=${0:A:h}
R=/Users/wilsonpruitt/patrologia/raw/scans/victorine-d2
S=$R/sweep-data
for c in g135 g37; do
  mkdir -p $S/ocr/$c
  for odd in $(seq 633 2 827); do
    f=$R/$c/c$(printf %04d $odd).png; o=$S/ocr/$c/c$(printf %04d $odd).json
    [ -f $o ] && continue
    n=0
    while [ ! -f $f ] || [ $(( $(date +%s) - $(stat -f %m $f) )) -lt 4 ]; do sleep 3; n=$((n+1)); [ $n -gt 900 ] && break; done
    OMP_THREAD_LIMIT=2 python3 -W ignore $HERE/ocr1.py $f $o
  done
done
echo ocrdone > $S/ocr.done
