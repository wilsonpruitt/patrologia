# 7771 blind read, reader R-B: chunks 0012–0023 (327C–359B), 2026-12-19

Brief: `data/briefs/7771-BLIND-READ-BRIEF.md`. I read every sentence of all twelve chunks, Latin twin against English, and checked
every example, table cell and infinite name. I counted negations per sentence with a script and explained every mismatch by
reading the sentence. Findings were formed before I opened `cruces.md`. I consulted it only afterwards, to mark each finding
"new" or "already logged". I did not open RUN.md, the PENDING-TEI-PATCHES file or any other reader's output.
Scratch: `/private/tmp/claude-501/s/495194810034/scratchpad/blind-7771-B/` (`neg.py`, `notes.txt`).

**Totals: 6 findings: neg 0 · err 1 · migne 4 · register 1. 1 new, 5 already logged.** No negation that the Latin prints is
dropped in the English, and none is added. No negation has its scope changed.

## Findings

### F1. 0018 ⟦p10⟧ ⟦s6⟧, col 0346D (err, NEW, confidence medium)
- Latin: *In his igitur quae sunt indefinitae, si ea quae praedicantur naturaliter non insunt, sed ea inesse possibile est, semper
  angulares simul veras esse contingit.*
- English: "… it always happens that the angulars are true at once."
- Why: here *contingit* is the modal "it is possible". The sentence before it (s5, Sulla/Cato) says only that each pair *potest vera
  esse* ("can be true"). The lemma that the passage glosses (0017 ⟦p6⟧ s15–16) is rendered "it is not similarly possible … But it is
  possible sometimes". Boethius's own restatement at 0019 ⟦p1⟧ s2 (*semper angulares simul veras esse … contingebat*) is rendered "it
  was … possible for the angulars always to be true together". "It always happens" says that indefinite angulars are always both true,
  which the Sulla/Cato example disproves. This is the one place in the range where the English rescues nothing and still states the
  wrong modality. (s3 *angulares verae sunt semper* is the Latin's own loose wording and is left alone.)
- Fix: "it is always possible for the angulars to be true at once" (matching 0019 ⟦p1⟧ s2).

### F2. 0018 ⟦p12⟧, square cell, col 0346D (migne + register, already logged as crux only, confidence medium)
- Latin cell: *non sit verae*; the opposite diagonal: *Simul verae*.
- English: "not be true".
- Why: the two diagonals belong together as *non simul verae* / *simul verae*: the universal angulars cannot be true together, and the
  particular angulars can. The cruces record *sit* in both printings and keep it literally. But "not be true" in the cell tells the
  reader that the universal angulars are simply not true. That contradicts its own square, and 0019 ⟦p1⟧ s11 (*nunquam simul verae
  esse possunt*, "can never be true together").
- Fix (for the adjudicator): either "not be true [together]" with the crux pointing to the sibling cell, or a `[cj: *sit*; read
  *simul*]` if E12/E13 allows it. As printed, the English cell asserts something the text denies.

### F3. 0021 ⟦p1⟧ ⟦s11⟧, col 0353D (migne, already logged, "not fired, crux only", confidence medium)
- Latin: *… necesse est ut ejus quae ait est albus homo negatio sit ea quae dicit non est albus homo; sed posita est quidem prius
  negatio quae dicit non est albus homo ejus affirmationis esse quae dicit est albus homo.*
- English: rendered as printed.
- Why: as printed, the "it is necessary that…" clause restates the clause it is set against ("was laid down before"), which is a
  tautology, and the *sed … prius* contrast then has nothing to contrast. s12 (`[cj:]` already fired) and s13 (*est albus homo, et non
  est homo albus*) show that the argument needs the transposed *non est homo albus* here as well, at least in the *negatio sit ea quae
  dicit* clause. I agree with the crux's doubt and would go one step further: in the third occurrence the contrast with *posita est
  quidem prius* is what fails, so the case for the s12 treatment is as strong as at s12 itself.
- Fix: extend the s12 `[cj:]` to s11's *negatio sit ea quae dicit non est albus homo*, or leave the crux as it stands. This is the
  adjudicator's call.

### F4. 0014 ⟦p1⟧ ⟦s19⟧, col 0333B (migne, already logged, confidence low)
- *Syllogismus aut hujusmodi est* gives "Or the syllogism is of this sort". The sense is *autem*. The English makes it read as an
  alternative syllogism. The crux keeps it literal because it "asserts nothing false". I concur, so no change.

### F5. 0016 ⟦p4⟧ ⟦s8⟧, col 0340D (migne, already logged, confidence low)
- In the re-quotation, *non tantum jam semper veram vel falsam* gives "not only already always true or false". The lemma (⟦p3⟧ s3) has
  *non tamen jam veram vel falsam*. *tantum* is probably a misprint of *tamen*. Rendered as printed, crux only. I concur.

### F6. 0013 ⟦p4⟧ ⟦s20⟧ (col 0331A) and 0014 ⟦p9⟧ ⟦s5⟧ (col 0334D) (register, already logged, rendering defended, confidence low)
- *potest non evenire / potest non fieri* gives "can not come about". The cruces defend this as "the possibility of failing". At
  0014 ⟦p9⟧ s5, though, the English sets the two senses side by side: "it can not come about; if it can not come about, it cannot be
  definitely truly foretold". A reader who meets "can not" and "cannot" a few words apart will take them as the same word. Then the
  sense flips from "may fail" to "is impossible", which is the polarity class.
- Fix (optional): "it can fail to come about" / "it is possible that it not come about", at least at 0014 ⟦p9⟧ s5.

## Clean chunks (read in full, no finding)
**0012, 0015, 0017, 0019, 0020, 0022, 0023.** The chunks with findings (0013, 0014, 0016, 0018, 0021) are otherwise clean. All tables and
examples match their Latin cells exactly:
- 0017 ⟦p4⟧ and ⟦p6⟧
- 0018 ⟦p2⟧–⟦p4⟧, ⟦p6⟧/⟦p9⟧ and ⟦p11⟧/⟦p14⟧
- 0019 ⟦p2⟧ lemma and ⟦p3⟧ s6
- 0019 ⟦p8⟧, where the direction of "follows" is correct: the nominative follows the accusative
- 0020 ⟦p2⟧–⟦p7⟧, ⟦p9⟧–⟦p10⟧ and ⟦p13⟧–⟦p15⟧
- 0021 ⟦p3⟧/⟦p6⟧

Infinite names are hyphenated wherever the Latin has an infinite name ("not-man", "not-just", "not-wise", "not-animal",
"not-stone"). Where *non* is the negation, the English uses a plain "not". No *hoc/id esse A quod B* tier inversion occurs in the
range.

## Rejected candidates
- **0015 ⟦p3⟧ s7 and ⟦p4⟧ s13–14, *alterum vero minime* "the one not at all".** I first read *minime* as a frequency word ("least") and
  Boethius's gloss as swapped. I withdrew this. Aristotle's θάτερον δὲ μή means "and the one [i.e. the usual one] not [happen]", and
  Boethius's *scilicet ut canescat* is consistent with it. "Not at all" is strong for the ellipsis, but it carries the sense. (The
  cruces log the same reading.)
