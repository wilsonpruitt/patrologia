# 7787: pending TEI patches (found after chunking; later stints may not re-chunk)

For the orchestrator: add to `data/tei-patches/7787.json` and re-chunk when the work is next chunked. Each `find` is given exactly
as in `sources/pl/tei/7787.xml` and matches once (grep-checked). The English already renders the patched reading.

## Stint 2 (C7b, 2026-12-04)

1. **771B *prae er ea* → *praeter ea*** (E11).
   - `find`: `quod prae er ea esse`
   - `replace`: `quod praeter ea esse`
   - `why`: "E11: the FIRST printing (our scan pl064.pdf p391, 771B, read at 300 and 600 dpi) prints 'præ er ea' with the t dropped (a gap), and the TEI copies it; the SECOND printing (patrologiaecurs12unkngoog p382, 771B) prints 'præter ea' clean. Patched toward the construing printing; no marker."
   - English (0002 ⟦s7⟧): "besides these".

2. **771C *dostruat* → *destruat*** (E11).
   - `find`: `hominem dostruat,`
   - `replace`: `hominem destruat,`
   - `why`: "E11: the FIRST printing (our scan pl064.pdf p391, 771C, read at 300 and 600 dpi) prints 'do-|struat' across a line end, and the TEI copies it ('dostruat', not a word); the SECOND printing (patrologiaecurs12unkngoog p382, 771C) prints 'de-|struat' clean. Patched toward the construing printing; no marker."
   - English (0002 ⟦s10⟧): "if one destroy".

✅ 2026-12-04 orchestrator: stint-2 entries 771B praeter, 771C destruat folded in.

## Stint 3 (C7c, 2026-12-04)

3. **787B *convertionem* → *conversionem*** (digitization fault; plate clean).
   - `find`: `negationem convertionem`
   - `replace`: `negationem conversionem`
   - `why`: "digitization fault: the FIRST printing (our scan pl064.pdf p399, 787B, read at 300 and 600 dpi) prints 'conver-|sionem' across a line end, and the SECOND printing (patrologiaecurs12unkngoog p389, 787B) prints 'conversionem' clean; the TEI's 'convertionem' is in neither. Patched toward the plate; no marker."
   - English (0006 ⟦s39⟧): "guard a firm and stable conversion of themselves".

✅ 2026-12-04 orchestrator: stint-3 entry 787B conversionem folded in.

## Stint 4 (C7d, 2026-12-04)

4. **787D the garbled lines *in nominis | tis faitione … verita-|diffinlsitatisve* → *diffinitione … veritatis falsitatisve*** (E11).
   - `find` (exactly as in the TEI, one line break after *nominis*; JSON `"in nominis\ntis faitione praediximus, quae quidem sese ad veritadiffinlsitatisve rationem"`):
     ```
     in nominis
     tis faitione praediximus, quae quidem sese ad veritadiffinlsitatisve rationem
     ```
   - `replace` (JSON `"in nominis\ndiffinitione praediximus, quae quidem sese ad veritatis falsitatisve rationem"`):
     ```
     in nominis
     diffinitione praediximus, quae quidem sese ad veritatis falsitatisve rationem
     ```
   - `why`: "E11: the FIRST printing (our scan pl064.pdf p399, 787D, read at 300 and 600 dpi) sets 'in nominis | tis faitione prædiximus, quæ quidem sese ad verita- | diffinlsitatisve rationem': the sorts 'diffin' and 'tis fa' have changed lines (pied type), and the TEI copies it. The SECOND printing (patrologiaecurs12unkngoog p389, 787D) prints 'in nominis | diffinitione prædiximus, quæ quidem sese ad verita- | tis falsitatisve rationem' clean. Patched toward the construing printing; no marker."
   - English (0007 ⟦s5⟧): "we said before in the definition of the name … toward the reason of truth or falsity".

5. **794A *proprietalibus* → *proprietatibus*** (digitization fault; plate clean).
   - `find`: `particularium proprietalibus`
   - `replace`: `particularium proprietatibus`
   - `why`: "digitization fault: the FIRST printing (our scan pl064.pdf p402, 794A) prints 'proprietatibus' clean; the TEI's 'proprietalibus' is not a word. Patched toward the plate; no marker."
   - English (0008 ⟦s9⟧): "the properties of the particulars".

