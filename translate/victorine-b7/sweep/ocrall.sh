#!/bin/zsh
# usage: ocrall.sh [copy ...]   (default: b54 u0176 u176 g05); ONE tesseract at a time (other setups share the machine)
HERE=${0:A:h}
S=/Users/wilsonpruitt/patrologia/raw/scans/victorine-b7/sweep-data
cd /Users/wilsonpruitt/patrologia/raw/scans/victorine-b7
CP=("$@"); [[ ${#CP} -eq 0 ]] && CP=(b54 u0176 u176 g05)
for d in $CP; do mkdir -p $S/ocr/pl176-$d; for f in $d/c[0-9][0-9][0-9].png; do echo "$f $S/ocr/pl176-$d/$(basename $f .png).json"; done; done | xargs -P1 -L1 python3 -W ignore "$HERE/ocr1.py"
echo ocrdone > $S/ocr.$1.done
