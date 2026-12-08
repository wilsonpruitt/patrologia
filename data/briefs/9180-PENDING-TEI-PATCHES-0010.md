# 9180 Eriugena, *Expositiones super Ierarchiam caelestem*: pending TEI patches (stint C, chunks 0010–0014, cols 0160A–0178B)

Sites where the stint read the column at the plate and the type differs from our Corpus Corporum twin.
Per "What the English translates" and E11, **the English already renders the plate** at every site
proposed below (where the difference touches the English at all). Do not edit `sources/pl/tei/9180.xml`
or `data/tei-patches/9180.json` from here; the orchestrator merges. Every `find` below was checked and
matches **exactly once** in `sources/pl/tei/9180.xml`.

Working plate: archive.org `patrologiaecurs113unkngoog/page/n<leaf>.jpg`, leaves n116–n125 (corners read
on each; map `leaf = (odd column + 73)/2` holds throughout). ⚠ **Second witness NOT consulted**: the Google
Books Princeton fetch (`YkVOAAAAYAAJ`, signed `jscmd=click3`) was refused by this session's permission
classifier, so every site below rests on the archive copy alone. None is a single-letter claim.

---

## 0163A *sufficientem.,* → *sufficientem,*: PROPOSED

- **Find:** `sufficientem., strenuam`
- **Replace:** `sufficientem, strenuam`
- **Why:** plate n118, left column, band A, prints *quae sufficientem ³, strenuam*: Floss's raised VL key ³
  stands where our twin has a full point. The point is the digitized key, not type. No effect on the
  English. ⚑ The Floss row for key 3 (`data/briefs/9180-PLATE-NOTES-0010.tsv`) anchors on the CURRENT
  twin (`sufficientem (3)., strenuam`); if this patch lands before injection, drop the point from that anchor.

## 0171A *neque valet neque valet neque vult* → *neque valet neque vult*: PROPOSED

- **Find:** `neque valet neque valet neque vult`
- **Replace:** `neque valet neque vult`
- **Why:** plate n122, left column, band A, prints *spiritum, id est ipsius litterae intellectum, neque valet
  neque vult attingere* (one *neque valet*). The doubled pair is our twin's dittography, not Migne's; the
  English renders the plate (no `[d:]`).

## 0171C *vel ut transfertur* → *vel ut expressius transfertur*: PROPOSED

- **Find:** `vel ut transfertur, per alienas`
- **Replace:** `vel ut expressius transfertur, per alienas`
- **Why:** plate n122, left column, band C, prints *per diversas similitudines, vel ut ¹⁴ expressius
  transfertur, per alienas similitudines*; our twin has lost *expressius*. Floss's VL ¹⁵ (*vel ut — similitudines
  om. A*) spans the word, which confirms it belongs to his text. The English renders the plate ("as is
  translated more expressly"). ⚑ The Floss row for key 14 anchors on the current twin; adjust it if this
  patch lands first.

## 0173C *unformia* → *uniformia*: PROPOSED

- **Find:** `unformia custodi` (the TEI breaks the line after *tanquam*; this find is unique, count 1)
- **Replace:** `uniformia custodi`
- **Why:** plate n123, left column, band C, prints *ex immunda multitudine tanquam uniformia custodi* in the
  lemma; Eriugena's own comment at 0174A repeats *Quae uniformia sunt*. A dropped letter in our twin. The
  English renders the plate ("as uniform things").

## 0175B *ut optima, τελεταρχικά* → *ut optima, ut τελεταρχικά*: PROPOSED

- **Find:** `ut optima,</hi> <foreign` (count 1)
- **Replace:** `ut optima, ut</hi> <foreign`
- **Why:** plate n124, left column, band B, prints the lemma *Divina pulchritudo, ut simpla, ut optima, ut
  τελεταρχικά ⁵ pura quidem est* — three *ut*, the third set in italic before the Greek. Our twin has lost
  the third. The English renders the plate ("as simple, as best, as τελεταρχικά").
