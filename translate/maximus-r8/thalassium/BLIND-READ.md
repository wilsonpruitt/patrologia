# 90001 blind read: Maximus, *Epistula ad Thalassium* (Commemoratio), PL 129.583D–586B (2026-12-07)

Reader: blind reader (did not translate; did not open `RUN.md`, `BRIEF.md`, `CARD.md`, `SETUP.md` or any translator reasoning).
Method: `data/briefs/MAXIMUS-ACTA-BLIND-READ-BRIEF.md`, adapted to a PL piece. English read first, alone; then
sentence by sentence (s1–s16) against `src/latin/90001/0000.md`; then every note in `src/english/90001/cruces.md`
against the sentence it is keyed to. The built page `site/pl/129/epistula-ad-thalassium-commemoratio/index.html`
was diffed word by word against the English source: identical apart from column anchors and the heading's place
(both `[sic:]` render as `<span class="sic">`; guillemets « » balanced on the page). No plates opened (no finding
is about the source text itself). Sentence count 16 Latin / 16 English; no clause missing or added.

Severity: **error** = a reader is led to the wrong meaning; **weak** = right but obscure or at risk; **note** = for the record.

## Findings

### 1. s9, 0585B: «how much more» after a negative (weak; polarity, class 1/3)
- **Latin:** *Neque enim est qui cuilibet … vim possit inferre. … quanto magis Romanorum Ecclesiae et clero, quae … omnibus praeest?*
- **English:** «how much more to the Church and clergy of the Romans, which from of old until now, … presides over all?»
- **Problem:** the *quanto magis* argues *a fortiori* from s8's negative («there is no one who can do violence to
  anyone»). In modern English «how much more to the Church» after a negative reads as «how much more [violence can be
  done] to the Church», i.e. the reverse; the dative «to» also has to reach back over all of s9 to «do violence to».
- **Fix:** «how much less can it be done to the Church and clergy of the Romans, which …» (or «how much more is this
  true of the Church and clergy of the Romans, which …»).

### 2. s5, 0585A: «they» who held the novelty vs «they» who reasoned calmly (error; who-does-what, class 2)
- **Latin:** *Dum scilicet usque ad eam quoque irrationabiliter extendendam fore novitatem propriam putaverint, ut id pro quo studebant assequerentur, tranquille rationem prosecuti sunt, et quasi condescendentes dixerunt*
- **English:** «Since, that is, they had thought that their own novelty was to be extended unreasonably even as far as her, so that they might obtain that for which they were striving, they calmly set out their reasoning, and as though condescending, said:»
- **Problem:** the subject of *putaverint* is the Constantinopolitans; the subject of *prosecuti sunt / dixerunt* is
  the Roman legates. Three bare «they» in one sentence, so the English reader takes them as one party and reads **the
  legates** as the men whose «own novelty» was to be extended to Rome: the orthodox envoys turned into the innovators.
  The Latin carries the sense by *novitatem propriam* against *condescendentes*; the English does not. No note covers
  s5 (note 9 covers s4 only).
