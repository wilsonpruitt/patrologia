# 7769 Boethius, *In Categorias Aristotelis*: blind read R-C, chunks 0029–0044 (cols 247A–294C)

Reader R-C, 2026-12-20. Brief: `data/briefs/7769-BLIND-READ-BRIEF.md`. Method: every chunk was read sentence by sentence,
Latin twin against English, aligned by ⟦p⟧/⟦s⟧ (a scratch pairing script interleaved the two and counted negation particles
per sentence: `/private/tmp/claude-501/s/449005677541/scratchpad/blind-7769-C/`). All 16 chunks, 919 sentence pairs.
**Sections 1–4 were written BEFORE `RUN.md` and `cruces.md` were opened.** Sections 5–6 were written after.

Classes: **neg** (our negation dropped, added or re-scoped) · **err** (our sense error) · **migne** (printed Latin
defective, reported, not fixed) · **register**.

## 1. Findings

| # | chunk ⟦p s⟧ col | Latin | English (as it stands) | class | proposed fix | conf. |
|---|---|---|---|---|---|---|
| C1 | 0031 ⟦p1 s34⟧ 0254D | *in quibus vel posito nomine non secundum nomen quae sunt, qualia denominative dicuntur, vel cum ipsis qualitatibus nomen positum non sit, neutra ipsorum praedicatio denominative fit* | "in which either, when the name has been posited, **those which are not according to the name are said denominatively** of what quality, or ..." | **neg** (scope) | The English attaches *non* to *secundum nomen ... sunt* and so asserts that these things **are** said denominatively, which contradicts the same sentence's conclusion (*neutra ... denominative fit*) and the virtue case in ⟦s23⟧–⟦s26⟧. The *non* governs *dicuntur*: "in which either, when the name has been posited, the things which are of what quality are not said denominatively according to the name, or ..." | med |
| C2 | 0043 ⟦p4 s3⟧ 0290C | *quod commutatur non omnino neque generatur, neque corrumpitur* | "what is commuted is **not altogether** either generated or corrupted" | **neg / register** (*non omnino* ruling) | By the sense of the site this means **"not at all"**. The argument is that commutation happens *with none of the other motions involved*: the lemma just before reads *nulla aliarum motionum communicante* (⟦p3 s2⟧), and the example of the man browned by the sun is "yet he has not been generated or corrupted". "Not altogether" concedes partial generation, which is the very thing being denied. Fix: "is not at all either generated or corrupted". | med |
| C3 | 0029 ⟦p4 s4⟧ 0247C | *in os omnis sanguis egreditur, et velut delictum **lecturus** effunditur* | "as if **about to read** the offence is poured out" | **migne** (or TEI) candidate | *lecturus* makes no sense here. The sense wants ***tecturus***, "as if about to cover the fault": the blood rushes to the face in shame. This is a t/l letter swap. Render as printed and file a crux, or `[cj:]` if the plate prints *lecturus*. Plate check owed. | med |
| C4 | 0029 ⟦p4 s7⟧ 0247C | *verisimile est eodem infectum **calore** procreari* | "begotten dyed with the same **heat**" | **migne** (or TEI) candidate | The whole passage is about colour (blushing, pallor, the colour one is born with): *infectum* "dyed", ⟦s8⟧ *pallor*, ⟦p5⟧ *similem colorem*. The likely reading is ***colore***, "dyed with the same colour". *calore/colore* is a single-vowel swap. Plate check owed. | med |
| C5 | 0035 ⟦p2 s2⟧ 0264D | *quatuor modis opponi, aut ut contraria, aut **ut aliquid**, aut ut habitum ...* | "or **as something**" | **migne** candidate; it fits the `[cj:]` class "a paraphrase that misnames its own immediately preceding lemma" | The lemma immediately above (⟦p1 s2⟧) prints *aut ut **ad** aliquid*. *ad* has dropped out, and the English "as something" names no kind of opposition. `[cj: *ut aliquid*; read *ut ad aliquid*, "as towards something"]`. | med |
| C6 | 0042 ⟦p4 s1⟧ 0287D–0288A | *tamen quia in his alia res alii causa atque principium est, hoc erat quod una prior esse videretur, **ea quidem cujus causa erat*** | "that one, namely, **of which it was the cause**" | **err / migne** | The English makes the **effect** the prior thing, which reverses 0041 ⟦p9 s2⟧ and ⟦p10 s12⟧ (*id quod alterius ... causa est, prius natura dicitur*: the cause is prior). Two possibilities. (a) *cujus causa erat* can be construed "that one whose [part] the cause was", meaning the one that was the cause; then the English should read "that one, namely, which was the cause". (b) The Latin strictly says "the effect"; then it is an author or plate slip and should be rendered literally with a crux. Either way the present English quietly states the reversed doctrine with no flag. | low–med |
| C7 | 0036 ⟦p1 s12⟧ 0267C | *omnis enim numerus aut par aut impar est, nec est quod **propterea** numero inesse possit* | "nor is there anything which **on that account** could be in number" | **migne** (or TEI) candidate | The sense wants ***praeterea*** (or *praeter ea*), "nor is there anything **besides** that could be in number", that is, no third thing. *propterea* construes only loosely. Crux, plate check. | low–med |
| C8 | 0031 ⟦p1 s23⟧ 0254A–B | *nam cum virtus qualitas sit ..., **ergo** quicunque virtute participat, non secundum eam denominative dicitur* | "for although virtue is a quality ..., **yet** whoever participates ..." | **err** (connective) | *ergo* is printed, and "yet" turns the inference into a concession to make the sentence run smoothly. Render "then" / "therefore", and if the result reads oddly, let it. | low |
| C9 | 0032 ⟦p2 s22⟧ 0257D | *aliquas qualitates quibus **indubitate** comparatio inveniri **non** possit* | "in which comparison **cannot undoubtedly** be found" | **neg** (adverb scope) | The English puts the adverb under the negation, so it reads "cannot be found with certainty", a weaker claim. The figures of ⟦p3⟧–⟦p5⟧ admit no comparison at all. Fix: "in which comparison undoubtedly cannot be found". | low–med |
| C10 | 0038 ⟦p5 s4⟧ 0276C (lemma) | *Semper enim bene mobilior ad virtutem fiet, **vel** quodcunque crementum sumpserit a principio* | "**or** whatever growth he has taken from the beginning" | **err** | Here *vel* means "even". The previous sentence uses *vel modicum* and the English renders it "even a little". The "or" turns the concession ("having taken even any growth whatever") into an alternative. Fix: "if he has taken even any growth whatever from the beginning". | low–med |
| C11 | 0035 ⟦p6 s15⟧ 0266C | *ut bonum contrarium esse dicatur oppositi sui **non boni*** | "so that good is said to be the contrary of its opposite, **not the good of it**" | **err** (smoothing) | The genitive *non boni* does not give "not the good of it", which would need *non bonum*. It reads either as apposition, "of its opposite, the not-good", or as a corruption. The English supplies the intended sense without a flag. Render literally ("of its opposite, of the not-good") and crux it, or `[cj:]` *boni* → *bonum*. | low |
| C12 | 0043 ⟦p6 s3⟧ 0290D | *dividantur quatuor latera **a c**, a b, b d, **a c*** | as printed | **migne** (figure letters) | *a c* appears twice and *c d* not at all: four sides of square *a b c d* cannot be listed this way. Report only, crux. Check against the plate and figure f05. | low |

