#!/bin/zsh
HERE=${0:A:h}
S=/Users/wilsonpruitt/patrologia/raw/scans/victorine-c1/sweep-data
cd /Users/wilsonpruitt/patrologia/raw/scans/victorine-c1
for d in ${=COPIES:-u0196 g104 cur s262}; do for f in $d/c[0-9][0-9][0-9][0-9].png; do mkdir -p $S/ocr/pl196-$d; echo "$f $S/ocr/pl196-$d/$(basename $f .png).json"; done; done | xargs -P1 -L1 python3 -W ignore "$HERE/ocr1.py"
echo ocrdone > $S/ocr.done
