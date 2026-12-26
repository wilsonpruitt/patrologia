# 90021: pending patches, stint S134 (2026-12-26), cols 698B-713B

Finds tested once each in `raw/scans/victorine-d2/sweep-data/patched.xml` and in the chunk (`\n` = line break in the XML).

1. **0713A** (chunk 0027) `cum saporem in\ncircumscriptae veritatis` > `cum saporem\nincircumscriptae veritatis`. The print (g135) has one word, plain, inside the line. Gregory, *Moralia* (21427, 0716A), the source, has *saporem incircumscriptae veritatis contemplatione subita*. As ours stands, God's truth is "circumscribed", the reverse.
2. **0702C** (chunk 0023) `ascribitur. Deus enim est, qui <hi>operatur in\nnobis` > `ascribitur. <hi>Deus enim est, qui operatur in\nnobis`. The print sets the whole clause in italic here. ⚠ **A present patch is at the wrong place:** the row "0715A" of `data/tei-patches/90021.json` (`<hi>Deus enim est, qui operatur in\nnobis`) is meant for 0715A, but its find string stands only at 0702C and has changed that. Best: re-aim that row, which makes this patch needless, as in 3.
3. **0715A** (chunk 0028, stint S135) `<hi>Deus</hi> \n enim est, qui <hi>operatur in nobis et velle` > `Deus enim est, qui <hi>operatur in nobis et velle`. The print has *Deus* upright here (seen in g135 c0715). This is what the misplaced row meant.
4. **0699D** (chunk 0022) `(Sap. II)</note>\n            </hi> \nPotest Joab` > `(Sap. II)</note>\n            </hi>. \nPotest Joab`. The print has the full stop.

The English already follows 1, 2 and 4.

## Looked at and not filed
The same in print and file: 0699A *impetui* · 0699B *nudiusterius* · 0700A *ignorantia error* · 0700C *coepit* · 0704B *obseurat* · 0706A *recta* · 0707D *Non revertetur* · 0708B *Segoth* · 0710B *rapiuntur; venturum praevidens judicium, clamabat* · 0710C *offendebat*.
Print and file differ and ours construes: 0699C *cum* · 0709D *subter*: see the cruces.
