#!/bin/zsh
# render.sh: 300 dpi renders of PL 196 cols 683-887 (odd sheets) for four copies into raw/scans/victorine-c4/<copy>/c<odd>.png
# s262 K: 103 to col 787, pdf 446 = 789, K 107 for 791-801, K 111 for 803-865, K 115 for 867-887 (repeated sheets pdf 447,448 / 455,456 / 489,490 are rendered as c0787r, c0789r, c0799r, c0801r, c0863r, c0865r)
R=/Users/wilsonpruitt/patrologia/raw
typeset -A PDF K
PDF=(s262 $R/scans/pl196/w-s262/patrologiaecurs262unkngoog.pdf u0196 $R/scans/pl196/w-u0196/patrologiaecursu0196mign.pdf g104 $R/scans/pl196/patrologiaecurs104unkngoog.pdf cur $R/scans/pl196/w-cur196mign/patrologiaecur196mign.pdf)
K=(u0196 45 g104 41 cur 41)
for c in s262 u0196 g104 cur; do
  mkdir -p $R/scans/victorine-c4/$c
  for odd in $(seq 683 2 887); do
    o=$R/scans/victorine-c4/$c/c$(printf %04d $odd).png
    [ -f $o ] && continue
    k=$K[$c]
    if [ $c = s262 ]; then
      k=103
      [ $odd -ge 789 ] && k=104   # 789 -> pdf 446 (=(789+103)/2)
      p=$(( (odd + 103) / 2 ))
      [ $odd -ge 791 ] && p=$(( (odd + 107) / 2 ))
      [ $odd -ge 803 ] && p=$(( (odd + 111) / 2 ))
      [ $odd -ge 867 ] && p=$(( (odd + 115) / 2 ))
    else
      p=$(( (odd + k) / 2 ))
    fi
    pdftoppm -r 300 -f $p -l $p -gray -singlefile -png $PDF[$c] ${o%.png}
  done
done
# repeated sheets of s262
typeset -A REP
REP=(0787 447 0789 448 0799 455 0801 456 0863 489 0865 490)
for k in ${(k)REP}; do
  o=$R/scans/victorine-c4/s262/c${k}r
  [ -f $o.png ] || pdftoppm -r 300 -f $REP[$k] -l $REP[$k] -gray -singlefile -png $PDF[s262] $o
done
echo done > $R/scans/victorine-c4/render.done
