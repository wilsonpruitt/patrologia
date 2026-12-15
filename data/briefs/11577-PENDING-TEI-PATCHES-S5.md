# 11577 Walter of St Victor, *Contra IV labyrinthos* (excerpts): pending TEI patches (stint S5, chunks 0005–0009)

Sites where this stint read the column at the plate in BOTH PL 199 copies (a = `patrologiaecurs145unkngoog.pdf` pp. 591–599,
1855 printing, the copy our TEI follows; b = `patrologiaecurs10unkngoog.pdf` pp. 589–597, 1860 printing; 300 dpi, corners read
first) and Migne's type differs from our Corpus Corporum twin. The English already renders the plate. Do not edit from here; the
orchestrator merges into `data/tei-patches/11577.json`. Find strings checked against `sources/pl/tei/11577.xml` (note the TEI's
hard line breaks inside the finds): each matches exactly once.

## 1145B (capitulum 13): `quoque` in our twin, **`quoquo`** on the plate
- Both copies, capitula list of Lib. III: `vel obnoxiam vel mundatam dicit quoquo modo.` (a p. 592 L col; b p. 590 L col, clean).
- Proposed: `find` `mundatam dicit quoque\nmodo.` → `mundatam dicit quoquo\nmodo.`
- English (0005 p18 s2): "in any way whatever". (The same phrase prints correctly, `quoquo modo`, at 1157B in both copies and in the TEI.)

## 1157C: `abscribimus` in our twin, **`adscribimus`** on the plate
- Both copies, Cyril's letter: `Uni igitur personae contenta ejus in Evangelio adscribimus` (a p. 598 L col, b p. 596 L col; both clean, `d` with its ascender). Cyril's text in PL (9324.xml) reads `ascribimus`.
- Proposed: `find` `Evangelio\nabscribimus, uni` → `Evangelio\nadscribimus, uni`
- English (0008 p8 s1): "we ascribe".

## Not patched (reported only)
- **1150D `vet extra personam`**: our twin = copy a. A 600-dpi zoom of a p. 594 R col shows the same short t-form as `præter` and `extra` on that line: a prints `vet`. b p. 592 prints `vel`. Press variant (a's misprint, corrected in b): crux only, no patch, no marker. English "or".
- **1147D `pariet` (second instance)**: our twin reads `pariet`; a p. 593 shows the letter with no descender (`variet`); b p. 591 prints `pariet` clean. Plate defect of copy a where the TEI is clean: report only.
- **1150A `Filius`**: a prints `Flius` (ink bloom over the i); b clean `Filius`. Nothing to do.
- Copy-a misprints carried by our twin and corrected in b (press variants, crux only): 1144 `mandarun`, 1151D `Scritura`, 1154C `moriemimi`, 1156B `trangressionis`, 1156D `santificatos`.
