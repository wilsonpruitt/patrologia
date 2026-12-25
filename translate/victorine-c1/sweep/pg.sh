#!/bin/zsh
# usage: pg.sh <odd page> [copy=s262] : 4 native crops (2 columns x 2 halves) + our TEI for both columns
H=${0:A:h}; c=${2:-s262}
for s in L R; do for k in 0 1; do NOTEI=1 python3 $H/cropcol.py $c $1 $s $k 2 | head -1; done; done
python3 $H/teipage.py $1 | grep -v '^\s*$' | grep -v '^\[/div2\]' | sed -e 's/^\[div2\]//'
