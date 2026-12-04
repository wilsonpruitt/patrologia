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
