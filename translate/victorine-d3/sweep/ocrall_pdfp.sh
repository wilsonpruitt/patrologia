#!/bin/zsh
# D3: ONE tesseract process at a time. OCR of every rendered PDF page, a54 then g79 -> raw/scans/victorine-d3/sweep-data/ocrp/<copy>/p<NNN>.json
HERE=${0:A:h}
R=/Users/wilsonpruitt/patrologia/raw/scans/victorine-d3
for c in a54 g79; do
  mkdir -p $R/sweep-data/ocrp/$c
  for p in $(seq 234 336); do
    f=$R/pdfp/$c/p$(printf %03d $p).png; o=$R/sweep-data/ocrp/$c/p$(printf %03d $p).json
    [ -f $o ] && continue
    [ $c = a54 ] && [ $p -lt 243 ] && continue
    n=0
    while [ ! -f $f ] || [ $(( $(date +%s) - $(stat -f %m $f) )) -lt 4 ]; do
      sleep 3; n=$((n+1)); [ -f $R/pdfp/render.done ] && [ ! -f $f ] && break; [ $n -gt 900 ] && break
    done
    [ -f $f ] || continue
    OMP_THREAD_LIMIT=2 python3 -W ignore $HERE/ocr1.py $f $o
  done
done
echo ocrdone > $R/sweep-data/ocrp.done
