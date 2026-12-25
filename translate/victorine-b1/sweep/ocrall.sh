#!/bin/zsh
S=/private/tmp/claude-501/s/826141793762/scratchpad/vicB-setup
cd /Users/wilsonpruitt/patrologia/raw/scans/victorine-b1
for d in pl196-g104 pl196-cur pl196-u0196 pl175-g135 pl175-g37 pl176-g05 pl176-u0176 pl176-u176 pl196-s262; do for f in $d/c*.png; do mkdir -p $S/ocr/$d; echo "$f $S/ocr/$d/$(basename $f .png).json"; done; done | xargs -P5 -L1 python3 -W ignore $S/ocr1.py
echo ocrdone > $S/ocr.done
