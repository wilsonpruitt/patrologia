# 7778 blind read, reader R-C: chunks 0028–0041 (1129C–1174A)

Read 2026-12-19, sentence by sentence, Latin twin against English, every ⟦s⟧ of every paragraph in the
range (0028: 115 sentences; 0029: 3; 0030: 54; 0031: 14; 0032: 53; 0033: 40; 0034: 59; 0035: 76; 0036: 66;
0037: 13; 0038: 80; 0039: 57; 0040: 57; 0041: 95). Pairing and per-sentence negation counts were made by a
scratch script (`/private/tmp/claude-501/s/449005677541/scratchpad/blind-7778-C/pair.py`); every mismatch
it flagged was read and explained (table at the end). Findings were written BEFORE `RUN.md` or `cruces.md`
was opened; the "logged/new" column and the RUN.md verdicts were added afterwards (section 3).

Book V's modes (0028–0032) were checked premiss by premiss and conclusion by conclusion: the seven modes
in the exposition (0028 s56–s114), the recapitulation (s103–s114), the four "from incompatibles"
conclusions (s85–s89, s106), the legacy example in all three modes (0029, 0030 s14–s47), Cicero's lemma of
the modes (0031) and the commentary on it (0032). **Every negation, its placement, and every conclusion
in the English matches the printed Latin.** No dropped or added *non* anywhere in the modes.

## 1. Findings

