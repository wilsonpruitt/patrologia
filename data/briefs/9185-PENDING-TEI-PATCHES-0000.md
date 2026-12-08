# 9185 Joannes Scotus, *Versus*: pending TEI patches (stint E4, cols 1221C–1240C)

These are the places where the stint read the column at the plate and the type differs from our Corpus Corporum twin.
Per "What the English translates" and E11, **the English already renders the plate** at every site
proposed below. Do not edit `sources/pl/tei/9185.xml` or `data/tei-patches/9185.json` from here; the
orchestrator merges. Every `find` below was checked and matches **exactly once** in `sources/pl/tei/9185.xml`.

Working plate: archive.org `patrologiaecurs113unkngoog/page/n<leaf>.jpg`, leaves n649–n658 (corners
1221/1222 … 1239/1240 checked on each). ⚑ **The map in this range is `leaf = (odd column + 77)/2`**, not the
(col+73)/2 of cols 267–284. Second witness: Google Books Princeton `YkVOAAAAYAAJ` PA1221–PA1239 (all
fetched; Google did not refuse). Every site below was confirmed on both copies unless the entry says otherwise.

⚑⚑ **Anchor dependency: APPLY THESE PATCHES AND RE-CHUNK BEFORE INJECTING.** Two rows in
`data/briefs/9185-PLATE-NOTES-0000.tsv` are anchored on the POST-PATCH text, because the key stands
against the patched word itself:
- `n658 1240B 39`, `κλυτὸς ἄρχος (39) ,`. Before the 1240B patch it is simply skipped (not found).
- `n653 1229A a`, `σὺ Χριστὲ βοήθει, Ὡς κληροῦσθαι χοροὺς δυνατὸς οὐρανίους (a) .`. **Injected before the
  1229A patch, this one is MISPLACED, not skipped.** The injector's trimmed window `δυνατὸς οὐρανίους .`
  then finds the identical line in Section V (chunk 0004, 1237B) and lands NOTA a there. The key closes
  the last line of chunk 0001, so no anchor can avoid the patched word.

I emulated the injector's own window and per-chunk search (a scratch re-implementation; the injector
itself was not run) on the post-patch text. On that text all 225 anchored rows land on their own line,
with the full window, and none of them is trimmed. Every other row is anchored on text that no patch
here touches.

---

## 1221C: the book-title banner is MISSING from our twin: PROPOSED

- **The plate prints** (n649, full width above SECTIO I; Princeton PA1221 the same; the upper half of
  both columns is 9183, which ends there):

      JOANNIS SCOTI
      VERSUS.

- **Proposed find:** `<div1>\n        <head>SECTIO I LIBER`
- **Proposed replace:** `<div1>\n<head type="book-title">JOANNIS SCOTI VERSUS.</head>\n        <head>SECTIO I LIBER`
- **Why:** this is head matter lost from the digitization. It follows the 21405 / 9174 precedent (E13 / the
  2026-09-17 FRONT MATTER TO HEADS ruling).
- **E2 note for the merge agent:** the banner sits *inside* the first `<div1>`, before the lumped SECTIO I
  head, so the chunker will not drop it as pre-div matter. Re-chunk and confirm that the banner lands at
  the top of `0000.md`. The English chunk 0000 does **not** yet carry it, because the Latin does not. When it
  lands, its English is: **VERSES OF JOHN SCOTTUS.**

## 1223A *tremutantia* → *tremulantia*: PROPOSED

- **Find:** `Commoto centro tremutantia saxa`
- **Replace:** `Commoto centro tremulantia saxa`
- **Why:** plate n650 (left column, band A) and Princeton PA1223 both print *tremulantia*. *tremutantia*
  is not a word (E11).

## 1227B *leg tans* → *legitans*: PROPOSED

- **Find:** `Orans, ac leg tans libros`
- **Replace:** `Orans, ac legitans libros`
- **Why:** plate n652 (left column, band B) and Princeton PA1227 both print *legitans* (frequentative of
  *lego*). The twin lost the *i*.

## 1228D *vebat* → *vehat*: PROPOSED

- **Find:** `hinc super astra vebat.`
- **Replace:** `hinc super astra vehat.`
- **Why:** plate n652 (right column, band D) and Princeton PA1227 both print *vehat*. *vebat* is not a word.

## 1229A Greek *δυνατὼς* → *δυνατὸς*: PROPOSED

