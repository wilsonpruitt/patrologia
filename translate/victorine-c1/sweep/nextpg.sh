#!/bin/zsh
H=${0:A:h}; p=$1
python3 $H/half.py s262 $p 0 >/dev/null; python3 $H/half.py s262 $p 1 >/dev/null
python3 $H/teipage.py $p | grep -v '^\s*$' | grep -v '^\[/div[12]\]' | sed -e 's/^\[div[12]\]//'
