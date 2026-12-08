# 9180 Eriugena, *Expositiones super Ierarchiam caelestem*: pending TEI patches (stint F, chunks 0023–0028, cols 0219C–0242C)

These are sites where the stint read the column at the plate and the type differs from our Corpus Corporum twin.

Per "What the English translates" and E11, **the English already renders the plate** at every site below, wherever the difference touches the English at all.

Do not edit `sources/pl/tei/9180.xml` or `data/tei-patches/9180.json` from here; the orchestrator merges.

Every `find` below was checked and matches **exactly once** in `sources/pl/tei/9180.xml`. Each sits on a single TEI line, except 0239B, which is flagged.

**Working plate:** archive.org `patrologiaecurs113unkngoog/page/n<leaf>.jpg`, leaves n146–n157. The corners were read on each leaf, and the map `leaf = (odd column + 73)/2` holds throughout.

**Second witness:** Google Books Princeton `YkVOAAAAYAAJ` (`pg=PA<odd col>`). The fetch worked this session. It is the **same printing** as the archive copy (identical type damage at 223A and 227A), so where both copies agree that settles the plate's reading, not a press variant.

At every site our twin differs from what Migne printed. None asserts a defect in Migne's type, and no `[sic:]` is fired anywhere in the range.

**Anchor check.** The Floss rows in `9180-PLATE-NOTES-0023.tsv` were made patch-proof. In a scratch copy, all eight replacements below were applied to the Latin chunks and the injector was re-run: 1736/1736 rows were injected, so the patches can land before or after injection. ⚑ The 0223A patch changes the `incipit:` frontmatter of 0024. After a re-chunk, copy the frontmatter into `src/english/9180/0024.md` again, or `verify-english` will report it as differing.

---

## 0219C/D *o Timothee, summam* → *o Timothee, tuam summam*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed.

- **Find:** `Et admonebimus, inquit, o Timothee,`
- **Replace:** `Et admonebimus, inquit, o Timothee, tuam`
- **Why:** plate n146, gloss of § 4, prints *o Timothee ²⁰, tuam summam sacerdotalem intelligentiam*. The archive and Princeton copies agree. Our twin has dropped *tuam*. The next TEI line begins `summam sacerdotalem intelligentiam,`.
- The English renders the plate: "O Timothy, thy supreme priestly intelligence".
- n146 VL 20's anchor ends at *Timothee* and is unaffected.

## 0223A rubric *trium. caelestium* → *trium caelestium*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed (re-copy 0024 frontmatter after the re-chunk).

- **Find:** `In hoc capitulo trium. caelestium`
- **Replace:** `In hoc capitulo trium caelestium`
- **Why:** plate n148, left column, the rubric under the chapter X title, prints *trium caelestium ierarchiarum* with no point. The point in our twin is stray.
- There is no effect on the English.
- ⚑ The 0024 `incipit:` changes. See the anchor check above.

## 0224B *laxiarchiae* → *taxiarchiae*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed.

- **Find:** `ipsam bene ornantis laxiarchiae legem`
- **Replace:** `ipsam bene ornantis taxiarchiae legem`
- **Why:** plate n148, right column, lemma of § 1, prints *taxiarchiae* on both copies. The gloss at 0224C prints *taxiarchiae* in the same phrase.
- The English renders the plate: "the well-adorning taxiarchy".
- n148 VL 24's anchor was moved so that it no longer includes the word.

## 0227A *Possem, nquit* → *Possem, inquit*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed.

- **Find:** `Possem, nquit, addere`
- **Replace:** `Possem, inquit, addere`
- **Why:** plate n150, left column, band A, prints *Possem, inquit*, and the Princeton copy agrees. Our twin has dropped a letter.
- The English is "I could, he says".

## 0227D *impendent* → *impendunt*: PROPOSED, coordinator's call

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** DECLINE. Only one copy is legible at letter level (Princeton cannot settle the vowel at 575 px), and both forms construe. No patch; the twin's *impendent* stands and the site is a crux (cruces-0023). The English is the same either way.

- **Find:** `operationes suas impendent.`
- **Replace:** `operationes suas impendunt.`
- **Why:** plate n150, left column, band D. The archive copy, zoomed, reads *impendunt*, which is indicative like its two neighbours, *versantur* and *exercent*. The Princeton copy is too coarse at 575 px to settle one vowel.
- Both forms are real words and both construe, so this rests on one legible copy for one letter.
- The English ("spend their operations") is the same either way.

## 0235A *peccanti populi* → *peccantis populi*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed.

- **Find:** `in medio peccanti populi habitasse`
- **Replace:** `in medio peccantis populi habitasse`
- **Why:** plate n154, left column, band A, prints *in medio peccantis populi*. The tesseract OCR of the plate reads *peccantis* independently. *peccanti* does not agree with *populi*.
- The English renders the plate: "in the midst of a sinning people".

## 0239B *essentia* → *essentiae*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed (two-line find).

- **Find** (⚑ two lines: the word sits alone on its TEI line before the column break): `` essentia,`` + newline + `<pb n="0239B"/>`
  - The line ` essentia,` occurs once in the file as a whole line (`grep -cx`). It is preceded by `…quae post sunt ` on line 5922.
- **Replace:** `` essentiae,`` + newline + `<pb n="0239B"/>`
- **Why:** plate n156, left column, the end of band A. The lemma prints *et per eas, quae post sunt es-|sentiae, divinum participant radium*, hyphenated across a line. The plural is the subject of *participant*. Our twin has *essentia*, which does not construe.
- The English renders the plate: "through them the essences that are after participate in the divine ray".
- n156 VL 3's and VL 4's anchors were moved off the word.

## 0241A *Propter, quod* → *Propter quod*: PROPOSED, coordinator's call (punctuation only)

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** DECLINE. The stint records the missing comma on the archive copy only (its Princeton fetch at PA241 was for the foot, `9180-PLATE-READS-0023.json`); a punctuation patch needs the plate recorded as lacking the comma on BOTH copies. The English is unaffected.

- **Find:** `substitutae sint. <hi>Propter, quod et`
- **Replace:** `substitutae sint. <hi>Propter quod et`
- **Why:** plate n157, left column, band A, lemma, prints *Propter quod et omnem sacram* with no comma. Our twin also prints every other *Propter quod* in the work without one.
- There is no effect on the English ("On account of which").

---

## Not filed (recorded in `src/english/9180/cruces-0023.md`)

- **0220C *velaeque*.** Both copies set it tight, and Floss's VL 40 itself writes *vel aeque*. This is spacing, not a reading. The English is "or equally".
- **0223A lemma *ipsa*.** Both copies print *ipso*. That is one letter; *ipsa* construes, and the gloss repeats *ipsa honorabilissima dispositio*. Under E11/E12 the English follows the twin.
- **0234A *§ 1.*** The plate prints *§ .* with no numeral on both copies. Our twin's *1* is the right number, so no action.
- **0236C *tranferri*.** The plate prints *tranferri*, the same as the twin, so it is Migne's own form. Under E12 the English is "translated", with no marker.
