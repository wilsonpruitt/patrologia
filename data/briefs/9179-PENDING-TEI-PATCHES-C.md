# 9179 Eriugena, *De divina praedestinatione*: pending TEI patches (stint C, chunks 0010–0014, cols 0377A–0390C)

Sites where the stint read the column at the plate (archive `patrologiaecurs113unkngoog` n225–n231, corners read on each)
AND on the second witness (Google Princeton `YkVOAAAAYAAJ`, PA<odd col>), and both copies differ from our Corpus
Corporum twin in the same way. The English already renders the plate at each site where the difference touches it.
Do not edit `sources/pl/tei/9179.xml` or `data/tei-patches/9179.json` from here; the coordinator merges. Every `find`
below was checked and matches **exactly once** in `sources/pl/tei/9179.xml` (`\n` = a newline in the TEI).
None of the three was caught by the letter sweep (LETTER-SWEEP.md has no row for them).

---

## 0382A *praelatus est* → *praelatus est.*: PROPOSED (punctuation)

- **Find:** `ac jure praelatus\nest\n</p>`
- **Replace:** `ac jure praelatus\nest.\n</p>`
- **Why:** n227 right column, band A, and PA381 both print *divino ordine ac jure praelatus | est.* with a full point
  closing Cap. VI § III before the CAPITULUM VII head; our twin has no stop (chunk 0011 ends on *praelatus est*).
  The English carries the plate's point (Pattern 8 + "What the English translates").

## 0382B *male utitur Quis enim* → *male utitur. Quis enim*: PROPOSED (punctuation)

- **Find:** `nullus male utitur\nQuis enim`
- **Replace:** `nullus male utitur.\nQuis enim`
- **Why:** n227 right column, band B, and PA381 both print *Et quidem magnis nullus male utitur. Quis enim prudentia…*;
  our twin runs the two sentences together with no stop. The English carries the point.

## 0381D *quandam* → *quamdam*: PROPOSED (orthographic, one letter; no effect on the English)

- **Find:** `suam quandam pulchritudinem`
- **Replace:** `suam quamdam pulchritudinem`
- **Why:** n227 right column, line 4 (*et suam quamdam pul-*), and PA381 the same line, both print *quamdam*. Both copies agree,
  so this is not a single-copy letter claim; it is a spelling only, both forms are good Latin, and no marker or English
  change follows. The coordinator may decline it as trivial; it is filed because the plate and the twin differ.

---

## Not filed (recorded so nobody re-files them)

- **0378D *Audite*** (letter-sweep D row): archive *Audito*, Princeton *Audite*. TEI stands (E11: it construes); the English
  renders *Audite*. Crux in `src/english/9179/cruces-C.md`.
- **0389B and 0390A dashes**: the plate prints em-dashes where the twin has `--`; same punctuation, encoding only. No patch.
- **Printed brackets** *[non]* 0381C, *[sedibus]* 0384A, *[cum]* 0387B: on the plate as in the twin (Floss's supplements,
  each with its VL entry). No patch.
