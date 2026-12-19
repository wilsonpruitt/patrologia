# 7771 blind read, R-A: chunks 0000–0011 (293D–327B)

Reader R-A, 2026-12-19. I read every sentence of all 12 chunks in English against its Latin twin. I counted negations per sentence
on both sides with a scratch script (`/private/tmp/claude-501/s/495194810034/scratchpad/blind-7771-A/sdiff.py`) and explained every
mismatch by reading the sentence. All findings below were formed before I opened `cruces.md`. I opened it afterwards only to mark
each finding "new" or "already logged". No chunk was edited.

**Totals:** 7 findings that stand (neg 0 · err 3 · migne 2 · register 2). Of those, **5 are new** and 2 were already logged.
There is also 1 hyphenation query (§1, item 8). The 4 in-chunk `[cj:]` negation sites in range (0003, 0008, 0010, 0011) were
checked and stand.
**Our-defect negation sites (a negation dropped, added or re-scoped): 0.**

## 1. Findings

| # | Chunk ⟦p⟧ ⟦s⟧ col | Latin | English | Class | Proposed fix | Conf. | Status |
|---|---|---|---|---|---|---|---|
| 1 | 0010 ⟦p7⟧ s7, 323A | *non est verum, hoc ipsum universale, quod est animal, universaliter praedicare, ut dicatur, omne animal esse hominem* | "so that it be said that every animal is a man" | err (wrong referent in an acc.+inf. example) | "so that it be said that man is every animal". The argument is the universal PREDICATE *animal* predicated universally of *man* (⟦p7⟧ s4 *omnis homo omne animal est*, ⟦p8⟧ lemma, ⟦p9⟧ s7). The acc.+inf. is ambiguous. The English takes *omne animal* as subject, which turns the example into a different proposition: man predicated of every animal, i.e. the converse. | med | **new** |
| 2 | 0011 ⟦p6⟧ s2, 325B | *Rursus si verum est dicere … est homo pulcher, et est homo foedus … qui autem foedus est, pulcher non est, verum est dicere hominem esse pulchrum et hominem esse foedum* | "… it is true to say that a man is beautiful and a man is ugly" | migne (the conclusion restates its own premise; a negation looks missing) | Keep the literal rendering and log a crux. The parallel s1 concludes *est homo albus, et non est homo albus*, and the lemma ⟦p5⟧ makes the same point about *non est homo pulcher*. The sense wants *hominem non esse pulchrum*. Plate check owed (it may be Boethius's own looseness). | med | **new** |
| 3 | 0005 ⟦p8⟧ s3, 308A | *Non currit autem quemadmodum infinitum sit, paulo post demonstrabitur quod neque oratio est.* | "But how not runs is infinite will be shown a little later, because it is not a speech either." | err (*quod* rendered as causal) | "…will be shown a little later; that it is not a speech either [is shown thus]", or "…, and that it is not a speech either". *quod* is "that". Its not being a speech is no reason for the delay, and s4 goes straight on to prove it. | low–med | **new** |
| 4 | 0002 ⟦p5⟧ s7, 301A | *Quod si nihil enuntiat praeter veritatem falsitatemque, quoddam compositum designans nomen auditor intelligit.* | "And if he enunciates nothing, apart from truth and falsity the hearer understands a name designating a certain composite." | err / Pattern 8 (the comma is moved, so the phrase attaches to a different clause) | Keep the plate's comma: "And if he enunciates nothing apart from truth and falsity, the hearer understands a name designating a certain composite." The English moves *praeter …* out of the *si*-clause and into the main clause. | low | **new** |
| 5 | 0011 ⟦p8⟧ s6, 325D | *non tamen ex necessitate idem utraque significat* | "yet both do not signify the same by necessity" | register (the scope of the negation is ambiguous) | "yet not by necessity do both signify the same". In English, "both … not" can be read as "neither signifies the same", but the Latin denies only that they *must* coincide. | low | **new** |
| 6 | 0006 ⟦p5⟧ s10, 311C | *Haec igitur sine compositis in verbo est, nullus valet advertere.* | literal | migne (does not construe) | Crux only, as logged. | — | already logged (stint 3, 311C) |
| 7 | 0011 ⟦p14⟧ s4, 327A | *Et erit id quod ait aliquis, vel de alio idem.* | "what someone says" | migne (wrong referent: the words are Aristotle's lemma) | Crux only, as logged. | — | already logged (stint 5, 327A) |
| 8 | 0011 ⟦p8⟧ s11, 326A | *potest quidam esse non albus … neque tamen omnes esse non albi* | "some one not white … and yet not all be not white" | query (hyphen convention) | Here the *non* follows *esse*, which is the infinite-name position. By the stint 7 convention (*est non albus homo* = "a man is not-white", cruces ~1112) this would read "some one … be not-white … not all be not-white". Stint 5 logged both negations as carried. The convention was set later, so the site was never measured against it. Adjudicator's call. | low | negations logged; **hyphen question new** |

Also checked under the migne class:

* **0010 ⟦p12⟧ lemma, 324A, *ut, omnis homo justus est.*** The contrary pair is missing its negative member, *nullus homo justus
  est* (Aristotle 17b20). The English is faithful. This is already logged (stint 4: "one example only (both printings); not
  completed"), so I raise nothing beyond noting that it is the one place in my range where Migne's text (both printings) lacks a
  whole negative example.

## 2. Clean chunks (read in full; no finding of my own)

**0000, 0001, 0003, 0004, 0007, 0008.** 0009 has no new finding: its one candidate (the supplied "together") is deliberate and
logged; see §3.

* **0003:** the ⟦p10⟧ s7 `[cj:]` (*nomina sunt* → *non sunt*) checked; it stands.
* **0008:** the ⟦p6⟧ s7 `[cj:]` (*a non Socrate*) checked; it stands.
* **0009:**
  * Every cell of figures f01 and f02 checked against its Latin cell. The *neq;* and *non* cells match "nor" and "not". The four
    corners of the square and its relation labels are correct.
  * The *hoc esse A quod B* rule (⟦p6⟧ s6, s7) is rendered subject-first, correctly.

**Chunks with findings:** 0002 (#4), 0005 (#3), 0006 (#6, logged), 0010 (#1), 0011 (#2, #5, #7 logged, #8).

## 3. Rejected candidates

* **0000 s32 *nec non etiam*.** Rendered "and also". The idiom is positive, so this is correct.
* **0001 ⟦p2⟧ s8, ⟦p5⟧ s1 lemma, and 0007 ⟦p10⟧ s7.**
  * The Latin is *inesse*. The English reads "perceived to be in", "must now be in" and "are in", each ending on a dangling "in".
  * This is clumsy, but the glossary rules *inesse* = "to be in", so it is not a finding.
* **0002 ⟦p1⟧ s15 *adverbium negativum non junxero*.** The *non* is mentioned as a word, not used. "the negative adverb, not" is
  correct.
* **0002 ⟦p4⟧ lemma *si non esse, vel non esse, addatur*.** "if to be, or not to be, is not added" carries both printed *non*.
* **0005 ⟦p7⟧ lemma, ⟦p8⟧, ⟦p10⟧, the infinite verb "not runs" (no hyphen).** No chunk in the work hyphenates an infinite verb, so
  the practice is consistent: names are hyphenated, verbs are not. Not a finding.
* **0008 ⟦p4⟧ s5 *quod et cum superiore interrogatione conjungat*.** *quod* has no construction. Logged by stint 3.
* **0008 ⟦p4⟧ s6 *neque … nec … potest quisquam dicere*.** The negation scopes over the participles, and "can anyone say" is right.
* **0009 ⟦p4⟧ s1–s9.** The Alexander example, *Alexander Helenam non rapuit*, is carried correctly.
* **0009 ⟦p10⟧ s11 *hic enim utraeque sunt falsae, sed una quidem vera, altera falsa reperitur*.** This looks self-contradicting.
  It is the Latin's own ellipsis (*sed [interdum]*), and the English is literal. No change.
* **0009 ⟦p10⟧ s19 "neither true together, nor false together".** The two uses of "together" are supplied words, but the choice was
  deliberate and is logged (stint 4, 321A). The sense is right. No action.
* **0010 ⟦p1⟧ s20, ⟦p2⟧ lemma, and 0011 throughout: *non est (albus) homo* rendered "a man is not white".** The negation sits on the
  copula in both languages, so the scope is unchanged. This is the logged reading of *ut est albus homo …*.
* **0010 ⟦p1⟧ s14.** The re-quotation drops the lemma's *aliquando*. The English follows the re-quotation, which is correct.
* **Marker observations (not my subject).**
  * There are three duplicate stamps: 0009 ⟦p4⟧ s6 and ⟦p10⟧ s6, and 0010 ⟦p5⟧ s1. In each, one Latin ⟦s⟧ spans two sentences
    across an anchor. Already logged ("Anchors").
  * The 0008 anchors [0315C] and [0316D] sit at the end of their sentences in the English but mid-sentence in the Latin.
  * In 0000, [0294D] follows [0293D] directly.

## 4. Negation table

Latin counted: *non, nec, neque, nisi, haud, nunquam, nondum, nullus* (all forms), *nihil, nemo, ne, minime, nescio/nolo* forms.
English counted: *not, no, nor, neither, never, nothing, none, unless, cannot*. The chunk totals come from the first pass, which
left *nondum* out of the Latin list. The sentence-level pass included it.

| Chunk | Latin | English | Sentence-level mismatches and why |
|---|---|---|---|
| 0000 | 15 | 13 | s32 *nec non etiam* = "and also" (positive idiom, −2). |
| 0001 | 24 | 24 | none |
| 0002 | 39 | 38 | ⟦p2⟧ lemma *non … neque … aut* → "not … neither … nor" (+1). ⟦p3⟧ s3 *nihil … neque … neque* → "nothing either … or" (pleonasm, −2). ⟦p3⟧ s6 *nulla neque … neque* → "neither … nor" (pleonasm, −1). The chunk total is also shifted by lemma *nondum*. All carried. |
| 0003 | 91 | 90 | ⟦p2⟧ s30 *nulla … ne … quidem* → "not even" (−1). |
| 0004 | 31 | 32 | No sentence mismatch. The chunk-level +1 is *nondum* ("not yet"), which the first pass did not count. |
| 0005 | 51 | 48 | ⟦p6⟧ s4 *nec non etiam* = "and also" (−2). ⟦p6⟧ s10 *nisi* → "except" (−1). |
| 0006 | 53 | 56 | ⟦p1⟧ s17 *nisi* → "except" (−1). The rest is *nondum* (3 lemma and gloss sites) counted in English only on the first pass. |
| 0007 | 68 | 70 | ⟦p2⟧ s8 *neutra* → "neither" (+1). The rest is *nondum* (⟦p15⟧ lemma). |
| 0008 | 28 | 28 | none (the ⟦p6⟧ s7 *a non Socrate* is carried, with its `[cj:]`) |
| 0009 | 67 | 73 | f01 *neq;* ×2 and *non* ×2 (the regex misses the abbreviation; cells match). f02 *nullus*/*non* (the Latin figure text was stripped by my regex). All matched cell by cell. |
| 0010 | 61 | 61 | none |
| 0011 | 81 | 85 | ⟦p4⟧ s5 *Neque … aut nullus, aut omnis* → "neither some, nor no, nor every" (*aut* split into "nor"; *nullus* is a mentioned word). The rest is *nondum* (⟦p5⟧ lemma, ⟦p6⟧ s4) and *nemo* → "no man". |

No mismatch anywhere is an English negation dropped, added, or moved to a different scope.
