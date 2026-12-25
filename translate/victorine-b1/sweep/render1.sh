#!/bin/zsh
name=$1; pdf=$2; pg=$3; c=$4
d=/Users/wilsonpruitt/patrologia/raw/scans/victorine-b1/$name; mkdir -p $d
[ -s $d/c$c.png ] && exit 0
pdftoppm -f $pg -l $pg -r 300 -png -singlefile /Users/wilsonpruitt/patrologia/$pdf $d/c$c
