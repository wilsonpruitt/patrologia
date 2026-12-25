#!/bin/zsh
HERE=${0:A:h}
S=/Users/wilsonpruitt/patrologia/raw/scans/victorine-b3/sweep-data
cd /Users/wilsonpruitt/patrologia/raw/scans/victorine-b3
for d in u0176 g05 u176 b54; do for f in $d/c[0-9][0-9][0-9].png; do mkdir -p $S/ocr/pl176-$d; echo "$f $S/ocr/pl176-$d/$(basename $f .png).json"; done; done | xargs -P5 -L1 python3 -W ignore "$HERE/ocr1.py"
echo ocrdone > $S/ocr.done
