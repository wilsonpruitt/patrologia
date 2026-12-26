#!/bin/zsh
# sheetB.sh <odd>: crops (2 halves), TEI, open flags
cd /Users/wilsonpruitt/patrologia/translate/victorine-c3
p=$1
python3 tools/crop.py s262 $p 0 0 1 0.5 2000
python3 tools/crop.py s262 $p 0 0.5 1 1 2000
python3 tools/teisheet.py $p
echo "--- OPEN flags"
awk -F'\t' -v a=$p -v b=$((p+1)) '{c=substr($2,1,4)+0; if((c==a||c==b)&&$10=="OPEN")print $1,$2,$5,$6,"|",$7,"|",$11}' FLAGS.tsv