## 2. Verdicts on every `[cj:]` in the range

| chunk ⟦p s⟧ | conjecture | verdict |
|---|---|---|
| 0029 ⟦p4 s5⟧ | *innaturali* → *naturali* | **Agree, the printed Latin fails.** "if from an unnatural passion, the face is suffused with natural redness" contradicts the argument (natural colour arises from a *natural* version of the same passion: ⟦s3⟧, ⟦s7⟧ *naturalis passio*, lemma ⟦p5 s2⟧ *secundum naturalem passionem*). I also checked *in naturali* as a word-division reading: *ex in naturali* does not construe. |
| 0031 ⟦p5 s2⟧ | *qualitas* → *quantitas* | **Agree.** "justice is a quality because it is neither quality, nor ..." contradicts itself, and the lemma it paraphrases (⟦p4 s3⟧) reads *nec quantitas, nec ad aliquid, nec ubi*. This is the misnamed-lemma class. |
| 0036 ⟦p1 s16⟧ | *quin* → *ut* | **Agree.** *fieri non posse quin illic medietas ulla sit* ("cannot be but that a middle is there") is a doubled negative against the work's own argument: ⟦s10⟧ *nulla inter ea medietas clauditur*, ⟦s12⟧. |
| 0036 ⟦p1 s24⟧ | *negotiatione* → *negatione* | **Agree.** "defined it by the negotiation of each contrary" is nonsense, and Aristotle's own wording two sentences on (⟦s26⟧) is *utriusque vero negatione diffinitur* (see also ⟦s35⟧). |
| 0039 ⟦p2 s4⟧ (lemma) | *ullam* → *nullam* | **Agree.** "of those said according to any complexion, nothing is true or false" contradicts the same sentence's *porro ... sine complexione dicuntur* and the whole commentary (⟦p3 s9⟧–⟦s15⟧: truth and falsity exist only *secundum complexionem*). |
| 0043 ⟦p4 s3⟧ | *nulla* → *ulla* | **Agree.** *sed nec loci translatio nulla est* is a doubled negative asserting a transference that the same sentence denies (*uno eodemque loco consistens*). |

