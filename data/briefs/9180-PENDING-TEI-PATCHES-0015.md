# 9180 Eriugena, *Expositiones super Ierarchiam caelestem*: pending TEI patches (stint D, chunks 0015–0018, cols 0178C–0198A)

These are sites where the stint read the column at the plate and the type differs from our Corpus Corporum twin.
Per "What the English translates" and E11, **the English already renders the plate** at every site
below where the difference touches the English at all. Do not edit `sources/pl/tei/9180.xml`
or `data/tei-patches/9180.json` from here; the orchestrator merges them. Every `find` below was checked and
matches **exactly once** in `sources/pl/tei/9180.xml`. No anchor in `9180-PLATE-NOTES-0015.tsv` contains
a patched word, so none of the four interacts with injection.

**Working plate:** archive.org `patrologiaecurs113unkngoog/page/n<leaf>.jpg`, leaves n125–n135. Corners were read
on each leaf, and the map `leaf = (odd column + 73)/2` holds throughout. **Second witness:** Google Books Princeton
`YkVOAAAAYAAJ`, `pg=PA<odd column>`, fetched for every leaf. Every site below reads the same on **both copies**.

---

## 0179D *vanique* → *vanisque*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed.

- **Find:** `rerum vanique imaginationibus`
- **Replace:** `rerum vanisque imaginationibus`
- **Why:** plate n126, left column, band D, prints *vanisque* on both copies. Our twin's *vanique* is a lost
  letter. The English renders the plate ("and empty").
- ⚑ On the same line the archive copy prints *viveus*. Princeton has *vivens*, so this is worn type on one
  copy. It is not filed.

## 0181C *constitutaesint* → *constitutae sint*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed.

- **Find:** `constitutaesint`
- **Replace:** `constitutae sint`
- **Why:** plate n127, left column, band C, prints *constitutae* at a line end and *sint* at the start of the next line.
  The fusion is our twin's, made at the line break, and is not Migne's. The English renders two words.

## 0186A *nuic loco* → *huic loco*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed.

- **Find:** `quae nuic loco`
- **Replace:** `quae huic loco`
- **Why:** plate n129, right column, band A, prints *huic* on both copies. *nuic* is a non-word in our twin,
  so no `[sic:]` was fired. The English renders "this place".

## 0196B *reliquentem* → *relinquentem*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed.

- **Find:** `reliquentem`
- **Replace:** `relinquentem`
- **Why:** plate n134, right column, band B (the last line before C), prints *non relinquentem suimet
  imbecillitate* on both copies. Our twin has lost the *n*. The English renders "not abandoning". Floss's
  own VL 38 a few lines later (*Sic C et corr. B\*, AB reliquit*) shows that the codices drop the *n* in this
  verb. His text does not.
