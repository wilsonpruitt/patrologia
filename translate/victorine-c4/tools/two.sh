#!/bin/zsh
# two.sh odd : writes a.png (upper) b.png (lower) for s262 sheet and prints TEI
SP=/private/tmp/claude-501/s/826141793762/scratchpad
cd /Users/wilsonpruitt/patrologia/translate/victorine-c4/tools
python3 show.py ${2:-s262} $1 $SP/a.png 0 0.03 1 0.52 1500 >/dev/null; python3 show.py ${2:-s262} $1 $SP/b.png 0 0.5 1 0.98 1500 >/dev/null; python3 teisheet.py $1
