#!/bin/zsh
# ONE tesseract process at a time. b54 then u176; waits for a renderer to finish each file.
HERE=${0:A:h}
R=/Users/wilsonpruitt/patrologia/raw/scans/victorine-c5
S=$R/sweep-data
PRIO="$(seq 383 2 387) $(seq 393 2 411) $(seq 443 2 447) $(seq 487 2 495) $(seq 499 2 505) $(seq 579 2 585)"
for c in b54 u176; do
  mkdir -p $S/ocr/$c
  if [ $c = b54 ]; then ORDER="$PRIO $(seq 173 2 617)"; else ORDER=$(seq 173 2 617); fi
  for odd in ${=ORDER}; do
    f=$R/$c/c$(printf %04d $odd).png; o=$S/ocr/$c/c$(printf %04d $odd).json
    [ -f $o ] && continue
    n=0
    while [ ! -f $f ] || [ -f ${f%.png}.lock ] || [ $(( $(date +%s) - $(stat -f %m $f) )) -lt 4 ]; do sleep 3; n=$((n+1)); [ $n -gt 600 ] && break; done
    OMP_THREAD_LIMIT=2 python3 -W ignore $HERE/ocr1.py $f $o
  done
done
echo ocrdone > $S/ocr.done
