#!/bin/zsh
# ONE tesseract process at a time (other setups share the machine)
HERE=${0:A:h}
S=/Users/wilsonpruitt/patrologia/raw/scans/victorine-b5/sweep-data
cd /Users/wilsonpruitt/patrologia/raw/scans/victorine-b5
for d in g135 u175 g37 uv175; do for c in $(seq 29 2 85); do f=$d/c$c.png; mkdir -p $S/ocr/pl175-$d; echo "$f $S/ocr/pl175-$d/c$c.json"; done; done | xargs -P1 -L1 python3 -W ignore "$HERE/ocr1.py"
echo ocrdone > $S/ocr.done
