#!/bin/zsh
# ONE tesseract process at a time. a54 (control) then g79.
HERE=${0:A:h}
R=/Users/wilsonpruitt/patrologia/raw/scans/victorine-d0
S=$R/sweep-data
for c in a54 g79; do
  mkdir -p $S/ocr/$c
  for odd in $(seq 191 2 285); do
    f=$R/$c/c$(printf %04d $odd).png; o=$S/ocr/$c/c$(printf %04d $odd).json
    [ -f $o ] && continue
    OMP_THREAD_LIMIT=2 python3 -W ignore $HERE/ocr1.py $f $o
  done
  if [ $c = a54 ]; then for x in 0195 0197 0279 0281; do f=$R/a54/c$x-dup.png; o=$S/ocr/a54/c$x-dup.json; [ -f $o ] || OMP_THREAD_LIMIT=2 python3 -W ignore $HERE/ocr1.py $f $o; done; fi
done
echo ocrdone > $S/ocr.done