| # | chunk / ⟦p s⟧ / col | Latin | English (now) | class | proposed fix | conf. |
|---|---|---|---|---|---|---|
| C1 | 0030 ⟦s26⟧ 1139C | *dicendum est argentum esse pecuniam numeratam* | "it must be said that silver is counted money" | err (subject/predicate inversion) | "it must be said that counted money is silver". The sentence negates the consequent *non esse numeratam pecuniam argentum* and the assumption it produces is *atqui est numerata pecunia argentum* (s17, s19). The two-accusative infinitive is ambiguous; the English picked the reading that makes the assumption say something the argument never assumes. Same family as the brief's tier rule. | high |
| C2 | 0030 ⟦s48⟧ 1141A | *eumdem locum arbitrabitur esse a genere, quem ab antecedentibus, et consequentibus, et repugnantibus esse diximus* | "he will judge that the same place is from the genus which we said is from antecedents, and consequents, and incompatibles" | err (relative misattached) | "he will judge that the place which we said is from antecedents, consequents and incompatibles is the same as the place from the genus". *quem* is masc. and takes *locum*. The English attaches it to "the genus", so it says that we called the genus "from antecedents". | med-high |
| C3 | 0037 ⟦p1 s4⟧ 1159B | *Nam sicut cujuslibet effectus potest causa tractari, si ex qualibet causa potest, qui sit eventus ostendi* | "For just as the cause of any effect whatever can be handled, if from any cause whatever it can be shown what the outcome is" | migne/TEI (*si* for *sic*), English literal | `if [cj: *si*; read *sic*, "so"]`. *sicut* has no correlative. With *si* the sentence makes the knowability of causes conditional on that of outcomes, which runs against its own point (the two are relatives and known together, s1–s3, and the *praedicamenta* clause that follows). A real word, so Pattern 18. | med |
| C4 | 0033 ⟦p2 s16⟧ 1146D–1147A | *itaque ea causa quae vi sua efficit aliquid, aut talis est, ut ei nulla sint extrinsecus adjumenta quaerenda, veluti artifici instrumenta quaedam, quibus id quod efficiendum est explicet atque conformet.* | "…is either such that no aids need be sought for it from without, as certain instruments for a craftsman, by which he may unfold…" | migne/TEI (lost limb) | Report, no fix to the English. *aut* has no second limb, and the example (a craftsman's instruments) belongs to the limb that is missing (causes that DO need outside aids: Cicero's lemma p1s5 *aliae quae adjuvari velint*, and 0034 p1s1). As printed, the English says that a craftsman's instruments illustrate a cause needing NO aids. This is probably a saut du même au même (*aut talis … quaerenda, aut talis ut … sint quaerenda, veluti…*). Crux; plate check owed. | med |
| C5 | 0028 ⟦s22⟧ 1131A | *His si conjunctis interveniat, faciet, si homo est, animal est.* | "If it intervenes between these, conjoined, it will make, if it is a man, it is an animal." | migne/err (missing subject) | The verb has no subject. The sense (s23 *conjunctio copulaverit*) is "if the conjunction *si* comes between these". A single *si* cannot be both the conditional and the subject, so the printed text has lost a word, or *conjunctis* stands for *conjunctio*. The English "it" has no antecedent. Suggest `If it [cj: *conjunctis*; read *conjunctio*, "the conjunction"] intervenes …`, or at least a crux. | low-med |
| C6 | 0028 ⟦s75⟧ 1134A | *talesque sunt omnes in quibus negatio proponitur negationi, ut non est dies, et rursus, Nec non Ausonii…* | "…in which a negation is put before a negation, as it is not day, and again…" | migne candidate / err | As printed, the first example of a doubled negation carries only ONE *non*: either *non non est dies* has lost a *non*, or *ut non est dies* names the negation that the second negation is set before. The English "as it is not day" gives the reader an example that contradicts the definition. Crux; if the second construal is kept, render "as [before] 'it is not day'". | low-med |
| C7 | 0040 ⟦p1 s13⟧ 1167C | *Omnia quippe affecta, ab eis ad quae affecta sunt, non videntur externa.* | "For all things disposed do not seem external to those things towards which they are disposed." | neg (scope) | "For none of the things disposed seems external to those things towards which it is disposed." The English "all … do not" can be read as "not all", which is weaker than the Latin and breaks the contrast with the witness (s14, *nulla cognatione*). The same shape recurs at 0040 ⟦p3 s9⟧ (*omnia tempori subjecta … non retinent* → "all things subject to time do not retain"), where the context saves it. | med |
| C8 | 0030 ⟦s28⟧ 1139D | *inconveniens secundo conditionalium syllogismorum modo subjecit exemplum* | "set beneath the second mode of conditional syllogisms an unfitting example" | err (minor) | The dative goes with *inconveniens*: "subjoined [to this place] an example not fitting the second mode of conditional syllogisms". The English makes "the second mode" the thing he set the example under. | low |
| C9 | 0041 ⟦p1 s11⟧ 1170B | *illud primum intelligendum est, nec ullam esse disputationem …, nec fere omnes locos incidere in omnem quaestionem* | "this is to be understood, that there is no disputation …, nor that nearly all places fall into every question" | neg (scope, minor) | "…and that not nearly all places fall into every question". "nor that" can read as denying that it is to be understood. | low |
| C10 | 0035 ⟦p1 s12⟧ 1151B | *qui tametsi boni aliquando habet judicium, nunquam tamen ejus rei quam efficit notionem relinquit* | "which, even though it sometimes has a judgement of the good, yet never leaves behind the notion…" | migne candidate | The concessive *tametsi … tamen* needs a privation ("even though it sometimes LACKS a judgement of the good"). As printed there is no contrast; a *non* may be lost (*boni aliquando non habet*). The English is literal; a crux only. | low |
| C11 | 0028 ⟦s37⟧ 1132A | *idque approbandum sit ex eo quod dies est* | "and let this be to be approved from this, that it is day" | register | "and let this have to be proved from the fact that it is day". | low |
| C12 | 0035 ⟦p1 s38⟧ 1153A | *Eorum vero quae fiunt, partim finem aliquem spectant, partim minime.* | "some partly regard some end, partly not at all" | register | "of the things which come about, some regard an end, some do not at all". The English doubles the distributive. | low |

**Counts: neg 2 (C7, C9) · err 4 (C1, C2, C8, plus C5 as a split migne/err) · migne 4 (C3, C4, C6, C10;
C5 shared) · register 2 (C11, C12).** No negation dropped or added by the English anywhere in 0028–0041.

## 2. The `[cj:]` markers in range: does the printed Latin fail?

