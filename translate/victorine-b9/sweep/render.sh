#!/bin/zsh
# render PL176 cols 739-837 (odd) from 4 copies at 300 dpi to raw/scans/victorine-b9/<copy>/c<odd>.png
R=/Users/wilsonpruitt/patrologia/raw/scans
typeset -A PDF K
PDF=(b54 $R/pl176-1854/bim1854v176.pdf u0176 $R/pl176/patrologiaecursu0176mign.pdf u176 $R/pl176/patrologiaecursu176mign.pdf g05 $R/pl176/patrologiaecurs05migngoog.pdf)
K=(b54 1 u0176 13 u176 17 g05 19)
for c in b54 u0176 u176 g05; do
  mkdir -p $R/victorine-b9/$c
  for odd in $(seq 739 2 837); do
    p=$(( (odd + K[$c]) / 2 ))
    out=$R/victorine-b9/$c/c$odd
    [ -f $out.png ] && continue
    pdftoppm -r 300 -png -singlefile -f $p -l $p $PDF[$c] $out
  done
done
echo done > $R/victorine-b9/render.done
