#!/bin/zsh
# D3: render PDF pages (not yet mapped to columns) at 300 dpi gray to raw/scans/victorine-d3/pdfp/<copy>/p<NNN>.png
R=/Users/wilsonpruitt/patrologia/raw/scans/pl177
O=/Users/wilsonpruitt/patrologia/raw/scans/victorine-d3/pdfp
for p in $(seq 243 336); do o=$O/a54/p$(printf %03d $p); [ -f $o.png ] || pdftoppm -r 300 -gray -png -singlefile -f $p -l $p $R/patrologiaecurs105unkngoog.pdf $o; done
for p in $(seq 234 336); do o=$O/g79/p$(printf %03d $p); [ -f $o.png ] || pdftoppm -r 300 -gray -png -singlefile -f $p -l $p $R/patrologiaecurs28unkngoog.pdf $o; done
echo done > $O/render.done