- **Fix:** «Since, that is, the men of the royal city had thought that their own novelty was to be extended unreasonably even as far as her, so that they might obtain that for which they were striving, the legates calmly set out their reasoning, and as though condescending, said:» (Supplies referents only; Migne's stop before *Dum* untouched.)

### 3. s4, 0585A: the fragment's two parties (weak; class 2, pronoun)
- **Latin:** *At illi eorum quae praetendebantur sibi virtute comperta, et quod hac pro causa tanto tempore manere viduam … coegissent, hanc profecto per hujusmodi suum volentes obtinere commentum.*
- **English:** «But they, having found out the force of the things being held out to them, and that for this cause they had compelled the chief of the Churches, mother and city, to remain a widow for so long a time, wishing assuredly to obtain her through a contrivance of this kind of their own.»
- **Problem:** *illi* = the legates; *coegissent / volentes* = the Constantinopolitans. Note 9 states this and keeps
  «they … they» «as ambiguous as the Latin». But a reader of the English alone gets the legates compelling Rome to
  remain a widow. Keeping the fragment (Pattern 8) does not require keeping the pronoun.
- **Fix:** «… and that for this cause these men had compelled the chief of the Churches …» (or «the clerics of the
  royal city had compelled»). Note 9 then needs its last sentence adjusted.

### 4. Note 1 vs s2, 0583D: «the most happy City» is asserted to be Rome; the text glosses its *ea* as the royal city (weak; note against sentence)
- **Latin:** s1 *quae modo ab Urbe mihi felicissima scripta sunt*; s2 *in ea facta sit motio, id est in regia urbe, a sacratis illius ecclesiasticis viris*
- **English:** s1 «from the most happy City»; s2 «had been raised in it, that is, in the royal city, by its consecrated churchmen»
- **Problem:** note 1 says flatly «*Urbs* with the capital is Rome». But the only feminine antecedent for s2's *in ea*
  besides *Ecclesiae* is *Urbe*, and the author glosses it *id est in regia urbe* (Constantinople). «The City»
  (ἡ Πόλις) is also the Greek writer's ordinary name for Constantinople; the capital *U* is the printer's. Either the
  letter came from Constantinople, or *ea* = the Church; note 1 forecloses both, and note 4 glosses *id est* without
  saying what *ea* points back to. In the English, «in it» has no clear antecedent either («the Church herself» or
  «the City»).
- **Fix:** no change to the English; hedge note 1: «*Urbs* usually means Rome in Latin; but at 0584D the author glosses
  *in ea* "that is, in the royal city", which, if *ea* takes up *Urbe*, makes the City Constantinople (ἡ Πόλις). The
  English keeps "the City" and does not decide.» Add to note 4 what *ea* refers to.

### 5. s1, 0583D: «the things that are his alone» (weak; scope of a restrictive)
- **Latin:** *et sola quae illius sunt prae omnibus … omni studio procurare cognoscens*
- **English:** «thou attendest with all zeal to the things that are his alone»
- **Problem:** *sola* restricts what Thalassius attends to («only the things that are his»: cf. Phil 2:21); «his
  alone» shifts the restriction to the owner («things belonging to him and no one else»). «his» has no antecedent in
  the English (nor *illius* in the Latin: God / Christ understood); no note says so.
- **Fix:** «thou attendest with all zeal to those things alone that are his» (+ optionally a note: *illius*, God/Christ, unexpressed).

### 6. s12, 0586A: «And they, admiring their piety» (note; pronoun)
- **Latin:** *Illi autem ipsorum admirantes pietatem*
- **English:** «And they, admiring their piety, judged …»
- **Problem:** *illi* = the clerics of the royal city, *ipsorum* = the legates. Recoverable from s11 («these should
  think humbly»), but «they … their» invites reading the clerics as admiring their own piety.
- **Fix (optional):** «And the clerics, admiring the legates' piety, judged …»

### 7. s10, 0586A: missing comma kept (note; note 12)
- **Latin:** *aut synodicarum editionibus chartarum subjecta sicut etiam in his omnes ex aequo ei … subjecti consistunt.*
- **English:** «nor to the issuings of synodical documents just as also in these things all alike stand subject to it according to the priestly right.»
- **Problem:** mirroring the plate's missing comma makes a garden path in English («documents just as …»). Note 12
  records it, so it is not hidden; but Migne's punctuation is not the reader's. Flag for Wilson whether Pattern 8
  (keep Migne's stops) reaches a missing comma.
- **Fix (if allowed):** «nor to the issuings of synodical documents, just as also …»

### 8. Notes are not anchored in the prose (note; apparatus)
- The 16 notes in `cruces.md` are keyed to the English only by a quoted phrase; the English carries no numbered
  marker (`noteCount: 0`) and the built page links to the cruces page as a whole. Every note did find its sentence
  (checked: 1→s1, 2→s1, 3→s2, 4→s2, 5→s2, 6→s3, 7→s3, 8→s4, 9→s4, 10→s6/s9, 11→s10, 12→s10, 13→s12, 14→s15,
  15→s15, 16→s15/16; all quoted phrases are verbatim in the English), so nothing is misattached here; but this is
  the phrase-keyed form Wilson's standing rule says not to use for notes. If the PL cruces page is the agreed
  convention for T/P cruces, ignore.

## Checked clean
- s2, s3, s6, s7, s8, s13, s14, s15, s16 against the Latin; also every non-pronoun point of s1, s4, s5, s9–s12.
- Numbers: «neither one nor two» (s15, *sive una sive duae*) correct; «natural operations» (*naturalium operationum*) correct, glossary term.
- Comparatives/modals: s9 «more hard than slack» (*magis durus quam dissolutus*); s3 «shall we show»; s5 «cannot»; s8 «can»; s12 «ought deservedly to be repaid»; s15 «should be preached»; s16 «one must confess», «are to be referred»: all right.
- Notes 2, 3, 5, 6, 7, 8, 10, 11, 13, 14, 15, 16: accurate against the Latin and keyed to the right words; 5 and 6 properly flagged as editor's inference.

## Candidates considered and rejected
- s3 *Non aliter … nisi* → «Not otherwise … unless»: polarity kept.
- s3 *exceptis dilationibus* → «with all delays set aside»: privative sense kept.
- s5 *ut id pro quo studebant assequerentur*: could attach to the Constantinopolitans' plan or to the legates' calm reasoning; the English keeps the Latin order and the same ambiguity. Not a finding.
- s5 *Dum … putaverint* → «Since»: *dum* + subjunctive, causal, acceptable.
- s10 «This it has assuredly obtained»: the supplied finite verbs for the participles are disclosed in note 11.
- s11 *nihil reveriti* → «fearing nothing»: right polarity (*revereor* «stand in awe»).
- s11 *ab ipso … initio*: attached in the English to «making known»; the Latin's order (*ab ipso eis initio cognitam facientes*) supports that.
- s15 *causa tacendarum … operationum* → «for the sake of passing over in silence»: right.
- Built page vs source English: identical.

## Plates opened
None.

POLARITY: 11 polarity sites found (s3 *non aliter … nisi*; s3 *exceptis dilationibus*; s5 *non possumus*; s5 *non professionem*; s7 *ne velitis*; s8 *neque … est qui*; s9 *quanto magis* resting on s8's negative; s10 *nullis omnino*; s10 *aut* = «nor»; s11 *nihil reveriti*; s15 *ne … sive una sive duae*). None lost, none invented in the English; one at risk (finding 1, s9).

Totals: error 1 · weak 4 · note 3.
