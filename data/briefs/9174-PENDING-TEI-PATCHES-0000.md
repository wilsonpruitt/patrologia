# 9174 *Testimonia aliquot veterum de Joanne Scoto Erigena*: pending TEI patches (stint E2, cols 0089D–0100D)

Sites where the stint read the column at the plate and the type differs from our Corpus Corporum twin.
Per "What the English translates" and E11, **the English already renders the plate** at every site
proposed below. Do not edit `sources/pl/tei/9174.xml` or `data/tei-patches/9174.json` from here; the
orchestrator merges. Every `find` below was checked and matches **exactly once** in `sources/pl/tei/9174.xml`.

Working plate: archive.org `patrologiaecurs113unkngoog/page/n<leaf>.jpg`, leaves n81–n86 (corners
89/90, 91/92, 93/94, 95/96, 97/98, 99/100 read on each; map `leaf = (odd column + 73)/2` holds). Second
witness: Google Books Princeton `YkVOAAAAYAAJ` PA89, PA91, PA95 (corners 89/90 and 95/96 read). Every
PROPOSED site below was confirmed on both copies.

---

## 0089D: the work's title banner is MISSING from our twin: PROPOSED

- **The plate prints** (n81, centred across both columns, mid-page, below the end of the preceding
  text of Gale's preface and above the `(Pag. v.)` line; Princeton PA89 the same):

      TESTIMONIA ALIQUOT VETERUM
      DE JOANNE SCOTO ERIGENA.

- **Proposed find:** `<div1>\n<div>\n          <pb n="0089D"/>`
- **Proposed replace:** `<div1>\n<head type="book-title">TESTIMONIA ALIQUOT VETERUM DE JOANNE SCOTO ERIGENA.</head>\n<div>\n          <pb n="0089D"/>`
- **Why:** head matter lost from the digitization (E13 heads ruling; the 21405 banner precedent, where the
  banner also stands before the first `<pb>`). The two title lines are one title, set in two sizes; one
  `book-title` head, as 21405 did for its three-line title. ⚑ Placement inside `<div1>` before the first
  inner `<div>` is a proposal: confirm the chunker takes a `book-title` head there.
- **English for the banner, at merge** (the stint did not write it, since the Latin twin lacks it and
  verify would fail): `SOME TESTIMONIES OF THE ANCIENTS CONCERNING JOHN SCOTTUS ERIGENA.`

## 0089D *Hibernia. » Ironice.* → *Hibernia ». Ironice.*: PROPOSED (punctuation)

- **Find:** `transmisit\nHibernia. » Ironice.`
- **Replace:** `transmisit\nHibernia ». Ironice.`
- **Why:** n81 and Princeton PA89 both set the full stop AFTER the closing guillemet (`sit Hibernia ». Ironice.`).
  Pattern 8; the English follows the plate (`… to Gaul ». Ironically.`).

## 0092B *Aldeimum* → *Aldelmum*: PROPOSED

- **Find:** `qua S. Aldeimum,`
- **Replace:** `qua S. Aldelmum,`
- **Why:** n82 (right column, band B) prints `S. Aldel-|mum` broken across the line, the `l` of `-del-` a full
  ascender at 400 % zoom; Princeton PA91 the same. The twin's *Aldeimum* is a non-word, the same name prints
  *Aldelmi* six lines above. A digitization slip at a hyphenated line break (the class CLAUDE.md names).
  Letter-level, but this is a patch TOWARD the plate, not a `[sic:]` against it, so E12 does not bar it.

## 0092B *participium. » .* → *participium ».*: PROPOSED (punctuation)

- **Find:** `participium. » .`
- **Replace:** `participium ».`
- **Why:** n82 (right column, band B, the salutation line of the *Codex Thuaneus* letter) prints
  `participium ».` with no point before the guillemet; Princeton PA91 the same. The English follows the plate.

## 0096A *sequuta est* → *secuta est*: PROPOSED (orthography only; coordinator may decline)

- **Find:** `sequuta est illa legatio`
- **Replace:** `secuta est illa legatio`
- **Why:** n84 (right column, band A, `Hinc | secuta est illa legatio`) and Princeton PA95 both print *secuta*.
  Both spellings construe and the English is identical either way ("Hence followed that embassy"), so
  this may equally be a printing difference (E11: nothing to accuse, nothing changes in the English).
  Filed because the plate was read and differs; decline it if orthographic patches are not wanted.

---

## NOT FILED (E11 / E12)

- **0095C *Menenensis* (twin) vs *Mene-|densis* (plate).** n84 left column band C prints
  `partem dioeceseos Mene-|densis` (italic, `d` clear at native zoom), and Princeton PA95 prints the same.
  The only sense is *Menevensis* (Menevia, St David's), which neither printing has. Both are defective,
  so no patch (never toward a defective printing). English renders the sense "the diocese of Menevia"
  under E12 (one letter from the only possible word, on either printing); crux in `cruces-0000.md`.