6. **794B *praetreundum* → *praetereundum*** (digitization fault; plate clean).
   - `find`: `praetreundum videtur.`
   - `replace`: `praetereundum videtur.`
   - `why`: "digitization fault: the FIRST printing (our scan pl064.pdf p402, 794B) prints 'prætereundum' clean; the TEI drops an e. Patched toward the plate; no marker."
   - English (0008 ⟦s10⟧): "it seems that they should be passed over".

7. **794C *compositones* → *compositiones*** (digitization fault; plate clean).
   - `find`: `eloquentiae compositones,`
   - `replace`: `eloquentiae compositiones,`
   - `why`: "digitization fault: the FIRST printing (our scan pl064.pdf p402, 794C) prints 'compositiones' clean. Patched toward the plate; no marker."
   - English (0009 ⟦s9⟧): "the compositions of eloquence".

8. **796D *figaturae* → *ligaturae*** (digitization fault; plate clean).
   - `find`: `quodammodo figaturae sunt`
   - `replace`: `quodammodo ligaturae sunt`
   - `why`: "digitization fault: the FIRST printing (our scan pl064.pdf p403, 796D, read at 300 and 600 dpi) prints 'ligaturæ' clean (l, not f); the TEI's 'figaturae' is not a word. Patched toward the plate; no marker."
   - English (0009 ⟦s48⟧): "certain ligatures".

9. **798B *superesi* → *superest*** (digitization fault).
   - `find`: `abundat et superesi`
   - `replace`: `abundat et superest`
   - `why`: "digitization fault: the FIRST printing (our scan pl064.pdf p404, 798B, 600 dpi) prints 'superest', the final t heavily inked; the SECOND printing (patrologiaecurs12unkngoog p394, 798B) prints 'superest' clean. The TEI's 'superesi' is not a word. Patched toward the plate; no marker."
   - English (0009 ⟦s91⟧): "is over and above the subject".

✅ 2026-12-04 orchestrator: stint-4 entries 4–9 folded in. 795C bracket kept "not man [read: not-man]" (the bracket is the editor correcting the print).


<!-- merged from 7787-PENDING-TEI-PATCHES-e.md -->
# 7787: pending TEI patches, stint 5 (C7e, chunk 0010, 2026-12-04)