| chunk / ⟦s⟧ | marker | verdict |
|---|---|---|
| 0028 s34 | *nox non est* → *nox est* | **Agree.** Removing the negation from the prior part of *si dies non est, nox est* gives *si dies est, nox est*, the form s87 and s106 print. As printed, the "incompatible" example is the true proposition. |
| 0028 s98 | *is* → *si* | **Agree.** *in qua is assumatur* does not construe; *si* does ("in which, if it is assumed that it is day"). |
| 0030 s42 | *casualem* → *causalem* | **Agree** (moderate). *casualis* is the grammarians' "of case", which is wrong for *si*. |
| 0030 s44 | *sit* → *si* | **Agree.** "no conjunction could show the connected equally as *si*" is the claim; s42 names *si*. |
| 0031 s8 | *hoc autem non, igitur illud* → *hoc autem, non igitur illud* | **Agree.** As printed s8 is the fifth mode, identical to s9, while s10 calls s8 the fourth; Boethius's own exposition (0032 s37) quotes *hoc autem, non igitur illud*. |
| 0033 p2s22 | *interea* → *inter ea* | **Agree.** *quae habent efficiendi vim* needs an antecedent "among those". |
| 0035 p1s21 | *aliter* → *alter* | **Agree.** *alter … alteri … alter* is the frame; *aliter* leaves *noverit* with no subject. |
| 0037 p2s8 | *Parum* → *Parium* | **Agree.** The next clause, *est enim aequalis*, and 0038 p1s62 *Parium vero nulla discretio est*. |
| 0039 p2s46 | *in scientia* → *inscientia* | **Agree.** Necessity divides into force and ignorance (0035 p1s58–60: the stone thrown unknowingly); "in knowledge" contradicts the division of the *ignorata* it sits under. |

## 3. After the findings: RUN.md list and cruces.md

(This section was written only after sections 1, 2, 4 and 5 were complete.)

### 3a. My findings against cruces.md

