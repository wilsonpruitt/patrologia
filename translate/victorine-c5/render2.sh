#!/bin/zsh
# extra renderer: $1 = copy, $2 = K, $3.. direction (down|up); skips existing files
R=/Users/wilsonpruitt/patrologia/raw/scans
typeset -A PDF
PDF=(b54 $R/pl176-1854/bim1854v176.pdf u176 $R/pl176/patrologiaecursu176mign.pdf)
c=$1; k=$2; dir=$3; mkdir -p $R/victorine-c5/$c
if [ $dir = up ]; then L=$(seq 617 -2 173); else L=$(seq 173 2 617); fi
for odd in ${=L}; do
  p=$(( (odd + k) / 2 )); out=$R/victorine-c5/$c/c$(printf %04d $odd)
  [ -f $out.png ] && continue
  [ -f $out.lock ] && continue
  touch $out.lock
  pdftoppm -r 300 -gray -png -singlefile -f $p -l $p $PDF[$c] $out; rm -f $out.lock
done
