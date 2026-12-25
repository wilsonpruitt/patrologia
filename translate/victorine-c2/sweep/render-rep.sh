#!/bin/zsh
# render PL176 cols 41-175 (odd) from 4 copies at 300 dpi to raw/scans/victorine-c2/<copy>/c<odd,4 digits>.png
R=/Users/wilsonpruitt/patrologia/raw/scans
typeset -A PDF K
PDF=(b54 $R/pl176-1854/bim1854v176.pdf u0176 $R/pl176/patrologiaecursu0176mign.pdf u176 $R/pl176/patrologiaecursu176mign.pdf g05 $R/pl176/patrologiaecurs05migngoog.pdf)
K=(b54 1 u0176 13 u176 17 g05 11)
for c in g05 u176 u0176; do
  mkdir -p $R/victorine-c2/$c
  for odd in $(seq 41 2 175); do
    p=$(( (odd + K[$c]) / 2 ))
    out=$R/victorine-c2/$c/c$(printf %04d $odd)
    [ -f $out.png ] && continue
    pdftoppm -r 300 -gray -png -singlefile -f $p -l $p $PDF[$c] $out
  done
done
echo done > $R/victorine-c2/render-rep.done
