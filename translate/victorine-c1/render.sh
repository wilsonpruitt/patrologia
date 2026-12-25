#!/bin/zsh
# render.sh: 300 dpi renders of PL 196 cols 63-201 (odd) for four copies into raw/scans/victorine-c1/<copy>/c<odd>.png
R=/Users/wilsonpruitt/patrologia/raw
typeset -A PDF K
PDF=(s262 $R/scans/pl196/w-s262/patrologiaecurs262unkngoog.pdf u0196 $R/scans/pl196/w-u0196/patrologiaecursu0196mign.pdf g104 $R/scans/pl196/patrologiaecurs104unkngoog.pdf cur $R/scans/pl196/w-cur196mign/patrologiaecur196mign.pdf)
K=(s262 43 u0196 45 g104 41 cur 41)
for c in s262 u0196 g104 cur; do
  mkdir -p $R/scans/victorine-c1/$c
  for odd in $(seq 63 2 201); do
    o=$R/scans/victorine-c1/$c/c$(printf %04d $odd).png
    [ -f $o ] && continue
    k=$K[$c]
    if [ $c = s262 ]; then
      k=43
      [ $odd -ge 99 ] && k=47
      [ $odd -ge 143 ] && k=51     # first copies of 139/141 are at pdf 93/94 under K 47
      [ $odd -eq 139 ] && k=47
      [ $odd -eq 141 ] && k=47
      [ $odd -ge 163 ] && k=55
    fi
    p=$(( (odd + k) / 2 ))
    pdftoppm -r 300 -f $p -l $p -gray -singlefile -png $PDF[$c] ${o%.png}
  done
done
