# 21405 Eriugena (attrib.), *Expositiones in Mysticam theologiam S. Dionysii*: pending TEI patches (stint E1, cols 0267D–0284A)

Sites where the stint read the column at the plate and the type differs from our Corpus Corporum twin.
Per "What the English translates" and E11, **the English already renders the plate** at every site
proposed below. Do not edit `sources/pl/tei/21405.xml` or `data/tei-patches/21405.json` from here; the
orchestrator merges. Every `find` below was checked and matches **exactly once** in `sources/pl/tei/21405.xml`.

Working plate: archive.org `patrologiaecurs113unkngoog/page/n<leaf>.jpg`, leaves n170–n178 (corners
267/268 … 283/284 checked on each; map `leaf = (odd column + 73)/2` holds). Second witness: Google Books
Princeton `YkVOAAAAYAAJ` PA267–PA283. Every site below was confirmed on both.

---

## 0267D: the book-title banner is MISSING from our twin: PROPOSED

- **The plate prints** (n170, left column, above the INCIPIT; Princeton PA267 the same):

      JOANNIS SCOTI
      EXPOSITIONES SEU GLOSSAE
      IN MYSTICAM THEOLOGIAM SANCTI DIONYSII.
      Ex cod. ms. hist. eccl. bibl. Caesar. Vindob. 136, membran., sec. XIV, pessime exarato.

- **Proposed find:** `<div1>\n        <head>INCIPIT PROLOGUS`
- **Proposed replace:** `<div1>\n<head type="book-title">JOANNIS SCOTI EXPOSITIONES SEU GLOSSAE IN MYSTICAM THEOLOGIAM SANCTI DIONYSII.</head>\n<head type="book-title">Ex cod. ms. hist. eccl. bibl. Caesar. Vindob. 136, membran., sec. XIV, pessime exarato.</head>\n        <head>INCIPIT PROLOGUS`
- **Why:** this is head matter lost from the digitization. It follows the 9181 precedent (E13 / the 2026-09-17
  FRONT MATTER TO HEADS ruling): an untranslated banner above the work. ⚑ The shelfmark digits **136**
  are not settled at digit level on either witness. The line is also the work's **attribution evidence**:
  Floss prints it from one 14th-century Vienna codex, "very badly written", under the title *Joannis
  Scoti*, and the running head on alternate pages is JOANNIS SCOTI. No other attribution argument is
  printed (no MONITUM).

## 0275B *subrahitur* → *subtrahitur*: PROPOSED

- **Find:** `et subrahitur ab`
- **Replace:** `et subtrahitur ab`
- **Why:** plate n174 (left column, band B) and Princeton PA275 both print *subtrahitur*. The twin's
  *subrahitur* is not a word; this is a digitization slip, not a reading (E11).

## 0278A *juxto* → *juxta*: PROPOSED

- **Find:** `processio juxto illud`
- **Replace:** `processio juxta illud`
- **Why:** plate n175 (right column, band A) and Princeton PA277 both print *juxta*. *juxto* is not a word.

## 0282C missing *quia*: PROPOSED

- **Find:** `nec est scientia, non est cognoscibilis`
- **Replace:** `nec est scientia, quia non est cognoscibilis`
- **Why:** plate n177 (right column, band C) and Princeton PA281 both print *nec est scientia, quia non est
  cognoscibilis*, the same *quia* pattern as every neighbouring clause. The twin dropped a word.

---

## Checked and NOT filed

- **0271A *impetretur. Et*.** The archive copy shows *impetretur, Et* (a blot). Princeton and the TEI read
  *impetretur. Et*. No divergence.
- **0272A *conanime*.** Printed so on both copies and in the TEI. This is the print, not a digitization slip
  (crux, not patch).
- **0282D *nec es aliquid*.** Both copies print *es* (a dropped *t*). The TEI's *est* is the only sense. Not
  filed: a patch toward a misprint helps no reader, and E12 adds no marker on PL 122. Recorded here for
  completeness. Withdraw or file at the orchestrator's discretion.
- **Italics.** The TEI marks italics with `<i>`, which `scripts/lib/chunk-core.mjs` does not handle
  (it handles `<hi>`/`<emph>`), so the Latin chunks lost them. This is a pipeline fix, not a TEI patch.
