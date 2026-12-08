# 9180 Eriugena, *Expositiones super Ierarchiam caelestem S. Dionysii*: pending TEI patches (stint A, chunks 0000–0004, cols 0125C–0142A)

Sites where the stint read the column at the plate and the type differs from our Corpus Corporum twin.
Per "What the English translates" and E11, **the English already renders the plate** at every site
proposed below. Do not edit `sources/pl/tei/9180.xml` or `data/tei-patches/9180.json` from here; the
orchestrator merges. Every `find` below was checked and matches **exactly once** in `sources/pl/tei/9180.xml`.

Working plate: archive.org `patrologiaecurs113unkngoog/page/n<leaf>.jpg`, leaves n99–n107 (corners
125/126 … 141/142 checked on each; map `leaf = (odd column + 73)/2` holds). Second witness: Google Books
Princeton `YkVOAAAAYAAJ` PA125–PA141 (odd). Every word-level site below was confirmed on both.

---

## 0125C: the book-title banner is MISSING from our twin: PROPOSED

- **The plate prints** (n99, below the end of Schlueter's preface, which fills the top half of the leaf
  and is signed *Monasterii Guestphalorum 4 Jan. 1838, C. B. SCHLUETER*; Princeton PA125 the same):

      JOANNIS SCOTI
      EXPOSITIONES
      SUPER IERARCHIAM CAELESTEM S. DIONYSII.

  then the sigla table, then the INCIPIT block, then CAPITULUM I.
- **Proposed find:** `<head>Expositiones super Ierarchiam caelestem S. Dionysii</head>\n\n<table>`
  (the existing head is Corpus Corporum's work title, not a plate line)
- **Proposed replace:** `<head>Expositiones super Ierarchiam caelestem S. Dionysii</head>\n<head type="book-title">JOANNIS SCOTI EXPOSITIONES SUPER IERARCHIAM CAELESTEM S. DIONYSII.</head>\n\n<table>`
- **Why:** head matter lost from the digitization; same class as the 21405 banner (E1) and the 9181
  precedent (E13 / the 2026-09-17 FRONT MATTER TO HEADS ruling). ⚑ **Coordinator's call:** whether the
  banner should REPLACE Corpus Corporum's `<head>` rather than sit under it. 21405 had no CC title head
  to collide with; this work does. The English chunk 0000 translates the existing head
  ("Expositions on the Celestial Hierarchy of Saint Dionysius") and will need the banner added as a
  second head line after re-chunking.
- ⚑ **Sigla table, flagged, no patch:** the plate sets the B** row with ditto dashes under
  *Ejusdem codicis*, where the twin writes out *Ejusdem codicis tertia manus*; and the twin's last cell
  is `C.]`. The expansion is harmless; the stray `]` is a digitization artifact the English carries
  verbatim (sigla stay verbatim). Whether the table should become heads or stay a `<table>` is the
  coordinator's (the run brief's FRONT MATTER ruling covered 9181's simpler sigla lines).

## 0125C *Terarchias* → *Ierarchias*: PROPOSED

- **Find:** `Terarchias sancti Dionysii.`
- **Replace:** `Ierarchias sancti Dionysii.`
- **Why:** plate n99 sets the last INCIPIT line in blackletter; its capital *I* was read by the
  digitization as *T*. Both copies print *Ierarchias* (the Floss VL key 1 sits after *Dionysii*). Not a
  word; digitization slip (E11).

## 0130A *uminum* → *luminum*: PROPOSED

- **Find:** `uminum processio`
- **Replace:** `luminum processio`
- **Why:** lemma, plate n101 left column and Princeton PA129: *manifestationis luminum processio*. The
  twin's line-initial *uminum* lost its first letter (TEI line 292).

## 0131B *sersus* → *sensus*: PROPOSED

- **Find:** `ut sit sersus`
- **Replace:** `ut sit sensus`
- **Why:** plate n102 and Princeton PA131 print *sensus*. Not a word (TEI line 362).

## 0131D *pricipale* → *principale*: PROPOSED

- **Find:** `pricipale lumen, Patrem`
- **Replace:** `principale lumen, Patrem`
- **Why:** lemma, plate n102 and Princeton PA131 print *principale* (TEI line 385).

## 0133C *retertur* → *refertur*: PROPOSED

- **Find:** `specialiter ad Patrem retertur`
- **Replace:** `specialiter ad Patrem refertur`
- **Why:** plate n103 and Princeton PA133 print *refertur*. Not a word (TEI line 482).

## 0137A *indicavit* → *iudicavit*: PROPOSED

- **Find:** `quoniam indicavit, eam`
- **Replace:** `quoniam iudicavit, eam`
- **Why:** plate n105 and Princeton PA137 both print *iudicavit* (u, not n). A real-word substitution,
  so frequency could not have found it: the sentence glosses the lemma's *dignam judicans* (0136C), and
  *iudicavit … dignam esse* is that gloss. The English renders "judged" (TEI line 658). The plate's
  spelling with *i* (not *judicavit*) is reproduced as printed.

---

## Read and NOT patched (plate = twin; cruces only)

- 0131A *coeessentialem*: printed so on both copies. E12, no `[sic:]`; English "coessential".
- 0132D *aliquando ei pura*: printed so. Rendered literally ("sometimes pure to it"); crux.
- 0137B a stray full stop after τελετάρχη on the plate, absent from the twin: punctuation only, no patch.
- 0139B *dividicationis*, 0140A *diciplinarum*: printed so (Floss's *Sic ABC* at 0139B confirms the first
  is the codices'). No patch.
- 0141B lemma *conrationobilem*: printed so (Floss's *nostram* key 8 / *nostrae naturae* key 9 sit on it);
  Eriugena's own gloss at 0141C prints *conrationabilem*. No patch.
