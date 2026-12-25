#!/bin/zsh
# usage: tp.sh <odd page> : make 3 strips of s262 and print compact TEI text
H=${0:A:h}; cd $H
p=$(printf "%04d" $1)
for k in 0 1 2; do python3 strips.py s262 $p $k >/dev/null; done
python3 teipage.py $1 | grep -v '^\s*$' | grep -v '^\[/div2\]' | sed -e 's/^\[div2\]//'
