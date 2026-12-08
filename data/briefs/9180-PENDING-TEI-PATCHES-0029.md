# 9180 Eriugena, *Expositiones super Ierarchiam caelestem*: pending TEI patches (stint G, chunks 0029–0034, cols 0242D–0266B)

These are sites where the stint read the column at the plate and the type differs from our Corpus Corporum twin.

Per "What the English translates" and E11, **the English already renders the plate** at every site proposed below, wherever the difference touches the English at all.

Do not edit `sources/pl/tei/9180.xml` or `data/tei-patches/9180.json` from here; the orchestrator merges.

Every `find` below was checked and matches **exactly once** in `sources/pl/tei/9180.xml`. Where a find crosses a TEI line break, it is written with `\n` for the newline. Two of the six do.

**Working plate:** archive.org `patrologiaecurs113unkngoog/page/n<leaf>.jpg`, leaves n157–n169. The corners were read on each leaf, and the map `leaf = (odd column + 73)/2` holds throughout (n157 = 241/242 … n169 = 265/266).

**Second witness:** Google Books Princeton `YkVOAAAAYAAJ` (signed fetch, about 575 px wide, word-level only). It was consulted at PA243, PA245, PA247, PA249, PA251 and PA263. Leaves n163–n167 and n169 (PA253–PA261, PA265) were read on the archive copy alone; they collated clean and carry no patch.

None of these patches asserts a defect in Migne's type. No `[sic:]` was fired anywhere in the range.

---

## 0243A *uiuminativam* → *illuminativam*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed.

- **Find:** `ante uiuminativam ipsius`
- **Replace:** `ante illuminativam ipsius`
- **Why:** plate n158, left column, band A, lemma, prints *illuminativam* on the archive copy, and Google PA243 agrees. Our twin has a non-word.
- The English renders the plate ("the illuminative manuduction").

## 0243A *nou* → *non*: FLAGGED, NOT A CLEAN PROPOSAL

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** DECLINE as a patch. The copies differ (archive *nou*, Princeton *non*): a damaged sort or press variant, with no one to accuse (CLAUDE.md, the PL 114 converse). The twin keeps *nou*; the English keeps "not", with the crux logged in cruces-0029. Floss VL 4 on n158 keeps its current anchor.

- **Find:** `prae manibus nou habemus`
- **Replace:** `prae manibus non habemus`
- **Why:** the **archive copy prints *nou*, as the twin does.** Google Princeton PA243 prints *non*. The two copies disagree on a single letter, so under E12 no `[sic:]` was fired. The English renders the sense ("we do not have the Seventy at hand") and the crux is logged.
- ⚑ The coordinator decides whether a one-letter n/u split between the copies licenses the patch. If it is applied, **re-check Floss VL 4 on n158**: its anchor is `nou habemus, quos (4) sequitur` and contains the patched word.

## 0244B *cogno minatione* → *cognominatione*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed.

- **Find:** `sacra quidem ipsorum cogno\nminatione`
- **Replace:** `sacra quidem ipsorum cognominatione`
- **Why:** plate n158, right column, band B, lemma, hyphenates *cogno-|minatione* at a line end. The twin has turned the hyphen into a word break. This is the line-break class.
- There is no effect on the English ("by their sacred cognomination").
- No Floss anchor contains the patched word.

## 0246D *est id est* → *est, id est*: PROPOSED (punctuation)

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed.

- **Find:** `facit, et quomodo est id est,`
- **Replace:** `facit, et quomodo est, id est,`
- **Why:** plate n159, right column, band D, prints a comma after *est*.
- There is no effect on the English beyond the comma already there ("and as it is, that is, …").
- Floss VL 32's anchor `manifestiorem [se] (32) facit` ends before the site, so it is unaffected.

## 0248A *sacerdos* → *sacerdotes*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed.

- **Find:** `aut sacerdos purgans`
- **Replace:** `aut sacerdotes purgans`
- **Why:** plate n160, right column, band A, lemma, prints *per suos ministros aut sacerdotes purgans*. The archive copy and Google PA247 agree.
- The English renders the plate ("through his ministers or priests").
- No Floss anchor contains the patched word.

## 0264B *actuo sum* → *actuosum*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed.

- **Find:** `efficax et actuo\nsum.`
- **Replace:** `efficax et actuosum.`
- **Why:** plate n168, right column, band B, lemma, hyphenates *actuo-|sum* at a line end. The gloss eleven lines later prints *et actuosum, actionis plenum*. This is the line-break class.
- The English renders the plate ("both efficacious and active").
- No Floss anchor contains the patched word.

---

## Not filed

- **0251B *lacit*** (*quae eas sapientes lacit*). The archive copy prints *lacit*, as the twin does. Google PA251 cannot settle l, f or t at its resolution. Under E12 the English renders the sense ("which makes them wise") and the crux is logged. No patch is proposed.
  - Floss VL 9 on n162 anchors on `sapientes (9) lacit`. If a later reader patches *facit*, re-anchor that row.
- **0252C *indicationes*.** The archive copy looks like *iudicationes*. That is an n/u confusion on a 1-bit scan, and the twin construes, so nothing is filed.
- **0264B ῤάβδους.** The breathing cannot be settled on either copy, so it is left as the twin has it.
