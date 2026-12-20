# 7769 Boethius, *In Categorias* — blind read R-B (chunks 0015–0028, cols 204D–247A), 2026-12-20

Reader R-B. Read every sentence of `src/english/7769/0015–0028.md` against `src/latin/7769/0015–0028.md`.
Findings below were written BEFORE opening `translate/boethius-c13/RUN.md` or `src/english/7769/cruces.md`
(sections 1–5 are the blind result; section 6 and the "logged/new" column were added afterwards).
No chunk edited, no commits.

## 1. Findings

| # | Site | Latin (printed) | English (ours) | Class | Proposed fix | Conf. |
|---|---|---|---|---|---|---|
| B1 | 0023 ⟦p10⟧ ⟦s1⟧, 232C–D (lemma) | *Amplius sensus quidem simul cum **sensato** fit, simul enim et animal fit et sensus.* | "Further, sense indeed comes about together with **the sensed**" | **err** (word rendered as something it does not mean; reverses the argument) | *sensatum* here is the sense-endowed thing, the animal (the lemma's own next clause: *simul enim et animal fit et sensus*; Boethius's gloss 0024 ⟦p1⟧ ⟦s5–7⟧: sense is born *cum animalibus*). "The sensed" reads as the sense-object, which the very next sentence says is PRIOR to sense (*Sensile autem ante est*), so the English lemma contradicts itself. Read: "together with **the sentient** (the sense-endowed)". | high |
| B2 | 0024 ⟦p1⟧ ⟦s12⟧, 233A–B | *Universaliter enim si quae duae res sint simul, cum quaelibet res **una earum** prior sit, et **altera** prior erit* | "if any two things are together, when any one of them is prior, the other too will be prior" | **err** (construal; who-is-prior-to-what inverted) | *una earum* / *altera* are ablatives of comparison and *quaelibet res* is the subject: "when any thing whatever is prior to one of them, it will be prior to the other too". The English says one of two simultaneous things is prior — the opposite of "simultaneous" — and loses the elements → animal → sense inference the sentence exists to state. | high |
| B3 (downgraded after cruces, see §6) | 0018 ⟦p1⟧ ⟦s6⟧, 213A–B | *sed quaedam cum sint indefinita, **nec** quantitates et contraria videantur, haec rursus adjecit* | "but since certain things are indefinite, **and not quantities, and seem** to be contraries" | **neg** (scope moved) + possible **migne** | The printed *nec* governs *videantur* ("and seem neither quantities and contraries" / "nor seem…"); the English detaches it into a flat statement of fact ("and not quantities") and makes *videantur* positive. The sense the passage needs (0017 ⟦p2⟧ ⟦s3⟧ *imaginem quamdam quantitatis ostendunt … quae videntur esse contraria*; 0018 ⟦s13⟧ *dant imaginem contrarietatis*) is "seem both quantities and contraries", i.e. *et … et* for *nec … et*. Render the printed scope literally ("nor seem quantities and contraries") and log the crux; if the cruces already weigh *nec*/*et*, a `[cj:]` of class "negative printed against the work's own argument" is defensible. | med |
| B4 | 0026 ⟦p1⟧ ⟦s5⟧, 238C | *Subjiciendum **tamen** est illud quoque, quod **omnino verum est**, in diffinitionibus rem ipsam quae diffinitur sumi non oportere.* | "Yet that too must be subjoined, which is altogether true, that in definitions the very thing which is defined ought not to be taken." | **migne** (probable dropped *non*; a `non omnino` site) | The neighbours deny what this sentence asserts: ⟦s6⟧ *Multa enim sunt…* gives a reason why the definiendum sometimes MUST enter the definition, ⟦s7⟧ does exactly that (*Album est quod … color nigro contrarium*), ⟦s8⟧ says "thus we take the thing itself in its own definition", and files the rule among Aristotle's *verisimilia topicorum* (merely probable). *tamen* also wants a concession. Expected *quod **non** omnino verum est* — and by the sense, "**not altogether** true". English is faithful to the print; fix = crux, or `[cj: *omnino verum est*; read *non omnino verum est*, "not altogether true"]`. | med |
| B5 | 0018 ⟦p4⟧ ⟦s1⟧ and ⟦s5⟧, 215D–216B (lemma, twice) | *Proprium autem **maximae** quantitatis est…* / *Quare quantitatis **maximae** est proprium* | "a property of **the greatest quantity**" (twice) | **migne**/**err** (real word, misleading English — Pattern 18 shape) | The commentary's own paraphrase immediately before (0018 ⟦p3⟧ ⟦s8⟧ *ad maxime propria … regressus est*) and after (0019 ⟦p1⟧ ⟦s1⟧ *Quantitatis proprium apertissime designat*) shows the adverb: "most of all a property of quantity". "The greatest quantity" names a thing the argument never mentions. Fits the third `[cj:]` class (paraphrase contradicting its lemma). Proposed: `[cj: *maximae*; read *maxime*, "most of all"]` at both sites. | med–high |
| B6 | 0019 ⟦p6⟧ ⟦s25⟧, 219C | *quid esset hoc ipsum quod sunt aliorum dicuntur, jam diximus nunc quid sit; quod ait, vel quomodolibet aliter ad aliud, requirendum est.* | "…we have already said now what it is; what he says, or in any way…, must be inquired into." | **err** (punctuation-driven sense) | *nunc quid sit quod ait …* is the subject of *requirendum est* ("now what it is that he says, 'or in any way…', must be inquired into"); the English hangs "now what it is" on *jam diximus*, producing "already … now". Pattern 8 keeps the plate's point, but the words can still be construed: "…we have already said; now what it is, what he says, 'or …', must be inquired into." | med |
| B7 | 0021 ⟦p4⟧ ⟦s7⟧, 225D | *si ex remo sit denominatio, statim **reddit** ex more conversio* | "the conversion forthwith **renders** according to custom" | **err** (minor) / migne? | *reddit* without object; ⟦s3⟧ of the same paragraph has *mox **redit** consueta conversio*. Sense is "returns". Either *reddit* = *redit* (plate/TEI letter) or intransitive "comes back". English "renders" construes nothing. Fix: "returns" + crux noting *reddit*. | med |
| B8 | 0022 ⟦p4⟧ ⟦s1–2⟧, 228B (lemma) | *et in pluribus quidem verum est. **In aliquibus autem verum non est**: simul enim duplum est, et dimidium…* | "and in the most indeed it is true. But in some it is not true: for the double is together, and the half…" | **migne** (sense-contradicting neighbour, no English defect) | The *enim* examples prove simultaneity, so they support "true in most", not "not true in some"; the negative restriction belongs to the later lemma 0022 ⟦p6⟧ ⟦s1⟧ *Non autem in omnibus relativis verum videtur*. The intruding sentence makes "for" introduce the wrong claim. English faithful; crux only. (May be a genuine Boethian-tradition reading; plate check before any marker.) | low–med |
| B9 | 0020 ⟦p2⟧ ⟦s7⟧, 220B | *Omnis autem denominatio non est id quod est ea res de qua nominatur* | "But every denomination is not that which that thing is…" | **register** (negation scope in English) | English "every … is not" is naturally read "not every"; the Latin means none is. Prefer "But no denomination is that which…". | med |
| B10 | 0021 ⟦p4⟧ ⟦s10⟧, 225D | *quoniam prius ad avem **non** dicitur, quia avis ad alam non convertitur* | "since at first it is not said towards bird" | **migne?** (possible intrusive *non*) | The neighbours say the wing IS first said toward the bird (⟦s12–13⟧ *Prima namque praedicatio est ab ala. Dicimus enim alam avis*). Read as "not [fittingly] said" the printed text survives, so English stands; flag for the crux file only. | low |
| B11 | 0025 ⟦p3⟧ ⟦s2⟧, 237B | *ad quem quaternarius duplus est fieri; enim nullo modo potest* | "towards which the quaternary is double to come about; for in no way is it possible" | **migne**/our-file punctuation | *enim* cannot open a clause: the point belongs before *fieri* (*…duplus est; fieri enim nullo modo potest, ut…*). English bolts "to come about" onto the wrong clause. Fix: "…towards which the quaternary is double; for it can in no way come about that…" (+ note on the point). | med |
| B12 | 0027 ⟦p5⟧ ⟦s32⟧, 242C | *hoc tantum excepto, ut **non** eas vis aliqua major … impellat et destruat* | "this alone excepted, that some greater force … does not drive them and destroy them" | **register** | *excepto ut non* = "provided only that no greater force…"; the English makes the exception the non-driving. Prefer "this alone excepted: that no greater force of some change drive and destroy them". Negation kept; clarity only. | low–med |
| B13 | 0026 ⟦p1⟧ ⟦s2⟧, 238B | *manum foras exerat* | "should put a hand out of doors" | **register** | *foras* = out (from under the covering), not out of a building. "should put a hand out". | low |

