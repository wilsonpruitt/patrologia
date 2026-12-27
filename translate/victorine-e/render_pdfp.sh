#!/bin/zsh
# E: render PDF pages (not yet mapped) 300 dpi gray to raw/scans/victorine-e/pdfp/<copy>/p<NNN>.png
R=/Users/wilsonpruitt/patrologia/raw/scans/pl177
O=/Users/wilsonpruitt/patrologia/raw/scans/victorine-e/pdfp
for p in $(seq 440 645); do o=$O/a54/p$(printf %03d $p); [ -f $o.png ] || pdftoppm -r 300 -gray -png -singlefile -f $p -l $p $R/patrologiaecurs105unkngoog.pdf $o; done
for p in $(seq 440 630); do o=$O/g79/p$(printf %03d $p); [ -f $o.png ] || pdftoppm -r 300 -gray -png -singlefile -f $p -l $p $R/patrologiaecurs28unkngoog.pdf $o; done
echo done > $O/render.done
