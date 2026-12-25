#!/bin/zsh
# ONE tesseract process at a time. b54 first, then the reprints (waits for the renderer render-rep.sh).
HERE=${0:A:h}
R=/Users/wilsonpruitt/patrologia/raw/scans/victorine-c2
S=$R/sweep-data
for c in b54 g05 u176 u0176; do
  mkdir -p $S/ocr/pl176-$c
  for odd in $(seq 41 2 175); do
    f=$R/$c/c$(printf %04d $odd).png; nx=$R/$c/c$(printf %04d $((odd+2))).png
    if [ $c != b54 ]; then
      while [ ! -f $nx ] && [ ! -f $R/render-rep.done ] && [ $odd -lt 175 ]; do sleep 5; done
      [ $odd -eq 175 ] && while [ ! -f $R/render-rep.done ]; do sleep 5; done
    fi
    OMP_THREAD_LIMIT=2 python3 -W ignore $HERE/ocr1.py $f $S/ocr/pl176-$c/c$odd.json
  done
done
echo ocrdone > $S/ocr.done
