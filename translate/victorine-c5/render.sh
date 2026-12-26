#!/bin/zsh
# C5 render: 300 dpi gray PNGs of odd sheets cols 173-617. b54 (control) K=1; u176 (the one reprint) K=17.
R=/Users/wilsonpruitt/patrologia/raw/scans
typeset -A PDF K
PDF=(b54 $R/pl176-1854/bim1854v176.pdf u176 $R/pl176/patrologiaecursu176mign.pdf)
K=(b54 1 u176 17)
for c in b54 u176; do
  mkdir -p $R/victorine-c5/$c
  for odd in $(seq 173 2 617); do
    p=$(( (odd + K[$c]) / 2 ))
    out=$R/victorine-c5/$c/c$(printf %04d $odd)
    [ -f $out.png ] && continue
    pdftoppm -r 300 -gray -png -singlefile -f $p -l $p $PDF[$c] $out
  done
done
echo done > $R/victorine-c5/render.done
