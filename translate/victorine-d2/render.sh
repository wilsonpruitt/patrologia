#!/bin/zsh
# D2 render: 300 dpi gray PNGs of odd sheets cols 633-827. g135 K=159, g37 K=171, u175 K=169 (v175 K=177 not rendered)
R=/Users/wilsonpruitt/patrologia/raw/scans
typeset -A PDF K
PDF=(g135 $R/pl175/patrologiaecurs135migngoog.pdf g37 $R/pl175/patrologiaecurs37unkngoog.pdf)
K=(g135 159 g37 171)
for c in g135 g37; do
  mkdir -p $R/victorine-d2/$c
  for odd in $(seq 633 2 827); do
    p=$(( (odd + K[$c]) / 2 ))
    out=$R/victorine-d2/$c/c$(printf %04d $odd)
    [ -f $out.png ] && continue
    pdftoppm -r 300 -gray -png -singlefile -f $p -l $p $PDF[$c] $out
  done
done
echo done > $R/victorine-d2/render.done
