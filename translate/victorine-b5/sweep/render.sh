#!/bin/zsh
cd /Users/wilsonpruitt/patrologia
typeset -A K
K=(g135 167 g37 171 u175 169 uv175 177)
typeset -A F
F=(g135 patrologiaecurs135migngoog.pdf g37 patrologiaecurs37unkngoog.pdf u175 patrologiaecursu175mign.pdf uv175 patrologiaecursuv175mign_s4z0.pdf)
for n in g135 g37 u175 uv175; do
 d=raw/scans/victorine-b5/$n; mkdir -p $d
 for c in $(seq 29 2 87); do
  p=$(( (c+K[$n])/2 )); cc=$(printf %04d $c)
  [ -s $d/c$cc.png ] || pdftoppm -f $p -l $p -r 300 -gray -png -singlefile raw/scans/pl175/${F[$n]} $d/c$cc
 done
done
echo done > raw/scans/victorine-b5/render.done