| # | status |
|---|---|
| C1 0030 s26 *argentum esse pecuniam numeratam* | **already logged** (stint 15, "order kept … for the blind read"). Verdict: **fix**. The ambiguity the crux grants is resolved by the argument itself (s17, s19). |
| C2 0030 s48 *quem* misattached | **new** (the crux at 0030 s48 covers only the stamp). |
| C3 0037 p1s4 *si*/*sic* | **already logged** (both printings *si*). Verdict: **Migne**, add `[cj: *si*; read *sic*, "so"]`. The printed word is real and the faithful English misleads, which is exactly Pattern 18. |
| C4 0033 p2s16 lone *aut* | **already logged** (anacoluthon; the example belongs to the missing limb). Verdict: **Migne**, the English stands. |
| C5 0028 s22 *His si conjunctis* | **already logged** (no subject, "it"). Verdict: **fix (light)**: `[cj: *conjunctis*; read *conjunctio*]`, or gloss "it" in the crux. |
| C6 0028 s75 *ut non est dies* | **already logged** (as printed). Verdict: **Migne** (or the construal noted in C6). The English stands; the crux should name the contradiction with the definition. |
| C7 0040 p1s13 *omnia … non videntur externa* | **new**. |
| C8 0030 s28 *inconveniens secundo … modo* | rendering logged (glossary only); the construal point is **new**. |
| C9 0041 p1s11 *nec fere omnes* | **already logged** ("checked"). I would still recast "and that not nearly all"; low. |
| C10 0035 p1s12 *tametsi boni* | **already logged** (both printings without a negative). Verdict: **Migne**, the English stands. |
| C11, C12 register | **new**. |

### 3b. Verdicts on RUN.md "For the blind read", my range (45 items, 0028–0039)

| item | verdict |
|---|---|
| 0028 ⟦s34⟧ *nox non est* POLARITY cj | **stands** (agree the printed Latin fails; s87, s106) |
| 0028 ⟦s98⟧ *is* cj | **stands** |
| 0028 ⟦s22⟧ | **fix**: see C5 (cj *conjunctio*, or a crux note naming the missing subject) |
| 0028 ⟦s97⟧ *aut*/*et* | **stands** |
| 0028 ⟦s75⟧ Virgil "Nor not" | **stands** for the Virgil. **Migne** for *ut non est dies* (C6): a single negation offered as an instance of a doubled one. |
| 0028 ⟦s53⟧ | **stands** (the verbless formula is literal and clear) |
| 0028 ⟦s108⟧ | **stands** (the negation is kept at the head, "For not as … so does the assumption render it"; register clumsy but faithful) |
| 0031 ⟦s8⟧ comma POLARITY cj | **stands** (s10 and 0032 s37 confirm the fourth mode) |
| 0030 ⟦s42⟧ cj *casualem* | **stands** |
| 0030 ⟦s44⟧ cj *sit* | **stands** |
| 0030 ⟦s26⟧ | **fix**: "that counted money is silver" (C1) |
| 0030 ⟦s50⟧ | **stands** |
| 0032 ⟦s15⟧ *partes*/*pares*? | **fix**: `[cj: *partes*; read *pares*, "equal to"]`. Two negations "equal to one affirmation" is what the argument uses (0028 s82 *facit affirmationem geminata negatio*). *partes … uni affirmationi* construes only thinly, and a reader of "are parts to one affirmation" would not get the doctrine. Medium confidence. |
| 0032 ⟦s43⟧ logic as printed | **stands** (Boethius's own loose statement, aimed at the fifth-mode failure; not a defect of ours or of the type) |
| 0031 ⟦s7⟧ supplied verb | **stands** |
| 0032 ⟦s9⟧ *speciem* "beauty" | **stands** |
| 0030 ⟦s33⟧ semicolon | **stands** (Pattern 8) |
| 0033 ⟦s22⟧ *interea* cj | **stands** |
| 0033 ⟦s12⟧ | **stands** (*successione* "in succession", literal) |
| 0033 ⟦s20⟧ | **stands** (obscure and literal) |
| 0033 ⟦s16⟧ lone *aut* | **Migne** (C4) |
| 0033 ⟦s26⟧ "[perhaps: wont?]" | **stands** |
| 0034 ⟦s10⟧ lone *partim* | **stands** |
| 0034 ⟦s18⟧ *Parentes … est* | **stands** ("are"; the number disagreement is the plate's and is harmless) |
| 0034 ⟦p4⟧⟦s8⟧ *subjicitur* "substituted" | **stands** (the ram offered in the slayer's place) |
| 0035 ⟦s21⟧ *aliter* cj | **stands** |
| 0035 ⟦s12⟧ | **Migne** (C10; a lost *non* is probable, and the English is literal) |
| 0035 ⟦s22⟧ | **stands** |
| 0035 ⟦s66⟧ "he could have not struck" | **stands** (the negation's scope is right: he could have refrained from striking; "could have avoided striking" would be smoother) |
| 0036 ⟦p3⟧⟦s4⟧–⟦s7⟧ verbless list | **stands** |
| 0036 ⟦p4⟧⟦s10⟧ semicolon | **stands** (Pattern 8). Note that "in which" now reads as if it referred to "the place of causes" rather than to *negotiis*; harmless. |
| 0036 ⟦p4⟧⟦s12⟧ | **stands** |
| 0036 ⟦p4⟧⟦s23⟧ | **stands** |
| 0036 ⟦p2⟧⟦s1⟧ *interposuit* | **stands** |
| 0037 ⟦p2⟧⟦s8⟧ *Parum* cj | **stands** |
| 0039 ⟦p2⟧⟦s46⟧ *in scientia* POLARITY cj | **stands** (0035 p1s58–60) |
| 0039 ⟦p2⟧⟦s22⟧ *ambigitu* sic | **stands** (a non-word; the English carries the sense) |
| 0039 ⟦p1⟧ lemma *ab affectis* | **fix**: `[cj: *ab affectis*; read *ab effectis*, "from effects"]`. Every list in Boethius's own summary (p2s31 *alii a causa, alii ab effectis*) and the order after *a causis* require effects. The *affecta* already appear in the list at "from things disposed" (they head it). As printed, the English names the genus as if it were one species, and skips the place it should list. It belongs to the 1141D class. |
| 0037 ⟦p1⟧⟦s4⟧ *si*/*sic* | **Migne** + cj (C3) |
| 0038 ⟦s34⟧ | **stands** (the negation is correctly split: "these we can lack easily, that we cannot lack with an even mind") |
| 0038 ⟦s47⟧ | **stands** |
| 0038 ⟦s54⟧ | **stands** (an anacoluthon as printed) |
| 0038 ⟦s65⟧ | **stands** ("equally equal") |
| 0038 ⟦s18⟧ | **stands** (both negations and the rhetorical questions carried) |
| 0039 ⟦p4⟧⟦s2⟧ reported speech | **stands** |

