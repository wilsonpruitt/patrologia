#!/bin/zsh
# render.sh: 300 dpi renders of cols 887-991 (odd) for the four PL 196 copies into raw/scans/victorine-b10/<copy>/c<odd>.png
R=/Users/wilsonpruitt/patrologia/raw
typeset -A PDF K
PDF=(s262 $R/scans/pl196/w-s262/patrologiaecurs262unkngoog.pdf u0196 $R/scans/pl196/w-u0196/patrologiaecursu0196mign.pdf g104 $R/scans/pl196/patrologiaecurs104unkngoog.pdf cur $R/scans/pl196/w-cur196mign/patrologiaecur196mign.pdf)
K=(s262 115 u0196 45 g104 41 cur 41)
for c in s262 u0196 g104 cur; do
  mkdir -p $R/scans/victorine-b10/$c
  for odd in $(seq 887 2 991); do
    o=$R/scans/victorine-b10/$c/c$(printf %04d $odd).png
    [ -f $o ] && continue
    k=$K[$c]; [ $c = s262 ] && [ $odd -ge 931 ] && k=119   # s262: K 115 to col 929, pdf 523-524 repeat 927/929, K 119 from 931
    p=$(( (odd + k) / 2 ))
    pdftoppm -r 300 -f $p -l $p -gray -singlefile -png $PDF[$c] ${o%.png}
  done
done