All six stand. I propose one new `[cj:]` (C5, and possibly C11).

## 3. Clean chunks

Read in full and found clean (no finding above; the small rejected items are in section 4):
**0030, 0033, 0034, 0037, 0039** (apart from the agreed `[cj:]`), **0040, 0041, 0044.**
Chunks with findings: 0029 (C3, C4), 0031 (C1, C8), 0032 (C9), 0035 (C5, C11), 0036 (C7), 0038 (C10), 0042 (C6), 0043 (C2, C12).

## 4. Rejected candidates (with reasons)

- 0029 ⟦p9 s3⟧ *mox innascendo* "by being born at once": it means "from birth" and the English is loose but not wrong. Not a finding.
- 0030 ⟦p1 s3⟧: the anchor `[0251A]` sits two words away from its Latin position (after "in some other way" instead of before *pulchrior*). It is a marker, not sense; flagged for the anchor checker only.
- 0032 ⟦p3 s1⟧ (lemma) *quadrangulus* rendered "the quadrangular" beside "the triangle": a trivial inconsistency.
- 0033 ⟦p1 s9⟧ *Non igitur grammatica Aristarchi, ut ad aliquid dicitur* "Not, therefore, is grammar of Aristarchus, as it is said towards something": awkward, but literal. Rejected.
- 0034 ⟦p3 s11⟧: `[0264A]` appears before `[0263B]`–`[0263D]`. The column order is odd but identical in both columns, so the cause is in the source, not the English.
- 0035 ⟦p6 s14⟧ *ea quae **similiter** ad aliquid opponuntur*: one would expect *secundum ad aliquid*, but *similiter* construes. Rejected.
- 0035 ⟦p7 s2⟧ (lemma) *Quorum vero non necessarium est alterum inesse, horum aliquid est medium omnino, ut languor et sanitas ...*: the example looks attached to the wrong class, but this is Aristotle's own order (both general claims first, then examples of the first class). Not a doubling.
- 0036 ⟦p5 s8⟧ *nullum **creaverit*** beside ⟦p7 s3⟧ *non creverint*: "produce teeth" construes. Rejected.
- 0036 ⟦p8 s2⟧ (lemma) *caecum **vere** esse* "truly": the expected word is *vero*, but *vere* construes and the English is literal.
- 0037 ⟦p7 s3⟧: the affirmation example is printed after the definition of negation. This is Boethius's order, and the English follows it.
- 0037 ⟦p7 s26⟧ 0272D *primae ad secundam atque tertiam ... cum prima a secunda distaret*: the counting argument wants the *third* thing's distance from the first and second. This looks like the author's slip; the English is literal. Noted as a weak Migne candidate, not a finding.
- 0040 ⟦p5 s8⟧ *non esse poterit aegritudo* "will not be able to be": it could mean "can be absent", but ⟦s8⟧ *duo contraria ... esse non possunt* supports the English.
- 0041 ⟦p8 s1⟧ *ut sol, luna prior est* (nominative *luna*): the English takes the natural sense, and the Latin construes loosely.
- 0041 ⟦p10 s16⟧ *secundum tempus, scilicet secundum id quod non convertitur*: *scilicet* makes mode 2 look like a gloss of mode 1, but it is printed so and the English is literal.
- 0043 ⟦p3 s1⟧ and ⟦p4 s1⟧ *ne forte* "lest perhaps", after *quaestionem* / *dubitatio*, where English idiom would say "whether perhaps". Literal and readable. Register only, not proposed.
- *non omnino* sites in range: besides C2 there is 0043 ⟦p6 s8⟧ *ut non omnino a superioribus separaretur* "not altogether separated". **That one stands**: in the counterfactual, "not wholly separate" fits. Every *omnino non* / *non ... omnino* site (0036 p7s3; 0039 p5s7, s10, s13, s16; 0040 p1s5, s6, s7, p5s4; 0043 p11s3) is rendered "not at all" / "no ... at all" correctly.

