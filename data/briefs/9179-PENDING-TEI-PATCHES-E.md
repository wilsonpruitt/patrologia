# 9179 Eriugena, *De divina praedestinatione*: pending TEI patches (stint E, chunks 0020–0025, cols 0405B–0423A)

Sites where the stint read the column at the plate (archive `patrologiaecurs113unkngoog` n239–n248, corners read on each)
AND on the second witness (Google Princeton `YkVOAAAAYAAJ`, PA<odd col>), and both copies differ from our Corpus
Corporum twin in the same way. The English already renders the plate at each site where the difference touches it.
Do not edit `sources/pl/tei/9179.xml` or `data/tei-patches/9179.json` from here; the coordinator merges. Every `find`
below was checked and matches **exactly once** in `sources/pl/tei/9179.xml` (`\n` = a newline in the TEI).
None of the three is a letter-sweep row (LETTER-SWEEP.tsv has no row for them).

---

## 0413A *perfidiae [0413A] fidiae* → *perfidiae [0413A]*: PROPOSED (duplicated syllable at the column break)

- **Find:** `sed merito perfidiae\n<pb n="0413A"/>\nfidiae suae`
- **Replace:** `sed merito perfidiae\n<pb n="0413A"/>\nsuae`
- **Why:** n243 / PA413: col 412 ends *sed merito per-* and col 413 opens *fidiae suae neglectum*. The plate prints the
  word ONCE, hyphenated across the column break; the twin carries the whole word before the `<pb>` (its convention
  for split words, e.g. `nescientibus,\n<pb n="0406A"/>\nquid`) AND the second half after it. Both copies agree.
  This is the CLAUDE.md "hyphen at a line or column break" class, our artefact, so no `[d:]`, no `[sic:]`; the English
  has "faithlessness" once. ⚑ After the patch, our Latin chunk 0022 reads *perfidiae [0413A] suae*, which matches the
  convention used elsewhere in the file.

## 0417A *defectum essentiae Quid significant* → *defectum essentiae? Quid significant*: PROPOSED (punctuation)

- **Find:** `cogitantis, defectum essentiae Quid significant`
- **Replace:** `cogitantis, defectum essentiae? Quid significant`
- **Why:** n245 left column, line 1–2, and PA417 both print *cogitantis, defectum essentiae? Quid significant tenebrae
  vel silentium* (the first sentence of the doubled clause closes with a question mark); the twin runs the two
  sentences together with no stop. The English carries the "?". This is why verify-english warns "question marks 11 EN
  vs 10 LA" on 0024 until the patch is merged.

## 0416B *Jesum* → *Iesum*: PROPOSED (orthographic, one letter; no effect on the English)

- **Find:** `<hi>Gratia Dei per Jesum Christum</hi>`
- **Replace:** `<hi>Gratia Dei per Iesum Christum</hi>`
- **Why:** n244 left column (*Gratia Dei per Iesum Christum*, italic) and PA415 both print *Iesum* with I. Spelling
  only; no marker or English change follows. The coordinator may decline it as trivial (the file prints *Jesu*,
  *Jesus* elsewhere; I did not check whether the plate does).

---

## Not filed (recorded so nobody re-files them)

- **0413B *numerum electorum.*** The plate prints *numerum ele-|ctorum* with no full point on either copy. The § II
  paragraph (and chunk 0022) ends there, and § III follows. The TEI's point is kept (E11: a missing point at a
  paragraph end is not a reading). The English ends the sentence. Crux in `cruces-E.md`.
- **0416D *defectum essentiae?*** (the letter-sweep `?` row, n244). Princeton shows a point with a faint speck above
  (possibly a faded ?), the archive is clipped at the line end. TEI kept; the English has "?".
- **0417B *miseraque esse.*** Archive no point, Princeton a faint point. TEI kept.
- **0421B *ad bonum sensibile, a bono*.** Both copies print *sensibil  a bono*: the *e* and the comma are dropped sorts
  (a blank where they belong). The TEI's *sensibile,* is the reading that construes and the one Augustine wrote; per
  E11 the TEI stands and no patch goes toward the broken plate. No `[sic:]` (E12: one letter). Crux.
- **0422A *eum ipsum factum jure vituperetur*.** Printed so on both copies (= TEI). Augustine's sentence wants *cum*;
  no patch (the twin is the plate). English "though that very deed would rightly be blamed"; crux.