- **Find:** `χοροὺς δυνατὼς οὐρανίους`
- **Replace:** `χοροὺς δυνατὸς οὐρανίους`
- **Why:** plate n653 (left column, band A) prints *δυνατὸς* with a clear omicron. The archive leaf was read
  at full resolution. Princeton PA1229 is consistent at its 575 px, but it cannot settle omicron against
  omega by itself. The same line recurs at 1237B (Section V I 2.), where both the TEI and the plate read
  *δυνατὸς*. The English renders "able" (nominative with *Ὡς … δυνατὸς*), which construes.

## 1229A Greek *Βοήθει* → *βοήθει*: PROPOSED (low priority)

- **Find:** `σὺ Χριστὲ Βοήθει,`
- **Replace:** `σὺ Χριστὲ βοήθει,`
- **Why:** plate n653 prints a lower-case beta (the same line at 1237B is lower case in both the TEI and the
  plate). This is a case-only change that affects no sense, no anchor (the injector folds case) and no English.

## 1233C *vinciisque* → *vinclisque*: PROPOSED

- **Find:** `pavidum, vinciisque ligatum`
- **Replace:** `pavidum, vinclisque ligatum`
- **Why:** plate n655 (left column, band C) and Princeton PA1233 both print *vinclisque*. *vinciisque* is not a
  word (an *l* misread as *i*).

## 1239C Greek *Κήματος* → *Ῥήματος*: PROPOSED

- **Find:** `Κήματος ὅπλα Θεοῦ`
- **Replace:** `Ῥήματος ὅπλα Θεοῦ`
- **Why:** plate n658 (left column, band C, Section V I 16.) and Princeton PA1239 both print *Ῥήματος*, as
  the same line does at 1239B (13.) in both the TEI and the plate. The Latin gloss line above it reads
  *verbi*. *Κήματος* is not a word.

## 1240B Greek *ἄρκος* → *ἄρχος*: PROPOSED

- **Find:** `κλυτὸς ἄρκος</foreign>`
- **Replace:** `κλυτὸς ἄρχος</foreign>`
- **Why:** plate n658 (right column, band B, Section V I 20., line 11) and Princeton PA1239 both print
  *ἄρχος*. Floss's VL 39 gives Labbe's form as *… κλυτος αρχος*. The English renders "ruler". ⚑ The plate-note
  row 39 is anchored on the patched form (see the top of this file).

---

## Checked and NOT filed

- **1226B *In quo collucent*.** Both copies print *In que* (one letter). The TEI's *quo* is the only reading
  that construes with *Cui … dedit … ingenium*. Under E11 the English follows *quo* and no patch is filed
  toward the defective printing. This is a crux in `src/english/9185/cruces-0000.md`.
- **1224A *Stygin*.** The archive smears it to *Stygiu*. Princeton reads *Stygin*, as the TEI does. No divergence.
- **1223C *Hluduuuice*.** Princeton may read *Hluduuice*, but it is unsettled at letter level on 575 px and
  the archive agrees with the TEI. Not filed (E12: no single-letter action on one copy).
- **1231B / 1232A Greek diacritics** (*Σαρκικἀ* for *Σαρκικὰ*, *Ὤν*/*ὢν*, *εἰσὶν*/*εἰσίν*) and the
  Section V accents (*Χριστὁς*, *Καρὸλῳ*, *καί*/*καὶ*, *ᾖ*/*ἦ*, *στιλβων*, *ἀφειλετο*). These are letter-level
  accent marks that affect no sense. *Σαρκικἀ* is also inside a plate-note anchor's neighbourhood. They are
  listed as cruces and not filed.
- **1231B *μωρφῶν*.** Unsettled between *μωρφῶν* and *μορφῶν* on both copies. Not filed; it is a crux.
- **1240C *μεγαλύνοι*.** The plate is smeared on both copies (*μεγαλύνει*?). Not settled at letter level. Not
  filed; it is a crux. The English renders the sense of the gloss *magnificavit*.
- **1238C, Section V I 9., the brace.** The plate prints *Στίχοι Ἰωάννου* once, with a brace over two
  half-lines (*glorioso Regi Καρόλῳ* / *τῷ κυρίῳ Καρόλῳ*). The TEI repeats *Στίχοι Ἰωάννου* on the
  second line. This is an encoding of the brace, not a misreading, so it is not filed. The English follows
  the TEI lines.
- **1231C / 1232C repeated band labels; bare `[1231]`, `[1235]`, `[1237]` anchors at section titles.** These
  are TEI-structural. Section II's first lines carry 1231C/1232C a second time (on the plate they are at the
  foot of both columns, below the SECTIO II title). Not filed. They are noted for the coordinator.