## 5. Negation table (Latin / English, counted per chunk, then each mismatch explained)

The counts come from an automatic tally (Latin *non nec neque nisi haud nunquam null- nihil nemo ne nesci- nol- nequaquam minime neutr-*; English *not no nor neither never none nothing nobody unless cannot*). Every mismatching sentence was then read.

| chunk | LA | EN | mismatches explained |
|---|---|---|---|
| 0029 | 36 | 37 | p6s1, p6s3 *nondum* (not tallied) = "not yet"; p10s25 *ne* = "lest" |
| 0030 | 25 | 25 | — |
| 0031 | 72 | 72 | p1s9/s12/s14 *nondum*; p3s14 *neque* = "or" under "no one"; p4s3, p5s2 *nisi* = "except" |
| 0032 | 82 | 78 | p2s4 *nec non* = "and indeed also" (correct); p8s2 *nisi* = "except"; p9s1 *ne* = "lest"; others *nisi* = "unless" balanced |
| 0033 | 39 | 37 | p3s2 *nisi* = "except"; p7s2 *nisi* = "except" |
| 0034 | 25 | 23 | p6s5, p6s11 *ne* = "lest" |
| 0035 | 43 | 43 | — |
| 0036 | 84 | 82 | p1s26 *ne* = "lest"; p5s2 *neque/nec* = "either/or" under "no one"; p5s6, p5s8 *nondum* |
| 0037 | 53 | 52 | p6s1 *Non ... neque* = "neither" (one English word for the pair) |
| 0038 | 66 | 69 | p3s2, p4s4, p4s13 *nondum* |
| 0039 | 90 | 83 | p2s2–s4, p3s5/s9/s13 *neque ... neque* = "either ... or" after a governing negative; p4s5, p5s11, p5s15 *nondum*; **p2s4 the `[cj: ullam → nullam]`** |
| 0040 | 70 | 68 | p8s2 *nequitia* (a noun, matched by the tally); p9s7 *nisi* = "save" |
| 0041 | 28 | 29 | p4s6 *nondum* |
| 0042 | 52 | 47 | p1s1 *neutrum neque ... neque* = "neither ... either ... or"; p2s13, p4s2, p8s22 *neutra neutri* = "neither ... the other" |
| 0043 | 47 | 41 | p2s4, p3s1, p4s1 *ne* = "lest"; p2s12 *nisi* = "save"; p4s3 *non omnino neque ... neque ... nec ... nec ... nulla* (see C2 and the `[cj:]`) |
| 0044 | 8 | 5 | p1s9 *nisi* = "than"; p2s4, p2s6 *nec non* / *Necnon* = "moreover" (correct) |

No mismatch hides a dropped or added negation, except where the scope moves (C1, C9) and at C2 (the *non omnino* value). Those three are listed as findings.

---

*Sections 5 and 6 were written AFTER opening `translate/boethius-c13/RUN.md` ("Owed to later stints" → "For the blind read") and `cruces.md`.*

## 5. Verdicts on the RUN.md "For the blind read" items in range 0029–0044