- **0012 ⟦p2⟧ s6 *ut non sit simplex*.** Already `[cj:]` in the English.
- **0014 ⟦p1⟧ s18 *emaque*.** Already `[sic:]`.
- **0018 ⟦p1⟧ s28 *finitimis*.** Already `[cj:]`.
- **0019 ⟦p1⟧ s11 *definitae*.** Already `[cj:]`.
- **0021 s12.** Already `[cj:]`.
- **0013 ⟦p2⟧ s4.** The run-on mirrors the plate's punctuation.
- **0013 ⟦p5⟧ s3 "both will not be at once".** Literal, and the scope holds.
- **0014 ⟦p11⟧ s1 "four differences" with three alternatives listed.** "Both true / both false" counts as two. This is the Latin's own wording.
- **0015 ⟦p1⟧ s7 *non … neque … neque*.** Pleonastic in the Latin. "It will not be needful, neither… nor" carries it.
- **0016 ⟦p4⟧ s9 *sed deest definite* with *definite* inside the paraphrase.** Mirrors the Latin.
- **0016 ⟦p4⟧ s17 *minime sunt* "are not at all".** Correct here ("by no means").
- **0017 infinite verb "not runs" without a hyphen.** Consistent across the whole work (0005, 0017, 0020), so this is a convention and not
  an error at one site.
- **0017 ⟦p5⟧ s5 "that, that".** The anticipatory *illud*.
- **0019 ⟦p4⟧ s1 and ⟦p5⟧ s6.** *non currit omnis homo* and *omnis homo non currit* both become "every man does not run". These are two
  Latin placements and one English. Both are predicate negations here, so the sense is unaffected. Not filed.
- **0019 ⟦p5⟧ s12 *currit non omnis homo* "not every man runs".** The word order changes, but *non* stays before *omnis*, which is the
  point at issue.
- **0020 ⟦p10⟧ s8 example switches to *animal*.** The Latin's own.
- **0020 ⟦p12⟧ s11 *tulit* "taken away".** Defensible.
- **0022 ⟦p2⟧ s12 *ducat* "reckon".** Probably *dicat*. Harmless.
- **0022 ⟦p4⟧ s19 *ad causam* "to the cause".** Opaque in the Latin too.
- **0023 ⟦p3⟧ s5 *est non idem est*.** Garbled Latin, mirrored literally.

## Negation table (per chunk; the script counts non, nec, neque, nisi, haud, nunquam, nullus- forms, nihil, nemo, ne, nescio/nolo, neuter, minime on the Latin side and not, no, nor, neither, nothing, none, never, cannot, unless, n't on the English side)

| chunk | Latin | English | mismatches (sentence: explanation) |
|---|---|---|---|
| 0012 | 50 | 51 | ⟦p12⟧ s2 +1: *incontextas* "not interwoven" (a lexical negative) |
| 0013 | 59 | 60 | ⟦p4⟧ s6 +1: *nondum* (not in the regex) "not yet" |
| 0014 | 108 | 107 | ⟦p1⟧ s9: *nihilque* not matched, so the true count is 3 = 3. ⟦p2⟧ s1 −1: *Nihil … neque est, neque fit*, where the first *neque* is absorbed into "Nothing … is, nor" (logged). ⟦p7⟧ s1 −1: *ne forte* "lest perhaps" |
| 0015 | 97 | 97 | ⟦p2⟧ s14: *nihilque* not matched. ⟦p2⟧ s19: *ne* "lest" (the two offset) |
| 0016 | 119 | 119 | none |
| 0017 | 50 | 51 | ⟦p3⟧ s5 +1: *ignoratur* "is not known" |
| 0018 | 97 | 96 | ⟦p10⟧ s1 −1: *nisi* "except" |
| 0019 | 144 | 144 | ⟦p3⟧ s7: *nullam* not matched. ⟦p4⟧ s8: *nisi* "except" (the two offset) |
| 0020 | 102 | 102 | none |
| 0021 | 28 | 28 | none |
| 0022 | 48 | 49 | ⟦p2⟧ s8 +1: *nequeat* not matched, "cannot" |
| 0023 | 25 | 23 | ⟦p1⟧ s26 −2: *Nec non* "And also", a correct affirmative idiom |

Every mismatch is accounted for. None is a dropped or added negation.