### Minor / not worth a marker (recorded so they are not re-found)
- 0025 ⟦p2⟧ ⟦s2⟧ lemma *eorum quae sunt aliquid* (an *ad* is missing; cf. ⟦s1⟧ *quae sunt ad aliquid*); English "of those which are something" is literal. Harmless; crux note at most.
- 0028 ⟦p5⟧ ⟦s5⟧ *secundum qualitatis* (noun missing, = *qualitatem*); English "according to quality's" literal. Low.
- 0028 ⟦p3⟧ ⟦s11⟧ *Pugilis enim est qui…* (= *pugil*?); English "For of a boxer is he who…" carries the oddity. Low.
- 0017 ⟦p2⟧ ⟦s22⟧ *Herminius* rendered "Herminus" (the Greek commentator's correct name). Name normalisation, not a defect unless the glossary rules otherwise.
- 0018 ⟦p1⟧ ⟦s24⟧ the plate's comma run "*ut tres, duo, quatuor, lineam, superficiem, magnum parvumque, multa et pauca, … disjuncta sunt*" lets the English read as if three, two, four … are disjoined from quantity. Pattern 8 holds the comma; the reader can still misparse. A semicolon after *superficiem* would be ours, so leave; noted only.

## 2. `[cj:]` verdicts in range

| Site | Marker | Verdict |
|---|---|---|
| 0016 ⟦p3⟧ ⟦s13⟧, 210B | `[cj: *proprietas*; read *proprietates*]` | **Agree.** *viam inveniendi quantitatum proprietas ingreditur* makes "the property" enter the way of finding; *inveniendi* wants an accusative object and the subject is Aristotle (*solito more … ingreditur*, as everywhere else). Printed Latin does not construe to sense. |
| 0021 ⟦p3⟧ ⟦s1⟧, 225B (lemma) | `[cj: *nomen est positum*; read *non est nomen positum*]` | **Agree.** The lemma is the rule for fashioning names *where none exists* (⟦p2⟧ ⟦s20⟧ *si positum non sit*; ⟦s34⟧ *ars fingendi nomina sicubi desunt*; 0022 ⟦p2⟧ ⟦s5⟧ *sin autem non sit … fingere nomen*). Dropped negative against the work's own argument: ruled class. |
| 0028 ⟦p1⟧ ⟦s4⟧, 243B | `[cj: *immutabiliter*; read *mutabiliter*]` | **Agree.** *immutabiliter vel difficile immutabiliter* doubles the privative; the work's definition of habit is *non facile permutabilis* / *difficile mutabilis* (0019 ⟦p6⟧ ⟦s4⟧, 0027 ⟦p5⟧ ⟦s30–32⟧). Doubled negative against the argument: ruled class. |

## 3. `non omnino` sites in range (ruling: by the sense of each site)

| Site | Latin | English | Verdict |
|---|---|---|---|
| 0016 ⟦p1⟧ ⟦s12⟧ | *positionem vero non omnino accipies* (gloss on *non multum* = *penitus non*) | "not at all" | stands (Boethius glosses it as *penitus non*) |
| 0018 ⟦p2⟧ ⟦s1⟧ lemma | *nec … magis et minus omnino dicitur* | "nor … is more and less said at all" | stands |
| 0023 ⟦p3⟧ ⟦s13⟧ | *non omnino scientia consequitur* | "knowledge does not altogether follow" | stands (not necessarily: infants, lost arts — "not at all" would be false) |
| 0023 ⟦p7⟧ ⟦s4⟧ | *omnino animal non sit … omnino non fuerit* | "no animal at all … not at all anyone" | stands |
| 0025 ⟦p1⟧ ⟦s23⟧ | *non omnino ad aliquid sint* | "may not be altogether towards something" | stands (the first definition is wider: not all of them are) |
| 0025 ⟦p4⟧ ⟦s1⟧ lemma (×2) | *id non noverit omnino* / *neque … omnino novit* | "not … at all" / "neither … at all" | stands (Greek ὅλως) |
| 0027 ⟦p8⟧ lemma | *non omnino retinent habitum* | "do not altogether retain a habit" | stands (= not necessarily) |
| 0028 ⟦p1⟧ ⟦s10⟧ | *quidquid dispositio non omnino sit habitus* | "is not altogether habit" | stands (= not necessarily; ⟦s1–2⟧) |
| 0026 ⟦p1⟧ ⟦s5⟧ | *quod omnino verum est* | "which is altogether true" | see **B4**: probable dropped *non*; if restored, "not altogether" |

## 4. Negation count per chunk (Latin / English) and mismatches

Counted: *non, nec, neque, nisi, nunquam, nullus, nihil, nemo, ne, nondum, minime, nescio*, privatives where the argument
turns on them (*immoti, indefinita, inaequalis, incorporale, insalubris, impotentia, inscientia*). English counts the
renderings (not / no / none / nothing / never / neither / nor / unless / except / lest / by no means / not yet / un- / in-).

| Chunk | Latin | English | Mismatch explained |
|---|---|---|---|
| 0015 | 25 | 25 | — |
| 0016 | 56 | 56 | — |
| 0017 | 60 | 60 | — |
| 0018 | 58 | 58 | count equal; **scope** moved at ⟦p1⟧ ⟦s6⟧ (B3) |
| 0019 | 27 | 27 | — |
| 0020 | 53 | 53 | — |
| 0021 | 52 | 52 | ⟦p3⟧ `[cj:]` adds one negative in the gloss (marker, not prose) |
| 0022 | 49 | 49 | *quin* (⟦p1⟧ ⟦s2⟧) rendered by "deny that" — counted as matched |
| 0023 | 50 | 50 | — |
| 0024 | 41 | 41 | — |
| 0025 | 44 | 44 | *minime considerantibus* = "do not consider at all"; *nihilo planior* = "in nothing plainer" |
| 0026 | 22 | 22 | ⟦p1⟧ ⟦s5⟧ possible missing Latin *non* (B4) — not ours |
| 0027 | 37 | 37 | *ne distent … praevenit* (⟦p5⟧ ⟦s12⟧) = "forestalls their being distant": matched |
| 0028 | 47 | 47 | ⟦p1⟧ `[cj:]` gloss removes a privative (marker, not prose) |

(Counts are mine by sentence walk and approximate by ±2 in the long chunks; what matters is that every Latin negative
was located in the English, and none was found in the English without a Latin source.)

## 5. Clean chunks and rejected candidates

**Clean (no finding of any class):** 0015, 0016 (apart from agreeing its `[cj:]`), 0017, 0027 (one register nit B12 only),
0028 (apart from agreeing its `[cj:]`).
**Findings only of register / low class:** 0019 (B6), 0020 (B9), 0026 (B4 is Migne's; B13 register).
**Substantive findings:** 0018 (B3, B5), 0021 (B7, B10), 0022 (B8), 0023 (B1), 0024 (B2), 0025 (B11).

**Rejected candidates (with reason):**
- 0015 ⟦p1⟧ ⟦s9⟧ *quae cum conjuncta sint … punctum quidem partium lineae intelligitur communis terminus* — anacoluthon in Boethius; English literal; no polarity issue.
- 0015 ⟦p5⟧ ⟦s11⟧ *partium continentia* "contiguity" — acceptable working equivalent.
- 0016 ⟦p3⟧ ⟦s4⟧ list omits *locus* — the Latin omits it; not ours.
- 0017 ⟦p1⟧ ⟦s3⟧ *cum tamen sint eis multo plures* "in it" for plural *eis* — sense right.
- 0019 ⟦p4⟧ ⟦s4⟧ *quod non sicut quantitas … sic ad aliquid … non potest* — double negative structure in the Latin; English carries both; the sense survives (*non sicut … sic* = "unlike …"). Not a defect.
- 0019 ⟦p1⟧ ⟦s9⟧ *Simile … quemadmodum de quantitate non dicitur, ita nec … nisi de quantitate* — rendered literally; the anacoluthon is Boethius's.
- 0022 ⟦p3⟧ ⟦s16–17⟧ "the bird is less than the wing" / "the ship is greater than the oar" — checked: matches the Latin (*minus est avis ala*; *major est navis remo*) and the extension argument (wing wider than bird; ship wider than oar). Correct.
- 0024 ⟦p1⟧ ⟦s13⟧ *ipsum quoque sensum et scientiam non praecedere scibile atque sensibile* — acc.+inf. ambiguous; English takes *scibile/sensibile* as subject, which is Porphyry's thesis. Correct.
- 0028 ⟦p3⟧ ⟦s13–16⟧ salubrious = "impotency of suffering something" vs lemma "potency of suffering nothing" — Boethius reformulates consistently; English matches.
- 0020 ⟦p6⟧ ⟦s11⟧ *aeque uterque medietas* "each equally a half" — Latin says so (of the smaller terms); literal.
- 0023 ⟦p1⟧ ⟦s4⟧ Boethius's paraphrase of the lemma drops *prius* — Latin, not ours.

## 6. After the blind read: cruces.md check and RUN.md "For the blind read" verdicts

### 6a. My findings against `cruces.md`

| # | Status | Note |
|---|---|---|
| B1 *sensato* "the sensed" | **logged as a glossary choice; finding NEW** | Glossary row (*sensile; sensatum* → "the sensile; the sensed", 232C lemma) is the cause. At this site *sensatum* must be the sentient (animal); "the sensed" makes the lemma contradict its next sentence. Fix the glossary row for *sensatum* and the one site. |
| B2 *una earum … altera* | **NEW** | Not in cruces. |
| B3 *nec … videantur* | **logged** (cruces construes *nec* with *sint*: "and not quantities, and seem contraries") | On reflection that construal is grammatical (*nec quantitates [sint], et contraria videantur*) and fits 0017 ⟦p2⟧ ⟦s3⟧ *dicens non esse quantitates*. **Withdrawn as a defect: stands.** |
| B4 *omnino verum* | **logged** (polarity-adjacent, rendered literally) | New argument: *tamen* + ⟦s6⟧–⟦s8⟧ make a dropped *non* the economical reading ("not altogether true"). Recommend the orchestrator weigh a `[cj:]` (class: negative dropped against the work's own argument). |
| B5 *maximae* | **logged** (no marker; flagged for the orchestrator) | I recommend the `[cj: *maximae*; read *maxime*, "most of all"]`, since Boethius's paraphrase on either side contradicts the literal sense (ruled class 3). |
| B6 *jam diximus nunc quid sit* | **logged** (rendered as printed) | Fix stands: the words construe correctly without moving the plate's point. |
| B7 *reddit* | **logged** (crux only) | Agree crux only, but "renders" with no object should be "returns" or "comes back" (intransitive *reddere*), with the crux. |
| B8 *In aliquibus autem verum non est:* | **logged** | Agree: Migne's sequence, no English defect. |
| B9 *Omnis … denominatio non est* | **NEW** | register |
| B10 *prius ad avem non dicitur* | **NEW** | low; crux only |
| B11 *fieri; enim* | **logged** (Pattern 8 preserved) | I still recommend the English follow the construal and a note carry the point. |
| B12 *excepto, ut non* | **logged** ("polarity checked") | register only |
| B13 *foras* | **NEW** | register |
| minor: *aliquid* without *ad*, *secundum qualitatis*, *Pugilis*, *Herminius*, 0018 ⟦s24⟧ list | logged (all except *Herminius*, not checked) | — |

### 6b. RUN.md "Owed to later stints" → "For the blind read", items in 0015–0028

| Item | Verdict |
|---|---|
| 0016 ⟦p3⟧⟦s13⟧ *proprietas* cj | **stands** (agree the cj; §2) |
| 0016 ⟦p1⟧⟦s11⟧–⟦s12⟧ *non multum*/*non omnino* "not at all" | **stands** (Boethius glosses *penitus non*) |
| 0015 ⟦p1⟧⟦s9⟧ | **stands** (Boethius's anacoluthon) |
| 0015 ⟦p6⟧⟦s4⟧ (*sed et dictum est et non amplius sumi hoc*) | **stands** |
| 0016 ⟦p3⟧⟦s3⟧ | **stands** (anacoluthon, *quemadmodum … et dicitur*) |
| 0016 ⟦s25⟧ | **stands** |
| 0018 ⟦s6⟧ *nec … videantur* | **stands** (B3 withdrawn; the cruces' construal is grammatical and is the argument) |
| 0018 ⟦p4⟧⟦s1⟧⟦s5⟧ *maximae quantitatis* | **fix:** `[cj: *maximae*; read *maxime*, "most of all"]` at both sites (B5) |
| 0019 ⟦p4⟧⟦s4⟧ *non sicut … non potest* | **stands** |
| 0018 ⟦s10⟧ *nunquam … aliquando … nunquam* | **stands** |
| 0018 ⟦p3⟧⟦s7⟧ *Cujus enim esset alterius* | **stands** |
| 0017 ⟦p2⟧⟦s4⟧ unpunctuated *est Linea* / ⟦s23⟧ *Est enim res sursum atque deorsum* | **stands** / **stands** |
| 0018 ⟦s24⟧ run-on list | **stands** (Pattern 8; misparse risk noted) |
| 0019 ⟦s16⟧–⟦s18⟧ copula supplied | **stands** |
| 0019 ⟦s25⟧ *jam diximus nunc quid sit* | **fix:** "…we have already said; now what it is, what he says, 'or …', must be inquired into" (B6) |
| 0017 ⟦s2⟧ *qui*/*quis* | **stands** |
| 0021 ⟦p3⟧⟦s1⟧ 225B POLARITY cj | **stands** (agree the cj) |
| 0021 ⟦p4⟧⟦s7⟧ *reddit*/*redit* | **fix:** English "returns" (or "comes back"), crux keeps *reddit*; no `[sic:]` without a plate read (B7) |
| 0022 ⟦p4⟧⟦s2⟧ lemma colon | **Migne** (sequence; English stands) |
| 0021 ⟦p2⟧⟦s5⟧ | **stands** |
| 0021 ⟦p4⟧⟦s8⟧ doubled *esse* | **stands** (carried as printed) |
| 0022 ⟦p1⟧⟦s13⟧ fragment / ⟦p5⟧⟦s4⟧ / ⟦p3⟧⟦s16⟧ *minus est avis ala* | **stands** / **stands** / **stands** (extension argument checked) |
| 0020 ⟦p6⟧⟦s8⟧ / ⟦s11⟧ | **stands** / **stands** |
| 0021 ⟦p2⟧⟦s31⟧ *continentia* "contiguity" | **stands** as glossary; (soft note: "connexion" would be truer to *continere*, all sites 0015 ⟦p5⟧ ⟦s11⟧, 0021 ⟦s31⟧ ⟦s33⟧ — glossary decision, not a finding) |
| 0025 ⟦p1⟧⟦s23⟧ *quo dicamus* | **stands** (w2 *quod* press variant; "whereby" acceptable, "so that" slightly better) |
| 0025 ⟦p3⟧⟦s2⟧ *fieri; enim* | **fix:** "…is double; for it can in no way come about that…", note on the point (B11) |
| 0025 ⟦p2⟧⟦s2⟧ lemma without *ad* | **Migne** (or source; crux only, English literal) |
| 0025 ⟦p1⟧⟦s1⟧ *quasdam substantias non esse relativas* | **stands** (polarity right; agrees with 0024 ⟦p4⟧ ⟦s1⟧) |
| 0024 ⟦p4⟧⟦s3⟧ vs 0025 ⟦p1⟧⟦s24⟧ two *non tamen* forms | **stands** (both rendered as printed) |
| 0023 ⟦p3⟧⟦s17⟧ / ⟦p1⟧⟦s16⟧ / ⟦p9⟧⟦s7⟧ / ⟦p3⟧⟦s22⟧ | **stands** ×4 |
| 0028 ⟦p1⟧⟦s4⟧ 243B POLARITY cj | **stands** (agree the cj) |
| 0026 ⟦s5⟧/⟦s8⟧ *omnino verum* | **Migne** → recommend `[cj: *omnino verum est*; read *non omnino verum est*, "not altogether true"]` (B4) |
| every *non omnino* site | **stands** at all eight sites (§3) |
| 0028 ⟦p2⟧⟦s3⟧, ⟦p3⟧⟦s15⟧–⟦s19⟧ potency formulas | **stands** (Boethius's reformulation is internally consistent; English matches) |
| *Habitus namque dispositio* (0027 ⟦p5⟧ ⟦s15⟧) | **stands** |
| *minus … obscurius* (0027 ⟦p3⟧ ⟦s3⟧) | **stands** |
| *secundum qualitatis* (0028 ⟦p5⟧ ⟦s5⟧) | **Migne**/source (crux only) |
| *Pugilis* (0028 ⟦p3⟧ ⟦s11⟧) | **stands** (literal; crux) |
| *similes* angles (0027 ⟦p5⟧ ⟦s28⟧) | **stands** |

### 6c. Net recommendations for the orchestrator (range 0015–0028)
1. **Fix (ours):** B1 0023 lemma *sensato* → "the sentient" (and its glossary row); B2 0024 ⟦p1⟧ ⟦s12⟧ comparison construal.
2. **Add `[cj:]`:** B5 *maximae* ×2 (0018); weigh B4 *omnino verum* (0026 ⟦p1⟧ ⟦s5⟧).
3. **English polish, marker unchanged:** B6, B7, B11; register B9, B12, B13.
4. **Crux file only:** B8, B10, minor list.
