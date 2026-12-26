#!/bin/zsh
# render.sh: 300 dpi renders of PL 196 cols 265-403 (odd sheets) for four copies into raw/scans/victorine-c3/<copy>/c<odd>.png
R=/Users/wilsonpruitt/patrologia/raw
typeset -A PDF K
PDF=(s262 $R/scans/pl196/w-s262/patrologiaecurs262unkngoog.pdf u0196 $R/scans/pl196/w-u0196/patrologiaecursu0196mign.pdf g104 $R/scans/pl196/patrologiaecurs104unkngoog.pdf cur $R/scans/pl196/w-cur196mign/patrologiaecur196mign.pdf)
K=(u0196 45 g104 41 cur 41)
for c in s262 u0196 g104 cur; do
  mkdir -p $R/scans/victorine-c3/$c
  for odd in $(seq 263 2 405); do
    o=$R/scans/victorine-c3/$c/c$(printf %04d $odd).png
    [ -f $o ] && continue
    k=$K[$c]
    if [ $c = s262 ]; then
      k=59
      [ $odd -ge 295 ] && k=63
      [ $odd -ge 327 ] && k=67
      [ $odd -ge 359 ] && k=71
    fi
    p=$(( (odd + k) / 2 ))
    pdftoppm -r 300 -f $p -l $p -gray -singlefile -png $PDF[$c] ${o%.png}
  done
done
echo done > $R/scans/victorine-c3/render.done
