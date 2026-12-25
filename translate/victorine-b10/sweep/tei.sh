#!/bin/zsh
H=${0:A:h}; python3 $H/teipage.py $1 | grep -v '^\s*$' | grep -v '^\[/\?div[12]\]$' | grep -v '^\[/\?p\]$' | sed -e 's/^\[div[12]\]//; s/^\[p\]//; s/\[\/p\]$//'