For the orchestrator to merge into `data/briefs/7787-PENDING-TEI-PATCHES.md` (numbering continues after stint 4's 9) and then into
`data/tei-patches/7787.json`. The `find` is given exactly as in `sources/pl/tei/7787.xml` and matches once (grep-checked). The English
already renders the patched reading.

## Stint 5 (C7e, 2026-12-04)

E1. **800C *contraiis* → *contrariis*** (digitization fault; plate clean).
   - `find`: `ipsis contraiis positae`
   - `replace`: `ipsis contrariis positae`
   - `why`: "digitization fault: the FIRST printing (our scan pl064.pdf p405, 800C, read at 300 dpi) prints 'contrariis' clean; the TEI's 'contraiis' is not a word. Patched toward the plate; no marker."
   - English (0010 ⟦s9⟧): "placed naturally under the contraries themselves".

✅ 2026-12-04 orchestrator: E1 800C contrariis folded in.


<!-- merged from 7787-PENDING-TEI-PATCHES-f.md -->
# 7787: pending TEI patches, stint 6 (C7f, chunks 0011–0012, 2026-12-04)

For the orchestrator: merge into `data/briefs/7787-PENDING-TEI-PATCHES.md` / `data/tei-patches/7787.json`. The `find` is exactly as in
`sources/pl/tei/7787.xml` (line 3124) and matches once (grep-checked). The English already renders the patched reading.

f1. **808B *quae nor* → *quae non*** (E11).
    - `find`: `nulla res est quae nor`
    - `replace`: `nulla res est quae non`
    - `why`: "E11: the FIRST printing (our scan pl064.pdf p409, 808B, line end, read at 300 and 600 dpi) prints 'quæ nor' (a damaged n), and the TEI copies it ('nor', not a Latin word); the SECOND printing (patrologiaecurs12unkngoog p399, 808B) prints 'quæ non' clean. Patched toward the construing printing; no marker."
    - English (0011 ⟦s21⟧): "there is no thing which is not [0808C] an animal".

No other TEI fault in 807B–814B. (Markup only, NOT filed as a patch, for the orchestrator's judgment: the 807 table of four contrapositions
is carried by the TEI as a `<list>` of four `<item>`s with the two printed columns run together and no cell separator; the plate (p409)
sets it as two columns. The English mirrors the Latin as it stands: one line per item, no separator. If it is re-marked as a table, the
English rows take " | " between the cells.)

✅ 2026-12-04 orchestrator: f1 808B non folded in.


<!-- merged from 7787-PENDING-TEI-PATCHES-g.md -->
# 7787: pending TEI patches, stint 7 (C7g, 2026-12-04, chunks 0013–0014)

For the orchestrator to merge into `data/briefs/7787-PENDING-TEI-PATCHES.md` / `data/tei-patches/7787.json`. Each `find` is given exactly
as in `sources/pl/tei/7787.xml`, on one line, and matches once (grep-checked). The English already renders the patched reading.

g1. **814C *consensis e* → *consensisse*** (E11).
   - `find`: `consensis e, qui sunt`
   - `replace`: `consensisse, qui sunt`
   - `why`: "E11: the FIRST printing (our scan pl064.pdf p412, 814C, read at 300 and 600 dpi) prints 'consensis e' with an s dropped (a speck in the gap), and the TEI copies it; the SECOND printing (patrologiaecurs12unkngoog p402, 814C) prints 'consensisse' clean. Patched toward the construing printing; no marker."
   - English (0013 ⟦p8⟧ ⟦s2⟧): "seems to have consented".

g2. **815B *particulareme olligens* → *particularem colligens*** (E11).
   - `find`: `particulareme olligens`
   - `replace`: `particularem colligens`
   - `why`: "E11: the FIRST printing (our scan pl064.pdf p413, 815B, zoomed) prints 'particularemc olligens', the word space displaced one letter; the TEI's 'particulareme olligens' is in neither printing; the SECOND printing (patrologiaecurs12unkngoog p403, 815B) prints 'particularem colligens' clean. Patched toward the construing printing; no marker."
   - English (0013 ⟦p8⟧ ⟦s16⟧): "collecting a particular affirmative".

g3. **820A *quoties universali affirmatione* → *quoties ex universali affirmatione*** (digitization fault; plate clean).
   - `find`: `Quartus modus tertiae figurae est quoties universali`
   - `replace`: `Quartus modus tertiae figurae est quoties ex universali`
   - `why`: "digitization fault: the FIRST printing (our scan pl064.pdf p415, 820A, zoomed) prints 'quoties ex univer-|sali', and the SECOND printing (patrologiaecurs12unkngoog p405, 820A) prints 'quoties ex univer-|sali' too; the TEI drops 'ex'. Patched toward the plate; no marker."
   - English (0014 ⟦p21⟧ ⟦s1⟧): "as often as from a universal affirmation".

✅ 2026-12-04 orchestrator: g1–g3 folded in.


<!-- merged from 7787-PENDING-TEI-PATCHES-h.md -->
# 7787: pending TEI patches, stint 8 (C7h, 2026-12-04, chunks 0015–0017)

For the orchestrator to merge into `data/briefs/7787-PENDING-TEI-PATCHES.md` / `data/tei-patches/7787.json`. Each `find` is given exactly
as in `sources/pl/tei/7787.xml`, on one line, and matches once (grep-checked). The English already renders the patched reading.
First printing = our scan `pl064.pdf`; second printing = `patrologiaecurs12unkngoog.pdf` (page = (col − 9)/2, held at 821–830).

h1. **821B *vora* → *vera*** (E11).
   - `find`: `vora. Caetera vero in syllogismi diffinitione`
   - `replace`: `vera. Caetera vero in syllogismi diffinitione`
   - `why`: "E11: the FIRST printing (our scan pl064.pdf p416, 821B) prints 'et affirmatio et negatio vora', a non-word, and the TEI copies it; the SECOND printing (patrologiaecurs12unkngoog p406, 821B) prints 'negatio vera' clean (it also lacks 'et affirmatio': the first printing's words, which construe, are kept). Patched toward the construing printing; no marker."
   - English (0015 ⟦p1⟧ ⟦s4⟧): "both the affirmation and the negation are conceded equally true".

h2. **824A *descripti ne* → *descriptione*** (E11).
   - `find`: `declaratur descripti ne:`
   - `replace`: `declaratur descriptione:`
   - `why`: "E11: the FIRST printing (our scan pl064.pdf p417, 824A) prints 'de-|scripti·ne', the o lost (a speck in the gap), and the TEI copies it; the SECOND printing (patrologiaecurs12unkngoog p407, 824A) prints 'descriptione' clean. Patched toward the construing printing; no marker."
   - English (0015 ⟦p25⟧ ⟦s6⟧): "which is declared in the description set beneath".

h3. **824B *octavi nodi* → *octavi modi*** (E11).
   - `find`: `propositione octavi nodi`
   - `replace`: `propositione octavi modi`
   - `why`: "E11: the FIRST printing (our scan pl064.pdf p417, 824B, read at 600 dpi) prints 'octavi m'o-|di' with a broken m whose first stroke stands apart, which the TEI read as 'nodi'; the SECOND printing (patrologiaecurs12unkngoog p407, 824B) prints 'octavi modi' clean. Patched; no marker."
   - English (0015 ⟦p37⟧ ⟦s2⟧): "the first proposition of the eighth".

h4. **826A *man at* → *maneat*** (E11).
   - `find`: `eadem conclusio man at negatio`
   - `replace`: `eadem conclusio maneat negatio`
   - `why`: "E11: the FIRST printing (our scan pl064.pdf p418, 826A) prints 'man at' with the e lost, and the TEI copies it; the SECOND printing (patrologiaecurs12unkngoog p408, 826A) prints 'maneat' clean. Patched toward the construing printing; no marker."
   - English (0015 ⟦p44⟧ ⟦s1⟧): "let the same conclusion remain".

h5. **825D *impossib litatem* → *impossibilitatem*** (E11).
   - `find`: `per impossib litatem, tertius in secundum,`
   - `replace`: `per impossibilitatem, tertius in secundum,`
   - `why`: "E11: the FIRST printing (our scan pl064.pdf p418, 825D) prints 'impossib litatem', the i lost, and the TEI copies it; the SECOND printing (patrologiaecurs12unkngoog p408, 825D) prints 'impossibilitatem' clean. Patched; no marker."
   - English (0016 ⟦p1⟧ ⟦s2⟧): "through impossibility".

h6. **826 scheme *Omne justum malum bonum est* → *Omne justum bonum est*** (digitization fault; both printings clean).
   - `find`: `<p>Omne justum bonum est manet Omne justum malum bonum est.</p>`
   - `replace`: `<p>Omne justum bonum est manet Omne justum bonum est.</p>`
   - `why`: "digitization fault: the scheme of the second mode of the second figure is set with an X cross on both printings (our scan pl064.pdf p418; patrologiaecurs12unkngoog p408): row 1 'Nullum bonum malum est X net Omne justum bonum est.', row 2 'Omne justum bonum est ma- conversa Nullum malum bonum est.'. The TEI reads the diagonals (row 2 left + 'manet' + row 1 right) but inserts a 'malum' that neither printing has. Patched toward the plate; no marker."
   - English (0015 ⟦p58⟧): "Every just thing is good stays Every just thing is good."

h7. **825/826 scheme, rows 2–3: the TEI's *eadem* is not printed** (digitization fault; both printings).
   - `find`: `<p>Quoddam justum virtus non est eadem Omne justum bonum est.</p>`
   - `replace`: `<p>Quoddam justum virtus non est Omne justum bonum est.</p>`
   - `why`: "digitization fault: in the scheme closing col. 825D/826D (our scan pl064.pdf p418, read at 600 dpi; patrologiaecurs12unkngoog p408) only row 1 carries the label 'eadem'; rows 2 and 3 have none. The TEI supplies 'eadem' on both. Patched toward the plate; no marker."
   - English (0016 ⟦p3⟧): "Some just thing is not virtue Every just thing is good."

h8. (same scheme, row 3)
   - `find`: `<p>Quoddam igitur justum bonum non est eadem Omne igitur justum virtus est.</p>`
   - `replace`: `<p>Quoddam igitur justum bonum non est Omne igitur justum virtus est.</p>`
   - `why`: as h7.
   - English (0016 ⟦p4⟧): "Therefore some just thing is not good Therefore every just thing is virtue."

✅ 2026-12-04 orchestrator: h1–h8 folded in.