The items *Habitus namque dispositio*, *minus … obscurius*, *secundum qualitatis*, *Pugilis* and *similes* angles fall in 0027–0028 (R-B's range); I give no verdict on them.

| item | verdict |
|---|---|
| 0029 ⟦p4⟧⟦s5⟧ *innaturali* POLARITY cj | **stands** (agree that the printed text fails; see §2) |
| 0029 ⟦p4⟧⟦s4⟧ *lecturus*/*tecturus* (press variant) | **fix: follow w2 *tecturus*** (my C3, found blind). *lecturus* is a word, but "as if about to read the offence" makes no sense; E11's test ought to be sense, not grammar alone. If the orchestrator keeps the base reading, the literal English stands with its crux. |
| 0031 ⟦p5⟧⟦s2⟧ 256B cj *qualitas* → *quantitas* | **stands** (agree) |
| 0031 ⟦p1⟧⟦s36⟧ `[sic: *quaerunque*]` | **stands** |
| 0031 ⟦p1⟧⟦s21⟧ *omnia … non praedicari* (polarity-adjacent) | **stands**: "all ... are not truly predicated" keeps the Latin's scope, and the context (*ut in his qualitatibus quibus nomen proprium non est*) restricts it. |
| 0031 ⟦p4⟧⟦s3⟧ *nec omnino* "at all" | **stands** |
| 0029 ⟦p4⟧⟦s7⟧ *calore*/*colore*? | **Migne/author: crux stands**; *colore* is much the better sense (my C4, found blind). A `[cj:]` is defensible, since "dyed with the same heat" misleads, but it construes. |
| 0030 ⟦p3⟧⟦s19⟧ *incitator* | **stands**: it construes as an appositive to the subject. |
| 0031 ⟦p1⟧⟦s14⟧ *pugilis* | **stands**: "not yet of a boxer", literal. |
| 0029 ⟦p2⟧ fragments | **stand** (⟦s1⟧ and ⟦s4⟧ are rendered as the fragments they are) |
| 0032 ⟦p2⟧⟦s14⟧ *compositionis*/*comparationis*? | **Migne: crux stands.** The paragraph's term is *comparatio* (⟦s5⟧, ⟦s19⟧), but *compositionis* construes. |
| 0032 ⟦p4⟧⟦s10⟧ *neque omnino* | **stands** ("neither is it at all a circle"; total) |
| *quam quatuor lineae* (0032 ⟦p4⟧⟦s6⟧) | **stands with its crux**. "whose" gives the sense of the printed *quam*. |
| *qui circuli circulus* (0032 ⟦p4⟧⟦s9⟧) | **stands** |
| 0034 ⟦p2⟧⟦s1⟧, ⟦p3⟧⟦s12⟧ fragments | **stand** |
| 264B *de motu* (0034 ⟦p6⟧⟦s1⟧) | **stands** ("and about motion, and about the equivocation of having"; the printed comma before *habendi* is not carried into the English, which is acceptable) |
| 0036 ⟦p1⟧⟦s16⟧ 267D *quin* POLARITY cj | **stands** (agree) |
| 0036 ⟦s24⟧ *negotiatione* cj | **stands** (agree) |
| 0036 ⟦s23⟧ *interest* | **stands** ("as there is between") |
| 268D `[d: and many]` | **stands** |
| 0036 ⟦s12⟧ *interea*/*propterea* | **Migne: crux stands for both, but the English should be reconsidered.** For *propterea* (my C7, found blind), the sense wants *praeterea*. For *interea* "meanwhile" (I missed this blind and caught it from this list), the sense is clearly *inter ea* "between them": "no middle which could be **between them** in the subject substance". This is the word-division class (style 7a⁗-b). *interea* construes only formally. I recommend `[cj:]` on *interea*; *propterea* is crux only. |
| 0036 ⟦s10⟧ *interesse* | **stands** |
| 264C *aut ut aliquid* | **fix: `[cj:]`** (my C5, found blind). It names no kind of opposition, against its own lemma two lines above: the cj class "paraphrase that misnames its own immediately preceding lemma". Crux-only is the weaker choice. |
| 266B *similiter* | **stands** (crux only; construes) |
| 0036 ⟦s30⟧ elliptical list | **stands** |
| *creaverit*/*creverint* | **stands** |
| *omnino non creverint* | **stands** ("not at all") |
| 0039 ⟦p2⟧⟦s4⟧ 277D POLARITY cj | **stands** (agree) |
| 0037 ⟦p10⟧⟦s1⟧ | **stands** (awkward, literal) |
| 0037 ⟦p7⟧⟦s26⟧ | **Migne/author: crux stands.** The counting argument wants the third thing's distance to the first and second; English literal. |
| 0037 ⟦p7⟧⟦s3⟧ | **stands** (Boethius's order) |
| 0037 ⟦p2⟧⟦s2⟧ | **stands** |
| 0038 ⟦p3⟧⟦s3⟧ (lemma without *aliquando*) | **stands** as printed (lemmata are not corrected toward the Greek); crux. |
| 0038 ⟦p4⟧⟦s13⟧, ⟦p4⟧⟦s17⟧ | **stand** |
| 0039 ⟦p1⟧⟦s8⟧ *comatur* | **stands** |
| 0039 ⟦p5⟧⟦s5⟧, ⟦p5⟧⟦s14⟧ | **stand** |
| 273B w2 *nullo* | **stands**: the base *ullo* is rendered correctly ("nor ... in any other way"). |
| 0042 ⟦p2⟧⟦s9⟧ Aeneas/Ascanius double negative | **stands**: ⟦s9⟧ "we do not say that Aeneas was not the cause ..., but that the father was not ..." agrees with ⟦s11⟧. |
| 282D *vere*/*vero* | **stands**. No *vere* stands at 282D in 0040; the site is 0036 ⟦p8⟧⟦s2⟧ (270B), where *vere* is in all copies and "truly" is literal. |
| 0041 ⟦p10⟧⟦s16⟧ *scilicet* | **stands** |
| 0040 ⟦p1⟧⟦s15⟧, 0041 ⟦p10⟧⟦s17⟧, 0042 ⟦p8⟧⟦s2⟧ fragments | **stand** |
| 0040 ⟦p5⟧⟦s1⟧ | **stands** |
| 0041 ⟦p4⟧⟦s2⟧ | **stands** (the logic of the prior is correct as printed) |
| 0043 ⟦p4⟧⟦s3⟧ 290C POLARITY cj | **stands** (agree) |
| 0043 "not altogether" ⟦p4⟧⟦s3⟧ | **fix: wording** (my C2, found blind; see the note in §6). |
| 0043 "not altogether" ⟦p6⟧⟦s8⟧ | **stands** |
| 0043 ⟦p6⟧⟦s3⟧ *a c* twice | **Migne: crux stands** (my C12, found blind) |
| 0043 ⟦p2⟧⟦s11⟧ *intus in longitudinem* | **stands** (crux) |
| 0043 ⟦p6⟧⟦s4⟧ | **stands** |
| 0043 ⟦p4⟧⟦s2⟧ *dubium non est nihil* | **stands** ("there is no doubt that this species differs in nothing": correct) |
| f05 *aun*, *Gn*/*Cn* | **stands**. I did not read the plate; marker untouched. |
| 0044 ⟦p2⟧⟦s8⟧ *alios* | **stands** |

## 6. My findings against `cruces.md`

| # | status |
|---|---|
| C1 0031 ⟦p1⟧⟦s34⟧ scope of *non secundum nomen* | **NEW**. The negation inventory counts the *non*; no crux records its scope. |
| C2 0043 ⟦p4⟧⟦s3⟧ *non omnino* | **Already logged**, ruled "not altogether" because "the sentence answers a NECESSITY ... which one counter-case refutes". **Reader dissents on the English, not the reasoning.** If the sense is "not in every case", then "not altogether" is the wrong English for it too, because it reads as degree ("not entirely generated"). Propose "**not in every case** either generated or corrupted". If the orchestrator reads the site as total, "not at all". |
| C3 *lecturus* | **Already logged** (press variant; w2 *tecturus*). Verdict in §5. |
| C4 *calore* | **Already logged** (crux only) |
| C5 *aut ut aliquid* | **Already logged** (crux only). Reader recommends `[cj:]`. |
| C6 0042 ⟦p4⟧⟦s1⟧ *ea quidem cujus causa erat* | **NEW**. The English names the effect as prior. |
| C7 *propterea* | **Already logged** (crux only). C13 *interea*, also logged, is recommended for `[cj:]` (§5). |
| C8 0031 ⟦p1⟧⟦s23⟧ *ergo* → "yet" | **NEW** |
| C9 0032 ⟦p2⟧⟦s22⟧ *indubitate ... non possit* | **NEW** |
| C10 0038 ⟦p5⟧⟦s4⟧ *vel quodcunque* | **Already logged** ("or whatever ..., as printed"). **Reader dissents**: *vel* = "even" is the literal sense here (the crux itself renders ⟦s3⟧ *vel modicum* "even a little"), so "or" is not "as printed". |
| C11 0035 ⟦p6⟧⟦s15⟧ *non boni* | **Already logged** (genitive noted); the English smoothing stands unflagged. Minor. |
| C12 *a c* twice | **Already logged** |

**Count:** 12 blind findings. Plus C13 (*interea*), which I missed blind and only noticed from the RUN list; it is logged in cruces and not counted as blind. By class: **neg 3** (C1, C2, C9) · **err 4** (C6, C8, C10, C11; C6 is also a Migne/author candidate) · **migne 5** (C3, C4, C5, C7, C12) · **register 0**, apart from the trivial rejects in §4. **New: 4** (C1, C6, C8, C9). **Logged, but the reader dissents on the English or the marker: 3** (C2, C5, C10). Of the 6 `[cj:]` in range, I agree with all 6.
