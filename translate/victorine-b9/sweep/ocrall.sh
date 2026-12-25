#!/bin/zsh
# ONE tesseract process at a time (other setups share the machine). Waits for the renderer.
HERE=${0:A:h}
R=/Users/wilsonpruitt/patrologia/raw/scans/victorine-b9
S=$R/sweep-data
for c in b54 u0176 g05 u176; do
  mkdir -p $S/ocr/pl176-$c
  for odd in $(seq 739 2 837); do
    f=$R/$c/c$odd.png; nx=$R/$c/c$((odd+2)).png
    while [ ! -f $nx ] && [ ! -f $R/render.done ] && [ $odd -lt 837 ]; do sleep 5; done
    [ $odd -eq 837 ] && while [ ! -f $R/render.done ]; do sleep 5; done
    OMP_THREAD_LIMIT=2 python3 -W ignore $HERE/ocr1.py $f $S/ocr/pl176-$c/c$odd.json
  done
done
echo ocrdone > $S/ocr.done