**Tally: 45 verdicts. Stands 37 · fix 4 (0028 s22, 0030 s26, 0032 s15, 0039 p1 *ab affectis*) · Migne 4
(0028 s75's single-negation example, 0033 s16, 0035 s12, 0037 p1s4; the last with a `[cj:]` owed).** On 0028 s75
the Virgil "Nor not" stands, and the item is counted as Migne for its first example.

## 4. Clean chunks

Read and found clean of any neg/err/migne finding: **0029, 0031** (apart from its marker, agreed),
**0032, 0034, 0036, 0038, 0039** (apart from its markers, agreed). 0041 has only the low C9 (already
logged). Post-RUN.md: 0032 s15 and the 0039 lemma *ab affectis* got fix verdicts on the RUN.md list. Neither
was a finding of mine, and I did not raise either independently.
Chunks with findings: 0028 (C5, C6, C11), 0030 (C1, C2, C8), 0033 (C4), 0035 (C10, C12), 0037 (C3), 0040 (C7),
0041 (C9).

## 5. Rejected candidates (with reasons)

- **0031 s5 / 0032 s29, s32**: *Id quod scis prodest, nihil id quod nescis, obest*, rendered "that which thou knowest profits, that which thou knowest not, harms nothing". The modern *Topica* punctuates *prodest nihil; id quod nescis obest*. Rejected: Boethius's own syllogism (0032 s29–s30, *non id quod scis prodest, et id quod nescis non obest … obest igitur id quod nescis*) construes it exactly as the English does, and the brief rules the lemma as Boethius prints it.
- **0028 s14**: four Latin negatives against six English hits; the extra two are "without" for *sine dubio* and *sine verbo*. All four Latin negatives are present.
- **0028 s29**: the order "negation affirmation, or affirmation negation" for *aut affirmationem negatio, aut negationem affirmatio*. Checked as follower/followed. It is right.
- **0028 s95, s97**: "disjunctive proposition being drawn off" for *disjunctiva … detracta* (the conjunction is meant), and the added italics on *or*/*and*. Literal to the printed word; the next sentence explains it.
- **0028 s109**: *Sed ut prior pars fuerit assumpta*, rendered "But as the prior part has been assumed" (*ut* = "however"). The sense survives; not worth a finding.
- **0030 s29** *nuntium remisit*, rendered "sent back notice": literal for the divorce formula, and the following sentence makes the sense clear.
- **0032 s29**: "not both" for *non … et* without a second *et*. This is the standard sixth/seventh-mode frame, and Boethius calls it the same *non et* shape in s26.
- **0033 p2s26** `[ *an* solitum?]`, rendered "[perhaps: wont?]": Migne's inline query is carried correctly.
- **0034 p3s11** *Id est enim causa propter quam unumquodque fit*, rendered "that on account of which each thing comes about is the cause": the tier rule is honoured.
- **0035 anchors**: `[1156A]` printed inside 0035 p1s76 while 0036 opens at 1155B and later has 1156B. This is an anchor-sequence oddity, not my subject. It does not change what the English says, but it is flagged for whoever owns anchors.
- **0036 p3s7** *tradiderunt*, rendered "they have handed down" (the jurisconsults' doctrine), against 0036 p4s23 *tradiderit*, rendered "has delivered": these are two different verbs in two different frames. Both are right.
- **0039 p2s27** *etiam singulis totum id significantibus*: the ποιότης definition. It might want *non* (*non singulis*?), but no neighbour contradicts it and the next clause is a different class. Not raised.
- **0039 p2s40** *aliae vero indigentes ut efficiant* followed by *aliae vero indigentes et non necessariae*: the middle class may be a doubling, but a three-way split (necessary/needing nothing; necessary/needing; needing/not necessary) also construes. No finding.
- **0040 p3s16** *eaque … tractanda regendaque proponet*, rendered "these he will propose": *ea* fem. sing. (opinion) or neut. pl. Either way the sense is the same.
- **0041 p1s85** *non magis in legibus quam in testamentis … posse controversias easdem existere*, rendered "can arise no more in laws than in testaments": the comparative-equality idiom is kept literal and correct.

## 6. Negation table (Latin particle count / English count from the script, with every mismatch explained)

The script counts Latin *non, nec, neque, nisi, haud, nunquam, null-, nihil, nil, nemo, ne, nescio/nolo
forms, nequaquam, neuter, nondum, minime, nusquam, nihilominus*, and English *not, no, nor, neither, never,
nothing, none, nobody, unless, cannot, without, lest, nowhere, n't*. A mismatch is a lexical artefact
unless stated.

| chunk | Latin | English | mismatches, explained |
|---|---|---|---|
| 0028 | 118 | 120 | s14: +2 "without" (*sine*). All modes match one for one. |
| 0029 | 4 | 4 | none |
| 0030 | 56 | 56 | s3: +1 "without" (*sine magno negotio*); s24: −1 "except" for *nisi* (uncounted). Net zero. |
| 0031 | 13 | 15 | s5: "knowest not" adds a "not" for *nescis*; s8: the `[cj:]` gloss "therefore not that" adds one. |
| 0032 | 76 | 78 | s12: *noluit/nolit* → "unwilling" (uncounted); s29, s30, s32: "knowest not" for *nescis*; s46: *nisi* → "except". |
| 0033 | 50 | 75 | p1s2–5, p2s3–6, p3s1–5: "without" for *sine* (×12), "cannot" for *nequeant/non possit*, "knowest not"; p2s22: the `[cj:]` gloss; p3s3: *non fere* → "hardly" (−1). No real mismatch. |
| 0034 | 65 | 90 | "without" for *sine* (×15+), "not necessary" for *non necessariae*; p1s16: "neither" for *neutro*. No real mismatch. |
| 0035 | 83 | 87 | p1s3: *non fere* → "hardly" (−1); p1s26: *nolimus* → "not wishing"; p1s28, p1s33: "without"; p1s51: *non perspicuis* → "non-perspicuous" (−1); p1s58: *nisi* → "except" (−1); p1s75, p1s76: "not known" for *ignorantur*, "without doubt". |
| 0036 | 26 | 27 | p2s22: *nisi* → "but" (−1); p2s23: +1 "without"; p2s24: *nisi* → "except" (−1); p2s26: "unwilling"; p4s6: +1 "without". |
| 0037 | 11 | 11 | p1s1: *nisi* → "except" offset by "no other"; p2s4: "without" (*carere*). Net zero. |
| 0038 | 39 | 45 | p1s6, p1s29, p1s33: "without"; p1s63: "neither … nor" for *neque … aut*. |
| 0039 | 33 | 41 | "without" (×5); p3s2: *nihil nisi* → "nothing but" (−1); p4s1: *nihil … profuturus* → "nothing" plus "untreated". |
| 0040 | 34 | 37 | p1s1, p1s5, p1s7: "without", "not" for *non … non*; p1s14: *nisi* → "except", *nihilominus* → "nonetheless" (uncounted, −2); p3s24: *nescit* → "does not know". |
| 0041 | 23 | 25 | p1s23: *necne* → "or is not"; p1s73: "cannot" ×2 for *non possunt* ×2, plus "without". |

**Every real Latin negation in 0028–0041 has its English counterpart, and the English adds none.** The two
neg-class findings (C7, C9) concern the scope of a negation the English carries, not one it lacks.
