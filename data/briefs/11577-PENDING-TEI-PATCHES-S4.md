# 11577 Walter of St Victor, *Contra IV labyrinthos* (excerpts): pending TEI patches (stint S4, chunks 0000–0004)

Sites where this stint read the column at the plate in BOTH PL 199 copies (a = `patrologiaecurs145unkngoog.pdf` pp. 584–591,
1855 printing, the copy our TEI follows; b = `patrologiaecurs10unkngoog.pdf` pp. 582–589, 1860 printing; 300 dpi, corners read
first) and Migne's type differs from our Corpus Corporum twin. The English already renders the plate. Do not edit from here; the
orchestrator merges into `data/tei-patches/11577.json`. Find strings checked against `sources/pl/tei/11577.xml` (note the TEI's
hard line breaks inside the finds): each matches exactly once.

## 1135D/1136A: `sub` in our twin, **`suo`** on the plate
- Plate b p. 585 L col, clean: `perniciosa dogmata cum suo auctore damnamus`; a p. 587 (600 dpi): bloomed, but `suo`, not `sub`.
- Proposed: `find` `cum\nsub auctore` → `cum\nsuo auctore`
- English (0002 p1): "together with their author".

## 1138A: `ommistione` in our twin, **`commistione`** on the plate
- Plate b p. 586 R col: `sine divisione aut commistione creditur`; a p. 588 R col: the initial is lost in the clip but the
  spacing fits `commistione` (b is decisive).
- Proposed: `find` `aut\nommistione` → `aut\ncommistione`
- English (0002 p7 s7): "without division or commingling".

## 1138B: `eis` in our twin, **`esse`** on the plate
- Both copies: `ut personarum in eis possit esse discretio` (a and b agree; the twin reads `in eis possit eis discretio`).
- Proposed: `find` `possit eis discretio` → `possit esse discretio`
- English (0002 p7 s18): "that a distinction of persons could be in them" (*in eis* … *esse*), i.e. the plate.

## 1142D: `coedi` in our twin, **`cædi`** on the plate
- Both copies: `singulare cædi posse per partes` (a, b). Normalization slip (oe for ae).
- Proposed: `find` `singulare coedi posse` → `singulare caedi posse`
- English unchanged ("be cut").

## 1143C: stray comma in our twin
- Both copies: `et fermentata in panem unum (Matth. xiii)`, no comma.
- Proposed: `find` `fermentata in, panem unum` → `fermentata in panem unum`
- English (0004 p2 s14): "leavened into one loaf".

## 1132D (candidate): `bulla.` in our twin, **colon** on the plate
- b p. 583 R col, clean: `hac bulla :` (colon, introducing the bull's text); a p. 585: the mark is smudged, consistent with a colon.
- Proposed: `find` `suffraganeos hac bulla.</p>` → `suffraganeos hac bulla:</p>`
- English (0001 p11) renders the plate: "... and their suffragans:" (colon). Low stakes; one clean witness, a consistent.

## Not patched (reported only)
- **1142D `posse` / `per partes`**: both copies print **`vosse`** (and a also `ver vartes`), a broken or turned sort; our TEI's
  `posse` / `per partes` is the right reading. Plate defect where the TEI is clean: no patch, no marker possible (not verbatim in
  the twin). English follows the twin.
- **Press variants (a = TEI vs b, both clean)**: QUARTUOR/QUATUOR (1129A), Caesare/Cæsaro, `allis`/`aliis` (1131), `S et H.`/`S. et H.`
  (1133A), `disimilis`/`dissimilis` (1133D), `semeptipso`/`semetipso` (1134A), `D ATHAN.`/`D. ATHAN.`, `Maria.`/`Maria,` (1139A),
  `unu`/`unus` (1142A), `iniqius`/`iniquius` (1144B), and the 1130B guillemet count. The TEI faithfully carries copy a. Whether to
  move the TEI to b's corrected readings is an integration ruling (CLAUDE.md: column numbers and plates follow the ORIGINAL
  printing); I propose none.
